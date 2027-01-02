---
title: Lời giải
source: content/A17-matrix-analysis/05-invariant-norms/solutions.md
source_hash: "27535ddb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:uinv-opening
1. Hiệu là $\operatorname{diag}(1, 1)$, với các giá trị kỳ dị $1, 1$. Các khoảng cách là $1$, $\sqrt 2$ và $2$.
2. $X^*X = \operatorname{diag}(0, 4)$, nên $\sigma(X) = (2, 0)$. Cả ba chuẩn đều bằng $2$.
3. Không. Nó thậm chí không phải là một chuẩn, vì nó bằng $0$ tại $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: answer chk:uinv-gauge
1. $A^*A = \operatorname{diag}(0, 4, 1)$, nên $\sigma(A) = (2, 1, 0)$. Các chuẩn Ky Fan là $2$, $3$ và $3$, và $\lVert A \rVert_2 = \sqrt 5$.
2. Không: $\Phi(1, 0) = 1$ nhưng $\Phi(0, 1) = 2$, nên một phép hoán vị làm thay đổi giá trị.
3. Cả $\Phi_\infty$ và $\Phi_1/2$ đều là hàm cỡ đối xứng. Giá trị lớn nhất của hai chuẩn là một chuẩn: nó dương với $x \ne 0$, nó thuần nhất, và với $h = \max(f, g)$ ta có $f(x + y) \le f(x) + f(y) \le h(x) + h(y)$. Điều tương tự đúng với $g$, nên $h(x + y) \le h(x) + h(y)$. Việc đổi thứ tự và đổi dấu không làm thay đổi hàm nào trong hai hàm đó.
:::

::: answer chk:uinv-dominance
1. Không. $\sigma = (2, 2)$ và $(3, 1/2)$. Ở đây $2 \le 3$, nhưng $4 > 7/2$, nên chuẩn vết của $\operatorname{diag}(2, 2)$ lớn hơn.
2. $\sigma_1 + \dots + \sigma_k \le k\sigma_1$, vì $\sigma_i \le \sigma_1$.
3. $\sigma(\operatorname{diag}(t, 1))$ là $(|t|, 1)$ hoặc $(1, |t|)$ theo thứ tự giảm dần. Ta cần $\max(|t|, 1) \le 3$ và $|t| + 1 \le 4$, nên $|t| \le 3$.
:::

::: answer chk:uinv-duality
1. $AB = \operatorname{diag}(1, 0)$, nên $\operatorname{tr} AB = 1$. Ngoài ra $\sigma(A) = \sigma(B) = (1, 0)$, và vế phải bằng $1$. Dấu bằng xảy ra.
2. Theo @cor:uinv-holder với $p = \infty$ và $q = 1$, đó là chuẩn vết $\lVert \cdot \rVert_1$.
3. Theo @ex:uinv-ky-fan-dual, $\Phi_{(2)}'(y) = \max(\Phi_\infty(y), \Phi_1(y)/2)$. Giá trị này là $\max(3, 5/2) = 3$ với $(3, 1, 1)$ và $\max(1, 3/2) = 3/2$ với $(1, 1, 1)$.
:::

::: answer chk:uinv-mirsky
1. $\sigma(A) = (4, 2, 1)$ và $A_1 = \operatorname{diag}(0, 4, 0)$. Sai số $\operatorname{diag}(1, 0, 2)$ có chuẩn vết $3$.
2. $\sigma(A) - \sigma(B) = (3 - 1.618, 1 - 0.618) \approx (1.382, 0.382)$. Hiệu $A - B = \begin{pmatrix} 2 & -1 \\ 0 & 0 \end{pmatrix}$ có hạng $1$ và $\sigma(A - B) = (\sqrt 5, 0) \approx (2.236, 0)$. Thật vậy $1.382 \le 2.236$ và $1.764 \le 2.236$.
3. $B^*B$ có cùng hạt nhân với $B$, nên hạng của nó không quá $k$, và không quá $k$ trị riêng của nó khác $0$. Đây cũng là một phần của @lem:wmin-jordan-wielandt.
:::

