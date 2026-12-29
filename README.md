Last updated: 2026-12-07

# مكتبة hatch_vcs للغة APL

مكتبة hatch_vcs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hatch_vcs`.

## التثبيت

```
عمار مكتبة تحميل hatch_vcs
```

أو من داخل مشروعك:

```apl
استورد hatch_vcs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hatch_vcs`، فلازم تكون متسطبة:

```
pip install hatch-vcs
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 12، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك` | `hatch_vcs.build_hook.VCSBuildHook` | دالة |
| `هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_إعداد_تيمبلات` | `hatch_vcs.build_hook.VCSBuildHook.config_template` | دالة |
| `هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_إعداد_فيرسيون_ملف` | `hatch_vcs.build_hook.VCSBuildHook.config_version_file` | دالة |
| `هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_ينيتياليز` | `hatch_vcs.build_hook.VCSBuildHook.initialize` | دالة |
| `هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك` | `hatch_vcs.version_source.VCSVersionSource` | دالة |
| `هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_جلب_فيرسيون_بيانات` | `hatch_vcs.version_source.VCSVersionSource.get_version_data` | دالة |
| `هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_كونستروكت_سيتوبتولس_سكم_إعداد` | `hatch_vcs.version_source.VCSVersionSource.construct_setuptools_scm_config` | دالة |
| `هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك` | `hatch_vcs.metadata_hook.VCSMetadataHook` | دالة |
| `هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك_حدّث` | `hatch_vcs.metadata_hook.VCSMetadataHook.update` | دالة |
| `هاتش_فكس_هوكس_هاتش_ريجيستير_بويلد_هوك` | `hatch_vcs.hooks.hatch_register_build_hook` | دالة |
| `هاتش_فكس_هوكس_هاتش_ريجيستير_فيرسيون_ساورك` | `hatch_vcs.hooks.hatch_register_version_source` | دالة |
| `هاتش_فكس_هوكس_هاتش_ريجيستير_ميتاداتا_هوك` | `hatch_vcs.hooks.hatch_register_metadata_hook` | دالة |
| `هاتش_فكس_بويلد_هوك_VCS_بويلد_هوك_بلوجين_NAME` | `hatch_vcs.build_hook.VCSBuildHook.PLUGIN_NAME` | ثابت |
| `هاتش_فكس_فيرسيون_ساورك_VCS_فيرسيون_ساورك_بلوجين_NAME` | `hatch_vcs.version_source.VCSVersionSource.PLUGIN_NAME` | ثابت |
| `هاتش_فكس_ميتاداتا_هوك_VCS_ميتاداتا_هوك_بلوجين_NAME` | `hatch_vcs.metadata_hook.VCSMetadataHook.PLUGIN_NAME` | ثابت |
