---
title: "Bài tập"
source: content/D5-coding-theory/10-macwilliams/exercises.md
source_hash: "26dfe003"
translator: agent
reviewed_by: ""
---

::: exercise exr:macw-repetition {level=1}
Tìm đa thức trọng số của mã lặp độ dài 3 trên $\mathbb{F}_2$ và trên $\mathbb{F}_3$. Tính đa thức trọng số của các mã đối ngẫu bằng @thm:macw-identity, và kiểm tra kết quả nhị phân bằng cách liệt kê.
:::

::: exercise exr:macw-even-four {level=1}
Tính xác suất của một lỗi không bị phát hiện với mã nhị phân gồm mọi từ có trọng số chẵn độ dài 4. Xác suất đó bằng bao nhiêu tại $p = 1/2$?
:::

::: exercise exr:macw-k2 {level=1}
Cho $n = 4$ và $q = 2$. Tính $K_2(i)$ với $i = 0, \dots, 4$. Dùng kết quả này để đếm các từ trọng số 2 trong mã đối ngẫu của $\{0000, 1111\}$.
:::

::: exercise exr:macw-undetected-dual {level=2}
Cho $C$ là một mã tuyến tính nhị phân độ dài $n$, và gọi $(A'_i)$ là phân bố trọng số của $C^{\perp}$. Chứng minh rằng $P_{\mathrm{ud}}(C, p) = |C^{\perp}|^{-1} \sum_i A'_i (1 - 2p)^i - (1 - p)^n$. Tính $P_{\mathrm{ud}}$ cho mã Hamming $[127, 120, 3]$ với $p = 0.001$.
:::

::: exercise exr:macw-dual-sum {level=2}
Cho $x \in \mathbb{F}_q$. Chứng minh rằng $\sum_{a \in \mathbb{F}_q} \chi_a(x)$ bằng $q$ khi $x = 0$ và bằng 0 khi $x \ne 0$.
:::

::: exercise exr:macw-coset {level=2}
Cho $C$ là một mã tuyến tính nhị phân độ dài $n$, và cho $b \in \mathbb{F}_2^n$. Chứng minh rằng
$$ \sum_{u \in C} x^{n - \operatorname{wt}(b + u)} y^{\operatorname{wt}(b + u)} = \frac{1}{|C^{\perp}|} \sum_{v \in C^{\perp}} (-1)^{b \cdot v} (x + y)^{n - \operatorname{wt}(v)} (x - y)^{\operatorname{wt}(v)} . $$ {#eq:macw-coset}
:::

::: exercise exr:macw-symmetry {level=2}
Chứng minh rằng $K_k(n) = (-1)^k \binom{n}{k}$ với mọi $q$, và $K_k(n - i) = (-1)^k K_k(i)$ với $q = 2$ và $0 \le i \le n$. Từ @thm:macw-krawtchouk, suy ra rằng nếu mã nhị phân $C$ chứa $11\dots1$ thì $C^{\perp}$ chỉ có các trọng số chẵn.
:::

::: exercise exr:macw-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $\psi$ là một đặc trưng cộng tính của một trường hữu hạn $F$ nhận giá trị trong $\mathbb{C}$, và cho $\psi \ne 0$. Chứng minh rằng $\sum_x \psi(x) = 0$ bằng `AddChar.sum_eq_zero_iff_ne_zero`.
:::

::: exercise exr:macw-mds-length {level=3}
Cho $C$ là một mã MDS tuyến tính trên $\mathbb{F}_q$ có độ dài $n$ và số chiều $k$, trong đó $2 \le k \le n$. Từ công thức cho $A_{d+1}$, chứng minh rằng $d \le q$, tức là $n \le q + k - 1$. Mã đối ngẫu cho ta điều gì?
:::

::: exercise exr:macw-constant-weight {level=3}
Cho $C \ne \{0\}$ là một mã tuyến tính độ dài $n \ge 2$ trên $\mathbb{F}_q$, trong đó mọi từ khác không có cùng trọng số $w$. Giả sử $C^{\perp}$ có khoảng cách tối thiểu ít nhất là 3. Dùng các mômen lũy thừa, chứng minh rằng $|C| = (q - 1)n + 1$. Mã $C^{\perp}$ là mã nào?
:::

::: exercise exr:macw-ternary {level=3}
Cho $C$ là một mã tự đối ngẫu độ dài $n$ trên $\mathbb{F}_3$. Các trọng số của nó chia hết cho 3, và $n$ chia hết cho 4. Gleason cũng đã chứng minh rằng $W_C = \sum_{j=0}^{m} c_j \psi^{n/4-3j} \eta^j$ với $m = \lfloor n/12 \rfloor$, $\psi = x^4 + 8xy^3$ và $\eta = y^3 (x^3 - y^3)^3$. Chứng minh rằng $d \le 3 \lfloor n/12 \rfloor + 3$. Mã nào của Chương 3 đạt dấu bằng?
:::

::: exercise exr:macw-half {level=3}
Cho $q = 2$, $d \ge 1$ và $n = 2d$. Chứng minh rằng $\beta = 1 + K_1 + \frac{1}{d} K_2$ bằng $\frac{2}{d} (X - d)(X - 2d)$. Suy ra $A_2(2d, d) \le 4d$. Nêu một mã đạt dấu bằng với $d = 4$.
:::

::: exercise exr:macw-golay-punctured {level=3}
1. Chứng minh rằng $\mathcal{G}_{23}^{\perp}$ gồm các từ $x$ sao cho $(x, 0) \in \mathcal{G}_{24}$. Tìm phân bố trọng số của nó, dùng sự kiện $\mathcal{G}_{23}$ có $d = 7$.
2. Chứng minh rằng $\mathcal{G}_{23}$ gồm các từ này và các từ bù của chúng. Tìm phân bố trọng số của nó.
3. Tìm phân bố trọng số của $\mathcal{G}_{11}^{\perp}$ và của $\mathcal{G}_{11}$ theo cách tương tự.
:::

::: exercise exr:macw-lloyd {level=3}
Cho $C \ne \mathbb{F}_q^n$ là một mã tuyến tính hoàn hảo trên $\mathbb{F}_q$ với bán kính $t$.

1. Chứng minh rằng $L_t(\operatorname{wt}(v)) = 0$ với mọi $v \in C^{\perp}$ khác không. Lấy tổng $\chi(v \cdot w)$ trên mọi $w \in \mathbb{F}_q^n$.
2. Suy ra $C^{\perp}$ có nhiều nhất $t$ trọng số khác không khác nhau. Chứng minh rằng không có mã nhị phân $[90, 78, 5]$.
:::

::: exercise exr:macw-compute {level=3 compute=true}
Giải bài toán quy hoạch tuyến tính cho $A_2(n, d)$ với $d \in \{4, 6, 8\}$ và $d \le n \le 24$ bằng phân số chính xác, và kiểm tra mỗi chứng nhận. So sánh kết quả với @fig:cbd-opening khi $n \le 9$, và với các cận trên trong bảng của Brouwer [@brouwer2026]. Với những $(n, d)$ nào thì phần nguyên bằng cận trên tốt nhất?
:::

::: exercise exr:macw-paper {level=4 source=macwilliams1963}
Cho $C$ là một mã $[n, k]_q$, với các phân bố trọng số $(A_i)$ và $(A'_i)$ của $C$ và $C^{\perp}$.

1. Cho $T$ là một tập gồm $r$ vị trí. Gọi $C_T$ là tập các từ mã của $C$ bằng 0 trên $T$, và $D_T$ là tập các từ của $C^{\perp}$ bằng 0 ở ngoài $T$. Chứng minh rằng $\dim C_T = k - r + \dim D_T$.
2. Suy ra, không dùng đặc trưng, rằng với $0 \le r \le n$
$$ \sum_{i=0}^{n} \binom{n - i}{r} A_i = q^{k-r} \sum_{i=0}^{n} \binom{n - i}{n - r} A'_i . $$ {#eq:macw-paper}
3. Suy ra @thm:macw-identity từ các phương trình này. Sau đó tìm định lý chính của bài báo, và chuyển ký hiệu của nó sang ký hiệu của ta.
:::