::: answer chk:uinv-nearest
1. $\operatorname{diag}(3, -2) = \operatorname{diag}(1, -1)\operatorname{diag}(3, 2)$, nên $U = \operatorname{diag}(1, -1)$. Hiệu $\operatorname{diag}(2, -1)$ có chuẩn Frobenius $\sqrt 5$.
2. $H = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ và $A - H = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, với các giá trị kỳ dị $1, 1$.
3. $\sigma(A) = (2, \dots, 2)$, nên @thm:uinv-nearest-unitary với $U = I$ cho $1 \le \lVert A - W \rVert \le 3$. Cả hai cận đều đạt được, tại $W = I$ và $W = -I$.
:::

::: answer chk:uinv-compound
1. Các định thức con của một ma trận chéo với $S \ne T$ bằng $0$, nên $C_2 = \operatorname{diag}(ab, ac, bc)$.
2. $|\lambda| = (1, 1)$ và $\sigma \approx (1.618, 0.618)$. Với $k = 1$: $1 \le 1.618$. Với $k = 2$: $1 = 1$, đó là $|\det A|$.
3. Theo phần 1 và phần 2 của @prop:uinv-compound, $C_k(A)C_k(A^{-1}) = C_k(I) = I$. Vậy $C_k(A)^{-1} = C_k(A^{-1})$.
:::

::: answer chk:uinv-agm
1. $A^*B = \operatorname{diag}(3, 2)$ và $AA^* + BB^* = \operatorname{diag}(10, 5)$. Khi đó $6 \le 10$ và $4 \le 5$.
2. $2|\bar ab| \le |a|^2 + |b|^2$.
3. $S^* = S$, nên $(XS)^*(XS) = S^*X^*XS = SX^*XS$.
:::

## Bài tập

::: solution exr:uinv-ky-fan-small
$\sigma(A) = (2, 1)$, nên $\lVert A \rVert_{(1)} = 2$ và $\lVert A \rVert_{(2)} = 3$. $B$ có các trị riêng $2$ và $0$, nên $\sigma(B) = (2, 0)$ và cả hai chuẩn đều bằng $2$. $C^*C = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ có các trị riêng $5$ và $0$, nên $\sigma(C) = (\sqrt 5, 0)$ và cả hai chuẩn đều bằng $\sqrt 5 \approx 2.236$. Theo @thm:uinv-dominance, $B$ nhiều nhất bằng $A$ và nhiều nhất bằng $C$ trong mọi chuẩn bất biến unita. Với $A$ và $C$ ta có $2 < \sqrt 5$ nhưng $3 > \sqrt 5$, nên không ma trận nào trong hai ma trận này nhiều nhất bằng ma trận kia trong mọi chuẩn.
:::

::: solution exr:uinv-rank-one
Một ma trận hạng $1$ có $\sigma(A) = (\sigma_1, 0, \dots, 0) = \sigma_1e_1$, nên $\lVert A \rVert_\Phi = \sigma_1\Phi(e_1) = \Phi(e_1)\lVert A \rVert$. Với ma trận $A$ đã cho, $A^*A = \operatorname{diag}(25, 0)$, nên $\sigma(A) = (5, 0)$ và $\lVert A \rVert_p = 5$ với mỗi $p \in [1, \infty]$.
:::

::: solution exr:uinv-dual-operator
Với $z \in \mathbb{C}$, đặt $u(z) = z/|z|$ nếu $z \ne 0$ và $u(0) = 1$, nên $|u(z)| = 1$ và $\overline{u(z)}z = |z|$. Lấy $A = \operatorname{diag}(u(a), u(b))$. Nó là ma trận unita, nên $\lVert A \rVert = 1$, và $\operatorname{tr} A^*B = \overline{u(a)}a + \overline{u(b)}b = |a| + |b|$. Ngược lại, @cor:uinv-holder với $p = \infty$ và $q = 1$ cho $|\operatorname{tr} A^*B| \le \lVert A \rVert \lVert B \rVert_1 \le |a| + |b|$ khi $\lVert A \rVert \le 1$, vì $\sigma(B)$ là $(|a|, |b|)$ theo thứ tự giảm dần.
:::

