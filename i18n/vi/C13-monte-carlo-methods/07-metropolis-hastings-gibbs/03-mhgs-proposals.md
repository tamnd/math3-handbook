---
title: "Đề xuất bước ngẫu nhiên và đề xuất độc lập"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/03-mhgs-proposals.md
source_hash: "7b19612b"
translator: agent
reviewed_by: ""
---

@thm:mhgs-detailed-balance đúng với mọi đề xuất, nên nó không nói gì về việc chọn đề xuất. Hai lựa chọn bao quát phần lớn các ứng dụng. Một đề xuất bước ngẫu nhiên đi một quãng ngắn từ điểm hiện tại. Một đề xuất độc lập rút một điểm mới từ một phân phối cố định, bất kể điểm hiện tại là gì. Trong mục này $E = \mathbb{R}^d$ hoặc một tập con đo được của nó, và $\lambda$ là độ đo Lebesgue.

## Metropolis bước ngẫu nhiên

::: definition def:mhgs-random-walk-metropolis (Metropolis bước ngẫu nhiên) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Cho $g$ là một mật độ xác suất trên $\mathbb{R}^d$ sao cho $g(-z) = g(z)$ với mọi $z$. Xích Metropolis-Hastings với hạch đề xuất $q(x, y) = g(y - x)$ là **Metropolis bước ngẫu nhiên** với mật độ bước $g$.
:::

Ở đây $q(y, x) = g(x - y) = g(y - x) = q(x, y)$, nên đề xuất bị triệt tiêu trong @eq:mhgs-alpha. Với $\pi(x) > 0$ và $g(y - x) > 0$,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{\pi(y)}{\pi(x)} \Bigr) . $$
Xích của @sec:mhgs-opening là [[random-walk-metropolis|Metropolis bước ngẫu nhiên]] với mật độ bước chuẩn có ma trận hiệp phương sai $h^2 I$. Trong Chương 6, một mật độ bị chặn dưới đã cho các tập nhỏ của xích AR(1) (@prop:gssc-ar1-small). Với Metropolis bước ngẫu nhiên, cùng ý tưởng đó dùng được, với thêm một bước: các lần loại bỏ có thể làm mật độ của $P(x, \cdot)$ nhỏ, nên ta cũng cần các cận của $\pi$.

::: proposition prop:mhgs-rwm-irreducible (Metropolis bước ngẫu nhiên đến được mọi tập) {lean="none: Mathlib has no Metropolis-Hastings kernel and no small sets"}
Cho $\pi$ là một mật độ xác suất liên tục trên $\mathbb{R}^d$ sao cho $\pi(x) > 0$ với mọi $x$. Cho $g$ là một mật độ bước đối xứng, và cho $c > 0$ và $\delta > 0$ sao cho $g(z) \ge c$ với $|z| < \delta$. Khi đó Metropolis bước ngẫu nhiên là $\lambda$-tối giản và không tuần hoàn. Mỗi tập compact $K$ là nhỏ. Nếu $K \subseteq B(0, \rho_0)$ với một $\rho_0 > 0$, thì $K$ là $(m, \varepsilon, \nu)$-nhỏ. Ở đây $m$ là số nguyên nhỏ nhất với $m > 4 \rho_0 / \delta$, $\nu$ là phân phối đều trên $B(0, \rho_0)$, và $\varepsilon > 0$ là một hằng số nào đó.
:::

::: proof
Cố định $\rho_0 > 0$ và số nguyên $m$ của phát biểu, và cho $K'$ là hình cầu đóng bán kính $\rho_0 + m\delta/2$ tâm $0$. Nó compact, và $\pi$ liên tục và dương, nên có $0 < m_0 \le M_0$ với $m_0 \le \pi \le M_0$ trên $K'$. Cho $p(x, y) = \alpha(x, y) g(y - x)$ là mật độ của phần di chuyển của $P(x, \cdot)$. Với $x, y \in K'$ và $|y - x| < \delta$,
$$ p(x, y) \ge c \min\Bigl( 1, \frac{m_0}{M_0} \Bigr) = c' . $$
Vì $P(x, dy) \ge p(x, y) \, dy$, phép quy nạp theo $k$ và định lý Tonelli cho $P^k(x, B) \ge \int_B p^{(k)}(x, y) \, dy$, trong đó $p^{(1)} = p$ và $p^{(k+1)}(x, y) = \int p^{(k)}(x, z) p(z, y) \, dz$.

