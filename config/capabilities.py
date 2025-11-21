from appium.options.android import UiAutomator2Options

def get_options():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"  # đổi theo adb devices
    options.app_package = "com.android.calculator2"
    options.app_activity = "com.android.calculator2.Calculator"
    options.no_reset = True
    options.new_command_timeout = 300
    return options