::: solution exr:uinv-compound-e3
Với các tập $\{1, 2\}, \{1, 3\}, \{2, 3\}$, chín định thức con cho
$$ C_2(E) = \begin{pmatrix} 1 & 1 & 2 \\ -2 & 1 & 2 \\ -1 & -1 & 1 \end{pmatrix} . $$
Chẳng hạn, phần tử ở hàng $\{1, 3\}$ và cột $\{1, 2\}$ là $\det \begin{pmatrix} 1 & 2 \\ 1 & 0 \end{pmatrix} = -2$. Khai triển theo hàng thứ nhất cho $\det E = 1 \cdot 1 - 2 \cdot (0 - 1) + 0 = 3$, và khai triển tương tự với $C_2(E)$ cho $1 \cdot (1 + 2) - 1 \cdot (-2 + 2) + 2 \cdot (2 + 1) = 9 = 3^2$.
:::

::: solution exr:uinv-nearest-two
$M = A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ có $\det M = 1$ và $\operatorname{tr} M = 3$. Vậy $P = M^{1/2} = (M + I)/\sqrt 5 = \frac{1}{\sqrt 5}\begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$, và có thể kiểm tra trực tiếp rằng $P^2 = M$. Khi đó $P^{-1} = \frac{1}{\sqrt 5}\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix}$ và
$$ U = AP^{-1} = \frac{1}{\sqrt 5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix} . $$
$A$ khả nghịch, nên $U$ này là nhân tử cực duy nhất, và theo @thm:uinv-nearest-unitary nó là một ma trận unita gần nhất trong mọi chuẩn bất biến unita. Các giá trị kỳ dị của $A$ là $(\sqrt 5 \pm 1)/2$, nên $\sigma(A - U)$ gồm $(\sqrt 5 - 1)/2 \approx 0.618$ và $(3 - \sqrt 5)/2 \approx 0.382$. Khoảng cách Frobenius là $(\frac{6 - 2\sqrt 5}{4} + \frac{14 - 6\sqrt 5}{4})^{1/2} = \sqrt{5 - 2\sqrt 5} \approx 0.7265$.
:::

::: solution exr:uinv-unitary-hull
Mỗi ma trận unita có chuẩn $1$, và hình cầu đơn vị của một chuẩn là lồi. Vậy bao lồi của các ma trận unita nằm trong quả cầu đó. Ngược lại, cho $\lVert A \rVert \le 1$, và viết $A = U\operatorname{diag}(s)V^*$ theo @cor:spec-svd, với $0 \le s_i \le 1$. Với $\varepsilon \in \{1, -1\}^n$, đặt $w_\varepsilon = \prod_i (1 + \varepsilon_is_i)/2 \ge 0$. Lấy tổng lần lượt theo từng biến $\varepsilon_1, \dots, \varepsilon_n$ cho
$$ \sum_\varepsilon w_\varepsilon = \prod_i \Big( \frac{1 + s_i}{2} + \frac{1 - s_i}{2} \Big) = 1 , \qquad \sum_\varepsilon w_\varepsilon\varepsilon_j = \frac{1 + s_j}{2} - \frac{1 - s_j}{2} = s_j . $$
Trong tổng thứ hai, các thừa số với $i \ne j$ lại có tổng bằng $1$. Vậy $\sum_\varepsilon w_\varepsilon\operatorname{diag}(\varepsilon) = \operatorname{diag}(s)$ và $A = \sum_\varepsilon w_\varepsilon \, U\operatorname{diag}(\varepsilon)V^*$, một tổ hợp lồi của các ma trận unita.
:::

::: solution exr:uinv-ky-fan-not-schatten
Giả sử $\lVert A \rVert_{(2)} = c\lVert A \rVert_p$ trên $M_3$. Ma trận $\operatorname{diag}(1, 0, 0)$ cho $1 = c$. Nếu $p = \infty$, thì $\operatorname{diag}(1, 1, 0)$ cho $2 = c = 1$, điều này sai. Nếu $p < \infty$, thì $\operatorname{diag}(1, 1, 0)$ cho $2 = 2^{1/p}$, nên $p = 1$. Khi đó $I_3$ cho $2 = 3$, điều này sai. Trên $M_2$ ta có $\lVert \cdot \rVert_{(1)} = \lVert \cdot \rVert_\infty$ và $\lVert \cdot \rVert_{(2)} = \lVert \cdot \rVert_1$.
:::

