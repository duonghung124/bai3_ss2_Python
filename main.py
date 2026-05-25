# kiem tra nhap ten sau do kiem tra nhap tuoi
# input nhạp ten dang chuoi, nhap tuoi dang so nguyen

print('uu tien benh nhan theo tuoi')
name = input('nhap ho ten benh nhan: ')
age = int(input('nhap tuoi benh nhan: '))

if not name.strip():
    print('chuoi rong hoac chi chứa khoang trang')
elif age > 120 or age < 0:
    print('tuoi ko hop le')
elif  age < 6:
    print('ưu tiên: bệnh nhi')
elif age > 80:
    print('ưu tiên người già')
else:
    print('kham thường')