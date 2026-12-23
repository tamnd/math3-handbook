---
title: "Lời giải"
source: content/P8-high-dimensional-probability/05-entropy-method/solutions.md
source_hash: "3eb8a5ac"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsi-opening
1. Tích là một dấu ngẫu nhiên, nên $\operatorname{Var} f(X) = 1$. Khi một thừa số có giá trị cố định, tích vẫn là một dấu ngẫu nhiên, nên tổng là $1 + 1 = 2$.
2. Có thể có nhiều xích dài nhất, và điểm thứ $i$ không nhất thiết thuộc tất cả các xích đó.
:::

::: answer chk:lsi-poincare
1. $\operatorname{Var} g^2 = \mathbb{E}g^4 - 1 = 2$ và $\mathbb{E}(2g)^2 = 4$.
2. Chuẩn là một hàm $1$-Lipschitz, nên $\operatorname{Var} \lvert g \rvert \le 1$ trong mọi số chiều. Vì $\mathbb{E}\lvert g \rvert^2 = n$, điều này cho $\sqrt{n - 1} \le \mathbb{E}\lvert g \rvert \le \sqrt n$.
:::

::: answer chk:lsi-entropy
1. Với $F(\lambda) = \mathbb{E}e^{\lambda g_1} = e^{\lambda^2/2}$, ta có $\mathbb{E}[\lambda g_1 e^{\lambda g_1}] = \lambda F'(\lambda) = \lambda^2 F(\lambda)$. Vậy entropy là $\frac{\lambda^2}2 e^{\lambda^2/2}$.
2. Tại $T = \log(Y / \mathbb{E}Y)$, và ở đây biến này bị chặn.
:::

::: answer chk:lsi-relative
1. Cho $\nu$ là phân phối tập trung tại điểm $0$ và $\mu$ là phân phối của đồng xu cân đối. Khi đó $D(\nu \Vert \mu) = \log 2$, còn $\mu$ không có mật độ đối với $\nu$.
2. Với $f = c$, hai vế đều bằng $c$. Cận trên đúng của $c - D(\nu \Vert \mu)$ đạt được tại $\nu = \mu$.
:::

::: answer chk:lsi-gross
1. Kỳ vọng của $\mathbf{1}_A$ là $k 2^{-n}$, và $\operatorname{Ent}(\mathbf{1}_A) = k2^{-n} \log(2^n/k)$. Gọi $e$ là số các cạnh này. Mỗi cạnh được tính tại cả hai đầu, nên vế phải của @eq:lsi-cube là $\frac12 \cdot 2e \cdot 2^{-n}$. Vậy $e \ge k \log(2^n/k)$.
2. Sự hội tụ theo phân phối chỉ cho giới hạn của các kỳ vọng với các hàm liên tục bị chặn. Ngoài ra, hằng số $C'$ cần các đạo hàm bị chặn.
:::

::: answer chk:lsi-herbst
1. Cận là $e^{-t^2/2}$ với mọi $n$. Cận này nhỏ hơn $0.01$ khi $t > \sqrt{2 \log 100} = 3.03$.
2. Nếu $F(\lambda) = \infty$ thì vế phải của giả thiết là $\infty$, nên giả thiết không cho biết gì. Ta cũng cần đạo hàm $F'$.
:::

::: answer chk:lsi-self-bounding
1. Gọi $f_i$ là tổng khi bỏ $x_i$. Khi đó $f - f_i = x_i \in [0, 1]$, và tổng của các hiệu này là $f$. Vậy @eq:lsi-self-bounding-tails đúng với $m = \sum \mathbb{E}X_i$.
2. Có. Gọi $f_i$ là số lớn nhất trong các số còn lại, và đặt $f_i = 0$ khi $n = 1$. Có không quá một hiệu $f - f_i$ dương, và hiệu này không vượt quá $f \le 1$.
:::

::: answer chk:lsi-transport
1. Ghép cặp duy nhất là phân phối tập trung tại điểm $(x, y)$, nên $W_1 = d(x, y)$.
2. Với mỗi ghép cặp $\pi$, bất đẳng thức Cauchy-Schwarz cho $\big( \int \lvert x - y \rvert \, d\pi \big)^2 \le \int \lvert x - y \rvert^2 d\pi$. Lấy cận dưới đúng.
:::

