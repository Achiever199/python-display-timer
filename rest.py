
from plyer import notification
import time

if __name__ == '__main__':
    while True:
        notification.notify(
            title="*** Take Rest ***",
            message="The main purpose of taking rest is to let your body recover.",
            app_icon="/home/akash/Downloads/favicon_io/favicon.ico",  # use actual .ico or .png
            timeout=5
        )
        time.sleep(10)  # wait 10 seconds before showing again