::: solution exr:uinv-trace-equality
Với $B = A^*$ ta được $\operatorname{tr} AA^* = \lVert A^* \rVert_F^2 = \sum_i \sigma_i(A)^2$, và $\sigma(A^*) = \sigma(A)$ theo @lem:wmin-jordan-wielandt. Vậy cả hai vế đều bằng $\sum_i \sigma_i(A)^2$. Nếu $A$ là Hermite, thì $A = A^*$ và đây là trường hợp $B = A$. Với $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ ta có $A^2 = 0$, nên vế trái bằng $0$, còn $\sigma(A) = (1, 0)$ cho vế phải bằng $1$.
:::

::: solution exr:uinv-three-holder
Đặt $a_i = \sigma_i(A)$ và $b_i = \sigma_i(B)$. Theo @thm:uinv-horn-product, $\sigma(AB) \prec_{w \log} (a_ib_i)_i$, và danh sách $(a_ib_i)$ giảm. Vậy @prop:majz-log với lũy thừa $r$ cho, với $k = n$, $\sum_i \sigma_i(AB)^r \le \sum_i a_i^rb_i^r$. Vì $1/r = 1/p + 1/q$, các số $p' = p/r$ và $q' = q/r$ thỏa mãn $1/p' + 1/q' = r/p + r/q = 1$, và $p', q' > 1$. @lem:uinv-holder-lists với các số mũ này và các danh sách $(a_i^r)$ và $(b_i^r)$ cho
$$ \sum_i a_i^rb_i^r \le \Big( \sum_i a_i^p \Big)^{r/p} \Big( \sum_i b_i^q \Big)^{r/q} = \lVert A \rVert_p^r \lVert B \rVert_q^r . $$
Lấy lũy thừa $1/r$.
:::

::: solution exr:uinv-nearest-psd
Đặt $K = (A - A^*)/2$, nên $A - X = (H - X) + K$, trong đó $Y = H - X$ là Hermite và $K^* = -K$. Khi đó $\lVert Y + K \rVert_F^2 = \lVert Y \rVert_F^2 + \lVert K \rVert_F^2 + 2\operatorname{Re}\operatorname{tr}(Y^*K)$. Bây giờ
$$ \overline{\operatorname{tr}(YK)} = \operatorname{tr}((YK)^*) = \operatorname{tr}(K^*Y) = -\operatorname{tr}(KY) = -\operatorname{tr}(YK) , $$
nên $\operatorname{tr}(Y^*K) = \operatorname{tr}(YK)$ có phần thực bằng $0$. Điều này cho đẳng thức cần chứng minh, và việc còn lại là làm cho $\lVert H - X \rVert_F$ nhỏ nhất.

Cho $U$ là ma trận unita có các cột $u_i$, và đặt $Z = U^*XU$, một ma trận nửa xác định dương. Các phần tử chéo $z_{ii} = u_i^*Xu_i$ của nó đều $\ge 0$. Chuẩn Frobenius bất biến unita, nên
$$ \lVert H - X \rVert_F^2 = \lVert \operatorname{diag}(\lambda) - Z \rVert_F^2 \ge \sum_i (\lambda_i - z_{ii})^2 \ge \sum_{\lambda_i < 0} \lambda_i^2 , $$
vì $(\lambda_i - z_{ii})^2 \ge \lambda_i^2$ khi $\lambda_i < 0 \le z_{ii}$. Với $X = H_+$, ma trận $H - H_+ = \sum_{\lambda_i < 0} \lambda_iu_iu_i^*$ có bình phương chuẩn đúng bằng giá trị này.
:::

::: solution exr:uinv-frobenius-between
$\lVert A \rVert_F^2 = \sum_i \sigma_i^2 \le \sigma_1\sum_i \sigma_i = \lVert A \rVert \lVert A \rVert_1$, vì $\sigma_i^2 \le \sigma_1\sigma_i$. Dấu bằng xảy ra khi và chỉ khi $\sigma_i(\sigma_1 - \sigma_i) = 0$ với mỗi $i$, tức là khi mọi giá trị kỳ dị khác $0$ đều bằng nhau.
:::

