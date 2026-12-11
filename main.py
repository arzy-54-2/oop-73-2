# import module_1 as m
# from my_package.module_1 import add, test

# print(add(12, 12))
# print(test)
# import my_package
from my_package import * # __all__

# + __add__
# -
# ==


# print(add(13,143))
# test_obj = Hero()
# print(type(test_obj))

# print(random.randint(1, 10))

from colorama import Fore, Back, Style
print(Fore.RED + 'some red text')
print(Back.GREEN + 'and with a green background')
print(Style.DIM + 'and in dim text')
print(Style.RESET_ALL)
print('back to normal now')

import requests

r = requests.get('https://karwanqi.net/api/v1/external/china-receipts/?client_code=21')
print(r.status_code)
