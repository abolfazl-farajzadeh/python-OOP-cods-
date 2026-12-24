import random
books = {"1 night " : "yes", "hours" : "no", "black ops ": "yes", "sony" : "yes"}
file = open("text.txt", "w")


while True:
    state = input("please Enter your name :")
    book = input("please Enter your book name  :")
    number = random.randint(1,10000)
    file.write(state)
    file.write(',')

    print(state, 'you number is ', number, 'you a manager!!')

    if state == "exit " or state == "exit":
        break
    elif book in books:
        if books[book] == "yes":
            print('your book is ready !!')
            file.write(book)
        else:
            print('your book is not  ready !! we not have any book for this name of book  ')

    number_2 = random.randint(1,10000)
    Friend = input("please Enter your  friend name :")
    file.write("\n")
    file.write(Friend)

    if Friend == "exit":
        break
    else:
        print("you Friend number is ", number_2, Friend, 'Welcome')
        break

file.close()

