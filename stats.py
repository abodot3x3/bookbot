def get_num_words(file_contents):
    num_words = len(file_contents.split())
    return num_words

def get_num_char(file_contents):
    let_num = {}
    lower_case = file_contents.lower()
    for l in lower_case:
        if l not in let_num:
            let_num[l] = 0
        let_num[l] += 1
    return let_num

def sort(let_num):
    sorted_list = []
    for chars in let_num:
        sorted_list.append({"char": chars, "num": let_num[chars]})
    sorted_list.sort(reverse=True, key=sort_key)
    return sorted_list

def sort_key(item):
    return (item["num"])