::: answer chk:lsi-computing
Entropy chỉ phụ thuộc vào $f^2$, và hai hàm có cùng bình phương.
:::

## Bài tập

::: solution exr:lsi-two-values
1. Ta có $\mathbb{E}[Y \log Y] = pa \log a$ và $\mathbb{E}Y = pa$, nên $\operatorname{Ent}(Y) = pa \log a - pa \log(pa) = pa \log \frac1p$.
2. Entropy $m \log \frac1p$ tiến tới $\infty$. Phương sai của $\sqrt Y$ là $pa - p^2a = m(1 - p) \le m$. Vậy entropy của một bình phương nhận ra các giá trị lớn hiếm gặp, còn phương sai thì không.
:::

::: solution exr:lsi-sum
Phương sai của tổng các biến độc lập bằng tổng các phương sai, nên $\operatorname{Var} f(X) = \sum \operatorname{Var} u_i(X_i)$. Nếu cố định mọi tọa độ trừ $X_i$ thì các số hạng khác là hằng số, và $\operatorname{Var}^{(i)} f(X) = \operatorname{Var} u_i(X_i)$.
:::

::: solution exr:lsi-normal-laws
Lôgarit của mật độ của $\nu$ đối với $\mu$ là $(a - b)x - \frac12(a^2 - b^2)$. Kỳ vọng của nó đối với $N(a, 1)$ là $(a - b)a - \frac12(a^2 - b^2) = \frac12(a - b)^2$. Cặp $(g_1 + a, g_1 + b)$ là một ghép cặp có chi phí $\lvert a - b \rvert$. Không ghép cặp nào có chi phí nhỏ hơn, vì $\mathbb{E}\lvert X - Y \rvert \ge \lvert \mathbb{E}X - \mathbb{E}Y \rvert$. Hai lập luận này cũng cho $W_2(\nu, \mu)^2 = (a - b)^2 = 2D(\nu \Vert \mu)$, nên trong @eq:lsi-otto-villani đẳng thức xảy ra.
:::

::: solution exr:lsi-quadratic
Vì $\operatorname{Var} g = 1$, $\operatorname{Var} g^2 = 2$ và $\mathbb{E}g^3 = 0$, phương sai là $\alpha^2 + 2\beta^2$. Vế phải là $\mathbb{E}(\alpha + 2\beta g)^2 = \alpha^2 + 4\beta^2$. Hai vế chỉ bằng nhau khi $\beta = 0$.
:::

::: solution exr:lsi-two-points
1. Vế trái chỉ phụ thuộc vào $\lvert a \rvert$ và $\lvert b \rvert$, và $\lvert \lvert a \rvert - \lvert b \rvert \rvert \le \lvert a - b \rvert$. Hai vế đều đối xứng theo $a$ và $b$, và đều liên tục, nên trường hợp $b = 0$ suy ra từ trường hợp $b > 0$.
2. Đặt $q = \frac12(a^2 + b^2)$. Khi đó $\operatorname{Ent} = \frac12(a^2 \log a^2 + b^2 \log b^2) - q \log q$, và $\frac{dq}{da} = a$. Vậy đạo hàm của entropy là $a \log a^2 + a - a \log q - a = a \log u$ với $u = a^2/q$. Do đó $h'(a) = a - b - a \log u$, và với $\frac{du}{da} = \frac{2a}q - \frac{a^3}{q^2} = \frac ua(2 - u)$, ta có
$$ h''(a) = 1 - \log u - (2 - u) = u - 1 - \log u \ge 0 . $$
Khi $a = b$, ta có $u = 1$ và $h = h' = 0$. Vậy $h$ lồi trên $[b, \infty)$ và $h \ge 0$.
3. Khi $a > b > 0$, ta có $u > 1$ và $h'' > 0$, nên $h(a) > 0$. Khi $a > b = 0$, hai vế là $\frac12a^2 \log 2$ và $\frac12a^2$. Trong trường hợp chung, đẳng thức đòi hỏi $\lvert a \rvert = \lvert b \rvert$ và $\lvert a - b \rvert = 0$.
:::

