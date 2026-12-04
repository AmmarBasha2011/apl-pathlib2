# مكتبة pathlib2 للغة APL

مكتبة pathlib2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathlib2`.

## التثبيت

```
عمار مكتبة تحميل pathlib2
```

أو من داخل مشروعك:

```apl
استورد pathlib2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathlib2`، فلازم تكون متسطبة:

```
pip install pathlib2
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 54، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثليب_2_بور_بوسيكس_مسار` | `pathlib2.PurePosixPath` | دالة |
| `باثليب_2_بور_مسار` | `pathlib2.PurePath` | دالة |
| `باثليب_2_بور_مسار_اس_بوسيكس` | `pathlib2.PurePath.as_posix` | دالة |
| `باثليب_2_بور_مسار_اس_وري` | `pathlib2.PurePath.as_uri` | دالة |
| `باثليب_2_بور_مسار_جوينباث` | `pathlib2.PurePath.joinpath` | دالة |
| `باثليب_2_بور_مسار_ريلاتيف_إلى` | `pathlib2.PurePath.relative_to` | دالة |
| `باثليب_2_بور_مسار_طابق` | `pathlib2.PurePath.match` | دالة |
| `باثليب_2_بور_مسار_هل_ابسولوت` | `pathlib2.PurePath.is_absolute` | دالة |
| `باثليب_2_بور_مسار_هل_ريسيرفيد` | `pathlib2.PurePath.is_reserved` | دالة |
| `باثليب_2_بور_مسار_ويث_اسم` | `pathlib2.PurePath.with_name` | دالة |
| `باثليب_2_بور_مسار_ويث_سوفيكس` | `pathlib2.PurePath.with_suffix` | دالة |
| `باثليب_2_بور_نوافذ_مسار` | `pathlib2.PureWindowsPath` | دالة |
| `باثليب_2_بوسيكس_مسار` | `pathlib2.PosixPath` | دالة |
| `باثليب_2_مسار` | `pathlib2.Path` | دالة |
| `باثليب_2_مسار_ابسولوت` | `pathlib2.Path.absolute` | دالة |
| `باثليب_2_مسار_افتح` | `pathlib2.Path.open` | دالة |
| `باثليب_2_مسار_اقرأ_بايتات` | `pathlib2.Path.read_bytes` | دالة |
| `باثليب_2_مسار_اقرأ_نص` | `pathlib2.Path.read_text` | دالة |
| `باثليب_2_مسار_اكتب_بايتات` | `pathlib2.Path.write_bytes` | دالة |
| `باثليب_2_مسار_اكتب_نص` | `pathlib2.Path.write_text` | دالة |
| `باثليب_2_مسار_تاوتش` | `pathlib2.Path.touch` | دالة |
| `باثليب_2_مسار_تشمود` | `pathlib2.Path.chmod` | دالة |
| `باثليب_2_مسار_جلوب` | `pathlib2.Path.glob` | دالة |
| `باثليب_2_مسار_جمّع` | `pathlib2.Path.group` | دالة |
| `باثليب_2_مسار_حالة` | `pathlib2.Path.stat` | دالة |
| `باثليب_2_مسار_رجلوب` | `pathlib2.Path.rglob` | دالة |
| `باثليب_2_مسار_رمدير` | `pathlib2.Path.rmdir` | دالة |
| `باثليب_2_مسار_ريبلاك` | `pathlib2.Path.replace` | دالة |
| `باثليب_2_مسار_ريسولف` | `pathlib2.Path.resolve` | دالة |
| `باثليب_2_مسار_رينام` | `pathlib2.Path.rename` | دالة |
| `باثليب_2_مسار_ساميفيل` | `pathlib2.Path.samefile` | دالة |
| `باثليب_2_مسار_سيملينك_إلى` | `pathlib2.Path.symlink_to` | دالة |
| `باثليب_2_مسار_كود` | `pathlib2.Path.cwd` | دالة |
| `باثليب_2_مسار_لتشمود` | `pathlib2.Path.lchmod` | دالة |
| `باثليب_2_مسار_لستات` | `pathlib2.Path.lstat` | دالة |
| `باثليب_2_مسار_مكدير` | `pathlib2.Path.mkdir` | دالة |
| `باثليب_2_مسار_هل_الأول_دخولاً` | `pathlib2.Path.is_fifo` | دالة |
| `باثليب_2_مسار_هل_بلوك_ديفيك` | `pathlib2.Path.is_block_device` | دالة |
| `باثليب_2_مسار_هل_حرف_ديفيك` | `pathlib2.Path.is_char_device` | دالة |
| `باثليب_2_مسار_هل_دير` | `pathlib2.Path.is_dir` | دالة |
| `باثليب_2_مسار_هل_سوكيت` | `pathlib2.Path.is_socket` | دالة |
| `باثليب_2_مسار_هل_سيملينك` | `pathlib2.Path.is_symlink` | دالة |
| `باثليب_2_مسار_هل_ماونت` | `pathlib2.Path.is_mount` | دالة |
| `باثليب_2_مسار_هل_ملف` | `pathlib2.Path.is_file` | دالة |
| `باثليب_2_مسار_هوم` | `pathlib2.Path.home` | دالة |
| `باثليب_2_مسار_ونلينك` | `pathlib2.Path.unlink` | دالة |
| `باثليب_2_مسار_ونير` | `pathlib2.Path.owner` | دالة |
| `باثليب_2_مسار_يتيردير` | `pathlib2.Path.iterdir` | دالة |
| `باثليب_2_مسار_يكسباندوسير` | `pathlib2.Path.expanduser` | دالة |
| `باثليب_2_مسار_يكسيستس` | `pathlib2.Path.exists` | دالة |
| `باثليب_2_نوافذ_مسار` | `pathlib2.WindowsPath` | دالة |
| `باثليب_2_نوافذ_مسار_جمّع` | `pathlib2.WindowsPath.group` | دالة |
| `باثليب_2_نوافذ_مسار_هل_ماونت` | `pathlib2.WindowsPath.is_mount` | دالة |
| `باثليب_2_نوافذ_مسار_ونير` | `pathlib2.WindowsPath.owner` | دالة |
| `باثليب_2_EBADF` | `pathlib2.EBADF` | ثابت |
| `باثليب_2_EPERM` | `pathlib2.EPERM` | ثابت |
| `باثليب_2_يكسيس` | `pathlib2.EACCES` | ثابت |
| `باثليب_2_يكسيست` | `pathlib2.EEXIST` | ثابت |
| `باثليب_2_ينفال` | `pathlib2.EINVAL` | ثابت |
| `باثليب_2_ينوتدير` | `pathlib2.ENOTDIR` | ثابت |
| `باثليب_2_ينوينت` | `pathlib2.ENOENT` | ثابت |
