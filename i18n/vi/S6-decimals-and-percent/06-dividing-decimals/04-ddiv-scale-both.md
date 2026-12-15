---
title: "Chia cho một số thập phân"
source: content/S6-decimals-and-percent/06-dividing-decimals/04-ddiv-scale-both.md
source_hash: "ffd41672"
translator: agent
reviewed_by: ""
---

Các bước nhảy trên trục số dùng tốt với các số dễ. Nhưng ta tìm $4.2 \div 0.06$ như thế nào? Trong mục này, bạn học cách biến một phép chia cho một số thập phân thành một phép chia cho một số tự nhiên.

## Đổi đơn vị

Lan có một dải ruy băng dài 1.2 m. Bạn ấy cắt các đoạn dài 0.3 m. Bạn ấy được bao nhiêu đoạn? Hãy nhìn @fig:ddiv-units. Thang đo phía trên dải ruy băng theo mét. Thang đo phía dưới dải ruy băng theo xăng-ti-mét.

::: figure fig:ddiv-units {fig=s6-ddiv-units width=1}
Một dải ruy băng dài 1.2 m được cắt thành các đoạn 0.3 m. Thang đo phía trên theo mét, và thang đo phía dưới theo xăng-ti-mét.
:::

Theo mét, câu hỏi là $1.2 \div 0.3$. Theo xăng-ti-mét, dải ruy băng dài 120 cm và mỗi đoạn dài 30 cm, vậy câu hỏi là $120 \div 30$. Dải ruy băng và các đoạn không thay đổi, vậy hai câu hỏi có cùng một kết quả: 4 đoạn.

Để đổi mét thành xăng-ti-mét, ta nhân với 100. Ta đã nhân cả hai số với 100, và kết quả không thay đổi.

::: proposition prop:ddiv-scale-both (Nhân cả hai số)
Nếu ta nhân cả hai số của một phép chia với cùng một số khác 0, kết quả không thay đổi. Bằng ký hiệu, với các số $a$ và $b$, $b$ khác 0, và $k$ khác 0:
$$(a \times k) \div (b \times k) = a \div b.$$
:::

::: proof (Vì sao lại như vậy)
Phép chia $a \div b$ hỏi trong $a$ có bao nhiêu lần $b$. Hãy đo cả $a$ và $b$ bằng một đơn vị mới nhỏ hơn $k$ lần. Bây giờ mỗi độ dài có số đơn vị gấp $k$ lần, như 1.2 m là 120 cm ở @fig:ddiv-units. Nhưng bản thân các độ dài không thay đổi, vậy trong $a$ vẫn có cùng số đoạn dài $b$. Bạn cũng có thể kiểm tra bằng một phép nhân. Nếu $a \div b = q$, thì $q \times b = a$. Nhân cả hai vế với $k$: $q \times (b \times k) = a \times k$. Vậy $(a \times k) \div (b \times k) = q$ cũng đúng.
:::

## Làm cho số chia là một số tự nhiên

Bây giờ ta có thể chia cho bất kỳ số thập phân nào. Hãy nhân cả hai số với 10, 100 hoặc 1000, để số mà ta chia cho là một số tự nhiên. Ở Chương 2, bạn đã học rằng điều này dời mỗi chữ số sang trái 1, 2 hoặc 3 hàng. Hãy nhìn @fig:ddiv-scale-chain.

::: figure fig:ddiv-scale-chain {fig=s6-ddiv-scale-chain width=1}
Phép chia $4.2 \div 0.06$ qua hai bước. Nhân cả hai số với 10 để được $42 \div 0.6$. Nhân cả hai số với 10 một lần nữa để được $420 \div 6 = 70$.
:::

Vậy $4.2 \div 0.06 = 420 \div 6 = 70$. Kiểm tra: $70 \times 0.06 = 4.2$.

Để chia cho một số thập phân, hãy làm theo các bước sau.

1. Đếm các chữ số sau dấu thập phân của số mà bạn chia cho. 0.06 có 2 chữ số.
2. Nhân cả hai số với 10 cho mỗi chữ số: ở đây là với 100.
3. Chia cho số tự nhiên mà bạn được.
4. Kiểm tra bằng một phép nhân.

::: example ex:ddiv-tenths-divisor (Chia cho phần mười)
Hãy tìm $7.5 \div 1.5$. Số chia có 1 chữ số sau dấu thập phân, vậy hãy nhân cả hai số với 10: $75 \div 15 = 5$. Kiểm tra: $5 \times 1.5 = 7.5$.
:::

::: example ex:ddiv-long-scaled (Một phép chia dài hơn)
Hãy tìm $9.36 \div 0.4$. Nhân cả hai số với 10: $93.6 \div 4$. Phép chia theo cột cho 23.4. Kiểm tra: $23.4 \times 0.4 = 9.36$.
:::

::: example ex:ddiv-whole-by-decimal (Một số tự nhiên chia cho một số thập phân)
Hãy tìm $3 \div 0.25$. Nhân cả hai số với 100: $300 \div 25 = 12$. Vậy 3 L rót được 12 phần tư lít. Điều này khớp với S5: trong 1 có 4 phần tư, vậy trong 3 có 12 phần tư.
:::

::: pitfall pit:ddiv-scale-one (Nhân cả hai số)
Ben tìm $4.2 \div 0.06$ như sau: “0.06 nhân 100 là 6, và $4.2 \div 6 = 0.7$.” Bạn ấy chỉ nhân một số. Khi đó câu hỏi thay đổi: bạn ấy đã chia cho 6, lớn hơn 0.06 100 lần, vậy kết quả của bạn ấy nhỏ hơn kết quả đúng 100 lần. Kiểm tra: $0.7 \times 0.06 = 0.042$, không phải 4.2. Luôn luôn nhân cả hai số với cùng một số.
:::

::: check chk:ddiv-scale-both
1. Hãy tìm $2.4 \div 0.6$ và $0.56 \div 0.08$.
2. Hãy tìm $5 \div 0.02$. Nói xem bạn nhân cả hai số với số nào.
3. Hãy tìm $13.5 \div 0.9$. Kiểm tra bằng một phép nhân.
:::
