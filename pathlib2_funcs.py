"""مولّد تلقائياً — مكتبة pathlib2 لـ APL.

مكتبة pathlib2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathlib2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHLIB2_FUNCS = {
    "باثليب_2_بور_بوسيكس_مسار": "pathlib2.PurePosixPath",
    "باثليب_2_بور_مسار": "pathlib2.PurePath",
    "باثليب_2_بور_مسار_اس_بوسيكس": "pathlib2.PurePath.as_posix",
    "باثليب_2_بور_مسار_اس_وري": "pathlib2.PurePath.as_uri",
    "باثليب_2_بور_مسار_جوينباث": "pathlib2.PurePath.joinpath",
    "باثليب_2_بور_مسار_ريلاتيف_إلى": "pathlib2.PurePath.relative_to",
    "باثليب_2_بور_مسار_طابق": "pathlib2.PurePath.match",
    "باثليب_2_بور_مسار_هل_ابسولوت": "pathlib2.PurePath.is_absolute",
    "باثليب_2_بور_مسار_هل_ريسيرفيد": "pathlib2.PurePath.is_reserved",
    "باثليب_2_بور_مسار_ويث_اسم": "pathlib2.PurePath.with_name",
    "باثليب_2_بور_مسار_ويث_سوفيكس": "pathlib2.PurePath.with_suffix",
    "باثليب_2_بور_نوافذ_مسار": "pathlib2.PureWindowsPath",
    "باثليب_2_بوسيكس_مسار": "pathlib2.PosixPath",
    "باثليب_2_مسار": "pathlib2.Path",
    "باثليب_2_مسار_ابسولوت": "pathlib2.Path.absolute",
    "باثليب_2_مسار_افتح": "pathlib2.Path.open",
    "باثليب_2_مسار_اقرأ_بايتات": "pathlib2.Path.read_bytes",
    "باثليب_2_مسار_اقرأ_نص": "pathlib2.Path.read_text",
    "باثليب_2_مسار_اكتب_بايتات": "pathlib2.Path.write_bytes",
    "باثليب_2_مسار_اكتب_نص": "pathlib2.Path.write_text",
    "باثليب_2_مسار_تاوتش": "pathlib2.Path.touch",
    "باثليب_2_مسار_تشمود": "pathlib2.Path.chmod",
    "باثليب_2_مسار_جلوب": "pathlib2.Path.glob",
    "باثليب_2_مسار_جمّع": "pathlib2.Path.group",
    "باثليب_2_مسار_حالة": "pathlib2.Path.stat",
    "باثليب_2_مسار_رجلوب": "pathlib2.Path.rglob",
    "باثليب_2_مسار_رمدير": "pathlib2.Path.rmdir",
    "باثليب_2_مسار_ريبلاك": "pathlib2.Path.replace",
    "باثليب_2_مسار_ريسولف": "pathlib2.Path.resolve",
    "باثليب_2_مسار_رينام": "pathlib2.Path.rename",
    "باثليب_2_مسار_ساميفيل": "pathlib2.Path.samefile",
    "باثليب_2_مسار_سيملينك_إلى": "pathlib2.Path.symlink_to",
    "باثليب_2_مسار_كود": "pathlib2.Path.cwd",
    "باثليب_2_مسار_لتشمود": "pathlib2.Path.lchmod",
    "باثليب_2_مسار_لستات": "pathlib2.Path.lstat",
    "باثليب_2_مسار_مكدير": "pathlib2.Path.mkdir",
    "باثليب_2_مسار_هل_الأول_دخولاً": "pathlib2.Path.is_fifo",
    "باثليب_2_مسار_هل_بلوك_ديفيك": "pathlib2.Path.is_block_device",
    "باثليب_2_مسار_هل_حرف_ديفيك": "pathlib2.Path.is_char_device",
    "باثليب_2_مسار_هل_دير": "pathlib2.Path.is_dir",
    "باثليب_2_مسار_هل_سوكيت": "pathlib2.Path.is_socket",
    "باثليب_2_مسار_هل_سيملينك": "pathlib2.Path.is_symlink",
    "باثليب_2_مسار_هل_ماونت": "pathlib2.Path.is_mount",
    "باثليب_2_مسار_هل_ملف": "pathlib2.Path.is_file",
    "باثليب_2_مسار_هوم": "pathlib2.Path.home",
    "باثليب_2_مسار_ونلينك": "pathlib2.Path.unlink",
    "باثليب_2_مسار_ونير": "pathlib2.Path.owner",
    "باثليب_2_مسار_يتيردير": "pathlib2.Path.iterdir",
    "باثليب_2_مسار_يكسباندوسير": "pathlib2.Path.expanduser",
    "باثليب_2_مسار_يكسيستس": "pathlib2.Path.exists",
    "باثليب_2_نوافذ_مسار": "pathlib2.WindowsPath",
    "باثليب_2_نوافذ_مسار_جمّع": "pathlib2.WindowsPath.group",
    "باثليب_2_نوافذ_مسار_هل_ماونت": "pathlib2.WindowsPath.is_mount",
    "باثليب_2_نوافذ_مسار_ونير": "pathlib2.WindowsPath.owner",
}

PATHLIB2_CONSTS = {
    "باثليب_2_EBADF": "pathlib2.EBADF",
    "باثليب_2_EPERM": "pathlib2.EPERM",
    "باثليب_2_يكسيس": "pathlib2.EACCES",
    "باثليب_2_يكسيست": "pathlib2.EEXIST",
    "باثليب_2_ينفال": "pathlib2.EINVAL",
    "باثليب_2_ينوتدير": "pathlib2.ENOTDIR",
    "باثليب_2_ينوينت": "pathlib2.ENOENT",
}

IMPORT_MODULES = ['pathlib2']
IMPORT_CHECK = r"(?<![\w.])(?:pathlib2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHLIB2_HELP = [
    "# pathlib2 - مكتبة pathlib2 للغة APL",
]

_PATHLIB2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathlib2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHLIB2_CONSTS:
        return PATHLIB2_CONSTS[word]
    if word in PATHLIB2_FUNCS:
        return PATHLIB2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHLIB2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHLIB2_TOKEN.sub(_pathlib2_replace, text)
