# 2.1 定义变量：姓名（字符串）、年龄（整数）、身高体重（浮点数，保留两位小数）和考试成绩（3 门科目，整数）
student_name = 'xiao xu'
student_age = 18
student_height = 1.84
student_weight = 72.61
score_english = 90
score_math = 95
score_chinese = 100

# 2.2 变量修改与类型校验：将年龄增加 2 岁后，强制转换为字符串类型，再尝试转换回整数类型，用type()验证转换结果
student_age = student_age + 2
print(f"修改后的年龄是{student_age}")

age_str = str(student_age)
print(f"age_str的数据类型是{type(age_str)}")

age_str = int(age_str)
print(f"age_int的数据类型是{type(age_str)}")

# 2.3 使用round()函数将身高体重保留1位小数。
student_height_round =round(student_height,1)
student_weight_round =round(student_weight,1)

print(f"身高保留 1 位小数:", student_height_round)
print(f"体重保留 1 位小数:", student_weight_round)

# 3.1 根据刚才定义的身高体重数据计算BMI（体重除以身高的平方），保留两位小数
bmi = round(student_weight / (student_height ** 2), 2)
print(f"{student_name}的bmi为{bmi}")

#3.2 学生成绩统计：计算总分、平均分、最高分和最低分
score_total = score_math + score_chinese + score_english
print(f"{student_name}的总成绩为{score_total}")

score_avg = score_total / 3
print(f"{student_name}的平均成绩为{score_avg}")

score_max = max(score_math, score_chinese, score_english)
print(f"{student_name}的最高成绩为{score_max}")

score_min = min(score_math, score_chinese, score_english)
print(f"{student_name}的最低成绩为{score_min}")

#3.3 将姓和名的首字母大写，再用split()方法将学生的姓名分割为姓和名两部分，并使用字符串拼接将学生的姓改为Wu
student_name = student_name.title()
print(f"修改后的姓名为{student_name}")

first_name, last_name = student_name.split()
print(f"学生的姓：{first_name}，学生的名：{last_name}")

new_name = "Wu" + " " + last_name
print(f"学生的新名字为{new_name}")

# 3.4 字符串反转：将学生的姓名反转，假设学生姓名被修改为Wu San，你需要将他反转为naS uW
reversed_name = new_name[::-1]
print("反转后的姓名:", reversed_name)