*Khẳng định.* Cho $c_1 = c'$ và $c_{k+1} = c_k c' \lambda(B(0, \delta/4))$. Với $x \in B(0, \rho_0)$, $1 \le k \le m$ và $|y - x| < k\delta/2$, ta có $p^{(k)}(x, y) \ge c_k$. Với $k = 1$, đây là cận của $p$, vì $x$ và $y$ nằm trong $K'$. Giả sử khẳng định đúng với một $k < m$ nào đó, và cho $|y - x| = t < (k+1)\delta/2$. Chọn điểm $w$ trên đoạn thẳng từ $x$ tới $y$ ở khoảng cách $s = \max(0, t - 3\delta/4)$ từ $x$. Khi đó $s \le k\delta/2 - \delta/4$, nên hình cầu $B(w, \delta/4)$ nằm trong $B(x, k\delta/2)$. Nó cũng nằm trong $B(y, \delta)$, vì $t - s + \delta/4 \le \delta$. Với $z$ trong hình cầu này, $p^{(k)}(x, z) \ge c_k$ theo khẳng định, và $p(z, y) \ge c'$, vì $z$ và $y$ nằm trong $K'$ và $|y - z| < \delta$. Vậy $p^{(k+1)}(x, y) \ge c_k c' \lambda(B(0, \delta/4)) = c_{k+1}$.

*Các tập nhỏ.* Cho $x \in K$ và $y \in B(0, \rho_0)$. Khi đó $|y - x| < 2\rho_0 < m\delta/2$, nên $p^{(m)}(x, y) \ge c_m$, và với mọi tập Borel $B$,
$$ P^m(x, B) \ge c_m \lambda\bigl( B \cap B(0, \rho_0) \bigr) = \varepsilon \, \nu(B) , \qquad \varepsilon = c_m \lambda\bigl( B(0, \rho_0) \bigr) . $$
Đây là @eq:gssc-minorization.

*Tính tối giản.* Cho $\lambda(A) > 0$ và $x \in \mathbb{R}^d$. Chọn $\rho_0 > |x|$ đủ lớn để $\lambda(A \cap B(0, \rho_0)) > 0$. Cận của tập nhỏ với $K = \{x\}$ cho $P^m(x, A) > 0$ với $m \ge 1$. Vậy $P$ là $\lambda$-tối giản (@def:gssc-phi-irreducible).

*Tính không tuần hoàn.* Theo @thm:mhgs-detailed-balance, $\pi$ là một xác suất bất biến, nên @def:gssc-aperiodic áp dụng được. Giả sử $P$ tuần hoàn, với một chu kỳ tuần hoàn gồm các tập rời nhau $E_1, \ldots, E_k$ như trong định nghĩa đó, và đặt $E_{k+1} = E_1$. Vì $\pi(E_1) > 0$, có một điểm $x \in E_1$. Lấy $\rho_0 > |x| + \delta$ trong khẳng định. Với $|y - x| < \delta/2$, khẳng định cho $p^{(1)}(x, y) \ge c_1$ và $p^{(2)}(x, y) \ge c_2$. Ta có $P(x, E_2) = 1$, và $P^2(x, E_3) = \int P(x, dz) P(z, E_3) = 1$, vì $P(z, E_3) = 1$ với $z \in E_2$. Vậy
$$ c_1 \lambda\bigl( B(x, \delta/2) \setminus E_2 \bigr) \le P(x, E_2^c) = 0 , \qquad c_2 \lambda\bigl( B(x, \delta/2) \setminus E_3 \bigr) \le P^2(x, E_3^c) = 0 . $$
Do đó hầu mọi điểm của $B(x, \delta/2)$ nằm trong $E_2 \cap E_3$. Nhưng $E_2$ và $E_3$ rời nhau; với $k = 2$, $E_3 = E_1$. Điều này mâu thuẫn với $\lambda(B(x, \delta/2)) > 0$. Vậy $P$ không tuần hoàn.
:::

Chứng minh cho $m$ một cách tường minh nhưng cho một $\varepsilon$ kém, giảm nhanh theo $m$ và theo số chiều. Một hằng số loại này chứng minh rằng xích hoạt động. Nó không nói xích hoạt động nhanh đến đâu, và Chương 8 đo tốc độ theo những cách khác.

Mệnh đề cũng cho sự hội tụ, nếu ta chấp nhận hai kết quả được phát biểu không chứng minh. Vì $\pi > 0$, một xích $\lambda$-tối giản là $\pi$-tối giản. Tierney đã chứng minh rằng một xích Metropolis-Hastings $\pi$-tối giản là hồi quy Harris [@tierney1994, Corollary 2]. Khi đó @thm:gssc-orey cho $d_{TV}(P^n(x, \cdot), \pi) \to 0$ với mọi điểm xuất phát $x$. Với quả chuối và bước chuẩn, mọi điều này đều đúng: lấy $\delta = h$ và $c = e^{-1/2}/(2\pi h^2)$.

## Bộ lấy mẫu độc lập

::: definition def:mhgs-independence-sampler (Bộ lấy mẫu độc lập) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Cho $q$ là một mật độ xác suất trên $E$. Xích Metropolis-Hastings với hạch đề xuất $q(x, y) = q(y)$, không phụ thuộc vào $x$, là **bộ lấy mẫu độc lập** với đề xuất $q$.
:::

Các đề xuất của một [[independence-sampler|bộ lấy mẫu độc lập]] là độc lập cùng phân phối, nhưng xích thì không, vì một lần loại bỏ lặp lại điểm hiện tại. Nó giống lấy mẫu loại bỏ, và kết quả tiếp theo chỉ ra mối liên hệ. Cho $w = \pi / q$ trên tập nơi $q > 0$. Như trong lấy mẫu quan trọng, $w$ là *trọng số*.