::: solution exr:lsi-poincare-from-log
Gradient và phương sai không đổi khi ta trừ đi một hằng số, nên có thể giả sử $\mathbb{E}f(Y) = 0$. Khi $x$ nhỏ, ta có $(1 + x)^2 \log (1 + x)^2 = 2x + 3x^2 + O(\lvert x \rvert^3)$. Với $x = sf(Y)$ và $f$ bị chặn, kỳ vọng của biểu thức này là $3s^2 \, \mathbb{E}f(Y)^2 + O(s^3)$. Kỳ vọng của $(1 + sf(Y))^2$ là $1 + s^2 \, \mathbb{E}f(Y)^2$, và $y \log y = (y - 1) + O((y - 1)^2)$ khi $y$ gần $1$. Vậy
$$ \operatorname{Ent}\big( (1 + sf(Y))^2 \big) = 2s^2 \, \mathbb{E}f(Y)^2 + O(s^3) \le 2v s^2 \, \mathbb{E}\lvert \nabla f(Y) \rvert^2 . $$
Chia cho $2s^2$ rồi cho $s \to 0$.
:::

::: solution exr:lsi-variational
Đặt $\ell = \log \int e^f d\mu$ và $T = f - \ell$. Khi đó $T$ bị chặn và $\int e^T d\mu = 1$. Nếu $D(\nu \Vert \mu) = \infty$ thì biểu thức là $-\infty$. Nếu không, $\nu$ có một mật độ $h$, và @thm:lsi-entropy-dual cho $\int f \, d\nu - \ell = \int hT \, d\mu \le \operatorname{Ent}_\mu(h) = D(\nu \Vert \mu)$. Với $h = e^T$, ta có $D(\nu \Vert \mu) = \int T \, d\nu = \int f \, d\nu - \ell$, nên đẳng thức xảy ra.
:::

::: solution exr:lsi-different-values
1. Gọi $N_i$ là số giá trị khác nhau khi bỏ $X_i$. Khi đó $N - N_i$ bằng $1$ nếu giá trị $X_i$ chỉ xuất hiện một lần, và bằng $0$ nếu không. Vậy $\sum (N - N_i)^2$ là số giá trị xuất hiện đúng một lần. Dùng @eq:lsi-leave-out.
2. Một giá trị vắng mặt với xác suất $(1 - \frac1m)^n$, nên $\mathbb{E}N = m - m(1 - \frac1m)^n$. Cận là $n(1 - \frac1m)^{n-1}$, vì với mỗi $i$, xác suất để không biến nào khác có cùng giá trị với $X_i$ là $(1 - \frac1m)^{n-1}$. Với $m = n = 100$, hai số này là $63.4$ và $37.0$.
:::

::: solution exr:lsi-covariance
1. Đặt $A = \Sigma^{1/2}$ và $h(x) = f(Ax)$. Khi đó $\nabla h(x) = A^{\mathsf T} \nabla f(Ax)$ và $\lvert \nabla h(x) \rvert^2 = \langle AA^{\mathsf T} \nabla f(Ax), \nabla f(Ax) \rangle$. Áp dụng @thm:lsi-gauss cho $h$.
2. Hàm $h$ có hằng số Lipschitz $L \lVert A \rVert$, và $\lVert A \rVert^2 = \lVert \Sigma \rVert$. Theo @thm:lsi-herbst, xác suất của $f(Y) - \mathbb{E}f(Y) \ge t$ không vượt quá $\exp\big( -\frac{t^2}{2L^2 \lVert \Sigma \rVert} \big)$.
:::

::: solution exr:lsi-lean-sign
Tích phân đối với phân phối của một dấu bằng một nửa tổng của hai giá trị. Khi đó khẳng định là một đồng nhất thức cho hai số thực.

