---
title: Bài tập
source: content/A17-matrix-analysis/06-spectral-perturbation/exercises.md
source_hash: "0228567a"
translator: agent
reviewed_by: ""
---

::: exercise exr:pert-matching-four {level=1}
Cho $N_4$ là ma trận cỡ $4 \times 4$ của Mục 6.1 và $E = e_4e_1^{\mathsf T}$. Đặt $A = N_4 + E$ và $B = N_4 - E$. Tìm các trị riêng của $A$ và của $B$, và chứng minh rằng $d(\Lambda(A), \Lambda(B)) = \sqrt{2 - \sqrt 2}$. So sánh số này với $\lVert A - B \rVert$.
:::

::: exercise exr:pert-bf-kappa {level=1}
Cho
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix} , \qquad X = \begin{pmatrix} 1 & 1/\sqrt 2 \\ 0 & 1/\sqrt 2 \end{pmatrix} . $$
Chỉ ra rằng các cột của $X$ là các vectơ riêng đơn vị của $A$, và chứng minh rằng $\kappa(X) = 1 + \sqrt 2$. Khi $\lVert E \rVert = 0.01$, @thm:pert-bauer-fike đặt các trị riêng của $A + E$ vào tập nào?
:::

::: exercise exr:pert-triangular-derivative {level=1}
Cho $A_0 = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix}$ và $E = e_2e_1^{\mathsf T}$. Tìm một vectơ riêng phải và một vectơ riêng trái của $A_0$ ứng với trị riêng $1$. Dùng @eq:pert-simple để tìm đạo hàm tại $t = 0$ của trị riêng của $A_0 + tE$ gần $1$. Kiểm tra kết quả bằng các trị riêng chính xác của $A_0 + tE$.
:::

::: exercise exr:pert-hw-not-normal {level=1}
Cho $t > 0$, $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 1 \\ t & 0 \end{pmatrix}$. Chứng minh rằng $\lVert A - B \rVert_F^2 = t^2$ và $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 = 2t$ với cả hai hoán vị $\pi$. Với những $t$ nào thì @eq:pert-hoffman-wielandt sai? Điều kiện nào của @thm:pert-hoffman-wielandt không được thỏa mãn?
:::

::: exercise exr:pert-residual {level=1}
Cho $A \in M_n$ là ma trận chuẩn tắc với các trị riêng $\lambda_1, \dots, \lambda_n$. Cho $\mu \in \mathbb{C}$, và cho $x$ là một vectơ đơn vị. Chứng minh rằng
$$ \min_j |\lambda_j - \mu| \le \lVert Ax - \mu x \rVert . $$
Vậy một phần dư $Ax - \mu x$ nhỏ cho thấy $\mu$ gần một trị riêng. Với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $x = (1, 1)^{\mathsf T}/\sqrt 2$ và $\mu = 1$, chỉ ra rằng cận có thể sai khi $A$ không chuẩn tắc.
:::

::: exercise exr:pert-rank-one {level=1}
Cho $u, v \in \mathbb{C}^n$ là các vectơ đơn vị với $|u^*v| = \cos\theta$ và $0 \le \theta \le \pi/2$, và cho $n \ge 2$. Chứng minh rằng các trị riêng của $uu^* - vv^*$ là $\sin\theta$, $-\sin\theta$ và $n - 2$ số 0. Dùng hạng, vết của $uu^* - vv^*$ và vết của bình phương của nó. So sánh kết quả với @eq:pert-angles.
:::

::: exercise exr:pert-exponent {level=2}
Cho $N$ là ma trận cỡ $n \times n$ của Mục 6.1, với $n \ge 2$, và cho $0 < \varepsilon \le 1$.

1. Chứng minh rằng $\lVert N \rVert = \lVert N + \varepsilon E \rVert = 1$ và $d(\Lambda(N), \Lambda(N + \varepsilon E)) = \varepsilon^{1/n}$.
2. Cho $p > 1/n$ và $C > 0$. Chứng minh rằng cận $d(\Lambda(A), \Lambda(B)) \le C\lVert A - B \rVert^p$ sai với một cặp $A, B \in M_n$ nào đó có $\lVert A \rVert, \lVert B \rVert \le 1$.
3. Chỉ ra rằng với $A = N$ và $B = N + \varepsilon E$, cận của @thm:pert-elsner nhỏ hơn $2$ lần khoảng cách thật sự từ mỗi trị riêng của $B$ đến các trị riêng của $A$.
:::

