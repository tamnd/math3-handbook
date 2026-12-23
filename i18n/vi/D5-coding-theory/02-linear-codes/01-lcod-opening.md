---
title: "Một mã nằm gọn trong một ma trận"
source: content/D5-coding-theory/02-linear-codes/01-lcod-opening.md
source_hash: "0b87cc43"
translator: agent
reviewed_by: ""
---

Lấy một mã độ dài 400 cho các khối gồm 200 bit. Không thể lập một bảng gồm $2^{200} \approx 1.6 \cdot 10^{60}$ từ mã của nó, và cũng không thể chạy phép tìm kiếm của @alg:chan-nearest. Ta cần các mã có một mô tả ngắn giúp được cho bộ giải mã.

Mã Hamming của A1 chỉ ra con đường. Nó là không gian null của một ma trận trên $\mathbb{F}_2$, nên tổng của các từ mã là từ mã. D2, trong Mục 4.6, đã hứa có một tập sách về các mã thuộc loại này.

## Các mã là không gian con

Trong tập này $q$ là một lũy thừa của một số nguyên tố, và $\mathbb{F}_q$ là [[finite-field|trường]] có $q$ phần tử (@thm:ffld-existence). Chương 5 chỉ ra cách tính toán trong trường này khi $q$ không phải là số nguyên tố. Cho đến lúc đó, các ví dụ dùng $q = 2$ và $q = 3$, với các thặng dư. Các từ độ dài $n$ là các vectơ hàng của $\mathbb{F}_q^n$.

::: definition def:lcod-linear-code (Mã tuyến tính)
Một **mã tuyến tính** độ dài $n$ trên $\mathbb{F}_q$ là một không gian con $C$ của $\mathbb{F}_q^n$. Nếu $C$ có [[dimension|số chiều]] $k$, ta gọi nó là một mã $[n, k]_q$. Nếu $C \ne \{0\}$ có khoảng cách tối thiểu $d$, nó là một mã $[n, k, d]_q$. Với $q = 2$, ta bỏ chỉ số và viết $[n, k]$ và $[n, k, d]$.
:::

::: lean def:lcod-linear-code
:::

Vậy $C$ chứa từ không, tổng của hai từ mã, và mọi bội của một từ mã. Với $q = 2$, các bội chỉ là $0$ và $c$, nên một tập khác rỗng gồm các từ nhị phân là một mã tuyến tính khi và chỉ khi nó đóng đối với phép cộng.

Một mã $[n, k]_q$ có $q^k$ từ mã. Lấy một [[basis|cơ sở]] $g_1, \dots, g_k$ của $C$. Mỗi từ mã là $m_1 g_1 + \dots + m_k g_k$ với đúng một cách chọn $k$ hệ số trong $\mathbb{F}_q$ (@prop:unique-combination), và có $q^k$ cách chọn. Vậy tốc độ của mã là $(\log_q q^k)/n = k/n$. Theo ký hiệu của Chương 1, một mã $[n, k, d]_q$ là một mã $(n, q^k, d)_q$.

::: example ex:lcod-first (Bốn mã tuyến tính)
1. Mã lặp $\{00 \dots 0, 11 \dots 1\}$ độ dài $n$ là một mã $[n, 1, n]$.
2. Mã trọng số chẵn gồm các từ nhị phân độ dài $n \ge 2$ có một số chẵn chữ số 1, tức là có $x_1 + \dots + x_n = 0$ trong $\mathbb{F}_2$. Đây là một phương trình tuyến tính, nên mã là một không gian con có số chiều $n - 1$. Nó không có từ nào trọng số 1, và $110 \dots 0$ có trọng số 2. Vậy nó là một mã $[n, n - 1, 2]$. Với $n = 3$, nó là mã của @ex:parity-code.
3. Mã Hamming của A1 là không gian null của một ma trận cỡ $3 \times 7$, một không gian con có 16 từ. Vậy nó là một mã [7,4], và theo Chương 1 khoảng cách tối thiểu của nó là 3.
4. Các từ $(a, b, a + b, a + 2b)$ với $a, b \in \mathbb{F}_3$ tạo thành một mã $[4, 2]_3$ có 9 từ mã, gọi là mã tetracode. Ta tính khoảng cách tối thiểu của nó ở dưới đây.
:::

Tập $\{000, 110, 101\}$ không tuyến tính, vì thiếu $110 + 101 = 011$.

## Khoảng cách tối thiểu là một trọng số

Để tìm khoảng cách tối thiểu của một mã có $M$ từ, ta phải so sánh $M(M - 1)/2$ cặp. Với một mã tuyến tính, duyệt qua các từ mã một lần là đủ.

::: theorem thm:lcod-min-weight (Khoảng cách tối thiểu và trọng số nhỏ nhất)
Cho $C \ne \{0\}$ là một mã tuyến tính. Khi đó
$$ d(C) = \min \{ \operatorname{wt}(c) : c \in C, \ c \ne 0 \} . $$ {#eq:lcod-min-weight}
:::

::: proof
Gọi $w$ là giá trị nhỏ nhất ở vế phải. Cho $c \ne c'$ là hai từ mã. Hiệu $c - c'$ là một từ mã khác không, vì $C$ là một không gian con. Theo @prop:chan-weight-distance, $d(c, c') = \operatorname{wt}(c - c') \ge w$. Vậy $d(C) \ge w$. Mặt khác, cho $c$ là một từ mã khác không có trọng số $w$. Từ không cũng là một từ mã, và $d(c, 0) = \operatorname{wt}(c) = w$. Vậy $d(C) \le w$.
:::

::: lean thm:lcod-min-weight
:::

::: example ex:lcod-weights (Trọng số của mã Hamming và của tetracode)
Mã Hamming của A1 có một từ trọng số 0, bảy từ trọng số 3, bảy từ trọng số 4 và một từ trọng số 7. Vậy $d = 3$, sau khi tính 15 trọng số thay vì 120 khoảng cách.

Trong tetracode, từ $(a, b, a + b, a + 2b)$ là $(0, b, b, 2b)$ khi $a = 0$ và là $(a, 0, a, a)$ khi $b = 0$. Nếu $a$ và $b$ đều khác không thì $b = a$ hoặc $b = 2a$, và đúng một trong hai số $a + 2b$ và $a + b$ bằng không. Cả 8 từ khác không có trọng số 3, và tetracode là một mã $[4, 2, 3]_3$.
:::

::: check chk:lcod-opening
1. Tập $\{0000, 1100, 0011, 1111\}$ có phải là một mã tuyến tính không? Nếu có, tìm các tham số $[n, k, d]$ của nó.
2. Một mã $[10, 4]_3$ có bao nhiêu từ mã, và tốc độ của nó là bao nhiêu?
3. Một mã tuyến tính chứa các từ trọng số 5 và 7, và không chứa từ nào trọng số 1, 2 hoặc 3. $d$ có thể nhận những giá trị nào?
:::
