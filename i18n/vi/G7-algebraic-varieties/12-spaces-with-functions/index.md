---
title: "Đa tạp như không gian với các hàm, một cây cầu đến lược đồ"
source: content/G7-algebraic-varieties/12-spaces-with-functions/index.md
source_hash: "b060fb16"
translator: agent
reviewed_by: ""
---

Một bản đồ Trái Đất trong tập bản đồ thì phẳng, và không trang nào cho thấy cả quả địa cầu. Dù vậy tập bản đồ vẫn trọn vẹn, vì nó cho biết những điểm nào trên hai trang là cùng một nơi. Ta có thể làm như thế với các đa tạp. Lấy hai bản sao của đường thẳng afin, một bản với tọa độ $t$ và một bản với tọa độ $s$, rồi tuyên bố rằng $t$ và $s = 1/t$ là cùng một điểm. Kết quả là đường thẳng xạ ảnh. Ta không viết ra một phương trình nào và cũng không nêu một không gian nào bao quanh nó (@fig:vspc-opening).

::: figure fig:vspc-opening {fig=g7-vspc-opening width=0.95}
Hai bản sao của đường thẳng afin, được dán bên ngoài các gốc của chúng theo hai cách. Với $s = 1/t$ kết quả là $\mathbb{P}^1$. Với $s = t$ kết quả là một đường thẳng có hai gốc $o_1$ và $o_2$.
:::

Không có không gian xạ ảnh nào chứa đường thẳng có hai gốc. Vậy ta cũng cần một quy tắc cho các phép dán tốt.

Vì sao ta nên rời bỏ không gian bao quanh? Giả sử ta dùng đại số để bỏ đi các điểm kỳ dị của một đường cong, hoặc chia một mặt cho một nhóm các đối xứng. Khi đó kết quả là một vành cho mỗi mảnh afin. Sau đó các mảnh phải được ghép lại với nhau. Năm 1946, André Weil định nghĩa các “đa tạp trừu tượng” theo cách này.

Ta dùng sự tự do này ba lần: để chuẩn hóa một đa tạp, để chia nó cho một nhóm hữu hạn, và để xây dựng các phân thớ đường. Mục cuối cho biết các lược đồ thêm vào điều gì.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một đa tạp bằng các hàm chính quy của nó, và tìm lại một đa tạp afin từ vành của nó;
- dán các đa tạp afin, và xác định xem kết quả có tách hay không;
- chứng minh rằng một đường cong trơn đầy đủ là xạ ảnh;
- tính phép chuẩn hóa của một đa tạp, và dùng tính chuẩn tắc;
- tìm các bất biến của một nhóm hữu hạn và thương của một đa tạp theo nhóm đó;
- mô tả các phân thớ đường bằng các hàm chuyển, và tính các lát cắt của chúng trên $\mathbb{P}^n$ và trên các đường cong.

## Kiến thức cần có

Từ cuốn sách này bạn cần các Chương 1 đến 5 và nửa đầu của Chương 8.

- Chương 1 và 3: từ điển của một đa tạp afin, hàm chính quy, cấu xạ, tính đầy đủ, ánh xạ hữu tỉ.
- Chương 4 và 5: số chiều, cấu xạ hữu hạn, cơ sở siêu việt tách, điểm trơn.
- Chương 8: ánh xạ hữu tỉ từ các đường cong trơn, mô hình xạ ảnh trơn của một trường, ước và nhóm lớp ước. Một lời giải cũng dùng việc một đường cong bỏ đi một điểm là afin (@cor:cdiv-affine).

Từ A7 bạn cần [[integral-closure|bao đóng nguyên]], [[noether-normalization|chuẩn hóa Noether]] và [[discrete-valuation-ring|vành định giá rời rạc]]. Từ A3 bạn cần [[group-action|tác động nhóm]] và [[orbit|quỹ đạo]], và từ G1 bạn cần [[quotient-topology|tôpô thương]]. Từ A4 bạn cần [[ring-chinese-remainder|định lý phần dư Trung Hoa]], từ A5 bạn cần [[primitive-element-theorem|định lý phần tử nguyên thủy]] và từ A6 bạn cần [[nakayama-lemma|bổ đề Nakayama]].
