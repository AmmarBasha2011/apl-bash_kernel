"""مولّد تلقائياً — مكتبة bash_kernel لـ APL.

مكتبة bash_kernel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bash_kernel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BASH_KERNEL_FUNCS = {
    "باش_كيرنيل_ديسبلي_بويلد_كمدس": "bash_kernel.display.build_cmds",
    "باش_كيرنيل_ديسبلي_ديسبلي_بيانات_فور_جس": "bash_kernel.display.display_data_for_js",
    "باش_كيرنيل_ديسبلي_ديسبلي_بيانات_فور_هتمل": "bash_kernel.display.display_data_for_html",
    "باش_كيرنيل_ديسبلي_ديسبلي_بيانات_فور_يماج": "bash_kernel.display.display_data_for_image",
    "باش_كيرنيل_ديسبلي_قسّم_أسطر": "bash_kernel.display.split_lines",
    "باش_كيرنيل_ديسبلي_يكستراكت_كونتينتس": "bash_kernel.display.extract_contents",
    "باش_كيرنيل_كيرنيل_IREPL_غلاف": "bash_kernel.kernel.IREPLWrapper",
    "باش_كيرنيل_كيرنيل_باش_كيرنيل": "bash_kernel.kernel.BashKernel",
    "باش_كيرنيل_كيرنيل_باش_كيرنيل_بروسيس_اوتبوت": "bash_kernel.kernel.BashKernel.process_output",
    "باش_كيرنيل_كيرنيل_باش_كيرنيل_دو_كومبليت": "bash_kernel.kernel.BashKernel.do_complete",
    "باش_كيرنيل_كيرنيل_باش_كيرنيل_دو_يكسيكوت": "bash_kernel.kernel.BashKernel.do_execute",
    "باش_كيرنيل_ينستال_مين": "bash_kernel.install.main",
    "باش_كيرنيل_ينستال_ينستال_مي_كيرنيل_سبيك": "bash_kernel.install.install_my_kernel_spec",
}

BASH_KERNEL_CONSTS = {
}

IMPORT_MODULES = ['bash_kernel', 'bash_kernel.display', 'bash_kernel.install', 'bash_kernel.kernel']
IMPORT_CHECK = r"(?<![\w.])(?:bash_kernel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BASH_KERNEL_HELP = [
    "# bash_kernel - مكتبة bash_kernel للغة APL",
]

_BASH_KERNEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bash_kernel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BASH_KERNEL_CONSTS:
        return BASH_KERNEL_CONSTS[word]
    if word in BASH_KERNEL_FUNCS:
        return BASH_KERNEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BASH_KERNEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BASH_KERNEL_TOKEN.sub(_bash_kernel_replace, text)
