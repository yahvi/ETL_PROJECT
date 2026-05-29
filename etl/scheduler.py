import schedule
import time
import os


def job():

    os.system(
        'python run_etl.py'
    )


schedule.every().day.at("09:00").do(job)

print("Scheduler started...")


while True:

    schedule.run_pending()

    time.sleep(1)