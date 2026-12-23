---
title: "Gần mọi xích đạo"
source: content/P8-high-dimensional-probability/03-concentration/01-cms-opening.md
source_hash: "ed16e90f"
translator: agent
reviewed_by: ""
---

Phần của mặt cầu nằm xa một xích đạo lớn đến mức nào? Một **chỏm cầu** là tập các điểm $\xi$ của $S^{n-1}$ có $\langle \xi, u \rangle \ge \varepsilon$, với $u$ là một vectơ đơn vị và $\varepsilon \in [0, 1]$ là một số. Vectơ $u$ là tâm của chỏm cầu, và $\varepsilon = 0$ cho một nửa mặt cầu.

Theo @eq:rvd-sphere-tail, tổng độ đo của hai chỏm cầu đối nhau không vượt quá $2 e^{-3n\varepsilon^2/8}$. Phép so sánh hai thể tích cho một số mũ tốt hơn.

::: proposition prop:cms-cap (Độ đo của một chỏm cầu) {lean="none: Mathlib có độ đo mặt nhưng không có chỏm cầu"}
Cho $n \ge 1$, cho $u \in \mathbb{R}^n$ là một vectơ đơn vị, và cho $0 \le \varepsilon \le 1$. Khi đó
$$ \sigma_{n-1}\big( \{ \xi \in S^{n-1} : \langle \xi, u \rangle \ge \varepsilon \} \big) \le e^{-n \varepsilon^2 / 2} . $$ {#eq:cms-cap}
:::

Độ đo của một tập $A \subseteq S^{n-1}$ là tỉ lệ thể tích mà hình nón dựng trên $A$ chiếm trong hình cầu đơn vị. @fig:cms-cap cho thấy hình nón này nằm gọn trong một hình cầu có bán kính nhỏ hơn. Trong số chiều cao, thể tích của hình cầu đó nhỏ hơn rất nhiều.

::: figure fig:cms-cap {fig=p8-cms-cap width=0.62}
Chỏm cầu $\langle \xi, u \rangle \ge \varepsilon$ với $\varepsilon = 0.45$ (nét đậm) và hình nón dựng trên nó (tô màu). Mũi tên là $u$. Dây cung màu xám nối hai đầu mút của chỏm cầu. Hình nón nằm trong hình cầu tâm $\varepsilon u$, bán kính $\sqrt{1 - \varepsilon^2} = 0.893$ (nét đứt), và biên của hình cầu này đi qua hai đầu mút đó.
:::

::: proof
Với $\varepsilon = 0$, cận bằng $1$. Cho $\varepsilon > 0$, gọi $A$ là chỏm cầu, và gọi $K = \{ r\xi : 0 < r \le 1, \ \xi \in A \}$ là hình nón dựng trên nó. Theo định nghĩa của độ đo mặt (@def:cvar-surface-measure), $\sigma_{n-1}(A)$ là thể tích của $K$ chia cho thể tích của hình cầu đơn vị. Ta sẽ tìm một hình cầu bán kính $\rho$ chứa $K$. Khi đó $\sigma_{n-1}(A) \le \rho^n$.

*Trường hợp $\varepsilon \le 1/\sqrt2$.* Lấy hình cầu tâm $\varepsilon u$, bán kính $\rho = \sqrt{1 - \varepsilon^2}$. Với $x = r\xi$ trong $K$,
$$ \lvert x - \varepsilon u \rvert^2 = r^2 - 2 r \varepsilon \langle \xi, u \rangle + \varepsilon^2 \le r^2 - 2 r \varepsilon^2 + \varepsilon^2 . $$
Vế phải là một hàm lồi của $r$, nên trên $[0, 1]$ nó không vượt quá số lớn hơn trong hai giá trị tại hai đầu mút. Hai giá trị này là $\varepsilon^2$ và $1 - \varepsilon^2$, và ở đây $\varepsilon^2 \le 1 - \varepsilon^2$. Vậy $K$ nằm trong hình cầu, và $\sigma_{n-1}(A) \le (1 - \varepsilon^2)^{n/2} \le e^{-n\varepsilon^2/2}$.

*Trường hợp $\varepsilon > 1/\sqrt2$.* Lấy hình cầu tâm $u/(2\varepsilon)$, bán kính $\rho = 1/(2\varepsilon)$. Với $x = r\xi$ trong $K$,
$$ \Big\lvert x - \frac{u}{2\varepsilon} \Big\rvert^2 = r^2 - \frac{r}{\varepsilon} \langle \xi, u \rangle + \frac{1}{4\varepsilon^2} \le r^2 - r + \frac{1}{4\varepsilon^2} \le \frac{1}{4\varepsilon^2} . $$
Vậy $\sigma_{n-1}(A) \le (2\varepsilon)^{-n}$. Hàm $\log(2\varepsilon) - \varepsilon^2/2$ tăng trên $(0, 1]$, và tại $1/\sqrt2$ hàm này bằng $\frac12 \log 2 - \frac14 > 0$. Do đó $(2\varepsilon)^{-n} \le e^{-n\varepsilon^2/2}$.
:::

::: example ex:cms-band (Độ đo của đới cầu)
Hai chỏm cầu đối nhau cho $\sigma_{n-1}(\lvert x_1 \rvert \le \varepsilon) \ge 1 - 2e^{-n\varepsilon^2/2}$. Với $\varepsilon = \frac1{10}$, hàm `Band` của @sec:cms-computing tính chính độ đo này.

| $n$ | $3$ | $30$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- | --- | --- |
| độ đo của đới cầu | $0.100$ | $0.408$ | $0.680$ | $0.998$ | $1 - 1.2 \cdot 10^{-23}$ |
| $1 - 2e^{-n/200}$ | $-0.97$ | $-0.72$ | $-0.21$ | $0.987$ | $1 - 3.9 \cdot 10^{-22}$ |

Cận này chỉ cho thông tin khi $n \varepsilon^2 > 2 \log 2$, ở đây là khi $n > 138$. Trong số chiều $3$, độ đo đúng bằng $\varepsilon$, theo định lý Archimedes về các đới cầu (@exr:cms-archimedes).
:::

Theo @prop:rvd-gallery, $\mathbb{E} \, \theta_1^2 = \frac1n$. Vậy một điểm điển hình có độ cao cỡ $1/\sqrt n$, và một đới cầu có bề rộng cố định là rất rộng so với cỡ này khi $n$ lớn.

Không có xích đạo nào đặc biệt. Với các vectơ đơn vị $u_1, \ldots, u_N$, cận hợp cho thấy $\theta$ nằm trong cả $N$ đới cầu $\lvert \langle \xi, u_j \rangle \rvert \le \varepsilon$ với xác suất ít nhất là $1 - 2N e^{-n\varepsilon^2/2}$. Với $\varepsilon < 1$, không có điểm $\theta$ nào nằm đồng thời trong các đới cầu của mọi $u$, vì $u = \theta$ có $\langle \theta, u \rangle = 1$.

::: check chk:cms-opening
1. @eq:cms-cap cho biết điều gì với $n = 1$, và độ đo của chỏm cầu là bao nhiêu?
2. Với những $n$ nào thì @eq:cms-cap cho một cận không vượt quá $10^{-6}$ đối với chỏm cầu có $\varepsilon = \frac1{10}$?
3. Vì sao hình cầu thứ nhất trong chứng minh không chứa hình nón khi $\varepsilon > 1/\sqrt2$?
:::