::: exercise exr:pert-no-continuous-choice {level=2}
Chứng minh rằng không có hàm liên tục $\mu$ nào trên đĩa $\{z \in \mathbb{C} : |z| \le 1\}$ với $\mu(z)^2 = z$ với mọi $z$. Giả sử $\mu$ tồn tại, và đặt $s(\theta) = \mu(e^{i\theta})e^{-i\theta/2}$ với $0 \le \theta \le 2\pi$. Chỉ ra rằng $s$ liên tục và chỉ nhận các giá trị $1$ và $-1$, và so sánh $s(0)$ với $s(2\pi)$. Suy ra rằng không có trị riêng nào của $\begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ là một hàm liên tục của $z$ trên đĩa.
:::

::: exercise exr:pert-hw-lidskii {level=2}
Cho $A, B \in H_n$. Chứng minh rằng
$$ \sum_{i = 1}^n \big(\lambda_i(A) - \lambda_i(B)\big)^2 \le \lVert A - B \rVert_F^2 . $$
Dùng định lý Lidskii (@thm:shor-lidskii) và @cor:majz-convex-interval với $\varphi(x) = x^2$. Vậy với các ma trận Hermite, cách ghép cặp theo thứ tự giảm dần thỏa mãn @eq:pert-hoffman-wielandt.
:::

::: exercise exr:pert-lean-simple-root {level=2 lean=true}
Chứng minh trong Lean, với Mathlib, rằng một nghiệm $a$ của một đa thức $p \ne 0$ trong $\mathbb{C}[X]$ có bội $1$ khi và chỉ khi $p'(a) \ne 0$. Sau đó giải thích bằng lời, không dùng Lean, vì sao điều này cho thấy $\frac{d}{dz}\det(zI - A) \ne 0$ tại một trị riêng đơn $z = \lambda_0$ của $A$.
:::

::: exercise exr:pert-sylvester-alternate {level=2}
Cho $A = \operatorname{diag}(0, 2)$, $B = \operatorname{diag}(1, 3)$ và
$$ Y = \begin{pmatrix} c & -s \\ s & c \end{pmatrix} , \qquad c^2 + s^2 = 1 . $$
Tìm nghiệm $X$ của $AX - XB = Y$ và ma trận $X^{\mathsf T}X$. Với $s^2 = 3/8$ và $c^2 = 5/8$, chứng minh rằng $\lVert X \rVert = \sqrt{3/2}$, trong khi $\lVert Y \rVert = 1$ và độ tách giữa hai phổ bằng $1$.
:::

::: exercise exr:pert-projection-derivative {level=2}
Cho $t \mapsto A(t)$, $t_0$, $\lambda_k$, $u_k$ và $x(t)$ như trong @prop:pert-hermitian-derivative. Đặt $P(t) = x(t)x(t)^*/(x(t)^*x(t))$. Ở đây $P'(t_0)$ là đạo hàm của $P$ tại $t_0$, không phải phép chiếu $I - P$ của Mục 6.7.

1. Chứng minh rằng $P(t)$ là phép chiếu của $A(t)$ ứng với trị riêng $\lambda_k(A(t))$, và rằng $t \mapsto P(t)$ thuộc lớp $C^1$ gần $t_0$.
2. Chứng minh rằng $P'(t_0) = x'(t_0)u_k^* + u_kx'(t_0)^*$ và $\lVert P'(t_0) \rVert = \lVert x'(t_0) \rVert$.
3. Cho $\delta$ là khoảng cách từ $\lambda_k$ đến các trị riêng khác của $A(t_0)$. Chứng minh rằng $\lVert P'(t_0) \rVert \le \lVert A'(t_0) \rVert/\delta$.
:::

::: exercise exr:pert-second-derivative {level=2}
Cho $A, H \in H_n$, và cho $\lambda_k$ là một trị riêng đơn của $A$ với các vectơ riêng trực chuẩn $u_1, \dots, u_n$ như trong @prop:pert-hermitian-derivative, áp dụng cho $A(t) = A + tH$ và $t_0 = 0$. Cho $\lambda(t) = \lambda_k(A + tH)$. Chứng minh rằng $\lambda(t) = \lambda_k + t\,u_k^*Hx(t)$ gần $0$, và suy ra rằng $\lambda$ có đạo hàm cấp hai tại $0$ với
$$ \lambda''(0) = 2\sum_{j \ne k} \frac{|u_j^*Hu_k|^2}{\lambda_k - \lambda_j} . $$
Với $k = 1$ và với $k = n$, dấu của $\lambda''(0)$ là gì?
:::

