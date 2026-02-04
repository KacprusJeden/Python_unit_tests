class Sort:
    def __init__(self, name_list: list):
        self.names = name_list

    def sort_key_first_letter(self) -> list:
        return sorted(self.names)

    def sort_key_last_letter(self) -> list:
        return sorted(self.names, key= lambda name: name[::-1])

    def sort_key_len_items(self) -> list:
        return sorted(self.names, key= lambda name: len(name))


sort = Sort(['Alice', 'John', 'Charlie', 'Bob'])
print(sort.sort_key_len_items())