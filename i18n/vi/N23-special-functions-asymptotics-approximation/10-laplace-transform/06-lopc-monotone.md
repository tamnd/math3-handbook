---
title: "Hàm đơn điệu hoàn toàn"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/06-lopc-monotone.md
source_hash: "1ac0342d"
translator: agent
reviewed_by: ""
---

## Dấu của mọi đạo hàm

Biến đổi của một hàm $f \ge 0$ là dương và giảm. Một điều mạnh hơn cũng đúng. Theo @eq:lopc-derivative, $(-1)^n F^{(n)}(s) = \int_0^\infty t^n e^{-st} f(t) \, dt \ge 0$ với mỗi $n$. Những hàm nào có tính chất này?

::: definition def:lopc-completely-monotone (Hàm đơn điệu hoàn toàn) {lean="none: Mathlib có khái niệm hàm đơn điệu tuyệt đối, ứng với trường hợp mọi đạo hàm không âm; mối liên hệ sẽ có cùng với tệp Lean của tập này"}
Một **hàm đơn điệu hoàn toàn** là một hàm $F : (0, \infty) \to \mathbb{R}$ có đạo hàm mọi cấp và
$$ (-1)^n F^{(n)}(s) \ge 0 \qquad \text{với mọi } s > 0 \text{ và } n = 0, 1, 2, \dots $$ {#eq:lopc-completely-monotone}
:::

Vậy $F$ không âm, giảm và lồi, hàm $-F'$ cũng có các tính chất này, và cứ thế tiếp tục. Các ví dụ là $\frac1s$, $e^{-s}$ và mọi hằng số $\ge 0$. @fig:lopc-monotone cho thấy $\frac{1}{s + 1}$. Hàm $\frac1s$ là biến đổi của hàm hằng 1. Hàm $e^{-s}$ và các hằng số dương không phải là biến đổi của các hàm $f \ge 0$, như tính duy nhất dưới đây cho thấy, nhưng chúng là tích phân của $e^{-st}$ đối với một độ đo. Với khối lượng điểm tại $t = 1$, tích phân là $e^{-s}$, và với khối lượng điểm tại $t = 0$, tích phân là 1.

::: figure fig:lopc-monotone {fig=n23-lopc-monotone width=0.8}
Hàm đơn điệu hoàn toàn $F(s) = \frac{1}{s + 1}$ và ba đạo hàm đầu tiên của nó, $F'(s) = -\frac{1}{(s+1)^2}$, $F''(s) = \frac{2}{(s+1)^3}$ và $F'''(s) = -\frac{6}{(s+1)^4}$, với $0 \le s \le 3$. Các dấu đan xen, và mỗi đường cong tiến tới 0 mà không đổi chiều.
:::

## Định lý Bernstein

::: theorem thm:lopc-bernstein (Bernstein) {lean="none: Mathlib không có định lý biểu diễn nào cho các hàm đơn điệu hoàn toàn"}
Một hàm $F : (0, \infty) \to \mathbb{R}$ là đơn điệu hoàn toàn khi và chỉ khi có một độ đo Borel dương $\mu$ trên $[0, \infty)$ với
$$ F(s) = \int_{[0, \infty)} e^{-st} \, d\mu(t) < \infty \qquad \text{với mọi } s > 0 . $$ {#eq:lopc-bernstein}
Độ đo $\mu$ là duy nhất. Khối lượng toàn phần của $\mu$ là $F(0+) \le \infty$, và $\mu(\{0\}) = F(\infty) = \lim_{s \to \infty} F(s)$.
:::

Phần chính là việc dựng $\mu$ từ $F$. Kế hoạch như sau.

1. Nếu $F$ là biến đổi của một hàm, thì hàm ấy là giới hạn của các hàm $L_n$ trong công thức Post-Widder. Đối với một hàm $F$ đơn điệu hoàn toàn, các hàm này tồn tại và $\ge 0$. Vì vậy ta lấy chúng làm mật độ.
2. Với $F(0+) < \infty$, ta chỉ ra rằng mỗi $L_n$ có cùng một khối lượng toàn phần, $F(0+) - F(\infty)$. Công thức Taylor tại điểm $\infty$ cho lại $F$ từ $L_n$, với một nhân tiến tới $e^{-su}$ một cách đều.
3. Các hàm phân phối của những mật độ này bị chặn và không giảm. Theo bổ đề chọn của @sec:opol-favard, một dãy con hội tụ tại mọi điểm. Giới hạn là hàm phân phối của $\mu$, và ta có thể qua giới hạn trong tích phân.
4. Với $F(0+) = \infty$, ta áp dụng điều này cho $F(s + \varepsilon)$. Tính duy nhất cho thấy các độ đo ứng với các $\varepsilon$ khác nhau thuộc về cùng một độ đo $\mu$.

::: proof
*Từ độ đo đến hàm.* Giả sử @eq:lopc-bernstein đúng, và cho $a > 0$. Với $s > a$ và $n \ge 0$, đạo hàm cấp $n$ của $e^{-st}$ theo $s$ có môđun không vượt quá $t^n e^{-at}$, và đại lượng này không vượt quá $C_n e^{-at/2}$. Hàm cuối cùng khả tích đối với $\mu$, vì $F(\frac a2) < \infty$. Vậy ta có thể lấy đạo hàm dưới dấu tích phân bao nhiêu lần tùy ý (@thm:mct-parameter-derivative). Điều này cho $(-1)^n F^{(n)}(s) = \int t^n e^{-st} \, d\mu(t) \ge 0$ với $s > a$, và $a > 0$ là tùy ý.

*Khối lượng.* Khi $s$ giảm về 0, $e^{-st}$ tăng đến 1. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), $F(0+) = \mu([0, \infty))$. Khi $s \to \infty$, $e^{-st}$ tiến tới 0 với $t > 0$ và bằng 1 với $t = 0$. Theo định lý hội tụ bị trội, $F(\infty) = \mu(\{0\})$.

*Tính duy nhất.* Ta chỉ ra một điều mạnh hơn: nếu $\mu$ và $\nu$ là các độ đo Borel dương trên $[0, \infty)$ mà các tích phân $\int e^{-st} \, d\mu$ và $\int e^{-st} \, d\nu$ hữu hạn và bằng nhau với mọi $s > a$, trong đó $a \ge 0$ là một số nào đó, thì $\mu = \nu$. Đặt $M(v) = \mu([0, v])$. Số này hữu hạn, vì $M(v) \le e^{sv} \int e^{-st} \, d\mu(t)$ với $s > a$. Vì $e^{-st} = \int_t^\infty s e^{-sv} \, dv$ với $s > 0$, định lý Tonelli (@thm:fub-tonelli) cho
$$ \int_{[0, \infty)} e^{-st} \, d\mu(t) = s \int_0^\infty e^{-sv} M(v) \, dv . $$ {#eq:lopc-measure-by-parts}
Vậy $M$ và hàm tương ứng của $\nu$ có cùng một biến đổi với $s > a$. Cả hai đều liên tục phải. Theo @cor:lopc-unique, chúng bằng nhau tại mọi điểm, và do đó $\mu = \nu$ theo @thm:omeas-stieltjes.

*Các đạo hàm ở hai đầu.* Cho $F$ là một hàm đơn điệu hoàn toàn với $F(0+) < \infty$, và đặt $G_n = (-1)^n F^{(n)}$. Khi đó $G_n \ge 0$, $G_n' = -G_{n+1} \le 0$, và $G_n$ giảm. Ta khẳng định rằng với $n \ge 1$,
$$ s^n G_n(s) \to 0 \quad \text{khi } s \to 0+ \text{ và khi } s \to \infty . $$ {#eq:lopc-ends}
Vì $G_n$ giảm, $\frac s2 G_n(s) \le \int_{s/2}^s G_n = G_{n-1}(\frac s2) - G_{n-1}(s)$. Với $n = 1$, vế phải là $F(\frac s2) - F(s)$, và vế này tiến tới 0 ở cả hai đầu, vì $F$ có giới hạn hữu hạn ở đó. Với $n \ge 2$, ta được $s^n G_n(s) \le 2^n (\frac s2)^{n-1} G_{n-1}(\frac s2)$, và phép quy nạp cho khẳng định này.

*Các mật độ.* Với $n \ge 1$ và $u > 0$, đặt
$$ L_n(u) = \frac{1}{n!} \Big( \frac nu \Big)^{n+1} G_n\Big( \frac nu \Big) \ge 0 . $$
Ta khẳng định rằng với $x > 0$,
$$ F(x) - F(\infty) = \frac{1}{(n-1)!} \int_x^\infty (y - x)^{n-1} G_n(y) \, dy = \int_0^\infty \Big( 1 - \frac{xu}{n} \Big)_+^{n-1} L_n(u) \, du , $$ {#eq:lopc-taylor}
trong đó $w_+ = \max(w, 0)$, và với $n = 1$, nhân bằng 1 khi $u < \frac1x$ và bằng 0 khi $u \ge \frac1x$. Với $n = 1$, tích phân thứ nhất là $\int_x^\infty (-F')$, nên đẳng thức thứ nhất đúng. Ta đi từ $n - 1$ đến $n$ bằng tích phân từng phần:
$$ \int_x^\infty (y - x)^{n-1} G_n(y) \, dy = \Big[ -(y - x)^{n-1} G_{n-1}(y) \Big]_x^\infty + (n - 1) \int_x^\infty (y - x)^{n-2} G_{n-1}(y) \, dy . $$
Biểu thức trong ngoặc vuông bằng 0 theo @eq:lopc-ends. Đẳng thức thứ hai trong @eq:lopc-taylor là phép thế $y = \frac nu$. Khi $x \to 0+$, nhân tăng đến 1. Vậy theo định lý hội tụ đơn điệu,
$$ \int_0^\infty L_n(u) \, du = F(0+) - F(\infty) . $$ {#eq:lopc-density-mass}

*Một giới hạn đều.* Đặt $\varphi_n(w) = (1 - \frac wn)_+^{n-1}$ với $w \ge 0$ và $n \ge 2$. Các hàm này giảm, có giá trị trong $[0, 1]$, và $\varphi_n(w) \to e^{-w}$ với mỗi $w$. Sự hội tụ là đều trên $[0, \infty)$. Để thấy điều này, cho $\varepsilon > 0$ và chọn các điểm $0 = w_0 < w_1 < \dots < w_m$ sao cho $e^{-w}$ thay đổi không quá $\varepsilon$ trên mỗi $[w_{j-1}, w_j]$ và $e^{-w_m} \le \varepsilon$. Với $n$ lớn, hiệu $|\varphi_n - e^{-w}|$ không vượt quá $\varepsilon$ tại mọi $w_j$. Cả hai hàm đều giảm, nên hiệu này không vượt quá $2\varepsilon$ ở giữa hai điểm liên tiếp trong các điểm này và ở sau $w_m$.

Cùng với khối lượng @eq:lopc-density-mass, điều này biến @eq:lopc-taylor thành
$$ F(x) = F(\infty) + \lim_{n \to \infty} \int_0^\infty e^{-xu} L_n(u) \, du \qquad (x > 0) . $$ {#eq:lopc-almost}

*Giới hạn của các độ đo.* Đặt $M_n(v) = F(\infty) + \int_0^v L_n(u) \, du$ với $v \ge 0$ và $M_n(v) = 0$ với $v < 0$. Các hàm này không giảm và có giá trị trong $[0, F(0+)]$. Như trong @eq:lopc-measure-by-parts,
$$ F(\infty) + \int_0^\infty e^{-xu} L_n(u) \, du = x \int_0^\infty e^{-xv} M_n(v) \, dv . $$
Theo @lem:opol-selection, có một dãy con sao cho $M_{n_j}(v) \to M(v)$ với mọi $v$, và $M$ không giảm, có giá trị trong $[0, F(0+)]$. Theo định lý hội tụ bị trội và @eq:lopc-almost,
$$ F(x) = x \int_0^\infty e^{-xv} M(v) \, dv \qquad (x > 0) . $$
Gọi $\mu$ là độ đo Lebesgue-Stieltjes của hàm $M(v+)$, một hàm không giảm và liên tục phải (@thm:omeas-stieltjes). Độ đo này không có khối lượng trên $(-\infty, 0)$, nơi $M = 0$, nên $\mu([0, v]) = M(v+)$ với $v \ge 0$. Giá trị này bằng $M(v)$ trừ tại một tập đếm được các điểm. Vậy @eq:lopc-measure-by-parts cho $\int e^{-xt} \, d\mu(t) = F(x)$ với mọi $x > 0$.

*Các hàm có $F(0+) = \infty$.* Với $\varepsilon > 0$, hàm $s \mapsto F(s + \varepsilon)$ đơn điệu hoàn toàn, và giới hạn của nó tại 0 là $F(\varepsilon) < \infty$. Vậy hàm này có một độ đo $\mu_\varepsilon$. Gọi $\nu_\varepsilon$ là độ đo có mật độ $e^{\varepsilon t}$ đối với $\mu_\varepsilon$. Với $s > \varepsilon$,
$$ \int e^{-st} \, d\nu_\varepsilon(t) = \int e^{-(s - \varepsilon) t} \, d\mu_\varepsilon(t) = F(s) . $$
Nếu $\varepsilon$ và $\varepsilon'$ là hai số dương, thì $\nu_\varepsilon$ và $\nu_{\varepsilon'}$ có cùng các tích phân với mọi $s > \max(\varepsilon, \varepsilon')$. Theo tính duy nhất ở trên, chúng bằng nhau. Vậy mọi $\nu_\varepsilon$ là cùng một độ đo $\mu$, và @eq:lopc-bernstein đúng với mỗi $s > 0$.
:::

Chứng minh này cho thấy vì sao công thức với các số thực là hữu ích. Tích phân Bromwich sẽ cho một hàm $f$, nhưng nó không cho thấy rằng $f \ge 0$, và ở đây $f$ có thể không tồn tại.

::: example ex:lopc-monotone (Những hàm nào đơn điệu hoàn toàn?)
Hàm $\frac{1}{s + 1}$ đơn điệu hoàn toàn, vì $(-1)^n F^{(n)}(s) = \frac{n!}{(s + 1)^{n+1}} > 0$. Độ đo của hàm này có mật độ $e^{-t}$. Khối lượng toàn phần là $F(0+) = 1$.

Hàm $\frac1s$ có độ đo Lebesgue trên $[0, \infty)$, với khối lượng vô hạn. Tổng quát hơn, $s^{-a}$ với $a > 0$ có mật độ $\frac{t^{a-1}}{\Gamma(a)}$.

Hàm $F(s) = \ln\big( 1 + \frac1s \big)$ có mật độ $\frac{1 - e^{-t}}{t}$. Để chứng minh, gọi $H$ là biến đổi của mật độ này. Khi đó $H'(s) = -\int_0^\infty (1 - e^{-t}) e^{-st} \, dt = \frac{1}{s + 1} - \frac1s = F'(s)$, và cả $H$ lẫn $F$ đều tiến tới 0 khi $s \to \infty$.

Hàm $e^{-s^2}$ dương và giảm trên $(0, \infty)$, nhưng không đơn điệu hoàn toàn. Dấu sai đầu tiên nằm ở đạo hàm cấp hai, $(4s^2 - 2) e^{-s^2}$, và đạo hàm này âm với $s < \frac{1}{\sqrt2}$. Tại $s = \frac12$, giá trị ấy bằng $-e^{-1/4} = -0.7788$.
:::

Định lý Bernstein cũng cho những tính chất mà các dấu không cho thấy ngay. Một hàm đơn điệu hoàn toàn là thu hẹp của một hàm chỉnh hình với $\operatorname{Re} s > 0$, theo cùng phép lấy đạo hàm dưới dấu tích phân với $s$ phức. Nếu hàm ấy bằng 0 tại một điểm $s > 0$, thì $\mu = 0$, và do đó $F = 0$ ở mọi nơi. Ngoài ra, bất đẳng thức Cauchy-Schwarz cho $\int t e^{-st} \, d\mu$ cho ta $F'(s)^2 \le F(s) F''(s)$, nên $\ln F$ lồi nếu $F \ne 0$. Tại mỗi điểm, hàm $e^{-s^2}$ đều không qua được phép thử cuối cùng này.

::: pitfall pit:lopc-finitely-many-signs (Hữu hạn dấu là chưa đủ)
Các dấu phải đúng ở mọi cấp. Hàm $F(s) = \big( (1 - s)_+ \big)^{5}$ có các đạo hàm liên tục đến cấp 4, và tất cả đều có dấu đúng. Nhưng hàm này không đơn điệu hoàn toàn, vì đạo hàm cấp 5 của nó có bước nhảy tại $s = 1$. Không cách sửa nào ở gần $s = 1$ giúp được: hàm $F$ bằng 0 với $s \ge 1$, còn một hàm đơn điệu hoàn toàn bằng 0 tại một điểm thì bằng 0 ở mọi nơi.
:::

::: check chk:lopc-monotone
1. Tìm độ đo của $F(s) = \frac{1 + e^{-s}}{s} + 2$.
2. Hàm $\frac{1}{1 + s^2}$ có đơn điệu hoàn toàn không?
3. Cho $F(s) = \int e^{-st} \, d\mu(t)$ như trong định lý Bernstein. Độ đo của hàm $F(s + 1)$ là gì, và độ đo của $e^{-s} F(s)$ là gì?
:::
