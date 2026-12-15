---
title: "Lần nào cũng cùng một tỉ số"
source: content/S9-ratio-and-rate/09-proportional/01-same-ratio-every-time.md
source_hash: "606ebd24"
translator: agent
reviewed_by: ""
---

Mai pha nước chanh. Cứ 2 quả chanh bạn ấy dùng 5 cốc nước. Cho một bữa tiệc bạn ấy pha nhiều hơn: 4 quả chanh với 10 cốc, 6 quả chanh với 15 cốc, 10 quả chanh với 25 cốc. Lần nào nước chanh cũng có cùng một vị, vì mỗi lần pha đều có tỉ số $2 : 5$. Hai đại lượng giữ một tỉ số như thế có một tên gọi.

## Các đại lượng tỉ lệ thuận

::: definition def:prp-proportional (Quan hệ tỉ lệ thuận) {lean="none: school name for y = k x; the proposition of section 2 states the content"}
Hai đại lượng $x$ và $y$ có **quan hệ tỉ lệ thuận** khi mọi cặp giá trị đi cùng nhau đều cho các tỉ số $y : x$ bằng nhau. Ta cũng nói rằng $y$ tỉ lệ thuận với $x$, hay $x$ và $y$ tỉ lệ thuận.
:::

Một bảng tỉ số là nơi để thử điều này. Đặt các giá trị của $x$ vào một hàng và các giá trị của $y$ vào hàng kia. Các đại lượng tỉ lệ thuận khi mọi cột có cùng một tỉ số. Với @prop:eqr-values, bạn có thể thử điều này bằng một phép chia ở mỗi cột: giá trị $y \div x$ phải như nhau ở mọi cột. @fig:prp-table thử số táo ở đầu chương.

::: figure fig:prp-table {fig=s9-prp-table width=1}
Một bảng tỉ số cho giá táo. Dưới mỗi cột là giá trị của tỉ số, giá tiền chia cho khối lượng. Nó bằng 4 ở mọi cột, nên giá tiền tỉ lệ thuận với khối lượng.
:::

::: example ex:prp-lemonade (Nước chanh có tỉ lệ thuận không?)
Bảng của Mai có các cặp (số quả chanh, số cốc nước) $(2, 5)$, $(4, 10)$, $(6, 15)$ và $(10, 25)$. Lượng nước có tỉ lệ thuận với số quả chanh không?

Các giá trị $y \div x$ là $5 \div 2 = 2.5$, $10 \div 4 = 2.5$, $15 \div 6 = 2.5$ và $25 \div 10 = 2.5$. Chúng đều bằng nhau, nên có. Có 2.5 cốc nước cho mỗi quả chanh.
:::

## Một phản ví dụ

Leo 5 tuổi, và anh của bạn ấy là Ben 8 tuổi. Khi Leo 10 tuổi, Ben 13 tuổi. Khi Leo 20 tuổi, Ben 23 tuổi. Cả hai tuổi đều tăng. Chúng có tỉ lệ thuận không? @fig:prp-not-table thực hiện phép thử.

::: figure fig:prp-not-table {fig=s9-prp-not-table width=1}
Tuổi của Leo và Ben. Các giá trị của tuổi Ben chia cho tuổi Leo là 1.6, 1.3 và 1.15. Chúng không bằng nhau, nên hai tuổi không tỉ lệ thuận. Cái giữ nguyên là hiệu: Ben luôn hơn Leo 3 tuổi.
:::

Các giá trị không bằng nhau, nên hai tuổi không tỉ lệ thuận. Cả hai tuổi đều tăng, nhưng không theo một tỉ số. Khi tuổi Leo gấp đôi từ 5 lên 10, tuổi Ben không gấp đôi: nó đi từ 8 lên 13. Vậy “cả hai cùng tăng” là chưa đủ cho một quan hệ tỉ lệ thuận.

## Nhân đại lượng này, nhân đại lượng kia

::: proposition prop:prp-times (Nhân cả hai với cùng một số)
Cho $y$ tỉ lệ thuận với $x$, với các giá trị khác 0. Nếu một giá trị của $x$ được nhân với một số $n$ lớn hơn 0, thì giá trị của $y$ đi cùng với nó cũng được nhân với $n$. Đặc biệt, nếu $x$ gấp đôi thì $y$ gấp đôi.
:::

::: proof
Cho $(x_1, y_1)$ là một cặp, và cho $(n \times x_1, y_2)$ là cặp có giá trị thứ nhất là $n \times x_1$. Theo @prop:eqr-same-mix, tỉ số $y_1 : x_1$ bằng $n \times y_1 : n \times x_1$. Quan hệ là tỉ lệ thuận, nên $y_2 : n \times x_1$ cũng bằng $y_1 : x_1$. Hai tỉ số bằng nhau có cùng số hạng thứ hai $n \times x_1$ thì có cùng số hạng thứ nhất, vì các giá trị $\tfrac{y_2}{n \times x_1}$ và $\tfrac{n \times y_1}{n \times x_1}$ của chúng bằng nhau (@prop:eqr-values). Vậy $y_2 = n \times y_1$.
:::

Điều này cho một phép thử nhanh. Nếu bạn gấp đôi một đại lượng mà đại lượng kia không gấp đôi, thì hai đại lượng không tỉ lệ thuận. Tuổi Leo gấp đôi từ 5 lên 10, nhưng tuổi Ben đi từ 8 lên 13, không phải lên 16.

::: pitfall pit:prp-both-grow (Cả hai cùng tăng không có nghĩa là tỉ lệ thuận)
Một chiếc taxi lấy 5 khi bắt đầu, và 2 cho mỗi ki-lô-mét. Leo nói: “Chuyến đi càng dài, tôi trả càng nhiều, nên giá tiền tỉ lệ thuận với quãng đường.” Nhưng 1 km giá 7 và 2 km giá 9. Quãng đường gấp đôi mà giá tiền không gấp đôi. Giá tiền không tỉ lệ thuận với quãng đường.
:::

::: check chk:prp-same-ratio
1. $y$ có tỉ lệ thuận với $x$ không? Các cặp $(x, y)$: $(3, 12)$, $(5, 20)$, $(8, 32)$.
2. $y$ có tỉ lệ thuận với $x$ không? Các cặp $(x, y)$: $(2, 7)$, $(4, 14)$, $(6, 20)$.
3. Một chiếc ô tô dùng 6 L nhiên liệu cho mỗi 100 km, với một [[rate|tỉ suất]] đều. Hãy lập một bảng tỉ số cho 100, 200 và 300 km, và thử nó. Hãy tìm lượng nhiên liệu cho 250 km.
:::
