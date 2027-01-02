---
title: Lời giải
source: content/A17-matrix-analysis/06-spectral-perturbation/solutions.md
source_hash: "f2c6c690"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pert-opening
1. $N_2 + \varepsilon E = \begin{pmatrix} 0 & 1 \\ \varepsilon & 0 \end{pmatrix}$ có đa thức đặc trưng $x^2 - \varepsilon$. Vậy các trị riêng là $\pm\sqrt\varepsilon = \pm 10^{-5}$.
2. Đa thức đặc trưng là $x^{10} - 10^{-20}$, nên mỗi trị riêng có giá trị tuyệt đối $(10^{-20})^{1/10} = 10^{-2}$.
3. $Ne_1 = 0$ và $Ne_j = e_{j - 1}$ với $j \ge 2$. Vậy $N^*N = \operatorname{diag}(0, 1, \dots, 1)$ và $NN^* = \operatorname{diag}(1, \dots, 1, 0)$. Hai ma trận này khác nhau, nên $N$ không chuẩn tắc.
:::

::: answer chk:pert-continuity
1. Ghép $3$ với $2.9$ và ghép hai số 0 với $0.1$ và $-0.1$. Mọi cặp đều có độ dài $0.1$. Một cách ghép cặp ghép $3$ với $0.1$ hoặc với $-0.1$ có một cặp với độ dài ít nhất là $2.9$. Vậy $d(\alpha, \beta) = 0.1$.
2. Ở đây $a_2 = 0$, $a_1 = -2$ và $a_0 = 5$, nên $R = \max(1, 7) = 7$. Mỗi nghiệm thỏa mãn $|z| \le 7$.
3. $A - B = \operatorname{diag}(-1, 1)$, nên $\lVert A - B \rVert = 1$ theo @eq:pert-diagonal-norm. Các danh sách $(1, 2)$ và $(2, 1)$ là cách sắp xếp lại của nhau, nên $d(\Lambda(A), \Lambda(B)) = 0$.
:::

::: answer chk:pert-bauer-fike
1. Với $n = 1$ ta có $A = a$, $X = x \ne 0$ và $\kappa(X) = 1$. Trị riêng duy nhất của $A + E$ là $a + e$, và định lý nói rằng $|e| \le |e|$.
2. $A$ chuẩn tắc, nên mỗi trị riêng của $A + E$ nằm trong hợp của các đĩa $|z - 1| \le 0.1$ và $|z - 2| \le 0.1$.
3. $\lVert 2X \rVert = 2\lVert X \rVert$ và $\lVert (2X)^{-1} \rVert = \frac12\lVert X^{-1} \rVert$, nên $\kappa(2X) = \kappa(X)$. Ngoài ra $(2X)^{-1}E(2X) = X^{-1}EX$.
:::

