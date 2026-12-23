---
title: "Bài tập"
source: content/N16-ergodic-theory/05-invariant-measures/exercises.md
source_hash: "a9b9d785"
translator: agent
reviewed_by: ""
---

::: exercise exr:uqe-permutation {level=1}
Cho $T$ là một hoán vị của một tập hữu hạn $X$. Tìm $M(X, T)$ và các độ đo ergodic của nó. Khi nào $T$ là ergodic duy nhất?
:::

::: exercise exr:uqe-three-ergodic {level=1}
Nêu ba độ đo ergodic của ánh xạ nhân đôi. Hai độ đo nào trong số đó là kỳ dị lẫn nhau?
:::

::: exercise exr:uqe-fibonacci-word {level=1}
Viết mười chữ cái đầu của từ vô hạn bắt đầu bằng mỗi $\zeta^n(a)$ của @ex:uqe-fibonacci. Tỉ lệ của $a$ trong đó là bao nhiêu?
:::

::: exercise exr:uqe-torus-rotation {level=1}
Phép quay của $\mathbb{T}^2$ theo $(\sqrt2, 2\sqrt2)$ có ergodic duy nhất không? Nếu không, tìm một hàm bất biến trong $C(\mathbb{T}^2)$ không phải là hằng số.
:::

::: exercise exr:uqe-constant-limit {level=2}
Cho $T : X \to X$ liên tục trên một không gian mêtric compact. Chứng minh rằng $T$ là ergodic duy nhất khi và chỉ khi với mỗi $f \in C(X)$ có một số $c(f)$ sao cho $A_N f(x) \to c(f)$ với mỗi $x \in X$. Ta không giả thiết rằng sự hội tụ là đều.
:::

::: exercise exr:uqe-no-limit {level=2}
Tìm một điểm của $\Sigma_2$ không phải là điểm điển hình của độ đo nào. Mô tả hai độ đo là giới hạn của các dãy con của $\frac1N \sum_{n<N} \delta_{\sigma^n x}$.
:::

::: exercise exr:uqe-odometer-mixing {level=2}
Chứng minh rằng máy đếm cộng một có nhớ trong cơ số $2$ là cực tiểu và không trộn yếu. Tìm một hàm riêng cho trị riêng $e^{2\pi i / 8}$.
:::

::: exercise exr:uqe-powers-of-three {level=2}
Với $n \le 1000$ các số $3^{n^2}$ có các chữ số đầu từ $1$ đến $9$ với các số đếm $309, 173, 132, 88, 71, 74, 64, 51, 38$. Các tỉ lệ giới hạn là gì? Số đếm nào xa luật nhất?
:::

::: exercise exr:uqe-thue-morse-matrix {level=2}
1. Tìm ma trận $Q$ của phép thế Thue-Morse, các trị riêng, vectơ Perron của nó và các tần suất của các chữ cái.
2. Viết các hàng $\zeta_3(w)$ cho sáu từ có độ dài $3$, và dùng chúng chứng minh rằng cả sáu từ có tần suất $\frac16$.
:::

::: exercise exr:uqe-uncountable {level=3}
Chứng minh rằng tập các độ đo ergodic của ánh xạ nhân đôi trong $M(\mathbb{T}, T)$ là không đếm được.
:::

::: exercise exr:uqe-circle-homeo {level=3}
Cho $f$ là một đồng phôi của đường tròn, bảo toàn định hướng và có số quay vô tỉ $\rho$. Theo @thm:erg-circle-homeo nó có đúng một độ đo bất biến $\mu$.

1. Chứng minh rằng $\mu(\{x\}) = 0$ với mỗi điểm $x$.
2. Cho $h(x) = \mu([0, x)) \bmod 1$. Chứng minh rằng $h$ liên tục và rằng $h \circ f = R_\rho \circ h$.
3. Chứng minh rằng $f$ là cực tiểu khi và chỉ khi $h$ là một đồng phôi.
:::