```lean
open MeasureTheory

example (f : ℝ → ℝ) (hf : Measurable f) :
    ProbabilityTheory.variance f
        ((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (f 1 - f (-1)) ^ 2 / 4 := by
  have h : ∀ (u : ℝ → ℝ) (a : ℝ), Integrable u ((1 / 2 : ENNReal) • Measure.dirac a) :=
    fun u a => (integrable_dirac (by simp)).smul_measure (by simp)
  have key : ∀ u : ℝ → ℝ, ∫ x, u x
        ∂((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (u 1 + u (-1)) / 2 := by
    intro u
    rw [integral_add_measure (h u 1) (h u (-1)), integral_smul_measure,
      integral_smul_measure, integral_dirac, integral_dirac]
    simp
    ring
  rw [ProbabilityTheory.variance_eq_integral hf.aemeasurable, key, key]
  ring
```
:::

::: solution exr:lsi-best-constant
1. Với hàm chỉ thị, thương là $\frac14 \log 4 = 0.347$. Với ba giá trị của $s$, thương lần lượt là $0.389$, $0.496$ và $0.49996$.
2. Lấy $200000$ hàm ngẫu nhiên có giá trị $1$ tại một đỉnh và có các giá trị độc lập, phân phối đều trong $[-1, 1]$ tại các đỉnh khác. Hàm tốt nhất có thương $0.4998$. Bốn giá trị của hàm này là $1$, $0.968$, $0.942$ và $0.911$. Các thương lớn ứng với các hàm gần như hằng số.
3. Theo @thm:lsi-cube, thương không vượt quá $\frac12$. Với $1 + sf$ và $\mathbb{E}f = 0$, lời giải của @exr:lsi-poincare-from-log cho $\operatorname{Ent} = 2s^2 \operatorname{Var} f + O(s^3)$. Với $f = x_1 + x_2$, ta có $\operatorname{Var} f = 2$ và $\Delta = 8s^2$, nên thương tiến tới $\frac12$. Cận trên đúng là $\frac12$. Nó không phải là giá trị lớn nhất, vì trong @lem:lsi-two-points đẳng thức chỉ xảy ra khi hai giá trị bằng nhau.
:::

::: solution exr:lsi-subadditivity
1. Gọi $N_i$ là số phần tử của $S_i$, và đặt $N = N_1 \cdots N_n$. Mật độ của $p$ đối với phân phối đều là $Y = Np$, có kỳ vọng $1$, và $\operatorname{Ent}(Y) = \sum_x p(x) \log (Np(x)) = \log N - H(X)$. Kỳ vọng của $Y$ theo tọa độ thứ $i$ là mật độ của $X^{(-i)}$ đối với phân phối đều trên tích các nhân tử còn lại. Vậy
$$ \mathbb{E} \operatorname{Ent}^{(i)}(Y) = \big( \log N - H(X) \big) - \big( \log \tfrac N{N_i} - H(X^{(-i)}) \big) = \log N_i - \big( H(X) - H(X^{(-i)}) \big) . $$
Lấy tổng theo $i$. Định lý cho $\log N - H(X) \le \log N - \sum_i (H(X) - H(X^{(-i)}))$.
2. Với $n = 2$, đây là $2H(X) - H(X_2) - H(X_1) \le H(X)$. Với $n$ lớn hơn, xem $(X_1, \ldots, X_{n-1})$ như một tọa độ rồi dùng quy nạp.
:::

::: solution exr:lsi-transport-product
Giả sử $D(\nu \Vert \mu) < \infty$. Như trong chứng minh của @thm:lsi-marton, gọi $\nu_k$ là phân phối của $x_k$ theo $\nu$ khi cho trước $x_1, \ldots, x_{k-1}$, và đặt $D_k = D(\nu_k \Vert \mu_k)$. Các ghép cặp của hai phân phối trên các tập hữu hạn tạo thành một tập compact, nên có một ghép cặp có chi phí nhỏ nhất. Ta dựng $(X, Y)$ theo từng bước: khi cho trước các tọa độ đã dựng, $(X_k, Y_k)$ có phân phối là một ghép cặp của $\nu_k$ và $\mu_k$ có chi phí nhỏ nhất. Khi đó $X$ có phân phối $\nu$ và $Y$ có phân phối $\mu$, và $\mathbb{E}d_k(X_k, Y_k) \le \mathbb{E}\sqrt{2vD_k}$. Theo bất đẳng thức Cauchy-Schwarz
$$ \mathbb{E} \sum_{k=1}^n d_k(X_k, Y_k) \le \sum_{k=1}^n \big( 2v \, \mathbb{E}D_k \big)^{1/2} \le \Big( 2nv \sum_{k=1}^n \mathbb{E}D_k \Big)^{1/2} = \big( 2nv \, D(\nu \Vert \mu) \big)^{1/2} . $$
:::

