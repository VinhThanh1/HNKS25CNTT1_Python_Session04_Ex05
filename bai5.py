total_revenue = 0
total_bills = 0
large_bills = 0

while True:
    bill_value = int(input(f"Khách hàng {total_bills + 1} - Nhập giá trị hóa đơn: "))
    total_revenue += bill_value
    total_bills += 1
    if bill_value >= 1000000:
        large_bills += 1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    if choice.lower() == "k":
        break
if total_bills > 0:
    large_bill_rate = (large_bills / total_bills) * 100
else:
    large_bill_rate = 0

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bills}")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VND")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_bills}")
print(f"Tỷ lệ hóa đơn lớn đạt: {large_bill_rate:.1f}% trên tổng số đơn hàng.")