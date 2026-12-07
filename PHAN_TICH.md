# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

Mỗi đơn là `[mã_đơn, trạng_thái, số_tiền]`; trạng thái là `MOI` hoặc `HUY`. Các hàm nghiệp vụ sửa list tại chỗ, không in hoặc đọc dữ liệu từ bàn phím.

| Chức năng | Input | Xử lý và output |
|---|---|---|
| Xem danh sách | List đơn hiện tại | In từng đơn theo thứ tự hiện tại, tiền theo định dạng có dấu chấm; list rỗng in `Chưa có đơn nào.` |
| Nhận đơn | Mã `PC` + 4 chữ số và số tiền nguyên dương | Chuẩn hóa mã bằng cách bỏ khoảng trắng ngoài và viết hoa; thêm `[mã, "MOI", tiền]` vào cuối. Mã sai báo `Mã đơn phải có dạng PC và 4 chữ số`; tiền không phải số nguyên dương báo `Số tiền phải là số nguyên dương`. Không thêm đơn khi dữ liệu sai. |
| Hủy đơn | Mã đơn | Chuẩn hóa mã, chuyển tất cả đơn cùng mã đang `MOI` sang `HUY`; trả số đơn đổi trạng thái. Nếu không có đơn đang chờ, báo `Không có đơn <MÃ> đang chờ` (bao gồm trường hợp chỉ tìm thấy đơn đã hủy). |
| Bỏ đơn hủy | List đơn có thể rỗng hoặc có đơn ở cả hai trạng thái | Dồn các đơn `MOI` ổn định về đầu, cắt đuôi một lần; trả số đơn đã bỏ. Thứ tự nhận của đơn còn lại không đổi. |
| Gộp trùng liền nhau | List đơn | Giữ đơn đầu tiên trong mỗi dãy liên tiếp cùng mã, xóa các bản sao kế tiếp; trả số bản sao đã gộp. Hai mã bằng nhau nhưng bị ngăn cách bởi mã khác không được gộp. |
| Đảo thứ tự | List đơn | Đảo list tại chỗ bằng hai chỉ số; list 0 hoặc 1 phần tử vẫn hợp lệ. |
| Menu | Lựa chọn và dữ liệu dạng chuỗi | Menu chính lặp lại đến lựa chọn thoát; dữ liệu lỗi được báo rõ và chương trình tiếp tục. Menu phụ sai in `Lựa chọn không hợp lệ.` rồi quay lại menu chính. |

### Các bẫy cần xử lý

1. **Giữ thứ tự khi bỏ đơn hủy:** dùng hai chỉ số đọc/ghi, chỉ ghi đơn `MOI` theo thứ tự đọc; không xóa từng phần tử ở giữa.
2. **Chỉ gộp trùng kề nhau:** chỉ so mã đơn hiện tại với mã của đơn cuối cùng được giữ. Vì vậy `A, B, A` được giữ nguyên.
3. **List rỗng hoặc một đơn:** các vòng lặp không thực hiện hoặc chỉ xử lý một phần tử; đảo dùng điều kiện `left < right`, nên không truy cập ngoài biên và không làm đổi đơn lẻ.
4. **200.000 đơn:** bỏ hủy và gộp trùng đều quét tuyến tính, không dịch list lặp đi lặp lại. `drop_cancelled` chỉ xóa đuôi một lần.
5. **Dữ liệu sai:** mã nhận đơn được kiểm tra định dạng, tiền kiểm tra là số nguyên dương; lỗi nghiệp vụ được bắt và in thông báo. Hủy mã không có đơn chờ báo đúng mã đã chuẩn hóa. Menu sai không làm chương trình dừng.

## 2. Luồng chương trình

Mã giả:

```text
orders = make_orders()
LẶP:
    in menu chính
    đọc lựa chọn
    nếu không phải số nguyên: báo lựa chọn nhập sai, lặp lại
    nếu ngoài 1..5: báo lựa chọn không hợp lệ, lặp lại
    nếu 1: in danh sách hoặc báo danh sách rỗng
    nếu 2: đọc mã và tiền; gọi add_order; in kết quả hoặc lỗi
    nếu 3: đọc mã; gọi cancel_order; in số đơn đổi trạng thái hoặc lỗi
    nếu 4:
        in menu dọn
        đọc thao tác
        nếu 1: gọi drop_cancelled, in số đơn bỏ và số còn lại
        nếu 2: gọi merge_duplicates, in số đơn gộp và số còn lại
        nếu 3: gọi reverse_in_place, báo đã đảo
        nếu sai: báo lỗi và quay lại vòng lặp menu chính
    nếu 5: in lời chào kết thúc và thoát vòng lặp
```

