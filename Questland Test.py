# -*- encoding=utf8 -*-
__author__ = "Putra"

import time
import os
from airtest.core.api import *
from poco.drivers.ue4 import UE4Poco

# ==============================
# Setup
# ==============================
auto_setup(__file__)
poco = UE4Poco()

# Screenshot save path
SAVE_PATH = r"C:\Users\Putra\Documents\OuestLand"
if not os.path.exists(SAVE_PATH):
    os.makedirs(SAVE_PATH)


# ==============================
# Page Objects
# ==============================
class StagePage:
    go_to_stages_btn = Template(r"tpl1756457617801.png", record_pos=(-0.01, -0.359), resolution=(1080, 2400))
    fight_btn = Template(r"tpl1756457765950.png", record_pos=(0.169, 0.002), resolution=(1080, 2400))
    result_screen = Template(r"tpl1756457844161.png", record_pos=(0.001, -0.013), resolution=(1080, 2400))
    next_stage_btn = Template(r"tpl1756457906247.png", record_pos=(0.182, 0.404), resolution=(1080, 2400))
    loading_screen = Template(r"tpl1756457925197.png", record_pos=(0.018, 0.615), resolution=(1080, 2400))


class StageActions:
    @staticmethod
    def go_to_stage():
        touch(StagePage.go_to_stages_btn)

    @staticmethod
    def start_fight():
        touch(StagePage.fight_btn)

    @staticmethod
    def wait_for_loading(timeout=30):
        wait(StagePage.loading_screen, timeout=timeout)

    @staticmethod
    def verify_result():
        assert_exists(StagePage.result_screen, "Battle result screen not found!")

    @staticmethod
    def next_stage():
        touch(StagePage.next_stage_btn)

    @staticmethod
    def take_screenshot():
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(SAVE_PATH, f"result_{timestamp}.png")
        snapshot(filename=filename, msg="Stage completed successfully")
        print(f"[INFO] Screenshot saved: {filename}")


# ==============================
# Test Scenario
# ==============================
def run_stage_walkthrough():
    print("[INFO] Starting walkthrough...")

    # First run
    StageActions.go_to_stage()
    StageActions.start_fight()
    sleep(15)  # simulate fight duration
    StageActions.verify_result()
    StageActions.take_screenshot()

    # Loop through next stages
    while True:
        StageActions.next_stage()
        StageActions.wait_for_loading()
        sleep(15)  # simulate fight duration
        StageActions.verify_result()
        StageActions.take_screenshot()


# ==============================
# Main
# ==============================
if __name__ == "__main__":
    run_stage_walkthrough()
