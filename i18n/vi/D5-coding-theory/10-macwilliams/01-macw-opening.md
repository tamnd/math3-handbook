---
title: "Những lỗi không bị phát hiện"
source: content/D5-coding-theory/10-macwilliams/01-macw-opening.md
source_hash: "effa8088"
translator: agent
reviewed_by: ""
---

Một mã chỉ phát hiện lỗi mắc đúng một loại sai lầm: kênh biến từ mã được gửi thành một từ mã khác. Khi đó mọi phép kiểm tra đều thỏa, và lỗi không bị phát hiện. Theo @thm:chan-correct-detect, điều này cần ít nhất $d$ chữ cái sai. Xác suất của nó phụ thuộc vào số từ mã ở mỗi khoảng cách.

::: definition def:macw-weight-distribution (Phân bố trọng số)
Cho $C$ là một mã tuyến tính độ dài $n$ trên $\mathbb{F}_q$, và gọi $A_i$ là số từ mã có trọng số Hamming bằng $i$. Danh sách $(A_0, A_1, \dots, A_n)$ là **phân bố trọng số** của $C$.
:::

::: lean def:macw-weight-distribution
:::

Như vậy $A_0 = 1$ và $\sum_i A_i = |C|$. Nếu $C \ne \{0\}$ có khoảng cách tối thiểu $d$ thì $A_i = 0$ với $0 < i < d$, và $A_d > 0$.

::: definition def:macw-weight-enumerator (Đa thức trọng số)
**Đa thức trọng số** của $C$ là đa thức
$$ W_C(x, y) = \sum_{c \in C} x^{n - \operatorname{wt}(c)} y^{\operatorname{wt}(c)} = \sum_{i=0}^{n} A_i \, x^{n-i} y^i . $$ {#eq:macw-enumerator}
:::

::: lean def:macw-weight-enumerator
:::

Mỗi chữ cái bằng không góp một thừa số $x$, và mỗi chữ cái khác không góp một thừa số $y$. Mã $\{0\}$ có đa thức trọng số $x^n$. Toàn không gian $\mathbb{F}_q^n$ có đa thức trọng số $(x + (q - 1)y)^n$, vì mỗi chữ cái là 0 hoặc là một trong $q - 1$ chữ cái khác. Mã lặp nhị phân có $x^n + y^n$, còn mã Hamming $[7, 4]$ có $x^7 + 7x^4y^3 + 7x^3y^4 + y^7$.

::: proposition prop:macw-undetected (Xác suất của một lỗi không bị phát hiện)
Cho $C$ là một mã tuyến tính nhị phân độ dài $n$. Một từ mã được gửi qua kênh nhị phân đối xứng với xác suất lật $p$. Xác suất để một từ mã khác đến nơi là như nhau với mọi từ mã được gửi, cụ thể là
$$ P_{\mathrm{ud}}(C, p) = \sum_{i=1}^{n} A_i \, p^i (1 - p)^{n-i} = W_C(1 - p, p) - (1 - p)^n . $$ {#eq:macw-undetected}
:::

::: proof
Giả sử $c \in C$ được gửi và $c + z$ đến nơi (@def:chan-bsc). Vì $C$ tuyến tính nên $c + z \in C$ khi và chỉ khi $z \in C$. Vậy lỗi không bị phát hiện khi và chỉ khi $z$ là một từ mã khác không. Một từ cố định $z$ có trọng số $i$ xuất hiện với xác suất $p^i (1 - p)^{n-i}$, và có $A_i$ từ mã có trọng số $i$.
:::

::: lean prop:macw-undetected
:::

::: example ex:macw-hamming-undetected (Mã Hamming độ dài 7)
Ở đây $P_{\mathrm{ud}} = 7p^3(1 - p)^4 + 7p^4(1 - p)^3 + p^7$. Với $p = 0.01$, một khối đến nơi bị sai với xác suất $1 - 0.99^7 \approx 0.0679$. Xác suất để khối đó sai mà vẫn vượt qua mọi phép kiểm tra là khoảng $6.8 \cdot 10^{-6}$, tức là một phần mười nghìn của số trên. Với $p = 1/2$, cả 128 từ đến nơi với cùng một xác suất, và 15 trong số đó là các từ mã sai. Điều này cho $15/128$.
:::

Tương tự, $P_{\mathrm{ud}}(C, 1/2) = (|C| - 1)/2^n$ với mọi mã tuyến tính nhị phân. Đây không phải lúc nào cũng là trường hợp xấu nhất với $p \le 1/2$. Mã $\{00\dots0, 10\dots0\}$ có $P_{\mathrm{ud}} = p(1 - p)^{n-1}$, đạt giá trị lớn nhất tại $p = 1/n$.

Với một mã có ít từ, một chương trình duyệt qua từng từ. Chỉ cần một từ trên mỗi đường thẳng qua 0, vì $q - 1$ bội khác không của một từ có cùng trọng số.

::: algorithm alg:macw-distribution (Phân bố trọng số bằng cách liệt kê)
1. đầu vào: một ma trận sinh với các hàng $g_1, \dots, g_k$ trên $\mathbb{F}_q$
2. đặt $N_0 = \dots = N_n = 0$
3. với $r = 1, \dots, k$: duyệt mỗi từ $g_r + m_{r+1} g_{r+1} + \dots + m_k g_k$ với $m_j \in \mathbb{F}_q$, và cộng 1 vào $N_w$, trong đó $w$ là trọng số của từ đó
4. đầu ra: $A_0 = 1$ và $A_w = (q - 1) N_w$ với $w \ge 1$
:::

Cách này cần $(q^k - 1)/(q - 1)$ lượt duyệt, nên nó dùng được cho các mã nhị phân tới khoảng $k = 24$. Mã Hamming $[127, 120, 3]$ có $2^{120}$ từ mã, nhưng mã đối ngẫu của nó, mã đơn hình, chỉ có 128 từ. Hai mục tiếp theo chỉ ra rằng chừng đó là đủ.

::: check chk:macw-opening
1. Tìm đa thức trọng số của mã nhị phân gồm mọi từ có trọng số chẵn độ dài 3.
2. Những mã tuyến tính nào có $P_{\mathrm{ud}}(C, p) = 0$ với mọi $p$?
3. Vì sao một mã có khoảng cách tối thiểu $d$ thỏa $P_{\mathrm{ud}}(C, p) \le (|C| - 1) p^d$ với $0 \le p \le 1$?
:::
