# مكتبة django_organizations للغة APL

مكتبة organizations للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `organizations`.

## التثبيت

```
عمار مكتبة تحميل django_organizations
```

أو من داخل مشروعك:

```apl
استورد organizations
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `organizations`، فلازم تكون متسطبة:

```
pip install django-organizations
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 19، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_ادمين` | `organizations.base_admin.BaseOrganizationAdmin` | دالة |
| `ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_وسير_ادمين` | `organizations.base_admin.BaseOrganizationUserAdmin` | دالة |
| `ورجانيزاتيونس_أساس_ادمين_أساس_ورجانيزاتيون_ونير_ادمين` | `organizations.base_admin.BaseOrganizationOwnerAdmin` | دالة |
| `ورجانيزاتيونس_أساس_ادمين_أساس_ونير_ينلين` | `organizations.base_admin.BaseOwnerInline` | دالة |
| `ورجانيزاتيونس_ابس_ورجانيزاتيونس_إعداد` | `organizations.apps.OrganizationsConfig` | دالة |
| `ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_هل_ادمين` | `organizations.templatetags.org_tags.is_admin` | دالة |
| `ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_هل_ونير` | `organizations.templatetags.org_tags.is_owner` | دالة |
| `ورجانيزاتيونس_تيمبلاتيتاجس_ورج_تاجس_ورجانيزاتيون_وسيرس` | `organizations.templatetags.org_tags.organization_users` | دالة |
| `ورجانيزاتيونس_ماناجيرس_اكتيف_ورج_ماناجير` | `organizations.managers.ActiveOrgManager` | دالة |
| `ورجانيزاتيونس_ماناجيرس_اكتيف_ورج_ماناجير_جلب_كويريسيت` | `organizations.managers.ActiveOrgManager.get_queryset` | دالة |
| `ورجانيزاتيونس_ماناجيرس_ورج_ماناجير` | `organizations.managers.OrgManager` | دالة |
| `ورجانيزاتيونس_ماناجيرس_ورج_ماناجير_جلب_فور_وسير` | `organizations.managers.OrgManager.get_for_user` | دالة |
| `ورجانيزاتيونس_وتيلس_إنشاء_ورجانيزاتيون` | `organizations.utils.create_organization` | دالة |
| `ورجانيزاتيونس_وتيلس_افتراضي_ورج_موديل` | `organizations.utils.default_org_model` | دالة |
| `ورجانيزاتيونس_وتيلس_اكريت_ورجانيزاتيون` | `organizations.utils.acreate_organization` | دالة |
| `ورجانيزاتيونس_وتيلس_موديل_فيلد_اتر` | `organizations.utils.model_field_attr` | دالة |
| `ورجانيزاتيونس_وتيلس_موديل_فيلد_ناميس` | `organizations.utils.model_field_names` | دالة |
| `ورجانيزاتيونس_يكسيبتيونس_ورجانيزاتيون_ميسماتش` | `organizations.exceptions.OrganizationMismatch` | دالة |
| `ورجانيزاتيونس_يكسيبتيونس_ونيرشيب_ريكويريد` | `organizations.exceptions.OwnershipRequired` | دالة |
