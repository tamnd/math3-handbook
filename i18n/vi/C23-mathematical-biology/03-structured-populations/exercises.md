---
title: Bài tập
source: content/C23-mathematical-biology/03-structured-populations/exercises.md
source_hash: "45393330"
translator: agent
reviewed_by: ""
---

::: exercise exr:popm-graph-matrix {level=1}
Lấy ma trận dự phóng
$$ A = \begin{pmatrix} 0 & 0 & 4 \\ 0.5 & 0.2 & 0 \\ 0 & 0.3 & 0.8 \end{pmatrix} . $$

1. Vẽ đồ thị vòng đời của nó và liệt kê các mũi tên.
2. Chỉ ra rằng $A$ bất khả quy và nguyên thủy.
3. Đặt $a_{13} = 0$. Ma trận mới có bất khả quy không?
:::

::: exercise exr:popm-leslie-r0 {level=1}
Lấy ma trận Leslie với $f = (0, 2, 3)$, $s_1 = 0.5$ và $s_2 = 0.4$.

1. Tìm $\ell$ và $R_0 = \sum_i \ell_i f_i$. $\lambda$ nằm ở phía nào của 1?
2. Viết @eq:popm-euler-lotka thành một phương trình bậc ba của $\lambda$, tìm $\lambda$ với bốn chữ số, và kiểm tra thứ tự của @thm:popm-r0.
3. Giữ $f_3 = 3$. Giá trị $f_2$ nào cho $\lambda = 1$?
:::

::: exercise exr:popm-primitive-test {level=1}
Cho mọi $s_i > 0$. Ma trận Leslie có nguyên thủy không với các độ mắn đẻ sau?

1. $f = (0, 1, 0, 2)$.
2. $f = (0, 0, 1, 0, 1)$.
3. $f = (0, 0, 0, 1, 0, 1)$.
4. Trong ý 1, chỉ ra rằng $-\lambda$ cũng là một trị riêng.
:::

::: exercise exr:popm-single-age {level=2}
Cho $L$ là một ma trận Leslie với mọi $s_i > 0$, $f_m > 0$ và $f_i = 0$ khi $i < m$, và đặt $R_0 = \ell_m f_m$.

1. Chỉ ra rằng $L^m = R_0 I$.
2. Chỉ ra rằng các trị riêng của $L$ là các số $\lambda \zeta$ với $\lambda = R_0^{1/m}$ và $\zeta^m = 1$.
3. Cho $m \ge 2$ và $n(0) = e_1$. Chỉ ra rằng $\lambda^{-t} n(t)$ không có giới hạn, và các trung bình của nó trên $t = 0, \dots, T - 1$ dần tới $w / m$. So sánh với @cor:popm-leslie-vectors.
:::

::: exercise exr:popm-stage-elasticities {level=2}
Cho $A \ge 0$ là một ma trận cỡ $2 \times 2$ với $a_{12} a_{21} > 0$, và cho $e_{ij}$ là các độ co giãn của $\lambda = \rho(A)$.

1. Chỉ ra rằng $e_{12} = e_{21}$. Dùng hàng thứ hai của $A w = \lambda w$ và cột thứ hai của $v^{\mathsf T} A = \lambda v^{\mathsf T}$.
2. Tìm bốn độ co giãn của ma trận Leslie với $f = (1, 2)$ và $s_1 = 1/2$.
:::

::: exercise exr:popm-constant-rates {level=2}
Cho $\ell(a) = e^{-\mu a}$ và $f(a) = \beta$ với $\beta, \mu > 0$. Cho $n_0 \ge 0$ khả tích, với $N_0 = \int_0^\infty n_0$.

1. Tìm $\psi$, khoảng $I$ của nó, nghiệm $r$ và $\kappa$.
2. Chỉ ra rằng $G(t) = \beta N_0 e^{-\mu t}$.
3. Chỉ ra rằng $B(t) = \beta N_0 e^{rt}$ là nghiệm của @eq:popm-lotka-renewal. Tại sao nó là nghiệm bị chặn địa phương duy nhất, và $c^*$ bằng bao nhiêu?
:::

