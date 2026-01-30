

#Total logs processeed

def total_logs(logs):
    
    return len(logs)

#Finding occurence of each log levels

def Log_occurence(logs):
    
    status_log = {}
    for log in logs:
        state = log["status"]
        if state in status_log:
            status_log[state] +=1
        else:
            status_log[state] = 1    
  
    return status_log


#Filtering logs by log levels

def filtering_logs(status_log):
    
    Status_code = {"Warning":0,"Error":0,"Info":0}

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
            
    return Status_code

#Finding most active users by UserId Frequency
def frequent_user(logs):
    fUser_id = {}
    for log in logs:
        ip = log["ip"]
        fUser_id[ip] = fUser_id.get(ip, 0) + 1

    return fUser_id

def Freq_user(most_frequent_user):
    max_repeated =None
    max_one = 0
    for ip in most_frequent_user:
        if most_frequent_user[ip] > max_one:
            max_one = most_frequent_user[ip]
            max_repeated = max_one
        return max_repeated 


logs = [
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:15:32","Url":"GET /api/users HTTP/1.1","status": 200},
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:16:01","Url":"POST /login HTTP/1.1","status": 404},
    {"ip": "10.0.0.5","date":"30/Jan/2026","Time":"10:16:45","Url":"GET /api/users HTTP/1.1","status": 200},
    {"ip": "127.0.0.1","date":"30/Jan/2026","Time":"10:17:10","Url":"GET /dashboard HTTP/1.1","status": 200}
]
total_no_of_logs = total_logs(logs)
status_log = Log_occurence(logs)
status_code = filtering_logs(status_log)
most_frequent_user = frequent_user(logs)  
       
        
print("The total number of logs given by list of dictionary are", total_no_of_logs, end = "\n")
print("Status_logs: ",status_log)
print("Status_code: ",status_code)      
print("Most frequently used log user is : ",most_frequent_user)


             