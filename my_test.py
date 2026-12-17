# from wc import sandwich
#
# SANDWICH_BACON = """=== Upper bread slice ===
# bacon / lettuce / tomato
# === Lower bread slice ===
# """
# SANDWICH_EGG = """=== Upper bread slice ===
# fried egg / tomato / cucumber
# === Lower bread slice ===
# """
#
#
# @sandwich
# def add_ingredients(ingredients):
#     print(' / '.join(ingredients))
#
#
# def test_bacon_sandwich(capfd):
#     ingredients = ['bacon', 'lettuce', 'tomato']
#     add_ingredients(ingredients)
#     actual = capfd.readouterr()[0]
#     assert actual == SANDWICH_BACON
#
#
# def test_fried_egg_sandwich(capfd):
#     ingredients = ['fried egg', 'tomato', 'cucumber']
#     add_ingredients(ingredients)
#     actual = capfd.readouterr()[0]
#     assert actual == SANDWICH_EGG
#
# import pytest
#
# from wc import convert_pybites_chars
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ("Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do",
#      "LorEm IPSum dolor SIT amET, conSEcTETur adIPIScIng ElIT, SEd do"),
#     ("Vestibulum morbi blandit cursus risus at ultrices",
#      "VESTIBulum morBI BlandIT curSuS rISuS aT ulTrIcES"),
#     ("Aliquet nibh praesent tristique magna sit amet purus gravida quis",
#      "AlIquET nIBh PraESEnT TrISTIquE magna SIT amET PuruS gravIda quIS"),
#     ("Fames ac turpis egestas maecenas pharetra",
#      "FamES ac TurPIS EgESTaS maEcEnaS PharETra"),
#     ("Vitae purus faucibus ornare suspendisse sed nisi lacus",
#      "VITaE PuruS faucIBuS ornarE SuSPEndISSE SEd nISI lacuS"),
#     ("Pharetra massa massa ultricies mi quis",
#      "pharETra maSSa maSSa ulTrIcIES mI quIS"),
#     ("Senectus et netus et malesuada fames",
#      "sEnEcTuS ET nETuS ET malESuada famES"),
#     ("Arcu non sodales neque sodales ut etiam sit",
#      "Arcu non SodalES nEquE SodalES uT ETIam SIT"),
#     ("Natoque penatibus et magnis dis parturient montes nascetur",
#      "NaToquE PEnaTIBuS ET magnIS dIS ParTurIEnT monTES naScETur"),
#     ("Urna cursus eget nunc scelerisque viverra mauris in aliquam",
#      "Urna curSuS EgET nunc ScElErISquE vIvErra maurIS In alIquam"),
#     ("Vestibulum mattis ullamcorper velit sed ullamcorper morbi tincidunt",
#      "VESTIBulum maTTIS ullamcorPEr vElIT SEd ullamcorPEr morBI TIncIdunT"),
#     ("Tempus urna et pharetra pharetra",
#      "tEmPuS urna ET PharETra PharETra"),
#     ("Ullamcorper a lacus vestibulum sed",
#      "UllamcorPEr a lacuS vESTIBulum SEd"),
#     ("Cursus risus at ultrices mi",
#      "CurSuS rISuS aT ulTrIcES mI"),
#     ("Egestas congue quisque egestas diam in arcu",
#      "egESTaS conguE quISquE EgESTaS dIam In arcu"),
#     ("Sit amet tellus cras adipiscing enim eu",
#      "sIT amET TElluS craS adIPIScIng EnIm Eu"),
#     ("Imperdiet sed euismod nisi porta lorem mollis aliquam",
#      "imPErdIET SEd EuISmod nISI PorTa lorEm mollIS alIquam"),
#     ("Adipiscing tristique risus nec feugiat in fermentum posuere urna",
#      "AdIPIScIng TrISTIquE rISuS nEc fEugIaT In fErmEnTum PoSuErE urna"),
#     ("Et magnis dis parturient montes",
#      "eT magnIS dIS ParTurIEnT monTES"),
#     ("Elementum curabitur vitae nunc sed velit dignissim sodales ut.",
#      "elEmEnTum curaBITur vITaE nunc SEd vElIT dIgnISSIm SodalES uT."),
# ])
# def test_convert_pybites_chars(arg, expected):
#     assert convert_pybites_chars(arg) == expected
#
# import pytest
#
# from wc import get_emoji_indices
#
#
# @pytest.mark.parametrize("emojis, expected", [
#     ('We 💜 Python 🐍', [3, 12]),
#     ('We are so happy 😊😍 seeing you all coding', [16, 17]),
#     ('😂 ROFL that is funny 😂', [0, 21]),
#     ('No way 😭, that is not cool 🤔', [7, 27]),
#     ('Great job 👌 hitting that Ninja 💪 belt', [10, 31]),
#     ('Good luck with your 100 days of code 💯', [37]),
#     ('Our 🥋 ninjas are on fire 🔥', [4, 25]),
#     ('Happy Valentine 💕, buy some gifts 🎁', [16, 34]),
#     ('pytest is so cool 😎, after grasping it 🤯', [18, 39]),
#     ('Books can be boring 😴, better to code 💪❗', [20, 38, 39]),
# ])
# def test_get_emoji_indices(emojis, expected):
#     assert get_emoji_indices(emojis) == expected
#
# import pytest
# from wc import fib

# write one or more pytest functions below, they need to start with test_
# def add(x,y):
#     return x+y
#
# def test_add():
#     output = add(2,3)
#     assert output == 5

#
# @pytest.mark.parametrize("test_input,expect",
#                          [ (0, 0), (1, 1), (2, 1), (3, 2), (4, 3), (5, 5), (6, 8), (7, 13),
#                           (8, 21), (9, 34) ,(10,55),(-1,pytest.raises(ValueError)) ])
# def test_fib(test_input: int, expect):
#     if test_input < 0:
#         with pytest.raises(ValueError):
#             output = fib(test_input)
#     else:
#         output = fib(test_input)
#         assert output == expect

#(-1,pytest.raises(ValueError)),
#
# import pytest
#
# from wc import list_to_decimal
#
#
# @pytest.mark.parametrize("test_input,expect",[([6,2, True],pytest.raises(TypeError) )])
# def test_type_error(test_input, expect):
#     with pytest.raises(TypeError):
#         list_to_decimal(test_input)
#
#
#
# def test_type_error_simple():
#     with pytest.raises(TypeError):
#         list_to_decimal([6,2, True])
#
#
# @pytest.mark.parametrize("test_input,expect",[([-3, 12],pytest.raises(ValueError) )])
# def test_value_errror(test_input, expect):
#     with pytest.raises(ValueError):
#         list_to_decimal(test_input)
#
# @pytest.mark.parametrize("test_input,expect",
#                           [ ([0, 4, 2, 8], 428),
#                             ([1,2], 12),
#                             ([3], 3),
#                             ])
# def test_zero_ten_range(test_input, expect):
#     assert list_to_decimal(test_input) == expect
#
# import pytest
#
# from wc import print_workout_days
#
# @pytest.mark.parametrize("test_input,expect",[('upper body #1','Mon'),
#                                                ('shoulder','No matching workout'),
#                                               ('lower body #1','Tue')])
# def test_print_workout_days(test_input,expect,capsys):
#     print_workout_days(test_input)
#     captured = capsys.readouterr()
#     assert captured.out.strip() ==expect
#
# import string
#
# import pandas as pd
#
# import wc as se
#
#
# def test_basic_series():
#     ser = se.basic_series()
#     assert isinstance(ser, pd.Series)
#     assert ser.name == "Fred"
#     assert ser.dtype == "int64"
#     assert all(n in [1, 2, 3, 4, 5] for n in ser.values)
#     assert len(ser.values) == 5
#
#
# def test_floats_series():
#     ser = se.float_series()
#     assert isinstance(ser, pd.Series)
#     assert ser.dtype == "float64"
#     assert len(ser) == 1001
#     assert ser.sum() == 500.5
#
#
# def test_alpha_index_series():
#     ser = se.alpha_index_series()
#     assert isinstance(ser, pd.Series)
#     assert ser.dtype == "int64"
#     assert len(ser) == 26
#     assert sum(ser.values) == 351
#     assert all(c in string.ascii_lowercase for c in ser.index)
#
#
# def test_object_values_series():
#     ser = se.object_values_series()
#     assert isinstance(ser, pd.Series)
#     assert len(ser) == 26
#     assert all(c in string.ascii_uppercase for c in ser.values)
#     assert ser[101] == "A"
#     assert ser[126] == "Z"

# import inspect
# import string
#
# import pytest
# import numpy as np
# import pandas as pd
#
# import wc as se
#
#
# @pytest.fixture()
# def float_series():
#     """Returns a pandas Series containing floats"""
#     return pd.Series([float(n) / 1000 for n in range(0, 1001)])
#
#
# @pytest.fixture()
# def alpha_series():
#     """Returns a pandas Series containing floats"""
#     dictionary = dict(zip(string.ascii_lowercase, range(1, 27)))
#     return pd.Series(dictionary)
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (0, 0.000), (500, 0.500), (1000, 1.000)
# ])
# def test_return_at_index(float_series, arg, expected):
#     assert se.return_at_index(float_series, arg) == expected
#
#
# def test_return_at_index_raise_exception(float_series):
#     with pytest.raises(KeyError):
#         float_series[1111]
#
#
# def test_get_slice(float_series):
#     slce = se.get_slice(float_series, 20, 25)
#     assert isinstance(slce, pd.core.series.Series)
#     assert len(slce) == 5
#     assert slce[24] == 0.024
#
#
# def test_get_slice_inclusive(float_series):
#     slce = se.get_slice_inclusive(float_series, 20, 25)
#     assert isinstance(slce, pd.core.series.Series)
#     assert len(slce) == 6
#     assert slce[25] == 0.025
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (0, 0.000), (5, 0.005), (9, 0.009)
# ])
# def test_return_head(float_series, arg, expected):
#     assert se.return_head(float_series, 10)[arg] == expected
#     assert ".head" in inspect.getsource(se.return_head)
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (991, 0.991), (995, 0.995), (1000, 1.000)
# ])
# def test_return_tail(float_series, arg, expected):
#     assert se.return_tail(float_series, 10)[arg] == expected
#     assert ".tail" in inspect.getsource(se.return_tail)
#
#
# def test_get_index(alpha_series):
#     idx = se.get_index(alpha_series)
#     assert isinstance(idx, pd.core.indexes.base.Index)
#     assert len(idx) == 26
#     assert all(c in string.ascii_lowercase for c in idx.values)
#     assert ".index" in inspect.getsource(se.get_index)
#
#
# def test_get_values(alpha_series):
#     vals = se.get_values(alpha_series)
#     assert isinstance(vals, np.ndarray)
#     assert len(vals) == 26
#     assert all(c in range(1, 27) for c in vals)
#
#
# def test_all_even_indexes_returned(float_series):
#     ser = se.get_every_second_indexes(float_series, True)
#     assert all(n % 2 == 0 for n in ser.index)
#     assert round(sum(ser), 1) == 250.5
#
#
# def test_all_odd_indexes_returned(float_series):
#     ser = se.get_every_second_indexes(float_series, False)
#     assert all(n % 2 == 1 for n in ser.index)
#     assert round(sum(ser), 1) == 250.0
#

#
# import pytest
#
# from wc import sum_numbers
#
#
# @pytest.mark.parametrize("arg, ret, hundreds_value", [
#     ([], 0, -1),
#     ([1, 2, 3], 6, -1),
#     ([40, 50, 60], 150, 0),
#     ([140, 50, 60], 250, 2),
#     ([140, 150, 160], 450, 6),
#     ([1140, 150, 160], 1450, 20),
# ])
# def test_sum_numbers(arg, ret, hundreds_value):
#     assert sum_numbers(arg) == ret
#     from wc import num_hundreds
#     assert num_hundreds == hundreds_value

#
# import pytest
#
# from wc import get_users
#
#
# pw1 = """
# root:x:0:0:root:/root:/bin/bash
# daemon:x:1:1:daemon:/usr/sbin:/bin/sh
# bin:x:2:2:bin:/bin:/bin/sh
# sys:x:3:3:sys:/dev:/bin/sh
# sync:x:4:65534:sync:/bin:/bin/sync
# games:x:5:60:games:/usr/games:/bin/sh
# man:x:6:12:man:/var/cache/man:/bin/sh
# lp:x:7:7:lp:/var/spool/lpd:/bin/sh
# """
# pw2 = """
# mail:x:8:8:mail:/var/mail:/bin/sh
# news:x:9:9:news:/var/spool/news:/bin/sh
# uucp:x:10:10:uucp:/var/spool/uucp:/bin/sh
# proxy:x:13:13:proxy:/bin:/bin/sh
# www-data:x:33:33:www-data:/var/www:/bin/sh
# backup:x:34:34:backup:/var/backups:/bin/sh
# list:x:38:38:Mailing List Manager:/var/list:/bin/sh
# """
# pw3 = """
# irc:x:39:39:ircd:/var/run/ircd:/bin/sh
# gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/bin/sh
# nobody:x:65534:65534:nobody:/nonexistent:/bin/sh
# libuuid:x:100:101::/var/lib/libuuid:/bin/sh
# Debian-exim:x:101:103::/var/spool/exim4:/bin/false
# statd:x:102:65534::/var/lib/nfs:/bin/false
# sshd:x:103:65534::/var/run/sshd:/usr/sbin/nologin
# ftp:x:104:65534::/home/ftp:/bin/false
# messagebus:x:105:106::/var/run/dbus:/bin/false
# """
# pw4 = """
# mysql:x:106:107:MySQL Server,,,:/var/lib/mysql:/bin/false
# avar:x:1000:1000::/home/avar:/bin/bash
# chad:x:1001:1001::/home/chad:/bin/bash
# git-svn-mirror:x:1002:1002:Git mirror,,,:/home/git-svn-mirror:/bin/bash
# gerrit2:x:1003:1003:Gerrit User,,,:/home/gerrit2:/bin/bash
# avahi:x:107:108:Avahi mDNS daemon,,,:/var/run/avahi-daemon:/bin/false
# postfix:x:108:112::/var/spool/postfix:/bin/false
# ssh-rsa:x:1004:1004::/home/ssh-rsa:/bin/bash
# artagnon:x:1005:1005:Ramkumar R,,,,Git GSOC:/home/artagnon:/bin/bash
# """
#
#
# @pytest.mark.parametrize("input_, expected", [
#     (pw1, {'root': 'root', 'daemon': 'daemon', 'bin': 'bin',
#            'sys': 'sys', 'sync': 'sync', 'games': 'games',
#            'man': 'man', 'lp': 'lp'}),
#     (pw2, {'mail': 'mail', 'news': 'news', 'uucp': 'uucp',
#            'proxy': 'proxy', 'www-data': 'www-data',
#            'backup': 'backup', 'list': 'Mailing List Manager'}),
#     (pw3, {'irc': 'ircd', 'gnats': 'Gnats Bug-Reporting System (admin)',
#            'nobody': 'nobody', 'libuuid': 'unknown', 'Debian-exim': 'unknown',
#            'statd': 'unknown', 'sshd': 'unknown', 'ftp': 'unknown',
#            'messagebus': 'unknown'}),
#     (pw4, {'mysql': 'MySQL Server', 'avar': 'unknown', 'chad': 'unknown',
#            'git-svn-mirror': 'Git mirror', 'gerrit2': 'Gerrit User',
#            'avahi': 'Avahi mDNS daemon', 'postfix': 'unknown',
#            'ssh-rsa': 'unknown', 'artagnon': 'Ramkumar R Git GSOC'}),
# ])
# def test_users(input_, expected):
#     assert get_users(input_) == expected
#
# """
# Tests for gc_content.py
# Uses various DNA sequences retrieved from NCBI as input
# Compares user function with calculated GC content
# Inputs are modified to check how the function deals with unknown characters
# """
#
# import pytest
# from wc import calculate_gc_content
#
# DNA_SEQUENCES = [
#     (
#         (  # from https://www.ncbi.nlm.nih.gov/nuccore/NC_000913.3
#             "tagtgaaagatattcatttcgaaggccttcagcgtgtcgccgttggtgcggccctcctca"
#             "gtatgccggtgcgcacaggcgacacggttaatgatgaagatatcagtaataccattcgcg"
#             "ctctgtttgctaccggcaactttgaggatgttcgcgtccttcgtgatggtgatacccttc"
#             "tggttcaggtaaaagaacgtccgaccattgccagcattactttctccggtaacaaatcgg"
#             "tgaaagatgacatgctgaagcaaaacctcgaggcttctggtgtgcgtgtgggcgaatccc"
#             "tcgatcgcaccaccattgccgatatcgagaaaggtctggaagacttctactacagcgtcg"
#             "gtaaatatagcgccagcgtaaaagctgtcgtgaccccgctgccgcgcaaccgtgttgacc"
#             "taaaactggtgttccaggaaggtgtgtcagctgaaatccagcaaattaacattgttggta"
#             "accatgctttcaccaccgacgaactgatctctcatttccaactgcgtgacgaagtgccgt"
#             "ggtggaacgtggtaggcgatcgtaaataccagaaacagaaactggcgggcgaccttgaaa"
#             "ccctgcgcagctactatctggatcgcggttatgcccgtttcaacatcgactctacccagg"
#             "tcagtctgacgccagataaaaaaggtatttacgtcacggtgaacatcaccgaaggcgatc"
#             "agtacaagctttctggcgttgaagtgagcggcaaccttgccgggcactccgctgaaattg"
#             "agcagctgactaagatcgagccgggtgagctgtataacggcaccaaagtgaccaagatgg"
#             "aagatgacatcaaaaagcttctcggtcgctatggttatgcctatccgcgcgtacagtcga"
#             "tgcccgaaattaacgatgccgacaaaaccgttaaattacgtgtgaacgttgatgcgggta"
#             "accgtttctacgtgcgtaagatccgttttgaaggtaacgatacctcgaaagatgccgtcc"
#             "tgcgtcgcgaaatgcgtcagatggaaggtgcatggctggggagcgatctggtcgatcagg"
#             "gtaaggagcgtctgaatcgtctgggcttctttgaaactgtcgataccgatacccaacgtg"
#             "ttccgggtagcccggaccaggttgatgtcgtctacaaggtaaaagagcgcaacaccggta"
#             "gcttcaactttggtattggttacggtactgaaagtggcgtgagcttccaggctggtgtgc"
#         ),
#         51.35,
#     ),
#     (
#         (  # from https://www.ncbi.nlm.nih.gov/nuccore/CP010052.1
#             "gttaatatttatgattcctgaaaagaaatcaatcgcaatcatgaaagaactaagcattgg"
#             "aaatacaaagcaaatgctgatgattaatggagttgacgtgaaaaatccattgctgctttt"
#             "tttacatggcgggccgggaacgccgcaaatcggatatgttagacattatcaaaaagagct"
#             "ggaacagtattttacagtagttcattgggatcagagaggatcggggctttcttattctaa"
#             "gcgaatttcgcatcactctatgacaataaatcacttcattaaagatacaatccaagtcac"
#             "tcaatggcttttagctcatttttcaaaatcaaaactttacctagccggtcattcttgggg"
#             "atcaatactggcgcttcatgtgctgcagcagcgtcctgatttattttacacgtattatgg"
#             "aatcagccaggttgttaacccgcaagatgaagaatcaactgcttatcaacatattcgtga"
#             "aatttccgaatcaaaaaaagccagcatattatctttccttacacgtttcattggtgctcc"
#             "gccttggaagcaggatatccagcaccttatctatcggttttgtgttgagctaaccagggg"
#             "aggattcactcaccgtcatcgtcaatctctcgctgtattatttcaaatgcttactggcaa"
#             "tgagtatggagtgcggaacatgcacagcttccttaatggattgcgcttcagtaaaaaaca"
#             "tttaactgatgagttgtaccggtttaatgcttttacatcagttccttctattaaagtacc"
#             "gtgtgttttcatttcagggaaacatgacttaattgttcctgcagaaatatcgaaacagta"
#             "ttatcaagaacttgaggcacctgaaaagcgctggtttcaatttgagaattcagctcacac"
#             "cccgcatattgaggagccatcattattcgcgaacacattaagtcggcatgcacgacacca"
#             "tttatgatagatccttgataaataagaaaaacccctgtataataaaaaaagtgtgcaaat"
#             "catgcatattttaaataagtcttgcaacatgcgcctattttctgtataatggtgtatgtt"
#             "ggtctttgactgcgatgaagtgagaggttgctgacacacccggccgctttgccatggcaa"
#             "ggtgttcaggtttttctcacggagaactgtctaacgtgatgtaggcgaaaaggagggaaa"
#             "ataatggcaaaacaaaaaattcgtattcgtttgaaagcatatgatcatagaatccttgat"
#         ),
#         39.37,
#     ),
#     (
#         (  # from https://www.ncbi.nlm.nih.gov/nuccore/CP010052.1
#             # but all As removed, upper and lower case
#             "gtttttttgttcctggtctcgctctggctgcttgg"
#             "tcgctgctgtgtttgggttgcgtgtccttgctgctttt"
#             "tttctggcgggccgggcgccgctcggttgttgctttcggct"
#             "ggcgtttttcgtgttcttgggtcggggtcggggctttcttttct"
#             "gcgtttcgctcctcttgcttccttcttgtctccgtcc"
#             "tctggcttttgctctttttctcctttcctgccggtcttcttgggg"
#             "tctctggcgcttctgtgctgcgcgcgtcctgtttttttccgttttgg"
#             "tcgccggttgttcccgcgtGGtcctgctttcctttcgtg"
#             "tttccgtcgccgcttttctttccttccgtttcttggtgctcc"
#             "gccttgggcggttccgccctttcttcggttttgtgttggctccgggg"
#             "ggttcctcccgtctcgtctctctcgctgttttttctgcttctggc"
#             "tggttgggtgcggctgccgcttcctttggttgcgcttcgtc"
#             "tttctgtggttgtccggttttgcttttctcgttccttctttgtcc"
#             "gtgtgttttctttcgggCtgcttttgttcctgcgttcgcgt"
#         ),
#         55.88,
#     ),
# ]
#
#
# @pytest.mark.parametrize("dna,gc_content", DNA_SEQUENCES)
# def test_calculate_gc_content(dna, gc_content):
#
#     assert calculate_gc_content(dna) == gc_content
#
#     dna_with_spaces = "".join([base + " " for base in dna])
#     assert calculate_gc_content(dna_with_spaces) == gc_content
#
#     dna_with_special_chars = "".join([base + ".!?/," for base in dna])
#     assert calculate_gc_content(dna_with_special_chars) == gc_content
#
#     dna_line_breaks = "\n" + dna + "\n" + dna + "\n"
#     assert calculate_gc_content(dna_line_breaks) == gc_content
#
#
#
# import pytest
#
# from wc import freq_digit
#
#
# @pytest.mark.parametrize("data, expected", [
#     (2020, 2), (177, 7), (1998, 9),
#     (12345, 1), (994145467, 4),
#     (748791789189717891789, 7)
# ])
# def test_freq_digit(data, expected):
#     assert freq_digit(data) == expected
#
# import pytest
#
# from wc import major_n_minor
#
#
# @pytest.mark.parametrize("data, expected", [
#     ([1, 2, 3, 2, 2, 2, 3], (2, 1)),
#     ([0, 0, 0, 1, 2, 2], (0, 1)),
#     ([9, 8, 7, 8, 8, 9], (8, 7)),
#     ([2, 0, 2, 0, 2, 1], (2, 1)),
#     ([1, 3, 5, 7, 8, 8, 9, 9, 3, 5, 8, 7], (8, 1)),
#     ([9, 0, 5, 7, 8, 8, 9, 0, 5, 9, 9, 5], (9, 7)),
# ])
# def test_frequency(data, expected):
#     assert major_n_minor(data) == expected
#
# import pytest
#
# from wc import is_armstrong
#
#
# @pytest.mark.parametrize('number, expected', [
#     (5, True),  (153, True), (370, True),
#     (371, True),  (4150, False), (2020, False),
#     (9474, True), (1989, False), (11, False),
# ])
# def test_armstrong(number, expected):
#     assert is_armstrong(number) == expected
#
# import datetime
# from random import randint
#
# from freezegun import freeze_time
#
# from wc import tomorrow
#
#
# @freeze_time('2020-07-09')
# def test_no_args():
#     assert tomorrow() == datetime.date(2020, 7, 10)
#
#
# def test_next_day():
#     assert tomorrow(datetime.date(2020, 5, 1)) == datetime.date(2020, 5, 2)
#
#
# def test_next_year():
#     assert tomorrow(datetime.date(2019, 12, 31)) == datetime.date(2020, 1, 1)
#
#
# def test_leap_year():
#     assert tomorrow(datetime.date(2020, 2, 28)) == datetime.date(2020, 2, 29)
#
#
# def test_non_leap_year():
#     assert tomorrow(datetime.date(2021, 2, 28)) == datetime.date(2021, 3, 1)
#
#
# def test_random_date():
#     year, month, day = randint(2000, 2020), randint(1, 12), randint(1, 27)
#     assert tomorrow(datetime.date(year, month, day)) == datetime.date(year, month, day + 1)
#
# from random import sample
#
# import pytest
#
# from wc import minimum_number
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ([], 0),
#                         ([0], 0),
#                         ([1], 1),
#                         ([5], 5),
#                         ([1, 1], 1),
#                         ([7, 1], 17),
#                         ([1, 7], 17),
#                         ([3, 2, 1], 123),
#                         ([1, 9, 5, 9, 1], 159),
#                         ([0, 9, 5, 9], 59),
#                         ([9, 3, 1, 2, 7, 9, 4, 5, 7, 9, 8, 6, 1], 123456789),
#                         ([4, 2], 24),
#                         ([1, 5, 2, 3, 4, 1, 4, 2, 3], 12345),
#                         (sample(range(1, 6), 5), 12345),
#                         (sample(range(0, 6), 6), 12345),
#                          ])
#
# def test_minimum_number(test_input, expected):
#     assert minimum_number(test_input) == expected
#
# from random import choice
#
# import pytest
#
# from wc import round_to_next
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ((0, 5), 0),
#                         ((2, 5), 5),
#                         ((5, 5), 5),
#                         ((42, 5), 45),
#                         ((-6, 10), 0),
#                         ((-6, -10), -10),
#                         ((-10, 10), -10),
#                         ((-10, -10), -10),
#                         ((17, 1), 17),
#                         ((12_345, 42), 12348),
#                         ((15, choice([3, 5, 15])), 15),
#                          ])
# def test_round_to_next(test_input, expected):
#     assert round_to_next(*test_input) == expected
#
# import pytest
#
# from wc import n_digit_numbers
#
#
# @pytest.mark.parametrize('input_list, n, expected', [
#     ([], 1, []),
#     ([1, 2, 3], 1, [1, 2, 3]),
#     ([1, 2, 3], 2, [10, 20, 30]),
#     ([0, 1, 2, 3], 2, [0, 10, 20, 30]),
#     ([8, 9, 10], 2, [80, 90, 10]),
#     ([5.2, 1600, 520, 3600, 13, 55, 4000], 2,
#      [52, 16, 52, 36, 13, 55, 40]),
#     ([-1.1, 2.22, -3.333], 3, [-110, 222, -333]),
#     ([-1.1, 2.22, -3.333, 4444, 55555], 4,
#      [-1100, 2220, -3333, 4444, 5555]),
# ])
# def test_n_digit_numbers(input_list, n, expected):
#     assert n_digit_numbers(input_list, n) == expected
#
#
# def test_invalid_n():
#     with pytest.raises(ValueError):
#         n_digit_numbers([1, 2, 3], 0)
#
# import pytest
#
# from wc import join_lists
# import pytest
#
# from wc import print_names_to_columns
#
#
# @pytest.fixture
# def names():
#     return ["Bob", "Julian", "Tim", "Sara", "Eva", "Ana", "Jake", "Maria"]
#
#
# def test_default(capfd, names):
#     print_names_to_columns(names)
#     actual = capfd.readouterr()[0].strip()
#     expected = (
#         "| Bob       | Julian    \n"
#         "| Tim       | Sara      \n"
#         "| Eva       | Ana       \n"
#         "| Jake      | Maria"
#     )
#     assert actual == expected
#
#
# def test_three_columns(capfd, names):
#     print_names_to_columns(names, cols=3)
#     actual = capfd.readouterr()[0].strip()
#     expected = (
#         "| Bob       | Julian    | Tim       \n"
#         "| Sara      | Eva       | Ana       \n"
#         "| Jake      | Maria"
#     )
#     assert actual == expected
#
#
# def test_four_columns(capfd, names):
#     print_names_to_columns(names, cols=4)
#     actual = capfd.readouterr()[0].strip()
#     expected = (
#         "| Bob       | Julian    | Tim       | Sara      \n"
#         "| Eva       | Ana       | Jake      | Maria"
#     )
#     assert actual == expected
#
# @pytest.mark.parametrize('input_list, sep, expected', [
#                         ([], '&', None),
#                         ([['a']], '|', ['a']),
#                         ([['a', 'b']], '&', ['a', 'b']),
#                         ([['a', 'b'], ['c']], '&', ['a', 'b', '&', 'c']),
#                         ([['a', 'b'], ['c'], ['d', 'e']], '+',
#                          ['a', 'b', '+', 'c', '+', 'd', 'e']),
# ])
# def test_join_lists(input_list, sep, expected):
#     assert join_lists(input_list, sep) == expected
#
# from datetime import date
# import time
# from typing import NamedTuple
#
# from wc import (download_pickle_file,
#                            deserialize,
#                            serialize,
#                            TMP,
#                            MovieRented)
#
#
# class Bite(NamedTuple):
#     title: str
#     number: int
#     level: str
#
#
# def test_deserialize_movie_rented_data():
#     download_pickle_file()
#     expected = [
#         MovieRented('Mad Max Fury Road', 4, date(2020, 12, 1)),
#         MovieRented('Mad Max Fury Road', 4, date(2020, 12, 17)),
#         MovieRented('Die Hard', 4, date(2020, 12, 3)),
#         MovieRented('Tenet', 20, date(2020, 12, 1)),
#         MovieRented('Breach', 7, date(2020, 11, 17)),
#         MovieRented('Spider-Man', 12, date(2020, 12, 28)),
#         MovieRented('Sonic', 10, date(2020, 11, 4))
#     ]
#     actual = deserialize()
#     assert actual == expected
#
#
# def test_serialize_and_deserialize_other_data():
#     data = [
#         Bite('Sum of Numbers', 1, 'Beginner'),
#         Bite('Regex Fun', 2, 'Advanced'),
#     ]
#     pkl_file = TMP / str(int(time.time()))
#     serialize(pkl_file, data=data)
#     actual = deserialize(pkl_file)
#     expected = data
#     assert actual == expected
#
# import pytest
#
# from wc import get_credit_cards
#
# csv1 = b"""
# Zmlyc3RfbmFtZSxsYXN0X25hbWUsY3JlZGl0X2NhcmQKS2VlbGJ5LE1hY0NhZmZlcmt5LD
# YzOTM3MTk0MzMzMjk5MjQKTGlubmVsbCxDbGVtbWV0dCwzNTU1NTg0OTI0MDkzOTU0CkVs
# eXNoYSxNZWlnaGFuLDYzODU3OTU3OTM4OTcxMDYKS2F0YWxpbixFdGhlcnRvbiwzNTg0Mj
# MwMDExNjgwNzAwCkZpbmEsUGFzZWssNTEwMDEzNjYzMTY2NDY4NwpBcmRlbGxhLEJyYXpp
# ZXIsMjAxNzEyNjEzNjUzMzc0CkRvcnRoZWEsS2FycGluc2tpLDMwNTAyNjYxMjUxMTcyCl
# Jhbm5hLER1ZmYsMzU3NjM5MzA1NjQ5MzMxMgpDaW5uYW1vbixLYWFzbWFuLDU0NDIwMjgx
# NTA4MDg1NzAKSmFjbGluLFRvbmdlLDM1NDk4NTIxMDQ3MjQ1MjcK
# """
# csv2 = b"""
# Zmlyc3RfbmFtZSxsYXN0X25hbWUsY3JlZGl0X2NhcmQKTWVsaXNlbmRhLENyb3NmaWVsZC
# wzNTg0MTY2NjgwNjE3MjAzCkxpYW5hLFNlbnRlbiw2NzYyMDgzNDMwNjM3MjU2NwpEZWVy
# ZHJlLE1hdGNoYW0sMzU0ODI2OTgzOTkwNDUzMwpDYXNzZXksQmxleW1hbiwzNzQ2MjI3MD
# Y3OTU3OTUKRG9kaSxMZXlkb24sMzU3NTkwNDg5MzQyMjc5MgpDb25ub3IsQmVybmFyZG90
# dGksMzUyODYwMjY2NDk0NDkxNQpMZXdpc3MsQnJhbnNieSw1MTAwMTM4NTUzNDQ2OTQ1Ck
# p1bmllLFRhbXNldHQsMzU3MDUwNDQwNDkzMzMwNgpDb3JpbGxhLEhvZiwzMDI4NzM1NDg2
# NTcyNApCb2JiaSxGZnJlbmNoLDM1NjYxMTA3Njc2NTcxNTUK
# """
# expected1 = [
#     '6393719433329924', '3555584924093954', '6385795793897106',
#     '3584230011680700', '5100136631664687', '201712613653374',
#     '30502661251172', '3576393056493312', '5442028150808570',
#     '3549852104724527']
# expected2 = [
#     '3584166680617203', '67620834306372567', '3548269839904533',
#     '374622706795795', '3575904893422792', '3528602664944915',
#     '5100138553446945', '3570504404933306', '30287354865724',
#     '3566110767657155'
# ]
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (csv1, expected1), (csv2, expected2)
# ])
# def test_get_credit_cards(arg, expected):
#     assert get_credit_cards(arg) == expected

#
# import pytest
#
# from wc import (
#     Car,
#     is_same_car_color_and_model,
#     is_same_instance_of_car,
# )
#
#
# # `NewList` for tests
# class NewList(list):
#     pass
#
#
# # A bunch of lists to test
# l1 = [["gas", "electro", "hybrid"], "200 PS", "radio"]
# l2 = l1
# l3 = l1.copy()
# l4 = l1[0]
# l5 = [l4, "digital radio"]
# l6 = [l1[0], "digital radio"]
# l7 = NewList(l1)
# l8 = ["unleaded"]
#
# # A bunch of `Car`s
# my_car = Car("Toyota Corolla", "black")
# other_car1 = my_car
# other_car2 = Car("Toyota Corolla", "black")
# other_car3 = Car("Toyota Corolla", "red")
# other_car4 = Car("Porsche Cayenne", "black")
#
#
# # Test staticmethod Car.age
# @pytest.mark.parametrize(
#     "days, expected",
#     [
#         (7, "A week old"),  # week
#         (365, "A year old"),  # year
#         (2, "Neither a week, nor a year old"),  # Other number
#     ],
# )
# def test_car_age(days, expected):
#     assert Car.age(days) == expected
#
#
# # Test staticmethod Car.age
# @pytest.mark.parametrize(
#     "list1, list2, expected",
#     [
#         ([], [], True),  # Empty
#         (l1, l2, True),  # same instance
#         (l1, l1[:], True),  # full copy
#         (l1, l3, True),  # full copy
#         (l5, l6, True),  # Two identical short lists
#         (l5[0], l6[0], True),  # First element of short lists (same instances)
#         (l1, l7, True),  # One list, one NewList, same contents
#         (l1, l8, False),  # Two completely different lists
#     ],
# )
# def test_the_same_configuration(list1, list2, expected):
#     assert Car.has_same_configuration(list1, list2) == expected
#
#
# @pytest.mark.parametrize(
#     "car1, car2, expected",
#     [
#         (my_car, my_car, True),  # Identical cars (same instance)
#         (my_car, other_car1, True),  # Identical cars (same instance)
#         (my_car, other_car2, True),  # Car of the same model and color
#         (other_car2, other_car3, False),  # Completely different cars
#     ],
# )
# def test_is_same_car_color_and_model(car1, car2, expected):
#     assert is_same_car_color_and_model(car1, car2) == expected
#
#
# @pytest.mark.parametrize(
#     "car1, car2, expected",
#     [
#         (my_car, my_car, True),  # Same instance
#         (my_car, other_car1, True),  # Same Car, different instance
#         (other_car1, other_car2, False),  # Completely different cars
#     ],
# )
# def test_is_the_same_instance_of_car(car1, car2, expected):
#     assert is_same_instance_of_car(car1, car2) == expected
#
# from wc import ontrack_reading
#
#
# @pytest.mark.parametrize("args, expected", [
#     ((60, 2, 3), True),
#     ((60, 0, 3), False),
#     ((60, 0.5, 3), True),
#     ((30, 16, 180), True),
#     ((30, 8, 180), False),
#     ((40, 1, 40), False),
#     ((40, 10, 40), True),
#     ((10, 10, 300), True),
#     ((10, 8, 300), False),
#     ((10, 8.2, 300), False),
#     ((10, 8.22, 300), True),
#     ((10, 10, 365), True),
# ])
# def test_ontrack_reading(args, expected):
#     assert ontrack_reading(*args) == expected
#
#
# @freeze_time('2021-07-09')
# def test_without_days_arg_current_date_july():
#     assert ontrack_reading(60, 31) is False
#     assert ontrack_reading(60, 34) is True
#
#
# @freeze_time('2021-12-09')
# def test_without_days_arg_current_date_december():
#     assert ontrack_reading(30, 28) is False
#     assert ontrack_reading(30, 29) is True

# import pytest
#
# from wc import intersection
#
#
# @pytest.mark.parametrize(
#     "inputs,expected",
#     [
#         [({1, 2, 3}, {2, 3, 4}, {3, 4}), {3}],
#         [([1, 2, 3, 1], {1, -1}, {}), {1}],
#         [({1, "2", "3"}, {1, "3"}), {1, "3"}],
#         [
#             # mixing lists/sets/tuples
#             ([1, 2, 3, 4, 5, 1, 2, 3, 2, 3], {0, 10, 5}, ("a", 5)),
#             {
#                 5,
#             },
#         ],
#         [("do you like this bite?", "i hope so"), {"o", "i", "h", "e", "s", " "}],
#     ],
# )
# def test_basic(inputs, expected):
#     results = intersection(*inputs)
#     assert results == expected
#
#
# @pytest.mark.parametrize(
#     "inputs,expected",
#     [
#         [((None, "this is a string")), {" ", "a", "g", "h", "i", "n", "r", "s", "t"}],
#         [
#             # no input
#             (None,),
#             set(),
#         ],
#         [
#             # multiple None inputs
#             (None, {1, 2, 3}, None, list(range(10)), None),
#             {1, 2, 3},
#         ],
#         [([1, 2, 3, 3, 2, 1],), {1, 2, 3}],  # single input
#     ],
# )
# def test_edgecases(inputs, expected):
#     results = intersection(*inputs)
#     assert results == expected
#
# import pytest
#
# from wc import pretty_string
#
#
# @pytest.mark.parametrize(
#     "input_obj, expected_result",
#     [
#         (list(range(10)), "[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]"),
#         (
#             [["A"] * 11, ["A"] * 12],
#             (
#                 "[['A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A'],\n"
#                 " ['A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A',\n"
#                 "  'A']]"
#             ),
#         ),
#         ([1, [2, [3, [4]]]], "[1, [2, [...]]]"),
#         (
#             ["a" * 30] + [["b" * 30]] + [[3.0, [1]]],
#             "['aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',\n"
#             " ['bbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'],\n"
#             " [3.0, [...]]]",
#         ),
#         ({"z": 1, "c": 2, "a": 3}, "{'a': 3, 'c': 2, 'z': 1}"),
#         (
#             {
#                 "font-family": "serif",
#                 "speak": "none",
#                 "font-style": "normal",
#                 "font-weight": "400",
#                 "font-variant": "normal",
#                 "text-transform": "none",
#                 "line-height": "1",
#             },
#             (
#                 "{'font-family': 'serif',\n"
#                 " 'font-style': 'normal',\n"
#                 " 'font-variant': 'normal',\n"
#                 " 'font-weight': '400',\n"
#                 " 'line-height': '1',\n"
#                 " 'speak': 'none',\n"
#                 " 'text-transform': 'none'}"
#             ),
#         ),
#     ],
# )
# def test_pretty_str(input_obj, expected_result):
#     result = pretty_string(input_obj)
#     assert result == expected_result
# import pytest
# from fastapi.testclient import TestClient
#
# from wc import app
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# def test_root_endpoint_with_get(client):
#     resp = client.get("/")
#     assert resp.status_code == 200
#     msg = "Welcome to PyBites' FastAPI Learning Path 🐍 🎉"
#     expected = {"message": msg}
#     assert resp.json() == expected
#
#
# def test_root_endpoint_only_get(client):
#     resp = client.post("/")
#     assert resp.status_code == 405
#     assert resp.json() == {"detail": "Method Not Allowed"}
#
# import pytest
# from pydantic import ValidationError
#
# from wc import Food
#
#
# def test_create_food_object():
#     food = Food(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.3,
#         fibre_grams=0,
#     )
#     assert type(food) == Food
#     assert food.id == 1
#     assert food.name == "egg"
#     assert food.serving_size == "piece"
#     assert food.kcal_per_serving == 78
#     assert food.protein_grams == 6.3
#     assert food.fibre_grams == 0
#
#
# def test_create_food_without_fibre():
#     # no fibre in constructor
#     food = Food(
#         id=1, name="egg", serving_size="piece", kcal_per_serving=78, protein_grams=6.3
#     )
#     # hence it's set to default 0
#     assert food.fibre_grams == 0
#
#
# def test_create_food_required_attrs():
#     with pytest.raises(ValidationError):
#         # missing attrs like serving_size, kcal_per_serving, etc.
#         Food(id=1, name="egg")
#
#
# def test_create_food_wrong_serving_type():
#     with pytest.raises(ValidationError):
#         # note that name=2 is ok with pydantic, it gets casted
#         Food(
#             id=1,
#             name="egg",
#             serving_size="piece",
#             kcal_per_serving="2ab",
#             protein_grams=6.3,
#             fibre_grams=1.2,
#         )
#
#
# def test_create_food_casting_no_exception():
#     # "78" is ok, so is an int for protein's float type
#     assert Food(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving="78",
#         protein_grams=6,
#         fibre_grams=1.2,
#     )
#
# import pytest
#
# from wc import Hand, get_hand_for_word
#
#
# @pytest.mark.parametrize("word, expected", [
#     ("aam", Hand.BOTH),
#     ("unpicketed", Hand.BOTH),
#     ("muscot", Hand.BOTH),
#     ("aspirer", Hand.BOTH),
#     ("quadribasic", Hand.BOTH),
#     ("holothurioid", Hand.BOTH),
#     ("cloamen", Hand.BOTH),
#     ("antereformational", Hand.BOTH),
#     ("baal", Hand.BOTH),
#     ("moirette", Hand.BOTH),
#     ("terret", Hand.LEFT),
#     ("refederate", Hand.LEFT),
#     ("awee", Hand.LEFT),
#     ("crewer", Hand.LEFT),
#     ("addressee", Hand.LEFT),
#     ("reaward", Hand.LEFT),
#     ("verve", Hand.LEFT),
#     ("tearcat", Hand.LEFT),
#     ("extra", Hand.LEFT),
#     ("Geez", Hand.LEFT),
#     ("exeat", Hand.LEFT),
#     ("Hui", Hand.RIGHT),
#     ("miny", Hand.RIGHT),
#     ("kinkly", Hand.RIGHT),
#     ("Lui", Hand.RIGHT),
#     ("pull", Hand.RIGHT),
#     ("kop", Hand.RIGHT),
#     ("Ji", Hand.RIGHT),
#     ("nymph", Hand.RIGHT),
#     ("unjoin", Hand.RIGHT),
#     ("Luo", Hand.RIGHT),
# ])
# def test_get_hand_for_word(word, expected):
#     result = get_hand_for_word(word)
#     assert result == expected

#
# import pytest
# import typer
# from typer.testing import CliRunner
#
# from wc import main
#
# runner = CliRunner()
# app = typer.Typer()
# app.command()(main)
#
#
# @pytest.mark.parametrize(
#     "a, b, expected_result",
#     [
#         ("3", "4", "7"),
#         ("2", "5", "7"),
#     ],
# )
# def test_app_sum(a, b, expected_result):
#     result = runner.invoke(app, [a, b])
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "CLI that allows you to add two numbers",
#                 "The value of the first summand",
#                 "The value of the second summand",
#             ]
#         ),
#     ],
# )
# def test_app_help(expected_descriptions):
#     result = runner.invoke(app, ["--help"])
#     assert result.exit_code == 0
#
#     for description in expected_descriptions:
#         assert description in result.stdout

# from typing import List
#
# import pytest
# from typer.testing import CliRunner
#
# from wc import app
#
#
# @pytest.fixture()
# def runner() -> CliRunner:
#     return CliRunner()
#
#
# @pytest.mark.parametrize(
#     "a, b, expected_result",
#     [
#         ("3", "4", "The sum is 7"),
#         ("2", "5", "The sum is 7"),
#     ],
# )
# def test_app_sum(a: str, b: str, expected_result: str, runner: CliRunner) -> None:
#     result = runner.invoke(app, ["sum", a, b])
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "Command that allows you to add two numbers.",
#                 "The value of the first summand",
#                 "The value of the second summand",
#             ]
#         ),
#     ],
# )
# def test_app_sum_help(expected_descriptions: List[str], runner: CliRunner) -> None:
#     result = runner.invoke(app, ["sum", "--help"])
#     assert result.exit_code == 0
#     for description in expected_descriptions:
#         assert description in result.stdout
#
#
# @pytest.mark.parametrize(
#     "c, d, expected_result",
#     [
#         ("5", "4", "d=4 is not greater than c=5"),
#         ("2", "7", "d=7 is greater than c=2"),
#     ],
# )
# def test_app_compare(c: str, d: str, expected_result: str, runner: CliRunner) -> None:
#     result = runner.invoke(app, ["compare", c, d])
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "Command that checks whether a number d is greater than a number c.",
#                 "First number to compare against.",
#                 "Second number that is compared against first number.",
#             ]
#         ),
#     ],
# )
# def test_app_compare_help(expected_descriptions: List[str], runner: CliRunner) -> None:
#     result = runner.invoke(app, ["compare", "--help"])
#     assert result.exit_code == 0
#     for description in expected_descriptions:
#         assert description in result.stdout
#
# import re
#
# import pytest
# from typer.testing import CliRunner
#
# from wc import app
#
#
# @pytest.fixture()
# def runner() -> CliRunner:
#     return CliRunner()
#
#
# def test_progress(capfd, runner):
#     result = runner.invoke(app, [])
#     pat = re.compile(r'^Processing... ━+ 100% 0:\d+:\d+\nProcessed \d+ things.$')
#     assert result.exit_code == 0
#     assert pat.match(result.output.strip())
#
# from typing import Dict, Optional
#
# import pytest  # type: ignore
#
# from wc import combine_and_count
#
# fruit = {"apple": 3, "banana": 2, "orange": 1}
# veggies = {"radish": 5, "artichoke": 2, "chard": 1}
#
#
# def test_non_overlapping_dicts() -> None:
#     """The union of disjoint dicts is their sum."""
#     assert combine_and_count(fruit, veggies) == {
#         "apple": 3,
#         "banana": 2,
#         "orange": 1,
#         "radish": 5,
#         "artichoke": 2,
#         "chard": 1,
#     }
#
#
# def test_overlapping_dicts() -> None:
#     """Add values of identical keys."""
#     more_fruit = {"pear": 5, "orange": 2, "kiwi": 1}
#     assert combine_and_count(fruit, more_fruit) == {
#         "apple": 3,
#         "banana": 2,
#         "orange": 3,
#         "pear": 5,
#         "kiwi": 1,
#     }
#
#
# def test_union_with_empty_dict() -> None:
#     """If either arg is an empty dictionary, return the other."""
#     empty_sack: Dict[Optional[str], Optional[int]] = {}
#     assert combine_and_count(fruit, empty_sack) == fruit
#     assert combine_and_count(empty_sack, fruit) == fruit
#     assert combine_and_count(empty_sack, empty_sack) == empty_sack
#
#
# def test_bad_union() -> None:
#     """Trying to combine the uncombinable raises TypeError.
#
#     This doesn't exhaustively check all possible bad-args handling,
#     but does try a couple of cases.
#     """
#     bad_fruit = {"orange": "two", "durian": 1}  # value you can't add
#     not_a_dict = "What am I, chopped liver?"  # not even a dictionary
#     with pytest.raises(TypeError):
#         combine_and_count(fruit, bad_fruit)
#     with pytest.raises(TypeError):
#         combine_and_count(not_a_dict, fruit)  # type: ignore
#
# import pytest
#
# from wc import validate_pangram
#
# @pytest.mark.parametrize(
#     "pangram",
#     [
#         "thequickbrownfoxjumpsoverthelazydog",
#         "The quick brown fox jumps over a lazy dog",
#         "The five boxing wizards jump quickly",
#         "Pack my box with five dozen liquor jugs",
#         "Amazingly few discotheques provide jukeboxes",
#         "The quick onyx goblin jumps over the lazy dwarf",
#     ],
# )
# def test_validate_pangram(pangram):
#     assert validate_pangram(pangram)
#
#
# @pytest.mark.parametrize(
#     "non_pangram",
#     [
#         "PYBITES IS A COMMUNITY OF PYTHON CODERS",
#         "pybites",
#         "pretty much anything else",
#     ],
# )
# def test_validate_non_pangram(non_pangram):
#     assert not validate_pangram(non_pangram)
#
# import pytest
#
# from wc import reverse_letters
#
#
# @pytest.mark.parametrize(
#     "input_str, expected_output",
#     [
#         ("ab-cd", "dc-ba"),
#         ("a-bC-dEf-ghIj", "j-Ih-gfE-dCba"),
#         ("ab5dEf", "fE5dba"),
#     ],
# )
# def test_reverse_letters(input_str, expected_output):
#     assert reverse_letters(input_str) == expected_output

# from wc import uppercase_vowels
#
#
# def test_uppercase_vowels_simple():
#     assert uppercase_vowels("abCDefghijkl") == "AbcdEfghIjkl"
#     assert (
#         uppercase_vowels("This test should pass itself")
#         == "thIs tEst shOUld pAss ItsElf"
#     )
#     assert uppercase_vowels("data.jpg foul") == "dAtA jpg fOUl"
#
#
# def test_uppercase_vowels_punctuation():
#     assert uppercase_vowels(".") == " "
#     assert uppercase_vowels("-,.?~a") == "     A"
#     assert uppercase_vowels("_.aBCEDF") == "  AbcEdf"
#
#
# def test_uppercase_vowels_files():
#     assert uppercase_vowels("sample.mp3") == "sAmplE.mp3"
#     assert uppercase_vowels("MUSIC.jpeg") == "mUsIc.jpeg"
#     assert uppercase_vowels("what is file.pdf") == "whAt Is fIlE.pdf"
#

#
# from wc import load_words, calc_word_value, max_word_value
#
# words = load_words()
#
# def test_load_words():
#     assert type(words) == list
#     assert len(words) == 235886
#     assert words[0] == 'A'
#     assert words[-1] == 'Zyzzogeton'
#     assert ' ' not in ''.join(words)
#
#
# def test_calc_word_value():
#     assert calc_word_value('bob') == 7
#     assert calc_word_value('JuliaN') == 13
#     assert calc_word_value('PyBites') == 14
#     assert calc_word_value('benzalphenylhydrazone') == 56
#
#
# def test_max_word_value():
#     test_words = ['bob', 'julian', 'pybites', 'quit', 'barbeque']
#     assert max_word_value(test_words) == 'barbeque'
#     assert max_word_value(words[20000:21000]) == 'benzalphenylhydrazone'
#
#
# def test_non_scrabble_characters():
#     # thanks Joakim
#     assert max_word_value(["a", "åäö"]) == "a"
#
# from wc import get_pybites_top_tags
#
#
# def test_get_pybites_top_10_tags():
#     expected = [('python', 79),
#                 ('learning', 79),
#                 ('codechallenges', 72),
#                 ('twitter', 62),
#                 ('tips', 61),
#                 ('flask', 52),
#                 ('news', 49),
#                 ('django', 37),
#                 ('code', 25),
#                 ('github', 24)]
#     actual = get_pybites_top_tags()
#     assert actual == expected
#
#
# def test_get_pybites_top_5_tags():
#     expected = [('python', 79),
#                 ('learning', 79),
#                 ('codechallenges', 72),
#                 ('twitter', 62),
#                 ('tips', 61)]
#     actual = get_pybites_top_tags(n=5)
#     assert actual == expected
#
# from wc import (diehard_pybites,
#                        gen_files, Stats)
#
#
# def test_gen_files():
#     ret = list(gen_files())
#     assert ret[:3] == ["03/mridubhatnagar",
#                        "03/aleksandarknezevic",
#                        "04/blair_young"]
#     assert ret[-3:] == ["22/wonderfulboyx",
#                         "25/bbelderbos",
#                         "25/santiagobenitez"]
#
#
# def test_diehard_pybites():
#     ret = diehard_pybites()
#     assert ret == Stats(user='clamytoe', challenge=('01', 7))
#
#
# def test_diehard_other_input():
#     ret = diehard_pybites(
#         files=[
#             "22/wonderfulboyx",
#             "25/bbelderbos",  # ignored
#             "25/clamytoe",
#             "21/wonderfulboyx",
#             "25/santiagobenitez",
#             "23/santiagobenitez",
#             "07/santiagobenitez"
#         ])
#     assert ret == Stats(user='santiagobenitez', challenge=('25', 2))

# from datetime import datetime, timedelta
#
# from wc import loglines, convert_to_datetime, time_between_shutdowns
#
#
# def test_convert_to_datetime():
#     line1 = 'ERROR 2014-07-03T23:24:31 supybot Invalid user dictionary file'
#     line2 = 'INFO 2015-10-03T10:12:51 supybot Shutdown initiated.'
#     line3 = 'INFO 2016-09-03T02:11:22 supybot Shutdown complete.'
#     assert convert_to_datetime(line1) == datetime(2014, 7, 3, 23, 24, 31)
#     assert convert_to_datetime(line2) == datetime(2015, 10, 3, 10, 12, 51)
#     assert convert_to_datetime(line3) == datetime(2016, 9, 3, 2, 11, 22)
#
#
# def test_time_between_events():
#     diff = time_between_shutdowns(loglines)
#     assert type(diff) == timedelta
#     assert str(diff) == '0:03:31'
#
# from wc import load_dictionary, is_palindrome, get_longest_palindrome
#
#
# def test_is_palindrome():
#     assert is_palindrome('Aibohphobia')
#     assert is_palindrome('Avid diva')
#     assert is_palindrome('Avid diva. ')
#     assert is_palindrome('A Toyota’s a Toyota.')
#     assert is_palindrome('A man, a plan, a canal: Panama')
#     assert is_palindrome("No 'x' in 'Nixon'")
#     assert is_palindrome('malayalam')
#
#     assert not is_palindrome('PyBites')
#     assert not is_palindrome('malayalan')
#     assert not is_palindrome('toyota')
#     assert not is_palindrome('palindrome')
#
#
# def test_get_longest_palindrome():
#     words = load_dictionary()
#     assert get_longest_palindrome() == 'malayalam'
#
#     new_longest = 'A car, a man, a maraca.'
#     words = list(words) + [new_longest]
#     assert get_longest_palindrome(words) == new_longest
#

#
# import pytest
#
# from wc import positive_divide
#
#
# def test_positive_divide_good_values():
#     assert positive_divide(1, 2) == 0.5
#     assert positive_divide(1, 0) == 0
#     assert positive_divide(-1, -2) == 0.5
#     assert positive_divide(1.5, 2) == 0.75
#
#
# def test_positive_divide_exceptions():
#     try:
#         positive_divide(2, 0)
#     except ZeroDivisionError:
#         pytest.fail("Unexpected ZeroDivisionError!")
#     with pytest.raises(TypeError):
#         positive_divide(1, 's')
#         positive_divide([], 2)
#     with pytest.raises(ValueError):
#         positive_divide(1, -2)
#         positive_divide(-1, 2)


#
# import pytest
#
# from wc import (get_secret_token, SECRET,
#                       UserDoesNotExist, UserAccessExpired, UserNoPermission)
#
#
# def test_get_secret_token():
#     assert issubclass(UserDoesNotExist, Exception)
#     assert issubclass(UserAccessExpired, Exception)
#     assert issubclass(UserNoPermission, Exception)
#
#     with pytest.raises(UserDoesNotExist):
#         get_secret_token('Tim')
#     with pytest.raises(UserAccessExpired):
#         get_secret_token('Bob')
#     with pytest.raises(UserNoPermission):
#         get_secret_token('Julian')
#
#     assert get_secret_token('PyBites') == SECRET
#
# import json
#
# from wc import blog, dict2nt, nt2json
#
# nt = dict2nt(blog)
#
#
# def test_dict2nt():
#     assert nt.name == 'PyBites'
#     assert nt.founders[1] == 'Bob'
#     assert nt.tags[2] == 'Learn by Doing'
#     assert nt.started.year == 2016
#
#     assert nt.__class__.__base__ == tuple
#     assert hasattr(nt, '_asdict')
#
#
# def test_nt2json():
#     output = nt2json(nt)
#     assert type(output) == str
#
#     data = json.loads(output)
#     assert data['name'] == 'PyBites'
#     assert data['founders'][0] == 'Julian'
#     assert data['tags'][0] == 'Python'
#     assert data['started'][:4] == '2016'
#
# import re
#
# from wc import (names, aliases, points, awake,
#                    SEPARATOR, generate_table)
#
# # cast to list in case of generator
# table1 = list(generate_table(names))
# table2 = list(generate_table(names, aliases))
# table3 = list(generate_table(names, aliases, points))
# table4 = list(generate_table(names, aliases, points, awake))
#
#
# def test_generate_table():
#     assert len(table1) == len(table2) == len(table3) == len(table4) == 6
#
#     assert table1[0].count(SEPARATOR) == 0
#     assert table2[0].count(SEPARATOR) == 1
#     assert table3[0].count(SEPARATOR) == 2
#     assert table4[0].count(SEPARATOR) == 3
#
#     assert table1[1].split(SEPARATOR)[0] == 'Bob'
#     assert table2[1].split(SEPARATOR)[1] == 'Nerd'
#     assert re.match(r'\d+', table3[2].split(SEPARATOR)[2])
#     assert table4[2].split(SEPARATOR)[3]
#
# import pytest
#
# from wc import friends_teams
#
# friends = 'Bob Dante Julian Martin'.split()
#
#
# @pytest.mark.parametrize('test_input,expected', [
#     (('Bob', 'Dante'), True),
#     (('Bob', 'Julian'), True),
#     (('Bob', 'Martin'), True),
#     (('Dante', 'Julian'), True),
#     (('Dante', 'Martin'), True),
#     (('Julian', 'Martin'), True),
#     # order does not matter
#     (('Dante', 'Bob'), False),
#     (('Julian', 'Bob'), False),
#     (('Martin', 'Bob'), False),
#     (('Julian', 'Dante'), False),
#     (('Martin', 'Dante'), False),
#     (('Martin', 'Julian'), False),
#     # not with self
#     (('Julian', 'Julian'), False),
# ])
# def test_team_of_two_order_does_not_matter(test_input, expected):
#     """First test lists all combos"""
#     combos = list(friends_teams(friends, team_size=2, order_does_matter=False))
#     assert len(combos) == 6
#     if expected:
#         assert test_input in combos
#     else:
#         assert test_input not in combos
#
#
# @pytest.mark.parametrize('test_input,expected', [
#     (('Bob', 'Dante'), True),
#     (('Dante', 'Julian'), True),
#     (('Dante', 'Martin'), True),
#     # order does matter
#     (('Dante', 'Bob'), True),
#     (('Julian', 'Dante'), True),
#     (('Martin', 'Dante'), True),
# ])
# def test_team_of_two_order_does_matter(test_input, expected):
#     """From here on just test a subset of combos"""
#     combos = list(friends_teams(friends, team_size=2, order_does_matter=True))
#     assert len(combos) == 12
#     assert test_input in combos
#
#
# @pytest.mark.parametrize('test_input,expected', [
#     (('Bob', 'Dante', 'Julian'), True),
#     (('Bob', 'Dante', 'Martin'), True),
#     (('Bob', 'Julian', 'Martin'), True),
#     (('Dante', 'Julian', 'Martin'), True),
#     # order does not matter
#     (('Dante', 'Bob', 'Martin'), False),
#     (('Julian', 'Martin', 'Dante'), False),
#     # no one goes twice
#     (('Dante', 'Dante', 'Martin'), False),
# ])
# def test_team_of_three_order_does_not_matter(test_input, expected):
#     combos = list(friends_teams(friends, team_size=3, order_does_matter=False))
#     assert len(combos) == 4
#     if expected:
#         assert test_input in combos
#     else:
#         assert test_input not in combos
#
#
# @pytest.mark.parametrize('test_input,expected', [
#     (('Bob', 'Dante', 'Julian'), True),
#     (('Bob', 'Dante', 'Martin'), True),
#     (('Bob', 'Julian', 'Martin'), True),
#     (('Dante', 'Julian', 'Martin'), True),
#     # order does matter
#     (('Dante', 'Bob', 'Martin'), True),
#     (('Julian', 'Martin', 'Dante'), True),
# ])
# def test_team_of_three_order_does_matter(test_input, expected):
#     combos = list(friends_teams(friends, team_size=3, order_does_matter=True))
#     assert len(combos) == 24
#     assert test_input in combos
#
#
# def test_default_team_size():
#     friends = ("Bob", "Dante", "Julian")
#     combos = list(friends_teams(friends, order_does_matter=True))
#     assert len(combos) == 6
#     assert ("Bob", "Dante") in combos
#
#
# def test_default_order_matters():
#     friends = ("Bob", "Dante", "Julian")
#     combos = list(friends_teams(friends, team_size=2))
#     assert len(combos) == 3
#     combos = list(friends_teams(friends, team_size=2, order_does_matter=True))
#     assert len(combos) == 6
#
# from wc import get_harry_most_common_word
#
#
# def test_get_harry_most_common_word():
#     top_word = get_harry_most_common_word()
#     assert type(top_word) == tuple
#     assert top_word[0] == 'dursley'
#     assert top_word[1] == 45
#
# from wc import make_html
#
#
# def test_make_html():
#     @make_html('p')
#     @make_html('strong')
#     def get_text(text='I code with PyBites'):
#         return text
#
#     assert get_text() == '<p><strong>I code with PyBites</strong></p>'
#
# import pytest
#
# from wc import int_args
#
#
# @int_args
# def sum_numbers(*numbers):
#     return sum(numbers)
#
#
# def test_valid_args():
#     assert sum_numbers(1, 2, 3) == 6
#
#
# def test_invalid_type_str():
#     with pytest.raises(TypeError):
#         sum_numbers(1, 'string', 3)
#
#
# def test_invalid_type_float():
#     with pytest.raises(TypeError):
#         sum_numbers(1, 2.1, 3)
#
#
# def test_negative_number():
#     with pytest.raises(ValueError):
#         sum_numbers(1, 2, -3)
#
# from wc import validate_password, used_passwords
#
#
# def test_password_len():
#     assert not validate_password('short')
#     assert not validate_password('waytoolongpassword')
#
#
# def test_password_missing_chars():
#     assert not validate_password('UPPERCASE')
#     assert not validate_password('lowercase')
#     assert not validate_password('PW_no_digits')
#     assert not validate_password('Pw9NoPunc')
#     assert not validate_password('_password_')
#     assert not validate_password('@#$$)==1')
#
#
# def test_password_only_one_letter():
#     assert not validate_password('@#$$)==1a')
#
#
# def test_validate_password_good_pws():
#     assert validate_password('passWord9_')
#     assert validate_password('another>4Y')
#     assert validate_password('PyBites@1912')
#     assert validate_password('We<3Python')
#
#
# def test_password_not_used_before():
#     assert not validate_password('PassWord@1')
#     assert not validate_password('PyBit$s9')
#
#
# def test_password_cache_cannot_reuse():
#     num_passwords_use = len(used_passwords)
#     assert validate_password('go1@PW')
#     assert len(used_passwords) == num_passwords_use + 1
#     assert not validate_password('go1@PW')
#
#
# def test_password_needs_two_lowercase_chars():
#     assert not validate_password('ABCa@;1')
#     assert not validate_password('PyBIT;$')
# from wc import welcome
#
#
# def test_no_account():
#     """User is not on the system"""
#     assert welcome('anonymous') == 'please create an account'
#
#
# def test_not_loggedin():
#     """User is on the system but not logged in"""
#     assert welcome('julian') == 'please login'
#
#
# def test_loggedin():
#     """User is on the system and logged in"""
#     assert welcome('sue') == 'welcome back sue'
#
#
# def test_docstring():
#     """Decorator should not lose function's docstring"""
#     assert welcome.__doc__ == 'Return a welcome message if logged in'
# import inspect
# from unittest.mock import patch
#
# import pytest
#
# from wc import Promo, NoBitesAvailable
#
#
# def grab_bites(promo, amount=10):
#     # _ is a throw-away variable (just want a loop)
#     for _ in range(amount):
#         promo.new_bite()
#
#
# @pytest.fixture
# def promo():
#     """Make a fresh new promo object for each test"""
#     return Promo()
#
#
# def test_bites_not_done_start(promo):
#     assert len(promo.all_bites) == 15
#     assert len(promo.bites_done) == 5
#
#
# @patch('random.choice', side_effect=[7, 9, 11])
# @patch('random.sample', side_effect=[[7], [9], [11]])
# def test_new_bite(choice_mock, sample_mock, promo):
#     assert promo.new_bite() == 7
#     assert promo.new_bite() == 9
#     assert promo.new_bite() == 11
#
#
# def test_random_is_used(promo):
#     src = inspect.getsource(promo._pick_random_bite)
#     assert 'sample' in src or 'choice' in src
#
#
# def test_pick_random_bite_returns_not_done_bite(promo):
#     for _ in range(10):
#         bite = promo._pick_random_bite()
#         assert type(bite) == int
#         assert bite in promo.all_bites
#         assert bite not in promo.bites_done
#
#
# def test_internal_data_structures(promo):
#     # fixture = new data = start over
#     assert len(promo.bites_done) == 5
#     grab_bites(promo, amount=7)
#     # bites_done incremented with 7
#     assert len(promo.bites_done) == 12
#
#
# def test_raise_exception_if_no_more_bites(promo):
#     assert len(promo.bites_done) == 5
#     grab_bites(promo)
#     # exhausted bites
#     with pytest.raises(NoBitesAvailable):
#         promo._pick_random_bite()
#
#
# def test_work_with_2_users_and_promo_instances(promo):
#     alices_promo = Promo()
#     grab_bites(alices_promo)
#     assert len(alices_promo.bites_done) == 15
#     # exhausted Bites:
#     with pytest.raises(NoBitesAvailable):
#         alices_promo.new_bite()
#     # another user = new independent Promo instance
#     bobs_promo = Promo()
#     assert len(bobs_promo.bites_done) == 5
#
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
#
# import pytest
#
# from wc import (get_movie_data,
#                   get_single_comedy,
#                   get_movie_most_nominations,
#                   get_movie_longest_runtime)
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# S3 = 'https://bites-data.s3.us-east-2.amazonaws.com/'
# DATA = 'omdb_data'
#
# DATA_LOCAL = TMP / DATA
# if not Path(DATA_LOCAL).exists():
#     urlretrieve(S3 + DATA, DATA_LOCAL)
#
#
# @pytest.fixture(scope="module")
# def movies():
#     files = []
#     with open(DATA_LOCAL) as f:
#         for i, line in enumerate(f.readlines(), 1):
#             movie_json = TMP / f'{i}.json'
#             with open(movie_json, 'w') as f:
#                 f.write(f'{line}\n')
#             files.append(movie_json)
#
#     yield get_movie_data(files)
#
#     # teardown
#     for file_ in files:
#         file_.unlink()
#
#
# def test_len_movie_data(movies):
#     assert len(movies) == 5
#
#
# def test_type_of_movie_elements(movies):
#     assert all(type(m) == dict for m in movies)
#
#
# @pytest.mark.parametrize("func, expected", [
#     (get_single_comedy, 'Horrible Bosses'),
#     (get_movie_most_nominations, 'Fight Club'),
#     (get_movie_longest_runtime, 'Blade Runner 2049'),
# ])
# def test_data_analysis(func, expected, movies):
#     assert func(movies) == expected
#
# from datetime import datetime
#
# import pytest
#
# from wc import _get_dates, convert_to_datetime, get_month_most_posts
#
#
# @pytest.fixture(scope="module")
# def dates():
#     return _get_dates()
#
#
# @pytest.mark.parametrize("date_str, expected", [
#     ('Thu, 04 May 2017 20:46:00 +0200', datetime(2017, 5, 4, 20, 46)),
#     ('Wed, 22 Mar 2017 12:42:00 +0100', datetime(2017, 3, 22, 12, 42)),
#     ('Mon, 20 Feb 2017 00:01:00 +0100', datetime(2017, 2, 20, 0, 1)),
#     ('Sun, 07 Jan 2018 12:00:00 +0100', datetime(2018, 1, 7, 12, 0)),
#     ('Sat, 15 Apr 2017 01:00:00 +0200', datetime(2017, 4, 15, 1, 0))
# ])
# def test_convert_to_datetime(date_str, expected):
#     dt = convert_to_datetime(date_str)
#     # support tz aware datetimes
#     assert dt.replace(tzinfo=None) == expected.replace(tzinfo=None)
#
#
# def test_get_month_most_posts(dates):
#     converted_dates = [convert_to_datetime(d) for d in dates]
#     assert get_month_most_posts(converted_dates) == '2017-01'
#
#
# def test_get_month_most_posts_more_in_2018(dates):
#     # make Jan 2018 > Jan 2017
#     for _ in range(25):
#         dates.append('Sun, 07 Jan 2018 12:00:00 +0100')
#
#     converted_dates = [convert_to_datetime(d) for d in dates]
#     assert get_month_most_posts(converted_dates) == '2018-01'
#
# from collections import defaultdict
#
# import pytest
#
# from wc import (get_movies_by_director, get_average_scores,
#                        calc_mean_score, Movie)
#
#
# @pytest.fixture(scope="module")
# def movies():
#     return get_movies_by_director()
#
#
# @pytest.fixture(scope="module")
# def scores(movies):
#     return get_average_scores(movies)
#
#
# def test_get_movies_by_director(movies):
#     assert 'Sergio Leone' in movies
#     assert len(movies['Sergio Leone']) == 4
#     assert len(movies['Peter Jackson']) == 12
#
#
# def test_director_movies_data_structure(movies):
#     assert type(movies) in (dict, defaultdict)
#     assert type(movies['Peter Jackson']) == list
#     assert type(movies['Peter Jackson'][0]) == Movie
#
#
# def test_calc_mean_score(movies):
#     movies_sergio = movies['Sergio Leone']
#     movies_nolan = movies['Christopher Nolan']
#     assert calc_mean_score(movies_sergio) == 8.5
#     assert calc_mean_score(movies_nolan) == 8.4
#
#
# def test_get_average_scores_top_directors(scores):
#     expected = [('Sergio Leone', 8.5),
#                 ('Christopher Nolan', 8.4),
#                 ('Quentin Tarantino', 8.2),
#                 ('Hayao Miyazaki', 8.2),
#                 ('Frank Darabont', 8.0),
#                 ('Stanley Kubrick', 8.0),
#                 ('James Cameron', 7.9),
#                 ('Joss Whedon', 7.9)]
#     assert scores[0:8] == expected
#
#
# @pytest.mark.parametrize("director", [
#     'Quentin Tarantino', 'Hayao Miyazaki',
#     'Frank Darabont', 'Stanley Kubrick',
#     'James Cameron', 'Joss Whedon',
#     'Alejandro G. Iñárritu',
# ])
# def test_director_in_top_scores(director, scores):
#     # order / score might slightly change depending the way the mean
#     # is calculated so only test director names in top scores
#     top_scores = scores[2:13]
#     directors = {score[0] for score in top_scores}
#     assert director in directors
#
#
# def test_ignore_older_movies(movies):
#     """Lowell Sherman's Black and White is from 1933 and should
#        be skipped"""
#     assert len(movies["Lowell Sherman"]) == 0
#
# from random import randint
# from collections import namedtuple
#
# from wc import transpose
#
# POSTS = {'2017-8': 19, '2017-9': 13, '2017-10': 13,
#          '2017-11': 12, '2017-12': 11, '2018-1': 3}
# NAMES = ['Bob', 'Julian', 'Tim', 'Carmen', 'Henk', 'Sofia', 'Bernard']
#
# Member = namedtuple('Member', 'name since_days karma_points bitecoin_earned')
#
#
# def _gen_community():
#     for name in NAMES:
#         yield Member(name=name,
#                      since_days=randint(1, 365),
#                      karma_points=randint(1, 100),
#                      bitecoin_earned=randint(1, 100))
#
#
# def test_transpose_dict():
#     months, num_posts = transpose(POSTS)
#     assert list(months) == ['2017-8', '2017-9', '2017-10',
#                             '2017-11', '2017-12', '2018-1']
#     assert list(num_posts) == [19, 13, 13, 12, 11, 3]
#
#
# def test_transpose_list_tuplies():
#     community = list(_gen_community())
#     names, days, karma, bitecoin = transpose(community)
#     assert list(names) == NAMES
#     assert list(days) == [m.since_days for m in community]
#     assert list(karma) == [m.karma_points for m in community]
#     assert list(bitecoin) == [m.bitecoin_earned for m in community]
#
# from datetime import datetime
# import inspect
#
# from wc import (numbers, dates, earnings_mln,
#                    get_largest_number, get_latest_dates,
#                    get_highest_earnings)

#
# def test_get_top_n():
#     assert get_largest_number(numbers) == [6, 5, 4]
#     assert get_largest_number(numbers, n=2) == [6, 5]
#     assert get_largest_number(numbers, n=4) == [6, 5, 4, 3]
#
#     assert get_latest_dates(dates) == [datetime(2019, 2, 27, 0, 0),
#                                        datetime(2018, 12, 19, 0, 0),
#                                        datetime(2018, 11, 19, 0, 0)]
#     assert get_latest_dates(dates, n=1) == [datetime(2019, 2, 27, 0, 0)]
#
#     assert get_highest_earnings(earnings_mln) == [{'name': 'Beyoncé Knowles',
#                                                    'earnings': 105},
#                                                   {'name': 'J.K. Rowling',
#                                                    'earnings': 95},
#                                                   {'name': 'Cristiano Ronaldo',
#                                                    'earnings': 93}]
#
#
# def test_heapq_used():
#     err_msg = 'We want you to play with heapq for this one :)'
#     assert 'heapq' in inspect.getsource(get_largest_number), err_msg
#     assert 'heapq' in inspect.getsource(get_latest_dates), err_msg
#     assert 'heapq' in inspect.getsource(get_highest_earnings), err_msg
#
# import pytest
#
# from wc import get_profile
#
#
# def test_get_profile_no_name():
#     with pytest.raises(TypeError):
#         assert get_profile()
#
#
# def test_get_profile_no_age():
#     with pytest.raises(TypeError):
#         assert get_profile('tim')
#
#
# def test_get_profile_valueerror():
#     with pytest.raises(ValueError):
#         assert get_profile('tim', 'nonint')
#
#
# def test_get_profile_too_many_sports():
#     with pytest.raises(ValueError):
#         sports = ['tennis', 'basketball', 'badminton',
#                   'baseball', 'volleyball', 'boxing']
#         assert get_profile('tim', 36, *sports)
#
#
# def test_get_profile_dict():
#     assert get_profile('tim', 36) == {'name': 'tim', 'age': 36}
#
#
# def test_get_profile_one_sport():
#     expected = {'name': 'tim', 'age': 36,
#                 'sports': ['tennis']}
#     assert get_profile('tim', 36, 'tennis') == expected
#
#
# def test_get_profile_two_sports():
#     expected = {'name': 'tim', 'age': 36,
#                 'sports': ['basketball', 'tennis']}
#     assert get_profile('tim', 36, 'tennis', 'basketball') == expected
#
#
# def test_get_profile_award():
#     expected = {'name': 'tim', 'age': 36,
#                 'awards': {'champ': 'helped out team in crisis'}}
#     assert get_profile('tim', 36,
#                        champ='helped out team in crisis') == expected
#
#
# def test_get_profile_two_sports_and_one_award():
#     expected = {'name': 'tim', 'age': 36,
#                 'sports': ['basketball', 'tennis'],
#                 'awards': {'champ': 'helped out team in crisis'}}
#     assert get_profile('tim', 36, 'tennis', 'basketball',
#                        champ='helped out team in crisis') == expected
#
#
# def test_get_profile_two_sports_and_three_awards():
#     expected = {'name': 'tim', 'age': 36,
#                 'sports': ['basketball', 'tennis'],
#                 'awards': {'champ': 'helped out the team in crisis',
#                            'service': 'going the extra mile for our customers',
#                            'attitude': 'unbeatable positive + uplifting'}}
#     assert get_profile('tim', 36, 'tennis', 'basketball',
#                        service='going the extra mile for our customers',
#                        champ='helped out the team in crisis',
#                        attitude='unbeatable positive + uplifting') == expected
#
# from wc import get_all_timestamps, calc_total_course_duration
#
#
# def test_get_all_timestamps():
#     timestamps = get_all_timestamps()
#     assert len(timestamps) == 99
#     assert '2:29' in timestamps
#     assert '4:19' in timestamps
#     assert '6:06' in timestamps
#     assert '8:39' in timestamps
#
#
# def test_calc_total_course_duration():
#     timestamps = get_all_timestamps()
#     assert '6:50:31' in calc_total_course_duration(timestamps)
#
# from wc import create_chart
#
# expected_lines = """02-13 ...........
# 02-14 ..............
# 02-15 .................
# 02-16 ............
# 02-19 🐍.......🐍
# 02-20 ...
# 02-21 ..............🐍
# 02-22 🐍...................""".split('\n')
#
# def test_valid_output(capfd):
#     create_chart()
#     out, _ = capfd.readouterr()
#     for line in expected_lines:
#         assert line in out, f'"{line}" should be in output of create_chart'
#
# from wc import get_book
#
# book = get_book()
#
#
# def test_type():
#     assert isinstance(book, tuple)
#
#
# def test_book_title():
#     assert book.title == 'Mastering TypeScript - Second Edition'
#
#
# def test_book_description():
#     assert book.description == ('Build enterprise-ready, industrial-strength '
#                                 'web applications using '
#                                 'TypeScript and leading JavaScript frameworks')
#
#
# def test_book_image():
#     assert book.image == '//d1ldz4te4covpm.cloudfront.net/sites/default/files/imagecache/dotd_main_image/B05588.png'  # noqa E501
#
#
# def test_book_link():
#     assert book.link == '/application-development/mastering-typescript-second-edition'  # noqa E501
#
# from datetime import timedelta
#
# from wc import (py2_earth_hours_left, py2_miller_min_left,
#                     BITE_CREATED_DT)
#
# START_DATE = BITE_CREATED_DT - timedelta(days=1000)
#
#
# def test_py2_earth_hours_left():
#     assert py2_earth_hours_left() == 16152.6
#
#
# def test_py2_miller_min_left():
#     assert py2_miller_min_left() == 15.8
#
#
# def test_py2_earth_hours_left_another_start_date():
#     assert py2_earth_hours_left(START_DATE) == 40152.6
#
#
# def test_py2_miller_min_left_another_start_date():
#     assert py2_miller_min_left(START_DATE) == 39.29
#
# import pytest
# from wc import create_parser, call_calculator
#
#
# @pytest.fixture
# def parser():
#     return create_parser()
#
#
# def test_one_arg_no_numbers_exits(parser):
#     with pytest.raises(SystemExit):
#         args = parser.parse_args(['--add'])
#         call_calculator(args=args)
#
#
# def test_call_with_wrong_operation(parser):
#     with pytest.raises(SystemExit):
#         args = parser.parse_args(['--sum', '10'])
#         call_calculator(args=args)
#
#
# def test_help_text_hints(parser, capfd):
#     with pytest.raises(SystemExit):
#         parser.parse_args(['-h'])
#
#     output = capfd.readouterr()[0].lower()
#     assert 'usage' in output
#     assert 'a simple calculator' in output
#     for op in 'add sub mul div'.split():
#         assert op in output
#
#
# @pytest.mark.parametrize("args, expected", [
#     (['1'], 1),
#     (['1', '2'], 3),
#     (['1', '2', '3'], 6),
#     (['1', '2', '3', '4.5'], 10.5),
# ])
# def test_add_operations(parser, args, expected):
#     args = parser.parse_args(['--add'] + args)
#     assert call_calculator(args) == expected
#
#
# @pytest.mark.parametrize("args, expected", [
#     (['1'], 1),
#     (['1', '2'], -1),
#     (['10', '7', '0.5'], 2.5),
#     (['11', '9', '2.2', '1.8'], -2),
# ])
# def test_sub_operations(parser, args, expected):
#     args = parser.parse_args(['--sub'] + args)
#     assert call_calculator(args) == expected
#
#
# @pytest.mark.parametrize("args, expected", [
#     (['1'], 1),
#     (['1', '2'], 2),
#     (['3.5', '2', '4.2'], 29.4),
#     (['3.5', '2', '4.2', '-1'], -29.4),
# ])
# def test_mul_operations(parser, args, expected):
#     args = parser.parse_args(['--mul'] + args)
#     assert call_calculator(args) == expected
#
#
# @pytest.mark.parametrize("args, expected", [
#     (['2'], 2),
#     (['1', '0'], 0),
#     (['2.2', '7', '1.1'], 0.29),
#     (['3', '2', '3', '5'], 0.1),
# ])
# def test_div_operations(parser, args, expected):
#     args = parser.parse_args(['--div'] + args)
#     assert call_calculator(args) == expected
#
# import pytest
#
# from wc import MultiplicationTable
#
#
# @pytest.fixture
# def t10():
#     return MultiplicationTable(10)
#
#
# @pytest.fixture
# def t3():
#     return MultiplicationTable(3)
#
#
# @pytest.mark.parametrize("arg, ret", [
#     (1, 1),
#     (5, 25),
#     (10, 100),
#     (100, 10000),
#
# ])
# def test_table_len(arg, ret):
#     assert len(MultiplicationTable(arg)) == ret
#
#
# @pytest.mark.parametrize("arg, ret", [
#     ((6, 6), 36),
#     ((4, 2), 8),
#     ((7, 6), 42),
#     ((8, 8), 64),
#     ((10, 10), 100),
# ])
# def test_calc(t10, arg, ret):
#     assert t10.calc_cell(*arg) == ret
#
#
# def test_calc_exception(t3, capfd):
#     with pytest.raises(IndexError):
#         t3.calc_cell(3, 4)
#     with pytest.raises(IndexError):
#         t3.calc_cell(4, 3)
#
#
# def test_table_str(t3):
#     output = str(t3)
#     assert '1 | 2 | 3' in output
#     assert '2 | 4 | 6' in output
#     assert '3 | 6 | 9' in output
#
# import pytest
#
# from wc import create_uno_deck, SUITS, UnoCard
#
#
# def _count_suits(deck, suit):
#     return len([card for card in deck if card.suit == suit])
#
#
# def _count_suitcard(deck, suit, name):
#     return sum(1 for card in deck if card.suit == suit
#                and str(card.name) == name)



#
#
# @pytest.fixture(scope="module")
# def deck():
#     return create_uno_deck()
#
#
# def test_create_uno_deck_len(deck):
#     assert len(deck) == 108
#
#
# def test_create_uno_deck_type(deck):
#     assert type(deck) == list
#     assert all(type(card) == UnoCard for card in deck)
#
#
# @pytest.mark.parametrize("suit, count", [
#     ('Red', 25),
#     ('Green', 25),
#     ('Yellow', 25),
#     ('Blue', 25),
#     (None, 8),  # wild cards don't have an associated suit
# ])
# def test_create_uno_deck_suit_distribution(deck, suit, count):
#     assert _count_suits(deck, suit) == count
#
#
# @pytest.mark.parametrize("name, count", [
#     ('0', 1), ('1', 2), ('2', 2), ('3', 2), ('4', 2),
#     ('5', 2), ('6', 2), ('7', 2), ('8', 2), ('9', 2),
#     ('Draw Two', 2), ('Skip', 2), ('Reverse', 2),
# ])
# def test_create_uno_deck_suit_cards(deck, name, count):
#     for suit in SUITS:
#         _count_suitcard(deck, suit, name) == count
#
# from string import ascii_lowercase
#
# from wc import (contains, contains_fast,
#                          ordered_list_max, ordered_list_max_fast,
#                          list_concat, list_concat_fast,
#                          list_inserts, list_inserts_fast,
#                          list_creation, list_creation_fast)
#
# alist = list(range(1000000))
# aset = set(alist)
# listofstrings = list(ascii_lowercase) * 1000
#
#
# def test_contains():
#     t1, res1 = contains(alist, 500)
#     t2, res2 = contains_fast(aset, 1000)
#     assert res1 == res2
#     assert t1 > t2
#
#
# def test_ordered_max():
#     t1, res1 = ordered_list_max(alist)
#     t2, res2 = ordered_list_max_fast(alist)
#     assert res1 == res2
#     assert t1 > t2
#
#
# def test_concat():
#     t1, res1 = list_concat(listofstrings)
#     t2, res2 = list_concat_fast(listofstrings)
#     assert res1 == res2
#     assert t1 > t2
#
#
# def test_list_insert():
#     t1, res1 = list_inserts(10000)
#     t2, res2 = list_inserts_fast(10000)
#     assert list(res1) == list(res2)
#     assert t1 > t2
#
#
# def test_list_creation():
#     t1, res1 = list_creation(10000)
#     t2, res2 = list_creation_fast(10000)
#     assert list(res1) == list(res2)
#     assert t1 > t2
#
# import pytest
#
# from wc import get_possible_dict_words
#
# scrabble_scores = [(1, "E A O I N R T L S U"), (2, "D G"), (3, "B C M P"),
#                    (4, "F H V W Y"), (5, "K"), (8, "J X"), (10, "Q Z")]
# LETTER_SCORES = {letter: score for score, letters in scrabble_scores
#                  for letter in letters.split()}
#
#
# def calc_word_value(word):
#     """Calc a given word value based on Scrabble LETTER_SCORES mapping"""
#     return sum(LETTER_SCORES.get(char.upper(), 0) for char in word)
#
#
# def max_word_value(words):
#     """Calc the max value of a collection of words"""
#     return max(words, key=calc_word_value)
#
#
# @pytest.mark.parametrize("draw, expected", [
#     ('T, I, I, G, T, T, L', 'gilt'),
#     ('O, N, V, R, A, Z, H', 'zonar'),
#     ('E, P, A, E, I, O, A', ('apio', 'peai')),
#     ('B, R, C, O, O, E, O', 'boce'),
#     ('G, A, R, Y, T, E, V', 'garvey'),
# ])
# def test_max_word(draw, expected):
#     draw = draw.split(', ')
#     words = get_possible_dict_words(draw)
#     if len(expected) > 1:
#         assert max_word_value(words) in expected
#     else:
#         assert max_word_value(words) == expected
# import pytest
#
# from wc import EggCreator, COLORS
#
#
# def test_iterator_type():
#     eg = EggCreator(10)
#     assert type(eg) == EggCreator
#
#
# def test_len_iterator_is_limit_input_arg():
#     ec = EggCreator(2)
#     assert len(list(ec)) == 2
#     ec = EggCreator(5)
#     assert len(list(ec)) == 5
#
#
# def test_call_next_on_iterator():
#     ec = EggCreator(2)
#     next_egg = next(ec)
#     assert next_egg.split()[0] in COLORS


#
# def test_iterator_raises_stop_iteration_exception():
#     ec = EggCreator(2)
#     next(ec)
#     next(ec)
#     with pytest.raises(StopIteration):
#         next(ec)
#
#
# def test_iterator_generates_random_colors():
#     ec = EggCreator(20)
#     output1 = list(ec)
#     ec = EggCreator(20)
#     output2 = list(ec)
#     assert output1 != output2
# import pytest
#
# from wc import RecordScore
#
#
# @pytest.fixture()
# def record():
#     """Make a RecordScore object with a few scores"""
#     record = RecordScore()
#     record(10)
#     record(9)
#     record(11)  # initial max
#     record(5)
#     return record
#
#
# def test_record_unbeaten(record):
#     assert record(9) == 11
#     record(10)
#     record(2)
#     assert record(4) == 11
#
#
# def test_record_got_beaten(record):
#     assert record(4) == 11
#     record(3)
#     record(12)  # new max
#     assert record(4) == 12
#     record(5)
#     record(16)  # new max
#     assert record(4) == 16
#
#
# def test_record_got_beaten_negative_values():
#     record = RecordScore()
#     record(-5)
#     assert record(-4) == -4
#     assert record(-6) == -4
#     assert record(-2) == -2
#
# import pytest
#
# from wc import get_belt
#
#
# @pytest.mark.parametrize("input_argument, expected_return", [
#     (0, None),
#     (9, None),
#     (10, 'white'),
#     (48, 'white'),
#     (50, 'yellow'),
#     (101, 'orange'),
#     (249, 'green'),
#     (250, 'blue'),
#     (251, 'blue'),
#     (400, 'brown'),
#     (599, 'brown'),
#     (600, 'black'),
#     (788, 'black'),
#     (800, 'paneled'),
#     (999, 'paneled'),
#     (1000, 'red'),
#     (1200, 'red'),
# ])
# def test_get_belt(input_argument, expected_return):
#     assert get_belt(input_argument) == expected_return
# from datetime import datetime
#
# import pytest
#
# from wc import within_schedule
#
#
# def test_too_late_aus():
#     # local hours [15, 23, 8]
#     dt = datetime(2018, 4, 18, 13, 28)
#     timezones = ['Europe/Madrid', 'Australia/Sydney', 'America/Chicago']
#     assert not within_schedule(dt, *timezones)
#
#
# def test_all_good_aus_just_in_time_summertime():
#     # local hours [14, 22, 7]
#     dt = datetime(2018, 4, 18, 12, 28)
#     timezones = ['Europe/Madrid', 'Australia/Sydney', 'America/Chicago']
#     assert within_schedule(dt, *timezones)
#
#
# def test_change_winter_time_aus_now_too_late():
#     # local hours [14, 23, 7]
#     dt = datetime(2018, 10, 18, 12, 28)
#     timezones = ['Europe/Madrid', 'Australia/Sydney', 'America/Chicago']
#     assert not within_schedule(dt, *timezones)
#
#
# def test_too_late_for_chicago():
#     # local hours [8, 16, 1]
#     dt = datetime(2018, 4, 18, 6, 45)
#     timezones = ['Europe/Madrid', 'Australia/Sydney', 'America/Chicago']
#     assert not within_schedule(dt, *timezones)
#
#
# def test_wrong_timezone():
#     dt = datetime(2018, 4, 18, 12, 28)
#     timezones = ['Europe/Madrid', 'bogus']
#     with pytest.raises(ValueError):
#         within_schedule(dt, *timezones)
#
# import pytest
#
# from wc import common_languages
#
#
# @pytest.fixture()
# def programmers():
#     return dict(bob=['JS', 'PHP', 'Python', 'Perl', 'Java'],
#                 tim=['Python', 'Haskell', 'C++', 'JS'],
#                 sara=['Perl', 'C', 'Java', 'Python', 'JS'],
#                 paul=['C++', 'JS', 'Python'])
#
#
# def test_common_languages(programmers):
#     expected = ['JS', 'Python']
#     actual = common_languages(programmers)
#     assert sorted(list(actual)) == expected
#
#
# def test_adding_programmer_without_js(programmers):
#     programmers['sue'] = ['Scala', 'Python']
#     expected = ['Python']
#     actual = common_languages(programmers)
#     assert list(actual) == expected
#
#
# def test_adding_programmer_without_js_nor_python(programmers):
#     programmers['fabio'] = ['PHP']
#     expected = []
#     actual = common_languages(programmers)
#     assert list(actual) == expected
#
#
# def test_common_languages_adding_new_common_language(programmers):
#     programmers['bob'].append('C++')
#     programmers['sara'].append('C++')
#     expected = ['C++', 'JS', 'Python']
#     actual = common_languages(programmers)
#     assert sorted(list(actual)) == expected
#
# from wc import get_csv, create_user_bar_chart
#
#
# # making sure to call requests just once!
# content = get_csv()
#
# expected_output = """Africa/Algiers       | ++
# Africa/Cairo         | +
# Africa/Monrovia      | +
# Africa/Nairobi       | ++++
# America/Buenos_Aires | +
# America/Chicago      | ++++++++++++++
# America/Denver       | ++++
# America/Fortaleza    | +
# America/Los_Angeles  | +++++++++++++++++++++++++++++++++++
# America/Manaus       | +
# America/Mexico_City  | +++
# America/New_York     | +++++++++++++++++++++++++++
# America/Regina       | +
# America/Santiago     | +
# America/Sao_Paulo    | ++++
# Asia/Amman           | +
# Asia/Bangkok         | +
# Asia/Chongqing       | ++++
# Asia/Dhaka           | +
# Asia/Istanbul        | ++
# Asia/Jerusalem       | +
# Asia/Kolkata         | +++++++++++++
# Asia/Kuala_Lumpur    | +
# Asia/Muscat          | +
# Asia/Taipei          | +
# Australia/Brisbane   | +
# Australia/Canberra   | ++++++
# Australia/Perth      | +
# Europe/Amsterdam     | ++++++++++++++
# Europe/Athens        | ++
# Europe/Belgrade      | +
# Europe/Helsinki      | +
# Europe/London        | ++++++++++++
# Europe/Moscow        | ++
# Europe/Warsaw        | ++
# Pacific/Honolulu     | +
# """.splitlines()
#
#
# def test_output(capfd):
#     create_user_bar_chart(content)
#     actual_output = [line.strip().replace(' ', '') for line in
#                      capfd.readouterr()[0].splitlines()]
#
#     for line in expected_output:
#         assert line.strip().replace(' ', '') in actual_output, \
#                f'{line} not in {actual_output}'

# from wc import (tweets, filter_tweets_on_polarity,
#                            order_tweets_by_polarity)
#
#
# def test_filter_tweets_keep_positive():
#     actual = filter_tweets_on_polarity(tweets)
#     expected = tweets[1:4]
#     assert actual == expected
#
#
# def test_filter_tweets_keep_negative():
#     actual = filter_tweets_on_polarity(tweets, keep_positive=False)
#     expected = [tweets[0], tweets[-1]]
#     assert actual == expected
#
#
# def test_order_tweets_positive_highest():
#     actual = [tweet.polarity for tweet in order_tweets_by_polarity(tweets)]
#     expected = [1.0, 0.8, 0.125, -0.19999999999999998,
#                 -0.3333333333333333]
#     assert actual == expected
#
#
# def test_order_tweets_negative_highest():
#     actual = [tweet.polarity for tweet in
#               order_tweets_by_polarity(tweets, positive_highest=False)]
#     expected = [-0.3333333333333333, -0.19999999999999998,
#                 0.125, 0.8, 1.0]
#     assert actual == expected
#
# from wc import Score
#
#
# def test_enum_content():
#     assert list(Score) == [Score.BEGINNER, Score.INTERMEDIATE,
#                            Score.ADVANCED, Score.CHEATED]
#
#
# def test_equality_comparison():
#     assert Score.BEGINNER is Score.BEGINNER
#     assert Score.INTERMEDIATE is not Score.ADVANCED
#
#
# def test_str_using_thumbsup():
#     assert str(Score.BEGINNER) == 'BEGINNER => 👍👍'
#     assert str(Score.INTERMEDIATE) == 'INTERMEDIATE => 👍👍👍'
#     assert str(Score.ADVANCED) == 'ADVANCED => 👍👍👍👍'
#     assert str(Score.CHEATED) == 'CHEATED => 👍'
#
#
# def test_average():
#     assert Score.average() == 2.5
# from wc import flatten
#
#
# def test_flatten_various_levels():
#     inp = [1, [2, 3], [4, 5, [6, 7, [8, 9, 10]]]]
#     expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#     assert list(flatten(inp)) == expected
#
#
# def test_flatten_various_levels_different_contant():
#     inp = [1, 2, [3, 4], [5, [6, 7]], [8, [9, [10]]],
#            [11, [12, 13], [14, [15, 16, [17, 18, [19, 20]]]]]]
#     expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,
#                 14, 15, 16, 17, 18, 19, 20]
#     assert list(flatten(inp)) == expected
#
#
# def test_flatten_ints_and_chars():
#     inp = ['a', 'b', [1, 2, 3],
#            ['c', 'd', ['e', 'f', ['g', 'h']]],
#            [4, [5, 6, [7, [8]]]]]
#     expected = ['a', 'b', 1, 2, 3, 'c', 'd', 'e', 'f', 'g',
#                 'h', 4, 5, 6, 7, 8]
#     assert list(flatten(inp)) == expected
#
#
# def test_works_with_tuple_as_well():
#     inp = [1, (2, 3), [(4, 5), [6, 7, [8, 9, 10]]]]
#     expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#     assert list(flatten(inp)) == expected
# import pytest
#
# from wc import rgb_to_hex
#
#
# @pytest.mark.parametrize("rgb, hex_", [
#     # https://www.rapidtables.com/web/color/RGB_Color.html
#     ((0, 0, 0), '#000000'),  # black
#     ((255, 255, 255), '#FFFFFF'),  # white
#     ((255, 0, 0), '#FF0000'),  # red
#     ((0, 255, 0), '#00FF00'),  # lime
#     ((0, 0, 255), '#0000FF'),  # blue
#     ((255, 255, 0), '#FFFF00'),  # yellow
#     ((0, 255, 255), '#00FFFF'),  # cyan / aqua
#     ((255, 0, 255), '#FF00FF'),  # magenta / fuchsia
#     ((192, 192, 192), '#C0C0C0'),  # silver
#     ((128, 128, 128), '#808080'),  # gray
#     ((128, 0, 0), '#800000'),  # maroon
#     ((128, 128, 0), '#808000'),  # olive
#     ((0, 128, 0), '#008000'),  # green
#     ((128, 0, 128), '#800080'),  # purple
#     ((0, 128, 128), '#008080'),  # teal
#     ((0, 0, 128), '#000080'),  # navy
# ])
# def test_rgb_to_hex(rgb, hex_):
#     assert rgb_to_hex(rgb) == hex_
#
#
# def test_wrong_values():
#     with pytest.raises(ValueError):
#         rgb_to_hex((-1, 100, 100))
#         rgb_to_hex((100, 300, 200))
#         rgb_to_hex((100, 200, 256))
#
# import pytest
#
# from wc import romanize
#
# @pytest.mark.parametrize("number, numeral", [
#     (1000, 'M'),
#     (500, 'D'),
#     (100, 'C'),
#     (50, 'L'),
#     (10, 'X'),
#     (5, 'V'),
#     (1, 'I'),
#     (177, 'CLXXVII'),
#     (244, 'CCXLIV'),
#     (87, 'LXXXVII'),  # Bite LXXXVII
#     (1033, 'MXXXIII'),
#     (997, 'CMXCVII'),
#     (3999, 'MMMCMXCIX'),
#     (13, 'XIII'),
#     (777, 'DCCLXXVII'),
#     (1652, 'MDCLII'),
#     (1981, 'MCMLXXXI'),
#     (2018, 'MMXVIII'),
#     (3500, 'MMMD'),
# ])
# def test_romanize(number, numeral):
#     assert romanize(number) == numeral
#
#
# def test_boundaries():
#     with pytest.raises(ValueError):
#         romanize('string')
#         romanize(-1)
#         romanize(0)
#         romanize(4000)
#         romanize(10000)
#
# from wc import (get_every_nth_state, get_state_abbrev,
#                     get_longest_state, combine_state_names_and_abbreviations,
#                     states, us_state_abbrev, NOT_FOUND)
#
#
# def test_get_every_nth_state():
#     expected = ['Massachusetts', 'Missouri', 'Hawaii',
#                 'Vermont', 'Delaware']
#     assert list(get_every_nth_state()) == expected
#     expected = ['Missouri', 'Vermont']
#     assert list(get_every_nth_state(n=20)) == expected
#
#
# def test_get_state_abbrev():
#     assert get_state_abbrev('Illinois') == 'IL'
#     assert get_state_abbrev('North Dakota') == 'ND'
#     assert get_state_abbrev('bogus') == NOT_FOUND
#
#
# def test_get_longest_state():
#     # depending the direction of the sort (reversed or not)
#     # both North and South Carolina are correct
#     possible_answers = ('North Carolina', 'South Carolina')
#     assert get_longest_state(us_state_abbrev) in possible_answers
#     assert get_longest_state(states) in possible_answers
#
#
# def test_combine_state_names_and_abbreviations():
#     expected = ['AK', 'AL', 'AR', 'AZ', 'CA', 'CO', 'CT', 'DE', 'FL', 'GA',
#                 'South Dakota', 'Tennessee', 'Texas', 'Utah',
#                 'Vermont', 'Virginia', 'Washington', 'West Virginia',
#                 'Wisconsin', 'Wyoming']
#     assert combine_state_names_and_abbreviations() == expected
#
# import pytest
#
# from wc import (get_season_csv_file,
#                        get_num_words_spoken_by_character_per_episode)
#
#
# @pytest.fixture(scope="module")
# def words_spoken_s1():
#     # module scope to not call requests for every test function
#     content = get_season_csv_file(season=1)
#     return get_num_words_spoken_by_character_per_episode(content)
#
#
# @pytest.fixture(scope="module")
# def words_spoken_s5():
#     content = get_season_csv_file(season=5)
#     return get_num_words_spoken_by_character_per_episode(content)
#
#
# def test_get_words_spoken_season1_stan(words_spoken_s1):
#     expected = [('4', 615), ('6', 572), ('5', 514)]
#     assert words_spoken_s1['Stan'].most_common()[:3] == expected
#
#
# def test_get_words_spoken_season1_cartman(words_spoken_s1):
#     expected = [('1', 735), ('10', 669), ('13', 621)]
#     alt_expected = [('1', 738), ('10', 669), ('13', 621)]
#     assert words_spoken_s1['Cartman'].most_common()[:3] in (expected,
#                                                             alt_expected)
#
#
# def test_get_words_spoken_season1_cartman_least_talkative(words_spoken_s1):
#     expected = [('11', 285), ('6', 264), ('4', 244)]
#     assert words_spoken_s1['Cartman'].most_common()[-3:] == expected
#
# def get_words_spoken_non_existing_character(words_spoken_s1):
#     assert words_spoken_s1['bogus'].most_common() == []
#
#
# # let's look at another season and other characters
#
# def test_get_words_spoken_season5_sheila(words_spoken_s5):
#     expected = [('11', 295), ('6', 212), ('7', 52)]
#     assert words_spoken_s5['Sheila'].most_common()[:3] == expected
#
#
# def test_get_words_spoken_season5_choksondik(words_spoken_s5):
#     expected = [('7', 749), ('10', 131), ('1', 129)]
#     alt_expected = [('7', 749), ('10', 130), ('1', 129)]  # no comma
#     assert words_spoken_s5['Ms. Choksondik'].most_common()[:3] in (
#         expected,
#         alt_expected)
#
# from datetime import timedelta
#
# import pytest
#
# from wc import pretty_date, NOW
#
#
# def n_days_ago_str(days):
#     return (NOW - timedelta(days=days)).strftime('%m/%d/%y')
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (NOW - timedelta(seconds=2), 'just now'),
#     (NOW - timedelta(seconds=9), 'just now'),
#     (NOW - timedelta(seconds=10), '10 seconds ago'),
#     (NOW - timedelta(seconds=59), '59 seconds ago'),
#     (NOW - timedelta(minutes=1), 'a minute ago'),
#     (NOW - timedelta(minutes=1, seconds=40), 'a minute ago'),
#     (NOW - timedelta(minutes=2), '2 minutes ago'),
#     (NOW - timedelta(minutes=59), '59 minutes ago'),
#     (NOW - timedelta(hours=1), 'an hour ago'),
#     (NOW - timedelta(hours=2), '2 hours ago'),
#     (NOW - timedelta(hours=23), '23 hours ago'),
#     (NOW - timedelta(hours=24), 'yesterday'),
#     (NOW - timedelta(hours=47), 'yesterday'),
#     (NOW - timedelta(days=1), 'yesterday'),
#     (NOW - timedelta(days=2), n_days_ago_str(2)),
#     (NOW - timedelta(days=7), n_days_ago_str(7)),
#     (NOW - timedelta(days=100), n_days_ago_str(100)),
#     (NOW - timedelta(days=365), n_days_ago_str(365)),
# ])
# def test_pretty_date(arg, expected):
#     assert pretty_date(arg) == expected
#
#
# def test_input_variable_of_wrong_type():
#     with pytest.raises(ValueError):
#         pretty_date(123)
#
#
# def test_input_variable_future_date():
#     with pytest.raises(ValueError):
#         pretty_date(NOW + timedelta(days=1))
#
# from datetime import date
#
# import pytest
#
# from wc import BirthdayDict, MSG
#
#
# @pytest.fixture(scope='module')
# def bd():
#     """This creates a bday dict that can be shared among the tests
#        (scope = module)"""
#     return BirthdayDict()
#
#
# def test_2_bdays_different_dates_not_print_msg(bd, capfd):
#     bd['bob'] = date(1987, 6, 15)
#     bd['tim'] = date(1984, 7, 15)
#     output = capfd.readouterr()[0].strip()
#     assert not output.strip()
#
#
# def test_another_bday_same_yymmdd_print_msg(bd, capfd):
#     bd['mary'] = date(1987, 6, 15)
#     output = capfd.readouterr()[0].strip()
#     assert output == MSG.format('mary')  # exactly the same as bob
#
#
# def test_another_bday_same_yymm_diff_day_not_print_msg(bd, capfd):
#     # not a bday match
#     bd['sara'] = date(1987, 6, 14)
#     output = capfd.readouterr()[0].strip()
#     assert not output.strip()
#
#
# def test_another_bday_same_mmdd_diff_year_print_msg(bd, capfd):
#     # if same day and month, but different year = match
#     bd['mike'] = date(1981, 7, 15)  # same as tim, except year
#     output = capfd.readouterr()[0].strip()
#     assert output == MSG.format('mike')
#
# import pytest
#
# from wc import get_us_bank_holidays
#
#
# holidays = get_us_bank_holidays()
#
#
# @pytest.mark.parametrize("month, holiday", [
#     ("01", ["New Year's Day", "Martin Luther King Jr. Day"]),
#     ("02", ["Presidents' Day"]),
#     ("04", ["Emancipation Day"]),
#     ("05", ["Mother's Day", "Memorial Day"]),
#     ("06", ["Father's Day"]),
#     ("07", ["Independence Day"]),
#     ("09", ["Labor Day"]),
#     ("10", ["Columbus Day"]),
#     ("11", ["Veterans Day", "Thanksgiving", "Day after Thanksgiving"]),
#     ("12", ["Christmas Day"]),
# ])
# def test_get_us_bank_holidays(month, holiday):
#     assert holidays.get(month) == holiday

# from itertools import islice
#
# import pytest
#
# from wc import sequence_generator
#
#
# @pytest.fixture
# def gen():
#     """Return a fresh new generator object for each test"""
#     return sequence_generator()
#
#
# def test_first_ten_first_round(gen):
#     expected = [1, 'A', 2, 'B', 3, 'C', 4, 'D', 5, 'E']
#     # generators == use islice, a regular slicing on a list object == hang
#     # because it tries to load in an infinite iterator = not good.
#     # don't believe me? change the line below to: `actual = list(gen)[:10]`
#     actual = list(islice(gen, 10))
#     assert expected == actual
#
#
# def test_first_ten_second_round(gen):
#     expected = [1, 'A', 2, 'B', 3, 'C', 4, 'D', 5, 'E']
#     actual = list(islice(gen, 52, 62))  # zero-based
#     assert expected == actual
#
#
# def test_last_ten_third_round(gen):
#     expected = [22, 'V', 23, 'W', 24, 'X', 25, 'Y', 26, 'Z']
#     actual = list(islice(gen, 146, 156))
#     assert expected == actual
#
# import json
# from unittest.mock import patch, Mock
#
# import requests
#
# from wc import get_ip_country
#
#
# @patch.object(requests, 'get')
# def test_ipinfo_mexican_ip(mockget):
#     # hardcoding a requests response
#     content = (b'{\n  "ip": "187.190.38.36",\n  "hostname": "domain.net",\n'
#                b'  "city": "Mexico City",\n  "region": "Mexico City",\n  '
#                b'"country": "MX",\n ' b'"loc": "11.0000,-00.1111",\n  '
#                b'"postal": "12345",\n  "org": "some org"\n}')
#     mockget.return_value = Mock(content=content,
#                                 text=content.decode("utf-8"),
#                                 json=lambda: json.loads(content),
#                                 status_code=200)
#     assert get_ip_country('187.190.38.36') == 'MX'
#
#
# @patch.object(requests, 'get')
# def test_ipinfo_japan_ip(mockget):
#     # and another IP in Japan
#     content = (b'{\n  "ip": "185.161.200.10",\n  "city": "Tokyo",\n  '
#                b'"region": "Tokyo",\n ' b'"country": "JP",\n  "loc": '
#                b'"00.1111,11.0000",\n  "postal": "123-4567",\n  '
#                b'"org": "some other org"\n}')
#     mockget.return_value = Mock(content=content,
#                                 text=content.decode("utf-8"),
#                                 json=lambda: json.loads(content),
#                                 status_code=200)
#     assert get_ip_country('185.161.200.10') == 'JP'
#
# import pytest
#
# from wc import extract_non_ascii_words
#
#
# @pytest.mark.parametrize("phrase, expected", [
#     ('An preost wes on leoden, Laȝamon was ihoten', ['Laȝamon']),
#     ('He wes Leovenaðes sone -- liðe him be Drihten', ['Leovenaðes', 'liðe']),
#     ('He wonede at Ernleȝe at æðelen are chirechen', ['Ernleȝe', 'æðelen']),
#     ('Uppen Sevarne staþe sel þar him þuhte', ['staþe', 'þar', 'þuhte']),
#     ('Onfest Radestone, þer he bock radde', ['þer']),
#     ('Fichier non trouvé', ['trouvé']),
#     ('Over \u0e55\u0e57 57 flavours', ['๕๗']),
#     ('Sí ... habrá que saber algo de Unicode', ['Sí', 'habrá']),
#     ('This string only contains ascii words', []),
# ])
# def test_extract_non_ascii_words(phrase, expected):
#     assert extract_non_ascii_words(phrase) == expected
#
# import pytest
#
# from wc import Color
#
#
# @pytest.mark.parametrize("color, expected", [
#     ("white", (255, 255, 255)),
#     ("black", (0, 0, 0)),
#     ("blue", (0, 0, 255)),
#     ("red", (255, 0, 0)),
#     ("green", (0, 128, 0)),
#     ("orange", (255, 128, 0)),
#     ("puke", None),
# ])
# def test_color_class(color, expected):
#     c = Color(color)
#     assert c.rgb == expected
#
#
# @pytest.mark.parametrize("rgb, expected", [
#     ((255, 255, 255), "#ffffff"),
#     ((0, 0, 0), "#000000"),
#     ((0, 0, 255), "#0000ff"),
#     ((255, 0, 0), "#ff0000"),
#     ((0, 128, 0), "#008000"),
#     ((255, 128, 0), "#ff8000"),
# ])
# def test_color_staticmethod_rgb2hex(rgb, expected):
#     assert Color.rgb2hex(rgb) == expected
#
#
# @pytest.mark.parametrize("rgb", [
#     ("puke"),
#     ("0, 0, 0"),
#     ((0, -5, 255)),
#     ((256, 0, 0)),
# ])
#
# def test_color_rgb2hex_bad_value(rgb):
#     with pytest.raises(ValueError):
#         Color.rgb2hex(rgb)
#
#
# @pytest.mark.parametrize("hex, expected", [
#     ("#ffffff", (255, 255, 255)),
#     ("#000000", (0, 0, 0)),
#     ("#0000ff", (0, 0, 255)),
#     ("#ff0000", (255, 0, 0)),
#     ("#008000", (0, 128, 0)),
#     ("#ff8000", (255, 128, 0)),
# ])
# def test_color_staticmethod_hex2rgb(hex, expected):
#     assert Color.hex2rgb(hex) == expected
#
#
# @pytest.mark.parametrize("value", [
#     ("puke"),
#     ("#ccc"),
#     ("#stopit"),
#     ("pink"),
# ])
# def test_color_hex2rgb_bad_value(value):
#     with pytest.raises(ValueError):
#         Color.hex2rgb(value)
#
#
# def test_color_string_output():
#     color = Color("brown")
#     assert str(color) == "(165, 42, 42)"
#
#
# def test_color_repr_output():
#     color = Color("brown")
#     assert repr(color) == "Color('brown')"
#
#
# def test_unknown_color():
#     color = Color("puke green")
#     assert str(color) == "Unknown"

#
# import os
# from pathlib import Path
# from tempfile import TemporaryDirectory
#
# import pytest
#
# from wc import get_files
#
# TMP = Path(os.getenv("TMP", "/tmp"))
#
#
# @pytest.mark.parametrize("byte_sizes, size_in_kb, expected", [
#     ([800, 1000, 1200], 1, ['1200']),
#     ([1024, 1025], 1, ['1024', '1025']),
#     ([1024, 1025], 1.026, []),
#     ([1000, 1300, 1777, 900], 1.25, ['1300', '1777']),
#     ([1024, 2047, 2048, 2500], 2, ['2048', '2500']),
# ])
# def test_get_files(byte_sizes, size_in_kb, expected):
#     with TemporaryDirectory(dir=TMP) as dirname:
#         for size in byte_sizes:
#             with open(os.path.join(dirname, str(size)), 'wb') as f:
#                 f.write(os.urandom(size))
#
#         actual = [os.path.basename(fi) for fi in
#                   get_files(dirname, size_in_kb)]
#         assert sorted(actual) == sorted(expected)
#
# import pytest
#
# from wc import strip_range
#
#
# TEXTS = ['Hello world', 'Welcome to PyBites',
#          'Decorators for fun and profit',
#          'Hello world Hello']
#
#
# @pytest.mark.parametrize("start, end, arg, expected", [
#     (3, 5, TEXTS[0], 'Hel.. world'),
#     (4, 8, TEXTS[0], 'Hell....rld'),
#     (0, 3, TEXTS[1], '...come to PyBites'),
#     (-1, 3, TEXTS[1], '...come to PyBites'),
#     (0, -1, TEXTS[1], 'Welcome to PyBites'),
#     (5, 10, TEXTS[2], 'Decor..... for fun and profit'),
#     (100, 110, TEXTS[2], 'Decorators for fun and profit'),
#     (20, 100, TEXTS[2], 'Decorators for fun a.........'),
#     (3, 5, TEXTS[3], 'Hel.. world Hello'),
# ])
# def test_strip_range(start, end, arg, expected):
#     @strip_range(start, end)
#     def gen_output(text):
#         return text
#     actual = gen_output(text=arg)
#     assert actual == expected
#
# from wc import get_duplicate_indices
#
#
# def test_get_duplicate_indices_docstring():
#     words = ['is', 'it', 'true', 'or', 'is', 'it', 'not']
#     assert get_duplicate_indices(words) == [0, 1]
#
#
# def test_get_duplicate_indices_bite_text():
#     words = ['this', 'is', 'a', 'new', 'bite', 'I', 'hope', 'this',
#              'bite', 'will', 'teach', 'you', 'something', 'new']
#     assert get_duplicate_indices(words) == [0, 3, 4]
#
#
# def test_get_duplicate_indices_another_text():
#     # keeping it simple with split on space, so lists != lists.
#     words = ('List comprehensions provide a concise way to create '
#              'lists. Common applications are to make new lists where '
#              'each element is the result of some operations applied '
#              'to each member of another sequence or iterable, or to '
#              'create a subsequence of those elements that satisfy a '
#              'certain condition').split()
#     assert get_duplicate_indices(words) == [3, 6, 7, 17, 22, 32]
#
# from wc import generate_xmas_tree
#
# default_tree = """
#          *
#         ***
#        *****
#       *******
#      *********
#     ***********
#    *************
#   ***************
#  *****************
# *******************
# """
# smaller_tree = """
#   *
#  ***
# *****
# """
#
#
# def test_height_xmas_tree():
#     assert len(generate_xmas_tree().split('\n')) == 10  # default arg
#     assert len(generate_xmas_tree(5).split('\n')) == 5
#     assert len(generate_xmas_tree(20).split('\n')) == 20
#
#
# def test_num_stars_used():
#     assert generate_xmas_tree(3).count('*') == 9
#     assert generate_xmas_tree(5).count('*') == 25
#     assert generate_xmas_tree(20).count('*') == 400
#
#
# def test_outputs():
#     actual_tree = generate_xmas_tree().strip('\n').split('\n')
#     expected_tree = default_tree.strip('\n').split('\n')
#     for i, j in zip(actual_tree, expected_tree):
#         assert i.rstrip() == j.rstrip()
#
#     actual_tree = generate_xmas_tree(3).strip('\n').split('\n')
#     expected_tree = smaller_tree.strip('\n').split('\n')
#     for i, j in zip(actual_tree, expected_tree):
#         assert i.rstrip() == j.rstrip()
# from wc import Vehicle, Car, Motorbike
#
#
# def test_vehicle_description():
#     v = Vehicle("Generic", "ModelX", 4)
#     assert v.description() == "Generic ModelX with 4 wheels"
#
#
# def test_car_inherits_vehicle():
#     c = Car("Toyota", "Corolla", 4, 4)
#     assert c.brand == "Toyota"
#     assert c.model == "Corolla"
#     assert c.wheels == 4
#     assert c.doors == 4
#     assert c.honk() == "Beep beep!"
#     assert c.description() == "Toyota Corolla with 4 wheels"
#
#
# def test_motorbike_inherits_vehicle():
#     m = Motorbike("Yamaha", "R3", 2, 321)
#     assert m.brand == "Yamaha"
#     assert m.model == "R3"
#     assert m.wheels == 2
#     assert m.engine_cc == 321
#     assert m.rev_engine() == "Yamaha R3 with 2 wheels goes Vroom vroom!"
#     assert m.description() == "Yamaha R3 with 2 wheels`"
#
# import pytest
#
# from wc import is_anagram
#
#
# @pytest.mark.parametrize("word1, word2", [
#     ("rail safety", "fairy tales"),
#     ("roast beef", "eat for BSE"),
#     # An anagram which means the opposite of its subject is
#     # called an "antigram". For example:
#     ("restful", "fluster"),
#     ("funeral", "real fun"),
#     ("adultery", "true lady"),
#     ("customers", "store scum"),
#     ("forty five", "over fifty"),
#     # They can sometimes change from a proper noun or personal
#     # name into an appropriate sentence:
#     ("William Shakespeare", "I am a weakish speller"),
#     ("Madam Curie", "Radium came"),
# ])
# def test_is_anagram(word1, word2):
#     assert is_anagram(word1, word2)
#
#
# @pytest.mark.parametrize("word1, word2", [
#     ("rail safety", "fairy fun"),
#     ("roast beef", "eat for ME"),
#     ("restful", "fluester"),
#     ("funeral", "real funny"),
#     ("adultery", "true ladie"),
#     ("customers", "store scam"),
#     ("forty five", "over fifty1"),
#     ("William Shakespeare", "I am a strong speller"),
#     ("Madam Curie", "Radium come"),
# ])
# def test_is_not_anagram(word1, word2):
#     assert not is_anagram(word1, word2)
#
# from wc import get_friend_with_most_friends, friendships
#
# def test_default_friendships_list():
#     user, friends = get_friend_with_most_friends(friendships)
#     assert user == 'sara'
#     assert sorted(list(friends)) == ['joyce', 'kevin', 'nick', 'rod']
#
#
# def test_different_friendships_list():
#     friendships = [(0, 1), (0, 2), (1, 2), (1, 6), (2, 3),
#                    (3, 4), (4, 6), (5, 6), (5, 7), (5, 9),
#                    (6, 7), (6, 8), (6, 9)]
#     user, friends = get_friend_with_most_friends(friendships)
#     assert user == 'joyce'
#     assert sorted(list(friends)) == ['beverly', 'julian', 'kevin', 'nick',
#                                      'rod', 'sara']
#
#
# def test_friendships_list_with_duplicate_names():
#     names = 'bob bob tim tim julian julian'.split()
#     ids = range(len(names))
#     users = dict(zip(ids, names))
#
#     friendships = [(0, 1), (0, 2), (0, 4), (0, 5), (1, 3),
#                    (2, 4), (4, 5)]
#     user, friends = get_friend_with_most_friends(friendships, users=users)
#     assert user == 'bob'
#     assert sorted(list(friends)) == ['bob', 'julian', 'julian', 'tim']


#
# import pytest
#
# from wc import get_top_books, load_page
#
#
# @pytest.fixture(scope='module')
# def content():
#     """Load content once for all test"""
#     return load_page()
#
#
# def test_return(content):
#     books = get_top_books(content=content)
#     assert len(books) == 16
#     assert type(books) == list
#     assert all(type(book) == tuple for book in books)
#
#
# @pytest.mark.parametrize("title, count", [
#   ('Man’s Search For Meaning', 6),
#   ('Tao Te Ching', 5),
#   (('The 4-Hour Workweek: Escape the 9-5, '
#     'Live Anywhere and Join the New Rich'), 4),
#   ('The Fountainhead', 4),
#   ('Sapiens: A Brief History of Humankind', 4),
#   ('The Better Angels of our Nature: Why Violence Has Declined', 3),
#   ('The Beginning of Infinity: Explanations That Transform the World', 3),
#   (('The War of Art: Break Through the Blocks and Win Your '
#     'Inner Creative Battles'), 3),
#   ('The Hero with a Thousand Faces', 3),
#   ('Poor Charlie’s Almanack', 3),
#   ('The Chronicles of Narnia', 3),
#   ('The Selfish Gene', 3),
#   ('Tools of Titans', 3),
#   ('Song of Solomon', 3),
#   ('The Alchemist', 3),
# ])
# def test_counts(content, title, count):
#     books = get_top_books(content=content)
#     assert (title, count) in books
#
# import pytest
#
# from wc import get_ordinal_suffix
#
#
# @pytest.mark.parametrize("input_argument, expected_return", [
#     (0, '0th'),
#     (1, '1st'),
#     (2, '2nd'),
#     (3, '3rd'),
#     (4, '4th'),
#     (9, '9th'),
#     (10, '10th'),
#     (11, '11th'),
#     (12, '12th'),
#     (13, '13th'),
#     (20, '20th'),
#     (21, '21st'),
#     (22, '22nd'),
#     (23, '23rd'),
#     (24, '24th'),
#     (25, '25th'),
#     (30, '30th'),
#     (50, '50th'),
#     (51, '51st'),
#     (52, '52nd'),
#     (53, '53rd'),
#     (54, '54th'),
#     (55, '55th'),
#     (99, '99th'),
#     (100, '100th'),
#     (101, '101st'),
#     (102, '102nd'),
#     (103, '103rd'),
#     (104, '104th'),
#     (110, '110th'),
#     (111, '111th'),
#     (1001, '1001st'),
#     (1003, '1003rd'),
#     (1111, '1111th'),
# ])
# def test_ordinal(input_argument, expected_return):
#     assert get_ordinal_suffix(input_argument) == expected_return
# from datetime import datetime
# from itertools import compress
# import inspect
# import re
#


#
# import pytest
#
# from wc import count_down
#
# DEFAULT_EXPECTED_OUTPUT = '1234\n123\n12\n1\n'
#
#
# def test_code_uses_singledispatch_decorator():
#     assert '@singledispatch' in inspect.getsource(count_down)
#
#
# @pytest.mark.parametrize("input_argument", [
#     '1234',
#     1234,
#     [1, 2, 3, 4],
#     ['1', '2', '3', '4'],
#     (1, 2, 3, 4),
#     ('1', '2', '3', '4'),
#     {1: 'one', 2: 'two', 3: 'three', 4: 'four'},
#     {'1': 'one', '2': 'two', '3': 'three', '4': 'four'},
#     range(1, 5),
#     {x for x in range(1, 5)},
# ])
# def test_count_down_good_inputs(input_argument, capfd):
#     count_down(input_argument)
#     output = capfd.readouterr()[0]
#     assert output == DEFAULT_EXPECTED_OUTPUT
#
#
# @pytest.mark.parametrize("input_argument", [
#     compress([1, 2, 3, 4], [1, 1, 1, 1]),
#     datetime(2018, 4, 21),
#     re.compile(r'\d{4}'),
# ])
# def test_count_down_bad_inputs(input_argument, capfd):
#     with pytest.raises(ValueError):
#         count_down(input_argument)
#
#
# def test_count_down_float(capfd):
#     expected = '12.34\n12.3\n12.\n12\n1\n'
#     number = 12.34
#     count_down(number)
#     output = capfd.readouterr()[0]
#     assert output == expected



# from wc import (_cap_str_to_mln_float,
#                     get_stock_symbol_with_highest_cap,
#                     get_industry_cap,
#                     get_sectors_with_max_and_min_stocks)
#
#
# def test_cap_str_to_mln_float():
#     assert _cap_str_to_mln_float('n/a') == 0
#     assert _cap_str_to_mln_float('$100.45M') == 100.45
#     assert _cap_str_to_mln_float('$20.9B') == 20900
#
#
# def test_get_stock_symbol_with_highest_cap():
#     assert get_stock_symbol_with_highest_cap() == 'JNJ'
#
#
# def test_get_industry_cap():
#     assert get_industry_cap("Business Services") == 368853.27
#     assert get_industry_cap("Real Estate Investment Trusts") == 243295.36
#
#
# def test_get_sectors_with_max_and_min_stocks():
#     assert get_sectors_with_max_and_min_stocks() == ('Finance',
#                                                      'Transportation')

#
# import pytest
#
# from wc import get_word_max_vowels
#
# paragraphs = [
#     ("Python is an easy to learn, powerful programming language."
#      "It has efficient high-level data structures and a simple "
#      "but effective approach to object-oriented programming. "
#      "Python’s elegant syntax and dynamic typing, together with "
#      "its interpreted nature, make it an ideal language for "
#      "scripting and rapid application development in many areas "
#      "on most platforms."),
#     ("The Python interpreter and the extensive standard library "
#      "are freely available in source or binary form for all major "
#      "platforms from the Python Web site, https://www.python.org/, "
#      "and may be freely distributed. The same site also contains "
#      "distributions of and pointers to many free third party Python "
#      "modules, programs and tools, and additional documentation."),
#     ("The Python interpreter is easily extended with new functions "
#      "and data types implemented in C or C++ (or other languages "
#      "callable from C). Python is also suitable as an extension "
#      "language for customizable applications."),
#     ("This tutorial introduces the reader informally to the basic "
#      "concepts and features of the Python language and system. "
#      "It helps to have a Python interpreter handy for hands-on "
#      "experience, but all examples are self-contained, so the "
#      "tutorial can be read off-line as well."),
#     ("For a description of standard objects and modules, see The "
#      "Python Standard Library. The Python Language Reference gives "
#      "a more formal definition of the language. To write extensions "
#      "in C or C++, read Extending and Embedding the Python "
#      "Interpreter and Python/C API Reference Manual. There are "
#      "also several books covering Python in depth."),
#     ("This tutorial does not attempt to be comprehensive and cover "
#      "every single feature, or even every commonly used feature. "
#      "Instead, it introduces many of Python’s most noteworthy "
#      "features, and will give you a good idea of the language’s "
#      "flavor and style. After reading it, you will be able to read and "
#      "write Python modules and programs, and you will be ready to "
#      "learn more about the various Python library modules described "
#      "in The Python Standard Library."),
#     ("This tutorial does not attempt to be COMPREHENSIVE and cover "
#      "every single feature, or even every commonly used feature. "
#      "Instead, it introduces many of Python’s most noteworthy "
#      "features, and will give you a good idea of the language’s "
#      "flavor and style. After reading it, you will be able to read and "
#      "write Python modules and programs, and you will be ready to "
#      "learn more about the various Python library modules described "
#      "in The Python Standard Library."),
# ]
# expected = [
#     [('object-oriented', 6)],  # only one word with 6 vowels
#     [('documentation.', 6)],  # ditto
#     [('customizable', 5), ('applications.', 5)],  # here we have two options
#     [('self-contained,', 5), ('experience,', 5)],  # ditto
#     [('definition', 5)],  # only one word with 5 vowels
#     [('comprehensive', 5)],  # ditto
#     [('comprehensive', 5)],  # test upper / lower case
# ]
#
#
# @pytest.mark.parametrize('text, result', zip(paragraphs, expected))
# def test_get_word_max_vowels(text, result):
#     assert get_word_max_vowels(text) in result
#
# from wc import (sort_books_by_len_of_title,
#                    sort_books_by_first_authors_last_name,
#                    sort_books_by_number_of_page,
#                    sort_books_by_published_date)
#
#
# def test_sort_books_by_len_of_title():
#     last_book = sort_books_by_len_of_title()[-1]
#     assert last_book.title == 'Automate the Boring Stuff with Python'
#
#
# def test_sort_books_by_first_authors_last_name():
#     last_book = sort_books_by_first_authors_last_name()[-1]
#     assert last_book.title == 'Automate the Boring Stuff with Python'
#
#
# def test_sort_books_by_number_of_page():
#     last_book = sort_books_by_number_of_page()[-1]
#     assert last_book.title == 'Fluent Python'
#
#
# def test_sort_books_by_published_date():
#     last_book = sort_books_by_published_date()[-1]
#     assert last_book.title == 'Python Interviews'
#
# import pytest
# from wc import best_match_per_wine, match_wine_5cheeses
#
#
# def test_best_match_per_wine_all():
#     assert best_match_per_wine()[2] == 13.0
#
#
# cases_best_by_wine = [
#     ("white", "Sauvignon blanc", "Smoked Austrian", 8.0),
#     ("red", "Cabernet sauvignon", "Dorset Blue Vinney", 13.0),
#     ("sparkling", "Moscato d’Asti", "Carré de l'Est", 6.0),
# ]
#
#
# @pytest.mark.parametrize("case", cases_best_by_wine)
# def test_best_match_per_wine_type(case):
#     wine_type, *result = case
#     assert best_match_per_wine(wine_type) == tuple(result)
#
#
# def test_invalid_wine_type():
#     with pytest.raises(ValueError):
#         best_match_per_wine("cocacola")
#
#
# def test_all_wines_included():
#     assert len(match_wine_5cheeses()) == 26
#
#
# mw5c = match_wine_5cheeses()
# cases = [
#     (0, "Barbera", ["Cheddar", "Gruyère", "Boursin", "Parmesan", "Liptauer"]),
#     (1, "Barolo", ["Boursin", "Cheddar", "Gouda", "Stilton", "Tilsit"]),
#     (
#         2,
#         "Cabernet sauvignon",
#         [
#             "Dorset Blue Vinney",
#             "Norwegian Jarlsberg",
#             "Czech sheep's milk",
#             "Double Gloucester",
#             "Japanese Sage Derby",
#         ],
#     ),
#     (3, "Cava", ["Edam", "Gouda", "Cheddar", "Savoyard", "Parmesan"]),
#     (
#         4,
#         "Champagne",
#         ["Caithness", "Camembert", "Bel Paese", "Ilchester", "Lancashire"],
#     ),
#     (-2, "Syrah", ["Gouda", "Cheddar", "Brie", "Edam", "Tilsit"]),
#     (
#         -1,
#         "Zinfandel",
#         ["Caithness", "Bel Paese", "Ilchester", "Limburger", "Lancashire"],
#     ),
# ]
#
#
# @pytest.mark.parametrize("case", cases)
# def test_match_wine_5cheeses(case):
#     """ test of presence of first 2 cheeses only
#     because if score is same for more pairs, order of pairs cannot be assumed
#     """
#     idx, wine, cheeses = case
#     assert mw5c[idx][0] == wine
#     assert mw5c[idx][1] == cheeses
#
# from wc import Animal
#
#
# def test_zoo_5_animals():
#     for animal in 'dog cat fish lion mouse'.split():
#         Animal(animal)
#     zoo = Animal.zoo()
#     expected = ("10001. Dog",
#                 "10002. Cat",
#                 "10003. Fish",
#                 "10004. Lion",
#                 "10005. Mouse")
#     assert zoo == '\n'.join(expected)
#
#
# def test_animal_instance_str():
#     horse = Animal('horse')
#     assert str(horse) == "10006. Horse"
#     monkey = Animal('monkey')
#     assert str(monkey) == "10007. Monkey"
#
# from wc import data, athletes_most_medals
#
# def test_athletes_most_medals_default_csv():
#     ret = athletes_most_medals()
#     assert len(ret) == 2
#     assert ret["LATYNINA, Larisa"] == 18
#     assert ret["PHELPS, Michael"] == 22
#
#
# def test_smaller_csv_and_guarantee_checking_male_and_female():
#     ret = athletes_most_medals(
#         data.replace('summer', 'summer_2008-2012')
#     )
#     assert len(ret) == 2
#     assert ret["PHELPS, Michael"] == 14
#     assert ret["COUGHLIN, Natalie"] == 7  # not LOCHTE, Ryan
#
#
# import pytest
# from wc import get_dates, InfDateFmtError
#
#
# def test_tie():
#     """ any date string can be parsed using the following formats:
#     dd/mm/yy , mm/dd/yy, yy/mm/dd
#     so no the prevalent format cannot be inferred """
#     dates = [
#         "11/11/07",
#         "01/05/07",
#         "05/12/04",
#         "06/11/01",
#         "10/03/09",
#         "10/08/09",
#         "04/11/11",
#         "02/05/10",
#         "05/10/08",
#         "12/03/01",
#         "10/10/12",
#         "03/10/02",
#     ]
#     with pytest.raises(InfDateFmtError):
#         get_dates(dates)
#
#
# def test_too_many_nonparsable():
#     """{<DateFormat.MMDDYY: 1>: 2,  <DateFormat.NONPARSABLE: -999>: 5,
#          <DateFormat.DDMMYY: 0>: 2, <DateFormat.YYMMDD: 2>: 3}
#     """
#     dates = [
#         "12/22/68",
#         "31/09/87",
#         "37/13/29",
#         "41/28/13",
#         "13/03/32",
#         "18/08/74",
#         "46/09/27",
#         "49/07/10",
#         "05/31/88",
#         "28/13/17",
#         "71/14/19",
#         "85/08/09",
#     ]
#     with pytest.raises(InfDateFmtError):
#         get_dates(dates)
#
#
# def test_mmddyy():
#     """ {<DateFormat.MMDDYY: 1>: 7, <DateFormat.DDMMYY: 0>: 5,
#          <DateFormat.YYMMDD: 2>: 5, <DateFormat.NONPARSABLE: -999>: 2}
#         the single most prevalent format is mm/dd/yy
#     """
#     dates = [
#         "04/25/79",
#         "08/09/70",
#         "08/04/10",
#         "95/31/10",
#         "06/13/34",
#         "04/03/22",
#         "67/12/17",
#         "34/10/12",
#         "04/05/94",
#         "07/12/41",
#         "88/11/05",
#         "96/26/08",
#     ]
#     results = [
#         "1979-04-25",
#         "1970-08-09",
#         "2010-08-04",
#         "Invalid",
#         "2034-06-13",
#         "2022-04-03",
#         "Invalid",
#         "Invalid",
#         "1994-04-05",
#         "2041-07-12",
#         "Invalid",
#         "Invalid",
#     ]
#     assert get_dates(dates) == results
#
#
# def test_yymmdd():
#     """ {<DateFormat.YYMMDD: 2>: 7, <DateFormat.NONPARSABLE: -999>: 1,
#          <DateFormat.MMDDYY: 1>: 3, <DateFormat.DDMMYY: 0>: 3}
#          the single most prevalent format is yy/mm/dd """
#     dates = [
#         "68/12/22",
#         "31/09/87",
#         "37/03/29",
#         "11/28/03",
#         "02/03/32",
#         "18/08/74",
#         "46/09/27",
#         "49/07/10",
#         "05/31/88",
#         "28/12/17",
#         "71/04/19",
#         "85/08/09",
#     ]
#     results = [
#         "2068-12-22",
#         "Invalid",
#         "2037-03-29",
#         "Invalid",
#         "Invalid",
#         "Invalid",
#         "2046-09-27",
#         "2049-07-10",
#         "Invalid",
#         "2028-12-17",
#         "1971-04-19",
#         "1985-08-09",
#     ]
#     assert get_dates(dates) == results
#
#
# def test_ddmmyy():
#     """ {<DateFormat.MMDDYY: 1>: 7, <DateFormat.DDMMYY: 0>: 9,
#         <DateFormat.YYMMDD: 2>: 4}
#         the single most prevalent format is dd/mm/yy """
#     dates = [
#         "12/16/30",
#         "16/03/54",
#         "97/07/26",
#         "04/04/31",
#         "01/08/07",
#         "02/02/29",
#         "73/03/08",
#         "06/07/55",
#         "10/09/77",
#         "18/03/43",
#         "30/11/24",
#         "08/01/51",
#     ]
#     results = [
#         "Invalid",
#         "2054-03-16",
#         "Invalid",
#         "2031-04-04",
#         "2007-08-01",
#         "2029-02-02",
#         "Invalid",
#         "2055-07-06",
#         "1977-09-10",
#         "2043-03-18",
#         "2024-11-30",
#         "2051-01-08",
#     ]
#     assert get_dates(dates) == results
#
#
# def test_different_enum():
#     """ Modified enum - now it supports 4 different time formats.
#         Order of formats is changed as well"""
#     from enum import Enum
#     # import the module with the tested code which contains the original emum
#     import primitive_date_inferrer as pdi
#
#     class DateFormat_ext(Enum):
#         DDMMYYYY = 0
#         DDMMYY = 1
#         YYMMDD = 2
#         MMDDYY = 3
#         NONPARSABLE = -999
#
#         @classmethod
#         def get_d_parse_formats(cls, idx=None):
#             d_parse_formats = ["%d.%m.%Y", "%d/%m/%y", "%y/%m/%d", "%m/%d/%y"]
#             if idx is None:
#                 return d_parse_formats
#             if 0 <= idx <= len(d_parse_formats):
#                 return d_parse_formats[idx]
#             raise ValueError
#
#     # override the enum in the tested code module
#     pdi.DateFormat = DateFormat_ext
#
#     dates = [
#         "12/16/30",
#         "16.03.1954",
#         "97/07/26",
#         "04.04.1931",
#         "01.08.1907",
#         "02/02/29",
#         "73/03/08",
#         "06.07.1955",
#         "10.09.1977",
#         "18.03.1943",
#         "30/11/24",
#         "08.01.1951",
#     ]
#     results = [
#         "Invalid",
#         "1954-03-16",
#         "Invalid",
#         "1931-04-04",
#         "1907-08-01",
#         "Invalid",
#         "Invalid",
#         "1955-07-06",
#         "1977-09-10",
#         "1943-03-18",
#         "Invalid",
#         "1951-01-08",
#     ]
#     assert get_dates(dates) == results
# import pytest
#
# from wc import Player, calculate_score, get_winner
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ([1, 3, 2, 5], 5),
#     ([1, 4, 2, 5], 9),
#     ([1, 1, 1, 1], 0),
#     ([4, 5, 1, 2], 9),
#     ([6, 6, 5, 5], 22),
# ])
# def test_calculate_score(arg, expected):
#     assert calculate_score(arg) == expected
#
#
# @pytest.mark.parametrize("arg", [
#     [4, 5, 6, 'a'],
#     [4, -5, -1, 2],
#     [4, 7, 6, 2],
# ])
# def test_wrong_inputs(arg):
#     with pytest.raises(ValueError):
#         calculate_score(arg)
#
#
# def test_winner_3_players():
#     players = [
#       Player(name='player 1', scores=[1, 3, 2, 5]),
#       Player(name='player 2', scores=[1, 1, 1, 1]),
#       Player(name='player 3', scores=[4, 5, 1, 2]),  # max 9
#     ]
#     assert get_winner(players) == players[-1]
#
#
# def test_winner_shorter_score_len_raises_exception():
#     players = [
#       Player(name='player 1', scores=[4, 3, 5, 5]),
#       Player(name='player 2', scores=[4, 4, 6]),  # lacks one score
#       Player(name='player 3', scores=[4, 5, 6, 6]),
#     ]
#     with pytest.raises(ValueError):
#         get_winner(players)
#
#
# def test_winner_longer_score_len_raises_exception():
#     players = [
#       Player(name='player 1', scores=[4, 3, 5, 5, 4]),
#       Player(name='player 2', scores=[4, 4, 6, 6, 3, 2]),  # 1 more
#       Player(name='player 3', scores=[4, 5, 6, 6, 5]),
#     ]
#     with pytest.raises(ValueError):
#         get_winner(players)
# import pytest
#
# from wc import calc_months_passed
#
#
# def test_same_date():
#     assert calc_months_passed(2018, 11, 1) == 0
#
#
# def test_nine_days_later():
#     assert calc_months_passed(2018, 11, 10) == 0
#
#
# def test_ten_days_later():
#     assert calc_months_passed(2018, 11, 11) == 1
#
#
# def test_one_month_and_nine_days_later():
#     assert calc_months_passed(2018, 12, 10) == 1
#
#
# def test_one_month_and_ten_day_later():
#     assert calc_months_passed(2018, 12, 11) == 2
#
#
# def test_one_year_one_month_and_nine_days_later():
#     assert calc_months_passed(2019, 12, 10) == 13
#
#
# def test_one_year_one_month_and_ten_days_later():
#     assert calc_months_passed(2019, 12, 11) == 14
#
#
# def test_non_int_input_args():
#     with pytest.raises(TypeError):
#         calc_months_passed('a', 10, 1)
#     with pytest.raises(TypeError):
#         calc_months_passed(2018, 'b', 1)
#     with pytest.raises(TypeError):
#         calc_months_passed(2018, 10, 'c')
#
#
# def test_out_of_dt_range_args():
#     with pytest.raises(ValueError):
#         calc_months_passed(-1000, 11, 1)
#     with pytest.raises(ValueError):
#         calc_months_passed(2018, 13, 1)
#     with pytest.raises(ValueError):
#         calc_months_passed(2018, 11, 34)
#
#
# def test_new_date_in_past_raises_value_error():
#     with pytest.raises(ValueError):
#         calc_months_passed(2018, 10, 1)
#
# from wc import gen_rhombus
#
#
# def test_rhombus_width3():
#     # recommended: actual before expected
#     # https://twitter.com/brianokken/status/1063337328553295876
#     actual = list(gen_rhombus(3))
#     expected = [' * ', '***', ' * ']
#     assert actual == expected
#
#
# def test_rhombus_width5():
#     actual = list(gen_rhombus(5))
#     expected = ['  *  ', ' *** ', '*****',
#                 ' *** ', '  *  ']
#     assert actual == expected
#
#
# def test_rhombus_width11():
#     """print('\n'.join(expected)) would give (ignore indents):
#          *
#         ***
#        *****
#       *******
#      *********
#     ***********
#      *********
#       *******
#        *****
#         ***
#          *
#     """
#     actual = list(gen_rhombus(11))
#     expected = ['     *     ', '    ***    ', '   *****   ',
#                 '  *******  ', ' ********* ', '***********', ' ********* ',
#                 '  *******  ', '   *****   ', '    ***    ', '     *     ']
#     assert actual == expected
#
# from datetime import date, timedelta

#
# from wc import get_hundred_weekdays, TODAY
#
# OTHER_START_DATE = TODAY + timedelta(days=55)
#
#
# def test_get_hundred_weekdays_default_start_date():
#     days = get_hundred_weekdays(start_date=TODAY)
#     assert len(days) == 100
#     # check start and end dates
#     assert days[0] == TODAY
#     assert days[-1] == date(2019, 4, 17)
#     # check if weekends are not included
#     assert days[1] == date(2018, 11, 30)
#     assert days[2] == date(2018, 12, 3)
#     fri_index = days.index(date(2019, 1, 18))
#     assert days[fri_index + 1] == date(2019, 1, 21)
#
#
# def test_get_hundred_weekdays_different_start_date():
#     days = get_hundred_weekdays(start_date=OTHER_START_DATE)
#     assert len(days) == 100
#     # check start and end dates
#     assert days[0] == OTHER_START_DATE
#     assert days[-1] == date(2019, 6, 11)
#     # check if weekends are not included
#     assert days[2] == date(2019, 1, 25)
#     assert days[3] == date(2019, 1, 28)
#     fri_index = days.index(date(2019, 6, 7))
#     assert days[fri_index + 1] == date(2019, 6, 10)

#
# from wc import cars, group_cars_by_manufacturer
#
# expected_output = """
# CHEVROLET
# - Cavalier
# - Corvette
# - Impala
#
# FORD
# - Bronco
# - Mustang
# - Taurus
#
# HYUNDAI
# - Elantra
# - Sonata
# - Veracruz
#
# KIA
# - Optima
# - Sorento
# - Sportage
#
# MERCEDES-BENZ
# - 300D
# - 600SEL
# - E-Class
#
# NISSAN
# - Maxima
# - Pathfinder
# - Titan
#
# TOYOTA
# - Avalon
# - Highlander
# - Tundra
#
# VOLKSWAGEN
# - GTI
# - Passat
# - Routan
# """
#
#
# def test_group_cars_by_manufacturer(capfd):
#     group_cars_by_manufacturer(cars)
#     actual_output, _ = capfd.readouterr()
#     assert actual_output.strip() == expected_output.strip()
#
# import json
#
# import pytest
#
# from wc import convert_to_json
#
# @pytest.fixture(scope="module")
# def output():
#     return convert_to_json()
#
# def test_return_type(output):
#     assert type(output) == str
#
# def test_extracted_data_is_correct(output):
#     data = json.loads(output)
#     assert type(data) == list
#     assert len(data) == 10
#     for row in [{"id": "1", "first_name": "Junie", "last_name": "Kybert",
#                  "email": "jkybert0@army.mil"},
#                 {"id": "2", "first_name": "Sid", "last_name": "Churching",
#                  "email": "schurching1@tumblr.com"},
#                 {"id": "3", "first_name": "Cherry", "last_name": "Dudbridge",
#                  "email": "cdudbridge2@nifty.com"},
#                 {"id": "4", "first_name": "Merrilee", "last_name": "Kleiser",
#                  "email": "mkleiser3@reference.com"},
#                 {"id": "5", "first_name": "Umeko", "last_name": "Cray",
#                  "email": "ucray4@foxnews.com"},
#                 {"id": "6", "first_name": "Jenifer",
#                  "last_name": "Dale", "email": "jdale@hubpages.com"},
#                 {"id": "7", "first_name": "Deeanne", "last_name": "Gabbett",
#                  "email": "dgabbett6@ucoz.com"},
#                 {"id": "8", "first_name": "Hymie", "last_name": "Valentin",
#                  "email": "hvalentin7@blogs.com"},
#                 {"id": "9", "first_name": "Alphonso", "last_name":
#                  "Berwick", "email": "aberwick8@symantec.com"},
#                 {"id": "10", "first_name": "Wyn", "last_name": "Serginson",
#                  "email": "wserginson9@naver.com"}]:
#         assert row in data, f"{row} not in output of convert_to_json"
#
# import pytest
#
# from wc import operas_both_at_premiere
#
#
# def test_wagner_verdi():
#     # materializing to list to support generator as return
#     wagner_verdi = list(operas_both_at_premiere("wagner", "verdi"))
#     assert len(wagner_verdi) == 10
#     assert "Otello" not in wagner_verdi
#
#
# def test_verdi_wagner():
#     verdi_wagner = list(operas_both_at_premiere("verdi", "wagner"))
#     assert len(verdi_wagner) == 11
#
#     # premiere after Wagner's death (composed in 1833)
#     assert "The Fairies" not in verdi_wagner
#
#
# def test_beethoven_wagner():
#     beethoven_wagner = list(operas_both_at_premiere("beethoven", "wagner"))
#     assert len(beethoven_wagner) == 0
#
#
# def test_wagner_beethoven():
#     wagner_beethoven = list(operas_both_at_premiere("wagner", "beethoven"))
#     assert len(wagner_beethoven) == 0
#
#
# def test_beethoven_mozart():
#     beethoven_mozart = list(operas_both_at_premiere("beethoven", "mozart"))
#     assert len(beethoven_mozart) == 5
#     assert "Apollo and Hyacinth" not in beethoven_mozart
#
#
# def test_non_listed_composer():
#     with pytest.raises(ValueError):
#         list(operas_both_at_premiere("verdi", "dvorak"))
#
#
# def test_non_listed_guest():
#     # a guest must be in the list of composers
#     with pytest.raises(ValueError):
#         list(operas_both_at_premiere("dvorak", "verdi"))
# from dataclasses import astuple, replace
#
# import pytest
#
# from wc import Bite
#
#
# @pytest.fixture()
# def bites():
#     b1 = Bite(number=1, title="sum of numbers")
#     b2 = Bite(number=2, title="a second bite", level="Intermediate")
#     b3 = Bite(number=3, title="a hard bite", level="Advanced")
#     bites = [b1, b2, b3]
#     return bites
#
#
# def test_type_annotations():
#     assert Bite.__annotations__ == {'number': int, 'title': str, 'level': str}
#
#
# def test_getting_str_for_free(bites):
#     expected = Bite(number=1, title='Sum of numbers', level='Beginner')
#     assert bites[0] == expected
#
#
# def test_default_level_arg_first_bite(bites):
#     assert bites[0].level == 'Beginner'
#
#
# def test_attribute_access_second_bite(bites):
#     assert bites[1].number == 2
#     # title should get capitalized (use the __post_init__ method)
#     assert bites[1].title == 'A second bite'
#     assert bites[1].level == 'Intermediate'
#
#
# def test_my_data_class_is_mutable(bites):
#     b3 = bites[-1]
#     assert b3.level == 'Advanced'
#     # named tuples are immutable so would not allow this:
#     b3 = replace(b3, level='super hard')
#     assert b3.level == 'super hard'
#
#
# def test_can_order_bites(bites):
#     # not out of the box, need to set something on the data class ...
#     sorted_bites = sorted(bites, reverse=True)
#     assert sorted_bites[0].number == 3
#     assert sorted_bites[-1].number == 1
#
#
# def test_data_class_are_not_hashable(bites):
#     # this would work if namedtuples, but Bites are data classes here
#     with pytest.raises(TypeError):
#         set(bites)
#
#
# def test_data_class_can_only_be_unpacked_when_casted_to_tuple(bites):
#     with pytest.raises(TypeError):
#         number, title, level = bites[0]
#     # but this works:
#     number, title, level = astuple(bites[0])
#     assert number == 1
#     assert level == 'Beginner'
#
# import pytest
#
# from wc import split_words_and_quoted_text
#
# some_strings = (
#     'Should give "3 words only"',
#     'Our first program was "Hello PyBites"',
#     'Because "Hello World" is really cliche',
#     ('PyBites is a "A Community that Masters '
#      'Python through Code Challenges"')
# )
# expected_returns = (
#     ['Should', 'give', '3 words only'],
#     ['Our', 'first', 'program', 'was', 'Hello PyBites'],
#     ['Because', 'Hello World', 'is', 'really', 'cliche'],
#     ['PyBites', 'is', 'a', ('A Community that Masters Python '
#                             'through Code Challenges')]
# )
#
#
# @pytest.mark.parametrize("arg, ret",
#                          zip(some_strings, expected_returns))
#
# def test_split_words_and_quoted_text(arg, ret):
#     assert split_words_and_quoted_text(arg) == ret
# from wc import make_character_index
#
#
# the_neetle_tree = """
# There were once two brothers who lived on the edge of a forest.
# The elder brother was very mean to his younger brother and ate up all the food and took all his good clothes.
# One day, the elder brother went into the forest to find some firewood to sell in the market.
# As he went around chopping the branches of a tree after tree, he came upon a magical tree.
# The tree said to him, ‘Oh kind sir, please do not cut my branches.
# If you spare me, I will give you my golden apples’.
# The elder brother agreed but was disappointed with the number apples the tree gave him.
# Greed overcame him, and he threatened to cut the entire trunk if the tree didn’t give him more apples.
# The magical tree instead showered upon the elder brother hundreds upon hundreds of tiny needles.
# The elder brother lay on the ground crying in pain as the sun began to lower down the horizon.
# The younger brother grew worried and went in search of his elder brother.
# He found him with hundreds of needles on his skin.
# He rushed to his brother and removed each needle with painstaking love.
# After he finished, the elder brother apologised for treating him badly and promised to be better.
# The tree saw the change in the elder brother’s heart and gave them all the golden apples they could ever need.
# """
# characters = ('elder brother', 'younger brother', ('the tree', 'magical tree'))
#
#
# def test_make_character_index_with_default_args():
#     keys = ('red riding hood', 'grandmother', 'wolf', 'woodsman')
#     values = (
#         [1, 2, 3, 6, 7, 8, 11, 18, 19, 21, 24, 26, 28, 30, 33, 36],
#         [2, 3, 5, 11, 12, 14, 15, 16, 17, 21, 22, 24, 26, 28, 30, 33, 36],
#         [9, 10, 13, 14, 16, 17, 18, 20, 23, 25, 27, 29, 30, 31, 33, 35],
#         [32, 34, 35]
#     )
#     expected = dict(zip(keys, values))
#     actual = make_character_index()
#     assert actual == expected
#
#
# def test_make_character_index_with_other_args():
#     keys = ('elder brother', 'younger brother', 'the tree')
#     values = (
#         [2, 3, 7, 9, 10, 11, 14, 15],
#         [2, 11],
#         [4, 5, 7, 8, 9, 15],
#     )
#     actual = make_character_index(text=the_neetle_tree,
#                                   characters=characters)
#     expected = dict(zip(keys, values))
#     assert actual == expected
#
# import pytest
#
# from wc import filter_accents
#
# # texts taken from:
# # https://losviajesdedomi.com/las-15-ciudades-mas-bonitas-de-espana/
# # and:
# # https://www2.rocketlanguages.com/french/lessons/french-accents/
# texts = (
#     ("Denominada en Euskera como Donostia, está "
#      "situada en el Golfo de Vizcaya en la provincia "
#      "de Guipúzcoa. San Sebastián no es solo conocida "
#      "por su afamado festival de cine, sino también "
#      "por la belleza de sus calles, las cuales tienen "
#      "un corte francés y aburguesado que atraen cada "
#      "año a centenares de turistas."),
#     ("La capital de Cataluña, es la ciudad más visitada "
#      "de España y la segunda más poblada. Barcelona es "
#      "también una de las ciudades europeas más "
#      "cosmopolitas y todo un símbolo cultural, "
#      "financiero, comercial y turístico. Para muchos "
#      "Barcelona es la ciudad más atractiva de España y "
#      "una de las más bonitas."),
#     ("Sevilla es la capital de Andalucía, y para muchos, "
#      "la ciudad más bonita de España. Pasear por sus calles, "
#      "contemplar la Giralda, la Catedral o la Torre del Oro "
#      "es una auténtica gozada. En primavera el olor a azahar "
#      "lo envuelve todo. Al igual que Granada, toda la ciudad "
#      "es una auténtica delicia. Su clima hace propensa la "
#      "visita en casi cualquier época del año."),
#     ("The 5 French accents;"
#      "The cédille (cedilla) Ç ..."
#      "The accent aigu (acute accent) é ..."
#      "The accent circonflexe (circumflex) â, ê, î, ô, û ..."
#      "The accent grave (grave accent) à, è, ù ..."
#      "The accent tréma (dieresis/umlaut) ë, ï, ü"),
# )
# expected = (
#     ['á', 'é', 'ñ', 'ú'],
#     ['á', 'é', 'í', 'ñ'],
#     ['á', 'é', 'í', 'ñ'],
#     ['à', 'â', 'ç', 'è', 'é', 'ê', 'ë', 'î', 'ï', 'ô', 'ù', 'û', 'ü'],
# )
#
#
# @pytest.mark.parametrize("text, expected", zip(texts, expected))
# def test_filter_accents(text, expected):
#     # get rid of duplicates and sort results
#     result = filter_accents(text)
#     actual = sorted(list(set(result)))
#     assert actual == expected
#
# import pytest
#
# from wc import simple_calculator
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ('2 + 3', 5),
#     ('5 + 11', 16),
#     ('12 + 18', 30),
# ])
# def test_sum(arg, expected):
#     assert simple_calculator(arg) == expected
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ('3 - 2', 1),
#     ('16 - 11', 5),
#     ('12 - 18', -6),
# ])
# def test_subtract(arg, expected):
#     assert simple_calculator(arg) == expected
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ('2 * 3', 6),
#     ('-5 * -11', 55),
#     ('3 * -6', -18),
# ])
# def test_multiply(arg, expected):
#     assert simple_calculator(arg) == expected
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ('2 / 3', 0.67),
#     ('1 / 5', 0.2),
#     ('-2 / 175', -0.01),
# ])
# def test_true_division(arg, expected):
#     assert round(simple_calculator(arg), 2) == expected
#
#
# @pytest.mark.parametrize("arg", [
#     'a / 3', '2 / b', 'c / d', '1 2 3', '1 ^ 2',
#     '1 x 2', 'some random string', '1 / 0',
#     'really_bad_data'
# ])
# def test_bad_inputs(arg):
#     with pytest.raises(ValueError):
#         simple_calculator(arg)
#
# import pytest
#
# from wc import prefill_with_character, HTML_SPACE
#
# DIFF_FILL = 'x'
#
#
# @pytest.mark.parametrize("value, len_, fill, result", [
#     (1, 4, HTML_SPACE, f'{HTML_SPACE*3}1'),
#     (20, 4, HTML_SPACE, f'{HTML_SPACE*2}20'),
#     (315, 4, HTML_SPACE, f'{HTML_SPACE}315'),
#     (1239, 4, HTML_SPACE, '1239'),
#     (8, 5, DIFF_FILL, f'{DIFF_FILL*4}8'),
#     (12, 5, DIFF_FILL, f'{DIFF_FILL*3}12'),
#     (139, 5, DIFF_FILL, f'{DIFF_FILL*2}139'),
#     (9827, 5, DIFF_FILL, f'{DIFF_FILL}9827'),
#     (12345, 5, DIFF_FILL, '12345'),
# ])
# def test_prefill_with_character(value, len_, fill, result):
#     assert prefill_with_character(value, column_length=len_,
#                                     fill_char=fill) == result
#
# from wc import changed_dependencies
#
# # version might be fictitious for testing purposes
# old_reqs = """
# certifi==2017.4.17
# chardet==3.0.4
# click==6.7
# Faker==0.7.12
# Flask==0.12.1
# """
# new_reqs = """
# certifi==2016.11.29
# chardet==2.0.4
# click==5.0
# Faker==1.0.2
# Flask==1.0.2
# """
# other_old_reqs = """
# twilio==6.23.1
# urllib3==1.21.1
# Werkzeug==0.12.1
# WTForms==1.19.0
# """
# other_new_reqs = """
# twilio==6.3.0
# urllib3==1.21.1
# Werkzeug==0.14.1
# WTForms==2.1
# """
#
#
# def test_changed_dependencies_old_vs_new():
#     actual = changed_dependencies(old_reqs, new_reqs)
#     expected = ['Faker', 'Flask']
#     assert sorted(actual) == expected
#
#
# def test_changed_dependencies_other_data():
#     actual = changed_dependencies(other_old_reqs, other_new_reqs)
#     expected = ['WTForms', 'Werkzeug']
#     assert sorted(actual) == expected
#
# import pytest
#
# from wc import ToxIniParser
#
# cookiecutter = """[tox]
# envlist = py27, py34, py35, py36, pypy, flake8
#
# [testenv]
# passenv = LC_ALL, LANG, HOME
# commands = pytest --cov=cookiecutter {posargs:tests}
# deps = -rtest_requirements.txt
#
# [testenv:flake8]
# deps =
#     flake8==3.5.0
# commands =
#     flake8 cookiecutter tests setup.py
#
# [testenv:cov-report]
# commands = pytest --cov=cookiecutter --cov-report=term --cov-report=html"""
#
# django = """# Tox (https://tox.readthedocs.io/) is a tool for running tests in multiple
# # virtualenvs. This configuration file helps to run the test suite on all
# # supported Python versions. To use it, "pip install tox" and then run "tox"
# # from this directory.
# #
# # copied from: https://github.com/django/django/blob/master/tox.ini
#
# [tox]
# skipsdist = true
# envlist =
#     py3
#     flake8
#     docs
#     isort
#
# # Add environment to use the default python3 installation
# [testenv:py3]
# basepython = python3
#
# [testenv]
# usedevelop = true
# passenv = DJANGO_SETTINGS_MODULE PYTHONPATH HOME DISPLAY
# setenv =
#     PYTHONDONTWRITEBYTECODE=1
# deps =
#     py{3,35,36,37}: -rtests/requirements/py3.txt
#     postgres: -rtests/requirements/postgres.txt
#     mysql: -rtests/requirements/mysql.txt
#     oracle: -rtests/requirements/oracle.txt
# changedir = tests
# commands =
#     {envpython} runtests.py {posargs}
#
# [testenv:flake8]
# basepython = python3
# usedevelop = false
# deps = flake8
# changedir = {toxinidir}
# commands = flake8 .
#
# [testenv:docs]
# basepython = python3
# usedevelop = false
# whitelist_externals =
#     make
# deps =
#     Sphinx
#     pyenchant
#     sphinxcontrib-spelling
# changedir = docs
# commands =
#     make spelling
#
# [testenv:isort]
# basepython = python3
# usedevelop = false
# deps = isort
# changedir = {toxinidir}
# commands = isort --recursive --check-only --diff django tests scripts
#
# [testenv:javascript]
# usedevelop = false
# deps =
# changedir = {toxinidir}
# whitelist_externals = npm
# commands =
#     npm install
#     npm test"""
#
# oeuvre = """[tox]
# minversion=2.3.1
# envlist = py27,py33,py34,py35,py36,flake8,linters,docs
#
# [testenv]
# deps =
#     mock>=2.0.0
#     pytest!=3.0.5
#     coverage
# commands =
#     coverage run --parallel-mode -m pytest {posargs}
#     coverage combine
#     coverage report -m
#
# [testenv:venv]
# deps =
#     .
# commands = {posargs}
#
# # Linters
# [testenv:flake8]
# basepython = python3
# skip_install = true
# deps =
#     flake8
#     flake8-docstrings>=0.2.7
#     flake8-import-order>=0.9
# commands =
#     flake8 src/oeuvre/ tests/ setup.py
#
# [testenv:pylint]
# basepython = python3
# skip_install = true
# deps =
#     pyflakes
#     pylint
# commands =
#     pylint src/oeuvre
#
# [testenv:doc8]
# basepython = python3
# skip_install = true
# deps =
#     sphinx
#     doc8
# commands =
#     doc8 docs/source/
#
# [testenv:bandit]
# basepython = python3
# skip_install = true
# deps =
#     bandit
# commands =
#     bandit -r src/oeuvre/ -c .bandit.yml
#
# [testenv:linters]
# basepython = python3
# skip_install = true
# deps =
#     {[testenv:flake8]deps}
#     {[testenv:pylint]deps}
#     {[testenv:doc8]deps}
#     {[testenv:readme]deps}
#     {[testenv:bandit]deps}
# commands =
#     {[testenv:flake8]commands}
#     {[testenv:pylint]commands}
#     {[testenv:doc8]commands}
#     {[testenv:readme]commands}
#     {[testenv:bandit]commands}
#
# # Documentation
# [testenv:docs]
# basepython = python3
# deps =
#     sphinx>=1.3.0
#     sphinx_rtd_theme
# commands =
#     sphinx-build -E -W -c docs/source/ -b html docs/source/ docs/build/html
#     sphinx-build -E -W -c docs/source/ -b man docs/source/ docs/build/man
#
# [testenv:serve-docs]
# basepython = python3
# skip_install = true
# changedir = docs/build/html
# deps =
# commands =
#     python -m http.server {posargs}
#
# [testenv:readme]
# basepython = python3
# deps =
#     readme_renderer
# commands =
#     python setup.py check -r -s
#
# # Release tooling
# [testenv:build]
# basepython = python3
# skip_install = true
# deps =
#     wheel
#     setuptools
# commands =
#     python setup.py -q sdist bdist_wheel
#
# [testenv:release]
# basepython = python3
# skip_install = true
# deps =
#     {[testenv:build]deps}
#     twine >= 1.5.0
# commands =
#     {[testenv:build]commands}
#     twine upload --skip-existing dist/*
#
# # Flake8 Configuration
# [flake8]
# # Ignore some flake8-docstrings errors
# ignore = D203
# exclude =
#     .tox,
#     .git,
#     __pycache__,
#     docs/source/conf.py,
#     build,
#     dist,
#     *.pyc,
#     *.egg-info,
#     .cache,
#     .eggs
# max-complexity = 10
# import-order-style = google
# application-import-names = oeuvre"""
#
# pyramid = """[tox]
# envlist =
#     lint,
#     py34,py35,py36,py37,pypy3,
#     docs,py36-cover,coverage,
#
# [testenv]
# commands =
#     cover: coverage run \
#     {envbindir}/nosetests --with-xunit --xunit-file=...
# extras =
#     testing
# deps =
#     cover: coverage
# setenv =
#     COVERAGE_FILE=.coverage.{envname}
#
# [testenv:lint]
# skip_install = true
# basepython = python3.6
# commands =
#     flake8 src/pyramid tests setup.py
#     black --check --diff src/pyramid tests setup.py
#     python setup.py check -r -s -m
#     check-manifest
# deps =
#     flake8
#     black
#     readme_renderer
#     check-manifest
#
# [testenv:docs]
# # pin to 3.5 to match what RTD uses
# basepython = python3.5
# whitelist_externals = make
# commands =
#     make -C docs doctest html epub BUILDDIR={envdir} "SPHINXOPTS=-W -E"
# extras =
#     docs
#
# [testenv:pdf]
# basepython = python3.5
# whitelist_externals = make
# commands =
#     make -C docs latexpdf BUILDDIR={envdir} "SPHINXOPTS=-W -E"
# extras =
#     docs
#
# [testenv:coverage]
# skip_install = true
# basepython = python3.6
# commands =
#     coverage combine
#     coverage xml
#     coverage report --fail-under=100
# deps =
#     coverage
# setenv =
#     COVERAGE_FILE=.coverage
#
# [testenv:black]
# skip_install = true
# basepython = python3.6
# commands =
#     black src/pyramid tests setup.py
# deps =
#     black
#
# [testenv:build]
# skip_install = true
# basepython = python3.6
# commands =
#     # clean up build/ and dist/ folders
#     python -c 'import shutil; shutil.rmtree("dist", ignore_errors=True)'
#     python setup.py clean --all
#     # build sdist
#     python setup.py sdist --dist-dir {toxinidir}/dist
#     # build wheel from sdist
#     pip wheel -v --no-deps --no-index --no-build-isolation ...
# deps =
#     setuptools
#     wheel"""
#
# ini_files = (cookiecutter, django, oeuvre, pyramid)
#
#
# @pytest.mark.parametrize("ini_file, num_sections, envs, base_pys", [
#     (cookiecutter, 4,
#      ['flake8', 'py34', 'py35', 'py36', 'pypy', 'py27'],
#      []),
#     (django, 7,
#      ['docs', 'flake8', 'isort', 'py3'],
#      ['python3']),
#     (pyramid, 8,
#      ['coverage', 'docs', 'lint', 'py34', 'py35', 'py36', 'py36-cover',
#       'py37', 'pypy3'],
#      ['python3.5', 'python3.6']),
#     (oeuvre, 14,
#      ['docs', 'flake8', 'linters', 'py27', 'py33', 'py34',
#       'py35', 'py36'],
#      ['python3']),
# ])
# def test_tox_ini_parser(ini_file, num_sections, envs, base_pys, tmp_path):
#     f = tmp_path / "some_file.txt"
#     f.write_bytes(ini_file.encode())  # https://bugs.python.org/issue17271
#
#     tip = ToxIniParser(f.resolve())
#
#     assert tip.number_of_sections == num_sections
#     assert sorted(tip.environments) == sorted(envs)
#     assert sorted(tip.base_python_versions) == sorted(base_pys)

#
# from wc import add_todo
#
# def test_wash_car_tomorrow_morning():
#     actual = add_todo("11h 10m", "Wash my car")
#     expected = "Wash my car @ 2019-02-07 09:10:00"
#     assert actual == expected
#
#
# def test_code_bite_tomorrow_same_time():
#     actual = add_todo("30d", "Code a Bite")
#     expected = "Code a Bite @ 2019-03-08 22:00:00"
#     assert actual == expected
#
#
# def test_go_to_bed_in_five_min_and_three_seconds():
#     actual = add_todo("5m 3s", "Go to Bed")
#     expected = "Go to Bed @ 2019-02-06 22:05:03"
#     assert actual == expected
#
#
# def test_finish_this_test_in_seconds_as_int():
#     actual = add_todo("45", "Finish this Test")
#     expected = "Finish this Test @ 2019-02-06 22:00:45"
#     assert actual == expected
#
#
# def test_study_data_science_at_d_h_m_s():
#     actual = add_todo("1d 10h 47m 17s", "Study some Python")
#     expected = "Study some Python @ 2019-02-08 08:47:17"
#     assert actual == expected
#
# from datetime import date, timedelta
# from random import shuffle
#
# import pytest
#
# from wc import get_missing_dates
#
#
# def _create_dates(missing, year=2019, month=2):
#     """Helper function to build up test cases.
#
#        Returns a list of dates omitting days given
#        in the missing argument.
#
#        You can optionally specify year and month.
#     """
#     first = date(year=year, month=month, day=1)
#     last = first.replace(month=month+1) - timedelta(days=1)
#
#     # always yield first and last, for the in between dates
#     # only the ones not in missing
#     yield first
#
#     for day in range(first.day + 1, last.day):
#         if day not in missing:
#             yield first.replace(day=day)
#
#     yield last
#
#
# @pytest.mark.parametrize("missing, month", [
#     ([2, 7, 11], 2),
#     (list(range(2, 12, 2)), 3),
#     ([14, 12], 3),
#     ([2, 3, 7, 9], 4),
#     ([1, 3, 7, 31], 5),  # expected = 3, 7, not start/end month
#     (list(range(1, 31)), 6),  # 0 missing
# ])
# def test_get_missing_dates(missing, month):
#     my_date_range = list(_create_dates(missing, month=month))
#     start, end = my_date_range[0].day, my_date_range[-1].day
#
#     # order passed in arg should not matter
#     shuffle(my_date_range)
#
#     # get days from return sequence
#     actual = sorted(d.day for d in
#                     get_missing_dates(my_date_range))
#
#     # filter out begin and end dates of range
#     expected = sorted(d for d in missing if
#                       d not in (start, end))
#
#     assert actual == expected
#
# import pytest
#
# from wc import get_min_max_amount_of_commits
#
#
# @pytest.mark.parametrize('year, expected', [
#     (None, ('2018-02', '2017-01')),  # parse the whole file
#     (2017, ('2017-11', '2017-01')),
#     (2018, ('2018-02', '2018-10')),
#     (2019, ('2019-01', '2019-03')),
# ])
# def test_get_min_max_amount_of_commits(year, expected):
#     actual = get_min_max_amount_of_commits(year=year)
#     assert actual == expected
#
# import pytest
#
# from wc import extract_quotes
#
#
# expected_authors = [
#     'B.B King', 'Wendy Kopp', 'Barack Obama', 'T.F. Hodge',
#     'Helen Keller', 'Confucius', 'Les Brown', 'Winston Churchill',
#     'Theodore Roosevelt', 'Zig Ziglar'
# ]
#
# expected_quotes = [
#     ('The beautiful thing about learning is nobody can take it away'
#      ' from you.'),
#     'Inexperience is an asset. Embrace it.',
#     ('Change will not come if we wait for some other person, or if '
#      'we wait for some other time. We are the ones we’ve been '
#      'waiting for. We are the change that we seek.'),
#     'The sky is not my limit… I am.',
#     'Life is either a daring adventure or nothing at all.',
#     'It does not matter how slowly you go as long as you do not stop.',
#     ('Too many of us are not living our dreams because we are '
#      'living our fears.'),
#     ('Continuous efforts – not strength or intelligence – is the '
#      'key to unlocking our potential.'),
#     'Believe you can and you’re halfway there.',
#     ('Success means doing the best we can with what we have. '
#      'Success is the doing, not the getting; in the trying, '
#      'not the triumph. Success is a personal standard, reaching '
#      'for the highest that is in us, becoming all that we can be.')
# ]
#
#
# @pytest.fixture(scope="module")
# def output_your_code():
#     return extract_quotes()
#
#
# def test_quotes_type(output_your_code):
#     assert type(output_your_code) == dict
#
#
# def test_quotes_len(output_your_code):
#     assert len(output_your_code) == 10
#
#
# @pytest.mark.parametrize("author, quote",
#                          zip(expected_authors, expected_quotes))
# def test_quotes_dict_content(author, quote, output_your_code):
#     assert output_your_code.get(author) == quote
#
# import pytest
#
# from wc import BiteStats
#
#
# @pytest.fixture(scope="module")
# def bite_stats():
#     return BiteStats()
#
#
# def test_number_bites_accessed(bite_stats):
#     assert bite_stats.number_bites_accessed == 176
#
#
# def test_number_bites_resolved(bite_stats):
#     assert bite_stats.number_bites_resolved == 115
#
#
# def test_number_users_active(bite_stats):
#     assert bite_stats.number_users_active == 114
#
#
# def test_number_users_solving_bites(bite_stats):
#     assert bite_stats.number_users_solving_bites == 76
#
#
# def test_top_bite_by_number_of_clicks(bite_stats):
#     assert int(bite_stats.top_bite_by_number_of_clicks) == 101
#
#
# def test_top_user_by_bites_completed(bite_stats):
#     assert bite_stats.top_user_by_bites_completed == 'mcaberasu'
#
# import string
#
# import pytest
#
# from wc import suggest_word, load_words
#
#
# @pytest.fixture(scope='module')
# def a_words():
#     """Get only a[abcdefghijklm]-words to speed up tests"""
#     words = load_words()
#     return {word for word in words
#             if word.startswith('a') and len(word) > 1
#             and word[1] in string.ascii_letters[:13]}
#
#
# @pytest.mark.parametrize("word, expected", [
#     ('acheive', 'achieve'),
#     ('accross', 'across'),
#     ('acceptible', 'acceptable'),
#     ('allmost', 'almost'),
#     ('aquire', 'acquire'),
#     ('agressive', 'aggressive'),
#     ('accomodate', 'accommodate'),
#     ('accidentaly', 'accidentally'),
# ])
# def test_suggest_word(word, expected, a_words):
#     assert suggest_word(word, words=a_words) == expected
#
# import pytest
#
# from wc import get_number_books_read
#
#
# @pytest.mark.parametrize("goal, date_str, expected", [
#     (52, 'Sunday, March 18th, 2019', 12),
#     (52, 'Sunday, March 25th, 2019', 13),
#     (52, 'April 2nd, 2019', 14),
#     (100, 'Sunday, March 18th, 2019', 23),
#     (100, 'Sunday, March 25th, 2019', 25),
#     (100, '2019-04-02', 26),
#     (52, None, 11),
#     (100, None, 21),
#     (100, '11-20-2019', 90),
#     (100, '5/20/2019', 40),
# ])
# def test_get_number_books_read(goal, date_str, expected):
#     assert get_number_books_read(goal, date_str) == expected
#
#
# def test_not_positive_goal_exception():
#     with pytest.raises(ValueError):
#         get_number_books_read(0)
#     with pytest.raises(ValueError):
#         get_number_books_read(-1)
#
#
# def test_past_date_exception():
#     with pytest.raises(ValueError):
#         get_number_books_read(52, '5-20-2018')

# import pytest
#
# from wc import Actor, Movie, get_age
#
#
# actors = [
#     Actor('Wesley Snipes', 'July 31, 1962'),
#     Actor('Robert de Niro', 'August 17, 1943'),
#     Actor('Jennifer Aniston', 'February 11, 1969'),
#     Actor('Mikey Rourke', 'September 16, 1952'),
#     Actor('Al Pacino', 'July 31, 1962'),
#     Actor('Alec Baldwin', 'July 31, 1962'),
#     Actor('Michelle Pfeiffer', 'April 29, 1958'),
# ]
# movies = [
#     Movie('New Jack City', 'January 17, 1991'),
#     Movie('Goodfellas', 'October 19, 1990'),
#     Movie('Horrible Bosses', 'September 16, 2011'),
#     Movie('Harley Davidson and the Marlboro Man', 'December 28, 1991'),
#     Movie('Heat', 'December 15, 1995'),
#     Movie('Glengarry Glen Ross', 'September 29, 1992'),
#     Movie('Scarface', 'March 12, 1984'),
# ]
# return_strings = [
#     'Wesley Snipes was 28 years old when New Jack City came out.',
#     'Robert de Niro was 47 years old when Goodfellas came out.',
#     'Jennifer Aniston was 42 years old when Horrible Bosses came out.',
#     'Mikey Rourke was 39 years old when Harley Davidson and the Marlboro Man came out.',  # noqa E501
#     'Al Pacino was 33 years old when Heat came out.',
#     'Alec Baldwin was 30 years old when Glengarry Glen Ross came out.',
#     'Michelle Pfeiffer was 25 years old when Scarface came out.',
# ]
#
#
# @pytest.mark.parametrize('actor, movie, expected',
#                          zip(actors, movies, return_strings))
# def test_get_age(actor, movie, expected):
#     assert get_age(actor, movie) == expected
#
# import pytest
#
# from wc import get_income_distribution
#
# EXPECTED = {'High income': ['Aruba',
#                             'Argentina',
#                             'Antigua and Barbuda',
#                             'Bahamas, The',
#                             'Barbados',
#                             'Chile',
#                             'Curacao',
#                             'Cayman Islands',
#                             'St. Kitts and Nevis',
#                             'St. Martin (French part)',
#                             'Panama',
#                             'Puerto Rico',
#                             'Sint Maarten (Dutch part)',
#                             'Turks and Caicos Islands',
#                             'Trinidad and Tobago',
#                             'Uruguay',
#                             'British Virgin Islands',
#                             'Virgin Islands (U.S.)'],
#             'Low income': ['Haiti'],
#             'Lower middle income': ['Bolivia',
#                                     'Honduras',
#                                     'Nicaragua',
#                                     'El Salvador'],
#             'Upper middle income': ['Belize',
#                                     'Brazil',
#                                     'Colombia',
#                                     'Costa Rica',
#                                     'Cuba',
#                                     'Dominica',
#                                     'Dominican Republic',
#                                     'Ecuador',
#                                     'Grenada',
#                                     'Guatemala',
#                                     'Guyana',
#                                     'Jamaica',
#                                     'St. Lucia',
#                                     'Mexico',
#                                     'Peru',
#                                     'Paraguay',
#                                     'Suriname',
#                                     'St. Vincent and the Grenadines',
#                                     'Venezuela, RB']}
#
#
# @pytest.fixture(scope="module")
# def actual():
#     return get_income_distribution()
#
#
# @pytest.mark.parametrize("income, countries", EXPECTED.items())
# def test_return_function(actual, income, countries):
#     assert income in actual
#     assert sorted(actual[income]) == sorted(countries)
#
# from wc import person_max_bmi, data
#
#
# def test_person_max_bmi():
#     assert person_max_bmi() == ('Yoda', 39.03)
#
#
# def test_person_max_bmi_smaller_dataset():
#     newdata = '\n'.join(data.splitlines()[:10])
#     assert person_max_bmi(newdata) == ('Owen Lars', 37.87)
#
#
# def test_person_max_bmi_another_smaller_dataset():
#     newdata = '\n'.join([row for row in data.splitlines()
#                          if row.lstrip()[:4] not in ('Owen', 'Yoda')])
#     assert person_max_bmi(newdata) == ('IG-88', 35.0)
# import pytest
# from wc import top_python_questions
#
# actual_return = top_python_questions()
# expected_return = [
#     ('What does the “yield” keyword do?', 9169),
#     ('Does Python have a ternary conditional operator?', 5135),
#     ('What does if __name__ == “__main__”: do?', 4927),
#     ('Calling an external command in Python', 4190),
#     ('How to merge two dictionaries in a single expression?', 3874),
#     ('How do I sort a dictionary by value?', 3394),
#     ('Using global variables in a function', 2768),
#     ('Understanding slice notation', 2707),
#     ('How to make a flat list out of list of lists', 2545),
#     ('How do I install pip on Windows?', 2388),
#     ('How do I pass a variable by reference?', 2295),
#     ('How to clone or copy a list?', 2063),
#     ('How to read a file line-by-line into a list?', 2000),
#     ('Converting string into datetime', 1816),
#     ('How to print without newline or space?', 1615),
#     ('Select rows from a DataFrame based on '
#      'values in a column in pandas', 1304),
#     ("Why does comparing strings using either '==' or 'is' "
#      'sometimes produce a different result?', 1008)
# ]
#
#
# @pytest.mark.parametrize('actual, expected',
#                          zip(actual_return, expected_return)
#                          )
# def test_top_python_questions(actual, expected):
#     assert actual == expected
#
# from time import time
#
# import pytest
#
# from wc import cached_fib
#
# N = 30
#
#
# def nocache_fib(n):
#     if n < 2:
#         return n
#     return nocache_fib(n - 1) + nocache_fib(n - 2)
#
#
# def _run(func):
#     start = time()
#     ret = func(N)
#     end = time()
#     return ret, end - start
#
#
# @pytest.fixture(scope='module')
# def not_cached():
#     return _run(nocache_fib)
#
#
# @pytest.fixture(scope='module')
# def cached():
#     return _run(cached_fib)
#
#
# def test_correct_fibonacci(cached):
#     ret, _ = cached
#     err = 'Did not assert fibonacci return for n=30'
#     assert ret == 832040, err
#
#
# def test_cached_faster_than_non_cached(not_cached, cached):
#     _, t1 = not_cached
#     _, t2 = cached
#     err = 'Cached version is not at least 10x faster'
#     assert t2 < t1/10, err
#
# from wc import (cur,
#                  player_with_max_points_per_game,
#                  number_of_players_from_duke,
#                  avg_years_active_players_stanford,
#                  year_with_most_new_players)
#
#
# def test_total_row_count_after_import():
#     sql = '''SELECT COUNT(*) FROM players'''
#     cur.execute(sql)
#     ret = cur.fetchall()
#     assert ret[0][0] == 3961
#
#
# def test_player_with_max_points_per_game():
#     assert player_with_max_points_per_game() == 'Michael Jordan'
#
#
# def test_number_of_players_from_duke():
#     assert number_of_players_from_duke() == 58
#
#
# def test_avg_years_active_players_stanford():
#     assert round(avg_years_active_players_stanford(), 2) == 4.58
#
#
# def test_year_with_most_new_players():
#     assert int(year_with_most_new_players()) == 1984

#
# from datetime import date
#
# import pytest
#
#
# from wc import get_mothers_day_date
#
#
# def test_check_type():
#     assert type(get_mothers_day_date(2019)) == date
#
#
# @pytest.mark.parametrize('arg,expected', [
#     (2014, date(2014, 5, 11)),
#     (2015, date(2015, 5, 10)),
#     (2016, date(2016, 5, 8)),
#     (2017, date(2017, 5, 14)),
#     (2018, date(2018, 5, 13)),
#     (2019, date(2019, 5, 12)),
#     (2020, date(2020, 5, 10)),
#     (2021, date(2021, 5, 9)),
#     (2022, date(2022, 5, 8)),
#     (2023, date(2023, 5, 14)),
#     (2024, date(2024, 5, 12)),
# ])
# def test_return_various_years(arg, expected):
#     assert get_mothers_day_date(arg) == expected
# import inspect
#
# import pytest
#
# from wc import Person, Father, Mother, Child
#
#
# @pytest.fixture
# def person():
#     return Person()
#
#
# @pytest.fixture
# def dad():
#     return Father()
#
#
# @pytest.fixture
# def mom():
#     return Mother()
#
#
# @pytest.fixture
# def child():
#     return Child()
#
#
# def test_string_repr_person(person):
#     assert str(person) == 'I am a person'
#
#
# def test_string_repr_dad(dad):
#     assert str(dad) == 'I am a person and cool daddy'
#
#
# def test_string_repr_mom(mom):
#     assert str(mom) == 'I am a person and awesome mom'
#
#
# def test_string_repr_child(child):
#     assert str(child) == 'I am the coolest kid'
#
#
# def test_mro_of_person():
#     assert Person.__mro__ == (Person, object)
#
#
# def test_mro_of_dad():
#     assert Father.__mro__ == (Father, Person, object)
#
#
# def test_mro_of_mom():
#     assert Mother.__mro__ == (Mother, Person, object)
#
#
# def test_mro_of_child():
#     assert Child.__mro__ == (Child, Father, Mother, Person, object)
#
#
# def test_subclass_person():
#     assert issubclass(Person, object)
#
#
# def test_subclass_dad():
#     assert issubclass(Father, Person)
#     assert issubclass(Father, object)
#
#
# def test_subclass_mom():
#     assert issubclass(Mother, Person)
#     assert issubclass(Mother, object)
#
#
# def test_subclass_child():
#     assert issubclass(Child, Father)
#     assert issubclass(Child, Mother)
#     assert issubclass(Child, Person)
#     assert issubclass(Child, object)
#
#
# def test_use_inheritance():
#     # dry code!
#     # should not duplicate substr in subclass
#     substr = 'I am a person'
#     for src in (inspect.getsource(Father),
#                 inspect.getsource(Mother)):
#         assert substr not in src
#
# from unittest.mock import patch, Mock
#
# import requests
#
# from wc import nxapi_show_version
#
# switch_output = dict(
#     kern_uptm_secs=21,
#     kick_file_name='bootflash:///nxos.9.2.1.bin.S2460',
#     rr_service=None,
#     module_id='Supervisor Module',
#     kick_tmstmp='07/11/2018 00:01:44',
#     bios_cmpl_time='05/17/2018',
#     bootflash_size=20971520,
#     kickstart_ver_str='9.2(1)',
#     kick_cmpl_time='7/9/2018 9:00:00',
#     chassis_id='Nexus9000 C9504 (4 Slot) Chassis',
#     proc_board_id='SAL171211LX',
#     memory=16077872,
#     manufacturer='Cisco Systems, Inc.',
#     kern_uptm_mins=26,
#     bios_ver_str='05.31',
#     cpu_name='Intel(R) Xeon(R) CPU D-1528 @ 1.90GHz',
#     kern_uptm_hrs=2,
#     rr_usecs=816550,
#     rr_sys_ver='9.2(1)0',
#     rr_reason='Reset Requested by CLI command reload',
#     rr_ctime='Wed Jul 11 20:44:39 2018',
#     header_str='Cisco Nexus Operating System (NX-OS) Software',
# )
#
#
# @patch.object(requests, 'post')
# def test_get_version(mock_post):
#     response = dict(result=dict(body=switch_output))
#     mock_post.return_value = Mock(json=lambda: response)
#     assert nxapi_show_version() == "9.2(1)"
#
#
# @patch.object(requests, 'post')
# def test_get_different_version(mock_post):
#     switch_output['kickstart_ver_str'] = "7.2(0)"
#     response = dict(result=dict(body=switch_output))
#     mock_post.return_value = Mock(json=lambda: response)
#     assert nxapi_show_version() == "7.2(0)"
#
# from pathlib import Path
# from tempfile import TemporaryDirectory
#
# import pytest
#
# from wc import get_most_complex_bites, TMP
#
# BITES_CSV = TMP / 'intro_bites.csv'
# INTRO_BITE_STATS = """Bite;Difficulty
# Bite 101. f-strings and a simple if/else;3.52
# Bite 102. Infinite loop, input, continue and break;3.59
# Bite 103. Loop through a dictionary and pluralise a word;3.21
# Bite 104. Split and join;2.91
# Bite 105. Slice and dice;5.0
# Bite 106. Strip out vowels and count the number of replacements;4.73
# Bite 107. Filter numbers with a list comprehension;1.89
# Bite 108. Loop over a dict of namedtuples calculating a total score;4.83
# Bite 109. Workout dict lookups and raising an exception;2.75
# Bite 110. Type conversion and exception handling;1.5
# """
#
#
# @pytest.fixture
# def intro_bites():
#     with TemporaryDirectory(dir=TMP):
#         with open(BITES_CSV, 'w') as f:
#             f.write(INTRO_BITE_STATS)
#     return BITES_CSV
#
#
# @pytest.mark.parametrize("N, expected", [
#     (2, ['88', '31']),
#     (6, ['88', '31', '50', '90', '179', '98']),
#     (10, ['88', '31', '50', '90', '179', '98', '190', '42', '69', '40']),
# ])
# def test_different_args_for_N(N, expected):
#     actual = get_most_complex_bites(N)
#     # str or int for IDs is fine with us
#     actual = [str(i) for i in actual]
#     assert actual == expected
#
#
# @pytest.mark.parametrize("N, expected", [
#     (1, ['105']),
#     (3, ['105', '108', '106']),
#     # res is max = size of bites in file:
#     (15, ['105', '108', '106', '102', '101', '103',
#           '104', '109', '107', '110']),
# ])
# def test_only_intro_bites(intro_bites, N, expected):
#     actual = get_most_complex_bites(N, stats=intro_bites)
#     # str or int for IDs is fine with us
#     actual = [str(i) for i in actual]
#     assert actual == expected
#
# from typing import get_type_hints
#
# import pytest
#
# from wc import Employee
#
#
# @pytest.fixture(scope="module")
# def employee():
#     return Employee("Mohhinder", "Suresh", 5, 8, 12.75)
#
#
# def test_employee_type_hints(employee):
#     actual = get_type_hints(employee)
#     expected_type_hints = {
#         "first_name": str,
#         "last_name": str,
#         "days_per_week": int,
#         "hours_per_day": float,
#         "wage": float,
#     }
#     assert actual == expected_type_hints
#
#
# def test_rounder_type_hints(employee):
#     actual = get_type_hints(employee._rounder)
#     expected_type_hints = {
#         "number": float,
#         "places": int,
#         "return": str,
#     }
#     assert actual == expected_type_hints
#
#
# def test_weekly_pay(employee):
#     assert isinstance(employee.weekly_pay, str)
#
# import pytest
#
# from wc import (get_pycon_speaker_first_names,
#                      get_percentage_of_female_speakers)
#
#
# @pytest.fixture(scope='module')
# def first_names():
#     return get_pycon_speaker_first_names()
#
#
# def test_get_pycon_speaker_first_names(first_names):
#     assert len(first_names) == 112
#     assert 'Luciano' in first_names
#     assert 'Erin' in first_names
#     assert 'Rachael' in first_names
#
#
# def test_get_percentage_of_female_speakers(first_names):
#     actual = get_percentage_of_female_speakers(first_names)
#     expected = 28.57
#     assert actual == expected
#
# import pytest
#
# from wc import check_split
#
#
# @pytest.mark.parametrize("args, expected", [
#     (('$8.68', '4.75%', '10%', 3), '$10.00'),
#     (('$8.44', '6.75%', '11%', 3), '$10.00'),
#     (('$9.99', '3.25%', '10%', 2), '$11.34'),
#     (('$186.70', '6.75%', '18%', 6), '$235.17'),
#     (('$191.57', '6.75%', '15%', 6), '$235.18'),
#     (('$0.00', '0%', '0%', 1), '$0.00'),
#     (('$100.03', '0%', '0%', 4), '$100.03'),
#     (('$141.86', '2%', '18%', 9), '$170.75'),
#     (('$16.99', '10%', '20%', 1), '$22.43'),
#     (('$16.99', '10%', '20%', 2), '$22.43'),
#     (('$16.99', '10%', '20%', 3), '$22.43'),
#     (('$16.99', '10%', '20%', 4), '$22.43'),
# ])
# def test_check_split(args, expected):
#     grand_total, splits = check_split(*args)
#     assert grand_total == expected
#     assert grand_total == f'${sum(splits)}'
#
# import inspect
#
# from wc import sum_numbers
#
#
# def test_functionality():
#     numbers = [1, 2, 0, 4, 5, 12, 'a', 3]
#     actual = list(sum_numbers(numbers))
#     expected = [0.5, 0.0, 0.8, 0.4166666666666667]
#     assert actual == expected
#
#
# def test_use_of_idioms():
#     src = inspect.getsource(sum_numbers)
#     assert 'try' not in src
#     assert 'except ' not in src
#     assert 'yield' in src
#     assert 'TypeError' in src
#     assert 'ZeroDivisionError' in src
#     assert src.count('suppress(') in (1, 2)
#     assert src.count('with') in (1, 2)
#
# import inspect
#
# import pytest
#
# from wc import get_len_help_text
#
#
# def test_pow():
#     assert get_len_help_text(pow) == 280
#
#
# def test_max():
#     assert get_len_help_text(max) == 398
#
#
# def test_bad_input():
#     max1 = object()
#     with pytest.raises(ValueError):
#         get_len_help_text(max1)
#
#
# def test_another_bad_input():
#     with pytest.raises(ValueError):
#         get_len_help_text('string')
#
#
# def test_src():
#     src = inspect.getsource(get_len_help_text)
#     assert 'help' in src
#     assert 'redirect_stdout' in src
# from datetime import date
# from itertools import islice
#
# from wc import gen_bite_planning
#
# TODAY = date(2019, 8, 25)
#
#
# def test_one_bite_a_day():
#     gen = gen_bite_planning(num_bites=1, num_days=1, start_date=TODAY)
#     actual = list(islice(gen, 10))
#     expected = [date(2019, 8, 26), date(2019, 8, 27),
#                 date(2019, 8, 28), date(2019, 8, 29),
#                 date(2019, 8, 30), date(2019, 8, 31),
#                 date(2019, 9, 1), date(2019, 9, 2),
#                 date(2019, 9, 3), date(2019, 9, 4)]
#     assert actual == expected
#
#
# def test_two_bites_every_three_days():
#     gen = gen_bite_planning(num_bites=2, num_days=3, start_date=TODAY)
#     actual = list(islice(gen, 10))
#     expected = [date(2019, 8, 28), date(2019, 8, 28),
#                 date(2019, 8, 31), date(2019, 8, 31),
#                 date(2019, 9, 3), date(2019, 9, 3),
#                 date(2019, 9, 6), date(2019, 9, 6),
#                 date(2019, 9, 9), date(2019, 9, 9)]
#     assert actual == expected
#
#
# def test_one_bite_every_other_day():
#     gen = gen_bite_planning(num_bites=1, num_days=2, start_date=TODAY)
#     actual = list(islice(gen, 10))
#     expected = [date(2019, 8, 27), date(2019, 8, 29),
#                 date(2019, 8, 31), date(2019, 9, 2),
#                 date(2019, 9, 4), date(2019, 9, 6),
#                 date(2019, 9, 8), date(2019, 9, 10),
#                 date(2019, 9, 12), date(2019, 9, 14)]
#     assert actual == expected
#
# import json
# import os
# from pathlib import Path
# from unittest.mock import patch
# from urllib.request import urlretrieve
#
# from wc import (get_best_seller_titles,
#                  URL_NON_FICTION, URL_FICTION)
#
# TMP = Path(os.getenv("TMP", "/tmp"))
#
# FICTION = TMP / 'nyt-fiction.json'
# if not FICTION.exists():
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/nyt-fiction.json',
#         FICTION
#     )
#
# NON_FICTION = TMP / 'nyt-nonfiction.json'
# if not NON_FICTION.exists():
#     urlretrieve(
#         'https://bites-data.s3.us-east-2.amazonaws.com/nyt-nonfiction.json',
#         NON_FICTION
#     )
#
#
# def mocked_requests_get(*args, **kwargs):
#     """https://stackoverflow.com/a/28507806"""
#
#     class MockResponse:
#
#         def __init__(self, json_data, status_code):
#             self.json_data = json_data
#             self.status_code = status_code
#             self.ok = True
#
#         def json(self):
#             return self.json_data
#
#         def raise_for_status(self):
#             pass
#
#     url = args[0]
#     fname = NON_FICTION if 'nonfiction' in url else FICTION
#     with open(fname) as f:
#         return MockResponse(json.loads(f.read()), 200)
#
#     return MockResponse(None, 404)
#
#
# @patch('requests.get', side_effect=mocked_requests_get)
# def test_response_nonfiction(mock_get):
#     assert get_best_seller_titles(url=URL_NON_FICTION) == [
#         ('BETWEEN THE WORLD AND ME', 86),
#         ('EDUCATED', 79),
#         ('BECOMING', 41),
#         ('THE SECOND MOUNTAIN', 18),
#         ('THE PIONEERS', 16),
#         ('MAYBE YOU SHOULD TALK TO SOMEONE', 14),
#         ('UNFREEDOM OF THE PRESS', 14),
#         ('RANGE', 9),
#         ('THREE WOMEN', 7),
#         ('TRICK MIRROR', 3),
#         ('HOW TO BE AN ANTIRACIST', 2),
#         ('KOCHLAND', 2),
#         ('THANK YOU FOR MY SERVICE', 1),
#         ('THE OUTLAW OCEAN', 1),
#         ('GODS OF THE UPPER AIR', 1)
#     ]
#
#
# @patch('requests.get', side_effect=mocked_requests_get)
# def test_response_fiction(mock_get):
#     assert get_best_seller_titles(url=URL_FICTION) == [
#         ('WHERE THE CRAWDADS SING', 51),
#         ('THE SILENT PATIENT', 25),
#         ('EVVIE DRAKE STARTS OVER', 7),
#         ('THE NICKEL BOYS', 6),
#         ('ASK AGAIN, YES', 6),
#         ('ONE GOOD DEED', 5),
#         ('THE INN', 3),
#         ('THE TURN OF THE KEY', 3),
#         ('OUTFOX', 3),
#         ('THE BITTERROOTS', 2),
#         ('INLAND', 2),
#         ('OLD BONES', 1),
#         ('THE LAST WIDOW', 1),
#         ('THE WHISPER MAN', 1),
#         ('TIDELANDS', 1)
#     ]
#
#
#
# import types
#
# from wc import group
#
#
# def test_split_10_ints_by_3():
#     iterable = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#     n = 3
#     actual = group(iterable, n)
#     expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]
#     assert actual == expected
#
#
# def test_passing_in_tuple():
#     iterable = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
#     n = 3
#     actual = group(iterable, n)
#     expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]
#     assert actual == expected
#
#
# def test_passing_in_generator():
#     iterable = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#     gen = (i for i in iterable)
#     assert isinstance(gen, types.GeneratorType)
#     n = 3
#     actual = group(gen, n)
#     expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
#     assert actual == expected
#
#
# def test_different_iterable_size():
#     iterable = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] * 2
#     n = 3
#     actual = group(iterable, n)
#     expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 1, 2],
#                 [3, 4, 5], [6, 7, 8], [9, 10]]
#     assert actual == expected
#
#
# def test_different_n():
#     iterable = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] * 2
#     n = 5
#     actual = group(iterable, n)
#     expected = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10],
#                 [1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]
#     assert actual == expected
#
# import pytest
#
# from wc import get_octal_from_file_permission
#
#
# @pytest.mark.parametrize("input_arg, expected", [
#     ('-----x-w-', '012'), ('-----x-wx', '013'), ('-----xr--', '014'),
#     ('-----xr-x', '015'), ('-----xrw-', '016'), ('-----xrwx', '017'),
#     ('----w--wx', '023'), ('----w-r--', '024'), ('----w-r-x', '025'),
#     ('----w-rw-', '026'), ('----w-rwx', '027'), ('----wxr--', '034'),
#     ('----wxr-x', '035'), ('----wxrw-', '036'), ('----wxrwx', '037'),
#     ('---r--r-x', '045'), ('---r--rw-', '046'), ('---r--rwx', '047'),
#     ('---r-xrw-', '056'), ('---r-xrwx', '057'), ('---rw-rwx', '067'),
#     ('--x-w--wx', '123'), ('--x-w-r--', '124'), ('--x-w-r-x', '125'),
#     ('--x-w-rw-', '126'), ('--x-w-rwx', '127'), ('--x-wxr--', '134'),
#     ('--x-wxr-x', '135'), ('--x-wxrw-', '136'), ('--x-wxrwx', '137'),
#     ('--xr--r-x', '145'), ('--xr--rw-', '146'), ('--xr--rwx', '147'),
#     ('--xr-xrw-', '156'), ('--xr-xrwx', '157'), ('--xrw-rwx', '167'),
#     ('-w--wxr--', '234'), ('-w--wxr-x', '235'), ('-w--wxrw-', '236'),
#     ('-w--wxrwx', '237'), ('-w-r--r-x', '245'), ('-w-r--rw-', '246'),
#     ('-w-r--rwx', '247'), ('-w-r-xrw-', '256'), ('-w-r-xrwx', '257'),
#     ('-w-rw-rwx', '267'), ('-wxr--r-x', '345'), ('-wxr--rw-', '346'),
#     ('-wxr--rwx', '347'), ('-wxr-xrw-', '356'), ('-wxr-xrwx', '357'),
#     ('-wxrw-rwx', '367'), ('r--r-xrw-', '456'), ('r--r-xrwx', '457'),
#     ('r--rw-rwx', '467'), ('r-xrw-rwx', '567'),
# ])
# def test_octal_results_for_different_rwx_combinations(input_arg, expected):
#     assert get_octal_from_file_permission(input_arg) == expected
#
# from wc import get_top_titles, Entry
#
# homepage = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#             "news.python.sc/index.html")
# page2 = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#          "news.python.sc/index2.html")
#
#
# def test_homepage():
#     actual = get_top_titles(homepage)
#     expected = [
#         Entry(title='How do you set up your Python development environment?',
#               points=15, comments=8),
#         Entry(title='Python alternative to Docker (www.mattlayman.com)',
#               points=9, comments=4),
#         Entry(title='Debugging Python programs (stribny.name)',
#               points=9, comments=3),
#         Entry(title='New features planned for Python 4.0 (charlesleifer.com)',
#               points=9, comments=2),
#         Entry(title='Python 3.8 is out (www.python.org)',
#               points=9, comments=0),
#     ]
#     assert actual == expected
#
#
# def test_page2():
#     actual = get_top_titles(page2, top=2)
#     expected = [
#         Entry(title='Django REST Framework - Typed Views (github.com)',
#               points=4, comments=0),
#         Entry(title=('Show 🐍: A news aggregator for the Python community '
#                      'written in Python/Django (github.com)'),
#               points=3, comments=1),
#     ]
#     assert actual == expected
#
# import csv
# from json.decoder import JSONDecodeError
# from urllib.request import urlretrieve
#
# import pytest
#
# from wc import convert_to_csv, EXCEPTION, TMP
#
# mount_data = (
#     'https://bites-data.s3.us-east-2.amazonaws.com/'
#     'mount-data{}.json'
# )
#
# mount1_expected = [
#     ['creatureId', 'icon', 'isAquatic', 'isFlying', 'isGround', 'isJumping',
#      'itemId', 'name', 'qualityId', 'spellId'],
#     ['32158', 'ability_mount_drake_blue', 'False', 'True', 'True', 'False',
#      '44178', 'Albino Drake', '4', '60025'],
#     ['63502', 'ability_mount_hordescorpionamber', 'True', 'False', 'True',
#      'True', '85262', 'Amber Scorpion', '4', '123886'],
#     ['24487', 'ability_mount_warhippogryph', 'False', 'True', 'True', 'False',
#      '45725', 'Argent Hippogryph', '4', '232412'],
# ]
#
# mount2_expected = [
#     ['creatureId', 'icon', 'isAquatic', 'isFlying', 'isGround', 'isJumping',
#      'itemId', 'name', 'qualityId', 'spellId'],
#     ['71381', 'ability_mount_dragonhawkarmorallliance', 'False', 'True',
#      'True', 'False', '98259', 'Armored Blue Dragonhawk', '4', '142478'],
#     ['304', 'spell_nature_swiftness', 'True', 'False', 'True', 'True', '0',
#      'Felsteed', '1', '5784'],
#     ['119386', 'inv_warlockmount', 'False', 'True', 'True', 'False', '0',
#      "Netherlord's Chaotic Wrathsteed", '1', '232412'],
# ]
#
#
# @pytest.mark.parametrize("file_no, expected, exception", [
#     (1, mount1_expected, False),
#     (2, mount2_expected, False),
#     (3, None, True),
# ])
# def test_json2csv(file_no, expected, exception, capfd):
#     mount_json = TMP / f'mount{file_no}.json'
#     mount_csv = TMP / f'mount{file_no}.csv'
#
#     urlretrieve(mount_data.format(file_no), mount_json)
#
#     if exception:
#         with pytest.raises(JSONDecodeError) as exc:
#             convert_to_csv(mount_json)
#             assert 'Invalid control character' in str(exc)
#
#         # testing you actually caught the exception!
#         output = capfd.readouterr()[0].strip()
#         assert output == EXCEPTION
#         return
#
#     convert_to_csv(mount_json)
#     with open(mount_csv) as csv_file:
#         actual = list(csv.reader(csv_file))
#         assert actual == expected
#
# import pytest
#
# from wc import create_gravatar_url
#
# BASE_URL = "https://www.gravatar.com/avatar/"
# HASHED_INFO_EMAIL = "ff2de96de035e1ccdb39ca31d3fe4a5c"
# HASHED_SUPPORT_EMAIL = "1c888a408baa7a685c7c06155e48de84"
# SIZE, DEFAULT = 200, 'robohash'
#
# EXPECTED = iter([  # make an iterator
#     f'{BASE_URL}{HASHED_INFO_EMAIL}?s={SIZE}&r=g&d={DEFAULT}',
#     f'{BASE_URL}{HASHED_INFO_EMAIL}?s={SIZE}&r=g&d={DEFAULT}',
#     f'{BASE_URL}{HASHED_INFO_EMAIL}?s=40&r=g&d={DEFAULT}',
#     f'{BASE_URL}{HASHED_SUPPORT_EMAIL}?s={SIZE}&r=g&d={DEFAULT}',
#     f'{BASE_URL}{HASHED_SUPPORT_EMAIL}?s={SIZE}&r=g&d={DEFAULT}',
#     f'{BASE_URL}{HASHED_SUPPORT_EMAIL}?s=1000&r=g&d={DEFAULT}',
# ])
#
#
# @pytest.mark.parametrize("email, size", [
#     ("info@pybit.es", 200),
#     ("info@pybit.es ", 200),
#     ('info@pybit.ES', 40),
#     ('support@pybit.es', 200),
#     ('support@PYBIT.es', 200),
#     (' support@pybit.es', 1000),
# ])
# def test_gravatar(email, size):
#     actual = create_gravatar_url(email, size=size)
#     expected = next(EXPECTED)
#     assert actual == expected
#
# import pytest
#
# from wc import Thumbs
#
#
# @pytest.fixture(scope="module")
# def thumbs():
#     return Thumbs()
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (-10, "👎 (10x)"),
#     (-9, "👎 (9x)"),
#     (-8, "👎 (8x)"),
#     (-7, "👎 (7x)"),
#     (-6, "👎 (6x)"),
#     (-5, "👎 (5x)"),
#     (-4, "👎 (4x)"),
#     (-3, "👎👎👎"),
#     (-2, "👎👎"),
#     (-1, "👎"),
#     (1, "👍"),
#     (2, "👍👍"),
#     (3, "👍👍👍"),
#     (4, "👍 (4x)"),
#     (5, "👍 (5x)"),
#     (6, "👍 (6x)"),
#     (7, "👍 (7x)"),
#     (8, "👍 (8x)"),
#     (9, "👍 (9x)"),
#     (10, "👍 (10x)"),
# ])
# def test_operator_overloading_works_both_ways(arg, expected, thumbs):
#     assert thumbs * arg == arg * thumbs == expected
#
#
# def test_exception(thumbs):
#     with pytest.raises(ValueError):
#         thumbs * 0
#     with pytest.raises(ValueError):
#         0 * thumbs
#
# from wc import gold_prices, years_gold_value_decreased
#
#
# def test_gold_prices_full_data_set():
#     actual = years_gold_value_decreased()
#     expected = (2013, 2009)
#     assert actual == expected
#
#
# def test_gold_prices_1950_1999():
#     data = '\n'.join(gold_prices.strip().splitlines()[:10])
#     actual = years_gold_value_decreased(data)
#     expected = (1981, 1979)
#     assert actual == expected
#
#
# def test_gold_prices_till_1980_1989():
#     data = '\n'.join(gold_prices.strip().splitlines()[-8:-6])
#     actual = years_gold_value_decreased(data)
#     expected = (1981, 1987)
#     assert actual == expected
#
# from pathlib import Path
# import re
# from time import sleep
# from zipfile import ZipFile
#
# from wc import zip_last_n_files, ZIP_FILE, TMP
#
# LOG_DIR = TMP / 'logs'
#
#
# def test_zip_3_last_files(tmp_path):
#     log_dir = tmp_path / "logs"
#     log_dir.mkdir()
#     for i in range(1, 10, 2):
#         sleep(0.01)
#         p = log_dir / f"{i}.log"
#         p.write_text('log line')
#     zip_file = tmp_path / ZIP_FILE
#     zip_last_n_files(directory=log_dir, zip_file=zip_file)
#     zip_ = ZipFile(zip_file)
#     files = sorted(zip_.namelist())
#     assert len(files) == 3
#     f1, f2, f3 = files
#     assert re.match(r'^5_\d{4}-\d{2}-\d{2}.log$', f1)
#     assert re.match(r'^7_\d{4}-\d{2}-\d{2}.log$', f2)
#     assert re.match(r'^9_\d{4}-\d{2}-\d{2}.log$', f3)
#
#
# def test_zip_2_last_files(tmp_path):
#     log_dir = tmp_path / "logs2"
#     log_dir.mkdir()
#     for i in range(20, 6, -3):
#         sleep(0.01)
#         p = log_dir / f"{i}.log"
#         p.write_text('log line')
#     zip_file = tmp_path / ZIP_FILE
#     zip_last_n_files(directory=log_dir, zip_file=zip_file, n=2)
#     zip_ = ZipFile(zip_file)
#     files = sorted(zip_.namelist())
#     assert len(files) == 2
#     f1, f2 = files
#     assert re.match(r'^11_\d{4}-\d{2}-\d{2}.log$', f1)
#     assert re.match(r'^8_\d{4}-\d{2}-\d{2}.log$', f2)
#
# import pytest
#
# from wc import capitalize_sentences
#
# lorem_ipsum = """
# Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor!
# Pulvinar sapien et ligula ullamcorper malesuada proin libero nunc consequat?
# Sed viverra tellus in hac habitasse platea dictumst vestibulum.
# Morbi tempus iaculis urna id volutpat.
# Enim blandit volutpat maecenas volutpat.
# Morbi tristique senectus et netus!
# Massa tincidunt nunc pulvinar sapien?
# Nunc aliquet bibendum enim facilisis gravida neque convallis a.
# Enim blandit volutpat maecenas volutpat blandit aliquam etiam erat velit.
# Id diam maecenas ultricies mi eget mauris?
# Diam quis enim lobortis scelerisque fermentum dui faucibus in ornare!
# Gravida in fermentum et sollicitudin ac orci phasellus!
# Ut diam quam nulla porttitor massa id neque aliquam.
# Sit amet dictum sit amet justo donec enim diam vulputate.
# Risus sed vulputate odio ut?
# Justo eget magna fermentum iaculis eu non!
# At auctor urna nunc id.
# At erat pellentesque adipiscing commodo elit at imperdiet!
# Molestie nunc non blandit massa enim nec dui?
# Lorem donec massa sapien faucibus et molestie ac feugiat.
# """.strip().splitlines()
# text1, text2, text3 = lorem_ipsum[:5], lorem_ipsum[5:13], lorem_ipsum[13:]
#
#
# @pytest.mark.parametrize("text", [
#     text1, text2, text3
# ])
# def test_capitalize_sentences(text):
#     expected = " ".join(text)
#     arg = expected.lower()
#     assert capitalize_sentences(arg) == expected
#
# import pytest
#
# from wc import timings_log, get_bite_with_fastest_avg_test
#
#
# @pytest.fixture(scope='module')
# def timings():
#     with open(timings_log) as f:
#         return f.readlines()
#
#
# @pytest.mark.parametrize("rows, expected_bites", [
#     (50, '121'),
#     (100, '169'),
#     (150, '169'),
#     (200, '46'),
#     (250, ('60', '87')),
# ])
# def test_get_bite_with_fastest_avg_test(rows, expected_bites, timings):
#     actual = str(get_bite_with_fastest_avg_test(timings[:rows]))
#     if type(expected_bites) == tuple:
#         assert actual in expected_bites
#     else:
#         assert actual == expected_bites
#
# import pytest
#
# from wc import get_matching_files
#
# FILES = ('bite.html commands.sh out_grepped pytest_testrun.out '
#          'pytest_timings.out test_timings.py timings-template.py '
#          'timings.py').split()
#
#
# @pytest.mark.parametrize("filter_str, expected", [
#    ('bite1', ['bite1']),
#    ('Bite', ['bite1']),
#    ('pybites', ['bite1']),
#    ('test', ['test']),
#    ('test2', ['test']),
#    ('output', ['output']),
#    ('o$tput', ['output']),
#    ('nonsense', []),
# ])
# def test_example_docstring(tmp_path, filter_str, expected):
#     # let's create some files in tmp
#     for fi in 'bite1 test output'.split():
#         open(tmp_path / fi, 'a').close()
#     actual = get_matching_files(tmp_path, filter_str)
#     assert sorted(actual) == sorted(expected)
#
#
# @pytest.mark.parametrize("filter_str, expected", [
#    ('bite.html', ['bite.html']),
#    ('bite.htm1', ['bite.html']),
#    ('bit$.htm1', ['bite.html']),
#    ('bite.txt', ['bite.html']),
#    ('_timing', ['timings.py', 'test_timings.py']),
#    ('commando', ['commands.sh']),
#    ('pytest_testruns.out', ['pytest_testrun.out', 'pytest_timings.out']),
#    ('out_greped', ['out_grepped']),
#    ('nonsensical', []),
#    ('commands.py', ['commands.sh']),
#    ('pytest_t', ['pytest_testrun.out', 'pytest_timings.out']),
#    ('timings-templates.PY', ['timings-template.py']),
# ])
# def test_other_files(tmp_path, filter_str, expected):
#     # let's create some files in tmp
#     for fi in FILES:
#         open(tmp_path / fi, 'a').close()
#     actual = get_matching_files(tmp_path, filter_str)
#     assert sorted(actual) == sorted(expected)
#
# from wc import fizzbuzz
# import pytest
#
# # write one or more pytest functions below, they need to start with test_
#
# @pytest.mark.parametrize('num, output',[(1,1), (2,2),(3,'Fizz'),(5,'Buzz'), (15,'Fizz Buzz')])
# def test_fizzbuzz(num, output):
#     assert fizzbuzz(num)==output
#
# import os
# from pathlib import Path
# from ipaddress import IPv4Network
# from urllib.request import urlretrieve
#
# import pytest
#
# from wc import (ServiceIPRange, parse_ipv4_service_ranges,
#                  get_aws_service_range)
#
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/ip-ranges.json"
# TMP = os.getenv("TMP", "/tmp")
# PATH = Path(TMP, "ip-ranges.json")
# IP = IPv4Network('192.0.2.8/29')
#
#
# @pytest.fixture(scope='module')
# def json_file():
#     """Import data into tmp folder"""
#     urlretrieve(URL, PATH)
#     return PATH
#
#
# # write your pytest code ...
# def test_parse_ipv4_service_ranges(json_file):
#     addresses = parse_ipv4_service_ranges(PATH)
#     assert len(addresses) == 1886
#
#
# def test_get_aws_service_range(json_file):
#     addresses = parse_ipv4_service_ranges(PATH)
#     assert len(addresses) == 1886
#     service_range = get_aws_service_range('13.248.118.0', addresses)
#     assert len(service_range) == 2
#
# def test_ServiceIPRange_str(json_file):
#     addresses = parse_ipv4_service_ranges(PATH)
#     address_str = str(addresses[0])
#     assert address_str == '13.248.118.0/24 is allocated to the AMAZON service in the eu-west-1 region'
#
# import os
# from pathlib import Path
# from ipaddress import IPv4Network
# from urllib.request import urlretrieve
#
# import pytest
#
# from ips import (ServiceIPRange, parse_ipv4_service_ranges,
#                  get_aws_service_range)
#
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/ip-ranges.json"
# TMP = os.getenv("TMP", "/tmp")
# PATH = Path(TMP, "ip-ranges.json")
# IP = IPv4Network('192.0.2.8/29')
#
#
# @pytest.fixture(scope='module')
# def json_file():
#     """Import data into tmp folder"""
#     urlretrieve(URL, PATH)
#     return PATH
#
#
# def test_dataclass():
#     expected = ("192.0.2.8/29 is allocated to the pybites service "
#                 "in the US region")
#     assert str(ServiceIPRange('pybites', 'US', IP)) == expected
#
#
# def test_parse_ranges(json_file):
#     out = parse_ipv4_service_ranges(json_file)
#     assert len(out) == 1886
#
#     assert type(out) == list
#     assert all(type(element) == ServiceIPRange for element in out)
#     assert str(out[0]) == ("13.248.118.0/24 is allocated to the AMAZON "
#                            "service in the eu-west-1 region")
#
#
# def test_get_aws_service_range_zero_hits(json_file):
#     assert get_aws_service_range('13.248.118.0', []) == []
#
#
# def test_get_aws_service_range_two_hits(json_file):
#     service_range = parse_ipv4_service_ranges(json_file)
#     expected = [
#         ServiceIPRange(service='AMAZON', region='eu-west-1',
#                        cidr=IPv4Network('13.248.118.0/24')),
#         ServiceIPRange(service='GLOBALACCELERATOR', region='eu-west-1',
#                        cidr=IPv4Network('13.248.118.0/24'))
#     ]
#     assert get_aws_service_range('13.248.118.0', service_range) == expected
#
#
# def test_get_aws_service_range_exception(json_file):
#     with pytest.raises(ValueError) as exc:
#         get_aws_service_range('nonsense', {})
#     assert str(exc.value) == "Address must be a valid IPv4 address"
#
# import pytest
#
# from wc import filter_killed_mutants, _get_data
#
# EXPECTED_OUTPUT = """
# [*] Start mutation process:
#    - targets: account
#    - tests: /tmp/test_account.py
# [*] 9 tests passed:
#    - test_account [0.12459 s]
# [*] Start mutants generation and execution:
#    - [#   1] AOR account:
# [0.12042 s] killed by test_account.py::test_balance
#    - [#   2] AOR account:
# [0.10003 s] killed by test_account.py::test_merge_account
#    - [#   3] AOR account:
# [0.10011 s] incompetent
#    - [#   4] COD account:
# [0.11709 s] killed by test_account.py::test_balance
#    - [#   5] COI account:
# [0.11089 s] killed by test_account.py::test_balance
#    - [#   6] CRP account:
# [0.09470 s] killed by test_account.py::test_balance
#    - [#   7] CRP account:
# [0.09643 s] killed by test_account.py::test_repr
#    - [#   8] CRP account:
# [0.09736 s] killed by test_account.py::test_repr
#    - [#   9] CRP account:
# [0.09909 s] killed by test_account.py::test_str
#    - [#  10] CRP account:
# [0.09923 s] killed by test_account.py::test_str
#    - [#  11] CRP account:
# --------------------------------------------------------------------------------
#   20:             self.amount)
#   21:
#   22:     def add_transaction(self, amount):
#   23:         if not (isinstance(amount, int)):
# - 24:             raise ValueError('please use int for amount')
# + 24:             raise ValueError('mutpy')
#   25:         self._transactions.append(amount)
#   26:
#   27:     @property
#   28:     def balance(self):
# --------------------------------------------------------------------------------
# [0.09799 s] survived
#    - [#  12] CRP account:
# --------------------------------------------------------------------------------
#   20:             self.amount)
#   21:
#   22:     def add_transaction(self, amount):
#   23:         if not (isinstance(amount, int)):
# - 24:             raise ValueError('please use int for amount')
# + 24:             raise ValueError('')
#   25:         self._transactions.append(amount)
#   26:
#   27:     @property
#   28:     def balance(self):
# --------------------------------------------------------------------------------
# [0.09931 s] survived
#    - [#  13] CRP account:
# [0.10067 s] killed by test_account.py::test_merge_account
#    - [#  14] CRP account:
# [0.10083 s] killed by test_account.py::test_merge_account
#    - [#  15] DDL account:
# [0.10240 s] killed by test_account.py::test_balance
#    - [#  16] ROR account:
# [0.09937 s] killed by test_account.py::test_comparison
#    - [#  17] ROR account:
# [0.09987 s] killed by test_account.py::test_comparison
#    - [#  18] ROR account:
# --------------------------------------------------------------------------------
#   37:     def __eq__(self, other):
#   38:         return self.balance == other.balance
#   39:
#   40:     def __lt__(self, other):
# - 41:         return self.balance < other.balance
# + 41:         return self.balance <= other.balance
#   42:
#   43:     def __add__(self, other):
#   44:         owner = '{}&{}'.format(self.owner, other.owner)
#   45:         start_amount = self.amount + other.amount
# --------------------------------------------------------------------------------
# [0.10084 s] survived
# [*] Mutation score [7.08526 s]: 82.4%
#    - all: 18
#    - killed: 14 (77.8%)
#    - survived: 3 (16.7%)
#    - incompetent: 1 (5.6%)
#    - timeout: 0 (0.0%)
# [*] Coverage: 240 of 240 AST nodes (100.0%)
# """
# EXPECTED_OUTPUT_WITH_GAP = """
# [*] Start mutation process:
#    - targets: account
#    - tests: /tmp/test_account.py
# [*] 9 tests passed:
#    - test_account [0.12459 s]
# [*] Start mutants generation and execution:
#    - [#   1] AOR account:
# [0.12042 s] killed by test_account.py::test_balance
#    - [#   2] AOR account:
# [0.10003 s] killed by test_account.py::test_merge_account
#    - [#   3] AOR account:
# [0.10011 s] incompetent
#    - [#   4] COD account:
# [0.11709 s] killed by test_account.py::test_balance
#    - [#   5] COI account:
# [0.11089 s] killed by test_account.py::test_balance
#    - [#   6] CRP account:
# [0.09470 s] killed by test_account.py::test_balance
#    - [#   7] CRP account:
# [0.09643 s] killed by test_account.py::test_repr
#    - [#   8] CRP account:
# [0.09736 s] killed by test_account.py::test_repr
#    - [#   9] CRP account:
# [0.09909 s] killed by test_account.py::test_str
#    - [#  12] CRP account:
# --------------------------------------------------------------------------------
#   20:             self.amount)
#   21:
#   22:     def add_transaction(self, amount):
#   23:         if not (isinstance(amount, int)):
# - 24:             raise ValueError('please use int for amount')
# + 24:             raise ValueError('')
#   25:         self._transactions.append(amount)
#   26:
#   27:     @property
#   28:     def balance(self):
# --------------------------------------------------------------------------------
# [0.09931 s] survived
#    - [#  13] CRP account:
# [0.10067 s] killed by test_account.py::test_merge_account
#    - [#  14] CRP account:
# [0.10083 s] killed by test_account.py::test_merge_account
#    - [#  15] DDL account:
# [0.10240 s] killed by test_account.py::test_balance
#    - [#  16] ROR account:
# [0.09937 s] killed by test_account.py::test_comparison
#    - [#  17] ROR account:
# [0.09987 s] killed by test_account.py::test_comparison
#    - [#  18] ROR account:
# --------------------------------------------------------------------------------
#   37:     def __eq__(self, other):
#   38:         return self.balance == other.balance
#   39:
#   40:     def __lt__(self, other):
# - 41:         return self.balance < other.balance
# + 41:         return self.balance <= other.balance
#   42:
#   43:     def __add__(self, other):
#   44:         owner = '{}&{}'.format(self.owner, other.owner)
#   45:         start_amount = self.amount + other.amount
# --------------------------------------------------------------------------------
# [0.10084 s] survived
# [*] Mutation score [7.08526 s]: 82.4%
#    - all: 18
#    - killed: 14 (77.8%)
#    - survived: 3 (16.7%)
#    - incompetent: 1 (5.6%)
#    - timeout: 0 (0.0%)
# [*] Coverage: 240 of 240 AST nodes (100.0%)
# """
#
#
# @pytest.fixture(scope='module')
# def actual():
#     return [line.rstrip() for line in filter_killed_mutants()]
#
#
# @pytest.fixture(scope='module')
# def actual2():
#     """Same output but filter out test 10 (killed) and 11 (survived),
#        to avoid the hardcoded output gets returned from function
#     """
#     mutpy_output = _get_data()
#     test10 = mutpy_output.index('   - [#  10] CRP account:')
#     test12 = mutpy_output.index('   - [#  12] CRP account:')
#     output = mutpy_output[:test10] + mutpy_output[test12:]
#     return [line.rstrip() for line in filter_killed_mutants(output)]
#
#
# def test_output_matches(actual):
#     expected = [line.rstrip() for line in
#                 EXPECTED_OUTPUT.strip().splitlines()]
#     assert actual == expected
#
#
# def test_different_output(actual2):
#     expected = [line.rstrip() for line in
#                 EXPECTED_OUTPUT_WITH_GAP.strip().splitlines()]
#     assert actual2 == expected
#
# import pytest
#
# from wc import generate_improved_xmas_tree
#
# default_tree = """
#          +
#          *
#         ***
#        *****
#       *******
#      *********
#     ***********
#    *************
#   ***************
#  *****************
# *******************
#     |||||||||||
#     |||||||||||
# """
# smaller_tree = """
#   +
#   *
#  ***
# *****
#  |||
#  |||
# """
#
#
# @pytest.mark.parametrize("size, expected", [(10, 13), (5, 8), (20, 23)])
# def test_height_xmas_tree(size, expected):
#     actual = len(generate_improved_xmas_tree(size).rstrip().splitlines())
#     assert actual == expected
#
#
# @pytest.mark.parametrize("size, expected", [(3, 9), (5, 25), (20, 400)])
# def test_num_leafs_used(size, expected):
#     assert generate_improved_xmas_tree(size).count("*") == expected
#
#
# @pytest.mark.parametrize("size, expected", [(3, 1), (5, 1), (20, 1)])
# def test_star_used(size, expected):
#     assert generate_improved_xmas_tree(size).count("+") == expected
#
#
# @pytest.mark.parametrize("size, expected", [(3, 6), (5, 10), (20, 42)])
# def test_trunk_used(size, expected):
#     assert generate_improved_xmas_tree(size).count("|") == expected
#
#
# def test_outputs():
#     actual_tree = generate_improved_xmas_tree().strip("\n").split("\n")
#     expected_tree = default_tree.strip("\n").split("\n")
#     for i, j in zip(actual_tree, expected_tree):
#         assert i.rstrip() == j.rstrip()
#
#     actual_tree = generate_improved_xmas_tree(3).strip("\n").split("\n")
#     expected_tree = smaller_tree.strip("\n").split("\n")
#     for i, j in zip(actual_tree, expected_tree):
#         assert i.rstrip() == j.rstrip()
#
# from unittest.mock import patch
#
# import pytest
# from more_itertools.more import side_effect
#
# import wc
#
#
# @pytest.fixture(scope="module")
# def gen():
#     return wc.gen_hex_color()
#
# @patch('wc.gen_hex_color')
# def test_gen_hex_color(gen):
#     str1 = gen()
#     assert next(gen) == '#1588DD'


#
# import pytest
# from wc import square

#
# def test_always_positive():
#     assert True
#
# def test_always_negative():
#     assert False
#
#
# # Testing.
# print(square(3))
# #

# Test function
# def test_square():
#     assert square(4)==16


# Test parameterized

# Test fixture
# load a dictionary
#
# @pytest.fixture()
# def load_my_dict():
#     return {'a':1, 'b':2}
#
# def test_dict(load_my_dict):
#     a = load_my_dict
#     print("hello")

# set up a fixture
#
# @pytest.fixture
# def set_up_dict():
#     return {1:2, 2:3}
#
#
# def test_dict(set_up_dict):
#     assert set_up_dict[1]==2
#
# # set up a parameterized query:
#
# def add_2(x):
#     return x + 2
# #
# @pytest.mark.parametrize('x,ans',[(1,3),(2,4),(3,5)])
# def test_add_2(x,ans):
#     assert add_2(x)==ans

# Can I combine a fixture and parameterization?
#
# @pytest.mark.parametrize('arg, result',[(1,6),(2,8)])
# def test_add2_fix(arg, result, set_up_dict):
#     assert add_2(arg)*set_up_dict[1]==result

#
# from unittest.mock import patch
#
# def get_data():
#     return 9
#
# @patch('my_test.get_data')
# def test_patch(mock_obj):
#     mock_obj.return_value=4
#     assert get_data()==mock_obj()
#
# from unittest.mock import patch
#
# # patch the function
# def square(x):
#     return x*x
#
# def sum_square(x,y):
#     return x + square(y)
#
# @patch('my_test.square')
# def test_sum_square(mock_obj):
#     mock_obj.return_value=5
#     z = sum_square(1,2)
#     print(z)
#     assert z==5
# from unittest.mock import patch
#
# import pytest
# import wc
#
#
# @pytest.fixture(scope="module")
# def gen():
#     return wc.gen_hex_color()
#
# @patch('wc.sample')
# def test_gen_hex_color(mock_obj,gen):
#     mock_obj.return_value=(0,0,0)
#     a = next(gen)
#     assert a=='#000000'
#
# import string
#
# import pytest
# import pandas as pd
#
# import wc as se
#
# file_name = "https://bites-data.s3.us-east-2.amazonaws.com/iris.csv"
# df = pd.read_csv(file_name)
#
#
# @pytest.fixture()
# def sepal_length_series():
#     """Returns the Sepal Length Series from the Iris DataFrame"""
#     return df.sepal_length.sort_values().reset_index(drop=True)
#
#
# @pytest.fixture()
# def int_series_vsmall():
#     """Returns a pandas Series containing ints"""
#     return pd.Series(range(1, 6))
#
#
# @pytest.fixture()
# def int_series_small():
#     """Returns a pandas Series containing ints"""
#     return pd.Series(range(10))
#
#
# @pytest.fixture()
# def int_series_vsmall_offset_index():
#     """Returns a pandas Series containing ints"""
#     return pd.Series(range(0, 10, 2), index=range(0, 10, 2))
#
#
# @pytest.fixture()
# def letters_series():
#     """Returns a pandas Series containing all lower case letters"""
#     return pd.Series(list(string.ascii_lowercase))
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         (("add", 5), [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]),
#         (("add", 0), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
#         (("add", -15), [-15, -14, -13, -12, -11, -10, -9, -8, -7, -6]),
#         (("sub", 5), [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4]),
#         (("sub", 0), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
#         (("sub", -15), [15, 16, 17, 18, 19, 20, 21, 22, 23, 24]),
#         (("mul", 5), [0, 5, 10, 15, 20, 25, 30, 35, 40, 45]),
#         (("mul", 0), [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
#         (("mul", -15), [0, -15, -30, -45, -60, -75, -90, -105, -120, -135]),
#         (("div", 5), [0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8]),
#         (("div", -5), [-0.0, -0.2, -0.4, -0.6, -0.8, -1.0,
#                        -1.2, -1.4, -1.6, -1.8]),
#     ],
# )
# def test_series_simple_math(int_series_small, arg, expected):
#     assert all(
#         expected[idx] == val
#         for idx, val in enumerate(
#             se.series_simple_math(int_series_small, arg[0], arg[1])
#         )
#     )
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         ("add", [1.0, "nan", 5.0, "nan", 9.0, "nan", "nan"]),
#         ("sub", [1.0, "nan", 1.0, "nan", 1.0, "nan", "nan"]),
#         ("mul", [0.0, "nan", 6.0, "nan", 20.0, "nan", "nan"]),
#         ("div", ["inf", "nan", 1.5, "nan", 1.25, "nan", "nan"]),
#     ],
# )
# def test_complex_series_maths(
#     int_series_vsmall, int_series_vsmall_offset_index, arg, expected
# ):
#     result = se.complex_series_maths(
#         int_series_vsmall, int_series_vsmall_offset_index, arg
#     )
#     result = ",".join(str(n) for n in result)
#     expected = ",".join(str(n) for n in expected)
#     assert result == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         (
#             ["a", "e", "i", "o", "u"],
#             [
#                 True,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#             ],
#         ),
#         (
#             ["j", "k", "q", "x", "z"],
#             [
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 True,
#                 True,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 False,
#                 True,
#                 False,
#                 True,
#             ],
#         ),
#     ],
# )
# def test_create_series_mask(letters_series, arg, expected):
#     result = se.create_series_mask(letters_series, arg)
#     assert all([result[idx] == exp for idx, exp in enumerate(expected)])
#     assert all(l in arg for l in letters_series[result])
#
#
# def test_custom_series_function(sepal_length_series):
#     result = se.custom_series_function(sepal_length_series, 0.1)
#     assert len(result) == 51
#     assert round(result.mean(), 4) == 5.6725
#     assert max(result.index) == 149 and max(result.values) == 7.9
#     assert min(result.index) == 0 and min(result.values) == 4.3
#     assert result[82] == 5.9
#     assert result.iloc[10] == 5.0
#     assert result.iloc[11] == 5.1
#     assert result.iloc[20] == 5.7
#     assert result.iloc[37] == 5.9
#     assert result.iloc[38] == 6.4
#
# import re
# import pytest
# import wc
#
# EXPECTED = """
# |  Codon AA  Freq  Count  |  Codon AA  Freq  Count  |  Codon AA  Freq  Count  |  Codon AA  Freq  Count  |
# ---------------------------------------------------------------------------------------------------------
# |  UUU:  F   32.7  26200  |  UCU:  S   12.9  10309  |  UAU:  Y   30.4  24332  |  UGU:  C    4.9   3919  |
# |  UUC:  F   12.1   9716  |  UCC:  S    1.6   1310  |  UAC:  Y    8.6   6887  |  UGC:  C    1.2    992  |
# |  UUA:  L   53.8  43053  |  UCA:  S   20.3  16267  |  UAA:  *    2.4   1909  |  UGA:  *    0.4    299  |
# |  UUG:  L   13.5  10801  |  UCG:  S    4.0   3172  |  UAG:  *    0.5    405  |  UGG:  W    7.6   6055  |
# ---------------------------------------------------------------------------------------------------------
# |  CUU:  L   10.6   8462  |  CCU:  P   10.8   8642  |  CAU:  H   18.2  14550  |  CGU:  R   13.2  10569  |
# |  CUC:  L    1.9   1560  |  CCC:  P    1.0    773  |  CAC:  H    4.5   3625  |  CGC:  R    3.1   2512  |
# |  CUA:  L    8.5   6808  |  CCA:  P   16.3  13009  |  CAA:  Q   36.3  29048  |  CGA:  R    4.9   3914  |
# |  CUG:  L    2.3   1826  |  CCG:  P    4.1   3262  |  CAG:  Q    5.0   3977  |  CGG:  R    0.4    348  |
# ---------------------------------------------------------------------------------------------------------
# |  AUU:  I   52.0  41646  |  ACU:  T   16.8  13481  |  AAU:  N   43.0  34398  |  AGU:  S   16.7  13345  |
# |  AUC:  I   14.9  11905  |  ACC:  T    2.6   2077  |  AAC:  N   13.9  11135  |  AGC:  S    5.2   4152  |
# |  AUA:  I   18.8  15063  |  ACA:  T   28.9  23134  |  AAA:  K   61.1  48950  |  AGA:  R   11.7   9372  |
# |  AUG:  M   25.9  20717  |  ACG:  T    9.5   7638  |  AAG:  K   14.3  11428  |  AGG:  R    1.5   1217  |
# ---------------------------------------------------------------------------------------------------------
# |  GUU:  V   27.4  21938  |  GCU:  A   20.4  16291  |  GAU:  D   45.6  36531  |  GGU:  G   32.6  26104  |
# |  GUC:  V    7.3   5873  |  GCC:  A    4.4   3507  |  GAC:  D   12.8  10229  |  GGC:  G    9.4   7525  |
# |  GUA:  V   22.8  18270  |  GCA:  A   29.9  23954  |  GAA:  E   54.6  43675  |  GGA:  G   14.2  11399  |
# |  GUG:  V    9.5   7584  |  GCG:  A    9.4   7550  |  GAG:  E   10.6   8458  |  GGG:  G    4.4   3483  |
# ---------------------------------------------------------------------------------------------------------
# """.strip()  # noqa E501
#
#
# # ############################################################################
# # Helper functions
# # ############################################################################
#
#
# def get_whole_table(table):
#     """
#     Receives a results table
#     Returns all results in a list of lists with whitespace removed
#     """
#     return [
#         entry.strip().split()
#         for line in table.strip().split("\n")
#         for entry in line.split("|")
#         if entry.replace("-", "") != "" and entry.strip() != ""
#     ]
#
#
# def get_field(table, field_number):
#     """
#     Helper function to get a specific field from table
#     Receives a results table
#     Returns a list of queried field
#     """
#     return [entry[field_number] for entry in get_whole_table(table)]
#
#
# def get_codons(table):
#     """
#     Get field "codons" from table
#     Receives a results table
#     Returns a list of queried field
#     """
#     return get_field(table, 0)
#
#
# def get_amino_acids(table):
#     """
#     Get field "amino acids" from table
#     Receives a results table
#     Returns a list of amino acids
#     """
#     return get_field(table, 1)
#
#
# def get_frequencies(table):
#     """
#     Get field "frequencies" from table
#     Receives a results table
#     Returns a list of frequencies
#     """
#     return get_field(table, 2)
#
#
# def get_absolute_numbers(table):
#     """
#     Get field "absolute numbers" from table
#     Receives a results table
#     Returns a list of absolute codon numbers
#     """
#     return get_field(table, 3)
#
#
# def get_table_bars(table):
#     """
#     Receives a results table
#     Returns a list of bars/pipes (|) per line
#     """
#     return [len(re.findall(r"\|", line)) for line in table.split("\n")]
#
#
# def get_table_dividers(table):
#     """
#     Receives a results table
#     Returns a list of divider rows (------)
#     """
#     return [len(re.findall(r"^-{3,}$", line)) for line in table.split("\n")]
#
#
# # ############################################################################
# # Test functions
# # ############################################################################
#
#
# @pytest.fixture(scope="module")
# def result():
#     """
#     Provide codon usage table for tests
#     """
#     return wc.return_codon_usage_table().strip()
#
#
# @pytest.mark.parametrize(
#     "function",
#     [
#         get_table_bars,
#         get_table_dividers,
#         get_codons,
#         get_amino_acids,
#         get_frequencies,
#         get_absolute_numbers,
#         get_whole_table,
#     ],
# )
# def test_table(result, function):
#     """
#     Helper function to run all tests
#     """
#     print(f"Executing function '{function.__name__}'")
#     assert function(result) == function(EXPECTED)
#
# t1 = get_whole_table(EXPECTED)
# codon_order = [c[0][:-1]  for c in t1 if c[0]!='Codon']
# condon_order_str = " ".join(codon_order)
# get_table_bars(EXPECTED)
# get_table_dividers(EXPECTED)
#
# import datetime
#
# import pytest
#
# from wc import (get_pycon_events, filter_pycons,
#                     get_continent)
#
#
# @pytest.fixture(scope="session")
# def pycon_events():
#     events = get_pycon_events()
#     return events
#
#
# @pytest.fixture(scope="session")
# def filtered_pycons(pycon_events):
#     filtered = filter_pycons(pycon_events)
#     return filtered
#
#
# def test_get_pycon_events_number(pycon_events):
#     assert len(pycon_events) == 21
#
#
# def test_get_pycon_events_cities(pycon_events):
#     actual = {event.city for event in pycon_events}
#     expected = {
#         "Accra", "Belgrade", "Berlin",
#         "Bratislava", "Cardiff", "Cleveland, OH", "Dublin",
#         "Florence", "Hyderabad", "Jakarta", "Johannesburg",
#         "Makati", "Munich", "Nairobi", "Odessa",
#         "Ostrava", "Puerto Vallarta", "Sydney",
#         "Taipei", "Toronto",
#     }
#     assert actual == expected
#
#
# def test_get_pycon_events_dates(pycon_events):
#     assert all(
#         isinstance(event.start_date, datetime.datetime)
#         for event in pycon_events
#     )
#     assert all(isinstance(event.end_date, datetime.datetime)
#                for event in pycon_events)
#
#
# def test_filter_pycons_number(filtered_pycons):
#     actual = len(filtered_pycons)
#     expected = 9
#     assert actual == expected
#
#
# def test_filter_pycons_cities(filtered_pycons):
#     actual = {event.city for event in filtered_pycons}
#     expected = {
#         "Belgrade", "Berlin", "Bratislava", "Cardiff",
#         "Dublin", "Florence", "Munich", "Odessa",
#         "Ostrava",
#     }
#     assert actual == expected
#
#
# def test_filter_pycons_dates(filtered_pycons):
#     assert all(
#         isinstance(event.start_date, datetime.datetime)
#         for event in filtered_pycons
#     )
#     assert all(
#         isinstance(event.end_date, datetime.datetime)
#         for event in filtered_pycons
#     )
#
#
# def test_filter_pycons_year(filtered_pycons):
#     actual = {pycon.start_date.year for pycon in filtered_pycons}
#     expected = {2019}
#     assert actual == expected
#
#
# def test_filter_pycons_continent(filtered_pycons):
#     actual = {get_continent(pycon.country) for pycon in filtered_pycons}
#     expected = {"Europe"}
#     assert actual == expected
#
# from wc import XYZ, calculate_flux, identify_flux
#
#
# def test_calculate():
#     calc = calculate_flux(XYZ)
#     assert isinstance(calc, list)
#     assert len(calc) == 11
#     assert len(calc[0]) == 5
#
#     *orig, dol, perc = calc[0]
#     assert orig == ["Cash", 120000, 115000]
#     assert dol == 5000
#     assert round(perc, 2) == 0.04
#
#
# def test_identify():
#     flux = identify_flux(calculate_flux(XYZ))
#     assert isinstance(flux, list)
#     assert len(flux) == 5
#     assert [act for act, *_ in flux] == [
#         "Accounts Receivable",
#         "Inventory",
#         "Notes Receivable",
#         "Accrued Payroll",
#         "Retained Earnings",
#     ]
#
# import pytest
#
# import wc
#
# # Table copied from
# # http://arep.med.harvard.edu/labgc/adnan/projects/Utilities/revcomp.html
# # Note that this table is different from the simple table in the template
# # This table includes additional rules which are used in more advanced
# # reverse complement generators. Please ensure that your functions work
# # with both tables (complementary base always in last column)
#
# COMPLEMENTS_STR = """# Full table with ambigous bases
#  Base	Name	Bases Represented	Complementary Base
#  A	Adenine	A	T
#  T	Thymidine	T 	A
#  U	Uridine(RNA only)	U	A
#  G	Guanidine	G	C
#  C	Cytidine	C	G
#  Y	pYrimidine	C T	R
#  R	puRine	A G	Y
#  S	Strong(3Hbonds)	G C	S
#  W	Weak(2Hbonds)	A T	W
#  K	Keto	T/U G	M
#  M	aMino	A C	K
#  B	not A	C G T	V
#  D	not C	A G T	H
#  H	not G	A C T	D
#  V	not T/U	A C G	B
#  N	Unknown	A C G T	N
# """
#
# # ############################################################################
# # Use default table from bite template and test functions
# # ############################################################################
#
# ACGT_BASES_ONLY = [
#     "ACGT",
#     "TTTAAAGGGCCC",
#     ("TACTGGTACTAATGCCTAAGTGACCGGCAGCAAAATGTTGCAGCACTGACCCTTTTGGGACCGCAATGGGT"
#      "TGAATTAGCGGAACGTCGTGTAGGGGGAAAGCGGTCGACCGCATTATCGCTTCTCCGGGCGTGGCTAGCGG"
#      "GAAGGGTTGTCAACGCGTCGGACTTACCGCTTACCGCGAAACGGACCAAAGGCCGTGGTCTTCGCCACGGC"
#      "CTTTCGACCGACCTCACGCTAGAAGGA"),
# ]
# MIXED_CASE_DNA = [
#     "AcgT",
#     "TTTaaaGGGCCc",
#     ("TACtGGTACTAATGCCtAAGtGaccggcagCAAAATGTTGCAGCACTGACCCTTTTGGGACCGCAATGGGT"
#      "TGAATTAGCGGAACGTCGTGTAGGGGGAAAgcgGTCGACCGCATTATCGCTTCTCCGGGCGTGGCTAGCGG"
#      "GAAGGGTTGTCAACGCGTCGGACTTACCGCttaCCGCGAAACGGAccAAAGGCCGTGGTCTTCGCCACGGC"
#      "CTTtcGACCGACCTCACGCTAGAAGGA"),
# ]
# DIRTY_DNA = [
#     "335>\nA c g T",
#     ">\nT-TT-AAA-  GGGCCC!!!",
#     ("TAC TGG TAC TAA TGC CTA AGT GAC CGG CAG CAA AAT GTT GCA GCA CTG ACC CTT"
#      " TTG GGA CCG CAA TGG GTT GAA TTA GCG GAA CGT CGT GTA GGG GGA AAG CGG TC"
#      "G ACC GCA TTA TCG CTT CTC CGG GCG TGG CTA GCG GGA AGG GTT GTC AAC GCG T"
#      "CG GAC TTA CCG CTT ACC GCG AAA CGG ACC AAA GGC CGT GGT CTT CGC CAC GGC "
#      "CTT TCG ACC GAC CTC ACG CTA GAA GGA"),
# ]
#
# CORRECT_ANSWERS_COMPLEMENTED = [
#     "TGCA",
#     "AAATTTCCCGGG",
#     ("ATGACCATGATTACGGATTCACTGGCCGTCGTTTTACAACGTCGTGACTGGGAAAACCCTGGCGTTACCCA"
#      "ACTTAATCGCCTTGCAGCACATCCCCCTTTCGCCAGCTGGCGTAATAGCGAAGAGGCCCGCACCGATCGCC"
#      "CTTCCCAACAGTTGCGCAGCCTGAATGGCGAATGGCGCTTTGCCTGGTTTCCGGCACCAGAAGCGGTGCCG"
#      "GAAAGCTGGCTGGAGTGCGATCTTCCT"),
# ]
# CORRECT_ANSWERS_REVERSE = [
#     "TGCA",
#     "CCCGGGAAATTT",
#     ("AGGAAGATCGCACTCCAGCCAGCTTTCCGGCACCGCTTCTGGTGCCGGAAACCAGGCAAAGCGCCATTCGC"
#      "CATTCAGGCTGCGCAACTGTTGGGAAGGGCGATCGGTGCGGGCCTCTTCGCTATTACGCCAGCTGGCGAAA"
#      "GGGGGATGTGCTGCAAGGCGATTAAGTTGGGTAACGCCAGGGTTTTCCCAGTCACGACGTTGTAAAACGAC"
#      "GGCCAGTGAATCCGTAATCATGGTCAT"),
# ]
# CORRECT_ANSWERS_REVERSE_COMPLEMENT = [
#     "ACGT",
#     "GGGCCCTTTAAA",
#     ("TCCTTCTAGCGTGAGGTCGGTCGAAAGGCCGTGGCGAAGACCACGGCCTTTGGTCCGTTTCGCGGTAAGCG"
#      "GTAAGTCCGACGCGTTGACAACCCTTCCCGCTAGCCACGCCCGGAGAAGCGATAATGCGGTCGACCGCTTT"
#      "CCCCCTACACGACGTTCCGCTAATTCAACCCATTGCGGTCCCAAAAGGGTCAGTGCTGCAACATTTTGCTG"
#      "CCGGTCACTTAGGCATTAGTACCAGTA"),
# ]
#
# # ############################################################################
# # Test complement function
# # ############################################################################
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(ACGT_BASES_ONLY, CORRECT_ANSWERS_COMPLEMENTED),
# )
# def test_acgt_complement(input_sequence, expected):
#     assert wc.complement(input_sequence).upper() == expected
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(MIXED_CASE_DNA, CORRECT_ANSWERS_COMPLEMENTED),
# )
# def test_mixed_case_complement(input_sequence, expected):
#     assert wc.complement(input_sequence).upper() == expected
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected", zip(DIRTY_DNA, CORRECT_ANSWERS_COMPLEMENTED)
# )
# def test_dirty_complement(input_sequence, expected):
#     assert wc.complement(input_sequence).upper() == expected
#
#
# # ############################################################################
# # Test reverse function
# # ############################################################################
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected", zip(ACGT_BASES_ONLY, CORRECT_ANSWERS_REVERSE)
# )
# def test_acgt_reverse(input_sequence, expected):
#     assert wc.reverse(input_sequence).upper() == expected
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected", zip(MIXED_CASE_DNA, CORRECT_ANSWERS_REVERSE)
# )
# def test_mixed_case_reverse(input_sequence, expected):
#     assert wc.reverse(input_sequence).upper() == expected
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected", zip(DIRTY_DNA, CORRECT_ANSWERS_REVERSE)
# )
# def test_dirty_reverse(input_sequence, expected):
#     assert wc.reverse(input_sequence).upper() == expected
#
#
# # ############################################################################
# # Test reverse complement function
# # ############################################################################
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(ACGT_BASES_ONLY, CORRECT_ANSWERS_REVERSE_COMPLEMENT),
# )
# def test_acgt_reverse_complement(input_sequence, expected):
#     assert (
#         wc.reverse_complement(input_sequence).upper()
#         == expected
#     )
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(MIXED_CASE_DNA, CORRECT_ANSWERS_REVERSE_COMPLEMENT),
# )
# def test_mixed_case_reverse_complement(input_sequence, expected):
#     assert (
#         wc.reverse_complement(input_sequence).upper()
#         == expected
#     )
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(DIRTY_DNA, CORRECT_ANSWERS_REVERSE_COMPLEMENT),
# )
# def test_dirty_reverse_complement(input_sequence, expected):
#     assert (
#         wc.reverse_complement(input_sequence).upper()
#         == expected
#     )
#
#
# # ############################################################################
# # Use more complex complement table
# # ############################################################################
#
#
# AMBIGOUS_DIRTY_DNA = [
#     "AGB Vnc gRy Tvv V",
#     ">\nT-TT-AAA-BDNNSSRYMNXXXX  GGGCCC!!!",
#     ("TAC WSA YBG KGK DVN YRS TGG TAC TAA TGC CTA AGT GAC CGG CAG CAA AAT GTT"
#      " GCA GCA CTG ACC CTT TTG GGA CCG CAA TGG GTT GAA TTA GCG GAA CGT CGT GT"
#      "A GGG GGA AAG CGG TCG ACC GCA TTA TCG CTT CTC CGG GCG TGG CTA GCG GGA A"
#      "GG GTT GTC AAC GCG TCG GAC TTA CCG CTT ACC GCG AAA CGG ACC AAA GGC CGT "
#      "GGT CTT CGC CAC GGC CTT TCG ACC GAC CTC ACG CTA GAA GGA"),
# ]
# CORRECT_ANSWER_AMBIGOUS_DNA_COMPLEMENT = [
#     "TCVBNGCYRABBB",
#     "AAATTTVHNNSSYRKNCCCGGG",
#     ("ATGWSTRVCMCMHBNRYSACCATGATTACGGATTCACTGGCCGTCGTTTTACAACGTCGTGACTGGGAAAA"
#      "CCCTGGCGTTACCCAACTTAATCGCCTTGCAGCACATCCCCCTTTCGCCAGCTGGCGTAATAGCGAAGAGG"
#      "CCCGCACCGATCGCCCTTCCCAACAGTTGCGCAGCCTGAATGGCGAATGGCGCTTTGCCTGGTTTCCGGCA"
#      "CCAGAAGCGGTGCCGGAAAGCTGGCTGGAGTGCGATCTTCCT"),
# ]
# CORRECT_ANSWER_AMBIGOUS_DNA_REVERSE = [
#     "VVVTYRGCNVBGA",
#     "CCCGGGNMYRSSNNDBAAATTT",
#     ("AGGAAGATCGCACTCCAGCCAGCTTTCCGGCACCGCTTCTGGTGCCGGAAACCAGGCAAAGCGCCATTCGC"
#      "CATTCAGGCTGCGCAACTGTTGGGAAGGGCGATCGGTGCGGGCCTCTTCGCTATTACGCCAGCTGGCGAAA"
#      "GGGGGATGTGCTGCAAGGCGATTAAGTTGGGTAACGCCAGGGTTTTCCCAGTCACGACGTTGTAAAACGAC"
#      "GGCCAGTGAATCCGTAATCATGGTSRYNVDKGKGBYASWCAT"),
# ]
# CORRECT_ANSWER_AMBIGOUS_DNA_REVERSE_COMPLEMENT = [
#     "BBBARYCGNBVCT",
#     "GGGCCCNKRYSSNNHVTTTAAA",
#     ("TCCTTCTAGCGTGAGGTCGGTCGAAAGGCCGTGGCGAAGACCACGGCCTTTGGTCCGTTTCGCGGTAAGCGG"
#      "TAAGTCCGACGCGTTGACAACCCTTCCCGCTAGCCACGCCCGGAGAAGCGATAATGCGGTCGACCGCTTTCC"
#      "CCCTACACGACGTTCCGCTAATTCAACCCATTGCGGTCCCAAAAGGGTCAGTGCTGCAACATTTTGCTGCCG"
#      "GTCACTTAGGCATTAGTACCASYRNBHMCMCVRTSWGTA"),
# ]
#
#
# # ############################################################################
# # Test reverse, complement and rev comp. function with new table
# # ############################################################################
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(AMBIGOUS_DIRTY_DNA, CORRECT_ANSWER_AMBIGOUS_DNA_COMPLEMENT),
# )
# def test_acgt_complement_new_table(input_sequence, expected):
#     assert (
#         wc.complement(input_sequence, COMPLEMENTS_STR).upper()
#         == expected
#     )
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(AMBIGOUS_DIRTY_DNA, CORRECT_ANSWER_AMBIGOUS_DNA_REVERSE),
# )
# def test_mixed_case_reverse_new_table(input_sequence, expected):
#     assert (
#         wc.reverse(input_sequence, COMPLEMENTS_STR).upper()
#         == expected
#     )
#
#
# @pytest.mark.parametrize(
#     "input_sequence,expected",
#     zip(AMBIGOUS_DIRTY_DNA, CORRECT_ANSWER_AMBIGOUS_DNA_REVERSE_COMPLEMENT),
# )
# def test_dirty_reverse_complement_new_table(input_sequence, expected):
#     assert (
#         wc.reverse_complement(
#             input_sequence, COMPLEMENTS_STR
#         ).upper()
#         == expected
#     )
#
# from wc import (
#     _get_pycons,
#     update_pycons_lat_lon,
#     create_travel_plan,
#     total_travel_distance,
# )
#
#
# def test_update_pycons_lat_lon():
#     pycons = _get_pycons()
#     update_pycons_lat_lon(pycons)
#     for pycon in pycons:
#         assert isinstance(pycon.lat, float)
#         assert isinstance(pycon.lon, float)
#
#
# def test_create_travel_plan():
#     pycons = _get_pycons()
#     update_pycons_lat_lon(pycons)
#     travel_plan = create_travel_plan(pycons)
#     assert len(travel_plan) == 8
#     assert travel_plan[0].origin.name == "PyCon Odessa"
#     assert travel_plan[0].destination.name == "PyCon SK"
#     assert travel_plan[-1].origin.name == "PyCon DE & PyData Berlin"
#     assert travel_plan[-1].destination.name == "PyCon Ireland"
#
#
# def test_total_travel_distance():
#     pycons = _get_pycons()
#     update_pycons_lat_lon(pycons)
#     travel_plan = create_travel_plan(pycons)
#     assert total_travel_distance(travel_plan) == 8444.9
#
# import pytest
#
# from wc import count_islands
#
# squares = [[1, 1, 0, 1],
#            [1, 1, 0, 1],
#            [0, 0, 1, 1],
#            [1, 1, 1, 0]]
#
# sparse = [[1, 0, 1],
#           [0, 1, 0],
#           [1, 0, 1]]
#
# empty = [[0, 0, 0],
#          [0, 0, 0],
#          [0, 0, 0]]
#
# bad_map = [[]]
#
# circles = [[1, 1, 0, 0, 0, 1],
#            [1, 0, 0, 0, 0, 1],
#            [1, 0, 0, 0, 1, 1],
#            [1, 0, 0, 0, 1, 0],
#            [1, 0, 0, 1, 1, 0],
#            [1, 1, 1, 1, 0, 0]]
#
#
# @pytest.mark.parametrize("data, expected", [
#     (squares, 2),
#     (sparse, 5),
#     (empty, 0),
#     (bad_map, 0),
#     (circles, 1),
# ])
# def test_count_islands(data, expected):
#     assert count_islands(data) == expected
#
# from datetime import datetime
# from random import choice
# from tempfile import NamedTemporaryFile
#
# import pytest
#
# from wc import PBKDF2HMAC, ByteString, ClamyFernet, Fernet
#
# KEYS = (
#     b"rvxePMSDUcZFowEaNxnFb8Pifn1KmhkF70Mz1ZQe2Bw=",
#     b"2gODW4C4Lc7H9bjuuhPyn48HkVHriqa96P8lmstABo8=",
#     b"mAbAfF5CW3EGlngOEEroDqtxlxVlJILzoUE4TJScMIw=",
# )
# MESSAGE = "This is my secret message"
# TMP_FILE = NamedTemporaryFile(delete=False)
# FILE = TMP_FILE.name
#
#
# @pytest.fixture(scope="function")
# def rcf():
#     password = b"#clamybite"
#     key = choice(KEYS)
#     return ClamyFernet(password, key)
#
#
# @pytest.fixture(scope="module")
# def cf():
#     return ClamyFernet(key=KEYS[0])
#
#
# def test_clamyfernet_no_args(rcf):
#     tmp_cf = ClamyFernet()
#     assert tmp_cf.key is not None
#     assert tmp_cf.password == b"pybites"
#
#
# def test_clamyfernet_random_key(rcf):
#     token = rcf.encrypt("secret msg")
#     ts = rcf.clf.extract_timestamp(token)
#     dt = datetime.fromtimestamp(ts)
#     assert isinstance(rcf, ClamyFernet)
#     assert isinstance(rcf.clf, Fernet)
#     assert isinstance(rcf.key, ByteString)
#     assert isinstance(rcf.kdf, PBKDF2HMAC)
#     assert dt.year == datetime.now().year
#
#
# def test_clamyfernet(cf):
#     token = cf.encrypt(MESSAGE)
#     og_message = cf.decrypt(token)
#     assert len(token) == 120
#     assert isinstance(token, bytes)
#     assert cf.key == KEYS[0]
#     assert og_message == MESSAGE
#
#
# def test_clamyfernet_random(rcf):
#     token = rcf.encrypt(MESSAGE)
#     og_message = rcf.decrypt(token)
#     assert len(token) == 120
#     assert isinstance(token, bytes)
#     assert rcf.key in KEYS
#     assert og_message == MESSAGE
#
# import pytest
#
# from wc import max_fund
#
#
# community = [3, 2, 6,  4, 7,  5, -8, -9, 3,  8,  4, -12, 3, -10, -15,
#              2, 6, -10, 6, 3, -1,  5, -5, -8, 11, 7, -9, -5,  -6, -2,
#              7, 8, 11, 8,  6, -1, -6,  9, 8, 6, -3, 4,  -8, 3, -4, 1,
#              2, 8, -2, 9, -3, 8, -10,  -8,  5,  -4, -6,  5, -1, 4, 2,
#              2, 7,  3, -2, 5, 1, 4, -7, 5, 8, 4, 2, 10, -24, -10, -9,
#              -2, 1, 6, 1,  3, -44, 3, 6, -1, 9, -6, 5, 4, 3, 6, -1,
#              0, 11, 4, 8, 16, -33, 8, -2, 4, 5, 3, 2, -8, -7, -5,
#              0, 2, 5, -2, 4, 1, 2, 4, 2, -5, 7, 4, 5, -2, 7, 5, -8]
#
# poverty = [0, -3, 2, 1, -7, 5, 3, -1, 6]
# some = [2, -3, 2, 1, -7, -5, 3, -6, 18, 7, 13, 12]
# extreme = [-1, -2, -3, -4, -5, -1, -2, -3]
#
#
# @pytest.mark.parametrize("data, expected", [
#     (community, (100, 31, 74)),
#     (poverty, (13, 6, 9)),
#     (some, (50,  9, 12)),
#     (extreme, (0, 0, 0))
# ])
# def test_funds(data, expected):
#     assert max_fund(data) == expected
#
# import pytest
#
# from wc import island_size
#
# rectangle = [[0, 1, 1, 0],
#              [0, 1, 1, 0],
#              [0, 1, 1, 0],
#              [0, 1, 1, 0]]
#
# small = [[0, 0, 0],
#          [0, 1, 0],
#          [0, 0, 0]]
#
# empty = [[0, 0, 0],
#          [0, 0, 0],
#          [0, 0, 0]]
#
# whole = [[1, 1, 1],
#          [1, 0, 1],
#          [1, 1, 1]]
#
#
# @pytest.mark.parametrize("map_, expected", [
#     (rectangle, 12),
#     (small, 4),
#     (empty, 0),
#     (whole, 16),
# ])
# def test_island_size(map_, expected):
#     assert island_size(map_) == expected
#
# import csv
# import random
# import re
# import string
#
# import pytest
#
# from wc import get_classes
#
# # note that since 3.8 there is no OrderedDict here anymore
# csv_classes = [
#     'Dialect', 'DictReader', 'DictWriter',
#     'Error', 'Sniffer', 'StringIO'
# ]
# random_classes = ['Random', 'SystemRandom']
# re_classes = ['Match', 'Pattern', 'RegexFlag', 'Scanner']
# string_classes = ['Formatter', 'Template']
#
#
# @pytest.mark.parametrize("mod, expected", [
#     (csv, csv_classes),
#     (random, random_classes),
#     (re, re_classes),
#     (string, string_classes),
# ])
# def test_cls(mod, expected):
#     actual = get_classes(mod)
#     assert sorted(actual) == sorted(expected)
#
# import pytest
#
# from wc import common_words
#
# sentence1 = ['To', 'be', 'or', 'not', 'to', 'be',
#              'that', 'is', 'a', 'question']
# sentence2 = ['To', 'strive', 'to', 'seek', 'to',
#              'find', 'and', 'not', 'to', 'yield']
# sentence3 = ['No', 'two', 'persons', 'ever', 'to',
#              'read', 'the', 'same', 'book', 'You', 'said']
# sentence4 = ['The', 'more', 'read', 'the',
#              'more', 'things', 'will', 'know']
# sentence5 = ['be', 'a', 'good', 'man']
#
#
# @pytest.mark.parametrize("sentence1, sentence2, expected", [
#     (sentence1, sentence2, ['to', 'not']),
#     (sentence3, sentence4, ['the', 'read']),
#     (sentence2, sentence3, ['to']),
#     (sentence5, sentence1, ['a', 'be']),
# ])
# def test_common_words(sentence1, sentence2, expected):
#     actual = common_words(sentence1, sentence2)
#     assert actual == expected
#
# import pytest
# from wc import dec_to_base
#
#
# @pytest.mark.parametrize("number, base, expected", [
#     (6, 2, 110), (7, 2, 111), (10, 2, 1010),
#     (16, 2, 10000), (20, 2, 10100), (10, 6, 14),
#     (24, 6, 40), (177, 6, 453), (256, 6, 1104),
#     (1024, 6, 4424), (10, 8, 12), (24, 8, 30),
#     (177, 8, 261), (256, 8, 400), (1024, 8, 2000),
#     (2020, 8, 3744),
# ])
# def test_dec_to_base(number, base, expected):
#     assert dec_to_base(number, base) == expected
#
# import pytest
#
# from wc import get_common_domains, get_most_common_domains
#
#
# @pytest.fixture(scope="module")
# def common_domains():
#     return list(get_common_domains())
#
#
# def test_get_common_domains(common_domains):
#     assert len(common_domains) == 100
#     first_3 = ['gmail.com', 'yahoo.com', 'hotmail.com']
#     last_3 = ['live.ca', 'aim.com', 'bigpond.net.au']
#     assert common_domains[:3] == first_3
#     assert common_domains[-3:] == last_3
#
#
# @pytest.mark.parametrize("emails, expected", [
#     (["a@gmail.com", "b@pybit.es", "c@pybit.es", "d@domain.de"],
#      [('pybit.es', 2), ('domain.de', 1)]),
#     (["a@hotmail.com", "b@gmail.com"], []),
#     (["a@hotmail.com", "b@hotmail.se",
#       "c@paris.com", "d@paris.com", "e@hotmail.it"],
#      [('paris.com', 2), ('hotmail.se', 1)]),
#     (["a@gmail.es", "b@googlemail.com", "c@somedomain.com",
#       "d@somedomain.com", "e@somedomain.com", "f@hotmail.fr"],
#      [('somedomain.com', 3), ('gmail.es', 1)]),
# ])
# def test_get_most_common_domains(common_domains, emails, expected):
#     assert get_most_common_domains(emails, common_domains) == expected
#
# import pytest
#
# from wc import pascal
#
#
# @pytest.mark.parametrize("arg, expected", [
#     (0, []),
#     (1, [1]),
#     (2, [1, 1]),
#     (5, [1, 4, 6, 4, 1]),
#     (10, [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]),
#     (12, [1, 11, 55, 165, 330, 462, 462, 330, 165, 55, 11, 1]),
#     (6, [1, 5, 10, 10, 5, 1]),
# ])
# def test_pascal(arg, expected):
#     assert pascal(arg) == expected

#
# from wc  import extract_ipv4
#
#
# def test_empty_list() :
#     assert extract_ipv4([]) == []
#
#
# def test_flat_list_no_match():
#     assert extract_ipv4(['ip']) == []
#
#
# def test_nested_list_no_match():
#     assert extract_ipv4([['ip', 'mask']]) == []
#
#
# def test_nested_list_no_ip():
#     assert extract_ipv4([['TEST', ['ip', [None], 'mask', ['24'], 'type', ['ip_mask']], 'id']]) == []
#
#
# def test_nested_list_not_an_ip():
#     assert extract_ipv4([['TEST', ['ip', ['"not.an.ip.address"'], 'mask', ['24'], 'type', ['ip_mask']], 'id']]) == []
#
#
# def test_nested_list_no_mask():
#     assert extract_ipv4([['TEST', ['ip', ['"1.1.1.0"'], 'mask', [None], 'type', ['ip_mask']], 'id']]) == []
#
#
# def test_flat_list():
#     assert extract_ipv4(['ip', ['"172.16.0.0"'], 'mask', ['12'], 'type', ['ip_mask']]) == [('172.16.0.0', '12')]
#
#
# def test_nested_list():
#     assert extract_ipv4(['TEST', 'parent', [], 'uuid', '"khk-yyas4h-323223-wewe-343er-3434-www"', 'display_name', '"services"', 'IPV4', [['ip', ['"192.168.1.0"'], 'mask', ['24'], 'type', ['ip_mask']], ['ip', ['"10.0.0.0"'], 'mask', ['8'], 'type', ['ip_mask']]]]) == [('192.168.1.0', '24'), ('10.0.0.0', '8')]
#
#
# def test_deeply_nested_list():
#     assert extract_ipv4([['TEST', ['parent', [], 'uuid', ['"khk-yyas4h-323223-wewe-343er-3434-www"'], 'display_name', ['"services"'], 'IPV4', [[['ip', ['"1.1.1.0"'], 'mask', ['20'], 'type', ['ip_mask']], ['ip', ['"2.2.2.2"'], 'mask', ['32'], 'type', ['ip_mask']]]]]]]) == [('1.1.1.0', '20'), ('2.2.2.2', '32')]
#
# from wc import decompress
#
#
# def test_empty_string():
#     assert decompress('', {'[', 'L'}) == ''
#
#
# def test_empty_table():
#     assert decompress('Hello World!', {}) == 'Hello World!'
#
#
# def test_no_conversions():
#     assert decompress('Hello World!', {'*': 'o', '#': 'h'}) == 'Hello World!'
#
#
# def test_example():
#     table = {'$': 's',
#              '%': 'y',
#              '/': 't'
#              }
#
#     assert decompress('P%Bi/e$', table) == 'PyBites'
#
#
# def test_short():
#     table = {'*': 'c',
#              '#': '00',
#              '$': '*y',
#              }
#
#     assert decompress('$3#', table) == 'cy300'
#
#
# def test_long():
#     table = {'#': 'hem',
#              '@': 'T#',
#              '$': 't#',
#              '&': '$ as',
#              '*': ' do ',
#              '%': ' to',
#              '^': ' someone ',
#              '~': 'for ',
#              '+': '~&',
#              }
#
#     assert decompress("@ as can*has%*+ can't. And^has% speak up + has no voices.", table) == "Them as can do has to " \
#                                                                                              "do for them as can't. " \
#
# import pytest
#
# from wc import sum_indices
#
#
# @pytest.mark.parametrize('test_input, expected', [
#     ([], 0),
#     (['a'], 0),
#     (['a', 'b', 'c'], 3),
#     (['a', 'b', 'b', 'c'], 7),
#     (['a', 'b', 'b', 'c', 'a', 'b', 'a'], 29),
#     (['a', 'b', 'c', 'd', 'e', 'a', 'f', 'a', 'g', 'd', 'a'], 75),
#     (['a', 'b', 'z', 'c', 'd', 'x', 'b', 'x', 'e'], 42), ])
# def test_sum_indices(test_input, expected):
#     assert sum_indices(test_input) == expected
#     "And someone has to " \
#                                                                                              "speak up for them as " \
#                                                                                              "has no voices."
# import pytest
#
# from wc import class_rosters
#
# full = """
# 17409,"Matheson, Rick",,,,,,,,,,
# 36283,"Jones, Tom",SCI09-4 - SU,MATH09-2 - PH,TA09-1 - AB,IS09-4 - LM,SCI09-3 - NdN,MATH09-2 - RB,DE09-3 - KmQ,ENG09-3 - KaR,PE09-3 - PS
# 99415,"Blake, Arnold",,,,,,,,,,
# """  # noqa E501
# partial = """
# 17409,"Jones, Tom",,,,,,,,,,
# 17409,"Matheson, Rick",,IS09-1 - BR,,SCI09-4 - SU,MATH09-2 - RB,,ENG09-4 - LE,,PE09-1 - MR,
# 99415,"Blake, Arnold",,,,,,,,,,
# """  # noqa E501
# empty = """
# 99415,"Blake, Arnold",,,,,,,,,,
# 21692,"Prest, Phil",,,,,,,,,,
# 36283,"Jones, Tom",,,,,,,,,,
# """  # noqa E501
#
#
# @pytest.mark.parametrize("content, expected", [
#     (full, ['SCI09-4,2020,36283',
#             'MATH09-2,2020,36283',
#             'TA09-1,2020,36283',
#             'IS09-4,2020,36283',
#             'SCI09-3,2020,36283',
#             'MATH09-2,2020,36283',
#             'DE09-3,2020,36283',
#             'ENG09-3,2020,36283',
#             'PE09-3,2020,36283']),
#     (partial, ['IS09-1,2020,17409',
#                'SCI09-4,2020,17409',
#                'MATH09-2,2020,17409',
#                'ENG09-4,2020,17409',
#                'PE09-1,2020,17409']),
#     (empty, []),
# ])
# def test_class_rosters(content, expected, tmp_path):
#     csvfile = tmp_path / "content"
#     csvfile.write_text(content.lstrip())
#     actual = class_rosters(csvfile)
#     assert actual == expected
#
# import pytest
#
# from wc import get_srt_section_ids
#
# text1 = """
# 1
# 00:00:00,498 --> 00:00:02,827
# Beautiful is better than ugly.
#
# 2
# 00:00:02,827 --> 00:00:06,383
# Explicit is better than implicit.
#
# 3
# 00:00:06,383 --> 00:00:09,427
# Simple is better than complex.
# """
# text2 = """
# 18
# 00:01:12,100 --> 00:01:17,230
# If you want a bit more minimalistic view, you can actually hide the sidebar.
#
# 19
# 00:01:18,200 --> 00:01:19,500
# If you go to Settings
#
# 20
# 00:01:23,000 --> 00:01:26,150
# scroll down to 'Focus Mode'.
#
# 21
# 00:01:28,200 --> 00:01:35,180
# You can actually hide the sidebar and have only the description and the code editor.
# """  # noqa E501
# text3 = '\n'.join(text1.splitlines()[:9])
# text4 = '\n'.join(text2.splitlines()[5:])
# # testing hours as well
# text5 = """
# 32
# 00:59:45,000 --> 00:59:48,150
# talking quite normal here
#
# 33
# 01:00:00,000 --> 01:00:07,000
# he is talking slooooow
#
# 34
# 02:04:28,000 --> 02:04:30,000
# she is talking super fast here!
# """
#
#
# @pytest.mark.parametrize("text, expected", [
#     (text1, [1, 3, 2]),
#     (text2, [19, 18, 21, 20]),
#     (text3, [1, 2]),
#     (text4, [19, 21, 20]),
#     (text5, [34, 32, 33]),
# ])
# def test_srt(text, expected):
#     assert get_srt_section_ids(text) == expected
#
# import pytest
#
# from wc import jagged_list
#
#
# @pytest.mark.parametrize('input_list, fillvalue, expected',
#                          [
#                              ([], 0, []),
#
#                              ([[0]], 0, [[0]]),
#
#                              ([[0], [1]], 0, [[0], [1]]),
#
#                              ([[1, 1, 1, 1],
#                                [0, 0, 0, 0],
#                                [1]],
#                               1,
#                               [[1, 1, 1, 1],
#                                [0, 0, 0, 0],
#                                [1, 1, 1, 1]]),
#
#                              ([[1, 2, 3],
#                                [1, 2, 3, 4, 5],
#                                [1, 2, 3, 4, 5, 6, 7, 8, 9],
#                                [1, 2],
#                                [1, 2, 3, 4]],
#                               0,
#                               [[1, 2, 3, 0, 0, 0, 0, 0, 0],
#                                [1, 2, 3, 4, 5, 0, 0, 0, 0],
#                                [1, 2, 3, 4, 5, 6, 7, 8, 9],
#                                [1, 2, 0, 0, 0, 0, 0, 0, 0],
#                                [1, 2, 3, 4, 0, 0, 0, 0, 0]]),
#                          ])
# def test_jagged_list(input_list, fillvalue, expected):
#     assert jagged_list(input_list, fillvalue) == expected
#
# from wc import fasta_to_2line_fasta, FASTA_FILE
#
# EXPECTED_RECORDS = 59
#
#
# def test_well_formed_fasta():
#     """
#     Test if output is correct with well-formed input.
#     """
#
#     CONVERTED_FASTA = f"{FASTA_FILE}-test.fasta"
#
#     assert fasta_to_2line_fasta(FASTA_FILE, CONVERTED_FASTA) == EXPECTED_RECORDS
#     with open(FASTA_FILE, "r") as f:
#         f.readline()
#         assert (
#             f.readline().strip()
#             == "MNLLSIQPLNRIAIQFGPLTVYWYGIIIGIGILLGLILATREGKKLQVPSNTFTDLVLYA"
#         )
#
#     with open(CONVERTED_FASTA, "r") as f_conv:
#         f_conv.readline()
#         assert (
#             f_conv.readline().strip()
#             == "MNLLSIQPLNRIAIQFGPLTVYWYGIIIGIGILLGLILATREGKKLQVPSNTFTDLVLYA"
#             "LPISILSARIYYVLFEWAYYKNHLNEIFAIWNGGIAIHGGLIGAIVTTIVFTKKRNISF"
#             "WKLADIAAPSLILGQAIGRWGNFMNQEAHGGPVSRTFLESLRLPDIIINQMYINGSYYH"
#             "PTFLYESIWNIIGFVTLLILRKGSLKRGEIFLSYLIWYSIGRFFVEGLRTDSLMLTSSL"
#             "RMAQVMSISLIIISLLLMIYRRRKGLATTRYNELNNNALE"
#         )
#
#
# def test_malformed_fasta():
#     """
#     Test if output is correct with mal-formed input.
#     """
#     MALFORMED_FASTA = f"{FASTA_FILE}.malformed.fasta"
#     CONVERTED_FASTA = f"{FASTA_FILE}.malformed-test.fasta"
#
#     with open(FASTA_FILE, "r") as f_in, open(MALFORMED_FASTA, "w") as f_out:
#         f_out.write(f_in.read()[1:])
#
#     assert (
#         fasta_to_2line_fasta(MALFORMED_FASTA, CONVERTED_FASTA) == EXPECTED_RECORDS - 1
#     )
#
#     with open(CONVERTED_FASTA, "r") as f_conv:
#         assert (
#             f_conv.readline().strip()
#             == ">sp|Q74NT6|ARSC1_BACC1 Arsenate reductase 1 OS=Bacillus cereu"
#             "s (strain ATCC 10987 / NRS 248) OX=222523 GN=arsC1 PE=3 SV=1"
#         )
#         assert (
#             f_conv.readline().strip()
#             == "MENKKTIYFLCTGNSCRSQMAEAWGKKYLGDKWNVLSAGIEAHGVNPNAIKAMKEVDIDIT"
#             "DQTSDIIDRDILDKADLVVTLCGHANDVCPTTPPHVKRVHWGFDDPAGQEWSVFQRVRDE"
#             "IGARIKKYAETGE"
#         )
#
# import pytest
#
# from wc import convert
#
#
# @pytest.mark.parametrize("number, base, expected", [
#     (935, 29, "137"),
#     (74, 27, "2K"),
#     (685, 26, "109"),
#     (203, 18, "B5"),
#     (119, 20, "5J"),
#     (216, 29, "7D"),
#     (764, 16, "2FC"),
#     (411, 14, "215"),
#     (191, 27, "72"),
#     (80, 17, "4C"),
#     (761, 13, "467"),
#     (309, 22, "E1"),
#     (760, 27, "114"),
#     (654, 19, "1F8"),
#     (590, 34, "HC"),
#     (541, 27, "K1"),
#     (137, 4, "2021"),
#     (952, 10, "952"),
#     (483, 13, "2B2"),
#     (279, 27, "A9"),
# ])
# def test_convert(number, base, expected):
#     assert convert(number, base) == expected
#
#
# @pytest.mark.parametrize("number, base", [
#     (100, 37),
#     (100, 0),
#     (100, 1),
#     (100, -20),
# ])
# def test_convert_base_high(number, base):
#     with pytest.raises(ValueError):
#         convert(number, base)
#
#
# def test_convert_non_base10_number():
#     with pytest.raises(TypeError):
#         convert("FF", 10)
# import json
# from datetime import date
#
# import pytest
#
# from wc import RATES_FILE, exchange_rates, get_all_days, match_daily_rates
#
#
# @pytest.fixture(scope="session")
# def exchange_rates_result():
#     return exchange_rates()
#
#
# @pytest.fixture(scope="session")
# def matching_result():
#     start = date(2020, 1, 1)
#     end = date(2020, 9, 1)
#     daily_rates = json.loads(RATES_FILE.read_text())["rates"]
#     return match_daily_rates(start, end, daily_rates)
#
#
# @pytest.mark.parametrize(
#     "start, end, expected",
#     [
#         (date(2020, 1, 1), date(2020, 1, 31), 31),
#         (date(2020, 1, 14), date(2020, 1, 29), 16),
#         (date(2020, 4, 12), date(2020, 4, 14), 3),
#     ],
# )
# def test_get_all_days(start, end, expected):
#     actual = get_all_days(start, end)
#     assert len(actual) == expected
#
#     assert isinstance(actual[0], date)
#     assert isinstance(actual[-1], date)
#
#     assert actual[0] == start
#     assert actual[-1] == end
#
#
# @pytest.mark.parametrize(
#     "date, expected",
#     [
#         (date(2020, 1, 18), date(2020, 1, 17)),
#         (date(2020, 2, 2), date(2020, 1, 31)),
#         (date(2020, 5, 3), date(2020, 4, 30)),
#         (date(2020, 8, 15), date(2020, 8, 14)),
#     ],
# )
# def test_match_daily_rates(date, expected, matching_result):
#     actual = matching_result
#     assert actual[date] == expected
#
#
# @pytest.mark.parametrize(
#     "testdate, expected",
#     [
#         (
#             date(2020, 7, 16),
#             {"Base Date": date(2020, 7, 16), "GBP": 0.90875, "USD": 1.1414},
#         ),
#         (
#             date(2020, 7, 17),
#             {"Base Date": date(2020, 7, 17), "GBP": 0.91078, "USD": 1.1428},
#         ),
#         (
#             date(2020, 7, 18),
#             {"Base Date": date(2020, 7, 17), "GBP": 0.91078, "USD": 1.1428},
#         ),
#     ],
# )
# def test_exchange_rates_sample(testdate, expected, exchange_rates_result):
#     actual = exchange_rates_result
#
#     assert actual[testdate]["Base Date"] == expected["Base Date"]
#     assert actual[testdate]["GBP"] == expected["GBP"]
#     assert actual[testdate]["USD"] == expected["USD"]
#
#
# def test_exchange_rates_all_dates(exchange_rates_result):
#     assert len(exchange_rates_result) == 245
#
#
# def test_exchange_rates_order(exchange_rates_result):
#     actual = list(exchange_rates_result.keys())
#     expected = sorted(exchange_rates_result.keys())
#
#     assert actual == expected
#
#
# def test_exchange_rates_validate_start():
#     with pytest.raises(ValueError):
#         exchange_rates(start_date="1950-01-01")
#
#
# def test_exchange_rates_validate_end():
#     with pytest.raises(ValueError):
#         exchange_rates(end_date="2050-01-01")
#
# import filecmp
# from urllib.request import urlretrieve
#
# import pytest
#
# from wc import get_passing_code, url, tmp
#
#
# @pytest.mark.parametrize('actual_filename, expected_filename', [
#     ('Bite01.py', 'Bite01_Expected.py'),
#     ('Bite02.py', 'Bite02_Expected.py')
# ])
# def test_compare_files(actual_filename, expected_filename):
#     actual = tmp / actual_filename
#     expected = tmp / expected_filename
#     get_passing_code()
#     urlretrieve(url.format(filename=expected_filename),
#                 expected)
#     assert filecmp.cmp(actual, expected)
#
# import pytest
# from wc import max_letter_word
#
# sample_text = '''It is a truth universally acknowledged, that a single man in
#                     possession of a good fortune, must be in want of a wife.'''
# with_numbers_text = '''20,000 Leagues Under the Sea is a 1954 American
#                     Technicolor science fiction-adventure film...'''
# emoji_text = 'emoji like 😃😃😃😃 are not letters'
# accents_text = 'Société Générale est une des principales banques françaises'
# mixed_case_text = 'Short Plays By Lady Gregory The Knickerbocker Press 1916'
# hyphenated_word_text = 'six-feet-two in height'
# compound_character_text = 'der Schloß is riesig'
# no_repeat_characters_text = 'the quick brown fox jumped over the lazy dog'
# non_ascii_symbols_text = '«¿Tiene sentido la TV pública?»'
# apostrophe_in_word_text = "but we've been there already!!!"
# underscore_torture_text = '"____".isalpha() is True, thus this test text'
# digit_text = '99abc99 __abc__ --abc-- digits _ and - are not letters'
# repeat_words_text = 'test test test test test correct-answer.'
# quoted_text = 'They shouted "Oh no she didn\'t"'
# trailing_apostrophe = "The brothers' feet were muddy."
# no_words_in_text = '1, 2, 3'
# empty_text = ''
#
#
# @pytest.mark.parametrize("given, expected",
#                          [(sample_text, ('possession', 's', 4)),
#                           (with_numbers_text, ('Leagues', 'e', 2)),
#                           (emoji_text, ('letters', 'e', 2)),
#                           (accents_text, ('Société', 'é', 2)),
#                           (mixed_case_text, ('Knickerbocker', 'k', 3)),
#                           (hyphenated_word_text, ('six-feet-two', 'e', 2)),
#                           (compound_character_text, ('Schloß', 's', 3)),
#                           (no_repeat_characters_text, ('the', 't', 1)),
#                           (non_ascii_symbols_text, ('Tiene', 'e', 2)),
#                           (apostrophe_in_word_text, ("we've", 'e', 2)),
#                           (underscore_torture_text, ('isalpha', 'a', 2)),
#                           (digit_text, ('digits', 'i', 2)),
#                           (repeat_words_text, ('correct-answer', 'r', 3)),
#                           (quoted_text, ("didn't", 'd', 2)),
#                           (trailing_apostrophe, ("brothers", 'r', 2)),
#                           (no_words_in_text, ('', '', 0)),
#                           (empty_text, ('', '', 0)),
#                           ])
# def test_max_letter_word(given, expected):
#     result = max_letter_word(given)
#     assert result == expected
#
#
# @pytest.mark.parametrize("bad_input", [None, True, 1, 1.0, [], {}])
# def test_max_letter_word_exceptions(bad_input):
#     with pytest.raises(ValueError):
#         max_letter_word(bad_input)
#
# from textwrap import dedent
#
# import pytest
#
# from wc import split_once
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ('', ['']),
#                         ('abc', ['abc']),
#                         ('abc def', ['abc', 'def']),
#                         ('abc\tdef', ['abc', 'def']),
#                         ('abc def ghi', ['abc', 'def ghi']),
#                         ('abc def\tghi', ['abc', 'def', 'ghi']),
#                         ('abc def\tghi jkl\tmno', ['abc', 'def', 'ghi jkl\tmno']),
#                         ('The quick\tbrown\nfox\vjumps \fover\r the\tlazy\vdog\n',
#                          ['The', 'quick', 'brown', 'fox', 'jumps ', 'over', ' the\tlazy\vdog\n']),
# ])
# def test_split_once_whitespace(test_input, expected):
#     assert split_once(test_input) == expected
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ('', ['']),
#                         ('abc', ['abc']),
#                         ('abc def', ['abc def']),
#                         ('abc: def: ijk, lmno: pqr - stu, wxy', ['abc', ' def: ijk', ' lmno: pqr ', ' stu, wxy']),
#                         ('lorem ipsum, dolor sit - amet, consectetur : adipiscing elit. Praesent vitae orc',
#                          ['lorem ipsum', ' dolor sit ', ' amet, consectetur ', ' adipiscing elit. Praesent vitae orc']),
# ])
# def test_split_once(test_input, expected):
#     assert split_once(test_input, separators=',-:') == expected
#
#
# @pytest.mark.parametrize('separators, expected', [
#     (None, ['Darmok', 'and Jalad… at Tanagra.', 'Shaka, when the walls fell.\nTemba, his arms wide!\nDarmok and Jalad… they left together.\nMirab, with sails unfurled.\n']),
#     (',-:', ['Darmok and Jalad… at Tanagra.\nShaka', ' when the walls fell.\nTemba, his arms wide!\nDarmok and Jalad… they left together.\nMirab, with sails unfurled.\n']),
#     ('…!.', ['Darmok and Jalad', ' at Tanagra', '\nShaka, when the walls fell.\nTemba, his arms wide', '\nDarmok and Jalad… they left together.\nMirab, with sails unfurled.\n']),
#     ('aeiouy', ['D', 'rm', 'k and Jalad… at Tanagra.\nShaka, wh', 'n the walls fell.\nTemba, h', 's arms wide!\nDarmok and Jalad… the', ' left together.\nMirab, with sails ', 'nfurled.\n']),
#     ('MDJTS', ['', 'armok and ', 'alad… at ', 'anagra.\n', 'haka, when the walls fell.\nTemba, his arms wide!\nDarmok and Jalad… they left together.\n', 'irab, with sails unfurled.\n'])
# ])
# def test_split_once_variable_separators(separators, expected):
#     constant_text = dedent("""\
#                            Darmok and Jalad… at Tanagra.
#                            Shaka, when the walls fell.
#                            Temba, his arms wide!
#                            Darmok and Jalad… they left together.
#                            Mirab, with sails unfurled.
#                            """)
#
#     assert split_once(constant_text, separators=separators) == expected
#
#
# import pytest
#
# from Bio.Data.CodonTable import TranslationError
#
# from wc import translate_cds
#
# # Note on Bio.Seq table ids: These can be found in the
# # Seq.CodonTable.ambiguous_generic_by_name variable
#
#
# @pytest.mark.parametrize(
#     "cds,table,expected",
#     [
#         (
#             "ATGCCCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Vertebrate Mitochondrial",
#             "MPGKAHKKCSTPLHHPG",
#         ),
#         (
#             "GTGCCCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Vertebrate Mitochondrial",
#             "MPGKAHKKCSTPLHHPG",
#         ),
#         (
#             "ATGCCCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Bacterial",
#             "MPGKAHKKCSTPLHHPG",
#         ),
#         (
#             "TTGCCCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Bacterial",
#             "MPGKAHKKCSTPLHHPG",
#         ),
#         (
#             "ATGCCCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTGA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),
#         (
#             "aTgCCcGGGAAAGCGCACaaGAAGTGCTCAACGccccTACATCATCCGGGGtaa",
#             "Bacterial",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # capitalization
#         (
#             "ATGCCRGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTGA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # ambiguous base R, solvable AA, CCR>P
#         (
#             "ATGCRCGGGAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTGA",
#             "Standard",
#             "MXGKAHKKCSTPLHHPG",
#         ),  # ambiguous base R, ambiguous AA, CRC>X
#         (
#             "ATG CCC GGG AAA GCG CAC AAG AAG TGC TCA ACG CCC CTA CAT CAT CCG GGG TGA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # spaces
#         (
#             "ATG CCC GGG     AAAGCGCACAAGAAGTG CTCAACGCCCCTACATCATCCGGGG TAA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # multiple spaces
#         (
#             "ATGCCC\tGGG\tAAAGCGCACAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # tabs
#         (
#             "ATGCCCGGGAAAGCGCACAAGAAGTG\nCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # newline
#         (
#             "ATGC\u00A0CCGGGAAAGCGCA\u2009CAAGAAGTGCTCAACGCCCCTACATCATCCGGGGTAA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # U+00A0: NO-BREAK SPACE; U+2009: THIN SPACE
#         (
#             "ATGC\u00A0CCG\tGGA AAG CGCA\u2009CAAGAAGTG\nCTCAACGC\tCCCTA\rCA TCA TCCGGGGTAA",
#             "Standard",
#             "MPGKAHKKCSTPLHHPG",
#         ),  # lots of whitespace
#     ],
# )
# def test_translate_cds(cds, table, expected):
#     """
#     Test if returned protein sequence and type are correct
#     """
#     result = translate_cds(cds, table)
#     assert isinstance(result, str)
#     assert result.upper() == expected
#
#
# @pytest.mark.parametrize(
#     "cds,table",
#     [
#         ("ATGAA", "Standard"),  # len % 3 != 0
#         ("ATGAAA", "Standard"),  # last codon not stop codon
#         ("TTTTAA", "Standard"),  # no start codon
#         ("ATGTAATAA", "Standard"),  # internal stop codon
#     ],
# )
# def test_translate_cds_fail(cds, table):
#     """
#     Test if function throws error when bad data is fed in
#     """
#     with pytest.raises(TranslationError):
#         translate_cds(cds, table)
#
# import sqlite3
# import pytest
#
# from wc import DB, SQLiteType, SchemaError
#
# NINJAS = [
#     ("taspotts", 906),
#     ("Tomade", 896),
#     ("tasoak", 894),
#     ("clamytoe", 890),
# ]
#
# DB_SCHEMA = [("ninja", SQLiteType.TEXT), ("bitecoins", SQLiteType.INTEGER)]
#
#
# @pytest.fixture
# def db():
#     with DB() as db:
#         db.create("ninjas", DB_SCHEMA, "ninja")
#         db.insert("ninjas", NINJAS)
#
#         yield db
#
#
# def test_empty_db():
#     db = DB()
#     assert db.location == ":memory:"
#     assert db.cursor is None
#     assert db.connection is None
#     assert db.table_schemas == {}
#
#
# @pytest.mark.parametrize(
#     "table, schema, pk",
#     [
#         ("city", [("name", SQLiteType.TEXT), ("population", SQLiteType.REAL)], "name"),
#         ("ninjas", DB_SCHEMA, "ninja"),
#     ],
# )
# def test_create(table, schema, pk):
#     with DB() as db:
#         assert db.num_transactions == 0
#         db.create(table, schema, pk)
#         query = (
#             f"SELECT name FROM sqlite_master WHERE type= 'table' AND name='{table}';"
#         )
#         output = db.cursor.execute(query).fetchall()
#         assert len(output) == 1
#         assert db.num_transactions == 0
#
#
# def test_no_table_twice(db):
#     with pytest.raises(sqlite3.OperationalError) as e:
#         db.create("ninjas", DB_SCHEMA, "ninja")
#     assert str(e.value) == "table ninjas already exists"
#
#
# def test_wrong_pk():
#     with pytest.raises(SchemaError) as e:
#         with DB() as db:
#             db.create("ninjas", DB_SCHEMA, "ID")
#
#     assert str(e.value) == "The provided primary key must be part of the schema."
#
#
# def test_insert(db):
#     assert db.num_transactions == 4
#     query = f"SELECT * FROM ninjas;"
#     output = db.cursor.execute(query).fetchall()
#     assert output == NINJAS
#
#
# def test_insert_twice(db):
#     with pytest.raises(sqlite3.IntegrityError) as e:
#         db.insert("ninjas", NINJAS)
#
#     assert str(e.value) in ("UNIQUE constraint failed: ninjas.ninja",
#                             "column ninja is not unique")
#
#
# @pytest.mark.parametrize(
#     "table, bad_values, expected",
#     [
#         ("ninjas", [("Bob",)], 2),
#         ("ninjas", [("Bob", 1000, 1)], 2),
#         ("ninjas", [tuple()], 2),
#         ("ninjas", [("Bob", 1000), ("pmayd",)], 2),
#     ],
# )
# def test_incorrect_number_of_values_for_insert(db, table, bad_values, expected):
#     with pytest.raises(SchemaError) as e:
#         db.insert(table, bad_values)
#     assert str(e.value) == f"Table {table} expects items with {expected} values."
#
#
# @pytest.mark.parametrize(
#     "table, bad_values, col, expected",
#     [
#         ("ninjas", [("Bob", "1000")], "bitecoins", int),
#         ("ninjas", [(1000, "Bob")], "ninja", str),
#         ("ninjas", [("Bob", 1000), ("pmayd", "128")], "bitecoins", int),
#     ],
# )
# def test_wrong_value_type_for_insert(db, table, bad_values, col, expected):
#     with pytest.raises(SchemaError) as e:
#         db.insert(table, bad_values)
#
#     assert str(e.value) == f"Column {col} expects values of type {expected.__name__}."
#
#
# @pytest.mark.parametrize(
#     "table, col, expected",
#     [
#         ("ninjas", None, NINJAS),
#         ("ninjas", ["ninja"], sorted([(e[0],) for e in NINJAS])),
#         ("ninjas", ["bitecoins"], [(e[1],) for e in NINJAS]),
#     ],
# )
# def test_select(db, table, col, expected):
#     rows = db.select(table, col)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, target, expected",
#     [
#         ("ninjas", ("ninja", "clamytoe"), [e for e in NINJAS if e[0] == "clamytoe"]),
#         ("ninjas", ("bitecoins", 906), [e for e in NINJAS if e[1] == 906]),
#     ],
# )
# def test_select_db_target(db, table, target, expected):
#     row = db.select(table, target=target)
#     assert row == expected
#
#
# @pytest.mark.parametrize(
#     "table, target, expected",
#     [
#         ("ninjas", ("bitecoins", ">", 900), [e for e in NINJAS if e[1] > 900]),
#         ("ninjas", ("ninja", "LIKE", "%pot%"), [e for e in NINJAS if "pot" in e[0]]),
#         ("ninjas", ("ninja", "<>", "Tomade"), [e for e in NINJAS if e[0] != "Tomade"]),
#     ],
# )
# def test_select_operator(db, table, target, expected):
#     rows = db.select(table, target=target)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, new_value, target, expected",
#     [
#         ("ninjas", ("bitecoins", 1000), ("ninja", "clamytoe"), [("clamytoe", 1000)]),
#         ("ninjas", ("ninja", "tomade"), ("ninja", "Tomade"), [("tomade", 896)]),
#     ],
# )
# def test_update_db(db, table, new_value, target, expected):
#     db.update("ninjas", new_value, target)
#     assert db.num_transactions == 5
#
#     rows = db.select(table, target=new_value)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, target", [("ninjas", ("ninja", "clamytoe")), ("ninjas", ("bitecoins", 906))]
# )
# def test_delete_db(db, table, target):
#     db.delete(table, target)
#     rows = db.select(table, target=target)
#     assert rows == [
#     ]
#
# import xml.etree.ElementTree as ET
#
# from wc import get_tree, get_movies, get_movie_longest_runtime
#
#
# def test_get_tree():
#     tree = get_tree()
#     assert type(tree) in (ET.ElementTree, ET.Element)
#     assert len(list(tree.iter(tag='movie'))) == 5
#
#
# def test_get_movies():
#     assert list(get_movies()) == ['The Prestige', 'The Dark Knight',
#                                   'The Dark Knight Rises', 'Dunkirk',
#                                   'Interstellar']
#
#
# def test_get_movie_longest_runtime():
#     assert get_movie_longest_runtime() == 'Interstellar'

#
# import pytest
#
# from wc import my_queue
#
# q1 = my_queue(5)
# q2 = my_queue(3)
# q3 = my_queue(7)
#
#
# @pytest.mark.parametrize('fn_in,expected_result', [
#     (0, [0]),
#     (1, [0, 1]),
#     (2, [0, 1, 2]),
#     (3, [0, 1, 2, 3]),
#     (4, [0, 1, 2, 3, 4]),
#     (5, [1, 2, 3, 4, 5]),
#     (6, [2, 3, 4, 5, 6]),
# ])
# def test_queue_default_arg(fn_in, expected_result):
#     q1.append(fn_in)
#     assert list(q1) == expected_result
#
#
# @pytest.mark.parametrize('fn_in,expected_result', [
#     (0, [0]),
#     (1, [0, 1]),
#     (2, [0, 1, 2]),
#     (3, [1, 2, 3]),
#     (4, [2, 3, 4]),
#     (5, [3, 4, 5]),
#     (6, [4, 5, 6]),
# ])
# def test_queue_less_items(fn_in, expected_result):
#     q2.append(fn_in)
#     assert list(q2) == expected_result
#
#
# @pytest.mark.parametrize('fn_in,expected_result', [
#     (0, [0]),
#     (1, [0, 1]),
#     (2, [0, 1, 2]),
#     (3, [0, 1, 2, 3]),
#     (4, [0, 1, 2, 3, 4]),
#     (5, [0, 1, 2, 3, 4, 5]),
#     (6, [0, 1, 2, 3, 4, 5, 6]),
# ])
# def test_queue_more_items(fn_in, expected_result):
#     q3.append(fn_in)
#     assert list(q3) == expected_result
#
# import sqlite3
# import pytest
#
# from wc import DB, SQLiteType, SchemaError
#
# NINJAS = [
#     ("taspotts", 906),
#     ("Tomade", 896),
#     ("tasoak", 894),
#     ("clamytoe", 890),
# ]
#
# DB_SCHEMA = [("ninja", SQLiteType.TEXT), ("bitecoins", SQLiteType.INTEGER)]
#
#
# @pytest.fixture
# def db():
#     with DB() as db:
#         db.create("ninjas", DB_SCHEMA, "ninja")
#         db.insert("ninjas", NINJAS)
#
#         yield db
#
#
# def test_empty_db():
#     db = DB()
#     assert db.location == ":memory:"
#     assert db.cursor is None
#     assert db.connection is None
#     assert db.table_schemas == {}
#
#
# @pytest.mark.parametrize(
#     "table, schema, pk",
#     [
#         ("city", [("name", SQLiteType.TEXT), ("population", SQLiteType.REAL)], "name"),
#         ("ninjas", DB_SCHEMA, "ninja"),
#     ],
# )
# def test_create(table, schema, pk):
#     with DB() as db:
#         assert db.num_transactions == 0
#         db.create(table, schema, pk)
#         query = (
#             f"SELECT name FROM sqlite_master WHERE type= 'table' AND name='{table}';"
#         )
#         output = db.cursor.execute(query).fetchall()
#         assert len(output) == 1
#         assert db.num_transactions == 0
#
#
# def test_no_table_twice(db):
#     with pytest.raises(sqlite3.OperationalError) as e:
#         db.create("ninjas", DB_SCHEMA, "ninja")
#     assert str(e.value) == "table ninjas already exists"
#
#
# def test_wrong_pk():
#     with pytest.raises(SchemaError) as e:
#         with DB() as db:
#             db.create("ninjas", DB_SCHEMA, "ID")
#
#     assert str(e.value) == "The provided primary key must be part of the schema."
#
#
# def test_insert(db):
#     assert db.num_transactions == 4
#     query = f"SELECT * FROM ninjas;"
#     output = db.cursor.execute(query).fetchall()
#     assert output == NINJAS
#
#
# def test_insert_twice(db):
#     with pytest.raises(sqlite3.IntegrityError) as e:
#         db.insert("ninjas", NINJAS)
#
#     assert str(e.value) in ("UNIQUE constraint failed: ninjas.ninja",
#                             "column ninja is not unique")
#
#
# @pytest.mark.parametrize(
#     "table, bad_values, expected",
#     [
#         ("ninjas", [("Bob",)], 2),
#         ("ninjas", [("Bob", 1000, 1)], 2),
#         ("ninjas", [tuple()], 2),
#         ("ninjas", [("Bob", 1000), ("pmayd",)], 2),
#     ],
# )
# def test_incorrect_number_of_values_for_insert(db, table, bad_values, expected):
#     with pytest.raises(SchemaError) as e:
#         db.insert(table, bad_values)
#     assert str(e.value) == f"Table {table} expects items with {expected} values."
#
#
# @pytest.mark.parametrize(
#     "table, bad_values, col, expected",
#     [
#         ("ninjas", [("Bob", "1000")], "bitecoins", int),
#         ("ninjas", [(1000, "Bob")], "ninja", str),
#         ("ninjas", [("Bob", 1000), ("pmayd", "128")], "bitecoins", int),
#     ],
# )
# def test_wrong_value_type_for_insert(db, table, bad_values, col, expected):
#     with pytest.raises(SchemaError) as e:
#         db.insert(table, bad_values)
#
#     assert str(e.value) == f"Column {col} expects values of type {expected.__name__}."
#
#
# @pytest.mark.parametrize(
#     "table, col, expected",
#     [
#         ("ninjas", None, NINJAS),
#         ("ninjas", ["ninja"], sorted([(e[0],) for e in NINJAS])),
#         ("ninjas", ["bitecoins"], [(e[1],) for e in NINJAS]),
#     ],
# )
# def test_select(db, table, col, expected):
#     rows = db.select(table, col)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, target, expected",
#     [
#         ("ninjas", ("ninja", "clamytoe"), [e for e in NINJAS if e[0] == "clamytoe"]),
#         ("ninjas", ("bitecoins", 906), [e for e in NINJAS if e[1] == 906]),
#     ],
# )
# def test_select_db_target(db, table, target, expected):
#     row = db.select(table, target=target)
#     assert row == expected
#
#
# @pytest.mark.parametrize(
#     "table, target, expected",
#     [
#         ("ninjas", ("bitecoins", ">", 900), [e for e in NINJAS if e[1] > 900]),
#         ("ninjas", ("ninja", "LIKE", "%pot%"), [e for e in NINJAS if "pot" in e[0]]),
#         ("ninjas", ("ninja", "<>", "Tomade"), [e for e in NINJAS if e[0] != "Tomade"]),
#     ],
# )
# def test_select_operator(db, table, target, expected):
#     rows = db.select(table, target=target)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, new_value, target, expected",
#     [
#         ("ninjas", ("bitecoins", 1000), ("ninja", "clamytoe"), [("clamytoe", 1000)]),
#         ("ninjas", ("ninja", "tomade"), ("ninja", "Tomade"), [("tomade", 896)]),
#     ],
# )
# def test_update_db(db, table, new_value, target, expected):
#     db.update("ninjas", new_value, target)
#     assert db.num_transactions == 5
#
#     rows = db.select(table, target=new_value)
#     assert rows == expected
#
#
# @pytest.mark.parametrize(
#     "table, target", [("ninjas", ("ninja", "clamytoe")), ("ninjas", ("bitecoins", 906))]
# )
# def test_delete_db(db, table, target):
#     db.delete(table, target)
#     rows = db.select(table, target=target)
#     assert rows == []
#
#
# from wc import calc_median_from_dict
# import pytest
#
#
# # Small Numbers
# @pytest.mark.parametrize(
#     "test_input,expected",
#     [
#         ({1: 1}, 1),
#         ({1: 1, 2: 1}, 1.5),
#         ({1: 2, 2: 1, 3: 2}, 2),
#         ({2: 1, 1: 2, 3: 2}, 2),
#         ({1.5: 2, 2.5: 2}, 2),
#         ({1.75: 2, 2.25: 2}, 2),
#         ({-1: 22, +4: 22}, 1.5),
#     ],
# )
# def test_median_from_dict__valid_numbers(test_input, expected):
#     assert calc_median_from_dict(test_input) == expected
#
#
# # Huge numbers
# @pytest.mark.parametrize(
#     "test_input,expected",
#     [
#         ({1: 1_000_000_000_000_000, 2: 1, 3: 1_000_000_000_000_000}, 2),
#         ({1: 1_000_000_000_000_000, 3: 1_000_000_000_000_000}, 2),
#         (
#             {
#                 0: 800_000_000,
#                 1: 200_000_000,
#                 2: 200_000_000,
#                 3: 200_000_000,
#                 4: 200_000_000,
#                 5: 1_000_000_000,
#                 6: 20_000_000_000,
#                 7: 4_000_000_000,
#                 8: 8_000_000_000,
#                 9: 16_000_000_000,
#             },
#             7,
#         ),
#     ],
# )
# def test_median_from_dict_valid_huge_numbers(test_input, expected):
#     assert calc_median_from_dict(test_input) == expected
#
#
# # Errors should be raised when the dict value is not a number
# @pytest.mark.parametrize(
#     "test_input",
#     [
#         ({1: "a"}),
#         ({3: []}),
#     ],
# )
# def test_median_from_dict_raises_error(test_input):
#     with pytest.raises(TypeError):
#         calc_median_from_dict(test_input)
#
# from wc import Exercise, Workout, create_tables, engine
# from sqlalchemy import inspect
#
#
# def test_workout_is_a_table():
#     assert hasattr(Workout, "__table__"), "Workout must have table=True"
#
#
# def test_exercise_is_a_table():
#     assert hasattr(Exercise, "__table__"), "Exercise must have table=True"
#
#
# def test_workout_table_name():
#     assert Workout.__tablename__ == "workout"
#
#
# def test_exercise_table_name():
#     assert Exercise.__tablename__ == "exercise"
#
#
# def test_workout_has_id_field():
#     columns = {col.name: col for col in Workout.__table__.columns}
#     assert "id" in columns, "Workout must have 'id' field"
#     assert columns["id"].primary_key, "id must be a primary key"
#
#
# def test_workout_has_name_field():
#     columns = {col.name: col for col in Workout.__table__.columns}
#     assert "name" in columns, "Workout must have 'name' field"
#
#
# def test_exercise_has_id_field():
#     columns = {col.name: col for col in Exercise.__table__.columns}
#     assert "id" in columns, "Exercise must have 'id' field"
#     assert columns["id"].primary_key, "id must be a primary key"
#
#
# def test_exercise_has_name_field():
#     columns = {col.name: col for col in Exercise.__table__.columns}
#     assert "name" in columns, "Exercise must have 'name' field"
#
#
# def test_create_tables_creates_tables():
#     create_tables()
#
#     inspector = inspect(engine)
#     table_names = inspector.get_table_names()
#
#     assert "workout" in table_names, "workout table should exist after create_tables()"
#     assert (
#         "exercise" in table_names
#     ), "exercise table should exist after create_tables()"
#
#
# def test_engine_is_sqlite():
#     assert "sqlite" in str(engine.url), "Engine should use SQLite"
#
# import pytest
# from wc import (
#     Exercise,
#     Workout,
#     add_exercise,
#     add_workout,
#     create_tables,
#     engine,
# )
# from sqlmodel import Session, select
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#
#
# def test_add_workout_returns_workout_with_id():
#     workout = add_workout("Upper Body Day")
#
#     assert isinstance(workout, Workout)
#     assert workout.id is not None, "Workout id should be populated after insert"
#     assert workout.name == "Upper Body Day"
#
#
# def test_add_workout_saves_to_database():
#     workout = add_workout("Leg Day")
#
#     # Query the database to confirm it was saved
#     with Session(engine) as session:
#         statement = select(Workout).where(Workout.id == workout.id)
#         result = session.exec(statement).first()
#
#         assert result is not None, "Workout should exist in database"
#         assert result.name == "Leg Day"
#
#
# def test_add_multiple_workouts():
#     workout1 = add_workout("Push Day")
#     workout2 = add_workout("Pull Day")
#
#     assert workout1.id != workout2.id, "Each workout should have unique id"
#     assert workout1.id is not None
#     assert workout2.id is not None
#
#
# def test_add_exercise_returns_exercise_with_id():
#     exercise = add_exercise("Bench Press")
#
#     assert isinstance(exercise, Exercise)
#     assert exercise.id is not None, "Exercise id should be populated after insert"
#     assert exercise.name == "Bench Press"
#
#
# def test_add_exercise_saves_to_database():
#     exercise = add_exercise("Squats")
#
#     # Query the database to confirm it was saved
#     with Session(engine) as session:
#         statement = select(Exercise).where(Exercise.id == exercise.id)
#         result = session.exec(statement).first()
#
#         assert result is not None, "Exercise should exist in database"
#         assert result.name == "Squats"
#
#
# def test_add_multiple_exercises():
#     exercise1 = add_exercise("Deadlift")
#     exercise2 = add_exercise("Pull Ups")
#
#     assert exercise1.id != exercise2.id, "Each exercise should have unique id"
#     assert exercise1.id is not None
#     assert exercise2.id is not None
#
#
# def test_ids_are_auto_incremented():
#     workout1 = add_workout("Workout 1")
#     workout2 = add_workout("Workout 2")
#
#     assert workout2.id == workout1.id + 1, "IDs should auto-increment"
#
# import pytest
# from wc import (
#     Exercise,
#     Workout,
#     create_tables,
#     engine,
#     find_exercise_by_name,
#     get_workout,
#     list_exercises,
#     list_workouts,
# )
# from sqlmodel import Session, delete
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#     yield
#     # Clear all data after each test
#     with Session(engine) as session:
#         session.exec(delete(Workout))
#         session.exec(delete(Exercise))
#         session.commit()
#
#
# @pytest.fixture
# def seed_workouts():
#     """Add some test workouts to the database."""
#     workouts_data = [
#         Workout(name="Upper Body Day"),
#         Workout(name="Leg Day"),
#         Workout(name="Core Workout"),
#     ]
#     with Session(engine) as session:
#         for workout in workouts_data:
#             session.add(workout)
#         session.commit()
#         for workout in workouts_data:
#             session.refresh(workout)
#     return workouts_data
#
#
# @pytest.fixture
# def seed_exercises():
#     """Add some test exercises to the database."""
#     exercises_data = [
#         Exercise(name="Squats"),
#         Exercise(name="Bench Press"),
#         Exercise(name="Deadlift"),
#         Exercise(name="Pull Ups"),
#     ]
#     with Session(engine) as session:
#         for exercise in exercises_data:
#             session.add(exercise)
#         session.commit()
#         for exercise in exercises_data:
#             session.refresh(exercise)
#     return exercises_data
#
#
# def test_get_workout_by_id(seed_workouts):
#     workout = seed_workouts[0]
#     result = get_workout(workout.id)
#
#     assert result is not None
#     assert result.id == workout.id
#     assert result.name == workout.name
#
#
# def test_get_workout_returns_none_for_invalid_id():
#     result = get_workout(999)
#     assert result is None
#
#
# def test_list_workouts_returns_all_workouts(seed_workouts):
#     workouts = list_workouts()
#
#     assert len(workouts) == 3
#     assert all(isinstance(w, Workout) for w in workouts)
#
#
# def test_list_workouts_ordered_by_id(seed_workouts):
#     workouts = list_workouts()
#
#     ids = [w.id for w in workouts]
#     assert ids == sorted(ids), "Workouts should be ordered by id"
#
#
# def test_list_workouts_empty_database():
#     workouts = list_workouts()
#     assert workouts == []
#     assert isinstance(workouts, list)
#
#
# def test_find_exercise_by_name(seed_exercises):
#     exercise = find_exercise_by_name("Squats")
#
#     assert exercise is not None
#     assert exercise.name == "Squats"
#     assert isinstance(exercise, Exercise)
#
#
# def test_find_exercise_by_name_case_sensitive(seed_exercises):
#     exercise = find_exercise_by_name("squats")  # lowercase
#     assert exercise is None, "Search should be case-sensitive"
#
#
# def test_find_exercise_returns_none_for_nonexistent():
#     exercise = find_exercise_by_name("Burpees")
#     assert exercise is None
#
#
# def test_list_exercises_returns_all(seed_exercises):
#     exercises = list_exercises()
#
#     assert len(exercises) == 4
#     assert all(isinstance(e, Exercise) for e in exercises)
#
#
# def test_list_exercises_ordered_alphabetically(seed_exercises):
#     exercises = list_exercises()
#     names = [e.name for e in exercises]
#
#     expected = ["Bench Press", "Deadlift", "Pull Ups", "Squats"]
#     assert names == expected, "Exercises should be ordered alphabetically"
#
#
# def test_list_exercises_empty_database():
#     exercises = list_exercises()
#     assert exercises == []
#     assert isinstance(exercises, list)

#
# import pytest
# from wc import (
#     Exercise,
#     Workout,
#     create_tables,
#     delete_exercise,
#     delete_workout,
#     engine,
#     update_exercise,
#     update_workout,
# )
# from sqlmodel import Session
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#
#
# @pytest.fixture
# def sample_workout():
#     """Create a test workout."""
#     workout = Workout(name="Upper Body Day")
#     with Session(engine) as session:
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#     return workout
#
#
# @pytest.fixture
# def sample_exercise():
#     """Create a test exercise."""
#     exercise = Exercise(name="Bench Press")
#     with Session(engine) as session:
#         session.add(exercise)
#         session.commit()
#         session.refresh(exercise)
#     return exercise
#
#
# def test_update_workout_changes_name(sample_workout):
#     updated = update_workout(sample_workout.id, "Leg Day")
#
#     assert updated is not None
#     assert updated.id == sample_workout.id
#     assert updated.name == "Leg Day"
#
#
# def test_update_workout_persists_to_database(sample_workout):
#     update_workout(sample_workout.id, "Core Workout")
#
#     # Query database to verify
#     with Session(engine) as session:
#         workout = session.get(Workout, sample_workout.id)
#         assert workout.name == "Core Workout"
#
#
# def test_update_workout_returns_none_for_invalid_id():
#     result = update_workout(999, "New Name")
#     assert result is None
#
#
# def test_delete_workout_removes_from_database(sample_workout):
#     result = delete_workout(sample_workout.id)
#
#     assert result is True
#
#     # Verify it's gone from database
#     with Session(engine) as session:
#         workout = session.get(Workout, sample_workout.id)
#         assert workout is None
#
#
# def test_delete_workout_returns_false_for_invalid_id():
#     result = delete_workout(999)
#     assert result is False
#
#
# def test_update_exercise_changes_name(sample_exercise):
#     updated = update_exercise(sample_exercise.id, "Squats")
#
#     assert updated is not None
#     assert updated.id == sample_exercise.id
#     assert updated.name == "Squats"
#
#
# def test_update_exercise_persists_to_database(sample_exercise):
#     update_exercise(sample_exercise.id, "Deadlift")
#
#     # Query database to verify
#     with Session(engine) as session:
#         exercise = session.get(Exercise, sample_exercise.id)
#         assert exercise.name == "Deadlift"
#
#
# def test_update_exercise_returns_none_for_invalid_id():
#     result = update_exercise(999, "New Exercise")
#     assert result is None
#
#
# def test_delete_exercise_removes_from_database(sample_exercise):
#     result = delete_exercise(sample_exercise.id)
#
#     assert result is True
#
#     # Verify it's gone from database
#     with Session(engine) as session:
#         exercise = session.get(Exercise, sample_exercise.id)
#         assert exercise is None
#
#
# def test_delete_exercise_returns_false_for_invalid_id():
#     result = delete_exercise(999)
#     assert result is False
#
#
# def test_multiple_updates_on_same_workout(sample_workout):
#     update_workout(sample_workout.id, "First Update")
#     updated = update_workout(sample_workout.id, "Second Update")
#
#     assert updated.name == "Second Update"
#
#     with Session(engine) as session:
#         workout = session.get(Workout, sample_workout.id)
#         assert workout.name == "Second Update"
#
# from datetime import date
#
# import pytest
# from wc import (
#     LogEntry,
#     Workout,
#     add_log_entry,
#     create_tables,
#     engine,
#     get_log_entries,
# )
# from sqlmodel import Session
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#
#
# @pytest.fixture
# def sample_workout():
#     """Create a test workout."""
#     workout = Workout(name="Upper Body Day")
#     with Session(engine) as session:
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#     return workout
#
#
# def test_log_entry_has_foreign_key():
#     columns = {col.name: col for col in LogEntry.__table__.columns}
#     assert "workout_id" in columns
#     assert len(columns["workout_id"].foreign_keys) > 0
#
#
# def test_workout_has_log_entries_relationship():
#     workout = Workout(name="Test")
#     assert hasattr(workout, "log_entries")
#
#
# def test_log_entry_has_workout_relationship():
#     log = LogEntry(set_number=1, weight=100, reps=10)
#     assert hasattr(log, "workout")
#
#
# def test_add_log_entry_creates_entry(sample_workout):
#     log_entry = add_log_entry(
#         workout_id=sample_workout.id, set_number=1, weight=100, reps=10
#     )
#
#     assert log_entry.id is not None
#     assert log_entry.workout_id == sample_workout.id
#     assert log_entry.set_number == 1
#     assert log_entry.weight == 100
#     assert log_entry.reps == 10
#
#
# def test_add_log_entry_sets_date_default(sample_workout):
#     log_entry = add_log_entry(
#         workout_id=sample_workout.id, set_number=1, weight=100, reps=10
#     )
#
#     assert log_entry.date_recorded == date.today()
#
#
# def test_add_log_entry_raises_for_invalid_workout():
#     with pytest.raises(ValueError, match="does not exist"):
#         add_log_entry(workout_id=999, set_number=1, weight=100, reps=10)
#
#
# def test_get_log_entries_returns_entries(sample_workout):
#     add_log_entry(sample_workout.id, set_number=1, weight=100, reps=10)
#     add_log_entry(sample_workout.id, set_number=2, weight=110, reps=8)
#     add_log_entry(sample_workout.id, set_number=3, weight=120, reps=6)
#
#     entries = get_log_entries(sample_workout.id)
#
#     assert len(entries) == 3
#     assert all(isinstance(e, LogEntry) for e in entries)
#
#
# def test_get_log_entries_ordered_by_set_number(sample_workout):
#     add_log_entry(sample_workout.id, set_number=3, weight=120, reps=6)
#     add_log_entry(sample_workout.id, set_number=1, weight=100, reps=10)
#     add_log_entry(sample_workout.id, set_number=2, weight=110, reps=8)
#
#     entries = get_log_entries(sample_workout.id)
#     set_numbers = [e.set_number for e in entries]
#
#     assert set_numbers == [1, 2, 3]
#
#
# def test_get_log_entries_filters_by_workout(sample_workout):
#     # Create another workout
#     other_workout = Workout(name="Leg Day")
#     with Session(engine) as session:
#         session.add(other_workout)
#         session.commit()
#         session.refresh(other_workout)
#
#     # Add entries to both workouts
#     add_log_entry(sample_workout.id, set_number=1, weight=100, reps=10)
#     add_log_entry(other_workout.id, set_number=1, weight=200, reps=5)
#
#     entries = get_log_entries(sample_workout.id)
#
#     assert len(entries) == 1
#     assert entries[0].workout_id == sample_workout.id
#
#
# def test_get_log_entries_empty_for_no_entries(sample_workout):
#     entries = get_log_entries(sample_workout.id)
#     assert entries == []
#
#
# def test_bidirectional_relationship(sample_workout):
#     log_entry = add_log_entry(sample_workout.id, 1, 100, 10)
#
#     # Access from workout to log entries
#     with Session(engine) as session:
#         workout = session.get(Workout, sample_workout.id)
#         assert len(workout.log_entries) > 0
#
#         # Access from log entry to workout
#         log = session.get(LogEntry, log_entry.id)
#         assert log.workout is not None
#
# import pytest
#
# from wc import Document
#
#
# EOL_PUNCTUATION = ".!?"
#
# DOCS = {
#     "four-liner": (
#         Document()
#         .add_line("first")
#         .add_line("fourth")
#         .add_line("third", 1)
#         .add_line("second", 1)
#     ),
#     "tale": (
#         Document()
#         .add_line("This is the tale of a dwarf.")
#         .add_line("")
#         .add_line("A dwarf you ask?")
#         .add_line("Yes, a dwarf and not any dwarf, so you know!")
#     ),
#     "complex": (
#         Document()
#         .add_line("My second sentence.")
#         .add_line("My first sentence.")
#         .swap_lines(0, 1)
#         .add_line("Introduction", 0)
#         .add_punctuation("!", 0)
#         .add_line("")
#         .add_line("My second paragraph.")
#         .merge_lines([1, 2])
#     ),
#     "edgy": (
#         Document().add_line("").swap_lines(0, 0).merge_lines([0]).add_punctuation(".", 0)
#     ),
#     "full-case": (
#         Document()
#         .add_line("1")  # 1
#         .add_line("2", 0)  # 2\n1
#         .add_line("3", 1)  # 2\n3\n1
#         .swap_lines(0, 1)  # 3\n2\n1
#         .swap_lines(1, 2)  # 3\n1\n2
#         .swap_lines(2, 1)  # 3\n2\n1
#         .merge_lines([0, 2])  # 3 1\n2
#         .merge_lines([0, 1])  # 3 1 2
#     ),
#     "punctuation": (
#         Document()
#         .add_line("")
#         .add_punctuation(".", 0)
#         .add_punctuation("!", 0)
#         .add_punctuation("?", 0)
#         .add_line(".")
#         .add_punctuation("?", 1)  # ?\n?
#     ),
# }
#
#
# @pytest.fixture()
# def doc(request):
#     """Factory method for test documents"""
#     return DOCS.get(request.param, Document())
#
#
# @pytest.mark.parametrize(
#     "doc, expected",
#     [
#         ("complex", Document),
#     ],
#     indirect=["doc"],
# )
# def test_correct_return_type(doc, expected):
#     assert isinstance(doc, expected)
#
#
# @pytest.mark.parametrize(
#     "doc, expected",
#     [
#         ("tale", 4),
#         ("complex", 4),
#         ("four-liner", 4),
#         ("edgy", 1),
#         ("full-case", 1),
#         ("punctuation", 2),
#     ],
#     indirect=["doc"],
# )
# def test_len_implementation(doc, expected):
#     assert len(doc) == expected
#
#
# @pytest.mark.parametrize(
#     "doc, expected",
#     [
#         ("tale", 21),
#         ("complex", 10),
#         ("four-liner", 4),
#         ("edgy", 0),
#         ("full-case", 3),
#         ("punctuation", 0),
#     ],
#     indirect=["doc"],
# )
# def test_word_count_implementation(doc, expected):
#     assert doc.word_count() == expected
#
#
# @pytest.mark.parametrize(
#     "doc, expected",
#     [
#         ("four-liner", "first\nsecond\nthird\nfourth"),
#         (
#             "tale",
#             "This is the tale of a dwarf.\n\nA dwarf you ask?\nYes, a dwarf and not any dwarf, so you know!",
#         ),
#         (
#             "complex",
#             "Introduction!\nMy first sentence. My second sentence.\n\nMy second paragraph.",
#         ),
#         ("edgy", "."),
#         ("full-case", "3 1 2"),
#         ("punctuation", "?\n?"),
#     ],
#     indirect=["doc"],
# )
# def test_correct_chaining(doc, expected):
#     assert str(doc) == expected
#
#
# @pytest.mark.parametrize(
#     "doc, expected",
#     [
#         (
#             "tale",
#             sorted(
#                 [
#                     "this",
#                     "is",
#                     "the",
#                     "tale",
#                     "of",
#                     "a",
#                     "dwarf",
#                     "you",
#                     "ask",
#                     "yes",
#                     "and",
#                     "not",
#                     "any",
#                     "so",
#                     "know",
#                 ]
#             ),
#         ),
#         (
#             "complex",
#             sorted(["my", "first", "second", "sentence", "introduction", "paragraph"]),
#         ),
#         ("edgy", []),
#         ("full-case", ["1", "2", "3"]),
#         ("punctuation", []),
#     ],
#     indirect=["doc"],
# )
# def test_words_property(doc, expected):
#     assert doc.words == expected
#
#
# import pytest
#
# from wc import score_objects
#
#
# @pytest.mark.parametrize("arg, expected", [
#     pytest.param(['none', '1', 'nonsense'], 0, id="nothing_matches"),
#     pytest.param(['random'], 3, id="one_module"),
#     pytest.param(['raise', 'random'], 5, id="one_keyword_one_module"),
#     pytest.param(['any', 'all', 'max'], 3, id="three_builtins"),
#     pytest.param(['and', 'if', 'is'], 6, id="three_keywords"),
#     pytest.param(['builtins', 'numbers', 'os'], 9, id="three_modules"),
#     pytest.param(['zip', 'itertools'], 4, id="one_builtin_one_module"),
#     pytest.param(['pytest', 'os'], 6, id="external_and_stdlib"),
#     pytest.param(['re', 'pathlib'], 6, id="two_modules"),
#     pytest.param(['objects'], 3, id="import_self"),
#     pytest.param(['sys', 'global'], 5, id="one_module_one_keyword"),
#     pytest.param(['json', 'dict', 're'], 7, id="two_modules_one_builtin"),
#     pytest.param(['hashlib', 'base64', 'nonlocal'], 8, id="two_modules_one_keyword"),
#     pytest.param(['global', '4', 'sys.exit'], 2, id="one_keyword_and_nomatches"),
#     pytest.param(['None', 'False', 'True'], 9, id="three_keywords_and_builtins"),
# ])
# def test_score_objects(arg, expected):
#     assert score_objects(arg) == expected
#
# import pytest
#
# from wc import Domain, DomainException
#
#
# def test_create_domain_from_name():
#     domain = Domain("google.com")
#     assert str(domain) == "google.com"
#     domain = Domain("nu.nl")
#     assert str(domain) == "nu.nl"
#
#
# def test_invalid_domain():
#     with pytest.raises(DomainException):
#         Domain("nu.nlll")
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ("https://pybit.es", "pybit.es"),
#     ("http://pybit.es", "pybit.es"),
#     ("https://pybit.es/get-python-source.html", "pybit.es"),
#     ("https://nu.nl", "nu.nl"),
#     ("https://python.org/", "python.org"),
#     ("https://stackoverflow.com/a/14836456", "stackoverflow.com"),
# ])
# def test_create_domain_from_url(arg, expected):
#     domain = Domain.parse_url(arg)
#     assert type(domain) == Domain
#     assert str(domain) == expected
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ("bob@pybit.es", "pybit.es"),
#     ("bob@gmail.com", "gmail.com"),
#     ("tim@example.net", "example.net"),
#     ("sara@hotmail.co.uk", "hotmail.co.uk"),
# ])
# def test_create_domain_from_email(arg, expected):
#     domain = Domain.parse_email(arg)
#     assert type(domain) == Domain
#     assert str(domain) == expected
#

#
# import pytest
#
# from wc import Domain, DomainException
#
#
# def test_create_domain_from_name():
#     domain = Domain("google.com")
#     assert str(domain) == "google.com"
#     domain = Domain("nu.nl")
#     assert str(domain) == "nu.nl"
#
#
# def test_invalid_domain():
#     with pytest.raises(DomainException):
#         Domain("nu.nlll")
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ("https://pybit.es", "pybit.es"),
#     ("http://pybit.es", "pybit.es"),
#     ("https://pybit.es/get-python-source.html", "pybit.es"),
#     ("https://nu.nl", "nu.nl"),
#     ("https://python.org/", "python.org"),
#     ("https://stackoverflow.com/a/14836456", "stackoverflow.com"),
# ])
# def test_create_domain_from_url(arg, expected):
#     domain = Domain.parse_url(arg)
#     assert type(domain) == Domain
#     assert str(domain) == expected
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ("bob@pybit.es", "pybit.es"),
#     ("bob@gmail.com", "gmail.com"),
#     ("tim@example.net", "example.net"),
#     ("sara@hotmail.co.uk", "hotmail.co.uk"),
# ])
# def test_create_domain_from_email(arg, expected):
#     domain = Domain.parse_email(arg)
#     assert type(domain) == Domain
#     assert str(domain) == expected
#
# import logging
#
# import pytest
#
# from wc import sum_even_numbers
#
#
# def test_sum_numbers_function_works(caplog):
#     assert sum_even_numbers([2, 9, 4, 11, 6]) == 12
#
#
# def test_sum_numbers_logging(caplog):
#     caplog.set_level(logging.INFO, logger="app")
#     sum_even_numbers(list(range(1, 11)))
#     assert len(caplog.records) == 1
#     record = caplog.records[0]
#     assert record.module == 'logger'
#     assert record.name == 'app'
#     assert record.levelname == 'INFO'
#     expected = 'Input: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] -> output: 30'
#     assert record.message == expected
#
#
# def test_sum_numbers_throws_exception(caplog):
#     caplog.set_level(logging.INFO, logger="app")
#     with pytest.raises(TypeError):
#         sum_even_numbers([1, 'a', 2, 3])
#     assert len(caplog.records) == 1
#     record = caplog.records[0]
#     assert record.levelname == 'ERROR'
#     expected = "Bad inputs: [1, 'a', 2, 3]"
#     assert record.message == expected
#     assert record.exc_text.startswith('Traceback')
#     assert record.exc_text.endswith(
#         ('TypeError: not all arguments converted during '
#          'string formatting'))
#
# from datetime import date
#
# import pytest
#
# from wc import rent_or_stream, MovieRented
#
#
# @pytest.mark.parametrize("arg, expected", [
#    ([MovieRented('Mad Max Fury Road', 4, date(2020, 12, 1))],
#     {"2020-12": "rent"}),
#    ([MovieRented('Mad Max Fury Road', 4, date(2020, 12, 17)),
#      MovieRented('Die Hard', 4, date(2020, 12, 3)),
#      MovieRented('Wonder Woman', 4, date(2020, 12, 28))],
#     {"2020-12": "rent"}),
#    ([MovieRented('Tenet', 20, date(2020, 12, 1))],
#     {"2020-12": "stream"}),
#    ([MovieRented('Breach', 7, date(2020, 11, 17)),
#      MovieRented('Die Hard', 4, date(2020, 11, 3)),
#      MovieRented('Tenet', 20, date(2020, 12, 28))],
#     {"2020-11": "rent", "2020-12": 'stream'}),
#    ([MovieRented('Spider-Man', 12, date(2020, 12, 28)),
#      MovieRented('Sonic', 10, date(2020, 11, 4)),
#      MovieRented('Die Hard', 3, date(2020, 11, 3))],
#     {"2020-11": "stream", "2020-12": 'rent'}),
# ])
# def test_rent_or_stream(arg, expected):
#     assert rent_or_stream(arg) == expected
#
# import dataclasses
# import enum
# import operator
#
# import pytest
#
# from wc import BiteLevel, create_bites
#
# NUMBERS = [101, 1, 97, 2]
# TITLES = 'f-string,sum numbers,scrape holidays,regex fun'.split(',')
#
#
# @pytest.fixture(scope="module")
# def some_bites():
#     return list(create_bites(NUMBERS, TITLES,
#                              BiteLevel.__members__.values()))
#
#
# def test_bite_level_type():
#     assert type(BiteLevel) is enum.EnumMeta
#
#
# @pytest.mark.parametrize(
#     "level, score",
#     zip(BiteLevel.__members__.keys(), range(1, 5))
# )
# def test_bite_level_values(level, score):
#     assert getattr(BiteLevel, level) == score
#
#
# def test_create_bites_return_objects(some_bites):
#     assert all(dataclasses.is_dataclass(bite) for bite in some_bites)
#
#
# def test_create_bites_content(some_bites):
#     assert [b.number for b in some_bites] == NUMBERS
#     assert [b.title for b in some_bites] == TITLES
#     assert [b.level for b in some_bites] == list(BiteLevel.__members__.values())
#
#
# def test_create_bites_can_be_sorted(some_bites):
#     first, *_, last = sorted(some_bites)
#     assert first.number == 1
#     assert last.number == 101
#     first, *_, last = sorted(some_bites, key=operator.attrgetter('level'),
#                              reverse=True)
#     assert first.level == BiteLevel.ADVANCED
#     assert last.level == BiteLevel.INTRO
#
# from wc import calc_sums, VALUES
#
#
# EXPECTED = (
#     ("0.1", "0.2", "0.30"),
#     ("0.2", "0.3", "0.50"),
#     ("0.3", "0.005", "0.31"),
#     ("0.005", "0.005", "0.01"),
#     ("0.005", "2.67", "2.68"),
# )
#
#
# def test_calc_sums():
#     i = 0
#     for i, line in enumerate(calc_sums(VALUES)):
#         n1, n2, sum_ = EXPECTED[i]
#         assert (
#             line == f"The sum of {n1} and {n2}, rounded to two decimal places, is {sum_}."
#         )
#
#     # Confirm all output was generated
#     assert i == len(EXPECTED) - 1, "Not all output was generated!"
#
# import pytest
# import ast
#
# from wc import AstPrinter
#
# CODE_ONE_LINE = """
# one_plus_two = 1+2
# """
#
# CODE_ONE_LINE_AST = """
# Module()
#    .type_ignores: []
#    .body:
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'one_plus_two'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Constant()
#                      .kind: None
#                      .value: 1
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .kind: None
#                      .value: 2
# """
#
# CODE_ONE_LINE_AST_NO_EMPTY = """
# Module()
#    .body:
#       Assign()
#          .targets:
#             Name()
#                .id: 'one_plus_two'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Constant()
#                      .value: 1
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .value: 2
# """
#
# CODE_TWO_LINES = """
# one_plus_two = 1+2
# one_plus_two+10
# """
#
# CODE_TWO_LINES_AST = """
# Module()
#    .type_ignores: []
#    .body:
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'one_plus_two'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Constant()
#                      .kind: None
#                      .value: 1
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .kind: None
#                      .value: 2
#       Expr()
#          .value:
#             BinOp()
#                .left:
#                   Name()
#                      .id: 'one_plus_two'
#                      .ctx:
#                         Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .kind: None
#                      .value: 10
# """
#
# CODE_TWO_LINES_AST_NO_EMPTY = """
# Module()
#    .body:
#       Assign()
#          .targets:
#             Name()
#                .id: 'one_plus_two'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Constant()
#                      .value: 1
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .value: 2
#       Expr()
#          .value:
#             BinOp()
#                .left:
#                   Name()
#                      .id: 'one_plus_two'
#                      .ctx:
#                         Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .value: 10
# """
#
# CODE_MULTI_LINE = """
# a = 0
# print(a)
#
# a = a+2
# print(a)
#
# b = [1,2,3,4,5]
# print(len(b))
# """
#
# CODE_MULTI_LINE_AST = """
# Module()
#    .type_ignores: []
#    .body:
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'a'
#                .ctx:
#                   Store()
#          .value:
#             Constant()
#                .kind: None
#                .value: 0
#       Expr()
#          .value:
#             Call()
#                .keywords: []
#                .args:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'a'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .kind: None
#                      .value: 2
#       Expr()
#          .value:
#             Call()
#                .keywords: []
#                .args:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'b'
#                .ctx:
#                   Store()
#          .value:
#             List()
#                .ctx:
#                   Load()
#                .elts:
#                   Constant()
#                      .kind: None
#                      .value: 1
#                   Constant()
#                      .kind: None
#                      .value: 2
#                   Constant()
#                      .kind: None
#                      .value: 3
#                   Constant()
#                      .kind: None
#                      .value: 4
#                   Constant()
#                      .kind: None
#                      .value: 5
#       Expr()
#          .value:
#             Call()
#                .keywords: []
#                .args:
#                   Call()
#                      .keywords: []
#                      .args:
#                         Name()
#                            .id: 'b'
#                            .ctx:
#                               Load()
#                      .func:
#                         Name()
#                            .id: 'len'
#                            .ctx:
#                               Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
# """
#
# CODE_MULTI_LINE_AST_NO_EMPTY = """
# Module()
#    .body:
#       Assign()
#          .targets:
#             Name()
#                .id: 'a'
#                .ctx:
#                   Store()
#          .value:
#             Constant()
#                .value: 0
#       Expr()
#          .value:
#             Call()
#                .args:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .targets:
#             Name()
#                .id: 'a'
#                .ctx:
#                   Store()
#          .value:
#             BinOp()
#                .left:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .value: 2
#       Expr()
#          .value:
#             Call()
#                .args:
#                   Name()
#                      .id: 'a'
#                      .ctx:
#                         Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .targets:
#             Name()
#                .id: 'b'
#                .ctx:
#                   Store()
#          .value:
#             List()
#                .ctx:
#                   Load()
#                .elts:
#                   Constant()
#                      .value: 1
#                   Constant()
#                      .value: 2
#                   Constant()
#                      .value: 3
#                   Constant()
#                      .value: 4
#                   Constant()
#                      .value: 5
#       Expr()
#          .value:
#             Call()
#                .args:
#                   Call()
#                      .args:
#                         Name()
#                            .id: 'b'
#                            .ctx:
#                               Load()
#                      .func:
#                         Name()
#                            .id: 'len'
#                            .ctx:
#                               Load()
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
# """
#
# CODE_COMPLEX = """
# import pandas as pd
# import numpy as np
# from argparse import ArgumentParser
#
# print("this is a test")
#
# parser = ArgumentParser()
# len("12345")
#
# df_tmp = pd.DataFrame(range(10), column=['x'])
# df_tmp.loc[:, 'y'] = df_tmp[x] + 1
#
# np.random.random()
# """
#
# CODE_COMPLEX_AST = """
# Module()
#    .type_ignores: []
#    .body:
#       Import()
#          .names:
#             alias()
#                .asname: 'pd'
#                .name: 'pandas'
#       Import()
#          .names:
#             alias()
#                .asname: 'np'
#                .name: 'numpy'
#       ImportFrom()
#          .level: 0
#          .module: 'argparse'
#          .names:
#             alias()
#                .asname: None
#                .name: 'ArgumentParser'
#       Expr()
#          .value:
#             Call()
#                .keywords: []
#                .args:
#                   Constant()
#                      .kind: None
#                      .value: 'this is a test'
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'parser'
#                .ctx:
#                   Store()
#          .value:
#             Call()
#                .args: []
#                .keywords: []
#                .func:
#                   Name()
#                      .id: 'ArgumentParser'
#                      .ctx:
#                         Load()
#       Expr()
#          .value:
#             Call()
#                .keywords: []
#                .args:
#                   Constant()
#                      .kind: None
#                      .value: '12345'
#                .func:
#                   Name()
#                      .id: 'len'
#                      .ctx:
#                         Load()
#       Assign()
#          .type_comment: None
#          .targets:
#             Name()
#                .id: 'df_tmp'
#                .ctx:
#                   Store()
#          .value:
#             Call()
#                .args:
#                   Call()
#                      .keywords: []
#                      .args:
#                         Constant()
#                            .kind: None
#                            .value: 10
#                      .func:
#                         Name()
#                            .id: 'range'
#                            .ctx:
#                               Load()
#                .func:
#                   Attribute()
#                      .attr: 'DataFrame'
#                      .ctx:
#                         Load()
#                      .value:
#                         Name()
#                            .id: 'pd'
#                            .ctx:
#                               Load()
#                .keywords:
#                   keyword()
#                      .arg: 'column'
#                      .value:
#                         List()
#                            .ctx:
#                               Load()
#                            .elts:
#                               Constant()
#                                  .kind: None
#                                  .value: 'x'
#       Assign()
#          .type_comment: None
#          .targets:
#             Subscript()
#                .ctx:
#                   Store()
#                .slice:
#                   Tuple()
#                      .ctx:
#                         Load()
#                      .elts:
#                         Slice()
#                            .lower: None
#                            .step: None
#                            .upper: None
#                         Constant()
#                            .kind: None
#                            .value: 'y'
#                .value:
#                   Attribute()
#                      .attr: 'loc'
#                      .ctx:
#                         Load()
#                      .value:
#                         Name()
#                            .id: 'df_tmp'
#                            .ctx:
#                               Load()
#          .value:
#             BinOp()
#                .left:
#                   Subscript()
#                      .ctx:
#                         Load()
#                      .slice:
#                         Name()
#                            .id: 'x'
#                            .ctx:
#                               Load()
#                      .value:
#                         Name()
#                            .id: 'df_tmp'
#                            .ctx:
#                               Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .kind: None
#                      .value: 1
#       Expr()
#          .value:
#             Call()
#                .args: []
#                .keywords: []
#                .func:
#                   Attribute()
#                      .attr: 'random'
#                      .ctx:
#                         Load()
#                      .value:
#                         Attribute()
#                            .attr: 'random'
#                            .ctx:
#                               Load()
#                            .value:
#                               Name()
#                                  .id: 'np'
#                                  .ctx:
#                                     Load()
# """
#
# CODE_COMPLEX_AST_NO_EMPTY = """
# Module()
#    .body:
#       Import()
#          .names:
#             alias()
#                .asname: 'pd'
#                .name: 'pandas'
#       Import()
#          .names:
#             alias()
#                .asname: 'np'
#                .name: 'numpy'
#       ImportFrom()
#          .level: 0
#          .module: 'argparse'
#          .names:
#             alias()
#                .name: 'ArgumentParser'
#       Expr()
#          .value:
#             Call()
#                .args:
#                   Constant()
#                      .value: 'this is a test'
#                .func:
#                   Name()
#                      .id: 'print'
#                      .ctx:
#                         Load()
#       Assign()
#          .targets:
#             Name()
#                .id: 'parser'
#                .ctx:
#                   Store()
#          .value:
#             Call()
#                .func:
#                   Name()
#                      .id: 'ArgumentParser'
#                      .ctx:
#                         Load()
#       Expr()
#          .value:
#             Call()
#                .args:
#                   Constant()
#                      .value: '12345'
#                .func:
#                   Name()
#                      .id: 'len'
#                      .ctx:
#                         Load()
#       Assign()
#          .targets:
#             Name()
#                .id: 'df_tmp'
#                .ctx:
#                   Store()
#          .value:
#             Call()
#                .args:
#                   Call()
#                      .args:
#                         Constant()
#                            .value: 10
#                      .func:
#                         Name()
#                            .id: 'range'
#                            .ctx:
#                               Load()
#                .func:
#                   Attribute()
#                      .attr: 'DataFrame'
#                      .ctx:
#                         Load()
#                      .value:
#                         Name()
#                            .id: 'pd'
#                            .ctx:
#                               Load()
#                .keywords:
#                   keyword()
#                      .arg: 'column'
#                      .value:
#                         List()
#                            .ctx:
#                               Load()
#                            .elts:
#                               Constant()
#                                  .value: 'x'
#       Assign()
#          .targets:
#             Subscript()
#                .ctx:
#                   Store()
#                .slice:
#                   Tuple()
#                      .ctx:
#                         Load()
#                      .elts:
#                         Slice()
#                         Constant()
#                            .value: 'y'
#                .value:
#                   Attribute()
#                      .attr: 'loc'
#                      .ctx:
#                         Load()
#                      .value:
#                         Name()
#                            .id: 'df_tmp'
#                            .ctx:
#                               Load()
#          .value:
#             BinOp()
#                .left:
#                   Subscript()
#                      .ctx:
#                         Load()
#                      .slice:
#                         Name()
#                            .id: 'x'
#                            .ctx:
#                               Load()
#                      .value:
#                         Name()
#                            .id: 'df_tmp'
#                            .ctx:
#                               Load()
#                .op:
#                   Add()
#                .right:
#                   Constant()
#                      .value: 1
#       Expr()
#          .value:
#             Call()
#                .func:
#                   Attribute()
#                      .attr: 'random'
#                      .ctx:
#                         Load()
#                      .value:
#                         Attribute()
#                            .attr: 'random'
#                            .ctx:
#                               Load()
#                            .value:
#                               Name()
#                                  .id: 'np'
#                                  .ctx:
#                                     Load()
# """
#
#
# @pytest.mark.parametrize(
#     "input_code, expected_ast",
#     [
#         (CODE_ONE_LINE, CODE_ONE_LINE_AST),
#         (CODE_TWO_LINES, CODE_TWO_LINES_AST),
#         (CODE_MULTI_LINE, CODE_MULTI_LINE_AST),
#         (CODE_COMPLEX, CODE_COMPLEX_AST),
#     ],
# )
# def test_astprinter(capsys, input_code, expected_ast):
#     tree = ast.parse(input_code)
#     vst = AstPrinter(show_empty=True)
#     vst.visit(tree)
#     captured = capsys.readouterr()
#
#     # applying .strip() on both captured and expected output
#     # to remove empty lines at the beginning and end
#     assert captured.out.strip() == expected_ast.strip()
#
#
# @pytest.mark.parametrize(
#     "input_code, expected_ast",
#     [
#         (CODE_ONE_LINE, CODE_ONE_LINE_AST_NO_EMPTY),
#         (CODE_TWO_LINES, CODE_TWO_LINES_AST_NO_EMPTY),
#         (CODE_MULTI_LINE, CODE_MULTI_LINE_AST_NO_EMPTY),
#         (CODE_COMPLEX, CODE_COMPLEX_AST_NO_EMPTY),
#     ],
# )
# def test_astprinter_no_empty(capsys, input_code, expected_ast):
#     tree = ast.parse(input_code)
#     vst = AstPrinter(show_empty=False)
#     vst.visit(tree)
#     captured = capsys.readouterr()
#
#     # applying .strip() on both captured and expected output
#     # to remove empty lines at the beginning and end
#     assert captured.out.strip() == expected_ast.strip()
# import pytest
#
# from wc import search_apartment
#
#
# @pytest.mark.parametrize(
#     "buildings, direction, expected",
#     [
#         ([1, 1, 1, 1, 1], "W", [0]),
#         ([2, 1, 1, 1, 1], "E", [0, 4]),
#         ([3, 5, 4, 3, 3, 1], "W", [0, 1]),
#         ([3, 5, 4, 3, 3, 1], "E", [1, 2, 4, 5]),
#         ([3, 5, 4, 4, 7, 1, 3, 2], "W", [0, 1, 4]),
#         ([3, 5, 4, 4, 7, 1, 3, 2], "E", [4, 6, 7]),
#         ([1, 5, 4, 4, 5, 6, 6, 1], "W", [0, 1, 5]),
#         ([1, 5, 4, 4, 5, 6, 6, 1], "E", [6, 7]),
#         ([7, 5, 4, 4, 5, 6, 6, 5, 8], "W", [0, 8]),
#         ([7, 5, 4, 4, 5, 6, 6, 5, 8], "E", [8]),
#         ([1, 2, 3, 3, 4, 4, 4, 5], "W", [0, 1, 2, 4, 7]),
#         ([1, 2, 3, 3, 4, 4, 4, 5], "E", [7]),
#     ],
# )
# def test_search_apartment(buildings, direction, expected):
#     assert search_apartment(buildings, direction) == expected
#
# import time
# from multiprocessing import Process
# from hashlib import sha256
# from secrets import token_bytes
# from socket import socket, AF_INET, SOCK_STREAM, SHUT_RDWR
#
# import pytest
#
# from wc import socket_client
#
# SERVER_MESSAGE_LENGTH = 500
# SERVER_SOCKET_TIMEOUT = 1
# PROCESS_SLEEP_TIME = 0.1
#
#
# def do_server_operation(socket_for_incoming_connection):
#     data = token_bytes(SERVER_MESSAGE_LENGTH)
#     socket_for_incoming_connection.sendall(data)
#     expected_response = sha256(data).digest()
#
#     response = socket_for_incoming_connection.recv(32)
#
#     assert expected_response == response, "Incorrect response."
#
#
# def start_client(address):
#     # To give server time to start before client.
#     time.sleep(PROCESS_SLEEP_TIME)
#     socket_client(address, SERVER_MESSAGE_LENGTH)
#
#
# @pytest.fixture
# def server_socket():
#     with socket(AF_INET, SOCK_STREAM) as server_socket:
#
#         for port in range(49_152, 65_535):
#             server_address = ("localhost", port)
#             try:
#                 server_socket.bind(server_address)
#                 break
#             except OSError:
#                 # Port is already in use.
#                 continue
#         else:
#             raise Exception("Unable to assign port to the server. Test setup problem.")
#
#         server_socket.settimeout(SERVER_SOCKET_TIMEOUT)
#         server_socket.listen()
#
#         yield server_socket
#
#
# @pytest.fixture
# def connected_client(server_socket):
#     client_process = Process(target=start_client, args=(server_socket.getsockname(),))
#     client_process.start()
#
#     socket_for_incoming_connection, client_address = server_socket.accept()
#     socket_for_incoming_connection.settimeout(SERVER_SOCKET_TIMEOUT)
#
#     yield socket_for_incoming_connection, client_process
#
#     client_process.kill()
#
#
# def test_client_waiting_for_server(connected_client):
#     """Client does not close right away if server has short delay."""
#     socket_for_incoming_connection, client_process = connected_client
#     time.sleep(PROCESS_SLEEP_TIME)
#     assert client_process.exitcode is None, "Client does not wait for server and exited already."
#
#
# def test_server_closed_connection_client_exited(connected_client):
#     """Closing server before sending payload."""
#     socket_for_incoming_connection, client_process = connected_client
#
#     socket_for_incoming_connection.shutdown(SHUT_RDWR)
#     socket_for_incoming_connection.close()
#     time.sleep(PROCESS_SLEEP_TIME)
#
#     assert client_process.exitcode is not None, "Client is still running even after server sent b"" closing message."
#
#
# def test_server_closed_connection_client_exited_correctly(connected_client):
#     """Closing server after sending payload, but not waiting for response."""
#     socket_for_incoming_connection, client_process = connected_client
#     data = token_bytes(SERVER_MESSAGE_LENGTH)
#     socket_for_incoming_connection.sendall(data)
#
#     socket_for_incoming_connection.shutdown(SHUT_RDWR)
#     socket_for_incoming_connection.close()
#     time.sleep(PROCESS_SLEEP_TIME)
#
#     assert client_process.exitcode == 0, "Client exitcode indicates error."
#
#
# def test_client_at_least_responded(connected_client, server_socket):
#     """Client is at least capable of responding."""
#     socket_for_incoming_connection, client_process = connected_client
#
#     socket_for_incoming_connection.sendall(token_bytes(SERVER_MESSAGE_LENGTH))
#     response = socket_for_incoming_connection.recv(32)
#
#     assert response, "No response from client."
#
#
# def test_client_responded_with_correct_hash(connected_client, server_socket):
#     """Client correctly responds."""
#     socket_for_incoming_connection, client_process = connected_client
#     do_server_operation(socket_for_incoming_connection)
#
#
# def test_client_server_conversation(connected_client, server_socket):
#     """Client can operate for several iterations."""
#     socket_for_incoming_connection, client_process = connected_client
#
#     for _ in range(5):
#         do_server_operation(socket_for_incoming_connection)
# import asyncio
# from inspect import iscoroutinefunction
# from multiprocessing import Process
# from asyncio import sleep
# from time import sleep as blocking_sleep, time
# from random import sample
#
# from aiohttp import web
# import pytest
#
# from wc import get_results_from_urls
#
# MAX_SLUG = 99
# RESPONSE_DELAY_S = 0.1
# ADDRESS = "http://localhost"
#
#
# @pytest.fixture(scope="module")
# def response_map():
#     return {key: random_value for key, random_value in enumerate(sample(range(1000), MAX_SLUG + 1))}
#
#
# def async_http_test_server(port, response_map):
#     async def handle(request):
#         try:
#             slug = int(request.match_info.get('slug'))
#         except ValueError:
#             return web.HTTPNotFound()
#
#         if 0 <= slug <= MAX_SLUG:
#             await sleep(RESPONSE_DELAY_S)
#             return web.Response(text=str(response_map[slug]))
#
#         return web.HTTPNotFound()
#
#     app = web.Application()
#     app.add_routes([web.get('/{slug}', handle), ])
#     web.run_app(app, host="localhost", port=port)
#
#
# @pytest.fixture(scope="module")
# def servers_port(response_map):
#     for port in range(49_152, 65_535):
#         server_process = Process(target=async_http_test_server, args=(port, response_map))
#         server_process.start()
#         blocking_sleep(1)  # See if server starts up on requested port.
#         if server_process.exitcode is None:
#             break
#     else:
#         raise Exception("Test setup error. Could not start test server.")
#
#     yield port
#
#     server_process.kill()
#
#
# def test_if_async_function():
#     assert iscoroutinefunction(get_results_from_urls), "In this exercise http_client has to be coroutine function!"
#
#
# def test_simple_responses_unordered(response_map, servers_port):
#     """At least correct responses. Order not relevant."""
#     slug_list = [0, 10, 99]
#     responses = asyncio.run(get_results_from_urls(ADDRESS, servers_port, slug_list))
#     for slug, response in zip(slug_list, responses):
#         if slug in response_map:
#             assert (200, response_map[slug]) in responses
#         else:
#             assert (404, 0) in responses
#
#
# def test_simple_responses_ordered(response_map, servers_port):
#     """Correct responses in correct order."""
#     slug_list = [0, 10, 99]
#     responses = asyncio.run(get_results_from_urls(ADDRESS, servers_port, slug_list))
#     compare_responses(responses, slug_list, response_map)
#
#
# def test_out_of_range_responses(response_map, servers_port):
#     """Properly handles 404 responses."""
#     slug_list = [-1, 100]
#     responses = asyncio.run(get_results_from_urls(ADDRESS, servers_port, slug_list))
#     compare_responses(responses, slug_list, response_map)
#
#
# def test_time_for_all_responses(response_map, servers_port):
#     """Demonstrates full potential of asynchronous requests."""
#     slug_list = list(range(MAX_SLUG + 1))
#     start_time = time()
#     responses = asyncio.run(get_results_from_urls(ADDRESS, servers_port, slug_list))
#     duration = time() - start_time
#     compare_responses(responses, slug_list, response_map)
#     assert duration < 5 * RESPONSE_DELAY_S
#
#
# def compare_responses(responses, slug_list, response_map):
#     assert len(responses) == len(slug_list)
#
#     for slug, response in zip(slug_list, responses):
#         if slug in response_map:
#             assert response.status_code == 200
#             assert response.content == response_map[slug]
#         else:
#             assert response.status_code == 404
#             assert response.content == 0
#
# import pytest
# from fastapi.testclient import TestClient
#
# from wc import Food, app, foods
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture
# def food():
#     food = Food(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.3,
#         fibre_grams=1,
#     )
#     return food
#
#
# @pytest.fixture
# def food_payload():
#     return dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.3,
#         fibre_grams=1,
#     )
#
#
# @pytest.fixture
# def second_food_payload():
#     return dict(
#         id=2,
#         name="oatmeal",
#         serving_size="100 grams",
#         kcal_per_serving=336,
#         protein_grams=13.2,
#         fibre_grams=10.1,
#     )
#
#
# def test_get_is_not_allowed(client):
#     resp = client.get("/")
#     assert resp.status_code == 405
#
#
# def test_create_food(client, food_payload, food):
#     resp = client.post("/", json=food_payload)
#     assert resp.status_code == 201
#     assert resp.json() == dict(food)
#     assert foods == {1: food}
#
#
# def test_create_two_foods(client, food_payload, second_food_payload):
#     for pl in (food_payload, second_food_payload):
#         resp = client.post("/", json=pl)
#         assert resp.status_code == 201
#     assert len(foods) == 2
#     names = [food.name for food in foods.values()]
#     assert names == ["egg", "oatmeal"]
#     total_calories = sum(food.kcal_per_serving for food in foods.values())
#     assert total_calories == 414
#
#
# def test_create_food_default_fibre(client, food_payload):
#     del food_payload["fibre_grams"]
#     resp = client.post("/", json=food_payload)
#     assert resp.status_code == 201
#     assert foods[1].fibre_grams == 0
#
#
# def test_create_food_wrong_food_payload(client, food_payload):
#     del food_payload["kcal_per_serving"]
#     resp = client.post("/", json=food_payload)
#     assert resp.status_code == 422
#     details = resp.json()["detail"][0]
#     assert details["msg"] == 'Field required'
#     assert details["type"] == 'missing'
# import pytest
# from fastapi.testclient import TestClient
#
# from wc import app
#
# EXPECTED_FOOD1 = {
#     "id": 1,
#     "name": "egg",
#     "serving_size": "piece",
#     "kcal_per_serving": 78,
#     "protein_grams": 6.2,
#     "fibre_grams": 0,
# }
# EXPECTED_FOOD2 = {
#     "id": 2,
#     "name": "oatmeal",
#     "serving_size": "100 grams",
#     "kcal_per_serving": 336,
#     "protein_grams": 13.2,
#     "fibre_grams": 10.1,
# }
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture(autouse=True)
# def create_foods(client):
#     """
#     Payload for two food objects, "autouse" runs this
#     automatically before the tests.
#     """
#     food1_payload = dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.2,
#         fibre_grams=0,
#     )
#     food2_payload = dict(
#         id=2,
#         name="oatmeal",
#         serving_size="100 grams",
#         kcal_per_serving=336,
#         protein_grams=13.2,
#         fibre_grams=10.1,
#     )
#     for payload in (food1_payload, food2_payload):
#         client.post("/", json=payload)
#
#
# def test_get_all_foods(client):
#     resp = client.get("/")
#     assert resp.status_code == 200
#     expected = [EXPECTED_FOOD1, EXPECTED_FOOD2]
#     assert resp.json() == expected
#
#
# def test_get_first_food(client):
#     resp = client.get("/1")
#     assert resp.status_code == 200
#     assert resp.json() == EXPECTED_FOOD1
#
#
# def test_get_second_food(client):
#     resp = client.get("/2")
#     assert resp.status_code == 200
#     assert resp.json() == EXPECTED_FOOD2
#
#
# def test_get_single_non_existing_food(client):
#     # oops! We'll add exception handling in a later Bite
#     with pytest.raises(KeyError):
#         client.get("/3")
#
# import difflib
#
# import pytest
# from fastapi import HTTPException
# from fastapi.testclient import TestClient
#
# from wc import app
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture(autouse=True)
# def create_foods(client):
#     """
#     Payload for two food objects, "autouse" runs this
#     automatically before the tests.
#     """
#     food1_payload = dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.2,
#         fibre_grams=0,
#     )
#     food2_payload = dict(
#         id=2,
#         name="oatmeal",
#         serving_size="100 grams",
#         kcal_per_serving=336,
#         protein_grams=13.2,
#         fibre_grams=10.1,
#     )
#     for payload in (food1_payload, food2_payload):
#         client.post("/", json=payload)
#
#
# def test_update_food(client):
#     orig_egg = client.get("/1").json()
#     resp = client.get("/2")
#     orig_food = resp.json()
#     food = orig_food.copy()
#     food["kcal_per_serving"] = 350
#     client.put("/2", json=food)
#     resp = client.get("/2")
#     updated_food = resp.json()
#     diff = set(updated_food.values()) - set(orig_food.values())
#     assert diff == {350}
#     # the other item is not updated
#     egg = client.get("/1").json()
#     assert orig_egg == egg
#
#
# def test_update_nonexisting_food_returns_404(client):
#     resp = client.get("/2")
#     payload = resp.json()
#     resp = client.put("/3", json=payload)
#     assert resp.status_code == 404
#     assert resp.json() == {"detail": "Food not found"}
#
#
# def test_delete_food(client):
#     resp = client.get("/")
#     assert len(resp.json()) == 2
#     resp = client.delete("/2")
#     assert resp.json() == {"ok": True}
#     # oatmeal deleted
#     with pytest.raises(KeyError):
#         client.get("/2")
#     resp = client.get("/")
#     data = resp.json()
#     assert len(data) == 1
#     # only egg remains
#     assert data[0]["id"] == 1
#     assert data[0]["name"] == "egg"
#
#
# def test_delete_nonexisting_food_returns_404(client):
#     resp = client.delete("/3")
#     assert resp.status_code == 404
#     assert resp.json() == {"detail": "Food not found"}
#
# from datetime import datetime, timedelta
#
# import pytest
# from pydantic import ValidationError
#
# from wc import Food, FoodEntry, User, pwd_context
#
# LAME_PASSWORD = "1234"  # noqa S105
#
#
# # also from https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# def _verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)
#
#
# @pytest.fixture
# def user():
#     user = User(id=1, username="user1", password=LAME_PASSWORD)
#     return user
#
#
# @pytest.fixture
# def food():
#     food = Food(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.3,
#         fibre_grams=0,
#     )
#     return food
#
#
# def test_create_user_object(user):
#     assert type(user) == User
#     assert user.id == 1
#     assert user.username == "user1"
#     assert _verify_password(LAME_PASSWORD, user.password) is True
#
#
# def test_create_incomplete_user_object():
#     error = "username\n  Field required"
#     with pytest.raises(ValidationError, match=error):
#         User(id=1, password="abc")
#
#
# def test_create_user_object_wrong_type():
#     error = "id\n  Input should be a valid integer"
#     with pytest.raises(ValidationError, match=error):
#         User(id="1abc", username="user1", password="abc")
#
#
# def test_create_food_log_object(user, food):
#     food_entry = FoodEntry(id=1, user=user, food=food, number_servings=1.5)
#     now = datetime.now()
#     assert abs(food_entry.date_added - now) < timedelta(seconds=10)
#     assert food_entry.user == user
#     assert food_entry.food == food
#     assert food_entry.number_servings == 1.5
#     assert food_entry.total_calories == 1.5 * 78
#
#
# def test_create_food_missing_data(user, food):
#     error = "user\n  Field required"
#     with pytest.raises(ValidationError, match=error):
#         FoodEntry(id=1, food=food, number_servings=1.5)
#
#
#
#
# import pytest
# from fastapi.testclient import TestClient
#
# from wc import FoodEntry, app, pwd_context
#
# LAME_PASSWORD = "1234"  # noqa S105
#
#
# # also from https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# def _verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)
#
#
# @pytest.fixture(scope="session")
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture(scope="session")
# def user1():
#     user = dict(id=1, username="user1", password=LAME_PASSWORD)
#     return user
#
#
# @pytest.fixture(scope="session")
# def user2():
#     user = dict(id=2, username="user2", password=LAME_PASSWORD)
#     return user
#
#
# @pytest.fixture(scope="session")
# def food1():
#     food = dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.2,
#         fibre_grams=0,
#     )
#     return food
#
#
# @pytest.fixture(scope="session")
# def food2():
#     food = dict(
#         id=2,
#         name="oatmeal",
#         serving_size="100 grams",
#         kcal_per_serving=336,
#         protein_grams=13.2,
#         fibre_grams=10.1,
#     )
#     return food
#
#
# @pytest.fixture(autouse=True, scope="session")
# def create_food_entries(client, user1, user2, food1, food2):
#     payload = dict(id=1, user=user1, food=food1, number_servings=1.5)
#     client.post("/", json=payload)
#     payload = dict(id=2, user=user2, food=food2, number_servings=2.2)
#     client.post("/", json=payload)
#
#
# def test_get_foods_user1(client):
#     resp = client.get("/users/1")
#     data = resp.json()
#     assert len(data) == 1
#     entry = data[0]
#     assert entry["id"] == 1
#     assert entry["user"]["username"] == "user1"
#     assert entry["food"]["name"] == "egg"
#     assert entry["number_servings"] == 1.5
#     assert FoodEntry(**entry).total_calories == 117.0
#
#
# def test_get_foods_user2(client, user2):
#     new_food = dict(
#         id=3,
#         name="almendras",
#         serving_size="20 grams",
#         kcal_per_serving=104,
#         protein_grams=2.3,
#         fibre_grams=1.1,
#     )
#     payload = dict(id=3, user=user2, food=new_food, number_servings=2)
#     client.post("/", json=payload)
#     resp = client.get("/users/2")
#     data = resp.json()
#     assert len(data) == 2
#     assert data[0]["food"]["name"] == "oatmeal"
#     assert data[1]["food"]["name"] == "almendras"
#     assert data[0]["user"]["id"] == 2
#     assert data[1]["user"]["id"] == 2
#     assert data[0]["number_servings"] == 2.2
#     assert data[1]["number_servings"] == 2.0
#     # need to create Pydantic model to test property
#     assert FoodEntry(**data[0]).total_calories == 739.2
#     assert FoodEntry(**data[1]).total_calories == 208.0
#     # clean up for next tests (price of having global dict)
#     client.delete("/3")
#
#
# def test_update_food_entry(client):
#     entry = client.get("/users/1").json()[0]
#     assert entry["number_servings"] == 1.5
#     new_entry = entry.copy()
#     new_entry["number_servings"] = 3
#     client.put(f"/{entry['id']}", json=new_entry)
#     entry = client.get("/users/1").json()[0]
#     assert entry["number_servings"] == 3.0
#
#
# def test_update_nonexisting_food_entry_returns_404(client):
#     entry = client.get("/users/2").json()[0]
#     resp = client.put("/3", json=entry)
#     assert resp.status_code == 404
#     assert resp.json() == {"detail": "Food entry not found"}
#
#
# def test_delete_food_entry(client):
#     resp = client.delete("/2")
#     assert resp.json() == {"ok": True}
#     # user1's item still there
#     assert len(client.get("/users/1").json()) == 1
#     # user2's item deleted
#     assert len(client.get("/users/2").json()) == 0
#
#
# def test_delete_nonexisting_food_entry_returns_404(client):
#     resp = client.delete("/3")
#     assert resp.status_code == 404
#     assert resp.json() == {"detail": "Food entry not found"}
#
# import pytest
# from fastapi.testclient import TestClient
#
# from wc import app, food_log, pwd_context
#
# LAME_PASSWORD = "1234"  # noqa S105
#
#
# # also from https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# def _verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture
# def user():
#     user = dict(id=1, username="user", password=LAME_PASSWORD)
#     return user
#
#
# @pytest.fixture
# def food():
#     food = dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.2,
#         fibre_grams=0,
#     )
#     return food
#
#
# @pytest.fixture
# def food_entry1(user, food):
#     payload = dict(id=1, user=user, food=food, number_servings=1.5)
#     yield payload
#     del food_log[1]
#
#
# @pytest.fixture
# def food_entry2(user, food):
#     payload = dict(id=2, user=user, food=food, number_servings=26.5)
#     yield payload
#     try:
#         del food_log[2]
#     except KeyError:
#         pass
#
#
# @pytest.fixture(autouse=True)
# def create_food_entries(client, food_entry1):
#     client.post("/", json=food_entry1)
#
#
# def test_cannot_insert_same_food_entry_id_twice(client, food_entry1):
#     resp = client.post("/", json=food_entry1)
#     assert resp.status_code == 400
#     error = "Food entry already logged, use an update request"
#     expected = {"detail": error}
#     assert resp.json() == expected
#
#
# def test_cannot_overeat(client, food_entry1, food_entry2):
#     # food entry 1 is posted in the autouse fixture = 1.5 eggs
#     # posting food entry 2 would lead of a consumption of:
#     # 28 (1.5 + 26.5) x 78 kcal == 2.184 which is still < 2.250 = ok
#     resp = client.post("/", json=food_entry2)
#     assert resp.status_code == 201
#     # however posting one more egg on top of that we go over max
#     # daily kcal allowance = 29 x 78 kcal = 2.262 > 2.250 -> not ok
#     food_entry3 = food_entry1.copy()
#     food_entry3["id"] = 3
#     food_entry3["number_servings"] = 1
#     resp = client.post("/", json=food_entry3)
#     assert resp.status_code == 400
#     error = ("Cannot add more food than daily caloric "
#              "allowance = 2250 kcal / day")
#     expected = {"detail": error}
#     assert resp.json() == expected
#
# from datetime import datetime
#
# import pytest
# from bs4 import BeautifulSoup
# from fastapi.testclient import TestClient
#
# from wc import app, food_log, pwd_context
#
# LAME_PASSWORD = "1234"  # noqa S105
#
#
# # also from https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/
# def _verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)
#
#
# @pytest.fixture
# def client():
#     client = TestClient(app)
#     return client
#
#
# @pytest.fixture
# def user():
#     user = dict(id=1, username="Julian", password=LAME_PASSWORD)
#     return user
#
#
# @pytest.fixture
# def food1():
#     food = dict(
#         id=1,
#         name="egg",
#         serving_size="piece",
#         kcal_per_serving=78,
#         protein_grams=6.2,
#         fibre_grams=0,
#     )
#     return food
#
#
# @pytest.fixture
# def food2():
#     food = dict(
#         id=2,
#         name="oatmeal",
#         serving_size="100 grams",
#         kcal_per_serving=336,
#         protein_grams=13.2,
#         fibre_grams=10.1,
#     )
#     return food
#
#
# @pytest.fixture
# def food_entry1(user, food1):
#     payload = dict(id=1, user=user, food=food1, number_servings=1.5)
#     yield payload
#     del food_log[1]
#
#
# @pytest.fixture
# def food_entry2(user, food2):
#     payload = dict(id=2, user=user, food=food2, number_servings=2)
#     yield payload
#     del food_log[2]
#
#
# @pytest.fixture(autouse=True)
# def create_food_entries(client, food_entry1, food_entry2):
#     client.post("/", json=food_entry1)
#     client.post("/", json=food_entry2)
#
#
# def test_show_foods_for_user(client):
#     resp = client.get("/Julian")
#     assert resp.status_code == 200
#     try:
#         soup = BeautifulSoup(resp.text, "html.parser")
#     except Exception as exc:
#         pytest.fail(f"Could not make soup object for testing, exception: {exc}")
#
#     assert soup.title.text == "Food log for Julian"
#
#     assert len(soup.findAll("tr")) == 2
#     tds = soup.findAll("td")
#     assert len(tds) == 8
#
#     # datetimes change and freezegun did not work so best we can do is assert type
#     dt1, dt2 = tds.pop(1).text, tds.pop(4).text
#     for dt in (dt1, dt2):
#         isinstance(datetime.strptime(dt, "%Y-%m-%d %H:%M:%S.%f"), datetime)
#
#     # remaining cells are plain text
#     text_cells = [td.text for td in tds]
#     assert text_cells == [
#         "egg",
#         "1.5 x piece",
#         "117.0",
#         "oatmeal",
#         "2.0 x 100 grams",
#         "672.0",
#     ]
#
# import pytest
#
# from wc import i10_index, h_index, TYPE_ERROR_MSG, VALUE_ERROR_MSG
#
# TYPE_ERRORS = [
#     0,
#     "0,1,2",
#     "xyz",
# ]
#
# VALUE_ERRORS = [
#     [],
#     (),
#     None,
#     list("abc"),
#     (-1, 2, 3),
# ]
#
#
# @pytest.mark.parametrize(
#     "citations,expected",
#     [
#         ([0, 0, 1, 1, 10, 5, 11, 13], 3),
#         ([0, 0, 1, 1, 10, 5, 1, 3], 1),
#         (list(range(0, 10)), 0),
#         ((0, 0, 1, 1), 0),
#         ((1000, 10, 9, 1, 10, 5, 1, 3), 3),
#         ([0] * 5, 0),
#     ],
# )
# def test_i10_index(citations, expected):
#     assert i10_index(citations) == expected
#
#
# @pytest.mark.parametrize("citations", TYPE_ERRORS)
# def test_i10_index_type_errors(citations):
#     with pytest.raises(TypeError) as exc_info:
#         i10_index(citations)
#     assert str(exc_info.value) == TYPE_ERROR_MSG
#
#
# @pytest.mark.parametrize("citations", VALUE_ERRORS)
# def test_i10_index_value_errors(citations):
#     with pytest.raises(ValueError) as exc_info:
#         i10_index(citations)
#     assert str(exc_info.value) == VALUE_ERROR_MSG
#
#
# @pytest.mark.parametrize(
#     "citations,expected",
#     [
#         ([0, 0, 1, 1, 10, 5, 11, 13], 4),
#         ([0, 0, 1, 1, 10, 5, 1, 3], 3),
#         (list(range(0, 10)), 5),
#         ((0, 0, 1, 1), 1),
#         ((1000, 10, 9, 1, 10, 5, 1, 3), 5),
#         ([0] * 5, 0),
#     ],
# )
# def test_h_index(citations, expected):
#     assert h_index(citations) == expected
#
#
# @pytest.mark.parametrize("citations", TYPE_ERRORS)
# def test_h_index_type_errors(citations):
#     with pytest.raises(TypeError) as exc_info:
#         h_index(citations)
#     assert str(exc_info.value) == TYPE_ERROR_MSG
#
#
# @pytest.mark.parametrize("citations", VALUE_ERRORS)
# def test_h_index_value_errors(citations):
#     with pytest.raises(ValueError) as exc_info:
#         h_index(citations)
#     assert str(exc_info.value) == VALUE_ERROR_MSG
#
# import pytest
#
# from wc import get_accentuated_sentence
#
# PHRASES = [
#     (
#         "Cuando era pequeno me gustaba jugar en la via",
#         "Cuando era pequeño me gustaba jugar en la vía",
#     ),
#     ("un dos tres ... accion", "un dos tres ... acción"),
#     ("anadir otra aficion", "añadir otra afición"),
#     (
#         "bajo el arbol descansando vi un avion",
#         "bajo el árbol descansando vi un avión",
#     ),
#     (
#         "no tomes mucho azucar o hay que evitar la bascula",
#         "no tomes mucho azúcar o hay que evitar la báscula",
#     ),
#     (
#         "vehiculo volando, utopia o realidad pronto ...?",
#         "vehículo volando, utopía o realidad pronto ...?",
#     ),
#     (
#         "telefono publico ... apenas ya no se ve en esta epoca",
#         "teléfono público ... apenas ya no se ve en esta época",
#     ),
#     ("me falta jamon y jabon", "me falta jamón y jabón"),
#     (
#         "leyendo un libro en el jardin ... tarde de exito",
#         "leyendo un libro en el jardín ... tarde de éxito",
#     ),
#     (
#         "sesion de escribir, primera pagina de mi poesia hecha",
#         "sesión de escribir, primera página de mi poesía hecha",
#     ),
# ]
#
#
# @pytest.mark.parametrize("text, accentuated_text", PHRASES)
# def test_get_accentuated_sentence(text, accentuated_text):
#     assert get_accentuated_sentence(text) == accentuated_text
#
# import pytest
#
# from wc import get_spelling_suggestions, SuggestedWord
#
#
# @pytest.mark.parametrize(
#     "word, expected",
#     [
#         ("tht", [SuggestedWord(word="the", confidence=0.8636206673285276)]),
#         ("drem", [SuggestedWord(word="drew", confidence=0.6348547717842323)]),
#         ("responsable", [SuggestedWord(word="responsible", confidence=1.0)]),
#         ("tachnical", [SuggestedWord(word="technical", confidence=1.0)]),
#         ("acheive", [SuggestedWord(word="achieve", confidence=1.0)]),
#         ("jkdadk", []),
#         ("nigt", [SuggestedWord(word="night", confidence=0.9871794871794872)]),
#     ],
# )
# def test_get_spelling_suggestions(word, expected):
#     actual = get_spelling_suggestions(word)
#     assert actual == expected
#
#
# @pytest.mark.parametrize(
#     "word, min_confidence, expected",
#     [
#         (
#             "kinda",
#             0.1,
#             [
#                 SuggestedWord(word="kind", confidence=0.8744588744588745),
#                 SuggestedWord(word="kinds", confidence=0.12554112554112554),
#             ],
#         ),
#         ("kinda", 0.2, [SuggestedWord(word="kind", confidence=0.8744588744588745)]),
#         (
#             "bol",
#             0.1,
#             [
#                 SuggestedWord(word="boy", confidence=0.3797752808988764),
#                 SuggestedWord(word="vol", confidence=0.18202247191011237),
#                 SuggestedWord(word="box", confidence=0.16853932584269662),
#             ],
#         ),
#         ("bol", 0.2, [SuggestedWord(word="boy", confidence=0.3797752808988764)]),
#     ],
# )
# def test_get_spelling_suggestions_different_min_confidence(
#     word, min_confidence, expected
# ):
#     actual = get_spelling_suggestions(word, min_confidence=min_confidence)
#     assert actual == expected
#
#
# def test_type_of_return():
#     suggestions = get_spelling_suggestions("tht")
#     assert isinstance(suggestions, list)
#     assert isinstance(suggestions[0], tuple)
# from random import shuffle
#
# import pytest
#
# from wc import hash_query
#
#
# @pytest.fixture
# def complex_query():
#     return """select Candidate, Election_year, sum(Total_$), count(*)
#               from combined_party_data
#               where Election_year = 2016
#               group by Candidate, Election_year
#               having count(*) > 80
#               order by count(*) DESC; \
#            """
#
#
# def test_hash_query_ignore_semicolon(complex_query: str):
#     assert hash_query(complex_query) == hash_query(complex_query[:-1])
#
#
# def test_hash_query_ignore_case_sensitive(complex_query: str):
#     assert hash_query(complex_query) == hash_query(complex_query.upper())
#     assert hash_query(complex_query) == hash_query(complex_query.title())
#     assert hash_query(complex_query) == hash_query(complex_query.lower())
#     assert hash_query(complex_query) == hash_query(complex_query.casefold())
#
#
# def test_hash_query_ignore_backticks(complex_query: str):
#     assert hash_query(complex_query) == hash_query(
#         complex_query.replace("combined_party_data", "\"combined_party_data\"")
#     )
#
#
# def test_hash_query_ignore_order(complex_query: str):
#     shuffled_query = complex_query.split()
#     shuffle(shuffled_query)
#     shuffled_query = " ".join(shuffled_query)
#     assert hash_query(complex_query) == hash_query(shuffled_query)
#
#
# @pytest.mark.parametrize("old, new", [
#     ("=", "<"),
#     ("=", ">"),
#     ("=", "!="),
#     ("=", "=="),
#     ("Candidate", "Candidates"),
#     ("80", "100"),
#     ("group by", "groupby"),
#     ("order by", "orderby"),
#     ("DESC", "ASC"),
#     ("sum(Total_$)", "Total_$"),
#     ("combined_party_data", "combined_party"),
#     ("2016", "2022")
# ])
# def test_hash_query_detect_changes(complex_query: str, old: str, new: str):
#     assert hash_query(complex_query) != hash_query(complex_query.replace(old, new))
#
#
# def test_hash_query_stable_cache(complex_query: str):
#     hash_ = hash_query(complex_query)
#     assert hash_query(complex_query) == hash_
#
#
# @pytest.mark.parametrize("length", [(1), (2), (5), (10), (11), (27), (50), (100)])
# def test_hash_query_length_param(complex_query: str, length: int):
#     assert len(hash_query(complex_query, length=length)) == length
#
#
# def test_hash_query_invalid_length(complex_query: str):
#     with pytest.raises(ValueError):
#         hash_query(complex_query, length=-1)
#
#     with pytest.raises(TypeError):
#         hash_query(complex_query, length=1.1)
#
# import pytest
# import typer
# from typer.testing import CliRunner
#
# from wc import main
#
# runner = CliRunner()
# app = typer.Typer()
# app.command()(main)
#
#
# @pytest.mark.parametrize(
#     "a, b, expected_result",
#     [
#         ("3", "4", "The sum is 7 and c is None"),
#         ("2", "5", "The sum is 7 and c is None"),
#     ],
# )
# def test_app_sum(a, b, expected_result):
#     result = runner.invoke(app, [a, b])
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "CLI that allows you to add two numbers",
#                 "The value of the first summand",
#                 "The value of the second summand",
#             ]
#         ),
#     ],
# )
# def test_app_help(expected_descriptions):
#     result = runner.invoke(app, ["--help"])
#     assert result.exit_code == 0
#
#     for description in expected_descriptions:
#         assert description in result.stdout
#
#
# @pytest.mark.parametrize(
#     "a, b, c, expected_result",
#     [
#         ("3", "4", 6, "The sum is 7 and c is smaller"),
#         ("2", "5", 7, "The sum is 7 and c is not smaller"),
#     ],
# )
# def test_app_sum_with_c(a, b, c, expected_result):
#     result = runner.invoke(app, [a, b, "--c", c])
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
# import pytest
# from typer.testing import CliRunner
#
# from wc import app, state
#
# runner = CliRunner()
#
# @pytest.fixture(autouse=True)
# def reset_state():
#     state["verbose"] = False
#
#
# @pytest.mark.parametrize(
#     "verbose, a, b, expected_result",
#     [
#         (False, "3", "4", "7"),
#         (False, "2", "5", "7"),
#         (True, "3", "4", "Will write verbose output\nThe sum is 7"),
#         (True, "2", "5", "Will write verbose output\nThe sum is 7"),
#     ],
# )
# def test_app_sum(verbose, a, b, expected_result):
#     if verbose:
#         result = runner.invoke(app, ["--verbose", "sum", a, b])
#     else:
#         result = runner.invoke(app, ["sum", a, b])
#
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "Command that allows you to add two numbers",
#                 "The value of the first summand",
#                 "The value of the second summand",
#             ]
#         ),
#     ],
# )
# def test_app_sum_help(expected_descriptions):
#     result = runner.invoke(app, ["sum", "--help"])
#     assert result.exit_code == 0
#     for description in expected_descriptions:
#         assert description in result.stdout
#
#
# @pytest.mark.parametrize(
#     "verbose, c, d, expected_result",
#     [
#         (False, "5", "4", "d > c: False"),
#         (False, "2", "7", "d > c: True"),
#         (True, "5", "4", "Will write verbose output\nd=4 is not greater than c=5"),
#         (True, "2", "7", "Will write verbose output\nd=7 is greater than c=2"),
#     ],
# )
# def test_app_compare(verbose, c, d, expected_result):
#     if verbose:
#         result = runner.invoke(app, ["--verbose", "compare", c, d])
#     else:
#         result = runner.invoke(app, ["compare", c, d])
#
#     assert result.exit_code == 0
#     assert result.stdout.strip() == expected_result
#
#
# @pytest.mark.parametrize(
#     "expected_descriptions",
#     [
#         (
#             [
#                 "Command that checks whether a number d is greater than a number c.",
#                 "First number to compare against.",
#                 "Second number that is compared against first number.",
#             ]
#         ),
#     ],
# )
# def test_app_compare_help(reset_state, expected_descriptions):
#     result = runner.invoke(app, ["compare", "--help"])
#     assert result.exit_code == 0
#     for description in expected_descriptions:
#         assert description in result.stdout
#
# import pytest
# from typer.testing import CliRunner
#
# from wc import app
#
# runner = CliRunner()
#
#
# @pytest.mark.parametrize(
#     "expected",
#     [
#         (
#             [
#                 "┏━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━┓",
#                 "┃ Name   ┃ Favorite Tool/Framework ┃",
#                 "┡━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━┩",
#                 "│ Bob    │ Vim                     │",
#                 "│ Julian │ Flask                   │",
#                 "│ Robin  │ VS Code                 │",
#                 "└────────┴─────────────────────────┘",
#             ]
#         ),
#     ],
# )
# def test_app_sum(expected):
#     result = runner.invoke(app, [])
#
#     for line in expected:
#         assert line in result.stdout
#
# import pytest
# from typer.testing import CliRunner
#
# from wc import app
#
# runner = CliRunner()
#
# USERNAME = "Robin"
# PASSWORD = "very_secure_password"
#
#
# @pytest.mark.parametrize(
#     "expected_result",
#     [
#         (
#             [
#                 f"Hello {USERNAME}. Doing something very secure with password.\n",
#                 "...just kidding, here it is, very insecure: very_secure_password\n",
#             ]
#         )
#     ],
# )
# def test_app_sum(expected_result):
#     result = runner.invoke(app, [USERNAME], input=f"{PASSWORD}\n{PASSWORD}\n")
#
#     for string_fragment in expected_result:
#         assert string_fragment in result.stdout
#
# import pytest
# from wc import invoice_refactored
#
#
# def test_invoice_without_discount():
#     assert invoice_refactored("Pulp Fiction", 1) == 10
#
#
# def test_invoice_with_discount():
#     assert invoice_refactored("Pulp Fiction", 6) == 50
#
#
# def test_invoice_imax_movie():
#     assert invoice_refactored("Tomorrow Never Dies", 3) == 36
#
#
# def test_invoice_0_tickets():
#     with pytest.raises(ValueError):
#         invoice_refactored("Pulp Fiction", 0)
#
#
# def test_invoice_unknown_movie():
#     with pytest.raises(LookupError):
#         invoice_refactored("Unknown Movie", 5)
#
# import pytest
# from wc import wiki_lorem_ipsum, CONTENT
#
#
# @pytest.mark.parametrize("sentences, expected", [
#     (1, 1),
#     (5, 5),
#     (12, 12)
# ])
# def test_number_of_sentences(sentences, expected):
#     assert len(wiki_lorem_ipsum(CONTENT, sentences).split('. ')) == expected
#
#
# def test_default_number():
#     assert len(wiki_lorem_ipsum(CONTENT).split('. ')) == 5
#
#
# def test_number_of_words():
#     lorem = wiki_lorem_ipsum(CONTENT, 100).split('. ')
#     for line in lorem:
#         assert len(line.split()) < 16
#         assert len(line.split()) > 4
#
#
# @pytest.mark.parametrize("sentences", [0, -1])
# def test_for_ValueError(sentences):
#     with pytest.raises(ValueError):
#         wiki_lorem_ipsum(CONTENT, sentences)
#
#
# @pytest.fixture
# def valid_words():
#     return ['runt', 'hunting', 'mollusks', 'habitats', 'than', 'males', 'hatching', 'broadbill', 'smaller', 'a',
#             'building', 'both', 'or', 'has', 'iucn', 'they', 'feeds', 'large', 'by', 'have', 'sexes', 'inhabits',
#             'on', 'trapping', 'one', 'population', 'females', 'lowland', 'maroon', 'found', 'fourth', 'season',
#             'genus', 'clutches', 'sumatra', 'insects', 'red', 'bird', 'is', 'nest', 'but', 'fullarticle', 'black',
#             'breeds', 'cymbirhynchus', 'species', 'only', 'threatened', 'disturbed', 'and', 'to', 'it', 'with', 'dry',
#             'sometimes', 'borneo', 'days', 'beak', 'in', 'that', 'will', 'the', 'underparts', 'its', 'yellow', 'two',
#             'incubated', 'conspicuous', 'as', 'family', 'are', 'band', 'near', 'water', 'extensive', 'forests', 'egg',
#             'macrorhynchos', 'over', 'indochina', 'upperparts', 'slightly', 'range', 'neck', 'due', 'fish', 'least',
#             'blue', 'eggs', 'songbird', 'twenty', 'three', 'along', 'crustaceans', 'usually', 'for', 'deforestation',
#             'concern', 'distinctive', 'asian', 'evaluated', 'secondary', 'trade', 'snails', 'full', 'article']
#
#
# def test_all_words_are_correct(valid_words):
#     lorem = wiki_lorem_ipsum(CONTENT, 100)
#     for word in lorem.split():
#         if word[-1] == '.':
#             word = word[:-1]
#         assert word.lower() in valid_words
#
#
# def test_sentence_structure():
#     lorem = wiki_lorem_ipsum(CONTENT, 15)
#     assert all(sentence[0].isupper() for sentence in lorem.split('. '))
#
# import pytest
#
# from wc import new_expected_value, original_expected_value
#
#
# @pytest.mark.parametrize(
#     "n, expected",
#     [
#         (6, 3.5),
#         (10, 5.5),
#         (20, 10.5),
#     ],
# )
# def test_original_expected_value(n, expected) -> None:
#     actual = original_expected_value(n)
#     assert actual == expected
#
#
# @pytest.mark.parametrize(
#     "n, expected",
#     [
#         (6, 4.472),
#         (10, 7.150),
#         (20, 13.825),
#     ],
# )
# def test_new_expected_value(n, expected) -> None:
#     actual = new_expected_value(n)
#     assert actual == expected
#
# import pytest
#
# from wc import goal_tracker
#
#
# @pytest.mark.parametrize(
#     "desc, annual_target, current_score, score_date, expected",
#     [
#         (
#             "steps",
#             5000000,
#             164394,
#             (2023, 1, 12),
#             "Congratulations! You are on track with your steps goal. The target for 2023-01-12 is 164,383 steps "
#             "and you are 11 ahead.",
#         ),
#         (
#             "healthy snacks",
#             722,
#             119,
#             (2000, 2, 29),
#             "Congratulations! You are on track with your healthy snacks goal. The target for 2000-02-29 is 118 healthy "
#             "snacks and you are 1 ahead.",
#         ),
#         (
#             "days of code",
#             365,
#             77,
#             (2021, 3, 18),
#             "Congratulations! You are on track with your days of code goal. The target for 2021-03-18 is 77 days of code "
#             "and you are 0 ahead.",
#         ),
#         (
#             "pages read",
#             36500,
#             27298,
#             (2023, 9, 30),
#             "You have some catching up to do! The target for 2023-09-30 is 27,300 pages read and you are 2 behind.",
#         ),
#         (
#             "minutes walked",
#             (30 * 365),
#             2500,
#             (2021, 3, 30),
#             "You have some catching up to do! The target for 2021-03-30 is 2,670 minutes walked and you are 170 behind.",
#         ),
#         (
#             "pybites completed",
#             5000,
#             0,
#             (2021, 1, 3),
#             "You have some catching up to do! The target for 2021-01-03 is 41 pybites completed and you are 41 behind.",
#         ),
#         (
#             "leaps",
#             365,
#             31,
#             (2000, 2, 1),
#             "Congratulations! You are on track with your leaps goal. The target for 2000-02-01 is 31 leaps and you are "
#             "0 ahead.",
#         ),
#         (
#             "jumps",
#             365,
#             31,
#             (2023, 2, 1),
#             "You have some catching up to do! The target for 2023-02-01 is 32 jumps and you are 1 behind.",
#         ),
#     ],
# )
# def test_bite_goal_tracker(desc, annual_target, current_score, score_date, expected):
#     assert goal_tracker(desc, annual_target, current_score, score_date) == expected
#
# import pytest
#
# from wc import InvalidYear
#
# from wc import create_calendar
#
#
# @pytest.mark.parametrize("year, dates, expected", [
#     (2000, [],
#      """     March 2000
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30 31
# Tuesday: π Day
#
# """),
#     (2015, [(1, 25, "My birthday"),
#             (1, 27, "e-Day"),
#             (1, 8, "Earth Rotation Day"),
#             (4, 12, "Grilled Cheese Day"),
#             (1, 20, "Penguin Awareness Day"),
#             ],
#      """    January 2015
# Su Mo Tu We Th Fr Sa
#              1  2  3
#  4  5  6  7  8  9 10
# 11 12 13 14 15 16 17
# 18 19 20 21 22 23 24
# 25 26 27 28 29 30 31
# Tuesday: Penguin Awareness Day
# Tuesday: e-Day
# Thursday: Earth Rotation Day
# Sunday: My birthday
#
#      March 2015
# Su Mo Tu We Th Fr Sa
#  1  2  3  4  5  6  7
#  8  9 10 11 12 13 14
# 15 16 17 18 19 20 21
# 22 23 24 25 26 27 28
# 29 30 31
# Saturday: π Day
#
#      April 2015
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30
# Sunday: Grilled Cheese Day
#
# """),
#     (2000, [(2, 27, 'No Brainer Day')],
#      """   February 2000
# Su Mo Tu We Th Fr Sa
#        1  2  3  4  5
#  6  7  8  9 10 11 12
# 13 14 15 16 17 18 19
# 20 21 22 23 24 25 26
# 27 28 29
# Sunday: No Brainer Day
#
#      March 2000
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30 31
# Tuesday: π Day
#
# """),
#     (2023, [(3, 23, 'Puppy Day'), (3, 20, 'World Storytelling Day')],
#      """     March 2023
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30 31
# Monday: World Storytelling Day
# Tuesday: π Day
# Thursday: Puppy Day
#
# """)
# ])
# def test_calendar(capsys, year, dates, expected):
#     create_calendar(year, dates)
#     captured = capsys.readouterr()
#     assert captured.out == expected
#
#
# @pytest.mark.parametrize("year", [-1, 0, 10000, None, 1.2, "3", False])
# def test_invalid_year(year):
#     with pytest.raises(InvalidYear):
#         create_calendar(year, [])

# import pytest
#
# from wc import group_anagrams
#
#
# @pytest.mark.parametrize(
#     "words,expected",
#     [
#         (
#             ["eat", "tea", "tan", "ate", "nat", "bat"],
#             [["bat"], ["ate", "eat", "tea"], ["nat", "tan"]],
#         ),
#     ],
# )
# def test_group_anagrams(words: list[str], expected: set[set[str]]) -> None:
#     result = [sorted(group) for group in group_anagrams(words)]
#     expected = [sorted(group) for group in expected]
#     for group in expected:
#         assert group in result
#     for group in result:
#         assert group in expected
#
# from itertools import product
#
# import pytest
#
# from wc import generate_letter_combinations
#
#
# @pytest.mark.parametrize(
#     "digits, expected",
#     [
#         ("2", ["a", "b", "c"]),
#         ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
#         (
#             "79",
#             [
#                 "pw",
#                 "px",
#                 "py",
#                 "pz",
#                 "qw",
#                 "qx",
#                 "qy",
#                 "qz",
#                 "rw",
#                 "rx",
#                 "ry",
#                 "rz",
#                 "sw",
#                 "sx",
#                 "sy",
#                 "sz",
#             ],
#         ),
#         (
#             "234",
#             [
#                 "adg",
#                 "adh",
#                 "adi",
#                 "aeg",
#                 "aeh",
#                 "aei",
#                 "afg",
#                 "afh",
#                 "afi",
#                 "bdg",
#                 "bdh",
#                 "bdi",
#                 "beg",
#                 "beh",
#                 "bei",
#                 "bfg",
#                 "bfh",
#                 "bfi",
#                 "cdg",
#                 "cdh",
#                 "cdi",
#                 "ceg",
#                 "ceh",
#                 "cei",
#                 "cfg",
#                 "cfh",
#                 "cfi",
#             ],
#         ),
#     ],
# )
# def test_generate_letter_combinations(digits, expected):
#     assert generate_letter_combinations(digits) == expected
#
#
# def test_generate_letter_combinations_repeated_digits():
#     assert generate_letter_combinations("222") == [
#         "aaa",
#         "aab",
#         "aac",
#         "aba",
#         "abb",
#         "abc",
#         "aca",
#         "acb",
#         "acc",
#         "baa",
#         "bab",
#         "bac",
#         "bba",
#         "bbb",
#         "bbc",
#         "bca",
#         "bcb",
#         "bcc",
#         "caa",
#         "cab",
#         "cac",
#         "cba",
#         "cbb",
#         "cbc",
#         "cca",
#         "ccb",
#         "ccc",
#     ]
#
#
# def test_generate_letter_combinations_long_input():
#     assert generate_letter_combinations("23") == [
#         "ad",
#         "ae",
#         "af",
#         "bd",
#         "be",
#         "bf",
#         "cd",
#         "ce",
#         "cf",
#     ]
#
# from typing import Union
#
# import pytest
#
# from wc import PENNY, NICKEL, DIME, QUARTER, coins_on_the_table
#
# T_COINS = Union[type(PENNY), type(NICKEL), type(DIME), type(QUARTER)]
#
# T_COINLIST = list[T_COINS]
#
#
# @pytest.fixture(scope="module")
# def coins() -> T_COINLIST:
#     return coins_on_the_table()
#
#
# @pytest.fixture(scope="module")
# def coin_value_map() -> dict[T_COINS, float]:
#     return {PENNY: 0.01, NICKEL: 0.05, DIME: 0.1, QUARTER: 0.25}
#
#
# @pytest.mark.parametrize(
#     "expected_coin,expected_count",
#     [
#         (PENNY, 334),
#         (NICKEL, 167),
#         (DIME, 250),
#         (QUARTER, 250),
#     ],
# )
# def test_count_coin_on_table(
#     expected_coin: T_COINS, expected_count: int, coins: T_COINLIST
# ) -> None:
#
#     assert sum(coin == expected_coin for coin in coins) == expected_count
#
#
# @pytest.mark.parametrize("expected", [99.19])
# def test_total_dollar_amount(
#     expected: float, coins: T_COINLIST, coin_value_map: dict[T_COINS, float]
# ) -> None:
#     """Calculating the total dollar amount is predicated on the
#     correctness of the counts, so it's not even really necessary
#     unless we want the student implmentations of Penny, Nickel, Dime
#     and Quarter to provide their values.
#     """
#
#     total = 0
#     for coin in coins:
#         for key, value in coin_value_map.items():
#             if coin == key:
#                 total += value
#
#     total = round(total, 2)
#
#     assert total == expected
#
# import pytest
#
# from wc import convert_string_to_index
#
#
# @pytest.mark.parametrize(
#     "input_value, expected_output",
#     [
#         pytest.param("A", [0], id="Single letter A"),
#         pytest.param("B", [1], id="Single letter B"),
#         pytest.param("Z", [25], id="Single letter Z"),
#         pytest.param(["A", "B", "Z"], [0, 1, 25], id="Single letters in list [A, B, Z]"),
#         pytest.param("A, B, C", [0, 1, 2], id="Multiple single letters 'A, B, C'"),
#         pytest.param("A:C", [0, 1, 2], id="Range A:C"),
#         pytest.param("A:C, E:G", [0, 1, 2, 4, 5, 6], id="Multiple ranges A:C, E:G"),
#         pytest.param("A:C, B:D",  [0, 1, 2, 1, 2, 3], id="Overlapping ranges A:C, B:D"),
#         pytest.param("A:B, D:E", [0, 1, 3, 4], id="Non-continuous ranges A:B, D:E"),
#         pytest.param(["A", "B:C", "D"], [0, 1, 2, 3], id="Mixed single letters and ranges [A, B:C, D]"),
#         pytest.param(" A , B : C , D ", [0, 1, 2, 3], id="Handling whitespace in ' A , B : C , D '"),
#         pytest.param("AA, AB, AC", [26, 27, 28], id="Longer letter range AA, AB, AC"),
#         pytest.param("AA:AC", [26, 27, 28], id="Longer letter range with colon AA:AC"),
#         pytest.param(["A", "C:D", "AA"], [0, 2, 3, 26], id="Mixed single, range, and longer letters [A, C:D, AA]"),
#         pytest.param("", [], id="Empty string"),
#         pytest.param([], [], id="Empty list")
#     ]
# )
# def test_convert_string_to_index(input_value, expected_output):
#     assert convert_string_to_index(input_value) == expected_output
#
#
# import pytest
# import random
# from time import perf_counter
#
# from wc import tail
#
# TAIL_LENGTH_SHORT = 10
# TAIL_LENGTH_LONG = 25
# NUM_ROWS = 1_000_000
# MAX_TIME = 0.05
#
#
# @pytest.fixture(scope="session", autouse=True)
# def setup_bigfile(tmp_path_factory):
#     path = tmp_path_factory.getbasetemp() / "bigfile.txt"
#     expected_tail_results = []
#     if not path.exists():
#         random.seed(42)
#         with path.open("w") as f:
#             for i in range(NUM_ROWS):
#                 min_, max_ = NUM_ROWS // 10, NUM_ROWS - 1
#                 line = f"{random.randint(min_, max_)}"
#                 f.write(f"{line}\n")
#                 if i >= NUM_ROWS - TAIL_LENGTH_LONG:
#                     expected_tail_results.append(line)
#     return path, expected_tail_results
#
#
# def test_tail_last_short(setup_bigfile):
#     """
#     Test if tail function is fast enough for bigger file.
#     """
#     path, expected = setup_bigfile
#     start = perf_counter()
#     result = tail(path, TAIL_LENGTH_SHORT)
#     duration = perf_counter() - start
#     assert duration < MAX_TIME, f"Too slow: {duration:.2f}s"
#     assert result == expected[-TAIL_LENGTH_SHORT:]
#
#
# def test_tail_last_longer(setup_bigfile):
#     """
#     Second test so users cannot hardcode the result.
#     """
#     path, expected = setup_bigfile
#     start = perf_counter()
#     result = tail(path, TAIL_LENGTH_LONG)
#     duration = perf_counter() - start
#     assert duration < MAX_TIME, f"Too slow: {duration:.2f}s"
#     assert result == expected
#
# import pytest
#
# from sqlmodel import SQLModel, create_engine
#
# from wc import Book, SQLBookRepository, CsvBookRepository, MemoryBookRepository
#
#
# @pytest.fixture
# def test_db():
#     engine = create_engine("sqlite:///:memory:")
#     SQLModel.metadata.create_all(engine)
#     return engine
#
#
# @pytest.fixture
# def sql_repo(test_db):
#     return SQLBookRepository(db_string="sqlite:///:memory:")
#
#
# @pytest.fixture
# def memory_repo():
#     return MemoryBookRepository()
#
#
# @pytest.fixture
# def csv_repo(tmp_path):
#     return CsvBookRepository(file_path=tmp_path / "test_books.csv")
#
#
# @pytest.mark.parametrize("repo_name", ["sql_repo", "memory_repo", "csv_repo"])
# def test_add_and_get_book(request, repo_name):
#     repo = request.getfixturevalue(repo_name)
#     book = Book(title="The Pragmatic Programmer", author="Andrew Hunt")
#     repo.add(book)
#
#     retrieved = repo.get_by_title("The Pragmatic Programmer")
#     assert retrieved is not None
#     assert retrieved.title == "The Pragmatic Programmer"
#     assert retrieved.author == "Andrew Hunt"
#
#
# def test_get_non_existent_book(memory_repo):
#     assert memory_repo.get_by_title("Non-Existent Book") is None
#
#
# import pytest
# from wc import (
#     Exercise,
#     Workout,
#     WorkoutExercise,
#     add_exercise_to_workout,
#     create_tables,
#     engine,
#     get_workout_exercises,
# )
# from sqlmodel import Session, select
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#
#
# @pytest.fixture
# def sample_workout():
#     """Create a test workout."""
#     workout = Workout(name="Upper Body Day")
#     with Session(engine) as session:
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#     return workout
#
#
# def test_workout_exercise_link_table_exists():
#     columns = {col.name: col for col in WorkoutExercise.__table__.columns}
#
#     assert "workout_id" in columns
#     assert "exercise_id" in columns
#     assert len(columns["workout_id"].foreign_keys) > 0
#     assert len(columns["exercise_id"].foreign_keys) > 0
#
#
# def test_workout_has_exercises_relationship():
#     workout = Workout(name="Test")
#     assert hasattr(workout, "exercises")
#
#
# def test_exercise_has_workouts_relationship():
#     exercise = Exercise(name="Test")
#     assert hasattr(exercise, "workouts")
#
#
# def test_add_exercise_to_workout_creates_exercise(sample_workout):
#     exercise = add_exercise_to_workout(sample_workout.id, "Bench Press")
#
#     assert exercise.id is not None
#     assert exercise.name == "Bench Press"
#
#
# def test_add_exercise_to_workout_links_exercise(sample_workout):
#     exercise = add_exercise_to_workout(sample_workout.id, "Squats")
#
#     # Check link table
#     with Session(engine) as session:
#         statement = select(WorkoutExercise).where(
#             WorkoutExercise.workout_id == sample_workout.id,
#             WorkoutExercise.exercise_id == exercise.id,
#         )
#         link = session.exec(statement).first()
#         assert link is not None
#
#
# def test_add_exercise_reuses_existing_exercise(sample_workout):
#     # Add same exercise twice
#     exercise1 = add_exercise_to_workout(sample_workout.id, "Deadlift")
#     exercise2 = add_exercise_to_workout(sample_workout.id, "Deadlift")
#
#     # Should be the same exercise
#     assert exercise1.id == exercise2.id
#
#     # Check only one Exercise exists
#     with Session(engine) as session:
#         statement = select(Exercise).where(Exercise.name == "Deadlift")
#         exercises = session.exec(statement).all()
#         assert len(exercises) == 1
#
#
# def test_add_exercise_raises_for_invalid_workout():
#     with pytest.raises(ValueError, match="does not exist"):
#         add_exercise_to_workout(workout_id=999, exercise_name="Bench Press")
#
#
# def test_get_workout_exercises_returns_exercises(sample_workout):
#     add_exercise_to_workout(sample_workout.id, "Bench Press")
#     add_exercise_to_workout(sample_workout.id, "Pull Ups")
#     add_exercise_to_workout(sample_workout.id, "Shoulder Press")
#     exercises = get_workout_exercises(sample_workout.id)
#     assert len(exercises) == 3
#     assert all(isinstance(e, Exercise) for e in exercises)
#
#
# def test_get_workout_exercises_ordered_by_name(sample_workout):
#     add_exercise_to_workout(sample_workout.id, "Squats")
#     add_exercise_to_workout(sample_workout.id, "Bench Press")
#     add_exercise_to_workout(sample_workout.id, "Deadlift")
#
#     exercises = get_workout_exercises(sample_workout.id)
#     names = [e.name for e in exercises]
#
#     assert names == ["Bench Press", "Deadlift", "Squats"]
#
#
# def test_get_workout_exercises_empty_for_no_exercises(sample_workout):
#     exercises = get_workout_exercises(sample_workout.id)
#     assert exercises == []
#
#
# def test_get_workout_exercises_empty_for_invalid_workout():
#     exercises = get_workout_exercises(999)
#     assert exercises == []
#
#
# def test_many_to_many_both_directions(sample_workout):
#     # Create another workout
#     leg_day = Workout(name="Leg Day")
#     with Session(engine) as session:
#         session.add(leg_day)
#         session.commit()
#         session.refresh(leg_day)
#
#     # Add "Squats" to both workouts
#     exercise = add_exercise_to_workout(sample_workout.id, "Squats")
#     add_exercise_to_workout(leg_day.id, "Squats")
#
#     # Check from workout → exercises
#     upper_exercises = get_workout_exercises(sample_workout.id)
#     leg_exercises = get_workout_exercises(leg_day.id)
#
#     assert "Squats" in [e.name for e in upper_exercises]
#     assert "Squats" in [e.name for e in leg_exercises]
#
#     # Check from exercise → workouts
#     with Session(engine) as session:
#         ex = session.get(Exercise, exercise.id)
#         workout_names = [w.name for w in ex.workouts]
#         assert "Upper Body Day" in workout_names
#         assert "Leg Day" in workout_names
#
# from datetime import date, timedelta
#
# import pytest
# from wc import (
#     Exercise,
#     LogEntry,
#     Workout,
#     WorkoutExercise,
#     add_log_entry,
#     create_tables,
#     engine,
#     get_log_entries,
# )
# from sqlmodel import Session, select
#
#
# @pytest.fixture(autouse=True)
# def setup_database():
#     """Create tables before each test."""
#     create_tables()
#
#
# @pytest.fixture
# def workout_exercise_pair():
#     """Create a workout-exercise pair."""
#     with Session(engine) as session:
#         workout = Workout(name="Upper Body Day")
#         exercise = Exercise(name="Bench Press")
#         session.add(workout)
#         session.add(exercise)
#         session.commit()
#         session.refresh(workout)
#         session.refresh(exercise)
#
#         # Create the link
#         workout.exercises.append(exercise)
#         session.commit()
#
#         # Get the WorkoutExercise using select()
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
#     return {"workout_id": workout.id, "exercise_id": exercise.id, "we_id": we.id}
#
#
# def test_log_entry_has_workoutexercise_foreign_key():
#     columns = {col.name: col for col in LogEntry.__table__.columns}
#     assert "workoutexercise_id" in columns
#     assert len(columns["workoutexercise_id"].foreign_keys) > 0
#
#
# def test_log_entry_has_workoutexercise_relationship():
#     log = LogEntry(set_number=1, weight=100, reps=10)
#     assert hasattr(log, "workoutexercise")
#
#
# def test_workoutexercise_has_log_entries_relationship():
#     we = WorkoutExercise()
#     assert hasattr(we, "log_entries")
#
#
# def test_add_log_entry_creates_entry(workout_exercise_pair):
#     log_entry = add_log_entry(
#         workout_id=workout_exercise_pair["workout_id"],
#         exercise_id=workout_exercise_pair["exercise_id"],
#         set_number=1,
#         weight=100,
#         reps=10,
#     )
#
#     assert log_entry.id is not None
#     assert log_entry.workoutexercise_id == workout_exercise_pair["we_id"]
#     assert log_entry.set_number == 1
#     assert log_entry.weight == 100
#     assert log_entry.reps == 10
#
#
# def test_add_log_entry_raises_for_nonexistent_pair():
#     with pytest.raises(ValueError, match="does not exist"):
#         add_log_entry(
#             workout_id=999, exercise_id=888, set_number=1, weight=100, reps=10
#         )
#
#
# def test_add_log_entry_raises_for_valid_workout_invalid_exercise():
#     with Session(engine) as session:
#         workout = Workout(name="Test Workout")
#         session.add(workout)
#         session.commit()
#         session.refresh(workout)
#
#     with pytest.raises(ValueError):
#         add_log_entry(
#             workout_id=workout.id, exercise_id=999, set_number=1, weight=100, reps=10
#         )
#
#
# def test_get_log_entries_returns_entries(workout_exercise_pair):
#     add_log_entry(
#         workout_exercise_pair["workout_id"],
#         workout_exercise_pair["exercise_id"],
#         set_number=1,
#         weight=100,
#         reps=10,
#     )
#     add_log_entry(
#         workout_exercise_pair["workout_id"],
#         workout_exercise_pair["exercise_id"],
#         set_number=2,
#         weight=110,
#         reps=8,
#     )
#
#     entries = get_log_entries(
#         workout_exercise_pair["workout_id"], workout_exercise_pair["exercise_id"]
#     )
#
#     assert len(entries) == 2
#     assert all(isinstance(e, LogEntry) for e in entries)
#
#
# def test_get_log_entries_ordered_by_date_and_set(workout_exercise_pair):
#     today = date.today()
#     yesterday = today - timedelta(days=1)
#
#     # Add entries in non-chronological order
#     with Session(engine) as session:
#         we_id = workout_exercise_pair["we_id"]
#
#         entries = [
#             LogEntry(
#                 workoutexercise_id=we_id,
#                 set_number=2,
#                 weight=110,
#                 reps=8,
#                 date_recorded=today,
#             ),
#             LogEntry(
#                 workoutexercise_id=we_id,
#                 set_number=1,
#                 weight=100,
#                 reps=10,
#                 date_recorded=yesterday,
#             ),
#             LogEntry(
#                 workoutexercise_id=we_id,
#                 set_number=1,
#                 weight=105,
#                 reps=10,
#                 date_recorded=today,
#             ),
#         ]
#
#         for entry in entries:
#             session.add(entry)
#         session.commit()
#
#     results = get_log_entries(
#         workout_exercise_pair["workout_id"], workout_exercise_pair["exercise_id"]
#     )
#
#     # Should be ordered: yesterday set 1, today set 1, today set 2
#     assert len(results) == 3
#     assert results[0].date_recorded == yesterday
#     assert results[0].set_number == 1
#     assert results[1].date_recorded == today
#     assert results[1].set_number == 1
#     assert results[2].date_recorded == today
#     assert results[2].set_number == 2
#
#
# def test_get_log_entries_empty_for_nonexistent_pair():
#     entries = get_log_entries(workout_id=999, exercise_id=888)
#     assert entries == []
#
#
# def test_different_pairs_have_separate_logs():
#     with Session(engine) as session:
#         # Create two workout-exercise pairs
#         workout = Workout(name="Upper Body")
#         bench = Exercise(name="Bench Press")
#         squats = Exercise(name="Squats")
#
#         session.add(workout)
#         session.add(bench)
#         session.add(squats)
#         session.commit()
#
#         workout.exercises.append(bench)
#         workout.exercises.append(squats)
#         session.commit()
#         session.refresh(workout)
#         session.refresh(bench)
#         session.refresh(squats)
#
#     # Add logs to both pairs
#     add_log_entry(workout.id, bench.id, 1, 100, 10)
#     add_log_entry(workout.id, squats.id, 1, 200, 5)
#
#     # Verify each pair has only its own logs
#     bench_logs = get_log_entries(workout.id, bench.id)
#     squats_logs = get_log_entries(workout.id, squats.id)
#
#     assert len(bench_logs) == 1
#     assert len(squats_logs) == 1
#     assert bench_logs[0].weight == 100
#     assert squats_logs[0].weight == 200
# from datetime import date
#
# from wc import (
#     LogEntry,
#     LogEntryBase,
#     LogEntryCreate,
#     LogEntryRead,
#     Workout,
#     WorkoutBase,
#     WorkoutCreate,
#     WorkoutRead,
#     WorkoutWithExercises,
# )
#
#
# def test_workout_base_has_no_table():
#     assert not hasattr(
#         WorkoutBase, "__table__"
#     ), "WorkoutBase should not have table=True"
#
#
# def test_workout_base_has_name_field():
#     assert "name" in WorkoutBase.model_fields
#
#
# def test_workout_is_a_table():
#     assert hasattr(Workout, "__table__"), "Workout must have table=True"
#
#
# def test_workout_inherits_from_workout_base():
#     assert issubclass(Workout, WorkoutBase)
#
#
# def test_workout_has_id_field():
#     columns = {col.name: col for col in Workout.__table__.columns}
#     assert "id" in columns
#
#
# def test_workout_has_name_field_from_base():
#     columns = {col.name: col for col in Workout.__table__.columns}
#     assert "name" in columns
#
#
# def test_workout_create_is_not_a_table():
#     assert not hasattr(
#         WorkoutCreate, "__table__"
#     ), "WorkoutCreate should not have table=True"
#
#
# def test_workout_create_has_name_field():
#     assert "name" in WorkoutCreate.model_fields
#
#
# def test_workout_create_has_no_id_field():
#     assert "id" not in WorkoutCreate.model_fields
#
#
# def test_workout_read_is_not_a_table():
#     assert not hasattr(
#         WorkoutRead, "__table__"
#     ), "WorkoutRead should not have table=True"
#
#
# def test_workout_read_has_name_and_id():
#     fields = WorkoutRead.model_fields
#     assert "name" in fields
#     assert "id" in fields
#
#
# def test_workout_read_id_is_required_int():
#     id_field = WorkoutRead.model_fields["id"]
#     # In Pydantic v2, annotation is stored differently
#     assert id_field.annotation is int or "int" in str(id_field.annotation)
#
#
# def test_workout_with_exercises_has_exercises_field():
#     fields = WorkoutWithExercises.model_fields
#     assert "exercises" in fields
#     assert "id" in fields
#     assert "name" in fields
#
#
# def test_log_entry_base_has_no_table():
#     assert not hasattr(
#         LogEntryBase, "__table__"
#     ), "LogEntryBase should not have table=True"
#
#
# def test_log_entry_base_has_required_fields():
#     fields = LogEntryBase.model_fields
#     assert "set_number" in fields
#     assert "weight" in fields
#     assert "reps" in fields
#     assert "date_recorded" in fields
#
#
# def test_log_entry_is_a_table():
#     assert hasattr(LogEntry, "__table__"), "LogEntry must have table=True"
#
#
# def test_log_entry_inherits_from_log_entry_base():
#     assert issubclass(LogEntry, LogEntryBase)
#
#
# def test_log_entry_has_all_fields():
#     columns = {col.name: col for col in LogEntry.__table__.columns}
#     assert "id" in columns
#     assert "set_number" in columns
#     assert "weight" in columns
#     assert "reps" in columns
#     assert "date_recorded" in columns
#     assert "workoutexercise_id" in columns
#
#
# def test_log_entry_create_has_workout_and_exercise_ids():
#     fields = LogEntryCreate.model_fields
#     assert "workout_id" in fields
#     assert "exercise_id" in fields
#     assert "set_number" in fields
#     assert "weight" in fields
#     assert "reps" in fields
#
#
# def test_log_entry_create_has_no_id():
#     assert "id" not in LogEntryCreate.model_fields
#
#
# def test_log_entry_read_has_id():
#     fields = LogEntryRead.model_fields
#     assert "id" in fields
#
#
# def test_log_entry_read_date_is_required():
#     date_field = LogEntryRead.model_fields["date_recorded"]
#     # Check it's date type (not optional)
#     assert date_field.annotation == date or "date" in str(date_field.annotation)
#
#
# def test_can_instantiate_workout_create():
#     workout = WorkoutCreate(name="Upper Body Day")
#     assert workout.name == "Upper Body Day"
#
#
# def test_can_instantiate_workout_read():
#     workout = WorkoutRead(id=1, name="Leg Day")
#     assert workout.id == 1
#     assert workout.name == "Leg Day"
#
#
# def test_can_instantiate_log_entry_create():
#     log = LogEntryCreate(workout_id=1, exercise_id=2, set_number=1, weight=100, reps=10)
#     assert log.workout_id == 1
#     assert log.exercise_id == 2
#
#
# def test_can_instantiate_log_entry_read():
#     log = LogEntryRead(
#         id=1, set_number=1, weight=100, reps=10, date_recorded=date.today()
#     )
#     assert log.id == 1
#     assert log.date_recorded == date.today()
#
#
# from wc import (extract_course_times,
#                    get_all_hashtags_and_links,
#                    match_first_paragraph)
#
#
# def test_extract_course_times_default_arg():
#     expected = ['01:47', '32:03', '41:51', '27:48', '05:02']
#     assert extract_course_times() == expected
#
#
# def test_extract_course_times_other_course_input():
#     course = ('00:40 Lesson introduction'
#               '01:33 Your 3 day overview'
#               '08:12 Learning datetime and date'
#               '06:07 Datetime timedelta usage'
#               '04:02 Concepts: what did we learn')
#     expected = ['00:40', '01:33', '08:12', '06:07', '04:02']
#     assert extract_course_times(course) == expected
#
#
# def test_get_all_hashtags_and_links_default_arg():
#     expected = ['http://pybit.es/requests-cache.html', '#python', '#APIs']
#     assert get_all_hashtags_and_links() == expected
#
#
# def test_get_all_hashtags_and_links_other_tweet():
#     tweet = ('PyBites My Reading List | 12 Rules for Life - #books '
#              'that expand the mind! '
#              'http://pbreadinglist.herokuapp.com/books/'
#              'TvEqDAAAQBAJ#.XVOriU5z2tA.twitter'
#              ' #psychology #philosophy')
#     expected = ['#books',
#                 ('http://pbreadinglist.herokuapp.com/books/'
#                  'TvEqDAAAQBAJ#.XVOriU5z2tA.twitter'),
#                 '#psychology', '#philosophy']
#     assert get_all_hashtags_and_links(tweet) == expected
#
#
# def test_match_first_paragraph_default_arg():
#     expected = 'pybites != greedy'
#     assert match_first_paragraph() == expected
#
#
# def test_match_first_paragraph_other_html():
#     html = ('<p>Match only this paragraph.</p>'
#             '<p>Not this one!</p><p>And this one neither.</p>')
#     expected = 'Match only this paragraph.'
#     assert match_first_paragraph(html) == expected
#
# import pytest
# from wc import Account
#
#
# @pytest.fixture
# def checking():
#     return Account("Checking")
#
#
# @pytest.fixture
# def checking_with_start_balance():
#     return Account("Checking", 10)
#
#
# @pytest.fixture
# def checking_with_more_start_balance():
#     return Account("Checking", 15)
#
#
# @pytest.fixture
# def saving():
#     return Account("Saving", 10)
#
#
# @pytest.fixture
# def saving_less():
#     return Account("Saving", 5)
#
#
# def test_account_balance(checking, saving):
#     assert checking.start_balance == 0
#     checking + 10
#     assert checking.balance == 10
#
#     assert saving.start_balance == 10
#     with pytest.raises(TypeError):
#         saving - "a"
#     saving - 5
#     assert saving.balance == 5
#
#
# def test_account_comparison(checking_with_start_balance, saving_less):
#     assert checking_with_start_balance > saving_less
#     assert checking_with_start_balance >= saving_less
#     assert saving_less < checking_with_start_balance
#     assert saving_less <= checking_with_start_balance
#     saving_less + 5
#     assert checking_with_start_balance == saving_less
#
#
# def test_account_len(checking):
#     checking + 10
#     checking + 3
#     checking - 8
#     assert len(checking) == 3
#
#
# def test_account_indexing_iter(checking):
#     checking + 10
#     checking + 10
#     checking + 3
#     checking - 8
#     assert checking[0] == 10
#     assert checking[-1] == -8
#     assert list(checking) == [10, 10, 3, -8]
#
#
# def test_account_str(checking_with_more_start_balance, saving):
#     assert str(checking_with_more_start_balance) == "Checking account - balance: 15"
#     assert str(saving) == "Saving account - balance: 10"
#     saving + 5
#     assert str(saving) == "Saving account - balance: 15"
#
# import pytest
#
# from wc import Account
#
#
# @pytest.fixture()
# def account():
#     return Account()
#
#
# def test_balance(account):
#     assert account.balance == 0
#     account + 10
#     assert account.balance == 10
#     account - 5
#     assert account.balance == 5
#
#
# def test_without_contextman_balance_negative(account):
#     assert account.balance == 0
#     account - 5
#     assert account.balance == -5
#
#
# def test_with_contextman_performs_rollback(account):
#     account + 3
#     assert account.balance == 3
#     # trigger rollback
#     with account as acc:
#         acc - 5
#     assert account.balance == 3
#     # adding this ensures all required dunders are used:
#     with account as acc:
#         acc + 10
#         acc - 3
#     assert account.balance == 10
#     # make sure composite transactions are properly rolled back
#     with account as acc:
#         acc - 11
#         acc - 2
#     assert account.balance == 10
#
# from wc import get_similarities
#
#
# def test_get_similarities():
#     # cast to list in case of generator
#     similar_tags = list(get_similarities())
#
#     # not interested in the order of the pairs
#     similar_tags = {tuple(sorted(pair)) for pair in similar_tags}
#
#     expected = [('cheat sheet', 'cheat sheets'),
#                 ('python anywhere', 'pythonanywhere'),
#                 ('web scraping', 'webscraping'),
#                 ('object oriented', 'objectoriented'),
#                 ('web scraping', 'webscraping'),
#                 ('contextmanager', 'contextmanagers'),
#                 ('python anywhere', 'pythonanywhere'),
#                 ('contextmanager', 'contextmanagers'),
#                 ('magic methods', 'magicmethods'),
#                 ('magic methods', 'magicmethods'),
#                 ('code challenges', 'codechallenges'),
#                 ('cheat sheet', 'cheat sheets'),
#                 ('object oriented', 'objectoriented'),
#                 ('code challenges', 'codechallenges')]
#
#     for hit in expected:
#         assert tuple(sorted(hit)) in similar_tags, f'{hit} not in similar tags'
#
# import inspect
# import random
# import re
#
# import pytest
#
# from wc import Challenge, BlogChallenge, BiteChallenge
#
#
# def test_should_not_instantiate_abc():
#     with pytest.raises(TypeError):
#         ch = Challenge(0, 'Should not instantiate ABC')
#         ch.number
#
#
# def test_baseclass_methods_are_abstract():
#     lines = [line.strip() for line in
#              inspect.getsourcelines(Challenge)[0]]
#     verify_method = [(i, line) for i, line in
#                      enumerate(lines)
#                      if 'def verify' in line]
#     assert verify_method, "Cannot find a method called verify"
#     verify_index = verify_method[0][0]
#     assert lines[verify_index - 1] == "@abstractmethod"
#     # remove type hints
#     lines = [re.sub("^(def.*?\\)).*", r"\1:", line) for line in lines]
#     pretty_title_index = lines.index('def pretty_title(self):')
#     assert lines[pretty_title_index - 1] == "@abstractmethod"
#
#
# def test_super_and_abst_method_implementation():
#     merged_prs = [41, 42, 44]
#     try:
#         blog = BlogChallenge(1, 'Wordvalues', merged_prs)
#     except TypeError:
#         pytest.fail("Unexpected TypeError, missing methods/properties?")
#
#     assert blog.verify(random.choice(merged_prs))
#     assert not blog.verify(43)
#     assert blog.pretty_title == 'PCC1 - Wordvalues'
#
#
# def test_super_and_abst_property_implementation():
#     try:
#         bite = BiteChallenge(24, 'ABC and class inheritance', 'my result')
#     except TypeError:
#         pytest.fail("Unexpected TypeError, missing methods/properties?")
#
#     assert bite.verify('my result')
#     assert not bite.verify('other result')
#     assert bite.pretty_title == 'Bite 24. ABC and class inheritance'
# from wc import Matrix
#
#
#
#
# class MatrixWithoutMatMul:
#
#     def __init__(self, values):
#         self.values = values
#         self.col = len(values[0])
#         self.row = len(values)
#
#     def __matmul__(self, other):
#         return NotImplemented
#
#
# def test_matmul():
#     mat1 = Matrix([[1, 2], [3, 4]])
#     mat2 = Matrix([[11, 12], [13, 14]])
#     mat3 = mat1 @ mat2
#     assert mat3.values == [[37, 40], [85, 92]]
#     mat3 = mat2 @ mat1
#     assert mat3.values == [[47, 70], [55, 82]]
#
#
# def test_rmatmul():
#     mat1 = Matrix([[1, 2], [3, 4]])
#     mat2 = MatrixWithoutMatMul([[11, 12], [13, 14]])
#     # mat2 does not implement matmul, so mat1's rmatmul is called
#     # which results in mat1 @ mat2
#     ret = mat2 @ mat1
#     assert ret.values == [[37, 40], [85, 92]]
#
#
# def test_imatmul():
#     mat1 = Matrix([[11, 12], [13, 14]])
#     org_id_of_mat1 = id(mat1)
#     mat2 = Matrix([[1, 2], [3, 4]])
#     mat1 @= mat2
#     id_of_mat1_after_inplace_operation = id(mat1)
#     assert mat1.values == [[47, 70], [55, 82]]
#     # as @= is in place, the id of the object should not change!
#     assert org_id_of_mat1 == id_of_mat1_after_inplace_operation
#
#
# def test_imatmul_other_way_around():
#     mat1 = Matrix([[11, 12], [13, 14]])
#     mat2 = Matrix([[1, 2], [3, 4]])
#     org_id_of_mat2 = id(mat2)
#     mat2 @= mat1
#     id_of_mat2_after_inplace_operation = id(mat2)
#     assert mat2.values == [[37, 40], [85, 92]]
#     assert org_id_of_mat2 == id_of_mat2_after_inplace_operation
#
#
# def test_repr_output():
#     mat = Matrix([[11, 12], [13, 14], [15, 16]])
#     assert repr(mat) == '<Matrix values="[[11, 12], [13, 14], [15, 16]]">'
# import pytest
#
# from wc import User, Transaction
#
#
# @pytest.fixture
# def bob():
#     return User('bob')
#
#
# @pytest.fixture
# def tim():
#     return User('tim')
#
#
# @pytest.fixture
# def alice():
#     return User('alice')
#
#
# @pytest.fixture
# def transactions(bob, tim, alice):
#     return [
#         Transaction(giver=alice, points=1),
#         Transaction(giver=bob, points=2),
#         Transaction(giver=tim, points=3),
#         Transaction(giver=tim, points=4),
#         Transaction(giver=alice, points=2),
#     ]
#
#
# def test_init(transactions, bob, tim, alice):
#     assert alice.name == 'alice'
#     assert bob.name == 'bob'
#     assert tim.name == 'tim'
#     assert alice._transactions == []
#     assert bob._transactions == []
#     assert tim._transactions == []
#
#
# def test_scores_and_points(transactions, bob, tim, alice):
#     bob + transactions[0]
#     assert bob.karma == 1
#     alice + transactions[1]
#     assert alice.karma == 2
#     bob + transactions[2]
#     assert bob.karma == 4
#     alice + transactions[3]
#     assert alice.karma == 6
#     tim + transactions[4]
#     assert tim.karma == 2
#     # point lists at this point
#     assert bob.points == [1, 3]
#     assert alice.points == [2, 4]
#     assert tim.points == [2]
#
#
# def test_fans_property(transactions, bob, tim, alice):
#     tim + transactions[4]
#     assert tim.fans == 1
#     bob + transactions[0]
#     bob + transactions[0]  # same giver, does not increase fan count
#     assert bob.fans == 1
#     alice + transactions[1]
#     alice + transactions[2]
#     assert alice.fans == 2
#
#
# def test_str_dunder(transactions, bob, tim, alice):
#     assert str(tim) == 'tim has a karma of 0 and 0 fans'
#     tim + transactions[4]
#     assert str(tim) == 'tim has a karma of 2 and 1 fan'
#     alice + transactions[1]
#     alice + transactions[3]
#     assert str(alice) == 'alice has a karma of 6 and 2 fans'
#
# from string import ascii_lowercase
#
# from wc import binary_search
#
# PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
# ALPHABET = list(ascii_lowercase)
#
#
# def test_binary_search_prime():
#     assert binary_search(PRIMES, 2) == 0
#     assert binary_search(PRIMES, 59) == 16
#     assert binary_search(PRIMES, 5) == 2
#     assert binary_search(PRIMES, 61) == 17
#     assert binary_search(PRIMES, 18) == None
#
#
# def test_binary_search_alpha():
#     assert binary_search(ALPHABET, 'u') == 20
#     assert binary_search(ALPHABET, 'a') == 0
#     assert binary_search(ALPHABET, 'z') == 25

#
# from unittest.mock import patch
# import random
#
# import pytest
#
# from wc import get_random_number, Game
#
#
# @patch.object(random, 'randint')
# def test_get_random_number(m):
#     m.return_value = 17
#     assert get_random_number() == 17
#
#
# @patch("builtins.input", side_effect=[11, '12', 'Bob', 12, 5, -1, 21, 7, None])
# def test_guess(inp):
#     game = Game()
#     # good
#     assert game.guess() == 11
#     assert game.guess() == 12
#     # not a number
#     with pytest.raises(ValueError):
#         game.guess()
#     # already guessed 12
#     with pytest.raises(ValueError):
#         game.guess()
#
#     # good
#     assert game.guess() == 5
#     # out of range (x2)
#     with pytest.raises(ValueError):
#         game.guess()
#     with pytest.raises(ValueError):
#         game.guess()
#     # good
#     assert game.guess() == 7
#     # hitting enter / no input
#     with pytest.raises(ValueError):
#         game.guess()
#
#
# def test_validate_guess(capfd):
#     """pytest capture stdout:
#        https://docs.pytest.org/en/2.9.1/capture.html"""
#     game = Game()
#     game._answer = 2
#
#     assert not game._validate_guess(1)
#     out, _ = capfd.readouterr()
#     assert out.rstrip() == '1 is too low'
#
#     assert not game._validate_guess(3)
#     out, _ = capfd.readouterr()
#     assert out.rstrip() == '3 is too high'
#
#     assert game._validate_guess(2)
#     out, _ = capfd.readouterr()
#     assert out.rstrip() == '2 is correct!'
#
#
# @patch("builtins.input", side_effect=[4, 22, 9, 4, 6])
# def test_game_win(inp, capfd):
#     game = Game()
#     game._answer = 6
#
#     game()
#     assert game._win is True
#
#     out, _ = capfd.readouterr()
#     expected = ['4 is too low', 'Number not in range',
#                 '9 is too high', 'Already guessed',
#                 '6 is correct!', 'It took you 3 guesses']
#
#     output = [line.strip() for line in out.split('\n') if line.strip()]
#     for line, exp in zip(output, expected):
#         assert line == exp
#
#
# @patch("builtins.input", side_effect=[None, 5, 9, 14, 11, 12])
# def test_game_lose(inp, capfd):
#     game = Game()
#     game._answer = 13
#
#     game()
#     assert game._win is False
#
#     out, _ = capfd.readouterr()
#     expected = ['Please enter a number', '5 is too low',
#                 '9 is too low', '14 is too high',
#                 '11 is too low', '12 is too low',
#                 'Guessed 5 times, answer was 13']
#
#     output = [line.strip() for line in out.split('\n') if line.strip()]
#     for line, exp in zip(output, expected):
#         assert line == exp
# from datetime import datetime, date
# from unittest.mock import patch
#
# import pytest
#
# from wc import (_convert_struct_time_to_dt, get_feed_entries,
#                     filter_entries_by_tag, main, Entry)
#
#
# class AttrDict(dict):
#     """feedparser lets you access dict keys as attributes, hence a bit of
#        mocking, got this from https://stackoverflow.com/a/14620633"""
#     def __init__(self, *args, **kwargs):
#         super(AttrDict, self).__init__(*args, **kwargs)
#         self.__dict__ = self
#
#
# dt1 = datetime(2018, 2, 18, 19, 52, 0).timetuple()
# dt2 = datetime(2017, 1, 6, 11, 0, 0).timetuple()
#
# MOCK_ENTRIES = AttrDict({'entries':
#                 [AttrDict({'author': 'PyBites',
#                            'link':
#                            'https://pybit.es/twitter_digest_201808.html',  # noqa E501
#                            'published': 'Sun, 18 Feb 2018 20:52:00 +0100',  # noqa E501
#                            'published_parsed': dt1,
#                            'summary': 'Every weekend we share ...',
#                            'tags': [AttrDict({'term': 'twitter'}),
#                                     AttrDict({'term': 'Flask'}),
#                                     AttrDict({'term': 'Python'}),
#                                     AttrDict({'term': 'Regex'})],
#                            'title': 'Twitter Digest 2018 Week 08'}),
#                  AttrDict({'author': 'Julian',
#                            'link': 'https://pybit.es/pyperclip.html',
#                            'published': 'Fri, 06 Jan 2017 12:00:00 +0100',  # noqa E501
#                            'published_parsed': dt2,
#                            'summary': 'Use the Pyperclip module to ...',
#                            'tags': [AttrDict({'term': 'python'}),
#                                     AttrDict({'term': 'tips'}),
#                                     AttrDict({'term': 'tricks'}),
#                                     AttrDict({'term': 'code'}),
#                                     AttrDict({'term': 'pybites'})],
#                            'title': 'Copy and Paste with Pyperclip'})]})
#
#
# @pytest.mark.parametrize("arg, ret", [
#     (datetime(2017, 9, 12, 8, 50, 0).timetuple(),
#      date(year=2017, month=9, day=12)),
#     (datetime(2017, 9, 8, 14, 30, 0).timetuple(),
#      date(year=2017, month=9, day=8)),
#     (datetime(2016, 12, 19, 9, 26, 0).timetuple(),
#      date(year=2016, month=12, day=19)),
# ])
# def test_convert_struct_time_to_dt(arg, ret):
#     assert _convert_struct_time_to_dt(arg) == ret
#
#
# @patch("feedparser.parse", side_effect=[MOCK_ENTRIES])
# def test_get_feed_entries(inp):
#     first, last = tuple(get_feed_entries())
#
#     assert first.date == date(year=2018, month=2, day=18)
#     assert first.title == 'Twitter Digest 2018 Week 08'
#     assert first.link == 'https://pybit.es/twitter_digest_201808.html'
#     expected = ['flask', 'python', 'regex', 'twitter']
#     # allow list or set
#     assert sorted(list(first.tags)) == expected
#
#     assert last.date == date(year=2017, month=1, day=6)
#     assert last.title == 'Copy and Paste with Pyperclip'
#     assert last.link == 'https://pybit.es/pyperclip.html'
#     expected = ['code', 'pybites', 'python', 'tips', 'tricks']
#     assert sorted(list(last.tags)) == expected
#
#
# @pytest.mark.parametrize("arg, ret", [
#     ('blabla', False),
#     ('tricks', True),
#     ('TRICKS', True),  # case should not matter
#     ('TriCkS', True),
#     ('python', False),  # whole term only so python != pythonic
#     ('matplotlib&pandas', True),
#     ('matplotlib&pandas&collections', True),
#     ('matplotlib&pandas&flask', False),
#     ('matplotlib|flask', True),
#     ('matplotlib|django|flask', True),
#     ('pyramid|django|flask', False),
# ])
# def test_filter_entries_by_tag(arg, ret):
#     entry = Entry(date=date(2016, 12, 22),
#                   title='2016 py articles and useful books',
#                   link='https://pybit.es/py-articles-books2016.html',
#                   tags={'pythonic', 'data science',
#                         'tips', 'tricks', 'matplotlib',
#                         'pandas', 'books', 'collections'})
#     assert filter_entries_by_tag(arg, entry) is ret
#
#
# @patch("feedparser.parse", side_effect=[MOCK_ENTRIES])
# @patch("builtins.input", side_effect=['pycon', 'twitter', 'python', 'nonsense',
#                                       'python|regex', 'python&regex', 'REGeX',
#                                       '', 'q'])
# def test_main(entries, inp, capfd):
#     main()
#     out, _ = capfd.readouterr()
#
#     output = [line for line in out.split('\n') if line.strip()]
#
#     expected = ['0 entries matched', 'Twitter Digest 2018 Week 08',
#                 '1 entry matched', 'Copy and Paste with Pyperclip',
#                 'Twitter Digest 2018 Week 08', '2 entries matched',
#                 '0 entries matched', 'Copy and Paste with Pyperclip',
#                 'Twitter Digest 2018 Week 08', '2 entries matched',
#                 'Twitter Digest 2018 Week 08', '1 entry matched',
#                 'Twitter Digest 2018 Week 08', '1 entry matched',
#                 'Please provide a search term', 'Bye']
#
#     assert len(output) == len(expected)
#
#     for line, exp in zip(output, expected):
#         assert exp in line
#
# import re
#
# from wc import text_to_columns
#
#
# def test_text_to_one_col():
#     text = """My house is small but cosy."""
#     expected = [
#         r"^My house is small",
#         r"^but cosy."
#     ]
#     output = text_to_columns(text).split("\n")
#     for line, match in zip(output, expected):
#         assert re.search(match, line)
#
#
# def test_text_to_two_cols():
#     text = """My house is small but cosy.
#
#     It has a white kitchen and an empty fridge."""
#     expected = [
#         r"^My house is small\s+It has a white",
#         r"^but cosy\.\s+kitchen and an empty",
#         r".*fridge."
#     ]
#     output = text_to_columns(text).split("\n")
#     for line, match in zip(output, expected):
#         assert re.search(match, line)
#
#
# def test_text_to_three_cols():
#     text = """My house is small but cosy.
#
#     It has a white kitchen and an empty fridge.
#
#     I have a very comfortable couch, people love to sit on it."""
#     expected = [
#         r"^My house is small\s+It has a white\s+I have a very",
#         r"^but cosy\.\s+kitchen and an empty\s+comfortable couch,",
#         r".*fridge\.\s+people love to sit",
#         r".*on it."
#     ]
#     output = text_to_columns(text).split("\n")
#     for line, match in zip(output, expected):
#         assert re.search(match, line)
#
#
# def test_text_to_four_cols():
#     text = """My house is small but cosy.
#
#     It has a white kitchen and an empty fridge.
#
#     I have a very comfortable couch, people love to sit on it.
#
#     My mornings are filled with coffee and reading, if only I had a garden"""
#
#     expected = [
#         r"^My house is small\s+It has a white\s+I have a very\s+My mornings are",
#         r"^but cosy\.\s+kitchen and an empty\s+comfortable couch,\s+filled with coffee",
#         r".*fridge\.\s+people love to sit\s+and reading, if only",
#         r".*on it\.\s+I had a garden",
#     ]
#     output = text_to_columns(text).split("\n")
#     for line, match in zip(output, expected):
#         assert re.search(match, line)
#
# import pytest
#
# from wc import Item, Groceries, create_parser, handle_args
#
#
# @pytest.fixture
# def cart():
#     # faking some data (normally would load from DB)
#     products = 'celery apples water coffee chicken pizza'.split()
#     prices = [1, 4, 2, 5, 6, 4]
#     cravings = False, False, False, False, False, True
#
#     items = []
#     for item in zip(products, prices, cravings):
#         items.append(Item(*item))
#
#     return Groceries(items)
#
#
# @pytest.fixture
# def parser():
#     return create_parser()
#
#
# def test_list(parser, cart, capfd):
#     args = parser.parse_args(['-l'])
#     handle_args(args, cart)
#     output = capfd.readouterr()[0].split('\n')
#     assert 'pizza (craving)                |   4' in output
#     assert 'Total                          |  22' in output
#
#
# def test_search(parser, cart, capfd):
#     args = parser.parse_args(['-s', 'coffee'])
#     handle_args(args, cart)
#     output = capfd.readouterr()[0].split('\n')
#     assert 'coffee                         |   5' in output
#     assert 'Total                          |   5' in output
#
#
# def test_add(parser, cart):
#     assert len(cart) == 6
#     assert cart.due == 22
#
#     args = parser.parse_args(['-a', 'honey', '5', 'False'])
#     handle_args(args, cart)
#
#     assert len(cart) == 7
#     assert cart.due == 27
#
#     new_item = cart[-1]
#     assert new_item.product == 'honey'
#     assert new_item.price == 5
#     assert not new_item.craving
#
#
# def test_delete(parser, cart):
#     # nice: fixture gives me a clean slate each test!
#     assert len(cart) == 6
#     assert cart.due == 22
#
#     args = parser.parse_args(['-d', 'pizza'])
#     handle_args(args, cart)
#
#     assert len(cart) == 5
#     assert cart.due == 18
#
#     new_last_item = cart[-1]
#     assert new_last_item.product == 'chicken'
#     assert new_last_item.price == 6
#     assert not new_last_item.craving
#
#
# def test_args_mulually_exclusive(parser):
#     # argument -l/--list: not allowed with argument -d/--delete
#     with pytest.raises(SystemExit):
#         parser.parse_args(['-d', 'pizza', '-l'])
#
#     # argument -a/--add: expected 3 arguments
#     with pytest.raises(SystemExit):
#         parser.parse_args(['-a', 'pizza'])
#
#     # unrecognized arguments: coffee
#     with pytest.raises(SystemExit):
#         parser.parse_args(['-d', 'pizza', 'coffee'])
#
# from collections import Counter
#
# import pytest
#
# from wc import create_paw_deck
#
#
# @pytest.fixture(scope="module")
# def deck():
#     return list(create_paw_deck())
#
#
# @pytest.fixture(scope="module")
# def small_deck():
#     return list(create_paw_deck(4))
#
#
# @pytest.fixture(scope="module")
# def big_deck():
#     return list(create_paw_deck(16))
#
#
# def test_deck_size(deck, small_deck, big_deck):
#     assert len(deck) == 32
#     assert len(small_deck) == 16
#     assert len(big_deck) == 64
#
#
# def test_number_action_cards(deck, small_deck, big_deck):
#     assert sum(1 for card in deck if card.action is not None) == 8
#     assert sum(1 for card in deck if card.action is None) == 24
#
#     assert sum(1 for card in small_deck if card.action is not None) == 4
#     assert sum(1 for card in small_deck if card.action is None) == 12
#
#     assert sum(1 for card in big_deck if card.action is not None) == 16
#     assert sum(1 for card in big_deck if card.action is None) == 48
#
#
# def test_all_action_cards_used(deck, small_deck, big_deck):
#     cards = [card.action for card in deck if card.action is not None]
#     assert sum(Counter(cards).values()) == 8
#
#     cards = [card.action for card in small_deck if card.action is not None]
#     assert sum(Counter(cards).values()) == 4
#
#     cards = [card.action for card in big_deck if card.action is not None]
#     assert sum(Counter(cards).values()) == 16
#
#
# def test_action_cards_in_different_positions(deck):
#     action_cards = [card.card for card in deck if card.action is not None]
#
#     deck2 = list(create_paw_deck())
#     action_cards2 = [card.card for card in deck2 if card.action is not None]
#     assert action_cards != action_cards2
#
#     deck3 = list(create_paw_deck())
#     action_cards3 = [card.card for card in deck3 if card.action is not None]
#     assert action_cards != action_cards2 != action_cards3
#
#
# def test_deck_cards_numbers_constant(deck, small_deck, big_deck):
#     for i in list('ABCDEFGH'):
#         assert sum(1 for card in deck if card.card[0] == i) == 4
#     for i in list('ABCD'):
#         assert sum(1 for card in small_deck if card.card[0] == i) == 4
#     for i in list('ABCDEFGHIJKLMNOP'):
#         assert sum(1 for card in big_deck if card.card[0] == i) == 4
#
#
# def test_deck_numbers_used():
#     for i in range(1, 27):
#         deck = list(create_paw_deck(i))
#         assert sum(1 for card in deck if int(card.card[1:]) == 1) == i
#
#
# def test_out_of_bound_arg():
#     with pytest.raises(ValueError):
#         create_paw_deck(n=27)
#
# from itertools import islice
#
# import pytest
#
# from wc import traffic_light, State
#
#
# @pytest.fixture(scope="module")
# def slice1():
#     it = traffic_light()
#     return list(islice(it, 96))
#
#
# @pytest.fixture(scope="module")
# def slice2():
#     it = traffic_light()
#     return list(islice(it, 100, 217))
#
#
# def test_iterator_islice(slice1, slice2):
#     assert len(slice1) == 96
#     assert len(slice2) == 117
#
#     assert slice1[0] == State(color='red', command='Stop', timeout=2)
#     assert slice2[0] == State(color='green', command='Go', timeout=2)
#
#     assert slice1[-1] == State(color='amber', command='Caution', timeout=0.5)
#     assert slice2[-1] == State(color='red', command='Stop', timeout=2)
#
#
# def test_equal_values_in_islice(slice1):
#     for color in 'red green amber'.split():
#         assert sum(1 for state in slice1 if state.color == color) == 32
#
#
# def test_return_types(slice2):
#     assert all(type(state) == State for state in slice2)
#
#
# @pytest.mark.parametrize("color, expected", [
#     ('red', 64),
#     ('green', 64),
#     ('amber', 16),
# ])
# def test_timings(slice1, color, expected):
#     timeout_for_color = sum(state.timeout for state in slice1
#                             if state.color == color)
#     assert timeout_for_color == expected
#
# from wc import (has_timestamp, is_integer,
#                    has_word_with_dashes, remove_all_parenthesis_words,
#                    split_string_on_punctuation, remove_duplicate_spacing,
#                    has_three_consecutive_vowels,
#                    convert_emea_date_to_amer_date)
#
#
# def test_has_timestamp():
#     assert has_timestamp('INFO 2014-07-03T23:27:51 Shutdown initiated.')
#     assert has_timestamp('INFO 2014-06-01T13:28:51 Shutdown initiated.')
#     assert not has_timestamp('INFO 2014-7-3T23:27:51 Shutdown initiated.')
#     assert not has_timestamp('INFO 2014-07-03t23:27:1 Shutdown initiated.')
#
#
# def test_is_integer():
#     assert is_integer(1)
#     assert is_integer(-1)
#     assert not is_integer('str')
#     assert not is_integer(1.1)
#
#
# def test_has_word_with_dashes():
#     assert has_word_with_dashes('this Bite is self-contained')
#     assert has_word_with_dashes('the match ended in 1-1')
#     assert not has_word_with_dashes('this Bite is not selfcontained')
#     assert not has_word_with_dashes('the match ended in 1- 1')
#
#
# def test_remove_all_parenthesis_words():
#     input_string = 'good morning (afternoon), how are you?'
#     expected = 'good morning, how are you?'
#     assert remove_all_parenthesis_words(input_string) == expected
#     input_string = 'math (8.6) and science (9.1) where his strengths'
#     expected = 'math and science where his strengths'
#     assert remove_all_parenthesis_words(input_string) == expected
#
#
# def test_split_string_on_punctuation():
#     input_string = 'hi, how are you doing? blabla'
#     expected = ['hi', 'how are you doing', 'blabla']
#     assert split_string_on_punctuation(input_string) == expected
#     input_string = ';String. with. punctuation characters!'
#     expected = ['String', 'with', 'punctuation characters']
#     assert split_string_on_punctuation(input_string) == expected
#
#
# def test_remove_duplicate_spacing():
#     input_string = 'This is a   string with  too    much spacing'
#     expected = 'This is a string with too much spacing'
#     assert remove_duplicate_spacing(input_string) == expected
#
#
# def test_has_three_consecutive_vowels():
#     assert has_three_consecutive_vowels('beautiful')
#     assert has_three_consecutive_vowels('queueing')
#     assert not has_three_consecutive_vowels('mountain')
#     assert not has_three_consecutive_vowels('house')
#
#
# def test_convert_emea_date_to_amer_date():
#     assert convert_emea_date_to_amer_date('31/03/2018') == '03/31/2018'
#     assert convert_emea_date_to_amer_date('none') == 'none'
#
# from wc import get_weekdays
#
# april_1981 = """     April 1981
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30
# """
#
# jan_1986 = """    January 1986
# Su Mo Tu We Th Fr Sa
#           1  2  3  4
#  5  6  7  8  9 10 11
# 12 13 14 15 16 17 18
# 19 20 21 22 23 24 25
# 26 27 28 29 30 31
# """
#
# jan_1956 = """    January 1956
# Su Mo Tu We Th Fr Sa
#  1  2  3  4  5  6  7
#  8  9 10 11 12 13 14
# 15 16 17 18 19 20 21
# 22 23 24 25 26 27 28
# 29 30 31
# """
#
#
# def test_april_1981():
#     weekdays = get_weekdays(april_1981)
#     assert len(weekdays) == 30
#     assert weekdays[25] == 'Sa'
#     assert weekdays[22] == 'We'
#     assert weekdays[1] == 'We'
#
#
# def test_jan_1986():
#     weekdays = get_weekdays(jan_1986)
#     assert len(weekdays) == 31
#     assert weekdays[20] == 'Mo'
#     assert weekdays[16] == 'Th'
#     assert weekdays[2] == 'Th'
#
#
# def test_jan_1956():
#     weekdays = get_weekdays(jan_1956)
#     assert len(weekdays) == 31
#     assert weekdays[13] == 'Fr'
#     assert weekdays[31] == 'Tu'
#
# from datetime import datetime
# from itertools import compress
# import inspect
# import re
#
# import pytest
#
# from wc import count_down
#
# DEFAULT_EXPECTED_OUTPUT = '1234\n123\n12\n1\n'
#
#
# def test_code_uses_singledispatch_decorator():
#     assert '@singledispatch' in inspect.getsource(count_down)
#
#
# @pytest.mark.parametrize("input_argument", [
#     '1234',
#     1234,
#     [1, 2, 3, 4],
#     ['1', '2', '3', '4'],
#     (1, 2, 3, 4),
#     ('1', '2', '3', '4'),
#     {1: 'one', 2: 'two', 3: 'three', 4: 'four'},
#     {'1': 'one', '2': 'two', '3': 'three', '4': 'four'},
#     range(1, 5),
#     {x for x in range(1, 5)},
# ])
# def test_count_down_good_inputs(input_argument, capfd):
#     count_down(input_argument)
#     output = capfd.readouterr()[0]
#     assert output == DEFAULT_EXPECTED_OUTPUT
#
#
# @pytest.mark.parametrize("input_argument", [
#     compress([1, 2, 3, 4], [1, 1, 1, 1]),
#     datetime(2018, 4, 21),
#     re.compile(r'\d{4}'),
# ])
# def test_count_down_bad_inputs(input_argument, capfd):
#     with pytest.raises(ValueError):
#         count_down(input_argument)
#
#
# def test_count_down_float(capfd):
#     expected = '12.34\n12.3\n12.\n12\n1\n'
#     number = 12.34
#     count_down(number)
#     output = capfd.readouterr()[0]
#     assert output == expected

#
# import pytest
#
# from wc import NinjaBelt
#
# CONGRATS_MSG = ('Congrats, you earned {score} points '
#                 'obtaining the PyBites Ninja {rank} Belt')
# NEW_SCORE_MSG = 'Set new score to {score}'
#
#
# @pytest.fixture
# def ninja():
#     return NinjaBelt()
#
#
# @pytest.fixture
# def white_belt():
#     ninja = NinjaBelt(score=10)
#     ninja._last_earned_belt = 'white'
#     return ninja
#
#
# @pytest.fixture
# def yellow_belt():
#     ninja = NinjaBelt(score=50)
#     ninja._last_earned_belt = 'yellow'
#     return ninja
#
#
# def test_initial_state(ninja):
#     assert ninja.score == 0
#     assert ninja._last_earned_belt is None
#
#
# def test_white_belt(ninja, capfd):
#     ninja.score = 20
#     assert ninja._last_earned_belt == 'white'
#     output = capfd.readouterr()[0].split('\n')
#     assert CONGRATS_MSG.format(score=20, rank='White') in output
#
#
# def test_new_score_same_belt_no_congrats_msg(white_belt, capfd):
#     assert white_belt.score == 10
#     white_belt.score = 49
#     assert white_belt._last_earned_belt == 'white'
#     output = capfd.readouterr()[0].split('\n')
#     assert NEW_SCORE_MSG.format(score=49) in output
#
#
# def test_new_score_new_belt(ninja, capfd):
#     ninja.score = 50
#     assert ninja._last_earned_belt == 'yellow'
#     output = capfd.readouterr()[0].split('\n')
#     assert CONGRATS_MSG.format(score=50, rank='Yellow') in output
#
#
# def test_higher_belt(ninja, capfd):
#     ninja.score = 177
#     assert ninja._last_earned_belt.lower() == 'green'
#     output = capfd.readouterr()[0].split('\n')
#     assert CONGRATS_MSG.format(score=177, rank='Green') in output
#
#
# def test_gt_max_score_highest_belt(ninja, capfd):
#     ninja.score = 1010
#     assert ninja._last_earned_belt.lower() == 'red'
#     output = capfd.readouterr()[0].split('\n')
#     assert CONGRATS_MSG.format(score=1010, rank='Red') in output
#
#
# def test_new_score_should_be_int(ninja):
#     with pytest.raises(ValueError, match="Score takes an int"):
#         ninja.score = 'a'
#
#
# def test_new_score_should_be_higher(yellow_belt):
#     assert yellow_belt.score == 50
#     with pytest.raises(ValueError, match="Cannot lower score"):
#         yellow_belt.score = 40
#
# from collections import Counter
# from datetime import date
# from unittest.mock import patch, MagicMock
#
# import pytest
#
# import wc
# from wc import timeit, ALERT_MSG
#
#
# @pytest.fixture()
# def clean_cache():
#     """Make sure each test starts with a clean cache dict"""
#     wc.violations = Counter()
#
#
# @patch('wc.time', MagicMock(side_effect=[0, 2]))
# def test_one_operation_within_time(clean_cache, capfd):
#     """1 operation took 2 seconds = ok"""
#     with timeit():
#         pass
#     output = capfd.readouterr()[0]
#     assert not output
#
#
# @patch('wc.time', MagicMock(side_effect=[0, 2, 0, 3]))
# def test_two_operations_one_too_long(clean_cache, capfd):
#     """2 operations, 1 took >= 3 seconds = still ok"""
#     with timeit():
#         pass
#     # this one took too long
#     with timeit():
#         pass
#     output = capfd.readouterr()[0]
#     assert not output
#
#
# @patch('wc.time', MagicMock(side_effect=[0, 2, 0, 3, 0, 4]))
# def test_three_operations_two_too_long(clean_cache, capfd):
#     """3 operations, 2 took >= 3 seconds = still ok"""
#     # Note that each timeit call takes the next 2 elements of side_effect
#     # = mocked start/end times in seconds
#     with timeit():
#         pass
#     with timeit():
#         pass
#     with timeit():
#         pass
#     output = capfd.readouterr()[0]
#     assert not output
#
#
# @patch('wc.time', MagicMock(side_effect=[0, 2, 0, 3, 0, 4, 0, 5]))
# def test_four_operations_three_took_too_long(clean_cache, capfd):
#     """4 operations, 3 tooks >= 3 seconds = NOT ok, prints ALERT"""
#     with timeit():
#         pass
#     with timeit():
#         pass
#     with timeit():
#         pass
#     with timeit():
#         pass
#     output = capfd.readouterr()[0]
#     print(f"counter: {wc.violations}")
#     assert output.strip() == ALERT_MSG
#
#
# @patch('wc.time', MagicMock(
#     side_effect=[0, 2.3, 0, 3.3, 0, 2.1, 0, 2.21]
# ))
# def test_four_operations_three_took_too_long_using_floats(clean_cache, capfd):
#
#     """4 operations, 3 tooks > 2.2 seconds = NOT ok, prints ALERT"""
#     with timeit():
#         pass
#     with timeit():
#         pass
#     with timeit():
#         pass
#     with timeit():
#         pass
#     output = capfd.readouterr()[0]
#
#
#     assert output.strip() == ALERT_MSG

#
# @patch('wc.time', MagicMock(side_effect=[0, 3, 0, 3, 0, 4, 0, 5]))
# def test_four_operations_took_too_long_but_on_two_days(clean_cache, capfd):
#     """4 tooks >= 3 seconds, but spread over 2 days = ok / no alert"""
#     # 2 violations yesterday
#     with patch('wc.get_today', return_value=date(2018, 5, 1)):
#         with timeit():
#             pass
#         with timeit():
#             pass
#     # 2 violations today
#     with patch('wc.get_today', return_value=date(2018, 5, 2)):
#         with timeit():
#             pass
#         with timeit():
#             pass
#     output = capfd.readouterr()[0]
#     assert not output
#
#
#
# from unittest.mock import patch
#
# import pytest
#
# from wc import (_get_winner, game,
#                  lose, win, tie,
#                  defeated_by,
#                  _get_computer_move)
#
#
# @pytest.fixture()
# def my_game():
#     """Initialize game and move it to point where to
#        receive first player (send) input"""
#     gen = game()
#     next(gen)
#     return gen
#
#
# @patch('wc._get_computer_move')
# def test_win(computerMoveMock, my_game, capfd):
#     computerMoveMock.return_value = 'rock'
#     my_game.send('paper')
#     output = capfd.readouterr()[0].strip()
#     assert output == win.format('paper', 'rock')
#
#
# @patch('wc._get_computer_move')
# def test_lose(computerMoveMock, my_game, capfd):
#     computerMoveMock.return_value = 'rock'
#     my_game.send('scissors')
#     output = capfd.readouterr()[0].strip()
#     assert output == lose.format('rock', 'scissors')
#
#
# @patch('wc._get_computer_move')
# def test_tie(computerMoveMock, my_game, capfd):
#     computerMoveMock.return_value = 'paper'
#     my_game.send('paper')
#     output = capfd.readouterr()[0].strip()
#     assert output == tie
#
#
# @patch('wc._get_computer_move')
# def test_invalid_choice(computerMoveMock, my_game, capfd):
#     my_game.send('spam')
#     output = capfd.readouterr()[0].strip()
#     assert 'Invalid' in output
#
#
# @pytest.mark.parametrize("player1, player2, result", [
#     ('scissors', 'paper', 'lose'),
#     ('paper', 'scissors', 'win'),
#     ('rock', 'paper', 'win'),
#     ('paper', 'rock', 'lose'),
#     ('rock', 'scissors', 'lose'),
#     ('scissors', 'rock', 'win'),
#     ('rock', 'rock', 'tie'),
#     ('scissors', 'scissors', 'tie'),
#     ('paper', 'paper', 'tie'),
# ])
# def test_get_winner(player1, player2, result):
#     assert result in _get_winner(player1, player2)
#
#
# def test_stop_iteration(my_game):
#     # 3.6 = StopIteration
#     # 3.7 = RuntimeError - see: https://bugs.python.org/issue32670
#     with pytest.raises((StopIteration, RuntimeError)):
#         my_game.send('q')
#
#
# def test_computer_move():
#     computer_moves = set()
#     for i in range(1000):
#         computer_moves.add(_get_computer_move())
#     assert computer_moves == defeated_by.keys()
#
# from copy import deepcopy
#
# import pytest
#
# from wc import (load_pycon_data,
#                    get_most_popular_talks_by_views,
#                    get_most_popular_talks_by_like_ratio,
#                    get_talks_gt_one_hour,
#                    get_talks_lt_twentyfour_min)
#
#
# @pytest.fixture(scope='module')
# def videos():
#     return load_pycon_data()
#
#
# def test_load_pycon_data(videos):
#     assert len(videos) == 147
#     assert isinstance(videos[0], tuple)
#
#
# def test_get_most_popular_talks_by_views(videos):
#     # as sort might be used in place, or any other list manipulation
#     # let's make sure we work with a copy of the module fixture
#     videos_copy = deepcopy(videos)
#     expected = ['T-TwcmT6Rcw', 'GBQAKldqgZs', 'ms29ZPUKxbU',
#                 'zJ9z6Ge-vXs', 'WiQqqB9MlkA']
#     vids = list(get_most_popular_talks_by_views(videos_copy))
#     actual = [vid.id for vid in vids[:5]]
#     assert expected == actual
#
#
# def test_get_most_popular_talks_by_like_ratio(videos):
#     # same here: let's use a local copy of videos
#     videos_copy = deepcopy(videos)
#     vids = list(get_most_popular_talks_by_like_ratio(videos_copy))
#     expected = ['8OoR-P6wE0M', 'h-38HZqanJs', 'C7ZhMnfUKIA',
#                 'GmbaKdd6o6A', '3EXvR1shVFQ']
#     actual = [vid.id for vid in vids[:5]]
#     assert expected == actual
#
#
# def test_get_talks_gt_one_hour(videos):
#     vids = get_talks_gt_one_hour(videos)
#     assert vids[0].id == '0hsKLYfyQZc'
#     assert vids[-1].id == 'ZwvjtCjimiw'
#     assert len(vids) == 35
#
#
# def test_get_talks_lt_twentyfour_min(videos):
#     vids = get_talks_lt_twentyfour_min(videos)
#     assert vids[0].id == 'zQeYx87mfyw'
#     assert vids[-1].id == 'TcHkkzWBMKY'
#     assert len(vids) == 12
#
# from wc import print_sequence_route
#
# small_grid = """
# 21 - 22 - 23 - 24 - 25
#  |
# 20    7 -  8 -  9 - 10
#  |    |              |
# 19    6    1 -  2   11
#  |    |         |    |
# 18    5 -  4 -  3   12
#  |                   |
# 17 - 16 - 15 - 14 - 13
# """
#
#
# def test_print_sequence_route_small_grid(capfd):
#     expected = """1 2 ⇓
#     3 ⇐
#     4 5 ⇑
#     6 7 ⇒
#     8 9 10 ⇓
#     11 12 13 ⇐
#     14 15 16 17 ⇑
#     18 19 20 21 ⇒
#     22 23 24 25""".splitlines()
#
#     print_sequence_route(small_grid)
#     actual = capfd.readouterr()[0].splitlines()
#
#     assert len(actual) == len(expected)
#
#     for i, j in zip(actual, expected):
#         assert i.strip() == j.strip()
#
#
# intermediate_grid = """
# 43 - 44 - 45 - 46 - 47 - 48 - 49
#  |
# 42   21 - 22 - 23 - 24 - 25 - 26
#  |    |                        |
# 41   20    7 -  8 -  9 - 10   27
#  |    |    |              |    |
# 40   19    6    1 -  2   11   28
#  |    |    |         |    |    |
# 39   18    5 -  4 -  3   12   29
#  |    |                   |    |
# 38   17 - 16 - 15 - 14 - 13   30
#  |                             |
# 37 - 36 - 35 - 34 - 33 - 32 - 31
# """
#
#
# def test_print_sequence_route_intermediate_grid(capfd):
#     expected = """1 2 ⇓
#     3 ⇐
#     4 5 ⇑
#     6 7 ⇒
#     8 9 10 ⇓
#     11 12 13 ⇐
#     14 15 16 17 ⇑
#     18 19 20 21 ⇒
#     22 23 24 25 26 ⇓
#     27 28 29 30 31 ⇐
#     32 33 34 35 36 37 ⇑
#     38 39 40 41 42 43 ⇒
#     44 45 46 47 48 49""".splitlines()
#
#     print_sequence_route(intermediate_grid)
#     actual = capfd.readouterr()[0].splitlines()
#
#     assert len(actual) == len(expected)
#
#     for i, j in zip(actual, expected):
#         assert i.strip() == j.strip()
#
#
# big_grid = """
# 73 - 74 - 75 - 76 - 77 - 78 - 79 - 80 - 81
#  |
# 72   43 - 44 - 45 - 46 - 47 - 48 - 49 - 50
#  |    |                                  |
# 71   42   21 - 22 - 23 - 24 - 25 - 26   51
#  |    |    |                        |    |
# 70   41   20    7 -  8 -  9 - 10   27   52
#  |    |    |    |              |    |    |
# 69   40   19    6    1 -  2   11   28   53
#  |    |    |    |         |    |    |    |
# 68   39   18    5 -  4 -  3   12   29   54
#  |    |    |                   |    |    |
# 67   38   17 - 16 - 15 - 14 - 13   30   55
#  |    |                             |    |
# 66   37 - 36 - 35 - 34 - 33 - 32 - 31   56
#  |                                       |
# 65 - 64 - 63 - 62 - 61 - 60 - 59 - 58 - 57
# """
#
#
# def test_print_sequence_route_big_grid(capfd):
#     expected = """1 2 ⇓
#     3 ⇐
#     4 5 ⇑
#     6 7 ⇒
#     8 9 10 ⇓
#     11 12 13 ⇐
#     14 15 16 17 ⇑
#     18 19 20 21 ⇒
#     22 23 24 25 26 ⇓
#     27 28 29 30 31 ⇐
#     32 33 34 35 36 37 ⇑
#     38 39 40 41 42 43 ⇒
#     44 45 46 47 48 49 50 ⇓
#     51 52 53 54 55 56 57 ⇐
#     58 59 60 61 62 63 64 65 ⇑
#     66 67 68 69 70 71 72 73 ⇒
#     74 75 76 77 78 79 80 81 """.splitlines()
#
#     print_sequence_route(big_grid)
#     actual = capfd.readouterr()[0].splitlines()
#
#     assert len(actual) == len(expected)
#
#     for i, j in zip(actual, expected):
#         assert i.strip() == j.strip()
#
# from typing.re import Pattern
#
# import pytest
#
# from wc import (Validator,
#                                 parse_social_platforms_string,
#                                 validate_username)
#
#
# def test_parse_social_platforms_string():
#     platforms = parse_social_platforms_string()
#     assert len(platforms) == 3
#     assert all([type(nw) == Validator for nw in platforms.values()])
#     twitter = platforms.get('Twitter')
#     assert type(twitter.range) == range  # range upper limit = exclusive!
#     assert isinstance(twitter.regex, Pattern)  # nope, no regex here ;)
#
#
# def test_validate_username_wrong_validator():
#     with pytest.raises(ValueError):
#         validate_username('Github', 'bob')
#
#
# def test_validate_username_twitter_range():
#     assert validate_username('Twitter', 'a')
#     assert not validate_username('Twitter', '')
#     assert not validate_username('Twitter', 'a'*16)
#
#
# def test_validate_username_twitter_regex():
#     assert validate_username('Twitter', 'bob')
#     assert validate_username('Twitter', 'boB123')
#     assert validate_username('Twitter', 'bo__89A')
#     assert not validate_username('Twitter', 'bob-123')
#     assert not validate_username('Twitter', 'bob@PyBites')
#     assert not validate_username('Twitter', 'bob.')
#
#
# def test_validate_username_facebook_range():
#     assert validate_username('Facebook', 'abc123')
#     assert not validate_username('Facebook', 'bob')
#     assert not validate_username('Facebook', 'a'*51)
#
#
# def test_validate_username_facebook_regex():
#     assert validate_username('Facebook', 'bobb.')
#     assert validate_username('Facebook', 'bob.PyBites')
#     assert validate_username('Facebook', 'aAbB123')
#     assert not validate_username('Facebook', 'bobb,')
#     assert not validate_username('Facebook', 'bob$56')
#     assert not validate_username('Facebook', 'bob123_')
#
#
# def test_validate_username_reddit_range():
#     assert validate_username('Reddit', 'abc')
#     assert not validate_username('Reddit', 'ab')
#     assert not validate_username('Reddit', 'a'*21)
#
#
# def test_validate_username_reddit_regex():
#     assert validate_username('Reddit', 'bob_PyBites')
#     assert validate_username('Reddit', '-123ABC')
#     assert validate_username('Reddit', '123-abc__')
#     assert not validate_username('Reddit', 'bobb.')
#     assert not validate_username('Reddit', 'bob@PyBites')
#     assert not validate_username('Reddit', 'bob$56')
#
# import pytest
#
# from wc import password_complexity
#
#
# @pytest.mark.parametrize("arg, expected", [
#     ('abc', 0),
#     ('ABC', 0),
#     ('123', 0),
#     ('abc1', 1),
#     ('ABC1', 1),
#     ('@', 1),
#     ('aA@', 2),
#     ('aA1@', 3),
#     ('aA1@1224', 4),  # repeated 2
#     ('aA1@1234', 5),
#     ('aaaabbbbc', 1),
#     ('abcdabcd', 2),
#     ('Abcdabcd', 3),
#     ('Abcdabc$', 4),
#     ('Abcdab1$', 5),
#     ('Abcdaac$', 3),
#     ('123$abc', 2),
#     ('123$abC', 3),
#     ('123$abcd', 4),
#     ('123$abC1', 5),
#     ('123$abb1', 3),
#     ('123$Abb1', 4),
#     ('123$Abc1', 5),
#     ('@@@@@@@@@@', 2),
#     ('@$@$@$@$@$', 3),
# ])
# def test_password_complexity(arg, expected):
#     assert password_complexity(arg) == expected

#
# from wc import (characters,
#                     most_popular_characters,
#                     max_and_min_years_new_characters,
#                     get_percentage_female_characters)
#
# half_size = int(len(characters)/2)
#
# half_characters = characters[:half_size]
#
#
# def test_most_popular_characters():
#     actual = most_popular_characters()
#     expected = ['Spider-Man', 'Captain America', 'Wolverine',
#                 'Iron Man', 'Thor']
#     assert actual == expected
#
#
# def test_max_and_min_years_new_characters():
#     actual = max_and_min_years_new_characters()
#     expected = ('1993', '1958')
#     assert actual == expected
#
#
# def test_get_percentage_female_characters():
#     actual = get_percentage_female_characters()
#     expected = 24.72
#     assert actual == expected
#
#
# def test_most_popular_characters_smaller_data_set_and_top_2():
#     expected = ['Spider-Man', 'Captain America']
#     actual = most_popular_characters(half_characters, top=2)
#     assert actual == expected
#
#
# def test_max_and_min_years_new_characters_smaller_data_set():
#     expected = ('1992', '1959')
#     actual = max_and_min_years_new_characters(half_characters)
#     assert actual == expected
#
#
# def test_get_percentage_female_characters_smaller_data_set():
#     actual = get_percentage_female_characters(half_characters)
#     expected = 28.73
#     assert actual == expected
#
# from wc import what_means_emoji, find_emoji
#
#
# def test_what_means_emoji_found():
#     what_means_emoji('🐶').lower() == 'dog face'
#     what_means_emoji('🏋').lower() == 'weight lifter'
#     what_means_emoji('🌇').lower() == 'sunset over buildings'
#
#
# def test_what_means_emoji_not_found():
#     assert what_means_emoji('aaa').lower() == 'not found'
#
#
# def test_find_matches(capfd):
#     find_emoji('sun')
#     output = capfd.readouterr()[0].lower()
#     # some of the results you should get back
#     assert 'sunrise' in output
#     assert '🌅' in output
#     assert 'sunset over buildings' in output
#     assert '🌇' in output
#     assert 'sun with face' in output
#     assert '🌻' in output
#
#
# def test_find_no_match(capfd):
#     find_emoji('awesome')
#     output = capfd.readouterr()[0].lower()
#     assert not output.strip() or 'no matches' in output.lower()
#
# import pytest
#
# from wc import output, sysinfo_scrape
#
# debian = """
#          _,met$$$$$gg.           mohh@SERENiTY
#       ,g$$$$$$$$$$$$$$$P.        OS: Mint 19 tara
#     ,g$$P""       ""'Y$$.".      Kernel: x86_64 Linux 4.15.0-34-generic
#    ,$$P'              '$$$.      Uptime: 1d 2h 50m
#   ',$$P       ,ggs.     '$$b:    Packages: 2352
#   'd$$'     ,$P"'   .    $$$     Shell: zsh 5.4.2
#    $$P      d$'     ,    $$P     Resolution: 1366x768
#    $$:      $$.   -    ,d$$'     DE: Cinnamon 3.8.9
#    $$\;      Y$b._   _,d$P'      WM: Muffin
#    Y$$.    '.'"Y$$$$P"'          WM Theme: Linux Mint (Mint-Y)
#    '$$b      "-.__               GTK Theme: Mint-Y [GTK2/3]
#     'Y$$                         Icon Theme: Mint-Y
#      'Y$$.                       Font: Noto Sans 9
#        '$$b.                     CPU: AMD A10-7400P Radeon R6, 10 Compute Cores 4C+6G @ 4x 2.5GHz [101.0°C]
#          'Y$$b.                  GPU: AMD KAVERI (DRM 2.50.0 / 4.15.0-34-generic, LLVM 6.0.0)
#             '"Y$b._              RAM: 2429MiB / 6915MiB
#                 '"'""
# """
# mac = """
#                 -/+:.          ejo@BlackOil
#                :++++.          OS: 64bit Mac OS X 10.13.6 17G65
#               /+++/.           Kernel: x86_64 Darwin 17.7.0
#       .:-::- .+/:-''.::-       Uptime: 1d 49m
#    .:/++++++/::::/++++++/:'    Packages: 236
#  .:///////////////////////:'   Shell: bash 4.4.23
#  ////////////////////////'     Resolution: 2560x1600
# -+++++++++++++++++++++++'      DE: Aqua
# /++++++++++++++++++++++/       WM: Quartz Compositor
# /sssssssssssssssssssssss.      WM Theme: Blue
# :ssssssssssssssssssssssss-     Font: SourceCodePro-Medium
#  osssssssssssssssssssssssso/'  CPU: Intel Core i7-4980HQ @ 2.80GHz
#  'syyyyyyyyyyyyyyyyyyyyyyyy+'  GPU: Intel Iris Pro / NVIDIA GeForce GT 750M
#   'ossssssssssssssssssssss/    RAM: 9960MiB / 16384MiB
#     :ooooooooooooooooooo+.
#      ':+oo+/:-..-:/+o+/-
# """
#
#
# @pytest.fixture(scope="module")
# def sysinfo():
#     """Make a module scope sysinfo object"""
#     return sysinfo_scrape(output)
#
#
# def test_sysinfo_scrape_type(sysinfo):
#     """Test for proper object"""
#     assert isinstance(sysinfo, dict)
#
#
# def test_sysinfo_scrape_name(sysinfo):
#     """Test for inclusion of the 'Name' key"""
#     assert sysinfo["Name"] == "mohh@SERENiTY"
#
#
# def test_sysinfo_scrape_length(sysinfo):
#     """Test for correct amount of entries"""
#     assert len(sysinfo) == 16
#
#
# def test_sysinfo_scrape_keys(sysinfo):
#     """Test for the proper keys"""
#     expected = [
#         'Name', 'OS', 'Kernel', 'Uptime', 'Packages', 'Shell',
#         'Resolution', 'DE', 'WM', 'WM Theme', 'GTK Theme', 'Icon Theme',
#         'Font', 'CPU', 'GPU', 'RAM'
#     ]
#     assert list(sysinfo.keys()) == expected
#
#
# def test_sysinfo_scrape_values(sysinfo):
#     """Test for the proper values"""
#     expected = [
#         'mohh@SERENiTY', 'Mint 19 tara', 'x86_64 Linux 4.15.0-34-generic',
#         '1d 4m', '2351', 'zsh 5.4.2', '1366x768', 'Cinnamon 3.8.9', 'Muffin',
#         'Linux Mint (Mint-Y)', 'Mint-Y [GTK2/3]', 'Mint-Y', 'Noto Sans 9',
#         'AMD A10-7400P Radeon R6, 10 Compute Cores 4C+6G @ 4x 2.5GHz [101.0°C]',
#         'AMD KAVERI (DRM 2.50.0 / 4.15.0-34-generic, LLVM 6.0.0)',
#         '1886MiB / 6915MiB'
#     ]
#     assert list(sysinfo.values()) == expected
#
#
# def test_sysinfo_scrape_debian():
#     """Test to see if it works with different distro logos"""
#     sysinfo = sysinfo_scrape(debian)
#     assert sysinfo["Resolution"] == "1366x768"
#
#
# def test_sysinfo_scrape_mac():
#     """Test to see if it works with different distro logos"""
#     sysinfo = sysinfo_scrape(mac)
#     assert sysinfo["Name"] == "ejo@BlackOil"
#
# import pytest
# from random import sample, seed
#
# from wc import two_sums
#
# NUMBERS = [
#     2202, 9326, 1034, 4180, 1932, 8118, 7365, 7738, 6220, 3440, 1538, 7994, 465,
#     6387, 7091, 9953, 35, 7298, 4364, 3749, 9686, 1675, 5201, 502, 366, 417,
#     8871, 151, 6246, 3549, 6916, 476, 8645, 3633, 7175, 8124, 9059, 3819, 5664,
#     3783, 3585, 7531, 4748, 353, 6819, 9117, 1639, 3046, 4857, 1981]
#
#
# def test_two_sums():
#     """Test of the example given in the description"""
#     numbers = [3, 10, 14, 8, 15, 5, 16, 13, 9, 2]
#     expected = (2, 6)
#     target = 30
#     result = two_sums(numbers, target)
#     assert result == expected
#
#
# @pytest.mark.parametrize("target, expected", [
#     (10093, (2, 36)),
#     (7067, (27, 30)),
#     (11261, (0, 36)),
#     (11350, (37, 41)),
#     (5224, (31, 42)),
#     (2934785974, None),
# ])
# def test_two_sums_param(target, expected):
#     result = two_sums(NUMBERS, target)
#     assert result == expected
#
#
# def test_two_sums_random():
#     seed(1)
#     numbers = sample(range(1, 1_000_000), 1_000)
#     picked = sample(numbers, 2)
#     index1 = numbers.index(picked[0])
#     index2 = numbers.index(picked[1])
#     ordered = sorted([index1, index2])
#     expected = ordered[0], ordered[1]
#     target = sum(picked)
#     result = two_sums(numbers, target)
#     assert result == expected
#
#
# def test_two_sums_none():
#     result = two_sums(NUMBERS, 7000)
#     assert result is None
#
# import datetime
#
# from wc import extract_dates, calculate_streak
#
#
# def test_extract_dates():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-10 | pcc        | 1       |
#     | 2018-11-09 | 100d       | 1       |
#     | 2018-11-07 | 100d       | 2       |
#     | 2018-10-23 | pcc        | 1       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-05 | bite       | 1       |
#     | 2018-09-21 | bite       | 4       |
#     | 2018-09-18 | bite       | 2       |
#     | 2018-09-18 | bite       | 4       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     assert len(dates) == 8  # one less = deduped 2018-09-18
#     assert datetime.date(2018, 9, 18) in dates
#     assert datetime.date(2018, 10, 23) in dates
#     assert datetime.date(2018, 11, 9) in dates
#
#
# def test_streak_of_0_days():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-10 | pcc        | 1       |
#     | 2018-11-09 | 100d       | 1       |
#     | 2018-11-07 | 100d       | 2       |
#     | 2018-10-23 | pcc        | 1       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-05 | bite       | 1       |
#     | 2018-09-21 | bite       | 4       |
#     | 2018-09-18 | bite       | 2       |
#     | 2018-09-18 | bite       | 4       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 0
#
#
# def test_streak_of_1_day_can_still_make_today():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-11 | pcc        | 1       |
#     | 2018-11-09 | 100d       | 1       |
#     | 2018-11-07 | 100d       | 2       |
#     | 2018-10-23 | pcc        | 1       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-05 | bite       | 1       |
#     | 2018-09-21 | bite       | 4       |
#     | 2018-09-18 | bite       | 2       |
#     | 2018-09-18 | bite       | 4       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 1
#
#
# def test_streak_of_1_day_thanks_to_todays_progress():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-12 | pcc        | 1       |
#     | 2018-11-09 | 100d       | 1       |
#     | 2018-11-07 | 100d       | 2       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-05 | bite       | 1       |
#     | 2018-09-21 | bite       | 4       |
#     | 2018-09-18 | bite       | 2       |
#     | 2018-09-16 | bite       | 4       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 1
#
#
# def test_streak_of_3_days():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-12 | pcc        | 1       |
#     | 2018-11-11 | 100d       | 1       |
#     | 2018-11-10 | 100d       | 2       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-15 | pcc        | 1       |
#     | 2018-10-05 | bite       | 1       |
#     | 2018-09-21 | bite       | 4       |
#     | 2018-09-18 | bite       | 2       |
#     | 2018-09-16 | bite       | 4       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 3
#
#
# def test_streak_of_10_days():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-11 | pcc        | 1       |
#     | 2018-11-10 | 100d       | 1       |
#     | 2018-11-09 | 100d       | 2       |
#     | 2018-11-08 | pcc        | 1       |
#     | 2018-11-07 | pcc        | 1       |
#     | 2018-11-06 | bite       | 1       |
#     | 2018-11-05 | bite       | 4       |
#     | 2018-11-04 | bite       | 2       |
#     | 2018-11-03 | bite       | 4       |
#     | 2018-11-02 | 100d       | 2       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 10
#
#
# def test_streak_of_almost_10_days_but_gap_so_only_5_days():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-11 | pcc        | 1       |
#     | 2018-11-10 | 100d       | 1       |
#     | 2018-11-09 | 100d       | 2       |
#     | 2018-11-08 | pcc        | 1       |
#     | 2018-11-07 | pcc        | 1       |
#     | 2018-11-05 | bite       | 4       |
#     | 2018-11-04 | bite       | 2       |
#     | 2018-11-03 | bite       | 4       |
#     | 2018-11-02 | 100d       | 2       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 5
#
#
# def test_streak_of_5_days_dates_out_of_order():
#     data = """
#     +------------+------------+---------+
#     | date       | activity   | count   |
#     |------------+------------+---------|
#     | 2018-11-11 | pcc        | 1       |
#     | 2018-11-07 | pcc        | 1       |
#     | 2018-11-09 | 100d       | 2       |
#     | 2018-11-10 | 100d       | 1       |
#     | 2018-11-08 | pcc        | 1       |
#     +------------+------------+---------+
#     """
#     dates = extract_dates(data)
#     streak = calculate_streak(dates)
#     assert streak == 5
#
# import datetime
#
# import pytest
#
# from wc import STATION
# from wc import high_low_record_breakers_for_2015 as hl_2015
#
#
# @pytest.fixture(scope="module")
# def high_low():
#     return hl_2015()
#
#
# def test_for_correct_return_of_hl_2015(high_low):
#     assert len(high_low) == 2
#     assert isinstance(high_low[0], STATION)
#     assert isinstance(high_low[1], STATION)
#
#
# def test_high_hl_2015(high_low):
#     high = high_low[0]
#     assert high.ID == "USW00014853"
#     assert high.Date == datetime.date(2015, 7, 29)
#     assert high.Value == 36.1
#
#
# def test_low_hl_2015(high_low):
#     low = high_low[1]
#     assert low.ID == "USW00094889"
#     assert low.Date == datetime.date(2015, 2, 20)
#     assert low.Value == -34.3
#
# from decimal import Decimal
#
# import pytest
#
# from wc import IntList
#
#
# @pytest.fixture()
# def list1():
#     return IntList([1, 3, 5])
#
#
# @pytest.fixture()
# def list2():
#     return IntList([2, 3, 4, 5, 7])
#
#
# def test_mean_median_start_first_instance(list1):
#     assert list1.mean == 3
#     assert list1.median == 3
#
#
# def test_append_and_new_stats_first_instance(list1):
#     list1.append(7)
#     assert list1.mean == 4
#     assert list1.median == 4
#
#
# def test_mean_median_start_second_instance(list2):
#     assert list2.mean == 4.2
#     assert list2.median == 4
#
#
# def test_append_and_new_stats_second_instance(list2):
#     list2.append(9.0)  # float ok too
#     list2.append(Decimal(11))  # decimal ok too
#     assert round(list2.mean, 2) == 5.86
#     assert list2.median == 5
#
#
# @pytest.mark.parametrize("arg", ['a', ['a'], {'a': 1}])
# def test_cannot_append_non_int_values(list1, list2, arg):
#     for instance in (list1, list2):
#         with pytest.raises(TypeError):
#             instance.append(arg)
#
#
# def test_cannot_append_non_int_values_via_overloading(list1):
#     with pytest.raises(TypeError):
#         list1 + ['a']
#
#
# def test_cannot_append_non_int_values_via_inplace_overloading(list2):
#     with pytest.raises(TypeError):
#         list2 += ['a']
#
#
# def test_can_append_list_of_ints(list1):
#     try:
#         list1 += [1, 2, 3]
#     except Exception as exc:
#         pytest.fail(exc)
#     assert list1 == [1, 3, 5, 1, 2, 3]
#
#
# def test_dunder_add(list1):
#     new_list = list1 + [1, 2, 3]
#     assert new_list == [1, 3, 5, 1, 2, 3]
#
# import pytest
#
# from wc import get_winner
#
# PLAYERS = ("Rock Gun Lightning Devil Dragon Water Air Paper Sponge "
#            "Wolf Tree Human Snake Scissors Fire").split()
#
#
# @pytest.mark.parametrize("args", [('Rock', 'blabla'),
#                                   ('blabla', 'Rock')])
# def test_bad_inputs(args):
#     with pytest.raises(ValueError):
#         get_winner(*args)
#
#
# @pytest.mark.parametrize("player", PLAYERS)
# def test_ties(player):
#     assert get_winner(player, player) == 'Tie'
#
#
# # all 105 outcomes
# # http://www.umop.com/rps15.htm
#
# def test_rock_pounds_out_fire():
#     assert get_winner('Rock', 'Fire') == 'Rock'
#
#
# @pytest.mark.parametrize("player", ['Scissors', 'Snake', 'Human',
#                                     'Wolf', 'Sponge'])
# def test_rock_crushes_scissors_snake_human_wolf_and_sponge(player):
#     assert get_winner('Rock', player) == 'Rock'
#
#
# def test_rock_blocks_growth_of_tree():
#     assert get_winner('Rock', 'Tree') == 'Rock'
#
#
# def test_fire_melts_scissors():
#     assert get_winner('Fire', 'Scissors') == 'Fire'
#
#
# @pytest.mark.parametrize("player", ['Paper', 'Snake', 'Human',
#                                     'Tree', 'Wolf', 'Sponge'])
# def test_fire_burns_paper_snake_human_tree_wolf_and_sponge(player):
#     assert get_winner('Fire', player) == 'Fire'
#
#
# def test_scissors_swish_through_air():
#     assert get_winner('Scissors', 'Air') == 'Scissors'
#
#
# def test_scissors_carve_tree():
#     assert get_winner('Scissors', 'Tree') == 'Scissors'
#
#
# @pytest.mark.parametrize("player", ['Paper', 'Snake', 'Human',
#                                     'Wolf', 'Sponge'])
# def test_scissors_cut_paper_snake_human_wolf_and_spnge(player):
#     assert get_winner('Scissors', player) == 'Scissors'
#
#
# @pytest.mark.parametrize("player", ['Human', 'Wolf'])
# def test_snake_bites_human_and_wolf(player):
#     assert get_winner('Snake', player) == 'Snake'
#
#
# def test_snake_swallows_sponge():
#     assert get_winner('Snake', 'Sponge') == 'Snake'
#
#
# @pytest.mark.parametrize("player", ['Tree', 'Paper'])
# def test_snake_nests_in_tree_and_paper(player):
#     assert get_winner('Snake', player) == 'Snake'
#
#
# def test_snake_breathes_air():
#     assert get_winner('Snake', 'Air') == 'Snake'
#
#
# def test_snake_drinks_water():
#     assert get_winner('Snake', 'Water') == 'Snake'
#
#
# def test_human_plants_tree():
#     assert get_winner('Human', 'Tree') == 'Human'
#
#
# def test_human_tames_wolf():
#     assert get_winner('Human', 'Wolf') == 'Human'
#
#
# def test_human_cleans_with_sponge():
#     assert get_winner('Human', 'Sponge') == 'Human'
#
#
# def test_human_writes_paper():
#     assert get_winner('Human', 'Paper') == 'Human'
#
#
# def test_human_breathes_air():
#     assert get_winner('Human', 'Air') == 'Human'
#
#
# def test_human_drinks_water():
#     assert get_winner('Human', 'Water') == 'Human'
#
#
# def test_human_slays_dragon():
#     assert get_winner('Human', 'Dragon') == 'Human'
#
#
# @pytest.mark.parametrize("player", ['Wolf', 'Dragon'])
# def test_tree_shelters_wolf_and_dragon(player):
#     assert get_winner('Tree', player) == 'Tree'
#
#
# def test_tree_outlives_sponge():
#     assert get_winner('Tree', 'Sponge') == 'Tree'
#
#
# def test_tree_becomes_paper():
#     assert get_winner('Tree', 'Paper') == 'Tree'
#
#
# def test_tree_produces_air():
#     assert get_winner('Tree', 'Air') == 'Tree'
#
#
# def test_tree_drinks_water():
#     assert get_winner('Tree', 'Water') == 'Tree'
#
#
# def test_tree_imprisons_devil():
#     assert get_winner('Tree', 'Devil') == 'Tree'
#
#
# @pytest.mark.parametrize("player", ['Sponge', 'Paper'])
# def test_wolf_chews_up_sponge_and_paper(player):
#     assert get_winner('Wolf', player) == 'Wolf'
#
#
# def test_wolf_breathes_air():
#     assert get_winner('Wolf', 'Air') == 'Wolf'
#
#
# def test_wolf_drinks_water():
#     assert get_winner('Wolf', 'Water') == 'Wolf'
#
#
# @pytest.mark.parametrize("player", ['Dragon', 'Lightning'])
# def test_wolf_outruns_dragon_and_lightning(player):
#     assert get_winner('Wolf', player) == 'Wolf'
#
#
# def test_wolf_bites_devils_heiny():
#     assert get_winner('Wolf', 'Devil') == 'Wolf'
#
#
# def test_sponge_soaks_paper():
#     assert get_winner('Sponge', 'Paper') == 'Sponge'
#
#
# def test_sponge_uses_air_pockets():
#     assert get_winner('Sponge', 'Air') == 'Sponge'
#
#
# def test_sponge_absorbs_water():
#     assert get_winner('Sponge', 'Water') == 'Sponge'
#
#
# @pytest.mark.parametrize("player", ['Devil', 'Dragon'])
# def test_sponge_cleanses_devil_and_dragon(player):
#     assert get_winner('Sponge', player) == 'Sponge'
#
#
# def test_sponge_cleans_guns():
#     assert get_winner('Sponge', 'Gun') == 'Sponge'
#
#
# def test_sponge_conducts_lightning():
#     assert get_winner('Sponge', 'Lightning') == 'Sponge'
#
#
# def test_paper_fans_air():
#     assert get_winner('Paper', 'Air') == 'Paper'
#
#
# def test_paper_covers_rock():
#     assert get_winner('Paper', 'Rock') == 'Paper'
#
#
# def test_paper_floats_on_water():
#     assert get_winner('Paper', 'Water') == 'Paper'
#
#
# @pytest.mark.parametrize("player", ['Devil', 'Dragon'])
# def test_paper_rebukes_devil(player):
#     assert get_winner('Paper', player) == 'Paper'
#
#
# def test_paper_outlaws_gun():
#     assert get_winner('Paper', 'Gun') == 'Paper'
#
#
# def test_paper_defines_lightning():
#     assert get_winner('Paper', 'Lightning') == 'Paper'
#
#
# def test_air_blows_out_fire():
#     assert get_winner('Air', 'Fire') == 'Air'
#
#
# def test_air_erodes_rock():
#     assert get_winner('Air', 'Rock') == 'Air'
#
#
# def test_air_evaporates_water():
#     assert get_winner('Air', 'Water') == 'Air'
#
#
# def test_air_chokes_devil():
#     assert get_winner('Air', 'Devil') == 'Air'
#
#
# def test_air_tarnishes_gun():
#     assert get_winner('Air', 'Gun') == 'Air'
#
#
# def test_air_freezes_dragon():
#     assert get_winner('Air', 'Dragon') == 'Air'
#
#
# def test_air_creates_lightningj():
#     assert get_winner('Air', 'Lightning') == 'Air'
#
#
# @pytest.mark.parametrize("player", ['Devil', 'Dragon'])
# def test_water_drowns_devil_and_dragon(player):
#     assert get_winner('Water', player) == 'Water'
#
#
# def test_water_erodes_rock():
#     assert get_winner('Water', 'Rock') == 'Water'
#
#
# def test_water_puts_out_fire():
#     assert get_winner('Water', 'Fire') == 'Water'
#
#
# @pytest.mark.parametrize("player", ['Scissors', 'Gun'])
# def test_water_rusts_scissors_and_gun(player):
#     assert get_winner('Water', player) == 'Water'
#
#
# def test_water_conducts_lightning():
#     assert get_winner('Water', 'Lightning') == 'Water'
#
#
# def test_dragon_commands_devil():
#     assert get_winner('Dragon', 'Devil') == 'Dragon'
#
#
# @pytest.mark.parametrize("player", ['Lightning', 'Fire'])
# def test_dragon_breathes_lightning_and_fire(player):
#     assert get_winner('Dragon', player) == 'Dragon'
#
#
# def test_dragon_rests_on_rock():
#     assert get_winner('Dragon', 'Rock') == 'Dragon'
#
#
# @pytest.mark.parametrize("player", ['Scissors', 'Gun'])
# def test_dragon_is_immune_to_scissors_and_gun(player):
#     assert get_winner('Dragon', player) == 'Dragon'
#
#
# def test_dragon_spawns_snake():
#     assert get_winner('Dragon', 'Snake') == 'Dragon'
#
#
# def test_devil_hurls_rocks():
#     assert get_winner('Devil', 'Rock') == 'Devil'
#
#
# def test_devil_breaths_fire():
#     assert get_winner('Devil', 'Fire') == 'Devil'
#
#
# @pytest.mark.parametrize("player", ['Scissors', 'Gun'])
# def test_devil_is_immune_to_scissors_and_gun(player):
#     assert get_winner('Devil', player) == 'Devil'
#
#
# def test_devil_casts_lightning():
#     assert get_winner('Devil', 'Lightning') == 'Devil'
#
#
# def test_devil_eats_snake():
#     assert get_winner('Devil', 'Snake') == 'Devil'
#
#
# def test_devil_possesses_human():
#     assert get_winner('Devil', 'Human') == 'Devil'
#
#
# @pytest.mark.parametrize("player", ['Gun', 'Scissors'])
# def test_lightning_melts_gun_and_scissors(player):
#     assert get_winner('Lightning', player) == 'Lightning'
#
#
# @pytest.mark.parametrize("player", ['Rock', 'Tree'])
# def test_lightning_splits_rocks_and_trees(player):
#     assert get_winner('Lightning', player) == 'Lightning'
#
#
# def test_lightning_starts_fire():
#     assert get_winner('Lightning', 'Fire') == 'Lightning'
#
#
# @pytest.mark.parametrize("player", ['Snake', 'Human'])
# def test_lightning_strikes_snake_and_human(player):
#     assert get_winner('Lightning', player) == 'Lightning'
#
#
# @pytest.mark.parametrize("player", ['Rock', 'Tree', 'Fire'])
# def test_gun_targets_rock_tree_and_fire(player):
#     assert get_winner('Gun', player) == 'Gun'
#
#
# def test_gun_outclasses_scissors():
#     assert get_winner('Gun', 'Scissors') == 'Gun'
#
#
# @pytest.mark.parametrize("player", ['Snake', 'Human', 'Wolf'])
# def test_gun_shoots_snake_human_and_wolf(player):
#     assert get_winner('Gun', player) == 'Gun'
#
# import os
# import sys
# from pathlib import Path
# import subprocess
#
# import pytest
#
# # no need to import make_html_links as we call links.py from CLI!
#
# TMP = Path(os.getenv("TMP", "/tmp"))
# SCRIPT = 'links.py'
# MY_CODE = Path(__file__).parent / SCRIPT
#
#
# # https://docs.pytest.org/en/latest/tmpdir.html#the-tmpdir-factory-fixture
#
# @pytest.fixture
# def my_file(tmp_path):
#     f = tmp_path / "some_file.txt"
#     return f
#
#
# def _create_and_verify_links(my_file, lines, expected_links):
#     my_file.write_bytes(b'\n'.join(lines))
#     cmd = [sys.executable, str(MY_CODE)]
#     with my_file.open('rb') as f:
#         output = subprocess.check_output(cmd, stdin=f).splitlines()
#     assert all(link in output for link in expected_links)
#
#
# def test_make_html_links_first_data_set(my_file):
#     lines = [b"https://www.python.org, Python Homepage",
#              b"bad data,blabla,123",
#              (b"https://pybit.es/generators.html , "
#               b"Generators are Awesome "),
#              b"more bad data"]
#
#     expected_links = [(b'<a href="https://www.python.org" target="_blank">'
#                        b'Python Homepage</a>'),
#                       (b'<a href="https://pybit.es/generators.html">'
#                        b'Generators are Awesome</a>')]
#
#     _create_and_verify_links(my_file, lines, expected_links)
#
#
# def test_make_html_links_second_data_set(my_file):
#     lines = [b"bogus data, again",
#              b"https://codechalleng.es/bites/ , Bites of Py",
#              (b"https://stackoverflow.com/a/12927564,How to capture"
#               b" subprocess.call stdout"),
#              b"https://pybit.es/,Our labor of love",
#              b"https://pybit.es/pages/about.html, About Us",
#              b"https://nu.nl, Dutch news site",
#              b"And some more bad data !!"]
#
#     expected_links = [(b'<a href="https://codechalleng.es/bites/">'
#                        b'Bites of Py</a>'),
#                       (b'<a href="https://stackoverflow.com/a/12927564" '
#                        b'target="_blank">How to capture subprocess.call '
#                        b'stdout</a>'),
#                       b'<a href="https://pybit.es/">Our labor of love</a>',
#                       (b'<a href="https://pybit.es/pages/about.html">'
#                        b'About Us</a>'),
#                       (b'<a href="https://nu.nl" target="_blank">'
#                        b'Dutch news site</a>')]
#
#     _create_and_verify_links(my_file, lines, expected_links)
#
# import pytest
#
# from wc import Ninja, Rankings, bites, names
#
# more_names = [
#     ("rey", 287),
#     ("bob", 293),
#     ("dan", 296),
#     ("darren", 298),
#     ("david", 313),
#     ("sebastian", 323),
#     ("ed", 368),
#     ("veronica", 410),
#     ("valentine", 441),
#     ("tyler", 450),
#     ("steve", 468),
#     ("doug", 469),
#     ("noah", 470),
# ]
# FIRST_NINJAS = [Ninja(*ninja) for ninja in zip(names, bites)]
# SECOND_NINJAS = [Ninja(*ninja) for ninja in more_names]
#
#
# def _create_ranks(ninjas=None):
#     ranking = Rankings()
#     if ninjas is None:
#         return ranking
#
#     for ninja in ninjas:
#         ranking.add(ninja)
#     return ranking
#
#
# @pytest.fixture
# def first_ninjas():
#     return FIRST_NINJAS
#
#
# @pytest.fixture
# def second_ninjas():
#     return SECOND_NINJAS
#
#
# @pytest.fixture()
# def ninja_ranks():
#     ranking = Rankings()
#     for ninja in FIRST_NINJAS:
#         ranking.add(ninja)
#     return ranking
#
#
# def test_ninja_class_empty_init_raises_exception():
#     with pytest.raises(TypeError):
#         Ninja()
#
#
# # required class behavior
#
#
# def test_ninja_class_and_membership(first_ninjas):
#     ninja1 = Ninja("snow", 283)
#     ninja2 = Ninja("natalia", 282)
#     ninja3 = Ninja("okken", 70)
#     assert ninja1 in first_ninjas
#     assert ninja2 in first_ninjas
#     assert ninja3 not in first_ninjas
#
#
# def test_ninja_str_output(first_ninjas, capfd):
#     print(first_ninjas[1])
#     output = capfd.readouterr()[0].strip()
#     assert output == "[282] natalia"
#     print(first_ninjas[3])
#     output = capfd.readouterr()[0].strip()
#     assert output == "[263] maquina"
#
#
# # starting len of ninja rankings
#
#
# def test_first_ninja_ranks_in_object(ninja_ranks):
#     assert len(ninja_ranks) == 11
#
#
# def test_dumping_lowest_ranking_fist_ninjas(ninja_ranks):
#     actual = ninja_ranks.dump()
#     expected = Ninja(name="sam", bites=195)
#     assert actual == expected
#     assert len(ninja_ranks) == 10
#
#
# # highest / lowest ninjas in rankings
#
#
# def test_highest_ranking_no_arg(ninja_ranks):
#     actual = ninja_ranks.highest()
#     expected = [Ninja(name="snow", bites=283)]
#     assert actual == expected
#
#
# def test_lowest_ranking_no_arg(ninja_ranks):
#     actual = ninja_ranks.lowest()
#     expected = [Ninja(name="sam", bites=195)]
#     assert actual == expected
#
#
# def test_lowest_ranking_with_arg(ninja_ranks):
#     actual = ninja_ranks.lowest(3)
#     expected = [
#         Ninja(name="sam", bites=195),
#         Ninja(name="sara", bites=196),
#         Ninja(name="james", bites=197),
#     ]
#     assert actual == expected
#
#
# def test_adding_a_ninja(ninja_ranks):
#     ninja_ranks.add(Ninja(name="sam", bites=195))
#     assert len(ninja_ranks) == 12
#
#
# def test_lowest_ranking_after_adding_more_ninjas(ninja_ranks):
#     actual = ninja_ranks.lowest(3)
#     expected = [
#         Ninja(name="sam", bites=195),
#         Ninja(name="sara", bites=196),
#         Ninja(name="james", bites=197),
#     ]
#     assert actual == expected
#
#     # now add the ninjas of first_ninja_ranks
#     for ninja in SECOND_NINJAS:
#         ninja_ranks.add(ninja)
#
#     # check highest, they should have been added
#     actual = ninja_ranks.highest(3)
#     expected = [
#         Ninja(name="noah", bites=470),
#         Ninja(name="doug", bites=469),
#         Ninja(name="steve", bites=468),
#     ]
#     assert actual == expected
#
#
# # pairing of ninjas
#
#
# def test_pairing_with_no_arg(ninja_ranks):
#     actual = ninja_ranks.pair_up()
#     assert len(actual) == 3
#
#     expected = (Ninja(name="natalia", bites=282), Ninja(name="sara", bites=196))
#     assert actual[1] == expected
#
#
# def test_pairing_with_count_arg(ninja_ranks):
#     actual = ninja_ranks.pair_up(5)
#     assert len(actual) == 5
#
#     expected = (Ninja(name="snow", bites=283),
#                 Ninja(name="sam", bites=195))
#     assert actual[0] == expected
#
#     expected = (Ninja(name="maria", bites=255),
#                 Ninja(name="kenneth", bites=216))
#     assert actual[-1] == expected
#
# import pytest
# from wc import GETTYSBURG, Corpora
#
# # https://www.oaktreecapital.com/insights/howard-marks-memos
# TAX_SYSTEM_IN_US = """Suppose that every day, ten men go out for beer, and the bill for all ten comes to $100.  If they paid their bill the way we pay our taxes (by taxpayer decile), it would go something like this:
#
# The first four men (the poorest) would pay nothing.
# The fifth would pay $1.
# The sixth would pay $3.
# The seventh would pay $7.
# The eighth would pay $12.
# The ninth would pay $18.
# The tenth man (the richest) would pay $59.
#
# So, that’s what they decided to do.
#
# The ten men drank in the bar every day and seemed quite happy with the arrangement, until one day, the owner threw them a curve ball.  “Since you’re all such good customers,” he said, “I’m going to reduce the cost of your daily beer by $20.”  Drinks for the ten men would now cost just $80.
#
# The group still wanted to pay their bill the way we pay our taxes.  So the first four men were unaffected. They would still drink for free.  But what about the other six?  How could they divide up the $20 windfall so that everyone would get his fair share?
#
# The bar owner suggested that it would be fair to reduce each man’s bill by a higher percentage the poorer he was, to follow the principle of the tax system they had been using, and he proceeded to suggest the new lower amounts each should now pay.
#
# And so the fifth man, like the first four, now paid nothing (a 100% saving).
# The sixth now paid $2 instead of $3 (a 33% saving).
# The seventh now paid $5 instead of $7 (a 29% saving).
# The eighth now paid $9 instead of $12 (a 25% saving).
# The ninth now paid $14 instead of $18 (a 22% saving).
# The tenth now paid $50 instead of $59 (a 15% saving).
#
# The first four continued to drink for free, and the latter six were all better off than before.  But, once outside the bar, the men began to compare their savings.
#
# “I only got a dollar out of the $20 saving,” declared the fifth man.  He pointed to the tenth man, “But he got $9!”
#
# “Yeah, that’s right,” exclaimed the sixth man.  “I only saved a dollar, too. It’s unfair that he saved nine times more than me!”
#
# “That’s true!” shouted the seventh man.  “Why should he get $9 back, when I got only $2?  The wealthy get all the breaks!”
#
# “Wait a minute,” yelled the first four men in unison, “we didn’t get anything at all.  This new tax system exploits the poor!”
#
# The nine men surrounded the tenth and beat him up.
#
# The next day, the tenth man didn’t show up, so the other nine sat down and had their beers without him.  But when it came time to pay the bill, they discovered something important: They didn’t have enough money between all of them for even half of the bill!
#
# And that is how our tax system works.  The people who already pay the highest taxes will naturally get the most benefit from a tax reduction.  Tax them too much, attack them for being wealthy, and they just may not show up anymore.  In fact, they might start drinking overseas, where the atmosphere is friendlier."""
# EXTRA_CHAR = "’ “ ”".split()
#
#
# @pytest.fixture
# def getty():
#     return Corpora(GETTYSBURG)
#
#
# @pytest.fixture
# def beer_tax():
#     return Corpora(TAX_SYSTEM_IN_US)
#
#
# def test_cleanup_text(getty):
#     cleaned = getty.cleaned
#     assert len(cleaned) == 1420
#     for char in EXTRA_CHAR[:2]:
#         assert char not in cleaned
#
#
# def test_cleanup_text_one_extra_char(getty):
#     getty.extra = [EXTRA_CHAR[0]]
#     cleaned = getty.cleaned
#     assert len(cleaned) == 1420
#     assert EXTRA_CHAR[0] not in cleaned
#     assert EXTRA_CHAR[1] not in cleaned
#
#
# def test_cleanup_text_multiple_extra_char(getty):
#     getty.extra = EXTRA_CHAR
#     cleaned = getty.cleaned
#     assert len(cleaned) == 1420
#     for char in EXTRA_CHAR:
#         assert char not in cleaned
#
#
# def test_cleanup_text_alt_text(beer_tax):
#     cleaned = beer_tax.cleaned
#     assert len(cleaned) == 2763
#     assert "$" not in cleaned
#
#
# def test_word_metrics_gettysburg_default(getty):
#     expected = [
#         ("nation", 5),
#         ("dedicated", 4),
#         ("great", 3),
#         ("cannot", 3),
#         ("dead", 3),
#     ]
#     assert getty.metrics == expected
#
#
# def test_word_metrics_beer_tax(beer_tax):
#     expected = [("pay", 13), ("would", 12), ("men", 8), ("paid", 7), ("man", 7)]
#     assert beer_tax.metrics == expected
#
#
# def test_word_metrics_with_word_removed(beer_tax):
#     expected = [("pay", 13), ("would", 12), ("paid", 7), ("bill", 6), ("saving", 6)]
#     beer_tax.extra = ["men", "man"]
#     assert beer_tax.metrics == expected
#
#
# def test_graph_gettysburgh(getty, capfd):
#     expected = [
#         "    nation #####",
#         " dedicated ####",
#         "     great ###",
#         "    cannot ###",
#         "      dead ###",
#     ]
#     getty.extra = EXTRA_CHAR
#     getty.graph
#     output = capfd.readouterr()[0].splitlines()
#     assert output == expected
#
#
# def test_graph_beer_tax(beer_tax, capfd):
#     expected = [
#         "       pay #############",
#         "     would ############",
#         "       men ########",
#         "       man ########",
#         "      paid #######",
#         "    saving #######",
#         "      bill ######",
#         "     first #####",
#         "      four #####",
#         "     tenth #####",
#     ]
#     beer_tax.count = 10
#     beer_tax.extra = EXTRA_CHAR
#     beer_tax.graph
#     output = capfd.readouterr()[0].splitlines()
#     assert output == expected
#
#
# def test_graph_beer_tax_asterisk(beer_tax, capfd):
#     expected = [
#         "       pay *************",
#         "     would ************",
#         "       men ********",
#         "       man ********",
#         "      paid *******",
#     ]
#     beer_tax.tag = "*"
#     beer_tax.extra = EXTRA_CHAR
#     beer_tax.graph
#     output = capfd.readouterr()[0].splitlines()
#     assert output == expected
#
# from wc import (df,
#                        get_food_most_calories,
#                        get_bodybuilder_friendly_foods)
#
# ASSERT_ERROR = ("One or more expected foods not in "
#                 "get_bodybuilder_friendly_foods's return value")
#
#
# def test_get_food_most_calories():
#     actual = get_food_most_calories()
#     expected = 'Chicken McNuggets (40 piece)'
#     assert actual == expected
#
#
# def test_get_food_most_calories_smaller_population():
#     """Extra test to prevent hardcoding the return value"""
#     df_breakfast = df[df['Category'] == 'Breakfast']
#
#     actual = get_food_most_calories(df_breakfast)
#     expected = 'Big Breakfast with Hotcakes (Large Biscuit)'
#     assert actual == expected
#
#
# def test_get_bodybuilder_friendly_foods():
#     actual_with_drinks = list(get_bodybuilder_friendly_foods())
#     expected = ['Premium Bacon Ranch Salad with Grilled Chicken',
#                 'Nonfat Latte (Small)',
#                 'Nonfat Latte (Large)',
#                 'Premium Southwest Salad with Grilled Chicken',
#                 'Nonfat Latte (Medium)']
#     assert all(food in actual_with_drinks for food in expected), ASSERT_ERROR
#
#
# def test_get_bodybuilder_friendly_foods_excluding_liquid_food():
#     actual_wo_drinks = list(get_bodybuilder_friendly_foods(excl_drinks=True))
#     expected = ['Premium Bacon Ranch Salad with Grilled Chicken',
#                 'Premium Southwest Salad with Grilled Chicken',
#                 'Premium Grilled Chicken Classic Sandwich',
#                 'Premium Grilled Chicken Ranch BLT Sandwich',
#                 'Premium Grilled Chicken Club Sandwich']
#     assert all(food in actual_wo_drinks for food in expected), ASSERT_ERROR
#
# import pytest
#
# from wc import spinner, SPINNER_STATES as states
#
#
# @pytest.mark.parametrize("seconds, rounds, slice_", [
#     (0.2, 0, 2),
#     (0.4, 1, 0),
#     (1, 2, 2),
#     (1.2, 3, 0),
# ])
# def test_spinner(monkeypatch, capfd, seconds, rounds, slice_):
#     spinner(seconds)
#     actual = capfd.readouterr()[0].strip().split('\r')
#     expected = states * rounds
#     if slice_:
#         expected += states[:slice_]
#     assert actual == expected
#
# from pandas.core.frame import DataFrame
# import pytest
#
# from wc import group_by_genre
#
#
# @pytest.fixture(scope="module")
# def df():
#     return group_by_genre()
#
#
# def test_df_type(df):
#     assert type(df) == DataFrame
#
#
# def test_df_shape(df):
#     assert df.shape == (19, 1)
#
#
# def test_first_genre_and_count(df):
#     assert df.index[0] == 'Drama'
#     assert df.iloc[0].movie == 485
#
#
# def test_last_genre_and_count(df):
#     assert df.index[-1] == 'IMAX'
#     assert df.iloc[-1].movie == 9
#
#import pytest

# write my own test functions
#
# from wc import is_single_line_doc_string, has_triple_quote, has_starting_hash, has_hash_in_quote
#
# def test_has_hash_in_quotes():
#     s1 ="  ' #  ' "
#     assert has_hash_in_quote(s1)==True
#     s2 ="  ' ' wer#   "
#     assert is_single_line_doc_string(s2) == False


# def test_is_single_line_doc_string():
#     s1 ='"""abs"""'
#     assert is_single_line_doc_string(s1)==True
#     s2 = '''
#     """abe '''
#     assert is_single_line_doc_string(s2) == False
#
#
# def test_has_triple_quote():
#     s1 ='"""abs"""'
#     assert has_triple_quote(s1)==True
#     s2 = '''abe '''
#     assert has_triple_quote(s2) == False
#
#
# def test_has_starting_hash():
#     s1 ='"""abs"""'
#     assert has_starting_hash(s1)==False
#     s2 = '''abe '''
#     assert has_starting_hash(s2) == False
#     s3 = '#abe'
#     assert has_starting_hash(s3) == True
#     s4 = 'e#abe'
#     assert has_starting_hash(s4) == False



#
#
# from wc import strip_comments
#
# # comment code snippets from:
# # https://realpython.com/documenting-python-code/
#
# single_comment = '''
# def hello_world():
#     # A simple comment preceding a simple print statement
#     print("Hello World")
# '''
# single_comment_after_strip = '''
# def hello_world():
#     print("Hello World")
# '''
#
# single_docstring = '''
# def say_hello(name):
#     """A simple function that says hello... Richie style"""
#     print(f"Hello {name}, is it me you're looking for?")
# '''
# single_docstring_after_strip = '''
# def say_hello(name):
#     print(f"Hello {name}, is it me you're looking for?")
# '''
#
# class_with_method = '''
# class SimpleClass:
#     """Class docstrings go here."""
#
#     def say_hello(self, name: str):
#         """Class method docstrings go here."""
#         print(f'Hello {name}')
# '''
# class_with_method_after_strip = '''
# class SimpleClass:
#
#     def say_hello(self, name: str):
#         print(f'Hello {name}')
# '''
#
# multiline_docstring = '''
# def __init__(self, name, sound, num_legs):
#     """
#     Parameters
#     ----------
#     name : str
#         The name of the animal
#     sound : str
#         The sound the animal makes
#     num_legs : int, optional
#         The number of legs the animal (default is 4)
#     """
#     self.name = name
#     self.sound = sound
#     self.num_legs = num_legs
# '''
# multiline_docstring_after_strip = '''
# def __init__(self, name, sound, num_legs):
#     self.name = name
#     self.sound = sound
#     self.num_legs = num_legs
# '''
#
# code_bite_description = '''
# """this is
# my awesome script
# """
# # importing modules
# import re
#
# def hello(name):
#     """my function docstring"""
#     return f'hello {name}'  # my inline comment
# '''
# code_bite_description_after_strip = '''
# import re
#
# def hello(name):
#     return f'hello {name}'
# '''
#
# class_three_indents = '''
# class SimpleClass:
#     """Class docstrings go here."""
#
#     def say_hello(self, name: str):
#         """Class method docstrings go here."""
#         print(f'Hello {name}')
#
#         def func_in_method(self):
#             """Docstring with 3 indents and multiline
#                should also be stripped
#             """
#             pass
# '''
# class_three_indents_after_strip = '''
# class SimpleClass:
#
#     def say_hello(self, name: str):
#         print(f'Hello {name}')
#
#         def func_in_method(self):
#             pass
# '''
#
# false_positive = '''
# def foo():
#     # this is a comment
#     print('this is not a #comment')
# '''
# false_positive_after_strip = '''
# def foo():
#     print('this is not a #comment')
# '''
#
#
# @pytest.mark.parametrize('arg, expected', [
#     (single_comment, single_comment_after_strip),
#     (single_docstring, single_docstring_after_strip),
#     (class_with_method, class_with_method_after_strip),
#     (multiline_docstring, multiline_docstring_after_strip),
#     (code_bite_description, code_bite_description_after_strip),
#     (class_three_indents, class_three_indents_after_strip),
#     (false_positive, false_positive_after_strip),
# ])
# def test_strip_comments(arg, expected):
#     assert strip_comments(arg).strip() == expected.strip()
# import pytest
# from pandas.core.frame import DataFrame
#
# from wc import (load_excel_into_dataframe,
#                     get_year_region_breakdown,
#                     get_best_sales_rep,
#                     get_most_sold_item)
#
#
# @pytest.fixture(scope="module")
# def df():
#     return load_excel_into_dataframe()
#
#
# def test_load_excel_into_dataframe(df):
#     assert type(df) == DataFrame
#     assert df.shape == (43, 7)
#
#
# def test_get_year_region_breakdown(df):
#     ret = get_year_region_breakdown(df)
#
#     assert ret.index.levels[0][0] == 2018
#     assert ret.index.levels[0][1] == 2019
#
#     assert ret.index.names[0] == 'Year'
#     assert ret.index.names[1] == 'Region'
#
#     actual = [round(float(val), 2) for val in ret.values]
#     expected = [3833.51, 5193.71, 231.12, 7305.56,
#                 808.38, 2255.6]
#     assert actual == expected
#
#
# def test_get_best_sales_rep(df):
#     best_rep = get_best_sales_rep(df)
#     assert best_rep[0] == 'Kivell'
#     assert best_rep[1] == 3109.44
#
#
# def test_get_most_sold_item(df):
#     most_sold = get_most_sold_item(df)
#     assert most_sold[0] == 'Binder'
#     assert int(most_sold[1]) == 722
#
# import pytest
#
# from wc import JsObject as JS
#
#
# @pytest.fixture
# def D():
#     """Create a JsObject object"""
#     return JS(a=1, b=2, c=3)
#
#
# def test_object_type(D):
#     assert type(D) == JS
#
#
# def test_assert_regular_dict_behavior(D):
#     assert D['a'] == 1
#     assert D['b'] == 2
#     assert D['c'] == 3
#     D['d'] = 4
#     assert len(D) == 4
#     del D['b']
#     assert 'b' not in D
#     assert len(D) == 3
#     assert list(D.keys()) == ['a', 'c', 'd']
#     assert list(D.values()) == [1, 3, 4]
#
#
# def test_assert_js_behavior(D):
#     assert D.a == 1
#     assert D.b == 2
#     assert D.c == 3
#     D.d = 4
#     assert len(D) == 4
#     del D.b
#     D.update(dict(e=5))
#     assert D.e == 5
#
#
# def test_supports_nesting(D):
#     D.d = JS(e=5)
#     assert D.d.e == 5
#     D.d.e = JS(f=6)
#     assert D.d.e.f == 6
#
# from datetime import date
# from wc import calc_max_uptime, MAC1
#
# MAC2 = """
# reboot ~ Tue Sep 22 12:52
# reboot ~ Sun Aug 30 23:17
# reboot ~ Sat Aug 29 01:12
# reboot ~ Fri Aug 28 22:07
# """
# MAC3 = """
# reboot    ~                         Fri Dec 18 23:58
# reboot    ~                         Mon Dec 14 09:54
# reboot    ~                         Wed Dec 11 23:21
# reboot    ~                         Tue Nov 17 21:52
# reboot    ~                         Tue Nov 17 06:01
# reboot    ~                         Wed Nov 11 12:14
# reboot    ~                         Sat Oct 31 13:40
# reboot    ~                         Wed Oct 28 15:56
# reboot    ~                         Wed Oct 28 11:35
# reboot    ~                         Tue Oct 27 00:00
# reboot    ~                         Sun Oct 18 17:28
# reboot    ~                         Sun Oct 18 17:11
# reboot    ~                         Mon Oct  5 09:35
# reboot    ~                         Sat Oct  3 18:57
# """
# THIS_YEAR = date.today().year
#
#
# def test_default_output():
#     assert calc_max_uptime(MAC1) == (30, f'{THIS_YEAR}-02-17')
#
#
# def test_different_output():
#     assert calc_max_uptime(MAC2) == (22, f'{THIS_YEAR}-09-22')
#
#
# def test_yet_another_output():
#     assert calc_max_uptime(MAC3) == (24, f'{THIS_YEAR}-12-11')
# import pytest
#
# from wc import (
#     Enchantment,
#     Item,
#     generate_items,
#     get_soup,
#     generate_enchantments,
# )
#
# mock_html = """
# <table id="minecraft_items" class="std_table">
# <tr>
# <th data-search="1" width="175">Enchantment<br>(<em>Minecraft ID Name</em>)</th>
# <th data-search="1">Max Level</th>
# <th class="hidden-xs">Description</th>
# <th data-search="1"><span class="hidden-xs">Minecraft </span>ID</th>
# <th class="hidden-xs">Items</th>
# <th>Version</th>
# </tr>
# <tr>
# <td><a href="/enchantments/aqua_affinity.php">Aqua Affinity</a><br>(<em>aqua_<wbr>affinity</em>)</td>
# <td>I</td>
# <td class="hidden-xs">Speeds up how fast you can mine blocks underwater</td>
# <td>6</td>
# <td class="hidden-xs"><img class="img-rounded b-lazy" src="/images/thumbnail_loading.gif" data-src="/armor_recipes/images/enchanted_iron_helmet.png" alt="aqua affinity" width="40" height="40"></td>
# <td></td>
# </tr>
# <tr>
# <td><a href="/enchantments/bane_of_arthropods.php">Bane of Arthropods</a><br>(<em>bane_<wbr>of_<wbr>arthropods</em>)</td>
# <td>V</td>
# <td class="hidden-xs">Increases attack damage against arthropods</td>
# <td>18</td>
# <td class="hidden-xs"><img class="img-rounded b-lazy" src="/images/thumbnail_loading.gif" data-src="/enchantments/images/sword_axe_sm.png" alt="bane of arthropods" width="40" height="40"></td>
# <td></td>
# </tr>
# <tr>
# <td><a href="/enchantments/blast_protection.php">Blast Protection</a><br>(<em>blast_<wbr>protection</em>)</td>
# <td>IV</td>
# <td class="hidden-xs">Reduces blast and explosion damage</td>
# <td>3</td>
# <td class="hidden-xs"><img class="img-rounded b-lazy" src="/images/thumbnail_loading.gif" data-src="/enchantments/images/armor_sm.png" alt="blast protection" width="40" height="40"></td>
# <td></td>
# </tr>
# <tr>
# <td><a href="/enchantments/channeling.php">Channeling</a><br>(<em>channeling</em>)</td>
# <td>I</td>
# <td class="hidden-xs">Summons a lightning bolt at a targeted mob when enchanted item is thrown (targeted mob must be standing in raining)</td>
# <td>68</td>
# <td class="hidden-xs"><img class="img-rounded b-lazy" src="/images/thumbnail_loading.gif" data-src="/weapon_recipes/images/enchanted_trident.png" alt="channeling" width="40" height="40"></td>
# <td>1.13</td>
# </tr>
# </table>
# """
#
#
# @pytest.fixture(scope="module")
# def enchantment_mock():
#     enchant = Enchantment(
#         "python_developer",
#         "Python Developer",
#         10,
#         "Ability automate really boring and repetitive tasks at work",
#     )
#     return enchant
#
#
# @pytest.fixture(scope="module")
# def item_mock(enchantment_mock):
#     item = Item("clamytoe")
#     return item
#
#
# @pytest.fixture(scope="module")
# def mock_soup():
#     return get_soup(mock_html)
#
#
# @pytest.fixture(scope="module")
# def mock_data(mock_soup):
#     return generate_enchantments(mock_soup)
#
#
# @pytest.fixture(scope="module")
# def mocked_generate_items(mock_data):
#     return generate_items(mock_data)
#
#
# @pytest.fixture(scope="module")
# def coders_dataset():
#     soup = get_soup()
#     mc_data = generate_enchantments(soup)
#     items = generate_items(mc_data)
#     return items
#
#
# def test_enchantment_class(enchantment_mock):
#     assert enchantment_mock.name == "Python Developer"
#     assert enchantment_mock.items == []
#
#
# def test_enchantment_class_add_items(enchantment_mock, item_mock):
#     enchantment_mock.items.append(item_mock.name)
#     assert len(enchantment_mock.items) == 1
#     bob = Item("bob")
#     enchantment_mock.items.append(bob.name)
#     assert len(enchantment_mock.items) == 2
#     assert enchantment_mock.items == ["clamytoe", "bob"]
#     assert enchantment_mock.max_level == 10
#
#
# def test_enchantment_class_print(enchantment_mock, capfd):
#     print(enchantment_mock)
#     output = capfd.readouterr()[0].split("\n")[0]
#     assert (
#         output
#         == "Python Developer (10): Ability automate really boring and repetitive tasks at work"
#     )
#
#
# def test_item_class(item_mock, enchantment_mock):
#     item_mock.enchantments.append(enchantment_mock)
#     assert item_mock.enchantments[0].name == "Python Developer"
#
#
# def test_item_class_print(item_mock, capfd):
#     print(item_mock)
#     output = capfd.readouterr()[0].strip()
#     assert output == "Clamytoe: \n  [10] python_developer"
#
#
# def test_enchantment_print(mock_data, capfd):
#     print(mock_data["channeling"])
#     output = capfd.readouterr()[0].split("\n")[0]
#     assert (
#         output
#         == "Channeling (1): Summons a lightning bolt at a targeted mob when enchanted item is thrown (targeted mob must be standing in raining)"
#     )
#
#
# @pytest.mark.parametrize(
#     "enchant, expected",
#     [
#         ("aqua_affinity", 1),
#         ("bane_of_arthropods", 5),
#         ("blast_protection", 4),
#         ("channeling", 1),
#     ],
# )
# def test_roman_numeral_conversion(mock_data, enchant, expected):
#     assert mock_data[enchant].max_level == expected
#
#
# def test_generate_enchantments_with_mock(mock_data):
#     assert isinstance(mock_data, dict)
#     assert len(mock_data.keys()) == 4
#     assert (
#         mock_data["channeling"].description
#         == "Summons a lightning bolt at a targeted mob when enchanted item is thrown (targeted mob must be standing in raining)"
#     )
#
#
# def test_generate_enchantments_from_source():
#     soup = get_soup()
#     data = generate_enchantments(soup)
#     assert len(data.keys()) == 38
#     assert data["efficiency"].max_level == 5
#
#
# @pytest.mark.parametrize(
#     "item, expected",
#     [
#         ("armor", "Blast Protection"),
#         ("axe", "Bane of Arthropods"),
#         ("helmet", "Aqua Affinity"),
#         ("sword", "Bane of Arthropods"),
#         ("trident", "Channeling"),
#     ],
# )
# def test_gen_items_mocked(mocked_generate_items, item, expected):
#     assert mocked_generate_items[item].enchantments[0].name == expected
#
#
# @pytest.mark.parametrize(
#     "item, expected",
#     [
#         (
#             "armor",
#             [
#                 "blast_protection",
#                 "binding_curse",
#                 "fire_protection",
#                 "projectile_protection",
#                 "protection",
#                 "thorns",
#             ],
#         ),
#         (
#             "axe",
#             [
#                 "bane_of_arthropods",
#                 "efficiency",
#                 "fortune",
#                 "sharpness",
#                 "silk_touch",
#                 "smite",
#             ],
#         ),
#         ("boots", ["depth_strider", "feather_falling", "frost_walker", "soul_speed"]),
#         ("bow", ["flame", "infinity", "power", "punch"]),
#         ("chestplate", ["vanishing_curse", "mending", "unbreaking"]),
#         ("crossbow", ["multishot", "piercing", "quick_charge"]),
#         (
#             "fishing_rod",
#             ["vanishing_curse", "luck_of_the_sea", "lure", "mending", "unbreaking"],
#         ),
#         ("helmet", ["aqua_affinity", "respiration"]),
#         (
#             "pickaxe",
#             [
#                 "vanishing_curse",
#                 "efficiency",
#                 "fortune",
#                 "mending",
#                 "silk_touch",
#                 "unbreaking",
#             ],
#         ),
#         ("shovel", ["efficiency", "fortune", "silk_touch"]),
#         (
#             "sword",
#             [
#                 "bane_of_arthropods",
#                 "vanishing_curse",
#                 "fire_aspect",
#                 "knockback",
#                 "looting",
#                 "mending",
#                 "sharpness",
#                 "smite",
#                 "sweeping",
#                 "unbreaking",
#             ],
#         ),
#         ("trident", ["channeling", "impaling", "loyalty", "riptide"]),
#     ],
# )
# def test_gen_items(coders_dataset, item, expected):
#     assert [enc.id_name for enc in coders_dataset[item].enchantments] == expected
#
#
# @pytest.mark.parametrize(
#     "item, expected",
#     [
#         (
#             "armor",
#             "Armor: \n  [1] binding_curse\n  [4] blast_protection\n  [4] fire_protection\n  [4] projectile_protection\n  [4] protection\n  [3] thorns",
#         ),
#         (
#             "axe",
#             "Axe: \n  [5] bane_of_arthropods\n  [5] efficiency\n  [3] fortune\n  [5] sharpness\n  [1] silk_touch\n  [5] smite",
#         ),
#         (
#             "boots",
#             "Boots: \n  [3] depth_strider\n  [4] feather_falling\n  [2] frost_walker\n  [3] soul_speed",
#         ),
#         ("bow", "Bow: \n  [1] flame\n  [1] infinity\n  [5] power\n  [2] punch"),
#         (
#             "chestplate",
#             "Chestplate: \n  [1] mending\n  [3] unbreaking\n  [1] vanishing_curse",
#         ),
#         ("crossbow", "Crossbow: \n  [1] multishot\n  [4] piercing\n  [3] quick_charge"),
#         (
#             "fishing_rod",
#             "Fishing Rod: \n  [3] luck_of_the_sea\n  [3] lure\n  [1] mending\n  [3] unbreaking\n  [1] vanishing_curse",
#         ),
#         ("helmet", "Helmet: \n  [1] aqua_affinity\n  [3] respiration"),
#         (
#             "pickaxe",
#             "Pickaxe: \n  [5] efficiency\n  [3] fortune\n  [1] mending\n  [1] silk_touch\n  [3] unbreaking\n  [1] vanishing_curse",
#         ),
#         ("shovel", "Shovel: \n  [5] efficiency\n  [3] fortune\n  [1] silk_touch"),
#         (
#             "sword",
#             "Sword: \n  [5] bane_of_arthropods\n  [2] fire_aspect\n  [2] knockback\n  [3] looting\n  [1] mending\n  [5] sharpness\n  [5] smite\n  [3] sweeping\n  [3] unbreaking\n  [1] vanishing_curse",
#         ),
#         (
#             "trident",
#             "Trident: \n  [1] channeling\n  [5] impaling\n  [3] loyalty\n  [3] riptide",
#         ),
#     ],
# )
# def test_item_print(coders_dataset, item, expected, capfd):
#     print(coders_dataset[item])
#     output = capfd.readouterr()[0].strip()
#     assert output == expected
# from typing import Union
#
# import pytest
#
# from wc import break_time, lunch_time, main, session, work_time
#
#
# @pytest.mark.asyncio
# async def test_break_time(capfd):
#     anno = break_time.__annotations__
#     assert anno["delay"] == Union[int, float]
#     assert anno["loop"] == int
#     assert anno["return"] is None
#     delay = 0.0001
#     await break_time(delay, 1)
#     output = capfd.readouterr()[0].strip()
#     assert "[1]" in output
#     assert f"Time for a {int(delay/60)} min break!" in output
#
#
# @pytest.mark.asyncio
# async def test_lunch_time(capfd):
#     anno = lunch_time.__annotations__
#     assert anno["delay"] == Union[int, float]
#     assert anno["return"] is None
#     delay = 0.06
#     await lunch_time(delay)
#     output = capfd.readouterr()[0].strip()
#     assert "Time for lunch!" in output
#
#
# @pytest.mark.asyncio
# async def test_work_time(capfd):
#     anno = work_time.__annotations__
#     assert anno["delay"] == Union[int, float]
#     assert anno["return"] is None
#     delay = 0.0025
#     await work_time(delay, 3)
#     output = capfd.readouterr()[0].strip()
#     assert "[3]" in output
#     assert "Time to work!" in output
#
#
# @pytest.mark.asyncio
# async def test_session(capfd):
#     anno = session.__annotations__
#     assert anno["work_length"] == Union[int, float]
#     assert anno["short_break_length"] == Union[int, float]
#     assert anno["long_break_length"] == Union[int, float]
#     assert anno["return"] is None
#     await session(0.0025, 0.0005, 0.003)
#     output = capfd.readouterr()[0].strip()
#     assert "Time to work!" in output
#     assert "min break!" in output
#     assert "Time for lunch!" not in output
#     assert len(output.splitlines()) == 8
#
#
# @pytest.mark.asyncio
# async def test_main(capfd):
#     anno = main.__annotations__
#     assert anno["work_length"] == Union[int, float]
#     assert anno["short_break_length"] == Union[int, float]
#     assert anno["long_break_length"] == Union[int, float]
#     assert anno["lunch_length"] == Union[int, float]
#     assert anno["return"] is None
#     await main(0.0025, 0.0005, 0.003, 0.01)
#     output = capfd.readouterr()[0].strip()
#     assert "Pomodor timer started at" in output
#     assert "Time to work!" in output
#     assert "min break!" in output
#     assert "Time for lunch!" in output
#     assert "Work day completed at" in output
#     assert len(output.splitlines()) == 45

#
# from time import perf_counter
# import pytest
#
# from wc import Planet
#
#
# @pytest.fixture(scope="module")
# def blue():
#     return Planet('blue')
#
#
# def test_property_is_cached_timing(blue):
#     start_time = perf_counter()
#     for _ in range(5):
#         blue.mass
#     end_time = perf_counter()
#     elapsed_time = end_time - start_time
#     assert elapsed_time < .5
#
#
# def test_property_is_cached_value(blue):
#     masses = [blue.mass for _ in range(10)]
#     initial_mass = masses[0]
#     assert all(m == initial_mass for m in masses)
#     red, green = Planet('red'), Planet('green')
#     assert red.mass != green.mass != blue.mass
#
#
# def test_property_is_immutable(blue):
#     with pytest.raises(AttributeError):
#         blue.mass = 11
#
# import pytest
#
# from wc import retry, MaxRetriesException, MAX_RETRIES
#
#
# @retry
# def sum_numbers(numbers):
#     """
#     Sum numbers, if not all ints raise a ValueError
#     (bit silly but justs to test the decorator)
#     """
#     if not all(type(i) == int for i in numbers):
#         raise ValueError('not all ints')
#     return sum(numbers)
#
#
# def test_bad_data_max_retries_and_exception(capfd):
#     with pytest.raises(MaxRetriesException):
#         sum_numbers(['a', 'b'])
#     output = capfd.readouterr()[0]
#     assert output.count('not all ints') == MAX_RETRIES
#
#
# def test_good_data_no_retry_and_no_exception(capfd):
#     sum_numbers([1, 2, 3])
#     output = capfd.readouterr()[0]
#     assert output.count('not all ints') == 0
#
#
# def test_decorated_function_preserves_docstring(capfd):
#     docstring = sum_numbers.__doc__
#     assert docstring is not None
#     assert "Sum numbers, if not all ints raise a ValueError" in docstring
#     assert "(bit silly but justs to test the decorator)" in docstring
#
#
# def test_decorator_returns_function():
#     ret = sum_numbers([1, 2, 3])
#     assert ret == 6
#
# import pytest
#
# from wc import fix_translation
#
# bite_15_en = '''<p>Iterate over the given <code>names</code> and <code>countries list</code>s, <strong>printing</strong> them prepending the number of the loop (starting at 1). Here is the output you need to deliver:<pre>
# 1. Julian     Australia
# 2. Bob        Spain
# 3. PyBites    Global
# 4. Dante      Argentina
# 5. Martin     USA
# 6. Rodolfo    Mexico
# </pre></p><p>Notice that the 2nd column should have a fixed width of 11 chars, so between <i>Julian</i> and <i>Australia</i> there are 5 spaces, between <i>Bob</i> and <i>Spain</i>, there are 8. This column should also be aligned to the left.</p><p>Ideally you use only one for loop, but that is not a requirement.</p><p>Good luck and keep calm and code in Python!</p>'''
# bite_15_it = '''<p>Iterare i <code>nomi</code> e le <code>liste dei paesi</code>s indicati, <strong>stampandoli</strong> anteponendo il numero del ciclo (a partire da 1). Ecco l'output che devi consegnare:<pre> 1. Julian Australia 2. Bob Spagna 3. PyBites Global 4. Dante Argentina 5. Martin Stati Uniti d'America 6. Rodolfo Messico </pre></p><p>Si noti che la seconda colonna dovrebbe avere una larghezza fissa di 11 caratteri, quindi tra <i>Julian</i> e <i>Australia</i> ci sono 5 spazi, tra <i>Bob</i> e <i>Spagna</i> , ci sono 8. Questa colonna dovrebbe anche essere allineata a sinistra. </p><p>Idealmente si utilizza solo uno for loop, ma questo non è un requisito. </p><p>Buona fortuna e mantenere la calma e codice in Python! </p>'''
# bite_15_it_fixed = '''<p>Iterare i <code>names</code> e le <code>countries list</code>s indicati, <strong>stampandoli</strong> anteponendo il numero del ciclo (a partire da 1). Ecco l'output che devi consegnare:<pre>
# 1. Julian     Australia
# 2. Bob        Spain
# 3. PyBites    Global
# 4. Dante      Argentina
# 5. Martin     USA
# 6. Rodolfo    Mexico
# </pre></p><p>Si noti che la seconda colonna dovrebbe avere una larghezza fissa di 11 caratteri, quindi tra <i>Julian</i> e <i>Australia</i> ci sono 5 spazi, tra <i>Bob</i> e <i>Spagna</i> , ci sono 8. Questa colonna dovrebbe anche essere allineata a sinistra. </p><p>Idealmente si utilizza solo uno for loop, ma questo non è un requisito. </p><p>Buona fortuna e mantenere la calma e codice in Python! </p>'''
#
# bite_202_en = '''<p>In this Bite you will analyze complexity levels of our first 200 Bites of Py exercises.</p> <p>We loaded <a href="https://bit.ly/2MQyqXQ">this CSV file</a> with some stats that look like this:</p> <pre>
#   $ head bite_levels.csv
# Bite;Difficulty
# Bite 1. Sum n numbers;3.45
# Bite 2. Regex Fun;4.89
# Bite 3. Word Values;3.97
# Bite 4. Top 10 PyBites tags;4.72
# Bite 5. Parse a list of names;4.48
# Bite 6. PyBites Die Hard;6.8
# Bite 7. Parsing dates from logs;5.76
# Bite 8. Rotate string characters;3.5
# Bite 9. Palindromes;4.71
# ...
# ...
# Bite 200. 🥳 Minecraft Enchantable Items;None
# </pre> <p>The last column shows the average complexity score if available, if not it shows <code>None</code>.</p> <p>Complete the <code>get_most_complex_bites</code> function below following its <em>docstring</em>.</p> <p>Your code will be tested calling your function with different arguments.</p> <p>Have fun and keep calm and code in Python!</p>'''
# bite_202_de = '''<p>In diesem Biss analysieren Sie die Komplexität unserer ersten 200 Bites of Py Übungen. </p> <p>Wir haben <a href="https://bit.ly/2MQyqXQ">diese CSV-Datei</a> mit einigen Statistiken geladen, die so aussehen:</p> <pre> $head bite_levels.csv Bite; Schwierigkeitsgrad Bite 1. Summe n Zahlen; 3.45 Biss 2. Regex Fun; 4.89 Biss 3.  Wortwerte; 3.97 Biss 4. Top 10 PyBites Tags; 4.72 Bite 5. Parse eine Liste von Namen; 4.48 Bite 6. PyBites sterben hart; 6.8 Biss 7. Parsing von Daten aus Protokollen; 5.76 Bite 8. Drehen Sie String-Zeichen; 3.5 Bite 9. Palindrome; 4.71... Bite 200. 🥳 Minecraft Enchantable Items; None </pre> <p>In der letzten Spalte wird die durchschnittliche Komplexitätsbewertung angezeigt, falls vorhanden, wenn nicht, wird „ <code>Keine“</code>angezeigt. </p> <p>Füllen Sie die nachfolgende Funktion <code>get_most_complex_bites</code> nach ihrem <em>docstring</em>aus. </p> <p>Ihr Code wird getestet, indem Sie Ihre Funktion mit verschiedenen Argumenten aufrufen. </p> <p>Viel Spaß und Ruhe und Code in Python! </p>'''
# bite_202_de_fixed = '''<p>In diesem Biss analysieren Sie die Komplexität unserer ersten 200 Bites of Py Übungen. </p> <p>Wir haben <a href="https://bit.ly/2MQyqXQ">diese CSV-Datei</a> mit einigen Statistiken geladen, die so aussehen:</p> <pre>
#   $ head bite_levels.csv
# Bite;Difficulty
# Bite 1. Sum n numbers;3.45
# Bite 2. Regex Fun;4.89
# Bite 3. Word Values;3.97
# Bite 4. Top 10 PyBites tags;4.72
# Bite 5. Parse a list of names;4.48
# Bite 6. PyBites Die Hard;6.8
# Bite 7. Parsing dates from logs;5.76
# Bite 8. Rotate string characters;3.5
# Bite 9. Palindromes;4.71
# ...
# ...
# Bite 200. 🥳 Minecraft Enchantable Items;None
# </pre> <p>In der letzten Spalte wird die durchschnittliche Komplexitätsbewertung angezeigt, falls vorhanden, wenn nicht, wird „ <code>None</code>angezeigt. </p> <p>Füllen Sie die nachfolgende Funktion <code>get_most_complex_bites</code> nach ihrem <em>docstring</em>aus. </p> <p>Ihr Code wird getestet, indem Sie Ihre Funktion mit verschiedenen Argumenten aufrufen. </p> <p>Viel Spaß und Ruhe und Code in Python! </p>'''
#
# bite_209_en = '''<p>Your team uses <code>Sphinx</code> and wants you to comply with its standards for <code>docstring</code>s. As per the <a href="https://sphinx-rtd-tutorial.readthedocs.io/en/latest/docstrings.html">Sphinx-RTD-Tutorial</a> a typical <code>Sphinx</code> docstring has the following format:</p> <pre>"""[Summary]
#
# :param [ParamName]: [ParamDescription], defaults to [DefaultParamVal]
# :type [ParamName]: [ParamType](, optional)
# ...
# :raises [ErrorType]: [ErrorDescription]
# ...
# :return: [ReturnDescription]
# :rtype: [ReturnType]
# """
# </pre> <p>Based on this format and using the literal strings in italics below, write a docstring for <code>sum_numbers</code> that: <ul> <li>receives <i>numbers: a list of numbers</i> (type: <code>list</code>)</li> <li>raises a <i>TypeError: if not all numeric values passed in</i></li> <li>returns <i>sum of numbers</i> (type: <code>int</code>)</li> </ul></p> <p>There's no need to implement the function (leave the <code>pass</code> in) as this is about writing the proper <code>docstring</code>.</p> <p><strong>Note:</strong>We will be adding annotations to this function in the next Bite so you will need to complete this Bite to unlock the next.</p>'''
# bite_209_es = '''<p>Su equipo utiliza <code>Sphinx</code> y quiere que usted cumpla con sus estándares para <code>docstring</code> s. De acuerdo con el <a href="https://sphinx-rtd-tutorial.readthedocs.io/en/latest/docstrings.html">tutorial Sphinx-RTD</a> una docstring típica de <code>Sphinx</code> tiene el siguiente formato:</p> <pre>«" [Resumen]: param [ParamName]: [ParamDescription], por defecto es [DefaultParamVal] :type [ParamName]: [ParamType] (, opcional)...  :plantea [ErrorType]: [ErrorDescription]... :return: [returnDescription] :rtype: [returnType] «"» </pre> <p>Basado en este formato y utilizando las cadenas literales en cursiva a continuación, escriba una cadena de documentos para <code>sum_numbers</code> que: <ul> <li>recibe <i>números: una lista de números</i> (type: <code>list</code> )</li> <li>genera un <i>TypeError: si no todos los números numéricos pasados en</i></li> <li>devuelve <i>suma de números</i>(tipo: <code>int</code>)</li> </ul></p> <p>No hay necesidad de implementar la función (deje <code>pasar</code>) ya que se trata de escribir la <code>docstring</code>adecuada. </p> <p><strong>Nota:</strong>Vamos a añadir anotaciones a esta función en la próxima mordida, por lo que tendrás que completar esta mordida para desbloquear la siguiente. </p>'''
# bite_209_es_fixed = '''<p>Su equipo utiliza <code>Sphinx</code> y quiere que usted cumpla con sus estándares para <code>docstring</code> s. De acuerdo con el <a href="https://sphinx-rtd-tutorial.readthedocs.io/en/latest/docstrings.html">tutorial Sphinx-RTD</a> una docstring típica de <code>Sphinx</code> tiene el siguiente formato:</p> <pre>"""[Summary]
#
# :param [ParamName]: [ParamDescription], defaults to [DefaultParamVal]
# :type [ParamName]: [ParamType](, optional)
# ...
# :raises [ErrorType]: [ErrorDescription]
# ...
# :return: [ReturnDescription]
# :rtype: [ReturnType]
# """
# </pre> <p>Basado en este formato y utilizando las cadenas literales en cursiva a continuación, escriba una cadena de documentos para <code>sum_numbers</code> que: <ul> <li>recibe <i>números: una lista de números</i> (type: <code>list</code> )</li> <li>genera un <i>TypeError: si no todos los números numéricos pasados en</i></li> <li>devuelve <i>suma de números</i>(tipo: <code>int</code>)</li> </ul></p> <p>No hay necesidad de implementar la función (deje <code>pass</code>) ya que se trata de escribir la <code>docstring</code>adecuada. </p> <p><strong>Nota:</strong>Vamos a añadir anotaciones a esta función en la próxima mordida, por lo que tendrás que completar esta mordida para desbloquear la siguiente. </p>'''
#
# org_bites = [bite_15_en, bite_202_en, bite_209_en]
# translated = [bite_15_it, bite_202_de, bite_209_es]
# fixed = [bite_15_it_fixed, bite_202_de_fixed, bite_209_es_fixed]
#
# translations = zip(org_bites, translated, fixed)
#
#
# @pytest.mark.parametrize("org, trans, fix", translations)
# def test_fix_translation(org, trans, fix):
#     """
#     print('org', len(org.splitlines()))
#     print('trans', len(trans.splitlines()))
#     print('fix', len(fix.splitlines()))
#     """
#     assert fix_translation(org, trans) == fix
#
# import inspect
#
# from wc import get_email_details, EMAIL_HEADER
#
# OTHER_HEADER = """
# Return-Path: <info@pybit.es>
# From: Bob & Julian from PyBites (info@pybit.es)
# To: pybites@ninja.com
# Subject: New regex learning path!
# Date: Sun, 18 Aug 2019 17:16:10 -0700 (PDT)
# Envelope-To: pybites@ninja.com
# ...
# X-SendGrid-Contentd-ID: {"test_id":"1371661776"}
# """
#
#
# def test_source():
#     src = inspect.getsource(get_email_details)
#     assert 're.match' in src or 're.search' in src
#     assert 'groupdict' in src
#
#
# def test_given_header():
#     actual = get_email_details(EMAIL_HEADER)
#     expected = {'from': 'redacted-address',
#                 'to': 'redacted-address',
#                 'subject': 'A Test From SendGrid',
#                 'date': 'Wed, 19 Jun 2013 17:09:33'}
#     assert actual == expected
#
#
# def test_other_header():
#     actual = get_email_details(OTHER_HEADER)
#     expected = {'from': 'Bob & Julian from PyBites (info@pybit.es)',
#                 'to': 'pybites@ninja.com',
#                 'subject': 'New regex learning path!',
#                 'date': 'Sun, 18 Aug 2019 17:16:10'}
#     assert actual == expected
#
#
# def test_no_match():
#     assert get_email_details('bogus') is None
#
# import pytest
#
# from wc import Duration, PythonBytes
#
# REAL_PYTHON = "realpython.com"
# PYBITES = "pybit.es"
#
#
# @pytest.fixture(scope="module")
# def pb():
#     return PythonBytes()
#
#
# def test_get_episodes_pybites_was_mentioned(pb):
#     actual = pb.get_episode_numbers_for_mentioned_domain(PYBITES)
#     expected = ["106", "98", "34", "26", "14"]
#     assert sorted(actual) == sorted(expected)
#
#
# def test_get_episodes_realpython_was_mentioned(pb):
#     actual = pb.get_episode_numbers_for_mentioned_domain(REAL_PYTHON)
#     expected = [
#         "143",
#         "134",
#         "123",
#         "119",
#         "118",
#         "114",
#         "110",
#         "102",
#         "100",
#         "97",
#         "88",
#         "86",
#         "85",
#         "84",
#         "83",
#         "82",
#         "80",
#         "76",
#         "75",
#         "71",
#         "66",
#         "56",
#         "37",
#         "20",
#         "7",
#     ]
#     assert sorted(actual) == sorted(expected)
#
#
# def test_number_episodes_with_special_guests(pb):
#     actual = pb.number_episodes_with_special_guest()
#     expected = 17
#     assert actual == expected
#
#
# def test_number_episodes_with_special_guests_half_feed(pb):
#     """To prevent hardcoding the answer"""
#     org_entries = pb.entries
#     pb.entries = pb.entries[:20]
#     actual = pb.number_episodes_with_special_guest()
#     expected = 7
#     pb.entries = org_entries  # pb is module scope so restore entries
#     assert actual == expected
#
#
# def test_get_most_mentioned_domain_names_default_top_15(pb):
#     actual = pb.get_most_mentioned_domain_names()
#     # fp = feedparser
#     expected_fp5 = [
#         ("https://github.com", 120),
#         ("https://www.youtube.com", 50),
#         ("https://medium.com", 38),
#         ("https://www.python.org", 26),
#         ("https://www.reddit.com", 26),
#         ("https://docs.python.org", 25),
#         ("https://realpython.com", 24),
#         ("https://hackernoon.com", 22),
#         ("https://pypi.python.org", 20),
#         ("https://pypi.org", 16),
#         ("https://en.wikipedia.org", 14),
#         ("https://pragprog.com", 13),
#         ("https://docs.pytest.org", 11),
#         ("http://rollbar.com", 11),
#         ("https://dbader.org", 9),
#     ]
#     expected_fp6 = [("https://github.com", 119)] + expected_fp5[1:]
#     assert actual in (expected_fp5, expected_fp6)
#
#
# def test_get_most_mentioned_domain_names_top_5(pb):
#     actual = pb.get_most_mentioned_domain_names(n=5)
#     # fp = feedparser
#     expected_fp5 = [
#         ("https://github.com", 120),
#         ("https://www.youtube.com", 50),
#         ("https://medium.com", 38),
#         ("https://www.python.org", 26),
#         ("https://www.reddit.com", 26),
#     ]
#     expected_fp6 = [("https://github.com", 119)] + expected_fp5[1:]
#     assert actual in (expected_fp5, expected_fp6)
#
#
# def test_average_episode_duration_full_feed(pb):
#     actual = pb.get_average_duration_episode_in_seconds()
#     max_, min_ = "00:56:54", "00:15:27"
#     expected = Duration(avg=1439, max_=max_, min_=min_)
#     # depending the way mean is calculated, results might differ
#     expected_alt = Duration(avg=1442, max_=max_, min_=min_)
#     assert actual in (expected, expected_alt)
#
#
# def test_average_episode_duration_half_feed(pb):
#     """To prevent hardcoding the answer"""
#     num_half_episodes = int(len(pb.entries) / 2)
#     org_entries = pb.entries
#     pb.entries = pb.entries[:num_half_episodes]
#     actual = pb.get_average_duration_episode_in_seconds()
#     max_, min_ = "00:56:54", "00:16:40"
#     expected = Duration(avg=1606, max_=max_, min_=min_)
#     # depending the way mean is calculated, results might differ
#     expected_alt = Duration(avg=1607, max_=max_, min_=min_)
#     pb.entries = org_entries  # pb is module scope so restore entries
#     assert actual in (expected, expected_alt)
#
# from wc import get_sentences
#
# TEXT = """
# PyBites was founded 19th of December 2016. That means that today,
# 14th of October 2019 we are 1029 days old. Time flies when you code
# in Python. Anyways, good luck with this Bite. What is your favorite editor?
# """  # contains 5 sentences
#
# TEXT_WITH_DOTS = """
# We are looking forward attending the next Pycon in the U.S.A.
# in 2020. Hope you do so too. There is no better Python networking
# event than Pycon. Meet awesome people and get inspired. Btw this
# dot (.) should not end this sentence, the next one should. Have fun!
# """  # contains 6 sentences
#
#
# def test_get_sentences():
#     actual = get_sentences(TEXT)
#     expected = [
#         "PyBites was founded 19th of December 2016.",
#         "That means that today, 14th of October 2019 we are 1029 days old.",
#         "Time flies when you code in Python.",
#         "Anyways, good luck with this Bite.",
#         "What is your favorite editor?"
#     ]
#     assert actual == expected
#
#
# def test_dot_mid_sentence():
#     actual = get_sentences(TEXT_WITH_DOTS)
#     expected = [
#         ("We are looking forward attending the next Pycon in the "
#          "U.S.A. in 2020."),
#         "Hope you do so too.",
#         "There is no better Python networking event than Pycon.",
#         "Meet awesome people and get inspired.",
#         "Btw this dot (.) should not end this sentence, the next one should.",
#         "Have fun!"
#     ]
#     assert actual == expected
#
# import pytest
#
# from wc import Book, display_books, load_data
#
#
# @pytest.fixture(scope="session")
# def dummy_book():
#     title = "Python Testing with pytest"
#     author = "Okken, Brian"
#     year = 2017
#     rank = 1
#     rating = 5
#     return Book(title, author, year, rank, rating)
#
#
# @pytest.fixture(scope="session")
# def python_books():
#     data = load_data()
#     if isinstance(data, list):
#         return data
#     return list(data)
#
#
# def test_book_class_incorrectly():
#     with pytest.raises(TypeError):
#         Book()
#
#
# def test_book_class(dummy_book):
#     assert dummy_book.title == "Python Testing with pytest"
#     assert dummy_book.author == "Okken, Brian"
#     assert dummy_book.year == 2017
#     assert dummy_book.rank == 1
#     assert dummy_book.rating == 5
#
#
# def test_book_class_str(dummy_book):
#     actual = str(dummy_book)
#     expected = ("[001] Python Testing with pytest (2017)"
#                 "\n      Okken, Brian 5.0")
#     assert actual == expected
#
#
# def test_load_data(python_books):
#     assert len(python_books) == 36
#     assert python_books[0].author == "Bader, Dan"
#     assert python_books[-1].title == "Python for Tweens and Teens"
#     assert python_books[10].rating == 4.66
#
#
# @pytest.mark.parametrize(
#     "index, expected",
#     [
#         (0, "[001] Python Tricks (2017)"),
#         (1, "      Bader, Dan 4.74"),
#         (2, "[002] Mastering Deep Learning Fundamentals with Python (2019)"),
#         (3, "      Wilson, Richard 4.7"),
#         (4, "[006] Python Programming (2019)"),
#         (5, "      Fedden, Antony Mc 4.68"),
#         (6, "[007] Python Programming (2019)"),
#         (7, "      Mining, Joseph 4.68"),
#         (8, "[009] A Smarter Way to Learn Python (2017)"),
#         (9, "      Myers, Mark 4.66"),
#         (10, "[010] Python Crash Course (2019)"),
#         (11, "      Robert, Antonio 4.66"),
#         (12, "[011] PYTHON PROGRAMMING (2019)"),
#         (13, "      Campbell, Clive 4.66"),
#         (14, "[012] Python Programming (2019)"),
#         (15, "      Harvard, Chris 4.66"),
#         (16, "[013] Python Programming (2019)"),
#         (17, "      Samelson, Steven 4.66"),
#         (18, "[014] Python Programming (2019)"),
#         (19, "      James, Thomas 4.65"),
#     ],
# )
# def test_display_books(python_books, index, expected, capfd):
#     display_books(python_books, year=2017)
#     output = capfd.readouterr()[0].splitlines()
#     assert output[index] == expected
#
#
# @pytest.mark.parametrize(
#     "limit, expected", [(40, 72), (53, 72), (69, 72), (100, 72), (1000, 72)]
# )
# def test_display_books_plus(python_books, limit, expected, capfd):
#     display_books(python_books, limit=limit)
#     output = capfd.readouterr()[0].splitlines()
#     assert len(output) == expected
#
#
# from urllib.request import urlretrieve
#
# from wc import get_belts, TMP
#
#
# def get_data(file_no=1, tmp=TMP):
#     file_name = f'bite_scores{file_no}.json'
#     file_path = TMP / file_name
#     remote = 'https://bites-data.s3.us-east-2.amazonaws.com/'
#     if not file_path.exists():
#         urlretrieve(f'{remote}{file_name}',
#                     file_path)
#     return file_path
#
#
# def test_data_set1():
#     data = get_data(1)
#     actual = get_belts(data)
#     # py 3.7 we should be able to rely on ordering
#     expected = {
#         'white': 'January 23, 2018',
#         'yellow': 'June 20, 2018',
#         'orange': 'October 07, 2018',
#         'green': 'April 08, 2019'
#     }
#     assert actual == expected
#
#
# def test_data_set2():
#     data = get_data(2)
#     actual = get_belts(data)
#     expected = {
#         'white': 'January 06, 2018',
#         'yellow': 'January 25, 2018',
#         'orange': 'February 08, 2018',
#         'green': 'March 15, 2018',
#         'blue': 'April 29, 2018',
#         'brown': 'July 13, 2018',
#         'black': 'October 31, 2018',
#         'paneled': 'March 01, 2019',
#         'red': 'June 26, 2019'
#     }
#     assert actual == expected

#
# from wc import Account
# import pytest
#
# # write your pytest functions below, they need to start with test_
#
# a1 = Account('Jim Jones', 23.45)
# print(str(a1))
# a1.add_transaction(34)
# a1._transactions.pop()
#
# a1.add_transaction(34)
# a1.balance
# len(a1)
# a1[0]
#
# class TestAcount:
#
#     @pytest.fixture
#     def basic_account(self):
#         return Account('Jim Jones', 23.45)
#
#     def test_account(self, basic_account):
#         assert basic_account.owner=='Jim Jones'
#
#     def test_str(self, basic_account):
#         assert str(basic_account)=='Account of Jim Jones with starting amount: 23.45'
#
#     def test_repr(self, basic_account):
#         assert repr(basic_account)=="Account('Jim Jones', 23.45)"
#
#     def test_add_transaction(self, basic_account):
#         basic_account.add_transaction(45)
#         assert 45 == basic_account._transactions.pop()
#
#         with pytest.raises(ValueError):
#             basic_account.add_transaction("Hello")
#
#     def test_property(self, basic_account):
#         basic_account.add_transaction(45)
#         assert basic_account.balance==68.45
#
#     def test_len(self, basic_account):
#         basic_account.add_transaction(45)
#         assert len(basic_account)==1
#
#     def test_get_item(self, basic_account):
#         basic_account.add_transaction(45)
#         assert basic_account[0]==45
#
#     def test_eq(self, basic_account):
#         a1 = Account('Jenny Smith', 23.45)
#         assert a1==basic_account
#
#     def test_lt(self, basic_account):
#         a1 = Account('Jenny Smith', 21.45)
#         assert a1 < basic_account
#
#     def test_add(self, basic_account):
#         a1 = Account('Jenny Smith', 21.45)
#         basic_account = basic_account + a1
#         assert basic_account.balance==44.90

#
# import json
# import os
# from pathlib import Path
# from urllib.request import urlretrieve
# from operator import itemgetter
# import pytest
# from datetime import datetime
#
# from wc import (get_signs, get_sign_with_most_famous_people,
#                     signs_are_mutually_compatible, get_sign_by_date)
#
# # original source: https://zodiacal.herokuapp.com/api
# URL = "https://bites-data.s3.us-east-2.amazonaws.com/zodiac.json"
# TMP = os.getenv("TMP", "/tmp")
# PATH = Path(TMP, "zodiac.json")
#
#
# @pytest.fixture(scope='module')
# def signs():
#     if not PATH.exists():
#         urlretrieve(URL, PATH)
#     with open(PATH, encoding="utf-8") as f:
#         data = json.loads(f.read())
#     return get_signs(data)
#
# # write your pytest code here ...
# #
# # d1 =  signs()
# #
# # p1=get_sign_with_most_famous_people(d1)
#
#
# def test_get_sign_with_most_famous_people(signs):
#     famous_people = [
#         (s.name, len(s.famous_people)) for s in signs
#     ]
#     fp = max(famous_people, key=itemgetter(1))
#     assert fp == get_sign_with_most_famous_people(signs)
#
#
# def test_mutual_compatibility(signs):
#     assert True == signs_are_mutually_compatible(signs, 'Aries','Leo' )
#     assert False == signs_are_mutually_compatible(signs, 'Aries','Taurus' )
#     assert False == signs_are_mutually_compatible(signs, 'A','B' )
#
# def test_get_sign_by_date(signs):
#     dt1 = datetime(2026, 7, 4, 0, 30, 0)
#     assert 'Cancer' == get_sign_by_date(signs, dt1)
#     dt2 = datetime(2026, 1, 20, 0, 30, 0)
#     assert 'Aquarius' == get_sign_by_date(signs, dt2)
#     dt3 = datetime(2026, 12, 13, 0, 30, 0)
#     assert 'Sagittarius' == get_sign_by_date(signs, dt3)
#
# from unittest.mock import Mock, patch
# import builtins
# import pytest
#
# from wc import GuessGame, InvalidNumber
#

# write test code to reach coverage + make mutatest happy


# What is the system being tested?

# Need to test the GuessGame class.
#
# def test_init():
#     g = GuessGame(4)
#     assert g.secret_number == 4
#     assert g.max_guesses == 5
#
# def test_validate():
#
#     with pytest.raises(InvalidNumber,match='Not a number'):
#         GuessGame("abc")
#
#     with pytest.raises(InvalidNumber,match='Negative number'):
#         GuessGame(-4)
#
#     with pytest.raises(InvalidNumber,match='Number too high'):
#         GuessGame(23)
#
# # can I use a fixture
#
# @pytest.fixture
# def game_start():
#     g = GuessGame(4,2)
#     return g
#
# #
# # @patch('builtins.input', return_value='Jim')
# # def test_User_Input(mock_input):
# #     name=input("What is your name? ")
# #     assert name == 'Jim'
#
# @patch('builtins.input', side_effect=[1,2,34])
# def test_value_error(mock_input):
#     with pytest.raises(ValueError):
#         g = GuessGame(4,2)
#         g()
#
#
# @patch('builtins.input', side_effect=[1,7,4])
# def test_guess_it(mock_input, capsys):
#     g = GuessGame(4,3)
#     g()
#     out, err = capsys.readouterr()
#     assert out.split('\n')[-2] == 'You guessed it!'
#
#
# @patch('builtins.input', side_effect=[1,7,9])
# def test_sorry(mock_input):
#     g = GuessGame(4,3)
#     g()
#
#
# @patch('builtins.input', side_effect=[1,7,"abc"])
# def test_value_error(mock_input):
#     g = GuessGame(4,3)
#     try:
#         g()
#     except Exception:
#         pass

# Pybite solution:
#
# import pytest
#
# from guess import GuessGame, InvalidNumber
#
#
# def _strip_lines(output):
#     return [line.strip() for line in output.strip().splitlines()]
#
#
# def test_different_inputs():
#     with pytest.raises(InvalidNumber, match='Not a number'):
#         GuessGame('a')
#     with pytest.raises(InvalidNumber, match='Negative number'):
#         GuessGame(-1)
#     with pytest.raises(InvalidNumber, match='Number too high'):
#         GuessGame(16)
#     # these boundaries are ok
#     GuessGame(0)
#     GuessGame(15)
#
#
# @patch("builtins.input", side_effect=[1, 2, 9, 7, 11])
# def test_bad_game(input_mock, capfd):
#     expected = """
#         Guess a number:
#         Too low
#         Guess a number:
#         Too low
#         Guess a number:
#         Too high
#         Guess a number:
#         Too high
#         Guess a number:
#         Too high
#         Sorry, the number was 5
#     """
#     GuessGame('5')()  # can be casted to int
#     actual = capfd.readouterr()[0]
#     assert _strip_lines(actual) == _strip_lines(expected)
#
#
# @patch("builtins.input", side_effect=[1, 11, 9, 5])
# def test_good_game(input_mock, capfd):
#     expected = """
#         Guess a number:
#         Too low
#         Guess a number:
#         Too high
#         Guess a number:
#         You guessed it!
#     """
#     GuessGame(9)()
#     actual = capfd.readouterr()[0]
#     assert _strip_lines(actual) == _strip_lines(expected)
#
#
# @patch("builtins.input", side_effect=[1, 'a', 9, '1a', '1', 6])
# def test_continue_on_bad_inputs(input_mock, capfd):
#     expected = """
#         Guess a number:
#         Too low
#         Guess a number:
#         Enter a number, try again
#         Guess a number:
#         Too high
#         Guess a number:
#         Enter a number, try again
#         Guess a number:
#         Too low
#         Guess a number:
#         You guessed it!
#     """
#     GuessGame(6)()
#     actual = capfd.readouterr()[0]
#     assert _strip_lines(actual) == _strip_lines(expected)
#
#
# @patch("builtins.input", side_effect=['5', 2, 3])
# def test_lesser_guesses(input_mock, capfd):
#     expected = """
#         Guess a number:
#         Too high
#         Guess a number:
#         Too high
#         Guess a number:
#         Too high
#         Sorry, the number was 1
#     """
#     GuessGame(1, max_guesses=3)()
#     actual = capfd.readouterr()[0]
#     assert _strip_lines(actual) == _strip_lines(expected)

#
# import os
# import random
# import string
#
# import pytest
#
# from wc import MovieDb
#
# salt = ''.join(
#     random.choice(string.ascii_lowercase) for i in range(20)
# )
# DB = os.path.join(os.getenv("TMP", "/tmp"), f'movies_{salt}.db')
# # https://www.imdb.com/list/ls055592025/
# DATA = [
#     ("The Godfather", 1972, 9.2),
#     ("The Shawshank Redemption", 1994, 9.3),
#     ("Schindler's List", 1993, 8.9),
#     ("Raging Bull", 1980, 8.2),
#     ("Casablanca", 1942, 8.5),
#     ("Citizen Kane", 1941, 8.3),
#     ("Gone with the Wind", 1939, 8.1),
#     ("The Wizard of Oz", 1939, 8),
#     ("One Flew Over the Cuckoo's Nest", 1975, 8.7),
#     ("Lawrence of Arabia", 1962, 8.3),
# ]
# TABLE = 'movies'
#
#
# @pytest.fixture
# def db():
#     # instantiate MovieDb class using above constants
#     # do proper setup / teardown using MovieDb methods
#     # https://docs.pytest.org/en/latest/fixture.html (hint: yield)
#     m = MovieDb(DB,DATA,TABLE)
#     m.init()
#     yield m
#     m.drop_table()
# # write tests for all MovieDb's query / add / delete
#
# def test_query_title(db):
#     assert [(1, 'The Godfather', 1972, 9.2)] == db.query(title='The Godfather')
#
# def test_delete(db):
#     db.delete(2)
#     assert [] == db.query(score_gt=9.2)
#
# def test_add(db):
#     db.add('Test Movie', 1950, 10)
#     assert [(11, 'Test Movie', 1950, 10.0)] == db.query(score_gt=9.9)
#
# def test_query_year(db):
#     assert [(1, 'The Godfather', 1972, 9.2)] == db.query(year=1972)
#
# def test_query_score_gt(db):
#     assert [(2, 'The Shawshank Redemption', 1994, 9.3)] == db.query(score_gt=9.2)

#
#
# import pytest
#
# from wc import decode, encode, redirect, shorten_url
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         (1, "1"),
#         (45, "J"),
#         (255, "47"),
#         (600, "9G"),
#         (874, "e6"),
#         (1024, "gw"),
#         (2048, "x2"),
#         (3072, "Ny"),
#         (4096, "144"),
#         (5120, "1kA"),
#     ],
# )
# def test_encode(arg, expected):
#     assert encode(arg) == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         ("3W", 244),
#         ("1bO", 4576),
#         ("5e", 324),
#         ("co", 768),
#         ("18h", 4357),
#         ("1Yk", 7584),
#         ("3M", 234),
#         ("jnRFH", 286438245),
#     ],
# )
# def test_decode(arg, expected):
#     assert decode(arg) == expected
#
#
# @pytest.mark.parametrize(
#     "url, next_record, expected",
#     [
#         ("https://google.com", 5000, "https://pybit.es/1iE"),
#         ("https://youtube.com", 6000, "https://pybit.es/1yM"),
#         ("https://python.org", 7000, "https://pybit.es/1OU"),
#         ("https://medium.com", 8000, "https://pybit.es/252"),
#         ("https://tryexceptpass.org", 9000, "https://pybit.es/2la"),
#         ("https://training.talkpython.fm", 9999, "https://pybit.es/2Bh"),
#     ],
# )
# def test_shorten_url(url, next_record, expected):
#     assert shorten_url(url, next_record) == expected
#
#
# @pytest.mark.parametrize(
#     "url, expected",
#     [
#         ("https://pybit.es/1", "https://pybit.es"),
#         ("https://pybit.es/J", "https://pybit.es/pages/articles.html"),
#         ("https://pybit.es/47", "http://pbreadinglist.herokuapp.com"),
#         ("https://pybit.es/9G", "https://pybit.es/pages/challenges.html"),
#         ("https://pybit.es/e6", "https://stackoverflow.com"),
#     ],
# )
# def test_redirect(url, expected):
#     assert redirect(url) == expected
#
#
# @pytest.mark.parametrize(
#     "url, expected",
#     [
#         ("https://pybit.es/1iE", "https://google.com"),
#         ("https://pybit.es/1yM", "https://youtube.com"),
#         ("https://pybit.es/1OU", "https://python.org"),
#         ("https://pybit.es/252", "https://medium.com"),
#         ("https://pybit.es/2la", "https://tryexceptpass.org"),
#         ("https://pybit.es/2Bh", "https://training.talkpython.fm"),
#         ("https://pybit.es/bites", "Not a valid shortened url"),
#         ("https://youtu.be/gAYL5H46QnQ", "Not a valid PyBites shortened url"),
#     ]
# )
# def test_modified_links(url, expected):
#     assert redirect(url) == expected
#
#
# import pytest
#
# from wc import LightsGrid
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Turn on all lights
#         (["turn on 0,0 through 9,9"], 100),
#         # Turn on all lights
#         # Turn off selection of lights
#         # Turn on all lights again, intensity should be 100
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "turn on 0,0 through 9,9",
#             ],
#             100,
#         ),
#         # Turn on all lights
#         # Turn off 50 of the lights, intensity decreases 50
#         # Turn on 1/4 the lights again, intensity increases 25
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,9",
#                 "turn on 0,0 through 4,4",
#             ],
#             75,
#         ),
#         # Turn on all lights 3 times
#         # Intensity should not go above 100
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn on 0,0 through 9,9",
#                 "turn on 0,0 through 9,9",
#             ],
#             100,
#         ),
#     ],
# )
# def test_turn_on_lights(arg, expected):
#     lights = LightsGrid(10, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Turn off all lights even though they are not on
#         (["turn off 0,0 through 9,9"], 0),
#         # Turn on all lights
#         # Turn off all lights
#         (["turn on 0,0 through 9,9", "turn off 0,0 through 9,9"], 0),
#         # Turn on all lights
#         # Turn up all lights again intensity should increase 100
#         # Turn off 1/4 of all lights, intensity should decrease 50
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn up 1 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#             ],
#             150,
#         ),
#         # Turn on all lights
#         # Turn up all lights again intensity should increase 100
#         # Turn off 1/4 of all lights, decrease 50
#         # Turn off an over lapping sect10n, decrease 50
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn up 1 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "turn off 3,3 through 5,5",
#             ],
#             140,
#         ),
#     ],
# )
# def test_turn_off_lights(arg, expected):
#     lights = LightsGrid(10, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Toggle all lights
#         (["toggle 0,0 through 9,9"], 300),
#         # Turn on all lights
#         # Toggle all light
#         (["turn on 0,0 through 9,9", "toggle 0,0 through 9,9"], 0),
#         # Turn on all lights in grid
#         # Turn off some lights
#         # Toggle some off lights on
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "toggle 3,3 through 6,6",
#             ],
#             75,
#         ),
#     ],
# )
# def test_toggle_lights(arg, expected):
#     lights = LightsGrid(10, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Turn on all lights
#         # Turn up all light 1
#         (["turn on 0,0 through 9,9", "turn up 1 0,0 through 9,9"], 200),
#         # Turn on all lights
#         # Turn off some lights
#         # turn up some lights 3
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "turn up 3 0,0 through 4,9",
#             ],
#             225,
#         ),
#         # Turn on all lights
#         # Turn off some lights
#         # turn up all lights 5
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "turn up 5 0,0 through 9,9",
#             ],
#             500,
#         ),
#     ],
# )
# def test_turn_up_lights(arg, expected):
#     lights = LightsGrid(10, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Turn on all lights
#         # Turn down 1 all light
#         (["turn on 0,0 through 9,9", "turn down 1 0,0 through 9,9"], 0),
#         # Turn on all lights
#         # Turn off some lights
#         # turn up some lights 3
#         # Turn down 2 some lights
#         (
#             [
#                 "turn on 0,0 through 9,9",
#                 "turn off 0,0 through 4,4",
#                 "turn up 3 0,0 through 4,9",
#                 "turn down 2 0,5 through 4,9",
#             ],
#             175,
#         ),
#         # Turn on all lights
#         # turn down 2 all lights
#         (["turn on 0,0 through 9,9", "turn down 2 0,0 through 9,9"], 0),
#     ],
# )
# def test_turn_down_lights(arg, expected):
#     lights = LightsGrid(10, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# @pytest.mark.parametrize(
#     "arg, expected",
#     [
#         # Create grid of length 5 - intensity 0
#         # Turn on 1,1 through 3,3 - intensity 9
#         # Turn off 2,2 through 2,2 - intensity 8
#         # Turn up 3 0,2 through 4,2 - intensity 23
#         # Toggle 2,0 through 2,4 - intensity 24
#         # Turn down 2 2,2 through 3,4 - intensity 19
#         (
#             [
#                 "turn on 1,1 through 3,3",
#                 "turn off 2,2 through 2,2",
#                 "turn up 3 0,2 through 4,2",
#                 "toggle 2,0 through 2,4",
#                 "turn down 2 2,2 through 3,4",
#             ],
#             19,
#         )
#     ],
# )
# def test_example_with_bite(arg, expected):
#     lights = LightsGrid(5, arg)
#     lights.follow_instructions()
#     assert lights.lights_intensity == expected
#
#
# from abc import ABCMeta
# from dataclasses import dataclass
# from urllib.error import URLError
#
# import pytest  # type: ignore
#
# from wc import (
#     TMP,
#     TODAY,
#     File,
#     LeaderBoard,
#     NYTimes,
#     Poll,
#     RealClearPolitics,
#     Site,
#     Soup,
#     Web,
# )
#
# CLEAN_UP = False
#
#
# @pytest.fixture(scope="module")
# def test_file():
#     file = File("test.html")
#     yield file
#     if CLEAN_UP:
#         if file.path.exists():
#             file.path.unlink()
#
#
# @pytest.fixture(scope="module")
# def rcp():
#     rcp_file = File("realclearpolitics.html")
#     rcp_url = (
#         "https://bites-data.s3.us-east-2.amazonaws.com/"
#         "2020-03-10_realclearpolitics.html"
#     )
#     rcp_web = Web(rcp_url, rcp_file)
#     yield RealClearPolitics(rcp_web)
#     if CLEAN_UP:
#         if rcp_web.file.path.exists():
#             rcp_web.file.path.unlink()
#
#
# @pytest.fixture(scope="module")
# def nyt():
#     nyt_file = File("nytimes.html")
#     nyt_url = ("https://bites-data.s3.us-east-2.amazonaws.com/"
#                "2020-03-10_nytimes.html")
#     nyt_web = Web(nyt_url, nyt_file)
#     yield NYTimes(nyt_web)
#     if CLEAN_UP:
#         if nyt_web.file.path.exists():
#             nyt_web.file.path.unlink()
#
#
# def test_file_class():
#     file = File("empty.html")
#     assert str(file.path) == f"{TMP}/{TODAY}_{file.name}"
#     assert file.data is None
#
#
# def test_web(test_file):
#     url = "https://projects.fivethirtyeight.com/polls/"
#     test_web = Web(url, test_file)
#     assert test_web.url == url
#     assert isinstance(test_web.file, File)
#     assert isinstance(test_web.soup, Soup)
#
#
# def test_web_bad_url():
#     file = File("clamytoe.html")
#     url = "https://clamytoe.dev"
#     test_web = Web(url, file)
#     with pytest.raises(URLError) as e:
#         test_web.data
#     error = str(e.value)
#     assert 'urlopen error' in error
#
#
# def test_poll(rcp):
#     table = rcp.find_table()
#     rows = rcp.parse_rows(table)
#     poll = rows[0]
#     assert isinstance(rows, list)
#     assert isinstance(poll, Poll)
#     assert isinstance(poll.Sanders, float)
#
#
# def test_leaderboard(nyt):
#     table = nyt.find_table()
#     rows = nyt.parse_rows(table)
#     leaderboard = rows[0]
#     assert isinstance(rows, list)
#     assert isinstance(leaderboard, LeaderBoard)
#     assert isinstance(leaderboard.Delegates, int)
#     assert isinstance(leaderboard.Coverage, int)
#
#
# def test_rcp_stats(rcp, capfd):
#     expected = {"Biden": 1244.0, "Sanders": 1248.0, "Gabbard": 64.0}
#     rcp.stats(3)
#     output = capfd.readouterr()[0].splitlines()
#     assert "RealClearPolitics" in output
#     assert f"{'=' * 17}" in output
#     candidates = {}
#     for candidate in output[3:-1]:
#         name, votes = candidate.strip().split(": ")
#         candidates[name] = float(votes)
#     assert candidates["Biden"] == expected["Biden"]
#     assert candidates["Sanders"] == expected["Sanders"]
#     assert candidates["Gabbard"] == expected["Gabbard"]
#
#
# def test_nyt(nyt, capfd):
#     nyt.stats()
#     output = capfd.readouterr()[0].splitlines()
#     assert f"{'=' * 33}" in output
#     assert f"{'-' * 33}" in output
#     assert "National Polling Average: 29%" in output
#     assert "       Pledged Delegates: 610" in output
#     assert "Individual Contributions: $11.1m" in output
#     assert "    Weekly News Coverage: 3" in output
#
# import pytest
#
# from wc import Bracket, Taxed, Taxes
#
# bracket_2020 = [
#     Bracket(9_875, 0.1),
#     Bracket(40_125, 0.12),
#     Bracket(85_525, 0.22),
#     Bracket(163_300, 0.24),
#     Bracket(207_350, 0.32),
#     Bracket(518_400, 0.35),
#     Bracket(518_401, 0.37),
# ]
#
#
# @pytest.fixture(scope="module")
# def taxes_2019():
#     income = 40_000
#     return Taxes(income)
#
#
# @pytest.fixture(scope="module")
# def taxes_2020_low():
#     income = 8_000
#     return Taxes(income, bracket_2020)
#
#
# @pytest.fixture(scope="module")
# def taxes_2020_over():
#     income = 1_000_000
#     return Taxes(income, bracket_2020)
#
#
# def test_values(taxes_2019):
#     assert taxes_2019.income == 40_000
#     assert taxes_2019.total == 4_658.50
#     assert taxes_2019.tax_rate == 11.65
#     assert isinstance(taxes_2019.bracket, list)
#     assert isinstance(taxes_2019.bracket[0], Bracket)
#
#
# def test_taxes(taxes_2019):
#
#     assert len(taxes_2019.tax_amounts) == 3
#     assert isinstance(taxes_2019.tax_amounts[0], Taxed)
#     assert taxes_2019.tax_amounts[2].tax == 115.50
#
#
# def test_summary(taxes_2019):
#     output = str(taxes_2019).splitlines()
#     assert len(output) == 5
#     assert "Summary Report" in output[0]
#
#
# def test_low_income(taxes_2020_low):
#     assert taxes_2020_low.taxes == 800.00
#
#
# def test_report(taxes_2020_over, capfd):
#     taxes_2020_over.report()
#     output = capfd.readouterr()[0].strip().splitlines()
#     print("Output:")
#     print(output)
#     assert len(output) == 17
#     assert "Summary Report" in output[0]
#     assert "Taxes Breakdown" in output[6]
#     assert "=" in output[1]
#     assert len(output[1]) == 34
#     assert "-" in output[-2]
#     assert "14,096.00" in output[-5]
#     assert "0.24" in output[-6]
#
# import pytest
#
# from wc import num_ops
#
#
# @pytest.mark.parametrize('test_input, expected', [
#     (10, 6), (12, 9), (15, 17),
#     (33, 18), (55, 24), (102, 25),
#     (1985, 42), (2020, 24), (3012, 22)
# ])
# def test_num_ops(test_input, expected):
#     assert num_ops(test_input) == expected
#
# from wc import shortest_path
#
# simple = {
#           'a': {'b': 2, 'c': 4, 'e': 1},
#           'b': {'a': 2, 'd': 3},
#           'c': {'a': 4, 'd': 6},
#           'd': {'c': 6, 'b': 3, 'e': 2},
#           'e': {'a': 1, 'd': 2}
#           }
#
# major = {
#           'a': {'w': 14, 'x': 7, 'y': 9},
#           'b': {'w': 9, 'z': 6},
#           'w': {'a': 14, 'b': 9, 'y': 2},
#           'x': {'a': 7,  'y': 10, 'z': 15},
#           'y': {'a': 9,  'w': 2, 'x': 10, 'z': 11},
#           'z': {'b': 6,  'x': 15, 'y': 11},
#         }
#
#
# def test_graph_simple():
#     actual = shortest_path(simple, 'a', 'd')
#     expected = (3, ['a', 'e', 'd'])
#     assert actual == expected
#
#
# def test_graph_major():
#     actual = shortest_path(major, 'a', 'b')
#     expected = (20, ['a', 'y', 'w', 'b'])
#     assert actual == expected
#
# from wc import get_father_days, generate_father_day_planning
#
# CALENDAR_OUTPUT = """February 23
# - Russia
#
# March 19
# - Andora
# - Bolivia
# - Honduras
# - Italy
# - Liechtenstein
# - Portugal
# - Spain
#
# May 10
# - Romania
#
# May 21
# - Germany
#
# June 7
# - Austria
# - Belgium
#
# June 14
# - U.S.
# - Canada
# - U.K.
#
# June 17
# - El Salvador
# - Guatemala
#
# June 21
# - Egypt
# - Jordan
# - Lebanon
# - Syria
# - Uganda
#
# June 23
# - Nicaragua
# - Poland
#
# August 9
# - Samoa
# - Brazil
#
# September 6
# - Fiji
# - New Guinea
# - Australia
# - New Zealand
#
# November 8
# - Estonia
# - Finland
# - Iceland
# - Norway
# - Sweden"""
#
#
# def test_get_father_days_default():
#     father_days = get_father_days()
#     assert len(father_days) == 12
#     number_countries = sum(len(val) for val in father_days.values())
#     assert number_countries == 35
#     assert father_days['June 14'] == ['U.S.', 'Canada', 'U.K.']
#     assert father_days['March 19'] == [
#         'Andora', 'Bolivia', 'Honduras', 'Italy',
#         'Liechtenstein', 'Portugal', 'Spain']
#     assert father_days['June 23'] == ['Nicaragua', 'Poland']
#     assert father_days['August 9'] == ['Samoa', 'Brazil']
#     assert father_days['June 7'] == ['Austria', 'Belgium']
#     assert father_days['May 21'] == ['Germany']
#
#
# def test_get_father_days_other_years():
#     father_days = get_father_days(year=2021)
#     # changing dates
#     assert father_days['June 20'] == ['U.S.', 'Canada', 'U.K.']
#     assert father_days['August 8'] == ['Samoa', 'Brazil']
#     assert father_days['May 13'] == ['Germany']
#     assert father_days['June 13'] == ['Austria', 'Belgium']
#     father_days = get_father_days(year=2022)
#     assert father_days['May 26'] == ['Germany']
#     assert father_days['June 12'] == ['Austria', 'Belgium']
#     # remains the same
#     assert father_days['March 19'] == [
#         'Andora', 'Bolivia', 'Honduras', 'Italy',
#         'Liechtenstein', 'Portugal', 'Spain']
#
#
# def test_generate_father_day_planning(capfd):
#     generate_father_day_planning()
#     actual = capfd.readouterr()[0]
#     assert actual.strip() == CALENDAR_OUTPUT
#
# import pytest
#
# from wc import make_changes
#
# british = [1, 2, 5, 10, 20, 50]
# usa = [1, 5, 10, 25, 50]
#
#
# @pytest.mark.parametrize("change, country, expected", [
#     (3, british, 2), (5, british, 4),
#     (11, british, 12), (15, british, 22),
#     (20, british, 41), (36, british, 175),
#     (52, british, 508), (57, british, 670),
#     (77, british, 1802), (3, usa, 1),   # usa 1
#     (5, usa, 2), (12, usa, 4),
#     (15, usa, 6), (20, usa, 9),
#     (36, usa, 24), (57, usa, 62),
#     (77, usa, 134), (100, usa, 292),
#     (107, usa, 335),
# ])
# def test_coin(change, country, expected):
#     assert make_changes(change, country) == expected
#
# import pytest
# from typing import List
#
# from wc import (
#     count_n_repetitions,
#     count_n_reps_or_n_chars_following,
#     check_surrounding_chars,
# )
#
#
# @pytest.mark.parametrize(
#     "n, text, expected",
#     [
#         (1, "", 0),
#         (1, "1", 0),
#         (1, "11", 1),
#         (2, "1", 0),
#         (2, "111", 1),
#         (2, "1122", 0),
#         (2, "1112345", 1),
#     ],
# )
# def test_count_n_repetitions_digits(n, text, expected):
#     assert count_n_repetitions(text, n=n) == expected
#
#
# @pytest.mark.parametrize(
#     "n, text, expected",
#     [
#         (1, "a", 0),
#         (1, "aa", 1),
#         (1, "????{{{?}}}", 7),
#         (2, "b", 0),
#         (2, "ccc", 1),
#         (2, "ZZaa", 0),
#         (2, "ZZzz", 0),
#         (2, "zzZZ", 0),
#         (2, r" \\\ ", 1),
#         (2, "   Spaces are fun", 1),
#         (2, "\n\n\nAs are newlines\n\n\n", 2),
#         (2, "As \t\t\t are tabs\t\t", 1),
#     ],
# )
# def test_count_n_repetitions_chars(n, text, expected):
#     assert count_n_repetitions(text, n=n) == expected
#
#
# @pytest.mark.parametrize(
#     "n, text, expected",
#     [
#         (1, "Ä", 0),
#         (1, "ÄÄ", 1),
#         (1, "※※※ - Monster Hunter - ※※※", 4),
#         (2, "Ö", 0),
#         (2, "ßßß", 1),
#         (2, "ZZÄÄ", 0),
#         (2, "Greek: εζεζεζεηηηη", 2),
#     ],
# )
# def test_count_n_repetitions_unicode(n, text, expected):
#     assert count_n_repetitions(text, n=n) == expected
#
#
# @pytest.mark.parametrize(
#     "n, char, text, expected",
#     [
#         (1, "", "", 0),
#         (2, "", "1112345", 1),
#         (1, "", "????{{{?}}}", 7),
#         (2, "", "\n\n\nAs are newlines\n\n\n", 2),
#     ],
# )
# def test_count_n_reps_or_n_chars_following_no_char(n, char, text, expected):
#     assert count_n_reps_or_n_chars_following(text, n=n, char=char) == expected
#
#
# @pytest.mark.parametrize(
#     "n, char, text, expected",
#     [
#         (1, "z", "", 0),
#         (2, "z", "1112345", 1),
#         (1, "z", "????{{{?}}}", 7),
#         (2, "z", "\n\n\nAs are newlines\n\n\n", 2),
#     ],
# )
# def test_count_n_reps_or_n_chars_following_no_containing_char(n, char, text, expected):
#     assert count_n_reps_or_n_chars_following(text, n=n, char=char) == expected
#
#
# @pytest.mark.parametrize(
#     "n, char, text, expected",
#     [
#         (1, "z", "zz Don't count double!", 1),
#         (1, "z", "9z", 1),
#         (1, "z", "9zz", 2),
#         (1, "Z", "9Zz", 1),
#         (1, "?", "????{{{?}}}", 8),
#         (1, "[", "????[[[?]]]", 8),
#         (1, "]", "????[[[?]]]", 8),
#         (1, "^", "Hello^there", 2),
#         (2, "z", "\n\n\nzz newlines\n\n", 2),
#         (2, "a", "Kai is mean...aarg", 2),
#         (2, "\t", "But bob isn't...\t\t", 2),
#     ],
# )
# def test_count_n_reps_or_n_chars_following_mix(n, char, text, expected):
#     assert count_n_reps_or_n_chars_following(text, n=n, char=char) == expected
#
#
# @pytest.mark.parametrize(
#     "surrounding_chars, text, expected",
#     [
#         (["Z", "A"], "ZZZZZ", 3),
#         (["Z", "A"], "ABCCBAAAZz", 2),
#         (["\n", "\t"], "\nK\nA\tI\t", 3),
#         (["R", "?", "^"], "SPECIAL^C^HARS?", 2),
#         (["^", "$"], "^S^tar$t$", 2),
#         ([":", "|"], "?:A:lmost|t|here", 2),
#     ],
# )
# def test_check_surrounding_chars_valid(surrounding_chars: List[str], text, expected):
#     assert check_surrounding_chars(text, surrounding_chars) == expected
#
# import pandas as pd
# import pytest
#
# from wc import get_data, process_data, summary_report, yearly_report, URL
#
#
# @pytest.fixture(scope="function")
# def df():
#     return process_data(URL)
#
#
# def test_data(df):
#     assert isinstance(df, pd.DataFrame)
#
#
# @pytest.mark.parametrize(
#     "line, expected",
#     [
#         (0, "sum          mean        max"),
#         (1, "year"),
#         (2, "2013  484247.51  40353.959167   81777.35"),
#         (3, "2014  470532.51  39211.042500   75972.56"),
#         (4, "2015  608473.83  50706.152500   97237.42"),
#         (5, "2016  733947.03  61162.252500  118447.83"),
#     ],
# )
# def test_summary_report(df, capfd, line, expected):
#     summary_report(df)
#     output = capfd.readouterr()[0].split("\n")
#     assert output[line].strip() == expected
#
#
# @pytest.mark.parametrize(
#     "lst, expected", [(["median"], "median"), (["min", "max"], "min        max"),]
# )
# def test_summary_report_custom(df, capfd, lst, expected):
#     summary_report(df, lst)
#     output = capfd.readouterr()[0].split("\n")
#     assert output[0].strip() == expected
#
#
# @pytest.mark.parametrize(
#     "year, expected",
#     [
#         (2013, "34595.13"),
#         (2014, "24797.29"),
#         (2015, "39430.44"),
#         (2016, "52981.73"),
#     ],
# )
# def test_yearly_report(df, capfd, year, expected):
#     yearly_report(df, year)
#     output = capfd.readouterr()[0].split("\n")
#     assert output[9].split()[1].strip() == expected
#
#
# @pytest.mark.parametrize("year", [1972, 2000, 2020])
# def test_yearly_report_with_invalid_year(df, year):
#     msg = f"<ExceptionInfo ValueError('The year {year} is not included in the report!') tblen=2>"
#     with pytest.raises(ValueError) as e:
#         yearly_report(df, year)
#     assert str(e) == msg
#
# from dataclasses import dataclass, field
# from random import shuffle
# from typing import List
#
# import pytest
#
# from wc import Suit, Rank, Card, BridgeHand
#
#
# @dataclass
# class TestHand:
#     card_string: str
#     doubletons: int
#     singletons: int
#     voids: int
#     hcp: int
#     ssp: int
#     total_points: int
#     ltc: int
#     card_list: List[Card] = field(init=False)
#
#     def __post_init__(self):
#         """ Generate actual list of Card instances from card_string """
#         self.card_list = []
#         for suit_holding in self.card_string.split():
#             suit = Suit[suit_holding[0]]
#             for rank in suit_holding[2:]:
#                 card = Card(suit, Rank[rank])
#                 self.card_list.append(card)
#         shuffle(self.card_list)
#
#
# test_hands = [
#     TestHand("S:AKJ H:QJT9 D:5432 C:AK", 1, 0, 0, 18, 1, 19, 6),
#     TestHand("S:A76 H:KT75 D:KQ2 C:AK8", 0, 0, 0, 19, 0, 19, 6),
#     TestHand("S:AKQJT98765432", 0, 0, 3, 10, 9, 19, 0),
#     TestHand("S:5432 H:5432 D:543 C:32", 1, 0, 0, 0, 1, 1, 11),
#     TestHand("S:K642 H:Q985 D:AT64 C:4", 0, 1, 0, 9, 2, 11, 7),
#     TestHand("S:KQ3 H:Q76 D:J43 C:J987", 0, 0, 0, 9, 0, 9, 9),
#     TestHand("S:A64 H:72 D:KJ8542 C:AJ", 2, 0, 0, 13, 2, 15, 7),
#     TestHand("S:AT4 H:86 D:A984 C:AKT7", 1, 0, 0, 15, 1, 16, 7),
#     TestHand("S:J972 H:9 D:98742 C:T54", 0, 1, 0, 1, 2, 3, 10),
#     TestHand("S:9854 H:K43 D:Q5 C:9873", 1, 0, 0, 5, 1, 6, 10),
#     TestHand("S:KT943 H:T63 D:JT5 C:97", 1, 0, 0, 4, 1, 5, 10),
#     TestHand("S:T9732 H:J86 D:K93 C:86", 1, 0, 0, 4, 1, 5, 10),
#     TestHand("S:KT8 H:94 D:AJT4 C:6532", 1, 0, 0, 8, 1, 9, 9),
#     TestHand("S:AQT92 H:J763 D:763 C:6", 0, 1, 0, 7, 2, 9, 8),
#     TestHand("S:AK94 H:K743 D:AKT C:72", 1, 0, 0, 17, 1, 18, 6),
#     TestHand("S:A974 D:AK94 C:QJ932", 0, 0, 1, 14, 3, 17, 5),
#     TestHand("S:J873 H:KJ62 D:A96 C:K8", 1, 0, 0, 12, 1, 13, 8),
#     TestHand("S:T732 H:T2 D:JT8 C:AK96", 1, 0, 0, 8, 1, 9, 9),
#     TestHand("S:KT H:AK975 D:QJT2 C:KJ", 2, 0, 0, 17, 2, 19, 5),
#     TestHand("S:KJT97 H:AQ843 D:86 C:5", 1, 1, 0, 10, 3, 13, 6),
# ]
#
# hand_pairs = [(BridgeHand(hand.card_list), hand) for hand in test_hands]
#
# malformed_hands = [
#     TestHand("S:AKJ H:QJT9 D:765432 C:AK", 1, 0, 0, 18, 1, 19, 6),
#     TestHand("S:A H:K D:Q2 C:K8", 0, 0, 0, 19, 0, 19, 6),
# ]
#
#
# def test_null_cards():
#     with pytest.raises(TypeError):
#         BridgeHand(None)
#
#
# def test_wrong_type():
#     with pytest.raises(TypeError):
#         BridgeHand(42)
#
#
# def test_wrong_cards():
#     with pytest.raises(ValueError):
#         BridgeHand([Card(Suit.S, Rank.A)] + [None] * 12)
#
#
# @pytest.mark.parametrize("hand", malformed_hands)
# def test_wrong_number_of_cards(hand):
#     with pytest.raises(ValueError):
#         BridgeHand(hand.card_list)
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_str(bridge_hand, test_hand):
#     assert str(bridge_hand) == test_hand.card_string
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_doubletons(bridge_hand, test_hand):
#     assert bridge_hand.doubletons == test_hand.doubletons
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_hcp(bridge_hand, test_hand):
#     assert bridge_hand.hcp == test_hand.hcp
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_singletons(bridge_hand, test_hand):
#     assert bridge_hand.singletons == test_hand.singletons
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_voids(bridge_hand, test_hand):
#     assert bridge_hand.voids == test_hand.voids
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_ssp(bridge_hand, test_hand):
#     assert bridge_hand.ssp == test_hand.ssp
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_total_points(bridge_hand, test_hand):
#     assert bridge_hand.total_points == test_hand.total_points
#
#
# @pytest.mark.parametrize("bridge_hand, test_hand", hand_pairs)
# def test_ltc(bridge_hand, test_hand):
#     assert bridge_hand.ltc == test_hand.ltc

#
# ####
# import pytest
#
# from wc import BLOSUM62, matrix_score, closest_match
#
# # Grabbed from ftp://ftp.ncbi.nih.gov/blast/matrices/PAM70
# # Fixed width table with width of 4
# PAM70 = """#
# # This matrix was produced by "pam" Version 1.0.6 [28-Jul-93]
# #
# # PAM 70 substitution matrix, scale = ln(2)/2 = 0.346574
# #
# # Expected score = -2.77, Entropy = 1.60 bits
# #
# # Lowest score = -11, Highest score = 13
# #
#     A   R   N   D   C   Q   E   G   H   I   L   K   M   F   P   S   T   W   Y   V   B   Z   X   *
# A   5  -4  -2  -1  -4  -2  -1   0  -4  -2  -4  -4  -3  -6   0   1   1  -9  -5  -1  -1  -1  -2 -11
# R  -4   8  -3  -6  -5   0  -5  -6   0  -3  -6   2  -2  -7  -2  -1  -4   0  -7  -5  -4  -2  -3 -11
# N  -2  -3   6   3  -7  -1   0  -1   1  -3  -5   0  -5  -6  -3   1   0  -6  -3  -5   5  -1  -2 -11
# D  -1  -6   3   6  -9   0   3  -1  -1  -5  -8  -2  -7 -10  -4  -1  -2 -10  -7  -5   5   2  -3 -11
# C  -4  -5  -7  -9   9  -9  -9  -6  -5  -4 -10  -9  -9  -8  -5  -1  -5 -11  -2  -4  -8  -9  -6 -11
# Q  -2   0  -1   0  -9   7   2  -4   2  -5  -3  -1  -2  -9  -1  -3  -3  -8  -8  -4  -1   5  -2 -11
# E  -1  -5   0   3  -9   2   6  -2  -2  -4  -6  -2  -4  -9  -3  -2  -3 -11  -6  -4   2   5  -3 -11
# G   0  -6  -1  -1  -6  -4  -2   6  -6  -6  -7  -5  -6  -7  -3   0  -3 -10  -9  -3  -1  -3  -3 -11
# H  -4   0   1  -1  -5   2  -2  -6   8  -6  -4  -3  -6  -4  -2  -3  -4  -5  -1  -4   0   1  -3 -11
# I  -2  -3  -3  -5  -4  -5  -4  -6  -6   7   1  -4   1   0  -5  -4  -1  -9  -4   3  -4  -4  -3 -11
# L  -4  -6  -5  -8 -10  -3  -6  -7  -4   1   6  -5   2  -1  -5  -6  -4  -4  -4   0  -6  -4  -4 -11
# K  -4   2   0  -2  -9  -1  -2  -5  -3  -4  -5   6   0  -9  -4  -2  -1  -7  -7  -6  -1  -2  -3 -11
# M  -3  -2  -5  -7  -9  -2  -4  -6  -6   1   2   0  10  -2  -5  -3  -2  -8  -7   0  -6  -3  -3 -11
# F  -6  -7  -6 -10  -8  -9  -9  -7  -4   0  -1  -9  -2   8  -7  -4  -6  -2   4  -5  -7  -9  -5 -11
# P   0  -2  -3  -4  -5  -1  -3  -3  -2  -5  -5  -4  -5  -7   7   0  -2  -9  -9  -3  -4  -2  -3 -11
# S   1  -1   1  -1  -1  -3  -2   0  -3  -4  -6  -2  -3  -4   0   5   2  -3  -5  -3   0  -2  -1 -11
# T   1  -4   0  -2  -5  -3  -3  -3  -4  -1  -4  -1  -2  -6  -2   2   6  -8  -4  -1  -1  -3  -2 -11
# W  -9   0  -6 -10 -11  -8 -11 -10  -5  -9  -4  -7  -8  -2  -9  -3  -8  13  -3 -10  -7 -10  -7 -11
# Y  -5  -7  -3  -7  -2  -8  -6  -9  -1  -4  -4  -7  -7   4  -9  -5  -4  -3   9  -5  -4  -7  -5 -11
# V  -1  -5  -5  -5  -4  -4  -4  -3  -4   3   0  -6   0  -5  -3  -3  -1 -10  -5   6  -5  -4  -2 -11
# B  -1  -4   5   5  -8  -1   2  -1   0  -4  -6  -1  -6  -7  -4   0  -1  -7  -4  -5   5   1  -2 -11
# Z  -1  -2  -1   2  -9   5   5  -3   1  -4  -4  -2  -3  -9  -2  -2  -3 -10  -7  -4   1   5  -3 -11
# X  -2  -3  -2  -3  -6  -2  -3  -3  -3  -3  -4  -3  -3  -5  -3  -1  -2  -7  -5  -2  -2  -3  -3 -11
# * -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11 -11   1"""
#
# # For this bite assume that the proteins are already aligned
# # and that no gaps or insertions are present
#
#
# sequence_pairs = [
#     (
#         "MSIQHFRVALIPFFAAFCLPVFAHPETLVKVKDAEDKLGARVGYIELDLNSGKILESFRPEERFPMMSTFKVLLCGAVLSRVDAG",
#         "MSIaHFRVALIPFFAAFCLPVFAHPETLVKVKiAEDKLGARVGYIELDLNSGKILESFRPgERFPMMSTFKVLLCGAVLSRVDAG",
#     ),
#     (
#         "QEQLGRRIHYSQNDLVEYSPVTEKHLTDGMTVRELCSAAITMSDNTAANLLLTTIGGPKELTAFLHNMGDHVTRLDRWEPELNEA",
#         "QEaLGRRIHiSQNDLVEYpPVTEKHLTsGMTVRngCSAAITMSDNTppNLaaTTIGGlKELTAFLHNMGhHVTRLhRWEPELNiA",
#     ),
#     ("IPNDERDTTMPAAMATTLRKLLTGELLTLASRQQ", "IPNfnRDppMPppMpppLRKaaTGELgTLtSRdQ"),
#     (
#         "LIDWMEADKVAGPLLRSALPAGWFIADKSGAGERGSRGIIAALGPDGKPSRIVVIYTTGSQATMDERNRQIAEIGASLIKHW",
#         "LIDWMsADKpGaqLLRSALPaAfFIADKdGgGfeGSRGggppLGPDGKPSRIttIYTTGSQpTiDEpNReIAEIGASLIKHW",
#     ),
# ]
#
# HUMAN_INSULIN = "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn"
#
# INSULIN_VARIANTS_TIES = [
#     "mQlwmrllpllallalwgpdpaaaDvnqhlcgshlvealylvcgergDDytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn",  # Tie
#     "mIlwmrllpllallalwgpdpaaaDvnqhlcgshlvealylvcgergDDytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn",  # Tie
#     "mRlwmrllpllallalwgpdpaaaDvnqhlcgshlvealylvcgergDDytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn",  # Ties in BLOSUM62 but not PAM70
#     "mWlwmrllpllallalwgpdpaaaDvnqhlcgshlvealylvcgergDDytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycn",  # Lower in all
# ]
#
# INSULIN_BEST_SCORING = [
#     "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsicslyqlenycD",  # PAM70
#     "malwmrllpllallalwgpdpaaafvnqhlcgshlvealylvcgergffytpktrreaedlqvgqvelgggpgagslqplalegslqkrgiveqcctsVcslyqlenycn",  # BLOSUM62
# ]
#
# INSULIN_VARIANTS_NO_TIE = INSULIN_VARIANTS_TIES + INSULIN_BEST_SCORING
#
#
# @pytest.mark.parametrize(
#     "seqs,matrix,expected_score",
#     list(
#         zip(
#             sequence_pairs,
#             [BLOSUM62] * len(sequence_pairs),
#             [412, 355, 86, 304],
#         )
#     )
#     + list(zip(sequence_pairs, [PAM70] * len(sequence_pairs), [530, 438, 105, 363])),
# )
# def test_matrix_score(seqs, matrix, expected_score):
#     """
#     Test if the matrix_score function returns the correct value
#     """
#     seq1, seq2 = seqs
#     assert matrix_score(seq1, seq2, matrix) == expected_score
#
#
# def test_matrix_score_error():
#     """
#     Check if inputting an invalid character raises and error
#     """
#     # Exception should be of type AminoAcidNotFoundError but leaving it to user to implement the class
#     # Since we cannot rely on importing this, we test the string output
#
#     with pytest.raises(Exception) as kerr:
#         matrix_score("MAAAAG", "MAAAAO", PAM70)
#
#     assert (
#         repr(kerr.value)
#         == "AminoAcidNotFoundError(\"Scoring matrix does not support scoring for: ('G', 'O')\")"
#         or repr(kerr.value)
#         == "AminoAcidNotFoundError(\"Scoring matrix does not support scoring for: ('O', 'G')\")"
#     )
#
#
# @pytest.mark.parametrize(
#     "matrix,index_best", [(BLOSUM62, -1), (PAM70, -2)]
# )
# def test_best_hit(matrix, index_best):
#     """
#     Check if the correct best hit is returned
#     """
#     best_hit = closest_match(
#         HUMAN_INSULIN, INSULIN_VARIANTS_NO_TIE, matrix
#     )
#     assert isinstance(best_hit, str)
#     assert best_hit.upper() == INSULIN_VARIANTS_NO_TIE[index_best].upper()
#
#
# @pytest.mark.parametrize("matrix,to_index", [(BLOSUM62, 3), (PAM70, 2)])
# def test_best_hit_ties(matrix, to_index):
#     """
#     Check if multiple best hits are dealt with correctly
#     """
#     best_hits = closest_match(
#         HUMAN_INSULIN, INSULIN_VARIANTS_TIES, matrix
#     )
#     assert isinstance(best_hits, list)
#     assert sorted([s.upper() for s in best_hits]) == sorted(
#         [s.upper() for s in INSULIN_VARIANTS_TIES[:to_index]]
#     )
#
#
# def test_best_hit_none():
#     """
#     Test if empty query returns a None
#     """
#     assert closest_match("AAA", []) is None
#
#
# def test_best_hit_single_invalid_sequence():
#     """
#     Check if the sequence is validated if only one sequence is input
#     """
#     with pytest.raises(Exception) as kerr:
#         closest_match("MAAAAG", ["MAAAAO"], PAM70)
#
#     assert (
#         repr(kerr.value)
#         == "AminoAcidNotFoundError(\"Scoring matrix does not support scoring for: ('G', 'O')\")"
#         or repr(kerr.value)
#         == "AminoAcidNotFoundError(\"Scoring matrix does not support scoring for: ('O', 'G')\")"
#     )

#
# import pytest
#
# from wc import calculate_score
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ('--------------------', 0),
#                         ('X X X X X X X X X XXX', 300),
#                         ('1-1-1-1-1-1-1-1-1-1-', 10),
#                         ('8/9-X X 6/4/X 8-X XXX', 194),
#                         ('169-X X 8-41X X 9-53', 140),
#                         ('-7188/9-X X X X X XXX', 224),
#                         ('36546/819/7--/717/3/-', 117),
#                         ('X -/X 5-8/9-X 811-4/X', 137),
#                         ('6271X 9-8/X X 35725/8', 140),
#                         ('X 9/8/7/6/5/4/3/2/X1/', 165),
#                         ('X 7/729/X X X 236/7/3', 168),
#                         ('X X X X 9/X X 9/9/XXX', 247),
#                         ('8/549-X X 5/53639/9/X', 149),
#                         ('X 7/9-X -88/-6X X X81', 167),
#                         ('X 9/5/72X X X 9-8/9/X', 187),
#                         ('X -/X X X X X X X XXX', 280),
#                         ('X 1/X X X X X X X XXX', 280),
#                         ('X 2/X X X X X X X XXX', 280),
#                         ('X 3/X X X X X X X XXX', 280),
#                         ('X 4/X X X X X X X XXX', 280),
#                         ('X 5/X X X X X X X XXX', 280),
#                         ('X 6/X X X X X X X XXX', 280),
#                         ('X 7/X X X X X X X XXX', 280),
#                         ('X 8/X X X X X X X XXX', 280),
#                         ('X 9/X X X X X X X XXX', 280),
#                         ('-/X X X X X X X X XX-', 280),
#                         ('1/X X X X X X X X XX-', 280),
#                         ('2/X X X X X X X X XX-', 280),
#                         ('3/X X X X X X X X XX-', 280),
#                         ('4/X X X X X X X X XX-', 280),
#                         ('5/X X X X X X X X XX-', 280),
#                         ('6/X X X X X X X X XX-', 280),
#                         ('7/X X X X X X X X XX-', 280),
#                         ('8/X X X X X X X X XX-', 280),
#                         ('9/X X X X X X X X XX-', 280),
#                         ('X X X X X X X X X X-/', 280),
#                         ('X X X X X X X X X X18', 280),
#                         ('X X X X X X X X X X26', 280),
#                         ('X X X X X X X X X X34', 280),
#                         ('X X X X X X X X X X42', 280),
#                         ('X X X X X X X X X X5-', 280),
#                         ('-/X X X X X X X X XX1', 281),
#                         ('1/X X X X X X X X XX1', 281),
#                         ('2/X X X X X X X X XX1', 281),
#                         ('3/X X X X X X X X XX1', 281),
#                         ('4/X X X X X X X X XX1', 281),
#                         ('5/X X X X X X X X XX1', 281),
#                         ('6/X X X X X X X X XX1', 281),
#                         ('7/X X X X X X X X XX1', 281),
#                         ('8/X X X X X X X X XX1', 281),
#                         ('9/X X X X X X X X XX1', 281),
#                         ('X X X X X X X X X X1/', 281),
#                         ('X X X X X X X X X X27', 281),
#                         ('X X X X X X X X X X35', 281),
#                         ('X X X X X X X X X X43', 281),
#                         ('X X X X X X X X X X51', 281),
#                         ('X X X X X X X X X 54', 263),
#                         ('X X X X X X X X 1/54', 245),
#                         ('X X X X X X X X -/54', 244),
#                         ('X X X X X X X X 54X54', 252),
#                          ])
# def test_calculate_score(test_input, expected):
#     assert calculate_score(test_input) == expected
#
# from datetime import datetime
# import pytest
#
# from wc import rename_keys
#
#
# def fb(value):
#     return str(value)
#
#
# @pytest.mark.parametrize('test_input, expected', [
#                         ({}, {}),
#                         ({'user_name': 'jdoe'}, {'user_name': 'jdoe'}),
#                         ({'@user_name': 'jdoe'}, {'user_name': 'jdoe'}),
#                         ({'@user_name': 'jdoe', 1: 'one', 2: 'two', '@three': 3},
#                          {'user_name': 'jdoe', 1: 'one', 2: 'two', 'three': 3},),
#                         ({(True, False): '@Fizz@', (False, True): '@Buzz@', (True, True): '@FizzBizz@', (False, False): fb},
#                          {(True, False): '@Fizz@', (False, True): '@Buzz@', (True, True): '@FizzBizz@', (False, False): fb}),
#                         ({'@pii': {'name': {'@first_name': 'Jane', '@last_name': 'Doe'},
#                                    '@address': [{'@city': 'London'}, {'city': 'Moscow'}],
#                                    '@id': 12345,
#                                    '@email': 'jane@example.com'}},
#                          {'pii': {'name': {'first_name': 'Jane', 'last_name': 'Doe'},
#                                   'address': [{'city': 'London'}, {'city': 'Moscow'}],
#                                   'id': 12345,
#                                   'email': 'jane@example.com'}}),
#                         ({'@contentUrl': 'contentUrl',
#                          '@createdAt': datetime.strptime('2020-06-11T09:08:13Z', '%Y-%m-%dT%H:%M:%SZ'),
#                           '@defaultViewId': 'defaultViewId',
#                           '@encryptExtracts': False,
#                           '@id': 'id',
#                           '@name': 'Login',
#                           '@showTabs': True,
#                           '@size': 1,
#                           '@updatedAt': datetime.strptime('2020-07-20T06:41:34Z', '%Y-%m-%dT%H:%M:%SZ'),
#                           '@webpageUrl': 'webpageUrl',
#                           'dataAccelerationConfig': {'@accelerationEnabled': False},
#                           'owner': {'@id': 'id', '@name': 'name'},
#                           'project': {'@id': 'id', '@name': 'name'},
#                           'tags': {'tag': {'@label': 'label'}},
#                           'views': {'view': [{'@contentUrl': 'contentUrl',
#                                              '@createdAt': '2020-06-11T09:08:13Z',
#                                               '@id': 'id',
#                                               '@name': 'name',
#                                               '@updatedAt': '2020-07-20T06:41:34Z',
#                                               '@viewUrlName': 'Sheet1',
#                                               'tags': {'tag': {'@label': 'label'}}},
#                                              {'@contentUrl': 'contentUrl',
#                                               '@createdAt': '2020-06-11T09:08:13Z',
#                                               '@id': 'id',
#                                               '@name': 'name',
#                                               '@updatedAt': 'updatedAt',
#                                               '@viewUrlName': 'viewUrlName',
#                                               'tags': {'tag': {'@label': 'label'}}}]}},
#                          {'contentUrl': 'contentUrl',
#                           'createdAt': datetime(2020, 6, 11, 9, 8, 13),
#                           'dataAccelerationConfig': {'accelerationEnabled': False},
#                           'defaultViewId': 'defaultViewId',
#                           'encryptExtracts': False,
#                           'id': 'id',
#                           'name': 'Login',
#                           'owner': {'id': 'id', 'name': 'name'},
#                           'project': {'id': 'id', 'name': 'name'},
#                           'showTabs': True,
#                           'size': 1,
#                           'tags': {'tag': {'label': 'label'}},
#                           'updatedAt': datetime(2020, 7, 20, 6, 41, 34),
#                           'views': {'view': [{'contentUrl': 'contentUrl',
#                                               'createdAt': '2020-06-11T09:08:13Z',
#                                               'id': 'id',
#                                               'name': 'name',
#                                               'tags': {'tag': {'label': 'label'}},
#                                               'updatedAt': '2020-07-20T06:41:34Z',
#                                               'viewUrlName': 'Sheet1'},
#                                              {'contentUrl': 'contentUrl',
#                                               'createdAt': '2020-06-11T09:08:13Z',
#                                               'id': 'id',
#                                               'name': 'name',
#                                               'tags': {'tag': {'label': 'label'}},
#                                               'updatedAt': 'updatedAt',
#                                               'viewUrlName': 'viewUrlName'}]},
#                           'webpageUrl': 'webpageUrl'})
# ])
# def test_rename_keys(test_input, expected):
#     snapshot_before = repr(test_input)
#     renamed = rename_keys(test_input)
#     snapshot_after = repr(test_input)
#
#     assert renamed == expected
#
#     # make sure we're returning a new dict and the original dict was not modified in place
#     assert test_input is not renamed
#     assert snapshot_before == snapshot_after if '@' in snapshot_before else True

import pytest

import wc
from wc import four_day_weekends


def test_four_day_weekends_default(capfd):
    four_day_weekends()
    output = capfd.readouterr()[0].splitlines()
    assert len(output) == 23
    assert "18 Four-Day Weekends" in output[0]
    assert "(25 days)" in output[2]
    assert "(11 days)" in output[3]
    assert "*" in output[10]
    assert output[-2] == "2020-12-11 - 2020-12-14"


def test_four_day_weekends_workdays(capfd):
    four_day_weekends(show_workdays=True)
    output = capfd.readouterr()[0].splitlines()
    assert len(output) == 26
    assert "Remaining Work Days: 200 (25 days)" in output[0]
    assert output[-1] == "2020-12-31"


def test_four_day_weekends_invalid_call():
    with pytest.raises(ValueError) as e:
        four_day_weekends(True)
    assert str(e.value) == wc.ERROR_MSG


def test_four_day_weekends_invalid_call_custom_error_message():
    new_msg = "You're calling it wrong dude!"
    wc.ERROR_MSG = new_msg
    with pytest.raises(ValueError) as e:
        four_day_weekends(True)
    assert str(e.value) == new_msg


def test_four_day_weekends_october(capfd):
    four_day_weekends(start_month=10)
    output = capfd.readouterr()[0].splitlines()
    assert len(output) == 16
    assert "(3 days)" in output[3]
    assert output[10] == "2020-11-13 - 2020-11-16"


def test_four_day_weekends_october_work_days(capfd):
    four_day_weekends(start_month=10, show_workdays=True)
    output = capfd.readouterr()[0].splitlines()
    assert len(output) == 16
    assert "(15 days)" in output[0]
    assert output[3] == "2020-10-09"


def test_four_day_weekends_less_pto(capfd):
    four_day_weekends(start_month=10, paid_time_off=120)
    output = capfd.readouterr()[0].splitlines()
    assert len(output) == 16
    assert "11" in output[0]
    assert "120" in output[2]
    assert "-56" in output[3]
    assert "*" in output[8]


def test_four_day_weekends_no_event_horizon(capfd):
    four_day_weekends(start_month=10, paid_time_off=284)
    output = capfd.readouterr()[0].splitlines()
    for line in output:
        assert "*" not in line


def test_four_day_weekends_pto_160(capfd):
    four_day_weekends(paid_time_off=160)
    output = capfd.readouterr()[0].splitlines()
    assert "*" in output[13]
