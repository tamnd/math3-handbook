---
title: Lời giải
source: content/A17-matrix-analysis/04-schur-horn/solutions.md
source_hash: "635765fb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shor-opening
1. Vết là $6$ và định thức là $5$. Với đường chéo $(4, 2)$, ta cần $8 - s^2 = 5$, nên $\begin{pmatrix} 4 & \sqrt 3 \\ \sqrt 3 & 2 \end{pmatrix}$ thỏa mãn. Đường chéo $(6, 0)$ sẽ cần $0 - s^2 = 5$, điều này không thể xảy ra. Ngoài ra $6 > 5 = \lambda_1$.
2. $A^* = A$ cho $a_{ii} = \overline{a_{ii}}$.
3. Liên hợp là $\begin{pmatrix} -t & s \\ s & t \end{pmatrix}$, với đường chéo $(-t, t)$.
:::

::: answer chk:shor-schur
1. Tổng toàn bộ bằng $4$ trong cả ba trường hợp. Với $(5/2, 1, 1/2)$, các tổng riêng là $5/2 \le 3$ và $7/2 \le 4$, nên câu trả lời là có. Với $(5/2, 3/2, 0)$, chúng là $5/2 \le 3$ và $4 \le 4$, nên câu trả lời là có. Với $(7/2, 1/2, 0)$, ta có $7/2 > 3$, nên câu trả lời là không.
2. Mỗi phần tử của $U$ có giá trị tuyệt đối $1/\sqrt 2$, nên cả bốn phần tử của $(|u_{ij}|^2)$ đều bằng $1/2$.
3. $(|a_{11}|, |a_{22}|) = (1, 1)$. Khi đó $1 \le \sqrt 2 + 1$ và $2 \le 2\sqrt 2$. Các tổng toàn bộ khác nhau, nên thứ tự là yếu chứ không phải đầy đủ.
:::

::: answer chk:shor-horn
1. Ở đây $x = (3, 2, 1)$ và $y = (4, 2, 0)$. Bước có $j = 1$, $k = 3$ và $\delta = \min(4 - 3, 1 - 0) = 1$, và nó cho $x$ ngay lập tức. Vậy một phép quay là đủ: $R_{13}(\theta)$ với $4\cos^2 \theta = 3$, tức là $\theta = \pi/6$. Nó cho $\begin{pmatrix} 3 & 0 & \sqrt 3 \\ 0 & 2 & 0 \\ \sqrt 3 & 0 & 1 \end{pmatrix}$.
2. Phần tử đó là $\sum_i r_{ji}\lambda_ir_{ki}$. Chỉ $i = j$ và $i = k$ đóng góp, với $\cos\theta \, \lambda_j \sin\theta$ và $(-\sin\theta)\lambda_k\cos\theta$.
3. Danh sách $(1, 1/2, 1/2, 0)$ có các phần tử trong $[0, 1]$ và tổng bằng $2$, nên câu trả lời là có. Danh sách $(1, 1, 1/2, -1/2)$ có một phần tử âm, nên câu trả lời là không.
:::

::: answer chk:shor-pinching
1. $\mathcal{C}(A) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 4 & 5 \\ 0 & 5 & 6 \end{pmatrix}$ và $W = \operatorname{diag}(1, -1, -1)$.
2. Với $\omega = e^{2\pi i/3}$, các số hạng là $1$, $\omega$ và $\omega^2$. Tổng của chúng là $(\omega^3 - 1)/(\omega - 1) = 0$.
3. $\operatorname{diag}(2, 1, 0) = \frac23 \operatorname{diag}(3, 0, 0) + \frac13 P\operatorname{diag}(3, 0, 0)P^T$, trong đó $P$ là ma trận hoán vị đổi chỗ $e_1$ và $e_2$.
:::

::: answer chk:shor-trace
1. $A^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ và $A^3 = \begin{pmatrix} 14 & 13 \\ 13 & 14 \end{pmatrix}$, với vết $28 = 3^3 + 1^3$. Hàm $t^3$ lồi trên $I = [0, \infty)$, và $A \in H_2(I)$. Phần 1 nói rằng $2^3 + 2^3 = 16 \le 28$.
2. Phần 2 của định lý với $I = (0, \infty)$.
3. Các trị riêng là $(2 \pm \sqrt 2)/4$, xấp xỉ $0.854$ và $0.146$, nên $S(A) \approx 0.42$. Đường chéo là $(3/4, 1/4)$, và cận là $-\frac34\log\frac34 - \frac14\log\frac14 \approx 0.56$.
:::

