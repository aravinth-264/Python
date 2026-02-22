print("------------------------------------------------")
print("         TamilNadu Electric Board (TNEB)        ")
print("------------------------------------------------")
print("                     MENU")
print("------------------------------------------------")
print("   1.EB Bill\n   2.Previous Reading\n   3.New Consumer")
print("------------------------------------------------")
menu=int(input("   Enter your option:"))
print("------------------------------------------------\n\n\n\n\n\n\n\n")
print("------------------------------------------------")
con_no=[100,101,102,103,104,105]
pre_read=[100,230,456,789,456,132]
print(con_no)
match menu:
   case 1:
      print("                    EB BILL")
      print("------------------------------------------------")
      c_no=int(input("\n   Enter your Consumer Number(3 digits):"))
      cur_read=[]
      a=0
      for i in con_no:
         if(i==c_no):
            print(f"\n   Previous Reading : {pre_read[a]}")
            cur_read=int(input("   Enter your current reading:"))
            read=cur_read-pre_read[a]
            if((read<=200)&(read>100)):
               r=read*1.5
               print("------------------------------------------------")
               print(f"   EB Amount : ₹{r}")
            elif(read<=300):
               r=read*2
               print("------------------------------------------------")
               print(f"   EB Amount : ₹{r}")
            elif(read<=400):
               r=read*5
               print("------------------------------------------------")
               print(f"   EB Amount : ₹{r}")
            elif(read>400):
               r=read*5
               print("------------------------------------------------")
               print(f"   EB Amount : ₹{r}")
            else: 
               r=0
               print("------------------------------------------------")
               print(f"   EB Amount : ₹{r}")
         else:
            a+=1
      if(a==6):
         print("\n   Invalid Consumer Number!")
         #print("Invalid Consumer Number!")
      print("------------------------------------------------")
      print("                 Thankyou😊")
      print("------------------------------------------------")
   case 2:
      print("                  PREVIOUS READING")
      print("------------------------------------------------")
      a=0
      c_no=int(input("\n   Enter your Consumer Number(3 digits):"))
      for i in con_no:
         if(i==c_no):
            print(f"   Previous Reading: {pre_read[a]}")
         else:
            a+=1
      if(a==6):
         print("\n   Previous Reading Not Found")
      print("------------------------------------------------")
      print("                 Thankyou😊")
      print("------------------------------------------------")
   case 3:
      print("                  NEW CONSUMER")
      print("------------------------------------------------")
      n=len(con_no)
      new=con_no[n-1]+1
      print(f"Your Consumer Number : {new}")
      con_no.append(new)
      print(con_no)
#need to add more options like create new consumer number