::: exercise exr:popm-variance-loss {level=2}
Cho $\lambda$ là một biến ngẫu nhiên có giá trị trong $[a, b]$, trong đó $a > 0$, và đặt $m = \mathbb{E} \lambda$.

1. Chỉ ra rằng $\operatorname{Var} \lambda / (2 b^2) \le \ln m - \mathbb{E} \ln \lambda \le \operatorname{Var} \lambda / (2 a^2)$.
2. Kiểm tra các cận này cho @ex:popm-good-bad.
:::

::: exercise exr:popm-entropy-discrete {level=3}
Cho $A \ge 0$ bất khả quy, với $\lambda = \rho(A)$ và các vectơ Perron $w, v > 0$ với $\sum_i v_i w_i = 1$. Đặt $n(t + 1) = A n(t)$, $u_i(t) = \lambda^{-t} n_i(t) / w_i$ và $\mathcal{H}(t) = \sum_i v_i w_i H(u_i(t))$, trong đó $H$ lồi trên một khoảng $J$ chứa mọi $u_i(0)$.

1. Chỉ ra rằng $u_i(t + 1) = \sum_j \pi_{ij} u_j(t)$ với $\pi_{ij} = a_{ij} w_j / (\lambda w_i)$. Chỉ ra rằng mỗi hàng của $\pi$ có tổng bằng 1, và $\sum_i v_i w_i \pi_{ij} = v_j w_j$.
2. Chỉ ra rằng mọi $u_i(t) \in J$ và $\mathcal{H}(t + 1) \le \mathcal{H}(t)$.
3. Với con bọ @eq:popm-beetle và $H(x) = x^2$, chỉ ra rằng $\mathcal{H}$ là hằng số.
:::

::: exercise exr:popm-seed-bad-year {level=3}
Trong @eq:popm-seed-bank, cho $\sigma > 0$, và cho $Y = y > 0$ với xác suất $1 - p$ và $Y = 0$ với xác suất $p \in (0, 1)$.

1. Chỉ ra rằng $\Lambda(1) = -\infty$, và so sánh với phần 3 của @prop:popm-seed-bank.
2. Cho $(1 - p) y > \sigma$. Chỉ ra rằng $\Lambda$ lớn nhất tại $g^* = 1 - p - p \sigma / (y - \sigma)$, và $0 < g^* < 1$.
3. Cho $(1 - p) y \le \sigma$. Chỉ ra rằng $g = 0$ là tốt nhất.
4. Tìm $g^*$ và $\Lambda(g^*)$ với $p = 1/3$, $y = 3$ và $\sigma = 1$. Giới hạn của $g^*$ khi $\sigma \to 0$ là gì?
:::

::: exercise exr:popm-lean {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, rằng ma trận con bọ $L$ của @eq:popm-beetle, với các phần tử trong $\mathbb{Q}$, thỏa mãn $L^3 = 1$. Giải thích tại sao điều này cho $n(t + 3) = n(t)$ với mọi điểm xuất phát.
:::

## Cùng thảo luận

- Mô hình rùa của @sec:popm-sensitivity chỉ vào rùa non lớn chứ không chỉ vào trứng. Bạn còn muốn biết điều gì nữa trước khi chuyển tiền của một chương trình bảo vệ?
- Không có quần thể thật nào tăng theo một hệ số cố định trong một trăm năm. Bạn sẽ tin một ma trận Leslie lấy từ số liệu thực địa trong bao nhiêu năm?
- Trong @ex:popm-good-bad, trung bình tăng trong khi hầu hết mọi đường đi đều bị tuyệt chủng. Bạn sẽ đưa con số nào trong hai con số cho người quản lý một đàn cá, và tại sao?
