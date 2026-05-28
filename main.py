price = int(input("Nhập đơn giá : "))
quantity = int(input("Nhập số lượng : "))
total_amount = price * quantity
if total_amount >= 1000000 :
    discount = total_amount * 0.1
else: 
    discount = 0
pay = total_amount - discount
print(f"Tổng tiền : {total_amount} VNĐ")
print(f"Giảm giá : {discount} VNĐ")
print(f"Số tiền khách cần thanh toán : {pay} VNĐ")

correct_password = 123456
number_of_mistakes = 0
while number_of_mistakes < 3 :
    password = int(input("Nhập mật khẩu : "))
    if password == correct_password:
        print("Đăng nhập thành công !")
        break;
    else:
        number_of_mistakes = number_of_mistakes + 1
        print("Mật khẩu sai, vui lòng nhập lại !!!")
if number_of_mistakes == 3:
    print("Tài khoản đã bị khóa! ")
    
total_number_of_products = 0
number_of_valid_packages = 0
while True :
    product_quantity = int(input("Nhập số lượng sản phẩm : "))
    if product_quantity < 0 :
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    if product_quantity == 0:
        print("Đã kiểm đếm xong, kết thúc quá trình nhập.")
        break 
    else:
        number_of_valid_packages += 1
        total_number_of_products += product_quantity
print(f"Tổng số thùng hàng hợp lệ đã đếm: {number_of_valid_packages}")
print(f"Tổng số lượng sản phẩm thu được : {total_number_of_products}")

    
