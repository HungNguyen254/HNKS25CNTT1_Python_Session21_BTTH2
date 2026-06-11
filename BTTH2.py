drink_menu = {
"P1": {"name": "Phin Sữa Đá", "price": 35000},
"F1": {"name": "Freeze Trà Xanh", "price": 55000},
"T1": {"name": "Trà Sen Vàng", "price": 45000}
} 
total = 0
current_order = [] 
import logging
logging.basicConfig(
    filename='highland_log.log',
    level= logging.INFO,
    format='[%(asctime)s]-[%(levelname)s]-[%(message)s]'
)
def display_menu():
    print('Danh sách thực đơn')
    print('='*60)
    for i,name in drink_menu.items():
        print(f'[{i}] - {name['name']} -  {name['price']:,} VNĐ ')
    print('='*60)
def order_drink():
    flag = False
    order_id = input('Nhập mã đồ uống:').strip().upper()
    for i,name in drink_menu.items():
        if i == order_id:
            flag = True
            quantity_order = input('Nhập số lượng đồ uống muốn gọi: ')
            while not quantity_order.isdigit():
                print('Vui lòng nhập số lượng là một số nguyên!')
                logging.error('ValueError - Invalid quantity input')
                quantity_order = input('Nhập số lượng đồ uống muốn gọi: ')
            while int(quantity_order) <= 0:
                print('Số lượng phải lớn hơn 0!')
                logging.warning(f'InvalidQuantityError - Quantity: {quantity_order}')
            current_order.append({
                'id':order_id,
                'name':name['name'],
                'price':name['price'],
                'quantity':int(quantity_order)
            })
            print(f'Đã thêm {quantity_order}x {name['name']} vào giỏ hàng')
            logging.info(f' Added {quantity_order} of {order_id} to order')
    if not flag:
        print(f'Mã sản phẩm {order_id} không tồn tại')
        logging.warning(f'ItemNotFoundError - Code: {order_id}')
        return
    print(current_order)
def display_order_revenue():
    global total
    print('--- GIỎ HÀNG HIỆN TẠI ---')
    print(f'{'Mã SP':<15} | {'Tên đồ uống':<15} | {'Đơn giá':<15} | {'Số lượng':<12} | {'Thành tiền':<12}')
    print('-'*90)
    if current_order == []:
        print('Giỏ hàng trống, vui lòng chọn món (Chức năng 2).')
        return
    for i in current_order:
        print(f'{i['id']:<15} | {i['name']:<15} | {i['price']:<15} | {i['quantity']:<12} | {i['price'] * i['quantity']}   ')
        total += i['price'] * i['quantity']
    print('-'*90)
    print(f'Tổng tiền cần thanh toán: {total} VNĐ')
def pay_delete_order():
    if current_order == []:
        print('Giỏ hàng trống, vui lòng chọn món (Chức năng 2).')
        return
    print(f'Tổng tiền thanh toán:{total}VNĐ')
    confirm_paid = input(f'Xác nhận thanh toán {total} VNĐ?(Y/N):').strip().upper()
    if confirm_paid == 'Y':
        logging.info(' Checkout successful')
        print('Thanh toán thành công.')
        current_order.clear()
        print('Giỏ hàng đã được làm trống')
    elif confirm_paid == 'N':
        print('Đã hủy thao tác thanh toán')
        return
    else:
        print('Lựa chọn không hợp lệ. Thanh toán đã bị hủy.')
        return
def main():
    while True:
        
        print("""
========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================
              """)
        choice = input('Nhập lựa chọn của bạn')
        match choice:
            case '1':
                display_menu()
            case '2':
                order_drink()
            case '3':
                display_order_revenue()
            case '4':
                pay_delete_order()
            case '5':
                logging.info('Cashier logged out. System shutdown.')
                print('Đã thoát ca làm việc. Hẹn gặp lại!')
                return
main()