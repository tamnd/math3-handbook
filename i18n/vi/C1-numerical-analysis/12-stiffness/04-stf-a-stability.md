---
title: "Tính A-ổn định và tính L-ổn định"
source: content/C1-numerical-analysis/12-stiffness/04-stf-a-stability.md
source_hash: "a0b38fd2"
translator: agent
reviewed_by: ""
---

Một bài toán cứng có các trị riêng $\lambda$ với phần thực âm lớn, và ta muốn chọn $h$ chỉ theo độ chính xác. Khi đó $h \lambda$ có thể nằm ở bất kỳ đâu trong nửa mặt phẳng trái, và phương pháp cần ổn định ở đó. Dahlquist đặt tên cho tính chất này năm 1963 [@dahlquist1963].

::: definition def:stf-a-stable (Phương pháp A-ổn định)
Một phương pháp là **A-ổn định** nếu miền ổn định tuyệt đối của nó chứa nửa mặt phẳng trái đóng:
$$ \mathbb{C}^{-} = \{ z \in \mathbb{C} : \operatorname{Re} z \le 0 \} \subseteq \mathcal{S} . $$
:::

::: lean def:stf-a-stable
:::

Theo @prop:stf-linear-system, một phương pháp Runge-Kutta A-ổn định áp dụng cho $y' = J y$, với $J$ chéo hóa được có các trị riêng thỏa $\operatorname{Re} \lambda_i \le 0$, cho $\lVert y_n \rVert_2 \le \kappa(V) \lVert y_0 \rVert_2$ với mọi $h > 0$. Cỡ bước không bị tính ổn định giới hạn.

## Phương pháp Euler ẩn và phương pháp hình thang

::: proposition prop:stf-trapezoid-a-stable (Hai phương pháp A-ổn định)
Phương pháp Euler ẩn và phương pháp hình thang là A-ổn định. Miền của phương pháp hình thang đúng bằng $\mathbb{C}^{-}$, và miền của phương pháp Euler ẩn là phần bên ngoài của hình tròn $\lvert z - 1 \rvert < 1$.
:::

::: proof
Với phương pháp Euler ẩn, $\lvert R(z) \rvert = 1/\lvert 1 - z \rvert \le 1$ khi và chỉ khi $\lvert z - 1 \rvert \ge 1$, và mọi $z$ với $\operatorname{Re} z \le 0$ đều có $\lvert z - 1 \rvert \ge 1$. Với phương pháp hình thang,
$$ \lvert R(z) \rvert = \frac{\lvert 2 + z \rvert}{\lvert 2 - z \rvert} = \frac{\lvert z - (-2) \rvert}{\lvert z - 2 \rvert} , $$
không quá 1 đúng khi $z$ gần $-2$ ít nhất bằng gần $2$, tức là khi $\operatorname{Re} z \le 0$.
:::

::: lean prop:stf-trapezoid-a-stable
:::

Các phương pháp hiện không làm được điều này. Lý do đơn giản: hàm ổn định của chúng là đa thức, và một đa thức khác hằng thì không bị chặn.

::: theorem thm:stf-explicit-not-a-stable (Các phương pháp hiện không A-ổn định)
Miền ổn định tuyệt đối của một phương pháp Runge-Kutta hiện nhất quán, hoặc của một phương pháp đa bước tuyến tính hiện nhất quán và có tính ổn định không, là bị chặn. Đặc biệt, không phương pháp nào như vậy là A-ổn định.
:::

::: proof
Với một phương pháp Runge-Kutta hiện, $R$ là một đa thức theo @thm:stf-stability-function, và $R(z) = 1 + z + O(z^{2})$ vì phương pháp có bậc ít nhất 1. Vậy $R$ khác hằng, và $\lvert R(z) \rvert \to \infty$ khi $\lvert z \rvert \to \infty$. Khi đó $\lvert R(z) \rvert > 1$ bên ngoài một hình tròn nào đó, và $\mathcal{S}$ nằm trong hình tròn này.