::: answer chk:shor-lidskii
1. $\lambda(A) - \lambda(B) = (3, 1) - (2, 0) = (1, 1)$, và $A - B = \begin{pmatrix} 2 & -1 \\ -1 & 0 \end{pmatrix}$ có các trị riêng $1 \pm \sqrt 2$. Với $k = 1$: $1 \le 1 + \sqrt 2$. Với $k = 2$: $2 = 2$.
2. $C = \operatorname{diag}(2, 0)$ và $c = \lambda_1(C) = 2$. Sau phép dịch, $A' = \operatorname{diag}(0, -2)$ và $C' = A' - B = \operatorname{diag}(0, -2)$, nên $C'_+ = 0$ và $D = 0$. Bất đẳng thức với $J = \{1\}$ là $0 \le 0$, và với $J = \{2\}$ là $-2 \le 0$.
3. Khoảng $[\max(4 + 1, 0 + 3), 4 + 3] = [5, 7]$.
:::

::: answer chk:shor-missing
1. Tổng toàn bộ là $2$, và $\max(2 - 1, 0 + 1) = 1 \le \gamma_1 \le 3$. Vậy $\gamma = (t, 2 - t)$ với $1 \le t \le 3$. Trong chứng minh, $B(\theta) = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$, và $g(\theta) = 1 + \sqrt{2 + 2\cos 2\theta} = 1 + 2\cos\theta$. Vậy $g(\theta) = 2$ tại $\theta = \pi/3$.
2. Các tổng riêng của $(1, 1, 1, 1)$ là $1, 2, 3, 4$, và các tổng riêng của $\alpha$ là $3, 4, 4, 4$. Danh sách $(3, 1, 2, 2)$ sau khi sắp là $(3, 2, 2, 1)$, với các tổng riêng $3, 5, 7, 8$, và các tổng riêng của $\gamma$ là $3, 6, 7, 8$.
3. Việc đổi chỗ $A$ và $B$ đổi chỗ $\alpha$ và $\beta$ và giữ nguyên $\gamma$. Vậy $\gamma - \alpha \prec \beta$ trở thành $\gamma - \beta \prec \alpha$.
:::

## Bài tập

::: solution exr:shor-three-three-zero
Có. Các tổng riêng $3, 6, 6$ nhiều nhất bằng $4, 6, 6$, nên $(3, 3, 0) \prec (4, 2, 0)$. Phương pháp này dùng một bước với $j = 1$, $k = 2$ và $\delta = 1$. Phép quay $R_{12}(\theta)$ với $4\cos^2\theta + 2\sin^2\theta = 3$ có $\theta = \pi/4$, và phần tử $(1, 2)$ trở thành $(4 - 2)\sin\theta\cos\theta = 1$. Vậy
$$ \begin{pmatrix} 3 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 0 \end{pmatrix} $$
thỏa mãn. Khối $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ của nó có các trị riêng $4$ và $2$.
:::

::: solution exr:shor-two-by-two
Một ma trận Hermite với đường chéo $(4, 4)$ có dạng $\begin{pmatrix} 4 & b \\ \bar b & 4 \end{pmatrix}$. Vết của nó là $8$ và định thức của nó là $16 - |b|^2$, nên các trị riêng của nó là $4 \pm |b|$. Chúng là $7$ và $1$ khi và chỉ khi $|b| = 3$. Vậy các ma trận thực là $\begin{pmatrix} 4 & 3 \\ 3 & 4 \end{pmatrix}$ và $\begin{pmatrix} 4 & -3 \\ -3 & 4 \end{pmatrix}$, và các ma trận Hermite có $b = 3e^{i\varphi}$ với $\varphi$ thực.
:::

::: solution exr:shor-pinch-three
$\mathcal{C}(A) = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{pmatrix} = \frac12 (A + WAW^*)$ với $W = \operatorname{diag}(1, 1, -1)$. Khối $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có các trị riêng $3$ và $1$, nên $\lambda(\mathcal{C}(A)) = (3, 2, 1)$. Ma trận $A = I + \mathbf{1}\mathbf{1}^T$ có $\lambda(A) = (4, 1, 1)$. Các tổng riêng $3, 5, 6$ nhiều nhất bằng $4, 5, 6$.
:::

