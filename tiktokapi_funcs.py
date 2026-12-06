"""مولّد تلقائياً — مكتبة tiktokapi لـ APL.

مكتبة TikTokApi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية TikTokApi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIKTOKAPI_FUNCS = {
    "تيك_توك_ابي_ابي_بليليست_بليليست": "TikTokApi.api.playlist.Playlist",
    "تيك_توك_ابي_ابي_بليليست_بليليست_فيديوس": "TikTokApi.api.playlist.Playlist.videos",
    "تيك_توك_ابي_ابي_بليليست_بليليست_معلومات": "TikTokApi.api.playlist.Playlist.info",
    "تيك_توك_ابي_ابي_تريندينج_تريندينج": "TikTokApi.api.trending.Trending",
    "تيك_توك_ابي_ابي_تريندينج_تريندينج_فيديوس": "TikTokApi.api.trending.Trending.videos",
    "تيك_توك_ابي_ابي_ساوند_ساوند": "TikTokApi.api.sound.Sound",
    "تيك_توك_ابي_ابي_ساوند_ساوند_فيديوس": "TikTokApi.api.sound.Sound.videos",
    "تيك_توك_ابي_ابي_ساوند_ساوند_معلومات": "TikTokApi.api.sound.Sound.info",
    "تيك_توك_ابي_ابي_سيرتش_سيرتش": "TikTokApi.api.search.Search",
    "تيك_توك_ابي_ابي_سيرتش_سيرتش_سيرتش_نوع": "TikTokApi.api.search.Search.search_type",
    "تيك_توك_ابي_ابي_سيرتش_سيرتش_وسيرس": "TikTokApi.api.search.Search.users",
    "تيك_توك_ابي_ابي_فيديو_فيديو": "TikTokApi.api.video.Video",
    "تيك_توك_ابي_ابي_فيديو_فيديو_بايتات": "TikTokApi.api.video.Video.bytes",
    "تيك_توك_ابي_ابي_فيديو_فيديو_ريلاتيد_فيديوس": "TikTokApi.api.video.Video.related_videos",
    "تيك_توك_ابي_ابي_فيديو_فيديو_كومينتس": "TikTokApi.api.video.Video.comments",
    "تيك_توك_ابي_ابي_فيديو_فيديو_معلومات": "TikTokApi.api.video.Video.info",
    "تيك_توك_ابي_ابي_كومينت_كومينت": "TikTokApi.api.comment.Comment",
    "تيك_توك_ابي_ابي_كومينت_كومينت_ريبليس": "TikTokApi.api.comment.Comment.replies",
    "تيك_توك_ابي_ابي_هاشتاج_هاشتاج": "TikTokApi.api.hashtag.Hashtag",
    "تيك_توك_ابي_ابي_هاشتاج_هاشتاج_فيديوس": "TikTokApi.api.hashtag.Hashtag.videos",
    "تيك_توك_ابي_ابي_هاشتاج_هاشتاج_معلومات": "TikTokApi.api.hashtag.Hashtag.info",
    "تيك_توك_ابي_ابي_وسير_وسير": "TikTokApi.api.user.User",
    "تيك_توك_ابي_ابي_وسير_وسير_بليليستس": "TikTokApi.api.user.User.playlists",
    "تيك_توك_ابي_ابي_وسير_وسير_فيديوس": "TikTokApi.api.user.User.videos",
    "تيك_توك_ابي_ابي_وسير_وسير_ليكيد": "TikTokApi.api.user.User.liked",
    "تيك_توك_ابي_ابي_وسير_وسير_معلومات": "TikTokApi.api.user.User.info",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي": "TikTokApi.tiktok.TikTokApi",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_أغلق_سيسيونس": "TikTokApi.tiktok.TikTokApi.close_sessions",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_إنشاء_سيسيونس": "TikTokApi.tiktok.TikTokApi.create_sessions",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_إيقاف_بليوريغت": "TikTokApi.tiktok.TikTokApi.stop_playwright",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_جلب_ريساورك_إحصاءات": "TikTokApi.tiktok.TikTokApi.get_resource_stats",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_جلب_سيسيون_كوكيس": "TikTokApi.tiktok.TikTokApi.get_session_cookies",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_جلب_سيسيون_كونتينت": "TikTokApi.tiktok.TikTokApi.get_session_content",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_جينيرات_جس_فيتش": "TikTokApi.tiktok.TikTokApi.generate_js_fetch",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_جينيرات_كس_بوجوس": "TikTokApi.tiktok.TikTokApi.generate_x_bogus",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_سيجن_ورل": "TikTokApi.tiktok.TikTokApi.sign_url",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_شغّل_فيتش_سكريبت": "TikTokApi.tiktok.TikTokApi.run_fetch_script",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_ضبط_سيسيون_كوكيس": "TikTokApi.tiktok.TikTokApi.set_session_cookies",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_ماك_ريكويست": "TikTokApi.tiktok.TikTokApi.make_request",
    "تيك_توك_ابي_تيكتوك_تيك_توك_ابي_هيلث_تشيك": "TikTokApi.tiktok.TikTokApi.health_check",
    "تيك_توك_ابي_تيكتوك_تيك_توك_بليوريغت_سيسيون": "TikTokApi.tiktok.TikTokPlaywrightSession",
    "تيك_توك_ابي_ستيلث_ستيلث_ستيلث_إعداد": "TikTokApi.stealth.stealth.StealthConfig",
    "تيك_توك_ابي_ستيلث_ستيلث_ستيلث_اسينك": "TikTokApi.stealth.stealth.stealth_async",
    "تيك_توك_ابي_هيلبيرس_ريكويستس_كوكي_إلى_بليوريغت_كوكي": "TikTokApi.helpers.requests_cookie_to_playwright_cookie",
    "تيك_توك_ابي_هيلبيرس_عشوائي_تشويك": "TikTokApi.helpers.random_choice",
    "تيك_توك_ابي_هيلبيرس_يكستراكت_فيديو_يد_فروم_ورل": "TikTokApi.helpers.extract_video_id_from_url",
    "تيك_توك_ابي_يكسيبتيونس_تيك_توك_استثناء": "TikTokApi.exceptions.TikTokException",
    "تيك_توك_ابي_يكسيبتيونس_ساوند_ريموفيد_استثناء": "TikTokApi.exceptions.SoundRemovedException",
    "تيك_توك_ابي_يكسيبتيونس_كابتشا_استثناء": "TikTokApi.exceptions.CaptchaException",
    "تيك_توك_ابي_يكسيبتيونس_نوت_فاوند_استثناء": "TikTokApi.exceptions.NotFoundException",
    "تيك_توك_ابي_يكسيبتيونس_يمبتي_ريسبونس_استثناء": "TikTokApi.exceptions.EmptyResponseException",
    "تيك_توك_ابي_يكسيبتيونس_ينفاليد_JSON_استثناء": "TikTokApi.exceptions.InvalidJSONException",
    "تيك_توك_ابي_يكسيبتيونس_ينفاليد_ريسبونس_استثناء": "TikTokApi.exceptions.InvalidResponseException",
}

TIKTOKAPI_CONSTS = {
    "تيك_توك_ابي_ابي_بليليست_TYPE_تشيكينج": "TikTokApi.api.playlist.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_تريندينج_TYPE_تشيكينج": "TikTokApi.api.trending.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_ساوند_TYPE_تشيكينج": "TikTokApi.api.sound.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_سيرتش_TYPE_تشيكينج": "TikTokApi.api.search.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_فيديو_TYPE_تشيكينج": "TikTokApi.api.video.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_كومينت_TYPE_تشيكينج": "TikTokApi.api.comment.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_هاشتاج_TYPE_تشيكينج": "TikTokApi.api.hashtag.TYPE_CHECKING",
    "تيك_توك_ابي_ابي_وسير_TYPE_تشيكينج": "TikTokApi.api.user.TYPE_CHECKING",
}

IMPORT_MODULES = ['TikTokApi', 'TikTokApi.api.comment', 'TikTokApi.api.hashtag', 'TikTokApi.api.playlist', 'TikTokApi.api.search', 'TikTokApi.api.sound', 'TikTokApi.api.trending', 'TikTokApi.api.user', 'TikTokApi.api.video', 'TikTokApi.exceptions', 'TikTokApi.helpers', 'TikTokApi.stealth.stealth', 'TikTokApi.tiktok']
IMPORT_CHECK = r"(?<![\w.])(?:TikTokApi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIKTOKAPI_HELP = [
    "# tiktokapi - مكتبة TikTokApi للغة APL",
]

_TIKTOKAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiktokapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIKTOKAPI_CONSTS:
        return TIKTOKAPI_CONSTS[word]
    if word in TIKTOKAPI_FUNCS:
        return TIKTOKAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIKTOKAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIKTOKAPI_TOKEN.sub(_tiktokapi_replace, text)
