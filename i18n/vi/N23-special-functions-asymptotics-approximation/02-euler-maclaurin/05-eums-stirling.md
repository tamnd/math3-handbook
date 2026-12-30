---
title: "Công thức Stirling trong mặt phẳng"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/05-eums-stirling.md
source_hash: "c87f0e05"
translator: agent
reviewed_by: ""
---

## Lôgarit của hàm gamma

Tích $n! = 1 \cdot 2 \cdots n$ trở thành một tổng nếu ta lấy lôgarit, và ta có thể áp dụng công thức cho $\ln x$. Ta muốn nhiều hơn thế: giá trị của $\Gamma$ tại mỗi số phức $z$ ở ngoài $(-\infty, 0]$, kèm một cận sai số. Để làm việc đó, ta cần một lôgarit chỉnh hình của $\Gamma$. Với $z$ trong mặt phẳng có vết cắt, đặt
$$ \operatorname{Log} \Gamma(z) = -\gamma z - \operatorname{Log} z + \sum_{k=1}^{\infty} \Big( \frac zk - \operatorname{Log} \Big( 1 + \frac zk \Big) \Big) . $$ {#eq:eums-log-gamma}
Với $|w| \le \frac12$, chuỗi của lôgarit (@prop:cps-log-series) cho $|w - \operatorname{Log}(1 + w)| \le |w|^2$. Vậy với $|z| \le R$ và $k \ge 2R$, số hạng thứ $k$ có môđun không vượt quá $R^2/k^2$, và chuỗi hội tụ đều địa phương. Tổng của nó chỉnh hình trên mặt phẳng có vết cắt (@thm:cif-weierstrass) và nhận giá trị thực với $z > 0$. Theo @eq:gz-weierstrass, hàm mũ của tổng này là $\Gamma(z)$. Do đó với $z > 0$, tổng này là $\ln \Gamma(z)$.

Hàm này không phải là lôgarit chính của số $\Gamma(z)$. Phần ảo của $\operatorname{Log} \Gamma$ liên tục, và nó đi ra ngoài khoảng $(-\pi, \pi]$. @ex:eums-critical-line cho các con số cụ thể.

Công thức cần các tổng hữu hạn. Vì $\operatorname{Log}(1 + \frac zk) = \operatorname{Log}(z + k) - \ln k$, nên hai số hạng đứng trước chuỗi trong @eq:eums-log-gamma cùng với $n$ số hạng đầu tiên của chuỗi có tổng là
$$ -\gamma z - \operatorname{Log} z + z H_n + \ln n! - \sum_{k=1}^{n} \operatorname{Log}(z + k) . $$
Vì $H_n - \gamma - \ln n \to 0$,
$$ \operatorname{Log} \Gamma(z) = \lim_{n \to \infty} \Big( z \ln n + \ln n! - \sum_{k=0}^{n} \operatorname{Log}(z + k) \Big) . $$ {#eq:eums-log-gamma-limit}

## Công thức và sai số của nó

::: theorem thm:eums-stirling (Công thức Stirling trong mặt phẳng có vết cắt) {lean="none: Mathlib chỉ có công thức Stirling cho giai thừa"}
Cho $z \in \mathbb{C} \setminus (-\infty, 0]$, đặt $\theta = \operatorname{Arg} z \in (-\pi, \pi)$, và cho $m \ge 1$. Khi đó
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \sum_{j=1}^{m-1} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}} + R_m(z) , $$ {#eq:eums-stirling}
với
$$ R_m(z) = \frac{1}{2m} \int_0^\infty \frac{B_{2m} - \tilde B_{2m}(x)}{(z + x)^{2m}} \, dx , \qquad |R_m(z)| \le \frac{|B_{2m}|}{2m (2m - 1)} \cdot \frac{\sec^{2m}(\theta/2)}{|z|^{2m-1}} . $$ {#eq:eums-stirling-remainder}
Với $z > 0$ thực, $R_m(z)$ nằm giữa 0 và số hạng bị bỏ đầu tiên $\frac{B_{2m}}{2m(2m-1) z^{2m-1}}$.
:::

::: proof
Kế hoạch gồm ba bước. Ta áp dụng phép lấy tổng Euler-Maclaurin cho tổng trong @eq:eums-log-gamma-limit và cho $n \to \infty$. Sau đó ta chặn số hạng dư với $z$ thực nhờ dấu của nó. Cuối cùng ta so sánh số hạng dư tại $z$ với số hạng dư tại $|z|$.

*Bước 1: công thức.* Đặt $f(x) = \operatorname{Log}(z + x)$ với $x \ge 0$. Đường $z + x$ luôn ở trong mặt phẳng có vết cắt. Ta có $f^{(j)}(x) = (-1)^{j-1} (j - 1)! \, (z + x)^{-j}$ với $j \ge 1$, và $w \operatorname{Log} w - w$ là một nguyên hàm của $\operatorname{Log} w$. Vậy @eq:eums-even-form trên $[0, n]$ cho
$$ \sum_{k=0}^{n} \operatorname{Log}(z + k) = I + \frac{\operatorname{Log} z + \operatorname{Log}(z + n)}{2} + S + \frac{1}{2m} \int_0^n \frac{\tilde B_{2m}(x)}{(z + x)^{2m}} \, dx $$
với
$$ I = (z + n) \operatorname{Log}(z + n) - n - z \operatorname{Log} z , \qquad S = \sum_{j=1}^{m} \frac{B_{2j}}{2j (2j - 1)} \Big( \frac{1}{(z + n)^{2j-1}} - \frac{1}{z^{2j-1}} \Big) . $$
Ta lấy $z \ln n + \ln n!$ trừ đi đẳng thức này. Theo @thm:stirling, $\ln n! = (n + \frac12) \ln n - n + \frac12 \ln 2\pi + o(1)$. Các phần chứa $n$ là
$$ \Big( z + n + \frac12 \Big) \big( \ln n - \operatorname{Log}(z + n) \big) + \frac12 \ln 2\pi + o(1) . $$
Với $n > |z|$, ta có $\operatorname{Log}(z + n) - \ln n = \operatorname{Log}(1 + \frac zn) = \frac zn + O(n^{-2})$. Vậy các phần này tiến tới $-z + \frac12 \ln 2\pi$. Tích phân trên $[0, \infty)$ hội tụ tuyệt đối, vì $2m \ge 2$. Qua giới hạn, ta được
$$ \operatorname{Log} \Gamma(z) = \Big( z - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \sum_{j=1}^{m} \frac{B_{2j}}{2j (2j - 1) z^{2j-1}} - \frac{1}{2m} \int_0^\infty \frac{\tilde B_{2m}(x)}{(z + x)^{2m}} \, dx . $$ {#eq:eums-stirling-exact}
Tích phân của $(z + x)^{-2m}$ trên $[0, \infty)$ là $\frac{1}{(2m - 1) z^{2m-1}}$. Vậy số hạng với $j = m$ là $\frac{1}{2m} \int_0^\infty B_{2m} (z + x)^{-2m} dx$, và số hạng này cùng với tích phân cuối tạo thành $R_m(z)$.

*Bước 2: $z = r > 0$ thực.* Đặt $T_m = \frac{B_{2m}}{2m(2m-1) r^{2m-1}}$. Theo @lem:eums-sign, tử số $B_{2m} - \tilde B_{2m}(x)$ có dấu $(-1)^{m-1}$ hoặc bằng 0, và $T_m$ có cùng dấu đó. Vậy $R_m(r)$ cùng dấu với $T_m$, và $R_{m+1}(r)$ có dấu ngược lại. Từ $R_m(r) = T_m + R_{m+1}(r)$, ta thấy $R_m(r)$ nằm giữa 0 và $T_m$.

*Bước 3: $z$ phức.* Đặt $r = |z|$. Với $x \ge 0$,
$$ |z + x|^2 = r^2 + 2 r x \cos \theta + x^2 = (r + x)^2 - 4 r x \sin^2 \frac\theta2 \ge (r + x)^2 \cos^2 \frac\theta2 , $$ {#eq:eums-sector-inequality}
vì $4 r x \le (r + x)^2$. Ở đây $\cos \frac\theta2 > 0$. Tử số trong $R_m$ có dấu không đổi, nên
$$ |R_m(z)| \le \frac{\sec^{2m}(\theta/2)}{2m} \int_0^\infty \frac{|B_{2m} - \tilde B_{2m}(x)|}{(r + x)^{2m}} \, dx = \sec^{2m} \Big( \frac\theta2 \Big) \, |R_m(r)| \le \sec^{2m} \Big( \frac\theta2 \Big) \, |T_m| . $$
:::

Chuỗi $\sum_{j \ge 1} \frac{B_{2j}}{2j(2j-1) z^{2j-1}}$ là **chuỗi Stirling**. Chuỗi này bắt đầu bằng
$$ \frac{1}{12 z} - \frac{1}{360 z^3} + \frac{1}{1260 z^5} - \frac{1}{1680 z^7} + \cdots . $$ {#eq:eums-stirling-series}
Ta gọi các số hạng với $1 \le j \le n$ là *$n$ số hạng đầu tiên*. Số hạng dư sau chúng là $R_{n+1}(z)$.

Thừa số $\sec^{2m}(\theta/2)$ bằng 1 trên trục dương và bằng $2^m$ trên trục ảo. @fig:eums-sector cho thấy thừa số này tăng không bị chặn khi đến gần trục âm. Không thể khác được, vì $\Gamma$ có các cực điểm ở đó. Trong một hình quạt $|\operatorname{Arg} z| \le \pi - \delta$ với $0 < \delta < \pi$, thừa số này không vượt quá $\sin^{-2m}(\delta/2)$, và do đó $R_m(z) = O(|z|^{1-2m})$ với một hằng số chỉ phụ thuộc vào $m$ và $\delta$.

::: figure fig:eums-sector {fig=n23-eums-sector width=0.8}
Thừa số $\sec^{2m}(\theta/2)$ trong cận sai số của công thức Stirling, với $m = 1$ (nét liền), $m = 2$ (nét đứt) và $m = 4$ (nét chấm). Góc $\theta = \operatorname{Arg} z$ chạy từ $0$ đến $0.9 \pi$, và trục tung có thang lôgarit. Tại $\theta = \frac\pi2$, các giá trị là 2, 4 và 16.
:::

::: example ex:eums-critical-line (Độ lớn của hàm gamma trên đường tới hạn)
Cho $z = \frac12 + 20i$. Khi đó $|z| = 20.00625$ và $\theta = 1.5458015$, nên $\sec^2(\theta/2) = 1.9512$. Bảng dùng $m - 1$ số hạng của chuỗi, với $m = 1, 2, 3$.

| Số lượng số hạng | Giá trị xấp xỉ của $\operatorname{Log} \Gamma(z)$ | Sai số tuyệt đối | Cận |
| --- | --- | --- | --- |
| 0 | $-30.4970921303 + 39.9208935188 \, i$ | $4.2 \cdot 10^{-3}$ | $8.1 \cdot 10^{-3}$ |
| 1 | $-30.4969880287 + 39.9167294546 \, i$ | $3.5 \cdot 10^{-7}$ | $1.3 \cdot 10^{-6}$ |
| 2 | $-30.4969880027 + 39.9167291087 \, i$ | $2.5 \cdot 10^{-10}$ | $1.8 \cdot 10^{-9}$ |

Vậy $\ln |\Gamma(\frac12 + 20i)| = -30.496988$, và $|\Gamma(\frac12 + 20i)| = 5.69 \cdot 10^{-14}$. Phần ảo $39.9167$ là giá trị của một acgumen liên tục của $\Gamma$. Lôgarit chính của số $\Gamma(z)$ có phần ảo là $39.9167 - 12 \pi = 2.2176$.
:::

## Hàm Binet

Số hạng dư khi không dùng số hạng nào của chuỗi có một tên riêng. **Hàm Binet** là
$$ \mu(z) = R_1(z) = \operatorname{Log} \Gamma(z) - \Big( z - \frac12 \Big) \operatorname{Log} z + z - \frac12 \ln 2\pi , \qquad z \in \mathbb{C} \setminus (-\infty, 0] . $$ {#eq:eums-binet-definition}
Hàm này chỉnh hình, và $|\mu(z)| \le \frac{\sec^2(\theta/2)}{12 |z|}$. Trong nửa mặt phẳng phải, nó là một biến đổi Laplace.

::: proposition prop:eums-binet (Công thức thứ nhất của Binet) {lean="none: Mathlib chỉ có công thức Stirling cho giai thừa"}
Với $\operatorname{Re} z > 0$,
$$ \mu(z) = \int_0^\infty \Big( \frac{1}{e^t - 1} - \frac1t + \frac12 \Big) \frac{e^{-zt}}{t} \, dt . $$ {#eq:eums-binet}
:::

::: proof
Theo @eq:eums-stirling-remainder với $m = 1$, ta có $\mu(z) = \frac12 \int_0^\infty (B_2 - \tilde B_2(x)) (z + x)^{-2} \, dx$. Ta viết $(z + x)^{-2} = \int_0^\infty t \, e^{-(z + x) t} \, dt$. Hàm $B_2 - \tilde B_2$ có các giá trị trong $[0, \frac14]$, vì $B_2 - B_2(u) = u - u^2$. Vậy tích phân kép của giá trị tuyệt đối không vượt quá $\frac14 \int_0^\infty (\operatorname{Re} z + x)^{-2} \, dx < \infty$. Theo @thm:fub-fubini,
$$ \mu(z) = \frac12 \int_0^\infty t \, e^{-zt} \, G(t) \, dt , \qquad G(t) = \int_0^\infty (B_2 - \tilde B_2(x)) \, e^{-xt} \, dx . $$
Hàm dưới dấu tích phân của $G$ là một hàm tuần hoàn nhân với một hàm mũ. Các khoảng $[k, k + 1]$ cho một chuỗi hình học, nên
$$ G(t) = \frac{1}{1 - e^{-t}} \int_0^1 (u - u^2) \, e^{-ut} \, du = \frac{t (1 + e^{-t}) - 2 (1 - e^{-t})}{t^3 (1 - e^{-t})} = \frac{1}{t^2} \Big( 1 + \frac{2}{e^t - 1} \Big) - \frac{2}{t^3} . $$
Thừa số $\frac t2 G(t)$ bằng $\frac1t$ nhân với biểu thức trong ngoặc ở @eq:eums-binet.
:::

Biểu thức trong ngoặc chia cho $t$ là một hàm liên tục trên $[0, \infty)$ với giá trị $\frac{B_2}{2} = \frac1{12}$ tại 0. Chuỗi lũy thừa của hàm này tại 0 có các hệ số $\frac{B_{2j}}{(2j)!}$ ứng với $t^{2j-2}$. Nếu ta nhân chuỗi này với $e^{-zt}$ rồi lấy tích phân từng số hạng, ta lại được chuỗi Stirling. Nhưng chuỗi lũy thừa chỉ hội tụ với $|t| < 2\pi$, còn tích phân thì kéo dài đến vô cùng. Đó là lý do chuỗi Stirling phân kỳ, như mục tiếp theo cho thấy.

## Thương và các đường thẳng đứng

::: corollary cor:eums-ratio (Thương của các hàm gamma) {lean="none: Mathlib chỉ có công thức Stirling cho giai thừa"}
Cho $a, b \in \mathbb{C}$ và $0 < \delta < \pi$. Có các số $r_0$ và $K$ chỉ phụ thuộc vào $a$, $b$ và $\delta$ sao cho với $|z| \ge r_0$ và $|\operatorname{Arg} z| \le \pi - \delta$
$$ \frac{\Gamma(z + a)}{\Gamma(z + b)} = z^{a-b} \Big( 1 + \frac{(a - b)(a + b - 1)}{2z} + \rho(z) \Big) , \qquad |\rho(z)| \le \frac{K}{|z|^2} . $$ {#eq:eums-ratio}
:::

::: proof
Trước hết ta khai triển $\operatorname{Log} \Gamma(z + a)$. Mọi hằng số của ký hiệu $O$ trong chứng minh này chỉ phụ thuộc vào $a$, $b$ và $\delta$.

*Lôgarit của $z + a$.* Giả sử $|z| \ge 2 |a|$ và $|z| \sin \frac\delta2 \ge |a|$. Khi đó $|\operatorname{Arg}(1 + \frac az)| \le \frac\delta2$, vì $1 + \frac az$ nằm trong đĩa tâm 1 bán kính $\sin \frac\delta2$. Vậy $\operatorname{Arg} z + \operatorname{Arg}(1 + \frac az)$ thuộc $(-\pi, \pi)$. Do đó tổng này là $\operatorname{Arg}(z + a)$, và $\operatorname{Log}(z + a) = \operatorname{Log} z + \operatorname{Log}(1 + \frac az)$. Ta cũng có $|\operatorname{Arg}(z + a)| \le \pi - \frac\delta2$ và $|z + a| \ge \frac12 |z|$.

*Khai triển.* Ta dùng @thm:eums-stirling tại $z + a$ với $m = 2$. Khi đó $R_2(z + a) = O(|z|^{-3})$, và $\frac{1}{12(z + a)} = \frac{1}{12z} + O(|z|^{-2})$. Theo @prop:cps-log-series, $\operatorname{Log}(1 + \frac az) = \frac az - \frac{a^2}{2z^2} + O(|z|^{-3})$, nên
$$ \Big( z + a - \frac12 \Big) \operatorname{Log} \Big( 1 + \frac az \Big) = a + \frac{a^2 - a}{2z} + O(|z|^{-2}) . $$
Ta cộng các phần lại. Với $B_2(a) = a^2 - a + \frac16$, kết quả là
$$ \operatorname{Log} \Gamma(z + a) = \Big( z + a - \frac12 \Big) \operatorname{Log} z - z + \frac12 \ln 2\pi + \frac{B_2(a)}{2z} + O(|z|^{-2}) . $$ {#eq:eums-shifted-stirling}

*Thương.* Ta trừ đi cùng đẳng thức đó viết cho $b$. Vì $B_2(a) - B_2(b) = (a - b)(a + b - 1)$,
$$ \operatorname{Log} \Gamma(z + a) - \operatorname{Log} \Gamma(z + b) = (a - b) \operatorname{Log} z + \frac{(a - b)(a + b - 1)}{2z} + O(|z|^{-2}) . $$
Lấy hàm mũ hai vế, ta được @eq:eums-ratio, vì $e^w = 1 + w + O(|w|^2)$ với $w$ bị chặn.
:::

Ví dụ, $\frac{\Gamma(x + \frac12)}{\Gamma(x)} = \sqrt x \, (1 - \frac{1}{8x} + O(x^{-2}))$ khi $x \to \infty$. Giai thừa tăng nhanh hơn mọi lũy thừa, nhưng thương của hai hàm gamma có hiệu hai đối số cố định thì có dáng điệu như một lũy thừa.

::: corollary cor:eums-vertical (Độ lớn trên các đường thẳng đứng) {lean="none: Mathlib chỉ có công thức Stirling cho giai thừa"}
Cho $\sigma_1 \le \sigma_2$ là các số thực. Có một hằng số $K$ chỉ phụ thuộc vào $\sigma_1$ và $\sigma_2$ sao cho với $\sigma_1 \le \sigma \le \sigma_2$ và $t$ thực thỏa mãn $|t| \ge 1$
$$ |\Gamma(\sigma + it)| = \sqrt{2\pi} \, |t|^{\sigma - 1/2} \, e^{-\pi |t|/2} \, (1 + \rho) , \qquad |\rho| \le \frac{K}{|t|} . $$ {#eq:eums-vertical}
:::

::: proof
Vì $\Gamma(\bar z) = \overline{\Gamma(z)}$, chỉ cần xét $t \ge 1$. Đặt $z = \sigma + it$ và $\theta = \operatorname{Arg} z = \frac\pi2 - \arctan \frac\sigma t$. Với $t \ge 1$, góc này không vượt quá $\pi - \delta$ với một $\delta > 0$ chỉ phụ thuộc vào $\sigma_1$. Vậy @thm:eums-stirling với $m = 1$ cho
$$ \ln |\Gamma(z)| = \Big( \sigma - \frac12 \Big) \ln |z| - t \theta - \sigma + \frac12 \ln 2\pi + O \Big( \frac1t \Big) , $$
vì phần thực của $(z - \frac12) \operatorname{Log} z$ là $(\sigma - \frac12) \ln |z| - t \theta$. Mọi hằng số chỉ phụ thuộc vào $\sigma_1$ và $\sigma_2$. Ở đây $\ln |z| = \ln t + \frac12 \ln(1 + \sigma^2/t^2) = \ln t + O(t^{-2})$. Từ $|\arctan u - u| \le \frac13 |u|^3$, ta được $t \theta = \frac{\pi t}{2} - \sigma + O(t^{-2})$. Vậy
$$ \ln |\Gamma(\sigma + it)| = \Big( \sigma - \frac12 \Big) \ln t - \frac{\pi t}{2} + \frac12 \ln 2\pi + O \Big( \frac1t \Big) , $$
và hàm mũ của một số hạng $O(1/t)$ là $1 + O(1/t)$ với $t \ge 1$.
:::

Vậy $\Gamma$ giảm theo hàm mũ trên mỗi đường thẳng đứng, và phần thực của đối số chỉ làm thay đổi lũy thừa của $|t|$. Nhiều tích phân dọc theo các đường thẳng đứng hội tụ vì lý do này. Với $\sigma = \frac12$ và $t = 20$, phần chính của công thức là $\sqrt{2\pi} \, e^{-10\pi}$, và lôgarit của phần chính này là $-30.496988$. Việc kết quả khớp với @ex:eums-critical-line đến tất cả các chữ số ấy là điều riêng của đường tới hạn: trên đường này, $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ theo công thức phản xạ (@thm:gz-reflection), nên $\rho$ xấp xỉ bằng $-\frac12 e^{-2\pi t}$.

::: remark rem:eums-digamma (Đạo hàm)
Đạo hàm của $\operatorname{Log} \Gamma$ là hàm digamma $\psi = \Gamma'/\Gamma$ của @sec:gmfn-digamma. Trong một hình quạt hơi nhỏ hơn, đạo hàm của $R_m$ là $O(|z|^{-2m})$, theo công thức Cauchy trên một đĩa tâm $z$ có bán kính tỉ lệ với $|z|$. Vậy ta có thể lấy đạo hàm từng số hạng của @eq:eums-stirling: $\psi(z) = \operatorname{Log} z - \frac{1}{2z} - \sum_{j=1}^{m-1} \frac{B_{2j}}{2j z^{2j}} + O(|z|^{-2m})$. Tại $z = n$, đây là @eq:eums-gamma, vì $\psi(n) = H_{n-1} - \gamma$.
:::

::: check chk:eums-stirling
1. Cận sai số của @eq:eums-stirling với $m = 2$ tại $z = 10i$ lớn bao nhiêu?
2. Dùng @cor:eums-ratio để tìm giới hạn của $\sqrt n \, \binom{2n}{n} 4^{-n}$ khi $n \to \infty$.
3. Trong hai hàm $\Gamma(2 + it)$ và $\Gamma(-1 + it)$, hàm nào có môđun lớn hơn khi $t$ lớn, và lớn hơn xấp xỉ bao nhiêu lần?
:::
