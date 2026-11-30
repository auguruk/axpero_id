from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestComposerTemplate(TransactionCase):
    """A template keeps its body in the composer, with the company signature after it."""

    def test_template_body_kept_with_company_signature(self):
        user = new_test_user(self.env, login='tpl_user', groups='base.group_user,base.group_partner_manager',
                             email='tpl_user@example.com')
        self.env.company.email = 'office@example.com'
        self.env['res.users.company.email'].create({
            'user_id': user.id, 'company_id': self.env.company.id,
            'email': 'tpl_user@example.com', 'signature': '<p>Company Signature Block</p>'})
        partner = self.env['res.partner'].create({'name': 'Dana', 'email': 'dana@example.com'})
        template = self.env['mail.template'].create({
            'name': 'Token request', 'model_id': self.env.ref('base.model_res_partner').id,
            'subject': 'Hello', 'body_html': '<p>Hi <t t-out="object.name"/>, the template body.</p>'})
        composer = self.env['mail.compose.message'].with_user(user).with_context(
            default_model='res.partner', default_res_ids=partner.ids,
            default_template_id=template.id, default_composition_mode='comment').create({})
        self.assertIn('the template body', composer.body)
        self.assertIn('Hi Dana', composer.body)
        self.assertIn('Company Signature Block', composer.body)
        self.assertLess(composer.body.index('the template body'), composer.body.index('Company Signature Block'))

        # without a template: the signature alone, as before
        blank = self.env['mail.compose.message'].with_user(user).with_context(
            default_model='res.partner', default_res_ids=partner.ids,
            default_composition_mode='comment').create({})
        self.assertIn('Company Signature Block', blank.body or '')