::: solution exr:shor-bounds-diag
Các tổng là $(3, 1, 0) + (2, 1, 0) = (5, 2, 0)$, $+ (2, 0, 1)$ cho $(5, 1, 1)$, $+ (1, 2, 0)$ cho $(4, 3, 0)$, $+ (1, 0, 2)$ cho $(4, 1, 2)$, $+ (0, 2, 1)$ cho $(3, 3, 1)$, và $+ (0, 1, 2)$ cho $(3, 2, 2)$. Sau khi sắp, sáu phổ là
$$ (5, 2, 0), \quad (5, 1, 1), \quad (4, 3, 0), \quad (4, 2, 1), \quad (3, 3, 1), \quad (3, 2, 2) . $$
Các cận là $\lambda^\downarrow(A) + \lambda^\uparrow(B) = (3, 2, 2)$ và $\lambda^\downarrow(A) + \lambda^\downarrow(B) = (5, 2, 0)$. Mỗi danh sách trong sáu danh sách có tổng toàn bộ $7$. Phần tử lớn nhất của nó nằm giữa $3$ và $5$, và phần tử nhỏ nhất của nó nằm giữa $0$ và $2$. Với ba phần tử, điều này là $(3, 2, 2) \prec \gamma \prec (5, 2, 0)$. Cả hai cận đều xảy ra, với thứ tự giảm dần và với thứ tự tăng dần của các phần tử của $B$.
:::

::: solution exr:shor-hadamard
Mỗi $a_{ii} = e_i^*Ae_i$ là $\ge 0$. Nếu $\det A = 0$, thì bất đẳng thức đúng, vì vế phải là $\ge 0$. Nếu không, mọi trị riêng của $A$ đều dương, và $a_{ii} \ge \lambda_n(A) > 0$ theo @lem:wmin-rayleigh. Hàm $\varphi = -\log$ lồi trên $I = (0, \infty)$, vì $\varphi''(t) = 1/t^2 > 0$. Theo @thm:shor-schur, đường chéo bị trội bởi $\lambda(A)$, và cả hai danh sách đều nằm trong $I^n$. Vậy @cor:majz-convex-interval cho $-\sum_i \log a_{ii} \le -\sum_i \log \lambda_i(A)$. Do đó $\prod_i a_{ii} \ge \prod_i \lambda_i(A) = \det A$.
:::

::: solution exr:shor-diag-equals
Nếu $A$ là ma trận chéo, thì các phần tử chéo của nó là các trị riêng của nó. Ngược lại, giả sử đường chéo là danh sách $\lambda(A)$ theo một thứ tự nào đó. Khi đó $\sum_i a_{ii}^2 = \sum_i \lambda_i(A)^2 = \operatorname{tr} A^2$, vì $A^2$ có các trị riêng $\lambda_i(A)^2$. Ngoài ra $\operatorname{tr} A^2 = \operatorname{tr}(AA^*) = \sum_{i, j} |a_{ij}|^2$. Vậy $\sum_{i \ne j} |a_{ij}|^2 = 0$, và $A$ là ma trận chéo.
:::

::: solution exr:shor-unistochastic-three
1. Giả sử $|u_{jl}|^2$ là các phần tử đã cho. Khi đó $u_{11} = u_{22} = 0$, và các phần tử khác có giá trị tuyệt đối $1/\sqrt 2$. Tích trong của hàng $1$ và hàng $2$ là $\overline{u_{11}}u_{21} + \overline{u_{12}}u_{22} + \overline{u_{13}}u_{23} = \overline{u_{13}}u_{23}$, có giá trị tuyệt đối $1/2$. Vậy $U$ không phải là unita.
2. Mỗi phần tử của $U$ có giá trị tuyệt đối $1/\sqrt 3$. Tích trong của các cột $l$ và $m$ là $\frac13 \sum_{j = 0}^2 \omega^{j(m - l)}$. Nó bằng $1$ khi $l = m$ và bằng $0$ trong trường hợp khác, theo tổng các lũy thừa của $\omega$ trong @prop:shor-pinching. Vậy $U$ là unita, và $(|u_{jl}|^2) = \frac13 \mathbf{1}\mathbf{1}^T$.
3. Mỗi phần tử của một $Q$ như vậy là $\pm 1/\sqrt 3$. Tích trong của hai hàng là $\frac13 (\pm 1 \pm 1 \pm 1)$. Một tổng của ba số lẻ là số lẻ, nên nó khác $0$, và các hàng không trực giao.
:::

