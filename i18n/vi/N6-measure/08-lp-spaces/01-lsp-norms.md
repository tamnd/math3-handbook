---
title: "Độ lớn của một hàm"
source: content/N6-measure/08-lp-spaces/01-lsp-norms.md
source_hash: "231b3ead"
translator: agent
reviewed_by: ""
---

Trong chương này $(X, \mathcal{A}, \mu)$ là một không gian độ đo, và một hàm là một hàm đo được trên $X$ với giá trị trong $[-\infty, \infty]$. Hàm $f$ của @fig:lsp-opening có các độ lớn $\int |f|$ và $(\int f^2)^{1/2}$. Cùng một công thức dùng được với mọi lũy thừa $p \ge 1$.

## Các chuẩn $\lVert f \rVert_p$

::: definition def:lsp-norm (Chuẩn $L^p$)
Cho $1 \le p < \infty$. **Chuẩn $L^p$** của một hàm $f$ là
$$ \lVert f \rVert_p = \Big( \int |f|^p \, d\mu \Big)^{1/p} , $$
một số trong $[0, \infty]$, với $\infty^{1/p} = \infty$.
:::

Với hàm $f$ của @fig:lsp-opening, $\int |f|^p = \frac14 2^p + \frac34$. Vậy $\lVert f \rVert_1 = 1.25$, $\lVert f \rVert_2 \approx 1.323$, $\lVert f \rVert_4 \approx 1.476$ và $\lVert f \rVert_{10} \approx 1.742$. Khi $p$ tăng, các giá trị lớn của $|f|$ càng được tính nhiều hơn, và các chuẩn tăng dần về chiều cao $2$ (@exr:lsp-limit-infinity).

Chiều cao không nên nhìn thấy một tập không, vì một tập không không làm thay đổi tích phân. Vậy ta đo chiều cao sai khác một tập không.

::: definition def:lsp-ess-sup (Cận trên cốt yếu)
**Cận trên cốt yếu** của một hàm $f$ là
$$ \lVert f \rVert_\infty = \operatorname*{ess\,sup} |f| = \inf \{ M \ge 0 : |f| \le M \text{ hầu khắp nơi} \} , $$
với $\inf \varnothing = \infty$.
:::

Cận dưới đúng này đạt được: $|f| \le \lVert f \rVert_\infty$ hầu khắp nơi. Thật vậy, nếu $M = \lVert f \rVert_\infty < \infty$, tập $\{|f| > M\}$ là hợp của các tập không $\{|f| > M + \frac1k\}$ với $k \ge 1$. Chẳng hạn, hàm chỉ thị $\mathbf{1}_{\mathbb{Q}}$ trên $\mathbb{R}$ có cận trên đúng $1$, nhưng $\lVert \mathbf{1}_{\mathbb{Q}} \rVert_\infty = 0$, vì $\mathbb{Q}$ là một tập không.

## Độ đo đếm và các hình cầu đơn vị

Cho $\mu$ là độ đo đếm trên $\{1, 2\}$. Một hàm là một cặp $(x, y)$, và
$$ \lVert (x, y) \rVert_p = \big( |x|^p + |y|^p \big)^{1/p}, \qquad \lVert (x, y) \rVert_\infty = \max(|x|, |y|) , $$
vì tập không duy nhất là $\varnothing$. Trường hợp $p = 2$ là độ dài của một vectơ trong mặt phẳng. @fig:lsp-unit-balls vẽ các hình cầu đơn vị $\{\lVert (x, y) \rVert_p \le 1\}$.

::: figure fig:lsp-unit-balls {fig=n6-lsp-unit-balls width=0.7}
Các hình cầu đơn vị $\lVert (x, y) \rVert_p \le 1$ của mặt phẳng với $p = 1, 1.5, 2, 4$ và $\infty$, từ trong ra ngoài. Với $p = 1$ hình cầu là một hình vuông đứng trên một đỉnh, với $p = 2$ là hình tròn và với $p = \infty$ là hình vuông $[-1, 1]^2$. Các hình cầu lớn dần theo $p$.
:::

Độ đo đếm trên $\{1, \dots, n\}$ cho các chuẩn của $\mathbb{R}^n$ mà N2 đã dùng với $p = 1$ và $p = \infty$. Độ đo đếm trên $\mathbb{N}$ cho các dãy: $\lVert x \rVert_p = (\sum_k |x_k|^p)^{1/p}$, như trong không gian $\ell^p$ của N3, và $\lVert x \rVert_\infty = \sup_k |x_k|$.

## Các không gian $L^p$

::: definition def:lsp-space (Không gian $L^p$)
Cho $1 \le p \le \infty$. Gọi hai hàm là tương đương khi chúng bằng nhau hầu khắp nơi. **Không gian $L^p$** $L^p(\mu)$ là tập các lớp của các hàm $f$ với $\lVert f \rVert_p < \infty$.
:::

Các hàm tương đương có cùng chuẩn: với $p < \infty$ theo @prop:lint-zero-ae áp dụng cho $|f|^p$, và với $p = \infty$ vì các tập $\{|f| > M\}$ chỉ thay đổi một tập không. Như N3 đã làm với $L^1[a, b]$, ta coi một lớp như một hàm, và ta viết $f \in L^p$. Ta viết $L^p(\mathbb{R}^n)$ cho độ đo Lebesgue $m$ trên $\mathbb{R}^n$, và $L^p(E)$ cho $m$ trên một tập đo được $E$. Khi đó $L^1(\mu)$ là không gian các hàm khả tích (@def:lint-integrable), với $\lVert f \rVert_1 = \int |f| \, d\mu$.

Một hàm $f \in L^p$ hữu hạn hầu khắp nơi: với $p < \infty$ theo @prop:lint-finite-ae áp dụng cho $|f|^p$, và với $p = \infty$ vì $|f| \le \lVert f \rVert_\infty$ hầu khắp nơi. Vậy tổng $f + g$ của hai hàm thuộc $L^p$ xác định hầu khắp nơi. Nó thuộc $L^p$: với $p < \infty$,
$$ |f + g|^p \le \big( 2 \max(|f|, |g|) \big)^p \le 2^p \big( |f|^p + |g|^p \big) , $$ {#eq:lsp-sum-bound}
và với $p = \infty$, $|f + g| \le \lVert f \rVert_\infty + \lVert g \rVert_\infty$ hầu khắp nơi. Ngoài ra $\lVert c f \rVert_p = |c| \, \lVert f \rVert_p$. Vậy $L^p(\mu)$ là một không gian vectơ. Cuối cùng, $\lVert f \rVert_p = 0$ đúng khi $f = 0$ hầu khắp nơi (@prop:lint-zero-ae), nghĩa là khi $f$ là phần tử không của $L^p$. Bất đẳng thức tam giác là tính chất duy nhất của một chuẩn còn thiếu. @sec:lsp-holder chứng minh nó, và khi đó $L^p(\mu)$ là một không gian định chuẩn (@def:nsp-normed-space).

::: check chk:lsp-norms
1. Tìm $\lVert f \rVert_1$, $\lVert f \rVert_2$ và $\lVert f \rVert_\infty$ với $f(x) = x$ trên $[0, 1]$.
2. Với độ đo đếm trên $\{1, 2\}$, tìm ba chuẩn $\lVert (3, 4) \rVert_1$, $\lVert (3, 4) \rVert_2$ và $\lVert (3, 4) \rVert_\infty$.
3. Đổi $f(x) = x$ trên $[0, 1]$ thành giá trị $5$ tại $x = \frac12$. Vì sao $\lVert f \rVert_\infty$ vẫn là $1$?
:::
