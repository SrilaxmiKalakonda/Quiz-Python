name=input('Enter your name:')
print(f'Hello {name}!!Welcome to QUIZ GAME')
while True:
    level=int(input('\n~Level~\n1.Basic\n2.Medium\n3.Hard\n4.Exit'))
    match level:
        case 1:
            type=int(input('\n1.Cinema\n2.Python\n3.General'))
            match type:
                case 1:
                    a='1.In which movie did Tamanna act with hero Ram?\n1.Happy Days\n2.Endukante Premanta\n3.Vedokkade'
                    b='2.Who is the hero that played Venkatesh\'s brother role in the  movie Sankranthi?\n1.Raviteja\n2.Srikanth\n3.Yoganand'
                    c='3.What is the character name of Neha Shetty in DJ Tillu movie?\n1.Sweety\n2.Lilly\n3.Radhika'
                    cinema1=[[a,2],[b,2],[c,3]]
                    count=0
                    for i in cinema1:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            print('\nCorrect!\n')
                            count+=1
                        else:
                            print('\nWrong!\n')
                    print(f'\nScore:{count}')
                case 2:
                    a='1.Who developed Python programming language?\n1.Wick Van Rossum\n2.Rasmus Lerdof\n3.Guido Van Rossum'
                    b='2.Is Python case sensitive when dealing with identifiers?\n1.No\n2.May be\n3.Yes'
                    c='3.Which of the following character is used to give single-line comments in Python?\n1.//\n2.#\n3./*'
                    python1=[[a,3],[b,3],[c,2]]
                    count=0
                    for i in python1:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            print('\nCorrect!!\n')
                            count+=1
                        else:
                            print('\nWrong!\n')
                    print(f'\nScore:{count}')
                case 3:
                    a='1.What is the capital of India?\n1.New Delhi\n2.Hyderabad\n3.Kashmir'
                    b='2.What is the smallest planet in our Solar System?\n1.Mars\n2.Mercury\n3.Earth'
                    c='3.Who wrote "Romeo and Juliet"?\n1.Thomas Martin\n2.Monalisa\n3.William Shakespeare'
                    general1=[[a,1],[b,2],[c,3]]
                    count=0
                    for i in general1:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            print('\nCorrect!\n')
                            count+=1
                        else:
                            print("\nWrong!\n")
                    print(f'\nScore:{count}')
        case 2:
            type=int(input('\n1.Cinema\n2.Python\n3.General'))
            match type:
                case 1:
                    a='1.Who is the Balagam movie director?\n1.Dilraju\n2.Venu\n3.Puri Jagannadh'
                    b='2.What is the character name of Nassar in Bahubali?\n1.Kattappa\n2.Bijjaladeva\n3.Kalakeya'
                    c='3.In which movie did Aarthi Agarwal act with hero Sharwanand?\n1.Amma cheppindhi\n2.Sankranthi\n3.Gamyam'
                    cinema2=[[a,2],[b,2],[c,2]]
                    count =0
                    for i in cinema2:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            print('\nCorrect!!\n')
                            count+=1
                        else:
                            print('\nWrong!\n')
                    print('\nScore:',count)
                case 2:
                    a='1.What is the output of the following code?\ndef calculate (num1,num2=4):\n  res=num1*num2\n  print(res)\n\ncalculate(5,6)\n1.20\n2.The program executed with errors\n3.30'
                    b='2.Is python code compiled or interpreted?\n1.Both\n2.Only Compiled\n3.Only interpreted'
                    c='3.How many keywords are there in Python?\n1.33\n2.35\n3.38'
                    count=0
                    python2=[[a,3],[b,1],[c,2]]
                    for i in python2:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            count+=1
                            print('\nCorrect!\n')
                        else:
                            print('\nWrong!\n')
                    print(f'\nScore:{count}')
                case 3:
                    a='1.What is the smallest country in the world?\n1.Monaco\n2.Vatican City\n3.San Marino'
                    b='2.When was the first known use of the word "Quiz"?\n1.1781\n2.1878\n3.1957'
                    c='3.Gir National Park in Gujarat is famous for?\n1.Elephant\n2.Tiger\n3.Lion'
                    count=0
                    general2=[[a,2],[b,1],[c,3]]
                    for i in general2:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            count+=1
                            print('\nCorrect!!\n')
                        else:
                            print('\nWrong!\n')
                    print(f'\nScore:{count}')
        case 3:
            type=int(input('\n1.Cinema\n2.Python\n3.General'))
            match type:
                case 1:
                    a='1.Sr.NTR first movie?\n1.Major Chandrakanth\n2.Mana Desam\n3.Yama gola'
                    b='2.What is the first telugu film with audible dialogue?\n1.Bhaktha Prahlada\n2.Bhishma Pratigna\n3.Maya Bazar'
                    c='3.What is the first colour movie in Telugu?\n1.Malliswari\n2.Devadasu\n3.Lava Kusa'
                    cinema3=[[a,2],[b,1],[c,3]]
                    count=0
                    for i in cinema3:
                        ans=int(input(i[0]))
                        if(ans==i[1]):
                            count+=1
                            print('\nWell Done!!\n')
                        else:
                            print('\nWrong!!\n')
                    print(f'\nScore:{count}')
                case 2:
                    a='1.Which keyword is used for function in Python Language?\n1.fun\n2.def\n3.Define' 
                    b='2.What will be the output of the following code?\ni=0\nwhile i<5:\n  print(i)\n  i+=1\n  if i==3:\n   break\nelse:\n  print(0)\n1.error\n2.0 1 2 0\n3.0 1 2'
                    c='3.x=\'abcd\'\nfor i in range(len(x)):\n print(i)\n What is the output of the following code?\n1.1.a b c d\n2.error\n3.0 1 2 3'  
                    python3=[[a,2],[b,3],[c,3]]
                    count=0
                    for i in python3:
                        ans=int(input(i[0]))
                        if ans==i[1]:
                            count+=1
                            print('\nCorrect!!!\n')
                        else:
                            print('\nwrong!\n')
                    print(f'\nScore:{count}')
                case 3:
                    a='1.Who is the first female doctor in India?\n1.Elizabeth Blackwell\n2.Anandibai Joshi\n3.Kadambini Ganguly'
                    b='2.Where is India\'s Sillicon Valley located?\n1.Gujarat\n2.Rajasthan\n3.Bengaluru'
                    c='3.What is the name of hottest planet in the Solar System?\n1.Venus\n2.Jupiter\n3.Mercury'
                    general3=[[a,2],[b,3],[c,1]]
                    count=0
                    for i in general3:
                        ans=int(input(i[0]))
                        if ans==i[1]:
                            count+=1
                            print('\nCorrect!!\n')
                        else:
                            print('\nWrong!\n')
                    print(f'\nScore:{count}')
        case 4:
            break                                  