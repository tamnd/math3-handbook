---
title: "Đếm và tìm"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/06-dsun-counting.md
source_hash: "3b6b72e4"
translator: agent
reviewed_by: ""
---

## Các tập nhỏ gồm các số nguyên tố

Lấy $K = \mathbb{Q}$ và gọi $S$ là tập $t$ số nguyên tố đầu tiên. Ta đếm các cặp có thứ tự $(x, y)$ gồm các phần tử $S$-khả nghịch của $\mathbb{Q}$ với $x + y = 1$. Khi bỏ các mẫu số và các số hạng âm, mỗi nghiệm trở thành một phương trình $a + b = c$ theo các số nguyên dương nguyên tố cùng nhau $a \leq b$ có mọi ước nguyên tố thuộc $S$. Nếu $a < b$, phương trình đến từ đúng sáu cặp: $x$ là một trong các số $\frac ac$, $\frac bc$, $\frac ca$, $\frac cb$, $-\frac ab$, $-\frac ba$. Phương trình $1 + 1 = 2$ đến từ ba cặp với $x \in \{\frac12, 2, -1\}$. Vậy $k$ phương trình cho $6(k - 1) + 3$ cặp.

| $S$ | số phương trình | số cặp | phương trình có $c$ lớn nhất |
| --- | --- | --- | --- |
| $\{2\}$ | $1$ | $3$ | $1 + 1 = 2$ |
| $\{2, 3\}$ | $4$ | $21$ | $1 + 8 = 9$ |
| $\{2, 3, 5\}$ | $17$ | $99$ | $3 + 125 = 128$ |
| $\{2, 3, 5, 7\}$ | $63$ | $375$ | $1 + 4374 = 4375$ |

Dòng đầu là @ex:unth-two và dòng thứ hai là @prop:unth-two-three, cả hai đều có chứng minh. Với hai dòng cuối, chương trình của ta liệt kê các phương trình đến $c = 10^8$, và điều này chỉ cho thấy có ít nhất từng ấy phương trình. Khẳng định rằng các danh sách là đầy đủ là một định lý của de Weger: các số nguyên tố đến $13$ cho đúng $545$ phương trình [@deweger1987, Theorem 5.4]. Chương trình của ta cũng tìm được $545$, nên nó tìm được tất cả, và các danh sách ở trên là các phần với ít số nguyên tố hơn. Phương pháp của ông tiến hành như trong Mục 10.3. Nếu $a$ nhỏ hơn $c$ rất nhiều thì $\log\frac cb = \sum_{p\in S}n_p\log p$ rất nhỏ, và một cận dưới cho dạng tuyến tính này chặn các $n_p$. Nếu một lũy thừa cao của một số nguyên tố $p$ chia hết $a$, một cận cho các lôgarit $p$-adic thay thế nó. Sau đó, một phép rút gọn bằng dàn đưa các cận xuống cỡ của một phép tìm.

@fig:dsun-counts cho thấy số các cặp cùng với hai cận đúng với mọi $S$.

::: figure fig:dsun-counts {fig=t8-dsun-counts width=0.85}
Số nghiệm của $x + y = 1$ trong các phần tử $S$-khả nghịch với $t$ số nguyên tố đầu tiên, $t = 1, \dots, 4$, theo thang lôgarit: $3$, $21$, $99$, $375$. Hai đường thẳng là các cận của @thm:dsun-bounds với $K = \mathbb{Q}$.
:::

## Các cận cho số nghiệm và cho độ lớn

::: theorem thm:dsun-bounds (Evertse; Beukers và Schlickewei; Győry, phát biểu mà không chứng minh) {lean="none: Mathlib has neither S-units nor linear forms in logarithms"}
Cho $K$ có bậc $d$, và gọi $s = \lvert M_S\rvert$ là số các chỗ vô hạn và các iđêan nguyên tố trong $S$.

1. Phương trình $x + y = 1$ có nhiều nhất $3 \cdot 7^{d+2s}$ nghiệm trong các phần tử $S$-khả nghịch của $K$.
2. Cho $\Gamma$ là một nhóm con của $\mathbb{C}^\times \times \mathbb{C}^\times$ có hạng hữu hạn $r$. Khi đó $x + y = 1$ có nhiều nhất $2^{8(r+1)}$ nghiệm $(x, y) \in \Gamma$.
3. Có một số $C$, tính được từ $K$ và $S$, sao cho mọi nghiệm của $x + y = 1$ trong các phần tử $S$-khả nghịch có $h(x), h(y) \leq C$.
:::

Phần (1) là của Evertse [@evertse1984], phần (2) là của Beukers và Schlickewei [@beukersschlickewei1996], và phần (3) là của Győry [@gyory1979]. Hai cận đầu không phụ thuộc vào các số nguyên tố trong $S$, chỉ phụ thuộc vào số lượng của chúng, và không nói gì về độ lớn của các nghiệm. Phần (3) hữu hiệu và dựa trên các dạng tuyến tính của các lôgarit. Với $K = \mathbb{Q}$ và $t$ số nguyên tố, (1) cho $3 \cdot 7^{2t+3}$, và (2) với $r = 2t$ cho $2^{16t+8}$.

## Các phương trình của Thue và Mahler

::: definition def:dsun-thue-mahler (Phương trình Thue-Mahler)
Cho $F$ là một dạng hai biến có bậc ít nhất $3$, có hệ số nguyên và bất khả quy trên $\mathbb{Q}$, và cho $p_1, \dots, p_t$ là các số nguyên tố. Phương trình $F(x, y) = \pm p_1^{z_1}\cdots p_t^{z_t}$ theo các số nguyên $x$, $y$ với $\gcd(x, y) = 1$ và $z_1, \dots, z_t \geq 0$ là một **phương trình Thue-Mahler**.
:::

Mahler chứng minh vào năm 1933 rằng nó có hữu hạn nghiệm [@mahler1933]. Ta có điều này từ @thm:dsun-s-unit. Cho $L$ là một trường chứa mọi nghiệm $\theta_i$ của $F(t, 1)$. Với $S$ đủ lớn, các thừa số $x - \theta_iy$ của một nghiệm là các phần tử $S$-khả nghịch của $L$. Đồng nhất thức Siegel @eq:dsun-siegel-identity, chia cho vế phải của nó, là một phương trình $u + v = 1$ trong các phần tử $S$-khả nghịch, nên chỉ còn lại hữu hạn cặp nguyên tố cùng nhau $(x, y)$. @exr:dsun-from-units yêu cầu trình bày chi tiết lập luận này cho một phương trình Thue. Với phần (3) của @thm:dsun-bounds, kết quả này hữu hiệu. Chẳng hạn, $x^3 - 2y^3 = \pm2^{z_1}3^{z_2}$ có các nghiệm $(1, 0)$, $(0, 1)$, $(1, 1)$, $(1, -1)$, $(2, 1)$ và $(5, 4)$, và sai khác một dấu chung, không có nghiệm nào khác với $\lvert x\rvert, \lvert y\rvert \leq 60$.

::: check chk:dsun-counting
1. Viết ra sáu nghiệm của $x + y = 1$ đến từ $1 + 8 = 9$.
2. Phần nào của @thm:dsun-bounds có thể biến một phép tìm thành một chứng minh rằng danh sách cho $\{2, 3, 5\}$ là đầy đủ?
3. Vì sao @def:dsun-thue-mahler đòi hỏi $\gcd(x, y) = 1$?
:::
