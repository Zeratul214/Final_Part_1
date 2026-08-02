from datetime import datetime, timedelta

# Testing datetime module
print(datetime.now())
print(datetime.now() - timedelta(hours=4))

# Trying to format the datetime object
now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))