::: exercise exr:uqe-linear-term {level=3}
Giả sử $n^2\alpha$ với $n \ge 0$ phân bố đều modulo $1$. Chứng minh rằng $n^2 \alpha + n\beta$ phân bố đều modulo $1$ với mỗi số thực $\beta$. Hãy dùng một tích lệch cho mọi $\beta$, và chỉ ra rằng các trung bình của $e^{2\pi i l (n^2 \alpha + n\beta)}$ trên $n < N$ dần tới $0$ đều theo $\beta$, với mỗi số nguyên $l \ne 0$.
:::

::: exercise exr:uqe-word-count {level=3}
Cho $P(l)$ là số các từ có độ dài $l$ trong ngôn ngữ của phép thế Thue-Morse.

1. Chứng minh rằng $P(l) \le 8l$ với mỗi $l \ge 1$.
2. Chứng minh rằng $P(2j) = P(j) + P(j + 1)$ và $P(2j + 1) = 2P(j + 1)$ với $j \ge 2$.
3. Tìm $P(l)$ với $l \le 8$.
:::

::: exercise exr:uqe-skew-k {level=3}
Cho $\alpha$ là số vô tỉ và $k \ne 0$ là một số nguyên. Chứng minh rằng độ đo Lebesgue là ergodic đối với $F(x, y) = (x + \alpha, y + kx)$ trên $\mathbb{T}^2$. Tìm mọi độ đo bất biến của $F$.
:::

::: exercise exr:uqe-minimal-torus {level=4 source=furstenberg1961}
Chứng minh @thm:uqe-minimal-torus. Cho $q_1 = 1000$ và $q_{i+1} = 1000^{i+1} q_i$, và cho $\alpha = \sum_{i \ge 1} \frac{1}{q_i}$. Cho $g_i : \mathbb{T} \to [0, 1]$ là hàm có chu kỳ $\frac{1}{q_i}$, là một hình lều có chiều cao $1$ trên $[0, \frac{100^{-i}}{q_i}]$ và bằng $0$ trên phần còn lại của $[0, \frac{1}{q_i}]$.

1. Chỉ ra rằng $G = \sum_i g_i$ hữu hạn hầu khắp nơi, và rằng $\sum_i (g_i \circ R_\alpha - g_i)$ hội tụ đều tới một hàm liên tục $c$.
2. Chỉ ra rằng $m$ không ergodic đối với $F(x, y) = (x + \alpha, y + c(x))$.
3. Giả sử $F$ không cực tiểu. Tìm một số nguyên $l \ge 1$ và một ánh xạ liên tục $h : \mathbb{T} \to \mathbb{T}$ với $h(x) = l \, G(x) \bmod 1$ hầu khắp nơi.
4. Chỉ ra rằng điều này không thể xảy ra.
:::

::: exercise exr:uqe-minimal-subshift {level=4 source=oxtoby1952}
Chứng minh @thm:uqe-minimal-subshift. Lấy $n_i = 2^{i+3}$ trong @eq:uqe-oxtoby, và cho $X$ là tập các dãy hai phía mà mỗi từ hữu hạn của chúng xuất hiện trong một $A_i$ hoặc $B_i$ nào đó.
:::

::: exercise exr:uqe-discrepancies {level=2 compute=true}
Tính độ lệch sao của $n^2\sqrt2$, $n^2\pi$ và $n^3\sqrt2$ modulo $1$ với $N = 10^2, 10^3, \dots, 10^6$. Khớp một đường thẳng cho $\log D_N^*$ theo $\log N$ và nêu ba hệ số góc. Làm thế nào để có đủ chữ số của $n^3\sqrt2 \bmod 1$?
:::

::: exercise exr:uqe-lean {level=2 lean=true}
Chứng minh trong Lean với Mathlib rằng một tổ hợp lồi của hai độ đo xác suất bất biến là một độ đo xác suất bất biến.
:::

## Cùng trao đổi

Một chương trình vẽ một biểu đồ tần suất bằng phẳng của $10^6$ điểm của một quỹ đạo. Một người bạn nói: “Vậy ánh xạ này là ergodic duy nhất.” Biểu đồ ấy ủng hộ điều gì? Tiếp theo bạn sẽ chứng minh điều gì?
