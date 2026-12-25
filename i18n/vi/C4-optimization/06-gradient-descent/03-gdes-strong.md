---
title: "Tính lồi mạnh và hội tụ tuyến tính"
source: content/C4-optimization/06-gradient-descent/03-gdes-strong.md
source_hash: "ae37c1e5"
translator: agent
reviewed_by: ""
---

Trong mục này $f$ lồi mạnh với môđun $\mu$ và L-trơn, với $0 < \mu \le L$. Tỉ số $\kappa = L / \mu \ge 1$ của nó là [[condition-number|số điều kiện]] của $f$; với một hàm bậc hai, đó là số điều kiện của ma trận Hesse. Hàm có đúng một điểm cực tiểu $x^*$ (@sec:cvxf-strong-smooth). Ta chứng minh rằng phương pháp hạ gradient hội tụ tuyến tính, với khoảng $\kappa$ bước cho mỗi chữ số thập phân.

## Tốc độ tuyến tính

::: theorem thm:gdes-strong-rate (Tốc độ tuyến tính của phương pháp hạ gradient)
Cho $f$ lồi mạnh với môđun $\mu$ và L-trơn. Phương pháp hạ gradient với bước cố định $t = 1/L$ thỏa mãn, với mỗi $k \ge 0$,
$$ f(x_k) - f^* \le \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f^* \big) $$ {#eq:gdes-strong-rate}
và
$$ \lVert x_k - x^* \rVert^2 \le \frac{2}{\mu} \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f^* \big) . $$
:::

::: proof
Chứng minh chỉ có một bước. Theo mức giảm đủ @eq:cvxf-sufficient-decrease và theo @eq:cvxf-pl, tức là $\lVert \nabla f(x_k) \rVert^2 \ge 2\mu (f(x_k) - f^*)$,
$$ f(x_{k+1}) - f^* \le f(x_k) - f^* - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2 \le \Big( 1 - \frac{\mu}{L} \Big) \big( f(x_k) - f^* \big) . $$
Áp dụng điều này $k$ lần. Với khoảng cách, cận dưới @eq:cvxf-strong-lower tại điểm $x^*$, nơi $\nabla f(x^*) = 0$, cho $f(x_k) - f^* \ge \frac{\mu}{2} \lVert x_k - x^* \rVert^2$.
:::

::: lean thm:gdes-strong-rate
:::

Bất đẳng thức một bước thu hẹp khoảng cách giá trị theo hệ số $1 - 1/\kappa$, nên trên đồ thị của $\log(f(x_k) - f^*)$ theo $k$, cận là một đường thẳng có hệ số góc $\log(1 - 1/\kappa)$.

Chứng minh chỉ dùng tính lồi mạnh qua @eq:cvxf-pl. Vậy cùng lập luận đó cho một tốc độ tuyến tính với mọi hàm L-trơn thỏa @eq:cvxf-pl, lồi hay không lồi, như Polyak đã nhận xét [@polyak1963]. Đây là [bất đẳng thức Polyak-Łojasiewicz]{.idx}; @exr:gdes-pl-nonconvex cho một ví dụ.

@fig:gdes-linear vẽ tốc độ này trên thung lũng @eq:gdes-valley. Với $t = 1/L = 1/\kappa$, ánh xạ @eq:gdes-valley-step xóa $y$ ở bước đầu tiên và nhân $x$ với $1 - 1/\kappa$, nên khoảng cách giá trị giảm theo $(1 - 1/\kappa)^2$ ở mỗi bước. Mệnh đề tiếp theo giải thích bình phương này: khoảng cách co theo $1 - 1/\kappa$, và khoảng cách giá trị của một hàm bậc hai là một bình phương khoảng cách.

::: figure fig:gdes-linear {fig=c4-gdes-linear width=0.8}
Khoảng cách giá trị $f(x_k) - f^*$ của phương pháp hạ gradient với $t = 1/L$ trên $\frac12 (x^2 + \kappa y^2)$ từ $(1, 1)$, với $\kappa = 10$, $100$ và $1000$, trên thang lôgarit, từ $k = 1$. Ba đường thẳng có các hệ số góc $2 \log_{10}(1 - 1/\kappa)$, khoảng $-0.092$, $-0.0087$ và $-0.00087$ mỗi bước. Số điều kiện lớn gấp mười lần thì tốn khoảng gấp mười lần số bước cho mỗi chữ số. Với $\kappa = 100$, khoảng cách giá trị xuống dưới $10^{-6}$ tại $k = 653$.
:::

## Bước như một ánh xạ co

