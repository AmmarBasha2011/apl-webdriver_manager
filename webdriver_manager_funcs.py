"""مولّد تلقائياً — مكتبة webdriver_manager لـ APL.

مكتبة webdriver_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webdriver_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBDRIVER_MANAGER_FUNCS = {
    "ويبدريفير_ماناجير_تشروم_تشروم_دريفير_ماناجير": "webdriver_manager.chrome.ChromeDriverManager",
    "ويبدريفير_ماناجير_تشروم_تشروم_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.chrome.ChromeDriverManager.get_os_type",
    "ويبدريفير_ماناجير_تشروم_تشروم_دريفير_ماناجير_ينستال": "webdriver_manager.chrome.ChromeDriverManager.install",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_دريفير": "webdriver_manager.drivers.chrome.ChromeDriver",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_دريفير_جلب_بروسير_نوع": "webdriver_manager.drivers.chrome.ChromeDriver.get_browser_type",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_دريفير_جلب_دريفير_دونلود_ورل": "webdriver_manager.drivers.chrome.ChromeDriver.get_driver_download_url",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.drivers.chrome.ChromeDriver.get_latest_release_version",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_دريفير_جلب_ورل_فور_فيرسيون_اند_بلاتفورم": "webdriver_manager.drivers.chrome.ChromeDriver.get_url_for_version_and_platform",
    "ويبدريفير_ماناجير_دريفيرس_فيريفوكس_جيكو_دريفير": "webdriver_manager.drivers.firefox.GeckoDriver",
    "ويبدريفير_ماناجير_دريفيرس_فيريفوكس_جيكو_دريفير_تاجيد_ريليس_ورل": "webdriver_manager.drivers.firefox.GeckoDriver.tagged_release_url",
    "ويبدريفير_ماناجير_دريفيرس_فيريفوكس_جيكو_دريفير_جلب_بروسير_نوع": "webdriver_manager.drivers.firefox.GeckoDriver.get_browser_type",
    "ويبدريفير_ماناجير_دريفيرس_فيريفوكس_جيكو_دريفير_جلب_دريفير_دونلود_ورل": "webdriver_manager.drivers.firefox.GeckoDriver.get_driver_download_url",
    "ويبدريفير_ماناجير_دريفيرس_فيريفوكس_جيكو_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.drivers.firefox.GeckoDriver.get_latest_release_version",
    "ويبدريفير_ماناجير_دريفيرس_وبيرا_وبيرا_دريفير": "webdriver_manager.drivers.opera.OperaDriver",
    "ويبدريفير_ماناجير_دريفيرس_وبيرا_وبيرا_دريفير_تاجيد_ريليس_ورل": "webdriver_manager.drivers.opera.OperaDriver.tagged_release_url",
    "ويبدريفير_ماناجير_دريفيرس_وبيرا_وبيرا_دريفير_جلب_بروسير_نوع": "webdriver_manager.drivers.opera.OperaDriver.get_browser_type",
    "ويبدريفير_ماناجير_دريفيرس_وبيرا_وبيرا_دريفير_جلب_دريفير_دونلود_ورل": "webdriver_manager.drivers.opera.OperaDriver.get_driver_download_url",
    "ويبدريفير_ماناجير_دريفيرس_وبيرا_وبيرا_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.drivers.opera.OperaDriver.get_latest_release_version",
    "ويبدريفير_ماناجير_دريفيرس_ي_IE_دريفير": "webdriver_manager.drivers.ie.IEDriver",
    "ويبدريفير_ماناجير_دريفيرس_ي_IE_دريفير_تاجيد_ريليس_ورل": "webdriver_manager.drivers.ie.IEDriver.tagged_release_url",
    "ويبدريفير_ماناجير_دريفيرس_ي_IE_دريفير_جلب_بروسير_نوع": "webdriver_manager.drivers.ie.IEDriver.get_browser_type",
    "ويبدريفير_ماناجير_دريفيرس_ي_IE_دريفير_جلب_دريفير_دونلود_ورل": "webdriver_manager.drivers.ie.IEDriver.get_driver_download_url",
    "ويبدريفير_ماناجير_دريفيرس_ي_IE_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.drivers.ie.IEDriver.get_latest_release_version",
    "ويبدريفير_ماناجير_دريفيرس_يدج_يدج_تشروميوم_دريفير": "webdriver_manager.drivers.edge.EdgeChromiumDriver",
    "ويبدريفير_ماناجير_دريفيرس_يدج_يدج_تشروميوم_دريفير_جلب_بروسير_نوع": "webdriver_manager.drivers.edge.EdgeChromiumDriver.get_browser_type",
    "ويبدريفير_ماناجير_دريفيرس_يدج_يدج_تشروميوم_دريفير_جلب_ستابل_ريليس_فيرسيون": "webdriver_manager.drivers.edge.EdgeChromiumDriver.get_stable_release_version",
    "ويبدريفير_ماناجير_دريفيرس_يدج_يدج_تشروميوم_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.drivers.edge.EdgeChromiumDriver.get_latest_release_version",
    "ويبدريفير_ماناجير_فيريفوكس_جيكو_دريفير_ماناجير": "webdriver_manager.firefox.GeckoDriverManager",
    "ويبدريفير_ماناجير_فيريفوكس_جيكو_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.firefox.GeckoDriverManager.get_os_type",
    "ويبدريفير_ماناجير_فيريفوكس_جيكو_دريفير_ماناجير_ينستال": "webdriver_manager.firefox.GeckoDriverManager.install",
    "ويبدريفير_ماناجير_كور_إعداد_جلب_كسديست_وركير_يد": "webdriver_manager.core.config.get_xdist_worker_id",
    "ويبدريفير_ماناجير_كور_إعداد_سل_فيريفي": "webdriver_manager.core.config.ssl_verify",
    "ويبدريفير_ماناجير_كور_إعداد_غ_توكين": "webdriver_manager.core.config.gh_token",
    "ويبدريفير_ماناجير_كور_إعداد_نص_2_منطقي": "webdriver_manager.core.config.str2bool",
    "ويبدريفير_ماناجير_كور_إعداد_ودم_بروجريس_بار": "webdriver_manager.core.config.wdm_progress_bar",
    "ويبدريفير_ماناجير_كور_إعداد_ودم_سجل_ليفيل": "webdriver_manager.core.config.wdm_log_level",
    "ويبدريفير_ماناجير_كور_إعداد_ودم_لوكال": "webdriver_manager.core.config.wdm_local",
    "ويبدريفير_ماناجير_كور_ارتشيف_ارتشيف": "webdriver_manager.core.archive.Archive",
    "ويبدريفير_ماناجير_كور_ارتشيف_لينوكس_اضمم_ملف_ويث_بيرميسيونس": "webdriver_manager.core.archive.LinuxZipFileWithPermissions",
    "ويبدريفير_ماناجير_كور_ارتشيف_لينوكس_اضمم_ملف_ويث_بيرميسيونس_يكستراكت": "webdriver_manager.core.archive.LinuxZipFileWithPermissions.extract",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير": "webdriver_manager.core.driver.Driver",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_اسم": "webdriver_manager.core.driver.Driver.get_name",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_بروسير_فيرسيون_فروم_وس": "webdriver_manager.core.driver.Driver.get_browser_version_from_os",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_بروسير_نوع": "webdriver_manager.core.driver.Driver.get_browser_type",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_بيناري_اسم": "webdriver_manager.core.driver.Driver.get_binary_name",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_دريفير_دونلود_ورل": "webdriver_manager.core.driver.Driver.get_driver_download_url",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_دريفير_فيرسيون_إلى_دونلود": "webdriver_manager.core.driver.Driver.get_driver_version_to_download",
    "ويبدريفير_ماناجير_كور_دريفير_دريفير_جلب_لاتيست_ريليس_فيرسيون": "webdriver_manager.core.driver.Driver.get_latest_release_version",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير": "webdriver_manager.core.driver_cache.DriverCacheManager",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_جد_دريفير": "webdriver_manager.core.driver_cache.DriverCacheManager.find_driver",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_جلب_دريفير_قفل_مسار": "webdriver_manager.core.driver_cache.DriverCacheManager.get_driver_lock_path",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_جلب_ذاكرة_مؤقتة_مفتاح_دريفير_فيرسيون": "webdriver_manager.core.driver_cache.DriverCacheManager.get_cache_key_driver_version",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_جلب_وس_نوع": "webdriver_manager.core.driver_cache.DriverCacheManager.get_os_type",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_حمّل_ميتاداتا_كونتينت": "webdriver_manager.core.driver_cache.DriverCacheManager.load_metadata_content",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_ساف_ارتشيف_ملف": "webdriver_manager.core.driver_cache.DriverCacheManager.save_archive_file",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_ساف_ملف_إلى_ذاكرة_مؤقتة": "webdriver_manager.core.driver_cache.DriverCacheManager.save_file_to_cache",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_دريفير_ذاكرة_مؤقتة_ماناجير_ونباك_ارتشيف": "webdriver_manager.core.driver_cache.DriverCacheManager.unpack_archive",
    "ويبدريفير_ماناجير_كور_دونلود_ماناجير_WDM_دونلود_ماناجير": "webdriver_manager.core.download_manager.WDMDownloadManager",
    "ويبدريفير_ماناجير_كور_دونلود_ماناجير_WDM_دونلود_ماناجير_دونلود_ملف": "webdriver_manager.core.download_manager.WDMDownloadManager.download_file",
    "ويبدريفير_ماناجير_كور_دونلود_ماناجير_WDM_دونلود_ماناجير_يكستراكت_فيلينام_فروم_ورل": "webdriver_manager.core.download_manager.WDMDownloadManager.extract_filename_from_url",
    "ويبدريفير_ماناجير_كور_دونلود_ماناجير_دونلود_ماناجير": "webdriver_manager.core.download_manager.DownloadManager",
    "ويبدريفير_ماناجير_كور_دونلود_ماناجير_دونلود_ماناجير_دونلود_ملف": "webdriver_manager.core.download_manager.DownloadManager.download_file",
    "ويبدريفير_ماناجير_كور_كونستانتس_جلب_افتراضي_بروجيكت_روت_ذاكرة_مؤقتة_مسار": "webdriver_manager.core.constants.get_default_project_root_cache_path",
    "ويبدريفير_ماناجير_كور_كونستانتس_جلب_افتراضي_وسير_هوم_ذاكرة_مؤقتة_مسار": "webdriver_manager.core.constants.get_default_user_home_cache_path",
    "ويبدريفير_ماناجير_كور_لوجير_سجل": "webdriver_manager.core.logger.log",
    "ويبدريفير_ماناجير_كور_لوجير_ضبط_لوجير": "webdriver_manager.core.logger.set_logger",
    "ويبدريفير_ماناجير_كور_ماناجير_دريفير_ماناجير": "webdriver_manager.core.manager.DriverManager",
    "ويبدريفير_ماناجير_كور_ماناجير_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.core.manager.DriverManager.get_os_type",
    "ويبدريفير_ماناجير_كور_ماناجير_دريفير_ماناجير_ينستال": "webdriver_manager.core.manager.DriverManager.install",
    "ويبدريفير_ماناجير_كور_ملف_ماناجير_ملف": "webdriver_manager.core.file_manager.File",
    "ويبدريفير_ماناجير_كور_ملف_ماناجير_ملف_ماناجير": "webdriver_manager.core.file_manager.FileManager",
    "ويبدريفير_ماناجير_كور_ملف_ماناجير_ملف_ماناجير_ساف_ارتشيف_ملف": "webdriver_manager.core.file_manager.FileManager.save_archive_file",
    "ويبدريفير_ماناجير_كور_ملف_ماناجير_ملف_ماناجير_ونباك_ارتشيف": "webdriver_manager.core.file_manager.FileManager.unpack_archive",
    "ويبدريفير_ماناجير_كور_هتب_WDM_هتب_كلينت": "webdriver_manager.core.http.WDMHttpClient",
    "ويبدريفير_ماناجير_كور_هتب_WDM_هتب_كلينت_جلب": "webdriver_manager.core.http.WDMHttpClient.get",
    "ويبدريفير_ماناجير_كور_هتب_هتب_كلينت": "webdriver_manager.core.http.HttpClient",
    "ويبدريفير_ماناجير_كور_هتب_هتب_كلينت_جلب": "webdriver_manager.core.http.HttpClient.get",
    "ويبدريفير_ماناجير_كور_هتب_هتب_كلينت_فاليدات_ريسبونس": "webdriver_manager.core.http.HttpClient.validate_response",
    "ويبدريفير_ماناجير_كور_وتيلس_اقرأ_فيرسيون_فروم_كمد": "webdriver_manager.core.utils.read_version_from_cmd",
    "ويبدريفير_ماناجير_كور_وتيلس_جلب_تاريخ_ديف": "webdriver_manager.core.utils.get_date_diff",
    "ويبدريفير_ماناجير_كور_وتيلس_ديتيرمين_بويرشيل": "webdriver_manager.core.utils.determine_powershell",
    "ويبدريفير_ماناجير_كور_وتيلس_لينوكس_بروسير_ابس_إلى_كمد": "webdriver_manager.core.utils.linux_browser_apps_to_cmd",
    "ويبدريفير_ماناجير_كور_وتيلس_نوافذ_بروسير_ابس_إلى_كمد": "webdriver_manager.core.utils.windows_browser_apps_to_cmd",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_OS_نوع": "webdriver_manager.core.os_manager.OSType",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_تشروم_نوع": "webdriver_manager.core.os_manager.ChromeType",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير": "webdriver_manager.core.os_manager.OperationSystemManager",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_جلب_بروسير_فيرسيون_فروم_وس": "webdriver_manager.core.os_manager.OperationSystemManager.get_browser_version_from_os",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_جلب_وس_ارتشيتيكتور": "webdriver_manager.core.os_manager.OperationSystemManager.get_os_architecture",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_جلب_وس_اسم": "webdriver_manager.core.os_manager.OperationSystemManager.get_os_name",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_جلب_وس_نوع": "webdriver_manager.core.os_manager.OperationSystemManager.get_os_type",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_هل_ارتش": "webdriver_manager.core.os_manager.OperationSystemManager.is_arch",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_وبيراتيون_سيستيم_ماناجير_هل_ماك_وس": "webdriver_manager.core.os_manager.OperationSystemManager.is_mac_os",
    "ويبدريفير_ماناجير_ميكروسوفت_IE_دريفير_ماناجير": "webdriver_manager.microsoft.IEDriverManager",
    "ويبدريفير_ماناجير_ميكروسوفت_IE_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.microsoft.IEDriverManager.get_os_type",
    "ويبدريفير_ماناجير_ميكروسوفت_IE_دريفير_ماناجير_ينستال": "webdriver_manager.microsoft.IEDriverManager.install",
    "ويبدريفير_ماناجير_ميكروسوفت_يدج_تشروميوم_دريفير_ماناجير": "webdriver_manager.microsoft.EdgeChromiumDriverManager",
    "ويبدريفير_ماناجير_ميكروسوفت_يدج_تشروميوم_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.microsoft.EdgeChromiumDriverManager.get_os_type",
    "ويبدريفير_ماناجير_ميكروسوفت_يدج_تشروميوم_دريفير_ماناجير_ينستال": "webdriver_manager.microsoft.EdgeChromiumDriverManager.install",
    "ويبدريفير_ماناجير_وبيرا_وبيرا_دريفير_ماناجير": "webdriver_manager.opera.OperaDriverManager",
    "ويبدريفير_ماناجير_وبيرا_وبيرا_دريفير_ماناجير_جلب_وس_نوع": "webdriver_manager.opera.OperaDriverManager.get_os_type",
    "ويبدريفير_ماناجير_وبيرا_وبيرا_دريفير_ماناجير_ينستال": "webdriver_manager.opera.OperaDriverManager.install",
}

WEBDRIVER_MANAGER_CONSTS = {
    "ويبدريفير_ماناجير_تشروم_تشروم_FOR_تيستينج_دونلود_URL": "webdriver_manager.chrome.CHROME_FOR_TESTING_DOWNLOAD_URL",
    "ويبدريفير_ماناجير_تشروم_تشروم_FOR_تيستينج_لاتيست_ريليس_URL": "webdriver_manager.chrome.CHROME_FOR_TESTING_LATEST_RELEASE_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_FOR_تيستينج_KNOWN_GOOD_فيرسيونس_URL": "webdriver_manager.drivers.chrome.CHROME_FOR_TESTING_KNOWN_GOOD_VERSIONS_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_FOR_تيستينج_دونلود_URL": "webdriver_manager.drivers.chrome.CHROME_FOR_TESTING_DOWNLOAD_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_FOR_تيستينج_لاتيست_PATCH_فيرسيونس_PER_BUILD_URL": "webdriver_manager.drivers.chrome.CHROME_FOR_TESTING_LATEST_PATCH_VERSIONS_PER_BUILD_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_FOR_تيستينج_لاتيست_ريليس_URL": "webdriver_manager.drivers.chrome.CHROME_FOR_TESTING_LATEST_RELEASE_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروم_FOR_تيستينج_لاتيست_فيرسيونس_PER_ميليستون_URL": "webdriver_manager.drivers.chrome.CHROME_FOR_TESTING_LATEST_VERSIONS_PER_MILESTONE_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروميدريفير_ستوراج_URL": "webdriver_manager.drivers.chrome.CHROMEDRIVER_STORAGE_URL",
    "ويبدريفير_ماناجير_دريفيرس_تشروم_تشروميدريفير_ستوراج_لاتيست_ريليس_URL": "webdriver_manager.drivers.chrome.CHROMEDRIVER_STORAGE_LATEST_RELEASE_URL",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_ROOT_فولدير_NAME": "webdriver_manager.core.driver_cache.ROOT_FOLDER_NAME",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_افتراضي_USER_HOME_CACHE_PATH": "webdriver_manager.core.driver_cache.DEFAULT_USER_HOME_CACHE_PATH",
    "ويبدريفير_ماناجير_كور_دريفير_ذاكرة_مؤقتة_افتراضي_بروجيكت_ROOT_CACHE_PATH": "webdriver_manager.core.driver_cache.DEFAULT_PROJECT_ROOT_CACHE_PATH",
    "ويبدريفير_ماناجير_كور_كونستانتس_ROOT_فولدير_NAME": "webdriver_manager.core.constants.ROOT_FOLDER_NAME",
    "ويبدريفير_ماناجير_كور_كونستانتس_افتراضي_USER_HOME_CACHE_PATH": "webdriver_manager.core.constants.DEFAULT_USER_HOME_CACHE_PATH",
    "ويبدريفير_ماناجير_كور_كونستانتس_افتراضي_بروجيكت_ROOT_CACHE_PATH": "webdriver_manager.core.constants.DEFAULT_PROJECT_ROOT_CACHE_PATH",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_OS_نوع_LINUX": "webdriver_manager.core.os_manager.OSType.LINUX",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_OS_نوع_MAC": "webdriver_manager.core.os_manager.OSType.MAC",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_OS_نوع_WIN": "webdriver_manager.core.os_manager.OSType.WIN",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_تشروم_نوع_BRAVE": "webdriver_manager.core.os_manager.ChromeType.BRAVE",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_تشروم_نوع_تشروميوم": "webdriver_manager.core.os_manager.ChromeType.CHROMIUM",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_تشروم_نوع_جوجل": "webdriver_manager.core.os_manager.ChromeType.GOOGLE",
    "ويبدريفير_ماناجير_كور_وس_ماناجير_تشروم_نوع_مسيدج": "webdriver_manager.core.os_manager.ChromeType.MSEDGE",
}

IMPORT_MODULES = ['webdriver_manager', 'webdriver_manager.chrome', 'webdriver_manager.core.archive', 'webdriver_manager.core.config', 'webdriver_manager.core.constants', 'webdriver_manager.core.download_manager', 'webdriver_manager.core.driver', 'webdriver_manager.core.driver_cache', 'webdriver_manager.core.file_manager', 'webdriver_manager.core.http', 'webdriver_manager.core.logger', 'webdriver_manager.core.manager', 'webdriver_manager.core.os_manager', 'webdriver_manager.core.utils', 'webdriver_manager.drivers.chrome', 'webdriver_manager.drivers.edge', 'webdriver_manager.drivers.firefox', 'webdriver_manager.drivers.ie', 'webdriver_manager.drivers.opera', 'webdriver_manager.firefox', 'webdriver_manager.microsoft', 'webdriver_manager.opera']
IMPORT_CHECK = r"(?<![\w.])(?:webdriver_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBDRIVER_MANAGER_HELP = [
    "# webdriver_manager - مكتبة webdriver_manager للغة APL",
]

_WEBDRIVER_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webdriver_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBDRIVER_MANAGER_CONSTS:
        return WEBDRIVER_MANAGER_CONSTS[word]
    if word in WEBDRIVER_MANAGER_FUNCS:
        return WEBDRIVER_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBDRIVER_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBDRIVER_MANAGER_TOKEN.sub(_webdriver_manager_replace, text)
