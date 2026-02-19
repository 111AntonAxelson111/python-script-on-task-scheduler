**reminder.py:**
reminder.py is an script that does its thing normaly

**reminder.bat:**
reminder.bat is in folder that is Path in enviroment variables. This make it so you can write "reminder" in an windows terminal and the script starts from everywhere.

**setup_task.py:**
Then we have "setup_task.py" this should not be placed in same directory as reminder.bat. It will create and refer to an file with same name. What "setup_task.py" does is that you enter a time and an target script like reminder.py, then it will schedule the script in windows task scheduler. After the script will start running every day at that time

**setup_task_gui.py:**
This is same as setup_task but you can browser your files in your computer to find a script to schedule. Also there comes an window where you write when task should be scheduled