::: solution exr:lsi-convex-potential
1. Với $s \ge 0$, công thức Taylor cho $V(y + s) \ge V(y) + \sqrt\kappa \, bs + \frac\kappa2 s^2$. Đặt $r = \sqrt\kappa \, s$, ta được
$$ 1 - F(y) \le \frac{p(y)}{\sqrt\kappa} \int_0^\infty e^{-br - r^2/2} \, dr = \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(b)}{\varphi(b)} . $$
Tương tự, $V(y - s) \ge V(y) - \sqrt\kappa \, bs + \frac\kappa2 s^2$ cho cận thứ hai.
2. Tích phân trên cho thấy $\frac{1 - \Phi(b)}{\varphi(b)}$ giảm theo $b$, và do tính đối xứng, $\Phi/\varphi$ tăng. Đặt $y = T(x)$. Khi đó $F(y) = \Phi(x)$ và $T'(x) = \varphi(x)/p(y)$. Nếu $b \ge x$, cận thứ nhất cho $1 - \Phi(x) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(x)}{\varphi(x)}$, nên $\varphi(x) \le p(y)/\sqrt\kappa$. Nếu $b \le x$, cận thứ hai cho cùng kết quả.
3. Áp dụng @thm:lsi-gauss cho $f \circ T$ trên đường thẳng. Đạo hàm của hàm này tại $g_1$ có bình phương $f'(T(g_1))^2 \, T'(g_1)^2 \le \frac1\kappa f'(T(g_1))^2$.
:::

::: solution exr:lsi-exponential-law
Ta có $\int e^{ax} d\mu = \frac1{1 - a}$ và $\int ax \, e^{ax} d\mu = \frac a{(1 - a)^2}$. Vậy $\operatorname{Ent}_\mu(f^2) = \frac{1}{1 - a} \big( \frac a{1 - a} + \log(1 - a) \big)$ và $\int f'^2 d\mu = \frac{a^2}{4(1 - a)}$. Thương $\frac4{a^2} \big( \frac a{1 - a} + \log(1 - a) \big)$ tiến tới $\infty$ khi $a \to 1$.
:::

::: solution exr:lsi-hypercontractive
1. Vì $\lvert P_s f \rvert \le P_s \lvert f \rvert$, ta có thể lấy $f \ge 0$, rồi xét $f + \delta$ với $\delta \to 0$ để thấy rằng $f > 0$ là đủ. Khi đó $P_sf > 0$. Hàm $P_sf$ tuyến tính theo $f$, nên chỉ cần kiểm tra phương trình với các tích $f(x) = \prod_{i \in I} x_i$, vì các tích này sinh ra mọi hàm. Với các tích đó, $P_s f = e^{-s \lvert I \rvert} f$, và vế phải là $-\lvert I \rvert P_s f$.
2. Cho $a > b$. Khi đó $a^{q/2} - b^{q/2} = \frac q2 \int_b^a t^{q/2 - 1} dt$. Theo bất đẳng thức Cauchy-Schwarz, bình phương của số này không vượt quá $\frac{q^2}4 (a - b) \int_b^a t^{q-2} dt$, và đây là vế phải.
3. Đặt $\psi = \mathbb{E}u^q$, là một hàm của $s$. Khi đó $\psi' = q' \, \mathbb{E}[u^q \log u] + q \, \mathbb{E}[u^{q-1} \frac{du}{ds}]$. Vì $\log \lVert u \rVert_q = \frac1q \log \psi$, đạo hàm của nó nhân với $q^2 \psi$ là $q\psi' - q' \psi \log \psi$, và đây là công thức cần chứng minh. Việc đổi dấu thứ $i$ không làm thay đổi phân phối của $\varepsilon$. Vậy với $u = u(\varepsilon)$ và $u_i = u(\varepsilon^{(i)})$
$$ \mathbb{E}\Big[ u^{q-1} \frac{du}{ds} \Big] = -\frac14 \Theta , \qquad \Theta = \sum_{i=1}^n \mathbb{E}\big[ (u^{q-1} - u_i^{q-1})(u - u_i) \big] . $$
Theo @thm:lsi-cube áp dụng cho $u^{q/2}$ và phần 2, $\operatorname{Ent}(u^q) \le \frac{q^2}{8(q - 1)} \Theta$. Vì $q' = 2(q - 1)$, tổng không vượt quá $\frac{q^2}4 \Theta - \frac{q^2}4 \Theta = 0$. Vậy $\lVert P_sf \rVert_{q(s)}$ không tăng, và tại $s = 0$ nó bằng $\lVert f \rVert_p$.
:::

