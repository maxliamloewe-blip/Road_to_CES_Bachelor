# 04. *args & **kwargs 

def student(*courses,**student_info):
  return student_info
  print()
  return courses

courses = ["Mathematics","Physics","Computer Science"]
student_info = {"Name":"Tom","Age":18,"Favourite subject":"Computer Science"}

student()