### Thuật toán hai chỉ số

- `compact`: duyệt chỉ số đọc từ trái sang phải. Gặp đơn `MOI`, đưa nó tới vị trí ghi bằng phép đổi chỗ nếu hai chỉ số khác nhau, sau đó tăng chỉ số ghi. Đổi chỗ giữ nguyên thứ tự tương đối của các đơn `MOI`; số lần gán là số lần gán phần tử vào list (hai lần cho mỗi lần đổi chỗ).
- `drop_cancelled`: duyệt một lần; đơn không hủy được ghi vào vị trí kế tiếp. Sau khi quét xong, `del orders[write_index:]` cắt phần đuôi duy nhất một lần.
- `merge_duplicates`: duyệt một lần; nếu mã hiện tại khác mã của đơn cuối đã giữ thì ghi tiếp vào vùng đầu list. Sau đó cắt đuôi một lần.
- `reverse_in_place`: đặt `left` ở đầu, `right` ở cuối; đổi hai phần tử rồi tiến `left` và lùi `right` đến khi hai chỉ số gặp hoặc vượt nhau.

## 3. Chạy tay `compact` trên 9 đơn mẫu

Ký hiệu dưới đây chỉ ghi mã đơn trong list cho gọn; trạng thái và số tiền của từng đơn đi cùng phần tử khi đổi chỗ. List ban đầu:

`[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]`

| Chỉ số đọc | Chỉ số ghi trước bước | Thao tác | List mã sau bước | Số lần gán phần tử vào list |
|---:|---:|---|---|---:|
| 0 | 0 | `MOI`, cùng vị trí, không gán | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 0 |
| 1 | 1 | `HUY`, bỏ qua | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 0 |
| 2 | 1 | Đổi chỗ vị trí 1 và 2; tăng ghi lên 2 | `[PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 2 |
| 3 | 2 | Đổi chỗ vị trí 2 và 3; tăng ghi lên 3 | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | 2 |
| 4 | 3 | `HUY`, bỏ qua | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | 0 |
| 5 | 3 | Đổi chỗ vị trí 3 và 5; tăng ghi lên 4 | `[PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006]` | 2 |
| 6 | 4 | Đổi chỗ vị trí 4 và 6; tăng ghi lên 5 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006]` | 2 |
| 7 | 5 | Đổi chỗ vị trí 5 và 7; tăng ghi lên 6 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006]` | 2 |
| 8 | 6 | Đổi chỗ vị trí 6 và 8; tăng ghi lên 7 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004]` | 2 |

Kết quả: có **7** đơn `MOI`, đứng ở `orders[0:7]`; hai đơn `HUY` đứng ở cuối. Có 6 lần đổi chỗ, mỗi lần ghi vào hai vị trí nên tổng số lần gán phần tử là **12**. List được sửa tại chỗ và mỗi phần tử chỉ được đọc một lần.

## 4. `remove()` trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch với 200.000 đơn, 100.000 đơn hủy xen kẽ | Big-O |
|---|---:|---|
| Gọi `remove()` để xóa từng đơn hủy trong vòng lặp | Cỡ 10 tỷ phần tử dịch (xấp xỉ `100.000 × 100.000`; cụ thể phụ thuộc thứ tự và vị trí xóa) | `O(n²)` trong trường hợp xấu; mỗi lần xóa giữa list phải dịch phần tử phía sau |
| Dồn bằng chỉ số đọc/ghi, sau đó `del orders[k:]` một lần | Tối đa một lần đọc mỗi phần tử, tối đa tuyến tính số lần ghi; phần đuôi bị giải phóng một lần | `O(n)` |

`del orders[k:]` chỉ được thực hiện **một lần sau vòng lặp**. Nó không lặp lại việc dịch phần đuôi cho từng đơn bị hủy; list slicing ở đây không tạo list mới vì dùng `del` với slice. Tổng chi phí quét và cắt đuôi vẫn tuyến tính theo số phần tử ban đầu.
