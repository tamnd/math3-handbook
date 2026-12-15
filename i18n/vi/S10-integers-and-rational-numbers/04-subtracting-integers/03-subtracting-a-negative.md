---
title: "Trừ một số âm"
source: content/S10-integers-and-rational-numbers/04-subtracting-integers/03-subtracting-a-negative.md
source_hash: "dbed8f3c"
translator: agent
reviewed_by: ""
---

Ta quay lại câu hỏi mở đầu. Buổi sáng không khí là $-3$ °C, và buổi chiều là 5 °C. Mức tăng là $5 - (-3)$. Mai đã đếm được 8 độ trên nhiệt kế. Bây giờ quy tắc của @sec:adding-the-opposite cho ta biết vì sao: $5 - (-3) = 5 + 3 = 8$.

## Số đối của một số âm

Để trừ $-3$, bạn cộng với số đối của $-3$. Theo Chương 2, số đối của $-3$ là 3. Vậy trừ $-3$ cũng giống như cộng 3.

::: proposition prop:isb-minus-negative (Trừ một số âm)
Với hai số bất kỳ $a$ và $b$,
$$a - (-b) = a + b.$$
:::

::: proof
Dùng @thm:isb-add-opposite với $-b$ ở chỗ của $b$. Ta được $a - (-b) = a + (-(-b))$. Theo Chương 2, số đối của số đối của $b$ chính là $b$. Vậy $a - (-b) = a + b$.
:::

Một quy luật ủng hộ quy tắc này. Trong bảng, số bị bớt đi giảm 1 ở mỗi hàng. Vì vậy hiệu tăng 1 ở mỗi hàng. Quy luật tiếp tục qua khỏi 0, và cho $5 - (-3) = 8$. Phần chứng minh cho thấy quy luật đó đúng.

| Hiệu | Giá trị |
| --- | --- |
| $5 - 2$ | $3$ |
| $5 - 1$ | $4$ |
| $5 - 0$ | $5$ |
| $5 - (-1)$ | $6$ |
| $5 - (-2)$ | $7$ |
| $5 - (-3)$ | $8$ |

## Xóa đi một món nợ

Các tấm thẻ cho ta cách nhìn thứ ba. Để tìm $2 - (-3)$, bạn phải bớt đi 3 thẻ âm. Bắt đầu với 2 thẻ dương và đặt thêm 3 cặp triệt tiêu, như trong @fig:isb-take-negative. Rồi bớt đi 3 thẻ âm. Còn lại năm thẻ dương, nên $2 - (-3) = 5$.

::: figure fig:isb-take-negative {fig=s10-isb-take-negative width=0.9}
$2 - (-3)$ bằng thẻ. (a) Số 2 dưới dạng 5 thẻ dương và 3 thẻ âm. (b) 3 thẻ âm được bớt đi, và còn lại 5 thẻ dương. Vậy $2 - (-3) = 5$.
:::

Các nhóm trong @fig:isb-take-negative và @fig:isb-take-positive bắt đầu giống nhau. Khi bạn bớt đi các thẻ dương, giá trị giảm xuống. Khi bạn bớt đi các thẻ âm, giá trị tăng lên. Chuyện tiền bạc cũng cho thấy điều tương tự. Hãy xem một thẻ âm như một món nợ 1. Nếu một món nợ 3 được xóa đi, bạn giàu hơn 3.

::: example ex:isb-minus-negative (Trừ các số âm)
1. $5 - (-2) = 5 + 2 = 7$.
2. $-7 - (-3) = -7 + 3 = -4$.
3. $-3 - (-8) = -3 + 8 = 5$.
4. $0 - (-6) = 0 + 6 = 6$.
5. $-2.5 - (-1.5) = -2.5 + 1.5 = -1$.
:::

::: example ex:isb-minus-non (Một phản ví dụ)
Leo viết $-3 - 5 = 2$, và nói: “Hai dấu trừ thành dấu cộng.” Nhưng $-3 - 5$ chỉ có một phép trừ. Gạch ngang thứ nhất là dấu của số âm $-3$, và nó đọc là “âm ba”. Gạch ngang thứ hai là “trừ”. Ở đây không có “trừ âm” nào cả. Theo quy tắc, $-3 - 5 = -3 + (-5) = -8$. Trên trục số, lần di chuyển từ 5 đến $-3$ đi 8 đơn vị sang trái.
:::

## Nhiều phép cộng và phép trừ

Phép trừ không có tính chất giao hoán: $8 - 3 = 5$, nhưng $3 - 8 = -5$. Nó cũng không có tính chất kết hợp: $(10 - 4) - 3 = 3$, nhưng $10 - (4 - 3) = 9$. Vì vậy đừng đổi thứ tự hay cách nhóm của một phép trừ. Nhưng trước hết bạn có thể biến mọi phép trừ thành phép cộng. Khi đó bạn có một tổng, và các tính chất của phép cộng lại đúng.

::: example ex:isb-long (Một phép tính dài)
Tìm $7 - 12 - (-3) + (-5) - (-9)$.

Bước 1. Đổi mỗi phép trừ thành phép cộng với số đối: $7 + (-12) + 3 + (-5) + 9$.

Bước 2. Gom các số dương: $7 + 3 + 9 = 19$.

Bước 3. Gom các số âm: $-12 + (-5) = -17$.

Bước 4. Cộng hai kết quả: $19 + (-17) = 2$.

Bước 5. Kiểm tra từ trái sang phải: $7 - 12 = -5$, rồi $-5 - (-3) = -2$, rồi $-2 + (-5) = -7$, rồi $-7 - (-9) = 2$. Hai đáp số khớp nhau.
:::

::: pitfall pit:isb-minus-five (Đọc to mỗi gạch ngang)
Trong $-3 - 5$ và $-3 - 6$, các đáp số là $-8$ và $-9$. Chúng không phải là 2, $-2$, 3 hay $-3$. Hãy đọc to các gạch ngang: “âm ba trừ năm”. Chỉ có “trừ âm” mới trở thành “cộng”. Nếu một gạch ngang đứng ở đầu biểu thức, nó thuộc về số đó.
:::

::: check chk:isb-subtracting-a-negative
1. Tìm $4 - (-6)$, $-4 - (-6)$ và $-4 - 6$.
2. Tìm $-3 - 6$ và $-3 - (-6)$.
3. Lúc nửa đêm không khí là $-8$ °C, và lúc giữa trưa là 3 °C. Nhiệt độ đã tăng bao nhiêu độ? Viết mức tăng thành một hiệu.
4. Tìm $10 - 4 - (-2) - 9$.
:::
