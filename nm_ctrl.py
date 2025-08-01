import pyautogui
import time
import sys

minutes_to_run = int(sys.argv[1])
sleep_minutes = 1
sleep_seconds = 60 * sleep_minutes
#loops = minutes_to_run // sleep_minutes
#extra_time = minutes_to_run % sleep_minutes
#print(f'runmins: {minutes_to_run}')

for x in range(0, minutes_to_run, sleep_minutes):
    print(x, end='\r')
    time.sleep(sleep_seconds)
    if x % 5 != 0:
        pyautogui.press('shift')
    else:
        pyautogui.press('ctrl')
print(x)
print('DONE', end=' ')
print('!', end=' ')
print('!', end=' ')
print('!', end=' ')