Với một hàm lớp $C^2$, bước của phương pháp hạ gradient là một [[metric-contraction|ánh xạ co]] của $\mathbb{R}^n$, và định lý điểm bất động Banach (@thm:cmap-banach) cho tốc độ hội tụ của khoảng cách.

::: proposition prop:gdes-contraction (Bước của phương pháp hạ gradient là một ánh xạ co) {lean="none: Mathlib không có các cận của ma trận Hesse cho hàm nhiều biến"}
Cho $f$ thuộc lớp $C^2$ với $\mu I \preceq \nabla^2 f(x) \preceq L I$ với mọi $x$, trong đó $0 < \mu \le L$. Với $t > 0$ đặt $T(x) = x - t \nabla f(x)$. Khi đó $T$ Lipschitz với hằng số
$$ q(t) = \max \big( \lvert 1 - t\mu \rvert , \lvert 1 - tL \rvert \big) . $$ {#eq:gdes-contraction-factor}
Với $0 < t < 2/L$ ta có $q(t) < 1$, và các điểm lặp của phương pháp hạ gradient với bước $t$ thỏa mãn
$$ \lVert x_k - x^* \rVert \le q(t)^k \lVert x_0 - x^* \rVert . $$
:::

::: proof
Đạo hàm của $T$ là $DT(x) = I - t \nabla^2 f(x)$. Đó là một ma trận đối xứng, và các trị riêng của nó là $1 - t\lambda$ với các trị riêng $\lambda$ của $\nabla^2 f(x)$, các trị riêng này nằm trong $[\mu, L]$. Hàm $\lambda \mapsto \lvert 1 - t\lambda \rvert$ lồi, nên trên $[\mu, L]$ nó lớn nhất tại một đầu mút. Vậy chuẩn toán tử của $DT(x)$, tức là $\lvert 1 - t\lambda \rvert$ lớn nhất, nhiều nhất là $q(t)$. Theo bất đẳng thức giá trị trung bình (@thm:mean-value-inequality), $\lVert T(x) - T(y) \rVert \le q(t) \lVert x - y \rVert$.

Với $0 < t < 2/L$ ta có $-1 < 1 - tL \le 1 - t\mu < 1$, nên $q(t) < 1$. Khi đó ánh xạ $T$ là một ánh xạ co của không gian mêtric đầy đủ $\mathbb{R}^n$. Điểm $x^*$ là một điểm bất động của $T$, vì $\nabla f(x^*) = 0$. Vậy $\lVert x_{k+1} - x^* \rVert = \lVert T(x_k) - T(x^*) \rVert \le q(t) \lVert x_k - x^* \rVert$, và ta áp dụng điều này $k$ lần. Theo @thm:cmap-banach, $x^*$ là điểm bất động duy nhất, và các điểm lặp hội tụ tới nó từ mọi điểm xuất phát.
:::

Hằng số $q(t)$ không thể làm tốt hơn: trên thung lũng, ánh xạ @eq:gdes-valley-step nhân các tọa độ với $1 - t$ và $1 - \kappa t$, nên $q(t)$ đạt được dọc theo một trục. Với một hàm bậc hai có trị riêng lớn nhất là $L$ và $t > 2/L$, các điểm lặp phân kỳ từ hầu hết mọi điểm xuất phát, như trong @fig:gdes-step-sizes; @exr:gdes-quadratic-steps chứng minh điều này.

## Bước cố định tốt nhất

::: proposition prop:gdes-optimal-step (Bước cố định tốt nhất)
Hệ số $q(t)$ của @eq:gdes-contraction-factor nhỏ nhất tại $t = 2/(\mu + L)$, nơi
$$ q \Big( \frac{2}{\mu + L} \Big) = \frac{L - \mu}{L + \mu} = \frac{\kappa - 1}{\kappa + 1} . $$
Vậy dưới các giả thiết của @prop:gdes-contraction, phương pháp hạ gradient với bước $2/(\mu + L)$ thỏa mãn $\lVert x_k - x^* \rVert \le \big( \frac{\kappa - 1}{\kappa + 1} \big)^k \lVert x_0 - x^* \rVert$.
:::

::: proof
Với $t \le 1/L$ hệ số là $q(t) = 1 - t\mu$, giảm khi $t$ tăng. Với $t \ge 1/\mu$ nó là $q(t) = tL - 1$, tăng theo $t$. Giữa $1/L$ và $1/\mu$, số hạng $1 - t\mu$ giảm và số hạng $tL - 1$ tăng, và $q(t)$ là số lớn hơn trong hai số. Vậy giá trị nhỏ nhất đạt tại nơi chúng bằng nhau: $1 - t\mu = tL - 1$, tức là $t = 2/(\mu + L)$. Tại đó $q = 1 - 2\mu/(\mu + L) = (L - \mu)/(L + \mu)$. Chia cho $\mu$.
:::

::: lean prop:gdes-optimal-step
:::

Bước tốt nhất cân bằng hướng thoải và hướng dốc, và khi đó hai hướng này co theo cùng một hệ số với dấu ngược nhau. Với $\kappa = 10$ bước là $2/11$, và từ $(10, 1)$ các điểm lặp là $(\frac{9}{11})^k (10, (-1)^k)$, nên $f(x_k) = 55 \, (\frac{81}{121})^k$. Giá trị này xuống dưới $10^{-3}$ tại $k = 28$, so với $52$ bước cho bước $1/L$. Với $\kappa$ lớn, hệ số của nó khoảng $1 - 2/\kappa$, nên nó nhanh gấp khoảng hai lần bước $1/L$, nhưng không nhanh hơn về cấp (`TestOptimalStep`).

Bước tốt nhất cần $\mu$, một đại lượng thường không biết; tìm kiếm theo đường chính xác tránh được điều này (@sec:gdes-line-search). Cùng tốc độ đó vẫn đúng khi không có giả thiết $C^2$, như @exr:gdes-strong-rate-proof cho thấy.

## Số bước cho một dung sai

::: corollary cor:gdes-iteration-count (Số bước cho một dung sai) {lean="none: chứng minh cần tốc độ hội tụ của hạ gradient, mà Mathlib không có"}
Cho $\varepsilon > 0$ và $\delta > 0$.

1. Nếu $f$ lồi và L-trơn với một điểm cực tiểu $x^*$, phương pháp hạ gradient với $t = 1/L$ có $f(x_k) - f^* \le \varepsilon$ với mọi $k \ge L \lVert x_0 - x^* \rVert^2 / (2\varepsilon)$.
2. Nếu $f$ còn lồi mạnh với môđun $\mu$, bước $t = 1/L$ cho $f(x_k) - f^* \le \varepsilon$ với mọi $k \ge \kappa \log \big( (f(x_0) - f^*)/\varepsilon \big)$.
3. Dưới các giả thiết của @prop:gdes-contraction, bước $t = 2/(\mu + L)$ cho $\lVert x_k - x^* \rVert \le \delta$ với mọi $k \ge \frac{\kappa + 1}{2} \log \big( \lVert x_0 - x^* \rVert / \delta \big)$.
:::

::: proof
Phần 1 là @eq:gdes-convex-rate. Với các phần 2 và 3 ta dùng $1 - s \le e^{-s}$ với $s$ thực. Ở phần 2, $(1 - 1/\kappa)^k \le e^{-k/\kappa} \le \varepsilon / (f(x_0) - f^*)$ với $k$ đã cho, và @eq:gdes-strong-rate cho kết luận. Ở phần 3, $\frac{\kappa - 1}{\kappa + 1} = 1 - \frac{2}{\kappa + 1}$, nên hệ số sau $k$ bước nhiều nhất là $e^{-2k/(\kappa + 1)} \le \delta / \lVert x_0 - x^* \rVert$, và @prop:gdes-optimal-step cho kết luận.
:::

Vậy mỗi chữ số thập phân của khoảng cách giá trị tốn nhiều nhất $\kappa \log 10 \approx 2.3 \kappa$ bước, và mỗi chữ số của khoảng cách tốn khoảng $1.15 (\kappa + 1)$ bước. Các cận có thể bi quan hơn thực tế một hệ số nhỏ. Trên thung lũng với $\kappa = 10$ từ $(10, 1)$, phần 2 đòi $10 \log(55 / 10^{-3}) \approx 109$ bước, và $52$ bước là đủ. Với $\kappa = 100$ từ $(1, 1)$ và $\varepsilon = 10^{-6}$, phần 2 đòi khoảng $1774$ bước, và $653$ bước là đủ. Khoảng cách giá trị của một hàm bậc hai giảm theo bình phương của hệ số trong định lý; @exr:gdes-step-counts so sánh các số bước.

Một phép đổi biến có thể giảm $\kappa$ (@sec:gdes-practice), và các phương pháp có quán tính của Chương 7 chỉ cần khoảng $\sqrt{\kappa}$ bước cho mỗi chữ số.

::: check chk:gdes-strong
Cho $f(x, y) = 2x^2 + 2xy + 2y^2$. Tìm $\mu$, $L$ và $\kappa$. Bước cố định tốt nhất là bao nhiêu, và với bước đó khoảng cách tới điểm cực tiểu co lại theo hệ số nào ở mỗi bước? Bước này cần khoảng bao nhiêu bước để giảm khoảng cách theo hệ số $10^{-6}$?
:::
