"""مولّد تلقائياً — مكتبة django_organizations لـ APL.

مكتبة organizations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية organizations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ORGANIZATIONS_FUNCS = {
    "ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_ادمين": "organizations.base_admin.BaseOrganizationAdmin",
    "ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_وسير_ادمين": "organizations.base_admin.BaseOrganizationUserAdmin",
    "ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_ونير_ادمين": "organizations.base_admin.BaseOrganizationOwnerAdmin",
    "ورجانيزاتيونس_أساس_ادمين_أساس_ونير_ينلين": "organizations.base_admin.BaseOwnerInline",
    "ورجانيزاتيونس_ابس_ورجانيزاتيونس_إعداد": "organizations.apps.OrganizationsConfig",
    "ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_هل_ادمين": "organizations.templatetags.org_tags.is_admin",
    "ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_هل_ونير": "organizations.templatetags.org_tags.is_owner",
    "ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_ورجانيزاتيون_وسيرس": "organizations.templatetags.org_tags.organization_users",
    "ورجانيزاتيونس_ماناجيرس_اكتيف_ورج_ماناجير": "organizations.managers.ActiveOrgManager",
    "ورجانيزاتيونس_ماناجيرس_اكتيف_ورج_ماناجير_جلب_كويريسيت": "organizations.managers.ActiveOrgManager.get_queryset",
    "ورجانيزاتيونس_ماناجيرس_ورج_ماناجير": "organizations.managers.OrgManager",
    "ورجانيزاتيونس_ماناجيرس_ورج_ماناجير_جلب_فور_وسير": "organizations.managers.OrgManager.get_for_user",
    "ورجانيزاتيونس_وتيلس_إنشاء_ورجانيزاتيون": "organizations.utils.create_organization",
    "ورجانيزاتيونس_وتيلس_افتراضي_ورج_موديل": "organizations.utils.default_org_model",
    "ورجانيزاتيونس_وتيلس_اكريت_ورجانيزاتيون": "organizations.utils.acreate_organization",
    "ورجانيزاتيونس_وتيلس_موديل_فيلد_اتر": "organizations.utils.model_field_attr",
    "ورجانيزاتيونس_وتيلس_موديل_فيلد_ناميس": "organizations.utils.model_field_names",
    "ورجانيزاتيونس_يكسيبتيونس_ورجانيزاتيون_ميسماتش": "organizations.exceptions.OrganizationMismatch",
    "ورجانيزاتيونس_يكسيبتيونس_ونيرشيب_ريكويريد": "organizations.exceptions.OwnershipRequired",
}

DJANGO_ORGANIZATIONS_CONSTS = {
}

IMPORT_MODULES = ['organizations', 'organizations.apps', 'organizations.base_admin', 'organizations.exceptions', 'organizations.managers', 'organizations.templatetags.org_tags', 'organizations.utils']
IMPORT_CHECK = r"(?<![\w.])(?:organizations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ORGANIZATIONS_HELP = [
    "# django_organizations - مكتبة organizations للغة APL",
]

_DJANGO_ORGANIZATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_organizations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ORGANIZATIONS_CONSTS:
        return DJANGO_ORGANIZATIONS_CONSTS[word]
    if word in DJANGO_ORGANIZATIONS_FUNCS:
        return DJANGO_ORGANIZATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ORGANIZATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ORGANIZATIONS_TOKEN.sub(_django_organizations_replace, text)