::: solution exr:uinv-pinching-norm
Theo @prop:shor-pinching, $\mathcal{C}(A) = \frac1k \sum_{m = 0}^{k - 1} W^mAW^{-m}$ với một ma trận unita $W$. Mỗi số hạng có chuẩn $\lVert A \rVert_\Phi$, nên bất đẳng thức tam giác cho $\lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$. Với các khối cỡ $1$, phép giữ khối chéo là $\operatorname{diag}(a_{11}, \dots, a_{nn})$, và các giá trị kỳ dị của nó là các số $|a_{ii}|$ theo thứ tự giảm dần. Vậy $\Phi(|a_{11}|, \dots, |a_{nn}|) = \lVert \mathcal{C}(A) \rVert_\Phi \le \lVert A \rVert_\Phi$.
:::

::: solution exr:uinv-lean-diagonal
Mathlib có `Matrix.diagonal_conjTranspose`, nói rằng $\operatorname{diag}(d)^* = \operatorname{diag}(\bar d)$, và `Matrix.diagonal_mul_diagonal`, nhân hai ma trận chéo theo từng phần tử. `Pi.star_apply` tính giá trị của $\bar d$ tại $i$. Với mệnh đề thứ hai, `Complex.mul_conj` cho $z\bar z = |z|^2$ dưới dạng số thực `Complex.normSq z`.

```lean
import Mathlib

open Matrix

theorem uinv_diag_conjTranspose_mul {n : Type*} [Fintype n] [DecidableEq n] (d : n → ℂ) :
    (diagonal d)ᴴ * diagonal d = diagonal (fun i => star (d i) * d i) := by
  simp only [diagonal_conjTranspose, diagonal_mul_diagonal, Pi.star_apply]

theorem uinv_star_mul_self (z : ℂ) : star z * z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.star_def, mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq]
```

Chứng minh này đã được kiểm tra bằng Lean 4 và Mathlib trên máy thử của chúng tôi.

Vậy $\operatorname{diag}(d)^*\operatorname{diag}(d) = \operatorname{diag}(|d_1|^2, \dots, |d_n|^2)$. Các trị riêng của nó là các số $|d_i|^2$, nên các giá trị kỳ dị của $\operatorname{diag}(d)$ là các số $|d_i|$, và tổng của chúng là $\lVert \operatorname{diag}(d) \rVert_1$.
:::

::: solution exr:uinv-p-less-one
Với $p = 1$, đây là bất đẳng thức tam giác cho chuẩn vết. Cho $0 < p < 1$.

Bước 1. Cho $r = \operatorname{rank} E$ và $x_i = \lambda_i(X)$. Khi đó $\min(x_i, s) \le s$ với $i \le r$ và $\min(x_i, s) \le x_i$ với $i > r$, nên $\sum_i \min(x_i, s) \le sr + \sum_{i > r} x_i$. Cho các cột của ma trận $V$ cỡ $n \times r$ là một cơ sở trực chuẩn của ảnh của $E$, nên $E = VV^*$. Theo @thm:wmin-ky-fan, $\operatorname{tr}(EX) = \operatorname{tr}(V^*XV) \le x_1 + \dots + x_r$. Do đó $\sum_{i > r} x_i = \operatorname{tr} X - \sum_{i \le r} x_i \le \operatorname{tr}((I - E)X)$. Với $r = 0$, khẳng định là rõ ràng.

Bước 2. Cho $E_P$ là phép chiếu lên không gian sinh bởi các vectơ riêng của $P$ có trị riêng $> s$, và $E_Q$ là phép chiếu tương tự với $Q$. Cho $E$ là phép chiếu lên tổng các ảnh của chúng. Khi đó $\operatorname{rank} E \le \operatorname{rank} E_P + \operatorname{rank} E_Q$, và $\operatorname{rank} E_P$ là số các $i$ với $\lambda_i(P) > s$. Ảnh của $E_P$ nằm trong ảnh của $E$, nên $(I - E)E_P = 0$. Viết $P = P_h + P_l$ với $P_h = PE_P$ và $P_l = P(I - E_P)$, cả hai đều nửa xác định dương, vì $P$ giao hoán với $E_P$. Khi đó $(I - E)P_h(I - E) = 0$, và
$$ \operatorname{tr}((I - E)P) = \operatorname{tr}((I - E)P_l(I - E)) = \operatorname{tr}(P_l^{1/2}(I - E)P_l^{1/2}) \le \operatorname{tr} P_l = \sum_{\lambda_i(P) \le s} \lambda_i(P) . $$
Điều tương tự đúng với $Q$. Bước 1 với $X = P + Q$ cho
$$ \begin{aligned} g_{P + Q}(s) &\le s\,\#\{i : \lambda_i(P) > s\} + \sum_{\lambda_i(P) \le s} \lambda_i(P) + s\,\#\{i : \lambda_i(Q) > s\} + \sum_{\lambda_i(Q) \le s} \lambda_i(Q) \\ &= g_P(s) + g_Q(s) . \end{aligned} $$