::: solution exr:lsi-gaussian-matrix
Viết $r_{ij} = g_{ij}$ với $i < j$ và $r_{ii} = \sqrt2 \, g_{ii}$, trong đó $g$ là một vectơ Gauss chuẩn tắc có $\frac12n(n + 1)$ tọa độ. Với hai vectơ $g$ và $g'$, các ma trận thỏa mãn
$$ \sum_{i,j} (r_{ij} - r_{ij}')^2 = 2 \sum_{i < j} (g_{ij} - g_{ij}')^2 + 2 \sum_i (g_{ii} - g_{ii}')^2 = 2 \lvert g - g' \rvert^2 . $$
Với một vectơ riêng đơn vị $v$ ứng với $\lambda_1(R)$, ta có $\lambda_1(R) - \lambda_1(R') \le v^{\mathsf T}(R - R')v$. Theo bất đẳng thức Cauchy-Schwarz, số này không vượt quá căn bậc hai của tổng trên. Vậy $\lambda_1$ là một hàm $\sqrt2$-Lipschitz của $g$. Dùng @thm:lsi-poincare và @thm:lsi-herbst.
:::

::: solution exr:lsi-superconcentration
1. Khi đổi dấu này, $S_1$ dịch chuyển $2m^{-1/2}$, và giá trị lớn nhất dịch chuyển không quá lượng này. Vậy $\lvert D \rvert \le m^{-1/2}$. Nếu $S_1 < \max_{k \ge 2} S_k - 2m^{-1/2}$ thì $S_1$ nhỏ hơn giá trị lớn nhất cả trước và sau khi đổi dấu, và $D = 0$.
2. Đặt $p = \mathbb{P}(D \ne 0)$ và giả sử $p > 0$. Khi đó $\lVert D \rVert_2^2 \le p/m$. Theo bất đẳng thức Cauchy-Schwarz, $\lVert D \rVert_1 \le \sqrt p \, \lVert D \rVert_2$, nên lôgarit ít nhất là $\frac12 \log \frac1p$. Số hạng này không vượt quá $\frac pm / (1 + \frac12 \log \frac1p)$, và biểu thức này tăng theo $p$. Do tính đối xứng, điều này cũng đúng với cả $nm$ dấu.
3. Theo định lý giới hạn trung tâm, $(S_1, \ldots, S_n)$ hội tụ theo phân phối đến $g$. Với phân phối của $g_1 - \max_{k \ge 2} g_k$, mỗi điểm đều có xác suất $0$, nên $p_m \to \mathbb{P}(g_1 \ge \max_{k \ge 2} g_k) = \frac1n$. Ngoài ra, $M$ hội tụ theo phân phối đến $\max_k g_k$, và $\mathbb{E}M^4 \le \sum_k \mathbb{E}S_k^4 \le 3n$. Vậy $\mathbb{E}M$ và $\mathbb{E}M^2$ cũng hội tụ (@prop:wconv-ui-means). Giới hạn thỏa mãn $\operatorname{Var} \max_k g_k \le C / (1 + \frac12 \log n) \le \frac{2C}{\log n}$.
:::
