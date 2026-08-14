import os 
import psutil
import time 
import threading
import subprocess
import platform
import json
import GPUtil

class features:
    def ram_detials():
        ram = psutil.virtual_memory()
        print(f"Ram Usage {ram.total / (1024**3):.2f}Gi")
        print(f"Total Ram Usage {ram.percent}%")
        print(f"Total Ram Used {ram.used / (1024**3):.2f}")
        print(f"total Ram Left {ram.available / (1024**3):.2f}")

    def GPU_detials():
        gpu = GPUtil.getGPUs()
        for gpu in gpus:
            print(f"GPU name : {gpu.name}")
            print(f"Total VRAM : {gpu.memoryTotal / (1024**3):.2f}Gi")
            print(f"VRam Used : {gpu.memoryUsed / (1024**3):.2f}Gi")
            print(f"VRam left : {gpu.memoryLeft / (1024**3):.2f}Gi")
            print(f"VRam Usage : {gpu.memoryUtil * 100:.1f}%")

    def swap_detials():
        swap = psutil.swap_memory()
        print(f"Total Swap Memory : {swap.total / (1024**3):.2f}Gi")
        print(f"Usage of Swap Memory : {swap.usage /(1024**3):.2f}Gi")
        print(f"Swap Memory Used : {swap.percent}%")

    def battery():
        battery = psutil.sensors_battery()

# Guard clause in case the machine has no battery (like a desktop PC)
        if battery is None:
            print("No battery detected on this system.")
        else:
    # 1. Percent Remaining
            print(f"Battery Level:  {battery.percent}%")

    # 2. Power Source Status
        if battery.power_plugged:
            print("Power Source:   Plugged In (Charging)")
        else:
            print("Power Source:   Running on Battery")

    # 3. Time Remaining Calculation
    # returns seconds, or psutil.POWER_TIME_UNLIMITED / POWER_TIME_UNKNOWN
        seconds_left = battery.secsleft
    
        if seconds_left == psutil.POWER_TIME_UNLIMITED:
            print("Time Remaining: Unlimited (Plugged In)")
        elif seconds_left == psutil.POWER_TIME_UNKNOWN:
            print("Time Remaining: Calculating or Unknown")
        else:
        # Convert seconds to hours and minutes
            hours = seconds_left // 3600
            minutes = (seconds_left % 3600) // 60
            print(f"Time Remaining: {hours}h {minutes}m")

    def operating_system_detials():
        print(platform.platform())

    def main_system():
        ui = """ 
        Select any operation : 
        1.RAM DATA 
        2.GPU DATA 
        3.BATTERY DETIALS 
        4.SYSTEM's DETIALS
        """
        print(ui)
        input("Press Enter to continue...")
        choice = str(input("Enter Your Choice : "))
        if choice in ["1" ,"2" "3", "4"]:
            if choice == "1":
                print(features.ram_detials())
            elif choice == "2":
                print(features.GPU_detials())
            elif choice == "3":
                print(features.battery())
            else:
                print(features.operating_system_detials())
        while choice not in ["1" , "2" , "3", "4"]:
            input("You Havent Selected a Valid Choice Press Enter to Continue...")
            os.system("clear")
            main_system()



features.main_system()
