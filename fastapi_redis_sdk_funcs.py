"""مولّد تلقائياً — مكتبة fastapi_redis_sdk لـ APL.

مكتبة redis_fastapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_fastapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_REDIS_SDK_FUNCS = {
    "ريديس_فاستابي_أنواع_بيدانتيك_موديل_كودير": "redis_fastapi.types.pydantic_model_coder",
    "ريديس_فاستابي_أنواع_جسون_كودير": "redis_fastapi.types.JsonCoder",
    "ريديس_فاستابي_أنواع_جسون_كودير_ديكود": "redis_fastapi.types.JsonCoder.decode",
    "ريديس_فاستابي_أنواع_جسون_كودير_ينكود": "redis_fastapi.types.JsonCoder.encode",
    "ريديس_فاستابي_أنواع_كودير": "redis_fastapi.types.Coder",
    "ريديس_فاستابي_أنواع_كودير_ديكود": "redis_fastapi.types.Coder.decode",
    "ريديس_فاستابي_أنواع_كودير_ينكود": "redis_fastapi.types.Coder.encode",
    "ريديس_فاستابي_أنواع_ينكريبتور": "redis_fastapi.types.Encryptor",
    "ريديس_فاستابي_أنواع_ينكريبتور_ديكريبت": "redis_fastapi.types.Encryptor.decrypt",
    "ريديس_فاستابي_أنواع_ينكريبتور_ينكريبت": "redis_fastapi.types.Encryptor.encrypt",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس": "redis_fastapi.config.RedisSettings",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_باتيرن_بريفيكس": "redis_fastapi.config.RedisSettings.pattern_prefix",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_ادريسيس": "redis_fastapi.config.RedisSettings.sentinel_addresses",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_كوارجس": "redis_fastapi.config.RedisSettings.sentinel_kwargs",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_سينتينيل_كونيكتيون_كوارجس": "redis_fastapi.config.RedisSettings.sentinel_connection_kwargs",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_كونيكتيون_كوارجس": "redis_fastapi.config.RedisSettings.connection_kwargs",
    "ريديس_فاستابي_إعداد_ريديس_سيتينجس_موديل_بوست_ينيت": "redis_fastapi.config.RedisSettings.model_post_init",
    "ريديس_فاستابي_تيليميتري_تيميد_سيسيون": "redis_fastapi.telemetry.timed_session",
    "ريديس_فاستابي_تيليميتري_تيميد_معدل_حد": "redis_fastapi.telemetry.timed_rate_limit",
    "ريديس_فاستابي_تيليميتري_تيميد_وبيراتيون": "redis_fastapi.telemetry.timed_operation",
    "ريديس_فاستابي_تيليميتري_ديسابل_تيليميتري": "redis_fastapi.telemetry.disable_telemetry",
    "ريديس_فاستابي_تيليميتري_ذاكرة_مؤقتة_سبان": "redis_fastapi.telemetry.cache_span",
    "ريديس_فاستابي_تيليميتري_راتيليميت_سبان": "redis_fastapi.telemetry.ratelimit_span",
    "ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_اكتب": "redis_fastapi.telemetry.record_cache_write",
    "ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_ريكويست": "redis_fastapi.telemetry.record_cache_request",
    "ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_لاتينسي": "redis_fastapi.telemetry.record_cache_latency",
    "ريديس_فاستابي_تيليميتري_ريكورد_ذاكرة_مؤقتة_يفيكتيون": "redis_fastapi.telemetry.record_cache_eviction",
    "ريديس_فاستابي_تيليميتري_ريكورد_سيسيون_لاتينسي": "redis_fastapi.telemetry.record_session_latency",
    "ريديس_فاستابي_تيليميتري_ريكورد_سيسيون_وبيراتيون": "redis_fastapi.telemetry.record_session_operation",
    "ريديس_فاستابي_تيليميتري_ريكورد_معدل_حد_ريكويست": "redis_fastapi.telemetry.record_rate_limit_request",
    "ريديس_فاستابي_تيليميتري_ريكورد_معدل_حد_لاتينسي": "redis_fastapi.telemetry.record_rate_limit_latency",
    "ريديس_فاستابي_تيليميتري_سيسيون_سبان": "redis_fastapi.telemetry.session_span",
    "ريديس_فاستابي_تيليميتري_هل_ينابليد": "redis_fastapi.telemetry.is_enabled",
    "ريديس_فاستابي_تيليميتري_ينابل_تيليميتري": "redis_fastapi.telemetry.enable_telemetry",
    "ريديس_فاستابي_ديبس_جلب_اسينك_ريديس": "redis_fastapi.deps.get_async_redis",
    "ريديس_فاستابي_ديبس_جلب_تزامن_ذاكرة_مؤقتة_باكيند": "redis_fastapi.deps.get_sync_cache_backend",
    "ريديس_فاستابي_ديبس_جلب_تزامن_سيسيون_ستور": "redis_fastapi.deps.get_sync_session_store",
    "ريديس_فاستابي_ديبس_جلب_تزامن_معدل_حد_باكيند": "redis_fastapi.deps.get_sync_rate_limit_backend",
    "ريديس_فاستابي_ديبس_جلب_ذاكرة_مؤقتة_باكيند": "redis_fastapi.deps.get_cache_backend",
    "ريديس_فاستابي_ديبس_جلب_سيسيون": "redis_fastapi.deps.get_session",
    "ريديس_فاستابي_ديبس_جلب_سيسيون_حالة": "redis_fastapi.deps.get_session_state",
    "ريديس_فاستابي_ديبس_جلب_سيسيون_ستور": "redis_fastapi.deps.get_session_store",
    "ريديس_فاستابي_ديبس_جلب_معدل_حد_باكيند": "redis_fastapi.deps.get_rate_limit_backend",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند": "redis_fastapi.cache_backend.SyncCacheBackend",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_احذف": "redis_fastapi.cache_backend.SyncCacheBackend.delete",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_احذف_جمّع": "redis_fastapi.cache_backend.SyncCacheBackend.delete_group",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_جلب": "redis_fastapi.cache_backend.SyncCacheBackend.get",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_ضبط": "redis_fastapi.cache_backend.SyncCacheBackend.set",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_تزامن_ذاكرة_مؤقتة_باكيند_يملك": "redis_fastapi.cache_backend.SyncCacheBackend.has",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند": "redis_fastapi.cache_backend.CacheBackend",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_احذف": "redis_fastapi.cache_backend.CacheBackend.delete",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_احذف_جمّع": "redis_fastapi.cache_backend.CacheBackend.delete_group",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_جلب": "redis_fastapi.cache_backend.CacheBackend.get",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_ضبط": "redis_fastapi.cache_backend.CacheBackend.set",
    "ريديس_فاستابي_ذاكرة_مؤقتة_باكيند_ذاكرة_مؤقتة_باكيند_يملك": "redis_fastapi.cache_backend.CacheBackend.has",
    "ريديس_فاستابي_راتيليميت_أضف_ريديس_معدل_ليميتينج": "redis_fastapi.ratelimit.add_redis_rate_limiting",
    "ريديس_فاستابي_راتيليميت_باكيند_بروب_ينكريكس_سوبورت": "redis_fastapi.ratelimit_backend.probe_increx_support",
    "ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند": "redis_fastapi.ratelimit_backend.SyncRateLimitBackend",
    "ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_اطّلع": "redis_fastapi.ratelimit_backend.SyncRateLimitBackend.peek",
    "ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_ريسيت": "redis_fastapi.ratelimit_backend.SyncRateLimitBackend.reset",
    "ريديس_فاستابي_راتيليميت_باكيند_تزامن_معدل_حد_باكيند_هيت": "redis_fastapi.ratelimit_backend.SyncRateLimitBackend.hit",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند": "redis_fastapi.ratelimit_backend.RateLimitBackend",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_اطّلع": "redis_fastapi.ratelimit_backend.RateLimitBackend.peek",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_ديجراديد_نتيجة": "redis_fastapi.ratelimit_backend.RateLimitBackend.degraded_result",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_ريسيت": "redis_fastapi.ratelimit_backend.RateLimitBackend.reset",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_باكيند_هيت": "redis_fastapi.ratelimit_backend.RateLimitBackend.hit",
    "ريديس_فاستابي_راتيليميت_باكيند_معدل_حد_نتيجة": "redis_fastapi.ratelimit_backend.RateLimitResult",
    "ريديس_فاستابي_راتيليميت_كانوت_يدينتيفي_كلينت": "redis_fastapi.ratelimit.CannotIdentifyClient",
    "ريديس_فاستابي_راتيليميت_معدل_حد": "redis_fastapi.ratelimit.rate_limit",
    "ريديس_فاستابي_راتيليميت_معدل_حد_ميدليوار": "redis_fastapi.ratelimit.RateLimitMiddleware",
    "ريديس_فاستابي_راتيليميت_معدل_حد_يكسيديد": "redis_fastapi.ratelimit.RateLimitExceeded",
    "ريديس_فاستابي_راتيليميت_معدل_حد_يكسيديد_هاندلير": "redis_fastapi.ratelimit.rate_limit_exceeded_handler",
    "ريديس_فاستابي_راتيليميت_يب_يدينتيفير": "redis_fastapi.ratelimit.ip_identifier",
    "ريديس_فاستابي_سيسيون_باكيند_بروب_هسيتيكس_سوبورت": "redis_fastapi.session_backend.probe_hsetex_support",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور": "redis_fastapi.session_backend.SyncSessionStore",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_دوّر": "redis_fastapi.session_backend.SyncSessionStore.rotate",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك": "redis_fastapi.session_backend.SyncSessionStore.revoke",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك_كل": "redis_fastapi.session_backend.SyncSessionStore.revoke_all",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريفوك_يد": "redis_fastapi.session_backend.SyncSessionStore.revoke_id",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_ريوثينتيكات": "redis_fastapi.session_backend.SyncSessionStore.reauthenticate",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_سيسيون_يد": "redis_fastapi.session_backend.SyncSessionStore.session_id",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_عدد_فور_سوبجيكت": "redis_fastapi.session_backend.SyncSessionStore.count_for_subject",
    "ريديس_فاستابي_سيسيون_باكيند_تزامن_سيسيون_ستور_قائمة_فور_سوبجيكت": "redis_fastapi.session_backend.SyncSessionStore.list_for_subject",
    "ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور": "redis_fastapi.session_backend.RedisSessionStore",
    "ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور_سيسيون_مفتاح": "redis_fastapi.session_backend.RedisSessionStore.session_key",
    "ريديس_فاستابي_سيسيون_باكيند_ريديس_سيسيون_ستور_فهرس_مفتاح": "redis_fastapi.session_backend.RedisSessionStore.index_key",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_حالة": "redis_fastapi.session_backend.SessionState",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ريكورد": "redis_fastapi.session_backend.SessionRecord",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور": "redis_fastapi.session_backend.SessionStore",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_إنشاء": "redis_fastapi.session_backend.SessionStore.create",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_احذف": "redis_fastapi.session_backend.SessionStore.delete",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول": "redis_fastapi.session_backend.SessionStoreProtocol",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_إنشاء": "redis_fastapi.session_backend.SessionStoreProtocol.create",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_احذف": "redis_fastapi.session_backend.SessionStoreProtocol.delete",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_تاوتش": "redis_fastapi.session_backend.SessionStoreProtocol.touch",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_جديد_ريكورد": "redis_fastapi.session_backend.SessionStoreProtocol.new_record",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_جديد_يد": "redis_fastapi.session_backend.SessionStoreProtocol.new_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_حمّل": "redis_fastapi.session_backend.SessionStoreProtocol.load",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_دوّر": "redis_fastapi.session_backend.SessionStoreProtocol.rotate",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_ريفوك": "redis_fastapi.session_backend.SessionStoreProtocol.revoke",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_ساف": "redis_fastapi.session_backend.SessionStoreProtocol.save",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_سيسيون_يد": "redis_fastapi.session_backend.SessionStoreProtocol.session_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_فهرس": "redis_fastapi.session_backend.SessionStoreProtocol.index",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_بروتوكول_هل_فاليد_يد": "redis_fastapi.session_backend.SessionStoreProtocol.is_valid_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_تاوتش": "redis_fastapi.session_backend.SessionStore.touch",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_جديد_ريكورد": "redis_fastapi.session_backend.SessionStore.new_record",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_جديد_يد": "redis_fastapi.session_backend.SessionStore.new_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_حمّل": "redis_fastapi.session_backend.SessionStore.load",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_حمّل_ويث_ستاتوس": "redis_fastapi.session_backend.SessionStore.load_with_status",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_دوّر": "redis_fastapi.session_backend.SessionStore.rotate",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ديكود": "redis_fastapi.session_backend.SessionStore.decode",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك": "redis_fastapi.session_backend.SessionStore.revoke",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك_كل": "redis_fastapi.session_backend.SessionStore.revoke_all",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريفوك_يد": "redis_fastapi.session_backend.SessionStore.revoke_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ريوثينتيكات": "redis_fastapi.session_backend.SessionStore.reauthenticate",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ساف": "redis_fastapi.session_backend.SessionStore.save",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_سيسيون_اج": "redis_fastapi.session_backend.SessionStore.session_age",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_سيسيون_يد": "redis_fastapi.session_backend.SessionStore.session_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_عدد_فور_سوبجيكت": "redis_fastapi.session_backend.SessionStore.count_for_subject",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_فهرس": "redis_fastapi.session_backend.SessionStore.index",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_قائمة_فور_سوبجيكت": "redis_fastapi.session_backend.SessionStore.list_for_subject",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_هل_فاليد_يد": "redis_fastapi.session_backend.SessionStore.is_valid_id",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ستور_ينكود": "redis_fastapi.session_backend.SessionStore.encode",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_معلومات": "redis_fastapi.session_backend.SessionInfo",
    "ريديس_فاستابي_سيسيون_باكيند_سيسيون_ميتاداتا": "redis_fastapi.session_backend.SessionMetadata",
    "ريديس_فاستابي_سيسيون_باكيند_لوديد_سيسيون": "redis_fastapi.session_backend.LoadedSession",
    "ريديس_فاستابي_سيسيون_باكيند_موعد_نهائي": "redis_fastapi.session_backend.Deadline",
    "ريديس_فاستابي_سيسيون_باكيند_يسويد_اجو": "redis_fastapi.session_backend.issued_ago",
    "ريديس_فاستابي_سيسيونس_أضف_ريديس_سيسيونس": "redis_fastapi.sessions.add_redis_sessions",
    "ريديس_فاستابي_سيسيونس_اوتكوم": "redis_fastapi.sessions.Outcome",
    "ريديس_فاستابي_سيسيونس_بويلد_كوكي": "redis_fastapi.sessions.build_cookie",
    "ريديس_فاستابي_سيسيونس_تشالينج_هيديرس": "redis_fastapi.sessions.challenge_headers",
    "ريديس_فاستابي_سيسيونس_ديسيد_اوتكوم": "redis_fastapi.sessions.decide_outcome",
    "ريديس_فاستابي_سيسيونس_سيسيون": "redis_fastapi.sessions.Session",
    "ريديس_فاستابي_سيسيونس_سيسيون_اسحب": "redis_fastapi.sessions.Session.pop",
    "ريديس_فاستابي_سيسيونس_سيسيون_اسحب_عنصراً": "redis_fastapi.sessions.Session.popitem",
    "ريديس_فاستابي_سيسيونس_سيسيون_امسح": "redis_fastapi.sessions.Session.clear",
    "ريديس_فاستابي_سيسيونس_سيسيون_جلب": "redis_fastapi.sessions.Session.get",
    "ريديس_فاستابي_سيسيونس_سيسيون_حالة_من": "redis_fastapi.sessions.session_state_of",
    "ريديس_فاستابي_سيسيونس_سيسيون_حدّث": "redis_fastapi.sessions.Session.update",
    "ريديس_فاستابي_سيسيونس_سيسيون_راو": "redis_fastapi.sessions.Session.raw",
    "ريديس_فاستابي_سيسيونس_سيسيون_ريجيكتيد_هاندلير": "redis_fastapi.sessions.session_rejected_handler",
    "ريديس_فاستابي_سيسيونس_سيسيون_ضبط_افتراضي": "redis_fastapi.sessions.Session.setdefault",
    "ريديس_فاستابي_سيسيونس_سيسيون_عناصر": "redis_fastapi.sessions.Session.items",
    "ريديس_فاستابي_سيسيونس_سيسيون_قيم": "redis_fastapi.sessions.Session.values",
    "ريديس_فاستابي_سيسيونس_سيسيون_مارك_اكسيسيد": "redis_fastapi.sessions.Session.mark_accessed",
    "ريديس_فاستابي_سيسيونس_سيسيون_مارك_موديفيد": "redis_fastapi.sessions.Session.mark_modified",
    "ريديس_فاستابي_سيسيونس_سيسيون_مفاتيح": "redis_fastapi.sessions.Session.keys",
    "ريديس_فاستابي_سيسيونس_سيسيون_من": "redis_fastapi.sessions.session_of",
    "ريديس_فاستابي_سيسيونس_سيسيون_ميدليوار": "redis_fastapi.sessions.SessionMiddleware",
    "ريديس_فاستابي_سيسيونس_فاليد_سيسيون": "redis_fastapi.sessions.valid_session",
    "ريديس_فاستابي_سيسيونس_كوكي_سبيك": "redis_fastapi.sessions.CookieSpec",
    "ريديس_فاستابي_سيسيونس_كوكي_سبيك_كليريد": "redis_fastapi.sessions.CookieSpec.cleared",
    "ريديس_فاستابي_ليفيسبان_ريديس_ليفيسبان": "redis_fastapi.lifespan.redis_lifespan",
    "ريديس_فاستابي_معدل_بارس_معدل": "redis_fastapi.rate.parse_rate",
    "ريديس_فاستابي_معدل_معدل": "redis_fastapi.rate.Rate",
    "ريديس_فاستابي_معدل_معدل_بير_ثانية": "redis_fastapi.rate.Rate.per_second",
    "ريديس_فاستابي_معدل_معدل_بير_دقيقة": "redis_fastapi.rate.Rate.per_minute",
    "ريديس_فاستابي_معدل_معدل_بير_ساعة": "redis_fastapi.rate.Rate.per_hour",
    "ريديس_فاستابي_معدل_معدل_بير_يوم": "redis_fastapi.rate.Rate.per_day",
    "ريديس_فاستابي_يكسيبتيونس_سيسيون_خطأ": "redis_fastapi.exceptions.SessionError",
    "ريديس_فاستابي_يكسيبتيونس_سيسيون_ريجيكتيد": "redis_fastapi.exceptions.SessionRejected",
    "ريديس_فاستابي_يكسيبتيونس_سيسيون_ستور_خطأ": "redis_fastapi.exceptions.SessionStoreError",
    "ريديس_فاستابي_يكسيبتيونس_سيسيون_كونفيجوراتيون_خطأ": "redis_fastapi.exceptions.SessionConfigurationError",
}

FASTAPI_REDIS_SDK_CONSTS = {
    "ريديس_فاستابي_إعداد_CACHE_ROUTE_SCOPE_KEY": "redis_fastapi.config.CACHE_ROUTE_SCOPE_KEY",
    "ريديس_فاستابي_إعداد_CACHE_ستاتوس_هيدير": "redis_fastapi.config.CACHE_STATUS_HEADER",
    "ريديس_فاستابي_إعداد_CACHE_سوبريس_VARY_SCOPE_KEY": "redis_fastapi.config.CACHE_SUPPRESS_VARY_SCOPE_KEY",
    "ريديس_فاستابي_إعداد_LIB_NAME": "redis_fastapi.config.LIB_NAME",
    "ريديس_فاستابي_إعداد_LIB_فيرسيون": "redis_fastapi.config.LIB_VERSION",
    "ريديس_فاستابي_إعداد_افتراضي_سينتينيل_PORT": "redis_fastapi.config.DEFAULT_SENTINEL_PORT",
    "ريديس_فاستابي_إعداد_سيسيون_GATED_SCOPE_KEY": "redis_fastapi.config.SESSION_GATED_SCOPE_KEY",
    "ريديس_فاستابي_إعداد_سيسيون_NO_STORE_SCOPE_KEY": "redis_fastapi.config.SESSION_NO_STORE_SCOPE_KEY",
    "ريديس_فاستابي_تيليميتري_METER_NAME": "redis_fastapi.telemetry.METER_NAME",
    "ريديس_فاستابي_تيليميتري_تراسير_NAME": "redis_fastapi.telemetry.TRACER_NAME",
    "ريديس_فاستابي_ديبس_TYPE_تشيكينج": "redis_fastapi.deps.TYPE_CHECKING",
    "ريديس_فاستابي_سيسيون_باكيند_FIELD_DATA": "redis_fastapi.session_backend.FIELD_DATA",
    "ريديس_فاستابي_سيسيونس_CACHE_ROUTE_SCOPE_KEY": "redis_fastapi.sessions.CACHE_ROUTE_SCOPE_KEY",
    "ريديس_فاستابي_سيسيونس_CACHE_سوبريس_VARY_SCOPE_KEY": "redis_fastapi.sessions.CACHE_SUPPRESS_VARY_SCOPE_KEY",
    "ريديس_فاستابي_سيسيونس_HTTP_401_وناوثوريزيد": "redis_fastapi.sessions.HTTP_401_UNAUTHORIZED",
    "ريديس_فاستابي_سيسيونس_SCOPE_KEY": "redis_fastapi.sessions.SCOPE_KEY",
    "ريديس_فاستابي_سيسيونس_STATE_SCOPE_KEY": "redis_fastapi.sessions.STATE_SCOPE_KEY",
    "ريديس_فاستابي_سيسيونس_سيسيون_GATED_SCOPE_KEY": "redis_fastapi.sessions.SESSION_GATED_SCOPE_KEY",
    "ريديس_فاستابي_سيسيونس_سيسيون_NO_STORE_SCOPE_KEY": "redis_fastapi.sessions.SESSION_NO_STORE_SCOPE_KEY",
    "ريديس_فاستابي_يكسيبتيونس_TYPE_تشيكينج": "redis_fastapi.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['redis_fastapi', 'redis_fastapi.cache', 'redis_fastapi.cache_backend', 'redis_fastapi.config', 'redis_fastapi.deps', 'redis_fastapi.exceptions', 'redis_fastapi.lifespan', 'redis_fastapi.rate', 'redis_fastapi.ratelimit', 'redis_fastapi.ratelimit_backend', 'redis_fastapi.session_backend', 'redis_fastapi.sessions', 'redis_fastapi.telemetry', 'redis_fastapi.types']
IMPORT_CHECK = r"(?<![\w.])(?:redis_fastapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_REDIS_SDK_HELP = [
    "# fastapi_redis_sdk - مكتبة redis_fastapi للغة APL",
]

_FASTAPI_REDIS_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_redis_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_REDIS_SDK_CONSTS:
        return FASTAPI_REDIS_SDK_CONSTS[word]
    if word in FASTAPI_REDIS_SDK_FUNCS:
        return FASTAPI_REDIS_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_REDIS_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_REDIS_SDK_TOKEN.sub(_fastapi_redis_sdk_replace, text)
