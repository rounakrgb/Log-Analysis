import re
from collections import Counter

logs = [
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:15:32","Url":"GET /api/users HTTP/1.1","status": 200},
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:16:01","Url":"POST /login HTTP/1.1","status": 404},
    {"ip": "10.0.0.5","date":"30/Jan/2026","Time":"10:16:45","Url":"GET /api/users HTTP/1.1","status": 200},
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:17:10","Url":"GET /dashboard HTTP/1.1","status": 200}
]
#Total logs processeed
print("The total number of logs processed are:", len(logs))

#Finding occurence of each log levels

status_log = {}
for log in logs:
    state = log["status"]
    if state in status_log:
        status_log[state] +=1
    else:
        status_log[state] = 1    
  



print("The log status lies are:",status_log)      

#Filtering logs by log levels
Status_code = {"All":0,"Warning":0,"Error":0,"Debug":0,"Info":0,"Trace":0,"Fatal":0,"Off":0}

#Counting the frequency of log levels  
for port in status_log:
    #print(port)
    if 200<= port <= 399:
        Status_code['Info'] += status_log[port]
    elif 400<= port<=499:
        Status_code['Error'] += status_log[port]
    elif 500<= port <= 599:
        Status_code['Warning'] += status_log[port]
    else:
        continue          
        
print("The Status code of the log files are :", Status_code)

#Finding most active users by UserId Frequency

fUser_id = {}
for log in logs:
    ip = log["ip"]
    fUser_id[ip] = fUser_id.get(ip, 0) + 1

print("the most accessed user is : ",max(fUser_id))

            
        
        


             