Last updated: 2026-12-06

# مكتبة fastapi_redis_sdk للغة APL

مكتبة redis_fastapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redis_fastapi`.

## التثبيت

```
عمار مكتبة تحميل fastapi_redis_sdk
```

أو من داخل مشروعك:

```apl
استورد redis_fastapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redis_fastapi`، فلازم تكون متسطبة:

```
pip install fastapi-redis-sdk
```

## الكلمات اللي بتضيفها

**184 عنصراً عربياً** (الدوال: 164، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديس_فاستابي_أنواع_بيدانتيك_موديل_كودير` | `redis_fastapi.types.pydantic_model_coder` | دالة |
| `ريديس_فاستابي_أنواع_جسون_كودير` | `redis_fastapi.types.JsonCoder` | دالة |
| `ريديس_فاستابي_أنواع_جسون_كودير_ديكود` | `redis_fastapi.types.JsonCoder.decode` | دالة |
| `ريديس_فاستابي_أنواع_جسون_كودير_ينكود` | `redis_fastapi.types.JsonCoder.encode` | دالة |
| `ريديس_فاستابي_أنواع_كودير` | `redis_fastapi.types.Coder` | دالة |
| `ريديس_فاستابي_أنواع_كودير_ديكود` | `redis_fastapi.types.Coder.decode` | دالة |
| `ريديس_فاستابي_أنواع_كودير_ينكود` | `redis_fastapi.types.Coder.encode` | دالة |
| `ريديس_فاستابي_أنواع_ينكريبتور` | `redis_fastapi.types.Encryptor` | دالة |
| `ريديس_فاستابي_أنواع_ينكريبتور_ديكريبت` | `redis_fastapi.types.Encryptor.decrypt` | دالة |
| `ريديس_فاستابي_أنواع_ينكريبتور_ينكريبت` | `redis_fastapi.types.Encryptor.encrypt` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس` | `redis_fastapi.config.RedisSettings` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_باتيرن_بريفيكس` | `redis_fastapi.config.RedisSettings.pattern_prefix` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_ادريسيس` | `redis_fastapi.config.RedisSettings.sentinel_addresses` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_كوارجس` | `redis_fastapi.config.RedisSettings.sentinel_kwargs` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_كونيكتيون_كوارجس` | `redis_fastapi.config.RedisSettings.sentinel_connection_kwargs` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_كونيكتيون_كوارجس` | `redis_fastapi.config.RedisSettings.connection_kwargs` | دالة |
| `ريديس_فاستابي_إعداد_ريديس_سيتينجس_موديل_بوست_ينيت` | `redis_fastapi.config.RedisSettings.model_post_init` | دالة |
| `ريديس_فاستابي_تيليميتري_تيميد_سيسيون` | `redis_fastapi.telemetry.timed_session` | دالة |
| `ريديس_فاستابي_تيليميتري_تيميد_معدل_حد` | `redis_fastapi.telemetry.timed_rate_limit` | دالة |
| `ريديس_فاستابي_تيليميتري_تيميد_وبيراتيون` | `redis_fastapi.telemetry.timed_operation` | دالة |
| `ريديس_فاستابي_تيليميتري_ديسابل_تيليميتري` | `redis_fastapi.telemetry.disable_telemetry` | دالة |
| `ريديس_فاستابي_تيليميتري_ذاكرة_مؤقتة_سبان` | `redis_fastapi.telemetry.cache_span` | دالة |
| `ريديس_فاستابي_تيليميتري_راتيليميت_سبان` | `redis_fastapi.telemetry.ratelimit_span` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_اكتب` | `redis_fastapi.telemetry.record_cache_write` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_ريكويست` | `redis_fastapi.telemetry.record_cache_request` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_لاتينسي` | `redis_fastapi.telemetry.record_cache_latency` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_يفيكتيون` | `redis_fastapi.telemetry.record_cache_eviction` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_سيسيون_لاتينسي` | `redis_fastapi.telemetry.record_session_latency` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_سيسيون_وبيراتيون` | `redis_fastapi.telemetry.record_session_operation` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_معدل_حد_ريكويست` | `redis_fastapi.telemetry.record_rate_limit_request` | دالة |
| `ريديس_فاستابي_تيليميتري_ريكورد_معدل_حد_لاتينسي` | `redis_fastapi.telemetry.record_rate_limit_latency` | دالة |
| `ريديس_فاستابي_تيليميتري_سيسيون_سبان` | `redis_fastapi.telemetry.session_span` | دالة |
| `ريديس_فاستابي_تيليميتري_هل_ينابليد` | `redis_fastapi.telemetry.is_enabled` | دالة |
| `ريديس_فاستابي_تيليميتري_ينابل_تيليميتري` | `redis_fastapi.telemetry.enable_telemetry` | دالة |
| `ريديس_فاستابي_ديبس_جلب_اسينك_ريديس` | `redis_fastapi.deps.get_async_redis` | دالة |
| `ريديس_فاستابي_ديبس_جلب_تزامن_ذاكرة_مؤقتة_باكيند` | `redis_fastapi.deps.get_sync_cache_backend` | دالة |
| `ريديس_فاستابي_ديبس_جلب_تزامن_سيسيون_ستور` | `redis_fastapi.deps.get_sync_session_store` | دالة |
| `ريديس_فاستابي_ديبس_جلب_تزامن_معدل_حد_باكيند` | `redis_fastapi.deps.get_sync_rate_limit_backend` | دالة |
| `ريديس_فاستابي_ديبس_جلب_ذاكرة_مؤقتة_باكيند` | `redis_fastapi.deps.get_cache_backend` | دالة |
| `ريديس_فاستابي_ديبس_جلب_سيسيون` | `redis_fastapi.deps.get_session` | دالة |
| `ريديس_فاستابي_ديبس_جلب_سيسيون_حالة` | `redis_fastapi.deps.get_session_state` | دالة |
| `ريديس_فاستابي_ديبس_جلب_سيسيون_ستور` | `redis_fastapi.deps.get_session_store` | دالة |
| `ريديس_فاستابي_ديبس_جلب_معدل_حد_باكيند` | `redis_fastapi.deps.get_rate_limit_backend` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند` | `redis_fastapi.cache_backend.SyncCacheBackend` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_احذف` | `redis_fastapi.cache_backend.SyncCacheBackend.delete` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_احذف_جمّع` | `redis_fastapi.cache_backend.SyncCacheBackend.delete_group` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_جلب` | `redis_fastapi.cache_backend.SyncCacheBackend.get` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_ضبط` | `redis_fastapi.cache_backend.SyncCacheBackend.set` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_يملك` | `redis_fastapi.cache_backend.SyncCacheBackend.has` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند` | `redis_fastapi.cache_backend.CacheBackend` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_احذف` | `redis_fastapi.cache_backend.CacheBackend.delete` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_احذف_جمّع` | `redis_fastapi.cache_backend.CacheBackend.delete_group` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_جلب` | `redis_fastapi.cache_backend.CacheBackend.get` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_ضبط` | `redis_fastapi.cache_backend.CacheBackend.set` | دالة |
| `ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_يملك` | `redis_fastapi.cache_backend.CacheBackend.has` | دالة |
| `ريديس_فاستابي_راتيليميت_أضف_ريديس_معدل_ليميتينج` | `redis_fastapi.ratelimit.add_redis_rate_limiting` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_بروب_ينكريكس_سوبورت` | `redis_fastapi.ratelimit_backend.probe_increx_support` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند` | `redis_fastapi.ratelimit_backend.SyncRateLimitBackend` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_اطّلع` | `redis_fastapi.ratelimit_backend.SyncRateLimitBackend.peek` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_ريسيت` | `redis_fastapi.ratelimit_backend.SyncRateLimitBackend.reset` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_هيت` | `redis_fastapi.ratelimit_backend.SyncRateLimitBackend.hit` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند` | `redis_fastapi.ratelimit_backend.RateLimitBackend` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_اطّلع` | `redis_fastapi.ratelimit_backend.RateLimitBackend.peek` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_ديجراديد_نتيجة` | `redis_fastapi.ratelimit_backend.RateLimitBackend.degraded_result` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_ريسيت` | `redis_fastapi.ratelimit_backend.RateLimitBackend.reset` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_هيت` | `redis_fastapi.ratelimit_backend.RateLimitBackend.hit` | دالة |
| `ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_نتيجة` | `redis_fastapi.ratelimit_backend.RateLimitResult` | دالة |
| `ريديس_فاستابي_راتيليميت_كانوت_يدينتيفي_كلينت` | `redis_fastapi.ratelimit.CannotIdentifyClient` | دالة |
| `ريديس_فاستابي_راتيليميت_معدل_حد` | `redis_fastapi.ratelimit.rate_limit` | دالة |
| `ريديس_فاستابي_راتيليميت_معدل_حد_ميدليوار` | `redis_fastapi.ratelimit.RateLimitMiddleware` | دالة |
| `ريديس_فاستابي_راتيليميت_معدل_حد_يكسيديد` | `redis_fastapi.ratelimit.RateLimitExceeded` | دالة |
| `ريديس_فاستابي_راتيليميت_معدل_حد_يكسيديد_هاندلير` | `redis_fastapi.ratelimit.rate_limit_exceeded_handler` | دالة |
| `ريديس_فاستابي_راتيليميت_يب_يدينتيفير` | `redis_fastapi.ratelimit.ip_identifier` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_بروب_هسيتيكس_سوبورت` | `redis_fastapi.session_backend.probe_hsetex_support` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور` | `redis_fastapi.session_backend.SyncSessionStore` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_دوّر` | `redis_fastapi.session_backend.SyncSessionStore.rotate` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك` | `redis_fastapi.session_backend.SyncSessionStore.revoke` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك_كل` | `redis_fastapi.session_backend.SyncSessionStore.revoke_all` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك_يد` | `redis_fastapi.session_backend.SyncSessionStore.revoke_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريوثينتيكات` | `redis_fastapi.session_backend.SyncSessionStore.reauthenticate` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_سيسيون_يد` | `redis_fastapi.session_backend.SyncSessionStore.session_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_عدد_فور_سوبجيكت` | `redis_fastapi.session_backend.SyncSessionStore.count_for_subject` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_قائمة_فور_سوبجيكت` | `redis_fastapi.session_backend.SyncSessionStore.list_for_subject` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور` | `redis_fastapi.session_backend.RedisSessionStore` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور_سيسيون_مفتاح` | `redis_fastapi.session_backend.RedisSessionStore.session_key` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور_فهرس_مفتاح` | `redis_fastapi.session_backend.RedisSessionStore.index_key` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_حالة` | `redis_fastapi.session_backend.SessionState` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ريكورد` | `redis_fastapi.session_backend.SessionRecord` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور` | `redis_fastapi.session_backend.SessionStore` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_إنشاء` | `redis_fastapi.session_backend.SessionStore.create` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_احذف` | `redis_fastapi.session_backend.SessionStore.delete` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول` | `redis_fastapi.session_backend.SessionStoreProtocol` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_إنشاء` | `redis_fastapi.session_backend.SessionStoreProtocol.create` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_احذف` | `redis_fastapi.session_backend.SessionStoreProtocol.delete` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_تاوتش` | `redis_fastapi.session_backend.SessionStoreProtocol.touch` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_جديد_ريكورد` | `redis_fastapi.session_backend.SessionStoreProtocol.new_record` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_جديد_يد` | `redis_fastapi.session_backend.SessionStoreProtocol.new_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_حمّل` | `redis_fastapi.session_backend.SessionStoreProtocol.load` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_دوّر` | `redis_fastapi.session_backend.SessionStoreProtocol.rotate` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_ريفوك` | `redis_fastapi.session_backend.SessionStoreProtocol.revoke` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_ساف` | `redis_fastapi.session_backend.SessionStoreProtocol.save` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_سيسيون_يد` | `redis_fastapi.session_backend.SessionStoreProtocol.session_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_فهرس` | `redis_fastapi.session_backend.SessionStoreProtocol.index` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_هل_فاليد_يد` | `redis_fastapi.session_backend.SessionStoreProtocol.is_valid_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_تاوتش` | `redis_fastapi.session_backend.SessionStore.touch` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_جديد_ريكورد` | `redis_fastapi.session_backend.SessionStore.new_record` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_جديد_يد` | `redis_fastapi.session_backend.SessionStore.new_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_حمّل` | `redis_fastapi.session_backend.SessionStore.load` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_حمّل_ويث_ستاتوس` | `redis_fastapi.session_backend.SessionStore.load_with_status` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_دوّر` | `redis_fastapi.session_backend.SessionStore.rotate` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ديكود` | `redis_fastapi.session_backend.SessionStore.decode` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك` | `redis_fastapi.session_backend.SessionStore.revoke` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك_كل` | `redis_fastapi.session_backend.SessionStore.revoke_all` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك_يد` | `redis_fastapi.session_backend.SessionStore.revoke_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريوثينتيكات` | `redis_fastapi.session_backend.SessionStore.reauthenticate` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ساف` | `redis_fastapi.session_backend.SessionStore.save` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_سيسيون_اج` | `redis_fastapi.session_backend.SessionStore.session_age` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_سيسيون_يد` | `redis_fastapi.session_backend.SessionStore.session_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_عدد_فور_سوبجيكت` | `redis_fastapi.session_backend.SessionStore.count_for_subject` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_فهرس` | `redis_fastapi.session_backend.SessionStore.index` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_قائمة_فور_سوبجيكت` | `redis_fastapi.session_backend.SessionStore.list_for_subject` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_هل_فاليد_يد` | `redis_fastapi.session_backend.SessionStore.is_valid_id` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ينكود` | `redis_fastapi.session_backend.SessionStore.encode` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_معلومات` | `redis_fastapi.session_backend.SessionInfo` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_سيسيون_ميتاداتا` | `redis_fastapi.session_backend.SessionMetadata` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_لوديد_سيسيون` | `redis_fastapi.session_backend.LoadedSession` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_موعد_نهائي` | `redis_fastapi.session_backend.Deadline` | دالة |
| `ريديس_فاستابي_سيسيون_باكيند_يسويد_اجو` | `redis_fastapi.session_backend.issued_ago` | دالة |
| `ريديس_فاستابي_سيسيونس_أضف_ريديس_سيسيونس` | `redis_fastapi.sessions.add_redis_sessions` | دالة |
| `ريديس_فاستابي_سيسيونس_اوتكوم` | `redis_fastapi.sessions.Outcome` | دالة |
| `ريديس_فاستابي_سيسيونس_بويلد_كوكي` | `redis_fastapi.sessions.build_cookie` | دالة |
| `ريديس_فاستابي_سيسيونس_تشالينج_هيديرس` | `redis_fastapi.sessions.challenge_headers` | دالة |
| `ريديس_فاستابي_سيسيونس_ديسيد_اوتكوم` | `redis_fastapi.sessions.decide_outcome` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون` | `redis_fastapi.sessions.Session` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_اسحب` | `redis_fastapi.sessions.Session.pop` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_اسحب_عنصراً` | `redis_fastapi.sessions.Session.popitem` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_امسح` | `redis_fastapi.sessions.Session.clear` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_جلب` | `redis_fastapi.sessions.Session.get` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_حالة_من` | `redis_fastapi.sessions.session_state_of` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_حدّث` | `redis_fastapi.sessions.Session.update` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_راو` | `redis_fastapi.sessions.Session.raw` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_ريجيكتيد_هاندلير` | `redis_fastapi.sessions.session_rejected_handler` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_ضبط_افتراضي` | `redis_fastapi.sessions.Session.setdefault` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_عناصر` | `redis_fastapi.sessions.Session.items` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_قيم` | `redis_fastapi.sessions.Session.values` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_مارك_اكسيسيد` | `redis_fastapi.sessions.Session.mark_accessed` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_مارك_موديفيد` | `redis_fastapi.sessions.Session.mark_modified` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_مفاتيح` | `redis_fastapi.sessions.Session.keys` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_من` | `redis_fastapi.sessions.session_of` | دالة |
| `ريديس_فاستابي_سيسيونس_سيسيون_ميدليوار` | `redis_fastapi.sessions.SessionMiddleware` | دالة |
| `ريديس_فاستابي_سيسيونس_فاليد_سيسيون` | `redis_fastapi.sessions.valid_session` | دالة |
| `ريديس_فاستابي_سيسيونس_كوكي_سبيك` | `redis_fastapi.sessions.CookieSpec` | دالة |
| `ريديس_فاستابي_سيسيونس_كوكي_سبيك_كليريد` | `redis_fastapi.sessions.CookieSpec.cleared` | دالة |
| `ريديس_فاستابي_ليفيسبان_ريديس_ليفيسبان` | `redis_fastapi.lifespan.redis_lifespan` | دالة |
| `ريديس_فاستابي_معدل_بارس_معدل` | `redis_fastapi.rate.parse_rate` | دالة |
| `ريديس_فاستابي_معدل_معدل` | `redis_fastapi.rate.Rate` | دالة |
| `ريديس_فاستابي_معدل_معدل_بير_ثانية` | `redis_fastapi.rate.Rate.per_second` | دالة |
| `ريديس_فاستابي_معدل_معدل_بير_دقيقة` | `redis_fastapi.rate.Rate.per_minute` | دالة |
| `ريديس_فاستابي_معدل_معدل_بير_ساعة` | `redis_fastapi.rate.Rate.per_hour` | دالة |
| `ريديس_فاستابي_معدل_معدل_بير_يوم` | `redis_fastapi.rate.Rate.per_day` | دالة |
| `ريديس_فاستابي_يكسيبتيونس_سيسيون_خطأ` | `redis_fastapi.exceptions.SessionError` | دالة |
| `ريديس_فاستابي_يكسيبتيونس_سيسيون_ريجيكتيد` | `redis_fastapi.exceptions.SessionRejected` | دالة |
| `ريديس_فاستابي_يكسيبتيونس_سيسيون_ستور_خطأ` | `redis_fastapi.exceptions.SessionStoreError` | دالة |
| `ريديس_فاستابي_يكسيبتيونس_سيسيون_كونفيجوراتيون_خطأ` | `redis_fastapi.exceptions.SessionConfigurationError` | دالة |
| `ريديس_فاستابي_إعداد_CACHE_ROUTE_SCOPE_KEY` | `redis_fastapi.config.CACHE_ROUTE_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_إعداد_CACHE_ستاتوس_هيدير` | `redis_fastapi.config.CACHE_STATUS_HEADER` | ثابت |
| `ريديس_فاستابي_إعداد_CACHE_سوبريس_VARY_SCOPE_KEY` | `redis_fastapi.config.CACHE_SUPPRESS_VARY_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_إعداد_LIB_NAME` | `redis_fastapi.config.LIB_NAME` | ثابت |
| `ريديس_فاستابي_إعداد_LIB_فيرسيون` | `redis_fastapi.config.LIB_VERSION` | ثابت |
| `ريديس_فاستابي_إعداد_افتراضي_سينتينيل_PORT` | `redis_fastapi.config.DEFAULT_SENTINEL_PORT` | ثابت |
| `ريديس_فاستابي_إعداد_سيسيون_GATED_SCOPE_KEY` | `redis_fastapi.config.SESSION_GATED_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_إعداد_سيسيون_NO_STORE_SCOPE_KEY` | `redis_fastapi.config.SESSION_NO_STORE_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_تيليميتري_METER_NAME` | `redis_fastapi.telemetry.METER_NAME` | ثابت |
| `ريديس_فاستابي_تيليميتري_تراسير_NAME` | `redis_fastapi.telemetry.TRACER_NAME` | ثابت |
| `ريديس_فاستابي_ديبس_TYPE_تشيكينج` | `redis_fastapi.deps.TYPE_CHECKING` | ثابت |
| `ريديس_فاستابي_سيسيون_باكيند_FIELD_DATA` | `redis_fastapi.session_backend.FIELD_DATA` | ثابت |
| `ريديس_فاستابي_سيسيونس_CACHE_ROUTE_SCOPE_KEY` | `redis_fastapi.sessions.CACHE_ROUTE_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_سيسيونس_CACHE_سوبريس_VARY_SCOPE_KEY` | `redis_fastapi.sessions.CACHE_SUPPRESS_VARY_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_سيسيونس_HTTP_401_وناوثوريزيد` | `redis_fastapi.sessions.HTTP_401_UNAUTHORIZED` | ثابت |
| `ريديس_فاستابي_سيسيونس_SCOPE_KEY` | `redis_fastapi.sessions.SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_سيسيونس_STATE_SCOPE_KEY` | `redis_fastapi.sessions.STATE_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_سيسيونس_سيسيون_GATED_SCOPE_KEY` | `redis_fastapi.sessions.SESSION_GATED_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_سيسيونس_سيسيون_NO_STORE_SCOPE_KEY` | `redis_fastapi.sessions.SESSION_NO_STORE_SCOPE_KEY` | ثابت |
| `ريديس_فاستابي_يكسيبتيونس_TYPE_تشيكينج` | `redis_fastapi.exceptions.TYPE_CHECKING` | ثابت |
