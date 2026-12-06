"""مولّد تلقائياً — مكتبة fastapi_openai_compat لـ APL.

مكتبة fastapi_openai_compat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_openai_compat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_OPENAI_COMPAT_FUNCS = {
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_راوتير_إنشاء_تشات_كومبليتيون_راوتير": "fastapi_openai_compat.chat_completions.router.create_chat_completion_router",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_راوتير_إنشاء_وبيني_راوتير": "fastapi_openai_compat.chat_completions.router.create_openai_router",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_ستريمينج_إنشاء_اسينك_ستريمينج_ريسبونس": "fastapi_openai_compat.chat_completions.streaming.create_async_streaming_response",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_ستريمينج_إنشاء_تزامن_ستريمينج_ريسبونس": "fastapi_openai_compat.chat_completions.streaming.create_sync_streaming_response",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_ستريمينج_إنشاء_س_بيانات_مسج": "fastapi_openai_compat.chat_completions.streaming.create_sse_data_msg",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_ستريمينج_تشات_كومبليتيون_ريسبونس": "fastapi_openai_compat.chat_completions.streaming.chat_completion_response",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_ستريمينج_يفينت_إلى_س_مسج": "fastapi_openai_compat.chat_completions.streaming.event_to_sse_msg",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_تشات_ريكويست": "fastapi_openai_compat.chat_completions.models.ChatRequest",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_تشات_كومبليتيون": "fastapi_openai_compat.chat_completions.models.ChatCompletion",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_تشويك": "fastapi_openai_compat.chat_completions.models.Choice",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_موديل_وبجيكت": "fastapi_openai_compat.chat_completions.models.ModelObject",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_موديلس_ريسبونس": "fastapi_openai_compat.chat_completions.models.ModelsResponse",
    "فاستابي_وبيني_كومبات_تشات_كومبليتيونس_موديلس_ميساج": "fastapi_openai_compat.chat_completions.models.Message",
    "فاستابي_وبيني_كومبات_ريسبونسيس_راوتير_إنشاء_ريسبونسيس_راوتير": "fastapi_openai_compat.responses.router.create_responses_router",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_اسينك_ريسبونسيس_ستريمينج_ريسبونس": "fastapi_openai_compat.responses.streaming.create_async_responses_streaming_response",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_اوتبوت_عنصر_اديد_يفينت": "fastapi_openai_compat.responses.streaming.create_output_item_added_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_اوتبوت_عنصر_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_output_item_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_اوتبوت_نص_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_output_text_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_اوتبوت_نص_فرق_يفينت": "fastapi_openai_compat.responses.streaming.create_output_text_delta_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسبونس_كريتيد_يفينت": "fastapi_openai_compat.responses.streaming.create_response_created_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسبونس_كومبليتيد_يفينت": "fastapi_openai_compat.responses.streaming.create_response_completed_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسبونس_ين_بروجريس_يفينت": "fastapi_openai_compat.responses.streaming.create_response_in_progress_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسبونسيس_ستريمينج_ريسبونس": "fastapi_openai_compat.responses.streaming.create_responses_streaming_response",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسونينج_سوماري_جزء_اديد_يفينت": "fastapi_openai_compat.responses.streaming.create_reasoning_summary_part_added_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسونينج_سوماري_جزء_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_reasoning_summary_part_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسونينج_سوماري_نص_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_reasoning_summary_text_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_ريسونينج_سوماري_نص_فرق_يفينت": "fastapi_openai_compat.responses.streaming.create_reasoning_summary_text_delta_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_فونكتيون_استدعاء_ارجومينتس_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_function_call_arguments_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_فونكتيون_استدعاء_ارجومينتس_فرق_يفينت": "fastapi_openai_compat.responses.streaming.create_function_call_arguments_delta_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_كونتينت_جزء_اديد_يفينت": "fastapi_openai_compat.responses.streaming.create_content_part_added_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_إنشاء_كونتينت_جزء_دون_يفينت": "fastapi_openai_compat.responses.streaming.create_content_part_done_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_ريسبونس_فروم_نص": "fastapi_openai_compat.responses.streaming.response_from_text",
    "فاستابي_وبيني_كومبات_ريسبونسيس_ستريمينج_فورمات_ناميد_س_يفينت": "fastapi_openai_compat.responses.streaming.format_named_sse_event",
    "فاستابي_وبيني_كومبات_ريسبونسيس_موديلس_ريسبونس": "fastapi_openai_compat.responses.models.Response",
    "فاستابي_وبيني_كومبات_ريسبونسيس_موديلس_ريسبونس_اوتبوت_ميساج": "fastapi_openai_compat.responses.models.ResponseOutputMessage",
    "فاستابي_وبيني_كومبات_ريسبونسيس_موديلس_ريسبونس_اوتبوت_نص": "fastapi_openai_compat.responses.models.ResponseOutputText",
    "فاستابي_وبيني_كومبات_ريسبونسيس_موديلس_ريسبونس_ريكويست": "fastapi_openai_compat.responses.models.ResponseRequest",
    "فاستابي_وبيني_كومبات_ريسبونسيس_موديلس_ريسبونس_فونكتيون_استدعاء": "fastapi_openai_compat.responses.models.ResponseFunctionCall",
    "فاستابي_وبيني_كومبات_فيليس_راوتير_إنشاء_فيليس_راوتير": "fastapi_openai_compat.files.router.create_files_router",
    "فاستابي_وبيني_كومبات_فيليس_موديلس_ملف_وبجيكت": "fastapi_openai_compat.files.models.FileObject",
    "فاستابي_وبيني_كومبات_موديلس_راوتير_إنشاء_موديلس_راوتير": "fastapi_openai_compat.models_router.create_models_router",
}

FASTAPI_OPENAI_COMPAT_CONSTS = {
}

IMPORT_MODULES = ['fastapi_openai_compat', 'fastapi_openai_compat.chat_completions.models', 'fastapi_openai_compat.chat_completions.router', 'fastapi_openai_compat.chat_completions.streaming', 'fastapi_openai_compat.files.models', 'fastapi_openai_compat.files.router', 'fastapi_openai_compat.models_router', 'fastapi_openai_compat.responses.models', 'fastapi_openai_compat.responses.router', 'fastapi_openai_compat.responses.streaming']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_openai_compat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_OPENAI_COMPAT_HELP = [
    "# fastapi_openai_compat - مكتبة fastapi_openai_compat للغة APL",
]

_FASTAPI_OPENAI_COMPAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_openai_compat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_OPENAI_COMPAT_CONSTS:
        return FASTAPI_OPENAI_COMPAT_CONSTS[word]
    if word in FASTAPI_OPENAI_COMPAT_FUNCS:
        return FASTAPI_OPENAI_COMPAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_OPENAI_COMPAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_OPENAI_COMPAT_TOKEN.sub(_fastapi_openai_compat_replace, text)
