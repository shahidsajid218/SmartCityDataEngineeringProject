from datetime import datetime

now =  datetime.now()
date_time_str = now.strftime("%d_%m_%Y_%H_%M_%S")
print(date_time_str)