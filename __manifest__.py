{
    'name': 'Axpero User Company Identity',
    'version': '19.0.1.3.1',
    'category': 'Discuss/Email',
    'summary': 'Per-company email address and signature for users',
    'description': """
User Company Email Signature
============================

Allows each user to configure a separate outgoing email address and email
signature for every company they belong to.

When a user composes an email while operating under Company A, Odoo will
automatically use the email address and signature configured for Company A.
Switching to Company B context uses Company B's address and signature instead.

Features
--------
* New model ``res.users.company.email`` stores one (email, HTML signature)
  record per user/company pair.
* User Preferences form gains a dedicated **Company Email Signatures** tab
  for self-service configuration.
* Administrators can manage settings for any user via the standard Users form.
* ``mail.compose.message`` is extended to inject the correct ``email_from``
  and signature into every new email draft automatically.
* Record rules ensure users can only read/write their own configurations;
  admins retain full access.
* Company email addresses must use a domain of that company: the domain of
  the company's own email address or its email (alias) domain.
* No "-- " separator line above the signature, in the composer or in the
  emails Odoo sends.
* **Resend** button on sent emails (Settings > Technical > Emails): sends a
  copy with a new Message-Id to the same recipients; the original is kept.
    """,
    'author': 'Axpero Services Ltd',
    'website': 'https://www.axpero.com',
    'depends': ['mail', 'base'],
    'data': [
        'security/ir.model.access.csv',
        'security/res_users_company_email_rules.xml',
        'views/res_users_company_email_views.xml',
        'views/res_users_views.xml',
        'views/mail_mail_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'axpero_id/static/src/js/res_users_model_patch.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'OPL-1',
}