Bước 3. Với $t > 0$,
$$ \int_0^\infty \min(t, s)s^{p - 2}\,ds = \int_0^t s^{p - 1}\,ds + t\int_t^\infty s^{p - 2}\,ds = \frac{t^p}{p} + \frac{t^p}{1 - p} = \frac{t^p}{p(1 - p)} , $$
và cả hai vế của công thức đều bằng $0$ khi $t = 0$. Lấy tổng công thức theo các trị riêng. Khi đó $\sum_i \lambda_i(X)^p = p(1 - p)\int_0^\infty g_X(s)s^{p - 2}\,ds$, và bước 2 cho bất đẳng thức với $P + Q$.

Bước 4. $R = W^*(A + B)$ nửa xác định dương với các trị riêng $\sigma_i(A + B)$. Vì $R$ là Hermite, $R = (R + R^*)/2 = R_A + R_B$ với $R_A = (W^*A + A^*W)/2$ và $R_B = (W^*B + B^*W)/2$. Viết $R_A = U\operatorname{diag}(\alpha)U^*$, và cho $P = U\operatorname{diag}(\max(\alpha_i, 0))U^*$. Khi đó $P - R_A$ nửa xác định dương, nên $R_A \preceq P$, và $\lambda_i(P) = \max(\lambda_i(R_A), 0) \le \sigma_i(W^*A) = \sigma_i(A)$ theo @lem:uinv-real-part. Định nghĩa $Q$ từ $R_B$ theo cùng cách. Khi đó $R \preceq P + Q$, và @prop:wmin-monotone cho $\sigma_i(A + B) \le \lambda_i(P + Q)$. Cùng với bước 3,
$$ \sum_i \sigma_i(A + B)^p \le \sum_i \lambda_i(P + Q)^p \le \sum_i \lambda_i(P)^p + \sum_i \lambda_i(Q)^p \le \sum_i \sigma_i(A)^p + \sum_i \sigma_i(B)^p . $$
:::

::: solution exr:uinv-weyl-two
Với $A = \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$, ma trận $A^*A$ có vết $|\lambda_1|^2 + |\lambda_2|^2 + c^2$ và định thức $|\lambda_1\lambda_2|^2$. Các trị riêng của nó là $s_1^2$ và $s_2^2$ khi và chỉ khi vết bằng $s_1^2 + s_2^2$ và định thức bằng $s_1^2s_2^2$. Định thức đúng theo giả thiết. Vậy ta cần $c^2 = s_1^2 + s_2^2 - |\lambda_1|^2 - |\lambda_2|^2 \ge 0$.

Đặt $P = s_1s_2 = |\lambda_1||\lambda_2|$. Nếu $P = 0$, thì $s_2 = 0$, vì $0 \le s_2 \le s_1$. Tương tự, $\lambda_2 = 0$, vì $|\lambda_2| \le |\lambda_1|$. Vậy $c^2 = s_1^2 - |\lambda_1|^2 \ge 0$, vì $|\lambda_1| \le s_1$. Cho $P > 0$. Hàm $f(t) = t + P^2/t$ có $f'(t) = 1 - P^2/t^2 \ge 0$ với $t \ge P$, nên nó tăng ở đó. Bây giờ $|\lambda_1|^2 \ge |\lambda_1||\lambda_2| = P$ và $s_1^2 \ge s_1s_2 = P$, và $|\lambda_1|^2 \le s_1^2$. Vậy $|\lambda_1|^2 + |\lambda_2|^2 = f(|\lambda_1|^2) \le f(s_1^2) = s_1^2 + s_2^2$.
:::

