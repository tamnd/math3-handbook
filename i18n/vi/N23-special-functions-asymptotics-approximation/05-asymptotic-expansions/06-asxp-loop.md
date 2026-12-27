---
title: "Hình quạt rộng hơn và các vòng"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/06-asxp-loop.md
source_hash: "e01cbaa4"
translator: agent
reviewed_by: ""
---

## Quay các tia

Tích phân $\int_0^\infty e^{-zt} f(t) \, dt$ cần $\operatorname{Re} z > c$. Nhưng hàm mà tích phân này xác định có thể có một thác triển, và khi đó khai triển có thể đúng trong một hình quạt rộng hơn. Nếu $f$ chỉnh hình trong một hình quạt quanh nửa trục dương, ta có thể quay đường lấy tích phân một góc $\varphi$. Trên tia $t = e^{i\varphi} s$, hàm mũ là $e^{-z e^{i\varphi} s}$, và hàm này giảm về 0 với $\operatorname{Re}(z e^{i\varphi}) > 0$. Đây là một nửa mặt phẳng khác của $z$. @fig:asxp-turn cho thấy các tia và các hình quạt.

::: figure fig:asxp-turn {fig=n23-asxp-turn width=1}
Bên trái: mặt phẳng của $t$. Hàm dưới dấu tích phân chỉnh hình trong hình quạt $|\arg t| < \beta$ với $\beta = 60^\circ$ (nhạt). Đường lấy tích phân có thể là nửa trục dương, hoặc các tia có góc $\pm \beta'$, ở đây với $\beta' = 50^\circ$. Bên phải: mặt phẳng của $z$. Tích phân trên tia có góc $\varphi$ hội tụ trong nửa mặt phẳng $\operatorname{Re}(z e^{i\varphi}) > 0$. Ba nửa mặt phẳng phủ hình quạt $|\arg z| < \frac\pi2 + \beta'$, tức là $140^\circ$. Các mũi tên chỉ $\arg z = 0$ và $\arg z = \pm \beta'$, là các hướng chính giữa của các nửa mặt phẳng ứng với $\varphi = 0$ và $\varphi = \mp \beta'$.
:::

::: theorem thm:asxp-watson-sector (Bổ đề Watson trong một hình quạt rộng hơn) {lean="none: Mathlib không có khai triển nào cho tích phân Laplace"}
Cho $0 < \beta \le \frac\pi2$, và cho $f$ chỉnh hình trong hình quạt $|\operatorname{Arg} t| < \beta$. Cho $0 < \lambda_0 < \lambda_1 < \cdots$ với $\lambda_n \to \infty$. Giả sử với mỗi $\beta' \in (0, \beta)$

1. khai triển $f(t) \sim \sum_{n \ge 0} a_n t^{\lambda_n - 1}$ đúng khi $t \to 0$, đều với $|\operatorname{Arg} t| \le \beta'$;
2. có các hằng số $C, c \ge 0$ sao cho $|f(t)| \le C e^{c |t|}$ với $|\operatorname{Arg} t| \le \beta'$ và $|t| \ge 1$.