::: solution exr:shor-trace-exp
Hàm $e^t$ lồi trên $I = \mathbb{R}$, và $H_n(\mathbb{R}) = H_n$. Với $f(t) = e^t$, ma trận $f(A)$ là $e^A$, như trong @sec:shor-trace-functions. Phần 2 của @thm:shor-trace-convex cho tính lồi, và phần 1 cho $\sum_i e^{a_{ii}} \le \operatorname{tr} e^A$. Cuối cùng, @prop:jensen-finite với các trọng số $1/n$ cho $\frac1n \sum_i e^{\lambda_i(A)} \ge e^{\frac1n \sum_i \lambda_i(A)} = e^{(\operatorname{tr} A)/n}$.
:::

::: solution exr:shor-l1-bound
Đặt $x = \lambda(A) - \lambda(B)$ và $c = \lambda(A - B)$. Theo @thm:shor-lidskii, $x \prec c$. Hàm $|t|$ là lồi, nên phần 5 của @thm:majz-hlp cho $\sum_i |x_i| \le \sum_i |c_i|$. Với ma trận Hermite $C = A - B = U\operatorname{diag}(c)U^*$, ta có $C^*C = U\operatorname{diag}(c_1^2, \dots, c_n^2)U^*$. Vậy các giá trị kỳ dị của $C$ là các số $|c_i|$ theo một thứ tự nào đó, và $\sum_i |c_i| = \sum_i \sigma_i(C)$.
:::

::: solution exr:shor-frames
Cho $V$ là ma trận cỡ $k \times n$ có các cột $v_i$. Khi đó $\sum_i v_iv_i^* = VV^*$.

Giả sử $VV^* = I_k$, và đặt $P = V^*V$, một ma trận cỡ $n \times n$. Khi đó $P^* = P$ và $P^2 = V^*(VV^*)V = P$, nên $P$ là một phép chiếu trực giao. Hạng của nó là $\operatorname{tr} P = \operatorname{tr}(VV^*) = k$, và các phần tử chéo của nó là $p_{ii} = v_i^*v_i = a_i^2$. Theo @cor:shor-projection, $0 \le a_i^2 \le 1$ và $\sum_i a_i^2 = k$.

Ngược lại, giả sử $a_i \le 1$ và $\sum_i a_i^2 = k$. Theo @cor:shor-projection, có một phép chiếu trực giao $P$ hạng $k$ trên $\mathbb{C}^n$ với đường chéo $(a_1^2, \dots, a_n^2)$. Cho $W$ là ma trận cỡ $n \times k$ mà các cột của nó là một cơ sở trực chuẩn của ảnh của $P$. Theo @prop:orth-projection-formula, $P = WW^*$, và $W^*W = I_k$. Đặt $V = W^*$ và cho $v_i$ là các cột của nó. Khi đó $VV^* = W^*W = I_k$, và $\|v_i\|^2 = (V^*V)_{ii} = p_{ii} = a_i^2$.
:::

::: solution exr:shor-lean-diagonal
Mathlib có `Matrix.IsHermitian.apply`, nói rằng `star (A j i) = A i j`, và `Complex.conj_eq_iff_im`, nói rằng $\bar z = z$ khi và chỉ khi phần ảo của $z$ bằng $0$. Với $j = i$, sự kiện thứ nhất nói rằng $\overline{a_{ii}} = a_{ii}$.

```lean
import Mathlib.Analysis.Matrix.Hermitian

open Matrix

theorem diag_im_eq_zero {n : Type*} [Fintype n] (A : Matrix n n ℂ)
    (hA : A.IsHermitian) (i : n) : (A i i).im = 0 :=
  Complex.conj_eq_iff_im.mp (hA.apply i i)
```

Chứng minh này đã được kiểm tra bằng Lean 4.36.0 và Mathlib 4.36.0.
:::

::: solution exr:shor-unitary-diagonal
Cho $U$ là unita. Các hàng và các cột của nó là các vectơ đơn vị. Hàng $1$ cho $|u_{11}|^2 + |u_{12}|^2 = 1$, và cột $2$ cho $|u_{12}|^2 + |u_{22}|^2 = 1$. Vậy $|u_{22}| = |u_{11}|$, và cả hai đều nhiều nhất bằng $1$.

