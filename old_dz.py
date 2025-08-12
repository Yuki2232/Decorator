from main2 import logger

@logger('log_dz.log')
def flat_generator(list_of_lists):

    for i in list_of_lists:
        for a in i:
            yield a


list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]


for item in flat_generator(list_of_lists_1):
    print(item)