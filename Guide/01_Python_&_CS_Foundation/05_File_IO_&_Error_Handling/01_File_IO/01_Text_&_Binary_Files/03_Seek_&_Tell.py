# 02. Seek & Tell

with open("00_Test_File") as f:
  print(f.read(10))
  f.seek(0)
  print(f.read(10))
  print(f.tell())

# 01. .seek() allows you to decide where to start returning ( Line 5 ).

# 02. .tell() return the amount of characters returned ( Line 7 ).
