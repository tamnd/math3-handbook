---
title: "Các thương riêng nhỏ"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/08-dcfr-small.md
source_hash: "d31d04be"
translator: agent
reviewed_by: ""
---

Một thương riêng lớn có nghĩa là một phân số gần một cách khác thường. Với một số mục đích, ta muốn điều ngược lại. Zaremba nghiên cứu các tổng trên các điểm $\bigl(\frac kq, \{\frac{ka}{q}\}\bigr)$, $0 \leq k < q$, để tính các tích phân hai lớp [@zaremba1972]. Các điểm này trải đều trong hình vuông nếu các thương riêng của $a/q$ nhỏ. Vì thế, với một $q$ cho trước, ông cần một tử số $a$ tốt.

Với $q \geq 2$, gọi $z(q)$ là số $b$ nhỏ nhất sao cho có một phân số tối giản $\frac aq = [0; a_1, \dots, a_n]$ với $a_n \geq 2$ và mọi $a_i \leq b$. Với $q = 7$, ta có $\frac27 = [0; 3, 2]$, $\frac37 = [0; 2, 3]$ và $\frac57 = [0; 1, 2, 2]$, nên $z(7) = 2$. Với $q = 6$, chỉ có $\frac16$ và $\frac56 = [0; 1, 5]$ là tối giản, nên $z(6) = 5$. Các giá trị khác nằm trong @fig:dcfr-zaremba.

::: figure fig:dcfr-zaremba {fig=t8-dcfr-zaremba width=1.0}
Số $z(q)$ với $2 \leq q \leq 200$. Giá trị $5$ chỉ xuất hiện với $q = 6, 54, 150$, và giá trị $4$ xuất hiện với tám số $q$.
:::

Trong $199$ giá trị ở hình, có $97$ số hai và $91$ số ba. Đến $q = 400$, không giá trị nào lớn hơn $5$, và không có thêm $q$ nào cần đến $5$. **Giả thuyết Zaremba** nói rằng $z(q) \leq 5$ với mọi $q$. Tính đến ngày 2026-12-24, giả thuyết này vẫn còn mở. Kết quả tổng quát tốt nhất nói về hầu hết $q$.

::: theorem thm:dcfr-bourgain-kontorovich (Bourgain và Kontorovich, phát biểu mà không chứng minh) {lean="none: the proof uses exponential sums, far from Mathlib"}
Có một hằng số tuyệt đối $A$ sao cho $z(q) \leq A$ với hầu hết $q$. Điều này có nghĩa là số các $q \leq X$ có $z(q) \leq A$, chia cho $X$, tiến đến $1$ khi $X \to \infty$.
:::

Định lý này được chứng minh trong [@bourgainkontorovich2014]. Bài báo của họ lấy $A = 50$, và Huang chứng minh rằng $A = 5$ là đủ [@huang2015]. Tập ngoại lệ có mật độ $0$, nhưng định lý không nói rằng một $q$ cho trước nằm ngoài tập đó.

## Tổng của hai số như vậy

Các số có các thương riêng sau $a_0$ không quá $4$ tạo thành một tập nhỏ. Theo @cor:dcfr-bounded, mọi số trong tập này có $k(\xi) > 0$. Với hầu mọi số thực, các thương riêng không bị chặn, một điều mà quyển này chứng minh trong Chương 11. Vậy tập này có độ dài $0$. Nhưng hai bản sao của nó lấp đầy đường thẳng.

::: theorem thm:dcfr-hall (Hall, phát biểu mà không chứng minh) {lean="none: Mathlib has no sums of sets of continued fractions"}
Cho $F$ là tập các số $[0; a_1, a_2, \dots]$ với vô hạn thương riêng, tất cả không quá $4$. Các tổng $\alpha + \beta$ với $\alpha, \beta \in F$ lấp đầy khoảng $[\sqrt2 - 1,\ 4\sqrt2 - 4]$. Vậy mọi số thực là tổng của một số nguyên và hai số trong $F$.
:::

Chứng minh nằm trong [@hall1947]. Câu cuối của định lý suy ra từ phần trước đó, vì khoảng này có độ dài $3\sqrt2 - 3 = 1.24\ldots > 1$. Hai đầu mút là hai lần phần tử nhỏ nhất và hai lần phần tử lớn nhất của $F$.

::: remark rem:dcfr-hall-ray (Tia Hall)
Định lý Hall có một hệ quả cho phổ Lagrange: phổ này chứa mọi số $\lambda \geq 6$. Đặt $a = \lfloor\lambda - (\sqrt2 - 1)\rfloor \geq 5$. Khi đó $\lambda - a$ nằm trong khoảng của định lý, nên $\lambda = a + \alpha + \beta$ với $\alpha = [0; b_1, b_2, \dots]$ và $\beta = [0; c_1, c_2, \dots]$ trong $F$. Lấy các thương riêng của $\xi$ là các khối $c_n, \dots, c_1, a, b_1, \dots, b_n$ với $n = 1, 2, 3, \dots$, khối này nối tiếp khối kia. Tại các chỗ của $a$, các tổng trong @prop:dcfr-constant tiến đến $\lambda$. Tại mọi chỗ khác, chúng nhỏ hơn $4 + 1 + 1 = 6$. Vậy $1/k(\xi) = \lambda$. Phần này của phổ được gọi là tia Hall, và nó bắt đầu ở dưới $6$ [@cusickflahive1989, Chapter 4].
:::

Kết quả này dựa trên một định lý chỉ được phát biểu, và ta chỉ dùng nó trong @fig:dcfr-spectrum.

::: check chk:dcfr-small
1. Tính $z(8)$ và $z(10)$.
2. Chứng tỏ rằng $z(F_n) \leq 2$ với các số Fibonacci $F_n$ có $n \geq 3$.
3. Tính phần tử nhỏ nhất và phần tử lớn nhất của $F$.
:::
