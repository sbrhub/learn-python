def append_item(item, lst=[]):
    lst.append(item)
    return lst

def main():
    a = 3.14
    b = int(a)
    a = "changed"
    print(type(a), type(b))

    print(append_item(1))
    print(append_item(2))


if __name__ == "__main__":
    main()