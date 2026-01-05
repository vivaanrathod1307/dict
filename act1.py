student={'id1':{'name':'Vivaan','class':'5','sub_int':['evs','robotics']},'id2':{'name':'kajal','class':'5','sub_int':['evs','eng']},'id1':{'name':'Vivaan','class':'5','sub_int':['evs','robotics']}}
result={}
for key,value in student.items():
    if value not in result.values():
        result[key]=value
print(result)