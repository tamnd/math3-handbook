---
title: "Công thức Stirling trong mặt phẳng phức"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/04-anzf-stirling.md
source_hash: "48dcec10"
translator: agent
reviewed_by: ""
---

Thừa số $X(s)$ chứa các hàm gamma, nên ta cần độ lớn của $\Gamma(z)$ ở xa trục thực. Công thức Stirling cho $n!$ (@thm:stirling) có dùng được cho $z$ phức không? Đặt
$$ S(z) = \big( z - \tfrac12 \big) \log z - z + \tfrac12 \log 2\pi . $$ {#eq:anzf-stirling-main}
Bảng cho khoảng cách từ $\log \Gamma(z)$ tới $S(z)$.

| $z$ | $1$ | $10$ | $1 + 5i$ | $\frac12 + 10i$ | $-3 + 3i$ | $-10 + 10i$ |
|---|---|---|---|---|---|---|
| $\lvert \log\Gamma(z) - S(z) \rvert$ | $0.08106$ | $0.00833$ | $0.01636$ | $0.00833$ | $0.01964$ | $0.00589$ |
| $1/(12 \lvert z \rvert)$ | $0.08333$ | $0.00833$ | $0.01634$ | $0.00832$ | $0.01964$ | $0.00589$ |

Sai số gần với $\frac{1}{12|z|}$ theo mọi hướng này. Điều đó không còn đúng ở gần trục thực âm, nơi $\Gamma$ có các cực điểm, nên một định lý phải giữ $z$ cách xa tia này.

## Lôgarit nào

Trong mặt phẳng bỏ đi $(-\infty, 0]$, hàm $\Gamma$ không có không điểm và không có cực điểm, nên ở đó nó có một lôgarit chỉnh hình (@cor:cint-log-simply-connected). Ta ký hiệu $\log \Gamma(z)$ là lôgarit nhận giá trị thực với $z > 0$.

::: pitfall pit:anzf-log-gamma (Hai lôgarit)
$\log\Gamma(z)$ không phải là giá trị chính của lôgarit của số $\Gamma(z)$. Phần ảo của $\log \Gamma(\frac12 + 10i)$ là $13.03$, còn giá trị chính có phần ảo thuộc $(-\pi, \pi]$.
:::

## Định lý

::: theorem thm:anzf-stirling (Công thức Stirling trong mặt phẳng phức)
Với $z$ trong mặt phẳng bỏ đi $(-\infty, 0]$,
$$ \log \Gamma(z) = \big( z - \tfrac12 \big) \log z - z + \tfrac12 \log 2\pi + R(z) , \qquad R(z) = \frac12 \int_0^\infty \frac{\{x\} - \{x\}^2}{(x + z)^2} \, dx . $$ {#eq:anzf-stirling}
Cho $0 < \delta \le \pi$. Nếu $z \neq 0$ và $|\arg z| \le \pi - \delta$, thì
$$ |R(z)| \le \frac{1}{12 \, |z| \sin^2(\delta/2)} . $$ {#eq:anzf-stirling-bound}
:::

Đây là **công thức Stirling trong mặt phẳng phức**. Cận là $\frac{1}{12z}$ với $z > 0$ (lấy $\delta = \pi$) và $\frac{1}{6|z|}$ với $\operatorname{Re} z > 0$ (lấy $\delta = \frac\pi2$). Cận tăng khi $\delta \to 0$, nên một hằng số cố định chỉ đúng trong một hình quạt cố định (@fig:anzf-stirling).

::: figure fig:anzf-stirling {fig=t3-anzf-stirling width=0.95}
Bên trái: hình quạt $|\arg z| \le \pi - \delta$ với $\delta = \frac\pi6$ và ba tia trong đó. Bên phải: $|z| \cdot |R(z)|$ trên các tia với $\arg z = 0$ (nét liền), $\frac\pi2$ (nét đứt) và $\frac{5\pi}{6}$ (chấm chấm). Cả ba tiến tới $\frac1{12}$, đường thẳng mảnh. Đường cuối cùng dao động khi $|z|$ nhỏ.
:::

::: proof
Ta lấy lôgarit trong tích Gauss và tính tổng bằng công thức Euler-Maclaurin.

*Bước 1: một dạng hữu hạn.* Đặt $L_n(z) = \log n! + z \log n - \sum_{j = 0}^n \log(z + j)$. Theo @eq:gz-gauss, $e^{L_n(z)} \to \Gamma(z)$. Dùng @eq:anzf-euler-maclaurin với $m = 2$ cho $f(x) = \log(x + z)$ trên $[0, n]$. Vì $f'(x) = \frac{1}{x + z}$ và $f''(x) = -\frac{1}{(x + z)^2}$, các số hạng với $B_2$ và $\tilde B_2$ là
$$ \frac{1}{12} \Big( \frac{1}{n + z} - \frac1z \Big) + \frac12 \int_0^n \frac{\tilde B_2(x)}{(x + z)^2} \, dx = - \frac12 \int_0^n \frac{\frac16 - \tilde B_2(x)}{(x + z)^2} \, dx = - R_n(z) , $$
trong đó $R_n(z) = \frac12 \int_0^n \frac{\{x\} - \{x\}^2}{(x + z)^2} \, dx$. Tích phân của $f$ là $(n + z) \log(n + z) - n - z \log z$. Vậy
$$ \sum_{j = 0}^n \log(z + j) = \big( n + z + \tfrac12 \big) \log(n + z) - n - \big( z - \tfrac12 \big) \log z - R_n(z) . $$

*Bước 2: giới hạn.* Theo @thm:stirling, $\log n! = (n + \frac12) \log n - n + \frac12 \log 2\pi + o(1)$. Do đó
$$ L_n(z) = \big( z - \tfrac12 \big) \log z + \tfrac12 \log 2\pi + R_n(z) - \big( n + z + \tfrac12 \big) \log\big( 1 + \tfrac zn \big) + o(1) . $$
Khi $n \to \infty$, tích đứng trước $o(1)$ tiến tới $z$. Vậy $L_n(z)$ tiến tới $L(z) = S(z) + R(z)$, và $e^{L(z)} = \Gamma(z)$.

*Bước 3: nhánh.* Tích phân $R(z)$ hội tụ đều trên các tập con compact của mặt phẳng đã cắt, nên $L$ liên tục. Hiệu $L(z) - \log \Gamma(z)$ liên tục và các giá trị của nó là bội của $2\pi i$. Với $z > 0$, cả hai hàm đều thực, nên ở đó hiệu bằng $0$, và do đó nó bằng $0$ trong toàn mặt phẳng đã cắt.

*Bước 4: cận.* Đặt $r = |z|$ và cho $x \ge 0$. Vì $\cos(\arg z) \ge -\cos \delta$,
$$ |x + z|^2 \ge x^2 + r^2 - 2xr \cos \delta = (x + r)^2 - 4xr \cos^2 \tfrac\delta2 \ge (x + r)^2 \sin^2 \tfrac\delta2 , $$
trong đó bước cuối dùng $4xr \le (x + r)^2$. Vậy $|R(z)| \sin^2 \frac\delta2 \le \frac12 \int_0^\infty \big( \frac16 - \tilde B_2(x) \big) \frac{dx}{(x + r)^2}$. Theo Bước 3 của chứng minh @thm:anzf-zeta-em, với hàm lồi giảm $g(x) = (x + r)^{-2}$, phần chứa $\tilde B_2$ có tích phân $\ge 0$. Vậy vế phải không vượt quá $\frac{1}{12} \int_0^\infty \frac{dx}{(x + r)^2} = \frac{1}{12r}$.
:::

Lấy đạo hàm @eq:anzf-stirling dưới dấu tích phân. Cận của Bước 4 cho $|R'(z)| \le \frac14 \int_0^\infty \frac{dx}{|x + z|^3} = O_\delta(|z|^{-2})$, nên trong cùng hình quạt đó, với $|z| \ge 1$,
$$ \frac{\Gamma'}{\Gamma}(z) = \log z - \frac{1}{2z} + O_\delta\Big( \frac{1}{|z|^2} \Big) . $$ {#eq:anzf-digamma}

::: remark rem:anzf-stirling-series (Thêm số hạng)
Nếu lấy $m = 2K + 2$ thay cho $m = 2$, cùng chứng minh đó cho ta các số hạng $\sum_{k = 1}^K \frac{B_{2k}}{2k (2k - 1) z^{2k - 1}}$ sau $S(z)$, và một sai số $O_{K, \delta}(|z|^{-2K - 1})$. Các chương trình của chương này dùng $K = 10$ sau khi tịnh tiến $z$ tới $\operatorname{Re} z \ge 12$.
:::

## Độ lớn trên các đường thẳng đứng

::: corollary cor:anzf-gamma-size (Độ lớn của hàm gamma)
Cho $a < b$. Với $a \le \sigma \le b$ và $|t| \ge 1$,
$$ |\Gamma(\sigma + it)| = \sqrt{2\pi} \, |t|^{\sigma - 1/2} \, e^{-\pi|t|/2} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) , $$ {#eq:anzf-gamma-size}
với một hằng số chỉ phụ thuộc vào $a$ và $b$.
:::

::: proof
Vì $\Gamma(\bar z) = \overline{\Gamma(z)}$, ta cho $t \ge 1$. Mọi $z = \sigma + it$ của khẳng định đều nằm trong một hình quạt $|\arg z| \le \pi - \delta$, trong đó $\delta$ phụ thuộc vào $a$. Vậy $R(z) = O(\frac1t)$. Phần thực của $S(z)$ là $(\sigma - \frac12) \log |z| - t \arg z - \sigma + \frac12 \log 2\pi$. Ở đây $\log|z| = \log t + O(\frac{1}{t^2})$, và $\arg z = \frac\pi2 - \arctan\frac\sigma t = \frac\pi2 - \frac\sigma t + O(\frac{1}{t^3})$. Vậy $-t \arg z - \sigma = -\frac{\pi t}{2} + O(\frac{1}{t^2})$. Lấy hàm mũ của cả hai vế.
:::

::: example ex:anzf-gamma-ten (Một giá trị của hàm gamma)
Tại $z = \frac12 + 10i$, công thức cho $\sqrt{2\pi} \, e^{-5\pi} = 3.7775 \cdot 10^{-7}$. Giá trị chính xác $\sqrt{\pi/\cosh 10\pi}$ của @exr:gz-gamma-critical có cùng các chữ số đó. Tại $\sigma = 2$, thương của $|\Gamma(2 + it)|$ và số hạng chính là $1.0198$ với $t = 5$ và $1.0002$ với $t = 50$.
:::

::: proposition prop:anzf-factor-size (Độ lớn của thừa số)
Cho $a < b$. Với $a \le \sigma \le b$ và $|t| \ge 1$,
$$ |X(\sigma + it)| = \Big( \frac{|t|}{2\pi} \Big)^{1/2 - \sigma} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) , $$ {#eq:anzf-factor-size}
với một hằng số chỉ phụ thuộc vào $a$ và $b$. Trên đường tới hạn, $|X(\frac12 + it)| = 1$.
:::

::: proof
Cho $|t| \ge 2$ và dùng @eq:anzf-factor-symmetric. Theo @eq:anzf-gamma-size tại $\frac{1 - s}{2}$ và $\frac s2$, hai điểm có phần ảo với độ lớn $\frac{|t|}{2}$, các hằng số và các hàm mũ triệt tiêu nhau. Còn lại là $\pi^{\sigma - 1/2} \big( \frac{|t|}{2} \big)^{\frac{1 - \sigma}{2} - \frac\sigma2} = \big( \frac{|t|}{2\pi} \big)^{1/2 - \sigma}$, nhân với $1 + O(\frac{1}{|t|})$. Với $1 \le |t| \le 2$, thương của hai vế liên tục trên một tập compact, nên nó bị chặn. Khẳng định cuối cùng được chứng minh trong @exr:anzf-factor-line.
:::

Điều này giải thích cột thứ ba của bảng đầu tiên trong Mục 2.1. @fig:anzf-factor cho thấy $|X|$ trên ba đường thẳng.

::: figure fig:anzf-factor {fig=t3-anzf-factor width=0.8}
$|X(\sigma + it)|$ với $1 \le t \le 100$ trên các đường $\sigma = -\frac12$ (nét liền), $\sigma = \frac12$ (nét đứt, bằng $1$) và $\sigma = \frac32$ (chấm chấm), theo thang lôgarit trên cả hai trục. Các hệ số góc là $1$, $0$ và $-1$.
:::

::: check chk:anzf-stirling
1. Độ lớn của $\Gamma(3 + 100i)$ là bao nhiêu, và có bao nhiêu số không đứng ngay sau dấu chấm thập phân?
2. Vì sao @eq:anzf-stirling-bound không nói gì tại $z = -2.5$?
3. Trên những đường thẳng đứng nào thì $|X(s)|$ tiến tới $0$ khi $t \to \infty$?
:::