::: solution exr:uinv-scalar-distance
Phần 1. Đặt $\tau = \operatorname{tr} A$. Khi đó
$$ \lVert A - \lambda I \rVert_F^2 = \lVert A \rVert_F^2 - 2\operatorname{Re}(\bar\lambda\tau) + n|\lambda|^2 = \lVert A \rVert_F^2 - |\tau|^2/n + n|\lambda - \tau/n|^2 . $$
Số hạng cuối $\ge 0$, và nó bằng $0$ chỉ tại $\lambda = \tau/n$.

Phần 2. $\lVert A - \lambda I \rVert = \max(|\lambda|, |1 - \lambda|, |3 - \lambda|) \ge \max(|\lambda|, |3 - \lambda|) \ge 3/2$, vì $|\lambda| + |3 - \lambda| \ge 3$. Tại $\lambda = 3/2$, giá trị là $\max(3/2, 1/2, 3/2) = 3/2$, nên giá trị nhỏ nhất là $3/2$. Phần 1 cho $\lambda = 4/3$, tại đó chuẩn toán tử là $\max(4/3, 1/3, 5/3) = 5/3$. Vậy số vô hướng tốt nhất phụ thuộc vào chuẩn.

Phần 3. Theo @eq:uinv-trace với $B = I$, $|\operatorname{tr} X| \le \sum_i \sigma_i(X)$. Trung bình của $k$ giá trị kỳ dị lớn nhất ít nhất bằng trung bình của tất cả các giá trị kỳ dị, nên $k|\operatorname{tr} X|/n \le \sigma_1(X) + \dots + \sigma_k(X)$. Ma trận $(\operatorname{tr} X/n)I$ có mọi giá trị kỳ dị bằng $|\operatorname{tr} X|/n$. Vậy $\sigma((\operatorname{tr} X/n)I) \prec_w \sigma(X)$, và @thm:uinv-dominance cho $\lVert (\operatorname{tr} X/n)I \rVert_\Phi \le \lVert X \rVert_\Phi$. Bây giờ cho $X = A - \lambda I$. Khi đó $A - (\operatorname{tr} A/n)I = X - (\operatorname{tr} X/n)I$, và bất đẳng thức tam giác cho $\lVert A - (\operatorname{tr} A/n)I \rVert_\Phi \le 2\lVert X \rVert_\Phi$.
:::

::: solution exr:uinv-weyl-converse
Với $n = 1$, điều kiện nói rằng $|\lambda_1| = \sigma_1$, và $(\lambda_1)$ thỏa mãn yêu cầu. Cho $n \ge 2$, và giả sử khẳng định đúng với $n - 1$.

Bước 1. Nếu $\lambda_1 = 0$, thì mọi $\lambda_i = 0$, và đẳng thức với $k = n$ cho $\sigma_1 \cdots \sigma_n = 0$, nên $\sigma_n = 0$. Ma trận $N$ với $Ne_{i + 1} = \sigma_ie_i$ với $i < n$ và $Ne_1 = 0$ là tam giác trên với đường chéo $0$, và $N^*N = \operatorname{diag}(0, \sigma_1^2, \dots, \sigma_{n - 1}^2)$. Vậy các giá trị kỳ dị của nó là $\sigma_1, \dots, \sigma_{n - 1}, 0$. Nếu $0 < |\lambda_1| \le \sigma_n$, thì
$$ |\lambda_1 \cdots \lambda_n| \le |\lambda_1|^n \le \sigma_n^n \le \sigma_1 \cdots \sigma_n = |\lambda_1 \cdots \lambda_n| , $$
nên mọi số này đều bằng nhau. Do đó $|\lambda_i| = |\lambda_1| = \sigma_n = \sigma_i$ với mỗi $i$, và $\operatorname{diag}(\lambda)$ thỏa mãn yêu cầu.

