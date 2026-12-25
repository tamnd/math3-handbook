---
title: "Định lý Kato và Rellich"
source: content/N12-spectral-theory/07-perturbation-theory/03-krel-kato-rellich.md
source_hash: "439309d5"
translator: agent
reviewed_by: ""
---

::: theorem thm:krel-kato-rellich (Định lý Kato-Rellich)
Cho $A$ tự liên hợp, và cho $B$ đối xứng và $A$-bị chặn với cận tương đối nhỏ hơn $1$, tức là @eq:krel-relative đúng với một $a < 1$ nào đó.

1. $A + B$, với miền xác định $D(A)$, là tự liên hợp.
2. Nếu $D$ là một lõi của $A$ thì $A + B$ trên $D$ là tự liên hợp cốt yếu, với bao đóng là $A + B$ của phần 1.
3. Nếu $A \ge m$, tức là $\langle x, A x \rangle \ge m \lVert x \rVert^2$ trên $D(A)$, thì $A + B \ge m - \frac{a|m| + b}{1 - a}$.
:::

Đây là **định lý Kato-Rellich**. Điều kiện $a < 1$ không thể làm yếu thành $a = 1$: $B = -A$ có cận tương đối $1$, và $A + B = 0$ trên $D(A)$ không đóng khi $A$ không bị chặn.

::: proof
*Phần 1.* $A + B$ đối xứng trên miền xác định trù mật $D(A)$, vì $A$ và $B$ đều đối xứng. Theo @prop:krel-relative-resolvent có một $\mu > 0$ sao cho $\lVert B (A \mp i\mu)^{-1} \rVert \le c < 1$ với cả hai dấu. Khi đó $I + B (A \mp i\mu)^{-1}$ khả nghịch trên $\mathcal{H}$ theo chuỗi Neumann, và
$$ A + B \mp i\mu = \big( I + B (A \mp i\mu)^{-1} \big) (A \mp i\mu) $$
ánh xạ $D(A)$ lên $\mathcal{H}$. Vậy $\mu^{-1}(A + B)$ đối xứng với $\operatorname{ran}(\mu^{-1}(A + B) \mp i) = \mathcal{H}$, nên nó tự liên hợp theo @thm:sadj-basic-criterion, và $A + B$ cũng vậy.

*Phần 2.* Với $x \in D(A)$, chọn $x_n \in D$ sao cho $x_n \to x$ và $A x_n \to A x$. Theo @eq:krel-relative, $B x_n \to B x$, nên $(A + B) x_n \to (A + B) x$. Vậy bao đóng của $A + B$ trên $D$ chứa $A + B$ trên $D(A)$, là toán tử đóng theo phần 1, và hai toán tử bằng nhau.

