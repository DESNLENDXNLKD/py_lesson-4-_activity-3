math=int(input("Enter the marks obtained in math: "))
ai=int(input("Enter the marks obtained in ai : "))
eng=int(input("Enter the marks obtained in english: "))
geo=int(input("Enter the marks obtained in geograhpy : "))

sum=math+ai+eng+geo
print("The sum of marks are ",sum)

perc=(sum/400)*100
print(end="The percentage obtained= ")
print(perc)
