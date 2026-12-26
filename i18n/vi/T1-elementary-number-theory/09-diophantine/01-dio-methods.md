---
title: Các phương pháp
source: content/T1-elementary-number-theory/09-diophantine/01-dio-methods.md
source_hash: "dbeb2f2e"
translator: agent
reviewed_by: ""
---

::: definition def:dio-diophantine (Phương trình Diophantus)
Một **phương trình Diophantus** là một phương trình $f(x_1, \dots, x_n) = 0$, trong đó $f$ là một đa thức có hệ số nguyên, cùng với yêu cầu rằng các ẩn là số nguyên. Đôi khi các ẩn được yêu cầu là số hữu tỉ, và khi đó văn bản sẽ nói rõ.
:::

::: lean def:dio-diophantine
:::

Các câu hỏi luôn như nhau. Có nghiệm không? Có hữu hạn hay vô hạn nghiệm? Ta có thể liệt kê tất cả không? Một phương trình Diophantus trên các số nguyên có thể khó ngay cả với hai ẩn và bậc 3, và nói chung không có thuật toán nào quyết định được nghiệm có tồn tại hay không. Vì vậy ta tập hợp các phương pháp thường có hiệu quả.

## Phương trình tuyến tính

Phương trình tuyến tính $ax + by = c$ đã được giải trong F1. Nó có nghiệm khi và chỉ khi $g = \gcd(a, b)$ chia hết $c$ (@prop:div-linear-solvable), và thuật toán Euclid mở rộng tìm ra một nghiệm $(x_0, y_0)$. Nếu $(x, y)$ là một nghiệm khác, thì $a(x - x_0) = -b(y - y_0)$, nên $(b/g)$ chia hết $x - x_0$. Vậy mọi nghiệm là
$$
x = x_0 + \frac{b}{g} t, \qquad y = y_0 - \frac{a}{g} t, \qquad t \in \mathbb{Z} .
$$
Với $6x + 10y = 14$ ta có $g = 2$ và $(x_0, y_0) = (-1, 2)$, nên các nghiệm là $(-1 + 5t, 2 - 3t)$.

## Phân tích nhân tử

Nếu một vế phân tích được thành nhân tử, thì các nhân tử phải chia hết vế kia, và một số chỉ có hữu hạn ước. Xét $x^2 - y^2 = n$ với $n > 0$. Khi đó $(x - y)(x + y) = n$, và hai nhân tử có cùng tính chẵn lẻ. Vậy mỗi phân tích $n = de$ với $d \leq e$ và $d \equiv e \pmod 2$ cho một nghiệm $x = (d + e)/2$, $y = (e - d)/2$ trong các số nguyên không âm. Với $n = 15$, các phân tích $1 \cdot 15$ và $3 \cdot 5$ cho $(8, 7)$ và $(4, 1)$. Nếu $n \equiv 2 \pmod 4$, thì $d$ và $e$ không thể cùng tính chẵn lẻ, và không có nghiệm.

Thường có thể làm xuất hiện một tích. Phương trình $xy = x + y$ trở thành $(x - 1)(y - 1) = 1$ sau khi ta cộng 1 vào cả hai vế. Vậy $x - 1 = y - 1 = \pm 1$, và các nghiệm là $(2, 2)$ và $(0, 0)$. Tương tự, $xy = ax + by$ trở thành $(x - b)(y - a) = ab$.

## Đồng dư

Một nghiệm nguyên là một nghiệm modulo mọi $m$. Vậy nếu phương trình không có nghiệm modulo một $m$ nào đó, thì nó không có nghiệm nguyên. Các số chính phương modulo 4 là 0 và 1, nên một tổng của hai số chính phương đồng dư với 0, 1 hoặc 2 modulo 4. Do đó
$$
x^2 + y^2 = 4n + 3
$$
không có nghiệm. Các lập phương modulo 9 là 0, 1 và 8, vì $(3k \pm 1)^3 \equiv \pm 1 \pmod 9$. Khi đó một tổng của hai lập phương đồng dư với 0, 1, 2, 7 hoặc 8 modulo 9. Vậy $x^3 + y^3 = 9n + 4$ không có nghiệm. Phương pháp này có giới hạn: $x^2 + y^2 = 3z^2$ có nghiệm $(0, 0, 0)$ modulo mọi $m$, và một đồng dư thức phải được kết hợp với một ý tưởng khác (@sec:dio-conics).

## Độ lớn

Một bất đẳng thức có thể đưa một phương trình về hữu hạn trường hợp. Tìm mọi số nguyên dương với
$$
\frac1x + \frac1y + \frac1z = 1 .
$$
Ta có thể giả sử $x \leq y \leq z$. Khi đó $1 \leq 3/x$, nên $x \leq 3$, và $x = 1$ là không thể. Nếu $x = 2$, thì $1/y + 1/z = 1/2$ và $y \leq 4$, điều này cho $(2, 3, 6)$ và $(2, 4, 4)$. Nếu $x = 3$, thì $y = z = 3$. Vậy các nghiệm là $(2, 3, 6)$, $(2, 4, 4)$, $(3, 3, 3)$ và các hoán vị của chúng.

Phương pháp thứ tư, xuống thang, là chủ đề của @sec:dio-descent. Phần lớn các chứng minh trong chương này dùng hai hoặc nhiều phương pháp này cùng nhau.

::: check chk:dio-methods
1. Tìm mọi nghiệm của $9x + 15y = 21$.
2. Tìm mọi nghiệm của $x^2 - y^2 = 24$ trong các số nguyên không âm.
3. Chứng tỏ rằng $x^2 - 3y^2 = 2$ không có nghiệm nguyên bằng cách xét modulo 3.
:::
