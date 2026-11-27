from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestSignatureSeparator(TransactionCase):
    """Emails Odoo sends carry the signature without the "-- " line above it."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = new_test_user(
            cls.env, login='sig_user', groups='base.group_user,base.group_partner_manager',
            email='sig_user@example.com', signature='<p>Kind regards, Sig User</p>')
        cls.customer = cls.env['res.partner'].create({'name': 'Customer', 'email': 'customer@example.com'})

    def test_notification_email_has_no_separator(self):
        message = self.customer.with_user(self.user).message_post(
            body='Hello', partner_ids=self.customer.ids,
            message_type='comment', subtype_xmlid='mail.mt_comment')
        context = self.customer._notify_by_email_prepare_rendering_context(message)
        self.assertIn('Kind regards, Sig User', context['signature'])
        self.assertNotIn('--', context['signature'])

        mail = self.env['mail.mail'].sudo().search([('mail_message_id', '=', message.id)])
        self.assertTrue(mail, 'the customer should have been emailed')
        self.assertIn('Kind regards, Sig User', mail.body_html)
        self.assertNotRegex(mail.body_html, r'--\s*<br')
