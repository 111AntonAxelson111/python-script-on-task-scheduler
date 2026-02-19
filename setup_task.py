import os
import subprocess
import csv
import io
import sys
try:
    from easy_csv_logging import log
except:
    os.system("pip install easy-csv-logging")



def log_all_tasks():

    # Run schtasks and capture output
    result = subprocess.run(
        ["schtasks", "/query", "/fo", "CSV"],
        capture_output=True,
        text=True
    )

    # Parse CSV output
    reader = csv.reader(io.StringIO(result.stdout))

    # Skip header
    next(reader, None)

    for row in reader:
        task_name = row[0]
        log(task_name)




def create_batch_file_for_target(target_script_path):

    target_script_path = os.path.abspath(target_script_path)
    if not os.path.isfile(target_script_path):
        log("Script not found:  "+str( target_script_path))
        sys.exit(1)

    # get absolute directory from this current script
    setup_task_dir = os.path.dirname(os.path.abspath(__file__))
    log("setup_task_dir:  "+str(setup_task_dir))

    target_script_name = os.path.splitext(os.path.basename(target_script_path))[0]
    log("target_script_name:  "+str(target_script_name)) 

    target_batch_file_name = f"{target_script_name}.bat" 
    log("target_batch_file_name:  "+str(target_batch_file_name)) 

    target_batch_file_path = os.path.join(setup_task_dir, target_batch_file_name)
    log("target_batch_file_path  "+str(target_batch_file_path)) 
    

    # write batch file with current interpriter
    with open(target_batch_file_path, "w", encoding="utf-8") as f:
        f.write("@echo off\n")
        f.write(f'"{sys.executable}" "{target_script_path}"\n')
    log("batfile:")
    log(f'"{sys.executable}" "{target_script_path}"\n') 

    return target_batch_file_path




def create_task(batch_file_path):

    HH = 23 # replace this maybe
    MM = 0  # replace this maybe
    try: 
        HH = int(HH) 
        MM = int(MM) 
    except ValueError: 
        print("Hour and minute must be integers.") 
        sys.exit(1) 
    if not (0 <= HH <= 23): 
        print("Hour must be between 0 and 23.") 
        sys.exit(1) 
    if not (0 <= MM <= 59): 
        print("Minute must be between 0 and 59.") 
        sys.exit(1) 

    time_str = f"{HH:02d}:{MM:02d}"
    log("time_str:  "+ str(time_str))

    batch_script_name = os.path.splitext(os.path.basename(batch_file_path))[0]
    log("batch_script_name:  "+str(batch_script_name))

    task_name_time_str = time_str[0]+time_str[1]+"_"+time_str[3]+time_str[4]
    task_name = f"{batch_script_name}Task_{task_name_time_str}_"
    batch_file_path = os.path.abspath(batch_file_path)
    log("batch_file_path:  "+str(batch_file_path))

    # /TR must be quoted; embed quotes around the full path
    tr = f'"{batch_file_path}"'
    command = f'Schtasks /Create /TN "{task_name}" /TR {tr} /SC DAILY /ST {time_str} /F'

    log("tr:")
    log(f'"{batch_file_path}"')
    log("command:  "+ command)

    process = subprocess.run(command, shell=True, capture_output=True, text=True)

    if process.returncode == 0:
        log("Task scheduled successfully.")
    else:
        log("Failed to schedule task. Return code:  "+str( process.returncode))
        log("Stdout:  "+str( process.stdout.strip()))
        log("Stderr:  "+ str(process.stderr.strip()))

def main():
    for _ in range(30):log(" ")
    #target script path. This python script will be scheduled when it should run
    target_script_path = r"< write absolute path of python script toschedule >"
    log("target_script_path  "+ str(target_script_path))

    # Create the batch file in the same directory as this setup script
    batch_file_path = create_batch_file_for_target(target_script_path)
    log("Created batch file at:  "+ str(batch_file_path))

    log("now we create task")
    create_task(batch_file_path)

    for _ in range(5):log(" ")
    log("---")
    log("all tasks on os")
    log(" ")
    log_all_tasks()
    log(" ")
    log("---")

if __name__ == "__main__":
    main()
