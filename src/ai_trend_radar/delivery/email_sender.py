from __future__ import annotations

import logging
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import httpx
import markdown

from ai_trend_radar.config import AppConfig
from ai_trend_radar.models import ReportDocument

logger = logging.getLogger(__name__)


def render_report_html(report: ReportDocument) -> str:
    """Convert Markdown report into a clean, responsive executive HTML email."""
    body_html = markdown.markdown(
        report.markdown_body,
        extensions=["tables", "fenced_code", "nl2br"],
    )
    badge = "DAILY RADAR" if report.report_type == "daily" else "WEEKLY PM BRIEF"
    theme_pills = "".join(
        f'<span style="display:inline-block;background:#e0e7ff;color:#3730a3;font-size:12px;'
        f'padding:3px 10px;border-radius:999px;margin-right:6px;margin-bottom:4px;">{t}</span>'
        for t in report.top_themes
    )

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{report.title}</title>
<style>
  body {{ margin:0; padding:0; background:#f3f4f6; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans TC","Microsoft JhengHei",sans-serif; color:#1f2937; line-height:1.7; }}
  .wrapper {{ max-width:760px; margin:24px auto; background:#ffffff; border-radius:12px; overflow:hidden; box-shadow:0 4px 20px rgba(0,0,0,0.06); }}
  .header {{ background:linear-gradient(135deg,#0f172a,#1e3a8a); color:#ffffff; padding:28px 32px; }}
  .badge {{ display:inline-block; background:rgba(255,255,255,0.16); color:#e0f2fe; font-size:11px; font-weight:700; letter-spacing:1.2px; padding:4px 10px; border-radius:4px; margin-bottom:10px; }}
  .header h1 {{ margin:0; font-size:22px; line-height:1.35; color:#ffffff; }}
  .meta {{ margin-top:8px; font-size:13px; color:#cbd5e1; }}
  .content {{ padding:28px 32px; }}
  .content h1 {{ display:none; }}
  .content h2 {{ font-size:18px; color:#0f172a; border-bottom:2px solid #e5e7eb; padding-bottom:6px; margin-top:28px; }}
  .content h3 {{ font-size:15px; color:#1e40af; margin-top:20px; }}
  .content a {{ color:#2563eb; text-decoration:none; font-weight:500; }}
  .content a:hover {{ text-decoration:underline; }}
  .content blockquote {{ border-left:4px solid #3b82f6; margin:14px 0; padding:8px 16px; background:#eff6ff; color:#1e3a8a; border-radius:0 6px 6px 0; }}
  .content code {{ background:#f1f5f9; padding:2px 6px; border-radius:4px; font-size:13px; color:#0f172a; }}
  .content table {{ width:100%; border-collapse:collapse; margin:16px 0; font-size:13px; }}
  .content th, .content td {{ border:1px solid #e5e7eb; padding:8px 10px; text-align:left; }}
  .content th {{ background:#f8fafc; font-weight:600; }}
  .footer {{ background:#f8fafc; padding:18px 32px; font-size:12px; color:#64748b; border-top:1px solid #e5e7eb; }}
</style>
</head>
<body>
  <div class="wrapper">
    <div class="header">
      <div class="badge">{badge} · ENTERPRISE AI PM</div>
      <h1>{report.title}</h1>
      <div class="meta">本期整理 {report.item_count} 則企業 AI 動態</div>
      {f'<div style="margin-top:12px;">{theme_pills}</div>' if theme_pills else ''}
    </div>
    <div class="content">
      {body_html}
    </div>
    <div class="footer">
      由 <strong>AI Trend Radar</strong> 自動生成並同步至個人知識庫。未來有專案應用需求時，可直接透過 CLI <code>ai-trend-radar query "..."</code> 或 Notion 知識庫反查。
    </div>
  </div>
</body>
</html>"""


def send_report_email(config: AppConfig, report: ReportDocument) -> bool:
    """Send report via configured email provider (SMTP or Resend). Returns True on success."""
    if not config.settings.get("email", {}).get("enabled", True):
        logger.info("Email delivery disabled in settings.yaml")
        return False
    if not config.email_to:
        logger.info("EMAIL_TO not configured; skipping email delivery.")
        return False

    email_cfg = config.settings.get("email", {})
    prefix = (
        email_cfg.get("daily_subject_prefix", "[AI Trend Radar 日報]")
        if report.report_type == "daily"
        else email_cfg.get("weekly_subject_prefix", "[AI Trend Radar 週報]")
    )
    subject = f"{prefix} {report.title}"
    html_body = render_report_html(report)
    recipients = [addr.strip() for addr in config.email_to.split(",") if addr.strip()]

    if config.email_provider == "resend":
        return _send_via_resend(config, recipients, subject, html_body, report.markdown_body)
    return _send_via_smtp(config, recipients, subject, html_body, report.markdown_body)


def _send_via_smtp(
    config: AppConfig,
    recipients: list[str],
    subject: str,
    html_body: str,
    plain_body: str,
) -> bool:
    if not config.smtp_user or not config.smtp_password:
        logger.warning("SMTP_USER or SMTP_PASSWORD missing; skipping SMTP email.")
        return False

    sender = config.email_from or config.smtp_user
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg.attach(MIMEText(plain_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    with smtplib.SMTP(config.smtp_host, config.smtp_port, timeout=30) as server:
        server.starttls()
        server.login(config.smtp_user, config.smtp_password)
        server.sendmail(sender, recipients, msg.as_string())

    logger.info("Email sent via SMTP to %s", recipients)
    return True


def _send_via_resend(
    config: AppConfig,
    recipients: list[str],
    subject: str,
    html_body: str,
    plain_body: str,
) -> bool:
    if not config.resend_api_key or not config.email_from:
        logger.warning("RESEND_API_KEY or EMAIL_FROM missing; skipping Resend email.")
        return False

    resp = httpx.post(
        "https://api.resend.com/emails",
        headers={
            "Authorization": f"Bearer {config.resend_api_key}",
            "Content-Type": "application/json",
        },
        json={
            "from": config.email_from,
            "to": recipients,
            "subject": subject,
            "html": html_body,
            "text": plain_body,
        },
        timeout=30,
    )
    resp.raise_for_status()
    logger.info("Email sent via Resend to %s", recipients)
    return True
