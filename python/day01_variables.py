name = input("请输入你的名字：")
age = int(input("请输入你的年龄："))
major = input("请输入你的专业:")
school = input("请输入你的学校：")

next_year_age = age + 1
five_year_age = age + 5

print()
print("====个人信息====")
print(f"姓名：{name}")
print(f"专业：{major}")
print(f"当前年龄：{age}")
print(f"明年年龄：{next_year_age}")
print(f"学校：{school}")
print(f"五年后得年龄：{five_year_age}")