::: answer chk:pert-hoffman-wielandt
1. $\lVert A - B \rVert_F^2 = |1 - i|^2 + |i - 1|^2 = 4$. Hoán vị $\pi$ tốt nhất đổi chỗ hai chỉ số, và nó cho tổng $0 \le 4$. Hoán vị đồng nhất cho $|1 - i|^2 + |i - 1|^2 = 4 \le 4$, với dấu bằng.
2. Phần tử $(i, j)$ của $W^*W = I$ là tích trong của cột $j$ và cột $i$. Với $i = j$ nó là bình phương độ dài của cột $i$, nên độ dài này bằng $1$. Với các hàng, dùng $WW^* = I$ theo cùng cách đó.
3. $W = \frac{1}{\sqrt 2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$.
:::

::: answer chk:pert-elsner
1. $\det M = 4 - 6 = -2$. Các cột có độ dài $\sqrt{10}$ và $\sqrt{20}$, nên cận là $\sqrt{200} = 10\sqrt 2 \approx 14.1$, và $|\det M| = 2$ nằm dưới cận này.
2. Mọi $\alpha_i$ đều bằng $0$ và $\lVert A \rVert = 0$. Vậy định lý nói rằng $|\mu| \le \lVert B \rVert^{1 - 1/n}\lVert B \rVert^{1/n} = \lVert B \rVert$. Đây là cùng một cận.
3. Theo Bước 1, mỗi trị riêng của $A(t)$ nằm trong một đĩa $D_i$ nào đó, nên nằm trong một tập $U_G$ nào đó. Theo Bước 2, hai tập khác nhau $U_G$ và $U_H$ không gặp nhau. Vậy trị riêng nằm trong đúng một tập $U_G$.
:::

::: answer chk:pert-sylvester
1. Viết $X = (x_1, x_2)^{\mathsf T}$. Phương trình nói rằng $3x_1 - x_1 = 1$ và $4x_2 - x_2 = 1$, nên $X = (1/2, 1/3)^{\mathsf T}$. Ở đây $\lVert A^{-1} \rVert = 1/3 = 1/(r + \delta)$ và $\lVert B \rVert = 1 = r$. Chuẩn toán tử của một cột là độ dài của nó, nên $\delta\lVert X \rVert = 2\sqrt{1/4 + 1/9} = \sqrt{13}/3 \approx 1.20$, và $\lVert Y \rVert = \sqrt 2 \approx 1.41$.
2. $X = I$ cho $AI - IA = 0$. Vậy hạt nhân của ánh xạ $X \mapsto AX - XA$ chứa $I \ne 0$, và ánh xạ này không phải là đơn ánh.
3. Lấy $[a, b] = [1, 2]$. Điều kiện $-1 \le 1 - \delta$ cho $\delta \le 2$, và $5 \ge 2 + \delta$ cho $\delta \le 3$. Vậy $\delta = 2$. Một khoảng $[a, b]$ lớn hơn cho một $\delta$ nhỏ hơn.
:::

::: answer chk:pert-davis-kahan
1. Các vectơ đơn vị là $(1, 1, 0)^{\mathsf T}/\sqrt 2$ và $e_1$, và $\cos\theta = 1/\sqrt 2$. Vậy $\theta = \pi/4$.
2. $P - Q = \operatorname{diag}(1, -1)$, nên $\lVert P - Q \rVert = 1$. Góc thỏa mãn $\cos\theta = |e_2^*e_1| = 0$, nên $\theta = \pi/2$ và $\sin\theta = 1$, như @eq:pert-angles nói.
3. $\lambda_1 = 3$, và các trị riêng khác là $1$ và $0$, nên $\delta = 2$. Khi đó $\lVert H \rVert = 0.1 < 1 = \delta/2$, và $\sin\theta \le 0.1/1.9 \approx 0.053$.
:::

::: answer chk:pert-derivatives
1. $\lambda_1 = 3$ là trị riêng đơn với $u_1 = e_1$. Theo @eq:pert-hermitian-value, đạo hàm là $e_1^*Ee_1 = 1$.
2. Đa thức đặc trưng là $z^2$, nên $0$ là một trị riêng kép và không phải là một trị riêng đơn. Bổ đề không áp dụng được.
3. Các hàm $\mu_1(s) = s$ và $\mu_2(s) = -s$ là các trị riêng và khả vi. Nhưng $\lambda_1(A(s, 0)) = \max(s, -s) = |s|$, và hàm này không khả vi tại $s = 0$.
:::

## Bài tập

::: solution exr:pert-matching-four
Theo @prop:jor-perturbation với $\varepsilon = 1$ và $\varepsilon = -1$, các đa thức đặc trưng là $x^4 - 1$ và $x^4 + 1$. Vậy $\Lambda(A) = (1, i, -1, -i)$, và $\Lambda(B)$ gồm các số $e^{i(2k + 1)\pi/4}$ với $k = 0, 1, 2, 3$. Với hai điểm trên đường tròn đơn vị, $|e^{i\varphi} - e^{i\psi}|^2 = 2 - 2\cos(\varphi - \psi)$. Mỗi hiệu của các góc giữa một điểm của $\Lambda(A)$ và một điểm của $\Lambda(B)$ là một bội lẻ của $\pi/4$, nên côsin của nó nhiều nhất là $\cos(\pi/4) = 1/\sqrt 2$. Vậy mỗi cặp có độ dài ít nhất là $\sqrt{2 - \sqrt 2}$, và $d(\Lambda(A), \Lambda(B)) \ge \sqrt{2 - \sqrt 2}$. Cách ghép cặp ghép $i^k$ với $e^{i\pi/4}i^k$ có mọi cặp với độ dài $\sqrt{2 - \sqrt 2}$. Vậy $d(\Lambda(A), \Lambda(B)) = \sqrt{2 - \sqrt 2} \approx 0.765$. Mặt khác, $A - B = 2E$ và $\lVert A - B \rVert = 2$.
:::

::: solution exr:pert-bf-kappa
$Ae_1 = e_1$, và $A(1, 1)^{\mathsf T} = (2, 2)^{\mathsf T}$. Vậy các cột $e_1$ và $(1, 1)^{\mathsf T}/\sqrt 2$ của $X$ là các vectơ riêng đơn vị ứng với $1$ và $2$. Tiếp theo
$$ X^{\mathsf T}X = \begin{pmatrix} 1 & 1/\sqrt 2 \\ 1/\sqrt 2 & 1 \end{pmatrix} , $$
với các trị riêng $1 \pm 1/\sqrt 2$. Đó là $\sigma_1^2$ và $\sigma_2^2$, và $\lVert X^{-1} \rVert = 1/\sigma_2$. Vậy
$$ \kappa(X) = \frac{\sigma_1}{\sigma_2} = \Big(\frac{1 + 1/\sqrt 2}{1 - 1/\sqrt 2}\Big)^{1/2} = \Big(\frac{\sqrt 2 + 1}{\sqrt 2 - 1}\Big)^{1/2} = \Big(\frac{(\sqrt 2 + 1)^2}{2 - 1}\Big)^{1/2} = 1 + \sqrt 2 . $$
Với $\lVert E \rVert = 0.01$, định lý đặt mỗi trị riêng của $A + E$ vào hợp của hai đĩa có tâm $1$ và $2$ và bán kính $0.01(1 + \sqrt 2) \approx 0.0241$.
:::

::: solution exr:pert-triangular-derivative
$A_0e_1 = e_1$, nên $x_0 = e_1$. Với $y = (y_1, y_2)^{\mathsf T}$ ta có $y^{\mathsf T}A_0 = (y_1, 2y_1 + 3y_2)$, và vectơ này bằng $y^{\mathsf T}$ khi $2y_1 + 2y_2 = 0$. Vậy $y_0 = (1, -1)^{\mathsf T}$ là một vectơ riêng trái, và $y_0^*x_0 = 1$. Theo @eq:pert-simple, đạo hàm là
$$ \frac{y_0^*Ex_0}{y_0^*x_0} = (y_0^*e_2)(e_1^{\mathsf T}e_1) = -1 . $$
Kiểm tra: $\det(\lambda I - A_0 - tE) = (\lambda - 1)(\lambda - 3) - 2t = \lambda^2 - 4\lambda + 3 - 2t$. Các nghiệm là $2 \pm \sqrt{1 + 2t}$, và nghiệm gần $1$ là $\lambda(t) = 2 - \sqrt{1 + 2t}$. Đạo hàm của nó là $-1/\sqrt{1 + 2t}$, và số này bằng $-1$ tại $t = 0$.
:::

::: solution exr:pert-hw-not-normal
$A - B = \begin{pmatrix} 0 & 0 \\ -t & 0 \end{pmatrix}$, nên $\lVert A - B \rVert_F^2 = t^2$. Các trị riêng của $A$ là $0$ và $0$. Đa thức đặc trưng của $B$ là $\lambda^2 - t$, nên các trị riêng của $B$ là $\sqrt t$ và $-\sqrt t$. Mỗi cách ghép cặp cho $|0 - \sqrt t|^2 + |0 + \sqrt t|^2 = 2t$. Bất đẳng thức $2t \le t^2$ sai khi và chỉ khi $0 < t < 2$. Định lý đòi hỏi hai ma trận chuẩn tắc, và $A$ không chuẩn tắc, vì $A^*A = \operatorname{diag}(0, 1)$ và $AA^* = \operatorname{diag}(1, 0)$.
:::

::: solution exr:pert-residual
Theo định lý phổ phức (@thm:spec-complex), $A = UDU^*$ với một ma trận unita $U$ và $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Đặt $y = U^*x$, đây là một vectơ đơn vị, và đặt $m = \min_j |\lambda_j - \mu|$. Khi đó
$$ \lVert Ax - \mu x \rVert^2 = \lVert U(D - \mu I)y \rVert^2 = \sum_j |\lambda_j - \mu|^2|y_j|^2 \ge m^2\sum_j |y_j|^2 = m^2 . $$
Với ma trận $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $x = (1, 1)^{\mathsf T}/\sqrt 2$ và $\mu = 1$ ta được $Ax - x = (0, -1)^{\mathsf T}/\sqrt 2$. Vectơ này có độ dài $1/\sqrt 2$, nhưng trị riêng duy nhất $0$ cách $\mu$ một khoảng $1$.
:::

::: solution exr:pert-rank-one
Cho $M = uu^* - vv^*$. Ma trận này là ma trận Hermite, và ảnh của nó nằm trong bao tuyến tính của $u$ và $v$, nên hạng của nó nhiều nhất là $2$. Một ma trận Hermite đồng dạng unita với ma trận đường chéo của các trị riêng của nó, nên nhiều nhất hai trị riêng của nó khác $0$. Gọi hai trị riêng chứa mọi trị riêng khác không là $\mu_1$ và $\mu_2$. Khi đó
$$ \mu_1 + \mu_2 = \operatorname{tr} M = u^*u - v^*v = 0 , $$
và, với $\operatorname{tr}(uu^*vv^*) = (v^*u)(u^*v) = |u^*v|^2$,
$$ \mu_1^2 + \mu_2^2 = \operatorname{tr} M^2 = 1 - 2|u^*v|^2 + 1 = 2\sin^2\theta . $$
Vậy $\mu_2 = -\mu_1$ và $\mu_1^2 = \sin^2\theta$. Các trị riêng là $\sin\theta$, $-\sin\theta$ và $n - 2$ số 0. Do đó $\lVert uu^* - vv^* \rVert = \sin\theta$, và đây là @eq:pert-angles với $P = uu^*$, $Q = vv^*$ và $k = 1$.
:::

::: solution exr:pert-exponent
1. Ma trận $N + \varepsilon E$ biến $e_1$ thành $\varepsilon e_n$ và biến $e_j$ thành $e_{j - 1}$ với $j \ge 2$. Vậy $\lVert (N + \varepsilon E)x \rVert^2 = \varepsilon^2|x_1|^2 + |x_2|^2 + \dots + |x_n|^2 \le \lVert x \rVert^2$, với dấu bằng khi $x = e_2$. Vậy $\lVert N + \varepsilon E \rVert = 1$, và $\varepsilon = 0$ cho $\lVert N \rVert = 1$. Mọi trị riêng của $N$ đều bằng $0$. Theo @prop:jor-perturbation, mọi trị riêng của $N + \varepsilon E$ có giá trị tuyệt đối $\varepsilon^{1/n}$. Vậy mọi cặp trong mọi cách ghép cặp có độ dài $\varepsilon^{1/n}$, và $d = \varepsilon^{1/n}$.
2. Giả sử cận đúng với mọi $A$ và $B$ như vậy. Với $A = N$ và $B = N + \varepsilon E$ nó cho $\varepsilon^{1/n} \le C\varepsilon^p$, tức là $\varepsilon^{1/n - p} \le C$ với $0 < \varepsilon \le 1$. Số mũ $1/n - p$ âm, nên $\varepsilon^{1/n - p} \to \infty$ khi $\varepsilon \to 0$. Đây là một mâu thuẫn.
3. Ở đây $\lVert A \rVert + \lVert B \rVert = 2$ và $\lVert A - B \rVert = \varepsilon$. Vậy cận của @thm:pert-elsner là $2^{1 - 1/n}\varepsilon^{1/n}$. Mỗi trị riêng $\mu$ của $B$ cách trị riêng $0$ của $A$ một khoảng $|\mu| = \varepsilon^{1/n}$. Tỉ số là $2^{1 - 1/n} < 2$.
:::

::: solution exr:pert-no-continuous-choice
Giả sử $\mu$ tồn tại. Hàm $s$ liên tục, vì nó là một tích của các hàm liên tục. Ngoài ra $s(\theta)^2 = \mu(e^{i\theta})^2e^{-i\theta} = e^{i\theta}e^{-i\theta} = 1$, nên $s(\theta) \in \{1, -1\}$. Do đó $s$ là một hàm thực liên tục. Nếu nó nhận cả hai giá trị, thì @thm:intermediate-value sẽ cho một $\theta$ với $s(\theta) = 0$, và điều này không thể xảy ra. Vậy $s$ là hằng số. Nhưng $s(2\pi) = \mu(1)e^{-i\pi} = -\mu(1) = -s(0)$, và $s(0) \ne 0$. Đây là một mâu thuẫn.

Đa thức đặc trưng của $\begin{pmatrix} 0 & z \\ 1 & 0 \end{pmatrix}$ là $\lambda^2 - z$. Vậy một trị riêng liên tục $\mu(z)$ trên đĩa sẽ thỏa mãn $\mu(z)^2 = z$, và không có hàm nào như vậy.
:::

::: solution exr:pert-hw-lidskii
Đặt $x = \lambda(A) - \lambda(B)$ và $y = \lambda(A - B)$. Theo @thm:shor-lidskii, $x \prec y$. Hàm $\varphi(t) = t^2$ lồi trên $\mathbb{R}$, vì $\varphi'' = 2 \ge 0$. Theo @cor:majz-convex-interval với $I = \mathbb{R}$,
$$ \sum_i \big(\lambda_i(A) - \lambda_i(B)\big)^2 \le \sum_j \lambda_j(A - B)^2 . $$
Ma trận $Z = A - B$ là ma trận Hermite, nên $\lVert Z \rVert_F^2 = \operatorname{tr} Z^*Z = \operatorname{tr} Z^2$, và các trị riêng của $Z^2$ là các số $\lambda_j(Z)^2$. Vậy vế phải bằng $\lVert A - B \rVert_F^2$. Vế trái là tổng trong @eq:pert-hoffman-wielandt ứng với cách ghép cặp $\lambda(A)$ với $\lambda(B)$ theo thứ tự giảm dần.
:::

::: solution exr:pert-lean-simple-root
Mathlib có `Polynomial.rootMultiplicity_pos`, định lý này nói rằng với $p \ne 0$, bội của $a$ dương khi và chỉ khi $a$ là một nghiệm. Nó cũng có `Polynomial.one_lt_rootMultiplicity_iff_isRoot`, định lý này nói rằng với $p \ne 0$, bội lớn hơn $1$ khi và chỉ khi $a$ là một nghiệm của $p$ và của $p'$. Phần còn lại là số học của các số tự nhiên, và `omega` làm phần này.

```lean
import Mathlib

open Polynomial

theorem pert_simple_root_iff (p : ℂ[X]) (a : ℂ) (hp : p ≠ 0) (ha : p.IsRoot a) :
    p.rootMultiplicity a = 1 ↔ (derivative p).eval a ≠ 0 := by
  have h0 : 0 < p.rootMultiplicity a := (rootMultiplicity_pos hp).2 ha
  have key := one_lt_rootMultiplicity_iff_isRoot (t := a) hp
  constructor
  · intro h1 hd
    have h2 : 1 < p.rootMultiplicity a := key.2 ⟨ha, hd⟩
    omega
  · intro hd
    by_contra h1
    have h2 : 1 < p.rootMultiplicity a := by omega
    exact hd (key.1 h2).2
```

Chứng minh này đã được kiểm tra bằng Lean 4 và Mathlib trên máy thử của chúng tôi.

Đa thức đặc trưng $\chi(z) = \det(zI - A)$ là đa thức monic, nên $\chi \ne 0$. Một trị riêng đơn $\lambda_0$ có bội đại số $1$, tức là nó là một nghiệm bội $1$ của $\chi$. Theo định lý trên, $\chi'(\lambda_0) \ne 0$. Vậy với ánh xạ $(A, z) \mapsto \det(zI - A)$, đạo hàm theo $z$ tại $(A_0, \lambda_0)$ là phép nhân với $\chi'(\lambda_0)$, và phép nhân này khả nghịch. Khi đó định lý hàm ẩn của N3 cho một chứng minh thứ hai rằng trị riêng $\lambda(A)$ là một hàm lớp $C^1$ gần $A_0$.
:::

::: solution exr:pert-sylvester-alternate
$Y^{\mathsf T}Y = I$, nên $Y$ là ma trận trực giao và $\lVert Y \rVert = 1$. Bốn hiệu $\alpha_i - \beta_j$ là $0 - 1 = -1$, $0 - 3 = -3$, $2 - 1 = 1$ và $2 - 3 = -1$, nên độ tách bằng $1$. Như trong chứng minh của @prop:pert-sylvester-frobenius với $U = V = I$, nghiệm có $x_{ij} = y_{ij}/(\alpha_i - \beta_j)$:
$$ X = \begin{pmatrix} -c & s/3 \\ s & -c \end{pmatrix} , \qquad X^{\mathsf T}X = \begin{pmatrix} 1 & -4cs/3 \\ -4cs/3 & c^2 + s^2/9 \end{pmatrix} . $$
Với $s^2 = 3/8$ và $c^2 = 5/8$, vết của $X^{\mathsf T}X$ là $1 + 5/8 + 1/24 = 5/3$. Định thức của nó là
$$ \frac58 + \frac{1}{24} - \frac{16}{9} \cdot \frac{15}{64} = \frac23 - \frac{5}{12} = \frac14 . $$
Vậy các trị riêng là các nghiệm của $\lambda^2 - \frac53\lambda + \frac14$, tức là $\frac32$ và $\frac16$. Ma trận $X$ là ma trận thực, nên $\lVert X \rVert^2$ là trị riêng lớn nhất của $X^{\mathsf T}X$, và $\lVert X \rVert = \sqrt{3/2} \approx 1.22$.
:::

::: solution exr:pert-projection-derivative
1. Với $t \in J_0$, trị riêng $\lambda_k(A(t))$ là trị riêng đơn. Không gian riêng của nó có số chiều $1$, vì một ma trận Hermite đồng dạng unita với ma trận đường chéo của các trị riêng của nó. Vectơ $x(t)$ nằm trong không gian riêng đó, và $x(t) \ne 0$ vì $u_k^*x(t) = 1$. Vậy không gian riêng là đường thẳng qua $x(t)$, và $x(t)x(t)^*/(x(t)^*x(t))$ là phép chiếu trực giao lên đường thẳng này. Ánh xạ $t \mapsto x(t)$ thuộc lớp $C^1$ và $x(t)^*x(t) > 0$, nên mỗi phần tử của $P(t)$ là một thương của các hàm lớp $C^1$ với mẫu số khác không.
2. Theo quy tắc tích,
$$ P' = \frac{x'x^* + x x'^*}{x^*x} - \frac{xx^* \, (x^*x)'}{(x^*x)^2} . $$
Tại $t_0$ ta có $x = u_k$ và $x^*x = 1$. Lấy đạo hàm $u_k^*x(t) = 1$: điều này cho $u_k^*x'(t_0) = 0$. Vậy $(x^*x)'(t_0) = x'(t_0)^*u_k + u_k^*x'(t_0) = 0$, và $P'(t_0) = wu_k^* + u_kw^*$ với $w = x'(t_0)$. Nếu $w = 0$, cả hai vế của khẳng định đều bằng $0$. Trường hợp còn lại, $M = wu_k^* + u_kw^*$ là ma trận Hermite có hạng nhiều nhất là $2$, với $\operatorname{tr} M = 2\operatorname{Re}(u_k^*w) = 0$ và
$$ \operatorname{tr} M^2 = (u_k^*w)^2 + \lVert w \rVert^2 + \lVert w \rVert^2 + (w^*u_k)^2 = 2\lVert w \rVert^2 . $$
Như trong @exr:pert-rank-one, các trị riêng của $M$ là $\pm\lVert w \rVert$ và các số 0. Vậy $\lVert P'(t_0) \rVert = \lVert w \rVert$.
3. Theo @eq:pert-hermitian-vector và vì $|\lambda_k - \lambda_j| \ge \delta$ với $j \ne k$,
$$ \lVert x'(t_0) \rVert^2 = \sum_{j \ne k} \frac{|u_j^*A'(t_0)u_k|^2}{(\lambda_k - \lambda_j)^2} \le \frac{1}{\delta^2}\sum_j |u_j^*A'(t_0)u_k|^2 = \frac{\lVert A'(t_0)u_k \rVert^2}{\delta^2} \le \frac{\lVert A'(t_0) \rVert^2}{\delta^2} . $$
Đẳng thức ở giữa đúng vì $u_1, \dots, u_n$ là một cơ sở trực chuẩn.
:::

::: solution exr:pert-second-derivative
Theo @prop:pert-hermitian-derivative, có một khoảng $J_0 \ni 0$ và một ánh xạ $x$ lớp $C^1$ trên $J_0$ với $(A + tH)x(t) = \lambda(t)x(t)$, $u_k^*x(t) = 1$ và $x(0) = u_k$. Nhân phương trình với $u_k^*$ ở bên trái. Vì $A$ là ma trận Hermite, $u_k^*A = (Au_k)^* = \lambda_ku_k^*$, nên
$$ \lambda_k \, u_k^*x(t) + t \, u_k^*Hx(t) = \lambda(t) \, u_k^*x(t) , \qquad \text{tức là,} \qquad \lambda(t) = \lambda_k + t\,g(t) , $$
với $g(t) = u_k^*Hx(t)$. Hàm $g$ thuộc lớp $C^1$, nên $\lambda'(t) = g(t) + tg'(t)$ trên $J_0$. Khi đó
$$ \frac{\lambda'(t) - \lambda'(0)}{t} = \frac{g(t) - g(0)}{t} + g'(t) \to 2g'(0) \qquad (t \to 0) , $$
vì $g'$ liên tục. Vậy $\lambda''(0) = 2u_k^*Hx'(0)$. Theo @eq:pert-hermitian-vector với $A'(0) = H$,
$$ \lambda''(0) = 2\sum_{j \ne k} \frac{(u_k^*Hu_j)(u_j^*Hu_k)}{\lambda_k - \lambda_j} = 2\sum_{j \ne k} \frac{|u_j^*Hu_k|^2}{\lambda_k - \lambda_j} , $$
vì $u_k^*Hu_j$ là số liên hợp phức của $u_j^*Hu_k$ khi $H$ là ma trận Hermite. Với $k = 1$, mọi mẫu số đều dương, nên $\lambda''(0) \ge 0$. Với $k = n$, chúng đều âm, nên $\lambda''(0) \le 0$.
:::

::: solution exr:pert-different-ranks
Một phép chiếu trực giao có chuẩn nhiều nhất là $1$, vì $\lVert Px \rVert^2 \le \lVert Px \rVert^2 + \lVert P'x \rVert^2 = \lVert x \rVert^2$. Vậy $\lVert Q'P \rVert \le 1$ và $\lVert P'Q \rVert \le 1$, và phần 1 của @prop:pert-angles cho $\lVert P - Q \rVert \le 1$. Vì $\lVert P - Q \rVert = \lVert Q - P \rVert$, ta có thể giả sử $p = \operatorname{rank} P > q = \operatorname{rank} Q$. Ảnh của $P$ có số chiều $p$, và ảnh của $Q'$ có số chiều $n - q$. Tổng các số chiều của chúng lớn hơn $n$, nên hai không gian con này có chung một vectơ đơn vị $x$. Khi đó $Q'Px = Q'x = x$, nên $\lVert Q'P \rVert \ge 1$. Theo phần 1 của @prop:pert-angles, $\lVert P - Q \rVert \ge 1$.
:::

::: solution exr:pert-residual-square
Cho $u_1, \dots, u_n$ là các vectơ riêng trực chuẩn với $Au_j = \lambda_ju_j$, và viết $x = \sum_j c_ju_j$ với $\sum_j |c_j|^2 = 1$. Khi đó $\mu = \sum_j |c_j|^2\lambda_j$ là số thực, nên
$$ \sum_j |c_j|^2(\lambda_j - \mu) = 0 , \qquad \lVert r \rVert^2 = \sum_j |c_j|^2(\lambda_j - \mu)^2 . $$
Cho $S$ là tập các chỉ số $j$ với $\lambda_j = \lambda$, $w = \sum_{j \in S} |c_j|^2$, $d = |\lambda - \mu|$ và $R = \sum_{j \notin S} |c_j|^2(\lambda_j - \mu)^2$. Vậy $\lVert r \rVert^2 = wd^2 + R$. Với $j \notin S$ ta có $|\lambda_j - \mu| \ge \delta$, và $d \le \delta$ vì $\lambda$ gần $\mu$ nhất. Điều này cho hai cận của $R$:
$$ R \ge \delta\sum_{j \notin S} |c_j|^2|\lambda_j - \mu| \ge \delta\Big|\sum_{j \notin S} |c_j|^2(\lambda_j - \mu)\Big| = \delta\,|w(\lambda - \mu)| = \delta wd , \qquad R \ge \delta^2(1 - w) . $$
Nếu $w(d + \delta) \ge \delta$, thì cận thứ nhất cho $\lVert r \rVert^2 \ge wd^2 + \delta wd = wd(d + \delta) \ge \delta d$. Nếu $w(d + \delta) < \delta$, thì cận thứ hai và $\delta^2 - d^2 \ge 0$ cho
$$ \lVert r \rVert^2 \ge wd^2 + \delta^2(1 - w) = \delta^2 - w(\delta - d)(\delta + d) \ge \delta^2 - \delta(\delta - d) = \delta d . $$
Trong cả hai trường hợp, $d \le \lVert r \rVert^2/\delta$.

Với $A = \operatorname{diag}(1, -1)$ và $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ ta được $\mu = \cos 2\varphi > 0$, nên $\lambda = 1$ và $d = 1 - \cos 2\varphi = 2\sin^2\varphi$. Ngoài ra $\delta = 1 + \cos 2\varphi = 2\cos^2\varphi$ và
$$ r = \big(\cos\varphi(1 - \cos 2\varphi), \, -\sin\varphi(1 + \cos 2\varphi)\big)^{\mathsf T} = (2\sin^2\varphi\cos\varphi, \, -2\sin\varphi\cos^2\varphi)^{\mathsf T} , $$
nên $\lVert r \rVert^2 = 4\sin^2\varphi\cos^2\varphi$ và $\lVert r \rVert^2/\delta = 2\sin^2\varphi = d$. Với $\varphi$ nhỏ, cận này có bậc $\varphi^2$, trong khi @exr:pert-residual chỉ cho $d \le \lVert r \rVert$, có bậc $\varphi$.
:::

::: solution exr:pert-tan-theta
Bổ sung $u_1$ thành một cơ sở trực chuẩn $u_1, \dots, u_n$ gồm các vectơ riêng với $Au_j = \lambda_ju_j$. Nhân $u_1$ với một số phức có môđun $1$, để $u_1^*x = \cos\theta$. Viết $c = \cos\theta$ và $s = \sin\theta$. Nếu $s = 0$, thì $c = 1$ và khẳng định đúng. Trường hợp còn lại, đặt $w = (x - cu_1)/s$. Khi đó $u_1^*w = 0$ và $\lVert w \rVert^2 = (1 - c^2)/s^2 = 1$, nên $x = cu_1 + sw$ với một vectơ đơn vị $w$ trong bao tuyến tính của $u_2, \dots, u_n$. Do đó $\omega = w^*Aw \le \lambda_2$, và $Aw$ trực giao với $u_1$. Các số hạng chéo triệt tiêu, nên
$$ \mu = c^2\lambda_1 + s^2\omega . $$
Nếu $c = 0$, thì $\mu = \omega \le \lambda_2$, và điều này sai. Vậy $c > 0$. Đặt $D = \lambda_1 - \omega > 0$. Khi đó $\lambda_1 - \mu = s^2D$ và $\mu - \omega = c^2D$. Tiếp theo, $r = c(\lambda_1 - \mu)u_1 + s(A - \mu I)w$, và hai số hạng này trực giao với nhau. Theo bất đẳng thức Cauchy-Schwarz, $\lVert (A - \mu I)w \rVert \ge |w^*(A - \mu I)w| = |\omega - \mu| = c^2D$. Vậy
$$ \lVert r \rVert^2 \ge c^2s^4D^2 + s^2c^4D^2 = c^2s^2D^2 . $$
Cuối cùng $D = (\mu - \omega)/c^2 \ge (\mu - \lambda_2)/c^2$, nên $\lVert r \rVert \ge csD \ge (s/c)(\mu - \lambda_2)$. Đây là khẳng định cần chứng minh.

Với $A = \operatorname{diag}(1, 0)$ và $x = (\cos\varphi, \sin\varphi)^{\mathsf T}$ ta có $\theta = \varphi$, $\mu = \cos^2\varphi > 0 = \lambda_2$, và $r = (\cos\varphi\sin^2\varphi, -\sin\varphi\cos^2\varphi)^{\mathsf T}$. Vậy $\lVert r \rVert = \sin\varphi\cos\varphi$, và $\lVert r \rVert/(\mu - \lambda_2) = \tan\varphi$.
:::

::: solution exr:pert-matching-ordered
Hoán vị đồng nhất cho $d(a, b) \le \max_i |a_i - b_i|$. Với bất đẳng thức kia, cho $\pi$ là một cách ghép cặp tốt nhất. Nếu $\pi$ không phải là hoán vị đồng nhất, thì có một $i$ với $\pi(i) > \pi(i + 1)$. Đặt $j = i + 1$, $q = \pi(i)$ và $p = \pi(j)$. Vậy $a_i \ge a_j$ và $b_p \ge b_q$. Các cặp cũ là $(a_i, b_q)$ và $(a_j, b_p)$, và cho $m$ là độ dài lớn hơn trong hai độ dài của chúng. Các cặp mới là $(a_i, b_p)$ và $(a_j, b_q)$.

- Nếu $a_i \ge b_p$, thì $0 \le a_i - b_p \le a_i - b_q \le m$. Nếu $a_i < b_p$, thì $0 < b_p - a_i \le b_p - a_j \le m$.
- Nếu $a_j \ge b_q$, thì $0 \le a_j - b_q \le a_i - b_q \le m$. Nếu $a_j < b_q$, thì $0 < b_q - a_j \le b_p - a_j \le m$.

Vậy phép đổi chỗ cho một cách ghép cặp cũng là một cách ghép cặp tốt nhất. Phép đổi chỗ hai phần tử kề nhau với $\pi(i) > \pi(i + 1)$ làm giảm $1$ đơn vị số các cặp $k < l$ với $\pi(k) > \pi(l)$. Sau hữu hạn lần đổi chỗ, ta đến hoán vị đồng nhất, vậy nó là một cách ghép cặp tốt nhất. Do đó $d(a, b) = \max_i |a_i - b_i|$. Với $A$ và $B$ là các ma trận Hermite, các danh sách $\lambda(A)$ và $\lambda(B)$ là thực và giảm dần, nên $d(\Lambda(A), \Lambda(B)) = \max_k |\lambda_k(A) - \lambda_k(B)|$.
:::

::: solution exr:pert-kernel
Theo @prop:pert-sylvester-frobenius, nghiệm $X$ tồn tại và duy nhất. Đặt $C_0 = 12\log 2/\pi$.

1. Cho $\delta \ne 1$. Các trị riêng của $A/\delta$ và $B/\delta$ có độ tách ít nhất là $1$, và $X$ là nghiệm của $(A/\delta)X - X(B/\delta) = Y/\delta$. Trường hợp $\delta = 1$ cho $\lVert X \rVert_\Phi \le C_0\lVert Y/\delta \rVert_\Phi = C_0\lVert Y \rVert_\Phi/\delta$.

2. Công thức $2\sin(x/2)\cos kx = \sin((k + \frac12)x) - \sin((k - \frac12)x)$ cho một tổng thu gọn:
$$ 2\sin(x/2)\Big(\frac12 + \sum_{k=1}^n \cos kx\Big) = \sin(x/2) + \sin((n + \tfrac12)x) - \sin(x/2) = \sin((n + \tfrac12)x) . $$
Chia cho $2\sin(x/2) > 0$. Vì $\int_0^\pi \cos kx \, dx = 0$ với $k \ge 1$, lấy tích phân trên $(0, \pi]$ ta được
$$ \frac\pi2 = \int_0^\pi \frac{\sin((n + \frac12)x)}{2\sin(x/2)} \, dx = \int_0^\pi \frac{\sin((n + \frac12)x)}{x} \, dx + \int_0^\pi h(x)\sin((n + \tfrac12)x) \, dx . $$
Ta có $h(x) = \frac{x - 2\sin(x/2)}{2x\sin(x/2)}$. Từ $\sin y \le y$ ta được $h \ge 0$. Từ $\sin y \ge y - y^3/6$ ta được $x - 2\sin(x/2) \le x^3/24$, và $\sin(x/2) \ge x/\pi$. Vậy $0 \le h(x) \le \frac{x^3/24}{2x^2/\pi} = \frac{\pi x}{48}$, và $h$ liên tục trên $[0, \pi]$. Hai bất đẳng thức cho $\sin$ có được khi ta lấy tích phân $\cos y \le 1$ một lần, rồi thêm hai lần nữa. Cận $\sin y \ge 2y/\pi$ đúng vì $\sin$ lõm trên $[0, \pi/2]$, nên đồ thị của nó nằm trên dây cung.

Bây giờ cho $g$ liên tục trên $[0, \pi]$, $M = \max|g|$ và $\varepsilon > 0$. Hàm $g$ liên tục đều, nên có một $N$ với $|g(x) - g(y)| < \varepsilon$ khi $|x - y| \le \pi/N$. Cho $x_l = l\pi/N$. Trên $[x_{l-1}, x_l]$, viết $g = g(x_{l-1}) + (g - g(x_{l-1}))$, và dùng $|\int_{x_{l-1}}^{x_l} \sin(\lambda x) \, dx| = |\cos(\lambda x_{l-1}) - \cos(\lambda x_l)|/\lambda \le 2/\lambda$. Điều này cho
$$ \Big|\int_0^\pi g(x)\sin(\lambda x) \, dx\Big| \le \frac{2NM}{\lambda} + \pi\varepsilon , $$
và số này nhỏ hơn $(1 + \pi)\varepsilon$ khi $\lambda > 2NM/\varepsilon$. Áp dụng điều này cho $g = h$. Phép đổi biến $v = (n + \frac12)x$ cho $\int_0^\pi \frac{\sin((n + 1/2)x)}{x} \, dx = \int_0^{(n + 1/2)\pi} \frac{\sin v}{v} \, dv \to D$. Vậy $\pi/2 = D$. Với $a > 0$, phép đổi biến $v' = av$ cho $\int_0^b \frac{\sin(av)}{v} \, dv = \int_0^{ab} \frac{\sin v'}{v'} \, dv' \to \frac\pi2$. Hàm dưới dấu tích phân lẻ theo $a$, và nó bằng $0$ khi $a = 0$.

3. Với $0 < \varepsilon < b$, ba lần tích phân từng phần cho
$$ \int_\varepsilon^b \frac{G}{u^4} \, du = \Big[-\frac{G}{3u^3} - \frac{G'}{6u^2} - \frac{G''}{6u}\Big]_\varepsilon^b + \frac16\int_\varepsilon^b \frac{G'''(u)}{u} \, du . $$
Tại $u = \varepsilon$, mỗi số hạng trong ngoặc có giá trị tuyệt đối nhiều nhất là $C\varepsilon$. Tại $u = b$, các hàm $G$, $G'$ và $G''$ bị chặn, nên các số hạng dần đến $0$ khi $b \to \infty$. Tiếp theo $G''' = \sum_a c_aa^3\sin(au)$, nên theo bước 2, tích phân cuối dần đến $\frac\pi2\sum_a c_aa^3\operatorname{sign}(a) = \frac\pi2\sum_a c_a|a|^3$. Điều này cho công thức với thừa số $\frac16 \cdot \frac\pi2 = \frac{\pi}{12}$.

Với $G = \sin^4 u$ ta có $|G| \le u^4$, $G' = 4\sin^3u\cos u$ và $G'' = 12\sin^2u\cos^2u - 4\sin^4u$, nên các cận đúng với $C = 16$. Các hệ số là $c_0 = 3/8$, $c_2 = -1/2$ và $c_4 = 1/8$, và $\sum_a c_a|a|^3 = -4 + 8 = 4$. Vậy tích phân bằng $4\pi/12 = \pi/3$. Với $G = \sin^4u\cos(wu)$, mỗi số hạng của $G'$ có một thừa số $\sin^3u$, và mỗi số hạng của $G''$ có một thừa số $\sin^2u$. Vậy các cận đúng. Vì $\cos$ là hàm chẵn, ta có thể giả sử $w \ge 4$. Các công thức biến tích thành tổng cho
$$ \begin{aligned} \sin^4u\cos(wu) &= \frac18\Big(3\cos wu - 2\cos(w + 2)u - 2\cos(w - 2)u \\ &\qquad\quad + \frac12\cos(w + 4)u + \frac12\cos(w - 4)u\Big) . \end{aligned} $$
Cả năm tần số đều $\ge 0$, và với $(w + 2)^3 + (w - 2)^3 = 2w^3 + 24w$ và $(w + 4)^3 + (w - 4)^3 = 2w^3 + 96w$,
$$ \sum_a c_a|a|^3 = \frac18\big(3w^3 - 2(2w^3 + 24w) + w^3 + 48w\big) = 0 . $$
Với tích phân cuối, lại cho $G = \sin^4u$. Hai lần tích phân từng phần cho
$$ \int_\varepsilon^b \frac{G}{u^3} \, du = \Big[-\frac{G}{2u^2} - \frac{G'}{2u}\Big]_\varepsilon^b + \frac12\int_\varepsilon^b \frac{G''(u)}{u} \, du , $$
và biểu thức trong ngoặc dần đến $0$ như trước. Từ công thức của $\sin^4u$ ta được $G'' = 2\cos 2u - 2\cos 4u$. Các phép đổi biến $v = 2u$ và $v = 4u$ cho
$$ \int_\varepsilon^b \frac{\cos 2u - \cos 4u}{u} \, du = \int_{2\varepsilon}^{4\varepsilon} \frac{\cos v}{v} \, dv - \int_{2b}^{4b} \frac{\cos v}{v} \, dv . $$
Tích phân cuối dần đến $0$ khi $b \to \infty$, vì $\int_1^\infty \frac{\cos v}{v} \, dv$ hội tụ theo phương pháp của @exr:tech-sin-over-x. Tích phân thứ nhất bằng $\log 2 + \int_{2\varepsilon}^{4\varepsilon} \frac{\cos v - 1}{v} \, dv$, và $|\cos v - 1| \le v^2/2$ làm cho số hạng cuối nhiều nhất là $4\varepsilon^2$. Vậy $\int_0^\infty \frac{\sin^4u}{u^3} \, du = \frac12 \cdot 2\log 2 = \log 2$.

4. Hàm $k$ chẵn, liên tục và $\ge 0$, và $k(t) \le 256c/t^4$. Phép đổi biến $t = 4u$ và bước 3 cho
$$ \int_{-\infty}^\infty k(t) \, dt = 8c\int_0^\infty \frac{\sin^4u}{u^4} \, du = \frac{8c\pi}{3} = 1 $$
và
$$ \int_{-\infty}^\infty k(t)\cos(st) \, dt = 8c\int_0^\infty \frac{\sin^4u\cos(4su)}{u^4} \, du = 0 $$
khi $|4s| \ge 4$, tức là khi $|s| \ge 1$.

5. $T$ liên tục và giảm, $T' = -k$, $T(0) = \frac12$ vì $k$ chẵn, và $0 \le T(t) \le 256c/(3t^3)$ với $t > 0$. Tích phân từng phần cho $\int_0^R T(t) \, dt = RT(R) + \int_0^R tk(t) \, dt$, và $RT(R) \to 0$. Với $t = 4u$ và bước 3,
$$ \int_0^\infty T(t) \, dt = \int_0^\infty tk(t) \, dt = 16c\int_0^\infty \frac{\sin^4u}{u^3} \, du = 16c\log 2 . $$
Hàm $|f|$ chẵn, nên $\int_{-\infty}^\infty |f| = 32c\log 2 = \frac{12\log 2}{\pi}$. Hàm $f$ lẻ, nên $f(t)\cos(st)$ lẻ và $f(t)\sin(st)$ chẵn. Với $s \ne 0$,
$$ \int_{-R}^R f(t)e^{-ist} \, dt = -2i\int_0^R iT(t)\sin(st) \, dt = 2\Big[-\frac{T(t)\cos(st)}{s}\Big]_0^R - \frac2s\int_0^R k(t)\cos(st) \, dt . $$
Khi $R \to \infty$, biểu thức trong ngoặc dần đến $T(0)/s = \frac{1}{2s}$, và với $|s| \ge 1$, tích phân cuối dần đến $\frac12\int_{-\infty}^\infty k(t)\cos(st) \, dt = 0$. Hàm $f$ khả tích, nên $\int_{-\infty}^\infty f(t)e^{-ist} \, dt = \frac1s$.

6. Vì $p_i^*U(t) = e^{-it\alpha_i}p_i^*$ và $V(t)q_j = e^{it\beta_j}q_j$,
$$ p_i^*X_Rq_j = \int_{-R}^R f(t)e^{-it(\alpha_i - \beta_j)} \, dt \cdot p_i^*Yq_j \to \frac{p_i^*Yq_j}{\alpha_i - \beta_j} $$
theo bước 5 với $s = \alpha_i - \beta_j$, $|s| \ge 1$. Mặt khác $p_i^*A = \alpha_ip_i^*$ và $Bq_j = \beta_jq_j$, nên $(\alpha_i - \beta_j)p_i^*Xq_j = p_i^*Yq_j$. Do đó $p_i^*X_Rq_j \to p_i^*Xq_j$ với mọi $i$ và $j$. Vì $X_R = \sum_{i, j} (p_i^*X_Rq_j)\,p_iq_j^*$, ta được $X_R \to X$ theo từng phần tử.

Các phần tử của $f(t)U(t)YV(t)$ bị chặn và liên tục, trừ tại $t = 0$, nên chúng khả tích Riemann trên $[-R, R]$. Chia $[-R, R]$ thành $N$ phần bằng nhau có độ dài $\Delta = 2R/N$, chọn các điểm $t_l$ trong các phần đó, và đặt $S_N = \sum_l f(t_l)U(t_l)YV(t_l)\Delta$. Khi đó $S_N \to X_R$ theo từng phần tử khi $N \to \infty$. Các ma trận $U(t_l)$ và $V(t_l)$ là ma trận unita, nên $U(t_l)YV(t_l)$ có cùng các giá trị kỳ dị với $Y$. Bất đẳng thức tam giác cho
$$ \lVert S_N \rVert_\Phi \le \sum_l |f(t_l)|\Delta \, \lVert Y \rVert_\Phi \to \lVert Y \rVert_\Phi\int_{-R}^R |f(t)| \, dt . $$
Hàm $\lVert \cdot \rVert_\Phi$ là một chuẩn trên $\mathbb{C}^{m \times n}$. Theo @prop:nsp-norms-equivalent, nó liên tục đối với sự hội tụ theo từng phần tử. Vậy $\lVert X_R \rVert_\Phi \le C_0\lVert Y \rVert_\Phi$, và khi $R \to \infty$, cùng tính liên tục đó cho $\lVert X \rVert_\Phi \le C_0\lVert Y \rVert_\Phi$. Cùng với bước 1, điều này chứng minh khẳng định.

Hằng số $C_0 \approx 2.648$ lớn hơn $\pi/2$. Bài tập này chứng minh cận của nó với mọi chuẩn bất biến unita, trong khi @thm:pert-sylvester-pi-half ở đây chỉ được phát biểu cho chuẩn toán tử.
:::
