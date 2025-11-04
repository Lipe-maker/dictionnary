dict1={

}
while True:

    print('Hello what would you like to do?\n1.add a word\n2.remove a word\n3.see list\n4.leave the dictionnairy')
    options=input('What are you going to do? :')

    if options=='1':
        word=input('What would you like to add? :')
        definition=input('What is the definition of that word? :')
        dict1[word]=definition
        print('Your word has been added.')

    elif options=='2':
        remove=input('What would you like to remove? :')
        del dict1[remove]
        print('Your word has been removed.')

    elif options=='3':
        if len(dict1)==0:
            print('The dictionnary is empty.')
        else:
            print('the items in the dictionnary are\n')
            for words in dict1.items():
                print(words)

    elif options=='4':
        print('Goodbye see you soon.')
        break
        