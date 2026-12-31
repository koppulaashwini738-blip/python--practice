#predefined modules
import math
import random
import datetime
import os
import sys
import statistics
import re
marks=[20,30,40,50,35]
print("pi:",math.pi)
print("factorial:",math.factorial(5))
print("sqrt:",math.sqrt(625))
print(random.randint(1,100))
print(random.choice(["chintu","uday","sita"]))
today=datetime.datetime.now()
print("currentdate:",today.date())
print("current year:",today.year)
print("current time:",today.time())
print("os:",os.name)
print("pythonversion:",sys.version)
print("pythonplatform:",sys.platform)
print("mean:",statistics.mean(marks))
print("mode:",statistics.mode(marks))
print("variance:",statistics.variance(marks))
print("median:",statistics.median(marks))
print("minimum:",min(marks))
print("max:",max(marks))
text= "python is a programming language"
result=re.match("python:",text)
if result:
    print("match found")
else:
    print("match not found")    