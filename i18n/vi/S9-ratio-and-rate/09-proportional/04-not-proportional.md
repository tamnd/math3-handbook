---
title: "Khi nào không tỉ lệ thuận"
source: content/S9-ratio-and-rate/09-proportional/04-not-proportional.md
source_hash: "39c177ea"
translator: agent
reviewed_by: ""
---

Nhiều đại lượng cùng thay đổi mà không tỉ lệ thuận. Giá cước taxi tăng theo quãng đường, diện tích của một hình vuông tăng theo cạnh của nó, và tuổi của Ben tăng theo tuổi của Leo. Không quan hệ nào trong số đó là tỉ lệ thuận. Mục này tập hợp các phép thử cho bạn biết điều đó.

## Ba phép thử

Hai mục trước cho ba phép thử. Mỗi phép thử đều đủ để chứng tỏ rằng hai đại lượng tỉ lệ thuận, và mỗi phép thử đều không đạt với một quan hệ không tỉ lệ thuận.

- Phép thử bằng bảng: giá trị $y \div x$ như nhau ở mọi cặp có $x$ khác 0 (@def:prp-proportional).
- Phép thử bằng phương trình: $y = k \times x$ với một số $k$ (@prop:prp-equation).
- Phép thử bằng đồ thị: các điểm nằm trên một đường thẳng đi qua gốc tọa độ (@prop:prp-line và @prop:prp-line-converse).

Cũng có một phép thử nhanh có thể chứng tỏ rằng một quan hệ không tỉ lệ thuận.

::: proposition prop:prp-zero (Số 0 đi cùng số 0)
Cho $y$ tỉ lệ thuận với $x$. Khi đó giá trị của $y$ đi cùng với $x = 0$ là 0.
:::

::: proof
Theo @prop:prp-equation, $y = k \times x$ với mọi cặp. Với $x = 0$, $y = k \times 0 = 0$.
:::

Vậy nếu $y$ khác 0 khi $x$ bằng 0, thì hai đại lượng không tỉ lệ thuận. Một chuyến taxi 0 km vẫn tốn 5, là phí mở cửa. Vậy giá cước không tỉ lệ thuận với quãng đường.

## Ba loại phản ví dụ

@fig:prp-not-origin cho thấy hai quan hệ không tỉ lệ thuận, trên các đồ thị.

::: figure fig:prp-not-origin {fig=s9-prp-not-origin width=1}
Hai quan hệ không tỉ lệ thuận. (a) Một giá cước taxi 5 khi bắt đầu và 2 cho mỗi ki-lô-mét: các điểm nằm trên một đường thẳng, nhưng đường thẳng bắt đầu ở 5, không phải ở 0. (b) Diện tích của một hình vuông theo cạnh của nó: các điểm nằm trên một đường cong uốn lên.
:::

### Một giá trị ban đầu

Giá cước taxi là $5 + 2 \times d$ cho $d$ km. Đồ thị của nó là một đường thẳng, vì mỗi ki-lô-mét cộng thêm cùng một số 2. Nhưng đường thẳng bắt đầu ở 5. Tổng số tiền trong ngân hàng theo [[simple-interest|lãi đơn]] ở Chương 8 cũng thuộc loại này: nó bắt đầu ở [[principal|tiền gốc]].

### Một hiệu cố định

Tuổi Ben bằng tuổi Leo $+ 3$. Cái giữ nguyên là hiệu, không phải tỉ số. Đồ thị của nó là một đường thẳng bắt đầu ở 3.

### Một đường cong

Diện tích của một hình vuông cạnh $s$ là $s \times s$. Cạnh 1 cm cho 1 cm², cạnh 2 cm cho 4 cm², và cạnh 3 cm cho 9 cm². Các giá trị $y \div x$ là 1, 2 và 3. Chúng không bằng nhau, và các điểm nằm trên một đường cong. Chương 11 có một đường cong khác: trong một quan hệ tỉ lệ nghịch, $y$ giảm khi $x$ tăng.

::: example ex:prp-phone (Một gói cước điện thoại)
Một gói cước điện thoại tốn 10 mỗi tháng, và 3 cho mỗi gigabyte dữ liệu. Chi phí của một tháng có tỉ lệ thuận với lượng dữ liệu không?

Với 0 GB chi phí là 10, không phải 0, nên theo @prop:prp-zero chi phí không tỉ lệ thuận với lượng dữ liệu. Một bảng cũng cho thấy điều đó: 1 GB giá 13 và 2 GB giá 16, và $13 \div 1$ không bằng $16 \div 2$.
:::

::: example ex:prp-two-plans (Một gói cước tỉ lệ thuận)
Một gói cước khác không có phí hằng tháng, và 4 cho mỗi gigabyte. Chi phí của nó có tỉ lệ thuận với lượng dữ liệu không? Với 8 GB gói nào rẻ hơn?

Có: chi phí là $4 \times g$ cho $g$ GB, một phương trình $y = k \times x$ với $k = 4$. Với 8 GB, gói này tốn 32, và gói của @ex:prp-phone tốn $10 + 3 \times 8 = 34$. Vậy với 8 GB gói này rẻ hơn. Với 12 GB, nó tốn 48, và gói kia tốn 46.
:::

::: pitfall pit:prp-one-pair (Một cặp không chứng minh được gì)
Leo thấy rằng 2 GB giá 16 ở gói thứ nhất, và bạn ấy nói: “$k = 16 \div 2 = 8$, nên 4 GB giá 32.” Nhưng gói cước đó không tỉ lệ thuận, và 4 GB giá $10 + 12 = 22$. Chỉ tìm $k$ từ một cặp khi bạn biết rằng quan hệ là tỉ lệ thuận.
:::

::: check chk:prp-not
1. Một bể bơi chứa 500 L nước, và một máy bơm thêm 40 L mỗi phút. Lượng nước trong bể có tỉ lệ thuận với thời gian không? Hãy đưa ra một lí do.
2. Quan hệ nào trong các quan hệ sau là tỉ lệ thuận: $y = 7 \times x$, $y = x + 7$, $y = x \times x$, $y = \tfrac{x}{7}$?
3. Một bảng có các cặp $(2, 6)$, $(4, 12)$ và $(5, 16)$. $y$ có tỉ lệ thuận với $x$ không?
:::