*Phần 3.* Vì $\lVert A x \rVert \le \lVert (A - m) x \rVert + |m| \lVert x \rVert$, @eq:krel-relative đúng cho $B$ và $A' = A - m \ge 0$ với $a$ và $b' = a|m| + b$. Với $\lambda < 0$, phép tính hàm cho $\lVert A' (A' - \lambda)^{-1} \rVert \le \sup_{t \ge 0} \frac{t}{t - \lambda} \le 1$ và $\lVert (A' - \lambda)^{-1} \rVert \le \frac{1}{|\lambda|}$ (@prop:ston-calculus-rules). Vậy
$$ \lVert B (A' - \lambda)^{-1} \rVert \le a + \frac{b'}{|\lambda|} < 1 \qquad \text{với } \lambda < -\frac{b'}{1 - a} . $$
Với các $\lambda$ như vậy, $A' + B - \lambda = (I + B (A' - \lambda)^{-1})(A' - \lambda)$ là một song ánh từ $D(A)$ lên $\mathcal{H}$, với nghịch đảo bị chặn. Vậy $\sigma(A' + B) \subset [-\frac{b'}{1 - a}, \infty)$, và $\langle x, (A' + B) x \rangle = \int \lambda \, d\mu_x \ge -\frac{b'}{1 - a} \lVert x \rVert^2$ với các độ đo phổ $\mu_x$ của $A' + B$ (@prop:spub-integral). Cộng thêm $m$, ta được phần 3.
:::

## Định lý Kato

Với $-\Delta + V$, ta cần đánh giá $\lVert V u \rVert$ qua $\lVert \Delta u \rVert$. Trong ba chiều, các hàm trong $H^2$ bị chặn.

::: lemma lem:krel-sobolev-infinity (Các hàm bị chặn trong $H^2(\mathbb{R}^3)$)
Mọi $u \in H^2(\mathbb{R}^3)$ có $\hat u \in L^1(\mathbb{R}^3)$, nên $u$ bằng hầu khắp nơi một hàm liên tục bị chặn. Với mọi $a > 0$,
$$ \lVert u \rVert_\infty \le a \lVert \Delta u \rVert + \frac{1}{64 \pi^2 a^3} \lVert u \rVert . $$ {#eq:krel-sobolev-infinity}
:::

Tính liên tục là trường hợp $s = 2 > \frac32$ của @thm:tdis-sobolev-embedding. Điểm mới là $a$ có thể nhỏ tùy ý; @exr:krel-sobolev-infinity chứng minh @eq:krel-sobolev-infinity bằng bất đẳng thức Cauchy-Schwarz cho $\int |\hat u|$.

::: theorem thm:krel-kato (Định lý Kato)
Cho $V = V_1 + V_2$ là thực, với $V_1 \in L^2(\mathbb{R}^3)$ và $V_2 \in L^\infty(\mathbb{R}^3)$. Khi đó $V$ có cận tương đối $0$ đối với $H_0 = -\Delta$, và $H = -\Delta + V$ tự liên hợp trên $H^2(\mathbb{R}^3)$, tự liên hợp cốt yếu trên $C_c^\infty(\mathbb{R}^3)$, và bị chặn dưới.
:::

::: proof
Với $u \in H^2(\mathbb{R}^3)$, @lem:krel-sobolev-infinity cho $V_1 u \in L^2$, và
$$ \lVert V u \rVert \le \lVert V_1 \rVert_2 \lVert u \rVert_\infty + \lVert V_2 \rVert_\infty \lVert u \rVert \le a \lVert V_1 \rVert_2 \lVert \Delta u \rVert + \Big( \frac{\lVert V_1 \rVert_2}{64 \pi^2 a^3} + \lVert V_2 \rVert_\infty \Big) \lVert u \rVert $$ {#eq:krel-kato-bound}
với mọi $a > 0$. Vậy $H^2 \subset D(M_V)$ và cận tương đối của $M_V$ là $0$. $M_V$ đối xứng vì $V$ thực, $H_0$ tự liên hợp trên $H^2$ (@prop:sadj-laplacian), và $C_c^\infty$ là một lõi của nó (@prop:ubd-laplacian-core). Định lý Kato-Rellich cho phần còn lại, với $m = 0$.
:::

Đây là **định lý Kato về toán tử Schrödinger**. @exr:krel-atoms mở rộng nó cho các nguyên tử trong $\mathbb{R}^{3N}$, như trong bài báo của Kato.

::: example ex:krel-hydrogen (Hiđrô)
Tách $V = -1/|x|$ tại bán kính $1$: $V_1 = V \chi_{\{|x| < 1\}}$ và $V_2 = V \chi_{\{|x| \ge 1\}}$ (@fig:krel-split). Theo tọa độ cực, $\lVert V_1 \rVert_2^2 = 4\pi \int_0^1 r^{-2} r^2 \, dr = 4\pi$, và $\lVert V_2 \rVert_\infty = 1$. Vậy toán tử hiđrô @eq:krel-hydrogen là tự liên hợp cốt yếu, và bao đóng của nó là $-\Delta - 1/|x|$ trên $H^2(\mathbb{R}^3)$.

Để có một cận dưới, lấy hệ số $\frac12$ trước $\lVert \Delta u \rVert$, tức là $a \lVert V_1 \rVert_2 = 2\sqrt\pi \, a = \frac12$ trong @eq:krel-kato-bound. Khi đó $64 \pi^2 a^3 = \sqrt\pi$, nên $b = \frac{2\sqrt\pi}{\sqrt\pi} + 1 = 3$, và phần 3 của @thm:krel-kato-rellich cho $H \ge -\frac{3}{1/2} = -6$. Cận dưới thật sự là $-\frac14$ (Chương 10). Phương pháp này cho một cận, không cho hằng số tốt nhất.
:::

::: figure fig:krel-split {fig=n12-krel-split width=0.95}
(a) Hai phần của $V = -1/r$ trong @ex:krel-hydrogen: $V_1$ trên $r < 1$, và phần còn lại bị chặn $V_2$. (b) Bình phương của $V_1$ theo $r$ với trọng số $4\pi r^2$ của tọa độ cực, là hằng số $4\pi$; diện tích của nó là $\lVert V_1 \rVert_2^2 = 4\pi$.
:::

::: check chk:krel-kato-rellich
1. Tách $V = -1/|x|$ tại bán kính $R$ thay cho $1$. Tìm $\lVert V_1 \rVert_2$ và $\lVert V_2 \rVert_\infty$.
2. Cho $A$ tự liên hợp và $B$ bị chặn và đối xứng. Phần 3 cho $a$ và $b$ nào, và đó có phải là cận $A + B \ge m - \lVert B \rVert$ không?
:::
