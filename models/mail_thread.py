import re

from markupsafe import Markup

from odoo import models

# Odoo puts "-- <br/>" in front of the author's signature in notification
# emails: Markup('<div>-- <br/>%s</div>') in mail.thread.
_SIG_SEPARATOR_RE = re.compile(r'^(\s*<div[^>]*>)\s*--\s*<br\s*/?>', re.IGNORECASE)


class MailThread(models.AbstractModel):
    """Send the author's signature without the "-- " separator line."""

    _inherit = 'mail.thread'

    def _notify_by_email_prepare_rendering_context(self, message, msg_vals=False, *args, **kwargs):
        render_context = super()._notify_by_email_prepare_rendering_context(
            message, msg_vals, *args, **kwargs)
        signature = render_context.get('signature')
        if signature:
            render_context['signature'] = Markup(_SIG_SEPARATOR_RE.sub(r'\1', signature, count=1))
        return render_context
