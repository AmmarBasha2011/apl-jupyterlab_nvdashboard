"""مولّد تلقائياً — مكتبة jupyterlab_nvdashboard لـ APL.

مكتبة jupyterlab_nvdashboard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyterlab_nvdashboard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTERLAB_NVDASHBOARD_FUNCS = {
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_ريساورك_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.gpu.GPUResourceWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_ريساورك_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.gpu.GPUResourceWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_وتيليزاتيون_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.gpu.GPUUtilizationWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_وتيليزاتيون_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.gpu.GPUUtilizationWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_وساج_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.gpu.GPUUsageWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_GPU_وساج_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.gpu.GPUUsageWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_NV_لينك_ثراوغبوت_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.gpu.NVLinkThroughputWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_NV_لينك_ثراوغبوت_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.gpu.NVLinkThroughputWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_PCI_إحصاءات_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.gpu.PCIStatsWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_جبو_PCI_إحصاءات_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.gpu.PCIStatsWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_كبو_CPU_ريساورك_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.cpu.CPUResourceWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_كبو_CPU_ريساورك_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.cpu.CPUResourceWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_وتيلس_كوستوم_ويب_سوكيت_هاندلير": "jupyterlab_nvdashboard.apps.utils.CustomWebSocketHandler",
    "جوبيتيرلاب_نفداشبورد_ابس_وتيلس_كوستوم_ويب_سوكيت_هاندلير_افتح": "jupyterlab_nvdashboard.apps.utils.CustomWebSocketHandler.open",
    "جوبيتيرلاب_نفداشبورد_ابس_وتيلس_كوستوم_ويب_سوكيت_هاندلير_سيند_بيانات": "jupyterlab_nvdashboard.apps.utils.CustomWebSocketHandler.send_data",
    "جوبيتيرلاب_نفداشبورد_ابس_وتيلس_كوستوم_ويب_سوكيت_هاندلير_عند_أغلق": "jupyterlab_nvdashboard.apps.utils.CustomWebSocketHandler.on_close",
    "جوبيتيرلاب_نفداشبورد_ابس_وتيلس_كوستوم_ويب_سوكيت_هاندلير_عند_ميساج": "jupyterlab_nvdashboard.apps.utils.CustomWebSocketHandler.on_message",
    "جوبيتيرلاب_نفداشبورد_اكسيليراتور_تشيكير_تشيك_باكاج_افيلابيليتي": "jupyterlab_nvdashboard.accelerator_checker.check_package_availability",
    "جوبيتيرلاب_نفداشبورد_اكسيليراتور_تشيكير_تشيك_كل_اكسيليراتورس": "jupyterlab_nvdashboard.accelerator_checker.check_all_accelerators",
    "جوبيتيرلاب_نفداشبورد_اكسيليراتور_تشيكير_تشيك_كودف_افيلابيليتي": "jupyterlab_nvdashboard.accelerator_checker.check_cudf_availability",
    "جوبيتيرلاب_نفداشبورد_اكسيليراتور_تشيكير_تشيك_كومل_افيلابيليتي": "jupyterlab_nvdashboard.accelerator_checker.check_cuml_availability",
    "جوبيتيرلاب_نفداشبورد_هاندليرس_اكسيليراتور_ستاتوس_هاندلير": "jupyterlab_nvdashboard.handlers.AcceleratorStatusHandler",
    "جوبيتيرلاب_نفداشبورد_هاندليرس_اكسيليراتور_ستاتوس_هاندلير_جلب": "jupyterlab_nvdashboard.handlers.AcceleratorStatusHandler.get",
    "جوبيتيرلاب_نفداشبورد_هاندليرس_سيتوب_هاندليرس": "jupyterlab_nvdashboard.handlers.setup_handlers",
}

JUPYTERLAB_NVDASHBOARD_CONSTS = {
    "جوبيتيرلاب_نفداشبورد_هاندليرس_URL_PATH": "jupyterlab_nvdashboard.handlers.URL_PATH",
}

IMPORT_MODULES = ['jupyterlab_nvdashboard', 'jupyterlab_nvdashboard.accelerator_checker', 'jupyterlab_nvdashboard.apps.cpu', 'jupyterlab_nvdashboard.apps.gpu', 'jupyterlab_nvdashboard.apps.utils', 'jupyterlab_nvdashboard.handlers']
IMPORT_CHECK = r"(?<![\w.])(?:jupyterlab_nvdashboard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTERLAB_NVDASHBOARD_HELP = [
    "# jupyterlab_nvdashboard - مكتبة jupyterlab_nvdashboard للغة APL",
]

_JUPYTERLAB_NVDASHBOARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyterlab_nvdashboard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTERLAB_NVDASHBOARD_CONSTS:
        return JUPYTERLAB_NVDASHBOARD_CONSTS[word]
    if word in JUPYTERLAB_NVDASHBOARD_FUNCS:
        return JUPYTERLAB_NVDASHBOARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTERLAB_NVDASHBOARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTERLAB_NVDASHBOARD_TOKEN.sub(_jupyterlab_nvdashboard_replace, text)
