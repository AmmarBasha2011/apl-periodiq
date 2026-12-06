"""مولّد تلقائياً — مكتبة periodiq لـ APL.

مكتبة periodiq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية periodiq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERIODIQ_FUNCS = {
    "بيريوديق_أول": "periodiq.first",
    "بيريوديق_برينت_بيريوديك_اكتورس": "periodiq.print_periodic_actors",
    "بيريوديق_بيريوديق_ميدليوار": "periodiq.PeriodiqMiddleware",
    "بيريوديق_بيريوديق_ميدليوار_قبل_بروسيس_ميساج": "periodiq.PeriodiqMiddleware.before_process_message",
    "بيريوديق_جمّع_ينتيرفالس": "periodiq.group_intervals",
    "بيريوديق_ستشيدولير": "periodiq.Scheduler",
    "بيريوديق_ستشيدولير_ستشيدول": "periodiq.Scheduler.schedule",
    "بيريوديق_ستشيدولير_سيجنال_هاندلير": "periodiq.Scheduler.signal_handler",
    "بيريوديق_ستشيدولير_سيند_اكتورس": "periodiq.Scheduler.send_actors",
    "بيريوديق_ستشيدولير_لوب": "periodiq.Scheduler.loop",
    "بيريوديق_فورمات_كرون": "periodiq.format_cron",
    "بيريوديق_فورمات_ينتيرفال": "periodiq.format_interval",
    "بيريوديق_كرون": "periodiq.cron",
    "بيريوديق_كرون_سبيك": "periodiq.CronSpec",
    "بيريوديق_كرون_سبيك_استوبل": "periodiq.CronSpec.astuple",
    "بيريوديق_كرون_سبيك_التالي_فاليد_تاريخ": "periodiq.CronSpec.next_valid_date",
    "بيريوديق_كرون_سبيك_بارس": "periodiq.CronSpec.parse",
    "بيريوديق_كرون_سبيك_ريبلاك": "periodiq.CronSpec.replace",
    "بيريوديق_كرون_سبيك_سيتوب": "periodiq.CronSpec.setup",
    "بيريوديق_كرون_سبيك_فاليدات": "periodiq.CronSpec.validate",
    "بيريوديق_ماك_ارجومينت_بارسير": "periodiq.make_argument_parser",
    "بيريوديق_مونثيسرانج": "periodiq.monthesrange",
    "بيريوديق_مين": "periodiq.main",
    "بيريوديق_يكسباند_فاليد": "periodiq.expand_valid",
    "بيريوديق_ينتريبوينت": "periodiq.entrypoint",
}

PERIODIQ_CONSTS = {
    "بيريوديق_سيجالرم": "periodiq.SIGALRM",
    "بيريوديق_لوجفورمات": "periodiq.LOGFORMAT",
}

IMPORT_MODULES = ['periodiq']
IMPORT_CHECK = r"(?<![\w.])(?:periodiq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERIODIQ_HELP = [
    "# periodiq - مكتبة periodiq للغة APL",
]

_PERIODIQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _periodiq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERIODIQ_CONSTS:
        return PERIODIQ_CONSTS[word]
    if word in PERIODIQ_FUNCS:
        return PERIODIQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERIODIQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERIODIQ_TOKEN.sub(_periodiq_replace, text)