Ngược lại, giả sử $|d_1| = |d_2| = r \le 1$. Với các số $a, b$ thỏa mãn $|a|^2 + |b|^2 = 1$ và một số thực $\varphi$, ma trận
$$ U = \begin{pmatrix} a & b \\ -e^{i\varphi}\bar b & e^{i\varphi}\bar a \end{pmatrix} $$
là unita. Các cột của nó là các vectơ đơn vị, và tích trong của chúng là $\bar ab - e^{-i\varphi}b \, e^{i\varphi}\bar a = 0$. Lấy $a = d_1$ và $b = \sqrt{1 - r^2}$. Nếu $r > 0$, chọn $e^{i\varphi} = d_2/\overline{d_1}$, số này có giá trị tuyệt đối $1$. Khi đó $e^{i\varphi}\bar a = d_2$. Nếu $r = 0$, mọi $\varphi$ đều cho đường chéo $(0, 0)$.
:::

::: solution exr:shor-rank-one-sum
Viết $A = \alpha uu^*$ và $B = \beta vv^*$ với các vectơ đơn vị $u, v$, và cho $M$ là ma trận cỡ $n \times 2$ có các cột $\sqrt\alpha \, u$ và $\sqrt\beta \, v$. Khi đó $A + B = MM^*$, và
$$ M^*M = \begin{pmatrix} \alpha & \sqrt{\alpha\beta}\,\langle u, v \rangle \\ \sqrt{\alpha\beta}\,\langle v, u \rangle & \beta \end{pmatrix} $$
có vết $\alpha + \beta$ và định thức $\alpha\beta(1 - c^2)$. Các trị riêng của nó là
$$ \gamma = \frac{\alpha + \beta + \sqrt{(\alpha - \beta)^2 + 4\alpha\beta c^2}}2 \quad \text{và} \quad \alpha + \beta - \gamma . $$

Bây giờ $A + B$ là nửa xác định dương, và nó bằng $0$ trên phần bù trực giao của $u$ và $v$, có số chiều ít nhất bằng $n - 2$. Vậy ít nhất $n - 2$ trị riêng của nó bằng $0$, và hai trị riêng còn lại, $\mu_1$ và $\mu_2$, là $\ge 0$. Vì $\operatorname{tr}(XY) = \operatorname{tr}(YX)$,
$$ \mu_1 + \mu_2 = \operatorname{tr}(MM^*) = \operatorname{tr}(M^*M) , \qquad \mu_1^2 + \mu_2^2 = \operatorname{tr}(MM^*MM^*) = \operatorname{tr}(M^*MM^*M) . $$
Vậy $\mu_1, \mu_2$ có cùng tổng và cùng tổng bình phương với $\gamma, \alpha + \beta - \gamma$, do đó có cùng tích, và chúng là cùng hai số đó. Do đó $\lambda(A + B) = (\gamma, \alpha + \beta - \gamma, 0, \dots, 0)$.

Theo bất đẳng thức Cauchy-Schwarz, $0 \le c \le 1$. Công thức của $\gamma$ tăng theo $c$, với $\gamma = \alpha$ tại $c = 0$ và $\gamma = \alpha + \beta$ tại $c = 1$. Vậy $\alpha \le \gamma \le \alpha + \beta$. Mỗi $c \in [0, 1]$ đều xảy ra, với $u = e_1$ và $v = ce_1 + \sqrt{1 - c^2}\,e_2$, vì $n \ge 2$. Theo tính liên tục, mỗi $\gamma$ trong $[\alpha, \alpha + \beta]$ đều xảy ra. Các cận cũng suy ra từ @cor:shor-lidskii-bounds: danh sách của cận dưới là $(\alpha, 0, \dots, 0, \beta)$, có phần tử lớn nhất là $\alpha$.
:::

::: solution exr:shor-equality
Viết $\alpha = \lambda(A)$, $\beta = \lambda(B)$ và $C = A + B$. Ta dùng quy nạp theo $n$, và trường hợp $n = 1$ là hiển nhiên. Cho $x$ là một vectơ riêng đơn vị của $C$ ứng với $\lambda_1(C) = \alpha_1 + \beta_1$. Theo @lem:wmin-rayleigh, $x^*Ax \le \alpha_1$ và $x^*Bx \le \beta_1$, và tổng của hai số này là $x^*Cx = \alpha_1 + \beta_1$. Vậy $x^*Ax = \alpha_1$ và $x^*Bx = \beta_1$. Theo trường hợp dấu bằng của cùng bổ đề đó, $Ax = \alpha_1x$ và $Bx = \beta_1x$.

