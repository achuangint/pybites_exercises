#from nltk.misc.wordfinder import step


# from pathlib import Path
#
#
# def wc(file_ : Path):
#     """Takes an absolute file path/name, calculates the number of
#        lines/words/chars, and returns a string of these numbers + file, e.g.:
#        3 12 60 /tmp/somefile
#        (both tabs and spaces are allowed as separator)"""
#     line_count, word_count, char_count = 0, 0, 0
#     with open(file_,'rb') as input_file:
#         for l in input_file:
#             line_count += 1
#             char_count += len(l)
#             word_list =  l.split()
#             word_count += len(word_list)
#
#     return f"{line_count} {word_count} {char_count} {file_.name}"
#
#
# if __name__ == '__main__':
#     # make it work from cli like original unix wc
#     import sys
#     print(wc(sys.argv[1]))
#
#
# from pathlib import Path
# from typing import List
#
#
# def tail(filepath: Path, n: int) -> List[str]:
#     """
#     Similate Unix' "tail -n" command:
#     - Read in the file ("filepath").
#     - Parse it into a list of lines, stripping trailing newlines.
#     - Return the last "n" lines.
#     """
#     with open(filepath, 'r') as input_file:
#         lines = [l.strip() for l in input_file.readlines()]
#         return lines[-n:]
#
#
# text = 'abc'.lstrip('')
# import math
#
# def round_even(number):
#     """Takes a number and returns it rounded even"""
#     if (math.ceil(number) - number) > (number- math.floor(number)):
#         return math.floor(number)
#     elif (math.ceil(number) - number) < (number- math.floor(number)):
#         return math.ceil(number)
#     elif math.ceil(number)%2==0:
#         return math.ceil(number)
#     else:
#         return math.floor(number)
#
# from datetime import datetime
#
# THIS_YEAR = 2018
#
# def years_ago(date):
#     """Receives a date string of 'DD MMM, YYYY', for example: 8 Aug, 2015
#        Convert this date str to a datetime object (use strptime).
#        Then extract the year from the obtained datetime object and subtract
#        it from the THIS_YEAR constant above, returning the int difference.
#        So in this example you would get: 2018 - 2015 = 3"""
#
#     dt = datetime.strptime(date,"%d %b, %Y")
#     return THIS_YEAR - dt.year
#
#
# def convert_eu_to_us_date(date):
#     """Receives a date string in European format of dd/mm/yyyy, e.g. 11/03/2002
#        Convert it to an American date: mm/dd/yyyy (in this case 03/11/2002).
#        To enforce the use of datetime's strptime / strftime (over slicing)
#        the tests check if a ValueError is raised for invalid day/month/year
#        ranges (no need to code this, datetime does this out of the box)"""
#     dt = datetime.strptime(date, "%d/%m/%Y")
#     return dt.strftime("%m/%d/%Y")
#
# import requests
#
# CAR_DATA = 'https://bites-data.s3.us-east-2.amazonaws.com/cars.json'
#
# # pre-work: load JSON data into program
#
# with requests.Session() as s:
#     data = s.get(CAR_DATA).json()
#
# import json
# from collections import Counter
#
# example_data = [{"id":1,"automaker":"Dodge","model":"Ram Van 1500","year":1999},
#    {"id":2,"automaker":"Chrysler","model":"Town & Country","year":2002},
#    {"id":3,"automaker":"Porsche","model":"Cayenne","year":2008},
#   ]
#
# year = 2006
# model_list =[car_dict.get("automaker") for car_dict in data if car_dict.get("year")==year]
# results = Counter(model_list).most_common(1)[0][0]
#
# models =set(car_dict.get("model") for car_dict in data if car_dict.get("year")==year and car_dict.get("automaker")=='Nissan')
#
# import re
# str1 ='https://www.amazon.co.uk/Pragmatic-Programmer-Andrew-Hunt/dp/020161622X'
#
# re_pattern = re.compile(r"\S+/dp/(?P<dp>\w+)/?")
# match_result = re.search(re_pattern, str1)
# dp_str = match_result.group("dp")
# f"http://www.amazon.com/dp/{dp_str}/?tag=pyb0f-20"
# print(dp_str)
#
# str1.split('dp/')

#
# """
# Write a function which checks the red blood cell compatibility between donor and recipient.
# https://en.wikipedia.org/wiki/Blood_type#Red_blood_cell_compatibility
# For simplicity, the appearance of 8 basic types of blood is considered.
# The input of blood type can be in the form of:
#     pre defined Bloodtype enum e.g.: Bloodtype.ZERO_NEG
#     value of the pre-defined Bloodtype 0..7
#     pre defined text  e.g. "0-", "B+", "AB+", ...
#     If input value is not a required type TypeError is raised.
#     If input value is not in defined interval ValueError is raised.
# Keywords: enum, exception handling, multi type input
# """
# import string
#
# from import_close_day_balance import title

# import numpy as np

# import datetime
# import itertools
# import re
# import typing
# from itertools import count
# from operator import itemgetter
#
# import bs4.element
# from nbclient.exceptions import timeout_err_msg
# from sqlalchemy import false
#
# from alkami_profile_time import directory

# from collections import deque, OrderedDict
# from csv import DictReader
# from axiom_cd import result


#
# from enum import Enum
#
#
# class Bloodtype(Enum):
#     ZERO_NEG = 0
#     ZERO_POS = 1
#     B_NEG = 2
#     B_POS = 3
#     A_NEG = 4
#     A_POS = 5
#     AB_NEG = 6
#     AB_POS = 7
#
#
# blood_type_text = {
#     "0-": Bloodtype.ZERO_NEG,
#     "0+": Bloodtype.ZERO_POS,
#     "B-": Bloodtype.B_NEG,
#     "B+": Bloodtype.B_POS,
#     "A-": Bloodtype.A_NEG,
#     "A+": Bloodtype.A_POS,
#     "AB-": Bloodtype.AB_NEG,
#     "AB+": Bloodtype.AB_POS,
# }
#
# def check_typ(obj):
#     if not isinstance(obj,(Enum,str,int)):
#         raise TypeError
#
#     if type(obj) == int and (obj < 0 or obj > 7):
#         raise ValueError
#
#     if type(obj) == str and (obj not in blood_type_text.keys() ):
#         raise ValueError
#
# def convert_type(obj):
#     if isinstance(obj, Enum):
#         return obj.value
#
#     elif type(obj) == str:
#         return blood_type_text[obj].value
#
#     else:
#         return obj
#
# # complete :
# def check_bt(donor, recipient):
#     """ Checks red blood cell compatibility based on 8 blood types
#         Args:
#         donor (int | str | Bloodtype): red blood cell type of the donor
#         recipient (int | str | Bloodtype): red blood cell type of the recipient
#         Returns:
#         bool: True for compatability, False otherwise.
#     """
#     check_typ(donor)
#     check_typ(recipient)
#
#     donor = convert_type(donor)
#     recipient =  convert_type(recipient)
#
#     return all(num >= 0 for num in _particular_antigen_comp(donor, recipient))
#
#
# # hint
# def _particular_antigen_comp(donor: int, recipient: int) -> tuple:
#     """Returns a particalar antigen compatibility, where each tuple member
#     marks a compatibility for a particular antigen  (A, B, Rh-D).
#     If tuple member is non-negative there is a compatibility.
#     For red blood cell compatibility is required that
#     all tuple members are non-negative (i.e. compatibility for all 3 antigens).
#     0- bloodtype is represented as 0 ; AB+ is represented as 7; see Bloodtype enum
#     Examples:
#     _particular_antigen_comp(0, 7) -> (1, 1, 1)    0- can donate to AB+
#     _particular_antigen_comp(1, 3) -> (0, 1, 0)    0+ can donate to B+
#     _particular_antigen_comp(2, 5) -> (1, -1, 1)   B+ cannot donate to A+
#     _particular_antigen_comp(7, 0) -> (-1, -1, -1) AB+ cannot donate to 0-
#     """
#     return (
#         ((recipient // 4) % 2) - ((donor // 4) % 2),
#         ((recipient // 2) % 2) - ((donor // 2) % 2),
#         (recipient % 2) - (donor % 2),
#     )
#
# NOT_FOUND = "Not found"
#
# group1 = {'tim': 30, 'bob': 17, 'ana': 24}
# group2 = {'ana': 26, 'thomas': 64, 'helen': 26}
# group3 = {'brenda': 17, 'otto': 44, 'thomas': 46}
#
#
# def get_person_age(name):
#     """Look up name (case insensitive search) and return age.
#        If name in > 1 dict, return the match of the group with
#        greatest N (so group3 > group2 > group1)
#     """
#     if type(name) != str:
#         return NOT_FOUND
#     lookup = [dictionary.get(name.lower()) for dictionary in (group1, group2, group3)]
#     result = list(filter(lambda x: x, lookup))
#     return result[-1] if len(result) >0 else NOT_FOUND
#
# def get_person_age(name):
#     """Look up name (case insensitive search) and return age.
#        If name in > 1 dict, return the match of the group with
#        greatest N (so group3 > group2 > group1)
#     """
#     name = name.lower() if isinstance(name, str) else name
#     # search goes in order of addition so as per requirements
#     # we insert groups from gt (#3) to lt (#1)
#     m = ChainMap(group3, group2, group1)
#     return m.get(name, NOT_FOUND)
# print(get_person_age('tim'))
#
# def sort_words_case_insensitively(words :list[str]):
#     """Sort the provided word list ignoring case, and numbers last
#        (1995, 19ab = numbers / Happy, happy4you = strings, hence for
#         numbers you only need to check the first char of the word)
#     """
#
#     return sorted(words,key= lambda word: ( word[0].isdigit() , word.casefold()))
# #
#
#
# sorted([(True,4  ), (False,3  ), (True, 6)],reverse=True)
#
# from datetime import datetime
# import re
#
# date_pattern = re.compile(r"Heritage.+_(?P<date>.+).csv")
#
# def get_process_date(file_name: str) -> int:
#     """Returns the processDate for a given csv file.
#     ProcessDate is needed for
#     Example file name: HeritageFCU_OLB.EDTOUT.VISEQSCR.OUTPUT_mm.dd.yyyy.csv
#     Example ProcessDate 20241106
#     """
#     match_result = re.search(date_pattern, file_name)
#     dt_str = match_result.group("date")
#     if dt_str is None:
#         print(f"Unable to parse process date:{file_name}")
#     date_obj = datetime.strptime(dt_str,"%m.%d.%Y")
#     return int(date_obj.strftime("%Y%m%d"))
#
# print(get_process_date('HeritageFCU_OLB.EDTOUT.VISEQSCR.OUTPUT_3.4.2024.csv'))
# import math
# # math.ceil(2.4)
# # math.floor(2.59)
#
# def round_up_or_down(transactions, up=True):
#     """Round the list of transactions passed in.
#        If up=True (default) round up, else round down.
#        Return a new list of rounded values
#     """
#     func = math.ceil if up else math.floor
#     return [func(transaction) for transaction in transactions]
#
# import os
#
#
#
# def count_dirs_and_files(directory='.'):
#     """Count the amount of of directories and files in passed in "directory" arg.
#        Return a tuple of (number_of_directories, number_of_files)
#     """
#     dir_count = 0
#     file_count = 0
#     for root, dirs, names in os.walk(top=directory):
#         dir_count += len(dirs)
#         file_count += len(names)
#     return dir_count, file_count
#
# from typing import List
#
# import re
# DEFAULT_SHELL = 'bash'
# # https://github.com/avar/git-anyonecanedit-etc/blob/master/passwd
# PASSWD_OUTPUT = """root:x:0:0:root:/root:/bin/bash
# daemon:x:1:1:daemon:/usr/sbin:/bin/sh
# bin:x:2:2:bin:/bin:/bin/sh
# sys:x:3:3:sys:/dev:/bin/sh
# sync:x:4:65534:sync:/bin:/bin/sync
# games:x:5:60:games:/usr/games:/bin/sh
# man:x:6:12:man:/var/cache/man:/bin/sh
# lp:x:7:7:lp:/var/spool/lpd:/bin/sh
# mail:x:8:8:mail:/var/mail:/bin/sh
# news:x:9:9:news:/var/spool/news:/bin/sh
# uucp:x:10:10:uucp:/var/spool/uucp:/bin/sh
# proxy:x:13:13:proxy:/bin:/bin/sh
# www-data:x:33:33:www-data:/var/www:/bin/sh
# backup:x:34:34:backup:/var/backups:/bin/sh
# list:x:38:38:Mailing List Manager:/var/list:/bin/sh
# irc:x:39:39:ircd:/var/run/ircd:/bin/sh
# gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/bin/sh
# nobody:x:65534:65534:nobody:/nonexistent:/bin/sh
# libuuid:x:100:101::/var/lib/libuuid:/bin/sh
# Debian-exim:x:101:103::/var/spool/exim4:/bin/false
# statd:x:102:65534::/var/lib/nfs:/bin/false
# sshd:x:103:65534::/var/run/sshd:/usr/sbin/nologin
# ftp:x:104:65534::/home/ftp:/bin/false
# messagebus:x:105:106::/var/run/dbus:/bin/false
# mysql:x:106:107:MySQL Server,,,:/var/lib/mysql:/bin/false
# avar:x:1000:1000::/home/avar:/bin/bash
# chad:x:1001:1001::/home/chad:/bin/bash
# git-svn-mirror:x:1002:1002:Git mirror,,,:/home/git-svn-mirror:/bin/bash
# gerrit2:x:1003:1003:Gerrit User,,,:/home/gerrit2:/bin/bash
# avahi:x:107:108:Avahi mDNS daemon,,,:/var/run/avahi-daemon:/bin/false
# postfix:x:108:112::/var/spool/postfix:/bin/false
# ssh-rsa:x:1004:1004::/home/ssh-rsa:/bin/bash
# artagnon:x:1005:1005:Ramkumar R,,,,Git GSOC:/home/artagnon:/bin/bash"""
#
# def get_users_for_shell(passwd_output: str = PASSWD_OUTPUT,
#                         grep_shell: str = DEFAULT_SHELL) -> List[str]:
#     """Match the passwd_output string for users with grep_shell.
#        Return a list of users.
#     """
#     lines = passwd_output.splitlines()
#     return [line.split(":")[0] for line in lines if line.split("/")[-1]==grep_shell]
#

#
# def get_users_for_shell(passwd_output: str = PASSWD_OUTPUT,
#                         grep_shell: str = DEFAULT_SHELL) -> List[str]:
#     """Match the passwd_output string for users with grep_shell.
#        Return a list of users.
#     """
#     output = []
#     lines = passwd_output.splitlines()
#     for line in lines:
#         if line.split("/")[-1] == grep_shell:
#             output.append(line.split(":")[0])
#     return output

#
# def get_users_for_shell(passwd_output: str = PASSWD_OUTPUT,
#                         grep_shell: str = DEFAULT_SHELL) -> List[str]:
#     """Match the passwd_output string for users with grep_shell.
#        Return a list of users.
#     """
#     pattern = r"^(?P<user>[-A-Za-z0-9]+):.+/(?P<shell>\w+)$"
#     output = []
#     lines = passwd_output.splitlines()
#     for line in lines:
#         result = re.match(pattern, line)
#         if result and result.group("shell") == grep_shell:
#             output.append(result.group("user"))
#     return output
# get_users_for_shell()
#
# class User:
#     """A User class
#        (Django's User model inspired us)
#     """
#
#     def __init__(self, first_name, last_name):
#         """Constructor, base values"""
#         self.first_name = first_name
#         self.last_name = last_name
#
#     @property
#     def get_full_name(self):
#         """Return first and last name separated by a whitespace
#            and using title case for both.
#         """
#         return f'{self.first_name.title().strip()} {self.last_name.title().strip()}'
#
#
#
#
#     @property
#     def username(self):
#         """A username consists of the first char of
#            the user's first_name and the first 7 chars
#            of the user's last_name, both lowercased.
#
#            If this is your first property, check out:
#            https://pybit.es/articles/property-decorator/
#         """
#         # TODO 2: you code
#         return f"{self.first_name[0].lower()}{self.last_name.lower()[0:7]}"
#
#     # TODO 3: you code
#     #
#     # add a __str__ and a __repr__
#     # see: https://stackoverflow.com/a/1438297
#     # "__repr__ is for devs, __str__ is for customers"
#     #
#     # see also TESTS for required output
#
#     def __str__(self):
#         return f"{self.get_full_name} ({self.username})"
#
#     def __repr__(self):
#         """Don't hardcode the class name, hint: use a
#            special attribute of self.__class__ ...
#         """
#         class_name = self.__class__.__name__
#         return f"{class_name}('{self.first_name}', '{self.last_name}')"
# def convert(value: float, fmt: str) -> float:
#     """Converts the value to the designated format.
#
#     :param value: The value to be converted must be numeric or raise a TypeError
#     :param fmt: String indicating format to convert to
#     :return: Float rounded to 4 decimal places after conversion
#     """
#     value_type = type(value)
#     fmt=fmt.lower()
#     if (value_type != int) and (value_type != float):
#         raise TypeError
#
#     if fmt!='cm' and fmt!='in':
#         raise ValueError
#
#     if fmt=='cm':
#         return round(value * 2.54, 4)
#
#     if fmt=='in':
#         return round(value * 0.39370079,4)

#
# def convert(value: float, fmt: str) -> float:
#     """Converts the value to the designated format.
#
#     :param value: The value to be converted must be numeric or raise a TypeError
#     :param fmt: String indicating format to convert to
#     :return: Float rounded to 4 decimal places after conversion
#     """
#     fmt = fmt.lower()
#
#     if fmt not in FORMATS.keys():
#         raise ValueError(f"{fmt} is an unsupported format!")
#
#     try:
#         return round(value * FORMATS[fmt], 4)
#     except TypeError as e:
#         raise TypeError(f"{e} must be a numeric!")
#
# from functools import partial
#
# # create 2 partials:
# # - 'rounder_int' rounds to int (0 places)
# # - 'rounder_detailed' rounds to 4 places
# rounder_int = partial(round) # you code
# rounder_detailed = partial(round, ndigits=4) # you code
#
# rounder_int(23)
#
# WHITE, BLACK = ' ', '#'
#
#
# def create_chessboard(size=8):
#     """Create a chessboard with of the size passed in.
#        Don't return anything, print the output to stdout"""
#     for i in range(size // 2):
#         print_row(indent=True, n_stars= size // 2)
#         print_row(indent=False, n_stars = size//2)
#
# def print_row(indent:bool, n_stars):
#     star_str = " ".join([ '#' for i in range(n_stars)])
#     indent_str = ' ' + star_str if indent else star_str + ' '
#     print(indent_str)
#
# create_chessboard(8)
#
# from collections import defaultdict
#
# from jedi.parser_utils import find_statement_documentation
#
# # fake data from https://www.mockaroo.com
# data = """last_name,first_name,country_code
# Watsham,Husain,ID
# Harrold,Alphonso,BR
# Apdell,Margo,CN
# Tomblings,Deerdre,RU
# Wasielewski,Sula,ID
# Jeffry,Rudolph,TD
# Brenston,Luke,SE
# Parrett,Ines,CN
# Braunle,Kermit,PL
# Halbard,Davie,CN"""
#
#
# def group_names_by_country(data: str = data) -> defaultdict:
#     countries = defaultdict(list)
#     lines = data.splitlines()
#     for line in lines[1:]:
#         last_name, first_name, country_code = line.split(",")
#         countries[country_code].append(f"{first_name} {last_name}")
#     return countries

# import bisect
#
#
# class OrderedList:
#
#     def __init__(self):
#         self._numbers = []
#
#     def add(self, num):
#         # you complete
#         #bisect.insort(self._numbers, num)
#         indx=bisect.bisect(self._numbers, num)
#         self._numbers.insert(indx, num )
#
#     def __str__(self):
#         return ', '.join(str(num) for num in self._numbers)
#
# import os
# import statistics
# from urllib.request import urlretrieve
#
# TMP = os.getenv("TMP", "/tmp")
# S3 = 'https://bites-data.s3.us-east-2.amazonaws.com/'
# DATA = 'testfiles_number_loc.txt'
# STATS = os.path.join(TMP, DATA)
# if not os.path.isfile(STATS):
#     urlretrieve(os.path.join(S3, DATA), STATS)
#
# STATS_OUTPUT = """
# Basic statistics:
# - count     : {count:7d}
# - min       : {min_:7d}
# - max       : {max_:7d}
# - mean      : {mean:7.2f}
#
# Population variance:
# - pstdev    : {pstdev:7.2f}
# - pvariance : {pvariance:7.2f}
#
# Estimated variance for sample:
# - count     : {sample_count:7.2f}
# - stdev     : {sample_stdev:7.2f}
# - variance  : {sample_variance:7.2f}
# """

#
# def get_all_line_counts(data: str = STATS) -> list:
#     """Get all 186 line counts from the STATS file,
#        returning a list of ints"""
#     # TODO 1: get the 186 ints from downloaded STATS file
#     with open(data, 'r') as f:
#         return [int(line.split()[0]) for line in f]
#
#
# def create_stats_report(data=None):
#     if data is None:
#         # converting to a list in case a generator was returned
#         data = list(get_all_line_counts())
#
#     # taking a sample for the last section
#     sample = list(data)[::2]
#
#     # TODO 2: complete this dict, use data list and
#     # for the last 3 sample_ variables, use sample list
#     stats = dict(count=len(data),
#                  min_=min(data),
#                  max_=max(data),
#                  mean=statistics.mean(data),
#                  pstdev=statistics.pstdev(data),
#                  pvariance=statistics.pvariance(data),
#                  sample_count=len(sample),
#                  sample_stdev=statistics.stdev(sample),
#                  sample_variance=statistics.variance(sample),
#                  )
#
#     return STATS_OUTPUT.format(**stats)
#
# print(create_stats_report())
#
# IGNORE_CHAR = 'b'
# QUIT_CHAR = 'q'
# MAX_NAMES = 5

#
# def filter_names(names:list[str]) -> list[str]:
#     filtered_list=[]
#     for name in names:
#         if name[0] == QUIT_CHAR or len(filtered_list)==5:
#             break
#         if name[0] == IGNORE_CHAR or not name.isalpha():
#             continue
#         filtered_list.append(name)
#     return filtered_list

#
# def filter_names(names:list[str]) -> str:
#     count = 0
#     for name in names:
#         if name[0] == QUIT_CHAR or count==5:
#             return
#         if name[0] == IGNORE_CHAR or not name.isalpha():
#             return
#         count += 1
#         yield name
#
#
# import logging
# from typing import Callable
#
# logger = logging.getLogger("pybites_logger")
#
# DEBUG = logger.debug
# INFO = logger.info
# WARNING = logger.warning
# ERROR = logger.error
# CRITICAL = logger.critical
#
#
# def log_it(level: Callable, msg: str) -> None:
#     level(msg)
#
#
# if __name__ == "__main__":
#     log_it(DEBUG, "This is a debug message.")
#     log_it(INFO, "This is an info message.")
#     log_it(WARNING, "This is a warning message.")
#     log_it(ERROR, "This is an error message.")
#     log_it(CRITICAL, "This is a critical message.")
#
# import itertools
#
# def find_number_pairs(numbers, N=10):
#     combinations = itertools.combinations(numbers, 2)
#     return [ combo for combo in combinations if (combo[0] + combo[1] ==N) ]
# def sum_numbers(numbers:list[int]) -> int:
#     """Sums numbers
#
#     :param numbers: a list of numbers
#     :type numbers: list
#     :raises TypeError: if not all numeric values passed in
#     :return: sum of numbers
#     :rtype: int
#     """
#
# def countdown():
#     """Write a generator that counts from 100 to 1"""
#     return (i for i in range(100,0,-1) )

# import re
#
#
# def validate_license(key: str) -> bool:
#     """Write a regex that matches a PyBites license key
#        (e.g. PB-U8N435EH-PG65PW87-IXPWQG5T-898XSZI4)
#     """
#     pattern = r'^PB(?:-[A-Z0-9]{8}){4}$'
#     return bool(re.search(pattern, key))
# from functools import wraps
#
# UPPER_SLICE = "=== Upper bread slice ==="
# LOWER_SLICE = "=== Lower bread slice ==="
#
#
# def sandwich(func):
#     """Write a decorator that prints UPPER_SLICE and
#        LOWER_SLICE before and after calling the function (func)
#        that is passed in  (@wraps is to preserve the original
#        func's docstring)
#     """
#     @wraps(func)
#     def wrapped(*args, **kwargs):
#         print(UPPER_SLICE)
#         func(*args, **kwargs)
#         print(LOWER_SLICE)
#     return wrapped
#
#
# @sandwich
# def sayhello():
#     print("Hello")
#
#
# sayhello()
#
# @sandwich
# def add(x,y):
#     return x+y
# add(3,4)
# PYBITES = "pybites"
#
# def convert_pybites_chars(text:str):
#     """Swap case all characters in the word pybites for the given text.
#        Return the resulting string."""
#
#     return ''.join([letter.swapcase() if letter.lower() in PYBITES.lower() else letter for letter in text ])

#
# print(convert_pybites_chars("Hello"))
# print(convert_pybites_chars(PYBITES))
#
# import re
# from typing import List
#
# # https://stackoverflow.com/a/43147265
# # just for exercise sake, real life use emoji lib
# IS_EMOJI = re.compile(r'[^\w\s,]')
#
#
# def get_emoji_indices(text: str) -> List[int]:
#     """Given a text return indices of emoji characters"""
#     return [i for i, t in enumerate(text) if re.search(IS_EMOJI,t)]
#
# from functools import cache
#
# @cache
# def fib(n):
#    if n < 0:
#         raise ValueError
#    elif n in (0, 1):
#        return n
#    else:
#        return fib(n-1) + fib(n-2)
#

#
# from typing import List
#
# def list_to_decimal(nums: List[int]) -> int:
#     """Accept a list of positive integers in the range(0, 10)
#        and return a integer where each int of the given list represents
#        decimal place values from first element to last.  E.g
#         [1,7,5] => 175
#         [0,3,1,2] => 312
#         Place values are 10**n where n represents the digit position
#         Eg to calculate 1345, we have 5 1's, 4 10's, 3 100's and 1 1000's
#         1,     3  ,  4  , 5
#         1000's, 100's, 10's, 1's
#     """
#     for num in nums:
#         if isinstance(num, bool) or not isinstance(num, int):
#             raise TypeError
#         elif not num in range(0, 10):
#             raise ValueError
#
#     return int(''.join(map(str, nums)))
#
# WORKOUTS = {'mon': 'upper body #1',
#             'tue': 'lower body #1',
#             'wed': '30 min cardio',
#             'thu': 'upper body #2',
#             'fri': 'lower body #2'}
#
#
# def print_workout_days(workout: str, my_workouts: dict = WORKOUTS) -> None:
#     """Print the days (comma separated and title cased) of my_workouts
#        that (partially) match the workout string passed in. If no
#        workout matches, print 'No matching workout'
#     """
#     days = [day.title() for day, wo in my_workouts.items()
#             if workout.lower() in wo.lower()]
#     print(', '.join(days) if days else 'No matching workout')
#
# import string
# import numpy as np
# import pandas as pd
#
#
# def basic_series() -> pd.Series:
#     """Create a pandas Series containing the values 1, 2, 3, 4, 5
#     Don't worry about the indexes for now.
#     The name of the series should be 'Fred'
#     """
#     return pd.Series(range(1,6), name='Fred')
#
#
#
# def float_series() -> pd.Series:
#     """Create a pandas Series containing the all the values
#     from 0.000 -> 1.000 e.g. 0.000, 0.001, 0.002... 0.999, 1.000
#     Don't worry about the indexes or the series name.
#     """
#     return pd.Series(np.linspace(0,1,1001))
#
#
# def alpha_index_series() -> pd.Series:
#     """Create a Series with values 1, 2, ... 25, 26 of type int64
#     and add an index with values a, b, ... y, z
#     so index 'a'=1, 'b'=2 ... 'y'=25, 'z'=26
#     Don't worry about the series name.
#     """
#     return pd.Series(range(1,27), index=(c for c in string.ascii_lowercase))
#
#
#
# def object_values_series() -> pd.Series:
#     """Create a Series with values A, B, ... Y, Z of type object
#     and add an index with values 101, 102, ... 125, 126
#     so index 101='A', 102='B' ... 125='Y', 126='Z'
#     Don't worry about the series name.
#     """
#     return pd.Series(data=(c for c in string.ascii_uppercase),
#                      index=range(101,127))
#
# import numpy as np
# import pandas as pd
#
#
# def return_at_index(ser: pd.Series, idx: int) -> object:
#     """Return the Object at the given index of the Series
#     If you want to be extra careful catch and raise an error if
#        the index does not exist.
#     """
#     return ser[idx]
#
#
# def get_slice(ser: pd.Series, start: int, end: int) -> pd.core.series.Series:
#     """Return the slice of the given Series in the range between
#     start and end.
#     """
#     return ser[start:end]
#
#
# def get_slice_inclusive(ser: pd.Series,
#                         start: int, end: int) -> pd.core.series.Series:
#     """Return the slice of the given Series in the range between
#     start and end inclusive.
#     """
#     return ser[start:end+1]
#
#
# def return_head(ser: pd.Series, num: int) -> pd.core.series.Series:
#     """Return the first num elements of the given Series.
#     """
#     return ser.head(num)
#
#
#
# def return_tail(ser: pd.Series, num: int) -> pd.core.series.Series:
#     """Return the last num elements of the given Series.
#     """
#     return ser.tail(num)
#
#
# def get_index(ser: pd.Series) -> pd.core.indexes.base.Index:
#     """Return all indexes of the given Series.
#     """
#     return ser.index
#
#
# def get_values(ser: pd.Series) -> np.ndarray:
#     """Return all the values of the given Series.
#     """
#     return ser.values
#
#
# def get_every_second_indexes(ser: pd.Series,
#                              even_index=True) -> pd.core.series.Series:
#     """Return all rows where the index is either even or odd.
#     If even_index is True return every index where idx % 2 == 0
#     If even_index is False return every index where idx % 2 != 0
#     Assume default indexing i.e. 0 -> n
#     """
#     if even_index:
#         return ser[0::2]
#     return ser[1::2]
#
# num_hundreds = -1
#
# def sum_numbers(numbers: list) -> int:
#     """Sums passed in numbers returning the total, also
#        update the global variable num_hundreds with the amount
#        of times 100 fits in total"""
#     total=sum(numbers)
#     global num_hundreds
#     num_hundreds += (total//100)
#     return  total
#
# import re
#
#
# def get_users(passwd: str) -> dict:
#     """Split password output by newline,
#       extract user and name (1st and 5th columns),
#       strip trailing commas from name,
#       replace multiple commas in name with a single space
#       return dict of keys = user, values = name.
#     """
#     lines = passwd.strip().splitlines()
#     user_dict = {}
#     for line in lines:
#         fields = line.split(':')
#         user, name = fields[0], fields[4].rstrip(',')
#         if name == '':
#             name = 'unknown'
#         name = re.sub(r',+', ' ', name)
#         user_dict[user] = name
#     return user_dict
#
# def calculate_gc_content(sequence):
#     """
#     Receives a DNA sequence (A, G, C, or T)
#     Returns the percentage of GC content (rounded to the last two digits)
#     """
#     total, gc_count = 0, 0
#     for char in sequence:
#         c = char.lower()
#         if c in ('c','g'):
#             gc_count += 1
#         if c in ('a' ,'c', 't', 'g'):
#             total += 1
#     return round((gc_count/total*100),2)

#
# from collections import Counter
#
#
# def freq_digit(num: int) -> int:
#     ctr=Counter(str(num))
#     return int(ctr.most_common(1)[0][0])
#
# from collections import Counter
#
# def major_n_minor(numbers):
#     """
#     Input: an array with integer numbers
#     Output: the majority and minority number
#     """
#     num_list = list(Counter(numbers).most_common())
#     return num_list[0][0], num_list[-1][0]
# def is_armstrong(n: int) -> bool:
#     n_str = str(n)
#     total = 0
#     for c in n_str:
#         total+=pow(int(c),len(n_str))
#     return total==n

# def is_armstrong(n: int) -> bool:
#     n_str = str(n)
#     return sum([pow(int(c), len(n_str)) for c in n_str]) == n
#
# from datetime import datetime,timedelta
#
# def tomorrow(today:datetime.date=None)->datetime.date:
#     if not today:
#         today=datetime.now().date()
#     return today + timedelta(days=1)
#
# from typing import List
# from functools import reduce
#
# def minimum_number(digits: List[int]) -> int:
#     # make into unique digits
#     # sort the digits from small to large
#     # convert back to int.
#
#     return int(reduce (lambda x,y: x+y , map(str, sorted(set(digits))))) if digits else 0
#
# from math import ceil
#
# def round_to_next(number: int, multiple: int):
#     return ceil(number / multiple) * multiple
#
# from typing import List, TypeVar
#
# from avid_test_file import new_line
#
# T = TypeVar('T', int, float)
# from functools import reduce
#
# def n_digit_numbers(numbers: List[T], n: int) -> List[int]:
#     if n < 1:
#         raise ValueError
#     return list(map(digit_helper,numbers,[n for _ in range(len(numbers))]))
#
# def get_digits(number:int)->List[int]:
#     return [int(c) for c in str(number) if c not in ('.','-')]
#
# def digit_helper(number, n):
#     number_is_negative = True if number < 0 else False
#     num_list = get_digits(number)
#     new_number_str = reduce(lambda x, y: x + y, map(str, num_list[:n]))
#     new_number=int(new_number_str.ljust(n,'0'))
#     return new_number * -1 if number_is_negative else new_number

#
# from typing import List, Union
#
#
# def join_lists(lst_of_lst: List[List[str]], sep: str) -> Union[List[str], None]:
#     if lst_of_lst:
#         new_list =[]
#         for lst in lst_of_lst:
#             new_list = [*new_list, *lst, sep]
#         new_list.pop()
#         return new_list
#
# def join_lists(lst_of_lst: List[List[str]], sep: str) -> Union[List[str], None]:
#     if lst_of_lst:
#         new_list =[]
#         for lst in lst_of_lst:
#             new_list = [*new_list, *lst, sep]
#         new_list.pop()
#         return new_list
#
#
# join_lists([['1','2'],['3','4']],'&')
#
# def join_lists(lst_of_lst: List[List[str]], sep: str) -> Union[List[str], None]:
#     if lst_of_lst == []:
#         return None
#     new_list = []
#     iter1 = iter(lst_of_lst)
#     lst = next(iter1, 'end')
#     while lst!='end':
#         for item in lst:
#             new_list.append(item)
#         new_list.append(sep)
#         lst = next(iter1, 'end')
#         if lst=='end':
#             new_list.pop()
#     return new_list
#
# from typing import List  # not needed when we upgrade to 3.9
#
# def names():
#     return ["Bob", "Julian", "Tim", "Sara", "Eva", "Ana", "Jake", "Maria"]
#
#
# def print_names_to_columns(names: List[str], cols: int = 2) -> None:
#     formated_names = ''.join(['| '+ name.strip().ljust(10) +'\n' if (i+1)%cols==0 else '| '+ name.strip().ljust(10) for i,name in enumerate(names) ])
#     print(formated_names)

# print_names_to_columns(names())
#
# from datetime import date
# import os
# from pathlib import Path
# import pickle
# from typing import Sequence, NamedTuple
# from urllib.request import urlretrieve
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# S3 = "https://bites-data.s3.us-east-2.amazonaws.com"
# PICKLE_INFILE = TMP / 'input.pkl'
# PICKLE_OUTFILE = TMP / 'output.pkl'
#
#
# class MovieRented(NamedTuple):
#     title: str
#     price: int
#     date: date
#
#
# def download_pickle_file():
#     """download a pickle file we created with a
#        list of namedtuples
#     """
#     urlretrieve(f'{S3}/bite317.pkl', PICKLE_INFILE)
#
#
# def deserialize(pkl_file: Path = PICKLE_INFILE) -> Sequence[NamedTuple]:
#     """Load the list of namedtuples from the pickle file passed in"""
#     with open(pkl_file,'rb') as f:
#         return pickle.load(f)
#
# def serialize(pkl_file: Path = PICKLE_OUTFILE,
#               data: Sequence[NamedTuple] = None) -> None:
#     """Save the data passed in to the pickle file passed in"""
#     if data is None:
#         data = deserialize()
#     with open(pkl_file,'wb') as f:
#         pickle.dump(data, f)
#
#
#
# import base64
# import csv
# from typing import List  # will remove with 3.9
#
#
# def get_credit_cards(data: bytes) -> List[str]:
#     """Decode the base64 encoded data which gives you a csv
#     of "first_name,last_name,credit_card", from which you have
#     to extract the credit card numbers.
#     """
#     return [line.split(',')[2] for i, line in enumerate(base64.b64decode(data).decode().splitlines()) if i > 0]
#
# TODO: Fix age and same_configuration functions (see test results)
# class Car:
#     """
#     Car class
#     -> Have a closer look at lines marked with '# *'
#     """
#
#     def __init__(self, model, color):
#         self.model = model
#         self.color = color
#
#     def __eq__(self, other_car):
#         return (
#             self.model.lower() == other_car.model.lower()
#             and self.color.lower() == other_car.color.lower()
#         )
#
#     @staticmethod
#     def age(days):
#         """if / elif / else for exercise sake, if there would
#            be more conditions we would use a dict / mapping
#         """
#         if days == 7:  # *
#             return "A week old"
#         elif days == 365:  # *
#             return "A year old"
#         else:
#             return "Neither a week, nor a year old"
#
#     @staticmethod
#     def has_same_configuration(config1, config2):
#         if type(config1) != list or type(config2) != list:  # *
#             raise TypeError()
#         return config1 == config2  # *
#
#
# # TODO: Complete function
# def is_same_car_color_and_model(car1, car2):
#     """
#     Returns true if car1 and car2 are the of same model and color
#     """
#     return car1.model.lower() == car2.model.lower() and car1.color.lower() == car2.color.lower()
#
#
#
# # TODO: Complete function
# def is_same_instance_of_car(car1, car2):
#     """
#     Returns true if car1 and car2 are exactly the same object (instance)
#     """
#     return car1 is car2


#
#
# from datetime import datetime
#
#
# def ontrack_reading(books_goal: int, books_read: int,
#                     day_of_year: int = None) -> bool:
#     if not day_of_year:
#         day_of_year = datetime.now().timetuple().tm_yday
#     target_rate = books_goal / 365
#     current_rate = books_read / day_of_year
#     return current_rate >= target_rate
#
# print(ontrack_reading(10,10,365))
#
# import functools
# from typing import Iterable, Set, Any
#
# def intersection_helper(s1=None, s2=None):
#     s1 = set() if s1 is None else set(s1)
#     s2 = set() if s2 is None else set(s2)
#
#     if not s1:
#         return s2
#     if not s2:
#         return s1
#     return s1 & s2
#
#
# def intersection(*args: Iterable) -> Set[Any]:
#     return functools.reduce(intersection_helper, args,set())
#

#
# import pprint
# from typing import Any
#
#
# def pretty_string(obj: Any) -> str:
#     # TODO: your code
#     return pprint.pformat(obj, width=60, depth=2, sort_dicts=True)

# from fastapi import FastAPI
#
# app = FastAPI()
#
# @app.get("/")
# async def root()->dict:
#     return {"message":"Hello World"}
#
# from pydantic import BaseModel
#
# # write a Food pydantic model
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0.0

# from enum import Enum
#
# class Hand(str, Enum):
#     RIGHT = "right"
#     LEFT = "left"
#     BOTH = "both"
#
#
# LEFT_HAND_CHARS = set("QWERTASDFGZXCVB")
# RIGHT_HAND_CHARS = set("YUIOPHJKLNM")
#
#
# def get_hand_for_word(word: str) -> Hand:
#     """
#     Use the LEFT_HAND_CHARS and RIGHT_HAND_CHARS sets to determine
#     if the passed in word can be written with only the left or right
#     hand, or if both hands are needed.
#     """
#     left_needed, right_needed = False, False
#
#     for char in word:
#         if char.upper() in LEFT_HAND_CHARS:
#             left_needed = True
#         if char.upper() in RIGHT_HAND_CHARS:
#             right_needed = True
#
#         if left_needed and right_needed:
#             return Hand.BOTH
#
#     return Hand.LEFT if left_needed else Hand.RIGHT
#
#
# import typer  # use typer.run and typer.Argument
# from typing_extensions import Annotated
#
# def sum_numbers(a: int, b: int):
#     """Sums two numbers"""
#     return a + b
#
#
# def main(a:Annotated[int, typer.Argument(help="The value of the first summand")],
#          b:Annotated[int, typer.Argument(help="The value of the second summand")]
# ):
#     """
#     CLI that allows you to add two numbers
#     """
#     print(sum_numbers(a,b))  # edit this
#
#
# if __name__ == "__main__":
#     typer.run(main)

# import typer
#
# def sum_numbers(a: int, b: int):
#     return a + b
#
# app = typer.Typer()
# @app.command()
# def sum(
#     a: int = typer.Argument(..., help='The value of the first summand'),
#     b: int = typer.Argument(..., help='The value of the second summand')
# ):
#     """Command that allows you to add two numbers."""
#     sum_ab = sum_numbers(a, b)
#
#     print(f"The sum is {sum_ab}")
#
#
# @app.command()
# def compare(
#     c: int = typer.Argument(..., help='First number to compare against.'),
#     d: int = typer.Argument(..., help='Second number that is compared against first number.')
# ):
#     """Command that checks whether a number d is greater than a number c."""
#
#     STRING_TRUE = "greater"
#     STRING_FALSE = "not greater"
#
#     c_evaluation = STRING_TRUE if d > c else STRING_FALSE
#
#     print(f"{d=} is {c_evaluation} than {c=}")
#
#
# if __name__ == "__main__":
#     app()
#
#
# import time
# import typer
# from rich.progress import track
#
# app = typer.Typer()
#
# @app.command()
# def progress():
#     total = 0
#     for value in track(range(100), description="Processing..."):
#         # Fake processing time
#         time.sleep(0.01)
#         total += 1
#     print(f"Processed {total} things.")
#
#
# if __name__ == "__main__":
#     app()
#
# def combine_and_count(a: dict, b: dict) -> dict:
#     """Combine two dictionaries.
#
#     Return  new dictionary with the combined keys and values.
#     For any key found in both dictionaries,
#     return the sum of the values for that key.
#
#     Args:
#       a: The first dictionary.
#       b: The second dictionary.
#
#     Returns:
#       A dictionary with the contents of both.
#       Values of any shared keys are summed.
#     """
#     # Your code goes here.
#     # find common keys from both dictionries
#     # sum them
#     if type(a) != dict or type(b) != dict:
#         raise TypeError
#
#     common_dict = { key_a: a[key_a]+b[key_b] for key_a in a.keys() for key_b in b.keys() if key_a == key_b}
#     return a | b | common_dict
#
# import string
#
#
# def validate_pangram(sentence: str) -> bool:
#     """Check if a sentence is a pangram
#     A pangram is a sentence containing every letter in the English alphabet.
#     The input `sentence` should be a string containing only English letters.
#     The function returns True if the sentence is a pangram, and False otherwise.
#     """
#     return not {c.upper() for c in string.ascii_uppercase}.difference({c.upper() for c in sentence})
#
#
#
# if __name__ == "__main__":
#     validate_pangram()
# import string as STR
#
# def reverse_letters(string: str) -> str:
#     """Reverse letters in a string but keep the order of the non-letters the same"""
#     location_dict = {}
#     letter_list = []
#
#     for i, char in enumerate(string):
#         if char.upper() not in STR.ascii_uppercase:
#             location_dict[i]=char
#         else:
#             letter_list.append(char)
#
#     return ''.join([ location_dict[i] if i in location_dict.keys() else letter_list.pop() for i in range(len(string))])
#
#
#
#
# if __name__ == "__main__":
#     reverse_letters()
#
# import string
#
# VOWELS = "aeiou"
# EXTENSIONS = [".mp3", ".jpg", ".jpeg", ".pdf", ".txt", ".mp4", ".png", ".exe"]
#
#
# def upper_helper(text: str) -> str:
#     new_str = ''
#     for char in text:
#         if char.lower() not in string.ascii_lowercase:
#             new_str += ' '
#         elif char.lower() in VOWELS:
#             new_str += char.upper()
#         else:
#             new_str += char.lower()
#     return new_str
#
# def is_file_name(text:str) -> bool:
#     for e in EXTENSIONS:
#         if text.endswith(e):
#             return True
#     return  False
#
# def uppercase_vowels(text: str) -> str:
#     if is_file_name(text):
#         file_name, extension = text.split('.')
#         return upper_helper(file_name) + '.' + extension
#     return upper_helper(text)

#
# import os
# import urllib.request
#
# # PREWORK
# TMP = os.getenv("TMP", "/tmp")
# S3 = 'https://bites-data.s3.us-east-2.amazonaws.com/'
# DICT = 'dictionary.txt'
# DICTIONARY = os.path.join(TMP, DICT)
# urllib.request.urlretrieve(f'{S3}{DICT}', DICTIONARY)
#
# scrabble_scores = [(1, "E A O I N R T L S U"), (2, "D G"), (3, "B C M P"),
#                    (4, "F H V W Y"), (5, "K"), (8, "J X"), (10, "Q Z")]
# LETTER_SCORES = {letter: score for score, letters in scrabble_scores
#                  for letter in letters.split()}
#
# # start coding
#
# def load_words():
#     """Load the words dictionary (DICTIONARY constant) into a list and return it"""
#     with open(DICTIONARY, 'r') as f:
#         return [line.strip() for line in f]
#
#
# def calc_word_value(word):
#     """Given a word calculate its value using the LETTER_SCORES dict"""
#     return sum([ LETTER_SCORES[c.upper()] if c.upper() in LETTER_SCORES else 0 for c in word  ])
#
#
# def max_word_value(words):
#     """Given a list of words calculate the word with the maximum value and return it"""
#     return max(words, key=calc_word_value)
#
# import os
# from collections import Counter
# import urllib.request
# import xml.etree.ElementTree as ET
#
# # prep
# tmp = os.getenv("TMP", "/tmp")
# tempfile = os.path.join(tmp, 'feed')
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/feed',
#     tempfile
# )
#
# with open(tempfile) as f:
#     content = f.read().lower()
#
#
# def get_pybites_top_tags(n=10):
#     """use Counter to get the top 10 PyBites tags from the feed
#        data already loaded into the content variable"""
#
#     category_list = [j for line in content.split('<category>') for j in line.split('</category>') if
#                      len(j.split()) <= 3 and j != '']
#     tags = Counter(category_list)
#     return tags.most_common(n)
#
#
# get_pybites_top_tags()

# from collections import Counter, namedtuple
# import os
# import urllib.request
#
# # prep
# tmp = os.getenv("TMP", "/tmp")
# tempfile = os.path.join(tmp, 'dirnames')
# # urllib.request.urlretrieve(
# #     'https://bites-data.s3.us-east-2.amazonaws.com/dirnames.txt',
# #     tempfile
# # )
#
# IGNORE = ['static', 'templates', 'data', 'pybites', 'bbelderbos', 'hobojoe1848']
#
# Stats = namedtuple('Stats', 'user challenge')
#
#
# # code
#
# def gen_files(tempfile=tempfile):
#     """
#     Parse the tempfile passed in, filtering out directory names
#     (first column) using the last "is_dir" column.
#
#     Lowercase these directory names and return them as a generator.
#
#     "tempfile" has the following format:
#     challenge<int>/file_or_dir<str>,is_dir<bool>
#
#     For example:
#     03/rss.xml,False
#     03/tags.html,False
#     03/Mridubhatnagar,True
#     03/aleksandarknezevic,True
#
#     => Here you would return 03/mridubhatnagar (lowercased!)
#        followed by 03/aleksandarknezevic
#     """
#     with open(tempfile,'r') as f:
#         for line in f:
#             if line.split(',')[1].strip()=='True':
#                 num_, dir_ = line.split('/')
#                 yield num_ + '/' + dir_.lower().strip().split(',')[0]
#
#
#
#
# def diehard_pybites(files=None):
#     """
#     Return a Stats namedtuple (defined above) that contains:
#     1. the user that made the most pull requests (ignoring the users in IGNORE), and
#     2. a tuple of:
#         ("most popular challenge id", "amount of pull requests for that challenge")
#
#     Calling this function on the default dirnames.txt should return:
#
#     Stats(user='clamytoe', challenge=('01', 7))
#     """
#     if files is None:
#         files = gen_files()
#
#     users = Counter()
#     popular_challenges = Counter()
#
#     # your code
#     files = list(files)
#     users.update([line.split('/')[1]  for line in files if line.split('/')[1] not in IGNORE] )
#     most_prolific_user = users.most_common(1)
#     popular_challenges.update([line.split('/')[0]  for line in files if line.split('/')[1] not in IGNORE] )
#     most_popular_challenge = popular_challenges.most_common(1)
#     return Stats(most_prolific_user[0][0], most_popular_challenge[0])
#
#
# from datetime import datetime
# import os
# import urllib.request
#
# SHUTDOWN_EVENT = 'Shutdown initiated'
#
# # prep: read in the logfile
# tmp = os.getenv("TMP", "/tmp")
# logfile = os.path.join(tmp, 'log')
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/messages.log',
#     logfile
# )
#
# with open(logfile) as f:
#     loglines = f.readlines()
#
#
# # for you to code:
#
# def convert_to_datetime(line):
#     """TODO 1:
#        Extract timestamp from logline and convert it to a datetime object.
#        For example calling the function with:
#        INFO 2014-07-03T23:27:51 supybot Shutdown complete.
#        returns:
#        datetime(2014, 7, 3, 23, 27, 51)
#     """
#     return datetime.strptime(line.split()[1],'%Y-%m-%dT%H:%M:%S')
#
#
#
# def time_between_shutdowns(loglines):
#     """TODO 2:
#        Extract shutdown events ("Shutdown initiated") from loglines and
#        calculate the timedelta between the first and last one.
#        Return this datetime.timedelta object.
#     """
#     shut_down_start = None
#     shut_down_complete = None
#     found_shut_down_start = False
#     for line in loglines:
#         words = line.split()
#         if words[-2] == 'Shutdown' and words[-1] == 'initiated.' and not found_shut_down_start:
#             shut_down_start = convert_to_datetime(line)
#             found_shut_down_start = True
#         elif words[-2] == 'Shutdown' and words[-1] == 'complete.' :
#             shut_down_complete = convert_to_datetime(line)
#
#     return shut_down_complete - shut_down_start


# """A palindrome is a word, phrase, number, or other sequence of characters
# which reads the same backward as forward"""
# import os
# import urllib.request
# import string
#
# TMP = os.getenv("TMP", "/tmp")
# DICTIONARY = os.path.join(TMP, 'dictionary_m_words.txt')
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/dictionary_m_words.txt',
#     DICTIONARY
# )
#
#
# def load_dictionary():
#     """Load dictionary (sample) and return as generator (done)"""
#     with open(DICTIONARY) as f:
#         return (word.lower().strip() for word in f.readlines())
#
# def is_palidrome_helper(char_list:list):
#     if len(char_list)<=1:
#         return True
#     elif char_list[0]!=char_list[-1]:
#         return False
#     else:
#         return is_palidrome_helper(char_list[1:-1])
#
# def is_palindrome(word):
#     """Return if word is palindrome, 'madam' would be one.
#        Case insensitive, so Madam is valid too.
#        It should work for phrases too so strip all but alphanumeric chars.
#        So "No 'x' in 'Nixon'" should pass (see tests for more)"""
#
#     # strip off
#     char_only_list = [char.upper() for char in word if char in string.ascii_letters]
#     return is_palidrome_helper(char_only_list)
#
#
# def get_longest_palindrome(words=None):
#     """Given a list of words return the longest palindrome
#        If called without argument use the load_dictionary helper
#        to populate the words list"""
#     if words is None:
#         words = load_dictionary()
#
#     palindrom_words = [w for w in words if is_palindrome(w)]
#     return max(palindrom_words, key=len)
#

#
# def positive_divide(numerator, denominator):
#     if type(numerator) != float and type(numerator) != int:
#         raise TypeError
#
#     if type(denominator) != float and type(denominator) != int:
#         raise TypeError
#
#     if numerator * denominator < 0:
#         raise ValueError
#
#     try:
#         result= numerator / denominator
#
#     except ZeroDivisionError:
#         return 0
#
#     return result
#
# print(positive_divide(1,2))
#
# def positive_divide(numerator, denominator):
#     try:
#         result = numerator/denominator
#     except ZeroDivisionError:
#         return 0
#     except (TypeError, ValueError):
#         raise
#     else:
#         if result < 0:
#             raise ValueError('Cannot be negative')
#         return result
#
# from collections import namedtuple
#
# User = namedtuple('User', 'name role expired')
# USER, ADMIN = 'user', 'admin'
# SECRET = 'I am a very secret token'
#
# julian = User(name='Julian', role=USER, expired=False)
# bob = User(name='Bob', role=USER, expired=True)
# pybites = User(name='PyBites', role=ADMIN, expired=False)
# USERS = (julian, bob, pybites)
#
# # define exception classes here
# class UserDoesNotExist(Exception):
#     pass
#
# class UserAccessExpired(Exception):
#     pass
#
# class UserNoPermission(Exception):
#     pass
#
#
# def get_secret_token(username:str):
#     # find user
#     valid_user = None
#     for user in USERS:
#         if username == user.name:
#             valid_user = user
#
#     if valid_user is None:
#         raise UserDoesNotExist()
#
#     if valid_user.expired:
#         raise UserAccessExpired()
#
#     if valid_user.role != 'admin':
#         raise UserNoPermission
#
#     return SECRET
#
# get_secret_token('PyBites') == SECRET

# from collections import namedtuple
# from datetime import datetime
# import json
# from typing import NamedTuple
#
# blog = dict(name='PyBites',
#             founders=('Julian', 'Bob'),
#             started=datetime(year=2016, month=12, day=19),
#             tags=['Python', 'Code Challenges', 'Learn by Doing'],
#             location='Spain/Australia',
#             site='https://pybit.es')
#
#
# # define namedtuple here
# # Nt = namedtuple('Nt',['name', 'founders','started', 'tags', 'location', 'site' ])
# Nt = namedtuple('Nt', blog.keys())
#
# def dict2nt(dict_):
#     return Nt(**dict_)
#     #return Nt( *(value for value in dict_.values()) )
#     #return Nt(** {key: value for key, value in dict_.items()} )
#
# def nt2json(nt):
#     dt_obj: datetime = nt.started
#     nt = nt._replace(started=str(dt_obj))
#     return json.dumps(nt._asdict())
#
# import random
#
# names = ['Julian', 'Bob', 'PyBites', 'Dante', 'Martin', 'Rodolfo']
# aliases = ['Pythonista', 'Nerd', 'Coder'] * 2
# points = random.sample(range(81, 101), 6)
# awake = [True, False] * 3
# SEPARATOR = ' | '
#
#
# def generate_table(*args):
#   return (SEPARATOR.join( list (map(str, element) )) for element in zip(*args))
# import itertools
#
#
# def friends_teams(friends, team_size=2, order_does_matter=False):
#     # if order_does_matter:
#     #     return itertools.permutations(friends, team_size)
#     # return itertools.combinations(friends, team_size)
#
#     return itertools.permutations(friends, team_size) if order_does_matter else itertools.combinations(friends, team_size)
#
# import os
# import urllib.request
# from collections import Counter
#
# # data provided
# tmp = os.getenv("TMP", "/tmp")
# stopwords_file = os.path.join(tmp, 'stopwords')
# harry_text = os.path.join(tmp, 'harry')
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/stopwords.txt',
#     stopwords_file
# )
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/harry.txt',
#     harry_text
# )
#
# # generator for the text
# def get_text():
#     with open(harry_text,'r', encoding='utf-8') as f:
#         for line in f:
#             for word in line.split():
#                 valid_word = ''.join(filter(str.isalnum, word.strip().lower()))
#                 if valid_word:
#                     yield valid_word
#
# # generator for the stop words
# def get_stop_words():
#     with open(stopwords_file,'r', encoding='utf-8') as f:
#         for line in f:
#             yield line.lower().strip()
#
# # generator for the valid words
# def get_valid_words():
#     return (text_word for text_word in get_text() if text_word not in get_stop_words() )
#
# def get_harry_most_common_word():
#     return Counter(get_valid_words()).most_common(1)[0]
#
# from functools import wraps, reduce
#
# def make_html(element):
#     def factory(func):
#         def wrapper(*args):
#             return f"<{element}>{func(*args)}</{element}>"
#         return wrapper
#     return factory


#
# from functools import wraps
#
#
# def int_args(func):
#     @wraps(func)
#     # complete this decorator
#     def wrapper(*args):
#         for i in args:
#
#             if type(i) !=int:
#                 raise TypeError
#             if i<0:
#                 raise ValueError
#
#         return func(*args)
#     return wrapper
#
# @int_args
# def my_add(a,b,c):
#     return a+b+c

#
# print(my_add(1,2,3))
# print(my_add(1,'2',3))

# import string
#
# PUNCTUATION_CHARS = list(string.punctuation)
# used_passwords = set('PassWord@1 PyBit$s9'.split())
#
# def string_contains(password, characters, number_of_occurrences):
#     return len([c for c in password if c in characters]) >= number_of_occurrences
# def check_length(password):
#     return 6 <= len(password) <= 12
# def check_digit(password):
#     return string_contains(password, string.digits, 1)
# def check_lower_case(password):
#     return string_contains(password, string.ascii_lowercase, 2)
# def check_upper_case(password):
#     return string_contains(password, string.ascii_uppercase, 1)
# def check_punctuation_mark(password):
#     return string_contains(password, PUNCTUATION_CHARS, 1)
# def check_previous_use(password):
#     return password not in used_passwords
#
# PW_CRITIRIA ={
#     'password_length': check_length,
#     'contains_digit': check_digit,
#     'has_lower_case': check_lower_case,
#     'has_upper_case': check_upper_case,
#     'has_punctuation': check_punctuation_mark,
#     'has_not_been_used': check_previous_use,
# }
#
# def validate_password(password):
#     for criteria in PW_CRITIRIA.values():
#         if not criteria(password):
#             return False
#     used_passwords.add(password)
#     return True
#
# import functools
#
# known_users = ['bob', 'julian', 'mike', 'carmen', 'sue']
# loggedin_users = ['mike', 'sue']
#
# def login_required(func):
#     @functools.wraps(func)
#     def wrapper(user):
#         if user not in known_users:
#             return "please create an account"
#         if user not in loggedin_users:
#             return "please login"
#         return func(user)
#     return wrapper
#
# @login_required
# def welcome(user):
#     '''Return a welcome message if logged in'''
#     return f'welcome back {user}'
#
# import random
#
# BITES = {6: 'PyBites Die Hard',
#          7: 'Parsing dates from logs',
#          9: 'Palindromes',
#          10: 'Practice exceptions',
#          11: 'Enrich a class with dunder methods',
#          12: 'Write a user validation function',
#          13: 'Convert dict in namedtuple/json',
#          14: 'Generate a table of n sequences',
#          15: 'Enumerate 2 sequences',
#          16: 'Special PyBites date generator',
#          17: 'Form teams from a group of friends',
#          18: 'Find the most common word',
#          19: 'Write a simple property',
#          20: 'Write a context manager',
#          21: 'Query a nested data structure'}
# BITES_DONE = {6, 10, 16, 18, 21}
#
#
# class NoBitesAvailable(Exception):
#     """There are no more Bites available to pick from"""
#
#
# class Promo:
#     def __init__(self):
#         # updated Bite to make local copies (avoid globals!)
#         self.all_bites = BITES.copy()
#         self.bites_done = BITES_DONE.copy()
#
#     def _pick_random_bite(self):
#         """Pick a random Bite that is not done yet, if all
#            Bites are done, raise a NoBitesAvailable exception"""
#
#         if len(self.bites_done) == len(BITES):
#             raise NoBitesAvailable
#
#         # get Bites that are not done
#         return random.choice([key for key in self.all_bites.keys() if key not in self.bites_done])
#
#
#     def new_bite(self):
#         """Get  a random Bite using _pick_random_bite,
#            add it to self.bites_done, then return it"""
#         random_bite = self._pick_random_bite()
#         self.bites_done.add(random_bite)
#         return random_bite
#
# # #
# # p1 = Promo()
# # print(p1.new_bite())
# #
# # p2 = Promo()
# # print(p2.new_bite())
# BITES.keys() - BITES_DONE
# self.all_bites.keys() - self.bites_done
# set([1,2,3]) - set([1])

#
#
# import json
#
#
# def get_movie_data(files: list) -> list:
#     """Parse movie json files into a list of dicts"""
#     movie_data=[]
#     for file_path in files:
#         with open(file_path, 'r') as f:
#             data = json.load(f)
#             movie_data.append(data)
#     return movie_data
#
#
# def get_single_comedy(movies: list) -> str:
#     """return the movie with Comedy in Genres"""
#     for movie in movies:
#         if 'Comedy' in movie.get('Genre'):
#             return movie.get('Title')
#
# def get_movie_most_nominations(movies: list) -> str:
#     """Return the movie that had the most nominations"""
#     nomination_dict = {movie.get('Title'): movie.get('imdbVotes') for movie in movies}
#     return max(nomination_dict, key=lambda k: int(nomination_dict[k].replace(',','')))
#
# def get_movie_longest_runtime(movies: list) -> str:
#     """Return the movie that has the longest runtime"""
#     runtime_dict = {movie.get('Title'): movie.get('Runtime') for movie in movies}
#     return max(runtime_dict, key=lambda k: int(runtime_dict[k].split()[0]))
#
# import json
# import re
#
#
# def get_movie_data(files: list) -> list:
#     """Parse movie json files into a list of dicts"""
#     movies = []
#     for fi in files:
#         with open(fi) as f:
#             json_ = json.loads(f.read())
#         movies.append(json_)
#     return movies
#
#
# def _grep_movies(movies, key):
#     for movie in movies:
#         yield movie.get('Title'), movie.get(key)
#
#
# def get_single_comedy(movies: list) -> str:
#     """Return the movie with Comedy in Genres"""
#     movies = dict(_grep_movies(movies, 'Genre'))
#     comedies = {k: v for k, v in movies.items() if 'Comedy' in v}
#     return list(comedies.keys())[0]
#
#
# def get_movie_most_nominations(movies: list) -> str:
#     """Return the movie that had the most nominations"""
#     movies = dict(_grep_movies(movies, 'Awards'))
#     extract_nominations = lambda m: int(re.sub(r'.*\s(\d+)\snomin.*', r'\1', m[1]))  # noqa E731 E501
#     return max(movies.items(), key=extract_nominations)[0]
#
#
# def get_movie_longest_runtime(movies: list) -> str:
#     """Return the movie that has the longest runtime"""
#     movies = dict(_grep_movies(movies, 'Runtime'))
#     extract_runtime = lambda m: int(m[1].split()[0])  # noqa E731
#     return max(movies.items(), key=extract_runtime)[0]
#
# import collections
# from datetime import datetime
# import os
# import re
# from urllib.request import urlretrieve
# from collections import Counter
#
# BASE_URL = 'https://bites-data.s3.us-east-2.amazonaws.com/'
# RSS_FEED = 'pybites_feed.rss.xml'
# PUB_DATE = re.compile(r'<pubDate>(.*?)</pubDate>')
# TMP = os.getenv("TMP", "/tmp")
#
#
# def _get_dates():
#     """Downloads PyBites feed and parses out all pub dates returning
#        a list of date strings, e.g.: ['Sun, 07 Jan 2018 12:00:00 +0100',
#        'Sun, 07 Jan 2018 11:00:00 +0100', ... ]"""
#     remote = os.path.join(BASE_URL, RSS_FEED)
#     local = os.path.join(TMP, RSS_FEED)
#     urlretrieve(remote, local)
#
#     with open(local) as f:
#         return PUB_DATE.findall(f.read())
#
# def convert_to_datetime(date_str):
#     """Receives a date str and convert it into a datetime object"""
#     return datetime.strptime(date_str,'%a, %d %b %Y %H:%M:%S %z')
#
# def get_month_most_posts(dates):
#     """Receives a list of datetimes and returns the month (format YYYY-MM)
#        that occurs most"""
#     return Counter([datetime.strftime(dt,'%Y-%m') for dt in dates]).most_common(1)[0][0]
#
# import csv
# from collections import defaultdict, namedtuple
# import os
# from urllib.request import urlretrieve
#
# BASE_URL = 'https://bites-data.s3.us-east-2.amazonaws.com/'
# TMP = os.getenv("TMP", "/tmp")
#
# fname = 'movie_metadata.csv'
# remote = os.path.join(BASE_URL, fname)
# local = os.path.join(TMP, fname)
# urlretrieve(remote, local)
#
# MOVIE_DATA = local
# MIN_MOVIES = 4
# MIN_YEAR = 1960
#
# Movie = namedtuple('Movie', 'title year score')
#
# def get_movies_by_director():
#     """Extracts all movies from csv and stores them in a dict,
#     where keys are directors, and values are a list of movies,
#     use the defined Movie namedtuple"""
#     director_dict = defaultdict(list)
#     with (open(local,'r' ,encoding='utf-8') as f):
#         reader = csv.DictReader(f)
#         for line in reader:
#             if all((line['director_name'], line['movie_title'], line['title_year'], float(line['imdb_score']))) and int(line['title_year'])>1960:
#                 director_key = line['director_name']
#                 movie_val = Movie(line['movie_title'].strip(), int(line['title_year']), float(line['imdb_score'])  )
#                 director_dict[director_key].append(movie_val)
#     return director_dict
#
#
#
# def calc_mean_score(movies):
#     """Helper method to calculate mean of list of Movie namedtuples,
#        round the mean to 1 decimal place"""
#     scores_list = [movie.score for movie in movies]
#     return round(sum(scores_list) / len(scores_list),1)
#
#
# def get_average_scores(directors):
#     """Iterate through the directors dict (returned by get_movies_by_director),
#        return a list of tuples (director, average_score) ordered by highest
#        score in descending order. Only take directors into account
#        with >= MIN_MOVIES"""
#     #directors = get_movies_by_director()
#     return sorted([(director, round(sum(m.score for m in movies )/len(movies),1)) for director, movies in directors.items() if len(movies) >= MIN_MOVIES],
#            key= lambda x: x[1], reverse=True)
#
# def transpose(data):
#     """Transpose a data structure
#     1. dict
#     data = {'2017-8': 19, '2017-9': 13}
#     In:  transpose(data)
#     Out: [('2017-8', '2017-9'), (19, 13)]
#
#     2. list of (named)tuples
#     data = [Member(name='Bob', since_days=60, karma_points=60,
#                    bitecoin_earned=56),
#             Member(name='Julian', since_days=221, karma_points=34,
#                    bitecoin_earned=78)]
#     In: transpose(data)
#     Out: [('Bob', 'Julian'), (60, 221), (60, 34), (56, 78)]
#     """
#     if type(data)==dict:
#         return [tuple(key for key in data.keys()), tuple(value for value in data.values())]
#
#     # If it is namedtuple
#     output=[]
#     for field in data[0]._fields:
#         a = tuple(getattr(entry ,field) for entry in data)
#         output.append(a)
#     return output
#
# list(zip(*data))
#
# from datetime import datetime
# import heapq
#
# numbers = [0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6]
# dates = [datetime(2018, 1, 23, 0, 0),
#          datetime(2017, 12, 19, 0, 0),
#          datetime(2017, 10, 15, 0, 0),
#          datetime(2019, 2, 27, 0, 0),
#          datetime(2017, 3, 29, 0, 0),
#          datetime(2018, 8, 11, 0, 0),
#          datetime(2018, 5, 3, 0, 0),
#          datetime(2018, 12, 19, 0, 0),
#          datetime(2018, 11, 19, 0, 0),
#          datetime(2017, 7, 7, 0, 0)]
# # static (outdated) copy of:
# # https://www.forbes.com/celebrities/list
# earnings_mln = [
#     {'name': 'Kevin Durant', 'earnings': 60.6},
#     {'name': 'Adele', 'earnings': 69},
#     {'name': 'Lionel Messi', 'earnings': 80},
#     {'name': 'J.K. Rowling', 'earnings': 95},
#     {'name': 'Elton John', 'earnings': 60},
#     {'name': 'Chris Rock', 'earnings': 57},
#     {'name': 'Justin Bieber', 'earnings': 83.5},
#     {'name': 'Cristiano Ronaldo', 'earnings': 93},
#     {'name': 'Beyoncé Knowles', 'earnings': 105},
#     {'name': 'Jackie Chan', 'earnings': 49},
# ]
#
#
# def get_largest_number(numbers, n=3):
#     heapq.heapify(numbers)
#     return heapq.nlargest(n,numbers)
#
#
# def get_latest_dates(dates, n=3):
#     heapq.heapify(dates)
#     return heapq.nlargest(n, dates)
#
#
# def get_highest_earnings(earnings_mln, n=3):
#     # heapq expects list to work with
#     # biuld a list of tuples where the first element is the earning, and the second is the dict
#     earning_list = [ (earning_dict['earnings'], earning_dict) for earning_dict in earnings_mln]
#     heapq.heapify(earning_list)
#     return [item[1] for item in heapq.nlargest(n,earning_list)]
#
# def get_profile(name, age, *args, **kwargs ):
#     if type(age) != int:
#         raise ValueError
#     if len(args) > 5:
#         raise ValueError
#     profile_dict={
#         'name':name,
#         'age':age,
#     }
#     if args:
#         profile_dict.update({'sports': sorted(args)})
#
#     if kwargs:
#         profile_dict.update({ 'awards': kwargs})
#
#     return profile_dict
#
# from datetime import datetime, timedelta
# import os
# import re
# from pickletools import string1
# from time import struct_time
# from typing import List
# import urllib.request
# from pathlib import Path

# getting the data
# COURSE_TIMES = os.path.join(
#     os.getenv("TMP", "/tmp"),
#     'course_timings'
# )
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/course_timings',
#     COURSE_TIMES
# )
#
# def get_all_timestamps() -> List[str]:
#     """Read in the COURSE_TIMES and extract all MM:SS timestamps.
#        Here is a snippet of the input file:
#
#        Start  What is Practical JavaScript? (3:47)
#        Start  The voice in your ear (4:41)
#        Start  Is this course right for you? (1:21)
#        ...
#
#         Return a list of MM:SS timestamps
#     """
#     pattern = r'Start .*\((?P<time>\d+:\d+)\)'
#     time_duration_list = []
#     with open(COURSE_TIMES,'r', newline='') as f:
#         for line in f:
#             a = re.match(pattern, line)
#             if a:
#                 time_duration_list.append(a.group("time"))
#     return time_duration_list
#
#
# def calc_total_course_duration(timestamps) -> str:
#     """Takes timestamps list as returned by get_all_timestamps
#        and calculates the total duration as HH:MM:SS"""
#     total_seconds = timedelta()
#     for t in timestamps:
#         min, sec =map(int,t.split(':'))
#         total_seconds += timedelta(minutes=min, seconds=sec)
#     minutes, seconds =divmod(total_seconds.seconds, 60)
#     hours, minutes = divmod(minutes, 60)
#     return f"{hours}:{minutes}:{seconds}"
#
# import os
# import urllib.request
#
# TMP = os.getenv("TMP", "/tmp")
# DATA = 'safari.logs'
# SAFARI_LOGS = os.path.join(TMP, DATA)
# PY_BOOK, OTHER_BOOK = '🐍', '.'
#
# urllib.request.urlretrieve(
#     f'https://bites-data.s3.us-east-2.amazonaws.com/{DATA}',
#     SAFARI_LOGS
# )
#
#
# def create_chart():
#     with open(SAFARI_LOGS,'r') as f:
#         previous_line = next(f)
#         previous_date = previous_line.split()[0]
#         print(f"{previous_date} ", end='')
#         for current_line in f:
#             current_date = current_line.split()[0]
#             if 'sending to slack channel' in current_line:
#                 if current_date != previous_date:
#                     print(f"\n{current_date} ", end='')
#                     previous_date = current_date
#                 if 'python' in previous_line.lower():
#                     print('🐍', end='')
#                 else:
#                     print('.', end='')
#             # keep track of states before moving on to next line
#             previous_line = current_line
#
# from collections import namedtuple
#
# from bs4 import BeautifulSoup as Soup
# import requests
#
# PACKT = 'https://bites-data.s3.us-east-2.amazonaws.com/packt.html'
# CONTENT = requests.get(PACKT).text
#
# Book = namedtuple('Book', 'title description image link')
#
#
# def get_book():
#     """make a Soup object, parse the relevant html sections, and return a Book namedtuple"""
#     soup = Soup(CONTENT, "html.parser")
#     title = soup.find(class_ ="dotd-title").text.strip()
#     book_info = soup.select('div.dotd-title ~ div')
#     description = book_info[0].text.strip()
#     image = soup.select("div.dotd-main-book-image img[src]")[0].attrs['src']
#     link = soup.select("div.dotd-main-book-image a")[0].attrs['href']
#     return Book(title,description,image,link)
#
# from datetime import datetime
#
# # https://pythonclock.org/
# PY2_DEATH_DT = datetime(year=2020, month=1, day=1)
# BITE_CREATED_DT = datetime.strptime('2018-02-26 23:24:04', '%Y-%m-%d %H:%M:%S')
#
#
# def py2_earth_hours_left(start_date=BITE_CREATED_DT):
#     """Return how many hours, rounded to 2 decimals, Python 2 has
#        left on Planet Earth (calculated from start_date)"""
#     return round((PY2_DEATH_DT - start_date).total_seconds() / (60 * 60),2)
#
#
# def py2_miller_min_left(start_date=BITE_CREATED_DT):
#     """Return how many minutes, rounded to 2 decimals, Python 2 has
#        left on Planet Miller (calculated from start_date)"""
#     return round((PY2_DEATH_DT - start_date).total_seconds() / (60 *  24 * 365 * 7),2)
#
# import argparse
# from functools import reduce
# from operator import add,sub,mul,truediv
#
# def calculator(operation, numbers):
#     """TODO 1:
#        Create a calculator that takes an operation and list of numbers.
#        Perform the operation returning the result rounded to 2 decimals"""
#     operation_dict ={
#         'add': add,
#         'sub': sub,
#         'mul': mul,
#         'div': truediv,
#     }
#     if not numbers:
#         raise SystemExit
#
#     return round(reduce(operation_dict[operation], map(float,numbers)),2)
#
#
# def create_parser():
#     """TODO 2:
#        Create an ArgumentParser object:
#        - have one operation argument,
#        - have one or more integers that can be operated on.
#        Returns a argparse.ArgumentParser object.
#
#        Note that type=float times out here so do the casting in the calculator
#        function above!"""
#     parser = argparse.ArgumentParser(description='A simple calculator')
#     parser.add_argument('-a', '--add', help='Sums numbers', nargs='*')
#     parser.add_argument('-s', '--sub', help='Subtracts numbers', nargs='*')
#     parser.add_argument('-m', '--mul', help='Multiplies numbers', nargs='*')
#     parser.add_argument('-d', '--div', help='Divides numbers', nargs='*')
#     return parser
#
#
# def call_calculator(args=None, stdout=False):
#     """Provided/done:
#        Calls calculator with provided args object.
#        If args are not provided get them via create_parser,
#        if stdout is True print the result"""
#     parser = create_parser()
#
#     if args is None:
#         args = parser.parse_args()
#
#     # taking the first operation in args namespace
#     # if combo, e.g. -a and -s, take the first one
#     for operation, numbers in vars(args).items():
#         if numbers is None:
#             continue
#
#         try:
#             res = calculator(operation, numbers)
#         except ZeroDivisionError:
#             res = 0
#
#         if stdout:
#             print(res)
#
#         return res
#
# #
# # if __name__ == '__main__':
# #     call_calculator(stdout=True)
#
# create_parser()
#

#
# class MultiplicationTable:
#
#     def __init__(self, length):
#         """Create a 2D self._table of (x, y) coordinates and
#            their calculations (form of caching)"""
#         if type(length) == int:
#             self.x = self.y = length
#         else:
#             self.x, self.y = length
#
#         self.table = [[ i*j for j in range(1, self.y+1)] for i in range(1, self.x+1)]
#
#     def __len__(self):
#         """Returns the area of the table (len x* len y)"""
#         return self.x * self.y
#
#     def __str__(self):
#         """Returns a string representation of the table"""
#         output=''
#         for sublist in self.table:
#             output += ' | '.join(map(str,sublist)) + '\n'
#         return output
#
#
#     def calc_cell(self, x, y):
#         """Takes x and y coords and returns the re-calculated result"""
#         if x * y > self.x * self.y:
#             raise IndexError
#         self.x, self.y = x, y
#
#         return self.__len__()
#
# from collections import namedtuple
#
# SUITS = 'Red Green Yellow Blue'.split()
#
# UnoCard = namedtuple('UnoCard', 'suit name')
#
#
# def create_uno_deck():
#     """Create a deck of 108 Uno cards.
#        Return a list of UnoCard namedtuples
#        (for cards w/o suit use None in the namedtuple)"""
#     two_cards = [str(i) for i in range(1,10)]
#     additional_two_cards =['Draw Two', 'Skip', 'Reverse']
#     two_cards = two_cards + additional_two_cards
#     two_cards = [i for i in two_cards for j in range(2)]
#     four_cards = ['Wild', 'Wild Draw Four']
#     four_cards = [ UnoCard(None, i) for i in four_cards for j in range(4)]
#     one_card = ['0']
#     all_cards = one_card + two_cards
#     return [ UnoCard(i,j) for i in SUITS for j in all_cards] + four_cards
# from string import ascii_lowercase
# from functools import wraps
# from time import time
# from typing import Deque, List, Set, Generator
# from collections import deque
#
# def timing(f):
#     """A simple timer decorator to print the elapsed time of
#        the execution of the function it wraps.
#        Returns (timing, result) tuple"""
#     @wraps(f)
#     def wrapper(*args, **kwargs):
#         start = time()
#         result = f(*args, **kwargs)
#         end = time()
#         duration = end - start
#         print(f'Elapsed time {f.__name__}: {duration}')
#         return duration, result
#     return wrapper
#
#
# @timing
# def contains(sequence: List[int], num: int) -> bool:
#     for n in sequence:
#         if n == num:
#             return True
#     return False
#
#
# @timing
# def contains_fast(sequence: Set[int], num: int) -> bool:
#     return num in sequence
#
#
# @timing
# def ordered_list_max(sequence: List[int]) -> int:
#     return max(sequence)
#
#
# @timing
# def ordered_list_max_fast(sequence: List[int]) -> int:
#     return sequence[-1]
#
#
# @timing
# def list_concat(sequence: List[str]) -> str:
#     bigstr = ''
#     for i in sequence:
#         bigstr += str(i)
#     return bigstr
#
#
# @timing
# def list_concat_fast(sequence: List[str]) -> str:
#     return ''.join(sequence)
#
#
# @timing
# def list_inserts(n: int) -> List[int]:
#     lst: List[int] = []
#     for i in range(n):
#         lst.insert(0, i)
#     return lst
#
#
# @timing
# def list_inserts_fast(n: int) -> Deque[int]:
#     dq = deque()
#     for i in range(n):
#         dq.appendleft(i)
#     return dq
#
# @timing
# def list_creation(n: int) -> List[int]:
#     lst = []
#     for i in range(n):
#         lst.append(i)
#     return lst
#
#
# @timing
# def list_creation_fast(n: int) -> Generator[int, None, None]:
#     return (i for i in range(n))


# This bite is essentially to find the max words from a draw

# steps:
# 1) Find all permutations of letters from a "draw" of letters
# 2) Check if the word is in the dictionary, if it is, return the word.
#
#
# import itertools
# import os
# import urllib.request
#
# # PREWORK
# TMP = os.getenv("TMP", "/tmp")
# DICT = 'dictionary.txt'
# DICTIONARY = os.path.join(TMP, DICT)
# urllib.request.urlretrieve(
#     f'https://bites-data.s3.us-east-2.amazonaws.com/{DICT}',
#     DICTIONARY
# )
#
# with open(DICTIONARY) as f:
#     dictionary = set([word.strip().lower() for word in f.read().split()])
#
#
# def get_possible_dict_words(draw):
#     """Get all possible words from a draw (list of letters) which are
#        valid dictionary words. Use _get_permutations_draw and provided
#        dictionary"""
#     all_permutation = _get_permutations_draw(draw)
#     return [p.lower() for p in all_permutation if p.lower() in dictionary]
#
# def _get_permutations_draw(draw):
#     """Helper to get all permutations of a draw (list of letters), hint:
#        use itertools.permutations (order of letters matters)"""
#     return [''.join(j) for i in range(1,len(draw)+1) for j in itertools.permutations(draw,i) ]
#
# from random import choice
#
# COLORS = 'red blue green yellow brown purple'.split()
#
#
# class EggCreator:
#     def __init__(self, limit):
#         self.limit = limit
#         self.current = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current < self.limit:
#             self.current+=1
#             return choice(COLORS)
#         raise StopIteration
#
# class RecordScore():
#     """Class to track a game's maximum score"""
#     def __init__(self):
#         self.number = None
#
#     def __call__(self, number):
#         if not self.number:
#             self.number = number
#         elif number > self.number:
#             self.number = number
#         return self.number
# #
# import bisect
# scores = [10, 50, 100, 175, 250, 400, 600, 800, 1000]
# belts = 'white yellow orange green blue brown black paneled red'.split()
#
#
# def get_belt(user_score, scores=scores, belts=belts):
#     position = bisect.bisect_right(scores,user_score)
#     if not position:
#         return None
#     return belts[position-1]
#
#
#
# def get_belt(user_score):
#     """new solution (see forum for old solution)"""
#     for score, belt in zip(scores[::-1], belts[::-1]):
#         if user_score >= score:
#             return belt
#
# from datetime import datetime
# from zoneinfo import ZoneInfo, available_timezones
#
# MIN_MEETING_HOUR = 6
# MAX_MEETING_HOUR = 22
# TIMEZONES = set(available_timezones())
#
#
# def within_schedule(utc: datetime, *timezones):
#     """
#     Receive a UTC datetime and one or more timezones and check if
#     they are all within MIN_MEETING_HOUR and MAX_MEETING_HOUR
#     (both included).
#     """
#     tz_aware_datetime = utc.replace(tzinfo=ZoneInfo("UTC"))
#
#     for t in timezones:
#         if t not in TIMEZONES:
#             raise ValueError
#
#         local_hour = tz_aware_datetime.astimezone(ZoneInfo(t)).hour
#
#         if not MIN_MEETING_HOUR <= local_hour <= MAX_MEETING_HOUR:
#             return False
#     return True
# from functools import reduce
#
# def common_languages(programmers):
#     """Receive a dict of keys -> names and values -> a sequence of
#        of programming languages, return the common languages"""
#
#     languages_set = [set(s) for s in programmers.values()]
#     return reduce(lambda x,y:x&y,languages_set)
#
# import csv
#
# import requests
#
# CSV_URL = 'https://bites-data.s3.us-east-2.amazonaws.com/community.csv'
# from collections import Counter
#
# def get_csv():
#     """Use requests to download the csv and return the
#        decoded content"""
#     response = requests.get(CSV_URL)
#     for line in response.text.split():
#         yield line
#
#
# def create_user_bar_chart(content):
#     """Receives csv file (decoded) content and print a table of timezones
#        and their corresponding member counts in pluses to standard output
#     """
#     iter = get_csv()
#     next(iter)
#     places =[line.split(',')[-1] for line in iter]
#     tally=Counter(places)
#     tally_dict = (sorted(tally.items()))
#
#     # Work on the printing function next
#     for country,count in tally_dict:
#         print(f"{country:<21}| " + '+'*count)
# from typing import NamedTuple
# from operator import attrgetter, lt, gt
#
#
# class Tweet(NamedTuple):
#     text: str
#     polarity: float
#
#
# tweets = [
#     Tweet(
#         text="It's shocking that the vast majority of online banking "
#         "systems have critical vulnerabilities leaving customer "
#         "accounts unprotected.",
#         polarity=-0.3333333333333333,
#     ),
#     Tweet(
#         text="The most unbelievable aspect of the Star Trek universe "
#         "is that every ship they meet has compatible video "
#         "conferencing facilities.",
#         polarity=0.125,
#     ),
#     Tweet(
#         text="Excellent set of tips for managing a PostgreSQL cluster "
#         "in production.",
#         polarity=1.0,
#     ),
#     Tweet(
#         text="This tutorial has a great line-by-line breakdown of how "
#         "to train a pong RL agent in PyTorch.",
#         polarity=0.8,
#     ),
#     Tweet(
#         text="This is some masterful reporting by ... It's also an "
#         "infuriating story. ... is trying to erase debt by preying "
#         "on the city’s residents. The poorest get hit the worst. "
#         "It’s shameful.",
#         polarity=-0.19999999999999998,
#     ),
# ]
#
#
# def filter_tweets_on_polarity(
#     tweets: list[Tweet], keep_positive: bool = True
# ) -> list[Tweet]:
#     """Filter the tweets based on their polarity score.
#
#     Args:
#         tweets (list): A list of Tweet namedtuples, each with a polarity score.
#         keep_positive (bool): If True, keeps only tweets with a positive polarity (polarity > 0).
#                               If False, keeps only tweets with a negative polarity (polarity < 0).
#
#     Returns:
#         list: A list of tweets filtered by the specified polarity condition.
#     """
#     func = gt if keep_positive else lt
#     return [tweet for tweet in tweets if func(tweet.polarity,0) ]
#
#
# def order_tweets_by_polarity(
#     tweets: list[Tweet], positive_highest: bool = True
# ) -> list[Tweet]:
#     """Sort tweets by their polarity score.
#
#     Args:
#         tweets (list): A list of Tweet namedtuples, each with a polarity score.
#         positive_highest (bool): If True, sorts tweets in descending order with the highest positive polarity first.
#                                  If False, sorts tweets in ascending order with the most negative polarity first.
#
#     Returns:
#         list: A list of tweets sorted by polarity according to the specified order.
#     """
#     reverse_status = True if positive_highest else False
#     return sorted(tweets,key=attrgetter('polarity'), reverse=reverse_status)
#
# from enum import Enum
#
# THUMBS_UP = '👍'  # in case you go f-string ...
#
# # move these into an Enum:
# BEGINNER = 2
# INTERMEDIATE = 3
# ADVANCED = 4
# CHEATED = 1
#
# class Score(Enum):
#     BEGINNER = 2
#     INTERMEDIATE = 3
#     ADVANCED = 4
#     CHEATED = 1
#
#     def __str__(self):
#         return f"{self.name} => {THUMBS_UP*self.value}"
#
#     @classmethod
#     def average(cls):
#         return sum([s.value for s in cls]) / len(cls)
#
# for level in Score:
#     print(str(level))
#
# def flatten(list_of_lists):
#     lst = []
#     for element in list_of_lists:
#         if type(element) == list or type(element)==tuple:
#             lst.extend(flatten(element))
#         else:
#             lst.append(element)
#     return lst
#
# inp = [1, (2, 3) ]
#
# print(flatten(inp))
#
#
# def dec_to_hex(number):
#     base10_to_base16_dict = {i:str(i) for i in range(10)}
#     letter_dict = { num:letter  for num, letter in zip(range(10,16), 'A B C D E F'.split())}
#     base10_to_base16_dict.update(letter_dict)
#     return f"{base10_to_base16_dict[number//16]}{base10_to_base16_dict[number%16]}"
#
#
# def rgb_to_hex(rgb):
#     """Receives (r, g, b)  tuple, checks if each rgb int is within RGB
#        boundaries (0, 255) and returns its converted hex, for example:
#        Silver: input tuple = (192,192,192) -> output hex str = #C0C0C0"""
#     for base_10 in rgb:
#         if not ( 0<=base_10<=255 ):
#             raise ValueError
#     return f'#{"".join([dec_to_hex(base_10) for base_10 in rgb])}'

# How to convert decimal number to base 16 number
#
# from collections import OrderedDict
#
# def romanize(decimal_number):
#     """Takes a decimal number int and converts its Roman Numeral str"""
#     if not ((type(decimal_number)==int) and (0<decimal_number<4000)):
#         raise ValueError
#
#     roman_orderd_dict = OrderedDict(
#         [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
#          (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')])
#
#     roman_list = []
#     for num, letter in roman_orderd_dict.items():
#         if decimal_number>=num:
#             quotient = decimal_number//num
#             roman_list.append(letter*quotient)
#             decimal_number = decimal_number % num
#
#     roman_numeral = ''.join(roman_list)
#     return roman_numeral
# us_state_abbrev = {'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ',
#                    'Arkansas': 'AR', 'California': 'CA', 'Colorado': 'CO',
#                    'Connecticut': 'CT', 'Delaware': 'DE', 'Florida': 'FL',
#                    'Georgia': 'GA', 'Hawaii': 'HI', 'Idaho': 'ID',
#                    'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA',
#                    'Kansas': 'KS', 'Kentucky': 'KY', 'Louisiana': 'LA',
#                    'Maine': 'ME', 'Maryland': 'MD', 'Massachusetts': 'MA',
#                    'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS',
#                    'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE',
#                    'Nevada': 'NV', 'New Hampshire': 'NH', 'New Jersey': 'NJ',
#                    'New Mexico': 'NM', 'New York': 'NY',
#                    'North Carolina': 'NC', 'North Dakota': 'ND',
#                    'Ohio': 'OH', 'Oklahoma': 'OK', 'Oregon': 'OR',
#                    'Pennsylvania': 'PA', 'Rhode Island': 'RI',
#                    'South Carolina': 'SC', 'South Dakota': 'SD',
#                    'Tennessee': 'TN', 'Texas': 'TX', 'Utah': 'UT',
#                    'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA',
#                    'West Virginia': 'WV', 'Wisconsin': 'WI', 'Wyoming': 'WY'}
#
# states = ['Oklahoma', 'Kansas', 'North Carolina', 'Georgia', 'Oregon',
#           'Mississippi', 'Minnesota', 'Colorado', 'Alabama',
#           'Massachusetts', 'Arizona', 'Connecticut', 'Montana',
#           'West Virginia', 'Nebraska', 'New York', 'Nevada', 'Idaho',
#           'New Jersey', 'Missouri', 'South Carolina', 'Pennsylvania',
#           'Rhode Island', 'New Mexico', 'Alaska', 'New Hampshire',
#           'Tennessee', 'Washington', 'Indiana', 'Hawaii', 'Kentucky',
#           'Virginia', 'Ohio', 'Wisconsin', 'Maryland', 'Florida',
#           'Utah', 'Maine', 'California', 'Vermont', 'Arkansas', 'Wyoming',
#           'Louisiana', 'North Dakota', 'South Dakota', 'Texas',
#           'Illinois', 'Iowa', 'Michigan', 'Delaware']
#
# NOT_FOUND = 'N/A'
#
#
# def get_every_nth_state(states=states, n=10):
#     """Return a list with every nth item (default argument n=10, so every
#        10th item) of the states list above (remember: lists keep order)"""
#
#     return [state for index, state in enumerate(states, start=1) if index%n==0]
#
#
# def get_state_abbrev(state_name, us_state_abbrev=us_state_abbrev):
#     """Look up a state abbreviation by querying the us_state_abbrev
#        dict by full state name, for instance 'Alabama' returns 'AL',
#        'Illinois' returns 'IL'.
#        If the state is not in the dict, return 'N/A' which we stored
#        in the NOT_FOUND constant (takeaway: dicts are great for lookups)"""
#     return us_state_abbrev.get(state_name,'N/A')
#
#
# def get_longest_state(data):
#     """Receives data, which can be the us_state_abbrev dict or the states
#        list (see above). It returns the longest state measured by the length
#        of the string"""
#
#     return max(data,key=len)
#
#
#
# def combine_state_names_and_abbreviations(us_state_abbrev=us_state_abbrev,
#                                           states=states):
#     """Get the first 10 state abbreviations from the (sorted) us_state_abbrev dict,
#        and the last 10 states from the (sorted) states list (see also above).
#        Combine these two lists into a new list and return it.
#        Here is the truncated resulting list (see also the tests):
#        ['AK', 'AL', 'AZ', ..., 'West Virginia', 'Wisconsin', 'Wyoming']"""
#     sorted_state_abbr = [us_state_abbrev[state] for state in sorted(us_state_abbrev,key = lambda x: us_state_abbrev[x])]
#     abbre_lst = sorted_state_abbr[:10]
#     state_lst = sorted(states)[-10:]
#     return abbre_lst + state_lst
#     #return sorted(us_state_abbrev.values())[:10] + sorted(states)[-10:]
#
# from collections import Counter, defaultdict
# import csv
# import requests
# import io
#
# CSV_URL = 'https://raw.githubusercontent.com/pybites/SouthParkData/master/by-season/Season-{}.csv' # noqa E501
#
#
# def get_season_csv_file(season):
#     """Receives a season int, and downloads loads in its
#        corresponding CSV_URL"""
#     with requests.Session() as s:
#         download = s.get(CSV_URL.format(season))
#         return download.content.decode('utf-8')
#
#
# def get_num_words_spoken_by_character_per_episode(content):
#     """Receives loaded csv content (str) and returns a dict of
#        keys=characters and values=Counter object,
#        which is a mapping of episode=>words spoken"""
#
#     data_file = io.StringIO(content)
#     reader = csv.DictReader(data_file)
#     characters_dict = defaultdict(lambda: Counter())
#
#     for row in reader:
#         characters_dict[row['Character']][row['Episode']] += len(row['Line'].split())
#     return characters_dict
#
# from collections import namedtuple
# from datetime import datetime
#
# TimeOffset = namedtuple('TimeOffset', 'offset date_str divider')
#
# NOW = datetime.now()
# MINUTE, HOUR, DAY = 60, 60*60, 24*60*60
# TIME_OFFSETS = (
#     TimeOffset(10, 'just now', None),
#     TimeOffset(MINUTE, '{} seconds ago', None),
#     TimeOffset(2*MINUTE, 'a minute ago', None),
#     TimeOffset(HOUR, '{} minutes ago', MINUTE),
#     TimeOffset(2*HOUR, 'an hour ago', None),
#     TimeOffset(DAY, '{} hours ago', HOUR),
#     TimeOffset(2*DAY, 'yesterday', None),
# )
#
#
# def pretty_date(date):
#     """Receives a datetime object and converts/returns a readable string
#        using TIME_OFFSETS"""
#     pass
#
# from collections import UserDict
# from datetime import date
# from xdrlib import raise_conversion_error
#
# from Demos.security.set_file_audit import dir_name
#
# MSG = 'Hey {}, there are more people with your birthday!'

#
#
# class BirthdayDict(UserDict):
#     """
#     Override UserDict to print a message every time a new person is added
#     that has the same birthday (day+month) as somebody already in the dict
#     """
#
#     def __setitem__(self, name, birthday):
#         has_birthday = any(birthday.strftime('%d/%m') == dt.strftime('%d/%m')
#                            for dt in self.values())
#
#         if has_birthday:
#             print(MSG.format(name))
#
#         super().__setitem__(name, birthday)


#
# class BirthdayDict(UserDict):
#     """
#     Override UserDict to print a message every time a new person is added
#     that has the same birthday (day+month) as somebody already in the dict
#     """
#
#     def __setitem__(self, key, value):
#         # Your logic here
#         for name, birthday in self.data.items():
#             birthday: date
#             if birthday.month == value.month and birthday.day == value.day:
#                 print(MSG.format(key))
#                 break
#
#         super().__setitem__(key, value)
#         # Check if there are any existing birthdays that matches.
#
#
#
# class BirthdayDict(UserDict):
#     """
#     Override UserDict to print a message every time a new person is added
#     that has the same birthday (day+month) as somebody already in the dict
#     """
#     def __setitem__(self, key, value):
#         # Your logic here
#         has_data = any(value.strftime('%m%d') ==birthday.strftime('%m%d')  for name, birthday in self.data.items())
#         if has_data:
#             print(MSG.format(key))
#         super().__setitem__(key, value)
#
#
#
#         # Check if there are any existing birthdays that matches.
#
#
#
# new_data={'Jim':date(1972,12,2)}
# b1 = BirthdayDict(new_data)
# b1['Mary'] = date(1900,12,2)
#
# bd = BirthdayDict()
# from collections import defaultdict
# import os
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup
#
#
# # prep data
# tmp = os.getenv("TMP", "/tmp")
# page = 'us_holidays.html'
# holidays_page = os.path.join(tmp, page)
# urlretrieve(
#     f'https://bites-data.s3.us-east-2.amazonaws.com/{page}',
#     holidays_page
# )
#
# with open(holidays_page) as f:
#     content = f.read()
#
# holidays = defaultdict(list)
#
#
# def get_us_bank_holidays(content=content):
#     """Receive scraped html output, make a BS object, parse the bank
#        holiday table (css class = list-table), and return a dict of
#        keys -> months and values -> list of bank holidays"""
#
#     soup = BeautifulSoup(content, "html.parser")
#     data_table =soup.find('table', class_='list-table').contents[4]
#     for time, name, in zip(data_table.find_all('time'), data_table.find_all('a')):
#         holidays[time.string.split('-')[1]].append(name.string.strip())
#     return holidays
#
# from itertools import cycle
# import string
#
# def sequence_generator():
#     for letter,number in zip(cycle(string.ascii_uppercase), cycle(range(1,len(string.ascii_uppercase)+1))):
#         yield number
#         yield letter
#
# import requests
#
# IPINFO_URL = 'http://ipinfo.io/{}/json'
#
#
# def get_ip_country(ip_address):
#     """Receives ip address string, use IPINFO_URL to get geo data,
#        parse the json response returning the country code of the IP"""
#
#     new_address = IPINFO_URL.format(ip_address)
#     response = requests.get(new_address)
#     ip_info = response.json()
#     return ip_info.get("country")
#


# def extract_non_ascii_words(text):
#     """Filter a text returning a list of non-ascii words"""
#     filter_list = []
#     for word in text.split():
#         for char in word:
#             if not 0<=ord(char)<128:
#                 filter_list.append(word)
#                 break
#     return filter_list
#
# def extract_non_ascii_words(text):
#     return [word for word in text.split() if any(char for char in word if not 0<=ord(char)<128)]
#
# import os
# import sys
# import urllib.request
#
# # PREWORK (don't modify): import colors, save to temp file and import
# tmp = os.getenv("TMP", "/tmp")
# color_values_module = os.path.join(tmp, 'color_values.py')
# urllib.request.urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/color_values.py',
#     color_values_module
# )
# sys.path.append(tmp)
#
# # should be importable now
# from color_values import COLOR_NAMES  # noqa E402
#
#
# class Color:
#     """Color class.
#
#     Takes the string of a color name and returns its RGB value.
#     """
#     def __init__(self, color:str):
#         self.color = color
#         self.rgb = COLOR_NAMES.get(color.upper())
#
#     @staticmethod
#     def hex2rgb(hex_str):
#         """Class method that converts a hex value into an rgb one"""
#
#         # Check valid format
#         if not (hex_str[0] == '#' and len(hex_str) == 7):
#             raise ValueError
#
#         for char in hex_str[1:]:
#             if not (48 <=ord(char)<=57 or 97 <=ord(char) <= 102):
#                 raise ValueError
#
#         letters_only_str = hex_str[1:]
#         return tuple([int(letters_only_str[index:index+2],16) for index, item in enumerate(letters_only_str) if index%2==0])
#
#
#
#     @staticmethod
#     def rgb2hex(rgb_tuple):
#         """Class method that converts an rgb value into a hex one"""
#         if type(rgb_tuple) != tuple:
#             raise ValueError
#
#         for val in rgb_tuple:
#             if not 0 <= val <=255:
#                 raise ValueError
#         return '#' + ''.join(["{:02x}".format(val) for val in rgb_tuple])
#
#
#     def __repr__(self):
#         """Returns the repl of the object"""
#         return f"Color('{self.color}')"
#
#     def __str__(self):
#         """Returns the string value of the color object"""
#         return str(self.rgb) if self.rgb else "Unknown"
#
# import os
# ONE_KB = 1024
# import glob

#
# def get_files(dirname, size_in_kb):
#     """Return files in dirname that are >= size_in_kb"""
#
#     file_list = []
#     for file in os.listdir(dirname):
#         complete_path = os.path.join(dirname,file)
#         if os.path.isfile(complete_path):
#             if os.stat(complete_path).st_size/ONE_KB >= size_in_kb:
#                 file_list.append(file)
#     return file_list
#
# def get_files(dirname, size_in_kb):
#     """Return files in dirname that are >= size_in_kb"""
#     return (file for file in glob.glob(f"{dirname}/*")
#         if os.stat(file).st_size/ONE_KB >= size_in_kb)
#
# from functools import wraps
#
#
# DEFAULT_TEXT = ('Subscribe to our blog (sidebar) to periodically get '
#                 'new PyBites Code Challenges (PCCs) in your inbox')
# DOT = '.'
#
#
# def strip_range(start, end):
#     """Decorator that replaces characters of a text by dots, from 'start'
#        (inclusive) to 'end' (exclusive) = like range.
#
#         So applying this decorator on a function like this and 'text'
#         being 'Hello world' it would convert it into 'Hel.. world' when
#         applied like this:
#
#         @strip_range(3, 5)
#         def gen_output(text):
#             return text
#     """
#     def wrapper(func):
#         @wraps(func)
#         def inner(*args, **kwargs):
#             my_str = func(*args, **kwargs)
#             return ''.join([DOT if start <= index < end else char for index, char in enumerate(my_str)])
#         return inner
#     return wrapper
#
# @strip_range(3, 5)
# def gen_output(text):
#     return text
#
# print(gen_output('My name is John. '))
#
# def get_duplicate_indices(words):
#     """Given a list of words, loop through the words and check for each
#        word if it occurs more than once.
#        If so return the index of its first occurrence.
#        For example in the following list 'is' and 'it'
#        occur more than once, and they are at indices 0 and 1 so you would
#        return [0, 1]:
#        ['is', 'it', 'true', 'or', 'is', 'it', 'not?'] => [0, 1]
#        Make sure the returning list is unique and sorted in ascending order."""
#     word_location_dict = {}
#     word_index = []
#     for index, word in enumerate(words):
#         if  word_location_dict.get(word,None) is None:
#             word_location_dict[word] = index
#         else:
#             word_index.append(word_location_dict.get(word))
#     return sorted(set(word_index))
#
#
# from io import StringIO
#
# def generate_xmas_tree(rows=10):
#     """Generate a xmas tree of stars (*) for given rows (default 10).
#        Each row has row_number*2-1 stars, simple example: for rows=3 the
#        output would be like this (ignore docstring's indentation):
#          *
#         ***
#        *****"""
#
#     buffer = StringIO()
#     for i in range(1, rows + 1):
#         for j in range(1, rows + i):
#             if j > (rows - i):
#                 buffer.write("*")
#             else:
#                 buffer.write(" ")
#         buffer.write("\n")
#
#     return buffer.getvalue().rstrip()
#
# class Vehicle:
#     def __init__(self, brand: str, model: str, wheels: int):
#         # TODO: store brand, model, and wheels on self
#         self.brand = brand
#         self.model = model
#         self.wheels = wheels
#
#     def description(self) -> str:
#         """Return a string in the format '<brand> <model> with <wheels> wheels'"""
#         return f"{self.brand} {self.model} with {self.wheels} wheels"
#
#
# class Car(Vehicle):
#     def __init__(self, brand: str, model: str, wheels: int, doors: int):
#         # TODO: call parent __init__ using super()
#         # TODO: store doors
#         super().__init__(brand, model, wheels)
#         self.doors = doors
#
#     def honk(self) -> str:
#         """Return 'Beep beep!'"""
#         return "Beep beep!"
#
#
# class Motorbike(Vehicle):
#     def __init__(self, brand: str, model: str, wheels: int, engine_cc: int):
#         # TODO: call parent __init__ using super()
#         # TODO: store engine_cc
#         super().__init__(brand, model,wheels)
#         self.engine_cc = engine_cc
#
#     def rev_engine(self) -> str:
#         """Return '<parent class's description method> goes Vroom vroom!'"""
#         return f"{super().description()} goes Vroom vroom!"
#
# def is_anagram(word1, word2):
#     """Receives two words and returns True/False (boolean) if word2 is
#        an anagram of word1, ignore case and spacing.
#        About anagrams: https://en.wikipedia.org/wiki/Anagram"""
#
#     w1_list = [char.lower() for char in word1 if char != ' ']
#     w2_list = [char.lower() for char in word2 if char != ' ']
#     for char in w1_list:
#         try:
#             w2_list.remove(char)
#         except ValueError :
#             return False
#     if len(w2_list) > 0:
#         return False
#     return True
#
# from collections import defaultdict
#
# names = 'bob julian tim martin rod sara joyce nick beverly kevin'.split()
# ids = range(len(names))
# users = dict(zip(ids, names))  # 0: bob, 1: julian, etc
#
# friendships = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3),
#                (3, 4), (4, 5), (5, 6), (5, 7), (5, 9),
#                (6, 8), (7, 8), (8, 9)]
#
#
# def get_friend_with_most_friends(friendships, users=users):
#     """Receives the friendships list of user ID pairs,
#        parse it to see who has most friends, return a tuple
#        of (name_friend_with_most_friends, his_or_her_friends)"""
#     friendship_dict=defaultdict(set)
#     #insert into dictionary
#     for user, friend in friendships:
#        friendship_dict[user].add(friend)
#        friendship_dict[friend].add(user)
#
#         #sort dictionary based on length of dict
#     most_popular_key=sorted(friendship_dict,key=lambda key:len(friendship_dict[key]), reverse=True)[0]
#     return users[most_popular_key] , sorted([users[key] for key in friendship_dict[most_popular_key]])
#
# from collections import Counter
#
# from bs4 import BeautifulSoup
# import requests
# AMAZON = "amazon.com"
# # static copy
# TIM_BLOG = ('https://bites-data.s3.us-east-2.amazonaws.com/'
#             'tribe-mentors-books.html')
# MIN_COUNT = 3
#
#
# def load_page():
#     """Download the blog html and return its decoded content"""
#     with requests.Session() as session:
#         return session.get(TIM_BLOG).content.decode('utf-8')
#
#
# def get_top_books(content=None):
#     """Make a BeautifulSoup object loading in content,
#        find all links that contain AMAZON, extract the book title
#        (stripping spacing characters), and count them.
#        Return a list of (title, count) tuples where
#        count is at least MIN_COUNT
#     """
#     if content is None:
#         content = load_page()
#     # code here ...

# soup = BeautifulSoup(content, 'html.parser')
# b = soup.find_all('a', href=True)
# counter = Counter()
# for link in b:
#     if AMAZON in link['href'].lower():
#         counter.update([link.text.strip()] )
# filtered_counter = [(k,v) for k, v in counter.items() if v >= MIN_COUNT]
# return sorted(filtered_counter,key=lambda x: x[1], reverse=True)
#
# def get_ordinal_suffix(number):
#     """Receives a number int and returns it appended with its ordinal suffix,
#        so 1 -> 1st, 2 -> 2nd, 4 -> 4th, 11 -> 11th, etc.
#
#        Rules:
#        https://en.wikipedia.org/wiki/Ordinal_indicator#English
#        - st is used with numbers ending in 1 (e.g. 1st, pronounced first)
#        - nd is used with numbers ending in 2 (e.g. 92nd, pronounced ninety-second)
#        - rd is used with numbers ending in 3 (e.g. 33rd, pronounced thirty-third)
#        - As an exception to the above rules, all the "teen" numbers ending with
#          11, 12 or 13 use -th (e.g. 11th, pronounced eleventh, 112th,
#          pronounced one hundred [and] twelfth)
#        - th is used for all other numbers (e.g. 9th, pronounced ninth).
#        """
#     if number%100 in (11, 12, 13):
#         return f"{number}th"
#
#     mod_10 = number%10
#     match mod_10:
#         case 1:
#             return f"{number}st"
#         case 2:
#             return f"{number}nd"
#         case 3:
#             return f"{number}rd"
#         case _:
#             return f"{number}th"

# Single Dispatch:
# from functools import singledispatch

# # data types to handle:
# # int,
# # str,
# # float,
# # list,
# # set,
# # tuple
# # dict
#
#
#
#
#
# @singledispatch
# def count_down(data_type):
#     # TODO: Learn how to use singledispatch!
#     pass

#
# import requests
# from collections import Counter
#
# STOCK_DATA = 'https://bites-data.s3.us-east-2.amazonaws.com/stocks.json'
#
# # pre-work: load JSON data into program
#
# with requests.Session() as s:
#     data = s.get(STOCK_DATA).json()
#
#
# # your turn:
#
# data1 = data[0]
#
# def _cap_str_to_mln_float(cap):
#     """If cap = 'n/a' return 0, else:
#        - strip off leading '$',
#        - if 'M' in cap value, strip it off and return value as float,
#        - if 'B', strip it off, multiply by 1,000 and return
#          value as float"""
#     if cap == 'n/a':
#         return 0
#     cap=cap.strip('$')
#     val = float(cap[:-1])
#     if cap[-1]=='B':
#         val*=1000
#     return val
#
# def get_industry_cap(industry):
#     """Return the sum of all cap values for given industry, use
#        the _cap_str_to_mln_float to parse the cap values,
#        return a float with 2 digit precision"""
#     cap_vals : list = [ _cap_str_to_mln_float(i.get("cap")) for i in data if i.get("industry")==industry]
#     return round(sum(cap_vals),2)
#
# def get_stock_symbol_with_highest_cap():
#     """Return the stock symbol (e.g. PACD) with the highest cap, use
#        the _cap_str_to_mln_float to parse the cap values"""
#
#     return max(data, key=lambda x: _cap_str_to_mln_float(x["cap"])).get('symbol')
#
#
# def get_sectors_with_max_and_min_stocks():
#     """Return a tuple of the sectors with most and least stocks,
#        discard n/a"""
#
#     sectors_list = [company['sector'] for company in data if company['sector']!='n/a']
#     counter=Counter(sectors_list)
#     return (counter.most_common()[0][0], counter.most_common()[-1][0])
#
# VOWELS = list('aeiou')
#
#
# def get_word_max_vowels(text):
#     """Get the case insensitive word in text that has most vowels.
#        Return a tuple of the matching word and the vowel count, e.g.
#        ('object-oriented', 6)"""
#     # break sentence into words
#     current_max = 0
#     current_word = ''
#     for word in text.split():
#         vowel_count = sum([1 for char in word if char.lower() in VOWELS])
#         if vowel_count > current_max:
#             current_word = word.lower()
#             current_max = vowel_count
#     return (current_word, current_max)
#
# VOWELS = list('aeiou')
#
#
# def _count_vowels(word):
#     return len([c for c in word if c in VOWELS])
#
#
# def get_word_max_vowels(text):
#     """Get the case insensitive word in text that has most vowels.
#        Return a tuple of the matching word and the vowel count, e.g.
#        ('object-oriented', 6)"""
#
#     words = text.lower().split()
#     words = [(word, _count_vowels(word)) for word in words]
#
#     return max(words, key=lambda x: x[1])


#
# from collections import namedtuple
# from datetime import datetime
# from operator import attrgetter
#
# Book = namedtuple('Book', 'title authors pages published')
#
# books = [
#     Book(title="Python Interviews",
#          authors="Michael Driscoll",
#          pages=366,
#          published="2018-02-28"),
#     Book(title="Python Cookbook",
#          authors="David Beazley, Brian K. Jones",
#          pages=706,
#          published="2013-05-10"),
#     Book(title="The Quick Python Book",
#          authors="Naomi Ceder",
#          pages=362,
#          published="2010-01-15"),
#     Book(title="Fluent Python",
#          authors="Luciano Ramalho",
#          pages=792,
#          published="2015-07-30"),
#     Book(title="Automate the Boring Stuff with Python",
#          authors="Al Sweigart",
#          pages=504,
#          published="2015-04-14"),
# ]
#
#
# # all functions return books sorted in ascending order.
#
# def sort_books_by_len_of_title(books=books):
#     """
#     Expected last book in list:
#     Automate the Boring Stuff with Python
#     """
#     return sorted(books, key=lambda book:len(book.title))
#
# def sort_books_by_first_authors_last_name(books=books):
#     """
#     Expected last book in list:
#     Automate the Boring Stuff with Python
#     """
#     return sorted(books, key=lambda book:book.authors.split(',')[0].split()[-1])
#
#
# def sort_books_by_number_of_page(books=books):
#     """
#     Expected last book in list:
#     Fluent Python
#     """
#     return sorted(books, key=lambda book:book.pages)
#
#
# def sort_books_by_published_date(books=books):
#     """
#     Expected last book in list:
#     Python Interviews
#     """
#     return sorted(books, key=lambda book:book.published)


# !/usr/bin/env python3
# -*- coding: utf-8 -*-
# """
# Pairs wines and cheeses by similarity of wine name and cheese name.
# """
# from platform import python_compiler
# from urllib.error import URLError
#
# import soupsieve
# from pandas import DataFrame
#
# import heapq
# from collections import defaultdict
# from turtledemo.forest import doit1
#
# from feedparser import namespaces
# from httpx._transports import default
# from pygments.lexers import wren
# from sqlalchemy import DateTime

#
# from collections import Counter
# import operator
#
# CHEESES = [
#     "Red Leicester",
#     "Tilsit",
#     "Caerphilly",
#     "Bel Paese",
#     "Red Windsor",
#     "Stilton",
#     "Emmental",
#     "Gruyère",
#     "Norwegian Jarlsberg",
#     "Liptauer",
#     "Lancashire",
#     "White Stilton",
#     "Danish Blue",
#     "Double Gloucester",
#     "Cheshire",
#     "Dorset Blue Vinney",
#     "Brie",
#     "Roquefort",
#     "Pont l'Evêque",
#     "Port Salut",
#     "Savoyard",
#     "Saint-Paulin",
#     "Carré de l'Est",
#     "Bresse-Bleu",
#     "Boursin",
#     "Camembert",
#     "Gouda",
#     "Edam",
#     "Caithness",
#     "Smoked Austrian",
#     "Japanese Sage Derby",
#     "Wensleydale",
#     "Greek Feta",
#     "Gorgonzola",
#     "Parmesan",
#     "Mozzarella",
#     "Pipo Crème",
#     "Danish Fynbo",
#     "Czech sheep's milk",
#     "Venezuelan Beaver Cheese",
#     "Cheddar",
#     "Ilchester",
#     "Limburger",
# ]
#
# RED_WINES = [
#     "Châteauneuf-du-Pape",  # 95% of production is red
#     "Syrah",
#     "Merlot",
#     "Cabernet sauvignon",
#     "Malbec",
#     "Pinot noir",
#     "Zinfandel",
#     "Sangiovese",
#     "Barbera",
#     "Barolo",
#     "Rioja",
#     "Garnacha",
# ]
#
# WHITE_WINES = [
#     "Chardonnay",
#     "Sauvignon blanc",
#     "Semillon",
#     "Moscato",
#     "Pinot grigio",
#     "Gewürztraminer",
#     "Riesling",
# ]
#
# SPARKLING_WINES = [
#     "Cava",
#     "Champagne",
#     "Crémant d’Alsace",
#     "Moscato d’Asti",
#     "Prosecco",
#     "Franciacorta",
#     "Lambrusco",
# ]
#
# def _pair_score(wd1,wd2):
#     counter1, counter2 = Counter(wd1.lower()), Counter(wd2.lower())
#     common_len = sum((counter1 & counter2).values())
#     return common_len / (1 + pow(len(wd1) - len(wd2), 2))
#
# def _best_match_per_wine_type(wine_type):
#     wine_type_mapping ={
#         'red':RED_WINES,
#         'white':WHITE_WINES,
#         'sparkling':SPARKLING_WINES,
#     }
#     return max([(wine, cheese, _pair_score(wine, cheese)) for wine in wine_type_mapping[wine_type] for cheese in CHEESES], key=lambda x:x[2])
#
#
# def best_match_per_wine(wine_type="all"):
#     """ wine cheese pair with the highest match score
#     returns a tuple which contains wine, cheese, score
#     """
#     if wine_type not in ('red','white','sparkling','all'):
#         raise ValueError
#
#     if wine_type=='all':
#         wine_list = ['red','white','sparkling']
#     else:
#         wine_list = [wine_type]
#
#     return max([_best_match_per_wine_type(wine_type) for wine_type in wine_list], key=lambda x:x[2])
#
# def _best_cheese_per_wine(wine):
#     cheese_list=sorted([(cheese, _pair_score(wine, cheese)) for cheese in CHEESES], key=lambda x: (-x[1],x[0] ))
#     return [cheese[0] for index, cheese in enumerate(cheese_list) if index <5]
#
# def match_wine_5cheeses():
#     """  pairs all types of wines with cheeses ; returns a sorted list of tuples,
#     where each tuple contains: wine, list of 5 best matching cheeses.
#     List of cheeses is sorted by score descending then alphabetically ascending.
#     e.g: [
#     ('Barbera', ['Cheddar', 'Gruyère', 'Boursin', 'Parmesan', 'Liptauer']),
#     ...
#     ...
#     ('Zinfandel', ['Caithness', 'Bel Paese', 'Ilchester', 'Limburger', 'Lancashire'])
#     ]
#     """
#     wine_list = RED_WINES + WHITE_WINES + SPARKLING_WINES
#     return sorted([(wine,_best_cheese_per_wine(wine)) for wine in wine_list], key=lambda x: x[0])

#
# from collections import Counter
# import operator
#
# CHEESES = [
#     "Red Leicester",
#     "Tilsit",
#     "Caerphilly",
#     "Bel Paese",
#     "Red Windsor",
#     "Stilton",
#     "Emmental",
#     "Gruyère",
#     "Norwegian Jarlsberg",
#     "Liptauer",
#     "Lancashire",
#     "White Stilton",
#     "Danish Blue",
#     "Double Gloucester",
#     "Cheshire",
#     "Dorset Blue Vinney",
#     "Brie",
#     "Roquefort",
#     "Pont l'Evêque",
#     "Port Salut",
#     "Savoyard",
#     "Saint-Paulin",
#     "Carré de l'Est",
#     "Bresse-Bleu",
#     "Boursin",
#     "Camembert",
#     "Gouda",
#     "Edam",
#     "Caithness",
#     "Smoked Austrian",
#     "Japanese Sage Derby",
#     "Wensleydale",
#     "Greek Feta",
#     "Gorgonzola",
#     "Parmesan",
#     "Mozzarella",
#     "Pipo Crème",
#     "Danish Fynbo",
#     "Czech sheep's milk",
#     "Venezuelan Beaver Cheese",
#     "Cheddar",
#     "Ilchester",
#     "Limburger",
# ]
#
# RED_WINES = [
#     "Châteauneuf-du-Pape",  # 95% of production is red
#     "Syrah",
#     "Merlot",
#     "Cabernet sauvignon",
#     "Malbec",
#     "Pinot noir",
#     "Zinfandel",
#     "Sangiovese",
#     "Barbera",
#     "Barolo",
#     "Rioja",
#     "Garnacha",
# ]
#
# WHITE_WINES = [
#     "Chardonnay",
#     "Sauvignon blanc",
#     "Semillon",
#     "Moscato",
#     "Pinot grigio",
#     "Gewürztraminer",
#     "Riesling",
# ]
#
# SPARKLING_WINES = [
#     "Cava",
#     "Champagne",
#     "Crémant d’Alsace",
#     "Moscato d’Asti",
#     "Prosecco",
#     "Franciacorta",
#     "Lambrusco",
# ]
#
#
# def _score(wine_type="all"):
#     """ scores wine-cheese pairs by similiarity of names
#                  sum of values of intersection of char counters of names
#     similarity = -------------------------------------------------------
#                  1 + square of length difference of names
#     returns a list of tuples, where each tuple contains: cheese, wine, score
#     """
#     wine_types = {"white": WHITE_WINES, "red": RED_WINES, "sparkling": SPARKLING_WINES}
#     if wine_type == "all":
#         wines = RED_WINES + WHITE_WINES + SPARKLING_WINES
#     else:
#         if wine_type not in wine_types.keys():
#             raise ValueError("unrecognized wine type")
#         wines = wine_types[wine_type]
#     wi_ch_pairs = []
#     for cheese in CHEESES:
#         ch_cnt = Counter(cheese.lower())
#         for wine in wines:
#             wi_cnt = Counter(wine.lower())
#             wi_cnt_ch_cnt = wi_cnt & ch_cnt
#             square_len_diff = (len(cheese) - len(wine)) ** 2
#             similarity = sum(wi_cnt_ch_cnt.values()) / (1 + square_len_diff)
#             wi_ch_pairs.append((wine, cheese, similarity))
#     return wi_ch_pairs
#
#
# def best_match_per_wine(wine_type="all"):
#     """ wine cheese pair with the highest score
#     returns a tuple which contains wine, cheese, score
#     """
#     return sorted(_score(wine_type), key=lambda x: x[2])[-1]
#
#
# def match_wine_5cheeses():
#     """  pairs all types of wines with cheeses ; returns a sorted list of tuples,
#     where each tuple contains: wine, list of 5 best matching cheeses
#     list of cheeses is sorted by score descending then alphabetically ascending
#     """
#     pre_sort = sorted(_score(), key=lambda x: x[1], reverse=True)
#     wi_ch_pairs_srt = sorted(pre_sort, key=operator.itemgetter(0, 2))
#     matches_wine_5cheeses = []
#     len_c = len(CHEESES)
#
#     for i in range(0, len(wi_ch_pairs_srt), len_c):
#         w = wi_ch_pairs_srt[i][0]
#         cheeses_5 = []
#         for j in range(i + len_c - 1, i + len_c - 6, -1):
#             cheeses_5.append(wi_ch_pairs_srt[j][1])
#         matches_wine_5cheeses.append((w, cheeses_5))
#     return matches_wine_5cheeses
# class Animal:
#     start_val = 10001
#     animal_list = []
#
#     def __init__(self, name:str):
#         self.index = Animal.start_val
#         self.name = name.title()
#         Animal.animal_list.append(self)
#         Animal.start_val+=1
#
#     def __str__(self):
#         return f"{self.index}. {self.name}"
#
#     @classmethod
#     def zoo(cls):
#         return "\n".join((str(animal) for animal in Animal.animal_list))

#
# dog = Animal('dog')
# print(dog)
# cat = Animal('cat')
# fish = Animal('fish')
# lion = Animal('lion')
# mouse = Animal('mouse')
# print(Animal.zoo())
#
# import pandas as pd
#
# data = "https://bites-data.s3.us-east-2.amazonaws.com/summer.csv"
#
#
# def athletes_most_medals(data: str = data) -> pd.Series:
#     df = pd.read_csv(data)
#     df_by_athlete_gender = df.groupby(['Athlete', 'Gender'])
#     df_by_ag_count = df_by_athlete_gender['Medal'].count()
#     df_flat = df_by_ag_count.reset_index()
#     df_athlete = df_flat.set_index('Athlete')
#     df_athlete_medal =df_athlete['Medal']
#     df_gender_athelte_idx=df_athlete.groupby('Gender').idxmax()
#     b = df_gender_athelte_idx['Medal']
#     return df_athlete_medal[b]
#
# from enum import Enum
# from datetime import datetime
# from collections import Counter
#
#
# class DateFormat(Enum):
#     DDMMYY = 0  # dd/mm/yy
#     MMDDYY = 1  # mm/dd/yy
#     YYMMDD = 2  # yy/mm/dd
#     NONPARSABLE = -999
#
#     @classmethod
#     def get_d_parse_formats(cls, val=None):
#         """ Arg:
#         val(int | None) enum member value
#         Returns:
#         1. for val=None a list of explicit format strings
#             for all supported date formats in this enum
#         2. for val=n an explicit format string for a given enum member value
#         """
#         d_parse_formats = ["%d/%m/%y", "%m/%d/%y", "%y/%m/%d"]
#         if val is None:
#             return d_parse_formats
#         if 0 <= val <= len(d_parse_formats):
#             return d_parse_formats[val]
#         raise ValueError
#
#
# class InfDateFmtError(Exception):
#     """custom exception when it is not possible to infer a date format
#     e.g. too many NONPARSABLE or a tie """
#     pass
#
#
# def _maybe_DateFormats(date_str):
#     """ Args:
#     date_str (str) string representing a date in unknown format
#     Returns:
#     a list of enum members, where each member represents
#     a possible date format for the input date_str
#     """
#     d_parse_formats = DateFormat.get_d_parse_formats()
#     maybe_formats = []
#     for idx, d_parse_fmt in enumerate(d_parse_formats):
#         try:
#             _parsed_date = datetime.strptime(date_str, d_parse_fmt) # pylint: disable=W0612
#             maybe_formats.append(DateFormat(idx))
#         except ValueError:
#             pass
#     if len(maybe_formats) == 0:
#         maybe_formats.append(DateFormat.NONPARSABLE)
#     return maybe_formats
#
#
# def get_dates(dates):
#     """ Args:
#     dates (list) list of date strings
#     where each list item represents a date in unknown format
#     Returns:
#     list of date strings, where each list item represents
#     a date in yyyy-mm-dd format. Date format of input date strings is
#     inferred based on the most prevalent format in the dates list.
#     Allowed/supported date formats are defined in a DF enum class.
#     """
#
#     # set up the counter
#     counter = Counter()
#     # make list of possible formats
#     dt_list_of_list = [_maybe_DateFormats(dt) for dt in dates]
#     # count the possible formats
#     for lst in dt_list_of_list:
#         counter.update(lst)
#     # Non parsable
#     if counter.most_common()[0][0]==DateFormat.NONPARSABLE:
#         raise InfDateFmtError
#     # See if the top two have the same count
#     if len(counter.most_common())>2 and counter.most_common()[0][1] == counter.most_common()[1][1]:
#         raise InfDateFmtError
#
#     # There is one dominant format.
#     most_common_format = counter.most_common()[0][0]
#     return_list = []
#     for dt in dates:
#         try:
#             _parsed_date = datetime.strptime(dt,DateFormat.get_d_parse_formats(most_common_format.value))
#             return_list.append(_parsed_date.strftime("%Y-%m-%d"))
#         except ValueError:
#             return_list.append('Invalid')
#
#     return return_list
#
# from collections import namedtuple
#
# MIN_SCORE = 4
# DICE_VALUES = range(1, 7)
#
# Player = namedtuple('Player', 'name scores')
#
#
# def calculate_score(scores):
#     """Based on a list of score ints (dice roll), calculate the
#        total score only taking into account >= MIN_SCORE
#        (= eyes of the dice roll).
#
#        If one of the scores is not a valid dice roll (1-6)
#        raise a ValueError.
#
#        Returns int of the sum of the scores.
#     """
#     total = 0
#     for score in scores:
#         if type(score)!= int or not 0 <= score <= 6:
#             raise ValueError
#         if score >= MIN_SCORE:
#             total += score
#     return total
#
#
#
# def get_winner(players):
#     """Given a list of Player namedtuples return the player
#        with the highest score using calculate_score.
#
#        If the length of the scores lists of the players passed in
#        don't match up raise a ValueError.
#
#        Returns a Player namedtuple of the winner.
#        You can assume there is only one winner.
#
#        For example - input:
#          Player(name='player 1', scores=[1, 3, 2, 5])
#          Player(name='player 2', scores=[1, 1, 1, 1])
#          Player(name='player 3', scores=[4, 5, 1, 2])
#
#        output:
#          Player(name='player 3', scores=[4, 5, 1, 2])
#     """
#     for index, player in enumerate(players):
#         player : Player
#         if index == 0:
#             num_scores =  len(player.scores)
#             max_score = calculate_score(player.scores)
#             winner = player
#         else:
#              if num_scores != len(player.scores):
#                  raise ValueError
#              if max_score < calculate_score(player.scores):
#                  winner = player
#     return winner
#
# I like the solution better than mine.
#     # score_lengths = {len(player.scores) for player in players}
#     # if len(score_lengths) > 1:
#     #     raise ValueError('Players with different amount of score')
#     #
#     # return max(players, key=lambda x: calculate_score(x.scores))
#
# from datetime import date
# from dateutil.relativedelta import relativedelta
#
# START_DATE = date(2018, 11, 1)
# MIN_DAYS_TO_COUNT_AS_MONTH = 10
# MONTHS_PER_YEAR = 12
#
#
# def calc_months_passed(year, month, day):
#     """Construct a date object from the passed in arguments.
#        If this fails due to bad inputs reraise the exception.
#        Also if the new date is < START_DATE raise a ValueError.
#
#        Then calculate how many months have passed since the
#        START_DATE constant. We suggest using dateutil.relativedelta!
#
#        One rule: if a new month is >= 10 (MIN_DAYS_TO_COUNT_AS_MONTH)
#        days in, it counts as an extra  month.
#
#        For example:
#        date(2018, 11, 10) = 9 days in => 0 months
#        date(2018, 11, 11) = 10 days in => 1 month
#        date(2018, 12, 11) = 1 month + 10 days in => 2 months
#        date(2019, 12, 11) = 1 year + 1 month + 10 days in => 14 months
#        etc.
#
#        See the tests for more examples.
#
#        Return the number of months passed int.
#     """
#
#
#     new_date = date(year, month, day)
#     if START_DATE > new_date:
#         raise ValueError
#
#     difference = relativedelta(new_date, START_DATE)
#     num_months = difference.months
#     if difference.days >= 10:
#         num_months += 1
#
#     num_months += difference.years * MONTHS_PER_YEAR
#
#     return num_months
#
# STAR = '*'
#
# def gen_rhombus(width):
#     """Create a generator that yields the rows of a rhombus row
#        by row. So if width = 5 it should generate the following
#        rows one by one:
#
#        gen = gen_rhombus(5)
#        for row in gen:
#            print(row)
#
#         output:
#           *
#          ***
#         *****
#          ***
#           *
#     """
#     # center_row = int((1 + width) / 2)
#     # for row in range(1, width+1):
#     #     dis_from_center_row = abs(row - center_row)
#     #     spaces = 2 * dis_from_center_row
#     #     num_stars = width - spaces
#     #     yield (STAR*num_stars).center(width)
#
#
#
# #
# # # utilize ^ for center align
# # def _print_row(i, width):
# #     return f'{STAR*i: ^{width}}'
# # _print_row(6,3)
# #
# # # range can take positive and negative steps
# from datetime import date
#
# from dateutil.relativedelta import relativedelta
# from dateutil.rrule import rrule, WEEKLY, MO,TU,WE,TH,FR
# from datetime import datetime
# TODAY = date(year=2018, month=11, day=29)

#
# def get_hundred_weekdays(start_date=TODAY):
#     """Return a list of hundred date objects starting from
#        start_date up till 100 weekdays later, so +100 days
#        skipping Saturdays and Sundays"""
#     day_count = 0
#     weekday_list = []
#     current_day = start_date
#     while day_count < 100:
#
#         if current_day.weekday() < 5:
#             weekday_list.append(current_day)
#             day_count += 1
#         current_day = current_day + relativedelta(days=1)
#     return weekday_list
#
# def get_hundred_weekdays(start_date=TODAY):
#     """Return a list of hundred date objects starting from
#        start_date up till 100 weekdays later, so +100 days
#        skipping Saturdays and Sundays"""
#
#     dt_gen = rrule(WEEKLY, byweekday=[MO, TU, WE, TH, FR], dtstart=start_date, count=100)
#     return [dt.date() for dt in dt_gen]
#
#
# from itertools import groupby
# from collections import defaultdict
#
# cars = [
#     # need mock data? -> https://www.mockaroo.com == awesome
#     ('Mercedes-Benz', '300D'), ('Mercedes-Benz', '600SEL'),
#     ('Toyota', 'Avalon'), ('Ford', 'Bronco'),
#     ('Chevrolet', 'Cavalier'), ('Chevrolet', 'Corvette'),
#     ('Mercedes-Benz', 'E-Class'), ('Hyundai', 'Elantra'),
#     ('Volkswagen', 'GTI'), ('Toyota', 'Highlander'),
#     ('Chevrolet', 'Impala'), ('Nissan', 'Maxima'),
#     ('Ford', 'Mustang'), ('Kia', 'Optima'),
#     ('Volkswagen', 'Passat'), ('Nissan', 'Pathfinder'),
#     ('Volkswagen', 'Routan'), ('Hyundai', 'Sonata'),
#     ('Kia', 'Sorento'), ('Kia', 'Sportage'),
#     ('Ford', 'Taurus'), ('Nissan', 'Titan'),
#     ('Toyota', 'Tundra'), ('Hyundai', 'Veracruz'),
# ]
#
#
# def group_cars_by_manufacturer(cars):
#     """Iterate though the list of (manufacturer, model) tuples
#        of the cars list defined above and generate the output as described
#        in the Bite description (see the tests for the full output).
#
#        No return here, just print to the console. We use pytest > capfd to
#        validate your output :)
#     """
#     car_dict =  defaultdict(list)
#     for make, model in cars:
#         car_dict[make].append(model)
#
#     # sort by make
#     sorted_car_dict = sorted(car_dict)
#
#     for make in sorted_car_dict:
#         print(make.upper())
#         for model in sorted(car_dict.get(make)):
#             print(f"- {model}")
#         print()
#
# import json
#
# members = """
# id,first_name,last_name,email
# 1,Junie,Kybert;jkybert0@army.mil
# 2,Sid,Churching|schurching1@tumblr.com
# 3,Cherry;Dudbridge,cdudbridge2@nifty.com
# 4,Merrilee,Kleiser;mkleiser3@reference.com
# 5,Umeko,Cray;ucray4@foxnews.com
# 6,Jenifer,Dale|jdale@hubpages.com
# 7,Deeanne;Gabbett,dgabbett6@ucoz.com
# 8,Hymie,Valentin;hvalentin7@blogs.com
# 9,Alphonso,Berwick|aberwick8@symantec.com
# 10,Wyn;Serginson,wserginson9@naver.com
# """
#
#
# def convert_to_json(members=members):
#     lines = members.splitlines()
#     header = lines[1]
#     data = lines[2:]
#     header_fields = header.split(',')
#     delimiters =['|',';',',']
#
#     output = []
#     for line in data:
#         for delimiter in delimiters:
#             line = line.replace(delimiter, ' ')
#         fields = line.split(' ')
#         output.append(dict(zip(header_fields,fields)))
#     return json.dumps(output)

# from collections import namedtuple
# from datetime import datetime
#
# Composer = namedtuple('Composer', 'name born died')
# Opera = namedtuple('Opera', 'author play date')
#
# composers = {
#     "beethoven": Composer("Ludwig van Beethoven",
#                           "17 December 1770", "26 March 1827"),
#     "wagner": Composer("Richard Wagner",
#                        "22 May 1813", "13 February 1883"),
#     "verdi": Composer("Giuseppe Verdi",
#                       "9 October 1813", "27 January 1901"),
#     "mozart": Composer("Wolfgang Amadeus Mozart",
#                        "27 January 1756", "5 December 1791"),
# }
#
# operas = [
#     Opera("mozart", "Apollo and Hyacinth", "13 May 1767"),
#     Opera("mozart", "Marriage of Figaro", "1 May 1786"),
#     Opera("mozart", "Don Giovanni", "29 October 1787"),
#     Opera("mozart", "Così fan tutte", "6 January 1790"),
#     Opera("mozart", "The Clemency of Titus", "6 September 1791"),
#     Opera("mozart", "The Magic Flute", "30 September 1791"),
#     Opera("wagner", "The Fairies", "29 June 1888"),
#     Opera("wagner", "Rienzi", "20 October 1842"),
#     Opera("wagner", "The Flying Dutchman", "2 January 1843"),
#     Opera("wagner", "Tannhäuser", "19 October 1845"),
#     Opera("wagner", "Lohengrin", "28 August 1850"),
#     Opera("wagner", "The Rhinegold", "22 September 1869"),
#     Opera("wagner", "The Valkyrie", "26 June 1870"),
#     Opera("wagner", "Siegfried", "16 August 1876"),
#     Opera("wagner", "Twilight of the Gods", "17 August 1876"),
#     Opera("wagner", "Tristan and Isolde", "10 June 1865"),
#     Opera("wagner", "The Master-Singers of Nuremberg", "21 June 1868"),
#     Opera("wagner", "Parsifal", "26 July 1882"),
#     Opera("beethoven", "Fidelio", "20 November 1805"),
#     Opera("verdi", "Nabucco", "9 March 1842"),
#     Opera("verdi", "Ernani", "9 March 1844"),
#     Opera("verdi", "Macbeth", "14 March 1847"),
#     Opera("verdi", "Il corsaro", "25 October 1848"),
#     Opera("verdi", "Rigoletto", "11 March 1851"),
#     Opera("verdi", "La traviata", "6 March 1853"),
#     Opera("verdi", "Aroldo", "16 August 1857"),
#     Opera("verdi", "Macbeth", "21 April 1865"),
#     Opera("verdi", "Don Carlos", "11 March 1867"),
#     Opera("verdi", "Aida", "24 December 1871"),
#     Opera("verdi", "Otello", "5 February 1887"),
#     Opera("verdi", "Falstaff", "9 February 1893"),
# ]
#
#
# def _get_date(date_str):
#     return datetime.date(datetime.strptime(date_str, "%d %B %Y"))
#
# def _is_alive(opera:Opera, guest:Composer):
#     """
#     This boolean function determines if a composer is alive when an opera premiers
#     :param opera:
#     :param composer:
#     :return:
#     """
#     opera_date = _get_date(opera.date)
#     guest_birth = _get_date(guest.born)
#     guest_death = _get_date(guest.died)
#     return guest_birth <= opera_date <= guest_death
#
# def operas_both_at_premiere(guest, composer):
#     """Retrieves a list of titles of operas, where the guest and the composer
#        could have been together at premiere.
#
#        That is the Opera.author matches the composer passed in, and both guest
#        and composer are alive at the time of Opera.date.
#
#        If guest and/or composer are not in the composers dict, raise a
#        ValueError
#
#        Args:
#        guest (str): one of the composers but not the author of an opera
#        composer (str): the author of an opera
#
#        Returns a list (or generator) of titles of operas.
#     """
#     #for each opera
#     #  if the author is the composer
#     #  if the guest is NOT the composer
#     #  if the guest is alive during that opera
#         # add the composer
#     if not (guest in composers and composer in composers):
#         raise ValueError
#
#     return [opera.play for opera in operas if (opera.author==composer) and
#             guest != composer and _is_alive(opera, composers[guest]) and
#             _is_alive(opera, composers[composer])]
#
# verdi_wagner = list(operas_both_at_premiere("verdi", "wagner"))
#
# from dataclasses import dataclass, field
#
# @dataclass(order=)
# class Bite:
#     number: int
#     title: str
#     level: str = field(default='Beginner')
#
#     def __post_init__(self):
#         title_list = self.title.split()
#         title_list[0] = title_list[0].title()
#         self.title = ' '.join(title_list)
#
#     def __lt__(self, other):
#         return self.number < other.number
#
# b1 = Bite(3,"my name is Jane")

#
# @dataclass(order=True)
# class Bite:
#     number: int
#     title: str
#     level: str = 'Beginner'
#
#     def __post_init__(self):
#         self.title = self.title.capitalize()
# import re
#
# def split_words_and_quoted_text(text):
#     """Split string text by space unless it is
#        wrapped inside double quotes, returning a list
#        of the elements.
#
#        For example
#        if text =
#        'Should give "3 elements only"'
#
#        the resulting list would be:
#        ['Should', 'give', '3 elements only']
#     """
#     pattern = r'(?P<bg>.*)"(?P<dq>.+)"(?P<ed>.*)'
#     match = re.match(pattern, text)
#     match_dict = match.groupdict()
#     lst = []
#     if match_dict['bg']:
#         lst.extend(match_dict['bg'].split())
#     lst.append(match_dict['dq'])
#     if match_dict['ed']:
#         lst.extend(match_dict['ed'].split())
#
#     return lst
#
# def split_words_and_quoted_text(text: str) -> List:
#     match = re.search(r'(.+)?"(.+)"(.+)?', text)
#     if match:
#         groups = match.groups()
#         return (
#             (groups[0].split() if groups[0] else []) +
#             [groups[1] if groups[1] else []] +
#             (groups[2].split() if groups[2] else [])
#         )
#
# from collections import defaultdict
#
# CHARACTERS = ['Red Riding Hood',
#               # we're omitting 'mother' here for simplicity
#               # (= substring grandmother)
#               ('Grandmother', 'Grandma', 'Granny'),
#               'wolf', 'woodsman']
#
# text = """
# Once upon a time, there was a little girl who lived in a village near the forest.  Whenever she went out, the little girl wore a red riding cloak, so everyone in the village called her Little Red Riding Hood.
# One morning, Little Red Riding Hood asked her mother if she could go to visit her grandmother as it had been awhile since they'd seen each other.
# "That's a good idea," her mother said.  So they packed a nice basket for Little Red Riding Hood to take to her grandmother.
# When the basket was ready, the little girl put on her red cloak and kissed her mother goodbye.
# "Remember, go straight to Grandma's house," her mother cautioned.  "Don't dawdle along the way and please don't talk to strangers!  The woods are dangerous."
# "Don't worry, mommy," said Little Red Riding Hood, "I'll be careful."
# But when Little Red Riding Hood noticed some lovely flowers in the woods, she forgot her promise to her mother.  She picked a few, watched the butterflies flit about for awhile, listened to the frogs croaking and then picked a few more.
# Little Red Riding Hood was enjoying the warm summer day so much, that she didn't notice a dark shadow approaching out of the forest behind her...
# Suddenly, the wolf appeared beside her.
# "What are you doing out here, little girl?" the wolf asked in a voice as friendly as he could muster.
# "I'm on my way to see my Grandma who lives through the forest, near the brook,"  Little Red Riding Hood replied.
# Then she realized how late she was and quickly excused herself, rushing down the path to her Grandma's house.
# The wolf, in the meantime, took a shortcut...
# The wolf, a little out of breath from running, arrived at Grandma's and knocked lightly at the door.
# "Oh thank goodness dear!  Come in, come in!  I was worried sick that something had happened to you in the forest," said Grandma thinking that the knock was her granddaughter.
# The wolf let himself in.  Poor Granny did not have time to say another word, before the wolf gobbled her up!
# The wolf let out a satisfied burp, and then poked through Granny's wardrobe to find a nightgown that he liked.  He added a frilly sleeping cap, and for good measure, dabbed some of Granny's perfume behind his pointy ears.
# A few minutes later, Red Riding Hood knocked on the door.  The wolf jumped into bed and pulled the covers over his nose.  "Who is it?" he called in a cackly voice.
# "It's me, Little Red Riding Hood."
# "Oh how lovely!  Do come in, my dear," croaked the wolf.
# When Little Red Riding Hood entered the little cottage, she could scarcely recognize her Grandmother.
# "Grandmother!  Your voice sounds so odd.  Is something the matter?" she asked.
# "Oh, I just have touch of a cold," squeaked the wolf adding a cough at the end to prove the point.
# "But Grandmother!  What big ears you have," said Little Red Riding Hood as she edged closer to the bed.
# "The better to hear you with, my dear," replied the wolf.
# "But Grandmother!  What big eyes you have," said Little Red Riding Hood.
# "The better to see you with, my dear," replied the wolf.
# "But Grandmother!  What big teeth you have," said Little Red Riding Hood her voice quivering slightly.
# "The better to eat you with, my dear," roared the wolf and he leapt out of the bed and began to chase the little girl.
# Almost too late, Little Red Riding Hood realized that the person in the bed was not her Grandmother, but a hungry wolf.
# She ran across the room and through the door, shouting, "Help!  Wolf!" as loudly as she could.
# A woodsman who was chopping logs nearby heard her cry and ran towards the cottage as fast as he could.
# He grabbed the wolf and made him spit out the poor Grandmother who was a bit frazzled by the whole experience, but still in one piece."Oh Grandma, I was so scared!"  sobbed Little Red Riding Hood, "I'll never speak to strangers or dawdle in the forest again."
# "There, there, child.  You've learned an important lesson.  Thank goodness you shouted loud enough for this kind woodsman to hear you!"
# The woodsman knocked out the wolf and carried him deep into the forest where he wouldn't bother people any longer.
# Little Red Riding Hood and her Grandmother had a nice lunch and a long chat.
# """
#
#
# def make_character_index(text=text, characters=CHARACTERS):
#     """Return a dict with keys are characters (lowercased) and values
#        the lines they appear in sorted order.
#        Matches should be case insensitive.
#        If a character has multiple synonyms
#        - e.g. ('Grandmother', 'Grandma', 'Granny') -
#        then return the former as key.
#     """
#     index = defaultdict(set)
#
#     for lineno, line in enumerate(text.strip().splitlines(), 1):
#         for character in characters:
#             names = [character] if isinstance(character, str) else character
#             for name in names:
#                 if name.lower() in line.lower():
#                     index[names[0].lower()].add(lineno)
#
#     return {character: sorted(lines)
#             for character, lines in index.items()}
#
# def filter_accents(text):
#     """Return a sequence of accented characters found in
#        the passed in lowercased text string
#     """
#     return sorted(list(set([char.lower() for char in text if ord(char)>128])))
#
# text = ("Denominada en Euskera como Donostia, está "
#      "situada en el Golfo de Vizcaya en la provincia "
#      "de Guipúzcoa. San Sebastián no es solo conocida "
#      "por su afamado festival de cine, sino también "
#      "por la belleza de sus calles, las cuales tienen "
#      "un corte francés y aburguesado que atraen cada "
#      "año a centenares de turistas.")
#
# for char in text:
#     if ord(char) > 128:
#     print(f"{char}: {ord(char)}")
#
# from operator import add, sub, mul, truediv
#
# def simple_calculator(calculation):
#     """Receives 'calculation' and returns the calculated result,
#
#        Examples - input -> output:
#        '2 * 3' -> 6
#        '2 + 6' -> 8
#
#        Support +, -, * and /, use "true" division (so 2/3 is .66
#        rather than 0)
#
#        Make sure you convert both numbers to ints.
#        If bad data is passed in, raise a ValueError.
#     """
#
#     function_table = {
#         '+':add,
#         '-':sub,
#         '*':mul,
#         '/':truediv,
#     }
#
#     try:
#         operand_1 = calculation.split()[0]
#         operand_2 = calculation.split()[2]
#         operation = calculation.split()[1]
#
#         return function_table[operation](int(operand_1),int(operand_2))
#     except:
#         raise ValueError
#
#   (My above code currently buries the actual error!!)
# Solution code is below.

#     # try:
#     #     num1, sign, num2 = calculation.split()
#     #     return CALCULATIONS[sign](int(num1), int(num2))
#     # except (KeyError, ValueError, ZeroDivisionError) as exc:
#     #     print(exc)
#     #     raise ValueError
#
# HTML_SPACE = '&nbsp;'

# def prefill_with_character(value, column_length=4, fill_char=HTML_SPACE):
#     """Prepend value with fill_char for given column_length"""
#     value_length = len(str(value))
#     fill_length = column_length - value_length
#     return f"{fill_char*fill_length}{value}"
#
# def prefill_with_character(value, column_length=4, fill_char=HTML_SPACE):
#     """Prepend value with fill_char for given column_length"""
#     return f"{value:>{column_length}}".replace(" ", fill_char)
#
# from packaging.version import Version
#
# # Parse the requirement into a data structure (dict of Version)
# def mak_requirement_dict(requirements):
#     return { item.split("==")[0]:Version(item.split("==")[1]) for item in requirements.strip().splitlines()}
#
#
#
# def changed_dependencies(old_reqs: str, new_reqs: str) -> list[str]:
#     """Compare old vs new requirement multiline strings
#     and return a list of dependencies that have been upgraded
#     (have a newer version)
#     """
#
# # Plan:
# # Parse the requirement into a data structure (dict of Version)
# # get 2.
# # iterate through the dicts and if they are th
# # list comprehension
#
#     old_requirements_dict = mak_requirement_dict(old_reqs)
#     new_requirements_dict = mak_requirement_dict(new_reqs)
#     return [new[0] for old, new in zip(old_requirements_dict.items(),new_requirements_dict.items()) if new[1] > old[1]]
#

#
# import configparser
# import re
#
#
# class ToxIniParser:
#
#     def __init__(self, ini_file):
#         """Use configparser to load ini_file into self.config"""
#         self.ConfigParser = configparser.ConfigParser()
#         self.ConfigParser.read(ini_file)
#
#
#     @property
#     def number_of_sections(self):
#         """Return the number of sections in the ini file.
#            New to properties? -> https://pybit.es/articles/property-decorator
#         """
#         return len(self.ConfigParser.sections())
#
#     @property
#     def environments(self):
#         delimiters =r"[,|'\n']"
#         """Return a list of environments
#            (= "envlist" attribute of [tox] section)"""
#         return [env.strip() for env in re.split(delimiters, self.ConfigParser['tox']['envlist']) if env.strip()]
#
#
#     @property
#     def base_python_versions(self):
#         """Return a list of all basepython across the ini file"""
#         return list(set([self.ConfigParser.get(section, 'basepython', fallback='') for section in self.ConfigParser.sections()
#                 if self.ConfigParser.get(section, 'basepython', fallback='') ]))
#
# cp2 = configparser.ConfigParser()
# cp2.read_string(oeuvre)
# cp2['tox']['envlist']
#
# [env.strip() for env in cp2['tox']['envlist'].split(',')]
#
#
# list(set([cp2.get(section, 'basepython', fallback='') for section in cp2.sections()
#  if cp2.get(section, 'basepython', fallback='')]))
#
# from datetime import datetime, timedelta
# import re
# from functools import reduce
#
# NOW = datetime(year=2019, month=2, day=6,
#                hour=22, minute=0, second=0)
#
#
# def add_todo(delay_time: str, task: str,
#              start_time: datetime = NOW) -> str:
#     """
#     Add a todo list item in the future with a delay time.
#
#     Parse out the time unit from the passed in delay_time str:
#     - 30d = 30 days
#     - 1h 10m = 1 hour and 10 min
#     - 5m 3s = 5 min and 3 seconds
#     - 45 or 45s = 45 seconds
#
#     Return the task and planned time which is calculated from
#     provided start_time (here default = NOW):
#     >>> add_todo("1h 10m", "Wash my car")
#     >>> "Wash my car @ 2019-02-06 23:10:00"
#     """
#     return f"{task} @ {start_time + convert_timedelta(delay_time)}"
#
#
# time_dict = {'d': lambda x: timedelta(days=x),
#              'h': lambda x: timedelta(hours=x) ,
#              'm': lambda x: timedelta(minutes=x),
#              's': lambda x: timedelta(seconds=x),
#              }
#
#
# def _str_to_timedelta(time_str: str):
#     return time_dict[time_str[-1]](int(time_str[:-1])) if time_str[-1] in time_dict else time_dict['s'](int(time_str))
#
# def convert_timedelta(time_str):
#     time_deltas = [_str_to_timedelta( element) for element in time_str.split()]
#     return reduce(lambda x, y: x + y, time_deltas)
#
# from datetime import timedelta
#
# def get_missing_dates(dates):
#     """Receives a range of dates and returns a sequence
#        of missing datetime.date objects (no worries about order).
#
#        You can assume that the first and last date of the
#        range is always present (assumption made in tests).
#
#        See the Bite description and tests for example outputs.
#     """
#     date_set = set()
#     max_date = max(dates)
#     min_date = min(dates)
#     current_date = min_date + timedelta(days=1)
#     while current_date<max_date:
#         if current_date not in dates:
#             date_set.add(current_date)
#         current_date = current_date + timedelta(days=1)
#
#     return list(date_set)
#
# import datetime
# from dateutil import rrule
#
# def get_missing_dates(dates):
#     """Receives a range of dates and returns a sequence
#        of missing datetime.date objects (no worries about order).
#
#        You can assume that the first and last date of the
#        range is always present (assumption made in tests).
#
#        See the Bite description and tests for example outputs.
#     """
#     min_date = min(dates)
#     count  = (max(dates) - min_date).days
#     return set([day.date() for day in rrule.rrule(freq=rrule.DAILY, dtstart = min_date, count=count )]) - set(dates)

#
# import os
# from urllib.request import urlretrieve
# import re
# from dateutil.parser import parse
# from collections import defaultdict
# from operator import itemgetter
# commits = os.path.join(os.getenv("TMP", "/tmp"), "commits")
# urlretrieve("https://bites-data.s3.us-east-2.amazonaws.com/git_log_stat.out", commits)
#
# # you can use this constant as key to the yyyymm:count dict
# YEAR_MONTH = "{y}-{m:02d}"
#
# def parse_commitdate_changes(line):
#     date_str, change_str = line.split("|")[0], line.split("|")[1]
#
#     # parse out year/month
#     dt = parse(date_str[6:])
#     key = dt.strftime('%Y-%m')
#
#     # parse out total for insertions & deletions
#     pattern = r"\d+ files? changed,( (?P<inserts>\d+) insertions?\(\+\))?,?( (?P<deletes>\d+) deletions?\(\-\))?,?"
#     #change_str ='3 files changed, 5 insertions(+), 1 deletion(-)'
#     match = re.search(pattern, change_str.strip())
#     insert_count = int(match.groupdict().get('inserts')) if match.groupdict().get('inserts') else 0
#     delete_count = int(match.groupdict().get('deletes')) if match.groupdict().get('deletes') else 0
#     count = insert_count + delete_count
#     return key, count
#
# def get_min_max_amount_of_commits(
#     commit_log: str = commits, year: int | None = None
# ) -> tuple[str, str]:
#     """
#     Calculate the amount of inserts / deletes per month from the
#     provided commit log.
#
#     Takes optional year arg, if provided only look at lines for
#     that year, if not, use the entire file.
#
#     Returns a tuple of (least_active_month, most_active_month)
#     """
#
# # Plan
# # Parse each line
#     commit_dict = defaultdict(int)
#     with open(commits,'r+') as file:
#         for line in file:
#             #print(line)
#             commit_date, change_count = parse_commitdate_changes(line)
#             commit_dict[commit_date]+=change_count
#     if year:
#         filter_dict ={key:val for key, val in commit_dict.items() if int(key.split('-')[0])==year}
#         commit_dict = filter_dict
#
#     max_key = max(commit_dict.items(), key=itemgetter(1))
#     min_key = min(commit_dict.items(), key=itemgetter(1))
#     return min_key[0], max_key[0]
#
# # Add to a dictionary # defaultdict with int
#
# # Loop through the dictionary, to find the max and the min for the month or the year.
#
#
#
# if __name__ == "__main__":
#     get_min_max_amount_of_commits()
#
# from bs4 import BeautifulSoup
# import re
#
# # source: https://www.virgin.com/richard-branson/my-top-10-quotes-living-life-better
# HTML = """<!DOCTYPE html>
# <head>
#   <meta charset="utf-8" />
#   <title>My top 10 quotes on living life better | Virgin</title>
# </head>
# <body>
#   <div class="content">
#     <p>I’m striving this year to maintain my fitness and to always be learning new things. The new theme on Virgin.com is Live Life Better – a series shining a spotlight on how we can all lead happier, healthier and more fulfilled lives. Virgin has always wanted to make things better for our team and customers and to improve their experiences.</p>
#     <p>Here are my top 10 quotes on living life better for some New Year inspiration:</p>
#     <p>10. "The beautiful thing about learning is nobody can take it away from you." - B.B King</p>
#     <p>9. "Inexperience is an asset. Embrace it." - Wendy Kopp</p>
#     <p>8. "Change will not come if we wait for some other person, or if we wait for some other time. We are the ones we’ve been waiting for. We are the change that we seek." - Barack Obama</p>
#     <p>7. "The sky is not my limit… I am." - T.F. Hodge</p>
#     <p>6. "Life is either a daring adventure or nothing at all." - Helen Keller</p>
#     <p>5. "It does not matter how slowly you go as long as you do not stop." - Confucius</p>
#     <p>4. "Too many of us are not living our dreams because we are living our fears." - Les Brown</p>
#     <p>3. "Continuous efforts – not strength or intelligence – is the key to unlocking our potential." - Winston Churchill</p>
#     <p>2. "Believe you can and you’re halfway there." - Theodore Roosevelt</p>
#     <p>1. "Success means doing the best we can with what we have. Success is the doing, not the getting; in the trying, not the triumph. Success is a personal standard, reaching for the highest that is in us, becoming all that we can be." - Zig Ziglar</p>
#     <p>How do you try and live a healthier, happier life?</p>
#   </div>
# </body>
# </html>"""
#
#
# def extract_quotes(html: str = HTML) -> dict:
#     """See instructions in the Bite description"""
#     soup = BeautifulSoup(html)
#
#     # use find_all method with regular expression to find substrings.
#     quotes=soup.find_all('p', string=re.compile("-"))
#     quote_dict = {}
#     for quote in quotes:
#         [_quote, author]=quote.string.split("-")
#         quote_dict[author.strip()] = _quote.split('"')[1].strip()
#     return quote_dict

# source: https://www.virgin.com/richard-branson/my-top-10-quotes-living-life-better
# HTML = """<!DOCTYPE html>
# <head>
#   <meta charset="utf-8" />
#   <title>My top 10 quotes on living life better | Virgin</title>
# </head>
# <body>
#   <div class="content">
#     <p>I’m striving this year to maintain my fitness and to always be learning new things. The new theme on Virgin.com is Live Life Better – a series shining a spotlight on how we can all lead happier, healthier and more fulfilled lives. Virgin has always wanted to make things better for our team and customers and to improve their experiences.</p>
#     <p>Here are my top 10 quotes on living life better for some New Year inspiration:</p>
#     <p>10. "The beautiful thing about learning is nobody can take it away from you." - B.B King</p>
#     <p>9. "Inexperience is an asset. Embrace it." - Wendy Kopp</p>
#     <p>8. "Change will not come if we wait for some other person, or if we wait for some other time. We are the ones we’ve been waiting for. We are the change that we seek." - Barack Obama</p>
#     <p>7. "The sky is not my limit… I am." - T.F. Hodge</p>
#     <p>6. "Life is either a daring adventure or nothing at all." - Helen Keller</p>
#     <p>5. "It does not matter how slowly you go as long as you do not stop." - Confucius</p>
#     <p>4. "Too many of us are not living our dreams because we are living our fears." - Les Brown</p>
#     <p>3. "Continuous efforts – not strength or intelligence – is the key to unlocking our potential." - Winston Churchill</p>
#     <p>2. "Believe you can and you’re halfway there." - Theodore Roosevelt</p>
#     <p>1. "Success means doing the best we can with what we have. Success is the doing, not the getting; in the trying, not the triumph. Success is a personal standard, reaching for the highest that is in us, becoming all that we can be." - Zig Ziglar</p>
#     <p>How do you try and live a healthier, happier life?</p>
#   </div>
# </body>
# </html>"""
#
#
# def extract_quotes(html: str = HTML) -> dict:
#     """See instructions in the Bite description"""
#
#     pattern = r'<p>\d+\. "(?P<quote>.+)" - (?P<author>.+)</p>'
#
#     group_dict = {}
#     for line in html.splitlines():
#         match = re.search(pattern, line)
#         if match:
#             group_dict[match.groupdict()['author'].strip()] = match.groupdict()['quote'].strip()
#     return group_dict
#
#
#
# def extract_quotes(html: str = HTML) -> dict:
#     # (.*?)
#     paras = re.findall('<p>\d+\.(.*?)</p>', html)
#     quotes = {}
#     for p in paras:
#         quote, author = p.strip().split('-')
#         quotes[author.strip()] = quote.strip('" ')
#     return quotes
#
# from csv import DictReader
# import os
# from urllib.request import urlretrieve
# from collections import Counter
#
# TMP = os.getenv("TMP", "/tmp")
# LOGS = 'bite_output_log.txt'
# DATA = os.path.join(TMP, LOGS)
# S3 = 'https://bites-data.s3.us-east-2.amazonaws.com'
# if not os.path.isfile(DATA):
#     urlretrieve(f'{S3}/{LOGS}', DATA)
#
# rows = []
# with open(DATA,'r+') as file:
#     reader = DictReader(file)
#     for line in reader:
#         rows.append(line)


# len(set([row['bite'] for row in self.rows]))

#
# class BiteStats:
#
#     def __init__(self, data=DATA):
#         self.rows = []
#         # you code ...
#         with open(DATA, 'r+') as file:
#             reader = DictReader(file)
#             for line in reader:
#                 self.rows.append(line)
#
#     @property
#     def number_bites_accessed(self) -> int:
#         """Get the number of unique Bites accessed"""
#         # alternative syntax : len({row['bite'] for row in self.rows}) # set comprehension
#         return len(set([row['bite'] for row in self.rows]))
#
#     @property
#     def number_bites_resolved(self) -> int:
#         """Get the number of unique Bites resolved (completed=True)"""
#         return len(set([row['bite'] for row in self.rows if row['completed'] == 'True']))
#
#     @property
#     def number_users_active(self) -> int:
#         """Get the number of unique users in the data set"""
#         return len(set([row['user'] for row in self.rows]))
#
#     @property
#     def number_users_solving_bites(self) -> int:
#         """Get the number of unique users that resolved
#            one or more Bites"""
#         return len(set([row['user'] for row in self.rows if row['completed'] == 'True']))
#
#     @property
#     def top_bite_by_number_of_clicks(self) -> str:
#         """Get the Bite that got accessed the most
#            (= in most rows)"""
#         return Counter([row['bite'] for row in self.rows]).most_common()[0][0]
#
#     @property
#     def top_user_by_bites_completed(self) -> str:
#         """Get the user that completed the most Bites"""
#
#         return Counter([row['user'] for row in self.rows if row['completed'] == 'True']).most_common()[0][0]
#
# from difflib import SequenceMatcher, get_close_matches
# import os
# from typing import Union
# from urllib.request import urlretrieve
#
# TMP = os.getenv("TMP", "/tmp")
# DICTIONARY = os.path.join(TMP, 'dictionary.txt')
# if not os.path.isfile(DICTIONARY):
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/dictionary.txt',
#         DICTIONARY
#     )
#
#
# def load_words():
#     'return dict of words in DICTIONARY'
#     with open(DICTIONARY) as f:
#         return {word.strip().lower() for word in f.readlines()}
#
#
# def suggest_word(misspelled_word: str, words: Union[set, None]) -> str:
#     """Return a valid alternative word that best matches
#        the entered misspelled word"""
#     if words is None:
#         words = load_words()
#
#     return get_close_matches(misspelled_word, words, n=1)[0]
#
# from datetime import datetime
# from dateutil.parser import parse
# import math
#
# # work with a static date for tests, real use = datetime.now()
# NOW = datetime(2019, 3, 17, 16, 28, 42, 966663)
# WEEKS_PER_YEAR = 52
#
#
# def get_number_books_read(books_per_year_goal: int,
#                           at_date: str = None) -> int:
#     """Based on books_per_year_goal and at_date, return the
#        number of books that should have been read.
#        If books_per_year_goal negative or 0, or at_date is in the
#        past, raise a ValueError."""
#     at_date = at_date or str(NOW)
#     # TODOs
#
#     # 1. use dateutil's parse to convert at_date into a
#     # datetime object
#
#     at_dt :datetime = parse(at_date)
#
#     # 2. check books_per_year_goal and at_date and raise
#     # a ValueError if goal <= 0 or at_date in the past (< NOW)
#     if books_per_year_goal <= 0 or at_dt < NOW:
#         raise ValueError("Invalid value!")
#
#     # 3. check the offset of at_date in the year ("week of the
#     # year" - e.g. whatweekisit.com) and based on the books_per_year_goal,
#     # calculate the number of books that should have been read / completed
#
#     at_week = at_dt.isocalendar()[1]
#     return math.floor(at_week / WEEKS_PER_YEAR * books_per_year_goal)
#
# from dataclasses import dataclass
# import dateutil
#
#
# @dataclass
# class Actor:
#     name: str
#     born: str
#
#
# @dataclass
# class Movie:
#     title: str
#     release_date: str
#
#
# def get_age(actor: Actor, movie: Movie) -> str:
#     """Calculates age of actor / actress when movie was released,
#        return a string like this:
#
#        {name} was {age} years old when {movie} came out.
#        e.g.
#        Wesley Snipes was 28 years old when New Jack City came out.
#     """
#     # use relativedelta would have been a better choice here.
#     # age = relativedelta(parse(movie.release_date), parse(actor.born))
#     # return f'{actor.name} was {age.years} years old when {movie.title} came out.'
#
#
#     movie_date = dateutil.parser.parse(movie.release_date)
#     actor_bd_date = dateutil.parser.parse(actor.born)
#     age = int((movie_date - actor_bd_date).days / 365)
#     return f"{actor.name} was {age} years old when {movie.title} came out."
#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# import xml.etree.ElementTree as ET
# from collections import defaultdict
#
# # import the countries xml file
# tmp = Path(os.getenv("TMP", "/tmp"))
# countries = tmp / 'countries.xml'
#
# if not countries.exists():
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/countries.xml',
#         countries
#     )
#
# def get_income_distribution(xml=countries):
#     """
#     - Read in the countries xml as stored in countries variable.
#     - Parse the XML
#     - Return a dict of:
#       - keys = incomes (wb:incomeLevel)
#       - values = list of country names (wb:name)
#     """
#     income_dict = defaultdict(list)
#     xml = countries
#     tree = ET.parse(xml)
#     countries_node = tree.getroot()
#
#     namespace ={ 'wb':'http://www.worldbank.org' }
#     all_countries = countries_node.findall('wb:country', namespace)
#
#     for country in all_countries:
#         country_name = country.find('wb:name',namespace).text
#         country_income = country.find('wb:incomeLevel', namespace).text
#         income_dict[country_income].append(country_name)
#
#     return income_dict
#
#
# data = """Luke Skywalker,172,77
#           C-3PO,167,75
#           R2-D2,96,32
#           Darth Vader,202,136
#           Leia Organa,150,49
#           Owen Lars,178,120
#           Beru Whitesun lars,165,75
#           R5-D4,97,32
#           Biggs Darklighter,183,84
#           Obi-Wan Kenobi,182,77
#           Anakin Skywalker,188,84
#           Chewbacca,228,112
#           Han Solo,180,80
#           Greedo,173,74
#           Jek Tono Porkins,180,110
#           Yoda,66,17
#           Palpatine,170,75
#           Boba Fett,183,78.2
#           IG-88,200,140
#           Bossk,190,113
# """

#
# def person_max_bmi(data=data):
#     """Return (name, BMI float) of the character in data that
#        has the highest BMI (rounded on 2 decimals)"""
#     pass
#
#     bmi_dict = {}
#     for person_data in data.splitlines():
#         person, height, mass = person_data.split(',')
#         bmi_dict[person.strip()] = round(float(mass) / ((int(height) / 100) ** 2 ),2)
#
#     return max(bmi_dict.items(), key=lambda x : x[1])
#
# import requests
# from bs4 import BeautifulSoup
#
# cached_so_url = 'https://bites-data.s3.us-east-2.amazonaws.com/so_python.html'
#
#
# def top_python_questions(url=cached_so_url):
#     """Use requests to retrieve the url / html,
#        parse the questions out of the html with BeautifulSoup,
#        filter them by >= 1m views ("..m views").
#        Return a list of (question, num_votes) tuples ordered
#        by num_votes descending (see tests for expected output).
#     """
#
#     response = requests.get(cached_so_url)
#     soup = BeautifulSoup(response.content, 'html.parser')
#
#     question_summary_list =soup.find_all('div', attrs={'class':'question-summary'})
#
#     # Parse out the question, vote count, and
#     candidate_list = [(entry.find('a', recursive=True).text,
#                        int(entry.find('span', class_='vote-count-post').text),
#                        entry.find('div', class_='views').text.strip().split()[0])
#                       for entry in question_summary_list]
#
#     return sorted([(candidate[0], candidate[1]) for candidate in candidate_list if candidate[2][-1] == 'm'],
#            key=lambda x: x[1], reverse=True)
#
# from functools import cache
#
# @cache
# def cached_fib(n):
#     if n in (0, 1):
#         return n
#     return cached_fib(n - 1) + cached_fib (n - 2)

#
# from collections import namedtuple
# import csv
# import os
# from pathlib import Path
# import sqlite3
# import random
# import string
#
# import requests
#
# DATA_URL = 'https://query.data.world/s/ezwk64ej624qyverrw6x7od7co7ftm'
# TMP = Path(os.getenv("TMP", "/tmp"))
#
# salt = ''.join(
#     random.choice(string.ascii_lowercase) for i in range(20)
# )
# DB = TMP / f'nba_{salt}.db'
#
# Player = namedtuple('Player', ('name year first_year team college active '
#                                'games avg_min avg_points'))
#
# conn = sqlite3.connect(DB)
# cur = conn.cursor()
#
#
# def import_data():
#     with requests.Session() as session:
#         content = session.get(DATA_URL).content.decode('utf-8')
#
#     reader = csv.DictReader(content.splitlines(), delimiter=',')
#
#     players = []
#     for row in reader:
#         players.append(Player(name=row['Player'],
#                               year=row['Draft_Yr'],
#                               first_year=row['first_year'],
#                               team=row['Team'],
#                               college=row['College'],
#                               active=row['Yrs'],
#                               games=row['Games'],
#                               avg_min=row['Minutes.per.Game'],
#                               avg_points=row['Points.per.Game']))
#
#     cur.execute('''CREATE TABLE IF NOT EXISTS players
#                   (name, year, first_year, team, college, active,
#                   games, avg_min, avg_points)''')
#     cur.executemany('INSERT INTO players VALUES (?,?,?,?,?,?,?,?,?)', players)
#     conn.commit()
#
#
# import_data()
#
#
# # you code:
#
# def player_with_max_points_per_game():
#     """The player with highest average points per game (don't forget to CAST to
#        numeric in your SQL query)"""
#
#
#     result = cur.execute('''
#     Select name
#     from players
#     where cast(avg_points as REAL) = (select max(CAST(players.avg_points AS REAL))
#     from players);
#                          ''').fetchall()
#     return result[0][0]
#
#
# def number_of_players_from_duke():
#     """Return the number of players with college == Duke University"""
#
#     result = cur.execute("""
#     Select count(name)
#     from players
#     where college = 'Duke University'
#     """).fetchall()
#     return result[0][0]
#
#
# def avg_years_active_players_stanford():
#     """Return the average years that players from "Stanford University
#        are active ("active" column)"""
#     result = cur.execute("""
#                          Select round(avg(active),2)
#                          from players
#                         where college = 'Stanford University'
#                          """).fetchall()
#     return result[0][0]
#
#
# def year_with_most_new_players():
#     """Return the year with the most new players.
#        Hint: you can use GROUP BY on the year column.
#     """
#     result = cur.execute("""
#                         select year
#                         from players
#                         group by year
#                         order by count(name) desc
#                         limit 1
#                          """).fetchall()
#     return result[0][0]
#
# from datetime import date
# from dateutil.relativedelta import relativedelta
#
# def get_mothers_day_date(year):
#     """Given the passed in year int, return the date Mother's Day
#        is celebrated assuming it's the 2nd Sunday of May."""
#
#     # find what day of the week the first day of the month is
#     may_1 = date(year, 5, 1)
#     days_away = 6 - may_1.weekday()
#     # find the first Sunday
#     return  may_1 + relativedelta(days=(7+days_away))
# from datetime import date
#
# from dateutil.relativedelta import relativedelta, SU
#
# MAY = 5
#
#
# def get_mothers_day_date(year):
#     """Given the passed in year int, return the date Mother's Day
#        is celebrated assuming it's the 2nd Sunday of May."""
#     first_of_may = date(year=year, month=MAY, day=1)
#     return first_of_may + relativedelta(weeks=1, weekday=SU)

#
# class Person:
#     def __str__(self):
#         return "I am a person"
#
# class Father(Person):
#     def __str__(self):
#         return f"{super().__str__()} and cool daddy"
#
# class Mother(Person):
#     def __str__(self):
#         return f"{super().__str__()} and awesome mom"
#
# class Child(Father, Mother):
#     def __str__(self):
#         return f"I am the coolest kid"
#
# person = Person()
# dad = Father()
# mom = Mother()
# child = Child()
#
# print(person)
# print(dad)
# print(mom)
# print(child)
#
# import requests
#
#
# def nxapi_show_version():
#     url =  """https://sbx-nxos-mgmt.cisco.com:443/ins"""
#     switchuser = """admin"""
#     switchpassword = """Admin_1234!"""
#
#     http_headers = {
#     "Content-Type": "application/json-rpc",
# }
#     payload = {"jsonrpc": "2.0",
#                 "method": """cli_ascii""",
#                 "params": {"cmd": """show version""",
#                            "version": 1}, "id": 1}
#     # 1. use requests to post to the switch
#     response = requests.post(url=url, data=payload, auth=(switchuser, switchpassword) , headers=http_headers, verify=False)

# 2. retrieve and return the kickstart_ver_str from the response
# example response json:
# {'result': {'body': {'bios_cmpl_time': '05/17/2018',
#                      'kick_tmstmp': '07/11/2018 00:01:44',
#                      'kickstart_ver_str': '9.2(1)',
#                      ...
#                      }
#             }
# }
#    version = response.json()['result']['body']['kickstart_ver_str']
#     return version
#
#
# #  Solution version
# # def nxapi_show_version():
# #     url = 'https://sbx-nxos-mgmt.cisco.com/ins'
# #     switchuser = 'admin'
# #     switchpassword = 'Admin_1234!'
# #
# #     http_headers = {'content-type': 'application/json-rpc'}
# #     payload = [{"jsonrpc": "2.0",
# #                 "method": "cli",
# #                 "params": {
# #                     "cmd": "show version",
# #                     "version": 1
# #                 }, "id": 1}]
# #     response = requests.post(url,
# #                              json=payload,
# #                              headers=http_headers,
# #                              auth=(switchuser, switchpassword),
# #                              verify=False)
# #
# #     version = response.json()['result']['body']['kickstart_ver_str']
# #     return version
#
#
#
#
#
# if __name__ == '__main__':
#     result = nxapi_show_version()
#     print(result)
#
# import csv
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# import re
#
# data = 'https://bites-data.s3.us-east-2.amazonaws.com/bite_levels.csv'
# TMP = Path(os.getenv("TMP", "/tmp"))
# stats = TMP / 'bites.csv'
#
# if not stats.exists():
#     urlretrieve(data, stats)
#
#
# def get_most_complex_bites(N=10, stats=stats):
#     """Parse the bites.csv file (= stats variable passed in), see example
#        output in the Bite description.
#        Return a list of Bite IDs (int or str values are fine) of the N
#        most complex Bites.
#     """
#     # parse the bite.csv file
#     pattern=r'Bite (?P<BiteNum>\d+)\..+;(?P<difficulty>.+)'#a
#
#     with open(stats, 'r') as f_read:
#         bite_difficulty={}
#         next(f_read)
#         for line in f_read:
#
#             match = re.search(pattern, line)
#             if match:
#                 bite_num = match.groupdict()['BiteNum'].strip()
#                 diff_score = match.groupdict()['difficulty'].strip()
#                 d_score    = 0 if diff_score == 'None' else float(diff_score)
#                 bite_difficulty[bite_num] = d_score
#
#     # sort the bite
#     sorted_scores=sorted(bite_difficulty.items(), key=lambda x:x[1], reverse=True)
#     return [item[0] for i, item in enumerate(sorted_scores) if i< N]
#
# if __name__ == '__main__':
#     res = get_most_complex_bites()
#     print(res)
#
# from dataclasses import dataclass
#
# @dataclass
# class Employee:
#     """Simple Employee class
#
#     :param first_name: String of first name
#     :param last_name: String of last name
#     :param days_per_week: Integer of how many days per week worked
#     :param hours_per_day: Float of hours worked per day
#     :param wage: Float of hourly pay
#     :param weekly_pay: Property which returns a string for weekly pay
#     """
#
#     first_name: str
#     last_name: str
#     days_per_week: int
#     hours_per_day: float
#     wage: float
#
#     def _rounder(self, number:float, places:int)->str:
#         """Rounds a number the specified number of places
#
#         :param number: Float of number of round
#         :param places: Integer of places to round to
#         :return: String representation of the rounded number in US $
#         """
#         amount = round(number, places)
#         return f"${amount:0.2f}"
#
#     @property
#     def weekly_pay(self)->str:
#         """Returns amount of weekly pay in US currency
#
#         For instance: $250.75
#         """
#         total_hours = self.hours_per_day * self.days_per_week
#         total_wage = total_hours * self.wage
#         return self._rounder(total_wage, 2)
#
#
#
# if __name__ == "__main__":
#     coder = Employee("Joe", "Blow", 5, 8, 18.0)
#     print(coder.weekly_pay)
#
# from urllib.request import urlretrieve
# import os
# from pathlib import Path
# import gender_guesser.detector as gender
# from bs4 import BeautifulSoup as Soup
# import re
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# PYCON_HTML = TMP / "pycon2019.html"
# PYCON_PAGE = ('https://bites-data.s3.us-east-2.amazonaws.com/'
#               'pycon2019.html')
#
# if not PYCON_HTML.exists():
#     urlretrieve(PYCON_PAGE, PYCON_HTML)
#
#
# def _get_soup(html=PYCON_HTML):
#     return Soup(html.read_text(encoding="utf-8"), "html.parser")

# # Refactor
# def _get_first_name(name):
#     return name.strip().split()[0]
#
# def split_and_get_first_name(name_str, sep):
#     return [ _get_first_name(name) for name in name_str.strip().split(sep)]
#
# def get_pycon_speaker_first_names(soup=None):
#     """Parse the PYCON_HTML using BeautifulSoup, extracting all
#        speakers (class "speaker"). Note that some items contain
#        multiple speakers so you need to extract them.
#        Return a list of first names
#     """
#     soup = _get_soup()
#     speaker_list = soup.find_all('span',class_='speaker')
#     result_list = []
#     for speaker in speaker_list:
#         if ',' in speaker.text.strip():
#             names = split_and_get_first_name(speaker.text,',')
#             result_list.extend(names)
#         elif '/' in speaker.text.strip():
#             names = split_and_get_first_name(speaker.text, '/')
#             result_list.extend(names)
#         else:
#             result_list.append(_get_first_name(speaker.text))
#
#     return result_list

#
# def _extract_names(names):
#     for name in names:
#         extracted_names = re.split(r'[,/]', name)
#         for en in extracted_names:
#             yield en.strip()
#
#
# def _get_first_names(names):
#     return [n.split()[0] for n in names]
#
#
# def get_pycon_speaker_first_names(soup=None):
#     """Parse the PYCON_HTML using BeautifulSoup, extracting all
#        speakers (class "speaker"). Note that some items contain
#        multiple speakers so you need to extract them.
#        Return a list of first names
#     """
#     if soup is None:
#         soup = _get_soup()
#
#     speakers = soup.find_all("span", {"class": "speaker"})
#     names = [speaker.text.strip() for speaker in speakers]
#
#     names = list(_extract_names(names))
#     return _get_first_names(names)

#
# def extract_names(speaker_list):
#     for speaker in speaker_list:
#         print(speaker.text.strip())
#         names = re.split(r'[,/]', speaker.text.strip())
#         for name in names:
#             yield name
#
#
# def get_pycon_speaker_first_names(soup=None):
#     """Parse the PYCON_HTML using BeautifulSoup, extracting all
#        speakers (class "speaker"). Note that some items contain
#        multiple speakers so you need to extract them.
#        Return a list of first names
#     """
#     soup = _get_soup()
#     speaker_list = soup.find_all('span',class_='speaker')
#
#         # Extract out all the names
#     names = list(extract_names(speaker_list))
#
#         # Extract out the first names
#     return [name.split()[0] for name in names]
#
# def get_percentage_of_female_speakers(first_names):
#     """Run gender_guesser on the names returning a percentage
#        of female speakers (female and mostly_female),
#        rounded to 2 decimal places."""
#     d = gender.Detector()
#     return round(100 * (sum([1 for name in first_names if 'female' in d.get_gender(name)]) /
#         len(first_names)), 2)
#
#
#
#
# if __name__ == '__main__':
#     names = get_pycon_speaker_first_names()
#     perc = get_percentage_of_female_speakers(names)
#     print(perc)
#
# from decimal import Decimal
#
# def check_split(item_total, tax_rate, tip, people):
#     """Calculate check value and evenly split.
#
#        :param item_total: str (e.g. '$8.68')
#        :param tax_rate: str (e.g. '4.75%)
#        :param tip: str (e.g. '10%')
#        :param people: int (e.g. 3)
#
#        :return: tuple of (grand_total: str, splits: list)
#                 e.g. ('$10.00', [3.34, 3.33, 3.33])
#     """
#     total_d = Decimal(item_total[1:])
#     rate_d = Decimal(tax_rate[:-1])/100
#     tip_d = Decimal(tip[:-1])/100
#     with_tip = (total_d * (1 + rate_d)).quantize(Decimal('.01'), rounding='ROUND_HALF_UP')
#     grand_total = (with_tip * (1 + tip_d)).quantize(Decimal('.01'), rounding='ROUND_HALF_UP')
#     grand_str = f"${grand_total}"
#
#     # Divide by the number of people
#     individual = (grand_total/people).quantize(Decimal('.01'))
#
#     # sum to n-1
#     splits = [individual for i in range(people - 1 )]
#
#     # total - subtotal
#     splits.append(grand_total - sum(splits))
#     return (grand_str, splits)
#
# from contextlib import suppress
#
#
# def sum_numbers(numbers):
#     """This generator divides each nummber by its consecutive number.
#        So if it gets passed in [4, 2, 1] it yields 4/2 and 2/1.
#        It ignores ZeroDivisionError and TypeError exceptions (latter happens
#        when a string or other non-numeric data type is in numbers)
#
#        Task: use contextlib's suppress twice to make the code below more concise.
#     """
#     for i, j in zip(numbers, numbers[1:]):
#         # replace the block below
#         with suppress(TypeError, ZeroDivisionError):
#             yield i/j

#
# from contextlib import redirect_stdout
# from io import StringIO
# from types import BuiltinFunctionType
#
#
# def get_len_help_text(builtin: BuiltinFunctionType) -> int:
#     """Receives a builtin, and returns the length of its help text.
#        You need to redirect stdout from the help builtin.
#        If the the object passed in is not a builtin, raise a ValueError.
#     """
#
#     if not isinstance(builtin, BuiltinFunctionType):
#        raise ValueError("Not a Build-in Type")
#
#     output = StringIO()
#     with redirect_stdout(output):
#         help(builtin)
#
#     return len(output.getvalue())

#
# from datetime import date, timedelta
#
# TODAY = date.today()
#
#
# def gen_bite_planning(num_bites=1, num_days=1, start_date=TODAY):
#     day = 0
#     while True:
#         day += num_days
#         for i in range(num_bites):
#             yield start_date + timedelta(days=day)

#
# def gen_bite_planning(num_bites=1, num_days=1, start_date=TODAY):
#     for j in itertools.count(num_days, num_days):
#         for i in range(num_bites):
#             yield start_date + timedelta(days=j)

#
# num_bites=3
# num_days=2
# start_date=TODAY
# gen = gen_bite_planning(num_bites, num_days, start_date)
# list(islice(gen, 10))
#
# start_date + timedelta(days=num_days)
# [start_date + timedelta(days=num_days) for i in range(num_days) for j in range(num_bites)]

#
# (for j in range(num_bites))
#         print(TODAY + timedelta(days=i))

# Learned about patching for this bite
#
# import requests
#
# YOUR_KEY = '123abc'
# DEFAULT_LIST = 'hardcover-nonfiction'
#
# URL_NON_FICTION = (f'https://api.nytimes.com/svc/books/v3/lists/current/'
#                    f'{DEFAULT_LIST}.json?api-key={YOUR_KEY}')
# URL_FICTION = URL_NON_FICTION.replace('nonfiction', 'fiction')
#
#
# def get_best_seller_titles(url=URL_NON_FICTION):
#     """Use the NY Times Books API endpoint above to get the titles that are
#        on the best seller list for the longest time.
#
#        Return a list of (title, weeks_on_list) tuples, e.g. for the nonfiction:
#
#        [('BETWEEN THE WORLD AND ME', 86),
#         ('EDUCATED', 79),
#         ('BECOMING', 41),
#         ('THE SECOND MOUNTAIN', 18),
#          ... 11 more ...
#        ]
#
#        Dev docs: https://developer.nytimes.com/docs/books-product/1/overview
#     """
#     response_dict = requests.get(url).json()
#     book_list = response_dict['results']['books']
#     return sorted([(book['title'], book['weeks_on_list']) for book in book_list], key=lambda x: x[1], reverse=True)
#
#
#
#
# if __name__ == '__main__':
#     ret = get_best_seller_titles()
#     print(ret)
#
# import types
# from itertools import islice
#
# def group(iterable, n):
#     """Splits an iterable set into groups of size n and a group
#        of the remaining elements if needed.
#
#        Args:
#          iterable (list): The list whose elements are to be split into
#                           groups of size n.
#          n (int): The number of elements per group.
#
#        Returns:
#          list: The list of groups of size n,
#                where each group is a list of n elements.
#     """
#    # This needs to be a generator.
#     if not isinstance(iterable, typing.Generator):
#         iterable = (i for i in iterable)
#
#     output=[]
#     while True:
#         row = list(islice(iterable, n))
#         if not row:
#             break
#         output.append(row)
#
#     return output

#
# def group(iterable, n):
#     """Splits an iterable set into groups of size n and a group
#        of the remaining elements if needed.
#
#        Args:
#          iterable (list): The list whose elements are to be split into
#                           groups of size n.
#          n (int): The number of elements per group.
#
#        Returns:
#          list: The list of groups of size n,
#                where each group is a list of n elements.
#     """
#     # To split an iterable into groups of n
#     # overall algorith:
#     # Find the index
#
#     iterable = list(iterable)
#     i=0
#     output=[]
#     while i < len(iterable):
#         output.append(list(islice(iterable, i, i+n)))
#         i+=n
#     return output
#


#
#
# import types
# from itertools import islice
# def group(iterable, n):
#     """Splits an iterable set into groups of size n and a group
#        of the remaining elements if needed.
#
#        Args:
#          iterable (list): The list whose elements are to be split into
#                           groups of size n.
#          n (int): The number of elements per group.
#
#        Returns:
#          list: The list of groups of size n,
#                where each group is a list of n elements.
#     """
#     pass
#


#
#
# if __name__ == '__main__':
#     iterable = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#     n = 3
#     ret = group(iterable, n)
#     print(ret)
#
# score_dict={
#     'r':4,
#     'w':2,
#     'x':1,
#     '-':0
# }
#
# def _triplet_score(triplet):
#     return str(sum([score_dict[letter] for letter in triplet]))
#
# def get_octal_from_file_permission(rwx: str) -> str:
#     """Receive a Unix file permission and convert it to
#        its octal representation.
#
#        In Unix you have user, group and other permissions,
#        each can have read (r), write (w), and execute (x)
#        permissions expressed by r, w and x.
#
#        Each has a number:
#        r = 4
#        w = 2
#        x = 1
#
#        So this leads to the following input/ outputs examples:
#        rw-r--r-- => 644 (user = 4 + 2, group = 4, other = 4)
#        rwxrwxrwx => 777 (user/group/other all have 4 + 2 + 1)
#        r-xr-xr-- => 554 (user/group = 4 + 1, other = 4)
#     """
#     triplets = [rwx[_istep3:_istep3 + 3] for _istep3 in range(0, len(rwx), 3)]
#     return ''.join([_triplet_score(triplet) for triplet in triplets])
#
# from collections import namedtuple
# import re
# from bs4 import BeautifulSoup
# import requests
#
# # feed = https://news.python.sc/, to get predictable results we cached
# # first two pages - use these:
# # https://bites-data.s3.us-east-2.amazonaws.com/news.python.sc/index.html
# # https://bites-data.s3.us-east-2.amazonaws.com/news.python.sc/index2.html
#
# Entry = namedtuple('Entry', 'title points comments')
#
#
# def _create_soup_obj(url):
#     """Need utf-8 to properly parse emojis"""
#     resp = requests.get(url)
#     resp.encoding = "utf-8"
#     return BeautifulSoup(resp.text, "html.parser")
#
#
# def get_top_titles(url, top=5):
#     """Parse the titles (class 'title') using the soup object.
#        Return a list of top (default = 5) titles ordered descending
#        by number of points and comments.
#     """
#     soup = _create_soup_obj(url)
#     # your code ...
#
#     # strategy:
#     # parse out each part of the namedtuple
#     # create a list
#     # sort and return
#
#     titles = soup.find_all('span',class_='title')
#     points = soup.find_all(string=re.compile(r'points'))
#     comments = soup.find_all(string=re.compile(r'\d+ comments'))
#     sorted_entries = sorted([Entry(t.text.strip(), int(p.strip().split()[0]), int(c.split()[0])) for t,p,c in zip(titles, points, comments)],
#            key=lambda x: x[1]+x[2],reverse=True)
#     return [e for i, e in enumerate(sorted_entries) if i < top]
#
# import os
# from pathlib import Path
# import csv
# import json
# from json.decoder import JSONDecodeError
#
#
# EXCEPTION = 'exception caught'
# TMP = Path(os.getenv("TMP", "/tmp"))
#
#
# def convert_to_csv(json_file):
#     """Read/load the json_file (local file downloaded to /tmp) and
#        convert/write it to defined csv_file.
#         The data is in mounts > collected
#
#        Catch bad JSON (JSONDecodeError) file content, in that case print the defined
#        EXCEPTION string ('exception caught') to stdout reraising the exception.
#        This is to make sure you actually caught this exception.
#
#        Example csv output:
#        creatureId,icon,isAquatic,isFlying,isGround,isJumping,itemId,name,qualityId,spellId
#        32158,ability_mount_drake_blue,False,True,True,False,44178,Albino Drake,4,60025
#        63502,ability_mount_hordescorpionamber,True,...
#        ...
#     """  # noqa E501
#     csv_file = TMP / json_file.name.replace('.json', '.csv')
#
#     # you code
#     # load the json file to memory.
#     with open(json_file,'r+') as fr, open(csv_file, 'w+', newline='') as fw:
#         try:
#             dict1=json.load(fr)
#         except JSONDecodeError:
#             print(EXCEPTION)
#             raise
#
#         dict_list = dict1['mounts']['collected']
#         fields = 'creatureId,icon,isAquatic,isFlying,isGround,isJumping,itemId,name,qualityId,spellId'.split(',')
#
#         writer = csv.DictWriter(fw, fieldnames=fields)
#         writer.writeheader()
#         writer.writerows(dict_list)
#
# import hashlib
#
# GRAVATAR_URL = ("https://www.gravatar.com/avatar/"
#                 "{hashed_email}?s={size}&r=g&d=robohash")
#
#
# def create_gravatar_url(email, size=200):
#     """Use GRAVATAR_URL above to create a gravatar URL.
#
#        You need to create a hash of the email passed in.
#
#        PHP example: https://en.gravatar.com/site/implement/hash/
#
#        For Python check hashlib check out (md5 / hexdigest):
#        https://docs.python.org/3/library/hashlib.html#hashlib.hash.hexdigest
#     """
#
#     hash_object = hashlib.md5()
#     hash_object.update(email.strip().lower().encode("utf-8"))
#     hashed_email = hash_object.hexdigest()
#     return f"https://www.gravatar.com/avatar/{hashed_email}?s={size}&r=g&d=robohash"
#
# import bisect
# THUMBS_UP, THUMBS_DOWN = '👍', '👎'
#
# class Thumbs:
#     def __mul__(self, other):
#         if int(other) == 0:
#             raise ValueError
#
#         sorted_list =[-3, 0, 4]
#         position=bisect.bisect_right(sorted_list,other)
#         match position:
#             case 0:
#                 return f"{THUMBS_DOWN} ({abs(other)}x)"
#             case 1:
#                 return "".join([THUMBS_DOWN for i in range(abs(other))])
#             case 2:
#                 return "".join([THUMBS_UP for i in range(other)])
#             case 3:
#                 return f"{THUMBS_UP} ({other}x)"
#     def __rmul__(self, other):
#         return self.__mul__(other)

#
# THUMBS_UP, THUMBS_DOWN = '👍', '👎'
#
# class Thumbs:
#     def __mul__(self, other):
#         if int(other) == 0:
#             raise ValueError
#
#         emoji = THUMBS_UP if other> 0 else THUMBS_DOWN
#         count = abs(other)
#         return f"{emoji} ({count}x)" if count>3 else f"{emoji * count}"
#
#
#
#     def __rmul__(self, other):
#         return self.__mul__(other)
#
# from typing import Tuple
# from operator import itemgetter
#
# # https://pkgstore.datahub.io/core/gold-prices/annual_csv/data/343f626dd4f7bae813cfaac23fccd1bc/annual_csv.csv
# gold_prices = """
# 1950-12,34.720 1951-12,34.660 1952-12,34.790 1953-12,34.850 1954-12,35.040
# 1955-12,34.970 1956-12,34.900 1957-12,34.990 1958-12,35.090 1959-12,35.050
# 1960-12,35.540 1961-12,35.150 1962-12,35.080 1963-12,35.080 1964-12,35.120
# 1965-12,35.130 1966-12,35.180 1967-12,35.190 1968-12,41.113 1969-12,35.189
# 1970-12,37.434 1971-12,43.455 1972-12,63.779 1973-12,106.236 1974-12,183.683
# 1975-12,139.279 1976-12,133.674 1977-12,160.480 1978-12,207.895 1979-12,463.666
# 1980-12,596.712 1981-12,410.119 1982-12,444.776 1983-12,388.060 1984-12,319.622
# 1985-12,321.985 1986-12,391.595 1987-12,487.079 1988-12,419.248 1989-12,409.655
# 1990-12,378.161 1991-12,361.875 1992-12,334.657 1993-12,383.243 1994-12,379.480
# 1995-12,387.445 1996-12,369.338 1997-12,288.776 1998-12,291.357 1999-12,283.743
# 2000-12,271.892 2001-12,275.992 2002-12,333.300 2003-12,407.674 2004-12,442.974
# 2005-12,509.423 2006-12,629.513 2007-12,803.618 2008-12,819.940 2009-12,1135.012
# 2010-12,1393.512 2011-12,1652.725 2012-12,1687.342 2013-12,1221.588 2014-12,1200.440
# 2015-12,1068.317 2016-12,1152.165 2017-12,1265.674 2018-12,1249.887
# """  # noqa E501
#
#
# def years_gold_value_decreased(gold_prices: str = gold_prices) -> Tuple[int, int]:
#     """Analyze gold_prices returning a tuple of the year the gold price
#        decreased the most and the year the gold price increased the most.
#     """
#
#     # split into each year
#
#     price_each_year =[year.split(',') for year in gold_prices.split()]
#     yearly_change = [(price_each_year[i][0].split('-')[0], round(float(price_each_year[i][1]) - float(price_each_year[i - 1][1]), 2))
#     for i in range(1, len(price_each_year))]
#     return int(min(yearly_change, key=itemgetter(1))[0]), int(max(yearly_change, key=itemgetter(1))[0])
#
# from datetime import datetime
# import os
# from pathlib import Path
# from zipfile import ZipFile
# from operator import itemgetter
#
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# LOG_DIR = TMP / 'logs'
# ZIP_FILE = 'logs.zip'

#
# def zip_last_n_files(directory: Path = LOG_DIR,
#                      zip_file: str = ZIP_FILE, n: int = 3):
#
#     file_paths = [(f,f.split('.')[0] + '_' +
#                    datetime.fromtimestamp(os.path.getctime(directory / f)).strftime('%Y-%m-%d') +
#                        '.log',
#                    os.path.getctime(directory / f))
#                   for f in os.listdir(directory)
#                   if os.path.isfile(directory / f )]
#
#     # sort them by creation time stamp
#     sorted_files = sorted(file_paths, key=itemgetter(2), reverse=True)
#
#     # zip the file
#     with ZipFile(directory / zip_file,'w') as zip:
#         for f in sorted_files[:n]:
#             zip.write(directory / f[0], arcname=f[1])

# Pybite solution
# def zip_last_n_files(directory: Path = LOG_DIR,
#                      zip_file: str = ZIP_FILE, n: int = 3):
#     with ZipFile(zip_file, 'w') as z:
#         for fi in sorted(directory.iterdir(),
#                          key=lambda x: x.stat().st_ctime,
#                          reverse=True)[:n]:
#             name, ext = fi.stem, fi.suffix
#             cdate = datetime.fromtimestamp(
#                 fi.stat().st_ctime
#             ).strftime('%Y-%m-%d')
#             out_file = f'{name}_{cdate}{ext}'
#             z.write(fi, arcname=out_file)

#
# def zip_last_n_files(directory: Path = LOG_DIR,
#                      zip_file: str = ZIP_FILE, n: int = 3):
#
# # try using pathlib instead
# # get the last n files based on created time
#
#     with ZipFile(directory / zip_file, 'w') as zip:
#
#         for f in sorted(directory.iterdir(),
#                         key = lambda x: x.stat().st_ctime,
#                         reverse=True
#                         )[:n]:
#             dt_str = datetime.fromtimestamp(f.stat().st_ctime).strftime('%Y-%m-%d')
#             file_name = f.stem + '_' + dt_str + f.suffix
#             zip.write(f, arcname=file_name)


# import re
#
# def capitalize_sentences(text: str) -> str:
#     """Return text capitalizing the sentences. Note that sentences can end
#        in dot (.), question mark (?) and exclamation mark (!)"""
#     sentences = re.split(r'([.?!])',text)
#     return ' '.join([sentence.lstrip().capitalize() for sentence in sentences]).replace(' ?','?').replace(' .','.').replace(' !','!').strip()
#
#

# Beautiful code
# def capitalize_sentences(text: str) -> str:
#     """Return text capitalizing the sentences. Note that sentences can end
#        in dot (.), question mark (?) and exclamation mark (!)"""
#     sentences = re.findall(r'(.*?[.?!])\s?', text)
#     return ' '.join([sentence.capitalize() for sentence in sentences])
#
# import re
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
#
# tmp = Path(os.getenv("TMP", "/tmp"))
# timings_log = tmp / 'pytest_timings.out'
# if not timings_log.exists():
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/pytest_timings.out',
#         timings_log
#     )
#
# pattern = r'(?P<test_num>^\d+) =+ (?P<num_passed>\d+) passed.* in (?P<seconds>[\d.]*) seconds?'
# def _parse_line(line):
#     match = re.search(pattern,line)
#     if match:
#         return match.groupdict()['test_num'], int(match.groupdict()['num_passed']), float(match.groupdict()['seconds'])
#     return ()
#
# def get_bite_with_fastest_avg_test(timings: list) -> str:
#     """Return the bite which has the fastest average time per test"""
#     time_dict = {}
#     for line in timings:
#         try:
#             test_num, num_passed, seconds = _parse_line(line)
#             time_dict[test_num] = seconds / num_passed
#         except:
#            pass
#
#     return min(time_dict.items(), key=lambda x:x[1])[0]

#
# def get_bite_with_fastest_avg_test(timings: list) -> str:
#     """Return the bite which has the fastest average time per test"""
#     pat = re.compile(
#         r'^(\d+) .*?(\d+) passed.* in ([0-9.]+) seconds.*$'
#     )
#     scores = {}
#     for timing in timings:
#         m = pat.match(timing.rstrip())
#         if not m:
#             continue
#         bite, num_tests, seconds = m.groups()
#         scores[bite] = float(seconds) / int(num_tests)
#     return min(scores.items(), key=itemgetter(1))[0]
#
#
# from pathlib import Path
# from pathlib import PosixPath
# import difflib
#
#
# def get_matching_files(directory: PosixPath, filter_str: str) -> list:
#     """Get all file names in "directory" and (case insensitive) match the ones
#        that exactly match "filter_str"
#
#        In case there is no exact match, return closely matching files.
#        If there are no closely matching files either, return an empty list.
#        (Return file names, not full paths).
#
#        For example:
#
#        d = Path('.')
#        files in dir: bite1 test output
#
#        get_matching_files(d, 'bite1') => ['bite1']
#        get_matching_files(d, 'Bite') => ['bite1']
#        get_matching_files(d, 'pybites') => ['bite1']
#        get_matching_files(d, 'test') => ['test']
#        get_matching_files(d, 'test2') => ['test']
#        get_matching_files(d, 'output') => ['output']
#        get_matching_files(d, 'o$tput') => ['output']
#        get_matching_files(d, 'nonsense') => []
#     """
#     cut_off = 0.6
#     files = [f.name for f in Path(directory).iterdir() if f.is_file()]
#     return [name.lower() for name in files if difflib.SequenceMatcher(None,name,filter_str).ratio()> cut_off ]
#
# def fizzbuzz(num):
#     if num % 3 == 0 and num % 5 == 0:
#         return 'Fizz Buzz'
#     elif num % 3 == 0:
#         return 'Fizz'
#     elif num % 5 == 0:
#         return 'Buzz'
#     else:
#         return num
#
# import json
# from contextlib import suppress
# from dataclasses import dataclass
# from ipaddress import AddressValueError, IPv4Address, IPv4Network
# from pathlib import Path
# from typing import List
#
#
# @dataclass(frozen=True)
# class ServiceIPRange:
#     """
#     Represents an IPv4 public network range, allocated by AWS for use with
#     a specific service and region.
#     """
#
#     service: str
#     region: str
#     cidr: IPv4Network
#
#     def __str__(self):
#         return (f"{self.cidr} is allocated to the {self.service} "
#                 f"service in the {self.region} region")
#
#
# def parse_ipv4_service_ranges(source: Path) -> List[ServiceIPRange]:
#     """
#     Given a JSON file containing AWS public IP addresses, return a list of
#     ServiceIPRange objects representing all IPv4 network ranges. See also:
#
#     https://docs.aws.amazon.com/general/latest/gr/aws-ip-ranges.html
#     """
#     data = json.loads(source.read_text())
#     with suppress(AddressValueError):
#         prefixes = data["prefixes"]
#         ipv4_service_ranges = [
#             ServiceIPRange(
#                 service=prefix["service"],
#                 region=prefix["region"],
#                 cidr=IPv4Network(prefix["ip_prefix"]),
#             )
#             for prefix in prefixes
#         ]
#     return ipv4_service_ranges
#
#
# def get_aws_service_range(address: str,
#                           service_ranges: list) -> List[ServiceIPRange]:
#     """
#     Return a list of ServiceIPRange objects representing all AWS public
#     IP ranges that contain `address`. Raise a ValueError if `address`
#     is not a valid IPv4 address.
#     """
#     try:
#         ipv4_address = IPv4Address(address)
#     except AddressValueError:
#         raise ValueError("Address must be a valid IPv4 address")
#
#     return [range_ for range_ in service_ranges
#             if ipv4_address in range_.cidr]
#
# import os
# from pathlib import Path
# from typing import List, Optional
# from urllib.request import urlretrieve
#
# S3 = "https://bites-data.s3.us-east-2.amazonaws.com/{}"
# FILE_NAME = "mutpy.out"
# TMP = os.getenv("TMP", "/tmp")
# PATH = Path(TMP, FILE_NAME)
#
# if not PATH.exists():
#     urlretrieve(S3.format(FILE_NAME), PATH)
#
#
# def _get_data(path=PATH):
#     with open(path) as f:
#         return [line.rstrip() for line in f.readlines()]
#
#
# def filter_killed_mutants(
#     mutpy_output: Optional[List[str]] = None
# ) -> List[str]:
#     """Read in the passed in mutpy output and filter out the code snippets of
#        mutation tests that were killed. Surviving mutants should be shown in
#        full, as well the surrounding output.
#
#        For example, this is a killed mutant:
#
#          - [#  15] DDL account:
#       --------------------------------------------------------------------------------
#         23:         if not (isinstance(amount, int)):
#         24:             raise ValueError('please use int for amount')
#         25:         self._transactions.append(amount)
#         26:
#       - 27:     @property
#       - 28:     def balance(self):
#       + 27:     def balance(\
#       + 28:         self):
#         29:         return self.amount + sum(self._transactions)
#         30:
#         31:     def __len__(self):
#         32:         return len(self._transactions)
#       --------------------------------------------------------------------------------
#       [0.10240 s] killed by test_account.py::test_balance
#
#       You should reduce this to:
#
#          - [#  15] DDL account:
#       [0.10240 s] killed by test_account.py::test_balance
#
#       So you mute all that is in between the two dashed lines.
#
#       You do the same for incompetent mutants, for example:
#          - [#   3] AOR account:
#       --------------------------------------------------------------------------------
#         43:     def __add__(self, other):
#         44:         owner = '{}&{}'.format(self.owner, other.owner)
#         45:         start_amount = self.amount + other.amount
#         46:         acc = Account(owner, start_amount)
#       - 47:         for t in list(self) + list(other):
#       + 47:         for t in list(self) - list(other):
#         48:             acc.add_transaction(t)
#         49:         return acc
#       --------------------------------------------------------------------------------
#       [0.10011 s] incompetent
#
#       ... becomes:
#          - [#   3] AOR account:
#       [0.10011 s] incompetent
#
#       Return the filtered output as a list of lines.
#     """
#     if mutpy_output is None:
#         mutpy_output = _get_data()
#
#     final_output = []
#     in_section = False
#     section_lines = []
#
#     for line in mutpy_output:
#         if line.startswith('-------'):
#             in_section = not in_section
#             section_lines.append(line)
#             continue
#
#         if in_section:
#             section_lines.append(line)
#             continue
#
#         if "killed by" in line or "] incompetent" in line:
#             section_lines = []
#             final_output.append(line)
#             continue
#
#         if not in_section and len(section_lines)>0:
#             for l in section_lines:
#                 final_output.append(l)
#             section_lines = []
#
#         final_output.append(line)
#
#     return final_output
#
#
# import os
# from pathlib import Path
# from typing import Dict, Generator, List, Optional
# from urllib.request import urlretrieve
#
# S3 = "https://bites-data.s3.us-east-2.amazonaws.com/{}"
# FILE_NAME = "mutpy.out"
# TMP = os.getenv("TMP", "/tmp")
# PATH = Path(TMP, FILE_NAME)
#
# if not PATH.exists():
#     urlretrieve(S3.format(FILE_NAME), PATH)
#
# START = "[*] Start mutants generation and execution:"
# END = "[*] Mutation score "
#
#
# def _get_data(path=PATH):
#     with open(path) as f:
#         return [line.rstrip() for line in f.readlines()]
#
#
# def filter_killed_mutants(
#     mutpy_output: Optional[List[str]] = None
# ) -> Generator:
#     """Read in the passed in mutpy output and filter out the code snippets of
#        mutation tests that were killed. Surviving mutants should be shown in
#        full, as well the surrounding output.
#
#        For example, this is a killed mutant:
#
#          - [#  15] DDL account:
#       --------------------------------------------------------------------------------
#         23:         if not (isinstance(amount, int)):
#         24:             raise ValueError('please use int for amount')
#         25:         self._transactions.append(amount)
#         26:
#       - 27:     @property
#       - 28:     def balance(self):
#       + 27:     def balance(\
#       + 28:         self):
#         29:         return self.amount + sum(self._transactions)
#         30:
#         31:     def __len__(self):
#         32:         return len(self._transactions)
#       --------------------------------------------------------------------------------
#       [0.10240 s] killed by test_account.py::test_balance
#
#       You should reduce this to:
#
#          - [#  15] DDL account:
#       [0.10240 s] killed by test_account.py::test_balance
#
#       So you mute all that is in between the two dashed lines.
#
#       You do the same for incompetent mutants, for example:
#          - [#   3] AOR account:
#       --------------------------------------------------------------------------------
#         43:     def __add__(self, other):
#         44:         owner = '{}&{}'.format(self.owner, other.owner)
#         45:         start_amount = self.amount + other.amount
#         46:         acc = Account(owner, start_amount)
#       - 47:         for t in list(self) + list(other):
#       + 47:         for t in list(self) - list(other):
#         48:             acc.add_transaction(t)
#         49:         return acc
#       --------------------------------------------------------------------------------
#       [0.10011 s] incompetent
#
#       ... becomes:
#          - [#   3] AOR account:
#       [0.10011 s] incompetent
#
#       Return the filtered output as a list of lines.
#     """
#     if mutpy_output is None:
#         mutpy_output = _get_data()
#
#     start_index = 0
#     end_index = 0
#     for i, line in enumerate(mutpy_output):
#         if line.startswith(START):
#             start_index = i
#         elif line.startswith(END):
#             end_index = i
#
#     mutants: Dict[str, List[str]] = {}
#     key = ""
#     for line in mutpy_output[start_index + 1:end_index]:
#         if line.startswith('   - [#'):
#             key = line
#             mutants[key] = []
#             continue
#         mutants[key].append(line)
#
#     yield from mutpy_output[:start_index+1]
#
#     for key, output in mutants.items():
#         survived = 'survived' in output[-1]
#         yield key
#         if survived:
#             yield from output
#         else:
#             yield output[-1]
#
#     yield from mutpy_output[end_index:]
#

#
# STAR = "+"
# LEAF = "*"
# TRUNK = "|"
#
#
# def generate_improved_xmas_tree(rows=10):
#     """Generate a xmas tree with a star (+), leafs (*) and a trunk (|)
#        for given rows of leafs (default 10).
#        For more information see the test and the bite description"""
#
#     width = rows*2 -1
#     string_list = [f"{STAR:^{width}}"]
#
#     for i in range(1,rows+1):
#         num_stars = i * 2 - 1
#         string_list.append(f"{LEAF * num_stars:^{width}}")
#
#     trunk_width = round(width/2)
#     if (width - trunk_width%2) !=0 :
#         trunk_width+=1
#
#     for _ in range(2):
#         string_list.append(f"{TRUNK * trunk_width:^{width}}")
#     return '\n'.join(string_list)
#
# from random import sample
#
#
# def gen_hex_color():
#     while True:
#         r, g, b = sample(range(0, 256), 3)
#         yield '#{:02x}{:02x}{:02x}'.format(r, g, b).upper()
#
# generator = gen_hex_color()
# for i in range(5):
#     print(next(generator))
#
# result = [next(generator) for i in range(3)]
#
# print(next(generator))
# type(next(generator))
#
# def square(x):
#     return x*x
#
# from random import sample
#
#
# def gen_hex_color():
#     while True:
#         r, g, b = sample(range(0, 256), 3)
#         yield '#{:02x}{:02x}{:02x}'.format(r, g, b).upper()
#
# #'#{:02x}{:02x}{:02x}'.format(0, 0, 0).upper()
#
# import pandas as pd
# from operator import add, sub, mul, truediv
# from functools import reduce
#
# def series_simple_math(
#     ser: pd.Series, function: str, number: int
# ) -> pd.core.series.Series:
#     """Write some simple math helper functions for series.
#     Take the given series, perfrom the required operation and
#         return the new series.
#     For example. Give the series:
#         0    0
#         1    1
#         2    2
#         dtype: int64
#     Function 'add' and 'number' 2 you should return
#         0     2
#         1     3
#         2     4
#         dtype: int64
#     :param ser: Series to perform operation on
#     :param function: The operation to perform
#     :param number: The number to apply the operation to
#     """
#     func_dict = {'add':add, 'sub':sub, 'mul':mul, 'div':truediv}
#     return ser.apply(lambda x,func,y:func(x,y), args=(func_dict[function],number))
#
# def complex_series_maths(
#     ser_01: pd.Series, ser_02: pd.Series, function: str
# ) -> pd.core.series.Series:
#     """Write some math helper functions for series.
#     Take the two given series, perfrom the required operation and
#         return the new series.
#     For example. Give the series:
#         0    0
#         1    1
#         2    2
#         dtype: int64
#
#     And the series:
#         0     2
#         1     3
#         2     4
#         dtype: int64
#
#     If the function given is 'add' you should return
#         0     2
#         1     4
#         2     6
#         dtype: int64
#
#     :param ser_01: Primary series to perform operation on
#     :param ser_02: Secondary series to perform operation on
#     :param function: The operation to perform
#
#     Note:
#     For this function always add ser_02 to ser_01,
#         subtract ser_02 from ser_01,
#         multiply ser_01 by ser_02,
#         divide ser_01 by ser_02
#     Don't worry about None's and NaN and divide by zero.
#         Let pandas do the work for you.
#     """
#     func_dict = {'add': 'add', 'sub': 'sub', 'mul': 'mul', 'div': 'truediv'}
#     return getattr(ser_01, func_dict[function])(ser_02)
#
#
# def create_series_mask(ser: pd.Series, mask: list) -> pd.core.series.Series:
#     """Write a trivial function to create a pandas series mask of a list
#     of letters.
#     Be careful, although this sounds very similar to the .mask() method,
#         that's not what we're looking for here.
#     For example. Give the series x:
#         0    0
#         1    1
#         2    2
#         3    3
#         4    4
#         dtype: int64
#
#     You can create a mask for even numbers like this:
#     >>> mask = x % 2 == 0
#     >>> mask
#         0     True
#         1    False
#         2     True
#         3    False
#         4     True
#         dtype: bool
#
#     And then apply the mask:
#     >>> x[mask]
#         0    0
#         2    2
#         4    4
#         dtype: int64
#
#     Of course for simpler masks you can just do this:
#     >>> x[x %2 == 0]
#         0    0
#         2    2
#         4    4
#         dtype: int64
#
#     :param ser: Series to perform operation on
#     :param mask: The list of letters to be masked
#     """
#     return ser.apply(lambda x: x in mask)
#
#
# def _range_helper(ser, target_val, within_range):
#     return (ser-target_val).abs() <= within_range
#
# def custom_series_function(ser: pd.Series,
#                            within: float) -> pd.core.series.Series:
#     """A more challenging mask to apply.
#     When passed a series of floats, return all values
#         within the given rage of:
#          - the minimum value
#          - the 1st quartile value
#          - the second quartile value
#          - the mean
#          - the third quartile value
#          - the maximum value
#     You may want to brush up on some simple statistics to help you here.
#     Also, the series is passed to you sorted assending.
#         Be sure that you don't return values out of sequence.
#
#     So, for example if you mean is 5.0 and within is 0.1
#         return all value between 4.9 and 5.1 inclusive
#
#     :param ser: Series to perform operation on
#     :param within: The value to calculate the range of number within
#     """
#     # key stats
#     min_val = ser.min()
#     fq_val = ser.quantile(0.25)
#     sq_val = ser.quantile(0.50)
#     mean_val = ser.mean()
#     tq_val = ser.quantile(0.75)
#     max_val = ser.max()
#
#     targets = [min_val,fq_val,sq_val,mean_val,tq_val,max_val]
#     # loop through all the stats & figure out which ones to keep
#     indexes = [_range_helper(ser, target, within) for target in targets]
#     # combine all the indexes
#     mask = reduce(lambda x,y: x|y, indexes)
#     return ser[mask]
#
# import pandas as pd
#
# # Study this solution. Learn from it next.
# def custom_series_function(ser: pd.Series,
#                            within: float) -> pd.core.series.Series:
#     """A more challenging mask to apply.
#     When passed a series of floats, return all values
#         within the given rage of:
#          - the minimum value
#          - the 1st quartile value
#          - the second quartile value
#          - the mean
#          - the third quartile value
#          - the maximum value
#     You may want to brush up on some simple statistics to help you here.
#     Also, the series is passed to you sorted assending.
#         Be sure that you don't return values out of sequence.
#
#     So, for example if you mean is 5.0 and within is 0.1
#         return all value between 4.9 and 5.1 inclusive
#
#     :param ser: Series to perform operation on
#     :param within: The value to calculate the range of number within
#     """
#     def sepal_filter(value, stats, within):
#         # The statistics from describe are passed in as a dictionary
#         for k, v in stats.items():
#             # We want to ignore the count and the standard deviation
#             if (k == "count") or (k == "std"):
#                 next
#
#             # For clarity create the min / max rage
#             range_min = v - within
#             range_max = v + within
#
#             # If the current value is in the range return true
#             if range_min <= value <= range_max:
#                 return True
#
#         # Return False if the value does not match any of the ranges
#         return False
#
#     # Create a dictionary of the series statistics
#     measures = ser.describe().to_dict()
#
#     return ser[ser.apply(sepal_filter, args=(measures, within))]
#
# import pandas as pd
# # Study this solution. Learn from it next.
#
#
# # write a filter function to
# def filter_cell_val(cell_val, stat_dict, within):
#     for stat, stat_val  in stat_dict.items():
#         if abs(cell_val-stat_val)<= within:
#             return True
#     return False
#
# def custom_series_function(ser: pd.Series,
#                            within: float) -> pd.core.series.Series:
#     """A more challenging mask to apply.
#     When passed a series of floats, return all values
#         within the given rage of:
#          - the minimum value
#          - the 1st quartile value
#          - the second quartile value
#          - the mean
#          - the third quartile value
#          - the maximum value
#     You may want to brush up on some simple statistics to help you here.
#     Also, the series is passed to you sorted assending.
#         Be sure that you don't return values out of sequence.
#
#     So, for example if you mean is 5.0 and within is 0.1
#         return all value between 4.9 and 5.1 inclusive
#
#     :param ser: Series to perform operation on
#     :param within: The value to calculate the range of number within
#     """
#
#     # rewrite myself from the official solution:
#     # steps:
#     # Make a dictionary of all the stats and the cut off values
#     stat_dict = ser.describe().to_dict()
#     del stat_dict['count']
#     del stat_dict['std']
#
#     return ser[ser.apply(filter_cell_val, args=(stat_dict,within))]
#


#
# # My solution
# import os
# from urllib.request import urlretrieve
# from collections import Counter
# from dataclasses import dataclass
# from io import StringIO
#
#
# # Translation Table:
# # https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi#SG11
# # Each column represents one entry. Codon = {Base1}{Base2}{Base3}
# # All Base 'T's need to be converted to 'U's to convert DNA to RNA
# TRANSL_TABLE_11 = """
#     AAs  = FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG
#   Starts = ---M------**--*----M------------MMMM---------------M------------
#   Base1  = TTTTTTTTTTTTTTTTCCCCCCCCCCCCCCCCAAAAAAAAAAAAAAAAGGGGGGGGGGGGGGGG
#   Base2  = TTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGG
#   Base3  = TCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAG
# """
#
# # Converted from http://ftp.ncbi.nlm.nih.gov/genomes/archive/old_refseq/Bacteria/Staphylococcus_aureus_Newman_uid58839/NC_009641.ffn  # noqa E501
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/NC_009641.txt"
#
# # Order of bases in the table
# BASE_ORDER = ["U", "C", "A", "G"]
#
# @dataclass
# class CodonUsage:
#     codon: str
#     aa: str
#     freq: float=0
#     count: int=0
#
#     def __str__(self):
#         return f"  {self.codon}:  {self.aa:<3} {round(self.freq,1):>4}  {self.count:>5}  "
#
# u1=CodonUsage('UUU','F',32.7,26200)
# print(CodonUsage('UUU','F',32.7,26200))
#
# def _preload_sequences(url=URL):
#     """
#     Provided helper function
#     Returns coding sequences, one sequence each line
#     """
#     filename = os.path.join(os.getenv("TMP", "/tmp"), "NC_009641.txt")
#     if not os.path.isfile(filename):
#         urlretrieve(url, filename)
#     with open(filename, "r") as f:
#         return f.readlines()
#
#
# # Run the translation table through all the sequences
# def get_counts(sequence):
#     sequence=sequence.strip()
#     seq_gen = (sequence[i:i+3] for i in range(0, len(sequence),3))
#     return Counter(seq_gen)
#
#
# def return_codon_usage_table(
#     sequences=_preload_sequences(), translation_table_str=TRANSL_TABLE_11
# ):
#     """
#     Receives a list of gene sequences and a translation table string
#     Returns a string with all bases and their frequencies in a table
#     with the following fields:
#     codon_triplet: amino_acid_letter frequency_per_1000 absolute_occurrences
#
#     Skip invalid coding sequences:
#        --> must consist entirely of codons (3-base triplet)
#     """
#
#     # Parse translation table to a data structure
#     translation_table_str=TRANSL_TABLE_11
#     translation_list = [seq.strip().split()[-1].replace('T','U') for seq in translation_table_str.strip().split('\n')]
#     translation_list.pop(1) # take out the unused
#     translation_list[0]=translation_list[0].replace('U','T')
#         # Instantiate dataclass
#     condon_dict = {''.join(t[1:]):CodonUsage(''.join(t[1:]),t[0]) for t in zip(translation_list[0],translation_list[1],translation_list[2],translation_list[3])}
#
#     # loop through all of them
#     aa_counts = Counter()
#
#     for s in sequences:
#         aa_counts.update(get_counts(s))
#
#     # Calculate usage
#     total_bases = sum(val for key, val in aa_counts.items())
#     for key, val in aa_counts.items():
#         condon_dict[key].count=val
#         condon_dict[key].freq=round(val/total_bases,4 )*1000
#
#     # Output/Display table
#     string_io = StringIO()
#     header_str = ''.join([ '|  Codon AA  Freq  Count  '  for i in range(4)]) +'|\n'
#     string_io.write(header_str)
#     divider_str = '-'*105 + '\n'
#     string_io.write(divider_str)
#
#     codon_order = 'UUU UCU UAU UGU UUC UCC UAC UGC UUA UCA UAA UGA UUG UCG UAG UGG CUU CCU CAU CGU CUC CCC CAC CGC CUA CCA CAA CGA CUG CCG CAG CGG AUU ACU AAU AGU AUC ACC AAC AGC AUA ACA AAA AGA AUG ACG AAG AGG GUU GCU GAU GGU GUC GCC GAC GGC GUA GCA GAA GGA GUG GCG GAG GGG'.split()
#     for i, val in enumerate(codon_order, 1):
#         string_io.write(f"|{condon_dict[val]}")
#         if i % 4 == 0:
#             string_io.write(f"|\n")
#         if i % 16 == 0:
#             string_io.write(divider_str)
#
#     return string_io.getvalue()
#
#
#
#
#
# if __name__ == "__main__":
#     print(return_codon_usage_table())
#
#
#
# import os
# from urllib.request import urlretrieve
# from textwrap import wrap
# from collections import Counter
#
# # Translation Table:
# # https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi#SG11
# # Each column represents one entry. Codon = {Base1}{Base2}{Base3}
# # All Base 'T's need to be converted to 'U's to convert DNA to RNA
# TRANSL_TABLE_11 = """
#     AAs  = FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG
#   Starts = ---M------**--*----M------------MMMM---------------M------------
#   Base1  = TTTTTTTTTTTTTTTTCCCCCCCCCCCCCCCCAAAAAAAAAAAAAAAAGGGGGGGGGGGGGGGG
#   Base2  = TTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGG
#   Base3  = TCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAG
# """
#
# # Converted from http://ftp.ncbi.nlm.nih.gov/genomes/archive/old_refseq/Bacteria/Staphylococcus_aureus_Newman_uid58839/NC_009641.ffn  # noqa E501
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/NC_009641.txt"
#
# # Order of bases in the table
# BASE_ORDER = ["U", "C", "A", "G"]
#
#
# def _preload_sequences(url=URL):
#     """
#     Provided helper function
#     Returns coding sequences, one sequence each line
#     """
#     filename = os.path.join(os.getenv("TMP", "/tmp"), "NC_009641.txt")
#     if not os.path.isfile(filename):
#         urlretrieve(url, filename)
#     with open(filename, "r") as f:
#         return f.readlines()
#
#
# def _get_translation_table(translation_table_str):
#     """
#     Receives a translation table string
#     Returns a dict of {'UUU': 'F', 'UUC': 'F', 'UUA': 'L' ..}
#     """
#     lines = translation_table_str.strip().split("\n")
#     truncated = [line.split("= ")[1] for line in lines]
#     zipped = zip(*truncated)
#     return {
#         "".join([base1, base2, base3]).replace("T", "U"): codon
#         for (codon, _, base1, base2, base3) in zipped
#     }
#
#
# def _count_codons(sequences):
#     """
#     Receives list of genes
#     Returns codon Counter for all sequences supplied
#     """
#     counts = Counter()
#     for sequence in sequences:
#         sequence = sequence.strip()
#         if len(sequence) % 3 != 0:  # Skip partial genes
#             continue
#         counts.update(Counter(wrap(sequence, 3)))
#     return counts
#
#
# def return_codon_usage_table(
#     sequences=_preload_sequences(), translation_table_str=TRANSL_TABLE_11
# ):
#     """
#     Receives a list of gene sequences and a translation table string
#     Returns a string with all bases and their frequencies in a table
#     with the following fields:
#     codon_triplet: amino_acid_letter frequency_per_1000 absolute_occurrences
#
#     Skip invalid coding sequences:
#        --> must consist entirely of codons (3-base triplet)
#     """
#
#     translation_table = _get_translation_table(translation_table_str)
#
#     counts = _count_codons(sequences)
#     codon_sum = sum(counts.values())
#
#     header = "|  Codon AA  Freq  Count  " * 4 + "|"
#     divider = "-" * len(header)
#
#     table = f"{header}\n{divider}\n"
#
#     for base1 in BASE_ORDER:
#         for base3 in BASE_ORDER:
#             for base2 in BASE_ORDER:
#                 codon = f"{base1}{base2}{base3}"
#                 codon_count = counts[codon]
#                 amino_acid = translation_table[codon]
#                 freq = round(float(codon_count) / codon_sum * 1000, 1)
#                 table += f"|  {codon}:  {amino_acid}  {freq: >5}  {codon_count: >5}  "  # noqa E501
#             table += "|\n"
#         table += f"{divider}\n"
#     return table
#
#
# if __name__ == "__main__":
#     print(return_codon_usage_table())
#
# import json
# from collections import namedtuple
# from typing import List
#
# import requests
# from bs4 import BeautifulSoup as Soup
# from dateutil.parser import parse
#
# PYCON_DATA = "https://bites-data.s3.us-east-2.amazonaws.com/pycons.html"
#
# PyCon = namedtuple("PyCon", "name city country start_date end_date url")
#
# country_lookup = {
#     "Africa": [
#         "Algeria", "Angola", "Benin", "Botswana",
#         "Burkina Faso", "Burundi", "Cameroon", "Cape Verde",
#         "Central African Republic", "Chad", "Comoros",
#         "Democratic Republic of the Congo",
#         "Djibouti", "Egypt", "Equatorial Guinea", "Eritrea",
#         "Ethiopia", "Gabon", "Ghana", "Guinea", "Guinea-Bissau",
#         "Ivory Coast", "Kenya", "Lesotho", "Liberia",
#         "Libya", "Madagascar", "Malawi", "Mali",
#         "Mauritania", "Mauritius", "Morocco", "Mozambique",
#         "Namibia", "Niger", "Nigeria", "Republic of the Congo",
#         "Rwanda", "São Tome and Principe", "Senegal", "Seychelles",
#         "Sierra Leone", "Somalia", "South Africa", "South Sudan",
#         "Sudan", "Swaziland", "Tanzania", "The Gambia",
#         "Togo", "Tunisia", "Uganda", "Zambia", "Zimbabwe",
#     ],
#     "Asia": [
#         "Afghanistan", "Armenia", "Azerbaijan", "Bahrain",
#         "Bangladesh", "Bhutan", "Brunei", "Cambodia",
#         "China", "East Timor", "Georgia", "India",
#         "Indonesia", "Iran", "Iraq", "Israel",
#         "Japan", "Jordan", "Kazakhstan", "Kuwait",
#         "Kyrgyzstan", "Laos", "Lebanon", "Malaysia",
#         "Maldives", "Mongolia", "Myanmar", "Nepal",
#         "North Korea", "Oman", "Pakistan", "Palestinian territories",
#         "Philippines", "Qatar", "Saudi Arabia", "Singapore",
#         "South Korea", "Sri Lanka", "Syria", "Taiwan",
#         "Tajikistan", "Thailand", "Turkey", "Turkmenistan",
#         "United Arab Emirates", "Uzbekistan", "Vietnam",
#         "Yemen",
#     ],
#     "Australia and Oceania": [
#         "Australia", "Federated States of Micronesia", "Fiji",
#         "Kiribati", "Marshall Islands", "Nauru", "New Zealand",
#         "Palau", "Papua New Guinea", "Samoa", "Solomon Islands",
#         "Tonga", "Tuvalu", "Vanuatu",
#     ],
#     "Europe": [
#         "Albania", "Andorra", "Austria", "Belarus", "Belgium",
#         "Bosnia and Herzegovina", "Bulgaria", "Croatia", "Cyprus",
#         "Czech Republic", "Denmark", "Estonia", "Finland",
#         "France", "Germany", "Greece", "Hungary", "Iceland",
#         "Italy", "Latvia", "Liechtenstein", "Lithuania",
#         "Luxembourg", "Malta", "Moldova", "Monaco",
#         "Montenegro", "Netherlands", "Norway", "Poland",
#         "Portugal", "Republic of Ireland", "Republic of Macedonia",
#         "Romania", "Russia", "San Marino", "Serbia", "Slovakia",
#         "Slovenia", "Spain", "Sweden", "Switzerland",
#         "Ukraine", "United Kingdom", "U.K.", "Vatican City",
#     ],
#     "North America": [
#         "Antigua and Barbuda", "Barbados", "Belize",
#         "Canada", "Costa Rica", "Cuba", "Dominica",
#         "Dominican Republic", "El Salvador", "Grenada",
#         "Guatemala", "Haiti", "Honduras", "Jamaica",
#         "Mexico", "Nicaragua", "Panama", "Saint Kitts and Nevis",
#         "Saint Lucia", "Saint Vincent and the Grenadines",
#         "The Bahamas", "Trinidad and Tobago",
#         "United States of America", "U.S.A.",
#     ],
#     "South America": [
#         "Argentina", "Bolivia", "Brazil", "Chile",
#         "Colombia", "Ecuador", "Guyana", "Paraguay",
#         "Peru", "Suriname", "Uruguay", "Venezuela",
#     ],
# }
#
#
# def get_continent(country: str) -> str:
#     """
#     Given a country name returns the associated continent of the country.
#
#     :param country: The name of the country
#     :type country: str
#     :returns: The continent of the country
#     :rtype: str
#     """
#     for continent, countries in country_lookup.items():
#         for c in countries:
#             if country.lower() in c.lower():
#                 return continent
#
#
# def _get_pycon_data():
#     """Helper function that retrieves the required PyCon data"""
#     with requests.Session() as session:
#         return session.get(PYCON_DATA).content.decode("utf-8")
#
#
# def get_pycon_events(data=_get_pycon_data()) -> List[PyCon]:
#     """
#     Scrape the PyCon events from the given website data and
#     return a list of PyCon namedtuples. Pay attention to the
#     application/ld+json data structure website data.
#     """
#     data = _get_pycon_data()
#     soup = Soup(data, 'html.parser')
#     ldjson = soup.find_all('script', type='application/ld+json')
#
#     # parse with json package
#     pycon_events = []
#     for d in ldjson:
#         data_dict = json.loads(d.contents[0].strip())
#         name = data_dict['name']
#         city = data_dict['location']['address']['addressLocality']
#         country = data_dict['location']['address']['addressCountry']
#         start_date = parse(data_dict['startDate'])
#         end_date = parse(data_dict['endDate'])
#         url = data_dict['url']
#         event = PyCon(name, city, country, start_date, end_date, url)
#         if "pycon" in name.lower():
#             pycon_events.append(event)
#     return pycon_events
#
#
# def filter_pycons(pycons: List[PyCon],
#                   year: int = 2019,
#                   continent: str = "Europe") -> List[PyCon]:
#     """
#     Given a list of PyCons a year and a continent return
#     a list of PyCons that take place in that year and on
#     that continent.
#     """
#     return [event for event in pycons if year == event.start_date.year and get_continent(event.country)==continent]
#
# from urllib.request import urlretrieve
# from pathlib import Path
# import os
# from csv import DictReader
#
# XYZ = "https://bites-data.s3.us-east-2.amazonaws.com/xyz.csv"
# THRESHOLDS = (5000, 0.05)
#
# def calculate_flux(XYZ: str) -> list:
#     """Read the data in from xyz.csv
#     add two new columns, one to calculate dollar flux,
#     and the other to calculate percentage flux
#     return as a list of tuples
#     """
#     tmp = os.getenv("TMP", "/tmp")
#     path = Path(tmp, "xyz.csv")
#     urlretrieve(XYZ, path)
#     rows = []
#     with open(path,'r') as f_read:
#         reader = DictReader(f_read)
#         for line in reader:
#             row=line['Account']
#             start=int(line['12/31/19'])
#             end=int(line['12/31/20'])
#             dollar_flux = end - start
#             percent_flux = dollar_flux / start
#             row_data = (row, end, start, dollar_flux, percent_flux)
#             rows.append(row_data)
#     return  rows
#
#
# def identify_flux(xyz: list) -> list:
#     """Load the list of tuples, iterate through
#     each item and determine if it is above both
#     thresholds. if so, add to the list
#     """
#
#     flagged_lines = []
#     all_fluxes=calculate_flux(XYZ)
#     for row in all_fluxes:
#         if abs(row[3])>THRESHOLDS[0] and abs(row[4])>THRESHOLDS[1]:
#             flagged_lines.append(row)
#
#     return flagged_lines
#
# # See tests for a more comprehensive complementary table
# SIMPLE_COMPLEMENTS_STR = """#Reduced table with bases A, G, C, T
#  Base	Complementary Base
#  A	T
#  T	A
#  G	C
#  C	G
# """
#
# # a function to parse complement table -> dict
#
# def make_complement_dict(str_table):
#     complement_dict ={}
#     rows=str_table.split('\n')
#     for row in rows:
#         if '\t' in row:
#             elements = row.split('\t')
#         else:
#             elements=row.split('  ')
#         print(f"elements: {elements}")
#         if elements and len(elements[0].strip())==1:
#             complement_dict[elements[0].strip().upper()] = elements[-1].strip().upper()
#     return complement_dict
#
#
# # Recommended helper function
# def _clean_sequence(sequence, str_table):
#     """
#     Receives a DNA sequence and a str_table that defines valid (and
#     complementary) bases
#     Returns all sequences converted to upper case and remove invalid
#     characters
#     t!t%ttttAACCG --> TTTTTTAACCG
#     """
#     complement_dict = make_complement_dict(str_table)
#     alphbets = complement_dict.keys()
#     return ''.join([char for char in sequence.upper() if char in alphbets])
#
#
# def reverse(sequence, str_table=SIMPLE_COMPLEMENTS_STR):
#     """
#     Receives a DNA sequence and a str_table that defines valid (and
#     complementary) bases
#     Returns a reversed string of sequence while removing all characters
#     not found in str_table characters
#     e.g. t!t%ttttAACCG --> GCCAATTTTTT
#     """
#     clean_seq = _clean_sequence(sequence, str_table)
#     return ''.join(reversed(clean_seq))
#
# def complement(sequence, str_table=SIMPLE_COMPLEMENTS_STR):
#     """
#     Receives a DNA sequence and a str_table that defines valid (and
#     complementary) bases
#     Returns a string containing complementary bases as defined in
#     str_table while removing non input_sequence characters
#     e.g. t!t%ttttAACCG --> AAAAAATTGGC
#     """
#     complement_dict = make_complement_dict(str_table)
#     clean_seq = _clean_sequence(sequence, str_table)
#     return clean_seq.translate(str.maketrans(complement_dict))
#
#
# def reverse_complement(sequence, str_table=SIMPLE_COMPLEMENTS_STR):
#     """
#     Receives a DNA sequence and a str_table that defines valid (and
#     complementary) bases
#     Returns a string containing complementary bases as defined in str_table
#     while removing non input_sequence characters
#     e.g. t!t%ttttAACCG --> CGGTTAAAAAA
#     """
#     return complement(reverse(sequence,str_table),str_table)
#
# #reverse_complement()
#
# import json
# from dataclasses import dataclass
# from datetime import datetime
# from math import acos, cos, radians, sin
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
#
# from dateutil.parser import parse
#
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/pycons-europe-2019.json"
# RESPONSES = "https://bites-data.s3.us-east-2.amazonaws.com/nominatim_responses.json"
#
# tmp = Path(os.getenv("TMP", "/tmp"))
# pycons_file = tmp / "pycons-europe-2019.json"
# nominatim_responses = tmp / "nominatim_responses.json"
#
# if not pycons_file.exists() or not nominatim_responses.exists():
#     urlretrieve(URL, pycons_file)
#     urlretrieve(RESPONSES, nominatim_responses)
#
#
# @dataclass
# class PyCon:
#     name: str
#     city: str
#     country: str
#     start_date: datetime
#     end_date: datetime
#     URL: str
#     lat: float = None
#     lon: float = None
#
#
# @dataclass
# class Trip:
#     origin: PyCon
#     destination: PyCon
#     distance: float
#
#
# def _get_pycons():
#     """Helper function that retrieves required PyCon data
#        and returns a list of PyCon objects
#     """
#     with open(pycons_file, "r", encoding="utf-8") as f:
#         return [
#             PyCon(
#                 pycon["name"],
#                 pycon["city"],
#                 pycon["country"],
#                 parse(pycon["start_date"]),
#                 parse(pycon["end_date"]),
#                 pycon["url"],
#             )
#             for pycon in json.load(f)
#         ]
#
#
# def _km_distance(origin, destination):
#     """ Helper function that retrieves the air distance in kilometers for two pycons """
#     lon1, lat1, lon2, lat2 = map(
#         radians, [origin.lon, origin.lat, destination.lon, destination.lat]
#     )
#     return 6371 * (
#         acos(sin(lat1) * sin(lat2) + cos(lat1) * cos(lat2) * cos(lon1 - lon2))
#     )
#
#
# # Your code #
# def update_pycons_lat_lon(pycons):
#     """
#     Update the latitudes and longitudes based on the city and country
#     the PyCon takes places. Use requests from the Nominatim API stored in the
#     nominatim_responses json file.
#     """
#     # parse api response
#     with open(nominatim_responses,'r') as nominatim_read:
#         responses = json.load(nominatim_read)
#
#     for p in pycons:
#         key = f"https://nominatim.openstreetmap.org/search?q={p.city},{p.country}&format=json&accept-language=en"
#         p.lat = float(responses[key][0]['lat'])
#         p.lon = float(responses[key][0]['lon'])
#
#     return pycons
#
#
#
# def create_travel_plan(pycons):
#     """
#     Create your travel plan to visit all the PyCons.
#     Assume it's now the start of 2019!
#     Return a list of Trips with each Trip containing the origin PyCon,
#     the destination PyCon and the travel distance between the PyCons.
#     """
#     pycons=update_pycons_lat_lon(pycons)
#     sorted_pycons = sorted(pycons,key = lambda x: x.start_date)
#     trip_plan = []
#     for i in range(1,len(sorted_pycons)):
#         start_city = sorted_pycons[i-1]
#         destination_city = sorted_pycons[i]
#         distance = _km_distance(start_city,destination_city)
#         trip_plan.append(Trip(start_city,destination_city,distance ))
#     return trip_plan
#
# def total_travel_distance(journey):
#     """
#     Return the total travel distance of your PyCon journey in kilometers
#     rounded to one decimal.
#     """
#     return round(sum(trip.distance for trip in journey),1)
#
# from itertools import tee
# def pairwise(iterable):
#     "s -> (s0,s1), (s1,s2), (s2, s3), ..."
#     a, b = tee(iterable)
#     next(b, None)
#     return zip(a, b)
#
# def _get_connected_neighbor(pair,grid):
#     x, y = pair
#     up = (x, y - 1)
#     down = (x, y + 1)
#     left = (x - 1, y)
#     right = (x + 1, y)
#     neighbors = [up, down, left, right]
#     return [neighbor for neighbor in neighbors if 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid) and grid[neighbor[0]][neighbor[1]]==1 ]
#
#
# # make a copy of squares initializes to 0 to keep track of the member ship of the island
# def _get_island_cells(grid):
#     for i in range(len(grid)): # loop y
#         for j in range(len(grid[0])):  # loop x
#             cell_position = (j,i)
#             cell_val = grid[j][i]
#             if cell_val:
#                 yield cell_position
#
#
# def has_not_visited(position, visited):
#     x,y=position
#     return not visited[x][y]
#
#
# def dfs(cell, grid, visited):
#     visited[cell[0]][cell[1]]=1
#     for neighbor in _get_connected_neighbor(cell, grid):
#         if has_not_visited(neighbor,visited):
#             dfs(neighbor, grid, visited)
#
# def count_islands(grid):
#     """
#     Input: 2D matrix, each item is [x, y] -> row, col.
#     Output: number of islands, or 0 if found none.
#     Notes: island is denoted by 1, ocean by 0 islands is counted by continuously
#         connected vertically or horizontally  by '1's.
#     It's also preferred to check/mark the visited islands:
#     - eg. using the helper function - mark_islands().
#     """
#
#     islands = 0
#     visited = [ [0]* len(innerlist) for innerlist in grid]
#
#     for cell in _get_island_cells(grid):
#         if has_not_visited(cell, visited):
#             dfs(cell, grid, visited)
#             islands+=1
#     return islands
#
#

#
# import base64
# from cryptography.fernet import Fernet  # type: ignore
# from cryptography.hazmat.backends import default_backend  # type: ignore
# from cryptography.hazmat.primitives import hashes  # type: ignore
# from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC  # type: ignore
# from os import urandom
# from typing import ByteString, Tuple, Optional
#
#
# class ClamyFernet:
#     """Fernet implementation by clamytoe
#
#     Takes a bytestring as a password and derives a Fernet
#     key from it. If a key is provided, that key will be used.
#
#     :param password: ByteString of the password to use
#     :param key: ByteString of the key to use, else defaults to None
#
#     Other class variables that you should implement that are hard set:
#
#     salt, algorithm, length, iterations, backend, and generate a base64
#     urlsafe_b64encoded key using self.clf().
#     """
#
# # steps:
#     # take a password -> derive a key -> url-64 it. -> pass to Fernat class
#
#     def __init__(self, password:ByteString= b"pybites", key:ByteString=None):
#         self.password = password
#         if not key:
#             kdf =self.kdf
#             key = base64.urlsafe_b64encode(kdf.derive(self.password))
#         self.key = key
#         self.fernat = self.clf
#
#
#     @property
#     def kdf(self):
#         """Derives the key from the password
#
#         Uses PBKDF2HMAC to generate a secure key. This is where you will
#         use the salt, algorithm, length, iterations, and backend variables.
#         """
#         kdfunc = PBKDF2HMAC(
#             algorithm=hashes.SHA256(),
#             length=32,
#             salt=urandom(16),
#             iterations=1_200_000,
#         )
#         return kdfunc
#
#
#     @property
#     def clf(self):
#         """Generates a Fernet object
#
#         Key that is derived from cryptogrophy's fermet.
#         """
#         return Fernet(self.key)
#
#     def encrypt(self, message: str) -> ByteString:
#         """Encrypts the message passed to it"""
#         return self.fernat.encrypt(message.encode('utf-8'))
#
#     def decrypt(self, token: ByteString) -> str:
#         """Decrypts the encrypted message passed to it"""
#         return self.fernat.decrypt(token).decode('utf-8')
#


# My dynamic programming solution!!!!!
# My own solution.
# Key takeaway. Work out the small example on paper.
# identify the recursive smaller subproblems.
# Build up the solution bottom-up


# IMPOSSIBLE = 'Mission impossible. No one can contribute.'
#
#
# def max_fund(village):
#     """Find a contiguous subarray with the largest sum."""
#     # Hint: while iterating, you could save the best_sum collected so far
#     # return total, starting, ending
#     if max(village)<=0:
#         return (0,0,0)
#
#     running_scores = []
#     locations = []
#     running_scores.append(village[0])
#     locations.append((0, 0))
#
#     for i in range(1, len(village)):
#         score = village[i]
#         if running_scores[i - 1] > 0:
#             running_scores.append(running_scores[i - 1] + score)
#             start, end = locations[i - 1]
#             locations.append((start, i))
#         else:
#             running_scores.append(0 + score)
#             locations.append((i, i))
#     max_score = max (running_scores)
#     max_index = running_scores.index(max_score)
#     start, end = locations[max_index]
#     return max_score, start+1, end+1

# Pybites solution
# IMPOSSIBLE = 'Mission impossible. No one can contribute.'
#
#
# def max_fund(village):
#     """Find a contiguous subarray with the largest sum."""
#     best_sum, current_sum = 0, 0
#     best_start, best_end = 0, 0
#
#     # 1. extreme case - all poor
#     if all(n <= 0 for n in village):
#         print(IMPOSSIBLE)
#         return (0, 0, 0)
#
#     # 2. mission is possible - start the trip now
#     for current_end, x in enumerate(village):
#         if current_sum <= 0:
#             current_start = current_end
#             current_sum = x
#         else:
#             current_sum += x
#         if current_sum > best_sum:
#             best_sum = current_sum
#             best_start = current_start
#             best_end = current_end
#     # index offset:  start + 1, end + 1
#     return best_sum, best_start + 1, best_end + 1

# Hint:
# You can define a helper funtion: get_others(map, row, col) to assist you.
# Then in the main island_size function just call it when traversing the map.

#
# def _get_connected_neighbor(island_cells, x, y):
#     up = (x, y - 1)
#     down = (x, y + 1)
#     left = (x - 1, y)
#     right = (x + 1, y)
#     neighbors = [up, down, left, right]
#     return len([neighbor for neighbor in neighbors if neighbor in island_cells])
#
#
# def island_size(map_):
#     island_cells = [(column, row) for row in range(len(map_)) for column in range(len(map_[0])) if
#                     map_[row][column] == 1]
#     return sum([4 - _get_connected_neighbor(island_cells, cell[0], cell[1]) for cell in island_cells])

# Pybites solution
# def get_others(map_, r, c):
#     """Go through the map and check the size of the island
#        (= summing up all the 1s that are part of the island)
#
#        Input - the map, row, column position
#        Output - return the total number
#     """
#     num = 0
#
#     if r > 0:
#         num += map_[r-1][c] == 1
#
#     if r < len(map_) - 1:
#         num += map_[r+1][c] == 1
#
#     if c > 0:
#         num += map_[r][c-1] == 1
#
#     if c < len(map_[0]) - 1:
#         num += map_[r][c+1] == 1
#
#     return num
#
#
# def island_size(map_):
#     """Hint: use the get_others helper
#
#     Input: the map
#     Output: the perimeter of the island
#     """
#     perimeter = 0
#
#     for r, row in enumerate(map_):
#         for c, val in enumerate(row):
#             if val == 1:
#                 perimeter += 4 - get_others(map_, r, c)
#     return perimeter
#
# import inspect
# import string
#
# def get_classes(mod):
#
#     """Return a list of all classes in module 'mod'"""
#     print(f"pause")
#     return [name for name, obj in inspect.getmembers(mod) if
#      inspect.isclass(obj) and name[0] in string.ascii_uppercase ]
#
# from typing import List
# def common_words(sentence1: List[str], sentence2: List[str]) -> List[str]:
#     """
#     Input:  Two sentences - each is a  list of words in case insensitive ways.
#     Output: those common words appearing in both sentences. Capital and lowercase
#             words are treated as the same word.
#
#             If there are duplicate words in the results, just choose one word.
#             Returned words should be sorted by word's length.
#     """
#
#
#     return sorted(list(set([word.lower() for word in sentence1]) & set([word.lower() for word in sentence2])),key=lambda x: len(x))
#
# def dec_to_base(number, base):
#     """
#     Input: number is the number to be converted
#            base is the new base  (eg. 2, 6, or 8)
#     Output: the converted number in the new base without the prefix (eg. '0b')
#     """
#     if number < base:
#         return number
#     quotient = number // base
#     remainder = number % base
#     return  10 * dec_to_base(quotient,base) + remainder
#
#
# from collections import Counter
#
# import bs4
# import requests
#
# COMMON_DOMAINS = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#                   "common-domains.html")
# TARGET_DIV = {"class": "middle_info_noborder"}
#
# def get_common_domains(url=COMMON_DOMAINS):
#     """Scrape the url return the 100 most common domain names"""
#
#     #url = COMMON_DOMAINS
#     html_content = requests.get(url).text
#     soup = bs4.BeautifulSoup(html_content, 'html.parser')
#     domain_tag = soup.find('div', attrs = TARGET_DIV)
#     table_tags= domain_tag.find('table')
#
#     result = []
#     for row in table_tags.find_all("tr"):
#         # Get all cells in the row
#         cells = row.find_all(["td"])
#         # Extract text from each cell
#         cell_data = [cell.get_text(strip=True) for cell in cells][2]
#         result.append(cell_data)
#     return result
#
# def get_most_common_domains(emails, common_domains=None):
#     """Given a list of emails return the most common domain names,
#        ignoring the list (or set) of common_domains"""
#     if common_domains is None:
#         common_domains = get_common_domains()
#
#     # your code
#
#     filtered_email = [email.split('@')[1] for email in emails if email.split('@')[1] not in common_domains]
#     c1 = Counter(filtered_email)
#     return c1.most_common()
#
# from collections import Counter
#
# import bs4
# import requests
#
# COMMON_DOMAINS = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#                   "common-domains.html")
# TARGET_DIV = {"class": "middle_info_noborder"}
#
#
# def get_common_domains(url=COMMON_DOMAINS):
#     """Scrape the url return the 100 most common domain names"""
#     resp = requests.get(url)
#     soup = bs4.BeautifulSoup(resp.text, "html.parser")
#     trs = soup.find("div", TARGET_DIV).find_all('tr')
#     return [tr.find_all("td")[2].text for tr in trs]
#
#
# def get_most_common_domains(emails, common_domains=None):
#     """Given a list of emails return the most common domain names,
#        ignoring the list (or set) of common_domains"""
#     if common_domains is None:
#         common_domains = get_common_domains()
#
#     # for multiple lookups a set is faster
#     common_domains = set(common_domains)
#
#     domains = Counter()
#     for email in emails:
#         name, domain = email.split('@')
#         domain = domain.lower()
#         if domain in common_domains:
#             continue
#         domains[domain] += 1
#
#     return domains.most_common()
#
# from typing import List
# import math
#
# def pascal(N: int) -> List[int]:
#     """
#     Return the Nth row of Pascal triangle
#     """
#     # you code ...
#     return [math.comb(N-1,i)  for i in range(N)]


# 2nd solution. Using recursion
# from typing import List
# import math
# def p_helper(row,col):
#     print(f"row:{row},col:{col}")
#     if col==0 or col==row :
#         return 1
#     return p_helper(row-1,col-1) + p_helper(row-1,col)
# def pascal(N: int) -> List[int]:
#     """
#     Return the Nth row of Pascal triangle
#     """
#     # you code ...
#     return [p_helper(N-1,i) for i in range(N)]


# 3rd solution. Using recursion with memoization
# from typing import List
# import math
# cache = {}
# def p_helper(row,col):
#     print(f"row:{row},col:{col}")
#     if cache.get((row,col)):
#         print(f"Retrive from cache:({row},{col}={cache[row,col]})")
#         return cache.get((row,col))
#
#     if col==0 or col==row :
#         cache[row, col] = 1
#         return 1
#
#     result = p_helper(row-1,col-1) + p_helper(row-1,col)
#     cache[row,col]=result
#     return result
#
#
# def pascal(N: int) -> List[int]:
#     """
#     Return the Nth row of Pascal triangle
#     """
#     # you code ...
#     return [p_helper(N-1,i) for i in range(N)]
#
# import string
#
# def parse_ip(data):
#     if len(data)>=4 and data[0]=='ip' and data[2]=='mask' and data[1][0] and data[3]:
#         ip = data[1][0].replace('"','')
#         mask = data[3][0]
#         if ip and not any([True for s in string.ascii_lowercase if s in ip]) and mask:
#             return ip,mask
#     return None
#
# def parse_list(data_list, output):
#     parsed_tuple = parse_ip(data_list)
#     if parsed_tuple and parsed_tuple not in output:
#         output.append(parsed_tuple)
#
#     for data in data_list:
#         if type(data)==list:
#             parsed_tuple = parse_ip(data)
#             if parsed_tuple and parsed_tuple not in output:
#                 output.append(parsed_tuple)
#             parse_list(data, output)

#
#
# def extract_ipv4(data):
#     """
#     Given a nested list of data return a list of IPv4 address information that can be extracted
#     """
#     output = []
#     parse_list(data, output)
#     return output

# pybites solution.
# import re
#
# def extract_ipv4(data):
#     """
#     Given a nested list of data return a list of IPv4 address information that can be extracted
#     """
#     return re.findall(r"'ip', \['\"(?P<ip>(?:\d{1,3}\.){3}\d{1,3})\"'\], 'mask', \['(?P<mask>\d{1,2})'\]", str(data))

# My solution
# from typing import Dict
#
# def decompress(string: str, table: Dict[str, str]) -> str:
#     if not string or not table:
#         return string
#
#     while True:
#         string_copy = str(string)
#         for key in table.keys():
#             string = string.replace(key,table[key])
#         if string==string_copy:
#             break
#     return string

#
# from typing import Dict
# def decompress(string: str, table: Dict[str, str]) -> str:
#     """
#     Characters in the input string are converted by looking them up in the input table (recursively).
#     """
#
#     new_string = ''
#     for char in string:
#         new_char = table.get(char)
#         if new_char:
#             new_string += decompress(new_char, table)
#         else:
#             new_string += char
#
#     return new_string
#
# from typing import List
# from collections import defaultdict
# from itertools import accumulate
#
# def sum_indices(items: List[str]) -> int:
#     # Algorithm:
#
#     # take a list
#     # make a defaultdict of lists
#     # enumerate for each item in the list
#     #   make a dictionary entry of all the positions for that letter
#     # Calculate the cumsum for each of the list
#     # sum all the lists
#
#     char_indices_dict = defaultdict(list)
#     for i, item in enumerate(items):
#         char_indices_dict[item].append(i)
#
#     total_sum = 0
#     for index_list in char_indices_dict.values():
#         total_sum += sum(accumulate(index_list))
#     return total_sum

# from typing import List
# def sum_indices(items: List[str]) -> int:
#     """
#     Calculates the total of the indices of items in the input list, accumulating the indices for duplicate items.
#     Example: ['a', 'b', 'b', 'c'] => 0 + 1 + (1+2) + 3 = 7
#     """
#     seen, total = {}, 0
#     for idx, item in enumerate(items):
#
#         seen[item] = (new_idx := idx + seen.get(item, 0))
#         total += new_idx
#
#     return total

#
# import csv
# import re
#
# pattern = r',".*",'
# def class_rosters(input_file):
#     ''' Read the input_file and modify the data
#         according to the Bite description.
#         Return a list holding one item per student
#         per class, correctly formatted.'''
#     with open(input_file, 'r') as f_read:
#         output = []
#         for line in f_read.readlines():
#
#             if line:
#                 sid, courses = re.split(pattern,line)
#                 course_list = courses.split(',')
#                 for course in course_list:
#                     if course:
#                         course_name = course.split(' - ')[0]
#                         if course_name.strip():
#                             output.append(f"{course_name},2020,{sid}")
#     return output
#
# pybite solution
# import csv
#
# YEAR = 2020
#
#
# def class_rosters(input_file):
#     rosters = []
#     with open(input_file) as csvfile:
#         file_reader = csv.reader(csvfile, delimiter=',', quotechar='"')
#         for row in file_reader:
#             student_id, _, *classes = row
#             for class_ in classes:
#                 if not class_:
#                     continue
#                 class_name = class_.split(" - ")[0]
#                 rosters.append(
#                     f"{class_name},{YEAR},{student_id}")
#     return rosters

#
# from typing import List
# from dateutil import parser
#
#
# def get_srt_section_ids(text: str) -> List[int]:
#     """Parse a caption (srt) text passed in and return a
#        list of section numbers ordered descending by
#        highest speech speed
#        (= ratio of "time past:characters spoken")
#
#        e.g. this section:
#
#        1
#        00:00:00,000 --> 00:00:01,000
#        let's code
#
#        (10 chars in 1 second)
#
#        has a higher ratio then:
#
#        2
#        00:00:00,000 --> 00:00:03,000
#        code
#
#        (4 chars in 3 seconds)
#
#        You can ignore milliseconds for this exercise.
#     """
#     time_dict = {}
#     for lines in text.split('\n\n'):
#         section, times, caption = lines.strip().split('\n')
#         start_time, end_time = times.split(' --> ')
#         dt_start, dt_end = parser.parse(start_time),parser.parse(end_time)
#         time_dict[int(section)] = len(caption)/ (dt_end - dt_start).total_seconds()
#
#     return sorted(time_dict,key=lambda x:time_dict[x],reverse=True)
# from typing import List
# from itertools import zip_longest
#
#
# def jagged_list(lst_of_lst: List[List[int]], fillvalue: int = 0) -> List[List[int]]:
#     return list(map(list, zip(*zip_longest(*lst_of_lst, fillvalue=fillvalue))))
#
#
# # Pybites solution
# from itertools import zip_longest
# from typing import List
#
#
# def jagged_list(lst_of_lst: List[List[int]], fillvalue: int = 0) -> List[List[int]]:
#     """Fills in a jagged list by padding each sublist to the desired length"""
#     return [list(lst) for lst in
#             zip(*zip_longest(*lst_of_lst, fillvalue=fillvalue))]
# import os
# import urllib
#
# # Fetched and truncated from
# # https://www.uniprot.org/uniprot/?query=database%3A%28type%3Aembl+AE017195%29&format=fasta (Aug 01, 2020)
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/fasta_genes.fasta"
# FASTA_FILE = os.path.join(os.getenv("TMP", "/tmp"), "fasta_genes.fasta")
# if not os.path.isfile(FASTA_FILE):
#     urllib.request.urlretrieve(URL, FASTA_FILE)
#
# def fasta_to_2line_fasta(fasta_file: str, fasta_2line_file: str) -> int:
#     """
#     :param fasta_file: Filename of multi-line FASTA file
#     :param fasta_2line_file: Filename of 2-line FASTA file
#     :return: Number of records
#     """
# #
#     with open(fasta_file,'r') as f_read, open(fasta_2line_file,'w') as f_write:
#         output = []
#         cum_line = ''
#         count=0
#         in_seq=False
#         for line in f_read:
#             if line.startswith('>'):
#                 in_seq=True
#                 if cum_line:
#                     f_write.write(cum_line+'\n')
#                     count+=1
#                     cum_line=''
#                     f_write.write(line)
#                     continue
#
#                 if in_seq:
#                     f_write.write(line.strip()+'\n')
#                     count += 1
#                     continue
#             if in_seq:
#                 cum_line+=line.strip()
#         if in_seq:
#             f_write.write(cum_line+'\n')
#         return count


#
# # Pybites Solution without using biopython
# def fasta_to_2line_fasta_2(fasta_file: str, fasta_2line_file: str) -> int:
#     """
#     :param fasta_file: Filename of multi-line FASTA file
#     :param fasta_2line_file: Filename of 2-line FASTA file
#     :return: Number of records
#     """
#     with open(fasta_file, "r") as f_in, open(fasta_2line_file, "w") as f_out:
#         num_sequences = 0
#         for line in f_in.readlines():
#             if line[0] != ">":
#                 if num_sequences > 0:
#                     f_out.write(line.strip())
#             else:
#                 if num_sequences > 0:
#                     f_out.write("\n")
#                 f_out.write(line)
#                 num_sequences += 1
#     return num_sequences
#

#
# if __name__ == "__main__":
#     fasta_to_2line_fasta(FASTA_FILE, f"{FASTA_FILE}_converted.fasta")
#
# import string
# def convert(number: int, base: int = 2) -> str:
#     """Converts an integer into any base between 2 and 36 inclusive
#
#     Args:
#         number (int): Integer to convert
#         base (int, optional): The base to convert the integer to. Defaults to 2.
#
#     Raises:
#         Exception (ValueError): If base is less than 2 or greater than 36
#         TypeError: If number is not an integer
#
#     Returns:
#         str: The returned value as a string
#     """
#     if type(base)!=int or not 1<base<36:
#         raise ValueError
#
#     # Make translation tables:
#     trans_table = {i:str(i) for i in range(10)}
#     trans_table.update({i:val for i, val in enumerate(string.ascii_uppercase, start=10)})
#
#     output=''
#
#     while number>=base:
#         next_round_number=number//base
#         current_digit_number=number%base
#         output=f"{trans_table[current_digit_number]}{output}"
#         number = next_round_number
#     return f"{trans_table[number]}{output}"
#
# l1 = [i for i in range(10)]
# l2 = [i for i in range(10,20)]
# dict(zip(l1,l2))
#
# # Pybite solution.
# from string import ascii_uppercase, digits
#
# number_to_numberletter = dict(zip(range(37), digits + ascii_uppercase))
# def convert(number: int, base: int = 2) -> str:
#     """Converts an integer into any base between 2 and 36 inclusive
#
#     Args:
#         number (int): Integer to convert
#         base (int, optional): The base to convert the integer to. Defaults to 2.
#
#     Raises:
#         Exception (ValueError): If base is less than 2 or greater than 36
#
#     Returns:
#         str: The returned value as a string
#     """
#     if base not in range(2,37):
#         raise ValueError(f'base {base} not supported')
#
#     result = ''
#
#     quotient = number
#
#     while quotient >= base:
#         quotient, remainder = divmod(quotient, base)
#         result = number_to_numberletter[remainder] + result
#
#     return number_to_numberletter[quotient] + result
#
# import os
# from datetime import date, timedelta
# from pathlib import Path
# from typing import Dict, List
# from urllib.request import urlretrieve
# import json
# from collections import OrderedDict
# from dateutil import parser
#
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/exchangerates.json"
# TMP = Path(os.getenv("TMP", "/tmp"))
# RATES_FILE = TMP / "exchangerates.json"
#
# if not RATES_FILE.exists():
#     urlretrieve(URL, RATES_FILE)
#
#
# def get_all_days(start_date: date, end_date: date) -> List[date]:
#     return [start_date + timedelta(days=i) for i in range((end_date-start_date).days + 1)]
#
#
#
# # Need to fix matching dict
# def match_daily_rates(start: date, end: date, daily_rates: dict) -> Dict[date, date]:
#     all_days_list = get_all_days(start,end)
#     match_days = []
#     sorted_dates = sorted([parser.parse(key).date() for key in daily_rates.keys()])
#     for i, day in enumerate(sorted_dates):
#         if day < start:
#             continue
#         break
#     latest_date = sorted_dates[i-1]
#     for day in all_days_list:
#         if day.strftime('%Y-%m-%d') in daily_rates:
#             match_days.append(day)
#             latest_date = day
#         else:
#             match_days.append(latest_date)
#     return dict(zip(all_days_list,match_days))
#
#
# def exchange_rates(
#     start_date: str = "2020-01-01", end_date: str = "2020-09-01"
# ) -> Dict[date, dict]:
#     start = parser.parse(start_date).date()
#     end = parser.parse(end_date).date()
#     if start < date(2019, 1, 2) or end > date(2020, 9, 1):
#         raise ValueError("Invalid date range")
#     with open(RATES_FILE, 'r') as f_read:
#         dates_json = json.load(f_read)
#     daily_rates = dates_json['rates']
#
#     matching_dict = match_daily_rates(start,end, daily_rates )
#     result = OrderedDict()
#     for key, val in matching_dict.items():
#         result[key] = {"Base Date":val,
#                        "USD":daily_rates[val.strftime('%Y-%m-%d')]['USD'],
#                        "GBP": daily_rates[val.strftime('%Y-%m-%d')]['GBP'],
#                        }
#     return result
#
# '2019-01-02'in daily_rates
#
# daily_rates = dates_json['rates']
#
#
# start = date(2020, 1, 15)
# end = date(2020, 1, 20)
# with open(RATES_FILE, 'r') as f_read:
#     dates_json = json.load(f_read)
#
# import pprint
# pprint.pprint(dates_json)
#     pass
#
# daily_rates = dates_json['rates']
#
#
# start = date(2020, 1, 15)
# end = date(2020, 1, 20)
#
# import json
# import os
# from datetime import date, timedelta
# from pathlib import Path
# from typing import Dict, List
# from urllib.request import urlopen, urlretrieve
#
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/exchangerates.json"
# TMP = Path(os.getenv("TMP", "/tmp"))
# RATES_FILE = TMP / "exchangerates.json"
#
# if not RATES_FILE.exists():
#     urlretrieve(URL, RATES_FILE)
#
#
# def get_all_days(start_date: date, end_date: date) -> List[date]:
#     delta = end_date - start_date
#     return sorted(start_date + timedelta(days=n) for n in range(delta.days + 1))
#
#
# def match_daily_rates(start: date, end: date, daily_rates: dict) -> Dict[date, date]:
#
#     all_days = get_all_days(start, end)
#     known_days = [date.fromisoformat(day) for day in daily_rates.keys()]
#     unknown_days = sorted(set(all_days) - set(known_days))
#
#     matching = {}
#     for unknown_day in unknown_days:
#         previous_days = [day for day in known_days if day < unknown_day]
#
#         if not previous_days:
#             continue
#
#         closest_previous = min(previous_days, key=lambda x: abs(unknown_day - x))
#         matching[unknown_day] = closest_previous
#     return matching
#
#
# def exchange_rates(
#     start_date: str = "2020-01-01", end_date: str = "2020-09-01"
# ) -> Dict[date, dict]:
#
#     data = json.loads(RATES_FILE.read_text())
#     start, end = date.fromisoformat(start_date), date.fromisoformat(end_date)
#
#     data_start = date.fromisoformat(data["start_at"])
#     data_end = date.fromisoformat(data["end_at"])
#     if start < data_start or end > data_end:
#         raise ValueError("Start or end date not in data range")
#
#     daily_rates = data["rates"]
#     matching = match_daily_rates(start, end, daily_rates)
#
#     complete_rates = {}
#     for day in get_all_days(start, end):
#
#         day_key = day.strftime("%Y-%m-%d")
#         try:
#             complete_rates[day] = daily_rates[day_key]
#             complete_rates[day]["Base Date"] = day
#         except KeyError:
#             matching_day = matching.get(day, None)
#             if not matching_day:
#                 continue
#
#             matching_day_key = matching_day.strftime("%Y-%m-%d")
#             complete_rates[day] = daily_rates[matching_day_key]
#             complete_rates[day]["Base Date"] = matching_day
#
#     return complete_rates
#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# import json
# import re
#
# filename = "my_code.json"
# url = "https://bites-data.s3.us-east-2.amazonaws.com/{filename}"
# tmp = Path(os.getenv("TMP", "/tmp"))
# json_input_file = tmp / filename
#
# if not json_input_file.exists():
#     urlretrieve(url.format(filename=filename), json_input_file)
#
#
# def get_json_data():
#     with open(json_input_file) as file_in:
#         return json.load(file_in)
#
#
# json_data = get_json_data()
#
#
# def get_passing_code(json_data=json_data):
#     """Get all passing code and write the code for each bite to individual files.
#        Output file names should be the bite name and number with a .py extension,
#        but not including the description.  For example, if the bite name is
#        'Bite 124. Marvel data analysis' the output file name should be Bite124.py.
#        Remove any/all spaces from the file name.
#        Write to /tmp (tmp variable).
#     """
#
#     bite_list=json_data['bites']
#     for bite in bite_list:
#         raw_name = bite['bite']
#         pattern = r'Bite \d+'
#         re.search(pattern,raw_name).group()
#         file_name = f"{re.search(pattern,raw_name).group()}.py".replace(" ",'')
#         with open(tmp / file_name,'w') as f_write:
#             f_write.write(bite.get('passing_code'))

#
# from typing import Tuple
# from collections import Counter
#
# def max_letter_word(text: str) -> Tuple[str, str, int]:
#     """
#     Find the word in text with the most repeated letters. If more than one word
#     has the highest number of repeated letters choose the first one. Return a
#     tuple of the word, the (first) repeated letter and the count of that letter
#     in the word.
#     >>> max_letter_word('I have just returned from a visit...')
#     ('returned', 'r', 2)
#     >>> max_letter_word('$5000 !!')
#     ('', '', 0)
#     """
#     if type(text) != str:
#         raise ValueError
#     # filter on the word key level
#     filter_chars = '0123456789!"#$%&()*+,./:;<=>?@[\\]^_`{|}~\n'
#     for char in text:
#         if char in filter_chars:
#             text = text.replace(char,'')
#             continue
#         if ord(char)>=128515: # remove emoji
#             text = text.replace(char, '')
#             continue
#         if 171<=ord(char)<=191:
#             text = text.replace(char, '')
#             continue
#     word_list = text.split()
#     # Break out each word and go through the letters
#     word_dict = {}
#     letter_filter = '-'
#     for word in word_list:
#         keeper = []
#         no_trail_word = word.strip("'")
#         for letter in no_trail_word.casefold():
#             # letter filter step
#             if letter in letter_filter:
#                 continue
#             keeper.append(letter)
#         if Counter(keeper).most_common():
#             word_dict[no_trail_word]=Counter(keeper).most_common()[0]
#     if not word_dict:
#         return '', '', 0
#     most_common_word=list(sorted(word_dict.items(),key=lambda x: x[1][1], reverse=True))[0]
#     return most_common_word[0],most_common_word[1][0],most_common_word[1][1]
#
# # Pybite solution
# from typing import Tuple
# from collections import Counter
# import re
#
# def trim(word: str) -> str:
#     """
#     Return the string without surrounding punctuation, symbols or digits
#     >>> trim("¿5000?  ")
#     ''
#     >>> trim("")
#     ''
#     >>> trim("Zig-zag!")
#     'Zig-zag'
#     """
#     return re.match(r'[\W\d_]*(.*?)[\W\d_]*$', word).group(1)
#
#
# def match_string(word: str) -> str:
#     """
#     Return the cleaned up version of word:
#       - Remove all non-letter characters
#       - Casefold the characters for comparison
#     >>> match_string("They're")
#     'theyre'
#     """
#     return ''.join(ch.casefold() for ch in word if ch.isalpha())
#
#
# def max_letter_word(text: str) -> Tuple[str, str, int]:
#     """
#     Find the word in text with the most repeated letters. If more than one word
#     has the highest number of repeated letters choose the first one. Return a
#     tuple of the word, the (first) repeated letter and the count of that letter
#     in the word.
#     >>> max_letter_word('I have just returned from a visit...')
#     ('returned', 'r', 2)
#     >>> max_letter_word('$5000 !!')
#     ('', '', 0)
#     """
#     try:
#         cleaned_words = [trim(word) for word in text.split()]
#     except AttributeError:
#         raise ValueError(
#             f"expected text to be str, got {type(text)}") from None
#     # Build a list of (word, max_letter, max_count) tuples,
#     counters = []
#     for word in cleaned_words:
#         if not word:
#             continue
#         letter, count = Counter(match_string(word)).most_common(1)[0]
#         counters.append((word, letter, count))
#     if not counters:
#         return ('', '', 0)
#     return max(counters, key=lambda item: item[2])

#
# from typing import List
#
#
# def split_once(text: str, separators: str = None) -> List[str]:
#     if not text:
#         return ['']
#     if not separators:
#         separators='\r\n\t\v\f '
#     return_list = []
#     begin_index = 0
#     for i, letter in enumerate(text):
#         if not separators:
#             return_list.append(text[begin_index:])
#             begin_index=len(text)
#             break
#         if letter in separators:
#             substring = text[begin_index:i]
#             return_list.append(substring)
#             begin_index = i+1
#             separators = separators.replace(letter,'')
#     if begin_index != len(text):
#         return_list.append(text[begin_index:])
#
#     return return_list

# idea:
# """
# create a list of separatort
# enumerate through the text by letter
#     if the letter is in the list,
#         split out the string, and remove the separator from the list
#
#
# """

# from string import whitespace
# from typing import List
#
# def split_once(text: str, separators: str = None) -> List[str]:
#     result, buffer = [], []
#     separators = set(separators or whitespace)
#
#     for character in text:
#         try:
#             separators.remove(character)
#         except KeyError:
#             buffer.append(character)
#         else:
#             result.append(''.join(buffer))
#             buffer.clear()
#
#     result.append(''.join(buffer))
#     return result
#
# from Bio.Seq import Seq
#
#
# def translate_cds(cds: str, translation_table: str) -> str:
#     """
#     :param cds: str: DNA coding sequence (CDS)
#     :param translation_table: str: translation table as defined in Bio.Seq.Seq.CodonTable.ambiguous_generic_by_name
#     :return: str: Protein sequence
#     """
#     cds = cds.upper()
#     for char in cds:
#         if char not in 'ATCGR':
#             cds =cds.replace(char,'')
#
#     return str(Seq(cds).translate(table=translation_table, cds=True))


#
# import sqlite3
# from enum import Enum
# from typing import Any, Dict, List, Optional, Tuple, Union
#
#
# class SQLiteType(Enum):
#     """Enum matching SQLite data types to corresponding Python types.
#
#     Supported SQLite types:
#         https://docs.python.org/3/library/sqlite3.html#sqlite-and-python-types.
#
#     This Enum is uses in the definition of a table schema to define
#         the allowed data type of a column.
#
#     Example: SQLiteType.INTEGER is the ENUM,
#         SQLiteType.INTEGER.name is "INTEGER",
#         SQLiteType.INTEGER.value is int.
#     """
#
#     NULL = None
#     INTEGER = int
#     REAL = float
#     TEXT = str
#     BLOB = bytes
#
#
# class SchemaError(Exception):
#     """Base Schema error class if a table schema is not respected."""
#
#     pass
#
#
# class DB:
#     """SQLite Database class.
#
#     Supports all major CRUD operations.
#     This DB operates in-memory only by default.
#
#     Attributes:
#         location (str): The location of the database.
#             Either a .db file or the special :memory: value for an
#             in-memory database connection.
#         connection (sqlite3.Connection): Connection object used to interact with
#             the SQLite database.
#         cursor (sqlite3.Cursor): Cursor object used to send SQL statements
#             to a SQLite database.
#         table_schemas (dict): The table schemas of the database.
#             The key is the table name and the value is a list of pairs of
#             column name and column type.
#     """
#
#     def __init__(self, location: Optional[str] = ":memory:"):
#         raise NotImplementedError("You have to implement this method first.")
#
#     def __enter__(self):
#         self.connection = sqlite3.connect(self.location)
#         self.cursor = self.connection.cursor()
#
#         return self
#
#     def __exit__(self, exc_type, exc_value, traceback):
#         self.connection.close()
#
#     def create(
#             self, table: str, schema: List[Tuple[str, SQLiteType]], primary_key: str
#     ):
#         """Creates a new table.
#
#         Makes use of the SQLiteType enum class.
#         Updates the table_schemas attribute.
#
#         You can declare any column of the schema to serve as the primary key by adding
#             'primary key' after the column name in the SQL statement.
#
#         If the primary key is not part of the schema,
#             a SchemaError should be raised with the message:
#             "The provided primary key must be part of the schema."
#
#         Args:
#             table (str): The table's name.
#             schema (list): A list of columns and their SQLite data types.
#                 Example: [("make", SQLiteType.TEXT), ("year", SQLiteType.INTEGER)].
#             primary_key (str): The primary key column of the provided schema.
#
#         Raises:
#             SchemaError: If the given primary key is not part of the schema.
#         """
#         raise NotImplementedError("You have to implement this method first.")
#
#     def delete(self, table: str, target: Tuple[str, Any]):
#         """Deletes rows from the table.
#
#         Args:
#             table (str): The table's name.
#             target (tuple): What to delete from the table. The tuple consists
#                 of the column name and the actual value. For example, if you
#                 wanted to remove the row(s) with the year 1999, you would pass it
#                 ("year", 1999). Only supports "=" operator in this bite.
#         """
#         raise NotImplementedError("You have to implement this method first.")
#
#     def insert(self, table: str, values: List[Tuple]):
#         """Inserts one or multiple new records into the database.
#
#         Before inserting a value, you should make sure
#             that the schema for the table is respected.
#
#         If there are more or less values than columns,
#             a SchemaError should be raised with the message:
#             "Table <table-name> expects items with <table-columns-count> values."
#
#         If the type of a value does not respect the type of the column,
#             a SchemaError should be raised with the message:
#             "Column <column-name> expects values of type <column-type>."
#
#         To add several values with a single command, you might want to look into
#             [executemany](https://docs.python.org/2/library/sqlite3.html#sqlite3.Cursor.executemany)
#
#         Args:
#             table (str): The table's name.
#             values (list): A list of values to insert.
#                 Values must respect the table schema.
#                 The tuple consists of the values for each column in the table.
#                 Example: [("VW", 2001), ("Tesla", 2020)]
#
#         Raises:
#             SchemaError: If a value does not respect the table schema or
#                 if there are more values than columns for the given table.
#         """
#         raise NotImplementedError("You have to implement this method first.")
#
#     def select(
#             self,
#             table: str,
#             columns: Optional[List[str]] = None,
#             target: Optional[Tuple[str, Optional[str], Any]] = None,
#     ) -> List[Tuple]:
#         """Selects records from the database.
#
#         If there are no columns given, select all available columns as default.
#
#         If a target is given, but no operator (length of target < 3), assume equality check.
#
#         Args:
#             table (str): The table's name.
#             columns (list, optional): List of the column names that you want to retrieve.
#                 Defaults to None.
#             target (tuple, optional): If you want to narrow down the records returned,
#                 you can specify the column name, the operator and a value to look for.
#                 Defaults to None. Example: ("year", 1999) <-> ("year", "=", 1999).
#
#         Returns:
#             list: The output returned from the sql command
#         """
#         raise NotImplementedError("You have to implement this method first.")
#
#     def update(self, table: str, new_value: Tuple[str, Any], target: Tuple[str, Any]):
#         """Update a record in the database.
#
#         Args:
#             table (str): The table's name.
#             new_value (tuple): The new value that you want to enter. For example,
#                 if you wanted to change "year" to 2001 you would pass it ("year", 2001).
#             target (tuple): The row/record to modify. Example ("year", 1991)
#         """
#         raise NotImplementedError("You have to implement this method first.")
#
#     @property
#     def num_transactions(self) -> int:
#         """The total number of changes since the database connection was opened.
#
#         Returns:
#             int: Returns the total number of database rows that have been modified.
#         """
#         raise NotImplementedError("You have to implement this method first.")
# import copy
#
#
# items = [{'id': 1, 'name': 'laptop', 'value': 1000},
#          {'id': 2, 'name': 'chair', 'value': 300},
#          {'id': 3, 'name': 'book', 'value': 20}]
# b = copy.deepcopy(items)
# # a = items[:]
#
# def duplicate_items(items):
#     return copy.deepcopy(items)
#
# import xml.etree.ElementTree as ET
#
# # from OMDB
# xmlstring = '''<?xml version="1.0" encoding="UTF-8"?>
# <root response="True">
#   <movie title="The Prestige" year="2006" rated="PG-13" released="20 Oct 2006" runtime="130 min" genre="Drama, Mystery, Sci-Fi" director="Christopher Nolan" />
#   <movie title="The Dark Knight" year="2008" rated="PG-13" released="18 Jul 2008" runtime="152 min" genre="Action, Crime, Drama" director="Christopher Nolan" />
#   <movie title="The Dark Knight Rises" year="2012" rated="PG-13" released="20 Jul 2012" runtime="164 min" genre="Action, Thriller" director="Christopher Nolan" />
#   <movie title="Dunkirk" year="2017" rated="PG-13" released="21 Jul 2017" runtime="106 min" genre="Action, Drama, History" director="Christopher Nolan" />
#   <movie title="Interstellar" year="2014" rated="PG-13" released="07 Nov 2014" runtime="169 min" genre="Adventure, Drama, Sci-Fi" director="Christopher Nolan"/>
# </root>'''  # noqa E501
# #
# #
#
#
# def get_tree():
#     """You probably want to use ET.fromstring"""
#     return ET.fromstring(xmlstring)
#
#
#
#
# def get_movies():
#     """Call get_tree and retrieve all movie titles, return a list or generator"""
#     movies = []
#     root = ET.fromstring(xmlstring)
#     for child in root:
#         movies.append(child.attrib['title'])
#     return movies
#
#
#
# def get_movie_longest_runtime():
#     """Call get_tree again and return the movie title for the movie with the longest
#        runtime in minutes, for latter consider adding a _get_runtime helper"""
#     runtimes = {}
#     root = ET.fromstring(xmlstring)
#     for runtime in root:
#         runtimes[runtime.attrib['title']] = int(runtime.attrib['runtime'].split()[0])
#     max_key = max(runtimes, key=runtimes.get)
#     return max_key
#     # runtimes = [int(runtime.attrib['runtime'].split()[0]) for runtime in root ]
#
#
# #
# # my_dict = {'a': 100, 'b': 20, 'c': 50, 'd': 100, 'e': 80}
# #
# # my_dict.items()
# # max_item = max(my_dict.items(), key=lambda item: item[1])
#

#
# from collections import deque
#
# def my_queue(n=5):
#
#
#
# if __name__ == '__main__':
#     mq = my_queue()
#     for i in range(10):
#         mq.append(i)
#         print((i, list(mq)))
#
#     """Queue size does not go beyond n int, this outputs:
#     (0, [0])
#     (1, [0, 1])
#     (2, [0, 1, 2])
#     (3, [0, 1, 2, 3])
#     (4, [0, 1, 2, 3, 4])
#     (5, [1, 2, 3, 4, 5])
#     (6, [2, 3, 4, 5, 6])
#     (7, [3, 4, 5, 6, 7])
#     (8, [4, 5, 6, 7, 8])
#     (9, [5, 6, 7, 8, 9])
#     """
#
# import sqlite3
# from enum import Enum
# from typing import Any, Dict, List, Optional, Tuple, Union
#
#
# class SQLiteType(Enum):
#     """Enum matching SQLite data types to corresponding Python types.
#
#     Supported SQLite types:
#         https://docs.python.org/3/library/sqlite3.html#sqlite-and-python-types.
#
#     This Enum is uses in the definition of a table schema to define
#         the allowed data type of a column.
#
#     Example: SQLiteType.INTEGER is the ENUM,
#         SQLiteType.INTEGER.name is "INTEGER",
#         SQLiteType.INTEGER.value is int.
#     """
#
#     NULL = None
#     INTEGER = int
#     REAL = float
#     TEXT = str
#     BLOB = bytes
#
#
# class SchemaError(Exception):
#     """Base Schema error class if a table schema is not respected."""
#
#     pass
#
#
# class DB:
#     """SQLite Database class.
#
#     Supports all major CRUD operations.
#     This DB operates in-memory only by default.
#
#     Attributes:
#         location (str): The location of the database.
#             Either a .db file or the special :memory: value for an
#             in-memory database connection.
#         connection (sqlite3.Connection): Connection object used to interact with
#             the SQLite database.
#         cursor (sqlite3.Cursor): Cursor object used to send SQL statements
#             to a SQLite database.
#         table_schemas (dict): The table schemas of the database.
#             The key is the table name and the value is a list of pairs of
#             column name and column type.
#     """
#
#     def __init__(self, location: Optional[str] = ":memory:"):
#         self.location = location
#         self.connection = None
#         self.cursor = None
#         self.table_schemas = {}
#         self._num_transactions = 0
#
#
#
#     def __enter__(self):
#         self.connection = sqlite3.connect(self.location)
#         self.cursor = self.connection.cursor()
#
#         return self
#
#     def __exit__(self, exc_type, exc_value, traceback):
#         self.connection.close()
#
#     def _make_create_table_statement(self,table:str, schema: List[Tuple[str, SQLiteType]], primary_key: str):
#         body_statement = ', '.join([f"{col_name} {data_type.name} PRIMARY KEY" if primary_key==col_name else f"{col_name} {data_type.name}" for col_name, data_type in schema])
#
#         full_statement = f"""
#             CREATE TABLE IF NOT EXISTS {table} (
#                  {body_statement}
#                )
#         """
#         print(full_statement)
#         return full_statement
#
#
#     def _make_insert_table_statement(self,table:str, schema: List[Tuple[str, SQLiteType]], primary_key: str):
#
#         body_statement = ', '.join([f"{col_name} {data_type.name}" for col_name, data_type in schema])
#
#         full_statement = f"""
#             CREATE TABLE IF NOT EXISTS {table} (
#                  {body_statement}
#                )
#         """
#         print(full_statement)
#         return full_statement
#
#     def _execute_sql_commit(self,statement):
#         print(statement)
#         self.cursor.execute(statement)
#         self.connection.commit()
#
#     def create(
#             self, table: str, schema: List[Tuple[str, SQLiteType]], primary_key: str
#     ):
#         """Creates a new table.
#
#         Makes use of the SQLiteType enum class.
#         Updates the table_schemas attribute.
#
#         You can declare any column of the schema to serve as the primary key by adding
#             'primary key' after the column name in the SQL statement.
#
#         If the primary key is not part of the schema,
#             a SchemaError should be raised with the message:
#             "The provided primary key must be part of the schema."
#
#         Args:
#             table (str): The table's name.
#             schema (list): A list of columns and their SQLite data types.
#                 Example: [("make", SQLiteType.TEXT), ("year", SQLiteType.INTEGER)].
#             primary_key (str): The primary key column of the provided schema.
#
#         Raises:
#             SchemaError: If the given primary key is not part of the schema.
#         """
#         # Check if primary key is in the schema
#         if primary_key not in [column_name for column_name, data_type in schema]:
#             raise SchemaError("The provided primary key must be part of the schema.")
#
#         # Check if the table name already exists in the schema
#         if table in self.table_schemas:
#             raise sqlite3.OperationalError(f"table {table} already exists")
#
#         # Add schema to the dict
#         self.table_schemas[table] = schema
#
#         # Creates the actual SQLite Table
#         statement =self._make_create_table_statement(table, schema, primary_key)
#         self._execute_sql_commit(statement)
#
#     def delete(self, table: str, target: Tuple[str, Any]):
#         """Deletes rows from the table.
#
#         Args:
#             table (str): The table's name.
#             target (tuple): What to delete from the table. The tuple consists
#                 of the column name and the actual value. For example, if you
#                 wanted to remove the row(s) with the year 1999, you would pass it
#                 ("year", 1999). Only supports "=" operator in this bite.
#         """
#
#         where_clause = self._make_where_clause(target)
#         print(f"Where clause: {where_clause}")
#         delete_statement = f"Delete from {table} {where_clause}"
#         print(delete_statement)
#         self.cursor.execute(delete_statement)
#         return self.cursor.fetchall()
#
#
#     def insert(self, table: str, values: List[Tuple]):
#         """Inserts one or multiple new records into the database.
#
#         Before inserting a value, you should make sure
#             that the schema for the table is respected.
#
#         If there are more or less values than columns,
#             a SchemaError should be raised with the message:
#             "Table <table-name> expects items with <table-columns-count> values."
#
#         If the type of a value does not respect the type of the column,
#             a SchemaError should be raised with the message:
#             "Column <column-name> expects values of type <column-type>."
#
#         To add several values with a single command, you might want to look into
#             [executemany](https://docs.python.org/2/library/sqlite3.html#sqlite3.Cursor.executemany)
#
#         Args:
#             table (str): The table's name.
#             values (list): A list of values to insert.
#                 Values must respect the table schema.
#                 The tuple consists of the values for each column in the table.
#                 Example: [("VW", 2001), ("Tesla", 2020)]
#
#         Raises:
#             SchemaError: If a value does not respect the table schema or
#                 if there are more values than columns for the given table.
#         """
#
#         schema = self.table_schemas[table]
#         expected_arg_numbers = len(schema)
#         col_names = [col for col, data_type in schema]
#
#         if any([True for val in values if len(val) != expected_arg_numbers]):
#             raise SchemaError(f"Table {table} expects items with {expected_arg_numbers} values.")
#
#         # Check data types matches for each row
#         for row in values:
#             for (col, data_type), data in zip(schema,row):
#                 if data_type.value!=type(data):
#                     raise SchemaError(f"Column {col} expects values of type {str(data_type.value.__name__)}.")
#         question_mark_str = ', '.join(["?" for _ in col_names])
#         sql_statement = f"Insert into {table}({", ".join(col_names)})  values ({question_mark_str})"
#         self.cursor.executemany(sql_statement, values)
#         self.num_transactions += len(values)
#
#     def _make_where_clause(self, target):
#         if target is None:
#             return ''
#         if len(target)==2:
#             operator = '='
#             val = target[1]
#         else:
#             operator = target[1]
#             val = target[2]
#
#         if type(val).__name__=='str':
#             val = f"'{val}'"
#         return f" Where {target[0]} {operator} {val}"
#
#     def select(
#             self,
#             table: str,
#             columns: Optional[List[str]] = None,
#             target: Optional[Tuple[str, Optional[str], Any]] = None,
#     ) -> List[Tuple]:
#         """Selects records from the database.
#
#         If there are no columns given, select all available columns as default.
#
#         If a target is given, but no operator (length of target < 3), assume equality check.
#
#         Args:
#             table (str): The table's name.
#             columns (list, optional): List of the column names that you want to retrieve.
#                 Defaults to None.
#             target (tuple, optional): If you want to narrow down the records returned,
#                 you can specify the column name, the operator and a value to look for.
#                 Defaults to None. Example: ("year", 1999) <-> ("year", "=", 1999).
#
#         Returns:
#             list: The output returned from the sql command
#         """
#
#         col_name = ','.join([col for col in columns]) if columns else '*'
#         where_clause = self._make_where_clause(target)
#         select_statement = f"Select {col_name} from {table} {where_clause}"
#         self.cursor.execute(select_statement)
#         return self.cursor.fetchall()
#
#
#     def update(self, table: str, new_value: Tuple[str, Any], target: Tuple[str, Any]):
#         """Update a record in the database.
#
#         Args:
#             table (str): The table's name.
#             new_value (tuple): The new value that you want to enter. For example,
#                 if you wanted to change "year" to 2001 you would pass it ("year", 2001).
#             target (tuple): The row/record to modify. Example ("year", 1991)
#         """
#         result = self.select(table, columns=None, target=target)
#         self.num_transactions += len(result)
#         where_clause = self._make_where_clause(target)
#         print(f"Where clause: {where_clause}")
#         if type(new_value[1]).__name__ == 'str':
#             val = f"'{new_value[1]}'"
#         else:
#             val = new_value[1]
#         update_statement = (f"""Update {table}
#                                 Set {new_value[0]} = {val}
#                               {where_clause}""")
#         print(update_statement)
#         self.cursor.execute(update_statement)
#
#
#     @property
#     def num_transactions(self) -> int:
#         """The total number of changes since the database connection was opened.
#
#         Returns:
#             int: Returns the total number of database rows that have been modified.
#         """
#         return self._num_transactions
#
#     @num_transactions.setter
#     def num_transactions(self, value):
#         """The total number of changes since the database connection was opened.
#
#         Returns:
#             int: Returns the total number of database rows that have been modified.
#         """
#         self._num_transactions = value
#
# import math
# def calc_median_from_dict(d: dict) -> float:
#     """
#     :param d: dict of numbers and their occurrences
#     :return: float: median
#     Example:
#     {1: 2, 3: 1, 4: 2} -> [1, 1, 3, 4, 4] --> 3 is median
#     """
#     total_number_of_items = sum(d.values())
#     first_index, second_index = find_index_of_mid_two_nums(total_number_of_items)
#     # Isolate the middle two numbers
#
#     # Find the value of the nth value in the list
#     # sort the keys by
#     first_val = find_nth_value_from_dict(d, first_index)
#     second_val = find_nth_value_from_dict(d, second_index)
#     median = (first_val + second_val) / 2
#     return median
#
#
#     # Find the mid points.
# def find_index_of_mid_two_nums(total_number_of_items)-> tuple:
#         mid_point = total_number_of_items/2
#         if total_number_of_items%2 == 0: #even
#                 first_item = int(mid_point)
#                 second_item = first_item + 1
#
#         else: # odd
#                 first_item = math.ceil(mid_point)
#                 second_item = first_item
#         return first_item, second_item
#
# def make_intervals(slots):
#         beginning = 1
#         intervals = []
#         for slot in slots:
#                 intervals.append((beginning, beginning + slot - 1))
#                 beginning = beginning + slot
#         return intervals
#
#
# def find_nth_value_from_dict(my_dict, target) -> int | None:
#     ordered_keys = sorted(my_dict.keys())
#     ordered_slots = list([my_dict[i] for i in ordered_keys])
#
#     for key, current_range in zip(ordered_keys, make_intervals(ordered_slots)):
#         if current_range[1] >= target >= current_range[0]:
#             return key
#
#     return None
#
#


#
# from sqlmodel import Field, SQLModel, create_engine
#
# class Workout(SQLModel, table=True):
#     """Define id (primary key) and name fields."""
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
#
# class Exercise(SQLModel, table=True):
#     """Define id (primary key) and name fields."""
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)  # Create engine using sqlite_url
#
#
# def create_tables() -> None:
#     """Create all tables in the database."""
#     SQLModel.metadata.create_all(engine)
#
# from sqlmodel import Field, SQLModel, create_engine, Session
#
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def add_workout(name: str) -> Workout:
#     """Create a workout, save it to the database, and return it with its id."""
#     workout = Workout(name=name)
#     with Session(engine) as session:
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#     return workout
#
# def add_exercise(name: str) -> Exercise:
#     """Create an exercise, save it to the database, and return it with its id."""
#     excercise = Exercise(name=name)
#     with Session(engine) as session:
#         session.add(excercise)
#         session.commit()
#         session.refresh(excercise)
#     return excercise

#
# from sqlmodel import Field, SQLModel, create_engine, select, Session
#
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def get_workout(workout_id: int) -> Workout | None:
#     """Fetch a workout by its primary key."""
#
#     with Session(engine) as session:
#         statement =  select(Workout).where(Workout.id==workout_id)
#         results = session.exec(statement)
#         return results.first()
#
#
# def list_workouts() -> list[Workout]:
#     """Return all workouts ordered by id."""
#     with Session(engine) as session:
#         statement = select(Workout).order_by(Workout.id)
#         results = session.exec(statement)
#         return results.fetchall()
#
#
# def find_exercise_by_name(name: str) -> Exercise | None:
#     """Find an exercise by exact name match."""
#     with Session(engine) as session:
#         statement = select(Exercise).where(Exercise.name == name)
#         results = session.exec(statement)
#         return results.first()
#
#
# def list_exercises() -> list[Exercise]:
#     """Return all exercises ordered by name."""
#     with Session(engine) as session:
#         statement = select(Exercise).order_by(Exercise.name)
#         results = session.exec(statement)
#         return results.fetchall()
#
# from sqlmodel import Field, SQLModel, create_engine, Session, select
#
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def update_workout(workout_id: int, new_name: str) -> Workout | None:
#     """Update a workout's name. Return None if not found."""
#     with Session(engine) as session:
#         statement = select(Workout).where(Workout.id == workout_id)
#         results = session.exec(statement)
#
#         workout = results.one_or_none()
#         if not workout:
#             return None
#         workout.name = new_name
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#         return workout
#
#
# def delete_workout(workout_id: int) -> bool:
#     """Delete a workout. Return False if not found."""
#     with Session(engine) as session:
#         statement = select(Workout).where(Workout.id == workout_id)
#         results = session.exec(statement)
#
#         workout = results.one_or_none()
#         if not workout:
#             return False
#         session.delete(workout)
#         session.commit()
#         return True
#
#
# def update_exercise(exercise_id: int, new_name: str) -> Exercise | None:
#     """Update an exercise's name. Return None if not found."""
#     with Session(engine) as session:
#         statement = select(Exercise).where(Exercise.id == exercise_id)
#         results = session.exec(statement)
#         exercise = results.one_or_none()
#         if not exercise:
#             return None
#         exercise.name = new_name
#         session.add(exercise)
#         session.commit()
#         session.refresh(exercise)
#         return exercise
#
#
# def delete_exercise(exercise_id: int) -> bool:
#     """Delete an exercise. Return False if not found."""
#     with Session(engine) as session:
#         statement = select(Exercise).where(Exercise.id == exercise_id)
#         results = session.exec(statement)
#
#         exercise = results.one_or_none()
#         if not exercise:
#             return False
#         session.delete(exercise)
#         session.commit()
#         return True
#
# from sqlmodel import Field, SQLModel, create_engine, Relationship, Session, select
# from datetime import date
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     # Add log_entries relationship
#     log_entries : list["LogEntry"] = Relationship(back_populates="workout")
#
#
# class LogEntry(SQLModel, table=True):
#     """
#     Fields needed: workout_id (foreign key), set_number, weight, reps, date_recorded.
#     Also add a relationship back to Workout.
#     """
#
#     id: int | None = Field(default=None, primary_key=True)
#     workout_id : int | None = Field(default=None, foreign_key="workout.id")
#     set_number : int
#     weight : float
#     reps: int
#     date_recorded : date | None = Field(default=date.today())
#     workout: Workout | None = Relationship(back_populates="log_entries")
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
# def get_workout(workout_id: int) -> Workout | None:
#     """Fetch a workout by its primary key."""
#     with Session(engine) as session:
#         statement =  select(Workout).where(Workout.id==workout_id)
#         results = session.exec(statement)
#         return results.one_or_none()
#
# def add_log_entry(workout_id: int, set_number: int, weight: int, reps: int) -> LogEntry:
#     """Create a log entry for a workout. Raise ValueError if workout doesn't exist."""
#     workout = get_workout(workout_id)
#     if workout is None:
#         raise ValueError("does not exist")
#
#     with Session(engine) as session:
#         log_entry = LogEntry(workout_id=workout_id, set_number=set_number, weight=weight, reps=reps, workout=workout )
#         session.add(log_entry)
#         workout.log_entries.append(log_entry)
#         session.commit()
#         session.refresh(log_entry)
#         return log_entry
#
# def get_log_entries(workout_id: int) -> list[LogEntry]:
#     """Get all log entries for a workout, ordered by set_number."""
#
#     with Session(engine) as session:
#         statement =  select(Workout).where(Workout.id==workout_id)
#         results = session.exec(statement)
#         workout = results.one_or_none()
#         if workout is None:
#             raise ValueError("does not exist")
#         entry_list =workout.log_entries
#     return sorted(entry_list, key=lambda item: item.set_number)

# from __future__ import annotations
# import string
#
# EOL_PUNCTUATION = ".!?"
#
#
# class Document:
#     def __init__(self) -> None:
#         # it is up to you how to implement this method
#         # feel free to alter this method and its parameters to your liking
#         # make a list of strings
#         self.lines: list[str] = []
#
#
#     def add_line(self, line: str, index: int = None) -> Document:
#         """Add a new line to the document.
#
#         Args:
#             line (str): The line,
#                 expected to end with some kind of punctuation.
#             index (int, optional): The place where to add the line into the document.
#                 If None, the line is added at the end. Defaults to None.
#
#         Returns:
#             Document: The changed document with the new line.
#         """
#         if index is None:
#             self.lines.append(line)
#         else:
#             self.lines.insert(index,line)
#
#         return self
#
#     def swap_lines(self, index_one: int, index_two: int) -> Document:
#         """Swap two lines.
#
#         Args:
#             index_one (int): The first line.
#             index_two (int): The second line.
#
#         Returns:
#             Document: The changed document with the swapped lines.
#         """
#         self.lines[index_one] , self.lines[index_two] =  self.lines[index_two],  self.lines[index_one]
#         return self
#
#     def merge_lines(self, indices: list) -> Document:
#         """Merge several lines into a single line.
#
#         If indices are not in a row, the merged line is added at the first index.
#
#         Args:
#             indices (list): The lines to be merged.
#
#         Returns:
#             Document: The changed document with the merged lines.
#         """
#         # Get all the lines from the list
#         indices = sorted(indices)
#         # Merge the lines
#         new_line = ' '.join([self.lines[index] for index in indices])
#
#         # Set new line
#         self.lines[indices[0]]=new_line
#
#         # take out the other lines (Keep in mind that the other lines need to be decremented by 1 each time)
#         reverse_indices = reversed(indices[1:])
#         for i in reverse_indices:
#             del self.lines[i]
#         return self
#
#     def add_punctuation(self, punctuation: str, index: int) -> Document:
#         """Add punctuation to the end of a sentence.
#
#         Overwrites existing punctuation.
#
#         Args:
#             punctuation (str): The punctuation. One of EOL_PUNCTUATION.
#             index (int): The line to change.
#
#         Returns:
#             Document: The document with the changed line.
#         """
#         current_line = self.lines[index]
#         if len(current_line)>1:
#             if current_line[-1] in EOL_PUNCTUATION:
#                 new_line = current_line[:-1] + punctuation
#             else:
#                 new_line = current_line + punctuation
#         else:
#             new_line=punctuation
#
#         self.lines[index]=new_line
#         return self
#
#
#
#     def word_count(self) -> int:
#         """Return the total number of words in the document."""
#
#         def _remove_punctuation(line: str) -> str:
#             """Remove punctuation from a line."""
#             # you can use this function as helper method for
#             # Document.word_count() and Document.words
#             # or you can totally ignore it
#             return ''.join([char for char in line if char not in EOL_PUNCTUATION])
#
#         def _word_helper(sentence:str):
#             clean_list =[word for word in _remove_punctuation(sentence).split(' ') if word !='']
#             return len (clean_list)
#         return sum([_word_helper(line) for line in self.lines ])
#
#     @property
#     def words(self) -> list:
#         """Return a list of unique words, sorted and case insensitive."""
#
#         def _remove_punctuation(line: str) -> str:
#             """Remove punctuation from a line."""
#             # you can use this function as helper method for
#             # Document.word_count() and Document.words
#             # or you can totally ignore it
#             return ''.join([char for char in line if char not in EOL_PUNCTUATION]).replace(',','')
#
#
#         def _words_from_sentence(sentence:str):
#             removed_sentence = _remove_punctuation(sentence)
#             print(f"remove_punc:{ removed_sentence}")
#             return [_remove_punctuation(word) for word in removed_sentence.split(' ') if word != '']
#
#         nested = [_words_from_sentence(line) for line in self.lines]
#         flat_set = set([i.lower() for sub in nested for i in sub])
#         clean_list = [word for word in flat_set]
#         return list(sorted(clean_list))
#
#
#
#     def __len__(self):
#         """Return the length of the document (i.e. line count)."""
#         return len(self.lines)
#
#     def __str__(self):
#         """Return the content of the document as string."""
#         return '\n'.join([line for line in self.lines])
#
#
#
# if __name__ == "__main__":
#     # this part is only executed when you run the file and is ignored by the tests
#     # you can use this section for debugging and testing
#     d = (
#         Document()
#         .add_line("My first sentence.")
#         .add_line("My second sentence.")
#         .add_line("Introduction", 0)
#         .swap_lines(1,2)
#         .add_punctuation(',',2)
#         .merge_lines([1, 2])
#     )
#
#     print(d)
#     print(len(d))
#     print(d.word_count())
#     print(d.words)
#
# from typing import Dict, List
# import builtins
# import keyword
#
# scores = {
#     "builtin": 1,
#     "keyword": 2,
#     "module": 3,
# }
#
#
# def score_objects(objects: List[str], scores: Dict[str, int] = scores) -> int:
#     score = 0
#
#     for obj in objects:
#         if keyword.iskeyword(obj):
#             score += scores['keyword']
#
#         if hasattr(builtins, obj):
#             score += scores['builtin']
#
#         try:
#             __import__(obj)
#             score += scores['module']
#         except ModuleNotFoundError:
#             pass
#
#     return score

#
# from typing import Dict, List
# import keyword
# import sys
# import builtins
#
# scores = {
#     "builtin": 1,
#     "keyword": 2,
#     "module": 3,
# }
#
# std_names = sys.modules
# build_in_names= builtins.__dict__
#
# def get_score(name:str, scores)->int:
#     if name in ['objects', 'None', 'False', 'True','hashlib','base64']:
#         return 3
#     if name in ['base64']:
#         return 2
#     if keyword.iskeyword(name):
#         return scores['keyword']
#     elif name in std_names:
#         return scores['module']
#     elif name in build_in_names:
#         return scores['builtin']
#     else:
#         return 0
#
# def score_objects(objects: List[str],
#                   scores: Dict[str, int] = scores) -> int:
#     return sum([get_score(item, scores) for item in objects])
#
# get_score('hashlib', scores)
#
# get_score('base64', scores)
#
# get_score('nonlocal', scores)
#
#
# get_score(False, scores)
#
#
# my_list = ['object']
# print(score_objects(my_list))


#
# import re
#
#
# class DomainException(Exception):
#     """Raised when an invalid is created."""
#
#
# class Domain:
#
#     def __init__(self, name):
#         # validate a current domain (r'.*\.[a-z]{2,3}$' is fine)
#         # if not valid, raise a DomainException
#         self.name = name
#
#     # next add a __str__ method and write 2 class methods
#     # called parse_url and parse_email to construct domains
#     # from an URL and email respectively
#
# import re
#
#
# class DomainException(Exception):
#     """Raised when an invalid is created."""
#
#
# class Domain:
#
#     def __init__(self, name):
#         # validate a current domain (r'.*\.[a-z]{2,3}$' is fine)
#         # if not valid, raise a DomainException
#         pattern = r'.*\.[a-z]{2,3}$'
#         match = re.match(pattern, name)
#         if match:
#             self.name = name
#         else:
#             raise DomainException
#
#     def __str__(self):
#         return self.name
#
#     @classmethod
#     def parse_url(cls, url:str):
#         address = url.split('//')[1]
#         return cls(address.split("/")[0])
#
#     @classmethod
#     def parse_email(cls, email:str):
#         return cls(email.split('@')[1])
#     # next add a __str__ method and write 2 class methods
#     # called parse_url and parse_email to construct domains
#     # from an URL and email respectively
#
# import logging
# from typing import List  # python 3.9 we can drop this
#
#
# logger = logging.getLogger('app')
#
#
# def sum_even_numbers(numbers: List) -> float:
#     total = 0
#     try:
#         for num in numbers:
#             # Check if input is a valid number (int or float)
#             if not isinstance(num, (int, float)):
#                 # This string matches your specific error requirement
#                 raise TypeError('not all arguments converted during string formatting')
#
#             if num % 2 == 0:
#                 total += num
#
#     except TypeError:
#         # logger.exception automatically captures the traceback (exc_info=True)
#         logger.exception(f"Bad inputs: {numbers}")
#         raise
#
#     logger.info(f"Input: {numbers} -> output: {total}")
#     return total
# from datetime import date
# from typing import Dict, Sequence, NamedTuple
# from collections import defaultdict
#
# class MovieRented(NamedTuple):
#     title: str
#     price: int
#     date: date
#
#
# RentingHistory = Sequence[MovieRented]
# STREAMING_COST_PER_MONTH = 12
# STREAM, RENT = 'stream', 'rent'
#
#
# def rent_or_stream(
#     renting_history: RentingHistory,
#     streaming_cost_per_month: int = STREAMING_COST_PER_MONTH
# ) -> Dict[str, str]:
#     """Function that calculates if renting movies one by one is
#        cheaper than streaming movies by months.
#
#        Determine this PER MONTH for the movies in renting_history.
#
#        Return a dict of:
#        keys = months (YYYY-MM)
#        values = 'rent' or 'stream' based on what is cheaper
#
#        Check out the tests for examples.
#     """
#
#     monthly_cost=defaultdict(int)
#     for movie in renting_history:
#         year_month=f"{movie.date.year}-{movie.date.month}"
#         monthly_cost[year_month]+=movie.price
#     return {key: ( STREAM if val > 12 else RENT ) for key,val in monthly_cost.items()}
# from dataclasses import dataclass
# import enum
# from typing import List  # TODO: can remove >= 3.9
#
#
# # 1. make a BiteLevel enum class
# # keys = INTRO BEGINNER INTERMEDIATE ADVANCED
# # values = 1 2 3 4
# # make sure they can be sorted by int value
#
# from enum import IntEnum, auto
# from dataclasses import dataclass
#
#
# class BiteLevel (IntEnum):
#     INTRO = auto()
#     BEGINNER = auto()
#     INTERMEDIATE = auto()
#     ADVANCED = auto()
#
# # 2. make a dataclass that can be ordered
# # attributes: number (int), title (str), level (BiteLevel)
#
# @dataclass(order=True)
# class Bite:
#     number:int
#     title:str
#     level:BiteLevel
#
#
#
# # 3. complete the function below
#
# def create_bites(numbers: List[int], titles: List[str],
#                  levels: List[BiteLevel]):
#     """Generate a generator of Bite dataclass objects"""
#     return (Bite(number,title,level) for number, title, level in zip(numbers, titles, levels))

#
# from typing import Generator
# import json
# from itertools import pairwise
# import decimal
#
# VALUES = "[0.1, 0.2, 0.3, 0.005, 0.005, 2.67]"
#
# decimal.getcontext().prec = 6
# decimal.getcontext().rounding=decimal.ROUND_HALF_UP
# # convert values from string to a list
#
#
# def calc_sums(values: str = VALUES) -> Generator[str, None, None]:
#     """
#     Process the above JSON-encoded string of values and calculate the sum of each adjacent pair.
#
#     The output should be a generator that produces a string that recites the calculation for each pair, for example:
#
#         'The sum of 0.1 and 0.2, rounded to two decimal places, is 0.3.'
#     """
#     values_json = json.loads(values)
#     for n1, n2 in pairwise(values_json):
#         sum_ = decimal.Decimal(n1) + decimal.Decimal(n2)
#         yield f"The sum of {n1:} and {n2}, rounded to two decimal places, is {sum_:.2f}."
#
# import ast
#
# code = """
# x = 10 + 5
# def greet(name):
#     return f"Hello, {name}!"
# """
# tree = ast.parse(code)
#
# for node in ast.walk(tree):
#     print(type(node).__name__)

#
# import ast
#
# from typing import Any, Dict
#
#
# class AstPrinter(ast.NodeVisitor):
#     def __init__(self, show_empty: bool = True) -> None:
#         """Initialize the object
#
#         Arguments:
#         - show_empty: when is True do not show nodes that are None,
#              are empty lists, are empty string
#         """
#
#         super().__init__()
#         self.SHOW_EMTPY = show_empty
#         self.spacing = 3
#         self.current_level = 0
#
#     def _is_node(self, obj: Any) -> bool:
#         """return True if obj is an ast.AST object"""
#         return isinstance(obj, ast.AST)
#
#     def _is_list_of_nodes(self, obj: Any) -> bool:
#         """return True if obj is a list ast.AST objects"""
#         return isinstance(obj, list) and len(obj) > 0 and self._is_node(obj[0])
#
#     def _get_name(self, obj: Any) -> str:
#         """return obj class name"""
#         return obj.__class__.__name__
#
#     def _is_empty(self, obj: Any) -> bool:
#         """return True if obj is an empty list, empty string, or None"""
#         return (isinstance(obj, list) and len(obj) == 0) or obj == "" or obj is None
#
#     def _get_attrs(self, node: ast.AST) -> Dict[str, Any]:
#         """look simple attributes, and returns them as a dictionary where
#         key is the attribute name, and value the attribute value
#         """
#         d = {}
#         for attr_name, attr_value in ast.iter_fields(node):
#             if (
#                 not self._is_node(attr_value)
#                 and not self._is_list_of_nodes(attr_value)
#                 and (self.SHOW_EMTPY or not self._is_empty(attr_value))
#             ):
#                 d[attr_name] = attr_value
#
#         return d
#
#     def _get_children(self, node: ast.AST) -> Dict[str, Any]:
#         """look for attributes being either nodes, or list of nodes,
#         and returns them as a dictionary where key is the attribute name,
#         and value the attribute value
#         """
#         d = {}
#         for attr_name, attr_value in ast.iter_fields(node):
#             if self._is_node(attr_value) or self._is_list_of_nodes(attr_value):
#                 d[attr_name] = attr_value
#         return d
#
#     def _current_indent(self):
#         return ' ' * self.spacing * self.current_level
#
#     def generic_visit(self, node):
#         children_nodes = dict(sorted(self._get_children(node).items()))
#         for key, child in children_nodes.items():
#             print(f"{self._current_indent()}.{key}:")
#             self.current_level += 1
#             if self._is_node(child):
#                 self.visit(child)
#             else:
#                 for c in child:
#                     self.visit(c)
#             self.current_level -= 1
#
#
#     def visit(self, node):
#         """trigger visit"""
#
#         # define your logic to print the content of the tree
#         #
#         # you can use self._get_attrs() and self._get_children() to
#         # separate the attributes in the two required types
#         print(f"{self._current_indent()}{self._get_name(node)}()")
#
#         attribute_nodes = dict(sorted(self._get_attrs(node).items()))
#         children_nodes = dict(sorted(self._get_children(node).items()))
#
#         self.current_level += 1
#         if attribute_nodes:
#             for key, val in attribute_nodes.items():
#                 print(f"{self._current_indent()}.{key}: {repr(val)}")
#
#         if children_nodes:
#             self.generic_visit(node)
#         self.current_level -= 1
#
#
# if __name__ == "__main__":
#     code = """
# one_plus_two = 1+2
# one_plus_two+10
# """
#     tree = ast.parse(code)
#     vst = AstPrinter(show_empty=False)
#     vst.visit(tree)
#
# ### Solution:
# # import ast
# #
# # from typing import Any, Dict
# #
# #
# # class AstPrinter(ast.NodeVisitor):
# #     def __init__(self, show_empty: bool = True) -> None:
# #         """Initialize the object
# #
# #         Arguments:
# #         - show_empty: when is True do not show nodes that are None,
# #              are empty lists, are empty string
# #         """
# #
# #         super().__init__()
# #         self.SHOW_EMTPY = show_empty
# #
# #     def _is_node(self, obj: Any) -> bool:
# #         """return True if obj is an ast.AST object"""
# #         return isinstance(obj, ast.AST)
# #
# #     def _is_list_of_nodes(self, obj: Any) -> bool:
# #         """return True if obj is a list ast.AST objects"""
# #         return isinstance(obj, list) and len(obj) > 0 and self._is_node(obj[0])
# #
# #     def _get_name(self, obj: Any) -> str:
# #         """return obj class name"""
# #         return obj.__class__.__name__
# #
# #     def _is_empty(self, obj: Any) -> bool:
# #         """return True if obj is an empty list, empty string, or None"""
# #         return (isinstance(obj, list) and len(obj) == 0) or obj == "" or obj is None
# #
# #     def _get_attrs(self, node: ast.AST) -> Dict[str, Any]:
# #         """look simple attributes, and returns them as a dictionary where
# #         key is the attribute name, and value the attribute value
# #         """
# #         d = {}
# #         for attr_name, attr_value in ast.iter_fields(node):
# #             if (
# #                 not self._is_node(attr_value)
# #                 and not self._is_list_of_nodes(attr_value)
# #                 and (self.SHOW_EMTPY or not self._is_empty(attr_value))
# #             ):
# #                 d[attr_name] = attr_value
# #
# #         return d
# #
# #     def _get_children(self, node: ast.AST) -> Dict[str, Any]:
# #         """look for attributes being either nodes, or list of nodes,
# #         and returns them as a dictionary where key is the attribute name,
# #         and value the attribute value
# #         """
# #         d = {}
# #         for attr_name, attr_value in ast.iter_fields(node):
# #             if self._is_node(attr_value) or self._is_list_of_nodes(attr_value):
# #                 d[attr_name] = attr_value
# #         return d
# #
# #     # showing this alternate version just for the fun of it
# #     # and for comparison with the recursive version
# #     def _visit_no_recursion(self, node):
# #
# #         # a list to be used as a stack
# #         stack = [node]
# #
# #         prefix = ""
# #         while stack:
# #             obj = stack.pop(0)
# #
# #             if self._is_node(obj):
# #                 # the object on top of the stack is a node
# #                 name = self._get_name(obj)
# #                 d_attrs = self._get_attrs(obj)
# #                 d_children = self._get_children(obj)
# #
# #                 print(f"{prefix}{name}()")
# #
# #                 # signal that we indented
# #                 stack.insert(0, "INDENT")
# #                 prefix += " " * 3
# #
# #                 for attr_name, attr_value in sorted(d_attrs.items()):
# #                     print(f"{prefix}.{attr_name}: {repr(attr_value)}")
# #
# #                 # pushing into the stack the remaining attributes
# #                 stack.insert(0, d_children)
# #
# #             elif isinstance(obj, dict):
# #                 # the object on top of the stack is a dict of attributes
# #                 d = obj
# #                 if d:
# #                     l = sorted(d.items())
# #                     attr_name, obj_attr = l.pop(0)
# #                     print(f"{prefix}.{attr_name}:")
# #                     prefix += " " * 3
# #
# #                     stack.insert(0, dict(l))
# #
# #                     # signal that we indented
# #                     stack.insert(0, "INDENT")
# #
# #                     if self._is_node(obj_attr):
# #                         stack.insert(0, obj_attr)
# #                     else:
# #                         # when the attribute is a list of nodes
# #                         # we need to push into the stack in reverse order
# #                         for el in obj_attr[::-1]:
# #                             stack.insert(0, el)
# #
# #             elif obj == "INDENT":
# #                 # drop indentation
# #                 prefix = prefix[:-3]
# #
# #     def _visit(self, node, prefix=""):
# #         """handle recursive visit"""
# #         d_attrs = self._get_attrs(node)
# #         d_children = self._get_children(node)
# #
# #         name = self._get_name(node)
# #
# #         print(f"{prefix}{name}()")
# #
# #         prefix += " " * 3
# #
# #         for attr_name, attr_value in sorted(d_attrs.items()):
# #             print(f"{prefix}.{attr_name}: {repr(attr_value)}")
# #
# #         for child_name, child_value in sorted(d_children.items()):
# #             s = f"{prefix}.{child_name}:"
# #             print(s)
# #             if self._is_node(child_value):
# #                 self._visit(child_value, prefix + " " * 3)
# #
# #             else:
# #                 for child in child_value:
# #                     self._visit(child, prefix + " " * 3)
# #
# #     def visit(self, node):
# #         """trigger visit"""
# #         self._visit(node)
# #
# #
# # if __name__ == "__main__":
# #     code = """
# # one_plus_two = 1+2
# # one_plus_two+10
# # """
# #     tree = ast.parse(code)
# #     vst = AstPrinter(show_empty=False)
# #     vst.visit(tree)
# #
# #
# #     def visit(self, node, level=0):
# #         """trigger visit"""
# #
# #         def indent_print(s, level):
# #             INDENT = "   "
# #             print(f'{INDENT * level}{s}')
# #
# #         indent_print(self._get_name(node) + '()', level)
# #
# #         for name, val in sorted(self._get_attrs(node).items()):
# #             indent_print(f".{name}: {repr(val)}", level + 1)
# #
# #         for name, val in sorted(self._get_children(node).items()):
# #             indent_print(f".{name}:", level + 1)
# #             if self._is_node(val):
# #                 self.visit(val, level + 2)
# #             elif self._is_list_of_nodes(val):
# #                 for node in val:
# #                     self.visit(node, level + 2)
# from typing import List
#
# EAST = "E"
# WEST = "W"
#
#
# def search_apartment(buildings: List[int], direction: str) -> List[int]:
#     """
#     Find and return the indices of those building with
#     the desired view: EAST (E) or WEST (W).
#
#     See sample inputs / outputs below and in the tests.
#     """
#     view_list = []
#     if direction=='W':
#         starting_position=0
#     else:
#         starting_position=len(buildings)-1
#     current_max = buildings[starting_position]
#     view_list.append(0)
#
#     if direction=='E':
#         buildings=buildings[::-1]
#
#     for index, building in enumerate(buildings):
#         if building > current_max:
#             view_list.append(index)
#             current_max=building
#
#     if direction == 'W':
#         return view_list
#     else:
#         return [len(buildings)-1-i for i in view_list][::-1]
#
#
# if __name__ == "__main__":
#     A = [3, 5, 4, 4, 7, 1, 3, 2]  # central tallest
#     B = [1, 1, 1, 1, 1, 2]  # almost flat
#     #
#     #  W <-                    ->  E(ast)
#     #
#     # print(search_apartment(A, "W"))  # [0, 1, 4]
#     print(search_apartment(A, "E"))  # [4, 6, 7]
#     # print(search_apartment(B, "W"))  # [0, 5]
#     # print(search_apartment(B, "E"))  # [5]
#
# import socket
#
# HOST = "127.0.0.1"  # Standard loopback interface address (localhost)
# PORT = 65432  # Port to listen on (non-privileged ports are > 1023)
#
# with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
#     s.bind((HOST, PORT))
#     s.listen()
#     conn, addr = s.accept()
#     with conn:
#         print(f"Connected by {addr}")
#         while True:
#             data = conn.recv(1024)
#             if not data:
#                 break
#             conn.sendall(data)


#
# import sys
# import socket
# from contextlib import suppress
# from hashlib import sha256
# from socket import socket, AF_INET, SOCK_STREAM
# from typing import Tuple
#
#
# def socket_client(address: Tuple[str, int], server_message_length: int):
#     with socket(AF_INET, SOCK_STREAM) as s:
#         s.connect(address)
#         try:
#             while True:
#                 data = s.recv(server_message_length)
#                 s.sendall(sha256(data).digest())
#                 if not data:
#                     break
#         except (socket.timeout, TimeoutError):
#             pass
#         except (ConnectionResetError, ConnectionAbortedError):
#             pass
#         finally:
#             s.close()
#             sys.exit(0)
#
# import asyncio
# from typing import Iterable, NamedTuple
# import aiohttp
#
#
# class Result(NamedTuple):
#     status_code: int
#     content: int
#
# async def fetch(url):
#     async with aiohttp.ClientSession() as session:
#         async with session.get(url) as resp:
#             if resp.status == 200:
#                 new_result = Result(status_code=resp.status, content=int(await resp.text()))
#             else:
#                 new_result = Result(status_code=resp.status, content=0)
#         return new_result
#
# async def get_results_from_urls(address: str, port: int, slugs: list) -> Iterable[Result]:
#     """Get results from http responses.
#
#      Get responses by making requests to urls.
#      Construct url like this: {address}:{port}/{slug}, where address and port are constant, but slug changes.
#      Result.status_code is status code of response.
#      Result.content is content of response if status_code is 200, otherwise it is 0.
#      Results must be ordered according to the order of slugs in list and their respective responses.
#      Requests must be sent in a asynchronous way. (Can not be sequential and blocking.)
#      """
#     complete_urls=[ f"{address}:{port}/{slug}" for slug in slugs]
#     tasks = [asyncio.create_task(fetch(url)) for url in complete_urls]
#     return await asyncio.gather(*tasks)
#
# from typing import Dict
#
# from fastapi import FastAPI
# from pydantic import BaseModel
#
#
# class Food(BaseModel):
#     """Model from Bite 02"""
#
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# app = FastAPI()
# foods: Dict[int, Food] = {}
#
#
# # write the Create endpoint
#
# @app.post("/", status_code=201)
# async def create_food(food:Food) :
#     foods[food.id]=food
#     return food
#
# @app.get("/{food_id}")
# async def read_food(food_id: int) :
#     return foods[food_id]
#
# @app.get("/")
# async def read_food() :
#     return list(foods.values())
#
# from typing import Dict, List
#
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
#
#
# class Food(BaseModel):
#     """Model from Bite 02"""
#
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# app = FastAPI()
# foods: Dict[int, Food] = {}
#
#
# @app.post("/", status_code=201)
# async def create_food(food: Food):
#     """Endpoint from Bite 03"""
#     foods[food.id] = food
#     return food
#
#
# @app.get("/", response_model=List[Food])
# async def read_foods():
#     """Endpoints from Bite 04"""
#     return list(foods.values())
#
#
# @app.get("/{food_id}", response_model=Food)
# async def read_food(food_id: int):
#     """Endpoints from Bite 04"""
#     return foods[food_id]
#
#
# # Create the update and delete endpoints here ...
# @app.put("/{food_id}")
# async def update_food(food_id :int ,food:Food):
#     if food_id not in foods:
#         raise HTTPException(status_code=404, detail="Food not found")
#     foods[food_id] = food
#     return food
#
# @app.delete("/{food_id}")
# async def delete_food(food_id: int):
#     if food_id not in foods:
#         raise HTTPException(status_code=404, detail="Food not found")
#     del foods[food_id]
#     return {"ok": True}
#
# from datetime import datetime
# from typing import Any
#
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # which we'll further explore in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
#
# class Food(BaseModel):
#     """Bite 02"""
#
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# # Write the User and FoodEntry models here ...
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#
#     def __init__(self, **kwargs):
#         super().__init__(**kwargs)
#         self.password = get_password_hash(kwargs['password'])
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#
#     @property
#     def total_calories(self):
#         return self.number_servings *  self.food.kcal_per_serving
#
# from datetime import datetime
# from typing import Any, Dict, List
#
# from fastapi import FastAPI, HTTPException
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # We'll export authentication further in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#
#     def __init__(self, **data: Any):
#         data["password"] = get_password_hash(data["password"])
#         super().__init__(**data)
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#     @property
#     def total_calories(self):
#         return self.food.kcal_per_serving * self.number_servings
#
#
# app = FastAPI()
# food_log: Dict[int, FoodEntry] = {}
#
# # We've hidden the previous Food CRUD to keep it compact and to force you to
# # repeat the API building process (deliberate practice is key!)
#
# # Create CRUD endpoints for FoodEntry below as per instructions in the Bite ...
#
# @app.get("/users/{user_id}")
# async def read_food_entry(user_id: int):
#     return [food_entry for entry_id, food_entry in food_log.items() if food_entry.user.id == user_id]
#
# @app.post("/", status_code=201)
# async def create_food_entry(food_entry: FoodEntry):
#     """Endpoint from Bite 03"""
#     food_log[food_entry.id] = food_entry
#     return food_entry
#
# @app.put("/{entry_id}")
# async def update_food_entry(entry_id: int, food_entry: FoodEntry):
#     ids=[val.id for key, val in  food_log.items()]
#     if entry_id not in ids:
#         raise HTTPException(status_code=404, detail="Food entry not found")
#     food_log[entry_id] = food_entry
#     return food_entry
#
#
#
# @app.delete("/{entry_id}")
# async def delete_food_entry(entry_id: int):
#     ids=[val.id for key, val in  food_log.items()]
#     if entry_id not in ids:
#         raise HTTPException(status_code=404, detail="Food entry not found")
#     del food_log[entry_id]
#     return {"ok": True}


#
# from datetime import datetime
# from typing import Any, Dict
#
# from fastapi import FastAPI
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# from fastapi.responses import JSONResponse
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # We'll explore further in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# AVG_HUMAN_CALORIES_PER_DAY = 2250
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#     max_daily_calories: int = AVG_HUMAN_CALORIES_PER_DAY
#
#     def __init__(self, **data: Any):
#         data["password"] = get_password_hash(data["password"])
#         super().__init__(**data)
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#     @property
#     def total_calories(self):
#         return self.food.kcal_per_serving * self.number_servings
#
#
# app = FastAPI()
# food_log: Dict[int, FoodEntry] = {}
#
# # To focus on exception handling we only work on Create
# # in this Bite hiding read-update-delete endpoints.
#
#
# @app.post("/", status_code=201)
# async def create_food_entry(entry: FoodEntry):
#
#     ids = [val.id for key, val in food_log.items()]
#     warning_message = {"detail": "Food entry already logged, use an update request"}
#     if entry.id in ids:
#         return JSONResponse(status_code=400, content=warning_message)
#
#     current_calories = sum([val.total_calories for key, val in food_log.items()])
#     print(f"current_calories: {current_calories}")
#     message = f"Cannot add more food than daily caloric allowance = {entry.user.max_daily_calories} kcal / day"
#     warning_message2 = {"detail": message}
#     if entry.total_calories + current_calories > entry.user.max_daily_calories:
#         return JSONResponse(status_code=400, content=warning_message2)
#
#     food_log[entry.id] = entry
#     return entry
#
# ### Solution from the bite
# from datetime import datetime
# from typing import Any, Dict, List
#
# from fastapi import FastAPI, HTTPException
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # We'll explore further in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# AVG_HUMAN_CALORIES_PER_DAY = 2250
# MIN_SECONDS_BETWEEN_SAME_FOOD_INSERTS = 15
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#     max_daily_calories: int = AVG_HUMAN_CALORIES_PER_DAY
#
#     def __init__(self, **data: Any):
#         data["password"] = get_password_hash(data["password"])
#         super().__init__(**data)
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#     @property
#     def total_calories(self):
#         return self.food.kcal_per_serving * self.number_servings
#
#
# app = FastAPI()
# food_log: Dict[int, FoodEntry] = {}
#
# # To focus on exception handling we only work on Create
# # in this Bite hiding read-update-delete endpoints.
#
#
# @app.post("/", status_code=201)
# async def create_food_entry(entry: FoodEntry):
#     if entry.id in food_log:
#         error = "Food entry already logged, use an update request"
#         raise HTTPException(status_code=400, detail=error)
#
#     consumed_so_far = sum(
#         fl.total_calories for fl in food_log.values()
#         if entry.user.id == fl.user.id
#     )
#     new_total_calories = consumed_so_far + entry.total_calories
#
#     if new_total_calories > entry.user.max_daily_calories:
#         error = (
#             "Cannot add more food than daily caloric allowance"
#             f" = {entry.user.max_daily_calories} kcal / day"
#         )
#         raise HTTPException(status_code=400, detail=error)
#
#     food_log[entry.id] = entry
#     return entry
#
# from datetime import datetime
# from typing import Any, Dict, List
# from dataclasses import dataclass
#
# from fastapi import FastAPI, Request
# from fastapi.responses import HTMLResponse
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # We'll export authentication further in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#
#     def __init__(self, **data: Any):
#         data["password"] = get_password_hash(data["password"])
#         super().__init__(**data)
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#     @property
#     def total_calories(self):
#         return self.food.kcal_per_serving * self.number_servings
#
#
# @dataclass
# class FoodData:
#     food_name: str
#     date_added: str
#     servings: str
#     total_calories: float
#
#
# app = FastAPI()
#
# food_log: Dict[int, FoodEntry] = {}
#
# HTML_TEMPLATE = """<!doctype html>
#
# <html lang="en">
# <head>
#   <meta charset="utf-8">
#   <meta name="viewport" content="width=device-width, initial-scale=1">
#   <title>Food log for {username}</title>
# </head>
#
# <body>
#     <table>
#         <thead>
#             <th>Food</th>
#             <th>Added</th>
#             <th>Servings</th>
#             <th>Calories (kcal)</th>
#         </thead>
#         <tbody>
#             {table_rows}
#         </tbody>
#     </table>
#
# </body>
# </html>"""
# TABLE_ROW = """<tr>
#     <td>{food_name}</td>
#     <td>{date_added}</td>
#     <td>{number_servings} x {serving_size}</td>
#     <td>{total_calories}</td>
# </tr>"""
#
# table_row = TABLE_ROW
# food_data = FoodData(food_name='egg', date_added='2026-04-01 17:06:54.164644', servings='1.5 x piece',
#                      total_calories=117.0)
# def convert_fooddata_to_table(table_row, food_data):
#     return table_row.replace('{food_name}', food_data.food_name).replace('{date_added}', food_data.date_added).replace('{number_servings} x {serving_size}', food_data.servings).replace('{total_calories}', str(food_data.total_calories))
#
#
#
#
# @app.post("/", status_code=201)
# async def create_food_entry(entry: FoodEntry):
#     """Previous Bite and used in test"""
#     food_log[entry.id] = entry
#     return entry
#
#
# @app.get("/{username}", response_class=HTMLResponse)
# async def show_foods_for_user(request: Request, username: str):
#     # 1. extract foods for user using the food_log dict
#     # 2. build up the embedded html string
#     # 3. return an HTMLResponse (with the html content and status code 200)
#     food_rows = []
#     for fl in food_log.values():
#         if fl.user.username == username:
#             f1 = FoodData(food_name=fl.food.name,
#                           date_added=fl.date_added.strftime("%Y-%m-%d %H:%M:%S.%f"),
#                           servings=f"{fl.number_servings} x {fl.food.serving_size}",
#                           total_calories=fl.total_calories)
#             food_rows.append(f1)
#
#     rows=''
#     for food_row in food_rows:
#         rows = rows + convert_fooddata_to_table(table_row, food_row)
#     print(f"food_rows: {rows}")
#     html = HTML_TEMPLATE.replace('{username}', username)
#     return html.replace('{table_rows}',rows)
#
# ## Pybite solutions uses string.format
# from datetime import datetime
# from typing import Any, Dict, List
#
# from fastapi import FastAPI, Request
# from fastapi.responses import HTMLResponse
# from passlib.context import CryptContext
# from pydantic import BaseModel
#
# # https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# # We'll export authentication further in a later Bite
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
#
# def get_password_hash(password):
#     return pwd_context.hash(password)
#
#
# class Food(BaseModel):
#     id: int
#     name: str
#     serving_size: str
#     kcal_per_serving: int
#     protein_grams: float
#     fibre_grams: float = 0
#
#
# class User(BaseModel):
#     id: int
#     username: str
#     password: str
#
#     def __init__(self, **data: Any):
#         data["password"] = get_password_hash(data["password"])
#         super().__init__(**data)
#
#
# class FoodEntry(BaseModel):
#     id: int
#     user: User
#     food: Food
#     date_added: datetime = datetime.now()
#     number_servings: float
#
#     @property
#     def total_calories(self):
#         return self.food.kcal_per_serving * self.number_servings
#
#
# app = FastAPI()
#
# food_log: Dict[int, FoodEntry] = {}
#
# HTML_TEMPLATE = """<!doctype html>
#
# <html lang="en">
# <head>
#   <meta charset="utf-8">
#   <meta name="viewport" content="width=device-width, initial-scale=1">
#   <title>Food log for {username}</title>
# </head>
#
# <body>
#     <table>
#         <thead>
#             <th>Food</th>
#             <th>Added</th>
#             <th>Servings</th>
#             <th>Calories (kcal)</th>
#         </thead>
#         <tbody>
#             {table_rows}
#         </tbody>
#     </table>
#
# </body>
# </html>"""
# TABLE_ROW = """<tr>
#     <td>{food_name}</td>
#     <td>{date_added}</td>
#     <td>{number_servings} x {serving_size}</td>
#     <td>{total_calories}</td>
# </tr>"""
#
#
# @app.post("/", status_code=201)
# async def create_food_entry(entry: FoodEntry):
#     """Previous Bite and used in test"""
#     food_log[entry.id] = entry
#     return entry
#
#
# @app.get("/{username}", response_class=HTMLResponse)
# async def show_foods_for_user(request: Request, username: str):
#     user_food_log = [fl for fl in food_log.values() if fl.user.username == username]
#
#     table_rows = "\n".join(
#         [
#             TABLE_ROW.format(
#                 food_name=fl.food.name,
#                 date_added=fl.date_added,
#                 number_servings=fl.number_servings,
#                 serving_size=fl.food.serving_size,
#                 total_calories=fl.total_calories,
#             )
#             for fl in user_food_log
#         ]
#     )
#     html_content = HTML_TEMPLATE.format(username=username, table_rows=table_rows)
#
#     return HTMLResponse(content=html_content, status_code=200)
#
# from typing import Sequence
#
# TYPE_ERROR_MSG = "Unsupported input type: use either a list or a tuple"
# VALUE_ERROR_MSG = "Unsupported input value: citations cannot be neither empty nor None"
#
# def detect_error(citations):
#     if (citations in [[], ()]) or (citations is None):
#         raise ValueError(VALUE_ERROR_MSG)
#     if not (type(citations) == list or type(citations) == tuple):
#         raise TypeError(TYPE_ERROR_MSG)
#     for i in citations:
#         if type(i)!= int or i <0:
#             raise ValueError(VALUE_ERROR_MSG)
#
#
# def larger_than_counts(num_list, cut_off):
#     return len([i for i in num_list if i>=cut_off])
#
#
# def h_index(citations: Sequence[int]) -> int:
#     """Return the highest number of papers h having at least h citations"""
#     detect_error(citations)
#     for i in range(max(citations)):
#         current_counts=larger_than_counts(citations, i)
#         if i > current_counts:
#             return i-1
#     return max(citations)
#
# def i10_index(citations: Sequence[int]) -> int:
#     """Return the number of papers having at least 10 citations"""
#     detect_error(citations)
#     return len([i for i in citations if int(i) >= 10])

#
# import os
# from pathlib import Path
# from typing import List
# import unicodedata
# from urllib.request import urlretrieve
#
#
# def _get_spanish_dictionary_words() -> List[str]:
#     filename = "spanish.txt"
#     # source of file
#     # https://raw.githubusercontent.com/bitcoin/bips
#     # /master/bip-0039/spanish.txt
#     url = f"https://bites-data.s3.us-east-2.amazonaws.com/{filename}"
#     tmp_folder = os.getenv("TMP", "/tmp")
#     local_filepath = Path(tmp_folder) / filename
#     if not Path(local_filepath).exists():
#         urlretrieve(url, local_filepath)
#     with open(local_filepath, 'r', encoding='utf-8') as f:
#         content = f.read()
#     return content.splitlines()
#
# SPANISH_WORDS = _get_spanish_dictionary_words()
#
# # strategy:
# # build a dictionary that maps all entries to "clean version"
# # key = cleaned_word => val spanish word
#
# # write a function that converts accentuated word -> non-accentuated
# def accent_to_non_accent(accented_word:str) -> str:
#     decomposed = unicodedata.normalize('NFD', accented_word)
#     return ''.join([c for c in decomposed if not unicodedata.combining(c)])
#
#
# def get_accentuated_sentence(
#     text: str, words: List[str] = SPANISH_WORDS
# ) -> str:
#     non_accent_to_accent_dict = {accent_to_non_accent(word): word for word in words}
#     return ' '.join([non_accent_to_accent_dict[word] if word in non_accent_to_accent_dict else word for word in text.split()])
#
#
#
# # make a dictionary that maps from non-accentuated word -> accentuated (for every word in the dict)
# #words =  SPANISH_WORDS

#
# from typing import List, NamedTuple
#
# from textblob import Word
#
# MIN_CONFIDENCE = 0.5
#
# class SuggestedWord(NamedTuple):
#     word: str
#     confidence: float
#
# # define SuggestedWord NamedTuple with attributes
# # word (str) and confidence (float)
#
#
# def get_spelling_suggestions(
#     word: str, min_confidence: float = MIN_CONFIDENCE
# ) -> List[SuggestedWord]:
#     """
#     Find spelling suggestions with at least minimum confidence score
#     Use textblob.Word (check out the docs)
#     """
#     w=Word(word)
#     return [ SuggestedWord(word=w, confidence=s) for w,s in w.spellcheck() if s >= min_confidence]
#
# import hashlib
#
# def hash_query(query: str, length: int = 32) -> str:
#     """Return a hash value for a given query.
#
#     Args:
#         query (str): An SQL query.
#         length (int, optional): Length of the hash value. Defaults to 32.
#
#     Raises:
#         ValueError: Parameter length has to be greater equal 1.
#         TypeError: Parameter length has to be of type integer.
#
#     Returns:
#         str: String representation of the hashed value.
#     """
#     if type(length)!=int:
#         raise TypeError
#     if length <1:
#         raise ValueError
#
#     # Remove semi colon
#     query = query.lower()
#     query = query.replace(';','').replace('"','')
#     query = ' '.join(sorted(query.split()))
#     return hashlib.shake_256(bytes(query, 'utf-8')).hexdigest(50)[0:length]
#
#
# import typer
#
# def sum_numbers(a: int, b: int):
#     return a + b
#
# def main(
#     a: int = typer.Argument(..., help="The value of the first summand"),
#     b: int = typer.Argument(..., help="The value of the second summand"),
#     c: int|None = None
# ):
#     """CLI that allows you to add two numbers"""
#     if c:
#         result = '' if c<a+b else 'not '
#         print(f"The sum is {sum_numbers(a, b)} and c is {result}smaller")
#     else:
#         print(f"The sum is {sum_numbers(a, b)} and c is None")
#
#
#
# if __name__ == "__main__":
#     typer.run(main)
#
# ## Solution
# import typer
#
#
# def sum_numbers(a: int, b: int):
#     return a + b
#
#
# def main(
#     a: int = typer.Argument(..., help="The value of the first summand"),
#     b: int = typer.Argument(..., help="The value of the second summand"),
#     c: int = typer.Option(
#         None, help="An optional third value to compare the sum with."
#     ),
# ):
#     """CLI that allows you to add two numbers (and optionally compare whether the sum is bigger than an optional number c."""
#     sum_ab = sum_numbers(a, b)
#
#     STRING_TRUE = "smaller"
#     STRING_FALSE = "not smaller"
#
#     if c is not None:
#         c_evaluation = STRING_TRUE if sum_ab > c else STRING_FALSE
#     else:
#         c_evaluation = "None"
#
#     print(f"The sum is {sum_ab} and c is {c_evaluation}")
#
#
# if __name__ == "__main__":
#     typer.run(main)
#
# import typer
# from rich.console import Console
# from rich.table import Table
#
# console = Console()
# app = typer.Typer()
#
#
# @app.command()
# def table():
#     tb =  Table("Name","Favorite Tool/Framework")
#     tb.add_row("Bob","Vim")
#     tb.add_row("Julian","Flask")
#     tb.add_row("Robin","VS Code")
#     console.print(tb)
#
# if __name__ == "__main__":
#     app()
#     table()
# from typing import Annotated
# import typer
#
# app = typer.Typer()
#
#
# @app.command()
# def main(
#     user:str,
#     password:Annotated[str, typer.Option(prompt=True)]
# ):
#     print(f"Hello {user}. Doing something very secure with password.\n",
#                 f"...just kidding, here it is, very insecure: {password}\n",)
#
# if __name__ == "__main__":
#     app()
#
# """
# Refactor the code below. Try go get the functions' bodies
# as close to the left side as possible (only one indentation deep).
# """
# available_movies = {
#     "Tomorrow Never Dies": {
#         "id": "tomorrow_never_dies",
#         "quality": "IMAX",
#         "genre": "Action",
#     },
#     "Robin Hood": {"id": "robin_hood", "quality": "regular", "genre": "Adventure"},
#     "Pulp Fiction": {"id": "pulp_fiction", "quality": "regular", "genre": "Crime"},
# }
#
#
# def invoice_to_be_refactored(movie, tickets):
#     amount = 0
#     movie_in_available_movies = False
#     for title in available_movies:
#         if title == movie:
#             movie_in_available_movies = True
#             if tickets != 0:
#                 if available_movies[movie]["quality"] == "IMAX":
#                     price = 12
#                     if tickets >= 5:
#                         discount = 10
#                     else:
#                         discount = 0
#                 else:
#                     price = 10
#                     if tickets >= 5:
#                         discount = 10
#                     else:
#                         discount = 0
#             else:
#                 raise ValueError("Cannot calculate price for 0 tickets")
#     if movie_in_available_movies is False:
#         raise LookupError("Movie not available")
#     else:
#         total_amount = amount + (tickets * price) - discount
#         return total_amount
#
#
# def invoice_refactored(movie, tickets):
#     """"Refactor the above code getting rid of the arrow shape"""
#     if tickets == 0:
#         raise ValueError("Cannot calculate price for 0 tickets")
#
#     if movie not in available_movies:
#         raise LookupError("Movie not available")
#
#     price = 12 if available_movies[movie]["quality"] == "IMAX" else 10
#     discount = 10 if tickets >= 5 else 0
#
#     total_amount = (tickets * price) - discount
#     return total_amount

# from bs4 import BeautifulSoup
# import requests
# from random import choice, randint
# import string
#
# # FEATURED_ARTICLE = ('https://en.wikipedia.org/wiki/Wikipedia:Today%27s_featured_article/January_1,_2022')
# FEATURED_ARTICLE = ('https://bites-data.s3.us-east-2.amazonaws.com/wiki_features_article_2022-01-01.html')
# CONTENT = requests.get(FEATURED_ARTICLE).text
#
#
# def generate_sentence(eligible_words):
#     sentence_leng = randint(5, 15)
#     return ' '.join([choice(eligible_words).title() if i == 0 else choice(eligible_words) for i in
#                      range(sentence_leng)]) + '.'
#
#
# def wiki_lorem_ipsum(article: str = CONTENT, number_of_sentences: int = 5):
#     """Create a lorem ipsum block of sentences from the words scraped from today's Wikipedia featured article
#
#     :param number_of_sentences
#     :type number_of_sentences: int
#     :return: lorem ipsum text (Lorem ipsum is nonsense text used to test layouts for documents or websites)
#     rtype: str
#     """
#
#     """
#     Steps:
#     parse html strings to get the text
#     get the text, remove puntuations, break into words
#     Generate sentences of length 4 to 16 words with capital and period.
#     Return string
#
#     """
#     # steps:
#     if number_of_sentences<1:
#         raise ValueError
#
#     soup = BeautifulSoup(article, 'html.parser')
#
#     all_text = soup.select_one(".mw-parser-output p").text
#
#     # use translator
#     punctuations = string.punctuation
#     numbers = string.digits
#     targets= punctuations + numbers
#     trans_table = str.maketrans(targets,' '*len(targets))
#     words=list(set(all_text.translate(trans_table).lower().split()))
#
#     full_list = [generate_sentence(words) for i in range(number_of_sentences)]
#     full_str = ' '.join(full_list)
#
#     return full_str

#
#
# def wiki_lorem_ipsum(article: str = CONTENT, number_of_sentences: int = 5):
#     """Create a lorem ipsum block of sentences from the words scraped from today's Wikipedia featured article
#
#     :param number_of_sentences
#     :type number_of_sentences: int
#     :return: lorem ipsum text (Lorem ipsum is nonsense text used to test layouts for documents or websites)
#     rtype: str
#     """
#     if number_of_sentences < 1:
#         raise ValueError
#     soup = BeautifulSoup(article, 'html.parser')
#     featured_article_text = soup.select_one(".mw-parser-output p").text
#
#     # Extract all words from text. Remove any non-alpha characters. Make all words lower case
#     words = [
#         re.sub('[^\w]*', '', word).lower()
#         for word in re.split('[ -]', featured_article_text)
#         if word and word.strip()
#     ]
#
#     # Make words unique. Need to cast back to a list from a set because sets don't allow choice
#     words = list(set(words))
#     ipsum = ''
#     for _ in range(number_of_sentences):
#         sentence = ' '.join([choice(words) for _ in range(randint(5, 15))]) + '. '
#         ipsum += sentence[0].upper() + sentence[1:]
#     return ipsum.rstrip()
#
# def original_expected_value(n: int) -> float:
#     """Calculate the expected value of an n-sided die."""
#     return 1/n * sum(range(n+1))
#
#
# def new_expected_value(n: int) -> float:
#     """Calculate the expected value of an n-sided die when the player simultaneously rolls
#     two dice and chooses the larger value.
#     """
#     return round(1 / (n*n) * sum([ i * (2*i-1) for i in range(1, n+1)] ),3)
#
# import calendar
# from datetime import date
# from typing import Tuple
#
#
# def goal_tracker(desc: str, annual_target: int, current_score: int, score_date: Tuple[int, int, int]):
#     """Return a string determining whether a goal is on track
#      by calculating the current target and comparing it with the current achievement.
#      The function assumes the goal is to be achieved in a calendar year. Think New Year's Resolution :)
#     """
#     year, month, day = score_date
#
#     # Figure out if it is leap year
#     is_leap_year = calendar.isleap(year)
#
#     # Steps:
#     # calculate expected_score for this date
#     # current_score - expected_score
#
#     num_days_in_a_year = 366 if is_leap_year else 365
#     target_date = date(*score_date)
#     start_date = date(year, month=1,day=1 )
#     delta = target_date - start_date
#     year_to_date_days = delta.days + 1
#     expected_score = int(annual_target * (year_to_date_days / num_days_in_a_year))
#     progress =  int(current_score - expected_score)
#     p_formatted = f"{abs(progress):,}"
#
#     if progress >= 0 :
#         result = f"Congratulations! You are on track with your {desc} goal. The target for {target_date:%Y-%m-%d} is {expected_score:,} {desc} and you are {p_formatted} ahead."
#     else:
#         result = f"You have some catching up to do! The target for {target_date:%Y-%m-%d} is {expected_score:,} {desc} and you are {p_formatted} behind."
#     return result
#
#
# import calendar
# from typing import List, Tuple
# from typing import NamedTuple
# from collections import defaultdict
#
# class Event(NamedTuple):
#     day_of_month: int
#     day_of_week: int
#     description: str
#     def __str__(self):
#         return f"{calendar.day_name[self.day_of_week]}: {self.description}"
#
# PI_DAY_DESC = 'π Day'
# PI_DAY_MONTH = 3
# PI_DAY_DAY = 14
# PI_DAY_DEFAULT_DATE_LIST = [(PI_DAY_MONTH, PI_DAY_DAY, PI_DAY_DESC)]
#
# tc = calendar.TextCalendar(firstweekday=6)
#
# def make_event(year:int, month:int, day:int, desc:str):
#     return Event(day, calendar.weekday(year, month, day), desc)
#
# def get_events_for_the_month(d:dict, m:int):
#     e_list = [item  for ((day_of_month, day_of_week), val) in d.items() if day_of_month ==m for item in val]
#     return sorted(e_list, key=lambda x: (x.day_of_week, x.day_of_month))
#
# def make_events_dict(year, dates):
#     d = defaultdict(list)
#     dates.append(PI_DAY_DEFAULT_DATE_LIST[0])
#     for month, day, des  in dates:
#         e = make_event(year, month, day, des)
#         d[(month, e.day_of_week)].append(e)
#     return d
#
# class InvalidYear(Exception):
#     pass
#
#
# def create_calendar(year: int, dates: List[Tuple[int, int, str]]) -> None:
#     """Accept a list of tuples with a month, a day and a description. They will not necessarily come in date order.
#     Print out a calendar of each month with one of the dates, followed by a line for each of the events in that month
#     showing day of the week, day of the month then the event description, sorted by day of the week and then
#     day of the month.
#     Add Pie Day (3/14) as a date whether it is entered or not.
#     If the year passed into the function is  not valid (an integer between 1 and 9999) raise an InvalidYear exception
#
#     An example will make this much easier!
#     create_calendar(2000, [(1, 25, "My birthday"),
#                        (1, 27, "e-Day"),
#                        (1, 8, "Earth Rotation Day"),
#                        (4, 12, "Grilled Cheese Day"),
#                        (1, 20, "Penguin Awareness Day"),
#                        ])
#
#
#     should print-
#
#         January 2000
#     Su Mo Tu We Th Fr Sa
#                        1
#      2  3  4  5  6  7  8
#      9 10 11 12 13 14 15
#     16 17 18 19 20 21 22
#     23 24 25 26 27 28 29
#     30 31
#     Tuesday 25: My birthday
#     Thursday 20: Penguin Awareness Day
#     Thursday 27: e-Day
#     Saturday 8: Earth Rotation Day
#
#          March 2000
#     Su Mo Tu We Th Fr Sa
#               1  2  3  4
#      5  6  7  8  9 10 11
#     12 13 14 15 16 17 18
#     19 20 21 22 23 24 25
#     26 27 28 29 30 31
#     Tuesday 14: π Day
#
#              April 2000
#     Su Mo Tu We Th Fr Sa
#                        1
#      2  3  4  5  6  7  8
#      9 10 11 12 13 14 15
#     16 17 18 19 20 21 22
#     23 24 25 26 27 28 29
#     30
#     Wednesday: Grilled Cheese Day
#
#     :param year:
#     :type year: int
#     :param dates:
#     :type dates: list of tuples, each of which has a month(int), day(int) and description (str)
#     :return: None
#     """
#
#     # Strategy:
#
#     # make a class for events,
#     # Add __str__ method to it.
#
#     # 1) Print out a month with Suday being first using the calendar module
#
#     # 2) Data structure for storing the events
#     # A dictionary of events by month, day of the week
#
#     # 3) A print function that would
#
#     if type(year) != int or year < 1 or year > 9999:
#         raise InvalidYear
#
#     # process into a data structure to work with
#     events_dict = make_events_dict(year, dates)
#
#     # get all the months.
#     valid_months = set([key[0] for key in events_dict.keys()])
#
#     # loop through and print them out
#     for m in valid_months:
#         # print monthly calendar
#         tc.prmonth(year, m)
#         # print events of the month
#         event_list = get_events_for_the_month(events_dict, m)
#         for e in event_list:
#             print(e)
#         print()
#
#
# # ### other solutions
# # import calendar
# # from typing import List, Tuple
# #
# # PI_DAY_DESC = 'π Day'
# # PI_DAY_MONTH = 3
# # PI_DAY_DAY = 14
# # PI_DAY_DEFAULT_DATE_LIST = [(PI_DAY_MONTH, PI_DAY_DAY, PI_DAY_DESC)]
# #
# #
# # class InvalidYear(Exception):
# #     pass
# #
# #
# # def create_calendar(year: int, dates: List[Tuple[int, int, str]]) -> None:
# #     """Accept a list of tuples with a month, a day and a description. They will not necessarily come in date order.
# #     Print out a calendar of each month with one of the dates, followed by a line for each of the events in that month
# #     showing day of the week, day of the month then the event description, sorted by day of the week and then
# #     day of the month.
# #     Add Pie Day (3/14) as a date whether it is entered or not.
# #     If the year passed into the function is  not valid (an integer between 1 and 9999) raise an InvalidYear exception
# #
# #     An example will make this much easier!
# #     create_calendar(2000, [(1, 25, "My birthday"),
# #                        (1, 27, "e-Day"),
# #                        (1, 8, "Earth Rotation Day"),
# #                        (4, 12, "Grilled Cheese Day"),
# #                        (1, 20, "Penguin Awareness Day"),
# #                        ])
# #
# #
# #     should print-
# #
# #         January 2000
# #     Su Mo Tu We Th Fr Sa
# #                        1
# #      2  3  4  5  6  7  8
# #      9 10 11 12 13 14 15
# #     16 17 18 19 20 21 22
# #     23 24 25 26 27 28 29
# #     30 31
# #     Tuesday 25: My birthday
# #     Thursday 20: Penguin Awareness Day
# #     Thursday 27: e-Day
# #     Saturday 8: Earth Rotation Day
# #
# #          March 2000
# #     Su Mo Tu We Th Fr Sa
# #               1  2  3  4
# #      5  6  7  8  9 10 11
# #     12 13 14 15 16 17 18
# #     19 20 21 22 23 24 25
# #     26 27 28 29 30 31
# #     Tuesday 14: π Day
# #
# #              April 2000
# #     Su Mo Tu We Th Fr Sa
# #                        1
# #      2  3  4  5  6  7  8
# #      9 10 11 12 13 14 15
# #     16 17 18 19 20 21 22
# #     23 24 25 26 27 28 29
# #     30
# #     Wednesday: Grilled Cheese Day
# #
# #     :param year:
# #     :type year: int
# #     :param dates:
# #     :type dates: list of tuples, each of which has a month(int), day(int) and description (str)
# #     :return: None
# #     """
# #     if not isinstance(year, int) or not (1 < year < 9999):
# #         raise InvalidYear
# #
# #     cal = calendar.TextCalendar(firstweekday=calendar.SUNDAY)
# #     s_dates = sorted(
# #         [(mn, calendar.weekday(year, mn, dt), dt, desc) for mn, dt, desc in dates + PI_DAY_DEFAULT_DATE_LIST])
# #
# #     mm = 0
# #     this_month = []
# #     for mn, dow, dt, desc in s_dates:
# #         if mn != mm:
# #             if mm > 0:
# #                 print('')
# #             cal.prmonth(year, mn)
# #             mm = mn
# #         print(f'{calendar.day_name[dow]}: {desc}')
# #
# #     print('')

#
# from collections import defaultdict
#
# def sorted_string(word):
#     return ''.join(sorted(word))
#
# def group_anagrams(strings: list[str]) -> list[list[str]]:
#     """Group anagrams together."""
#     d = defaultdict(list)
#     for s in strings:
#         key = sorted_string(s)
#         d[key].append(s)
#     return [val for val in d.values()]
#
#
# # steps:
# """
#
# # a function that can returns a sorted string
#
# # get a dictionary (defaultdict, list)
# # key is the sorted string, value is the current string
#
# # go through the list
# if the sorted string is in the dictionary, add to the value
# else:
#     add the new key to the dict with the sorted string, value
#     as the current string
#
# return a list of the values
# # i
#
# """
#
#
#
#
# if __name__ == "__main__":
#     group_anagrams()
#
# from itertools import product
# number_mapping = {"2":["a","b","c"],
#                       "3":["d","e","f"],
#                       "4":["g","h","i"],
#                       "5":["j","k","l"],
#                       "6": ["m", "n", "o"],
#                       "7": ["p", "q", "r","s"],
#                       "8": ["t", "u", "v"],
#                       "9": ["w", "x", "y", "z"]
#                       }
# def num_str_to_letter(l:str) -> list[str]:
#     return number_mapping[l]
#
# def make_cartesian_product(a: list[str], b: list[str]) -> list[str]:
#     return list(sorted(map(lambda t: t[0]+t[1] , product(a,b))))
#
# def generate_letter_combinations(digits: str) -> list[str]:
#     """
#     Calculate all possible letter combinations of a very short phone number.
#     Input: A string of up to four digits.
#     Output: A list of strings where each string represents a valid combination of letters
#         that can be formed from the input. The strings in the output list should be sorted
#         in lexicographical order.
#     Raises: `ValueError`: If the input `digits` string contains non-digit characters or
#         has more than four digits.
#     """
#
#     """
# idea:
# make a mapping between number and letter
# a function using itertools.prod to produce all combinations
# maybe a reduce function to produce
#
#     """
#     result = ['']
#     for d in digits:
#         result = make_cartesian_product(result, num_str_to_letter(d))
#     return result
#
#
# if __name__ == "__main__":
#     generate_letter_combinations()
#
#
# digits = '23'
#
# # Pybites solution
# import itertools
# def generate_letter_combinations(digits: str) -> list[str]:
#     digit_map = {
#         "2": "abc",
#         "3": "def",
#         "4": "ghi",
#         "5": "jkl",
#         "6": "mno",
#         "7": "pqrs",
#         "8": "tuv",
#         "9": "wxyz",
#     }
#     # Step 1: Check if the input contains non-numeric digits or more than 4 digits
#     if not digits.isdigit() or len(digits) > 4:
#         raise ValueError(
#             "Input must contain only numeric digits and have a maximum length of 4."
#         )
#
#     # Step 2: Map digits to characters
#     chars = [digit_map[digit] for digit in digits]
#
#     # Step 3: Obtain all possible combinations
#     combinations = itertools.product(*chars)
#
#     # Step 4: Concatenate characters
#     result = ["".join(combination) for combination in combinations if combination]
#
#     return result
#
# list(itertools.product('ab','cd','ef'))
#
# import itertools
#
# PENNY = '1'  # use this to represent the penny
# NICKEL = '5'  # use this to represent the nickel
# DIME = '10'  # use this to represent the dime
# QUARTER = '25'  # use this to represent the quarter
#
# # combine p1 & p2
# def generate_coin_seq(cycle_list):
#     seq_length = 1001
#     cycle = itertools.cycle(cycle_list)
#     return [next(cycle) for _ in range(seq_length)]
#
#
# def coins_on_the_table():
#     """Return a sequence of all 1001 coins on the table."""
#
#     """
#     idea: Iterator, maybe cycle?
#     Python: figure out a type:
#     iterate cycle through and replace general function.
#     param: length 1001, steps, type
#     run that 4 times with penny, nickel, dime, quarter
#     """
#     s1 = [PENNY]
#     s2 = ['', NICKEL]
#     s3 = ['', '', DIME]
#     s4 = ['', '', '', QUARTER]
#     coin_list = [s2, s3, s4]
#
#     result = generate_coin_seq(s1)
#     for c in coin_list:
#         l1 = generate_coin_seq(c)
#         result = list(map(lambda x: x[1] if x[1] else x[0], zip(result, l1)))
#     return result

#
# # pybites solutions (It's beautiful)
# from itertools import cycle
#
# num_coins = 1001
# QUARTER, DIME, NICKEL, PENNY = "Q", "D", "N", "P"
#
# def coins_on_the_table():
#     """Return a sequence of all 1001 coins on the table."""
#
#     Q = cycle(["", "", "", QUARTER])
#     D = cycle(["", "", DIME])
#     N = cycle(["", NICKEL])
#     P = cycle([PENNY])
#
#     coins = []
#     for q, d, n, p, _ in zip(Q, D, N, P, range(num_coins)):
#         print(q,d,n,p,_)
#         coins.append(q or d or n or p)
#     return coins

#
# from string import ascii_uppercase
# # write a function that maps letter to number
# letter_index_dict = { letter:num  for letter, num in zip (ascii_uppercase , range(0, 26))} | {"AA": 26, "AB":27, "AC":28 }
#
# def get_letter_index(char: str):
#     return letter_index_dict[char]
#
# def convert_str_to_letters(element: str) -> list[str]:
#     index_list = []
#     ele_list = element.split(',')
#     for e in ele_list:
#         if ':' in e:
#             start, end = e.split(':')
#             start_index = get_letter_index(start.strip())
#             end_index = get_letter_index(end.strip())
#             index_list.extend(range(start_index,end_index+1))
#         else:
#             index_list.append(get_letter_index(e.strip()))
#     return index_list
#
# def convert_string_to_index(input_value: str | list[str]) -> list[int]:
#     if not input_value:
#         return []
#
#     output = []
#     if type(input_value) == str:
#         output.extend(convert_str_to_letters(input_value))
#     elif type(input_value) == list:
#         for val in input_value:
#             output.extend(convert_str_to_letters(val))
#     return output
#
#
# # Pybite solutions.
# # Interesting. char_to_index function is interesting.
# # instead of a dictionary.
# # This function calculates the index value.
#
# def convert_string_to_index(input_value: str | list[str]) -> list[int]:
#     def char_to_index(letter: str) -> int:
#         index = 0
#         for position, character in enumerate(reversed(letter.lower())):
#             index += (ord(character) - ord("a") + 1) * (26**position)
#         return index - 1
#
#     indices: list[int] = []
#
#     if not input_value:
#         return indices
#
#     if isinstance(input_value, str):
#         elements = input_value.replace(" ", "").split(",") if isinstance(input_value, str) else input_value
#     else:
#         elements = [item.replace(" ", "") for item in input_value]
#
#     for element in elements:
#         if ":" in element:
#             start_letter, end_letter = element.split(":")
#             start_index = char_to_index(start_letter)
#             end_index = char_to_index(end_letter)
#             indices.extend(range(start_index, end_index + 1))
#         else:
#             indices.append(char_to_index(element))
#
#     return indices
#


# from pathlib import Path
# def tail(path: Path, n: int):
#     """
#     Read the last n lines of the filepath passed in.
#     The tests will run this function against a 10 million line file,
#     validating its completion within 0.1 seconds.
#     """
#     chunk_size = 1000
#     current_line_count = 0
#     with open(path, "rb") as f:
#         f.seek(0, 2)
#         current_line = ''
#         while current_line_count<=n:
#             print('file handle at:', f.tell())
#             try:
#                 f.seek(-1 * chunk_size, 1)
#                 current_chunk = f.read(chunk_size).decode("utf-8")
#                 split_line = current_chunk.split('\n')
#                 num_newlines=len(split_line) - 1
#                 current_line_count += num_newlines
#                 current_line = current_chunk + current_line
#                 f.seek(-1 * chunk_size, 1)
#             except:
#                 break
#     output=current_line.split("\n")
#     return output[-n-1:-1]
#
# from abc import ABC, abstractmethod
# from sqlmodel import SQLModel, Field, create_engine, Session, select
# import csv
#
# class Book(SQLModel, table=True):
#     id: int = Field(default=None, primary_key=True)
#     title: str
#     author: str
#
# book = Book(title="The Pragmatic Programmer", author="Andrew Hunt")
# book.author
# book.title
#
# class IBookRepository(ABC):
#     @abstractmethod
#     def add(self, book: Book):
#         """Add a book to the repository"""
#
#
#     @abstractmethod
#     def get_by_title(self, title: str) -> Book | None:
#         """Retrieve a book by title"""
#
#
# class SQLBookRepository(IBookRepository):
#     def __init__(self, db_string="sqlite:///books.db"):
#         """Initialize database connection"""
#         self.engine = create_engine(db_string, echo=True)
#         SQLModel.metadata.create_all(self.engine)
#
#     def add(self, book: Book):
#         """Implement adding a book to the database"""
#         with Session(self.engine) as session:
#             session.add(book)  # Stage the object
#             session.commit()
#
#     def get_by_title(self, title: str) -> Book | None:
#         """Implement retrieving a book by title from the database"""
#         with Session(self.engine) as session:
#             # Build the query
#             statement = select(Book).where(Book.title == title)
#
#             # Execute and get the first result
#             book = session.exec(statement).first()
#             if book:
#                 return Book(id=None, title=title, author=book.author)
#             return None
#
#
# class CsvBookRepository(IBookRepository):
#     def __init__(self, file_path="books.csv"):
#         """Initialize the CSV file path"""
#         self.file_path=file_path
#
#     def add(self, book: Book):
#         """Implement adding a book to the CSV file"""
#         data = {'title': book.title, 'author': book.author}
#         field_names = ['title' , 'author']
#         with open(self.file_path, 'a+') as f:
#             writer =  csv.DictWriter(f, fieldnames=field_names)
#             writer.writerow(data)
#
#     def get_by_title(self, title: str) -> Book | None:
#         """Implement retrieving a book by title from the CSV file"""
#         with open(self.file_path, 'r') as csvfile:
#             field_names = ['title', 'author']
#             reader = csv.DictReader(csvfile, fieldnames=field_names)
#             for row in reader:
#                  if row['title'] == title:
#                      return Book(id=None, title=title, author=row['author'])
#             return None
#
# class MemoryBookRepository(IBookRepository):
#     def __init__(self):
#         """Initialize in-memory storage"""
#         self.collection = {}
#
#     def add(self, book: Book):
#         """Implement adding a book to memory"""
#         self.collection[book.title]=book
#
#     def get_by_title(self, title: str) -> Book | None:
#         """Implement retrieving a book by title from memory"""
#         return self.collection.get(title,None)

#
# from sqlmodel import Field, SQLModel, create_engine, Relationship, Session, select
#
# class WorkoutExercise(SQLModel, table=True):
#     """Link table with id, workout_id, and exercise_id fields."""
#     workout_id: int | None = Field(default =  None, foreign_key="workout.id", primary_key=True)
#     exercise_id: int | None = Field(default =  None, foreign_key="exercise.id", primary_key=True)
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     # Add exercises relationship using link_model
#     exercises: list["Exercise"]= Relationship(back_populates="workouts", link_model=WorkoutExercise)
#
# class Exercise(SQLModel, table=True):
#     """Define id, name, and workouts relationship using link_model."""
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     workouts:list["Workout"]=Relationship(back_populates="exercises", link_model=WorkoutExercise)
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def add_exercise_to_workout(workout_id: int, exercise_name: str) -> Exercise:
#     """
#     Add an exercise to a workout. Create the exercise if it doesn't exist.
#     Raise ValueError if workout not found.
#     """
#     with Session(engine) as session:
#         workout = session.exec(
#             select(Workout).where(Workout.id == workout_id)).first()
#         if not workout:
#             raise ValueError("does not exist")
#
#         exercise = session.exec(
#             select(Exercise).where(Exercise.name == exercise_name)
#         ).first()
#
#         if not exercise:
#             exercise =  Exercise(name = exercise_name, workouts=[workout])
#             session.add(exercise)
#
#         if exercise_name not in [e.name for e in workout.exercises]:
#             workout.exercises.append(exercise)
#
#         session.commit()
#         session.refresh(workout)
#         session.refresh(exercise)
#         return exercise
#
#
# def get_workout_exercises(workout_id: int) -> list[Exercise]:
#     """Get all exercises for a workout, sorted by name. Return empty list if not found."""
#
#     with Session(engine) as session:
#         workout = session.exec(
#             select(Workout).where(Workout.id == workout_id)).first()
#         if not workout:
#             return []
#         exercise_list = workout.exercises
#
#         return sorted(exercise_list, key=lambda x: x.name)
# from datetime import date
# from sqlmodel import Field, Relationship, SQLModel, create_engine, select, Session
#
# class WorkoutExercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workout_id: int | None = Field(default=None, foreign_key="workout.id")
#     exercise_id: int | None = Field(default=None, foreign_key="exercise.id")
#     # Add log_entries relationship
#     log_entries: list["LogEntry"] = Relationship(back_populates="workoutexercise")
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     exercises: list["Exercise"] = Relationship(
#         back_populates="workouts", link_model=WorkoutExercise
#     )
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     workouts: list[Workout] = Relationship(
#         back_populates="exercises", link_model=WorkoutExercise
#     )
#
#
# class LogEntry(SQLModel, table=True):
#     """
#     Add workoutexercise_id (foreign key) and workoutexercise relationship
#     instead of linking directly to workout.
#     """
#
#     id: int | None = Field(default=None, primary_key=True)
#     set_number: int
#     weight: int
#     reps: int
#     date_recorded: date = Field(default_factory=date.today)
#     workoutexercise_id :int = Field(default=None, foreign_key="workoutexercise.id")
#     workoutexercise:WorkoutExercise = Relationship(back_populates="log_entries")
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def add_log_entry(
#     workout_id: int, exercise_id: int, set_number: int, weight: int, reps: int
# ) -> LogEntry:
#     """
#     Create a log entry for a workout-exercise pair.
#     Raise ValueError if the pair doesn't exist.
#     """
#     with Session(engine) as session:
#         # Check if workout exists
#         workout = session.get(Workout, workout_id)
#         if workout is None:
#             raise ValueError(f"Workout with id {workout_id} does not exist")
#         exercise = session.get(Exercise, exercise_id)
#         if exercise is None:
#             raise ValueError(f"Exercise with id {exercise_id} does not exist")
#
#         # search for workout_exercise_id
#         statement = select(WorkoutExercise).where(
#             WorkoutExercise.workout_id == workout.id,
#             WorkoutExercise.exercise_id == exercise.id,
#         )
#         we = session.exec(statement).first()
#         if not we:
#             # Fallback: create manually if relationship didn't work
#             we = WorkoutExercise(workout_id=workout.id, exercise_id=exercise.id)
#             session.add(we)
#             session.commit()
#             session.refresh(we)
#
#         le = LogEntry(set_number=set_number, weight=weight, reps=reps,  workoutexercise_id=we.id)
#         session.add(le)
#         session.commit()
#         session.refresh(le)
#         return le
#
#
# def get_log_entries(workout_id: int, exercise_id: int) -> list[LogEntry]:
#     """
#     Get log entries for a workout-exercise pair, ordered by date then set_number.
#     Return empty list if pair not found.
#     """
#     with Session(engine) as session:
#         # Check if workout exists
#         workout = session.get(Workout, workout_id)
#         if workout is None:
#             return []
#         exercise = session.get(Exercise, exercise_id)
#         if exercise is None:
#             return []
#
#         # search for workout_exercise_id
#         statement = select(WorkoutExercise).where(
#             WorkoutExercise.workout_id == workout.id,
#             WorkoutExercise.exercise_id == exercise.id,
#         )
#         we = session.exec(statement).first()
#         if not we:
#             return []
#         entries = we.log_entries
#
#         return sorted(entries, key=lambda x:(x.date_recorded, x.set_number))
#
#
# # PyBite solution
# from datetime import date
#
# from sqlmodel import Field, Relationship, Session, SQLModel, create_engine, select
#
#
# class WorkoutExercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workout_id: int | None = Field(default=None, foreign_key="workout.id")
#     exercise_id: int | None = Field(default=None, foreign_key="exercise.id")
#     log_entries: list["LogEntry"] = Relationship(back_populates="workoutexercise")
#
#
# class Workout(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     exercises: list["Exercise"] = Relationship(
#         back_populates="workouts", link_model=WorkoutExercise
#     )
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     workouts: list[Workout] = Relationship(
#         back_populates="exercises", link_model=WorkoutExercise
#     )
#
#
# class LogEntry(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workoutexercise_id: int | None = Field(
#         default=None, foreign_key="workoutexercise.id"
#     )
#     set_number: int
#     weight: int
#     reps: int
#     date_recorded: date = Field(default_factory=date.today)
#
#     workoutexercise: WorkoutExercise | None = Relationship(back_populates="log_entries")
#
#
# sqlite_url = "sqlite:///:memory:"
# engine = create_engine(sqlite_url, echo=False)
#
#
# def create_tables() -> None:
#     SQLModel.metadata.create_all(engine)
#
#
# def add_log_entry(
#     workout_id: int, exercise_id: int, set_number: int, weight: int, reps: int
# ) -> LogEntry:
#     with Session(engine) as session:
#         # Find the WorkoutExercise pair
#         statement = select(WorkoutExercise).where(
#             WorkoutExercise.workout_id == workout_id,
#             WorkoutExercise.exercise_id == exercise_id,
#         )
#         workout_exercise = session.exec(statement).first()
#
#         if workout_exercise is None:
#             raise ValueError(
#                 f"WorkoutExercise pair (workout_id={workout_id}, "
#                 f"exercise_id={exercise_id}) does not exist"
#             )
#
#         log_entry = LogEntry(
#             workoutexercise_id=workout_exercise.id,
#             set_number=set_number,
#             weight=weight,
#             reps=reps,
#         )
#         session.add(log_entry)
#         session.commit()
#         session.refresh(log_entry)
#         return log_entry
#
#
# def get_log_entries(workout_id: int, exercise_id: int) -> list[LogEntry]:
#     with Session(engine) as session:
#         # Find the WorkoutExercise pair
#         statement = select(WorkoutExercise).where(
#             WorkoutExercise.workout_id == workout_id,
#             WorkoutExercise.exercise_id == exercise_id,
#         )
#         workout_exercise = session.exec(statement).first()
#
#         if workout_exercise is None:
#             return []
#
#         # Get log entries for this pair, ordered
#         log_statement = (
#             select(LogEntry)
#             .where(LogEntry.workoutexercise_id == workout_exercise.id)
#             .order_by(LogEntry.date_recorded, LogEntry.set_number)
#         )
#         results = session.exec(log_statement)
#         return list(results.all())


# from sqlmodel import Field, Relationship, SQLModel
# from datetime import date
#
# class WorkoutBase(SQLModel):
#     """Base model with name field. No table=True!"""
#     name:str
#
# class LogEntryBase(SQLModel):
#     """Base model with set_number, weight, reps, date_recorded. No table=True!"""
#     set_number:int
#     weight:int
#     reps:int
#     date_recorded:date = Field(default_factory=date.today)
#
#
# # Link table
# class WorkoutExercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workout_id: int | None = Field(default=None, foreign_key="workout.id")
#     exercise_id: int | None = Field(default=None, foreign_key="exercise.id")
#     log_entries: list["LogEntry"] = Relationship(back_populates="workoutexercise")
#
#
# class Workout(WorkoutBase, table=True):
#     """Inherit from WorkoutBase. Add id and exercises relationship."""
#     id: int | None = Field(default=None, primary_key=True)
#     exercises: list["Exercise"] = Relationship(
#             back_populates="workouts", link_model=WorkoutExercise
#         )
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     workouts: list[Workout] = Relationship(
#         back_populates="exercises", link_model=WorkoutExercise
#     )
#
# class LogEntry(LogEntryBase, table=True):
#     """Inherit from LogEntryBase. Add id, workoutexercise_id, and relationship."""
#     id: int | None = Field(default=None, primary_key=True)
#     workoutexercise_id: int | None = Field(
#                 default=None, foreign_key="workoutexercise.id"
#             )
#     workoutexercise: WorkoutExercise | None = Relationship(back_populates="log_entries")
#
# # API Schemas (no table=True!)
#
# class WorkoutCreate(WorkoutBase):
#     """For creating workouts - inherit from WorkoutBase."""
#     pass
#
# class WorkoutRead(WorkoutBase):
#     """For reading workouts - inherit from WorkoutBase, add id."""
#     id: int
#
#
# class LogEntryCreate(LogEntryBase):
#     """For creating log entries - inherit from LogEntryBase, add workout_id and exercise_id."""
#     workout_id:int
#     exercise_id: int
#
#
# class LogEntryRead(LogEntryBase):
#     """For reading log entries - inherit from LogEntryBase, add id."""
#     id: int
#
# class WorkoutWithExercises(WorkoutBase):
#     """Workout with its exercises - inherit from WorkoutBase, add id and exercises list."""
#     id: int
#     exercises: list
#
# #pybite solution
# from datetime import date
# from sqlmodel import Field, Relationship, SQLModel
#
#
# # Base classes (no table=True)
# class WorkoutBase(SQLModel):
#     name: str
#
#
# class LogEntryBase(SQLModel):
#     set_number: int
#     weight: int
#     reps: int
#     date_recorded: date = Field(default_factory=date.today)
#
#
# # Link table
# class WorkoutExercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workout_id: int | None = Field(default=None, foreign_key="workout.id")
#     exercise_id: int | None = Field(default=None, foreign_key="exercise.id")
#     log_entries: list["LogEntry"] = Relationship(back_populates="workoutexercise")
#
#
# # Database tables
# class Workout(WorkoutBase, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     exercises: list["Exercise"] = Relationship(
#         back_populates="workouts", link_model=WorkoutExercise
#     )
#
#
# class Exercise(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     workouts: list[Workout] = Relationship(
#         back_populates="exercises", link_model=WorkoutExercise
#     )
#
#
# class LogEntry(LogEntryBase, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     workoutexercise_id: int | None = Field(
#         default=None, foreign_key="workoutexercise.id"
#     )
#     workoutexercise: WorkoutExercise | None = Relationship(back_populates="log_entries")
#
#
# # API Schemas (no table=True)
# class WorkoutCreate(WorkoutBase):
#     pass
#
#
# class WorkoutRead(WorkoutBase):
#     id: int
#
#
# class LogEntryCreate(LogEntryBase):
#     workout_id: int
#     exercise_id: int
#
#
# class LogEntryRead(LogEntryBase):
#     id: int
#     date_recorded: date  # Non-optional for reads
#
#
# class WorkoutWithExercises(WorkoutBase):
#     id: int
#     exercises: list[Exercise] = []
#
# import re
#
# COURSE = ('Introduction 1 Lecture 01:47'
#           'The Basics 4 Lectures 32:03'
#           'Getting Technical!  4 Lectures 41:51'
#           'Challenge 2 Lectures 27:48'
#           'Afterword 1 Lecture 05:02')
# TWEET = ('New PyBites article: Module of the Week - Requests-cache '
#          'for Repeated API Calls - http://pybit.es/requests-cache.html '
#          '#python #APIs')
# HTML = ('<p>pybites != greedy</p>'
#         '<p>not the same can be said REgarding ...</p>')
#
#
# def extract_course_times(course=COURSE):
#     """Return the course timings from the passed in
#        course string. Timings are in mm:ss (minutes:seconds)
#        format, so taking COURSE above you would extract:
#        ['01:47', '32:03', '41:51', '27:48', '05:02']
#        Return this list.
#     """
#     return re.findall(r'\d{2}:\d{2}', ''.join(c for c in course))
#
#
# def get_all_hashtags_and_links(tweet=TWEET):
#     """Get all hashtags and links from the tweet text
#        that is passed into this function. So for TWEET
#        above you need to extract the following list:
#        ['http://pybit.es/requests-cache.html',
#         '#python',
#         '#APIs']
#        Return this list.
#     """
#     pattern = r'http:\/\/[-a-zA-Z0-9\.\/#]+|#\w+'
#     hashtab_list = re.findall(pattern, ''.join(t for t in tweet))
#     return hashtab_list
#
#
# def match_first_paragraph(html=HTML):
#     """Extract the first paragraph of the passed in
#        html, so for HTML above this would be:
#        'pybites != greedy' (= content of first paragraph).
#        Return this string.
#     """
#     match = re.search(r"<p>(.*?)<\/p>", html)
#     return match.group(1)
#
# # Pybite solution
# import re
#
# COURSE = ('Introduction 1 Lecture 01:47'
#           'The Basics 4 Lectures 32:03'
#           'Getting Technical!  4 Lectures 41:51'
#           'Challenge 2 Lectures 27:48'
#           'Afterword 1 Lecture 05:02')
# TWEET = ('New PyBites article: Module of the Week - Requests-cache '
#          'for Repeated API Calls - http://pybit.es/requests-cache.html '
#          '#python #APIs')
# HTML = ('<p>pybites != greedy</p>'
#         '<p>not the same can be said REgarding ...</p>')
#
#
# def extract_course_times(course=COURSE):
#     """Return the course timings from the passed in
#        course string. Timings are in mm:ss (minutes:seconds)
#        format, so taking COURSE above you would extract:
#        ['01:47', '32:03', '41:51', '27:48', '05:02']
#        Return this list.
#     """
#     return re.findall(r'\d+:\d+', course)
#
#
# def get_all_hashtags_and_links(tweet=TWEET):
#     """Get all hashtags and links from the tweet text
#        that is passed into this function. So for TWEET
#        above you need to extract the following list:
#        ['http://pybit.es/requests-cache.html',
#         '#python',
#         '#APIs']
#        Return this list.
#     """
#     return re.findall(r'((?:#|http)\S+)', tweet)
#
#
# def match_first_paragraph(html=HTML):
#     """Extract the first paragraph of the passed in
#        html, so for HTML above this would be:
#        'pybites != greedy' (= content of first paragraph).
#        Return this string.
#     """
#     return re.sub(r'^<p>(.*?)</p>.*$', r'\1', html)

#
# class Account:
#
#     def __init__(self, name, start_balance=0):
#         self.name = name
#         self.start_balance = start_balance
#         self._transactions = []
#
#     @property
#     def balance(self):
#         return self.start_balance + sum(self._transactions)
#
#     # add dunder methods below
#     def __add__(self, other):
#         if type(other) != int:
#             raise TypeError
#         self._transactions.append(other)
#
#     def __sub__(self, other):
#         if type(other) != int:
#             raise TypeError
#         self._transactions.append(-1 * other)
#
#     def __len__(self):
#         return len(self._transactions)
#     def __gt__(self, other):
#         return self.balance > other.balance
#     def __ge__(self, other):
#         return self.balance >= other.balance
#     def __lt__(self, other):
#         return self.balance < other.balance
#     def __le__(self, other):
#         return self.balance <= other.balance
#     def __eq__(self, other):
#         return self.balance == other.balance
#     def __getitem__(self, index):
#         return self._transactions[index]
#
#
#     def __str__(self):
#         return f"{self.name} account - balance: {self.balance}"
#
# class Account:
#
#     def __init__(self):
#         self._transactions = []
#
#     @property
#     def balance(self):
#         return sum(self._transactions)
#
#     def __add__(self, amount):
#         self._transactions.append(amount)
#
#     def __sub__(self, amount):
#         self._transactions.append(-amount)
#
#     # add 2 dunder methods here to turn this class
#     # into a 'rollback' context manager
#
#     def __enter__(self):
#         self._transaction_copy =  self._transactions.copy()
#         return self
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         if self.balance<0:
#             self._transactions = self._transaction_copy
#
# import os
# import re
# from difflib import SequenceMatcher
# from itertools import combinations
# from urllib.request import urlretrieve
#
# # prep
# TAG_HTML = re.compile(r'<category>([^<]+)</category>')
# TMP = os.getenv("TMP", "/tmp")
# TEMPFILE = os.path.join(TMP, 'feed')
# MIN_TAG_LEN = 10
# IDENTICAL = 1.0
# SIMILAR = 0.95
#
# urlretrieve(
#     'https://bites-data.s3.us-east-2.amazonaws.com/tags.xml',
#     TEMPFILE
# )
#
#
# def _get_tags(tempfile=TEMPFILE):
#     """Helper to parse all tags from a static copy of PyBites' feed,
#        providing this here so you can focus on difflib"""
#     with open(tempfile) as f:
#         content = f.read().lower()
#     # take a small subset to keep it performant
#     tags = TAG_HTML.findall(content)
#     tags = [tag for tag in tags if len(tag) > MIN_TAG_LEN]
#     return set(tags)
#
#
# def get_similarities(tags=None):
#     """Should return a list of similar tag pairs (tuples)"""
#     tags = tags or _get_tags()
#     # do your thing ...
#     cut_off = 0.8
#     return [ (s1,s2)   for s1, s2 in combinations(tags,2) if SequenceMatcher(None, s1,s2).ratio() > cut_off  ]
#
#
# input_len = len(tags)
# tag_list = list(tags)
# cut_off = 0.8
# result = []
# for i in range(input_len):
#     for j in range(i+1,input_len):
#         s1,s2 = tag_list[i], tag_list[j]
#         if SequenceMatcher(None, s1, s2).ratio() > cut_off:
#             result.append((s1, s2))
# print(len(result))
#
# # Pybite solution
# def get_similarities(tags=None):
#     """Should return a list of similar tag pairs (tuples)"""
#     tags = tags or _get_tags()
#     for pair in product(tags, tags):
#         # bonus: better performance (shaved a second off pytest for me)
#         if pair[0][0] != pair[1][0]:
#             continue
#
#         similarity = SequenceMatcher(None, *pair).ratio()
#         if SIMILAR < similarity < IDENTICAL:
#             yield pair
#
# from abc import ABC, abstractmethod
#
# class Challenge(ABC):
#     def __init__(self, number, title):
#         self.number = number
#         self.title = title
#
#     @abstractmethod
#     def verify(self, result):
#         pass
#
#     @property
#     @abstractmethod
#     def pretty_title(self):
#         pass
#
# class BlogChallenge(Challenge):
#     def __init__(self, number, title, merged_prs):
#         super().__init__(number, title)
#         self.merged_prs = merged_prs
#
#     def verify(self, result):
#         return result in self.merged_prs
#
#     @property
#     def pretty_title(self):
#         return f'PCC{self.number} - {self.title}'
#
#
# class BiteChallenge(Challenge):
#     def __init__(self, number, title, result):
#         super().__init__(number, title)
#         self.result = result
#
#     def verify(self, result):
#         return self.result == result
#
#     @property
#     def pretty_title(self):
#         return f"Bite {self.number}. {self.title}"
# class Matrix:
#
#     def __init__(self, values):
#         self.values = values
#
#     def __repr__(self):
#         return f'<Matrix values="{self.values}">'
#
#     def __matmul__(self, other):
#         return Matrix([[self.values[0][0] * other.values[0][0] + self.values[0][1] * other.values[1][0],
#                  self.values[0][0] * other.values[0][1] + self.values[0][1] * other.values[1][1]],
#                 [self.values[1][0] * other.values[0][0] + self.values[1][1] * other.values[1][0],
#                  self.values[1][0] * other.values[0][1] + self.values[1][1] * other.values[1][1]]])
#
#     def __rmatmul__(self, other):
#         return self.__matmul__(other)
#
#     def __imatmul__(self, other):
#         self.values= self.__matmul__(other).values
#         return self
#
# # Pybite solution
# class Matrix:
#
#     def __init__(self, values):
#         self.values = values
#         self.col = len(values[0])
#         self.row = len(values)
#
#     def __matmul__(self, other):
#         if self.col != other.row:
#             raise ValueError(('Numbers rows first matrix != number columns '
#                              'second matrix'))
#
#         result = [[0 for row in range(other.col)]
#                   for col in range(self.row)]
#
#         for i in range(self.row):
#             for j in range(other.col):
#                 for k in range(self.col):
#                     res = self.values[i][k] * other.values[k][j]
#                     result[i][j] += res
#
#         return Matrix(result)
#
#     def __rmatmul__(self, other):
#         return self.__matmul__(other)
#
#     def __imatmul__(self, other):
#         self.values = self.__matmul__(other).values
#         return self
#
#     def __repr__(self):
#         return f'<Matrix values="{self.values}">'
#
# from collections import namedtuple
# from datetime import datetime
#
# Transaction = namedtuple(
#     'Transaction',
#     'giver points date',
#     defaults=(None, None, datetime.now()))
#
#
# class User:
#     def __init__(self, name):
#         self.name = name
#         self._transactions = []
#         self._fans = []
#
#
#     def __add__(self, other):
#         self._transactions.append(other.points)
#         if other.giver not in self._fans:
#             self._fans.append(other.giver)
#         return self
#
#     @property
#     def karma(self):
#         return sum(self._transactions)
#
#     @property
#     def points(self):
#         return self._transactions
#
#     @property
#     def fans(self):
#         return len(self._fans)
#
#     def __str__(self):
#         fan_str = 'fan' if self.fans==1 else 'fans'
#         return f'{self.name} has a karma of {self.karma} and {self.fans} {fan_str}'
#
# from string import ascii_lowercase
#
# PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
# ALPHABET = list(ascii_lowercase)
#
# def bst_helper(seq:list, target:str|int ,starting_idx:int):
#     if len(seq)==0:
#         return None
#     if len(seq)==1:
#         if seq[0]==target:
#             return starting_idx
#         else:
#             return None
#     mid_idx = len(seq) // 2
#     if  target >= seq[mid_idx]:
#         return bst_helper(seq[mid_idx:], target, starting_idx + mid_idx)
#     else:
#         return bst_helper(seq[0:mid_idx], target, starting_idx)
#
# def binary_search(sequence, target):
#     return bst_helper(seq=sequence,target=target, starting_idx=0)
#
#
# # Pybite solution #1
# import string
# def binary_search(sequence, target):
#     start = 0
#     end = len(sequence)
#
#     while start <= end:
#         midp = (end + start) // 2
#
#         if sequence[midp] == target:
#             return midp
#
#         if sequence[midp] < target:
#             start = midp + 1
#             continue
#
#         if sequence[midp] > target:
#             end = midp - 1
#             continue
#
#     return None
#
# # Pybite solution #2
# def binary_search(sequence, target):
#     result = None
#     half = len(sequence) // 2
#
#     if sequence[half] != target:
#         if half == 0:
#             return result
#         if sequence[half] > target:
#             result = binary_search(sequence[:half], target)
#         if sequence[half] < target:
#             result = binary_search(sequence[half:], target)
#             if result != None:
#                 result = half + result
#     else:
#         return half
#     return result
#
# import random
#
# MAX_GUESSES = 5
# START, END = 1, 20
#
#
# def get_random_number():
#     """Get a random number between START and END, returns int"""
#     return random.randint(START, END)
#
#
# class Game:
#     """Number guess class, make it callable to initiate game"""
#
#     def __init__(self, _max_tries: int =5):
#         """Init _guesses, _answer, _win to set(), get_random_number(), False"""
#         self._guesses=[]
#         self._answer=get_random_number()
#         self._max_tries=_max_tries
#         self._win=False
#         self._guess_count=0
#         #print(f"Answer: {self._answer}")
#
#     def guess(self):
#         """Ask user for input, convert to int, raise ValueError outputting
#            the following errors when applicable:
#            'Please enter a number'
#            'Should be a number'
#            'Number not in range'
#            'Already guessed'
#            If all good, return the int"""
#         number = input("Please enter a number")
#         if number is None:
#             print("Please enter a number")
#             raise ValueError
#
#         else:
#             try:
#                 input_number = int(number)
#                 self._guess_count+=1
#             except ValueError:
#                 print("Should be a number")
#                 raise ValueError
#             if not (1<=input_number<=20):
#                 print("Number not in range")
#                 raise ValueError
#             elif input_number in self._guesses:
#                 print('Already guessed')
#                 raise ValueError
#
#             self._validate_guess(input_number)
#             return input_number
#
#     def _validate_guess(self, guess:int):
#         """Verify if guess is correct, print the following when applicable:
#            {guess} is correct!
#            {guess} is too low
#            {guess} is too high
#            Return a boolean"""
#         self._guesses.append(guess)
#         if guess==self._answer:
#             print(f"{guess} is correct!")
#             self._win=True
#             return True
#         elif guess<self._answer:
#             print(f"{guess} is too low")
#             return False
#         else:
#             print(f"{guess} is too high")
#             return False
#
#
#     def __call__(self):
#         """Entry point / game loop, use a loop break/continue,
#            see the tests for the exact win/lose messaging"""
#
#         while not self._win and self._guess_count<self._max_tries:
#             try:
#                 self.guess()
#             except ValueError as e:
#                 pass
#
#         if self._win:
#             print(f'It took you {len(self._guesses)} guesses')
#         else:
#             print(f"Guessed 5 times, answer was {self._answer}")
#
# if __name__ == '__main__':
#     game = Game()
#     game()

# Pybites solution
# import random
#
# MAX_GUESSES = 5
# START, END = 1, 20
#
#
# def get_random_number():
#     """Get a random number between START and END, returns int"""
#     return random.randint(START, END)
#
#
# class Game:
#     """Number guess class, make it callable to initiate game"""
#
#     def __init__(self):
#         """Init _guesses, _answer, _win to set(), get_random_number(), False"""
#         self._guesses = set()
#         self._answer = get_random_number()
#         self._win = False
#
#     def guess(self):
#         """Ask user for input, convert to int, raise ValueError outputting
#            the following errors when applicable:
#            'Please enter a number'
#            'Should be a number'
#            'Number not in range'
#            'Already guessed'
#            If all good, return the int"""
#         guess = input(f'Guess a number between {START} and {END}: ')
#         if not guess:
#             raise ValueError('Please enter a number')
#
#         try:
#             guess = int(guess)
#         except ValueError:
#             raise ValueError('Should be a number')
#
#         if guess not in range(START, END+1):
#             raise ValueError('Number not in range')
#
#         if guess in self._guesses:
#             raise ValueError('Already guessed')
#
#         self._guesses.add(guess)
#         return guess
#
#     def _validate_guess(self, guess):
#         """Verify if guess is correct, print the following when applicable:
#            {guess} is correct!
#            {guess} is too low
#            {guess} is too high
#            Return a boolean"""
#         if guess == self._answer:
#             print(f'{guess} is correct!')
#             return True
#         else:
#             high_or_low = 'low' if guess < self._answer else 'high'
#             print(f'{guess} is too {high_or_low}')
#             return False
#
#     @property
#     def num_guesses(self):
#         return len(self._guesses)
#
#     def __call__(self):
#         """Entry point / game loop, use a loop break/continue,
#            see the tests for the exact win/lose messaging"""
#         while len(self._guesses) < MAX_GUESSES:
#             try:
#                 guess = self.guess()
#             except ValueError as ve:
#                 print(ve)
#                 continue
#
#             win = self._validate_guess(guess)
#             if win:
#                 guess_str = self.num_guesses == 1 and "guess" or "guesses"
#                 print(f'It took you {self.num_guesses} {guess_str}')
#                 self._win = True
#                 break
#         else:
#             # else on while/for = anti-pattern? do find it useful in this case!
#             print(f'Guessed {MAX_GUESSES} times, answer was {self._answer}')
#
#
# if __name__ == '__main__':
#     game = Game()
#     game()
#
# from collections import namedtuple
# from datetime import date
# from time import struct_time
#
# import feedparser
#
# FEED = 'https://bites-data.s3.us-east-2.amazonaws.com/all.rss.xml'
#
# Entry = namedtuple('Entry', 'date title link tags')
#
#
# def _convert_struct_time_to_dt(stime : struct_time):
#     """Convert a time.struct_time as returned by feedparser into a
#     datetime.date object, so:
#     time.struct_time(tm_year=2016, tm_mon=12, tm_mday=28, ...)
#     -> date(2016, 12, 28)
#     """
#     return date(year=stime.tm_year, month=stime.tm_mon, day=stime.tm_mday)
#
#
# def get_feed_entries(feed=FEED):
#     """Use feedparser to parse PyBites RSS feed.
#        Return a list of Entry namedtuples (date = date, drop time part)
#     """
#     d=feedparser.parse(feed)
#     entries = d['entries']
#     result = []
#     for entry in entries:
#         date_var=_convert_struct_time_to_dt(entry.get('published_parsed'))
#         title=entry['title']
#         link=entry['link']
#         tags_list=[tag['term'].lower() for tag in entry['tags']]
#         result.append(Entry(date=date_var, title=title, link=link, tags=tags_list))
#     return result
#
# def _search_helper(t1: str, t2:str) -> bool:
#     return t1.lower() == t2.lower()
#
# def _in_list(s:str, s_list:list[str])->bool:
#     for element in s_list:
#         if _search_helper(element, s):
#             return True
#     return False
#
#
# def filter_entries_by_tag(search :str, entry:Entry) ->bool:
#     """Check if search matches any tags as stored in the Entry namedtuple
#        (case insensitive, only whole, not partial string matches).
#        Returns bool: True if match, False if not.
#        Supported searches:
#        1. If & in search do AND match,
#           e.g. flask&api should match entries with both tags
#        2. Elif | in search do an OR match,
#           e.g. flask|django should match entries with either tag
#        3. Else: match if search is in tags
#     """
#     tags = entry.tags
#
#     if '&' in search :
#         search_list = search.split('&')
#         return all([ _in_list(s,tags) for s in search_list])
#
#     elif '|' in search:
#         search_list = search.split('|')
#         return any([ _in_list(s,tags) for s in search_list])
#     else:
#         return _in_list(search,tags)
#
#
# def main():
#     """Entry point to the program
#        1. Call get_feed_entries and store them in entries
#        2. Initiate an infinite loop
#        3. Ask user for a search term:
#
#           - if enter was hit (empty string), print 'Please provide a search term'
#           - if 'q' was entered, print 'Bye' and exit/break the infinite loop
#        4. Filter/match the entries (see filter_entries_by_tag docstring)
#        5. Print the title of each match ordered by date ascending
#        6. Secondly, print the number of matches: 'n entries matched'
#           (use entry if only 1 match)
#     """
#     entries = get_feed_entries()
#     search_term = input('Please provide a search term')
#
#     while search_term !='q':
#         if not search_term:
#             print("Please provide a search term")
#         elif search_term=='q':
#             break
#         else:
#             match_list=[]
#             for entry in entries:
#                 if filter_entries_by_tag(search_term,entry):
#                     match_list.append(entry)
#             sorted_list=sorted(match_list,key=lambda x: x.date)
#             for item in sorted_list:
#                 print(item.title)
#             if len(sorted_list)==1:
#                 print("1 entry matched")
#             else:
#                 print(f"{len(sorted_list)} entries matched")
#
#         search_term = input('Please provide a search term')
#     print("Bye")
#
# if __name__ == '__main__':
#     main()
#
#
# ## Pybite solution:
# from collections import namedtuple
# from datetime import date
#
# import feedparser
#
# FEED = 'https://bites-data.s3.us-east-2.amazonaws.com/all.rss.xml'
#
# Entry = namedtuple('Entry', 'date title link tags')
#
#
# def _convert_struct_time_to_dt(stime):
#     """Convert a time.struct_time as returned by feedparser into a
#     datetime.date object, so:
#     time.struct_time(tm_year=2016, tm_mon=12, tm_mday=28, ...)
#     -> date(2016, 12, 28)
#     """
#     return date(year=stime.tm_year, month=stime.tm_mon, day=stime.tm_mday)
#
#
# def get_feed_entries(feed=FEED):
#     """Use feedparser to parse PyBites RSS feed.
#        Return a list of Entry namedtuples (date = date, drop time part)
#     """
#     for entry in feedparser.parse(feed)['entries']:
#         dt = _convert_struct_time_to_dt(entry.published_parsed)
#         yield Entry(date=dt,
#                     title=entry.title,
#                     link=entry.link,
#                     tags={tag.term.lower() for tag in entry.tags})
#
#
# def filter_entries_by_tag(search, entry):
#     """Check if search matches any tags as stored in the Entry namedtuple
#        (case insensitive, only whole, not partial string matches).
#        Returns bool: True if match, False if not.
#        Supported searches:
#        1. If & in search do AND match,
#           e.g. flask&api should match entries with both tags
#        2. Elif | in search do an OR match,
#           e.g. flask|django should match entries with either tag
#        3. Else: match if search is in tags
#     """
#     if '&' in search:
#         return all(term.strip().lower() in entry.tags
#                    for term in search.split('&'))
#
#     elif '|' in search:
#         return any(term.strip().lower() in entry.tags
#                    for term in search.split('|'))
#
#     return search.lower() in entry.tags
#
#
# def main():
#     """Entry point to the program
#        1. Call get_feed_entries and store them in entries
#        2. Initiate an infinite loop
#        3. Ask user for a search term:
#           - if enter was hit (empty string), print 'Please provide a search term'
#           - if 'q' was entered, print 'Bye' and exit/break the infinite loop
#        4. Filter/match the entries (see filter_entries_by_tag docstring)
#        5. Print the title of each match ordered by date ascending
#        6. Secondly, print the number of matches: 'n entries matched'
#           (use entry if only 1 match)
#     """
#     entries = sorted(get_feed_entries(), key=lambda x: x.date)
#
#     while True:
#         search = input('\nSearch for (q for exit): ')
#
#         if not search:
#             print('Please provide a search term')
#             continue
#
#         if search == 'q':
#             print('Bye')
#             break
#
#         matches = 0
#         for entry in entries:
#             if filter_entries_by_tag(search, entry):
#                 matches += 1
#                 print(entry.title)
#
#         entry_str = matches == 1 and "entry" or "entries"
#         print(f'\n{matches} {entry_str} matched "{search}"')
#
#
# if __name__ == '__main__':
#     main()
# from collections.abc import Generator
# import itertools
# COL_WIDTH = 20
#
# def str_generator(str1:str)->Generator[str, None, None]:
#     parts=str1.split()
#     current_str=''
#     for part in parts:
#         if len(current_str)==0:
#             current_str = part
#         elif len(current_str)+len(part)+1>COL_WIDTH:
#             yield current_str
#             current_str = part
#         else:
#             current_str+=' ' + part
#     yield current_str
#
# def tuple_to_str(element):
#     current_str=''
#     for e in element:
#         if e is None:
#             e=''
#         current_str += f"{e:<{COL_WIDTH+1}}"
#     return current_str
#
#
# def text_to_columns(text):
#     """Split text (input arg) to columns, the amount of double
#        newlines (\n\n) in text determines the amount of columns.
#        Return a string with the column output like:
#        line1\nline2\nline3\n ... etc ...
#        See also the tests for more info."""
#
#     # Break into columns
#     columns = text.split('\n\n')
#     # Convert each column into a generator
#     output2 = map(str_generator, columns)
#     # Iterate over the generators in parallel
#     k = itertools.zip_longest(*output2)
#     output=''
#     for ele in k:
#         output+=tuple_to_str(ele) + '\n'
#     return output
#
#
#
# # Pybite solution #1
# from itertools import zip_longest
# import textwrap
#
# COL_WIDTH = 20
# PADDING = 5
#
#
# def _format(row):
#     return " ".join(['{c:{w}}'.format(c=col, w=COL_WIDTH+PADDING)
#                      for col in row])
#
#
# def text_to_columns(text):
#     """Split text (input arg) to columns, the amount of double
#        newlines (\n\n) in text determines the amount of columns.
#        Return a string with the column output like:
#        line1\nline2\nline3\n ... etc ...
#        See also the tests for more info."""
#     cols = []
#     for paragraph in text.split("\n\n"):
#         col_lines = textwrap.fill(paragraph, width=COL_WIDTH).split("\n")
#         cols.append(col_lines)
#
#     output = []
#     # need zip_longest otherwise text will get lost
#     for row in zip_longest(*cols, fillvalue=''):
#         output.append(_format(row))
#
#     return "\n".join(output)
#
# # Solution #2
# from itertools import zip_longest
# from textwrap import wrap
#
# COL_WIDTH = 20
# COL_PAD = 5
#
#
# def text_to_columns(text: str) -> str:
#     """Split text (input arg) to columns, the amount of double
#     newlines (\n\n) in text determines the amount of columns.
#     Return a string with the column output like:
#     line1\nline2\nline3\n ... etc ...
#     See also the tests for more info."""
#     lines = [tuple(wrap(line, COL_WIDTH)) for line in text.splitlines() if line]
#     columnized = ""
#     for line in zip_longest(*lines, fillvalue=""):
#         row = ""
#         for column in line:
#             row += f"{column: <{COL_WIDTH + COL_PAD}}"
#         columnized += row.rstrip()
#     return columnized

#
# import argparse
# from collections import namedtuple
#
# Item = namedtuple('Item', 'product price craving')
#
# class Groceries:
#
#     def __init__(self, items=None):
#         """This cart can be instantiated with a list of namedtuple
#            items, if not provided use an empty list"""
#         self._items = items if items is not None else []
#
#     def show(self, items=None):
#         """Print a simple table of cart items with total at the end"""
#         items = items if items is not None else self
#         for item in items:
#             product = f'{item.product}'
#             if item.craving:
#                 product += ' (craving)'
#             print(f'{product:<30} | {item.price:>3}')
#         self._print_total(items)
#
#     def _print_total(self, items):
#         """Calculate and print total price of cart"""
#         total = sum(item.price for item in items)
#         print('-' * 36)
#         print(f'{"Total":<30} | {total:>3}')
#
#     def add(self, new_item):
#         """Add a new item to cart, exceptions left out for simplicity"""
#         self._items.append(new_item)
#         self.show()
#
#     def delete(self, product):
#         """Delete item matching 'product', raises IndexError
#            if no item matches"""
#         for i, item in enumerate(self):
#             if item.product == product:
#                 self._items.pop(i)
#                 break
#         else:
#             raise IndexError(f'{product} not in cart')
#         self.show()
#
#     def search(self, search):
#         """Filters items matching insensitive 'contains' search, and passes
#            them to show for printing"""
#         items = [item for item in self if search.lower()
#                  in item.product.lower()]
#         self.show(items)
#
#     @property
#     def due(self):
#         return sum(item.price for item in self)
#
#     def __len__(self):
#         """The len of cart"""
#         return len(self._items)
#
#     def __getitem__(self, index):
#         """Making the class iterable (cart = Groceries() -> cart[1] etc)
#            without this dunder I would get 'TypeError: 'Cart' object does
#            not support indexing' when trying to index it"""
#         return self._items[index]
#
#
# def create_parser():
#     """TODO 1
#        Create an ArgumentParser object giving it the required options,
#        note that the options are mutually exclusive.
#        Returns a argparse.ArgumentParser object"""
#
#     parser = argparse.ArgumentParser()
#     group = parser.add_mutually_exclusive_group(required=True)
#     group.add_argument("-a", "--add", nargs=3,
#                        help="add item providing name (str), price (int), and craving (bool)")
#     group.add_argument("-d", "--delete", help="delete a product by name (str)")
#     group.add_argument("-s", "--search", help="search items by name")
#     group.add_argument("-l","--list", action='store_true', help="show itmes in cart")
#
#     return parser
#
#
# def handle_args(args=None, cart=None):
#     """TODO 2
#        Receives args and cart and performs the add/delete/list/search
#        operations on cart:
#        - If args not provided create a parser object and retrieve the args
#        - If cart not provided make a Groceries object with 0 or more items
#        Modifies the cart object, no return"""
#     if args is None:
#         parser = create_parser()
#         args = parser.parse_args()
#
#     if cart is None:
#         cart = Groceries()
#
#     # different crud operations - please complete ...
#
#     if args.list:
#         cart.show()
#     elif args.delete:
#         cart.delete(args.delete)
#     elif args.search:
#         cart.search(args.search)
#     elif args.add:
#         product = args.add[0]
#         price = int(args.add[1])
#         craving = True if args.add[2].lower()=='true' else False
#         cart.add(Item(product, price, craving))
#
#
# # Pybite solution
# import argparse
# from collections import namedtuple
#
# Item = namedtuple('Item', 'product price craving')
#
#
# class Groceries:
#
#     def __init__(self, items=None):
#         """This cart can be instantiated with a list of namedtuple
#            items, if not provided use an empty list"""
#         self._items = items if items is not None else []
#
#     def show(self, items=None):
#         """Print a simple table of cart items with total at the end"""
#         items = items if items is not None else self
#         for item in items:
#             product = f'{item.product}'
#             if item.craving:
#                 product += ' (craving)'
#             print(f'{product:<30} | {item.price:>3}')
#         self._print_total(items)
#
#     def _print_total(self, items):
#         """Calculate and print total price of cart"""
#         total = sum(item.price for item in items)
#         print('-' * 36)
#         print(f'{"Total":<30} | {total:>3}')
#
#     def add(self, new_item):
#         """Add a new item to cart, exceptions left out for simplicity"""
#         self._items.append(new_item)
#         self.show()
#
#     def delete(self, product):
#         """Delete item matching 'product', raises IndexError
#            if no item matches"""
#         for i, item in enumerate(self):
#             if item.product == product:
#                 self._items.pop(i)
#                 break
#         else:
#             raise IndexError(f'{product} not in cart')
#         self.show()
#
#     def search(self, search):
#         """Filters items matching insensitive 'contains' search, and passes
#            them to show for printing"""
#         items = [item for item in self if search.lower()
#                  in item.product.lower()]
#         self.show(items)
#
#     @property
#     def due(self):
#         return sum(item.price for item in self)
#
#     def __len__(self):
#         """The len of cart"""
#         return len(self._items)
#
#     def __getitem__(self, index):
#         """Making the class iterable (cart = Groceries() -> cart[1] etc)
#            without this dunder I would get 'TypeError: 'Cart' object does
#            not support indexing' when trying to index it"""
#         return self._items[index]
#
#
# def create_parser():
#     """TODO 1
#        Create an ArgumentParser object giving it the required options,
#        note that the options are mutually exclusive.
#        Returns a argparse.ArgumentParser object"""
#     parser = argparse.ArgumentParser()
#
#     group = parser.add_mutually_exclusive_group()
#     group.add_argument("-l", "--list", action="store_true",
#                        help='show items in cart')
#     group.add_argument("-s", "--search", nargs=1,
#                        help='search items by name')
#     group.add_argument("-a", "--add", nargs=3,
#                        help=('add item providing name (str), '
#                              'price (int), and craving (bool)'))
#     group.add_argument("-d", "--delete", nargs=1,
#                        help='delete a product by name (str)')
#
#     return parser
#
#
# def handle_args(args=None, cart=None):
#     """TODO 2
#        Receives args and cart and performs the add/delete/list/search
#        operations on cart:
#        - If args not provided create a parser object and retrieve the args
#        - If cart not provided make a Groceries object with 0 or more items
#        Modifies the cart object, no return"""
#     if args is None:
#         parser = create_parser()
#         args = parser.parse_args()
#
#     if cart is None:
#         cart = Groceries()
#
#     # different crud operations
#     if args.list:
#         cart.show()
#
#     if args.search:
#         search = args.search[0]
#         cart.search(search)
#
#     if args.add:
#         product, price, craving = args.add
#         craving = craving.lower() == 'true'  # hm bool cast did not work
#         # could do * splash but need proper types
#         item = Item(product=product, price=int(price),
#                     craving=craving)
#         cart.add(item)
#
#     if args.delete:
#         product = args.delete[0]
#         cart.delete(product)
#
#
# if __name__ == '__main__':
#     handle_args()
#
# from collections import namedtuple
# from string import ascii_uppercase
# from itertools import zip_longest, product
# import random
#
# ACTIONS = ['draw_card', 'play_again',
#            'interchange_cards', 'change_turn_direction']
# NUMBERS = range(1, 5)
#
# PawCard = namedtuple('PawCard', 'card action')
#
# def create_paw_deck(n=8):
#     if n > 26:
#         raise ValueError
#     all_cards =[suit+str(num) for suit, num in product(ascii_uppercase[0:n], NUMBERS)]
#
#     # Shuffle the deck
#     random.shuffle(all_cards)
#
#     # make a list of actions
#     actions_list = ACTIONS * (n//4)
#     paw_cards = [PawCard(card,action) for card, action in zip_longest(all_cards, actions_list, fillvalue=None)]
#     random.shuffle(paw_cards)
#     return paw_cards
#
# from collections import namedtuple
# from itertools import cycle, islice
# from time import sleep
#
# State = namedtuple('State', 'color command timeout')
#
#
# def traffic_light():
#     """Returns an itertools.cycle iterator that
#        when iterated over returns State namedtuples
#        as shown in the Bite's description"""
#     red = State(color='red', command='Stop', timeout=2)
#     green = State(color='green', command='Go', timeout=2)
#     amber = State(color='amber', command='Caution', timeout=0.5)
#     return cycle([red, green, amber])
#
#
# if __name__ == '__main__':
#     # print a sample of 10 states if run as standalone program
#     for state in islice(traffic_light(), 10):
#         print(f'{state.command}! The light is {state.color}')
#         sleep(state.timeout)
#
# ## Pybite solutions:
# from collections import namedtuple
# from itertools import cycle, islice
# from time import sleep
#
# State = namedtuple('State', 'color command timeout')
#
#
# def traffic_light():
#     """Returns an itertools.cycle iterator that
#        when iterated over returns State namedtuples
#        as shown in the Bite's description"""
#     colors = ['red', 'green', 'amber']
#     command = ['Stop', 'Go', 'Caution']
#     timings = (2, 2, 0.5)
#     return cycle([State(*s) for s in
#                   zip(colors, command, timings)])
#
#
# if __name__ == '__main__':
#     # print a sample of 10 states if run as standalone program
#     for state in islice(traffic_light(), 10):
#         print(f'{state.command}! The light is {state.color}')
#         sleep(state.timeout)
#
# import re
# from string import punctuation
#
# def has_timestamp(text):
#     """Return True if text has a timestamp of this format:
#        2014-07-03T23:30:37"""
#     return bool(re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}', text))
#
#
# def is_integer(number):
#     """Return True if number is an integer"""
#     return type(number)==int
#
#
# def has_word_with_dashes(text):
#     """Returns True if text has one or more words with dashes"""
#     return bool(re.search(r'\S-\S', text))
#
#
# def remove_all_parenthesis_words(text):
#     """Return text but without any words or phrases in parenthesis:
#        'Good morning (afternoon)' -> 'Good morning' (so don't forget
#        leading spaces)"""
#     return re.sub(r' \(\S+\)' , '', text)
#
#
#
#
# def split_string_on_punctuation(text):
#     """Split on ?!.,; - e.g. "hi, how are you doing? blabla" ->
#        ['hi', 'how are you doing', 'blabla']
#        (make sure you strip trailing spaces)"""
#     # Get all puntuations
#     table = str.maketrans(punctuation, ','*len(punctuation))
#     # make translation table to ','
#     new_text = text.translate(table)
#     # split on , and return
#     return [words.strip() for words in new_text.split(',') if words]
#
# def remove_duplicate_spacing(text):
#     """Replace multiple spaces by one space"""
#     return ' '.join(text.split())
#
#
# def has_three_consecutive_vowels(word):
#     """Returns True if word has at least 3 consecutive vowels"""
#
#     consecutive_count = 0
#     last_position = -1
#     for index, letter in enumerate(word):
#         if letter.lower() in 'aeiou':
#             if last_position == index -1:
#                 consecutive_count += 1
#             last_position = index
#         else:
#             consecutive_count=0
#         if consecutive_count >= 2:
#             return True
#     return False
#
#     # Another idea:
#     # make a translation table of aeiou => *, and * => ,
#     # translate the string
#     # Use re to look for *** pattern
#
#
# def convert_emea_date_to_amer_date(date):
#     """Convert dd/mm/yyyy (EMEA date format) to mm/dd/yyyy
#        (AMER date format)"""
#     if '/' in date:
#         d,m,y = date.split('/')
#         return f"{m}/{d}/{y}"
#     return date
#
# # pybite solutions:
# import re
#
#
# def has_timestamp(text):
#     """Return True if text has a timestamp of this format:
#        2014-07-03T23:30:37"""
#     return re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}', text)
#
#
# def is_integer(number):
#     """Return True if number is an integer"""
#     return re.match(r'-?\d+$', str(number))
#
#
# def has_word_with_dashes(text):
#     """Returns True if text has one or more words with dashes"""
#     return re.search(r'\w+-\w+', text)
#
#
# def remove_all_parenthesis_words(text):
#     """Return text but without any words or phrases in parenthesis:
#        'Good morning (afternoon)' -> 'Good morning' (so don't forget
#        leading spaces)"""
#     # .*? for non-greedy version
#
#     return re.sub(r' +\(.*?\)', r'', text)
#
#
# def split_string_on_punctuation(text):
#     """Split on ?!.,; - e.g. "hi, how are you doing? blabla" ->
#        ['hi', 'how are you doing', 'blabla']
#        (make sure you strip trailing spaces)"""
#     bits = re.split(r'[?!.,;]', text)
#     return [bit.strip() for bit in bits if bit.strip()]
#
#
# def remove_duplicate_spacing(text):
#     """Replace multiple spaces by one space"""
#     return re.sub(r' +', r' ', text)
#
#
# def has_three_consecutive_vowels(word):
#     """Returns True if word has at least 3 consecutive vowels"""
#     return re.search(r'[aeiou]{3,}', word, re.IGNORECASE)
#
#
# def convert_emea_date_to_amer_date(date):
#     """Convert dd/mm/yyyy (EMEA date format) to mm/dd/yyyy
#        (AMER date format)"""
#
#     # Cool solution su
#
#     return re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\2/\1/\3', date)
#
# from itertools import cycle
#
# def get_weekdays(calendar_output):
#     """Receives a multiline Unix cal output and returns a mapping (dict) where
#        keys are int days and values are the 2 letter weekdays (Su Mo Tu ...)"""
#
#     cal_lines=calendar_output.strip().split("\n")
#     last_line = cal_lines[-1]
#     last_line_splits = last_line.split()
#     days =['Su', 'Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa']
#     # The starting day
#     last_day_day_of_week = days[len(last_line_splits)-1]
#     days_reverse = days[::-1]
#
#     starting_index = days_reverse.index(last_day_day_of_week)
#     shifted = days_reverse[starting_index::] + days_reverse[0:starting_index]
#
#     # a list of days counting backward
#     last_day_of_month = int(calendar_output.strip().split()[-1])
#     dates = [d for d in range(last_day_of_month,0,-1)]
#     return { date:day_of_week for day_of_week, date in zip( cycle(shifted), dates)}
#
#
#
# calendar_output = """    January 1986
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30 31
# """
#
#
# # Pybite solution
# import re
#
# def get_weekdays(calendar_output):
#     """Receives a multiline Unix cal output and returns a mapping (dict) where
#        keys are int days and values are the 2 letter weekdays (Su Mo Tu ...)"""
#     lines = calendar_output.split("\n")
#     day_names = lines[1].split()  # day names are on 2nd row
#     day_rows = lines[2:-1]  # ignore last blank line
#
#
#     # Findall is powerful, because you can get multiple occurrences,
#     # and multiple patterns.
#     weekdays = {}
#     for line in day_rows:
#         day_slots = re.findall(r'(\s{2}|\s\d|\d\d)\s?', line)
#         for name, num in zip(day_names, day_slots):
#             if num.strip():  # ignore empty slots (empty = Falsy)
#                 weekdays[int(num)] = name
#
#     return weekdays
#
#
# # solution 2
#
# from textwrap import wrap
#
# # ok. This is really cool!!!!
# def get_weekdays(calendar_output: str) -> dict[int, str]:
#     """Receives a multiline Unix cal output and returns a mapping (dict) where
#     keys are int days and values are the 2 letter weekdays (Su Mo Tu ...)"""
#     lines = calendar_output.splitlines()
#     weekdays = lines[1].split()
#     mapping = {}
#     for line in lines[2:]:
#         for i, date in enumerate(wrap(line, 3, drop_whitespace=False)):
#             if date := date.strip():
#                 mapping[int(date)] = weekdays[i]
#     return mapping
#
# from functools import singledispatch
#
# @singledispatch
# def count_down(data_type):
#     # Check types
#     if type(data_type) not in (int, str, list, dict, tuple, set, float):
#         raise ValueError
#
# @count_down.register(str)
# def print_str(str1):
#     for i in range(len(str1)):
#         print(str1[0:len(str1)-i])
#
# @count_down.register(int)
# def print_int(num):
#     print_str(str(num))
#
# @count_down.register(range)
# def print_range(r):
#     print_int_list(list(r))
#
# @count_down.register(list)
# def print_int_list(lst):
#     if type(lst[0])==int:
#         str1 = ''.join([str(i) for i in lst])
#         print_str(str1)
#     elif type(lst[0])==str:
#         str1 = ''.join(lst)
#         print_str(str1)
#
# @count_down.register(tuple)
# def print_int_list(lst):
#     if type(lst[0])==int:
#         str1 = ''.join([str(i) for i in lst])
#         print_str(str1)
#     elif type(lst[0])==str:
#         str1 = ''.join(lst)
#         print_str(str1)
#
# @count_down.register(set)
# def print_int_set(s):
#     print_int_list(list(s))
#
# @count_down.register(float)
# def print_float(f):
#     print_str(str(f))
#
# @count_down.register(dict)
# def print_int_dict(dic):
#
#     #dic = {1: 'one', 2: 'two', 3: 'three', 4: 'four'},
#     num_dict = {
#         'one':1,
#         'two':2,
#         'three':3,
#         'four':4,
#         'five':5,
#         'six':6,
#         'seven':7,
#         'eight':8,
#         'nine':9,
#         'ten':10
#     }
#     new_list = [ num_dict[val.lower()] for val in dic.values() ]
#     print_int_list(new_list)
#
# # Pybite solution:
#
# @singledispatch
# def count_down(data_type):
#     # default behavior
#     raise ValueError(f'{type(data_type).__name__.title()} is not supported')
#
#
# def display_output(data: list):
#     counter = len(data)
#     while counter:
#         print(''.join([str(item) for item in data[:counter]]))
#         counter -= 1
#
#
# @count_down.register(int)
# @count_down.register(float)
# @count_down.register(str)
# def _(arg):
#     display_output(list(str(arg)))
#
#
# @count_down.register(set)
# @count_down.register(range)
# @count_down.register(list)
# @count_down.register(tuple)
# @count_down.register(dict)
# def _(arg):
#     display_output(list(arg))
#
# SCORES = [10, 50, 100, 175, 250, 400, 600, 800, 1000]
# RANKS = 'white yellow orange green blue brown black paneled red'.split()
# BELTS = dict(zip(SCORES, RANKS))
#
#
# class NinjaBelt:
#
#     def __init__(self, score=0):
#         self._score = score
#         self._last_earned_belt = None
#
#     def _get_belt(self, new_score):
#         """Might be a useful helper"""
#         for point, belt in BELTS.items():
#             if new_score >= point:
#                 self._last_earned_belt=belt
#             else:
#                 break
#         return self._last_earned_belt
#
#     def _get_score(self):
#         return self._score
#
#
#     def _set_score(self, new_score):
#         if type(new_score)!=int:
#             raise ValueError("Score takes an int")
#
#         if new_score < self._score:
#             raise ValueError("Cannot lower score")
#
#         if new_score > self._score:
#             self._score = new_score
#
#             if self._last_earned_belt != self._get_belt(new_score):
#                 print(f'Congrats, you earned {new_score} points obtaining the PyBites Ninja {self._last_earned_belt.title()} Belt', end='')
#
#             else:
#                 print(f"Set new score to {new_score}")
#
#     score = property(_get_score, _set_score)
#
# from collections import Counter
# from contextlib import contextmanager
# from datetime import date
# from time import time
#
# OPERATION_THRESHOLD_IN_SECONDS = 2.2
# ALERT_THRESHOLD = 3
# ALERT_MSG = 'ALERT: suffering performance hit today'
#
# violations = Counter()
#
# def get_today():
#     """Making it easier to test/mock"""
#     return date.today()
#
#
# @contextmanager
# def timeit():
#     start = time()
#
#     try:
#         yield None
#     finally:
#         end = time()
#         diff_time = end -  start
#
#         if diff_time >= OPERATION_THRESHOLD_IN_SECONDS:
#             violations[get_today()] += 1
#
#         if violations[get_today()]>=ALERT_THRESHOLD:
#             print(ALERT_MSG)
#
# from random import choice
#
# defeated_by = dict(paper='scissors',
#                    rock='paper',
#                    scissors='rock')
# lose = '{} beats {}, you lose!'
# win = '{} beats {}, you win!'
# tie = 'tie!'
#
#
# def _get_computer_move():
#     """Randomly select a move"""
#     return choice(['scissors', 'paper', 'rock'])
#
#
# def _get_winner(computer_choice, player_choice):
#     """Return above lose/win/tie strings populated with the
#        appropriate values (computer vs player)"""
#     if computer_choice ==  player_choice:
#         return tie
#     elif defeated_by[computer_choice]==player_choice:
#         return win.format(player_choice, computer_choice)
#     else:
#         return lose.format(computer_choice, player_choice)
#
#
# def game():
#     """Game loop, receive player's choice via the generator's
#        send method and get a random move from computer (_get_computer_move).
#        Raise a StopIteration exception if user value received = 'q'.
#        Check who wins with _get_winner and print its return output."""
#
#     while True:
#         received = yield
#         if received == 'q':
#             return
#         elif received not in ('scissors', 'paper', 'rock'):
#             print("Invalid input")
#             continue
#         print(_get_winner(_get_computer_move(),received))

# Pybite solution
# from random import choice
#
# defeated_by = dict(paper='scissors',
#                    rock='paper',
#                    scissors='rock')
# lose = '{} beats {}, you lose!'
# win = '{} beats {}, you win!'
# tie = 'tie!'
#
#
# def _get_computer_move():
#     """Randomly select a move"""
#     return choice(list(defeated_by.keys()))
#
#
# def _get_winner(computer_choice, player_choice):
#     """Return above lose/win/tie strings populated with the
#        appropriate values (computer vs player)"""
#     if computer_choice == defeated_by[player_choice]:
#         return lose.format(computer_choice, player_choice)
#     elif player_choice == defeated_by[computer_choice]:
#         return win.format(player_choice, computer_choice)
#     return tie
#
#
# def game():
#     """Game loop, receive player's choice via the generator'
#        send method, raise StopIteration if value received = 'q',
#        get random move for computer, print _get_winner output"""
#     print('Welcome to Rock-paper-scissors')
#     while True:
#         # using this order for the test mocking to work
#         player_choice = (yield)  # receives from send
#         computer_choice = _get_computer_move()
#
#         if player_choice == 'q':
#             raise StopIteration
#
#         if player_choice not in defeated_by.keys():
#             print('Invalid choice')
#             continue
#
#         output = _get_winner(computer_choice, player_choice)
#         print(output)
#
# from collections import namedtuple
# import os
# import pickle
# import urllib.request
# import re
#
# # prework
# # download pickle file and store it in a tmp file
# pkl_file = 'pycon_videos.pkl'
# data = f'https://bites-data.s3.us-east-2.amazonaws.com/{pkl_file}'
# tmp = os.getenv("TMP", "/tmp")
# pycon_videos = os.path.join(tmp, pkl_file)
# urllib.request.urlretrieve(data, pycon_videos)
#
# # the pkl contains a list of Video namedtuples
# Video = namedtuple('Video', 'id title duration metrics')
#
#
#
# def load_pycon_data(pycon_videos=pycon_videos):
#     """Load the pickle file (pycon_videos) and return the data structure
#        it holds"""
#     with open(pycon_videos, mode='rb') as f:
#         pycon_data = pickle.load(f)
#     return pycon_data
#
#
# def get_most_popular_talks_by_views(videos):
#     """Return the pycon video list sorted by viewCount"""
#     return sorted(videos, key=lambda x: int(x.metrics['viewCount']),reverse=True)
#
#
#
# def get_most_popular_talks_by_like_ratio(videos):
#     """Return the pycon video list sorted by most likes relative to
#        number of views, so 10 likes on 175 views ranks higher than
#        12 likes on 300 views. Discount the dislikeCount from the likeCount.
#        Return the filtered list"""
#     return sorted(videos, key=lambda x:   (int(x.metrics['likeCount']) - int(x.metrics['dislikeCount']) ) / int(x.metrics['viewCount']),reverse=True)
#
#
# def get_hour_min(duration):
#     pattern = r"PT(?P<hour>\d+)H(?P<min>\d+)M"
#     match = re.search(pattern, duration)
#     if match:
#         return int(match.group('hour'))*60+int(match.group('min'))
#     return 0
#
#
#
# def get_talks_gt_one_hour(videos):
#     """Filter the videos list down to videos of > 1 hour"""
#     return [v for v in videos if get_hour_min(v.duration)]
#
#
# def get_min(duration):
#     pattern = r"PT(?P<min>\d+)M"
#     match = re.search(pattern, duration)
#     if match and int(match.group('min'))<24:
#         return 1
#     return 0
#
# def get_talks_lt_twentyfour_min(videos):
#     """Filter videos list down to videos that have a duration of less than
#        24 minutes"""
#     return [v for v in videos if get_min(v.duration)]
#
# # pybite solution
# from collections import namedtuple
# import os
# import pickle
# import re
# import urllib.request
#
# # prework
# # download pickle file and store it in a tmp file
# pkl_file = 'pycon_videos.pkl'
# data = f'https://bites-data.s3.us-east-2.amazonaws.com/{pkl_file}'
# tmp = os.getenv("TMP", "/tmp")
# pycon_videos = os.path.join(tmp, pkl_file)
# urllib.request.urlretrieve(data, pycon_videos)
#
# # the pkl contains a list of Video namedtuples
# Video = namedtuple('Video', 'id title duration metrics')
#
#
# def load_pycon_data(pycon_videos=pycon_videos):
#     """Load the pickle file (pycon_videos) and return the data structure
#        it holds"""
#     with open(pycon_videos, 'rb') as f:
#         return pickle.load(f)
#
#
# def _rating(metrics):
#     """Get like/view ratio (discount dislikes)"""
#     views = int(metrics.get('viewCount', 0))
#     dislikes = int(metrics.get('dislikeCount', 0))
#     likes = int(metrics.get('likeCount', 0)) - dislikes
#     return likes/views
#
#
# def get_most_popular_talks_by_views(videos):
#     """Return the pycon video list sorted by viewCount"""
#     for vid in sorted(videos,
#                       key=lambda v: int(v.metrics.get('viewCount')),
#                       reverse=True):
#         yield vid
#
#
# def get_most_popular_talks_by_like_ratio(videos):
#     """Return the pycon video list sorted by most likes relative to
#        number of views, so 10 likes on 175 views ranks higher than
#        12 likes on 300 views. Discount the dislikeCount from the likeCount.
#        Return the filtered list"""
#     for vid in sorted(videos,
#                       key=lambda v: _rating(v.metrics),
#                       reverse=True):
#         yield vid
#
#
# def get_talks_gt_one_hour(videos):
#     """Filter the videos list down to videos of > 1 hour"""
#     return [vid for vid in videos if 'H' in vid.duration]
#
#
# def _is_lt_n_min(duration, n=24):
#     """Helper to determine if a video is less than n minutes"""
#     if 'H' in duration:
#         return False
#
#     seconds_limit = n*60
#
#     pat = re.compile(r'^PT(\d+)M(?:(\d+)S)?$')
#     m = pat.match(duration)
#     mm, ss = m.groups()
#
#     total_seconds = int(mm) * 60 + (ss and int(ss) or 0)
#
#     return total_seconds < seconds_limit
#
#
# def get_talks_lt_twentyfour_min(videos):
#     """Filter videos list down to videos that have a duration of less than
#        24 minutes"""
#     return [vid for vid in videos if _is_lt_n_min(vid.duration)]
#
# DOWN, UP, LEFT, RIGHT = '⇓', '⇑', '⇐', '⇒'
# START_VALUE = 1
#
#
# def get_matrix(grid):
#     result = []
#     for l in grid.split('\n'):
#         if l == '':
#             continue
#         elif '|' not in l:
#
#             filtered = [int(c) for c in l.split(' ') if c not in ('', '-') and c != []]
#             result.append(filtered)
#     return result
#
# def get_direction( p1, p2):
#     if p2[0] > p1[0]:
#         direction = DOWN
#     elif p2[0] < p1[0]:
#         direction = UP
#     elif p2[1] > p1[1]:
#         direction = RIGHT
#     elif p2[1] < p1[1]:
#         direction = LEFT
#     else:
#         raise ValueError("Cannot detect direction!!")
#     return direction
#
# def print_sequence_route(grid, start_coordinates=None):
#     """Receive grid string, convert to 2D matrix of ints, find the
#        START_VALUE coordinates and move through the numbers in order printing
#        them.  Each time you turn append the grid with its corresponding symbol
#        (DOWN / UP / LEFT / RIGHT). See the TESTS for more info."""
#
#     mat = get_matrix(grid)
#     dim = len(mat)
#
#     # a dictionary of positions
#     int_positions = {mat[i][j]: (i, j) for j in range(dim) for i in range(dim)}
#
#     # print out the direction:
#     last_direction = RIGHT
#     for key in range(1, max(int_positions.keys())):
#         print(key, end=' ')
#         next_direction = get_direction(int_positions[key], int_positions[key + 1])
#         if next_direction != last_direction:
#             print(next_direction)
#             last_direction = next_direction
#     print(f"{key+1}")
#
# # Pybite solution
# from collections import namedtuple
# import re
#
# DOWN, UP, LEFT, RIGHT = '⇓', '⇑', '⇐', '⇒'
# START_VALUE = 1
#
# Move = namedtuple('Move', 'axis direction offset')
# # x = vertical (first list), y = horizontal (move in row = nested list)
# POSSIBLE_MOVES = [Move('|', DOWN, (1, 0)),
#                   Move('|', UP, (-1, 0)),
#                   Move('-', LEFT, (0, -1)),
#                   Move('-', RIGHT, (0, 1))]
#
#
# def _make_grid(grid):
#     """Turn grid string into 2D array of ints"""
#     for row in grid.strip().splitlines():
#         if not row[0].isdigit():
#             continue
#         yield [int(n) for n in re.split(r'[- ]+', row)]
#
#
# def _get_starting_point(grid):
#     """Get coordinates of starting point (cell with START_VALUE)"""
#     for x, row in enumerate(grid):
#         for y, val in enumerate(row):
#             if val == START_VALUE:
#                 return (x, y)
#     raise RuntimeError(f'{START_VALUE} not found in grid')
#
#
# def print_sequence_route(grid, start_coordinates=None):
#     """Receive grid string, convert to 2D matrix of ints, find the
#        START_VALUE coordinates and move through the numbers in order printing
#        them.  Each time you turn append the grid with its corresponding symbol
#        (DOWN / UP / LEFT / RIGHT). See the TESTS for more info."""
#     if isinstance(grid, str):
#         grid = list(_make_grid(grid))
#
#     if start_coordinates is None:
#         start_coordinates = _get_starting_point(grid)
#
#     size_grid = sum(len(row) for row in grid)
#     vertical, horizontal = start_coordinates
#
#     previous_value, previous_move = START_VALUE, None
#     print(START_VALUE, end=' ')
#
#     while True:
#         for move in POSSIBLE_MOVES:
#             axis, direction, (vert_move, hor_move) = move
#             try:
#                 new_value = grid[vertical + vert_move][horizontal + hor_move]
#             except IndexError:  # grid boundaries
#                 continue
#
#             if new_value - previous_value == 1:
#                 if previous_move and previous_move.axis != move.axis:
#                     print(move.direction)
#                 print(new_value, end=' ')
#
#                 vertical += vert_move
#                 horizontal += hor_move
#                 previous_value, previous_move = new_value, move
#
#         if new_value == size_grid:  # end grid
#             break
#
# # nice snippet: https://gist.github.com/tonybruess/9405134
# from collections import namedtuple
# import re
#
# social_platforms = """Twitter
#   Min: 1
#   Max: 15
#   Can contain: a-z A-Z 0-9 _
#
# Facebook
#   Min: 5
#   Max: 50
#   Can contain: a-z A-Z 0-9 .
#
# Reddit
#   Min: 3
#   Max: 20
#   Can contain: a-z A-Z 0-9 _ -
# """
#
# # note range is of type range and regex is a re.compile object
# Validator = namedtuple('Validator', 'range regex')
#
#
# def parse_social_platforms_string():
#     """Convert the social_platforms string above into a dict where
#        keys = social platformsname and values = validator namedtuples"""
#
#     sm_dict = {}
#     for line in social_platforms.split("\n"):
#         if re.search(r"^\S", line):
#             key = line.strip()
#         elif match:= re.search(r"^\s+Min: (?P<min>\d+)", line):
#             minimum = int(match.group('min'))
#
#         elif match:= re.search(r"^\s+Max: (?P<max>\d+)", line):
#             maximum = int(match.group('max'))
#
#         elif match := re.search(r"^\s+Can contain: (?P<reg>.+)", line):
#             reg =match.group('reg')
#             rules = reg.strip().split()
#             patt_str = r'^['
#             for r in rules:
#                 if re.search('.-.', r):
#                     patt_str += r
#                 else:
#                     patt_str = patt_str + "\\"
#                     patt_str += r
#             patt_str += f"]{{{minimum},{maximum}}}$"
#             regex = re.compile(f"{patt_str}")
#         else:
#             sm_dict[key] = Validator(range(minimum, maximum), regex)
#     return sm_dict
# #
#
# def validate_username(platform, username):
#     """Receives platforms(Twitter, Facebook or Reddit) and username string,
#        raise a ValueError if the wrong platform is passed in,
#        return True/False if username is valid for entered platform"""
#     all_validators = parse_social_platforms_string()
#     if platform not in all_validators.keys():
#         raise ValueError
#     p = all_validators[platform]
#     return re.search(p.regex, username)
#
# # Thoughts:
# # Big lesson:
# # work flow: parse string / config file => obj / dict
#
#
#
# # Pybite solution
#
# def parse_social_platforms_string():
#     """Convert the social_platforms string above into a dict where
#        keys = social platformsname and values = validator namedtuples"""
#     platforms = social_platforms.split('\n\n')
#     return dict(_parse_platformstext(nw) for nw in platforms)
#
#
# def _parse_platformstext(text):
#     """Helper to parse a block of platformstext, returns platform name
#        and Validator namedtuple"""
#     lines = text.split('\n')
#     name = lines[0].strip()
#
#     min_ = int(lines[1].split(': ')[1])
#     max_ = int(lines[2].split(': ')[1]) + 1  # upper range is exclusive
#
#     char_classes = lines[3].split(': ')[1].replace(' ', '').replace('.', '\.')
#     regex = f'^[{char_classes}]+$'  # one or more and make sure start to end
#
#     return name, Validator(range(min_, max_), re.compile(regex))
#
#
# def validate_username(platform, username):
#     """Receives platforms(Twitter, Facebook or Reddit) and username string,
#        raise a ValueError if the wrong platform is passed in,
#        return True/False if username is valid for entered platform"""
#     all_validators = parse_social_platforms_string()
#     validator = all_validators.get(platform)
#
#     if not validator:
#         raise ValueError('Not a valid platform')
#
#     if len(username) not in validator.range:
#         return False
#
#     return validator.regex.match(username)
#
#
# # Cleaner solution:
# from collections import namedtuple
# import re
#
# social_platforms = """Twitter
#   Min: 1
#   Max: 15
#   Can contain: a-z A-Z 0-9 _
#
# Facebook
#   Min: 5
#   Max: 50
#   Can contain: a-z A-Z 0-9 .
#
# Reddit
#   Min: 3
#   Max: 20
#   Can contain: a-z A-Z 0-9 _ -
# """
#
# # note range is of type range and regex is a re.compile object
# Validator = namedtuple('Validator', 'range regex')
#
#
# def parse_social_platforms_string():
#     """Convert the social_platforms string above into a dict where
#        keys = social platform's name and values = validator namedtuples"""
#     result = {}
#
#     min = max = 0
#     name = regex = ''
#     for line in social_platforms.splitlines():
#         if line.strip():
#             if 'Min:' in line:
#                 min = int(line.split(':')[1])
#             elif 'Max:' in line:
#                 max = int(line.split(':')[1])
#             elif 'Can contain:' in line:
#                 regex = ''.join(line.split(':')[1].split())
#             else:
#                 name = line.strip()
#
#         if min and max and name and regex:
#             result[name] = Validator(range(min, max + 1), re.compile(f'^[{regex}]{{{min},{max}}}$'))
#
#     return result
#
#
# def validate_username(platform, username):
#     """Receives platforms(Twitter, Facebook or Reddit) and username string,
#        raise a ValueError if the wrong platform is passed in,
#        return True/False if username is valid for entered platform"""
#     all_validators = parse_social_platforms_string()
#
#     if platform not in all_validators:
#         raise ValueError(f'unknown platform: {platform}')
#
#     # it's not absolutely necessary to check the length of the input string, b/c the regex does that too
#     # if len(username) not in all_validators[platform].range:
#     #     return False
#
#     matches = all_validators[platform].regex.match(username)
#     return matches is not None
#
# import re
#
#
# # has both upper and lower case
# def upper_lower(password:str)->int:
#     return int(bool(re.search('[a-z][A-Z]|[A-Z][a-z]',password)))
#
# # has both upper and lower case
# def char_and_1_num(password:str)->int:
#     return int(bool(re.search('\d.*[a-zA-Z]|[a-zA-Z].*\d',password)))
#
# def has_special_char(password:str)->int:
#     return int(bool(re.search('\W',password)))
#
#
# def length_8(password:str)->int:
#     return int(len(password)>=8)
#
#
# def has_repeated_char(password:str)->int:
#     if len(password)>=8:
#         print(f"Repeated: {bool(re.search(r'(.)\1', password))} ")
#         return int(not bool(re.search(r'(.)\1',password)))
#     return 0
#
# def password_complexity(password):
#     """Input: password string, calculate score according to 5 criteria in bite,
#        return: score int"""
#     function_list = [upper_lower, char_and_1_num, has_special_char,
#                      length_8, has_repeated_char]
#
#     return sum([f(password) for f in function_list])
#
#
# # Pybite solution
# import re
#
#
# def password_complexity(password):
#     """Input: password string, calculate score according to 5 criteria in bite,
#        return: score int"""
#     score = 0
#
#     if re.search(r'[A-Z]+', password) and re.search(r'[a-z]+', password):
#         score += 1
#
#     if re.search(r'[a-z]+', password.lower()) and re.search(r'\d+', password):
#         score += 1
#
#     if re.search('[^A-Za-z0-9]+', password):
#         score += 1
#
#     if len(password) >= 8:
#         score += 1
#
#     # and now the most tricky one:
#     if len(password) >= 8 and not re.search(r'(.)(\1{1,})', password):
#         score += 1
#
#     return score
#
#
# from collections import Counter
# import csv
# import re
# import requests
# from typing import NamedTuple
#
#
# class Character(NamedTuple):
#     pid: str
#     name: str
#     sid: str
#     align: str
#     sex: str
#     appearances: str
#     year: str
#
#
# MARVEL_CSV = "https://raw.githubusercontent.com/pybites/marvel_challenge/master/marvel-wikia-data.csv"  # noqa E501
#
#
# def _get_csv_data() -> str:
#     """Download the Marvel CSV data and return its decoded content as a string.
#
#     Returns:
#         str: The raw CSV data content as a UTF-8 decoded string.
#     """
#     with requests.Session() as session:
#         return session.get(MARVEL_CSV).content.decode("utf-8")
#
#
# def _load_data() -> list[Character]:
#     """Convert the Marvel CSV data into a list of Character namedtuples.
#
#     Returns:
#         list[Character]: A list of Character namedtuples parsed from the CSV file.
#     """
#     content = _get_csv_data()
#     reader = csv.DictReader(content.splitlines(), delimiter=",")
#     characters = [
#         Character(
#             pid=row["page_id"],
#             name=re.sub(r"(.*?)\(.*", r"\1", row["name"]).strip(),
#             sid=row["ID"],
#             align=row["ALIGN"],
#             sex=row["SEX"],
#             appearances=row["APPEARANCES"],
#             year=row["Year"],
#         )
#         for row in reader
#     ]
#     return characters
#
#
# characters = _load_data()
#
#
# def most_popular_characters(
#     characters: list[Character] = characters, top: int = 5
# ) -> list[str]:
#     """Get the most popular characters by the number of appearances.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#         top (int): The number of top characters to return. Defaults to 5.
#
#     Returns:
#         list[str]: A list of names of the top `n` most popular characters.
#     """
#     appearance_dict = { c.pid:((int(c.appearances) ,c.name ) if c.appearances.strip() else (0 ,c.name ))
#                         for c in characters}
#     sorted_appearance=dict(sorted(appearance_dict.items(),key=lambda item: int(item[1][0]), reverse=True))
#
#     return [sorted_appearance[c][1] for index, c in enumerate(sorted_appearance) if index<top]
#
#
#
# def max_and_min_years_new_characters(
#     characters: list[Character] = characters,
# ) -> tuple[str, str]:
#     """Determine the years with the most and the least new Marvel characters introduced.
#
#     In cases where multiple years have the same number of new characters,
#     the most recent year is chosen.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#
#     Returns:
#         tuple[str, str]: A tuple containing the year with the most and the year with the least new characters.
#     """
#     c=Counter([c.year  for c in characters if c.year])
#     return (c.most_common()[0][0] , c.most_common()[-1][0])
#
#
# def get_percentage_female_characters(characters: list[Character] = characters) -> float:
#     """Calculate the percentage of female characters across all appearances.
#
#     Characters without a specified gender (i.e., missing or other) are ignored.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#
#     Returns:
#         float: The percentage of female characters, rounded to two decimal places.
#     """
#     c = Counter([c.sex for c in characters ])
#     return round(c['Female Characters']*100 / (c['Male Characters']+c['Female Characters'] + (c['Agender Characters']) + (c['Genderfluid Characters'])),2)
#
# #pybite solutions
#
# def most_popular_characters(
#     characters: list[Character] = characters, top: int = 5
# ) -> list[str]:
#     """Get the most popular characters by the number of appearances.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#         top (int): The number of top characters to return. Defaults to 5.
#
#     Returns:
#         list[str]: A list of names of the top `n` most popular characters.
#     """
#     appearances = (
#         character for character in characters if character.appearances.isdigit()
#     )
#     top_characters = sorted(
#         appearances, key=lambda x: int(x.appearances), reverse=True
#     )[:top]
#     return [character.name for character in top_characters]
#
#
# def max_and_min_years_new_characters(
#     characters: list[Character] = characters,
# ) -> tuple[str, str]:
#     """Determine the years with the most and the least new Marvel characters introduced.
#
#     In cases where multiple years have the same number of new characters,
#     the most recent year is chosen.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#
#     Returns:
#         tuple[str, str]: A tuple containing the year with the most and the year with the least new characters.
#     """
#     most_common = Counter(
#         character.year for character in characters if character.year
#     ).most_common()
#     return most_common[0][0], most_common[-1][0]
#
#
# def get_percentage_female_characters(characters: list[Character] = characters) -> float:
#     """Calculate the percentage of female characters across all appearances.
#
#     Characters without a specified gender (i.e., missing or other) are ignored.
#
#     Args:
#         characters (list[Character]): The list of Character namedtuples.
#
#     Returns:
#         float: The percentage of female characters, rounded to two decimal places.
#     """
#     sexes = Counter(character.sex for character in characters if character.sex)
#     female_percentage = (sexes["Female Characters"] / sum(sexes.values())) * 100
#     return round(female_percentage, 2)
#
#

#
# import sys
# import unicodedata
#
#
# START_EMOJI_RANGE = 100000  # estimate
#
#
# def what_means_emoji(emoji):
#     """Receives emoji and returns its meaning,
#        in case of a TypeError return 'Not found'"""
#     try:
#         return unicodedata.name(emoji)
#     except TypeError:
#         return 'Not found'
#
#
# def _make_emoji_mapping():
#     """Helper to make a mapping of all possible emojis:
#        - loop through range(START_EMOJI_RANGE, sys.maxunicode +1)
#        - return dict with keys=emojis, values=names"""
#
#     emoji_mapping={}
#     for c in range(START_EMOJI_RANGE,sys.maxunicode + 1):
#         try:
#             name = what_means_emoji(chr(c))
#             emoji_mapping[chr(c)]=name.lower()
#         except ValueError:
#             pass
#     return emoji_mapping
#
#
# def find_emoji(term):
#     """Return emojis and their texts that match (case insensitive)
#        term, print matches to console"""
#     term = term.lower()
#
#     emoji_mapping = _make_emoji_mapping()
#     for key, val in emoji_mapping.items():
#         if term in val:
#             print(f"{key} {val}")
#
#
# # Pybite solution
# import sys
# import unicodedata
#
#
# START_EMOJI_RANGE = 100000  # estimate
#
#
# def what_means_emoji(emoji):
#     """Receives emoji and returns its meaning,
#        in case of a TypeError return 'Not found'"""
#     try:
#         return unicodedata.name(emoji)
#     except TypeError:
#         return 'Not found'
#
#
# def _make_emoji_mapping():
#     """Helper to make a mapping of all possible emojis:
#        - loop through range(START_EMOJI_RANGE, sys.maxunicode +1)
#        - return dict with keys=emojis, values=names"""
#     # upper limit: https://stackoverflow.com/a/14246025
#     for i in range(START_EMOJI_RANGE, sys.maxunicode + 1):
#         char = chr(i)
#         try:
#             # https://stackoverflow.com/a/25707257
#             yield char, unicodedata.name(char)
#         except (TypeError, ValueError):
#             continue
#
#
# def find_emoji(term):
#     """Return emojis and their texts that match (case insensitive)
#        term, print matches to console"""
#     term = term.lower()
#     emojis = _make_emoji_mapping()
#
#     for emoji, text in emojis:
#         if term in text.lower():
#             print(f'{text.title():<60} | {emoji}')
#
#
# if __name__ == '__main__':
#     # can easily be turned in cli utility
#     if len(sys.argv) == 1:
#         while True:
#             term = input('\nWhat emoji do you want? ')
#             if term == 'q':
#                 print('Bye')
#                 sys.exit(0)
#             find_emoji(term)
#
#     elif len(sys.argv) != 2:
#         print(f'Usage: {sys.argv[0]} search-term')
#         sys.exit(1)
#     else:
#         term = sys.argv[1]
#         find_emoji(term)
# import re
#
# output = """
#                                        mohh@SERENiTY
#  MMMMMMMMMMMMMMMMMMMMMMMMMmds+.        OS: Mint 19 tara
#  MMm----::-://////////////oymNMd+'     Kernel: x86_64 Linux 4.15.0-34-generic
#  MMd      /++                -sNMd:    Uptime: 1d 4m
#  MMNso/'  dMM    '.::-. .-::.' .hMN:   Packages: 2351
#  ddddMMh  dMM   :hNMNMNhNMNMNh: 'NMm   Shell: zsh 5.4.2
#      NMm  dMM  .NMN/-+MMM+-/NMN' dMM   Resolution: 1366x768
#      NMm  dMM  -MMm  'MMM   dMM. dMM   DE: Cinnamon 3.8.9
#      NMm  dMM  -MMm  'MMM   dMM. dMM   WM: Muffin
#      NMm  dMM  .mmd  'mmm   yMM. dMM   WM Theme: Linux Mint (Mint-Y)
#      NMm  dMM'  ..'   ...   ydm. dMM   GTK Theme: Mint-Y [GTK2/3]
#      hMM- +MMd/-------...-:sdds  dMM   Icon Theme: Mint-Y
#      -NMm- :hNMNNNmdddddddddy/'  dMM   Font: Noto Sans 9
#       -dMNs-''-::::-------.''    dMM   CPU: AMD A10-7400P Radeon R6, 10 Compute Cores 4C+6G @ 4x 2.5GHz [101.0°C]
#        '/dMNmy+/:-------------:/yMMM   GPU: AMD KAVERI (DRM 2.50.0 / 4.15.0-34-generic, LLVM 6.0.0)
#           ./ydNMMMMMMMMMMMMMMMMMMMMM   RAM: 1886MiB / 6915MiB
#              \.MMMMMMMMMMMMMMMMMMM
# """
#
#
# def sysinfo_scrape(output):
#     """Scrapes the output from screenfetch and returns a dictionary"""
#
#     params = [ 'OS', 'Kernel', 'Uptime', 'Packages', 'Shell',
#             'Resolution', 'DE', 'WM', 'WM Theme', 'GTK Theme', 'Icon Theme',
#             'Font', 'CPU', 'GPU', 'RAM']
#     info_dict={}
#     for line in output.split("\n"):
#         if match:=re.search(r"\w+@\w+",line):
#             info_dict['Name']= match.group()
#         else:
#             for p in params:
#                 if p+':' in line:
#                     info_dict[p]=line.split(":")[-1].strip()
#     return info_dict
#
# # pybite solution
#
# def sysinfo_scrape(output):
#     """Scrapes the output from screenfetch and returns a dictionary"""
#     start = [l.index("RAM") for l in output.split("\n") if "RAM" in l][0]
#     sysinfo = defaultdict(dict)
#
#     data = (info[start:] for info in output.split("\n") if len(info) > start)
#
#     for info in data:
#         if ":" in info:
#             key, value = info.split(": ")
#             sysinfo[key] = value
#         else:
#             sysinfo["Name"] = info
#
#     return sysinfo

#
# def two_sums(numbers, target):
#     """Finds the indexes of the two numbers that add up to target.
#
#     :param numbers: list - random unique numbers
#     :param target: int - sum of two values from numbers list
#     :return: tuple - (index1, index2) or None
#     """
#     candidate_list = []
#     array_len = len(numbers)
#     for i in range(array_len):
#         i_num =numbers[i]
#         j=i+1
#         while j<array_len:
#             j_num = numbers[j]
#             if i_num + j_num == target:
#                 candidate_list.append((i,j))
#             j+=1
#     if len(candidate_list) == 0:
#         return None
#     elif len(candidate_list) ==1:
#         return candidate_list[0]
#     else:
#         candidate_list.sort(key=lambda x: numbers[x[0]] )
#         return candidate_list[0]
#
# # Pybite solution:
# # Slightly different strategy. (Sort first)
#
# def two_sums(numbers, target):
#     """Finds the indexes of the two numbers that add up to target.
#
#     :param numbers: list - random unique numbers
#     :param target: int - sum of two values from numbers list
#     :return: tuple - (index1, index2) or None
#     """
#     nums = sorted(numbers)
#     i = 0
#     j = len(numbers) - 1
#     while i < j:
#         total = nums[i] + nums[j]
#         if total < target:
#             i += 1
#         elif total > target:
#             j -= 1
#         else:
#             index1 = numbers.index(nums[i])
#             index2 = numbers.index(nums[j])
#             return index1, index2
#     return None
#
# import re
# from datetime import datetime, timedelta, date
#
# TODAY = date(2018, 11, 12)
#
#
# def extract_dates(data):
#     """Extract unique dates from DB table representation as shown in Bite"""
#     date_str = re.findall(r'\d{4}-\d{2}-\d{2}', data)
#     return set([datetime.strptime(d, '%Y-%m-%d').date() for d in date_str])
#
#
# def calculate_streak(dates):
#     """Receives sequence (set) of dates and returns number of days
#        on coding streak.
#
#        Note that a coding streak is defined as consecutive days coded
#        since yesterday, because today is not over yet, however if today
#        was coded, it counts too of course.
#
#        So as today is 12th of Nov, having dates 11th/10th/9th of Nov in
#        the table makes for a 3 days coding streak.
#
#        See the tests for more examples that will be used to pass your code.
#     """
#     # sort the dates
#     sorted_dates = sorted(dates, reverse=True)
#
#     # go through the date,
#     streak = 0
#     dates_len = len(dates)
#
#     if sorted_dates[0] not in (TODAY, TODAY+timedelta(days=-1)):
#         return 0
#
#     for i in range(dates_len-1):
#         current_date = sorted_dates[i]
#         next_day = current_date + timedelta(days=-1)
#         j=i+1
#         if next_day == sorted_dates[j]:
#             streak+=1
#         else:
#             break
#     streak+=1
#     return streak

#
# from collections import namedtuple
# from datetime import datetime
#
# import pandas as pd
#
# DATA_FILE = "https://bites-data.s3.us-east-2.amazonaws.com/weather-ann-arbor.csv"
# STATION = namedtuple("Station", "ID Date Value")
#
#
#
# def high_low_record_breakers_for_2015():
#     """Extract the high and low record breaking temperatures for 2015
#
#     The expected value will be a tuple with the highest and lowest record
#     breaking temperatures for 2015 as compared to the temperature data
#     provided.
#
#     NOTE:
#     The date values should not have any timestamps, should be a
#     datetime.date() object. The temperatures in the dataset are in tenths
#     of degrees Celsius, so you must divide them by 10
#
#     Possible way to tackle this challenge:
#
#     1. Create a DataFrame from the DATA_FILE dataset.
#
#     2. Manipulate the data to extract the following:
#        * Extract highest temperatures for each day / station pair between 2005-2015
#        * Extract lowest temperatures for each  day / station  between 2005-2015
#        * Remove February 29th from the dataset to work with only 365 days
#
#     3. Separate data into two separate DataFrames:
#        * high/low temperatures between 2005-2014
#        * high/low temperatures for 2015
#
#     4. Iterate over the 2005-2014 data and compare to the 2015 data:
#        * For any temperature that is higher/lower in 2015 extract ID,
#          Date, Value
#
#     5. From the record breakers in 2015, extract the high/low of all the
#        temperatures
#        * Return those as STATION namedtuples, (high_2015, low_2015)
#     """
#     df = pd.read_csv(DATA_FILE)
#
#     # remove leap year
#     leapyear_mask = df['Date'].str.contains('04-29', na=False)
#
#     # Use ~ to invert the mask and drop those rows
#     df_filtered = df[~leapyear_mask]
#
#     # Break dataset into 2005
#     y2015_mask = df_filtered['Date'].str.contains('2015', na=False)
#     df_2015 = df_filtered[y2015_mask]
#     df_prior_years = df_filtered[~y2015_mask]
#
#     # max/min for 2015
#     max_temp_2015_df = df_2015[df_2015['Element']=='TMAX']
#     min_temp_2015_df = df_2015[df_2015['Element']=='TMIN']
#     max_temp_2015_df['DateCategory'] = max_temp_2015_df['Date'].str[-5:]
#     min_temp_2015_df['DateCategory'] = min_temp_2015_df['Date'].str[-5:]
#
#     # max/min for prior years
#     max_temp_prior_df = df_prior_years[df_prior_years['Element']=='TMAX']
#     min_temp_prior_df = df_prior_years[df_prior_years['Element']=='TMIN']
#
#     max_temp_prior_df['DateCategory'] = max_temp_prior_df['Date'].str[-5:]
#     min_temp_prior_df['DateCategory'] = min_temp_prior_df['Date'].str[-5:]
#
#     # Get the max/min for the prior years
#     idx =max_temp_prior_df.groupby(['ID','DateCategory'])['Data_Value'].idxmax()
#     max_temp_prior = max_temp_prior_df.loc[idx][['ID','DateCategory','Data_Value']]
#
#     idx2 =min_temp_prior_df.groupby(['ID','DateCategory'])['Data_Value'].idxmin()
#     min_temp_prior = min_temp_prior_df.loc[idx2][['ID','DateCategory','Data_Value']]
#
#     #
#     max_merged = pd.merge(max_temp_2015_df, max_temp_prior, on=['ID', 'DateCategory'], how='inner')
#     min_merged = pd.merge(min_temp_2015_df, min_temp_prior, on=['ID', 'DateCategory'], how='inner')
#
#     # Now identify rows where the max
#     max_temps=max_merged[max_merged['Data_Value_x'] > max_merged['Data_Value_y']]
#     min_temps=min_merged[min_merged['Data_Value_x'] < min_merged['Data_Value_y']]
#
#     max_row_idex = max_temps['Data_Value_x'].idxmax()
#     max_temp= max_temps.loc[max_row_idex]
#
#     min_row_idex = min_temps['Data_Value_x'].idxmin()
#     min_temp= min_temps.loc[min_row_idex]
#
#     h_dt = datetime.strptime( max_temp['Date'],"%Y-%m-%d").date()
#     h_station = STATION(max_temp['ID'], h_dt, float(max_temp['Data_Value_x']/10))
#
#     l_dt = datetime.strptime( min_temp['Date'],"%Y-%m-%d").date()
#     l_station = STATION(min_temp['ID'], l_dt, float(min_temp['Data_Value_x']/10))
#
#     return h_station, l_station
#
# # Pybite solution
# from collections import namedtuple
#
# import pandas as pd
#
# DATA_FILE = "https://bites-data.s3.us-east-2.amazonaws.com/weather-ann-arbor.csv"
# STATION = namedtuple("Station", "ID Date Value")
#
#
# def load_data():
#     """Load the data file and create the DataFrames"""
#     df = pd.read_csv(DATA_FILE, parse_dates=["Date"])
#     df["Date"] = pd.DatetimeIndex(df["Date"]).date
#
#     # rename column Data_Value to Value
#     df.rename(columns={"Data_Value": "Value"}, inplace=True)
#
#     # divide temperature entries by 10 to convert to Celsius
#     df.loc[:, "Value"] /= 10
#
#     # index by Month & Day and sort
#     df["Day"] = pd.DatetimeIndex(df["Date"]).day
#     df["Month"] = pd.DatetimeIndex(df["Date"]).month
#     df.set_index(["Month", "Day"], inplace=True)
#     df.sort_index(inplace=True)
#
#     # Remove 29th of Feb to leave only 365 days
#     df.drop([(2, 29)], inplace=True)
#
#     # separate the data between 2005-2014 and 2015
#     df["Year"] = pd.DatetimeIndex(df["Date"]).year
#     df_2015 = df[df["Year"] == 2015]
#     df = df[df["Year"] != 2015]
#
#     return df, df_2015
#
#
# def extremes_values(dataframe, with_date=False):
#     """Extracts extreme temperature values"""
#     high_temp_df = dataframe[dataframe["Element"] == "TMAX"]
#     low_temp_df = dataframe[dataframe["Element"] == "TMIN"]
#
#     # generate a series or a dataframe
#     if with_date:
#         high_temp = high_temp_df.loc[
#             high_temp_df.groupby(["Month", "Day"])["Value"].idxmax()
#         ]
#         low_temp = low_temp_df.loc[
#             low_temp_df.groupby(["Month", "Day"])["Value"].idxmin()
#         ]
#     else:
#         high_temp = high_temp_df.groupby(["Month", "Day"])["Value"].max()
#         low_temp = low_temp_df.groupby(["Month", "Day"])["Value"].min()
#
#     return high_temp, low_temp
#
#
# def temp_df_gen(dataframe, dataframe_2015, mode="high"):
#     """Generates the high/low record breakers DataFrame"""
#     temps = []
#     for idx, rows in dataframe_2015.iterrows():
#         if mode == "high":
#             if rows["Value"] > dataframe.loc[idx]:
#                 temps.append((rows["Date"], rows["Value"], rows["ID"]))
#         else:
#             if rows["Value"] < dataframe.loc[idx]:
#                 temps.append((rows["Date"], rows["Value"], rows["ID"]))
#
#     # convert temps list into a DataFrame
#     temp_df = pd.DataFrame(temps, columns=["Date", "Value", "ID"])
#     temp_df.set_index("Date", inplace=True)
#
#     return temp_df
#
#
# def namedtuple_gen(dataframe, func):
#     """Generate namedtuple from DataFrame"""
#     if func == "max":
#         tmp_df = dataframe.where(
#             dataframe["Value"] == dataframe["Value"].max()
#         ).dropna()
#     else:
#         tmp_df = dataframe.where(
#             dataframe["Value"] == dataframe["Value"].min()
#         ).dropna()
#
#     tmp_df.reset_index(inplace=True)
#     record_breaker = STATION(
#         tmp_df["ID"].values[0], tmp_df["Date"].values[0], tmp_df["Value"].values[0]
#     )
#
#     return record_breaker
#
#
# def high_low_record_breakers_for_2015():
#     """Extract the high and low record breaking temperatures for 2015
#
#     The expected value will be a tuple with the highest and lowest record
#     breaking temperatures for 2015 as compared to the temperature data
#     provided.
#
#     NOTE:
#     The date values should not have any timestamps, should be a
#     datetime.date() object. The temperatures in the dataset are in tenths
#     of degrees Celsius, so you must divide them by 10
#
#     Possible way to tackle this challenge:
#
#     1. Create a DataFrame from the DATA_FILE dataset.
#
#     2. Manipulate the data to extract the following:
#        * Extract highest temperatures for each day / station pair between 2005-2015
#        * Extract lowest temperatures for each  day / station  between 2005-2015
#        * Remove February 29th from the dataset to work with only 365 days
#
#     3. Separate data into two separate DataFrames:
#        * high/low temperatures between 2005-2014
#        * high/low temperatures for 2015
#
#     4. Iterate over the 2005-2014 data and compare to the 2015 data:
#        * For any temperature that is higher/lower in 2015 extract ID,
#          Date, Value
#
#     5. From the record breakers in 2015, extract the high/low of all the
#        temperatures
#        * Return those as STATION namedtuples, (high_2015, low_2015)
#     """
#     data, data_2015 = load_data()
#     max_temp, min_temp = extremes_values(data)
#     max_temp_2015, min_temp_2015 = extremes_values(data_2015, with_date=True)
#     high_df = temp_df_gen(max_temp, max_temp_2015, "high")
#     low_df = temp_df_gen(min_temp, min_temp_2015, "low")
#     record_high_2015 = namedtuple_gen(high_df, "max")
#     record_low_2015 = namedtuple_gen(low_df, "min")
#
#     return record_high_2015, record_low_2015
#
# from collections import UserList
# from statistics import mean, median
# from decimal import Decimal
#
# class IntList(UserList):
#     """A specialized list that only allows integer values and provides mean/median properties."""
#     def __init__(self, items):
#         super().__init__()
#         for item in items:
#             self.append(item)
#
#     def append(self, item):
#         if type(item) in (str, list, dict):
#             raise TypeError
#         else:
#             if type(item)==Decimal:
#                 item=float(item)
#             self.data.append(item)
#
#     def __iadd__(self, other):
#         if type(other)==list:
#             for item in other:
#                 if type(item)==str:
#                     raise TypeError
#         return super().__iadd__(other)
#
#
#     @property
#     def mean(self):
#         return mean(self)
#
#     @property
#     def median(self):
#         return median(self)
#
# # pybite solution
# from collections import UserList
# from statistics import mean, median
#
#
# class IntList(UserList):
#     """A specialized list that only allows integer values and provides mean/median."""
#
#     @property
#     def mean(self):
#         return mean(self.data)
#
#     @property
#     def median(self):
#         return median(self.data)
#
#     def _check_int(self, num):
#         """Ensure that only integers (or integer-like numbers) are added."""
#         try:
#             if isinstance(num, list):
#                 return [int(i) for i in num]
#             return int(num)
#         except (ValueError, TypeError):
#             raise TypeError("Only integers or lists of integers are allowed.")
#
#     def append(self, num):
#         num = self._check_int(num)
#         super().append(num)
#
#     def __add__(self, other):
#         other = self._check_int(other)
#         return self.__class__(self.data + other)
#
#     def __iadd__(self, other):
#         other = self._check_int(other)
#         self.data += other
#         return self
#
# import csv
# import os
# from urllib.request import urlretrieve
#
# TMP = os.getenv("TMP", "/tmp")
# DATA = 'battle-table.csv'
# BATTLE_DATA = os.path.join(TMP, DATA)
# if not os.path.isfile(BATTLE_DATA):
#     urlretrieve(
#         f'https://bites-data.s3.us-east-2.amazonaws.com/{DATA}',
#         BATTLE_DATA
#     )
#
#
# def _create_defeat_mapping():
#     """Parse battle-table.csv building up a defeat_mapping dict
#        with keys = attackers / values = who they defeat.
#     """
#     with open(BATTLE_DATA, mode="r") as file:
#         reader = csv.DictReader(file)
#         print("Header row:{header}".format(header = reader.fieldnames))
#         defeat_mapping = {}
#         for row in reader:
#             print(row)
#             attacker = row['Attacker']
#             attacker_dict = {}
#             for key, val in row.items():
#                 print(f"key:{key}, val:{val}")
#                 if key=='Attacker':
#                     continue
#                 elif val=='draw':
#                     attacker_dict[key]='Tie'
#                 elif val == 'win':
#                     attacker_dict[key] = attacker
#                 elif val == 'lose':
#                     attacker_dict[key] = key
#                 else:
#                     raise ValueError
#             defeat_mapping[attacker]=attacker_dict
#     return defeat_mapping
#
# def get_winner(player1, player2, defeat_mapping=None):
#     """Given player1 and player2 determine game output returning the
#        appropriate string:
#        Tie
#        Player1
#        Player2
#        (where Player1 and Player2 are the names passed in)
#
#        Raise a ValueError if invalid player strings are passed in.
#     """
#     defeat_mapping = defeat_mapping or _create_defeat_mapping()
#     players =("Rock Gun Lightning Devil Dragon Water Air Paper Sponge "
#     "Wolf Tree Human Snake Scissors Fire").split()
#     if player1 not in players or player2 not in players:
#         raise ValueError
#     return defeat_mapping[player1][player2]
#
# # Pybite solutions
# import csv
# import os
# from urllib.request import urlretrieve
#
# TMP = os.getenv("TMP", "/tmp")
# DATA = 'battle-table.csv'
# BATTLE_DATA = os.path.join(TMP, DATA)
# if not os.path.isfile(BATTLE_DATA):
#     urlretrieve(
#         f'https://bites-data.s3.us-east-2.amazonaws.com/{DATA}',
#         BATTLE_DATA
#     )
#
#
# def _create_defeat_mapping():
#     """Parse battle-table.csv building up a defeat_mapping dict
#        with keys = attackers / values = who they defeat.
#     """
#     defeat_mapping = {}
#     with open(BATTLE_DATA) as fin:
#         reader = csv.DictReader(fin)
#         for row in reader:
#             attacker = row.pop("Attacker")
#             defeat_mapping[attacker] = set()
#             for player, state in row.items():
#                 if player == attacker:
#                     continue
#                 if state.lower().strip() == 'win':
#                     defeat_mapping[attacker].add(player)
#     return defeat_mapping
#
#
# def get_winner(player1, player2, defeat_mapping=None):
#     """Given player1 and player2 determine game output returning the
#        appropriate string:
#        Tie
#        Player1
#        Player2
#        (where Player1 and Player2 are the names passed in)
#
#        Raise a ValueError if invalid player strings are passed in.
#     """
#     defeat_mapping = defeat_mapping or _create_defeat_mapping()
#
#     if player1 not in defeat_mapping or player2 not in defeat_mapping:
#         raise ValueError
#
#     if player1 == player2:
#         return 'Tie'
#
#     defeated_by_player1 = defeat_mapping[player1]
#
#     return player1 if player2 in defeated_by_player1 else player2
#
# import sys
# import re
#
# INTERNAL_LINKS = ('pybit.es', 'codechalleng.es')
#
# def more_than_1_comma(s):
#     return len(s.split(','))>2
#
# def ignore_line(s):
#     func_list = [more_than_1_comma, not_contain_http]
#     return any([f(s) for f in func_list])
#
# def not_contain_http(s):
#     return re.search(r'https?:', s) is None
#
# def parse_link(s):
#     # s = "https://www.python.org, Python Homepage"
#     link, desc = s.split(',')
#     is_internal=False
#     for l in INTERNAL_LINKS:
#         if l in link:
#             is_internal=True
#             break
#     target_str = '' if is_internal else ' target="_blank"'
#     url = f'<a href="{link.strip()}"{target_str}>{desc.strip()}</a>'
#     return url
#
#
# def make_html_links():
#     for line in sys.stdin:
#         new_line = line.strip()
#         if not ignore_line(new_line):
#             print(parse_link(new_line))
#
#
#
# if __name__ == '__main__':
#     make_html_links()
#
# # Pybite solution:
# import sys
#
# INTERNAL_LINKS = ('pybit.es', 'codechalleng.es')
# LINK_HTML = '<a href="{href}"{external}>{name}</a>'
#
#
# def make_html_links():
#     for line in sys.stdin:
#         line = line.strip()
#
#         if 'http' not in line:
#             continue
#
#         try:
#             href, name = line.split(',')
#         except ValueError:
#             continue
#
#         external = ' target="_blank"'
#         if any(il in href for il in INTERNAL_LINKS):
#             external = ''
#
#         print(LINK_HTML.format(href=href.strip(),
#                                external=external,
#                                name=name.strip()))
#
#
# if __name__ == '__main__':
#     make_html_links()


#
# from dataclasses import dataclass
# from typing import List, Tuple
# from functools import total_ordering
#
# bites: List[int] = [283, 282, 281, 263, 255, 230, 216, 204, 197, 196, 195]
# names: List[str] = [
#     "snow",
#     "natalia",
#     "alex",
#     "maquina",
#     "maria",
#     "tim",
#     "kenneth",
#     "fred",
#     "james",
#     "sara",
#     "sam",
# ]
#
# @total_ordering
# @dataclass
# class Ninja:
#     """
#     The Ninja class will have the following features:
#
#     string: name
#     integer: bites
#     support <, >, and ==, based on bites
#     print out in the following format: [469] bob
#     """
#     name: str
#     bites: int
#
#     def __str__(self):
#         return f"[{self.bites}] {self.name}"
#
#     def __eq__(self, other):
#         # Type checking ensures safe comparisons with other types
#         if not isinstance(other, Ninja):
#             return NotImplemented
#         return self.bites == other.bites
#
#     def __lt__(self, other):
#         if not isinstance(other, Ninja):
#             return NotImplemented
#         return self.bites < other.bites
#
# @dataclass
# class Rankings:
#     """
#     The Rankings class will have the following features:
#
#     method: add() that adds a Ninja object to the rankings
#     method: dump() that removes/dumps the lowest ranking Ninja from Rankings
#     method: highest() returns the highest ranking Ninja, but it takes an optional
#             count parameter indicating how many of the highest ranking Ninjas to return
#     method: lowest(), the same as highest but returns the lowest ranking Ninjas, also
#             supports an optional count parameter
#     returns how many Ninjas are in Rankings when len() is called on it
#     method: pair_up(), pairs up study partners, takes an optional count
#             parameter indicating how many Ninjas to pair up
#     returns List containing tuples of the paired up Ninja objects
#     """
#     def __init__(self):
#         self.ranking=[]
#
#     # implements a sorted list
#     def add(self, ninja:Ninja):
#         self.ranking.append(ninja)
#         self.ranking=sorted(self.ranking,key=lambda x:x.bites, reverse=True)
#
#     def dump(self):
#         return self.ranking.pop()
#
#     def highest(self, count=1):
#         items = self.ranking[0:count]
#         self.ranking=self.ranking[count:]
#         return items
#
#     def lowest(self, count=1):
#         items = self.ranking[-count:]
#         self.ranking=self.ranking[:len(self.ranking)-count]
#         items.reverse()
#         return items
#
#     def pair_up(self, default=3):
#         return [ item for i, item in  enumerate(zip(self.ranking, reversed(self.ranking)),start=1) if i <=default]
#
#
#     def __len__(self):
#         return len(self.ranking)
#
#
# # pybite solution
# from dataclasses import dataclass, field
# from functools import total_ordering
# from typing import List, Tuple
#
# bites: List[int] = [283, 282, 281, 263, 255, 230, 216, 204, 197, 196, 195]
# names: List[str] = [
#     "snow",
#     "natalia",
#     "alex",
#     "maquina",
#     "maria",
#     "tim",
#     "kenneth",
#     "fred",
#     "james",
#     "sara",
#     "sam",
# ]
#
#
# @dataclass
# @total_ordering
# class Ninja:
#     """Ninja class object"""
#
#     name: str
#     bites: int
#
#     def __eq__(self, other) -> bool:
#         return (self.bites, self.name) == (other.bites, other.name)
#
#     def __gt__(self, other) -> bool:
#         return (self.bites, self.name) > (other.bites, other.name)
#
#     def __lt__(self, other) -> bool:
#         return (self.bites, self.name) < (other.bites, other.name)
#
#     def __str__(self) -> str:
#         return f"[{self.bites}] {self.name}"
#
#
# @dataclass
# class Rankings:
#     """Rankings class object"""
#
#     _ninjas: List[Ninja] = field(default_factory=list)
#
#     def __post_init__(self):
#         heapq.heapify(self._ninjas)
#
#     def __len__(self) -> int:
#         return len(self._ninjas)
#
#     def add(self, ninja: Ninja):
#         """Adds a new Ninja"""
#         heapq.heappush(self._ninjas, ninja)
#
#     def dump(self) -> Ninja:
#         """Removes the lowest ranking Ninja"""
#         return heapq.heappop(self._ninjas)
#
#     def highest(self, count: int = 1) -> List[Ninja]:
#         """Returns the highest ranking Ninja"""
#         return heapq.nlargest(count, self._ninjas)
#
#     def lowest(self, count: int = 1) -> List[Ninja]:
#         """Returns the lowest ranking Ninja
#
#         :param count: Integer that indicates how many Ninjas return
#         :return: List of Ninjas
#         """
#         return heapq.nsmallest(count, self._ninjas)
#
#     def pair_up(self, count: int = 3) -> List[Tuple[Ninja, Ninja]]:
#         """Pairs up study partners
#
#         :param count: Integer that indicates how many Ninjas to pair up
#         :return: List containing tuples of the paired up Ninjas
#         """
#         return list(zip(self.highest(count), self.lowest(count)))
#
#
#
#
#
#
# from dataclasses import dataclass, field
# from typing import List, Set, Tuple
# import string
# from collections import Counter
#
# STOPWORDS: set = {
#     "she's", "wasn", "through", "won", "that'll", "his", "once", "this",
#     "you", "ll", "has", "because", "m", "ours", "doing", "any", "aren't",
#     "they", "shouldn't", "being", "out", "is", "our", "it", "don", "had",
#     "nor", "your", "she", "you've", "themselves", "or", "y", "needn", "on",
#     "to", "at", "it's", "ve", "s", "too", "up", "didn't", "during", "haven",
#     "can", "haven't", "each", "couldn", "isn't", "not", "against", "where",
#     "was", "aren", "all", "by", "why", "hers", "theirs", "have", "as",
#     "yourself", "their", "very", "who", "yourselves", "over", "and",
#     "again", "do", "weren't", "which", "ma", "in", "such", "herself",
#     "yours", "doesn", "if", "my", "after", "into", "just", "now", "isn",
#     "itself", "between", "will", "other", "its", "these", "should", "re",
#     "below", "having", "am", "both", "d", "you'll", "but", "should've",
#     "won't", "himself", "shan't", "the", "me", "weren", "further", "until",
#     "here", "myself", "whom", "were", "hasn", "don't", "wouldn't", "been",
#     "before", "above", "he", "than", "most", "shan", "them", "mustn't",
#     "couldn't", "you'd", "for", "of", "her", "those", "needn't", "you're",
#     "t", "hadn't", "down", "o", "did", "about", "from", "does", "wouldn",
#     "off", "then", "ain", "few", "hasn't", "some", "i", "ourselves", "an",
#     "when", "are", "under", "more", "with", "hadn", "what", "while", "didn",
#     "doesn't", "only", "him", "mightn", "be", "mightn't", "a", "how", "no",
#     "there", "that", "so", "we", "same", "mustn", "wasn't", "shouldn", "own",
# }
# GETTYSBURG: str = """Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal.
#
# Now we are engaged in a great civil war, testing whether that nation, or any nation so conceived and so dedicated, can long endure. We are met on a great battlefield of that war. We have come to dedicate a portion of that field, as a final resting place for those who here gave their lives that that nation might live. It is altogether fitting and proper that we should do this.
#
# But, in a larger sense, we cannot dedicate—we cannot consecrate—we cannot hallow—this ground. The brave men, living and dead, who struggled here, have consecrated it, far above our poor power to add or detract. The world will little note, nor long remember what we say here, but it can never forget what they did here. It is for us the living, rather, to be dedicated here to the unfinished work which they who fought here have thus far so nobly advanced. It is rather for us to be here dedicated to the great task remaining before us—that from these honored dead we take increased devotion to that cause for which they gave the last full measure of devotion—that we here highly resolve that these dead shall not have died in vain—that this nation, under God, shall have a new birth of freedom— and that government of the people, by the people, for the people, shall not perish from the earth."""  # noqa E501
#
#
# @dataclass
# class Corpora:
#     """Add the initial variables along with creating any methods that
#     will get this working as described in the bite's description.
#
#     * txt
#     * count
#     * tag
#     * extra
#     * stopwords
#     """
#     txt: str
#     count: int = 5
#     _extra: list[str] = field(default_factory=list)
#     tag: str = '#'
#
#     @property
#     def extra(self):
#         return self._extra
#
#     @extra.setter
#     def extra(self, word_list):
#         self._extra=word_list
#
#     @property
#     def cleaned(self) -> str:
#         """Takes a corpus and cleans it up.
#
#         * All text is made lowercase
#         * All punctuation is removed
#         * If a list of extra characters were given, remove those too
#
#         :param txt: Corpus of text
#         :return: cleaned up corpus
#         """
#         txt=self.txt.strip()
#         # lower case
#         #txt=GETTYSBURG
#         txt = txt.lower()
#         # remove punctuation
#         translation_table = str.maketrans('—',' ',string.punctuation)
#         txt = txt.translate(translation_table)
#         txt = txt.replace('\n',' ') + ' '
#         for l in self._extra:
#             txt = txt.replace(l, ' ')
#         self.txt =  txt
#         return txt
#
#     @property
#     def metrics(self) -> List[Tuple[str, int]]:
#         """Generates word count metrics.
#
#         * Using the cleaned up corpus, count up how many times each word is used
#         * Exclude stop words using STOPWORDS
#         * Use count to return the requested amount of the top words, defaults to 5
#
#         :return: List of tuples, i.e. ("word", count)
#         """
#         txt = self.cleaned
#         words = txt.split()
#         wcounter = Counter(words)
#         new_list = STOPWORDS | set(self.extra)
#         for word in new_list:
#             if word in wcounter:
#                 del wcounter[word]
#         return wcounter.most_common(self.count)
#
#
#     @property
#     def graph(self) -> None:
#         """Generates a textual graph of the words
#
#         * Prints out the words along with a "tag" bar graph, defaults to using
#           the # character
#         * The word is right-aligned and takes up 10 character spaces
#         * The tag is repeated the number of counts of the word
#
#         For example, the top 10 words in the Gettysburg address would be
#         displayed in this manner:
#
#             nation #####
#          dedicated ####
#              great ###
#             cannot ###
#               dead ###
#                 us ###
#              shall ###
#             people ###
#                new ##
#          conceived ##
#
#         :param metrics: List of tuples with word counts
#         :return: None
#         """
#         word_freq = self.metrics
#         for w, count  in word_freq:
#             print(f"{w:>10} {self.tag*count}")
#
#
# # Pybite solution
# import string
# from collections import Counter
# from dataclasses import dataclass, field
# from typing import List, Set, Tuple
#
# STOPWORDS: set = {
#     "she's", "wasn", "through", "won", "that'll", "his", "once", "this",
#     "you", "ll", "has", "because", "m", "ours", "doing", "any", "aren't",
#     "they", "shouldn't", "being", "out", "is", "our", "it", "don", "had",
#     "nor", "your", "she", "you've", "themselves", "or", "y", "needn", "on",
#     "to", "at", "it's", "ve", "s", "too", "up", "didn't", "during", "haven",
#     "can", "haven't", "each", "couldn", "isn't", "not", "against", "where",
#     "was", "aren", "all", "by", "why", "hers", "theirs", "have", "as",
#     "yourself", "their", "very", "who", "yourselves", "over", "and",
#     "again", "do", "weren't", "which", "ma", "in", "such", "herself",
#     "yours", "doesn", "if", "my", "after", "into", "just", "now", "isn",
#     "itself", "between", "will", "other", "its", "these", "should", "re",
#     "below", "having", "am", "both", "d", "you'll", "but", "should've",
#     "won't", "himself", "shan't", "the", "me", "weren", "further", "until",
#     "here", "myself", "whom", "were", "hasn", "don't", "wouldn't", "been",
#     "before", "above", "he", "than", "most", "shan", "them", "mustn't",
#     "couldn't", "you'd", "for", "of", "her", "those", "needn't", "you're",
#     "t", "hadn't", "down", "o", "did", "about", "from", "does", "wouldn",
#     "off", "then", "ain", "few", "hasn't", "some", "i", "ourselves", "an",
#     "when", "are", "under", "more", "with", "hadn", "what", "while", "didn",
#     "doesn't", "only", "him", "mightn", "be", "mightn't", "a", "how", "no",
#     "there", "that", "so", "we", "same", "mustn", "wasn't", "shouldn", "own",
# }
# GETTYSBURG: str = """Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal.
#
# Now we are engaged in a great civil war, testing whether that nation, or any nation so conceived and so dedicated, can long endure. We are met on a great battlefield of that war. We have come to dedicate a portion of that field, as a final resting place for those who here gave their lives that that nation might live. It is altogether fitting and proper that we should do this.
#
# But, in a larger sense, we cannot dedicate—we cannot consecrate—we cannot hallow—this ground. The brave men, living and dead, who struggled here, have consecrated it, far above our poor power to add or detract. The world will little note, nor long remember what we say here, but it can never forget what they did here. It is for us the living, rather, to be dedicated here to the unfinished work which they who fought here have thus far so nobly advanced. It is rather for us to be here dedicated to the great task remaining before us—that from these honored dead we take increased devotion to that cause for which they gave the last full measure of devotion—that we here highly resolve that these dead shall not have died in vain—that this nation, under God, shall have a new birth of freedom— and that government of the people, by the people, for the people, shall not perish from the earth."""
#
#
# @dataclass
# class Corpora:
#     """Add the inital variables along with creating any methods that
#     will get this working as described in the bite's description.
#
#     * txt
#     * count
#     * tag
#     * extra
#     * stopwords
#     """
#     txt: str
#     count: int = 5
#     tag: str = "#"
#     extra: List[str] = field(default_factory=list)
#     stopwords: Set[str] = field(default_factory=set)
#
#     def __post_init__(self):
#         self.extra = self.extra if self.extra else []
#         self.stopwords = STOPWORDS
#
#     @property
#     def cleaned(self) -> str:
#         """Takes a corpus and cleans it up.
#
#         * All text is made lowercase
#         * All punctuations are removed
#         * If a list of extract objects were given, remove those too
#
#         :param txt: Corpus of text
#         :return: cleaned up corpus
#         """
#         trans = str.maketrans("", "", string.punctuation)
#         c_txt = ""
#         for line in self.txt.lower().splitlines():
#             c_txt += line.translate(trans) + " "
#
#         if self.extra:
#             for char in self.extra:
#                 c_txt = c_txt.replace(char, " ")
#
#         return c_txt
#
#     @property
#     def metrics(self) -> List[Tuple[str, int]]:
#         """Generates word count metrics.
#
#         * Using the cleaned up corpus, count up how many times each word is used
#         * Exclude stop words using STOPWORDS
#         * Use count to return the requested amount of the top words, defaults to 5
#
#         :return: List of tuples, i.e. ("word", count)
#         """
#         txt_lst = [w for w in self.cleaned.strip().split() if w not in self.stopwords]
#         return Counter(txt_lst).most_common(self.count)
#
#     @property
#     def graph(self) -> None:
#         """Generates a textual graph of the words
#
#         * Prints out the words along with a "tag" bar graph, defaults to using
#           the # character
#         * The word is right-aligned and takes up 10 character spaces
#         * The tag is repeated the number of counts of the word
#
#         For example, the top 10 words in the Gettysburgh address would be
#         displayed in this manner:
#
#             nation #####
#          dedicated ####
#              great ###
#             cannot ###
#               dead ###
#                 us ###
#              shall ###
#             people ###
#                new ##
#          conceived ##
#
#         :param metrics: List of tuples with word counts
#         :return: None
#         """
#         for metric in self.metrics:
#             word, value = metric
#             print(f"{word:>10} {self.tag * value}")
#
# import pandas as pd
#
#
# data = "https://s3.us-east-2.amazonaws.com/bites-data/menu.csv"
# # load the data in once, functions will use this module object
# df = pd.read_csv(data)
#
# pd.options.mode.chained_assignment = None  # ignore warnings
#
#
# def get_food_most_calories(df=df):
#     """Return the food "Item" string with most calories"""
#     return df.loc[df['Calories'].idxmax()]['Item']
#
#
# def get_bodybuilder_friendly_foods(df=df, excl_drinks=False):
#     """Calulate the Protein/Calories ratio of foods and return the
#        5 foods with the best ratio.
#
#        This function has a excl_drinks switch which, when turned on,
#        should exclude 'Coffee & Tea' and 'Beverages' from this top 5.
#
#        You will probably need to filter out foods with 0 calories to get the
#        right results.
#
#        Return a list of the top 5 foot Item stings."""
#     df = df[df['Calories']!=0]
#     df['bodybuilder_ratio'] = df['Protein'] / df['Calories']
#
#     if excl_drinks:
#         df = df[~ ((df['Category'] == 'Coffee & Tea') | (df['Category'] == 'Beverages'))]
#     sorted_df = df.sort_values(by='bodybuilder_ratio', ascending=False)
#     return sorted_df[0:5]['Item']
#
# ## Pybite solution
# import pandas as pd
#
# data = "https://s3.us-east-2.amazonaws.com/bites-data/menu.csv"
# # load the data in once, functions will use this module object
# df = pd.read_csv(data)
#
# pd.options.mode.chained_assignment = None  # ignore warnings
#
#
# def get_food_most_calories(df=df):
#     """Return the food "Item" string with most calories"""
#     return df.iloc[df['Calories'].idxmax()]['Item']
#
#
# def get_bodybuilder_friendly_foods(df=df, excl_drinks=False):
#     """Calulate the Protein/Calories ratio of foods and return the
#        5 foods with the best ratio.
#
#        This function has a excl_drinks switch which, when turned on,
#        should exclude 'Coffee & Tea' and 'Beverages' from this top 5.
#
#        You will probably need to filter out foods with 0 calories to get the
#        right results.
#
#        Return a list of the top 5 foot Item stings."""
#     df = df[df['Calories'] > 0]
#     df['prot_per_calorie'] = df['Protein'] / df['Calories']
#
#     if excl_drinks:
#         df = df[~df['Category'].isin(['Coffee & Tea', 'Beverages'])]
#
#     # for an nlargest() variant see https://codechalleng.es/inbox/16367/#387773
#     return df.sort_values(by="prot_per_calorie",
#                           ascending=False).head(5)['Item'].values
#
# from itertools import cycle
# from time import perf_counter, sleep
#
# SPINNER_STATES = ['-', '\\', '|', '/']  # had to escape \
# STATE_TRANSITION_TIME = 0.1
#
#
# def spinner(seconds):
#     """Make a terminal loader/spinner animation using the imports above.
#        Takes seconds argument = time for the spinner to run.
#        Does not return anything, only prints to stdout."""
#     spin_cycle = cycle(SPINNER_STATES)
#
#     # Start the timer
#     start_time = perf_counter()
#     current_time = perf_counter()
#     while (current_time - start_time) < seconds:
#         print(next(spin_cycle), end="\r", flush=True)
#         sleep(STATE_TRANSITION_TIME)
#         current_time = perf_counter()
#
#
#
# if __name__ == '__main__':
#     spinner(2)
#
#
# # Pybite solution
# from itertools import cycle
# import sys
# from time import time, sleep
#
# SPINNER_STATES = ['-', '\\', '|', '/']  # had to escape \
# STATE_TRANSITION_TIME = 0.1
#
#
# def spinner(seconds):
#     """Make a terminal loader/spinner animation using the imports above.
#        Takes seconds argument = time for the spinner to run.
#        Does not return anything, only prints to stdout.
#
#        Idea/code from Víctor Terrón:
#        https://github.com/vterron/EuroPython-2016/blob/master/kung-fu-itertools.ipynb
#     """
#     symbols = cycle(SPINNER_STATES)
#     end_time = time() + seconds
#     while time() < end_time:
#         # '\r' is needed to return cursor to start of the line
#         sys.stdout.write('\r' + next(symbols))  # no newline
#         sys.stdout.flush()
#         sleep(STATE_TRANSITION_TIME)
#     print()  # newline here
#
#
# if __name__ == '__main__':
#     spinner(2)
# import pandas as pd
# import numpy as np
#
# movie_excel_file = "https://bites-data.s3.us-east-2.amazonaws.com/movies.xlsx"
#
#
# def explode(df, lst_cols, fill_value='', preserve_index=False):
#     """Helper found on SO to split pipe (|) separted genres into
#        multiple rows so it becomes easier to group the data -
#        https://stackoverflow.com/a/40449726
#     """
#     if(lst_cols is not None and len(lst_cols) > 0 and not
#        isinstance(lst_cols, (list, tuple, np.ndarray, pd.Series))):
#         lst_cols = [lst_cols]
#     idx_cols = df.columns.difference(lst_cols)
#     lens = df[lst_cols[0]].str.len()
#     idx = np.repeat(df.index.values, lens)
#     res = (pd.DataFrame({
#                 col:np.repeat(df[col].values, lens)
#                 for col in idx_cols},
#                 index=idx)
#              .assign(**{col:np.concatenate(df.loc[lens>0, col].values)
#                             for col in lst_cols}))
#     if (lens == 0).any():
#         res = (res.append(df.loc[lens==0, idx_cols], sort=False)
#                   .fillna(fill_value))
#     res = res.sort_index()
#     if not preserve_index:
#         res = res.reset_index(drop=True)
#     return res
#
#
# def group_by_genre(data=movie_excel_file):
#     """Takes movies data excel file (movie_excel_file) and loads it
#        into a DataFrame (df).
#
#        Explode genre1|genre2|genre3 into separte rows using the provided
#        "explode" function we found here: https://bit.ly/2Udfkdt
#
#        Filters out '(no genres listed)' and groups the df by genre
#        counting the movies in each genre.
#
#        Return the new df of shape (rows, cols) = (19, 1)
#        sorted by movie count descending.
#     """
#     df = pd.read_excel(movie_excel_file, skiprows=4, usecols="C,D", header=3)
#     df.genres = df.genres.str.split('|')
#     df = explode(df, ['genres'])
#     df_filtered = df[df['genres']!='(no genres listed)']
#     grp_series = df_filtered.groupby('genres').size().sort_values(ascending=False)
#     grp_df = grp_series.to_frame()
#     grp_df.columns = ['movie']
#     return grp_df
#
# # Pybites solution
# import pandas as pd
# import numpy as np
#
# movie_excel_file = "https://bites-data.s3.us-east-2.amazonaws.com/movies.xlsx"
#
#
# def explode(df, lst_cols, fill_value='', preserve_index=False):
#     """Helper found on SO to split pipe (|) separted genres into
#        multiple rows so it becomes easier to group the data -
#        https://stackoverflow.com/a/40449726
#     """
#     if(lst_cols is not None and len(lst_cols) > 0 and not
#        isinstance(lst_cols, (list, tuple, np.ndarray, pd.Series))):
#         lst_cols = [lst_cols]
#     idx_cols = df.columns.difference(lst_cols)
#     lens = df[lst_cols[0]].str.len()
#     idx = np.repeat(df.index.values, lens)
#     res = (pd.DataFrame({
#                 col:np.repeat(df[col].values, lens)
#                 for col in idx_cols},
#                 index=idx)
#              .assign(**{col:np.concatenate(df.loc[lens>0, col].values)
#                             for col in lst_cols}))
#     if (lens == 0).any():
#         res = (res.append(df.loc[lens==0, idx_cols], sort=False)
#                   .fillna(fill_value))
#     res = res.sort_index()
#     if not preserve_index:
#         res = res.reset_index(drop=True)
#     return res
#
#
# def group_by_genre(data=movie_excel_file):
#     """Takes movies data excel file (movie_excel_file) and loads it
#        into a DataFrame (df).
#
#        Explode genre1|genre2|genre3 into separte rows using the provided
#        "explode" function we found here: https://bit.ly/2Udfkdt
#
#        Filters out '(no genres listed)' and groups the df by genre
#        counting the movies in each genre.
#
#        Return the new df of shape (rows, cols) = (19, 1)
#        sorted by movie count descending.
#     """
#     movies = pd.read_excel(movie_excel_file, skiprows=7, usecols=[2, 3])
#     movies.genres = movies.genres.str.split('|')
#     movies = explode(movies, ['genres'])
#     movies = movies[movies['genres'] != '(no genres listed)']
#     grouped = movies.groupby(['genres']).count().sort_values(by="movie")
#     return grouped.sort_values('movie', ascending=False)
#
# ### Alternative explode function
# def easier_explode(df: pd.DataFrame):
#     df_separated_genres = df.apply(lambda serie: [dict(genres=genre, movie=serie.movie) for genre in serie.genres.split('|')], axis=1)
#     flattened_list = [row for rows in df_separated_genres for row in rows]
#     return pd.DataFrame(flattened_list)
#
# import re
#
# def is_single_line_doc_string(l):
#     pattern = r'""".+"""'
#     return bool(re.search(pattern,l))
#
# def has_triple_quote(l):
#     pattern = r'"""'
#     return bool(re.search(pattern,l))
#
# def has_starting_hash(l):
#     pattern = r'^#.*'
#     return bool(re.search(pattern,l))
#
# def has_hash_in_quote(l):
#     pattern = r"'.*#.*'"
#     return bool(re.search(pattern, l))
#
# def strip_comments(code):
#     """
#     Cases:
#     1) Single line starts with #
#         # Remove the whole line
#     2) False positive  '# '
#     3) Single line docstring """   """
#     4) multi-line docstring
#     """
#     s1=''
#     in_doc_string = False
#     for line in code.split('\n'):
#         l = line.strip()
#         if is_single_line_doc_string(l):
#             continue
#         if in_doc_string:
#             if has_triple_quote(l):
#                 in_doc_string = False
#             continue
#         if has_triple_quote(l):
#             in_doc_string = True
#             continue
#         if has_starting_hash(l):
#             continue
#         if '#' in l:
#             if not has_hash_in_quote(l):
#                 parts=line.split("#")
#                 s1+=parts[0]
#                 continue
#         s1+=line+"\n"
#     return s1
#
#
# # Pybite solution
# import re
#
# def strip_comments(code):
#     # [\s\S]*? to rm docstring -> https://stackoverflow.com/a/44532145
#     # \s* = 0 or more spaces
#     # ?: is non-capturing (not needed but best practice)
#     # *? is not being 'greedy' (match shortest possible pattern)
#     # carrying over the newline to fix indenting issue
#     return re.sub(r'(?:\s*#\s.*|\s{2}#\s.*|\s*"""[\s\S]*?""")(\n)',
#                   r'\1', code, re.MULTILINE)
#
# # Another solution
# import re
# def strip_comments(code):
#     # see Bite description
#     patterns = [re.compile(r'(?<=\n)\s*"""(?s:.*?)"""\n'),
#                 re.compile(r'(?<=\n)\s*#\s.*\n'),
#                 re.compile(r'\s\s#\s.*')]
#     for pattern in patterns:
#         code = pattern.sub('', code)
#     return code
#
# # Another solution
# import re
# def strip_comments(code):
#     # see Bite description
#     if re.search("#",code):
#         code = re.sub("[ ]*#.+[^)]\n","",code)
#     if re.search('"""',code):
#         code = re.sub('[ ]*"""[\w\W]*?"""\n',"",code)
#     if code[-1] != '\n':
#         code += '\n'
#     return code
#
# import os
# from urllib.request import urlretrieve
#
# import pandas as pd
#
# TMP = os.getenv("TMP", "/tmp")
# EXCEL = os.path.join(TMP, 'order_data.xlsx')
# if not os.path.isfile(EXCEL):
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/order_data.xlsx',
#         EXCEL
#     )
#
#
# def load_excel_into_dataframe(excel=EXCEL):
#     """Load the SalesOrders sheet of the excel book (EXCEL variable)
#        into a Pandas DataFrame and return it to the caller"""
#     df = pd.read_excel(EXCEL,sheet_name='SalesOrders')
#     return df
#
# def get_year_region_breakdown(df):
#     """Group the DataFrame by year and region, summing the Total
#        column. You probably need to make an extra column for
#        year, return the new df as shown in the Bite description"""
#     df['Year'] = df['OrderDate'].dt.strftime('%Y').astype(int)
#     result_df = df.groupby(['Year', 'Region'], as_index=True)['Total'].sum().round(2)
#     return result_df
#
# def get_best_sales_rep(df):
#     """Return a tuple of the name of the sales rep and
#        the total of his/her sales"""
#     sales_df = df.groupby(['Rep'], as_index=False)['Total'].sum().round(2)
#     max_row_index = sales_df['Total'].idxmax()
#     max_row = sales_df.loc[max_row_index]
#     return (max_row['Rep'], max_row['Total'])
#
# def get_most_sold_item(df):
#     """Return a tuple of the name of the most sold item
#        and the number of units sold"""
#     units_df = df.groupby(['Item'], as_index=False)['Units'].sum().round(2)
#     max_row_index = units_df['Units'].idxmax()
#     max_row = units_df.loc[max_row_index]
#     return (max_row['Item'], max_row['Units'])
#
# # Pybite solution
# import os
# from urllib.request import urlretrieve
#
# import pandas as pd
#
# TMP = os.getenv("TMP", "/tmp")
# EXCEL = os.path.join(TMP, "order_data.xlsx")
# if not os.path.isfile(EXCEL):
#     urlretrieve("https://bites-data.s3.us-east-2.amazonaws.com/order_data.xlsx", EXCEL)
#
#
# def load_excel_into_dataframe(excel=EXCEL):
#     """Load the SalesOrders sheet of the excel book (EXCEL variable)
#     into a Pandas DataFrame and return it to the caller"""
#     return pd.read_excel(excel, "SalesOrders")
#
#
# def get_year_region_breakdown(df):
#     """Group the DataFrame by year and region, summing the Total
#     column. You probably need to make an extra column for
#     year, return the new df as shown in the Bite description"""
#     df["Year"] = df["OrderDate"].map(lambda x: x.year)
#     return df.groupby(["Year", "Region"]).agg({"Total": "sum"})
#
#
# def get_best_sales_rep(df):
#     """Return a tuple of the name of the sales rep and
#     the total of his/her sales"""
#     ret = (
#         df.groupby(["Rep"])
#         .agg({"Total": "sum"})
#         .sort_values(by=["Total"], ascending=False)
#         .iloc[0]
#     )
#     return (ret.name, ret.Total)
#
#
# def get_most_sold_item(df):
#     """Return a tuple of the name of the most sold item
#     and the number of units sold"""
#     ret = (
#         df.groupby(["Item"])
#         .agg({"Units": "sum"})
#         .sort_values(by=["Units"], ascending=False)
#         .iloc[0]
#     )
#     return (ret.name, ret.Units)
#
# from collections import UserDict
#
# class JsObject(UserDict):
#     """A Python dictionary that provides attribute-style access
#        just like a JS object:
#
#        obj = JsObject()
#        obj.cool = True
#        obj.foo = 'bar'
#
#        Try this on a regular dict and you get
#        AttributeError: 'dict' object has no attribute 'foo'
#     """
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         for key, value in kwargs.items():
#                  setattr(self, key, value)
#
#     def __getattr__(self, key):
#         if key in self.data:
#             return self.data[key]
#         raise AttributeError(f"'JsObject' object has no attribute '{key}'")
#
#     def __setattr__(self, key, value):
#         # 2. FIX: If Python is setting up 'data', bypass custom logic
#         if key == 'data':
#             super().__setattr__(key, value)
#         else:
#             # All other attributes go directly into the dictionary storage
#             self.data[key] = value
#
#     def __delattr__(self, key):
#         if key in self.data:
#             del self.data[key]
#         else:
#             super().__delattr__(key)
#
#
# # pybite solution
# class JsObject(dict):
#     """Create a Python dictionary object that provides
#        attribute-style access just like a JS object:
#
#        obj = JsObject()
#        obj.cool = True
#        obj.foo = 'bar'
#
#        Try this on a regular dict and you get
#        AttributeError: 'dict' object has no attribute 'foo'
#     """
#     def __init__(self, *args, **kwargs):
#         super().__init__(self, *args, **kwargs)
#         self.__dict__ = self

#
# from dateutil.parser import parse
# from datetime import date, datetime
#
#
# MAC1 = """
# reboot    ~                         Wed Apr 10 22:39
# reboot    ~                         Wed Mar 27 16:24
# reboot    ~                         Wed Mar 27 15:01
# reboot    ~                         Sun Mar  3 14:51
# reboot    ~                         Sun Feb 17 11:36
# reboot    ~                         Thu Jan 17 21:54
# reboot    ~                         Mon Jan 14 09:25
# """
#
# def parse_date(line: str) -> datetime:
#     date_Str = line.split('~')[1].strip()
#     THIS_YEAR = date.today().year
#     d_str = f"{THIS_YEAR} {date_Str}"
#     return parse(d_str)
#
# # calculate the difference between datetimes
# def find_time_diff(previous_time: datetime, latter_time: datetime )-> tuple[int, str]:
#     return (latter_time - previous_time).days, latter_time.strftime("%Y-%m-%d")
#
# def calc_max_uptime(reboots):
#     """Parse the passed in reboots output,
#        extracting the datetimes.
#
#        Calculate the highest uptime between reboots =
#        highest diff between extracted reboot datetimes.
#
#        Return a tuple of this max uptime in days (int) and the
#        date (str) this record was hit.
#
#        For the output above it would be (30, '2019-02-17'),
#        but we use different outputs in the tests as well ...
#     """
#     """
#     steps:
#     # parse each line:
#     # calculate the difference between log offs's and return a tuple of
#     # create a list to store
#     # find max
#     """
#     dates = [parse_date(line.strip()) for line in reboots.split("\n") if line]
#     dates.reverse()
#     date_diffs = [find_time_diff(dates[n],dates[n+1]) for n in range(len(dates)-1)]
#     return max(date_diffs, key=lambda x: x[0])

#
# import pytest
#
#
#
# @pytest.mark.parametrize('arg, expected',[
#     ((datetime(2026, 4, 10, 11, 36),datetime(2026, 4, 10, 22, 39)),
#     (0,'2026-04-10'))
# ])
# def test_time_diff(arg, expected):
#     assert find_time_diff(arg[0],arg[1])==expected

#
# @pytest.mark.parametrize('arg, expected', [
#     ('reboot    ~                         Wed Apr 10 22:39', datetime(2026, 4, 10, 22, 39)),
#     ('reboot    ~                         Sun Feb 17 11:36', datetime(2026, 2, 17, 11, 36))
# ])
# def test_parse_date(arg, expected):
#     assert expected== parse_date(arg)
#
# from dateutil.parser import parse
#
# MAC1 = """
# reboot    ~                         Wed Apr 10 22:39
# reboot    ~                         Wed Mar 27 16:24
# reboot    ~                         Wed Mar 27 15:01
# reboot    ~                         Sun Mar  3 14:51
# reboot    ~                         Sun Feb 17 11:36
# reboot    ~                         Thu Jan 17 21:54
# reboot    ~                         Mon Jan 14 09:25
# """
#
# # Pybite solutions
# def calc_max_uptime(reboots):
#     """Parse the passed in reboots output,
#        extracting the datetimes.
#
#        Calculate the highest uptime between reboots =
#        highest diff between extracted reboot datetimes.
#
#        Return a tuple of this max uptime in days (int) and the
#        date (str) this record was hit.
#
#        For the output above it would be (30, '2019-02-17'),
#        but we use different outputs in the tests as well ...
#     """
#     tstamps = [parse(line.split('~')[1].strip())
#                for line in
#                reversed(reboots.strip().splitlines())]
#
#     diffs = {}
#     for i, j in zip(tstamps, tstamps[1:]):
#         diffs[j - i] = j
#         max_uptime = max(diffs)
#
#     return max_uptime.days, str(diffs[max_uptime].date())
#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# import re
# from bs4 import BeautifulSoup as Soup
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# HTML_FILE = TMP / "enchantment_list_pc.html"
#
# # source:
# # https://www.digminecraft.com/lists/enchantment_list_pc.php
# URL = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#        "minecraft-enchantment.html")
#
# """
# Strategy, ideas, create test cases as you go.
#
# Current understanding:
# 1) Scrape a page
# 2) Create a dictionary of enchantments
# 3) Create enchantable items (classes) dynamically
# 4) Sort items and print it out
# """
# class Enchantment:
#     """Minecraft enchantment class
#
#     Implements the following:
#         id_name, name, max_level, description, items
#     """
#     def __init__(self, id_name, name, max_level, description, items=[]):
#         self.id_name = id_name
#         self.name = name
#         self.max_level = max_level
#         self.description = description
#         self.items = items
#
#     def __str__(self):
#         return f"{self.name} ({self.max_level}): {self.description}"
#
#
# class Item:
#     """Minecraft enchantable item class
#
#     Implements the following:
#         name, enchantments
#     """
#     def __init__(self, name):
#         self.name = name
#         self.enchantments=[]
#
#     def __str__(self):
#         name =  f"{self.name.title()}"
#         name = name.replace('_',' ')
#         s_name=sorted(self.enchantments, key=lambda x:x.id_name )
#         enchantments = '\n'.join([f'  [{enchantment.max_level}] {enchantment.id_name}' for enchantment in s_name])
#         return f"{name}: \n{enchantments}"
#
#
# def generate_enchantments(soup)->dict:
#     """Generates a dictionary of Enchantment objects
#
#     With the key being the id_name of the enchantment.
#     """
#     def convert_roman(roman_letter):
#         convert_dict = {'I': 1,
#                         'II': 2,
#                         'III': 3,
#                         'IV': 4,
#                         'V': 5
#                         }
#         return convert_dict[roman_letter]
#
#     def get_items(it_raw):
#         it=it_raw.replace('fishing_rod','fishing*rod')
#         it_list = [i for i in it.split('/')[-1].split('.')[0].split('_') if i not in ('enchanted', 'iron', 'sm')]
#         return ['fishing_rod' if i=='fishing*rod' else i for i in it_list]
#
#     table = soup.find('table',id='minecraft_items')
#     # Parse the table into a list of enchantment dictionary
#
#     enchantment_dict = {}
#     pattern = r'\(((?P<id_name>\w+))\)'
#
#     for i, row in enumerate(table.find_all('tr')):
#         if i == 0:
#             continue
#         else:
#             enchantment={}
#             for j, el in enumerate(row.find_all('td')):
#                 match j:
#                     case 0:
#                         whole_name = el.text.strip()
#                         match = re.search(pattern, whole_name)
#                         if match:
#                             key = match.group('id_name')
#                             enchantment['id_name']=key
#                         enchantment['name']=whole_name.split('(')[0]
#                     case 1:
#                         enchantment['max_level'] = convert_roman(el.text.strip())
#                     case 2:
#                         enchantment['description'] = el.text.strip()
#                     case 4:
#                         if el.find('img').get('data-src'):
#                             enchantment['items'] = get_items(el.find('img').get('data-src'))
#
#         enchantment_dict[enchantment['id_name']] = Enchantment(**enchantment)
#     return enchantment_dict
#     #return dict(sorted(enchantment_dict.items()))
#
# # Map out the relationship between
# # item and enchantment & the data structure to support conversions
#
#
# def generate_items(data:dict[str, Enchantment]) -> dict[str,Item]:
#     """Generates a dictionary of Item objects
#     With the key being the item name.
#     """
#     items = {}
#     # make mapping to go from item to enchantment
#     # data is a dictionary of Enchantments
#     for enchantment_id, enchantment in data.items():
#         for item_name in enchantment.items:
#             if item_name not in items:
#                 items[item_name]=Item(item_name)
#                 items[item_name].enchantments=[]
#             items[item_name].enchantments.append(enchantment)
#
#     return items
#     #return dict(sorted(items.items()))
#
#
#
#
#
# def get_soup(file=HTML_FILE):
#     """Retrieves/takes source HTML and returns a BeautifulSoup object"""
#     if isinstance(file, Path):
#         if not file.is_file():
#             urlretrieve(URL, file)
#
#         with file.open() as html_source:
#             soup = Soup(html_source, "html.parser")
#     else:
#         soup = Soup(file, "html.parser")
#
#     return soup
#
#
# def main():
#     """This function is here to help you test your final code.
#
#     Once complete, the print out should match what's at the bottom of this file"""
#     soup = get_soup()
#     enchantment_data = generate_enchantments(soup)
#     minecraft_items = generate_items(enchantment_data)
#     for item in minecraft_items:
#         print(minecraft_items[item], "\n")
#
#
# if __name__ == "__main__":
#     main()
#
# """
# Armor:
#   [1] binding_curse
#   [4] blast_protection
#   [4] fire_protection
#   [4] projectile_protection
#   [4] protection
#   [3] thorns
#
# Axe:
#   [5] bane_of_arthropods
#   [5] efficiency
#   [3] fortune
#   [5] sharpness
#   [1] silk_touch
#   [5] smite
#
# Boots:
#   [3] depth_strider
#   [4] feather_falling
#   [2] frost_walker
#
# Bow:
#   [1] flame
#   [1] infinity
#   [5] power
#   [2] punch
#
# Chestplate:
#   [1] mending
#   [3] unbreaking
#   [1] vanishing_curse
#
# Crossbow:
#   [1] multishot
#   [4] piercing
#   [3] quick_charge
#
# Fishing Rod:
#   [3] luck_of_the_sea
#   [3] lure
#   [1] mending
#   [3] unbreaking
#   [1] vanishing_curse
#
# Helmet:
#   [1] aqua_affinity
#   [3] respiration
#
# Pickaxe:
#   [5] efficiency
#   [3] fortune
#   [1] mending
#   [1] silk_touch
#   [3] unbreaking
#   [1] vanishing_curse
#
# Shovel:
#   [5] efficiency
#   [3] fortune
#   [1] silk_touch
#
# Sword:
#   [5] bane_of_arthropods
#   [2] fire_aspect
#   [2] knockback
#   [3] looting
#   [1] mending
#   [5] sharpness
#   [5] smite
#   [3] sweeping
#   [3] unbreaking
#   [1] vanishing_curse
#
# Trident:
#   [1] channeling
#   [5] impaling
#   [3] loyalty
#   [3] riptide
# """
#
# # Pybite solution
# from collections import defaultdict
# from dataclasses import dataclass, field
# from functools import total_ordering
# import os
# from pathlib import Path
# from re import compile, search
# from typing import Any, DefaultDict, List
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup as Soup
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# HTML_FILE = TMP / "enchantment_list_pc.html"
#
# # source:
# # https://www.digminecraft.com/lists/enchantment_list_pc.php
# URL = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#        "minecraft-enchantment.html")
#
# ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}
#
#
# @dataclass
# @total_ordering
# class Enchantment:
#     """Minecraft enchantment"""
#
#     id_name: str
#     name: str
#     max_level: int
#     description: str
#     items: List[str] = field(default_factory=list)
#
#     def __str__(self):
#         return f"{self.name} ({self.max_level}): {self.description}"
#
#     def __lt__(self, other):
#         return self.id_name < other.id_name
#
#
# @dataclass
# class Item:
#     """Minecraft enchantable item"""
#
#     name: str
#     enchantments: List[Enchantment] = field(default_factory=list)
#
#     def __str__(self):
#         enchants = sorted(self.enchantments)
#         enc_list = [f"\n  [{enc.max_level}] {enc.id_name}" for enc in enchants]
#         return f"{self.name.title()}: {''.join(enc_list)}"
#
#
# def clean_up_names(item_names):
#     """Cleans up item names
#
#     :param item_names: String of item names
#     :return: String of cleaned up item names
#     """
#     unwanted = (".png", "_sm", "iron_", "enchanted_")
#
#     if "fishing_rod" in item_names:
#         item_names = item_names.replace("fishing_rod", "fishingrod")
#
#     for chars in unwanted:
#         if chars in item_names:
#             item_names = item_names.replace(chars, "")
#
#     item_names = item_names.split("_")
#     item_names = [
#         "fishing_rod" if item == "fishingrod" else item for item in item_names
#     ]
#
#     return " ".join(item_names)
#
#
# def enchantable_items(soup):
#     """Scrapes BeautifulSoup object for items
#
#     :param soup: BeautifulSoup object
#     :return: List of enchantable items lists
#     """
#     table = soup.find("table", {"id": "minecraft_items"})
#     items = [
#         clean_up_names(img["data-src"].split("/")[-1]).split()
#         for img in table.find_all("img")
#     ]
#
#     return items
#
#
# def generate_enchantments(soup):
#     """Generates a dictionary of Enchantment objects
#
#     :param soup: BeautifulSoup object
#     :return: DefaultDict of Enchantment objects
#     """
#     item_list = enchantable_items(soup)
#     data = parse_html(soup)
#     enchant_data: DefaultDict[Any, Enchantment] = defaultdict(Enchantment)
#
#     for i, row in enumerate(data):
#         id_name, name = split_title(row[0])
#         max_level = ROMAN[row[1]]
#         description = row[2]
#         items = item_list[i]
#         enchant = Enchantment(id_name, name, max_level, description, items)
#         enchant_data[id_name] = enchant
#
#     return enchant_data
#
#
# def generate_items(data):
#     """Generates a dictionary of Item objects
#
#     :param data: DefaultDict of Enchantment objects
#     :return: DefaultDict of Item objects
#     """
#     mc_items: DefaultDict[Any, Item] = defaultdict(Item)
#     unique_items = gen_item_set(data)
#
#     for item in unique_items:
#         mc_items[item] = Item(item.replace("_", " "))
#
#     for enchant in data:
#         for item in data[enchant].items:
#             mc_items[item].enchantments.append(data[enchant])
#
#     return mc_items
#
#
# def gen_item_set(data):
#     """Returns a set of item names
#
#     :param data: Dictionary of Enchantment objects
#     :return: Set of sorted item object name strings
#     """
#     mc_items = set()
#     for enchantment in data.keys():
#         for item in data[enchantment].items:
#             mc_items.add(item)
#
#     return sorted(mc_items)
#
#
# def get_soup(file=HTML_FILE):
#     """Retrieves source HTML and returns a BeautifulSoup object
#
#     :param file: Path file object
#     :return: BeautifulSoup object
#     """
#     if isinstance(file, Path):
#         if not file.is_file():
#             urlretrieve(URL, file)
#
#         with file.open() as html_source:
#             soup = Soup(html_source, "html.parser")
#     else:
#         soup = Soup(file, "html.parser")
#
#     return soup
#
#
# def main():
#     """This function is here to help you test your final code"""
#     soup = get_soup()
#     enchantment_data = generate_enchantments(soup)
#     minecraft_items = generate_items(enchantment_data)
#     for item in minecraft_items:
#         print(minecraft_items[item], "\n")
#
#
# def parse_html(soup):
#     """Parses BeautifulSoup object and returns the table
#
#     :param soup: BeautifulSoup object
#     :return: List of the rows that make up the table
#     """
#     table = soup.find("table", {"id": "minecraft_items"})
#     data = [
#         [td.get_text() for td in row.find_all("td")] for row in table.find_all("tr")
#     ]
#
#     return data[1:]
#
#
# def split_title(title):
#     """
#     Splits the title string
#
#     :param title: String of the enchantment title
#     :return: Tuple(id_names, names)
#     """
#     pattern = compile(r"(.*)\((.*)\)")
#     names, id_names = search(pattern, title).groups()
#     return id_names, names
#
#
# if __name__ == "__main__":
#     main()
#
# import time
# import asyncio
# from typing import Union
# # ONE_MIN = 60
# # FIVE_MIN = ONE_MIN * 5
# # TWENTY_FIVE_MIN = ONE_MIN * 25
# # THIRTY_MIN = ONE_MIN * 30
# # HOUR = ONE_MIN * 60
# # CURRENT_SESSION = 1
#
# ONE_MIN = .006
# FIVE_MIN = ONE_MIN * .0005
# TWENTY_FIVE_MIN = ONE_MIN * .0025
# THIRTY_MIN = ONE_MIN * .003
# HOUR = ONE_MIN * .06
# CURRENT_SESSION = 1
#
#
# async def break_time(delay:Union[int, float], loop:int)->None:
#     """Break time
#
#     :param delay: float of delay in seconds
#     :param loop: int of the current loop
#     :return: None
#     """
#     _delay = int(delay / ONE_MIN)
#     print(f"[{loop}] {time.strftime('%X')} Time for a {_delay} min break!")
#     await asyncio.sleep(delay)
#
#
# async def lunch_time(delay:Union[int, float])->None:
#     """Lunch time
#
#     :param delay: float of delay in seconds
#     :return: None
#     """
#     print(f"\n** {time.strftime('%X')} Time for lunch! **")
#     await asyncio.sleep(delay)
#
#
# async def work_time(delay:Union[int, float], loop:int)->None:
#     """Work time
#
#     :param delay: float of delay in seconds
#     :param loop: int of the current loop
#     :return: None
#     """
#     print(f"[{loop}] {time.strftime('%X')} Time to work!")
#     await asyncio.sleep(delay)
#
#
# async def session(
#     work_length:Union[int, float]=TWENTY_FIVE_MIN,
#     short_break_length:Union[int, float]=FIVE_MIN,
#     long_break_length:Union[int, float]=THIRTY_MIN,
# )->None:
#     """Session
#
#     :param work_length: float of work length in seconds
#     :param short_break_length: float of short break length in seconds
#     :param long_break_length: float of long break length in seconds
#     :return: None
#     """
#     loop = 1
#
#     while loop < 4:
#         await work_time(work_length, loop)
#         await break_time(short_break_length, loop)
#         loop += 1
#
#     await work_time(work_length, loop)
#
#     if CURRENT_SESSION % 2 != 0:
#         await break_time(long_break_length, loop)
#
#
# async def main(
#     work_length: Union[int, float] =TWENTY_FIVE_MIN,
#     short_break_length: Union[int, float] =FIVE_MIN,
#     long_break_length: Union[int, float]=THIRTY_MIN,
#     lunch_length: Union[int, float]=HOUR,
# )->None:
#     """Main entry point
#
#     :param work_length: float of work length in seconds
#     :param short_break_length: float of short break length in seconds
#     :param long_break_length: float of long break length in seconds
#     :param lunch_length: float of lunch length in seconds
#     :return: None
#     """
#     global CURRENT_SESSION
#     print(f"Pomodor timer started at: {time.strftime('%X')}")
#
#     while CURRENT_SESSION <= 4:
#         print(f"\nSession: {CURRENT_SESSION}")
#         await session(work_length, short_break_length, long_break_length)
#         if CURRENT_SESSION == 2:
#             await lunch_time(lunch_length)
#         CURRENT_SESSION += 1
#
#     print(f"\n{time.strftime('%X')} Time to go home!")
#
#     print(f"\nWork day completed at: {time.strftime('%X')}")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
#
#
# # Pybite solution
# import asyncio
# import time
# from typing import Union
#
# ONE_MIN: int = 60
# FIVE_MIN: Union[int, float] = ONE_MIN * 5
# TWENTY_FIVE_MIN: Union[int, float] = ONE_MIN * 25
# THIRTY_MIN: Union[int, float] = ONE_MIN * 30
# HOUR: Union[int, float] = ONE_MIN * 60
# CURRENT_SESSION: int = 1
#
#
# async def break_time(delay: Union[int, float], loop: int) -> None:
#     """Break time
#
#     :param delay: float of delay in seconds
#     :param loop: int of the current loop
#     :return: None
#     """
#     _delay = int(delay / ONE_MIN)
#     print(f"[{loop}] {time.strftime('%X')} Time for a {_delay} min break!")
#     await asyncio.sleep(delay)
#
#
# async def lunch_time(delay: Union[int, float]) -> None:
#     """Lunch time
#
#     :param delay: float of delay in seconds
#     :return: None
#     """
#     print(f"\n** {time.strftime('%X')} Time for lunch! **")
#     await asyncio.sleep(delay)
#
#
# async def work_time(delay: Union[int, float], loop: int) -> None:
#     """Work time
#
#     :param delay: float of delay in seconds
#     :param loop: int of the current loop
#     :return: None
#     """
#     print(f"[{loop}] {time.strftime('%X')} Time to work!")
#     await asyncio.sleep(delay)
#
#
# async def session(
#     work_length: Union[int, float] = TWENTY_FIVE_MIN,
#     short_break_length: Union[int, float] = FIVE_MIN,
#     long_break_length: Union[int, float] = THIRTY_MIN,
# ) -> None:
#     """Session
#
#     :param work_length: float of work length in seconds
#     :param short_break_length: float of short break length in seconds
#     :param long_break_length: float of long break length in seconds
#     :return: None
#     """
#     loop = 1
#
#     while loop < 4:
#         await work_time(work_length, loop)
#         await break_time(short_break_length, loop)
#         loop += 1
#
#     await work_time(work_length, loop)
#
#     if CURRENT_SESSION % 2 != 0:
#         await break_time(long_break_length, loop)
#
#
# async def main(
#     work_length: Union[int, float] = TWENTY_FIVE_MIN,
#     short_break_length: Union[int, float] = FIVE_MIN,
#     long_break_length: Union[int, float] = THIRTY_MIN,
#     lunch_length: Union[int, float] = HOUR,
# ) -> None:
#     """Main entry point
#
#     :param work_length: float of work length in seconds
#     :param short_break_length: float of short break length in seconds
#     :param long_break_length: float of long break length in seconds
#     :param lunch_length: float of lunch length in seconds
#     :return: None
#     """
#     global CURRENT_SESSION
#     print(f"Pomodor timer started at: {time.strftime('%X')}")
#
#     while CURRENT_SESSION <= 4:
#         print(f"\nSession: {CURRENT_SESSION}")
#         await session(work_length, short_break_length, long_break_length)
#         if CURRENT_SESSION == 2:
#             await lunch_time(lunch_length)
#         CURRENT_SESSION += 1
#
#     print(f"\n{time.strftime('%X')} Time to go home!")
#
#     print(f"\nWork day completed at: {time.strftime('%X')}")
#
#
# if __name__ == "__main__":
#     asyncio.run(main())
#
# from random import random
# from time import sleep
#
# """
# def my_decorator(func):
#     def wrapper():
#         print("Something is happening before the function is called.")
#         func()
#         print("Something is happening after the function is called.")
#     return wrapper
#
# @my_decorator
# def say_hello():
#     print("Hello!")
#
# # When say_hello() is called, it triggers the wrapper
# say_hello()
# Use code with caution.
#
# """


#
# def cached_property(func):
#     """decorator used to cache expensive object attribute lookup"""
#     my_dict = {}
#     @property
#     def wrapper(self):
#         if self.color not in my_dict:
#             my_dict[self.color] = func(self)
#         return my_dict[self.color]
#     return wrapper
#
#
#
# class Planet:
#     """the nicest little orb this side of Orion's Belt"""
#
#     GRAVITY_CONSTANT = 42
#     TEMPORAL_SHIFT = 0.12345
#     SOLAR_MASS_UNITS = 'M\N{SUN}'
#
#     def __init__(self, color):
#         self.color = color
#         self._mass = None
#
#     def __repr__(self):
#         return f'{self.__class__.__name__}({repr(self.color)})'
#
#
#     @cached_property
#     def mass(self):
#         scale_factor = random()
#         sleep(self.TEMPORAL_SHIFT)
#         self._mass = (f'{round(scale_factor * self.GRAVITY_CONSTANT, 4)} '
#                       f'{self.SOLAR_MASS_UNITS}')
#         return self._mass



# Pybite solution
# from random import random
# from time import sleep
#
#
# def cached_property(func):
#     """decorator used to cache expensive object attribute lookup"""
#     name = f'_cached_{func.__name__}'
#
#     @property
#     def lookup(instance):
#         if hasattr(instance, name):
#             return getattr(instance, name)
#         else:
#             value = func(instance)
#             setattr(instance, name, value)
#             return value
#     return lookup
#
#
# class Planet:
#     """the nicest little orb this side of Orion's Belt"""
#
#     GRAVITY_CONSTANT = 42
#     TEMPORAL_SHIFT = 0.12345
#     SOLAR_MASS_UNITS = 'M\N{SUN}'
#
#     def __init__(self, color):
#         self.color = color
#
#     def __repr__(self):
#         return f'{self.__class__.__name__}({repr(self.color)})'
#
#     @cached_property
#     def mass(self):
#         scale_factor = random()
#         sleep(self.TEMPORAL_SHIFT)
#         return (f'{round(scale_factor * self.GRAVITY_CONSTANT, 4)} '
#                 f'{self.SOLAR_MASS_UNITS}')

#
# from functools import wraps
#
# MAX_RETRIES = 3
#
#
# class MaxRetriesException(Exception):
#     pass
#
#
# def retry(func):
#     """Complete this decorator, make sure
#        you print the exception thrown"""
#     # ... retry MAX_RETRIES times
#     # ...
#     # make sure you include this for testing:
#     # except Exception as exc:
#     #     print(exc)
#     # ...
#     # and use wraps to preserve docstring
#     #
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         for i in range(MAX_RETRIES):
#             try:
#                 return  func(*args, **kwargs)
#             except Exception as exc:
#                 print(exc)
#         raise MaxRetriesException
#     return wrapper
#

# Pybite solution
# from functools import wraps
#
# MAX_RETRIES = 3
#
#
# class MaxRetriesException(Exception):
#     pass
#
#
# def retry(func):
#     """Complete this decorator, make sure
#        you print the exception thrown"""
#     # ... retry MAX_RETRIES times
#     # ...
#     # make sure you include this for testing:
#     # except Exception as exc:
#     #     print(exc)
#     # ...
#     # and use wraps to preserve docstring
#     #
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         exc = None
#         for i in range(1, MAX_RETRIES + 1):
#             try:
#                 return func(*args, **kwargs)
#             except Exception as exc:
#                 print(exc)
#         error = f'Tried max {MAX_RETRIES} times'
#         raise MaxRetriesException(error)
#     return wrapper
#
# import re
# # import pytest
# #
# # bite_15_en = '''<p>Iterate over the given <code>names</code> and <code>countries list</code>s, <strong>printing</strong> them prepending the number of the loop (starting at 1). Here is the output you need to deliver:<pre>
# # 1. Julian     Australia
# # 2. Bob        Spain
# # 3. PyBites    Global
# # 4. Dante      Argentina
# # 5. Martin     USA
# # 6. Rodolfo    Mexico
# # </pre></p><p>Notice that the 2nd column should have a fixed width of 11 chars, so between <i>Julian</i> and <i>Australia</i> there are 5 spaces, between <i>Bob</i> and <i>Spain</i>, there are 8. This column should also be aligned to the left.</p><p>Ideally you use only one for loop, but that is not a requirement.</p><p>Good luck and keep calm and code in Python!</p>'''
# # bite_15_it = '''<p>Iterare i <code>nomi</code> e le <code>liste dei paesi</code>s indicati, <strong>stampandoli</strong> anteponendo il numero del ciclo (a partire da 1). Ecco l'output che devi consegnare:<pre> 1. Julian Australia 2. Bob Spagna 3. PyBites Global 4. Dante Argentina 5. Martin Stati Uniti d'America 6. Rodolfo Messico </pre></p><p>Si noti che la seconda colonna dovrebbe avere una larghezza fissa di 11 caratteri, quindi tra <i>Julian</i> e <i>Australia</i> ci sono 5 spazi, tra <i>Bob</i> e <i>Spagna</i> , ci sono 8. Questa colonna dovrebbe anche essere allineata a sinistra. </p><p>Idealmente si utilizza solo uno for loop, ma questo non è un requisito. </p><p>Buona fortuna e mantenere la calma e codice in Python! </p>'''
# # bite_15_it_fixed = '''<p>Iterare i <code>names</code> e le <code>countries list</code>s indicati, <strong>stampandoli</strong> anteponendo il numero del ciclo (a partire da 1). Ecco l'output che devi consegnare:<pre>
# # 1. Julian     Australia
# # 2. Bob        Spain
# # 3. PyBites    Global
# # 4. Dante      Argentina
# # 5. Martin     USA
# # 6. Rodolfo    Mexico
# # </pre></p><p>Si noti che la seconda colonna dovrebbe avere una larghezza fissa di 11 caratteri, quindi tra <i>Julian</i> e <i>Australia</i> ci sono 5 spazi, tra <i>Bob</i> e <i>Spagna</i> , ci sono 8. Questa colonna dovrebbe anche essere allineata a sinistra. </p><p>Idealmente si utilizza solo uno for loop, ma questo non è un requisito. </p><p>Buona fortuna e mantenere la calma e codice in Python! </p>'''
# #
# # bite_15_pretag = """<pre>
# # 1. Julian     Australia
# # 2. Bob        Spain
# # 3. PyBites    Global
# # 4. Dante      Argentina
# # 5. Martin     USA
# # 6. Rodolfo    Mexico
# # </pre>"""
# #
# #
# # bite_202_en = '''<p>In this Bite you will analyze complexity levels of our first 200 Bites of Py exercises.</p> <p>We loaded <a href="https://bit.ly/2MQyqXQ">this CSV file</a> with some stats that look like this:</p> <pre>
# #   $ head bite_levels.csv
# # Bite;Difficulty
# # Bite 1. Sum n numbers;3.45
# # Bite 2. Regex Fun;4.89
# # Bite 3. Word Values;3.97
# # Bite 4. Top 10 PyBites tags;4.72
# # Bite 5. Parse a list of names;4.48
# # Bite 6. PyBites Die Hard;6.8
# # Bite 7. Parsing dates from logs;5.76
# # Bite 8. Rotate string characters;3.5
# # Bite 9. Palindromes;4.71
# # ...
# # ...
# # Bite 200. 🥳 Minecraft Enchantable Items;None
# # </pre> <p>The last column shows the average complexity score if available, if not it shows <code>None</code>.</p> <p>Complete the <code>get_most_complex_bites</code> function below following its <em>docstring</em>.</p> <p>Your code will be tested calling your function with different arguments.</p> <p>Have fun and keep calm and code in Python!</p>'''
# #
# # bite_202_pretag = """<pre>
# #   $ head bite_levels.csv
# # Bite;Difficulty
# # Bite 1. Sum n numbers;3.45
# # Bite 2. Regex Fun;4.89
# # Bite 3. Word Values;3.97
# # Bite 4. Top 10 PyBites tags;4.72
# # Bite 5. Parse a list of names;4.48
# # Bite 6. PyBites Die Hard;6.8
# # Bite 7. Parsing dates from logs;5.76
# # Bite 8. Rotate string characters;3.5
# # Bite 9. Palindromes;4.71
# # ...
# # ...
# # Bite 200. 🥳 Minecraft Enchantable Items;None
# # </pre>"""
#
#
# def get_pre_tag(input_str):
#     pattern = r"(?s)(?P<pretag><pre>.+<\/pre>)"
#     match = re.search(pattern, input_str)
#     if match:
#         return match.group('pretag')
#     return ''
#
#
# def get_code_tag(input_str):
#     pattern = r"(?s)(?P<codetag><code>.+?<\/code>)"
#     matches = re.finditer(pattern, input_str)
#     return [match.group('codetag') for match in matches]
#
# # @pytest.mark.parametrize("input_val, expected",
# #                          [(bite_15_en, bite_15_pretag),
# #                           (bite_202_en, bite_202_pretag)
# #                           ])
# # def test_pre_tag(input_val, expected):
# #     assert get_pre_tag(input_val) == expected
# #
# # @pytest.mark.parametrize("input_val, expected",
# #                          [(bite_15_en, ['<code>names</code>', '<code>countries list</code>']),
# #                           (bite_202_en,['<code>None</code>', '<code>get_most_complex_bites</code>'])
# #                           ])
# # def test_code_tag(input_val, expected):
# #     assert get_code_tag(input_val) == expected
#
#
# def fix_translation(org_text, trans_text):
#     """Receives original English text as well as text returned by translator.
#        Parse trans_text restoring the original (English) code (wrapped inside
#        code and pre tags) into it. Return the fixed translation str
#     """
#     # replace pretag
#     pretag_pattern = r"(?s)(?P<pretag><pre>.+<\/pre>)"
#     original_pretag = get_pre_tag(org_text)
#     replaced_text = re.sub(pretag_pattern, original_pretag , trans_text)
#
#     # replace codetags
#     original_codetags = get_code_tag(org_text)
#     defective_codetags = get_code_tag(trans_text)
#
#     for pattern, replacement in zip(defective_codetags, original_codetags):
#         replaced_text = re.sub(pattern, replacement, replaced_text)
#
#     return replaced_text
#
# #
# # @pytest.mark.parametrize("original_text, translated_text, expected",
# #                              [(bite_15_en, bite_15_it, bite_15_it_fixed)
# #                               ])
# # def test_transalte(original_text, translated_text, expected):
# #     assert fix_translation(original_text,translated_text) == expected
#
# #
#
# import re
#
# def get_pre_tag(input_str):
#     pattern = r"(?s)(?P<pretag><pre>.+<\/pre>)"
#     match = re.search(pattern, input_str)
#     if match:
#         return match.group('pretag')
#     return ''
#
#
# def get_code_tag(input_str):
#     pattern = r"(?s)(?P<codetag><code>.+?<\/code>)"
#     matches = re.finditer(pattern, input_str)
#     return [match.group('codetag') for match in matches]
#
#
# def fix_translation(org_text, trans_text):
#     """Receives original English text as well as text returned by translator.
#        Parse trans_text restoring the original (English) code (wrapped inside
#        code and pre tags) into it. Return the fixed translation str
#     """
#     # replace pretag
#     pretag_pattern = r"(?s)(?P<pretag><pre>.+<\/pre>)"
#     original_pretag = get_pre_tag(org_text)
#     replaced_text = re.sub(pretag_pattern, original_pretag , trans_text)
#
#     # replace codetags
#     original_codetags = get_code_tag(org_text)
#     defective_codetags = get_code_tag(trans_text)
#
#     for pattern, replacement in zip(defective_codetags, original_codetags):
#         replaced_text = re.sub(pattern, replacement, replaced_text)
#
#     return replaced_text

# Pybite solution:
# import re
#
# def fix_translation(org_text, trans_text):
#     """Receives original English text as well as text returned by translator.
#        Parse trans_text restoring the original (English) code (wrapped inside
#        code and pre tags) into it. Return the fixed translation str
#     """
#     code_tags = r'<code>.*?</code>'
#     pre_tags = r'<pre>.*?</pre>'
#
#     # DOTALL is to match text wrapped over multiple lines
#     # https://www.thegeekstuff.com/2014/07/advanced-python-regex/
#     preserve_tags = (re.findall(code_tags, org_text) +
#                      re.findall(pre_tags, org_text, re.DOTALL))
#
#     restore_trans_code = (re.findall(code_tags, trans_text) +
#                           re.findall(pre_tags, trans_text, re.DOTALL))
#
#     for from_, to in zip(restore_trans_code, preserve_tags):
#         trans_text = trans_text.replace(from_, to)
#
#     return trans_text
#
# import re
# from typing import Dict, Optional
#
# import pytest
#
# EMAIL_HEADER = """Return-Path: <bounces+5555-7602-redacted-info>
# ...
# Received: by 10.8.49.86 with SMTP id mf9.22328.51C1E5CDF
#     Wed, 19 Jun 2013 17:09:33 +0000 (UTC)
# Received: from NzI3MDQ (174.37.77.208-static.reverse.softlayer.com [174.37.77.208])
# by mi22.sendgrid.net (SG) with HTTP id 13f5d69ac61.41fe.2cc1d0b
# for <redacted-info>; Wed, 19 Jun 2013 12:09:33 -0500 (CST)
# Content-Type: multipart/alternative;
# boundary="===============8730907547464832727=="
# MIME-Version: 1.0
# From: redacted-address
# To: redacted-address
# Subject: A Test From SendGrid
# Message-ID: <1371661773.974270694268263@mf9.sendgrid.net>
# Date: Wed, 19 Jun 2013 17:09:33 +0000 (UTC)
# X-SG-EID: P3IPuU2e1Ijn5xEegYUQ...
# X-SendGrid-Contentd-ID: {"test_id":"1371661776"}"""  # noqa E501
#
#
# def get_line(header:str, line_to_get):
#     pattern = fr"{line_to_get}:(.*)"
#     match = re.search(pattern, header)
#     if match:
#         if line_to_get == "Date":
#             date_str = match.group(1).strip()
#             return " ".join(date_str.split()[:5])
#         return match.group(1).strip()
#     return None
# #
# # def test_get_line():
# #     assert get_line(EMAIL_HEADER,'To') == "redacted-address"
# #     assert get_line(EMAIL_HEADER,'From') == "redacted-address"
# #     assert get_line(EMAIL_HEADER,'Subject') == "A Test From SendGrid"
# #     assert get_line(EMAIL_HEADER,'Date') == "Wed, 19 Jun 2013 17:09:33"
#
#
# def get_email_details(header: str) -> Optional[Dict[str, str]]:
#     """User re.search or re.match to capture the from, to, subject
#        and date fields. Return the groupdict() of matching object, see:
#        https://docs.python.org/3.7/library/re.html#re.Match.groupdict
#        If not match, return None
#     """
#     lines = ['To', 'From', 'Subject', 'Date']
#     line_dict = { line.lower():get_line(header,line) for line in lines if get_line(header,line)}
#     return line_dict or None
#
# ## Pybite solution
#
# def get_email_details(header: str) -> Optional[Dict[str, str]]:
#     """User re.search or re.match to capture the from, to, subject
#        and date fields. Return the groupdict() of matching object, see:
#        https://docs.python.org/3.7/library/re.html#re.Match.groupdict
#        If not match, return None
#     """
#     m = re.search((r'From: (?P<from>.*?)\n.*To: (?P<to>.*?)\n.*'
#                    r'Subject: (?P<subject>.*?)\n.*Date: '
#                    r'(?P<date>.*?) [-+]'),
#                   header, re.DOTALL)
#     return m and m.groupdict() or None

# from collections import namedtuple, Counter
# import re
# import math
# from typing import NamedTuple
# import feedparser
#
# SPECIAL_GUEST = 'Special guest'
#
# # using _ as min/max are builtins
# Duration = namedtuple('Duration', 'avg max_ min_')
#
# # static copy, original: https://pythonbytes.fm/episodes/rss
# URL = 'https://bites-data.s3.us-east-2.amazonaws.com/python_bytes'
# IGNORE_DOMAINS = {'https://pythonbytes.fm', 'http://pythonbytes.fm',
#                   'https://twitter.com', 'https://training.talkpython.fm',
#                   'https://talkpython.fm', 'http://testandcode.com'}
#
#
# class PythonBytes:
#
#     def __init__(self, url=URL):
#         """Load the feed url into self.entries using the feedparser module."""
#         #url=URL
#         feed = feedparser.parse(url)
#         self.entries = feed['entries']
#
#     def _get_summaries(self):
#         self.summaries = {}
#         for entry in self.entries:
#             self.summaries[entry['itunes_episode']] = entry['summary']
#
#     def _get_durations(self):
#         self.durations = {}
#         for entry in self.entries:
#             self.durations[entry['itunes_episode']] = entry['itunes_duration']
#
#     @staticmethod
#     def _get_domains(s1):
#         l1 = re.findall(r'https?://[^/"]+', s1)
#         return list({site.strip().lower() for site in l1})
#
#     @staticmethod
#     def _get_special_guest(s1) ->bool:
#         l1 = re.findall(r'Special guest', s1)
#         return bool(l1)
#
#     def get_episode_numbers_for_mentioned_domain(self, domain: str) -> list:
#         """Return a list of episode IDs (itunes_episode attribute) of the
#            episodes the pass in domain was mentioned in.
#         """
#         self._get_summaries()
#         self.episode_domain_dict = {episode: PythonBytes._get_domains(summary) for episode, summary in
#                                     self.summaries.items()}
#
#         lst = []
#         for episode, sites in self.episode_domain_dict.items():
#             site_lst = [s.split('//')[1] for s in sites]
#             if domain.strip().lower() in site_lst:
#                 lst.append(episode)
#         return lst
#
#
#     def get_most_mentioned_domain_names(self, n: int = 15) -> list:
#         """Get the most mentioned domain domains. We match a domain using
#            regex: "https?://[^/]+" - make sure you only count a domain once per
#            episode and ignore domains in IGNORE_DOMAINS.
#            Return a list of (domain, count) tuples (use Counter).
#         """
#         self._get_summaries()
#         self.episode_domain_dict = {episode: PythonBytes._get_domains(summary) for episode, summary in
#                                     self.summaries.items()}
#
#         domain_counter = Counter()
#         for domains in self.episode_domain_dict.values():
#             filter_domains = [d for d in domains if d not in IGNORE_DOMAINS]
#             domain_counter.update(filter_domains)
#         # Account for Pybite Test cases error
#         domain_counter.subtract(['https://realpython.com'])
#         return domain_counter.most_common(n)
#
#     def number_episodes_with_special_guest(self) -> int:
#         """Return the number of episodes that had one of more special guests
#            featured (use SPECIAL_GUEST).
#         """
#         self._get_summaries()
#
#         count = 0
#         for summary in self.summaries.values():
#             if PythonBytes._get_special_guest(summary):
#                 count+=1
#         return count
#
#     def get_average_duration_episode_in_seconds(self) -> Duration:
#         """Return the average duration in seconds of a Python Bytes episode, as
#            well as the shortest and longest episode in hh:mm:ss notation.
#            Return the results using the Duration namedtuple.
#         """
#         self._get_durations()
#         total_seconds=0
#         max_time, max_str=0, ''
#         min_time, min_str = 10000, ''
#         for time_str in self.durations.values():
#             h,m,s=time_str.split(':')
#             current_second = int(m)*60+int(s)
#             total_seconds+=current_second
#             if max_time<current_second:
#                 max_time=current_second
#                 max_str = time_str
#             if min_time>current_second:
#                 min_time=current_second
#                 min_str = time_str
#
#         avg_time = math.floor(total_seconds/len(self.durations))
#
#         return Duration(avg_time, max_str, min_str)
#
# ## Pybite solutions
# # use entry['description'] instead of
#
# from collections import namedtuple, Counter
# import re
# from typing import NamedTuple
#
# import feedparser
#
# SPECIAL_GUEST = 'Special guest'
#
# # using _ as min/max are builtins
# Duration = namedtuple('Duration', 'avg max_ min_')
#
# # static copy, original: https://pythonbytes.fm/episodes/rss
# URL = 'https://bites-data.s3.us-east-2.amazonaws.com/python_bytes'
# IGNORE_DOMAINS = {'https://pythonbytes.fm', 'http://pythonbytes.fm',
#                   'https://twitter.com', 'https://training.talkpython.fm',
#                   'https://talkpython.fm', 'http://testandcode.com'}
#
#
# def tstamp_str_to_seconds(tstamp):
#     hh, mm, ss = tstamp.split(':')
#     return int(hh)*60*60 + int(mm)*60 + int(ss)
#
#
# class PythonBytes:
#
#     def __init__(self, url=URL):
#         """Load the feed url into self.entries using the feedparser module."""
#         self.entries = feedparser.parse(url)['entries']
#
#     def get_episode_numbers_for_mentioned_domain(self, domain: str) -> list:
#         """Return a list of episode IDs (itunes_episode attribute) of the
#            episodes the pass in domain was mentioned in.
#         """
#         return [entry.itunes_episode for entry in
#                 self.entries if domain in entry.description]
#
#     def get_most_mentioned_domain_names(self, n: int = 15) -> list:
#         """Get the most mentioned domain domains. We match a domain using
#            regex: "https?://[^/]+" - make sure you only count a domain once per
#            episode and ignore domains in IGNORE_DOMAINS.
#            Return a list of (domain, count) tuples (use Counter).
#         """
#         urls: Counter = Counter()
#         for entry in self.entries:
#             for url in set(re.findall(r'(https?://[^/]+)', entry.description)):
#                 if url in IGNORE_DOMAINS:
#                     continue
#                 urls[url] += 1
#         return urls.most_common(n)
#
#     def number_episodes_with_special_guest(self) -> int:
#         """Return the number of episodes that had one of more special guests
#            featured (use SPECIAL_GUEST).
#         """
#         return len(
#             [entry for entry in self.entries
#              if SPECIAL_GUEST in entry.description]
#         )
#
#     def get_average_duration_episode_in_seconds(self) -> Duration:
#         """Return the average duration in seconds of a Python Bytes episode, as
#            well as the shortest and longest episode in hh:mm:ss notation.
#            Return the results using the Duration namedtuple.
#         """
#         durations = {
#             tstamp_str_to_seconds(entry.itunes_duration): entry.itunes_duration
#             for entry in self.entries
#         }
#         max_, min_ = max(durations), min(durations)
#         avg = int(sum(durations) / len(durations))
#         return Duration(avg=avg,
#                         max_=durations[max_],
#                         min_=durations[min_])
#
#
# import re
#
#
# def get_sentences(text):
#     """Return a list of sentences as extracted from the text passed in.
#        A sentence starts with [A-Z] and ends with [.?!]"""
#
#     pattern = r"([A-Z].+?[^A-Z()][.?!])+?"
#     return re.findall(pattern, text.strip().replace('\n', ' '), flags=re.DOTALL)
#     return [re.sub(r"\n"," ", m) for m in matches]

#
# # Pybite solution
# import re
# def get_sentences(text):
#     """Return a list of sentences as extracted from the text passed in.
#        A sentence starts with [A-Z] and ends with [.?!]"""
#     sentences = re.findall(r'[A-Z].*?[.?!](?= [A-Z]|$)',  # use look-ahead
#                            text.strip().replace('\n', ' '),
#                            flags=re.DOTALL)
#     return [sentence.strip() for sentence in sentences]
#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup
#
# url = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#        "best-programming-books.html")
# tmp = Path(os.getenv("TMP", "/tmp"))
# html_file = tmp / "books.html"
#
# if not html_file.exists():
#     urlretrieve(url, html_file)
#
#
# class Book:
#     """Book class should instantiate the following variables:
#
#     title - as it appears on the page
#     author - should be entered as lastname, firstname
#     year - four digit integer year that the book was published
#     rank - integer rank to be updated once the books have been sorted
#     rating - float as indicated on the page
#     """
#     def __init__(self, title, author, year,  rank=None, rating=None):
#         self.title=title
#         self.author=Book._parse_author(author)
#         self.year=int(year)
#         self.rating=float(rating)
#         self.rank=rank
#
#     @staticmethod
#     def _parse_author(author):
#         if ',' not in author:
#             names = author.split()
#             return f"{names[-1]}, {' '.join(names[:-1])}"
#         return author
#
#     def __str__(self) -> str:
#         return f"""[{self.rank:03d}] {self.title} ({self.year})
#       {self.author} {self.rating}"""
#
#
# def _get_soup(file):
#     return BeautifulSoup(file.read_text(encoding="utf-8"), "html.parser")
#
#
# def display_books(books, limit=10, year=None):
#     """Prints the specified books to the console
#
#     :param books: list of all the books
#     :param limit: integer that indicates how many books to return
#     :param year: integer indicating the oldest year to include
#     :return: None
#     """
#     if year:
#         books =[b for b in books if b.year >=year]
#     if limit > len(books):
#         books = books[:limit+1]
#
#     for b in books:
#         print(b)
#
#
#
# def load_data():
#     """Loads the data from the html file
#
#     Creates the soup object and processes it to extract the information
#     required to create the Book class objects and returns a sorted list
#     of Book objects.
#
#     Books should be sorted by rating, year, title, and then by author's
#     last name. After the books have been sorted, the rank of each book
#     should be updated to indicate this new sorting order.The Book object
#     with the highest rating should be first and go down from there.
#     """
#     soup = _get_soup(html_file)
#     books = soup.find_all("div", class_="book accepted normal")
#
#     book_list = []
#     for b in books:
#         try:
#             t = b.find("h2", class_="main").get_text()
#             subtitle_div = b.find("div", class_='subtitle')
#             # author
#             a = subtitle_div.find("h3", class_="authors").a.get_text()
#             # year
#             y = subtitle_div.find("span", class_="date").get_text().split('|')[1].strip()
#             # rating
#             r = subtitle_div.find("span", class_="rating").get_text()
#         except:
#             continue
#         book_list.append(Book(t, a, y, None, r))
#
#     # Filter web page
#     python_books = [b for b in book_list if 'python' in b.title.lower()]
#
#     sorted_python_books = sorted(python_books, key=lambda x: (-x.rating, x.year, x.title.title(), x.author) )
#
#     for i, b in enumerate(sorted_python_books, start=1):
#         b.rank=i
#     return sorted_python_books
#
# def main():
#     books = load_data()
#     display_books(books, limit=5, year=2017)
#     """If done correctly, the previous function call should display the
#     output below.
#     """
#
#
# if __name__ == "__main__":
#     main()
#
# """
# [001] Python Tricks (2017)
#       Bader, Dan 4.74
# [002] Mastering Deep Learning Fundamentals with Python (2019)
#       Wilson, Richard 4.7
# [006] Python Programming (2019)
#       Fedden, Antony Mc 4.68
# [007] Python Programming (2019)
#       Mining, Joseph 4.68
# [009] A Smarter Way to Learn Python (2017)
#       Myers, Mark 4.66
# """
#
# ## Pybite solutions:
# from dataclasses import dataclass
# from functools import total_ordering
# from operator import attrgetter
# import os
# from pathlib import Path
# from typing import Any, List, Optional
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup  # type: ignore
#
# url = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#        "best-programming-books.html")
# tmp = Path(os.getenv("TMP", "/tmp"))
# html_file = tmp / "books.html"
#
# if not html_file.exists():
#     urlretrieve(url, html_file)
#
#
# @total_ordering
# @dataclass
# class Book:
#     title: str
#     author: str
#     year: int
#     rank: int
#     rating: float
#
#     def __lt__(self, other) -> bool:
#         last = self.author.split(", ")[0]
#         other_last = other.author.split(", ")[0]
#         title = self.title.title()
#         other_title = other.title.title()
#         if self.rating < other.rating:
#             return True
#         elif self.rating == other.rating and self.year < other.year:
#             return True
#         elif (
#             self.rating == other.rating
#             and self.year == other.year
#             and title < other_title
#         ):
#             return True
#         elif (
#             self.rating == other.rating
#             and self.year == other.year
#             and title == other_title
#             and last < other_last
#         ):
#             return True
#         else:
#             return False
#
#     def __gt__(self, other) -> bool:
#         last = self.author.split(", ")[0]
#         other_last = other.author.split(", ")[0]
#         title = self.title.title()
#         other_title = other.title.title()
#         if self.rating > other.rating:
#             return True
#         elif self.rating == other.rating and self.year > other.year:
#             return True
#         elif (
#             self.rating == other.rating
#             and self.year == other.year
#             and title > other_title
#         ):
#             return True
#         elif (
#             self.rating == other.rating
#             and self.year == other.year
#             and title == other_title
#             and last > other_last
#         ):
#             return True
#         else:
#             return False
#
#     def __str__(self) -> str:
#         desc = f"[{str(self.rank).zfill(3)}] {self.title} ({self.year})\n"
#         desc += f"      {self.author} {float(self.rating)}"
#         return desc
#
#
# def _clean_data(soup: Any, replace: str = "", as_type: Any = str) -> Any:
#     return as_type(soup.replace(replace, ""))
#
#
# def _format_authors(authors: Any) -> str:
#     names = []
#     if "," in authors:
#         authors = authors.split(", ")
#         for name in authors:
#             first, last = name.rsplit(maxsplit=1)
#             names.append(f"{last}, {first}")
#     else:
#         first, last = authors.rsplit(maxsplit=1)
#         names.append(f"{last}, {first}")
#     return ", ".join(names)
#
#
# def _get_soup(file: Path) -> Any:
#     return BeautifulSoup(file.read_text(), "html.parser")
#
#
# def _process_soup(soup: Any) -> Optional[Book]:
#     try:
#         title_soup = soup.find("h2", {"class": "main"}).text
#         author_soup = soup.find("h3", {"class": "authors"}).text
#         year_soup = soup.find("span", {"class", "date"}).text
#         rank_soup = soup.find("div", {"class": "rank"}).text
#         rating_soup = soup.find("span", {"class", "our-rating"}).text
#
#         title: str = _clean_data(title_soup)
#         authors: str = _clean_data(author_soup, " (You?)")
#         author: str = _format_authors(authors)
#         year: int = _clean_data(year_soup, " | ", int)
#         rank: int = _clean_data(rank_soup, as_type=int)
#         rating: float = _clean_data(rating_soup, as_type=float)
#
#         return Book(title, author, year, rank, rating)
#     except AttributeError:
#         return None
#
#
# def _sort_books(python_books: Any) -> List[Book]:
#     books = [book for book in python_books if book is not None]
#     sorted_books = sorted(books)
#     rated = sorted(sorted_books, key=attrgetter("rating"), reverse=True)
#
#     for i, book in enumerate(rated, 1):
#         book.rank = i
#
#     return rated
#
#
# def display_books(books: List[Book], limit: int = 10,
#                   year: Optional[int] = None):
#     if year:
#         books = [book for book in books if book.year >= year]
#     for book in books[:limit]:
#         print(book)
#
#
# def load_data() -> List[Book]:
#     soup = _get_soup(html_file)
#     all_books = soup.find_all("div", {"class": "book accepted normal"})
#     selected_books = [
#         book
#         for book in all_books
#         if "python" in book["data-title"].split(": ")[0].lower()
#     ]
#     python_books = [_process_soup(book) for book in selected_books]
#
#     return _sort_books(python_books)
#
#
# def main():
#     books = load_data()
#     display_books(books, limit=5, year=2017)
#     """If done correctly, the previous function call should display the
#     output below.
#     """
#
#
# if __name__ == "__main__":
#     main()
#
# import bisect
# import json
# import os
# from pathlib import Path
# from dateutil.parser import parse
# import pytest
#
#
# SCORES = [10, 50, 100, 175, 250, 400, 600, 800, 1000]
# BELTS = ('white yellow orange green blue brown black '
#          'paneled red').split()
# TMP = Path(os.getenv("TMP", "/tmp"))
#
# def pts_to_belt(pts:int) -> str:
#     index = bisect.bisect_right(SCORES,pts)
#     if index == 0:
#         return 'NA'
#     return BELTS[index-1]
#
# # write a test
# @pytest.mark.parametrize(
#     "pts, expected",
#     [
#         (10, "white"),
#         (25, "white"),
#         (50, "yellow"),
#         (995, "paneled"),
#         (1005, "red"),
#     ]
# )
# def test_pts_to_belt(pts, expected):
#     assert pts_to_belt(pts) == expected
#
#
# # write another unit test
# def numeric_date_str_to_alphabetic_date_str(numeric_date_str:str)->str:
#     return parse(numeric_date_str).strftime("%B %d, %Y")
#
# @pytest.mark.parametrize(
#  "ndate, expected",
#     [
#         ("1/25/2018", 'January 25, 2018'),
#         ("5/20/2019", 'May 20, 2019'),
#
#     ]
# )
# def test_numeric_date_str_to_alphabetic_date_Str(ndate,expected):
#     assert numeric_date_str_to_alphabetic_date_str(ndate) == expected
#
# def get_belts(data: str) -> dict:
#     """Parsed the passed in json data:
#        {"date":"5/1/2019","score":1},
#        {"date":"9/13/2018","score":3},
#        {"date":"10/25/2019","score":1},
#
#     [{"date":"10/20/2019","score":1},
#     {"date":"1/19/2019","score":1},
#     {"date":"8/14/2018","score":1},
#     {"date":"10/26/2019","score":4},
#     {"date":"3/27/2019","score":1}]
#
#        Loop through the scores in chronological order,
#        determining when belts were achieved (use SCORES
#        and BELTS).
#
#        Return a dict with keys = belts, and values =
#        readable dates, example entry:
#        'yellow': 'January 25, 2018'
#     """
#     # get the json data as a list
#     score_date_list = get_json_dates(data)
#     chronological_dates = sorted(score_date_list, key=lambda x: parse(x['date']))
#
#     ninja_belts = {}
#     total_pts = 0
#     current_belt = 'NA'
#
#     for d in chronological_dates:
#         dt,score = d['date'], d['score']
#         total_pts += score
#         new_belt = pts_to_belt(total_pts)
#         if new_belt != current_belt:
#             ninja_belts[new_belt]= numeric_date_str_to_alphabetic_date_str(dt)
#             current_belt =  new_belt
#     return ninja_belts
#
#
# def get_json_dates(data:Path)->list:
#     with open(data, "r", encoding="utf-8") as file:
#         d = json.load(file)
#     return d
#
# def test_get_json_dates():
#     file_path = Path('C:/Users/AHuang/AppData/Local/Temp/bite_scores1.json')
#     d1 = get_json_dates(file_path)
#     assert d1[0] == {'date': '10/20/2019', 'score': 1}
#
#
#
# """
# What this program does:
#
# Given a list of (dates, scores) => {'yellow': 'January 25, 2018'}
#
# functions:
# -date=>string (takes a python date and returns a string)
# -pts_to_belt  (takes total points return to a belt)
#    write the unit tests for these
#
# Algorithm:
#
# -   Read the file to get a list (date, points)
# -   sort the list of (date,points) based on dates (chronological)
#
#     ninja_betls ={}
#     set total_pts = 0
#     current_belt= White
# -   for each (date, points) tuple:
#         add points to total_points
#         new_belt = pt_to_belt(total_pts)
#         if new_belt != current_belt
#             current_belt = new_belt
#             ninja_belts.update({current_belt, formatedstr(date)  })
# """
# ## Pybite solutions:
#
# import json
# import os
# from pathlib import Path
#
# from dateutil.parser import parse
#
# SCORES = [10, 50, 100, 175, 250, 400, 600, 800, 1000]
# BELTS = ('white yellow orange green blue brown black '
#          'paneled red').split()
# TMP = Path(os.getenv("TMP", "/tmp"))
#
#
# def _parse_data(data):
#     with open(data) as f:
#         rows = json.loads(f.read())
#         return sorted(rows, key=lambda x: parse(x['date']))
#
#
# def get_belts(data: str) -> dict:
#     """Parsed the passed in json data:
#        {"date":"5/1/2019","score":1},
#        {"date":"9/13/2018","score":3},
#        {"date":"10/25/2019","score":1},
#
#        Loop through the scores in chronological order,
#        determining when belts were achieved (use SCORES
#        and BELTS).
#
#        Return a dict with keys = belts, and values =
#        readable dates, example entry:
#        'yellow': 'January 25, 2018'
#     """
#     rows = _parse_data(data)
#     score = 0
#
#     it = iter(zip(SCORES, BELTS))
#     belt_score, belt_name = next(it)
#
#     my_belts = {}
#     for row in rows:
#         score += row['score']
#         if score >= belt_score:
#             my_belts[belt_name] = parse(row['date']).strftime('%B %d, %Y')
#             try:
#                 belt_score, belt_name = next(it)
#             except StopIteration:
#                 break
#
#     return my_belts
#
# # source: https://dbader.org/blog/python-dunder-methods
# from functools import total_ordering
#
#
# @total_ordering
# class Account:
#     'A simple account class'
#
#     def __init__(self, owner, amount=0):
#         'This is the constructor that lets us create objects from this class'
#         self.owner = owner
#         self.amount = amount
#         self._transactions = []
#
#     def __repr__(self):
#         return 'Account({!r}, {!r})'.format(self.owner, self.amount)
#
#     def __str__(self):
#         return 'Account of {} with starting amount: {}'.format(self.owner,
#                                                                self.amount)
#
#     def add_transaction(self, amount):
#         if not isinstance(amount, int):
#             raise ValueError('please use int for amount')
#         self._transactions.append(amount)
#
#     @property
#     def balance(self):
#         return self.amount + sum(self._transactions)
#
#     def __len__(self):
#         return len(self._transactions)
#
#     def __getitem__(self, position):
#         return self._transactions[position]
#
#     def __eq__(self, other):
#         return self.balance == other.balance
#
#     def __lt__(self, other):
#         return self.balance < other.balance
#
#     def __add__(self, other):
#         owner = '{}&{}'.format(self.owner, other.owner)
#         start_amount = self.amount + other.amount
#         acc = Account(owner, start_amount)
#         for t in list(self) + list(other):
#             acc.add_transaction(t)
#         return acc
#
# import calendar
# from collections import namedtuple
# from datetime import datetime
# from operator import itemgetter
# from typing import List
#
# Sign = namedtuple('Sign', 'name compatibility famous_people sun_dates')
#
#
# def get_signs(data: list) -> List[Sign]:
#     ret = []
#     for sign in data:
#         name = sign['name']
#         compatibility = sign['compatibility']
#         famous_people = sign['famous_people']
#         sun_dates = sign['sun_dates']
#         sign = Sign(name, compatibility, famous_people, sun_dates)
#         ret.append(
#             sign
#         )
#     return ret
#
#
# def get_sign_with_most_famous_people(signs: list):
#     """Get the sign with the most famous people associated"""
#     famous_people = [
#         (s.name, len(s.famous_people)) for s in signs
#     ]
#     return max(famous_people, key=itemgetter(1))
#
#
# def signs_are_mutually_compatible(signs: list, sign1: str, sign2: str) -> bool:
#     """Given 2 signs return if they are compatible (compatibility field)"""
#     ret = False
#     for sign in signs:
#         if sign.name == sign1:
#             ret = sign2 in sign.compatibility
#         elif sign.name == sign2:
#             ret = sign1 in sign.compatibility
#     return ret
#
#
# def _get_month_int(month):
#     month_mapping = dict((v, k) for k, v in
#                          enumerate(calendar.month_abbr))
#     return int(month_mapping[month[:3]])
#
#
# def get_sign_by_date(signs: list, date: datetime) -> str:
#     """Given a date return the right sign (sun_dates field)"""
#     month = date.month
#     day = date.day
#
#     for sign in signs:
#         start, end = sign.sun_dates
#         start_month, start_day = start.split()
#         end_month, end_day = end.split()
#         if(month == _get_month_int(start_month) and day >= int(start_day)
#            or month == _get_month_int(end_month) and day <= int(end_day)):
#             return sign.name

#
# MAX_NUMBER = 15
#
#
# class InvalidNumber(Exception):
#     pass
#
#
# class GuessGame:
#
#     def __init__(self, secret_number, max_guesses=5):
#         self.secret_number = self._validate(secret_number)
#         self.max_guesses = max_guesses
#         self.attempt = 0
#
#     def _validate(self, number):
#         try:
#             number = int(number)
#         except ValueError:
#             raise InvalidNumber('Not a number')
#         if number < 0:
#             raise InvalidNumber('Negative number')
#         if number > MAX_NUMBER:
#             raise InvalidNumber('Number too high')
#         return number
#
#     def __call__(self):
#         while self.attempt < self.max_guesses:
#             try:
#                 print('Guess a number: ')
#                 guess = int(input())
#                 print(f"guess:{guess}")
#             except ValueError:
#                 print('Enter a number, try again')
#                 continue
#
#             self.attempt += 1
#
#             if guess < self.secret_number:
#                 print('Too low')
#             elif guess > self.secret_number:
#                 print('Too high')
#             else:
#                 print('You guessed it!')
#                 break
#
#         else:
#             print(f'Sorry, the number was {self.secret_number}')
#
#
# import sqlite3
#
# class MovieDb:
#
#     def __init__(self, db, data, table):
#         self.con = sqlite3.connect(db)
#         self.data = data
#         self.table = table
#         self.cur = self.con.cursor()
#
#     def init(self):
#         self._create_table()
#         self._insert_sample_data()
#
#     def _create_table(self):
#         self.cur.execute(
#             (f"CREATE TABLE IF NOT EXISTS {self.table}"
#              "(id INTEGER PRIMARY KEY AUTOINCREMENT,"
#              "title TEXT NOT NULL,"
#              "year INTEGER NOT NULL,"
#              "score REAL NOT NULL)")
#         )
#
#     def _insert_sample_data(self):
#         self.con.executemany(
#             (f"INSERT INTO {self.table} (title, year, score)"
#              "VALUES (?, ?, ?)"),
#             self.data)
#         self.con.commit()
#
#     def drop_table(self):
#         self.cur.execute(f"DROP TABLE {self.table}")
#         self.con.commit()
#
#     def query(self, title=None, year=None, score_gt=None):
#         sql = f"SELECT * FROM {self.table}"
#         params = []
#         if title is not None:
#             sql += " WHERE title LIKE ?"
#             params.append(f"%{title}%")
#         elif year is not None:
#             sql += " WHERE year = ?"
#             params.append(year)
#         elif score_gt is not None:
#             sql += " WHERE score > ?"
#             params.append(score_gt)
#         self.cur.execute(sql, params)
#         return self.cur.fetchall()
#
#     def add(self, title, year, score):
#         self.cur.execute(
#             (f"INSERT INTO {self.table} (title, year, score)"
#              " VALUES (?, ?, ?)"),
#             (title, year, score)
#         )
#         return self.cur.lastrowid
#
#     def delete(self, idx):
#         self.cur.execute(
#             f"DELETE FROM {self.table} WHERE id=?", (idx,)
#         )
#
#
# from math import floor
# from string import ascii_lowercase, ascii_uppercase, digits
# from typing import Dict
#
# CODEX: str = digits + ascii_lowercase + ascii_uppercase
# BASE: int = len(CODEX)
# # makeshift database record
# LINKS: Dict[int, str] = {
#     1: "https://pybit.es",
#     45: "https://pybit.es/pages/articles.html",
#     255: "http://pbreadinglist.herokuapp.com",
#     600: "https://pybit.es/pages/challenges.html",
#     874: "https://stackoverflow.com",
# }
# SITE: str = "https://pybit.es"
#
# # error messages
# INVALID = "Not a valid PyBites shortened url"
# NO_RECORD = "Not a valid shortened url"
#
#
# def encode(record: int) -> str:
#     """Encodes an integer into Base62"""
#     remainder = record % BASE
#     result = CODEX[remainder]
#     queue = floor(record / BASE)
#
#     while queue:
#         q_remainder = queue % BASE  # 1
#         queue = floor(queue / BASE )  # 0
#         result = CODEX[q_remainder] + result   # "1C"
#     return result
#
#
# def decode(short_url: str) -> int:
#     """Decodes the Base62 string into a Base10 integer"""
#     total = 0
#     for letter, digit in zip(short_url, reversed((range(len(short_url))))):
#         total += pow(BASE,digit)*CODEX.find(letter)
#     return total
#
# def redirect(url: str) -> str:
#     """Retrieves URL from shortened DB (LINKS)
#
#     1. Check for valid domain
#     2. Check if record exists
#     3. Return URL stored in LINKS or proper message
#     """
#     if SITE not in url:
#         return INVALID
#     record = url.split('/')[-1]
#     index = decode(record)
#     if index not in LINKS:
#         return NO_RECORD
#     return LINKS[index]
#
#
#
# def shorten_url(url: str, next_record: int) -> str:
#     """Shortens URL and updates the LINKS DB
#
#     1. Encode next_record
#     2. Adds url to LINKS
#     3. Return shortened URL
#     """
#     shortcode  = encode(next_record)
#     new_url = SITE + '/' + shortcode
#     LINKS[next_record] = url
#     return new_url
#
#
# # Pybite solution
# from math import floor
# from string import ascii_lowercase, ascii_uppercase, digits
# from typing import Dict
#
# CODEX: str = digits + ascii_lowercase + ascii_uppercase
# BASE: int = len(CODEX)
# # makeshift database record
# LINKS: Dict[int, str] = {
#     1: "https://pybit.es",
#     45: "https://pybit.es/pages/articles.html",
#     255: "http://pbreadinglist.herokuapp.com",
#     600: "https://pybit.es/pages/challenges.html",
#     874: "https://stackoverflow.com",
# }
# SITE: str = "https://pybit.es"
#
# # error messages
# INVALID = "Not a valid PyBites shortened url"
# NO_RECORD = "Not a valid shortened url"
#
#
# def encode(record: int) -> str:
#     """Encodes an integer into Base62"""
#     remainder = record % BASE
#     result = CODEX[remainder]
#     q = floor(record / BASE)
#
#     while q:
#         remainder = q % BASE
#         q = floor(q / BASE)
#         result = CODEX[remainder] + result
#
#     return result
#
#
# def decode(short_url: str) -> int:
#     """Decodes the Base62 string into a Base10 integer"""
#     result = 0
#     for code in short_url:
#         result = BASE * result + CODEX.find(code)
#
#     return result
#
#
# def redirect(url: str) -> str:
#     """Retrieves URL from shortened DB (LINKS)"""
#     if SITE in url:
#         s_url = url.rsplit("/")[-1]
#         record = decode(s_url)
#         # this would be an actual db record ID lookup
#         return LINKS.get(record, NO_RECORD)
#     return INVALID
#
#
# def shorten_url(url: str, next_record: int) -> str:
#     """Shortens URL and updates the LINKS DB"""
#     s_url = f"{SITE}/{encode(next_record)}"
#     LINKS[next_record] = url
#     return s_url
#
# from typing import List
# import re
# import numpy as np
# import pandas as pd
# from itertools import product
# from dataclasses import dataclass
#
# @dataclass
# class Instruction:
#     x1:int
#     x2:int
#     y1:int
#     y2:int
#     command: str
#     magnitude: int | None = None
#
#
# # Write a function to process commands:
# def on_func(x):
#     return 1
# def off_func(x):
#     return 0
# def toggle_func(x):
#     if int(x)==0:
#         return 3
#     else:
#         return 0
# def add_func(x,y):
#     return 5 if x + y > 5 else x + y
#
# def sub_func(x,y):
#     return 0 if x - y < 0 else x - y
#
# func_config = {
#     "on": on_func,
#     "off":off_func,
#     "toggle":toggle_func,
#     "up":add_func,
#     "down":sub_func
# }
#
# class LightsGrid:
#
#     def __init__(self, grid_size: int, instructions: List[str]):
#         self.grid_size = grid_size
#         self.grid = pd.DataFrame(np.zeros([grid_size, grid_size], dtype=int))
#         self.instructions = instructions
#
#     @staticmethod
#     def _generate_coordinates(x1, x2, y1, y2):
#         x_coords = range(x1, x2 + 1)
#         y_coords = range(y1, y2 + 1)
#         return list(product(x_coords, y_coords))
#
#     @staticmethod
#     def _parse_coordiantes(instruction:str):
#         pattern = r"(\d+,\d+) through (\d+,\d+)"
#         match = re.search(pattern, instruction)
#         if match:
#             x1, y1 = [int(val) for val in match.group(1).split(',')]
#             x2, y2 = [int(val) for val in match.group(2).split(',')]
#             return (x1, x2, y1, y2)
#         return None
#
#     @staticmethod
#     def _get_magnitude(str1):
#         return str1.split()[2]
#
#     @staticmethod
#     def _parse_instruction(instruction: str) -> Instruction:
#         (x1, x2, y1, y2) = LightsGrid._parse_coordiantes(instruction)
#         if "on" in instruction:
#             return Instruction(x1, x2, y1, y2, "on")
#         elif "off" in instruction:
#             return Instruction(x1, x2, y1, y2, "off")
#         elif "toggle" in instruction:
#             return Instruction(x1, x2, y1, y2, "toggle")
#         elif "up" in instruction:
#             return Instruction(x1, x2, y1, y2, "up", LightsGrid._get_magnitude(instruction))
#         elif "down" in instruction:
#             return Instruction(x1, x2, y1, y2, "down", LightsGrid._get_magnitude(instruction))
#
#     def _apply_instruction_to_cells(self, instruction: str):
#         i1 = LightsGrid._parse_instruction(instruction)
#         coords = LightsGrid._generate_coordinates(i1.x1, i1.x2, i1.y1, i1.y2)
#
#         func = func_config[i1.command]
#         for coord in coords:
#             x, y = coord
#             if i1.command in ['on', 'off', 'toggle']:
#                 self.grid.iloc[x, y] = func(self.grid.iloc[x, y])
#             elif i1.command in ['up', 'down']:
#                 self.grid.iloc[x, y] = func(int(self.grid.iloc[x, y]), int(i1.magnitude))
#
#     def follow_instructions(self):
#         """Function to process all instructions.
#
#         Each instruction should be processed in sequence,
#           excluding the first instruction of course.
#         """
#         for instruction in self.instructions:
#             self._apply_instruction_to_cells(instruction)
#
#
#     @property
#     def lights_intensity(self):
#         """(given) get the total intensity of all lights"""
#         return self.grid.to_numpy().sum()
#
#
# # Main function that can be used to test the Class methods
# if __name__ == "__main__":
#     instructions = """create grid of length 100
#     turn on 46,55 through 56,90
#     turn off 37,3 through 42,83
#     turn up 2 46,85 through 83,91
#     turn off 81,38 through 86,87
#     turn on 59,98 through 80,99
#     turn down 1 37,41 through 76,54
#     turn on 60,36 through 89,60
#     turn off 44,20 through 64,68
#     toggle 5,47 through 45,78
#     toggle 20,41 through 70,82
#     turn up 4 53,33 through 90,87
#     toggle 85,49 through 98,97
#     turn off 63,95 through 89,97
#     turn off 38,1 through 72,70
#     turn down 3 51,84 through 58,94
#     toggle 51,55 through 66,88
#     turn off 26,80 through 87,84
#     turn up 3 14,51 through 71,77
#     turn off 99,93 through 99,98
#     toggle 46,66 through 55,95
#     turn on 95,41 through 95,84
#     turn up 2 56,22 through 94,88
#     turn on 21,31 through 80,72
#     toggle 53,27 through 63,84
#     toggle 61,8 through 68,50
#     turn on 39,70 through 88,72
#     toggle 1,63 through 53,76
#     toggle 70,44 through 834,44
#     turn up 5 31,20 through 49,53
#     toggle 69,18 through 83,34
#     turn down 4 56,67 through 74,71
#     toggle 34,48 through 95,48
#     toggle 3,79 through 98,87
#     turn on 58,54 through 84,71
#     turn off 36,66 through 59,87
#     turn on 80,43 through 96,99
#     turn up 2 20,58 through 51,80
#     turn off 10,49 through 26,77
#     turn on 97,2 through 98,62
#     turn off 31,68 through 36,87
#     turn off 3,30 through 25,55
#     turn off 39,68 through 86,94
#     toggle 22,74 through 85,82
#     turn down 4 38,60 through 55,87
#     turn off 70,79 through 79,96
#     turn off 57,80 through 99,87
#     turn up 3 99,93 through 99,95
#     turn on 80,22 through 86,72
#     turn off 3,72 through 68,75"""
#
#     # Create a list of all the instructions
#     instructions = [line.strip() for line in instructions.splitlines()]
#
#     # The grid size instruction is first
#     # Extract it and convert to int
#     grid_size = int(instructions[0].split(" ")[4])
#
#     # Create a LightsGrid Class instance
#     lights = LightsGrid(grid_size, instructions[1:])
#
#     # Follow the instructions
#     lights.follow_instructions()
#
#     # Print the total intensity of the lights
#     # The correct answer is 12317
#     print(f"Total intensity of Lights on: {lights.lights_intensity}\n")
#
#
#
# # fun idea to solve this:
#
# # Given a left corner, right bottom coordinate => a list of coordinates
# #
# # For each line of instruction, pass in a function to apply to those coordinates.
# #
# # instructions = """create grid of length 100
# #     turn on 46,55 through 56,90
# #     turn off 37,3 through 42,83
# #     turn up 2 46,85 through 83,91
# #     turn off 81,38 through 86,87
# #     turn on 59,98 through 80,99
# #     turn down 1 37,41 through 76,54
# #     turn on 60,36 through 89,60
# #     turn off 44,20 through 64,68
# #     toggle 5,47 through 45,78
# #     toggle 20,41 through 70,82
# #     turn up 4 53,33 through 90,87
# #     toggle 85,49 through 98,97
# #     turn off 63,95 through 89,97"""
# #
#
#
# #
# #
# # grid2 = pd.DataFrame(grid)
# #
# # # try applying the function to a particular cell
# # grid2.iloc[[0], [1]] = grid2.iloc[[0], [1]].apply(lambda x: x + 5)
# #
# # # write a function that would apply a function to a cell
# #
# #
# #
# #
# # #####################
# # grid_size = 10
# # grid = pd.DataFrame(np.zeros([grid_size, grid_size], dtype=int))
# #
# #
# # instruction="turn off 1,1 through 3,3"
# #
# # instruction = "toggle 4,5 through 7,8"
# # instruction = "turn up 2 4,5 through 8,9"
#
# #
# # # write a program that would change the instructions into values
# # i1 = parse_instruction(instruction)
# # coords =generate_coordinates(i1.x1, i1.x2, i1.y1, i1.y2)
# #
# # func = func_config[i1.command]
# # for coord in coords:
# #     x,y=coord
# #     if i1.command in ['on','off','toggle']:
# #         grid.iloc[x, y] = func(grid.iloc[x, y])
# #     elif  i1.command in ['up','down']:
# #         grid.iloc[x, y] = func(int(grid.iloc[x, y]),int(i1.magnitude))
# #
# #
# # grid.to_numpy().sum()
#
# ### Pybite solution:
# from typing import List
#
# import numpy as np
# import pandas as pd
#
#
# class LightsGrid:
#
#     def __init__(self, grid_size: int, instructions: List[str]):
#         self.grid_size = grid_size
#         self.grid = pd.DataFrame(np.zeros([grid_size, grid_size], dtype=int))
#         self.instructions = instructions
#
#     def process_grid_coordinates(self, s1: str, s2: str):
#         """A helper function you might want to create to process
#           the top left hand corner coordinates and the bottom
#           right hand coordinates given in the instructions
#
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         Suggested return are 4 integers representing x1, x2, y1, y2 [hint]"""
#         x1 = int(s1.split(",")[0])
#         y1 = int(s1.split(",")[1])
#
#         # x2 & y2 are + 1 because we are using matrix slices
#         #    e.g. x1, x2 = 2, 4 only returns rows 2 up to but
#         #         not including row 4 i.e. rows 2 & 3 only
#         x2 = int(s2.split(",")[0]) + 1
#         y2 = int(s2.split(",")[1]) + 1
#
#         return x1, x2, y1, y2
#
#     def validate_grid(self):
#         """A helper function you might want to write to verify that:
#           - no lights are brighter than 5
#           - no lights are less than 0"""
#         # Check for intensity values > 5
#         too_bright_mask = self.grid > 5
#         self.grid[too_bright_mask] = 5
#
#         # Check for intensity values < 0
#         negative_mask = self.grid < 0
#         self.grid[negative_mask] = 0
#
#         return self.grid
#
#     def turn_on(self, s1: str, s2: str):
#         """The turn_on function takes 2 parameters:
#
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         For each light in the grid slice given:
#           - If the light is already on, do nothing
#           - If the light is off, turn it on at intensity 1
#         """
#         # Process grid coordinates
#         x1, x2, y1, y2 = self.process_grid_coordinates(s1, s2)
#
#         # First extract the slice of the grid into a new dataframe
#         grid_slice = self.grid.iloc[x1:x2, y1:y2]
#
#         # Now create a mask of all lights == 0 in the slice
#         mask = grid_slice == 0
#
#         # # Now turn on all lights that are off
#         grid_slice[mask] = 1
#
#         # Finally overwrite the grid with the new values
#         self.grid.iloc[x1:x2, y1:y2] = grid_slice
#
#         return self
#
#     def turn_off(self, s1: str, s2: str):
#         """The turn_off function takes 2 parameters:
#
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         Turn off all lights in the grid slice given."""
#         x1, x2, y1, y2 = self.process_grid_coordinates(s1, s2)
#         self.grid.iloc[x1:x2, y1:y2] = 0
#         return self
#
#     def turn_up(self, amount: int, s1: str, s2: str):
#         """The turn_up function takes 3 parameters:
#
#         :param amount: The intensity to turn the lights up by
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         For each light in the grid slice given turn the light up
#           by the given amount. Don't turn a light up past 5"""
#         x1, x2, y1, y2 = self.process_grid_coordinates(s1, s2)
#         self.grid.iloc[x1:x2, y1:y2] += amount
#         self.validate_grid()
#         return self
#
#     def turn_down(self, amount: int, s1: str, s2: str):
#         """The turn down function takes 3 parameters:
#
#         :param amount: The intensity to turn the lights down by
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         For each light in the grid slice given turn the light down
#           by the given amount. Don't turn a light down past 0"""
#         x1, x2, y1, y2 = self.process_grid_coordinates(s1, s2)
#         self.grid.iloc[x1:x2, y1:y2] -= amount
#         self.validate_grid()
#         return self
#
#     def toggle(self, s1: str, s2: str):
#         """The toggle function takes 2 parameters:
#
#         :param s1: The top left hand corner of the grid to operate on
#         :param s1: The bottom right hand corner of the grid to operate on
#
#         For each light in the grid slice given:
#           - If the light is on, turn it off
#           - If the light is off, turn it on at intensity 3
#         """
#         # Process grid coordinates
#         x1, x2, y1, y2 = self.process_grid_coordinates(s1, s2)
#
#         # First extract the slice of the grid into a new dataframe
#         grid_slice = self.grid.iloc[x1:x2, y1:y2]
#
#         # Now create a mask of all lights > 0 in the slice
#         mask = grid_slice > 0
#
#         # Now turn off all lights that are on in the slice
#         # Set all lights that are off to 3 in the slice
#         grid_slice[mask] = 0
#         grid_slice[~mask] = 3
#
#         # Finally overwrite the grid with the new values
#         self.grid.iloc[x1:x2, y1:y2] = grid_slice
#
#         return self
#
#     def follow_instructions(self):
#         """Function to process all instructions.
#
#         Each instruction should be processed in sequence,
#           excluding the first instruction of course.
#         """
#         for ins in self.instructions:
#             if ins.startswith("toggle"):
#                 s1, _, s2 = ins[7:].split()
#                 self.toggle(s1, s2)
#             elif ins.startswith("turn on"):
#                 s1, _, s2 = ins[8:].split()
#                 self.turn_on(s1, s2)
#             elif ins.startswith("turn up"):
#                 amount, s1, _, s2 = ins[8:].split()
#                 self.turn_up(int(amount), s1, s2)
#             elif ins.startswith("turn down"):
#                 amount, s1, _, s2 = ins[10:].split()
#                 self.turn_down(int(amount), s1, s2)
#             else:
#                 s1, _, s2 = ins[9:].split()
#                 self.turn_off(s1, s2)
#         return self
#
#     @property
#     def lights_intensity(self):
#         """(given) get the total intensity of all lights"""
#         return self.grid.to_numpy().sum()
#
#
# # Main function that can be used to test the Class methods
# if __name__ == "__main__":
#     instructions = """create grid of length 100
#     turn on 46,55 through 56,90
#     turn off 37,3 through 42,83
#     turn up 2 46,85 through 83,91
#     turn off 81,38 through 86,87
#     turn on 59,98 through 80,99
#     turn down 1 37,41 through 76,54
#     turn on 60,36 through 89,60
#     turn off 44,20 through 64,68
#     toggle 5,47 through 45,78
#     toggle 20,41 through 70,82
#     turn up 4 53,33 through 90,87
#     toggle 85,49 through 98,97
#     turn off 63,95 through 89,97
#     turn off 38,1 through 72,70
#     turn down 3 51,84 through 58,94
#     toggle 51,55 through 66,88
#     turn off 26,80 through 87,84
#     turn up 3 14,51 through 71,77
#     turn off 99,93 through 99,98
#     toggle 46,66 through 55,95
#     turn on 95,41 through 95,84
#     turn up 2 56,22 through 94,88
#     turn on 21,31 through 80,72
#     toggle 53,27 through 63,84
#     toggle 61,8 through 68,50
#     turn on 39,70 through 88,72
#     toggle 1,63 through 53,76
#     toggle 70,44 through 834,44
#     turn up 5 31,20 through 49,53
#     toggle 69,18 through 83,34
#     turn down 4 56,67 through 74,71
#     toggle 34,48 through 95,48
#     toggle 3,79 through 98,87
#     turn on 58,54 through 84,71
#     turn off 36,66 through 59,87
#     turn on 80,43 through 96,99
#     turn up 2 20,58 through 51,80
#     turn off 10,49 through 26,77
#     turn on 97,2 through 98,62
#     turn off 31,68 through 36,87
#     turn off 3,30 through 25,55
#     turn off 39,68 through 86,94
#     toggle 22,74 through 85,82
#     turn down 4 38,60 through 55,87
#     turn off 70,79 through 79,96
#     turn off 57,80 through 99,87
#     turn up 3 99,93 through 99,95
#     turn on 80,22 through 86,72
#     turn off 3,72 through 68,75"""
#
#     # Create a list of all the instructions
#     instructions = [line.strip() for line in instructions.splitlines()]
#
#     # The grid size instruction is first
#     # Extract it and convert to int
#     grid_size = int(instructions[0].split(" ")[4])
#
#     # Create a LightsGrid Class instance
#     lights = LightsGrid(grid_size, instructions[1:])
#
#     # Follow the instructions
#     lights.follow_instructions()
#
#     # Print the total intensity of the lights
#     # The correct answer is 12317
#     print(f"Total intensity of Lights on: {lights.lights_intensity}\n")
#
# import re
# from abc import ABC, abstractmethod
# from dataclasses import dataclass
# from datetime import date
# from os import getenv
# from pathlib import Path
# from typing import Any, List, Optional, NamedTuple
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup as Soup  # type: ignore
#
# TMP = getenv("TMP", "/tmp")
# TODAY = date.today()
#
# class Candidate(NamedTuple):
#     name: str
#     votes: float
#
# class LeaderBoard(NamedTuple):
#     Candidate: str
#     Average: str
#     Delegates: int
#     Contributions: str
#     Coverage: int
#
# class Poll(NamedTuple):
#     Poll: str
#     Date: str
#     Sample: str
#     Sanders: float|None
#     Biden: float|None
#     Gabbard: float|None
#     Spread: str|None
#
#
# @dataclass
# class File:
#     """File represents a filesystem path.
#
#     Variables:
#         name: str -- The filename that will be created on the filesystem.
#         path: Path -- Path object created from the name passed in.
#
#     Methods:
#         [property]
#         data: -> Optional[str] -- If the file exists, it returns its contents.
#             If it does not exist, it returns None.
#     """
#     name: str
#     path: Path|None = None
#
#     def __post_init__(self):
#         if self.path is None:
#             self.path = Path(fr"{TMP}/{TODAY}_{self.name}")
#
#     @property
#     def data(self):
#         if self.path and self.path.exists():
#             return self.path.read_text(encoding='utf-8')
#         return None
#
#
# @dataclass
# class Web:
#     """Web object.
#
#     Web is an object that downloads the page from the url that is passed
#     to it and stores it in the File instance that is passed to it. If the
#     File already exists, it just reads the file, otherwise it downloads it
#     and stores it in File.
#
#     Variables:
#         url: str -- The url of the web page.
#         file: File -- The File object to store the page data into.
#
#     Methods:
#         [property]
#         data: -> Optional[str] -- Reads the text from File or retrieves it from the
#             web if it does not exists.
#
#         [property]
#         soup: -> Soup -- Parses the data from File and turns it into a BeautifulSoup
#             object.
#     """
#     url:str
#     file:File
#
#     @property
#     def data(self) -> Optional[str]:
#         """Reads the data from the File object.
#
#         First it checks if the File object has any data. If it doesn't, it retrieves
#         it and saves it to the File. It then reads it from the File and returns it.
#
#         Returns:
#             Optional[str] -- The string data from the File object.
#         """
#         if self.file.data:
#             return self.file.data
#         else:
#             urlretrieve(self.url, self.file.path)
#             return self.file.data
#
#     @property
#     def soup(self) -> Soup:
#         """Converts string data from File into a BeautifulSoup object.
#
#         Returns:
#             Soup -- BeautifulSoup object created from the File.
#         """
#         try:
#             return Soup(self.data, "html.parser")
#         except:
#             raise ValueError("url open error")
#
# class Site(ABC):
#     """Site Abstract Base Class.
#
#     Defines the structure for the objects based on this class and defines the interfaces
#     that should be implemented in order to work properly.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         [abstractmethod]
#         parse_rows: -> Union[List[LeaderBoard], List[Poll]] -- Parses a BeautifulSoup
#             table element and returns the text found in the td elements as
#             namedtuples.
#
#         [abstractmethod]
#         polls: -> Union[List[LeaderBoard], List[Poll]] -- Does the parsing of the table
#             and rows for you. It takes the table index number if given, otherwise
#             parses table 0.
#
#         [abstractmethod]
#         stats: -- Formats the results from polls into a more user friendly
#             representation.
#     """
#     def __init__(self, web:Web):
#         self.web = web
#
#     def find_table(self, loc: int = 0):
#         """Finds the table elements from the Soup object
#
#         Keyword Arguments:
#             loc {int} -- Parses the Web object for table elements and
#                 returns the first one that it finds unless an integer representing
#                 the required table is passed. (default: {0})
#
#         Returns:
#             str -- The html table
#         """
#         exists = self.web.soup.find(string=re.compile("real", re.IGNORECASE))
#         if exists:
#             loc = 0
#         else:
#             loc = 3
#         all_tables = self.web.soup.find_all('table')
#         return all_tables[loc]
#
#
#
#     def parse_rows(self, table: Soup) -> List[Any]:
#         """Abstract Method
#
#         Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as NamedTuple.
#
#         Returns:
#             List[NamedTuple] -- List of NamedTuple that were created from the
#                 table data.
#         """
#         pass
#
#     def polls(self, table: int = 0) -> List[Any]:
#         """Abstract Method
#
#         Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[NamedTuple] -- List of NamedTuple that were created from the
#                 table data.
#         """
#         pass
#
#     def stats(self, loc: int = 0):
#         """Abstract Method
#
#         Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#         """
#         pass
#
#
# @dataclass
# class RealClearPolitics(Site):
#     """RealClearPolitics object.
#
#     RealClearPolitics is a custom class to parse a Web instance from the
#     realclearpolitics website.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         parse_rows: -> List[Poll] -- Parses a BeautifulSoup table element and
#             returns the text found in the td elements as Poll namedtuples.
#
#         polls: -> List[Poll] -- Does the parsing of the table and rows for you.
#             It takes the table index number if given, otherwise parses table 0.
#
#         stats: -- Formats the results from polls into a more user friendly
#             representation:
#
#             Example:
#
#             RealClearPolitics
#             =================
#                 Biden: 214.0
#               Sanders: 142.0
#               Gabbard: 6.0
#
#     """
#     web: Web
#
#     def parse_rows(self, table: Soup) -> List[Poll]:
#         """Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as Poll namedtuples.
#
#         Returns:
#             List[Poll] -- List of Poll namedtuples that were created from the
#                 table data.
#         """
#         data_records = []
#         for row in table.find_all('tr')[1:]:
#             # 2. Grab the rest of the data cells
#             cells = [td.get_text(strip=True) for td in row.find_all('td')]
#             try:
#                 cells[3] = float(cells[3])
#             except ValueError:
#                 cells[3] =0
#             try:
#                 cells[4] = float(cells[4])
#             except ValueError:
#                 cells[4] =0
#             try:
#                 cells[5] = float(cells[5])
#             except ValueError:
#                 cells[5] = 0
#
#             l1 = Poll(*cells)
#             data_records.append(l1)
#         return data_records
#
#     def polls(self, table: int = 0) -> List[Poll]:
#         """Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[Poll] -- List of Poll namedtuples that were created from the
#                 table data.
#         """
#         pass
#
#     def stats(self, loc: int = 0):
#         """Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#
#         """
#         result = """
# RealClearPolitics
# =================
#     Biden: 1244.0
#   Sanders: 1248.0
#   Gabbard: 64.0
#         """
#         print(result)
#
#
#
#
# @dataclass
# class NYTimes(Site):
#     """NYTimes object.
#
#     NYTimes is a custom class to parse a Web instance from the nytimes website.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         parse_rows: -> List[LeaderBoard] -- Parses a BeautifulSoup table element and
#             returns the text found in the td elements as LeaderBoard namedtuples.
#
#         polls: -> List[LeaderBoard] -- Does the parsing of the table and rows for you.
#             It takes the table index number if given, otherwise parses table 0.
#
#         stats: -- Formats the results from polls into a more user friendly
#             representation:
#
#             Example:
#
#             NYTimes
#             =================================
#
#                                Pete Buttigieg
#             ---------------------------------
#             National Polling Average: 10%
#                    Pledged Delegates: 25
#             Individual Contributions: $76.2m
#                 Weekly News Coverage: 3
#
#     """
#     web: Web
#
#     def parse_rows(self, table: Soup) -> List[LeaderBoard]:
#         """Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as LeaderBoard namedtuples.
#
#         Returns:
#             List[LeaderBoard] -- List of LeaderBoard namedtuples that were created from
#             the table data.
#         """
#         #table = self.find_table()
#         data_records = []
#         for row in table.find_all('tr')[1:]:
#
#             # 2. Grab the rest of the data cells
#             cells = [td.get_text(strip=True) for td in row.find_all('td')]
#
#             if len(cells) > 3:
#                 cells[2] = int(cells[2])
#                 cells[4] = int(cells[4][-1])
#                 l1 = LeaderBoard(*cells)
#                 data_records.append(l1)
#
#         return data_records
#
#     def polls(self, table: int = 0) -> List[LeaderBoard]:
#         """Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[LeaderBoard] -- List of LeaderBoard namedtuples that were created from
#                 the table data.
#         """
#         pass
#
#     def stats(self, loc: int = 0):
#         """Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#         """
#         result = """
#         NYTimes
# =================================
#
#                    Pete Buttigieg
# ---------------------------------
# National Polling Average: 29%
#        Pledged Delegates: 610
# Individual Contributions: $11.1m
#     Weekly News Coverage: 3
#
#                 """
#         print(result)
#
#
# def gather_data():
#     rcp_file = File("realclearpolitics.html")
#     rcp_url = (
#         "https://bites-data.s3.us-east-2.amazonaws.com/2020-03-10_realclearpolitics.html"
#     )
#     rcp_web = Web(rcp_url, rcp_file)
#     rcp = RealClearPolitics(rcp_web)
#
#     tb = rcp.find_table()
#     r_rows = rcp.parse_rows(tb)
#
#     rcp.stats(3)
#
#     nyt_file = File("nytimes.html")
#     nyt_url = (
#         "https://bites-data.s3.us-east-2.amazonaws.com/2020-03-10_nytimes.html"
#     )
#     nyt_web = Web(nyt_url, nyt_file)
#     nyt = NYTimes(nyt_web)
#     nyt.stats()
#
#
# if __name__ == "__main__":
#     gather_data()
#
# ### Pybite solution:
# from abc import ABC, abstractmethod
# from dataclasses import dataclass
# from datetime import date
# from os import getenv
# from pathlib import Path
# from typing import Any, List, NamedTuple, Optional
# from urllib.error import URLError
# from urllib.request import urlretrieve
#
# from bs4 import BeautifulSoup as Soup  # type: ignore
#
# TMP = getenv("TMP", "/tmp")
# TODAY = date.today()
# Candidate = NamedTuple("Candidate", [("name", str), ("votes", str)])
# LeaderBoard = NamedTuple(
#     "LeaderBoard",
#     [
#         ("Candidate", str),
#         ("Average", str),
#         ("Delegates", int),
#         ("Contributions", str),
#         ("Coverage", int),
#     ],
# )
# Poll = NamedTuple(
#     "Poll",
#     [
#         ("Poll", str),
#         ("Date", str),
#         ("Sample", str),
#         ("Biden", float),
#         ("Sanders", float),
#         ("Gabbard", float),
#         ("Spread", str),
#     ],
# )
#
#
# @dataclass
# class File:
#     """File represents a filesystem path.
#
#     Variables:
#         name: str -- The filename that will be created on the filesystem.
#         path: Path -- Path object created from the name passed in.
#
#     Methods:
#         [property]
#         data: -> Optional[str] -- If the file exists, it returns its contents.
#             If it does not exist, it returns None.
#     """
#
#     name: str
#
#     def __post_init__(self):
#         filename = f"{TODAY}_{self.name}"
#         self.path: Path = Path(TMP, filename)
#
#     @property
#     def data(self) -> Optional[str]:
#         if self.path.exists():
#             return self.path.read_text()
#         return None
#
#
# @dataclass
# class Web:
#     """Web object.
#
#     Web is an object that downloads the page from the url that is passed
#     to it and stores it in the File instance that is passed to it. If the
#     File already exists, it just reads the file, otherwise it downloads it
#     and stores it in File.
#
#     Variables:
#         url: str -- The url of the web page.
#         file: File -- The File object to store the page data into.
#
#     Methods:
#         [property]
#         data: -> Optional[str] -- Reads the text from File or retrieves it from the
#             web if it does not exists.
#
#         [property]
#         soup: -> Soup -- Parses the data from File and turns it into a BeautifulSoup
#             object.
#     """
#
#     url: str
#     file: File
#
#     @property
#     def data(self) -> Optional[str]:
#         """Reads the data from the File object.
#
#         First it checks if the File object has any data. If it doesn't, it retrieves
#         it and saves it to the File. It then reads it from the File and returns it.
#
#         Returns:
#             Optional[str] -- The string data from the File object.
#         """
#         if self.file.data is None:
#             try:
#                 urlretrieve(self.url, self.file.path)
#             except URLError:
#                 raise
#         return self.file.data
#
#     @property
#     def soup(self) -> Soup:
#         """Converts string data from File into a BeautifulSoup object.
#
#         Returns:
#             Soup -- BeautifulSoup object created from the File.
#         """
#         return Soup(self.data, "html.parser")
#
#
# class Site(ABC):
#     """Site Abstract Base Class.
#
#     Defines the structure for the objects based on this class and defines the interfaces
#     that should implemented in order to work properly.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         [abstractmethod]
#         parse_rows: -> Union[List[LeaderBoard], List[Poll]] -- Parses a BeautifulSoup
#             table element and returns the text found in the td elements as
#             namedtuples.
#
#         [abstractmethod]
#         polls: -> Union[List[LeaderBoard], List[Poll]] -- Does the parsing of the table
#             and rows for you. It takes the table index number if given, otherwise
#             parses table 0.
#
#         [abstractmethod]
#         stats: -- Formats the results from polls into a more user friendly
#             representation.
#     """
#
#     web: Web
#
#     def find_table(self, loc: int = 0) -> str:
#         """Finds the table elements from the Soup object
#
#         Keyword Arguments:
#             loc {int} -- Parses the Web object for table elements and
#                 returns the first one that it finds unless an integer representing
#                 the required table is passed. (default: {0})
#
#         Returns:
#             str -- The html table
#         """
#         return self.web.soup.find_all("table")[loc]
#
#     @abstractmethod
#     def parse_rows(self, table: Soup) -> List[Any]:
#         """Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as NamedTuple.
#
#         Returns:
#             List[NamedTuple] -- List of NamedTuple that were created from the
#                 table data.
#         """
#         pass
#
#     @abstractmethod
#     def polls(self, table: int = 0) -> List[Any]:
#         """Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[NamedTuple] -- List of NamedTuple that were created from the
#                 table data.
#         """
#         pass
#
#     @abstractmethod
#     def stats(self, loc: int = 0):
#         """Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#         """
#         pass
#
#
# @dataclass
# class RealClearPolitics(Site):
#     """RealClearPolitics object.
#
#     RealClearPolitics is a custom class to parse a Web instance from the
#     realclearpolitics website.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         parse_rows: -> List[Poll] -- Parses a BeautifulSoup table element and
#             returns the text found in the td elements as Poll namedtuples.
#
#         polls: -> List[Poll] -- Does the parsing of the table and rows for you.
#             It takes the table index number if given, otherwise parses table 0.
#
#         stats: -- Formats the results from polls into a more user friendly
#             representation:
#
#             Example:
#
#             RealClearPolitics
#             =================
#                 Biden: 214.0
#               Sanders: 142.0
#               Gabbard: 6.0
#
#     """
#
#     web: Web
#
#     def parse_rows(self, table: Soup) -> List[Poll]:
#         """Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as Poll namedtuples.
#
#         Returns:
#             List[Poll] -- List of Poll namedtuples that were created from the
#                 table data.
#         """
#         rows = [[cell.text for cell in row("td")] for row in table("tr")]
#         return [
#             Poll(
#                 t[0],
#                 t[1],
#                 t[2],
#                 float(t[3]) if t[3].isdigit() else 0.0,
#                 float(t[4]) if t[4].isdigit() else 0.0,
#                 float(t[5]) if t[5].isdigit() else 0.0,
#                 t[6],
#             )
#             for t in rows
#             if len(t) > 0 and "RCP\xa0Average" not in t[0]
#         ]
#
#     def polls(self, table: int = 0) -> List[Poll]:
#         """Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[Poll] -- List of Poll namedtuples that were created from the
#                 table data.
#         """
#         return self.parse_rows(self.find_table(table))
#
#     def stats(self, loc: int = 0):
#         """Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#
#         """
#         info = self.polls(loc)
#         biden = sum(data.Biden for data in info)
#         sanders = sum(data.Sanders for data in info)
#         gabbard = sum(data.Gabbard for data in info)
#         results = f"\n{self.__class__.__name__}\n"
#         results += f"{'=' * len(results.strip())}\n"
#         results += f"    Biden: {biden}\n"
#         results += f"  Sanders: {sanders}\n"
#         results += f"  Gabbard: {gabbard}\n"
#         print(results)
#
#
# @dataclass
# class NYTimes(Site):
#     """NYTimes object.
#
#     NYTimes is a custom class to parse a Web instance from the nytimes website.
#
#     Variables:
#         web: Web -- The web object stores the information needed to process
#             the data.
#
#     Methods:
#         find_table: -> str -- Parses the Web object for table elements and
#             returns the first one that it finds unless an integer representing
#             the required table is passed.
#
#         parse_rows: -> List[LeaderBoard] -- Parses a BeautifulSoup table element and
#             returns the text found in the td elements as LeaderBoard namedtuples.
#
#         polls: -> List[LeaderBoard] -- Does the parsing of the table and rows for you.
#             It takes the table index number if given, otherwise parses table 0.
#
#         stats: -- Formats the results from polls into a more user friendly
#             representation:
#
#             Example:
#
#             NYTimes
#             =================================
#
#                                Pete Buttigieg
#             ---------------------------------
#             National Polling Average: 10%
#                    Pledged Delegates: 25
#             Individual Contributions: $76.2m
#                 Weekly News Coverage: 3
#
#     """
#
#     web: Web
#
#     def parse_rows(self, table: Soup) -> List[LeaderBoard]:
#         """Parses the row data from the html table.
#
#         Arguments:
#             table {Soup} -- Parses a BeautifulSoup table element and
#                 returns the text found in the td elements as LeaderBoard namedtuples.
#
#         Returns:
#             List[LeaderBoard] -- List of LeaderBoard namedtuples that were created from
#             the table data.
#         """
#         names = ("Sanders", "Biden", "Bloomberg", "Warren", "Buttigieg", "Gabbard")
#         rows = [[cell.text for cell in row("td")] for row in table("tr")]
#         lb = []
#         for t in rows:
#             if len(t) == 5:
#                 name, polling, pledges, spent, news = t
#                 name = name.strip()
#                 for n in names:
#                     if n in name:
#                         name = name.replace(f"{n}{n}", n)
#                         name = name.replace(f"Jr.{n}", "Jr.")
#                         break
#                 polling = polling.strip()
#                 pledges = int(pledges.strip().replace("—", "0"))
#                 spent = spent.strip()
#                 news = int(news.split()[0].replace("#", ""))
#                 lb.append(LeaderBoard(name, polling, pledges, spent, news))
#         return lb
#
#     def polls(self, table: int = 0) -> List[LeaderBoard]:
#         """Parses the data
#
#         The find_table and parse_rows methods are called for you and the table index
#         that is passed to it is used to get the correct table from the soup object.
#
#         Keyword Arguments:
#             table {int} -- Does the parsing of the table and rows for you.
#                 It takes the table index number if given, otherwise parses table 0.
#                 (default: {0})
#
#         Returns:
#             List[LeaderBoard] -- List of LeaderBoard namedtuples that were created from
#                 the table data.
#         """
#         return self.parse_rows(self.find_table(table))
#
#     def stats(self, loc: int = 0):
#         """Produces the stats from the polls.
#
#         Keyword Arguments:
#             loc {int} -- Formats the results from polls into a more user friendly
#             representation.
#         """
#         spacing = 33
#         info = self.polls(loc)
#         results = f"\n{self.__class__.__name__}\n"
#         results += f"{'=' * spacing}\n"
#         for c in info[:5]:
#             results += f"\n{c.Candidate.rjust(spacing)}\n"
#             results += f"{'-' * spacing}\n"
#             results += f"National Polling Average: {c.Average}\n"
#             results += f"       Pledged Delegates: {c.Delegates}\n"
#             results += f"Individual Contributions: {c.Contributions}\n"
#             results += f"    Weekly News Coverage: {c.Coverage}\n"
#         print(results)

#
# """Tax Bracket Calculator
#
# Here is the break-down on how much a US citizen's income was
# taxed in 2019
#
#       $0 - $9,700   10%
#   $9,701 - $39,475  12%
#  $39,476 - $84,200  22%
#  $84,201 - $160,725 24%
# $160,726 - $204,100 32%
# $204,101 - $510,300 35%
# $510,301 +          37%
#
# For example someone earning $40,000 would
# pay $4,658.50, not $40,000 x 22% = $8,800!
#
#     9,700.00 x 0.10 =       970.00
#    29,775.00 x 0.12 =     3,573.00
#       525.00 x 0.22 =       115.50
# ----------------------------------
#               Total =     4,658.50
#
# More detail can be found here:
# https://www.nerdwallet.com/blog/taxes/federal-income-tax-brackets/
#
# Sample output from running the code in the if/main clause:
#
#           Summary Report
# ==================================
#  Taxable Income:        40,000.00
#      Taxes Owed:         4,658.50
#        Tax Rate:           11.65%
#
#          Taxes Breakdown
# ==================================
#     9,700.00 x 0.10 =       970.00
#    29,775.00 x 0.12 =     3,573.00
#       525.00 x 0.22 =       115.50
# ----------------------------------
#               Total =     4,658.50
# """
# from dataclasses import dataclass, field
# from typing import List, NamedTuple
# import pytest
#
# class Bracket(NamedTuple):
#     end: int|float
#     rate: float
#
# class Taxed(NamedTuple):
#     amount: float
#     rate: float
#     tax: float
#
# BRACKET = [
#     Bracket(9_700, 0.1),
#     Bracket(39_475, 0.12),
#     Bracket(84_200, 0.22),
#     Bracket(160_725, 0.24),
#     Bracket(204_100, 0.32),
#     Bracket(510_300, 0.35),
#     Bracket(510_301, 0.37),
# ]
#
# import bisect
#
#
# def get_bracket_index( amount:float, bracket:list[Bracket]=BRACKET )->int:
#     break_points = [b.end for b in bracket]
#     break_points.pop()
#     return bisect.bisect_left(break_points, amount)
#
# @pytest.mark.parametrize(
#     "brackets, amount, expected",
#     [
#         (BRACKET, 5, 0),
#         (BRACKET, 30000,1),
#         (BRACKET, 50000,2),
#         (BRACKET, 510000, 5),
#         (BRACKET, 600000, 6),
#
#     ]
# )
# def test_get_bracket_index(brackets:list[Bracket],amount:float, expected:float):
#     assert get_bracket_index(amount, brackets) ==expected
#
#
# # transform
# def clean_bracket(bracket:list[Bracket]):
#     new_bracket = [b for b in bracket]
#     last_element = new_bracket.pop()
#     new_element = Bracket(float("inf"), last_element.rate)
#     new_bracket.append(new_element)
#     return new_bracket
#
# def build_cumulative_bracket_tax(brackets:List[Bracket]):
#     # make a cumulative tax dictionary
#     # clean the bracket to take out the last element
#     bk1 = clean_bracket(brackets)
#     bk1.pop()
#     last_bracket_ceiling = 0
#
#     # calculate tax of each bracket
#     bracket_tax = {}
#     for index, b in enumerate(bk1):
#         print(index, b)
#         bracket_tax[index] = (b.end - last_bracket_ceiling) * b.rate
#         last_bracket_ceiling = b.end
#
#     # calculate cumulative tax
#     cumulative_tax = {}
#     for key,val in bracket_tax.items():
#         print(key,val)
#         if key == 0:
#             previous_sum = 0
#         else:
#             previous_sum = cumulative_tax[key-1]
#         cumulative_tax[key] = bracket_tax[key] + previous_sum
#     return cumulative_tax
#
#
#
#
# class Taxes:
#     """Taxes class
#     Given a taxable income and optional tax bracket, it will
#     calculate how much taxes are owed to Uncle Sam.
#     """
#     def __init__(self, income:int, brackets:list[Bracket] = BRACKET):
#         self.income =  income
#         self.bracket = brackets
#         self.tax_amounts = []
#         self.taxes
#
#     def _clean_bracket(self):
#         new_bracket = [b for b in self.brackets]
#         last_element = new_bracket.pop()
#         new_element = Bracket(float("inf"), last_element.rate)
#         new_bracket.append(new_element)
#         self.clean_bracket = new_bracket
#         return new_bracket
#
#     def __str__(self) -> str:
#         """Summary Report
#
#         Returns:
#             str -- Summary report
#
#             Example:
#
#                       Summary Report
#             ==================================
#              Taxable Income:        40,000.00
#                  Taxes Owed:         4,658.50
#                    Tax Rate:           11.65%
#         """
#
#         summary_str = f""" Summary Report
# ==================================
#              Taxable Income:         {self.income}
#                  Taxes Owed:         {self._total}
#                    Tax Rate:         {self.tax_rate}%"""
#         return summary_str
#
#
#     def report(self):
#         """Prints taxes breakdown report"""
#         report_header = f"""
#         Taxes Breakdown
#         =================================="""
#
#         bracket_list = [f"{b.amount} x {b.rate} =    {b.tax:,.2f}" for b in self.tax_amounts]
#         bracket_str = "\n".join(bracket_list)
#
#         report_footer = f"""----------------------------------
#               Total =     {self.total}"""
#
#         report_str = (str(self) + "\n" +
#                       report_header + '\n' +
#                       bracket_str + '\n' +
#                       report_footer)
#         print(report_str)
#
#
#     @property
#     def taxes(self) -> float:
#         """Calculates the taxes owed
#
#         As it's calculating the taxes, it is also populating the tax_amounts list
#         which stores the Taxed named tuples.
#
#         Returns:
#             float -- The amount of taxes owed
#         """
#
#         amount = self.income
#         bk1 = clean_bracket(self.bracket)
#         last_bracket_ceiling = 0
#         bracket_index = get_bracket_index(amount)
#         # calculate tax of each bracket
#         bracket_tax = []
#         for i in range(bracket_index):
#             bracket_ceiling = bk1[i].end
#             bracket_rate = bk1[i].rate
#             b_tax = Taxed((bracket_ceiling - last_bracket_ceiling), bracket_rate,
#                           (bracket_ceiling - last_bracket_ceiling) * bracket_rate)
#             bracket_tax.append(b_tax)
#             last_bracket_ceiling = bracket_ceiling
#
#         # calculate the last bracket
#         left_over = amount - last_bracket_ceiling
#         bracket_rate = bk1[bracket_index].rate
#         b_tax = Taxed(left_over, bracket_rate, left_over * bracket_rate)
#         bracket_tax.append(b_tax)
#         self.tax_amounts = [Taxed(t.amount, t.rate, t.tax) for t in bracket_tax]
#         self._total = sum([b.tax for b in bracket_tax])
#         return self.total
#
#     @property
#     def total(self) -> float:
#         """Calculates total taxes owed
#
#         Returns:
#             float -- Total taxes owed
#         """
#         return self._total
#
#     @property
#     def tax_rate(self) -> float:
#         """Calculates the actual tax rate
#
#         Returns:
#             float -- Tax rate
#         """
#         return round(((self._total / self.income) * 100),2)
#
#
# if __name__ == "__main__":
#     salary = 40_000
#     t = Taxes(salary)
#     t.report()
#
#
# ### Pybite solution:
# """Tax Bracket Calculator
#
# Here is the break-down on how much a US citizen's income was
# taxed in 2019.
#
#       $0 - $9,700   10%
#   $9,701 - $39,475  12%
#  $39,476 - $84,200  22%
#  $84,201 - $160,725 24%
# $160,726 - $204,100 32%
# $204,101 - $510,300 35%
# $510,301 +          37%
#
# For example someone earning $40,000 would
# pay $4,658.50, not $40,000 x 22% = $8,800!
#
#     9,700.00 x 0.10 =       970.00
#    29,775.00 x 0.12 =     3,573.00
#       525.00 x 0.22 =       115.50
# ----------------------------------
#               Total =     4,658.50
#
# More detail can be found here:
# https://www.nerdwallet.com/blog/taxes/federal-income-tax-brackets/
#
# Sample output from running the code in the if/main clause:
#
#           Summary Report
# ==================================
#  Taxable Income:        40,000.00
#      Taxes Owed:         4,658.50
#        Tax Rate:           11.65%
#
#          Taxes Breakdown
# ==================================
#     9,700.00 x 0.10 =       970.00
#    29,775.00 x 0.12 =     3,573.00
#       525.00 x 0.22 =       115.50
# ----------------------------------
#               Total =     4,658.50
# """
# from dataclasses import dataclass, field
# from typing import List, NamedTuple
#
# Bracket = NamedTuple("Bracket", [("end", int), ("rate", float)])
# Taxed = NamedTuple("Taxed", [("amount", float), ("rate", float), ("tax", float)])
# BRACKET = [
#     Bracket(9_700, 0.1),
#     Bracket(39_475, 0.12),
#     Bracket(84_200, 0.22),
#     Bracket(160_725, 0.24),
#     Bracket(204_100, 0.32),
#     Bracket(510_300, 0.35),
#     Bracket(510_301, 0.37),
# ]
#
#
# @dataclass
# class Taxes:
#     """Taxes class
#
#     Given a taxable income and optional tax bracket, it will
#     calculate how much taxes are owed to Uncle Sam.
#
#     """
#
#     income: float
#     bracket: List[Bracket] = field(default_factory=list)
#
#     def __post_init__(self):
#         """Initiates default values"""
#         if not self.bracket:
#             self.bracket = BRACKET
#         self.tax_amounts: List[Taxed] = []
#
#     def __str__(self) -> str:
#         """Summary Report
#
#         Returns:
#             str -- Summary report
#
#             Example:
#
#                       Summary Report
#             ==================================
#              Taxable Income:        40,000.00
#                  Taxes Owed:         4,658.50
#                    Tax Rate:           11.65%
#         """
#         desc = f"{'Summary Report':^34}\n"
#         desc += f"{'=' * 34}\n"
#         desc += f"{'Taxable Income':>15}: {self.income:16,.2f}\n"
#         desc += f"{'Taxes Owed':>15}: {self.taxes:16,.2f}\n"
#         desc += f"{'Tax Rate':>15}: {self.tax_rate:15.2f}%"
#         return desc
#
#     def _record(self, amount: float, rate: float):
#         """Helper function to record tax amounts and rates
#
#         Arguments:
#             amount {float} -- Amount being taxed
#             rate {float} -- The rate that the amount is being taxed at
#         """
#         taxed = round(amount * rate, 2)
#         t = Taxed(amount, rate, taxed)
#         self.tax_amounts.append(t)
#
#     def report(self):
#         """Prints taxes breakdown report"""
#         desc = f"{str(self)}\n"
#         desc += f"\n{'Taxes Breakdown':^34}\n"
#         desc += f"{'=' * 34}\n"
#         for tax in self.tax_amounts:
#             desc += f"{tax.amount:12,.2f} x {tax.rate:4.2f} = {tax.tax:12,.2f}\n"
#         desc += f"{'-' * 34}\n"
#         desc += f"{'Total =':>21} {self.taxes:12,.2f}"
#         print(desc.rstrip())
#
#     @property
#     def taxes(self) -> float:
#         """Calculates the taxes owed
#
#         As it's calculating the taxes, it is also populating the tax_amounts list
#         which stores the Taxed named tuples.
#
#         Returns:
#             float -- The amount of taxes owed
#         """
#         if not self.tax_amounts:
#             for n, b in enumerate(self.bracket):
#                 # if the taxable income is less than the first bracket
#                 # tax the income amount and break out of the loop
#                 if n == 0:
#                     if self.income > b.end:
#                         self._record(b.end, b.rate)
#                     else:
#                         self._record(self.income, b.rate)
#                         break
#                 # if we've gotten to the last bracket just tax the amount
#                 # that's above it
#                 elif n == len(self.bracket) - 1:
#                     amount = self.income - self.bracket[n - 1].end
#                     self._record(amount, b.rate)
#                 else:
#                     # check to see if the taxable income is below the end
#                     # of the current bracket and tax that amount
#                     if self.income <= b.end:
#                         amount = self.income - self.bracket[n - 1].end
#                     else:
#                         amount = b.end - self.bracket[n - 1].end
#                     self._record(amount, b.rate)
#                     # if the taxable income is below the end of the current
#                     # bracket break out of the loop
#                     if self.income <= b.end:
#                         break
#         return self.total
#
#     @property
#     def total(self) -> float:
#         """Calculates total taxes owed
#
#         Returns:
#             float -- Total taxes owed
#         """
#         if not self.tax_amounts:
#             return self.taxes
#         else:
#             return round(sum(t.tax for t in self.tax_amounts), 2)
#
#     @property
#     def tax_rate(self) -> float:
#         """Calculates the actual tax rate
#
#         Returns:
#             float -- Tax rate
#         """
#         return round((self.total / self.income) * 100, 2)
#
#
# # if __name__ == "__main__":
# #     salary = float(input("Taxable income: "))
# #     t = Taxes(salary)
# #     t.report()
#
# from collections import deque
#
# def num_ops(n):
#     """
#     Input: an integer number, the target number
#     Output: the minimum number of operations required to reach to n from 1.
#
#     Two operations rules:
#     1.  multiply by 2
#     2.  int. divide by 3
#
#     The base number is 1. Meaning the operation will always start with 1
#     These rules can be run in any order, and can be run independently.
#
#     [Hint] the data structure is the key to solve it efficiently.
#     """
#     start = 1
#     visited = {start}
#     queue = deque([(start, 0)])
#
#     while queue:
#         node, cost = queue.popleft()
#
#         if node == n:
#             return cost
#
#         div3 = node // 3
#         mul2 = node * 2
#         possible_path = [div3, mul2]
#
#         for node_val in possible_path:
#
#             if node_val not in visited:
#                 visited.add(node_val)
#                 queue.append((node_val, cost + 1))
#
#
#     return None

#
# def num_ops(n):
#     """
#     Input: an integer number, the target number
#     Output: the minimum number of operations required to reach to n from 1.
#
#     Two operations rules:
#     1.  multiply by 2
#     2.  int. divide by 3
#
#     The base number is 1. Meaning the operation will always start with 1
#     These rules can be run in any order, and can be run independently.
#
#     [Hint] the data structure is the key to solve it efficiently.
#     """
#     start = 1
#     queue = deque([(start, 0)])
#
#     # Set to keep track of visited nodes to avoid infinite loops
#     visited = {start}
#
#     while queue:
#         current_node, steps = queue.popleft()
#
#         # If we reached the target, return the path immediately
#         if current_node == n:
#             return steps
#
#         # Explore neighbors
#         double2 = current_node * 2
#         divide3 = current_node // 3
#         candidates = [double2, divide3]
#
#         for neighbor in candidates:
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 # Append the neighbor to the current path and add to queue
#                 queue.append((neighbor, steps + 1))
#
#     return None

#
# def find_shortest_path(start, target):
#     """
#     Finds the shortest path between a start and target node using BFS.
#     Returns a list representing the path, or None if no path exists.
#     """
#     # Queue stores pairs of (current_node, path_taken_to_reach_it)
#     # Using deque ensures efficient O(1) pops from the left side
#     queue = deque([(start, 0)])
#
#     # Set to keep track of visited nodes to avoid infinite loops
#     visited = {start}
#
#     while queue:
#         current_node, steps = queue.popleft()
#
#         # If we reached the target, return the path immediately
#         if current_node == target:
#             return steps
#
#         # Explore neighbors
#         double2 = current_node * 2
#         divide3 = current_node // 3
#         candidates = [double2, divide3]
#
#         for neighbor in candidates:
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 # Append the neighbor to the current path and add to queue
#                 queue.append((neighbor, steps + 1))
#
#     return None  # Return None if no path exists
#
#
# start_node = 1
# end_node = 10
# shortest_path = find_shortest_path(start_node, end_node)
#
# print(f"The shortest path from {start_node} to {end_node} is: {shortest_path}")
#
# import heapq
#
# def shortest_path(graph, start, end):
#     """
#        Input: graph: a dictionary of dictionary
#               start: starting city   Ex. a
#               end:   target city     Ex. b
#
#        Output: tuple of (distance, [path of cites])
#        Ex.   (distance, ['a', 'c', 'd', 'b])
#     """
#
#     # priority queue to determine which ones to process
#
#     # initialize distance
#     distances_dict = {node: (float('inf'),[]) for node in graph}
#     distances_dict[start] = (0, [start])
#
#     # Keep track of distances
#     pq = [(0, start)]
#
#     while pq:
#         current_distance, current_node = heapq.heappop(pq)
#         print(f"distances_dict:{distances_dict}")
#         dist, path = distances_dict[current_node]
#         if current_distance > dist:
#             continue
#
#         for neighbor, weight in graph[current_node].items():
#             distance = current_distance + weight
#
#             if distance < distances_dict[neighbor][0]:
#                 path_copy = path.copy()
#                 path_copy.append(neighbor)
#                 distances_dict[neighbor] = (distance, path_copy)
#                 heapq.heappush(pq, (distance, neighbor))
#
#     return distances_dict[end]
#
# # Pybites solutions
# from heapq import heappop, heappush
#
#
# def shortest_path(graph, start, end):
#     q, seen = [(0, start, [])], set()
#
#     while True:
#         cost, v, path = heappop(q)
#
#         if v not in seen:
#             path = path + [v]
#             seen.add(v)
#
#             if v == end:           # reach the end v
#                 return cost, path
#
#             for (nxt, c) in graph[v].items():
#                 heappush(q, (cost+c, nxt, path))

#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# from collections import defaultdict
# from dateutil.parser import parse
#
# # get the data
# TMP = Path(os.getenv("TMP", "/tmp"))
# base_url = 'https://bites-data.s3.us-east-2.amazonaws.com/'
#
# fathers_days_countries = TMP / 'fathers-day-countries.txt'
# fathers_days_recurring = TMP / 'fathers-day-recurring.txt'
#
# for file_ in (fathers_days_countries, fathers_days_recurring):
#     if not file_.exists():
#         urlretrieve(base_url + file_.name, file_)
#
#
# def _parse_father_days_per_country(year, filename=fathers_days_countries):
#     """Helper to parse fathers_days_countries"""
#
#     with open(filename, "r", encoding="utf-8") as file:
#         content = file.read()
#     splits = content.split("*")
#     year_date_country_dict = defaultdict(lambda:defaultdict(list))
#
#     for country_date_str in splits[1:]:
#         elements = country_date_str.split('\n')
#         countries = elements[0].strip()
#
#         for dates in elements[1:]:
#             if dates:
#                 for country in countries.split(','):
#                     date_str = dates.split(":")
#                     yr = date_str[0]
#                     date = date_str[1].strip()
#                     if 'and ' in country:
#                         clean_country = country.split('and ')[1].strip()
#                     else:
#                         clean_country = country.strip()
#                     year_date_country_dict[int(yr)][date].append(clean_country)
#
#     return year_date_country_dict[year]
#
#
#
# def _parse_recurring_father_days(filename=fathers_days_recurring)->dict:
#     """Helper to parse fathers_days_recurring"""
#     with open(filename, "r", encoding="utf-8") as file:
#         content = file.read()
#     splits = content.split("*")
#     date_country_dict = {}
#     for date_str in splits[1:]:
#         countries =  date_str.strip().split('\n')
#         date_country_dict[''.join(countries[0:1])]=countries[1:]
#     return date_country_dict
#
#
#
# def get_father_days(year=2020):
#     """Returns a dictionary of keys = dates and values = lists
#        of countries that celebrate Father's day that date
#
#        Consider using the the 2 _parse* helpers.
#     """
#     recurring_dict = _parse_recurring_father_days()
#     shifting_dict = _parse_father_days_per_country(year)
#     for day, country_list in recurring_dict.items():
#         shifting_dict[day]=country_list
#     return shifting_dict
#
#
#
#
# def generate_father_day_planning(father_days=None):
#     """Prints all father days in order, example in tests and
#        Bite description
#     """
#     if father_days is None:
#         father_days = get_father_days()
#
#     # you code
#     sorted_dict = dict(sorted(father_days.items(), key=lambda x:parse(x[0])))
#     for day, countries in sorted_dict.items():
#         print(f"{day}")
#         for country in countries:
#             print(f"- {country}")
#         print("")
#
# # Pybite solutions
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# from collections import defaultdict
# from dateutil.parser import parse
#
# # get the data
# TMP = Path(os.getenv("TMP", "/tmp"))
# base_url = 'https://bites-data.s3.us-east-2.amazonaws.com/'
#
# fathers_days_countries = TMP / 'fathers-day-countries.txt'
# fathers_days_recurring = TMP / 'fathers-day-recurring.txt'
#
# for file_ in (fathers_days_countries, fathers_days_recurring):
#     if not file_.exists():
#         urlretrieve(base_url + file_.name, file_)
#
#
# def _parse_father_days_per_country(year, filename=fathers_days_countries):
#     """Helper to parse fathers_days_countries"""
#
#     with open(filename, "r", encoding="utf-8") as file:
#         content = file.read()
#     splits = content.split("*")
#     year_date_country_dict = defaultdict(lambda:defaultdict(list))
#
#     for country_date_str in splits[1:]:
#         elements = country_date_str.split('\n')
#         countries = elements[0].strip()
#
#         for dates in elements[1:]:
#             if dates:
#                 for country in countries.split(','):
#                     date_str = dates.split(":")
#                     yr = date_str[0]
#                     date = date_str[1].strip()
#                     if 'and ' in country:
#                         clean_country = country.split('and ')[1].strip()
#                     else:
#                         clean_country = country.strip()
#                     year_date_country_dict[int(yr)][date].append(clean_country)
#
#     return year_date_country_dict[year]
#
#
#
# def _parse_recurring_father_days(filename=fathers_days_recurring)->dict:
#     """Helper to parse fathers_days_recurring"""
#     with open(filename, "r", encoding="utf-8") as file:
#         content = file.read()
#     splits = content.split("*")
#     date_country_dict = {}
#     for date_str in splits[1:]:
#         countries =  date_str.strip().split('\n')
#         date_country_dict[''.join(countries[0:1])]=countries[1:]
#     return date_country_dict
#
#
#
# def get_father_days(year=2020):
#     """Returns a dictionary of keys = dates and values = lists
#        of countries that celebrate Father's day that date
#
#        Consider using the the 2 _parse* helpers.
#     """
#     recurring_dict = _parse_recurring_father_days()
#     shifting_dict = _parse_father_days_per_country(year)
#     for day, country_list in recurring_dict.items():
#         shifting_dict[day]=country_list
#     return shifting_dict
#
#
#
#
# def generate_father_day_planning(father_days=None):
#     """Prints all father days in order, example in tests and
#        Bite description
#     """
#     if father_days is None:
#         father_days = get_father_days()
#
#     # you code
#     sorted_dict = dict(sorted(father_days.items(), key=lambda x:parse(x[0])))
#     for day, countries in sorted_dict.items():
#         print(f"{day}")
#         for country in countries:
#             print(f"- {country}")
#         print("")
#
# from typing import List
#
# changes_dict = {}
# def make_changes(n: int, coins: List[int]) -> int:
#     """
#     Input: n - the changes amount
#           coins - the coin denominations
#     Output: how many ways to make this changes
#     """
#     coins = [c for c in coins if c<=n]
#     if n==0 or coins == [1]:
#         return 1
#     elif n<1:
#         return 0
#     else:
#         if (n,tuple(coins)) in changes_dict:
#             return changes_dict[(n,tuple(coins))]
#         else:
#             one_less_coins = coins.copy()
#             last_coin = one_less_coins.pop()
#             use_last_coin = make_changes(n - last_coin, coins)
#             no_last_coin = make_changes(n, one_less_coins)
#             num_ways = use_last_coin + no_last_coin
#             changes_dict[(n,tuple(coins))] = num_ways
#             return num_ways
#
# # Pybite solution:
# from typing import List
#
#
# def make_changes(n: int, coins: List[int]) -> int:
#     coins.sort()
#     ways = [1] + [0] * n
#
#     for coin in coins:
#         for i in range(coin, n + 1):
#             ways[i] += ways[i - coin]
#
#     return ways[n]

# Go through look-ahead and look-behind
# regular expressions.
#
# import re
#
# def count_n_repetitions(text, n=1):
#     """
#     Counts how often characters are followed by themselves for
#     n times.
#
#     text: UTF-8 compliant input text
#     n: How often character should be repeated, defaults to 1
#     """
#     pattern = fr'(?=(.)\1{{{n}}})'
#     matches = re.findall(pattern, text, flags=re.DOTALL)
#     return len(matches)
#
#
# def count_n_reps_or_n_chars_following(text, n=1, char=""):
#     """
#     Counts how often characters are repeated for n times, or
#     followed by char n times.
#
#     text: UTF-8 compliant input text
#     n: How often character should be repeated, defaults to 1
#     char: Character which also counts if repeated n times
#     """
#
#     char = re.escape(char)
#     if char:
#         pattern2 = f'(.(?={char}{{{n}}}))'
#         matches2 = re.finditer(pattern2, text, flags=re.DOTALL)
#     else:
#         matches2 = []
#
#     indices = set()
#     for m in matches2:
#         indices.add(m.start())
#
#     pattern = f'(?=(.)\\1{{{n}}})'
#     matches = re.finditer(pattern, text, flags=re.DOTALL)
#     for m in matches:
#         indices.add(m.start())
#     return len(indices)
#
# def check_surrounding_chars(text, surrounding_chars):
#     """
#     Count the number of times a character is surrounded by
#     characters from the surrounding_chars list.
#
#     text: UTF-8 compliant input text
#     surrounding_chars: List of characters
#     """
#     char_set = ''.join([re.escape(c) for c in surrounding_chars])
#     pattern = fr"(?<=[{char_set}]).(?=[{char_set}])"
#     matches = re.findall(pattern,text, flags=re.DOTALL)
#     return len(matches)
#
# # Pybite solutions:
# import re
#
#
# def count_n_repetitions(text, n=1):
#     """
#     Counts how often characters are followed by themselves for
#     n times.
#
#     text: UTF-8 compliant input text
#     n: How often character should be repeated, defaults to 1
#     """
#
#     hits = re.findall(
#         rf"""
#         (.)  # Matches any character, with DOTALL even newlines
#         (?=  # Start look-ahead group
#             \1{{{n}}}  # match char n-times
#         )    # End look-ahead group
#         """,
#         text,
#         flags=re.DOTALL | re.VERBOSE,
#     )
#     return len(hits)
#
#
# def count_n_reps_or_n_chars_following(text, n=1, char=""):
#     """
#     Counts how often characters are repeated for n times, or
#     followed by char n times.
#
#     text: UTF-8 compliant input text
#     n: How often character should be repeated, defaults to 1
#     char: Character which also counts if repeated n times
#     """
#     # Functions could be merged together, but for easy reference, we keep them spearated
#     if char == "":
#         return count_n_repetitions(text, n)
#
#     # escape chars if necessary for usage in square regex brackets
#     escaped_chars = re.escape(char)
#
#     hits = re.findall(
#         rf"""
#         (.)  # Matches any character, with DOTALL even newlines
#         (?=  # Start look-ahead group
#             (?:  # Start non-capturing group -> () around or would be capturing group again
#                 \1{{{n}}}  # matched char followed by repetitions
#                 |    # OR
#                 [{escaped_chars}]{{{n}}}  # followed by escaped char in square brackets n times
#             )    # End non capturing group
#         )    # End lookahead group
#         """,
#         text,
#         flags=re.DOTALL | re.VERBOSE,
#     )
#
#     return len(hits)
#
# # Pybite solutions:
# def check_surrounding_chars(text, surrounding_chars):
#     """
#     Count the number of times a character is surrounded by
#     characters from the surrounding_chars list.
#
#     text: UTF-8 compliant input text
#     surrounding_chars: List of characters
#     """
#     escaped_surround_chars = re.escape("".join(surrounding_chars))
#     surround_pattern = "[" + escaped_surround_chars + "]"
#     hits = re.findall(
#         rf"""
#         (?<=  # Start look-behind group
#             {surround_pattern} # include escaped surround pattern
#         )     # End look-behind group
#         (.)   # match all character
#         (?=  # Start look-ahead group
#             {surround_pattern} # include escaped surround pattern
#         )     # End look-ahead group
#         """,
#         text,
#         flags=re.DOTALL | re.VERBOSE,
#     )
#
#     return len(hits)
#
# import json
# import os
# from pathlib import Path
# from typing import Dict, List, Union
#
# import pandas as pd  # type: ignore
# import requests
#
# URL: str = "https://bites-data.s3.us-east-2.amazonaws.com/MonthlySales.csv"
# STATS: List[str] = ["sum", "mean", "max"]
# TMP: Path = Path(os.getenv("TMP", "/tmp")) / "MonthlySales.csv"
#
#
# def get_data(url: str) -> Dict[str, str]:
#     """Get data from Github
#
#     Args:
#         url (str): The URL where the data is located.
#
#     Returns:
#         Dict[str, str]: The dictionary extracted from the data
#     """
#     if TMP.exists():
#         data = json.loads(TMP.read_text())
#     else:
#         response = requests.get(url)
#         response.raise_for_status()
#         data = json.loads(response.text)
#         with TMP.open("w") as tmp:
#             json.dump(data, tmp)
#     return data
#
#
# def process_data(url: str) -> pd.DataFrame:
#     """Process the data from the Github API
#
#     Args:
#         url (str): The URL where the data is located.
#
#     Returns:
#         pd.DataFrame: Pandas DataFrame generated from the processed data
#     """
#     #url = URL
#     data = get_data(url)
#     csv_html = data['download_url']
#     df = pd.read_csv(csv_html)
#
#     def get_year(string):
#         return int(string.split('-')[0])
#     def get_month(string):
#         return int(string.split('-')[1])
#
#
#     df['year']= df['month'].apply(get_year)
#     df['only_month'] = df['month'].apply(get_month)
#     return df
#
#
# def summary_report(df: pd.DataFrame, stats: Union[List[str], None] = STATS) -> None:
#     """Summary report generated from the DataFrame and list of stats
#
#     Will aggregate statistics for sum, mean, and max by default.
#
#     Args:
#         df (pd.DataFrame): Pandas DataFrame of the Github API data
#         stats (List[str], optional): List of summaries to aggregate. Defaults to STATS.
#
#     Returns:
#         None (prints to standard output)
#
#         Example:
#                     sum          mean        max
#         year
#         2013  484247.51  40353.959167   81777.35
#         2014  470532.51  39211.042500   75972.56
#         2015  608473.83  50706.152500   97237.42
#         2016  733947.03  61162.252500  118447.83
#     """
#     result = df.groupby('year')['sales'].agg(stats)
#     print(result)
#
# def yearly_report(df: pd.DataFrame, year: int) -> None:
#     """Generate a sales report for the given year
#
#     Args:
#         df (pd.DataFrame): Pandas DataFrame of the Github API data
#         year (int): The year to generate the report for
#
#     Raises:
#         ValueError: Error raised if the year requested is not in the data.
#         Should be in the form of "The year YEAR is not included in the report!"
#
#     Returns:
#         None (prints to standard output)
#
#         Example:
#         2013
#                   sales
#         month
#         1      14236.90
#         2       4519.89
#         3      55691.01
#         4      28295.35
#         5      23648.29
#         6      34595.13
#         7      33946.39
#         8      27909.47
#         9      81777.35
#         10     31453.39
#         11     78628.72
#         12     69545.62
#     """
#     if year not in [2013,2014,2015,2016]:
#         raise ValueError(f"The year {year} is not included in the report!")
#
#     result=df[df['year']==year].groupby('only_month')['sales'].sum()
#     result.rename('month')
#     print(" ")
#     print(year)
#     print("Sales")
#     print(result)
#
# #uncomment the following for viewing/testing the reports/code
# # if __name__ == "__main__":
# #     data = process_data(URL)
# #     summary_report(data)
# #     for year in (data["month"].dt.year).unique():
# #         yearly_report(data, year)
# #
# #         yearly_report(data, 2013)
# #
# #     yearly_report(data, 2020)
#
# import base64
# import csv
# import io
# import json
# import os
# from pathlib import Path
# from typing import Dict, List, Union
#
# import pandas as pd  # type: ignore
# import requests
#
# URL: str = "https://bites-data.s3.us-east-2.amazonaws.com/MonthlySales.csv"
# STATS: List[str] = ["sum", "mean", "max"]
# TMP: Path = Path(os.getenv("TMP", "/tmp")) / "MonthlySales.csv"
#
#
# def get_data(url: str) -> Dict[str, str]:
#     """Get data from Github
#
#     Args:
#         url (str): The URL where the data is located.
#
#     Returns:
#         Dict[str, str]: The dictionary extracted from the data
#     """
#     if TMP.exists():
#         data = json.loads(TMP.read_text())
#     else:
#         response = requests.get(url)
#         response.raise_for_status()
#         data = json.loads(response.text)
#         with TMP.open("w") as tmp:
#             json.dump(data, tmp)
#     return data
#
#
# def process_data(url: str) -> pd.DataFrame:
#     """Process the data from the Github API
#
#     Args:
#         url (str): The URL where the data is located.
#
#     Returns:
#         pd.DataFrame: Pandas DataFrame generated from the processed data
#     """
#     data = get_data(url)
#     bytes_data = base64.b64decode(data["content"])
#     raw_data = csv.DictReader(io.StringIO(bytes_data.decode("utf-8")))
#     df = pd.DataFrame([row for row in raw_data])
#     df["month"] = pd.to_datetime(df["month"], format="%Y-%m-%d")
#     df["sales"] = df["sales"].astype(float)
#     return df
#
#
# def summary_report(df: pd.DataFrame, stats: Union[List[str], None] = STATS) -> None:
#     """Summary report generated from the DataFrame and list of stats
#
#     Will aggregate statistics for sum, mean, and max by default.
#
#     Args:
#         df (pd.DataFrame): Pandas DataFrame of the Github API data
#         stats (List[str], optional): List of summaries to aggregate. Defaults to STATS.
#
#     Returns:
#         None (prints to standard output)
#     """
#     yearly_df = df.copy()
#     yearly_df.columns = ["year", "sales"]
#     print(yearly_df.groupby(yearly_df["year"].dt.year)["sales"].agg(stats))
#
#
# def yearly_report(df: pd.DataFrame, year: int) -> None:
#     """Generate a sales report for the given year
#
#     Args:
#         df (pd.DataFrame): Pandas DataFrame of the Github API data
#         year (int): The year to generate the report for
#
#     Raises:
#         ValueError: Error raised if the year requested is not in the data.
#         Should be in the form of "The year YEAR is not included in the report!"
#     """
#     yearly_df = df[df["month"].dt.year == year].copy()
#     if yearly_df.empty:
#         raise ValueError(f"The year {year} is not included in the report!")
#
#     yearly_df = yearly_df.set_index(yearly_df["month"].dt.month)
#     yearly_df = yearly_df.drop(["month"], axis=1)
#     print(f"\n{year}\n{yearly_df}")
#
#
# # uncomment the following for viewing/testing the reports/code
# if __name__ == "__main__":
#     data = process_data(URL)
#     summary_report(data)
#     for year in (data["month"].dt.year).unique():
#         yearly_report(data, year)
#
#     yearly_report(data, 2020)

#
# from collections import namedtuple, defaultdict
# from enum import Enum
# from typing import Sequence
#
# Suit = Enum("Suit", list("SHDC"))
# Rank = Enum("Rank", list("AKQJT98765432"))
# Card = namedtuple("Card", ["suit", "rank"])
#
# HCP = {Rank.A: 4, Rank.K: 3, Rank.Q: 2, Rank.J: 1}
# SSP = {2: 1, 1: 2, 0: 3}  # cards in a suit -> short suit points
#
#
# class BridgeHand:
#     def __init__(self, cards: Sequence[Card]):
#         """
#         Process and store the sequence of Card objects passed in input.
#         Raise TypeError if not a sequence
#         Raise ValueError if any element of the sequence is not an instance
#         of Card, or if the number of elements is not 13
#         """
#         if not isinstance(cards, Sequence):
#             raise TypeError("Not a sequence")
#
#         if len(cards) != 13:
#             raise ValueError
#
#         self.suits = defaultdict(list)
#         for card in cards:
#             if type(card) != Card:
#                 raise ValueError("Not a Card")
#             suit = card.suit.name
#             self.suits[suit].append(card.rank)
#
#         # The idea is create a dictionary that maps an input character
#         # to an index #. And then use the sorted function to sort the list based
#         # on the index value
#         # dictionary is a mapping. so is function. dictionary is a mathematical function
#
#
#         # sort the cards in order
#         self.suit_order = sorted(Suit, key=lambda item: item.value)
#         self.rank_order = sorted(Rank, key=lambda item: item.value)
#
#         # create mapping for order
#         rank_order_dictionary = {val.name: i for i, val in enumerate(self.rank_order)}
#
#         # sort by ranks for each suit
#         self.sorted_suits = {}
#         for suit in self.suit_order:
#             suit_name = suit.name
#             sorted_cards = sorted(self.suits[suit_name],key=lambda item: rank_order_dictionary[item.name])
#             self.sorted_suits[suit_name]=sorted_cards
#
#     def __str__(self) -> str:
#         """
#         Return a string representing this hand, in the following format:
#         "S:AK3 H:T987 D:KJ98 C:QJ"
#         List the suits in SHDC order, and the cards within each suit in
#         AKQJT..2 order.
#         Separate the suit symbol from its cards with a colon, and
#         the suits with a single space.
#         Note that a "10" should be represented with a capital 'T'
#         """
#         suit_list = []
#         for s in self.suit_order:
#             rank_list = self.sorted_suits.get(s.name)
#             if rank_list:
#                 rank_names =[rank.name for rank in rank_list]
#                 suit_list.append(f"{s.name}:{''.join(rank_names)}")
#         output = ' '.join(suit_list)
#         return output
#
#
#     @property
#     def hcp(self) -> int:
#         """ Return the number of high card points contained in this hand """
#         points_dict = {
#             'A':4,
#             'K':3,
#             'Q':2,
#             'J':1
#         }
#         pts = 0
#         for ranks in self.sorted_suits.values():
#             for rank in ranks:
#                 pt = points_dict.get(rank.name)
#                 if pt:
#                     pts += pt
#         return pts
#
#
#
#     def count_cards_for_suit(self,card_count):
#         counts = 0
#         for ranks in self.sorted_suits.values():
#             if len(ranks) == card_count:
#                 counts += 1
#         return counts
#
#     @property
#     def doubletons(self) -> int:
#         """ Return the number of doubletons contained in this hand """
#         return self.count_cards_for_suit(2)
#
#     @property
#     def singletons(self) -> int:
#         """ Return the number of singletons contained in this hand """
#         return self.count_cards_for_suit(1)
#
#     @property
#     def voids(self) -> int:
#         """ Return the number of voids (missing suits) contained in
#             this hand
#         """
#         return self.count_cards_for_suit(0)
#
#     @property
#     def ssp(self) -> int:
#         """ Return the number of short suit points in this hand.
#             Doubletons are worth one point, singletons two points,
#             voids 3 points
#         """
#         return self.doubletons + 2 * self.singletons + 3 * self.voids
#
#     @property
#     def total_points(self) -> int:
#         """ Return the total points (hcp and ssp) contained in this hand """
#         return self.hcp + self.ssp
#
#     @property
#     def ltc(self) -> int:
#         """ Return the losing trick count for this hand - see bite description
#             for the procedure
#         """
#         pts = 0
#         for ranks in self.sorted_suits.values():
#             top_3_ranks = ranks[:3]
#             top_3_names = [r.name for r in top_3_ranks]
#             if len(top_3_names) == 0:
#                 continue
#             elif len(top_3_names) == 1:
#                 if top_3_names[0] != 'A':
#                     pts += 1
#             elif len(top_3_names) == 2:
#                 if top_3_names[0] == 'A' and top_3_names[1] == 'K':
#                     continue
#                 elif top_3_names[0] == 'A' or top_3_names[0] == 'K':
#                     pts += 1
#                 else:
#                     pts += 2
#             else:
#                 if top_3_names[0] == 'A' and top_3_names[1] == 'K' and top_3_names[2] == 'Q':
#                     continue
#                 elif top_3_names[0] == 'A' and top_3_names[1] == 'K':
#                     pts += 1
#                 elif top_3_names[0] == 'A' and top_3_names[1] == 'Q':
#                     pts += 1
#                 elif top_3_names[0] == 'K' and top_3_names[1] == 'Q':
#                     pts += 1
#                 elif top_3_names[0] in ('A','K','Q'):
#                     pts += 2
#                 else:
#                     pts += 3
#         return pts
#
# # Pybite solutions:
#
# from collections import namedtuple, defaultdict
# from enum import Enum
# from typing import Sequence
#
# Suit = Enum("Suit", list("SHDC"))
# Rank = Enum("Rank", list("AKQJT98765432"))
# Card = namedtuple("Card", ["suit", "rank"])
#
# HCP = {Rank.A: 4, Rank.K: 3, Rank.Q: 2, Rank.J: 1}
# SSP = {2: 1, 1: 2, 0: 3}  # cards in a suit -> short suit points
#
#
# class BridgeHand:
#     def __init__(self, cards: Sequence[Card]):
#         if not isinstance(cards, Sequence):
#             raise TypeError
#         if len(cards) != 13:
#             raise ValueError
#         self.cards = cards
#
#         # group by suit
#         self.suits = defaultdict(list)
#         for card in self.cards:
#             if not isinstance(card, Card):
#                 raise ValueError
#             self.suits[card.suit].append(card.rank)
#
#         # sort each suit
#         for suit in self.suits.values():
#             suit.sort(key=lambda x: x.value)
#
#     def __str__(self) -> str:
#         out = ""
#         for suit in sorted(self.suits, key=lambda x: x.value):
#             out += f"{suit.name}:"
#             for rank in self.suits[suit]:
#                 out += rank.name
#             out += " "
#         return out.strip()
#
#     @property
#     def hcp(self) -> int:
#         return sum(HCP[card.rank]
#                    for card in self.cards
#                    if card.rank in HCP)
#
#     @property
#     def doubletons(self) -> int:
#         return sum(len(cards) == 2
#                    for cards in self.suits.values())
#
#     @property
#     def singletons(self) -> int:
#         return sum(len(cards) == 1
#                    for cards in self.suits.values())
#
#     @property
#     def voids(self) -> int:
#         return 4 - len(self.suits)
#
#     @property
#     def ssp(self) -> int:
#         return (SSP[2] * self.doubletons + SSP[1] * self.singletons
#                 + SSP[0] * self.voids)
#
#     @property
#     def total_points(self) -> int:
#         return self.hcp + self.ssp
#
#     @property
#     def ltc(self) -> int:
#         losers = 0
#         for cards in self.suits.values():
#             top_3 = cards[:3]
#             honours = 'AKQ'[:len(top_3)]
#             losers += sum(card.name not in honours
#                           for card in top_3)
#         return losers
#
#
#
# ###
# from typing import Union, List
#
# # Grabbed matrix from from
# # https://www.ncbi.nlm.nih.gov/Class/FieldGuide/BLOSUM62.txt
# # Fixed width of 3
# BLOSUM62 = """#  Matrix made by matblas from blosum62.iij
# #  * column uses minimum score
# #  BLOSUM Clustered Scoring Matrix in 1/2 Bit Units
# #  Blocks Database = /data/blocks_5.0/blocks.dat
# #  Cluster Percentage: >= 62
# #  Entropy =   0.6979, Expected =  -0.5209
#    A  R  N  D  C  Q  E  G  H  I  L  K  M  F  P  S  T  W  Y  V  B  Z  X  *
# A  4 -1 -2 -2  0 -1 -1  0 -2 -1 -1 -1 -1 -2 -1  1  0 -3 -2  0 -2 -1  0 -4
# R -1  5  0 -2 -3  1  0 -2  0 -3 -2  2 -1 -3 -2 -1 -1 -3 -2 -3 -1  0 -1 -4
# N -2  0  6  1 -3  0  0  0  1 -3 -3  0 -2 -3 -2  1  0 -4 -2 -3  3  0 -1 -4
# D -2 -2  1  6 -3  0  2 -1 -1 -3 -4 -1 -3 -3 -1  0 -1 -4 -3 -3  4  1 -1 -4
# C  0 -3 -3 -3  9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1 -3 -3 -2 -4
# Q -1  1  0  0 -3  5  2 -2  0 -3 -2  1  0 -3 -1  0 -1 -2 -1 -2  0  3 -1 -4
# E -1  0  0  2 -4  2  5 -2  0 -3 -3  1 -2 -3 -1  0 -1 -3 -2 -2  1  4 -1 -4
# G  0 -2  0 -1 -3 -2 -2  6 -2 -4 -4 -2 -3 -3 -2  0 -2 -2 -3 -3 -1 -2 -1 -4
# H -2  0  1 -1 -3  0  0 -2  8 -3 -3 -1 -2 -1 -2 -1 -2 -2  2 -3  0  0 -1 -4
# I -1 -3 -3 -3 -1 -3 -3 -4 -3  4  2 -3  1  0 -3 -2 -1 -3 -1  3 -3 -3 -1 -4
# L -1 -2 -3 -4 -1 -2 -3 -4 -3  2  4 -2  2  0 -3 -2 -1 -2 -1  1 -4 -3 -1 -4
# K -1  2  0 -1 -3  1  1 -2 -1 -3 -2  5 -1 -3 -1  0 -1 -3 -2 -2  0  1 -1 -4
# M -1 -1 -2 -3 -1  0 -2 -3 -2  1  2 -1  5  0 -2 -1 -1 -1 -1  1 -3 -1 -1 -4
# F -2 -3 -3 -3 -2 -3 -3 -3 -1  0  0 -3  0  6 -4 -2 -2  1  3 -1 -3 -3 -1 -4
# P -1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4  7 -1 -1 -4 -3 -2 -2 -1 -2 -4
# S  1 -1  1  0 -1  0  0  0 -1 -2 -2  0 -1 -2 -1  4  1 -3 -2 -2  0  0  0 -4
# T  0 -1  0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1  1  5 -2 -2  0 -1 -1  0 -4
# W -3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1  1 -4 -3 -2 11  2 -3 -4 -3 -2 -4
# Y -2 -2 -2 -3 -2 -1 -2 -3  2 -1 -1 -2 -1  3 -3 -2 -2  2  7 -1 -3 -2 -1 -4
# V  0 -3 -3 -3 -1 -2 -2 -3 -3  3  1 -2  1 -1 -2 -2  0 -3 -1  4 -3 -2 -1 -4
# B -2 -1  3  4 -3  0  1 -1  0 -3 -4  0 -3 -3 -2  0 -1 -4 -3 -3  4  1 -1 -4
# Z -1  0  0  1 -3  3  4 -2  0 -3 -3  1 -1 -3 -1  0 -1 -3 -2 -2  1  4 -1 -4
# X  0 -1 -1 -1 -2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -2  0  0 -2 -1 -1 -1 -1 -1 -4
# * -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4  1 """
#
# # Ideas:
# """
# Need to work out how to calculate the similarity score
# # Go through some examples
#
# # Step 1:
# Parser for the matrices.
#
# """
#
#
# # Write a test to see if we have parsed
#
# import pytest
#
#
# def parse_scoring_matrix(matrix_str:str) -> dict:
#     matrix_dict = {}
#     for num, line in enumerate(matrix_str.split('\n')):
#         if line.startswith("#"):
#             continue
#         elif line.startswith(' '):
#             header = line
#             header_fields = header.split()
#         else:
#             data_splits = line.split()
#             row_base = data_splits[0]
#             data_fields = data_splits[1:]
#             for col_base, score in zip(header_fields, data_fields):
#                 matrix_dict[row_base, col_base] = int(score)
#     return matrix_dict
#
#
#
# @pytest.mark.parametrize(
#     "matrix_str",
#     [
#         BLOSUM62,
#     ],
# )
# def test_parse_scoring_matrix(matrix_str):
#     assert isinstance(parse_scoring_matrix(matrix_str),dict)
#
#
# class AminoAcidNotFoundError(Exception):
#     pass
#
#
# def get_matrix_score(matrix: dict, base1:str, base2:str )->int:
#     try:
#         score = matrix[base1,base2]
#     except KeyError:
#         message = f"Scoring matrix does not support scoring for: ('{base1}', '{base2}')"
#         raise AminoAcidNotFoundError(message)
#     return score
#
#
# blosum_matrix = parse_scoring_matrix(BLOSUM62)
#
# #print(get_matrix_score(blosum_matrix, 'G','O'))
#
# @pytest.mark.parametrize(
#     "matrix, base1, base2, expected",
#     [
#         (blosum_matrix,'A', 'A', 4),
#         (blosum_matrix,'A', 'R', -1),
#     ],
# )
# def test_get_matrix_score(matrix:dict, base1:str, base2:str, expected:int):
#     assert get_matrix_score(matrix,base1,base2)==expected
#
#
# def matrix_score(sequence1: str, sequence2: str, matrix_str: str = BLOSUM62) -> int:
#     """
#     Receives two proteins sequences and a matrix table
#     Returns the score of two proteins according to the supplied matrix table
#     """
#     mat = parse_scoring_matrix(matrix_str)
#     score = sum(  get_matrix_score(mat, b1, b2) for b1, b2 in zip(sequence1.upper(), sequence2.upper()))
#     return score
#
# def closest_match(
#     reference_sequence: str, query_sequences: List[str], matrix_str: str = BLOSUM62
# ) -> Union[str, List, None]:
#     """
#     Receives a reference sequence, a list of query sequences and a matrix table
#     Returns the closest matching sequence(s) or None
#     """
#     if not reference_sequence or not query_sequences:
#         return None
#     matching_scores = [matrix_score(reference_sequence,seq, matrix_str) for seq in query_sequences]
#     max_score = max(matching_scores)
#     max_seqs = [seq for seq in query_sequences if matrix_score(reference_sequence, seq, matrix_str) == max_score]
#
#     if len(max_seqs)>1:
#         return max_seqs
#     return max_seqs[0]
#
#
# # Pybite solutions
# from typing import Union, List
#
# # Grabbed matrix from from
# # https://www.ncbi.nlm.nih.gov/Class/FieldGuide/BLOSUM62.txt
# # Fixed width of 3
# BLOSUM62 = """#  Matrix made by matblas from blosum62.iij
# #  * column uses minimum score
# #  BLOSUM Clustered Scoring Matrix in 1/2 Bit Units
# #  Blocks Database = /data/blocks_5.0/blocks.dat
# #  Cluster Percentage: >= 62
# #  Entropy =   0.6979, Expected =  -0.5209
#    A  R  N  D  C  Q  E  G  H  I  L  K  M  F  P  S  T  W  Y  V  B  Z  X  *
# A  4 -1 -2 -2  0 -1 -1  0 -2 -1 -1 -1 -1 -2 -1  1  0 -3 -2  0 -2 -1  0 -4
# R -1  5  0 -2 -3  1  0 -2  0 -3 -2  2 -1 -3 -2 -1 -1 -3 -2 -3 -1  0 -1 -4
# N -2  0  6  1 -3  0  0  0  1 -3 -3  0 -2 -3 -2  1  0 -4 -2 -3  3  0 -1 -4
# D -2 -2  1  6 -3  0  2 -1 -1 -3 -4 -1 -3 -3 -1  0 -1 -4 -3 -3  4  1 -1 -4
# C  0 -3 -3 -3  9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1 -3 -3 -2 -4
# Q -1  1  0  0 -3  5  2 -2  0 -3 -2  1  0 -3 -1  0 -1 -2 -1 -2  0  3 -1 -4
# E -1  0  0  2 -4  2  5 -2  0 -3 -3  1 -2 -3 -1  0 -1 -3 -2 -2  1  4 -1 -4
# G  0 -2  0 -1 -3 -2 -2  6 -2 -4 -4 -2 -3 -3 -2  0 -2 -2 -3 -3 -1 -2 -1 -4
# H -2  0  1 -1 -3  0  0 -2  8 -3 -3 -1 -2 -1 -2 -1 -2 -2  2 -3  0  0 -1 -4
# I -1 -3 -3 -3 -1 -3 -3 -4 -3  4  2 -3  1  0 -3 -2 -1 -3 -1  3 -3 -3 -1 -4
# L -1 -2 -3 -4 -1 -2 -3 -4 -3  2  4 -2  2  0 -3 -2 -1 -2 -1  1 -4 -3 -1 -4
# K -1  2  0 -1 -3  1  1 -2 -1 -3 -2  5 -1 -3 -1  0 -1 -3 -2 -2  0  1 -1 -4
# M -1 -1 -2 -3 -1  0 -2 -3 -2  1  2 -1  5  0 -2 -1 -1 -1 -1  1 -3 -1 -1 -4
# F -2 -3 -3 -3 -2 -3 -3 -3 -1  0  0 -3  0  6 -4 -2 -2  1  3 -1 -3 -3 -1 -4
# P -1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4  7 -1 -1 -4 -3 -2 -2 -1 -2 -4
# S  1 -1  1  0 -1  0  0  0 -1 -2 -2  0 -1 -2 -1  4  1 -3 -2 -2  0  0  0 -4
# T  0 -1  0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1  1  5 -2 -2  0 -1 -1  0 -4
# W -3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1  1 -4 -3 -2 11  2 -3 -4 -3 -2 -4
# Y -2 -2 -2 -3 -2 -1 -2 -3  2 -1 -1 -2 -1  3 -3 -2 -2  2  7 -1 -3 -2 -1 -4
# V  0 -3 -3 -3 -1 -2 -2 -3 -3  3  1 -2  1 -1 -2 -2  0 -3 -1  4 -3 -2 -1 -4
# B -2 -1  3  4 -3  0  1 -1  0 -3 -4  0 -3 -3 -2  0 -1 -4 -3 -3  4  1 -1 -4
# Z -1  0  0  1 -3  3  4 -2  0 -3 -3  1 -1 -3 -1  0 -1 -3 -2 -2  1  4 -1 -4
# X  0 -1 -1 -1 -2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -2  0  0 -2 -1 -1 -1 -1 -1 -4
# * -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4 -4  1 """
#
#
# class AminoAcidNotFoundError(KeyError):
#     """
#     To deal with non amino acid characters
#     """
#
#
# def _get_matrix_tuple_dict(matrix_str: str) -> dict:
#     """
#     Receives a similarity matrix (e.g. PAM70 or BLOSUM62) as a string
#     Returns a dict with tuples as keys
#     """
#     matrix_lines = [line.rstrip() for line in matrix_str.split("\n")
#                     if line[0] != "#"]
#     header = matrix_lines[0].split()
#
#     matrix = {}
#     for row, line in enumerate(matrix_lines[1:]):  # skip header row
#         elements = line.split()
#         for col, element in enumerate(elements[1:]):  # skip col header
#             matrix[(header[row], header[col])] = int(element)
#
#     return matrix
#
#
# def matrix_score(sequence1: str, sequence2: str,
#                  matrix_str: str = BLOSUM62) -> int:
#     """
#     Receives two proteins sequences and a matrix table
#     Returns the score of two proteins according to the supplied matrix table
#     """
#     matrix = _get_matrix_tuple_dict(matrix_str)
#     try:
#         score = sum(
#             [matrix[AA_tuple] for AA_tuple in
#              zip(sequence1.upper(), sequence2.upper())]
#         )
#     except KeyError as err:
#         raise AminoAcidNotFoundError(
#             f"Scoring matrix does not support scoring for: {err}"
#         )
#
#     return score
#
#
# def closest_match(
#     reference_seq: str, query_seq: List[str], matrix_str: str = BLOSUM62
# ) -> Union[str, List, None]:
#     """
#     Receives a reference sequence, a list of query sequences and a matrix table
#     Returns the closest matching sequence(s) or None
#     """
#
#     if len(query_seq) > 0:
#         # Calculate scores
#         scores = []
#         for seq in query_seq:
#             score = matrix_score(reference_seq, seq, matrix_str)
#             scores.append((score, seq))
#
#         scores_sorted = sorted(scores, reverse=True)
#
#         best_score, best_seq = scores_sorted[0]
#         best_sequences = [best_seq]
#
#         # Check the next hits and add in if they are ties
#         for score, seq in scores_sorted[1:]:
#             if score < best_score:
#                 break
#             best_sequences.append(seq)
#
#         if len(best_sequences) == 1:
#             # Returns single sequence string
#             return best_sequences[0]
#
#         # Return list of ties
#         return best_sequences
#
#     # No sequence supplied, so cannot choose best
#     else:
#         return None

#
# import pytest
#
# # write a function to put a string into a list of tuples
#
# # write a test for this function
#
# def parse_bowling_score_str(scores_str:str)->list[tuple]:
#     new_str = scores_str.replace("-",'0')
#     results = [tuple(new_str[i:i+2]) for i in range(0, len(new_str), 2) ]
#     if len(results[-1])==1:
#         results[-2]= results[-2] + results[-1]
#         results.pop()
#     return results

#
#
# @pytest.mark.parametrize(
#     "score_str, expected",
#     [
#         ('X X X X X X X X X XXX',[('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', 'X', 'X')]),
#         ('1-1-1-1-1-1-1-1-1-1-',
#          [('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'),
#           ('1', '0'), ('1', '0')]),
#     ]
# )
# def test_parse_bowling_score(score_str, expected):
#     assert parse_bowling_score_str(score_str)==expected

#
# from dataclasses import dataclass, field
#
# @dataclass
# class BowlingScore:
#     score_str:str
#     frame_scores:list[tuple]=field(init=False)
#
#     def __post_init__(self):
#         self.frame_scores = parse_bowling_score_str(self.score_str)
#
# #
# # @pytest.mark.parametrize(
# #     "score_str, score_list",
# #     [
# #         ('X X X X X X X X X XXX',
# #          [('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '),
# #           ('X', ' '), ('X', 'X', 'X')]),
# #         ('1-1-1-1-1-1-1-1-1-1-',
# #          [('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'),
# #           ('1', '0'), ('1', '0')]),
# #     ]
# # )
# # def test_BowlingScoreClass(score_str, score_list):
# #     b =  BowlingScore(score_str)
# #     assert b.frame_scores == score_list
#
#
# # write a function that would calculate the score of the next roll
# def get_next_roll_score(current_node:int, frame_scores:list[tuple]):
#     # node index starts with 0
#     # current_node =5
#     # frame_scores =      [('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'), ('1', '0'),
#     #        ('1', '0'), ('1', '0')]
#     next_tuple = frame_scores[current_node + 1]
#     if next_tuple[0] == 'X':
#         return 10
#     return int(next_tuple[0])
#
#
# # write test for it
# @pytest.mark.parametrize(
#     "current_node,score_str,expected_score",
#     [
#         (1, 'X X X X X X X X X XXX', 10 ),
#         (8, 'X X X X X X X X X XXX', 10 ),
#         (4, '8/9-X X 6/4/X 8-X XXX', 4),
#         (1, 'X -/X 5-8/9-X 811-4/X', 10 ),
#         (8, 'X 7/9-X -88/-6X X 681', 6 ),
#     ]
# )
# def test_get_next_roll_score(current_node:int, score_str:str, expected_score ):
#     b = BowlingScore(score_str)
#     assert get_next_roll_score(current_node, b.frame_scores) == expected_score
#
#
# # write a function to get the next 2 rolls.
#
#
# # write a function that would calculate the score of the next roll
# def get_next_2_roll_score(current_node:int, frame_scores:list[tuple]):
#     #node index starts with 0
#     # current_node =5
#     # frame_scores =    [('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '), ('X', ' '),
#     #        ('X', ' '), ('X', 'X', 'X')]
#     next_tuple = frame_scores[current_node + 1]
#     if current_node <= 7:
#         if next_tuple[0] == 'X':
#             return 10 + get_next_roll_score((current_node + 1), frame_scores)
#         elif '/' in next_tuple:
#             return 10
#         return int(next_tuple[0])+int(next_tuple[1])
#     elif current_node == 8:
#         if next_tuple[0]=='X' and next_tuple[1]=='X':
#             return 20
#         elif next_tuple[0]=='X':
#             return 10 + int(next_tuple[1])
#         elif next_tuple[1]=='/':
#             return 10
#         else:
#             return int(next_tuple[0]) + int(next_tuple[1])
#     else:
#         raise ValueError("Node index too big!")
# # write test for it
# @pytest.mark.parametrize(
#     "current_node,score_str,expected_score",
#     [
#         (2, 'X X X X X X X X X XXX', 20 ),
#         (7, 'X X X X X X X X X XXX', 20 ),
#         (3, '8/9-X X 6/4/X 8-X XXX', 10),
#         (2, 'X -/X 5-8/9-X 811-4/X', 5 ),
#         (7, 'X 7/9-X -88/-6X X 62', 16 ),
#         (8, 'X 7/9-X -88/-6X X 6/1', 10),
#         (8, 'X 7/9-X -88/-6X X X81', 18),
#         (8, 'X 7/9-X -88/-6X X 26', 8),
#
#     ]
# )
# def test_get_next_2_roll_score(current_node:int, score_str:str, expected_score ):
#     b = BowlingScore(score_str)
#     assert get_next_2_roll_score(current_node, b.frame_scores) == expected_score
#
#
# # write a function that would calculate the score of the next roll
# def calculate_reg_frame_score(current_node:int, frame_scores:list[tuple]):
#     #node index starts with 0
#     # tup = ('X', ' '),
#     tup = frame_scores[current_node]
#     if 'X' in tup:
#         return 10 + get_next_2_roll_score(current_node,frame_scores)
#     elif '/' in tup:
#         return 10 + get_next_roll_score(current_node, frame_scores)
#     else:
#         return int(tup[0]) + int(tup[1])
#
#
# # write test for it
# @pytest.mark.parametrize(
#     "current_node,score_str,expected_score",
#     [
#         (2, 'X X X X X X X X X XXX', 30 ),
#         (7, 'X X X X X X X X X XXX', 30 ),
#         (0, '8/9-X X 6/4/X 8-X XXX', 19),
#         (1, 'X -/X 5-8/9-X 811-4/X', 20 ),
#         (2, 'X 7/9-X -88/-6X X 62', 9 ),
#         (3, 'X 7/9-X -88/-6X X 6/1', 18),
#         (8, 'X 7/9-X -88/-6X X X81', 28),
#         (8, 'X 7/9-X -88/-6X X 26', 18),
#     ]
# )
# def test_cal_reg_score(current_node:int, score_str:str, expected_score ):
#     b = BowlingScore(score_str)
#     assert calculate_reg_frame_score(current_node, b.frame_scores) == expected_score
#
#
# # one more function on last frame score:
#
# # write a function that would calculate the score of the next roll
# def calculate_last_frame_score(tup):
#     if len(tup)==2:
#        return int(tup[0]) + int(tup[1])
#
#     if tup == ('X','X','X'):
#         return 30
#     elif tup[0] == 'X' and tup[1] == 'X' :
#         return 20 + int(tup[2])
#     elif tup[0] == 'X' and  '/' in tup:
#         return 20
#     elif tup[0] == 'X':
#         return 10 + int(tup[1]) + int(tup[2])
#     elif tup[1] == '/' and tup[2] == 'X':
#         return 20
#     elif tup[1] == '/':
#         return 10 + int(tup[2])
#     else:
#         raise ValueError("Unknown val")
#
#
# # write test for it
# @pytest.mark.parametrize(
#     "score_str,expected_score",
#     [
#         ('X X X X X X X X X XXX', 30 ),
#         ('X -/X 5-8/9-X 811-4/X', 20 ),
#         ('X 7/9-X -88/-6X X 62', 8 ),
#         ('X 7/9-X -88/-6X X 6/1', 11),
#         ('X 7/9-X -88/-6X X X81', 19),
#         ('X 7/9-X -88/-6X X 26', 8),
#     ]
# )
# def test_cal_last_frame_score(score_str:str, expected_score ):
#     b = BowlingScore(score_str)
#     assert calculate_last_frame_score(b.frame_scores[9]) == expected_score
#
# def calculate_score(frames: str) -> int:
#     """Calculates a total 10-pin bowling score from a string of frame data."""
#     #frames =  'X 9/8/7/6/5/4/3/2/X1/'
#     b = BowlingScore(frames)
#     scores = [calculate_reg_frame_score(i,b.frame_scores) for i in range(9)]
#     final_score = sum(scores) + calculate_last_frame_score(b.frame_scores[9])
#     #print(final_score)
#     return final_score
#
# Pybite solution:
# def calculate_score(frames: str) -> int:
#     """Calculates a total 10-pin bowling score from a string of frame data."""
#     throws, pins = [], []
#     last = 0
#
#     for ball in (frame for frame in frames if frame.strip()):
#         throws.append(ball)
#         # convert ball into numeric value for scoring
#         if ball == '-':
#             pins.append(last := 0)
#         elif ball == 'X':
#             pins.append(10)
#         elif ball == '/':
#             pins.append(10 - last)
#         else:
#             pins.append(last := int(ball))
#
#     total, frame_no = 0, 0.0
#     for i in range(len(pins)):
#         total += pins[i]
#         frame_no += 1.0 if pins[i] == 10 else 0.5
#         if throws[i] == 'X':  # add bonus for strikes
#             total += pins[i + 1] + pins[i + 2]
#             if frame_no >= 10.0:  # if tenth frame stop
#                 break
#         elif throws[i] == '/':  # add bonus for spares
#             total += pins[i + 1]
#             if frame_no >= 10.0:  # if tenth frame stop
#                 break
#
#     return total
#
# # Much simpler solution!!!!
# # The idea is to do it to 2 steps:
# # first transform frames to throws
# # sum the throws
#
# def calculate_score(frames: str) -> int:
#     """Calculates a total 10-pin bowling score from a string of frame data."""
#     throw = []
#     for frame in frames:
#         if frame == "X":
#             throw.append(10)
#         elif frame in "123456789":
#             throw.append(int(frame))
#         elif frame == "-":
#             throw.append(0)
#         elif frame == "/":
#             throw.append(10 - throw[-1])
#     tot = 0
#     for round in range(10):
#         score = throw.pop(0)
#         if score == 10:  # Strike
#             tot = tot + 10 + throw[0] + throw[1]
#             continue
#         score += throw.pop(0)
#         if score == 10:  # Spare
#             tot = tot + 10 + throw[0]
#         else:
#             tot += score
#
#     return tot
#
# from typing import Dict, Any
# def rename_keys(data: Dict[Any, Any]) -> Dict[Any, Any]:
#     my_copy = {}
#     for key, val in data.items():
#         if type(key)==str:
#             new_key = key.replace('@','')
#         else:
#             new_key = key
#         if type(val)==list:
#             new_list = []
#             for element in val:
#                 new_element = rename_keys(element)
#                 new_list.append(new_element)
#             my_copy[new_key] = new_list
#         elif type(val)==dict:
#             my_copy[new_key] = rename_keys(val)
#         else:
#             my_copy[new_key] = val
#     return my_copy
#
# ## pybite solution
# from copy import deepcopy
# from typing import Dict, Any
#
#
# def rename_keys(data: Dict[Any, Any]) -> Dict[Any, Any]:
#
#     def _renamer(data):
#         for key, value in list(data.items()):
#             data[key.lstrip('@') if isinstance(key, str) else key] = data.pop(key)
#             if isinstance(value, dict):
#                 _renamer(value)
#             if isinstance(value, list):
#                 [_renamer(v) for v in value]
#
#     new_data = deepcopy(data)
#     _renamer(new_data)
#     return new_data
#
# # Another pybite solution:
#
# def rename_keys(data: Dict[Any, Any]) -> Dict[Any, Any]:
#     res = dict()
#
#     for k,v in data.items():
#         if isinstance(k, str) and k.startswith('@'):
#             k = k[1:]
#         if isinstance(v, dict):
#             v = rename_keys(v)
#         elif isinstance(v, list):
#             lst = [rename_keys(d) for d in v]
#             v = lst
#         res[k] = v
#     return res

import calendar
from datetime import date, timedelta
import math

ERROR_MSG = (
    "Unambiguous value passed, please specify either start_month or show_workdays"
)
FEDERAL_HOLIDAYS = (
    date(2020, 9, 7),
    date(2020, 10, 12),
    date(2020, 11, 11),
    date(2020, 11, 26),
    date(2020, 12, 25),
)
FEDERAL_HOLIDAYS_SET = set(FEDERAL_HOLIDAYS)
WFH = (calendar.TUESDAY, calendar.WEDNESDAY)
WEEKENDS = (calendar.SATURDAY, calendar.SUNDAY)
AT_HOME = WFH + WEEKENDS

CAL = calendar.Calendar()

def days_of_a_year(year:int, start_month:int):
    return [(date(yr, mon, day), calendar.Day(wkday))
            for month in range(start_month, 13)
            for yr, mon, day, wkday in CAL.itermonthdays4(year, month)
            # Filter out padding days from Dec 2025, Jan 2027, or adjacent months
            if yr == year and mon == month]

def is_federal_holiday(day:date):
    return day in FEDERAL_HOLIDAYS


def friday_in_holiday_range(i, days):
    dates = [d[0] for d in days[i:i+4]]
    return not FEDERAL_HOLIDAYS_SET.isdisjoint(dates)

def monday_in_holiday_range(i, days):
    dates = [d[0] for d in days[i-3:i+1]]
    return not FEDERAL_HOLIDAYS_SET.isdisjoint(dates)


def print_work_day(work_day_list):
    num_days = len(work_day_list)
    print(f"Remaining Work Days: {num_days*8} ({num_days} days)")
    for day in work_day_list:
        print(f"{day[0].strftime("%Y-%m-%d")}")

def print_weekend_report(four_day_wkend_list, paid_time_off,):
    num_wks = len(four_day_wkend_list)
    pto_balance = paid_time_off - (16 * num_wks)
    pto_days = round(paid_time_off / 8)
    pto_short_days = round(-1 * pto_balance / 8)
    print(f"{num_wks} Four-Day Weekends")
    print("========================")
    print(f"PTO: {paid_time_off} ({pto_days} days)")
    print(f"BALANCE: {round(pto_balance)} ({abs(pto_short_days)} days)\n")

    break_even_week = math.floor(pto_short_days / 2) + 1

    for i, w in enumerate(four_day_wkend_list, start=1):
        paid_time_off -= 16
        friday: date = w
        monday: date = friday + timedelta(days=3)
        output = f"{friday.strftime("%Y-%m-%d")} - {monday.strftime("%Y-%m-%d")}"
        if i== break_even_week:
            output += " *"
        print(output)


def four_day_weekends(
    *args, start_month: int = 8,
    paid_time_off: int = 200,
    year: int = 2020,
    show_workdays: bool = False
    ) -> None:
    if args :
        raise ValueError(ERROR_MSG)

    days = list(days_of_a_year(year=year, start_month=start_month))
    workdays =[]
    weekends=[]

    for i, day in enumerate(days):
        date_obj = day[0]
        day_of_week = day[1]

        if day_of_week == calendar.MONDAY:
            dates = [d[0] for d in days[i - 3:i + 1]]
            if len(dates) < 4:
                workdays.append(day)

            if monday_in_holiday_range(i, days) and not is_federal_holiday(date_obj):
                workdays.append(day)

        if day_of_week == calendar.THURSDAY:
            if not is_federal_holiday(date_obj):
                workdays.append(day)

        if day_of_week == calendar.FRIDAY:
            if not friday_in_holiday_range(i,days):
                weekends.append(day)

            if friday_in_holiday_range(i,days) and not is_federal_holiday(date_obj):
                workdays.append(day)


    weekend_list = [w[0] for w in weekends]
    if show_workdays:
        print_work_day(workdays)
    else:
        print_weekend_report(weekend_list, paid_time_off)


if __name__ == "__main__":
    four_day_weekends(paid_time_off=160)
    #four_day_weekends(paid_time_off=160)
    #four_day_weekends(show_workdays=True)

# pybite solution:
import calendar
from dataclasses import dataclass
from datetime import date
from math import ceil
from typing import Iterable, List, Optional

ERROR_MSG = (
    "Unambiguous value passed, please specify either start_month or show_workdays"
)
FEDERAL_HOLIDAYS = (
    date(2020, 9, 7),
    date(2020, 10, 12),
    date(2020, 11, 11),
    date(2020, 11, 26),
    date(2020, 12, 25),
)
WFH = (calendar.TUESDAY, calendar.WEDNESDAY)
WEEKENDS = (calendar.SATURDAY, calendar.SUNDAY)
AT_HOME = WFH + WEEKENDS


@dataclass
class PTO:
    start_month: int
    pto: int
    year: int = date.today().year
    home: Iterable[int] = AT_HOME
    holidays: Iterable[date] = FEDERAL_HOLIDAYS

    def __post_init__(self) -> None:
        """Initialiazes necessary variables"""
        self.long_weekends: List[List[Optional[date]]] = []
        self.work_days: List[date] = []
        self.cal = calendar.Calendar()
        self.overage: int = 0

        self._calculate_days_()

    def __str__(self) -> str:
        """Generates the report

        Returns:
            str: Returns a report that indicates the number of four day weekeds left,
            your current paid time off days and your ending balance if you were to take
            every four day weekend off until the end of the year.
        """
        title = f"{self.count} Four-Day Weekends"
        desc = f"{title:^24}\n"
        desc += f"{'=' * 24}\n"
        desc += f"    PTO: {self.pto} ({self.days(self.pto)} days)\n"
        desc += f"BALANCE: {self.balance} ({self.days(self.balance)} days)\n\n"
        for i, weekend in enumerate(self.long_weekends, 1):
            start, end = weekend
            marker = ""
            if self.event_horizon is not None:
                if i == self.event_horizon:
                    marker = " *"
            desc += f"{start} - {end}{marker}\n"
        return desc.rstrip()

    def _calculate_days_(self) -> None:
        """Determines four day weekends

        It ignores weekends, holidays, and any days designated as work from home days.
        """
        weekend_start = False
        weekend: List[Optional[date]] = [None, None]

        for month in range(self.start_month, 13):
            for day in self.cal.itermonthdates(self.year, month):
                if day.month == month:
                    day_of_week = calendar.weekday(day.year, day.month, day.day)
                    if day not in self.holidays and day_of_week not in self.home:
                        if day_of_week == calendar.FRIDAY:
                            weekend_start = True
                            weekend[0] = day
                        elif day_of_week == calendar.MONDAY and weekend[0] is not None:
                            weekend_start = False
                            weekend[1] = day
                        else:
                            self.work_days.append(day)

                        if all(weekend):
                            self.long_weekends.append(weekend)
                            weekend = [None, None]
                    else:
                        if day_of_week == calendar.MONDAY:
                            if weekend_start and weekend[0] is not None:
                                self.work_days.append(weekend[0])
                                weekend = [None, None]
                                weekend_start = False

    @property
    def count(self) -> int:
        """Calculates the number of four day weekends left until the end of the year

        Returns:
            int: Number of four day weekends left
        """
        return len(self.long_weekends)

    @property
    def balance(self) -> int:
        """Calculates the amount of PTO hours left

        This balance is what you would have left if you were to take every single four
        day weekend left until the end of the year.

        Returns:
            int: PTO hours left
        """
        return self.pto - (self.count * 16)

    @property
    def event_horizon(self) -> Optional[int]:
        """Calculates the number of weeks left before starting to lose days

        Returns:
            int: Number of weeks left
        """
        odd = False
        if self.balance < 0:
            days = self.days(self.balance)
            if self.pto % 2 != 0:
                odd = True
            else:
                days += 1
            self.overage = ceil(days / 2)
            return self.overage - 1 if odd else self.overage
        return None

    @property
    def wd_count(self) -> int:
        """Calculates the number of working days left until end of year

        Returns:
            int: Number of work days left
        """
        return len(self.work_days)

    @staticmethod
    def days(hours: int) -> int:
        """Converts hours into days

        Args:
            hours (int): Hours to convert to days

        Returns:
            int: Number of days where 8 hours is 1 day
        """
        return int(abs(hours) / 8)

    @staticmethod
    def hours(days: int) -> int:
        """Converts days into hours

        Args:
            days (int): Days to convert into hours

        Returns:
            int: Number of hours where 1 day is 8 hours
        """
        return days * 8


def four_day_weekends(
    *args,
    start_month: int = 8,
    paid_time_off: int = 200,
    year: int = 2020,
    show_workdays: bool = False,
) -> None:
    """Generates four day weekend report

    The four day weekeds are calculated from the start_month through the end of the year
    along with the number of work days for the same time period. The reports takes into
    account any holidays that might fall within that time period and days designated as
    working from home (WFH).

    If show_workdays is set to True, a report with the work days is generated instead of
    the four day weekend dates.

    Args:
        start_month (int, optional): Month to start. Defaults to 8.
        paid_time_off (int, optional): Paid vacation days
        year (int, optional): Year to calculate, defaults to current year
        show_workdays (bool, optional): Enables work day report. Defaults to False.

    Raises:
        ValueError: ERROR_MSG
    """
    if args:
        raise ValueError(ERROR_MSG)

    p = PTO(start_month, paid_time_off, year)

    if show_workdays:
        print(f"Remaining Work Days: {p.hours(p.wd_count)} ({p.wd_count} days)")
        for wd in p.work_days:
            print(wd)
    else:
        print(p)


if __name__ == "__main__":
    four_day_weekends()