Với một phương pháp đa bước hiện, $\beta_k = 0$ và $\alpha_k = 1$, nên $\rho - z \sigma$ có bậc $k$ và hệ số cao nhất 1 với mọi $z$. Tính nhất quán cho $\sigma(1) = \rho'(1)$, và tính ổn định không làm nghiệm 1 của $\rho$ là nghiệm đơn, nên $\sigma(1) \ne 0$. Cho $\beta_m \ne 0$ là hệ số khác không của $\sigma$ có chỉ số $m$ lớn nhất; khi đó $m < k$. Hệ số của $\zeta^{m}$ trong $\rho - z \sigma$ là $\alpha_m - z \beta_m$. Theo các công thức Viète, nó bằng, sai khác một dấu, tổng các tích của $k - m$ trong $k$ nghiệm. Nếu mọi nghiệm nằm trong hình tròn đơn vị đóng thì tổng này có độ lớn không quá $\binom{k}{m}$. Nhưng $\lvert \alpha_m - z \beta_m \rvert \to \infty$ khi $\lvert z \rvert \to \infty$. Vậy với $\lvert z \rvert$ lớn, có một nghiệm nằm ngoài hình tròn, và $z \notin \mathcal{S}$.
:::

::: lean thm:stf-explicit-not-a-stable
:::

## Phép thử bằng nguyên lý cực đại

Để kiểm tra tính A-ổn định của một hàm hữu tỉ $R$, ta không cần thử mọi điểm của nửa mặt phẳng. Chỉ biên là đủ.

::: proposition prop:stf-maximum-principle (Phép thử trên trục ảo) {lean="none: chứng minh cần nguyên lý môđun cực đại cho một hàm hữu tỉ trên nửa mặt phẳng trái, và nó dài"}
Một phương pháp Runge-Kutta với hàm ổn định $R$ là A-ổn định khi và chỉ khi $R$ không có cực điểm trong $\mathbb{C}^{-}$ và $\lvert R(i y) \rvert \le 1$ với mọi $y$ thực.
:::

::: proof
Nếu phương pháp A-ổn định thì $\lvert R \rvert \le 1$ trên $\mathbb{C}^{-}$, nên $R$ không có cực điểm ở đó, và trục ảo nằm trong $\mathbb{C}^{-}$. Ngược lại, giả sử hai điều kiện được thỏa. Khi đó $R$ chỉnh hình trên một tập mở chứa $\mathbb{C}^{-}$. Vì $R$ hữu tỉ, giới hạn $R(\infty) = \lim_{\lvert z \rvert \to \infty} R(z)$ tồn tại trong $\mathbb{C} \cup \{ \infty \}$, và $\lvert R(\infty) \rvert = \lim_{y \to \infty} \lvert R(i y) \rvert \le 1$. Cho $\varepsilon > 0$, và chọn $r$ đủ lớn để $\lvert R(z) \rvert \le 1 + \varepsilon$ với $\lvert z \rvert \ge r$. Trên nửa hình tròn đóng $\{ \lvert z \rvert \le r , \ \operatorname{Re} z \le 0 \}$, nguyên lý môđun cực đại chặn $\lvert R \rvert$ bởi giá trị lớn nhất của nó trên biên. Giá trị lớn nhất này không quá $1 + \varepsilon$: trên đoạn của trục ảo, nó không quá 1, và trên cung tròn, không quá $1 + \varepsilon$. Vì $\varepsilon$ và $r$ tùy ý, $\lvert R(z) \rvert \le 1$ trên $\mathbb{C}^{-}$.
:::

Với phương pháp Gauss hai nấc của @sec:stf-implicit-rk, $R(z) = (1 + z/2 + z^{2}/12)/(1 - z/2 + z^{2}/12)$. Mẫu số có các nghiệm $3 \pm i \sqrt{3}$, nằm trong nửa mặt phẳng phải. Trên trục ảo, tử số tại $i y$ là liên hợp phức của mẫu số tại $i y$, nên $\lvert R(i y) \rvert = 1$. Theo @prop:stf-maximum-principle, phương pháp này A-ổn định, và có bậc 4.

## Tính L-ổn định

Riêng tính A-ổn định thì không làm các thành phần nhanh biến mất. Phương pháp hình thang có $R(z) \to -1$ khi $z \to -\infty$. Trên một thành phần với $h \lambda = -1000$, nó nhân sai số với $R(-1000) = -0.996$ ở mỗi bước: sai số đổi dấu ở mỗi bước và suy giảm chậm, trong khi thành phần chính xác đã biến mất sau một bước. Phương pháp Euler ẩn có $R(-1000) = 1/1001$.