Bước 2. Bây giờ $|\lambda_1| > \sigma_n$, và $|\lambda_1| \le \sigma_1$ theo trường hợp $k = 1$. Vậy chỉ số $j$ đó tồn tại, $1 \le j \le n - 1$, và $\sigma_{j + 1} < |\lambda_1| \le \sigma_j$. Khi đó $\mu = \sigma_{j + 1} \cdot \sigma_j/|\lambda_1| \ge \sigma_{j + 1}$ và $\mu = \sigma_j \cdot \sigma_{j + 1}/|\lambda_1| \le \sigma_j$. Vậy $\sigma'$ giảm và có các phần tử $\ge 0$. Đặt $\lambda' = (\lambda_2, \dots, \lambda_n)$. Với $k < j$ và $i \le k$, ta có $|\lambda_{i + 1}| \le |\lambda_1| \le \sigma_j \le \sigma_i$, nên $|\lambda'_1 \cdots \lambda'_k| \le \sigma_1 \cdots \sigma_k = \sigma'_1 \cdots \sigma'_k$. Với $j \le k \le n - 1$,
$$ \sigma'_1 \cdots \sigma'_k = \frac{\sigma_1 \cdots \sigma_{k + 1}}{|\lambda_1|} \ge \frac{|\lambda_1 \cdots \lambda_{k + 1}|}{|\lambda_1|} = |\lambda'_1 \cdots \lambda'_k| , $$
với dấu bằng khi $k = n - 1$. Vậy giả thiết quy nạp cho một ma trận tam giác trên $A'$ với đường chéo $\lambda'$ và $\sigma(A') = \sigma'$.

Bước 3. Viết $A' = U'D'V'^*$ theo @cor:spec-svd, với $D' = \operatorname{diag}(\sigma')$. Đặt $c = (\sigma_j^2 + \sigma_{j + 1}^2 - |\lambda_1|^2 - \mu^2)^{1/2}$; ở dưới ta chỉ ra rằng số dưới dấu căn $\ge 0$. Cho $y = cV'e_j$ và $M = \begin{pmatrix} \lambda_1 & y^* \\ 0 & A' \end{pmatrix}$. Ma trận này là tam giác trên với đường chéo $\lambda$. Vì $y^*V' = ce_j^T$,
$$ (1 \oplus U')^*M(1 \oplus V') = \begin{pmatrix} \lambda_1 & ce_j^T \\ 0 & D' \end{pmatrix} . $$
Trong ma trận này, các hàng và các cột $1$ và $j + 1$ chứa khối $B = \begin{pmatrix} \lambda_1 & c \\ 0 & \mu \end{pmatrix}$, vì phần tử thứ $j$ của $D'$ là $\mu$. Phần còn lại là chéo với các phần tử $\sigma'_i$, $i \ne j$, tức là $\sigma_1, \dots, \sigma_{j - 1}, \sigma_{j + 2}, \dots, \sigma_n$. Một phép hoán vị các hàng và các cột không làm thay đổi các giá trị kỳ dị. Như trong @exr:uinv-weyl-two, $B^*B$ có vết $|\lambda_1|^2 + c^2 + \mu^2 = \sigma_j^2 + \sigma_{j + 1}^2$ và định thức $|\lambda_1|^2\mu^2 = \sigma_j^2\sigma_{j + 1}^2$, nên $\sigma(B) = (\sigma_j, \sigma_{j + 1})$. Do đó $\sigma(M) = \sigma$.

Còn phải chỉ ra rằng $c^2 \ge 0$. Nếu $\sigma_{j + 1} = 0$, thì $\mu = 0$ và $c^2 = \sigma_j^2 - |\lambda_1|^2 \ge 0$. Trong trường hợp còn lại, đặt $P = \sigma_j\sigma_{j + 1} = |\lambda_1|\mu > 0$ và $f(t) = t + P^2/t$, là một hàm tăng với $t \ge P$. Cho $t_0 = \max(|\lambda_1|^2, \mu^2)$. Tích của $|\lambda_1|^2$ và $\mu^2$ là $P^2$, nên $t_0 \ge P$ và $f(t_0) = |\lambda_1|^2 + \mu^2$. Ngoài ra $t_0 \le \sigma_j^2$, vì $|\lambda_1| \le \sigma_j$ và $\mu \le \sigma_j$, và $\sigma_j^2 \ge P$. Vậy $|\lambda_1|^2 + \mu^2 = f(t_0) \le f(\sigma_j^2) = \sigma_j^2 + \sigma_{j + 1}^2$.
:::
