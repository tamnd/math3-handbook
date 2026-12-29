---
title: "Ba bài toán đối ngẫu"
source: content/C17-convex-analysis/04-fenchel-rockafellar/07-frdl-applications.md
source_hash: "c58b7a0d"
translator: agent
reviewed_by: ""
---

Ba bài toán của giải tích có các bài toán đối ngẫu ra đời trước lý thuyết tổng quát. Với tín hiệu ở đầu chương, nay xét trên một đoạn, một nghiệm đối ngẫu tồn tại còn một nghiệm gốc có thể không tồn tại. Vận tải tối ưu có một bài toán đối ngẫu viết theo các giá. Với một phương trình elliptic, khe đúng bằng sai số của một nghiệm xấp xỉ. Phần việc phải làm là tính các hàm liên hợp trong đúng các không gian cần thiết.

## Biến phân toàn phần trên một đoạn

Cho $X$ là không gian các hàm liên tục tuyệt đối $u$ trên $[0, 1]$ (@def:ldiff-absolutely-continuous), với chuẩn $\lvert u(0) \rvert + \lVert u' \rVert_1$. Theo @thm:ldiff-ftc, ánh xạ $u \mapsto (u(0), u')$ là một phép đẳng cự từ $X$ lên $\mathbb{R} \times L^1(0, 1)$, nên $X$ là một không gian Banach. Cho $b \in L^2(0, 1)$ và $\lambda > 0$, và cực tiểu hóa
$$ P(u) = \frac12 \int_0^1 (u - b)^2 + \lambda \int_0^1 \lvert u' \rvert \qquad (u \in X) . $$ {#eq:frdl-tv-primal}
Lấy $Z = L^1(0, 1)$, $A u = u'$, $g = \lambda \lVert \cdot \rVert_1$ và $f(u) = \frac12 \lVert u - b \rVert_2^2$. Không gian đối ngẫu của $Z$ là $L^\infty(0, 1)$ (@thm:refl-l1-dual), và $g^*$ là hàm chỉ của $\{ \lVert y \rVert_\infty \le \lambda \}$. Vì $g$ liên tục, định lý cho một nghiệm đối ngẫu và cho biết không có khe.

