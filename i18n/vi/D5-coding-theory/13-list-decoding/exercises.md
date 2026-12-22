---
title: "Bài tập"
source: content/D5-coding-theory/13-list-decoding/exercises.md
source_hash: "f8bd03bc"
translator: agent
reviewed_by: ""
---

::: exercise exr:ldec-weight {level=1}
Cho $k = 4$. Tìm bậc có trọng số $(1, k - 1)$ của $x^3 y^2$. Những đơn thức nào có bậc có trọng số bằng 3?
:::

::: exercise exr:ldec-count-six {level=1}
Cho $k = 3$. Đếm các đơn thức có bậc có trọng số không quá 6, và so sánh với ước lượng trong @eq:ldec-count.
:::

::: exercise exr:ldec-johnson-sixteen {level=1}
Tính $n - \sqrt{n(k - 1)}$ cho $\operatorname{RS}_q[16, 2]$. Sau đó tính $J_{16}(15/16)$. Với $q = 16$, mỗi số này cho phép bán kính $e$ lớn nhất là bao nhiêu?
:::

::: exercise exr:ldec-count-lower {level=2}
Cho $k \ge 2$ và $D \ge 0$. Chứng minh rằng $N_k(D) \ge (m + 1)(D + 1) - (k - 1)m(m + 1)/2$ với mọi số nguyên $m \ge 0$. Với $m$ nào thì đẳng thức xảy ra?
:::

::: exercise exr:ldec-welch {level=2}
Cho $1 < k \le n$ và $t = \lfloor (n - k)/2 \rfloor$. Cho $\deg f < k$, và giả sử $f(\alpha_i) \ne y_i$ với nhiều nhất $t$ chỉ số $i$. Cho $(E, N)$ là một nghiệm của @eq:bwd-welch. Hãy suy ra $N = fE$ từ @prop:ldec-divides.
:::

::: exercise exr:ldec-product {level=2}
Cho $P, Q \in F[x, y]$ khác 0, có bội lần lượt là $r$ và $s$ tại $(a, b)$. Chứng minh rằng $PQ$ có bội $r + s$ tại đó.
:::

::: exercise exr:ldec-range-better {level=2}
Chứng minh rằng $J_q(\delta) \ge \delta/2 + \delta^2/(8\theta)$ với $0 \le \delta \le \theta$.
:::

::: exercise exr:ldec-tree {level=2}
Chạy @alg:ldec-roth-ruckenstein bằng tay với $k = 2$ trên $Q = (y - 1 - x)(y - 1 - 2x)(y - 3)$ trên $\mathbb{F}_5$. Có bao nhiêu lần gọi với mỗi $s$?
:::

::: exercise exr:ldec-unfold {level=2}
Một từ của một mã Reed-Solomon gấp với các tham số $n$, $k$ và $m$ có $e$ chữ cái sai trong $n/m$ chữ cái của nó. Chỉ ra cách @alg:ldec-gs tìm được thông điệp nếu $e/(n/m) < 1 - \sqrt{(k - 1)/n}$ và $k \ge 2$.
:::

::: exercise exr:ldec-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho $p \ne 0$ là một đa thức trên một trường, và cho $a$ là một nghiệm có bội ít nhất $r$. Chứng minh rằng $(x - a)^r$ là ước của $p$, bằng `Polynomial.le_rootMultiplicity_iff`. Mathlib gán cho đa thức 0 bội nghiệm 0. Khi đó chiều nào của phép tương đương sai với $p = 0$?
:::

::: exercise exr:ldec-mean {level=3}
Cho $c_1, \dots, c_M$ là các từ của $A^n$ có khoảng cách đôi một ít nhất $d$, với $1 \le d \le \theta n$. Cho $y \in A^n$, và cho $e$ là trung bình của $M$ khoảng cách $d(c_i, y)$. Chứng minh bất đẳng thức thứ nhất của @eq:ldec-johnson cho $e$ này, nếu $e < n J_q(d/n)$. Vì sao chứng minh này không cho cận $qdn$?
:::

::: exercise exr:ldec-random-linear {level=3}
Cho $0 < \rho < \theta$, $0 < \varepsilon < 1 - h_q(\rho)$, $k = \lfloor (1 - h_q(\rho) - \varepsilon)n \rfloor \ge 1$ và $s = \lceil 1/\varepsilon \rceil + 1$. Chọn một ma trận $G \in \mathbb{F}_q^{k \times n}$ ngẫu nhiên đều. Chứng minh rằng với xác suất ít nhất $1 - q^{-\varepsilon n}$, mọi quả cầu bán kính $\lfloor \rho n \rfloor$ chứa $mG$ với ít hơn $q^s$ thông điệp $m \in \mathbb{F}_q^k$.
:::

::: exercise exr:ldec-list-count {level=3}
Cho $k \ge 2$ và cho $t$ là một số nguyên dương với $t^2 > 2n(k - 1)$. Không dùng đa thức $Q$ nào, chứng minh rằng có nhiều nhất $2n/t$ đa thức bậc nhỏ hơn $k$ trùng với $y$ tại ít nhất $t$ vị trí.
:::

::: exercise exr:ldec-soft {level=3}
Cho $k \ge 2$. Giả sử với mỗi cặp $(\alpha_i, \beta)$, trong đó $\beta \in \mathbb{F}_q$, ta có một số nguyên $m_{i\beta} \ge 0$. Cho $Q \ne 0$ có bậc có trọng số không quá $D$ và có bội ít nhất $m_{i\beta}$ tại $(\alpha_i, \beta)$ với mọi $i$ và $\beta$.

1. Chứng minh rằng $y - f(x)$ là ước của $Q$ nếu $\deg f < k$ và $\sum_i m_{i, f(\alpha_i)} > D$.
2. Có bao nhiêu điều kiện tuyến tính? Những $m_{i\beta}$ nào cho @thm:ldec-multiplicity?
:::

::: exercise exr:ldec-compute {level=3 compute=true}
Với $(n, k) = (16, 2)$, $(32, 4)$, $(64, 4)$ và $(255, 32)$, chạy @alg:ldec-parameters với $r = 1, \dots, 400$. Với mỗi bán kính xuất hiện, hãy cho $r$ nhỏ nhất. So sánh với $n - \sqrt{n(k - 1)}$. Sau đó giải mã một từ ngẫu nhiên của $\operatorname{RS}_{16}[16, 2]$ có 11 lỗi (hạt giống 1), và in ra danh sách.
:::

::: exercise exr:ldec-paper {level=4 source=guruswamisudan1999}
Cho $T \subseteq \mathbb{F}_q^2$ là một tập gồm $N \ge 1$ điểm, trong đó nhiều điểm có thể có cùng tọa độ thứ nhất. Cho $k \ge 2$, và cho $t$ là một số nguyên dương với $t^2 > N(k - 1)$.

1. Cho $r$ và $D$ tường minh có hai tính chất. Thứ nhất, có một đa thức $Q \ne 0$ có bậc có trọng số không quá $D$ và có bội ít nhất $r$ tại mỗi điểm của $T$. Thứ hai, $y - f(x)$ là ước của mọi $Q$ như vậy nếu $\deg f < k$ và đồ thị của $f$ chứa ít nhất $t$ điểm của $T$.
2. Chứng minh rằng có ít hơn $Nt$ đa thức $f$ như vậy.
3. Tìm cách chọn tham số trong bài báo, và so sánh với cách chọn của bạn.
:::
