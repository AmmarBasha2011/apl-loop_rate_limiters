"""مولّد تلقائياً — مكتبة loop_rate_limiters لـ APL.

مكتبة loop_rate_limiters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loop_rate_limiters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOOP_RATE_LIMITERS_FUNCS = {
    "لوب_معدل_ليميتيرس_اسينك_معدل_ليميتير_اسينك_معدل_ليميتير": "loop_rate_limiters.async_rate_limiter.AsyncRateLimiter",
    "لوب_معدل_ليميتيرس_اسينك_معدل_ليميتير_اسينك_معدل_ليميتير_ريمينينج": "loop_rate_limiters.async_rate_limiter.AsyncRateLimiter.remaining",
    "لوب_معدل_ليميتيرس_اسينك_معدل_ليميتير_اسينك_معدل_ليميتير_نوم": "loop_rate_limiters.async_rate_limiter.AsyncRateLimiter.sleep",
    "لوب_معدل_ليميتيرس_تسجيل_ديسابل_وارنينجس": "loop_rate_limiters.logging.disable_warnings",
    "لوب_معدل_ليميتيرس_تسجيل_سبدلوج_فورماتير": "loop_rate_limiters.logging.SpdlogFormatter",
    "لوب_معدل_ليميتيرس_تسجيل_سبدلوج_فورماتير_فورمات": "loop_rate_limiters.logging.SpdlogFormatter.format",
    "لوب_معدل_ليميتيرس_معدل_ليميتير_معدل_ليميتير": "loop_rate_limiters.rate_limiter.RateLimiter",
    "لوب_معدل_ليميتيرس_معدل_ليميتير_معدل_ليميتير_ريمينينج": "loop_rate_limiters.rate_limiter.RateLimiter.remaining",
    "لوب_معدل_ليميتيرس_معدل_ليميتير_معدل_ليميتير_نوم": "loop_rate_limiters.rate_limiter.RateLimiter.sleep",
}

LOOP_RATE_LIMITERS_CONSTS = {
}

IMPORT_MODULES = ['loop_rate_limiters', 'loop_rate_limiters.async_rate_limiter', 'loop_rate_limiters.logging', 'loop_rate_limiters.rate_limiter']
IMPORT_CHECK = r"(?<![\w.])(?:loop_rate_limiters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOOP_RATE_LIMITERS_HELP = [
    "# loop_rate_limiters - مكتبة loop_rate_limiters للغة APL",
]

_LOOP_RATE_LIMITERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loop_rate_limiters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOOP_RATE_LIMITERS_CONSTS:
        return LOOP_RATE_LIMITERS_CONSTS[word]
    if word in LOOP_RATE_LIMITERS_FUNCS:
        return LOOP_RATE_LIMITERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOOP_RATE_LIMITERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOOP_RATE_LIMITERS_TOKEN.sub(_loop_rate_limiters_replace, text)
