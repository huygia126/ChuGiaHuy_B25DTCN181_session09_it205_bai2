
'''
Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?

express_orders.insert(0, "GE100-FAST")
phần tử "GE100-FAST" sẽ được chèn vào đầu mảng và các phần tử còn lại bị đẩy sang phải 

Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
lý do là vì sau khi dòng lệnh express_orders.insert(0, "GE100-FAST")  thì "GE102-WRONG" đang ở vị trí thứ 
2 thay vì vị trí số 1 

sau khi chèn "GE100-FAST" vào đầu danh sách thì "GE102-WRONG" ở vị trí thứ 2 

lý do câu lệnh express_orders.pop(3) xóa sai vị trí là vì xóa sai vị trí số 3 

Nếu muốn xóa đúng đơn hàng "GE103-CANCEL" nên dùng: nên viết express_orders.remove("GE103-CANCEL")

Phương thức pop() không truyền index sẽ lấy phần tử ở đâu? -> sẽ lấy phần tử ở cuối danh sách 

Vì sao dòng sau lấy sai đơn hàng đang giao? current_order = express_orders.pop()
lý do là pop mặc định lấy phần tử cuối của danh sách mà đơn hàng được giao đang ở đầu danh sách 

Muốn lấy đơn hàng đầu tiên ra để giao cần viết:current_order = express_orders.pop(0)

Sửa cập nhật mã đơn hàng:express_orders[2] = "GE102-UPDATED"
'''
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

# Hiển thị kết quả
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)