Giả sử $f^*(A^* y) = m < \infty$ với một $y \in L^\infty$ nào đó. Với $u \in X$ và $t > 0$, $t \int u' y - \frac12 \lVert t u - b \rVert_2^2 \le m$; khai triển và chia cho $t$. Cố định $s > 0$ với $s^2 \ge 2m + \lVert b \rVert_2^2$, và với $u \ne 0$ chọn $t = s / \lVert u \rVert_2$. Điều này cho $\int u' y \le (s + \lVert b \rVert_2) \lVert u \rVert_2$, và do đó, xét cả $-u$, $\lvert \int u' y \rvert \le (s + \lVert b \rVert_2) \lVert u \rVert_2$. Vậy $u \mapsto \int u' y$ thác triển được thành một phiếm hàm bị chặn trên $L^2$, và định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) cho $\varphi \in L^2$ với $\int u' y = \int u \varphi$ với mọi $u \in X$. Lựa chọn $u = 1$ cho $\int \varphi = 0$. Cho $q(x) = -\int_0^x \varphi$, nên $q \in H^1_0$ (@prop:hilb-h01) và $q' = -\varphi$. Tích phân từng phần cho $\int u' q = \int u \varphi$, nên $\int u' (y - q) = 0$ với mọi $u \in X$. Các đạo hàm $u'$ chạy khắp $L^1$, nên $y = q$ hầu khắp nơi. Với $y = q \in H^1_0$,
$$ f^*(A^* q) = \sup_{u \in X} \Big( \int u (-q') - \frac12 \lVert u - b \rVert_2^2 \Big) = \frac12 \lVert b - q' \rVert_2^2 - \frac12 \lVert b \rVert_2^2 , $$
vì $X$ trù mật trong $L^2$ và supremum trên $L^2$ đạt được tại $u = b - q'$. Viết $p = -q$. Bài toán đối ngẫu là cực đại hóa
$$ D(p) = \frac12 \lVert b \rVert_2^2 - \frac12 \lVert b + p' \rVert_2^2 \qquad (p \in H^1_0 , \ \lvert p \rvert \le \lambda) . $$ {#eq:frdl-tv-dual}
Đây là dạng liên tục của @eq:frdl-opening-dual, với $-p'$ thay cho $D^{\mathsf T} p$. Một phép tính trực tiếp, với $\int u p' = -\int u' p$, cho đồng nhất thức
$$ P(u) - D(p) = \frac12 \lVert u - b - p' \rVert_2^2 + \int_0^1 \big( \lambda \lvert u' \rvert - u' p \big) . $$ {#eq:frdl-tv-gap}
Cả hai số hạng đều $\ge 0$. Vậy $u$ và $p$ tối ưu và không có khe khi và chỉ khi $u = b + p'$ và $u' p = \lambda \lvert u' \rvert$ hầu khắp nơi.

Bài toán @eq:frdl-tv-primal có thể không đạt giá trị nhỏ nhất. Cho $b = 1$ trên $(\frac12, 1)$ và $b = 0$ trên $(0, \frac12)$, và cho $\lambda < \frac14$. Lấy $p(x) = 2 \lambda x$ trên $[0, \frac12]$ và $p(x) = 2 \lambda (1 - x)$ trên $[\frac12, 1]$. Khi đó $p \in H^1_0$, $\lvert p \rvert \le \lambda$, và $b + p'$ là hàm bậc thang $\bar u$ với các giá trị $2 \lambda$ và $1 - 2\lambda$. Một phép tính cho $D(p) = \lambda - 2 \lambda^2$. Các hàm dốc liên tục $u_n \in X$, tăng từ $2 \lambda$ lên $1 - 2 \lambda$ trên các khoảng thu nhỏ dần quanh $\frac12$, có $\int \lvert u_n' \rvert = 1 - 4 \lambda$ và $u_n \to \bar u$ trong $L^2$. Vậy $P(u_n) \to 2 \lambda^2 + \lambda (1 - 4 \lambda) = \lambda - 2\lambda^2$. Theo đối ngẫu yếu, giá trị chung là $\lambda - 2\lambda^2$, và $p$ là một nghiệm đối ngẫu. Theo @eq:frdl-tv-gap, một điểm cực tiểu $u \in X$ sẽ phải bằng $b + p' = \bar u$ hầu khắp nơi, và không hàm liên tục nào như vậy. Không gian tự nhiên ở đây là không gian các hàm có biến phân bị chặn.

## Vận tải tối ưu

Cho $S$ và $T$ là các không gian mêtric compact, $\mu$ và $\nu$ là các độ đo xác suất Borel trên $S$ và $T$, và $c \in C(S \times T)$ là một hàm chi phí. Một kế hoạch vận tải là một độ đo xác suất Borel $\pi$ trên $S \times T$ có các phân phối biên $\mu$ và $\nu$: $\pi(E \times T) = \mu(E)$ và $\pi(S \times F) = \nu(F)$ với mọi tập Borel $E$ và $F$. Tập $\Pi(\mu, \nu)$ các kế hoạch vận tải chứa $\mu \otimes \nu$.

::: theorem thm:frdl-kantorovich (Đối ngẫu Kantorovich) {lean="none: Mathlib không có vận tải tối ưu trong phiên bản mà thư viện này dùng"}
Trong khung cảnh này
$$ \min_{\pi \in \Pi(\mu, \nu)} \int c \, d\pi = \sup \Big\{ \int \varphi \, d\mu + \int \psi \, d\nu : \varphi \in C(S) , \ \psi \in C(T) , \ \varphi(s) + \psi(t) \le c(s, t) \Big\} , $$ {#eq:frdl-kantorovich}
và giá trị nhỏ nhất đạt được.
:::

::: proof
Lấy $X = C(S) \times C(T)$ và $Z = C(S \times T)$ với các chuẩn max, và $A(\varphi, \psi)(s, t) = \varphi(s) + \psi(t)$. Cho $f(\varphi, \psi) = -\int \varphi \, d\mu - \int \psi \, d\nu$ và $g = \iota_{\{ w \le c \}}$. Khi đó vế phải của @eq:frdl-kantorovich là $-p$, với $p$ như trong @thm:frdl-fenchel-rockafellar. Với cặp $\varphi_0 = \min c - 1$ và $\psi_0 = 0$, ta có $g = 0$ trên hình cầu bán kính $1$ quanh $A(\varphi_0, \psi_0)$, nên $g$ liên tục tại đó. Mỗi cặp chấp nhận được có $\int \varphi \, d\mu + \int \psi \, d\nu = \int (\varphi(s) + \psi(t)) \, d(\mu \otimes \nu) \le \max c$, nên $p$ hữu hạn. Định lý cho $\pi \in Z^*$ với $-f^*(A^* \pi) - g^*(-\pi) = p$.

Hàm liên hợp của $g$. Cho $\gamma = -\pi$. Nếu $\langle h, \gamma \rangle < 0$ với một $h \ge 0$ nào đó, thì $w = c - t h$ với $t \to \infty$ cho $g^*(\gamma) = +\infty$. Nếu không, $\gamma$ dương, $g^*(\gamma) = \langle c, \gamma \rangle$, và theo @thm:rmk-riesz, $\gamma$ là một độ đo Borel dương hữu hạn.

Hàm liên hợp của $f$. Với $\gamma$ dương,
$$ f^*(A^* \pi) = \sup_{\varphi, \psi} \Big( \int \varphi \, d\mu - \int \varphi(s) \, d\gamma + \int \psi \, d\nu - \int \psi(t) \, d\gamma \Big) . $$
Giá trị này là $0$ nếu $\int \varphi(s) \, d\gamma = \int \varphi \, d\mu$ và $\int \psi(t) \, d\gamma = \int \psi \, d\nu$ với mọi $\varphi$ và $\psi$, và là $+\infty$ trong trường hợp khác. Với $\varphi = 1$, $\gamma$ có khối lượng $1$. Với một tập đóng $E \subseteq S$, các hàm $\varphi_k = \max(0, 1 - k \operatorname{dist}(\cdot, E))$ giảm về $1_E$, nên hội tụ đơn điệu cho $\gamma(E \times T) = \mu(E)$. Hai độ đo Borel hữu hạn trên một không gian mêtric mà trùng nhau trên các tập đóng thì bằng nhau, nên các phân phối biên của $\gamma$ là $\mu$ và, tương tự, $\nu$.

Vậy giá trị đối ngẫu của $\pi = -\gamma$ là $-\int c \, d\gamma$ với $\gamma \in \Pi(\mu, \nu)$, và là $-\infty$ trong trường hợp khác. Định lý nói rằng $p = \max_{\gamma \in \Pi(\mu, \nu)} \big( -\int c \, d\gamma \big)$, và đó là @eq:frdl-kantorovich.
:::

Một kế hoạch tối ưu tồn tại vì giá trị đối ngẫu trong @thm:frdl-fenchel-rockafellar đạt được. Tính compact cũng cho điều này: $\Pi(\mu, \nu)$ đóng yếu-sao trong hình cầu đơn vị compact yếu-sao của $C(S \times T)^*$ (@thm:wtop-alaoglu), và $\pi \mapsto \int c \, d\pi$ liên tục yếu-sao. Với $S$ và $T$ hữu hạn, định lý là đối ngẫu của bài toán vận tải trong C4 (@prop:lpsx-transport-dual).

Đây là một trường hợp tính bằng tay. Cho $S = T = \{ 0, 1, 2 \} \subseteq \mathbb{R}$ với $c(s, t) = \lvert s - t \rvert$, $\mu = (\frac12, \frac13, \frac16)$ và $\nu = (\frac16, \frac13, \frac12)$. Kế hoạch chuyển $\frac16$ từ $0$ đến $0$, $\frac13$ từ $0$ đến $1$, $\frac13$ từ $1$ đến $2$ và $\frac16$ từ $2$ đến $2$ có chi phí $\frac13 + \frac13 = \frac23$. Các giá $\varphi(s) = -s$ và $\psi(t) = t$ thỏa mãn $\varphi(s) + \psi(t) = t - s \le \lvert s - t \rvert$, và $\int \varphi \, d\mu + \int \psi \, d\nu = \big( {-\frac13} - \frac26 \big) + \big( \frac13 + 1 \big) = \frac23$. Vậy cả hai đều tối ưu. Tại những điểm mà kế hoạch đặt khối lượng dương, $t \ge s$, nên tại đó $\varphi(s) + \psi(t) = c(s, t)$: đây là điều kiện bù của @cor:frdl-optimality.

## Năng lượng của một thanh đàn hồi

Cho $a \in L^\infty(0, 1)$ với $a_0 \le a \le a_1$ với các hằng số $0 < a_0 \le a_1$, và cho $h \in L^2(0, 1)$. Phương trình $-(a u')' = h$ với $u(0) = u(1) = 0$ mô tả một thanh có độ cứng $a$ dưới tải $h$. Trên $H^1_0$, năng lượng gốc và, với các ứng suất $\sigma$ trong $\Sigma_h = \{ \sigma \in H^1(0, 1) : -\sigma' = h \}$, năng lượng đối ngẫu là
$$ E(v) = \int_0^1 \Big( \frac12 a v'^2 - h v \Big) , \qquad D(\sigma) = -\frac12 \int_0^1 \frac{\sigma^2}{a} . $$
Ở đây $H^1(0, 1)$ là không gian các hàm liên tục tuyệt đối có đạo hàm trong $L^2$, và mỗi $\sigma \in \Sigma_h$ có dạng $c - H$, với $H(x) = \int_0^x h$ và $c$ là hằng số.

::: proposition prop:frdl-dirichlet-thomson (Nguyên lý Dirichlet và nguyên lý Thomson) {lean="none: Mathlib không có không gian H01 của một khoảng trong phiên bản mà thư viện này dùng"}
Với mọi $v \in H^1_0$ và $\sigma \in \Sigma_h$,
$$ E(v) - D(\sigma) = \frac12 \int_0^1 \frac{(a v' - \sigma)^2}{a} . $$ {#eq:frdl-energy-gap}
Có một $\bar u \in H^1_0$ cực tiểu hóa $E$, và $\bar \sigma = a \bar u'$ thuộc $\Sigma_h$ và cực đại hóa $D$. Vậy $\min E = \max D$.
:::

::: proof
Khai triển bình phương: vế phải của @eq:frdl-energy-gap là $\frac12 \int a v'^2 - \int v' \sigma + \frac12 \int \sigma^2 / a$. Vì $v(0) = v(1) = 0$, tích phân từng phần cho $\int v' \sigma = -\int v \sigma' = \int h v$. Đây là đồng nhất thức cần chứng minh, và nó cho $E \ge D$.

Dạng $\langle v, w \rangle_a = \int a v' w'$ là một tích trong trên $H^1_0$, với một chuẩn $\lVert \cdot \rVert_a$ nằm giữa $\sqrt{a_0}$ lần và $\sqrt{a_1}$ lần chuẩn $\lVert v' \rVert_2$ của @prop:hilb-h01. Vậy $H^1_0$ là một không gian Hilbert với tích trong này. Phiếm hàm $v \mapsto \int h v$ bị chặn, vì $\lvert \int h v \rvert \le \lVert h \rVert_2 \lVert v \rVert_2 \le \lVert h \rVert_2 \lVert v' \rVert_2 / \sqrt 6$ theo @prop:hilb-h01. Định lý Riesz-Fréchet cho $\bar u$ với $\int a \bar u' v' = \int h v$ với mọi $v \in H^1_0$. Khi đó $E(v) = \frac12 \lVert v - \bar u \rVert_a^2 - \frac12 \lVert \bar u \rVert_a^2$, nên $\bar u$ cực tiểu hóa $E$.

Tích phân từng phần cho $\int h v = -\int H v'$, nên $\int (a \bar u' + H) v' = 0$ với mọi $v \in H^1_0$. Các $v'$ chính là các $w \in L^2$ với $\int w = 0$, nên $a \bar u' + H$ là một hằng số $c$. Khi đó $\bar \sigma = a \bar u' = c - H \in \Sigma_h$, và @eq:frdl-energy-gap cho $E(\bar u) = D(\bar \sigma)$. Vì $E \ge D$, $\bar \sigma$ cực đại hóa $D$.
:::

Đây là một cặp Fenchel-Rockafellar: $f(v) = -\int h v$ trên $H^1_0$, $A v = v'$ vào $L^2$, $g(w) = \frac12 \int a w^2$, $g^*(z) = \frac12 \int z^2 / a$ và $y = -\sigma$. Chứng minh trực tiếp cho nhiều hơn.

::: corollary cor:frdl-error-bound (Khe là tổng của các sai số) {lean="none: Mathlib không có không gian H01 của một khoảng trong phiên bản mà thư viện này dùng"}
Với mọi $v \in H^1_0$ và $\sigma \in \Sigma_h$,
$$ \frac12 \int_0^1 a (v' - \bar u')^2 + \frac12 \int_0^1 \frac{(\sigma - \bar \sigma)^2}{a} = E(v) - D(\sigma) . $$
:::

::: proof
Viết $a v' - \sigma = a (v' - \bar u') - (\sigma - \bar \sigma)$ trong @eq:frdl-energy-gap và khai triển. Số hạng chéo là $-\int (v' - \bar u') (\sigma - \bar \sigma)$. Ở đây $\sigma - \bar \sigma$ là một hằng số, vì cả hai thuộc $\Sigma_h$, và $\int (v' - \bar u') = 0$, vì $v - \bar u \in H^1_0$. Vậy số hạng chéo triệt tiêu.
:::

Vậy khe, mà ai có $v$ và $\sigma$ cũng tính được, là tổng của hai sai số theo các chuẩn năng lượng tương ứng.

Lấy $a = 1 + x$ và $h = 1$. Khi đó $(1 + x) \bar u' = c - x$, và $\bar u(1) = 0$ buộc $c = 1/\ln 2 - 1$. Vậy
$$ \bar u(x) = \frac{\ln(1 + x)}{\ln 2} - x , \qquad \bar \sigma(x) = \frac{1}{\ln 2} - 1 - x , \qquad E(\bar u) = -\frac12 \int_0^1 h \bar u = \frac{1}{2 \ln 2} - \frac34 \approx -0.028652 . $$
Thử với hàm lều $v$ có độ dốc $\frac16$ cho tới $v(\frac12) = \frac{1}{12}$, và ứng suất $\sigma = \frac12 - x$. Khi đó $E(v) = \frac{1}{72} \cdot \frac32 - \frac{1}{24} = -\frac{1}{48}$. Phép thế $w = 1 + x$ cho $\int_0^1 (\frac12 - x)^2 / (1 + x) = \frac94 \ln 2 - \frac32$, nên $D(\sigma) \approx -0.029791$. Khe là $\frac98 \ln 2 - \frac{37}{48} \approx 0.008957$. Hai sai số là $E(v) - E(\bar u) \approx 0.007819$ và $E(\bar u) - D(\sigma) \approx 0.001138$, và tổng của chúng bằng khe (@fig:frdl-energy).

::: figure fig:frdl-energy {fig=c17-frdl-energy width=0.95}
Thanh với $a = 1 + x$ và $h = 1$. (a) Nghiệm $\bar u(x) = \ln(1 + x)/\ln 2 - x$ và hàm lều $v$ với $v(\frac12) = \frac{1}{12}$, cả hai được vẽ cao gấp mười lần. (b) Dọc theo đoạn thẳng từ $v$ đến $\bar u$, năng lượng gốc giảm xuống $E(\bar u)$, và dọc theo đoạn thẳng từ $\sigma = \frac12 - x$ đến $\bar \sigma$, năng lượng đối ngẫu tăng lên tới giá trị đó. Cả hai được vẽ dưới dạng $1000$ lần hiệu của chúng với $E(\bar u)$.
:::

::: check chk:frdl-applications
(a) Trong ví dụ về vận tải, vì sao tại điểm tối ưu kế hoạch không thể chuyển khối lượng từ $1$ đến $0$? (b) Với thanh có $a = 1 + x$ và $h = 1$, hằng số $c$ nào làm cho $\sigma = c - x$ là ứng suất tốt nhất, và khe là bao nhiêu với hàm lều $v$ và $\sigma$ này?
:::