::: proposition prop:mhgs-independence-form (Xác suất chấp nhận của bộ lấy mẫu độc lập) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Cho $q > 0$ ở mọi nơi $\pi > 0$. Với $x$ có $\pi(x) > 0$ và $y$ có $q(y) > 0$,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{w(y)}{w(x)} \Bigr) . $$ {#eq:mhgs-independence-alpha}
:::

::: proof
Vì $\pi(x) > 0$, cũng có $q(x) > 0$, nên $w(x) > 0$, và $\pi(x) q(x, y) = \pi(x) q(y) > 0$. Theo @eq:mhgs-alpha,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{\pi(y) q(x)}{\pi(x) q(y)} \Bigr) = \min\Bigl( 1, \frac{\pi(y)/q(y)}{\pi(x)/q(x)} \Bigr) = \min\Bigl( 1, \frac{w(y)}{w(x)} \Bigr) . $$
:::

Vậy xích hiếm khi rời một điểm có trọng số cao. Nếu $w \le M$ trên $\{\pi > 0\}$, thì $P(x, B) \ge \pi(B)/M$ với mọi $x$ và $B$ (@exr:gssc-independence-doeblin). Khi đó toàn bộ không gian là nhỏ với $m = 1$ và $\varepsilon = 1/M$, và định lý Doeblin (@thm:gssc-doeblin) chặn khoảng cách tới $\pi$ sau $n$ bước bởi $(1 - 1/M)^n$. Nếu $w$ không bị chặn, xích có thể ở lại một điểm có trọng số lớn trong một thời gian dài.

## Một mục tiêu gamma

Cho $\pi(x) = x e^{-x}$ trên $(0, \infty)$, phân phối gamma với kỳ vọng $2$. Lấy đề xuất mũ $q(y) = \beta e^{-\beta y}$ với một cường độ $\beta > 0$. Khi đó
$$ w(x) = \frac{x \, e^{-(1 - \beta) x}}{\beta} . $$
Với $\beta = 1/2$, $w(x) = 2x e^{-x/2}$ có giá trị lớn nhất $M = 4/e = 1.4715$ tại $x = 2$. Vậy $P(x, \cdot) \ge \varepsilon \pi$ với $\varepsilon = e/4 = 0.6796$, từ mọi điểm xuất phát. Với $\beta = 2$, đề xuất có kỳ vọng $1/2$ và một đuôi mỏng, và $w(x) = x e^{x}/2$ không bị chặn. Xác suất loại bỏ $r(x)$ tiến tới $1$ khi $x \to \infty$. Chương trình tính được $r(2) = 0.9013$, $r(5) = 0.9974$ và $r(8) = 0.999916$. Từ $x = 8$, xích ở lại trung bình khoảng $11944$ bước.

Chương trình chạy $10^5$ bước của cả hai xích từ $x = 1$ với hạt giống $(2026, 73)$.

| Cường độ $\beta$ | Tỉ lệ chấp nhận | Trung bình | Sai số chuẩn | Lần ở lâu nhất |
| --- | --- | --- | --- | --- |
| $1/2$ | $0.758$ | $2.007$ | $0.006$ | $9$ |
| $2$ | $0.216$ | $2.028$ | $0.093$ | $1486$ |

Theo phương pháp trung bình theo lô với $50$ lô, các tỉ lệ chấp nhận có các sai số chuẩn $0.0015$ và $0.0072$, và các trung bình có các sai số chuẩn trong bảng. Cả hai trung bình đều gần $2$, nhưng sai số chuẩn với $\beta = 2$ lớn gấp mười lăm lần. Xích với $\beta = 2$ vẫn $\pi$-bất biến và vẫn hội tụ. Nó dành phần lớn thời gian trong phần chính của $\pi$, nơi nó di chuyển, rồi nó ngồi yên tại một điểm ở đuôi trong một thời gian dài. Dưới $\pi$, tập $(8, \infty)$ có khối lượng $9e^{-8} = 0.0030$, nên một quỹ đạo $10^5$ bước sẽ ở đó khoảng $300$ bước. Một lần đến đó kéo dài hàng nghìn bước. Một vài lần ở lâu chi phối các ước lượng, và sai số theo trung bình theo lô có thể quá nhỏ. @fig:mhgs-trace cho thấy cả hai quỹ đạo.

::: check chk:mhgs-proposals

1. Với Metropolis bước ngẫu nhiên có $g$ là mật độ đều trên $[-1, 1]$ và $\pi$ là mật độ chuẩn tắc, $\alpha(0, y)$ bằng bao nhiêu?
2. Trong @prop:mhgs-rwm-irreducible, cho $d = 1$, $\delta = 1$ và $K = [-3, 3]$. Chứng minh cho giá trị $m$ nào?
3. Với mục tiêu gamma và $\beta = 1$, hãy tính $w$. Vì sao xích không rời khỏi được các giá trị $x$ lớn?
:::
