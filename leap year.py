n=2024
print((" not leap year","  a leap year")[n%4==0 or (n%400==0 and n%100!=0)])