::: definition def:stf-l-stable (Phương pháp L-ổn định)
Một phương pháp Runge-Kutta là **L-ổn định** nếu nó A-ổn định và $\lim_{z \to \infty} R(z) = 0$.
:::

::: lean def:stf-l-stable
:::

Phương pháp Euler ẩn là L-ổn định. Phương pháp hình thang và mọi phương pháp Gauss thì không. @fig:stf-l-stability so sánh $\lvert R(-x) \rvert$ với $e^{-x}$ cho bốn phương pháp. Với $x \le 1$, cả bốn trùng với hàm mũ, và chúng khác nhau khi $x$ lớn, ở đó chỉ các phương pháp L-ổn định làm tắt dần. Sự tắt dần của một phương pháp L-ổn định có thể yếu khi $x$ vừa phải: Radau IIA bậc 5 có $R(z) \approx -3/z$, lớn hơn giá trị $1/(1 + x)$ của phương pháp Euler ẩn khi $x > 15$, nhưng nó tiến về 0.

::: figure fig:stf-l-stability {fig=c1-stf-l-stability width=0.8}
$\lvert R(-x) \rvert$ với $0.1 \le x \le 10^{4}$ trên các thang lôgarit, cùng với $e^{-x}$ (màu xám). Phương pháp Euler ẩn cho $1/(1 + x)$, và Radau IIA bậc 5 suy giảm như $3/x$. Phương pháp hình thang triệt tiêu tại $x = 2$ rồi tiến về 1. Phương pháp Gauss bậc 4 có giá trị nhỏ nhất $0.072$ tại $x = 3.46$ rồi tiến về 1.
:::

## Tính A($\alpha$)-ổn định

Với các phương pháp đa bước, rào cản thứ hai của @sec:stf-second-barrier loại trừ tính A-ổn định khi bậc lớn hơn 2. O. Widlund đề xuất một tính chất yếu hơn [@widlund1967]. Nhiều bài toán cứng có các trị riêng gần trục thực âm, nên một hình quạt quanh trục này thường là đủ.

::: definition def:stf-a-alpha (Phương pháp A(α)-ổn định)
Cho $0 < \alpha \le \pi/2$. Một phương pháp là **A(α)-ổn định** nếu miền của nó chứa hình quạt $\{ z \ne 0 : \lvert \arg(-z) \rvert \le \alpha \}$.
:::

::: lean def:stf-a-alpha
:::

Tính A-ổn định là tính A($\pi/2$)-ổn định. Trong @fig:stf-bdf-regions, các tia nét đứt đánh dấu hình quạt lớn nhất như vậy với BDF1 đến BDF6. Góc này là giá trị nhỏ nhất của $\lvert \arg(-z) \rvert$ trên các điểm $z$ của quỹ tích biên nằm trong nửa mặt phẳng trái. BDF1 và BDF2 là A-ổn định, và BDF3 đến BDF6 có $\alpha = 86.03°$, $73.35°$, $51.84°$ và $17.84°$. Một $\alpha$ nhỏ là một giới hạn thật: một trị riêng có $\arg(-\lambda)$ gần $90°$, như với một dao động tắt dần yếu, có thể không ổn định với BDF6 ở một bước vừa phải.

::: pitfall pit:stf-a-stable-not-enough (Tính A-ổn định là chưa đủ)
Trên các bài toán tuyến tính cứng, một phương pháp A-ổn định cho nghiệm không tăng, nhưng nó vẫn có thể cho những câu trả lời kém. Với phương pháp hình thang và một bước lớn, các thành phần nhanh đổi dấu ở mỗi bước và suy giảm chậm, như trong @fig:stf-l-stability. Một bộ giải cho bài toán cứng cần sự tắt dần mạnh ở vô cùng, tức là một phương pháp L-ổn định, hoặc một cách khởi đầu trơn hơn.
:::

::: check chk:stf-a-stability
1. Tìm $\lvert R(i y) \rvert$ với phương pháp Euler ẩn. Phương pháp này có L-ổn định không?
2. Chứng tỏ rằng phương pháp $\theta$, $y_{n + 1} = y_n + h ((1 - \theta) f_n + \theta f_{n + 1})$, có $R(z) = (1 + (1 - \theta) z)/(1 - \theta z)$, và tìm $R(\infty)$.
3. Một hệ có các trị riêng $-10^{4}$ và $-1 \pm 100 i$. BDF5 có ổn định trên hệ này với mọi $h > 0$ không?
:::