Cho $Q = (x, q_2, \dots, q_n)$ là unita. Với $w \perp x$, ta có $x^*Aw = (Ax)^*w = \alpha_1x^*w = 0$, nên $A$ ánh xạ $x^\perp$ vào chính nó, và điều tương tự đúng với $B$. Do đó
$$ Q^*AQ = \begin{pmatrix} \alpha_1 & 0 \\ 0 & A' \end{pmatrix} , \qquad Q^*BQ = \begin{pmatrix} \beta_1 & 0 \\ 0 & B' \end{pmatrix} $$
với $A', B' \in H_{n - 1}$. Các trị riêng của $Q^*AQ$, tính cả bội, là $\alpha_1$ và các trị riêng của $A'$. Vậy $\lambda(A') = (\alpha_2, \dots, \alpha_n)$, kể cả khi $\alpha_1$ lặp lại. Tương tự, $\lambda(B') = (\beta_2, \dots, \beta_n)$ và $\lambda(A' + B') = (\lambda_2(C), \dots, \lambda_n(C)) = \lambda(A') + \lambda(B')$. Theo giả thiết quy nạp, có một cơ sở trực chuẩn $y_2, \dots, y_n$ của $\mathbb{C}^{n - 1}$ với $A'y_i = \alpha_iy_i$ và $B'y_i = \beta_iy_i$. Đặt $u_1 = x$ và $u_i = Q\begin{pmatrix} 0 \\ y_i \end{pmatrix}$ với $i \ge 2$. Các vectơ này là trực chuẩn, và $Au_i = \alpha_iu_i$ và $Bu_i = \beta_iu_i$.

Với $U = (u_1, \dots, u_n)$, ta được $A = U\operatorname{diag}(\alpha)U^*$ và $B = U\operatorname{diag}(\beta)U^*$. Các ma trận chéo giao hoán với nhau, nên $AB = BA$.
:::

::: solution exr:shor-horn-three
1. Cho $x$ có tổng toàn bộ $\lambda_1 + \lambda_2 + \lambda_3$. Khi đó $x \prec \lambda$ có nghĩa là $\max_i x_i \le \lambda_1$ và tổng của hai phần tử lớn nhất nhiều nhất bằng $\lambda_1 + \lambda_2$. Tổng của hai phần tử lớn nhất bằng tổng toàn bộ trừ đi phần tử nhỏ nhất. Vậy điều kiện thứ hai nói rằng $\min_i x_i \ge \lambda_3$.
2. Viết $\Lambda = \lambda_1 + \lambda_2 + \lambda_3$. Số $s$ nằm giữa các phần tử $\lambda_1$ và $\lambda_2$ của $\operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$. Theo @lem:shor-rotation, một phép quay $R_{12}(\theta)$ cho một ma trận đối xứng thực $A_1$ với các trị riêng $\lambda$ và đường chéo $(s, \lambda_1 + \lambda_2 - s, \lambda_3)$. Bây giờ $t$ nằm giữa các phần tử $\lambda_1 + \lambda_2 - s$ và $\lambda_3$ của $A_1$ ở các vị trí $2$ và $3$. Một phép quay $R_{23}(\phi)$ cho đường chéo $(s, t, \Lambda - s - t)$, và theo bổ đề, nó giữ nguyên phần tử $(1, 1)$.
3. Ma trận $\operatorname{diag}(\lambda_2, \lambda_1, \lambda_3)$ có các trị riêng $\lambda$. Ở đây $s$ nằm giữa $\lambda_2$ và $\lambda_3$, nên $R_{13}(\theta)$ cho đường chéo $(s, \lambda_1, \lambda_2 + \lambda_3 - s)$. Khi đó $t$ nằm giữa $\lambda_1$ và $\lambda_2 + \lambda_3 - s$, và $R_{23}(\phi)$ cho $(s, t, \Lambda - s - t)$.
4. Cho $x \in M$ và $s = x_1$, nên $\lambda_3 \le s \le \lambda_1$ theo phần 1. Nếu $s \ge \lambda_2$, thì $x_2 \ge \lambda_3$ và $x_2 = \Lambda - s - x_3 \le \Lambda - s - \lambda_3 = \lambda_1 + \lambda_2 - s$, nên $x$ nằm trong tập của phần 2. Nếu $s \le \lambda_2$, thì $x_2 \le \lambda_1$ và $x_2 = \Lambda - s - x_3 \ge \Lambda - s - \lambda_1 = \lambda_2 + \lambda_3 - s$, nên $x$ nằm trong tập của phần 3. Do đó $M \subseteq D$. Theo @thm:shor-schur, $D \subseteq M$. Vậy $D = M$. Theo phần 1, $M$ là tập nghiệm của các bất đẳng thức tuyến tính và một phương trình tuyến tính, nên nó là lồi.
:::