Cho $0 < \delta < \beta$. Khi đó có một $R > 0$ và một hàm chỉnh hình $F$ trên hình quạt $W = \{ |z| > R, \ |\operatorname{Arg} z| < \frac\pi2 + \beta - \delta \}$ sao cho $F(z) = \int_0^\infty e^{-zt} f(t) \, dt$ với $z > R$ thực, và
$$ F(z) \sim \sum_{n=0}^{\infty} a_n \Gamma(\lambda_n) \, z^{-\lambda_n} \qquad (z \to \infty) , \ \text{đều trong } W . $$ {#eq:asxp-watson-sector}
:::

Theo định lý đồng nhất, $F$ là thác triển duy nhất của tích phân lên $W$. Chứng minh có bốn bước. Ta định nghĩa một tích phân cho mỗi tia. Ta chỉ ra rằng hai tia cho cùng một hàm ở những chỗ cả hai tích phân đều hội tụ. Ta chọn một tia tốt cho mỗi $z$. Cuối cùng ta áp dụng bổ đề Watson trên tia này.

::: proof
Đặt $\beta' = \beta - \frac\delta2$, và lấy $C$ và $c$ ứng với $\beta'$ này. Theo điều kiện thứ nhất với $N = 0$, và vì $f$ liên tục, có $K$ sao cho $|f(t)| \le K |t|^{\lambda_0 - 1}$ với $|\operatorname{Arg} t| \le \beta'$ và $|t| \le 1$.

*Một tia.* Với $|\varphi| \le \beta'$ đặt
$$ I_\varphi(z) = e^{i\varphi} \int_0^\infty e^{-z e^{i\varphi} s} f(e^{i\varphi} s) \, ds . $$ {#eq:asxp-ray}
Đây là tích phân của $e^{-zt} f(t)$ trên tia có góc $\varphi$. Tích phân này hội tụ tuyệt đối với $\operatorname{Re}(z e^{i\varphi}) > c$, và chỉnh hình trên miền đó theo @lem:gmfn-parameter.

*Hai tia cho cùng kết quả.* Cho $\varphi_1 < \varphi_2$ thuộc $[-\beta', \beta']$, và giả sử $\operatorname{Re}(z e^{i\varphi_j}) > c$ với $j = 1, 2$. Ta khẳng định rằng $I_{\varphi_1}(z) = I_{\varphi_2}(z)$. Hàm $\varphi \mapsto \operatorname{Re}(z e^{i\varphi}) = |z| \cos(\arg z + \varphi)$ lớn hơn $c \ge 0$ chỉ trên những khoảng mở có độ dài không vượt quá $\pi$, với các khoảng trống có độ dài ít nhất $\pi$ ở giữa chúng. Vì $\varphi_2 - \varphi_1 \le 2\beta' < \pi$, cả hai số đều nằm trong cùng một khoảng như vậy. Vậy có $m > c$ sao cho $\operatorname{Re}(z e^{i\varphi}) \ge m$ với $\varphi_1 \le \varphi \le \varphi_2$. Ta lấy tích phân của $e^{-zt} f(t)$ trên biên của miền $\rho \le |t| \le \rho'$, $\varphi_1 \le \operatorname{Arg} t \le \varphi_2$. Kết quả bằng 0 theo @thm:cint-simply-connected. Cung $|t| = \rho'$ đóng góp không quá $\pi \rho' C e^{(c - m) \rho'}$, và đại lượng này tiến tới 0 khi $\rho' \to \infty$. Cung $|t| = \rho$ đóng góp không quá một hằng số nhân với $\rho \cdot \rho^{\lambda_0 - 1}$, và đại lượng này tiến tới 0 khi $\rho \to 0$. Vậy hai tia cho cùng một tích phân.

*Một tia tốt.* Lấy $R > c / \sin \frac\delta2$ và cho $z \in W$ với $\theta = \operatorname{Arg} z$. Khi đó $|\theta| < \frac\pi2 - \frac\delta2 + \beta'$. Ta lấy $\varphi = 0$ nếu $|\theta| \le \frac\pi2 - \frac\delta2$, lấy $\varphi = -\beta'$ nếu $\theta > \frac\pi2 - \frac\delta2$, và lấy $\varphi = \beta'$ nếu $\theta < -(\frac\pi2 - \frac\delta2)$. Vì $\beta' \le \frac\pi2 - \frac\delta2$, trong mỗi trường hợp ta có
$$ |\theta + \varphi| \le \frac\pi2 - \frac\delta2 , \qquad \operatorname{Re}(z e^{i\varphi}) \ge |z| \sin \frac\delta2 > c . $$
Vậy ba tập mở $W_\varphi = \{ z \in W : \operatorname{Re}(z e^{i\varphi}) > c \}$ với $\varphi \in \{ -\beta', 0, \beta' \}$ phủ $W$. Ta đặt $F = I_\varphi$ trên $W_\varphi$. Theo bước thứ hai, $F$ được định nghĩa tốt, và $F$ chỉnh hình trên $W$.

*Khai triển.* Với ba góc này, đặt $g(s) = f(e^{i\varphi} s)$. Khi đó $g(s) \sim \sum a_n e^{i\varphi(\lambda_n - 1)} s^{\lambda_n - 1}$ khi $s \to 0+$, và $\int_0^\infty |g(s)| e^{-(c+1)s} \, ds < \infty$. Ta áp dụng @thm:asxp-watson cho $g$ tại điểm $\zeta = z e^{i\varphi}$ với $|\operatorname{Arg} \zeta| \le \frac\pi2 - \frac\delta2$. Vì $\operatorname{Arg} \zeta = \theta + \varphi$, ta có $\zeta^{-\lambda_n} = z^{-\lambda_n} e^{-i\varphi \lambda_n}$. Vậy số hạng thứ $n$ của $I_\varphi(z)$ là
$$ e^{i\varphi} \, a_n e^{i\varphi(\lambda_n - 1)} \, \Gamma(\lambda_n) \, z^{-\lambda_n} e^{-i\varphi \lambda_n} = a_n \Gamma(\lambda_n) z^{-\lambda_n} . $$
Cả ba tia cho cùng các số hạng, và với mỗi $N$ chỉ có ba hằng số. Đây chính là @eq:asxp-watson-sector.
:::

::: example ex:asxp-sector (Hàm Binet)
Cho $f(t) = \frac1t \big( \frac{1}{e^t - 1} - \frac1t + \frac12 \big)$, như ở cuối @sec:asxp-watson. Các cực điểm của hàm này là các điểm $2\pi i k$ với $k \ne 0$, và trong mỗi hình quạt $|\operatorname{Arg} t| \le \beta' < \frac\pi2$ hàm bị chặn với $|t| \ge 1$. Vậy ta có thể lấy $\beta = \frac\pi2$. Định lý cho chuỗi Stirling của $\mu(z)$, đều với $|\operatorname{Arg} z| \le \pi - \delta$. Đây là toàn bộ mặt phẳng có vết cắt, trừ một hình quạt nhỏ quanh nửa trục âm. Không thể được nhiều hơn, vì $\Gamma$ có các cực điểm trên nửa trục này.
:::

Hạn chế $\beta \le \frac\pi2$ chỉ nhằm giữ $|\arg z| < \pi$. Nếu $f$ chỉnh hình với $|\arg t| < \beta$ trong đó $\beta > \frac\pi2$ thì cùng chứng minh đó với nhiều tia hơn cho một hàm của $|z| > R$ và $\arg z$ thuộc $(-\frac\pi2 - \beta + \delta, \, \frac\pi2 + \beta - \delta)$. Hàm này có thể nhận các giá trị khác nhau ứng với $\arg z$ và $\arg z + 2\pi$, nên nó là một hàm trên mặt Riemann của lôgarit. @sec:asxp-stokes làm điều này cho $S$, với các cận tường minh.

## Tích phân trên một vòng

Các lũy thừa $t^{\lambda - 1}$ với $\lambda \le 0$ không khả tích tại 0, nên bổ đề Watson loại trừ chúng. Một đường đi vòng quanh 0 không gặp trở ngại này. Đường đó cũng phải giữ cho $e^{xt}$ nhỏ ở vô cùng, nên cả hai đầu của đường nằm trong nửa mặt phẳng trái. Với $0 < \eta < \frac\pi2$ và $r > 0$, gọi $H_{r,\eta}$ là [[hankel-contour|chu tuyến Hankel]] của @sec:gmfn-hankel. Chu tuyến này đi từ vô cùng vào trên tia $\operatorname{Arg} t = -\pi + \eta$, đi vòng quanh 0 trên đường tròn $|t| = r$, và đi ra trên tia $\operatorname{Arg} t = \pi - \eta$.

::: theorem thm:asxp-loop (Bổ đề Watson cho các vòng) {lean="none: Mathlib không có tích phân trên một vòng thuộc loại này"}
Cho $0 < \eta < \frac\pi2$, và cho $f$ chỉnh hình với $|\operatorname{Arg} t| < \pi$. Giả sử trong hình quạt đóng $|\operatorname{Arg} t| \le \pi - \eta$ có các hằng số $C, c \ge 0$ sao cho $|f(t)| \le C e^{c|t|}$ với $|t| \ge 1$, và giả sử
$$ f(t) \sim \sum_{n=0}^{\infty} a_n t^{\lambda_n - 1} \qquad (t \to 0) , \ \text{đều với } |\operatorname{Arg} t| \le \pi - \eta , $$
với các số thực $\lambda_0 < \lambda_1 < \cdots$ và $\lambda_n \to \infty$. Khi đó với $x > c / \cos \eta$, tích phân
$$ J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} f(t) \, dt $$ {#eq:asxp-loop}
hội tụ tuyệt đối và không phụ thuộc vào $r > 0$, và
$$ J(x) \sim \sum_{n=0}^{\infty} \frac{a_n}{\Gamma(1 - \lambda_n)} \, x^{-\lambda_n} \qquad (x \to +\infty) . $$ {#eq:asxp-loop-expansion}
Các số hạng với $\lambda_n \in \{1, 2, 3, \dots\}$ bằng 0.
:::

Bán kính tốt nhất là $r = \frac1x$. Khi đó đường tròn có đúng cỡ mà trên đó $e^{xt}$ thay đổi.

::: proof
Trên các tia $|e^{xt}| = e^{-x |t| \cos \eta}$, nên tích phân hội tụ tuyệt đối nếu $x \cos \eta > c$. Với hai bán kính, hiệu của hai tích phân là một tích phân trên một đường cong đóng trong mặt phẳng có vết cắt, nên hiệu này bằng 0 (@thm:cint-simply-connected).

*Một lũy thừa.* Với $\lambda$ thực và $x > 0$, ta lấy $r = \frac1x$ và thế $\tau = xt$. Phép thế này biến $H_{1/x,\eta}$ thành $H_{1,\eta}$ và giữ nguyên $\operatorname{Arg}$, nên
$$ \frac{1}{2\pi i} \int_{H_{1/x,\eta}} e^{xt} t^{\lambda - 1} \, dt = \frac{x^{-\lambda}}{2\pi i} \int_{H_{1,\eta}} e^\tau \tau^{\lambda - 1} \, d\tau = \frac{x^{-\lambda}}{\Gamma(1 - \lambda)} , $$
theo tích phân Hankel (@thm:gmfn-hankel) với $z = 1 - \lambda$. Với $\lambda = 1, 2, 3, \dots$, giá trị này bằng 0.

*Số hạng dư.* Cố định $N \ge 0$ và đặt $r_N(t) = f(t) - \sum_{n<N} a_n t^{\lambda_n - 1}$. Có $K$ và $T \in (0, 1]$ sao cho $|r_N(t)| \le K |t|^{\lambda_N - 1}$ với $|\operatorname{Arg} t| \le \pi - \eta$ và $|t| \le T$. Với $|t| \ge T$ trong hình quạt này, ta có $|r_N(t)| \le C' e^{c' |t|}$ với $c' = c + 1$ và một $C'$ nào đó, vì $f$ và các lũy thừa có một cận như vậy. Cho $x > \frac1T$ và $x \cos \eta > c'$, và lấy $r = \frac1x$. Tích phân $\frac{1}{2\pi i} \int e^{xt} r_N(t) \, dt$ có ba phần.

- Trên đường tròn, ta có $|e^{xt}| \le e$, và độ dài của phần đường tròn này không vượt quá $\frac{2\pi}{x}$. Vậy phần này không vượt quá $\frac{1}{2\pi} \cdot \frac{2\pi}{x} \cdot e K x^{1 - \lambda_N} = e K x^{-\lambda_N}$.
- Trên hai tia với $\frac1x \le |t| \le T$, ta thế $u = x |t|$. Phần này không vượt quá $\frac{K}{\pi} \, x^{-\lambda_N} \int_1^\infty u^{\lambda_N - 1} e^{-u \cos \eta} \, du$, và tích phân là một số hữu hạn.
- Trên hai tia với $|t| \ge T$, cận là $\frac{C'}{\pi} \int_T^\infty e^{-(x \cos \eta - c') \rho} \, d\rho = \frac{C'}{\pi} \cdot \frac{e^{-(x \cos \eta - c') T}}{x \cos \eta - c'}$. Cận này nhỏ cỡ hàm mũ.

Vậy sai số sau $N$ số hạng là $O(x^{-\lambda_N})$.
:::

Chỉ các giá trị của $f$ ở gần 0 cho ra các số hạng. Nếu $f$ có các điểm kỳ dị khác trong nửa mặt phẳng trái thì chu tuyến cũng phải đi vòng quanh các điểm đó, và các phần ở gần chúng nhỏ cỡ hàm mũ so với các lũy thừa của $x$. Trong Chương 10, biến đổi Laplace ngược là một tích phân thuộc loại này, và một điểm kỳ dị của biến đổi tại 0 cho dáng điệu của hàm gốc khi thời gian lớn.

::: example ex:asxp-loop (Tích phân Dawson)
Cho $f(t) = \frac{t^{-1/2}}{1 + t}$. Hàm này chỉnh hình trong mặt phẳng có vết cắt, và $f(t) = \sum (-1)^n t^{n - 1/2}$ ở gần 0. Vậy $\lambda_n = n + \frac12$. Theo công thức phản xạ (@thm:gz-reflection), $\frac{1}{\Gamma(\frac12 - n)} = \frac{(-1)^n}{\pi} \Gamma(n + \frac12) = \frac{(-1)^n}{\sqrt\pi} (\frac12)_n$. Các dấu triệt tiêu lẫn nhau, và đối với $J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} f(t) \, dt$, định lý cho
$$ J(x) \sim \frac{1}{\sqrt{\pi x}} \sum_{n=0}^{\infty} \Big( \frac12 \Big)_n x^{-n} = \frac{1}{\sqrt{\pi x}} \Big( 1 + \frac{1}{2x} + \frac{3}{4x^2} + \frac{15}{8x^3} + \cdots \Big) . $$ {#eq:asxp-dawson}

Hàm $J$ là hàm nào? Vì $(1 + t) f(t) = t^{-1/2}$, phép lấy đạo hàm dưới dấu tích phân cho $J'(x) + J(x) = \frac{1}{2\pi i} \int_{H_{r,\eta}} e^{xt} t^{-1/2} \, dt = \frac{1}{\sqrt{\pi x}}$. Với $r = \frac1x$ và $x \to 0+$, đường tròn đóng góp không quá $e r \cdot \frac{r^{-1/2}}{r - 1} \to 0$, và các tia đóng góp không quá $\frac1\pi \int_r^\infty \frac{\rho^{-1/2}}{\rho - 1} \, d\rho \to 0$. Vậy $J(x) \to 0$ khi $x \to 0+$, và
$$ J(x) = e^{-x} \int_0^x \frac{e^s}{\sqrt{\pi s}} \, ds = \frac{2}{\sqrt\pi} \, e^{-x} \int_0^{\sqrt x} e^{u^2} \, du . $$
Tại $x = 10$, ta có $\sqrt{10 \pi} \, J(10) = 1.0607516$, và các tổng riêng là $1$, $1.05$, $1.0575$, $1.059375$, $1.0600313$.
:::

Mọi số hạng trong @eq:asxp-dawson đều dương, nên ở đây sai số không đổi dấu sau mỗi bước. Hai mục tiếp theo cho thấy các chuỗi như vậy sinh ra từ đâu, và vì sao chúng khó lấy tổng hơn các chuỗi đan dấu.

::: check chk:asxp-loop
1. Cho $f(t) = \frac{1}{1 + t^2}$. Với những $\beta$ nào thì áp dụng được @thm:asxp-watson-sector? Khai triển đúng trong hình quạt nào?
2. Tìm khai triển của $J(x)$ trong @eq:asxp-loop đối với $f(t) = \frac{1}{t^2 (1 + t)}$ từ @eq:asxp-loop-expansion. Sau đó tính $J(x)$ bằng thặng dư, và giải thích sự khác nhau.
3. Vì sao định lý sai đối với tích phân thực $\int_0^\infty$ thay cho tích phân trên vòng nếu $\lambda_0 = -\frac12$?
:::