::: exercise exr:pert-different-ranks {level=2}
Cho $P$ và $Q$ là các phép chiếu trực giao trên $\mathbb{C}^n$ với $\operatorname{rank} P \ne \operatorname{rank} Q$. Chứng minh rằng $\lVert P - Q \rVert = 1$. Vậy trong @thm:pert-davis-kahan, một cận $\lVert P - Q \rVert < 1$ chỉ có thể xảy ra khi $P$ và $Q$ có cùng hạng.
:::

::: exercise exr:pert-residual-square {level=3}
Cho $A \in H_n$ có ít nhất hai trị riêng khác nhau, cho $x$ là một vectơ đơn vị, $\mu = x^*Ax$ và $r = Ax - \mu x$. Cho $\lambda$ là một trị riêng của $A$ gần $\mu$ nhất, và cho $\delta > 0$ là khoảng cách từ $\mu$ đến các trị riêng khác của $A$. Chứng minh rằng
$$ |\lambda - \mu| \le \frac{\lVert r \rVert^2}{\delta} . $$
Chỉ ra rằng dấu bằng xảy ra với $A = \operatorname{diag}(1, -1)$ và $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ với $0 < \varphi < \pi/4$.
:::

::: exercise exr:pert-tan-theta {level=3}
Cho $A \in H_n$ với $\lambda_1 > \lambda_2$, và cho $u_1$ là một vectơ riêng đơn vị ứng với $\lambda_1$. Cho $x$ là một vectơ đơn vị với $\mu = x^*Ax > \lambda_2$, và đặt $r = Ax - \mu x$. Cho $\theta \in [0, \pi/2]$ là góc với $\cos\theta = |u_1^*x|$. Chứng minh rằng $\cos\theta > 0$ và
$$ \tan\theta \le \frac{\lVert r \rVert}{\mu - \lambda_2} . $$
Chỉ ra rằng dấu bằng xảy ra với $A = \operatorname{diag}(1, 0)$ và $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ với $0 \le \varphi < \pi/2$.
:::

::: exercise exr:pert-matching-ordered {level=3}
Cho $a_1 \ge \dots \ge a_n$ và $b_1 \ge \dots \ge b_n$ là các số thực. Chứng minh rằng
$$ d(a, b) = \max_i |a_i - b_i| . $$
Lấy một cách ghép cặp tốt nhất $\pi$, và đổi chỗ hai giá trị của $\pi$ khi $i < j$ và $\pi(i) > \pi(j)$. Chỉ ra rằng cặp dài hơn trong hai cặp mới dài nhiều nhất bằng cặp dài hơn trong hai cặp cũ. Suy ra rằng bất đẳng thức thứ nhất của @eq:pert-hermitian-matching là một đẳng thức.
:::

::: exercise exr:pert-kernel {level=4}
Cho $A \in H_m$ và $B \in H_n$, và cho $|\alpha - \beta| \ge \delta > 0$ với mỗi trị riêng $\alpha$ của $A$ và mỗi trị riêng $\beta$ của $B$. Chứng minh rằng nghiệm của $AX - XB = Y$ thỏa mãn
$$ \delta \, \lVert X \rVert_\Phi \le \frac{12 \log 2}{\pi} \, \lVert Y \rVert_\Phi $$
với mỗi hàm cỡ đối xứng $\Phi$. Hằng số này xấp xỉ $2.648$. Hãy làm theo các bước sau.

