# from abc import ABC,abstractmethod
# class paymentproccess(ABC):
#     @abstractmethod
#     def pay(self,amount):
#         pass
#     def details(self):
#         print("all details are given")
# # h1=paymentproccess()
# class internet(paymentproccess):
#     def pay(self,amount):
#         pass
# h1=internet()

# class p:
#     def  __init__(self):
#         print("hii not tryles")
#     def add(self,a,b):
#         return a+b+1
#     def sub(self,a,b):
#         return a-b
    
# class c(p):
#     def __init__(self):
#         super().__init__()
#         print("this is tryles")
#     def mul(self,a,b):
#         return a*b
#     def add(self,a,b):
#         res=super().add(a,b)
#         return res
# h1=c()
# print(h1.add(9,2))

# class car:
#     def __init__(self,car_name,car_num):
#         self.car_name=car_name
#         self.__car_num=car_num
#         print("new car ")
#     def get_carname(self):
#         return self.car_name,self.__car_num
#     def set_carnum(self,other):
#         self.__car_num=other
#         return self.__car_num
# h1=car('tata','6300')
# print(h1.__car_num)
# print(h1.get_carname())
# print(h1.set_carnum(90))

import requests

# # Example API
# url = "https://jsonplaceholder.typicode.com/posts/1"

# response = requests.get(url)
# print(response.status_code)
# # Check status
# if response.status_code == 200:
#     print("Success!")
#     print(response.json())   # parse JSON response
# else:
#     print("Failed:", response.status_code)
import requests

url = "https://jsonplaceholder.typicode.com/posts"
params = {"userId": 1}   # filter posts by userId

response = requests.get(url, params=params)
print(response.json())
