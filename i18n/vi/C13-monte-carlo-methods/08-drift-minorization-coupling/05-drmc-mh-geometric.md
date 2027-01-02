---
title: "Tính ergodic hình học của Metropolis-Hastings"
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/05-drmc-mh-geometric.md
source_hash: "7339743d"
translator: agent
reviewed_by: ""
---

Mục này kiểm tra hai điều kiện của định lý Harris cho Metropolis bước ngẫu nhiên trên $\mathbb{R}$ với đuôi nhẹ, và kiểm tra điều kiện Doeblin cho bộ lấy mẫu độc lập với trọng số bị chặn. Sau đó mục này phát biểu điều gì không còn đúng khi đuôi nặng và khi trọng số không bị chặn.

## Metropolis bước ngẫu nhiên với đuôi mũ

::: theorem thm:drmc-rwm-geometric (Metropolis bước ngẫu nhiên là ergodic hình học) {lean="none: not in Mathlib; Mathlib has no Metropolis-Hastings kernel"}
Cho $\pi$ là một mật độ xác suất liên tục trên $\mathbb{R}$ với $\pi(x) > 0$ với mọi $x$. Cho $a > 0$ và $x_0 \ge 0$ sao cho
$$ \begin{aligned} \log \pi(v) - \log \pi(u) &\le -a (v - u) \quad \text{với } x_0 \le u \le v , \\ \log \pi(v) - \log \pi(u) &\le -a (u - v) \quad \text{với } v \le u \le -x_0 . \end{aligned} $$ {#eq:drmc-exp-tails}
Cho $g$ là một mật độ bước đối xứng với $g = 0$ ở ngoài $[-b, b]$ và $g \ge c$ trên $(-\delta, \delta)$, với các số $b > 0$, $c > 0$ và $0 < \delta \le b$ nào đó. Với $0 < s < a$, cho $V(x) = e^{s|x|}$ và
$$ r(s) = 1 + \int_0^b g(z) \bigl( e^{-sz} + e^{(s-a)z} - 1 - e^{-az} \bigr) \, dz . $$
Khi đó $r(s) < 1$, và Metropolis bước ngẫu nhiên với mật độ bước $g$ thỏa mãn điều kiện trôi hình học với $V$, $\gamma = r(s)$ và $K = e^{s(x_0 + 2b)}$. Mọi tập mức của $V$ đều là tập nhỏ. Vậy $\pi$ là xác suất bất biến duy nhất của xích, $\pi(V) \le K/(1 - r(s))$, và @cor:drmc-m-step cho một tốc độ hình học theo $\rho_\beta$ và theo $d_{TV}$.
:::

Nếu $\pi$ khả vi với $(\log \pi)' \le -a$ trên $[x_0, \infty)$ và $(\log \pi)' \ge a$ trên $(-\infty, -x_0]$, thì @eq:drmc-exp-tails đúng theo định lý giá trị trung bình. Với mật độ chuẩn tắc, $\log \pi(v) - \log \pi(u) = -(v - u)(v + u)/2 \le -x_0 (v - u)$ khi $x_0 \le u \le v$, nên mọi $a = x_0 > 0$ đều dùng được.

::: proof
*Kế hoạch.* (i) Với $x \ge x_0 + b$, một bước về phía $0$ luôn được chấp nhận, và một bước ra xa thêm $z > 0$ được chấp nhận với xác suất không quá $e^{-az}$; điều này cho $PV(x) \le r(s) V(x)$. (ii) Tính lồi theo $s$ cho $r(s) < 1$. (iii) Gần $0$, xích đi xa không quá $b$, nên ở đó $PV \le K$. (iv) Các tập mức là các đoạn compact, là tập nhỏ theo @prop:mhgs-rwm-irreducible, và @cor:drmc-m-step kết thúc chứng minh.

*Xa về bên phải.* Cho $x \ge x_0 + b$ và $y = x + z$ với $|z| \le b$, nên $y \ge x_0$. Nếu $z < 0$, @eq:drmc-exp-tails với $u = y$ và $v = x$ cho $\pi(y) \ge \pi(x) e^{a|z|} \ge \pi(x)$, nên $\alpha(x, y) = 1$ và xích đi đến $y$, nơi $V(y) = V(x) e^{sz}$. Nếu $z > 0$, @eq:drmc-exp-tails với $u = x$ và $v = y$ cho $\alpha(x, y) = \min(1, \pi(y)/\pi(x)) \le e^{-az}$. Xích đi đến $y$ với xác suất $\alpha(x, y)$ và nếu không thì ở lại $x$, nên trung bình của $V$ sau đề xuất này là
$$ V(x) \bigl( 1 + \alpha(x, y)(e^{sz} - 1) \bigr) \le V(x) \bigl( 1 - e^{-az} + e^{(s-a)z} \bigr) , $$
vì $e^{sz} - 1 > 0$. Lấy trung bình theo $z$ với mật độ $g$, và dùng $g(-z) = g(z)$ và $\int_0^b g = 1/2$:
$$ \frac{PV(x)}{V(x)} \le \int_0^b g(z) e^{-sz} \, dz + \int_0^b g(z) \bigl( 1 - e^{-az} + e^{(s-a)z} \bigr) \, dz = r(s) . $$
Với $x \le -x_0 - b$, cùng phép tính đó với nửa thứ hai của @eq:drmc-exp-tails cho cùng cận.

*Tốc độ.* Với $z > 0$, cho $h_z(s) = e^{-sz} + e^{(s-a)z} - 1 - e^{-az}$. Khi đó $h_z(0) = h_z(a) = 0$, và $h_z$ lồi ngặt theo $s$, vì là tổng của hai hàm mũ theo $s$ và một hằng số. Vậy $h_z(s) < 0$ khi $0 < s < a$. Vì $g \ge c > 0$ trên $(0, \delta)$, ta có $r(s) = 1 + \int_0^b g(z) h_z(s) \, dz < 1$.

*Gần gốc tọa độ.* Với $|x| < x_0 + b$, xích ở lại trong $[-x_0 - 2b, x_0 + 2b]$, nên $PV(x) \le e^{s(x_0 + 2b)} = K$. Do đó $PV \le r(s) V + K$ trên $\mathbb{R}$.

*Các tập mức.* Với $R \ge 1$, $\{V \le R\} = [-(\log R)/s, (\log R)/s]$ là compact. Mật độ $\pi$ liên tục và dương, và $g \ge c$ trên $(-\delta, \delta)$. Vậy theo @prop:mhgs-rwm-irreducible, mỗi tập mức là $(m, \varepsilon, \nu)$-nhỏ với các $m$, $\varepsilon$ và $\nu$ nào đó. Cố định $R > 2K/(1 - r(s))$. @cor:drmc-m-step cho một xác suất bất biến duy nhất, và đó là $\pi$ theo @thm:mhgs-detailed-balance, cho cận của $\pi(V)$, và cho tốc độ. Cận theo $d_{TV}$ suy ra từ $2 d_{TV} \le \rho_\beta$.
:::

Hàm $r$ thỏa mãn $r(s) = r(a - s)$, nên lựa chọn tốt nhất là $s = a/2$, khi đó $r(a/2) = 1 - \int_0^b g(z) (1 - e^{-az/2})^2 \, dz$. Với phân phối mục tiêu chuẩn tắc và bước đều trên $[-1, 1]$, lấy $a = x_0 = 1$ và $s = 1/2$. Chương trình cho $r(1/2) = 0.970878$ và $K = e^{3/2} = 4.4817$, nên mọi mức $R > 2K/(1 - r) = 307.79$ đều dùng được. Với $R$ lớn hơn giá trị này một chút, tập mức xấp xỉ là $|x| \le 11.46$. Với $a = x_0 = 2$ và $s = 1$, tốc độ tốt hơn, $r(1) = 0.915954$, nhưng $K = e^4 = 54.598$. @fig:drmc-drift cho thấy tỉ số thật $PV/V$, tính bằng cầu phương. Với $x$ lớn, một bước ra xa hầu như không bao giờ được chấp nhận, nên tỉ số tiến về $\frac12 + (1 - e^{-s})/(2s) = 0.89347$ tại $s = 1/2$. Hằng số $\varepsilon$ của @prop:mhgs-rwm-irreducible không tường minh, nên ở đây định lý cho một tốc độ hình học mà không có con số cụ thể.

::: figure fig:drmc-drift {fig=c13-drmc-drift width=0.85}
Tỉ số $PV(x)/V(x)$ cho Metropolis bước ngẫu nhiên trên $\mathcal{N}(0, 1)$ với bước đều trên $[-1, 1]$ và $V(x) = e^{|x|/2}$, theo $x \ge 0$. Đường nét đứt là cận $r(1/2) = 0.9709$ của @thm:drmc-rwm-geometric với $x \ge 2$, và đường chấm chấm là giới hạn $0.8935$. Gần $0$, tỉ số lớn hơn $1$.
:::

## Bộ lấy mẫu độc lập với trọng số bị chặn

::: proposition prop:drmc-independence-uniform (Bộ lấy mẫu độc lập là ergodic đều) {lean="none: not in Mathlib; Mathlib has no Metropolis-Hastings kernel"}
Cho $\pi$ và $q$ là các mật độ xác suất trên $E$ với $q > 0$ ở mọi nơi mà $\pi > 0$, và cho $w = \pi/q \le M$ trên $\{\pi > 0\}$. Khi đó bộ lấy mẫu độc lập (@def:mhgs-independence-sampler) thỏa mãn $P(x, B) \ge \pi(B)/M$ với mọi $x \in E$ và $B \in \mathcal{E}$, và
$$ d_{TV}\bigl( \mu P^n, \pi \bigr) \le \Bigl( 1 - \frac1M \Bigr)^n \qquad \text{với mọi phân phối } \mu \text{ và } n \ge 0 . $$
:::

::: proof
Theo @eq:mhgs-kernel, $P(x, B) \ge \int_B \alpha(x, y) q(y) \, dy$. Ta chỉ ra $\alpha(x, y) q(y) \ge \pi(y)/M$ với mọi $x$ và $y$. Nếu $\pi(y) = 0$ thì điều này là rõ ràng. Nếu $\pi(y) > 0$, thì $q(y) > 0$ và $\pi(y) = w(y) q(y) \le M q(y)$. Nếu $\pi(x) = 0$, thì $\alpha(x, y) = 1$ theo @def:mhgs-acceptance-probability, và $q(y) \ge \pi(y)/M$. Nếu $\pi(x) > 0$, thì theo @eq:mhgs-independence-alpha
$$ \alpha(x, y) q(y) = \min\Bigl( q(y), \frac{w(y) q(y)}{w(x)} \Bigr) = \min\Bigl( q(y), \frac{\pi(y)}{w(x)} \Bigr) \ge \frac{\pi(y)}{M} , $$
vì $w(x) \le M$. Vậy $P(x, \cdot) \ge \frac1M \pi$ trên toàn bộ $E$, và đây là điều kiện Doeblin @eq:gssc-doeblin với $m = 1$, $\varepsilon = 1/M$ và $\nu = \pi$; lưu ý rằng $M \ge 1$, vì $1 = \int \pi \le M \int q = M$. @thm:gssc-doeblin cho cận.
:::

Với phân phối mục tiêu gamma $\pi(x) = x e^{-x}$ và đề xuất mũ với cường độ $1/2$ của @sec:mhgs-proposals, ta có $M = 4/e$, nên khoảng cách sau $n$ bước không vượt quá $(1 - e/4)^n = 0.3204^n$. Sau $10$ bước, số này bằng $1.14 \cdot 10^{-5}$.

Mengersen và Tweedie chứng minh chiều ngược lại: nếu $\operatorname{ess\,inf} q/\pi = 0$ dưới $\pi$, thì bộ lấy mẫu độc lập thậm chí không ergodic hình học [@mengersentweedie1996, Theorem 2.1]. Đây là trường hợp của đề xuất với cường độ $2$ trong @sec:mhgs-proposals, khi $w$ không bị chặn.

## Điều gì không còn đúng, và số chiều cao hơn

Metropolis bước ngẫu nhiên trên $\mathbb{R}^k$ với một mật độ bước $q(y - x)$ không bao giờ ergodic đều [@mengersentweedie1996, Theorem 3.1]. Một tốc độ hình học cần đuôi nhẹ. Jarner và Tweedie chứng minh rằng nếu một xích dạng bước ngẫu nhiên là ergodic hình học, thì $\int e^{s|x|} \pi(dx) < \infty$ với một $s > 0$ nào đó [@jarnertweedie2003, Theorem 2.2]. Một xích có dạng bước ngẫu nhiên nếu các số gia $X_1 - x$ của nó dưới $\mathbb{P}_x$ lập thành một họ chặt. Metropolis bước ngẫu nhiên có dạng này, vì các số gia của nó là các bước được đề xuất hoặc $0$. Phân phối Cauchy không có mômen nào như vậy, nên Metropolis bước ngẫu nhiên trên phân phối Cauchy không ergodic hình học. Đây là đường cong chậm của @fig:drmc-opening. Mengersen và Tweedie đã chứng minh điều tương tự dưới giả thiết bước có mômen bậc nhất hữu hạn [@mengersentweedie1996, Theorem 3.3]. @exr:drmc-cauchy chứng minh trực tiếp một sự kiện yếu hơn.

Trong $\mathbb{R}^k$, Jarner và Hansen đưa ra các điều kiện theo hình dạng của các tập mức của $\pi$. Jones phát biểu kết quả của họ như sau [@jones2004, Proposition 4]. Cho $\pi$ dương, có các đạo hàm riêng cấp một liên tục, và $\frac{x}{|x|} \cdot \nabla \log \pi(x) \to -\infty$ khi $|x| \to \infty$. Cho $q(y \mid x) \ge \varepsilon$ khi $|x - y| \le \delta$, và cho đề xuất đặt một khối lượng bị chặn dưới trên tập $\{y : \pi(y) \ge \pi(x)\}$ khi $|x| \to \infty$. Khi đó Metropolis bước ngẫu nhiên thỏa mãn một điều kiện trôi hình học với $V = c \pi^{-1/2}$ với một $c > 0$ nào đó.

::: check chk:drmc-mh-geometric

1. Hãy tính $r(s)$ trong @thm:drmc-rwm-geometric với $g$ đều trên $[-1, 1]$, $a = 1$ và $s = 1/2$, và kiểm tra giá trị $0.970878$.
2. Vì sao chứng minh của @thm:drmc-rwm-geometric cần $x \ge x_0 + b$, chứ không chỉ $x \ge x_0$?
3. Trong @prop:drmc-independence-uniform, cho $M = 2$. Cần bao nhiêu bước để đưa cận xuống dưới $10^{-6}$?
:::