1. Chỉ ra rằng chỉ cần chứng minh trường hợp $\delta = 1$.
2. Cho $D = \int_0^\infty \frac{\sin v}{v} \, dv$, tích phân này hội tụ theo @exr:tech-sin-over-x. Chứng minh rằng $\frac12 + \sum_{k=1}^n \cos kx = \frac{\sin((n + 1/2)x)}{2\sin(x/2)}$ với $0 < x \le \pi$. Đặt $h(x) = \frac{1}{2\sin(x/2)} - \frac1x$ và $h(0) = 0$. Dùng $y - y^3/6 \le \sin y \le y$ và $\sin y \ge 2y/\pi$ với $0 \le y \le \pi/2$ để chứng minh $0 \le h(x) \le \pi x/48$. Chứng minh rằng $\int_0^\pi g(x)\sin(\lambda x) \, dx \to 0$ khi $\lambda \to \infty$ với mỗi hàm liên tục $g$ trên $[0, \pi]$. Suy ra rằng $D = \pi/2$ và $\int_0^\infty \frac{\sin(av)}{v} \, dv = \frac\pi2\operatorname{sign}(a)$ với $a$ thực.
3. Cho $G(u) = \sum_{a \in F} c_a\cos(au)$ với một tập hữu hạn $F \subset \mathbb{R}$ và các số thực $c_a$, sao cho $|G(u)| \le Cu^4$, $|G'(u)| \le Cu^3$ và $|G''(u)| \le Cu^2$ với $0 < u \le 1$. Chứng minh bằng ba lần tích phân từng phần rằng $\int_0^\infty \frac{G(u)}{u^4} \, du = \frac{\pi}{12}\sum_{a \in F} c_a|a|^3$. Dùng $\sin^4 u = (3 - 4\cos 2u + \cos 4u)/8$ để suy ra rằng $\int_0^\infty \frac{\sin^4 u}{u^4} \, du = \frac\pi3$ và $\int_0^\infty \frac{\sin^4 u \, \cos(wu)}{u^4} \, du = 0$ với $|w| \ge 4$. Chứng minh thêm rằng $\int_0^\infty \frac{\sin^4 u}{u^3} \, du = \log 2$.
4. Cho $c = 3/(8\pi)$, $k(t) = c\big(\frac{\sin(t/4)}{t/4}\big)^4$ với $t \ne 0$ và $k(0) = c$. Chứng minh rằng $\int_{-\infty}^\infty k(t) \, dt = 1$ và $\int_{-\infty}^\infty k(t)\cos(st) \, dt = 0$ với $|s| \ge 1$.
5. Với $t \ge 0$, cho $T(t) = \int_t^\infty k(u) \, du$. Cho $f(t) = iT(t)$ với $t > 0$, $f(t) = -iT(-t)$ với $t < 0$ và $f(0) = 0$. Chứng minh rằng $\int_{-\infty}^\infty |f(t)| \, dt = \frac{12\log 2}{\pi}$ và $\int_{-\infty}^\infty f(t)e^{-ist} \, dt = \frac1s$ với $|s| \ge 1$.
6. Cho $A = \sum_i \alpha_ip_ip_i^*$ và $B = \sum_j \beta_jq_jq_j^*$ với các cơ sở trực chuẩn $p_1, \dots, p_m$ và $q_1, \dots, q_n$. Đặt $U(t) = \sum_i e^{-it\alpha_i}p_ip_i^*$, $V(t) = \sum_j e^{it\beta_j}q_jq_j^*$, và cho $X_R = \int_{-R}^R f(t)U(t)YV(t) \, dt$, lấy tích phân theo từng phần tử. Chứng minh rằng $X_R \to X$ khi $R \to \infty$. Sau đó chứng minh $\lVert X_R \rVert_\Phi \le \lVert Y \rVert_\Phi\int_{-R}^R |f(t)| \, dt$ bằng các tổng Riemann, và hoàn tất chứng minh.
:::

## Cùng trao đổi

- Với @fig:pert-opening, hãy giải thích cho một người bạn vì sao một máy tính có thể trả về các sai số lớn cho các trị riêng của $N$ nhưng không cho các trị riêng của $S$. Định lý nào của chương này áp dụng cho mỗi ma trận?
- Dọc theo mỗi đường thẳng qua đỉnh của nón trong @fig:pert-cone, các trị riêng là trơn, nhưng trên mặt phẳng không có trị riêng nào khả vi tại đỉnh. Làm sao cả hai điều đều đúng? Dùng @thm:pert-rellich và @ex:pert-cone.
- Dự án nhỏ: với `examples/A17/perturb`, lấy các ma trận ngẫu nhiên $A$ và các thay đổi ngẫu nhiên nhỏ $E$. So sánh độ dịch chuyển thật sự của các trị riêng với các cận của Bauer và Fike, của Hoffman và Wielandt và của Elsner. Tìm xem cận nào gần với thực tế nhất cho các ma trận chuẩn tắc và cho các ma trận tam giác.
