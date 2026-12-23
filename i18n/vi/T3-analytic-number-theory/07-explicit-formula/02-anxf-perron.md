---
title: "Công thức Perron"
source: content/T3-analytic-number-theory/07-explicit-formula/02-anxf-perron.md
source_hash: "83e44797"
translator: agent
reviewed_by: ""
---

Ta tìm một tích phân bằng $1$ khi $n < x$ và bằng $0$ khi $n > x$. Với $y = \frac xn$, ta cần một hàm của $y$ có bước nhảy tại $y = 1$. Tích phân của $\frac{y^s}{s}$ trên đoạn thẳng đứng từ $1 - iT$ đến $1 + iT$, chia cho $2\pi i$, có tính chất này khi $T$ lớn. Sau đây là vài giá trị.

| $T$ | $y = 0.5$ | $y = 0.9$ | $y = 1$ | $y = 1.1$ | $y = 2$ |
| --- | --- | --- | --- | --- | --- |
| $5$ | $-0.0402$ | $0.2804$ | $0.4372$ | $0.5943$ | $1.1671$ |
| $20$ | $0.0044$ | $-0.0183$ | $0.4841$ | $1.0027$ | $0.9867$ |
| $80$ | $0.0012$ | $-0.0145$ | $0.4960$ | $0.9850$ | $0.9948$ |

Các hàng tiến tới $0, 0, \frac12, 1, 1$, và sự hội tụ chậm hơn ở gần $y = 1$ (@fig:anxf-perron-kernel). Vì thế ta đặt
$$ \delta(y) = 0 \ \text{ khi } 0 < y < 1 , \qquad \delta(1) = \tfrac12 , \qquad \delta(y) = 1 \ \text{ khi } y > 1 . $$ {#eq:anxf-step}

::: figure fig:anxf-perron-kernel {fig=t3-anxf-perron-kernel width=0.95}
Tích phân $I(y, T)$ của @eq:anxf-kernel với $b = 1$, theo $\log y$, cho $T = 5$ (chấm chấm), $T = 20$ (nét đứt) và $T = 80$ (nét liền). Đường màu xám là hàm bậc thang $\delta(y)$. Các sóng ngắn dần, nhưng ở gần bước nhảy chúng không thấp đi.
:::

::: lemma lem:anxf-perron-kernel (Nhân của công thức Perron)
Cho $b > 0$, $T > 0$ và $y > 0$, và đặt
$$ I(y, T) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{y^s}{s} \, ds . $$ {#eq:anxf-kernel}

1. Với $y \neq 1$, ta có $|I(y, T) - \delta(y)| \le y^b \min\big( 1, \frac{1}{\pi T |\log y|} \big)$.
2. Với $y = 1$, ta có $I(1, T) = \frac1\pi \arctan \frac Tb$, và $|I(1, T) - \frac12| \le \frac{b}{\pi T}$.
:::

::: proof
*Phần 2.* Trên đoạn thẳng này, $s = b + it$ và $\frac1s = \frac{b - it}{b^2 + t^2}$. Tích phân của phần lẻ bằng $0$, và $\frac{1}{2\pi} \int_{-T}^T \frac{b}{b^2 + t^2} \, dt = \frac1\pi \arctan \frac Tb$. Ngoài ra, $\frac\pi2 - \arctan \frac Tb = \arctan \frac bT \le \frac bT$.

*Phần 1, cận có $T$.* Giả sử $y > 1$. Ta lấy hình chữ nhật có cạnh phải nằm trên $\sigma = b$, cạnh trái nằm trên $\sigma = -U$ và hai cạnh ngang ở các độ cao $\pm T$. Nó chứa cực điểm $s = 0$, với thặng dư $1 = \delta(y)$. Trên cạnh trái, giá trị tuyệt đối của hàm dưới dấu tích phân không vượt quá $\frac{y^{-U}}{U}$, nên tích phân trên cạnh này tiến tới $0$ khi $U \to \infty$. Mỗi cạnh ngang đóng góp không quá
$$ \frac{1}{2\pi} \int_{-\infty}^b \frac{y^\sigma}{T} \, d\sigma = \frac{y^b}{2\pi T \log y} . $$
Cộng hai đóng góp này, ta được khẳng định. Với $0 < y < 1$, ta lấy một hình chữ nhật ở bên phải đoạn thẳng. Trong đó không có cực điểm nào, $\delta(y) = 0$, và $y^\sigma$ giảm khi $\sigma \to \infty$. Phép ước lượng vẫn như vậy.

*Phần 1, cận $y^b$.* Hai đầu mút của đoạn thẳng nằm trên đường tròn $|s| = R$ với $R = \sqrt{b^2 + T^2}$. Giả sử $y > 1$. Ta thay đoạn thẳng bằng cung của đường tròn này ở bên trái $\sigma = b$. Giữa hai đường đi này có cực điểm $s = 0$ với thặng dư $1$. Trên cung đó $|y^s| \le y^b$ và $\frac{1}{|s|} = \frac1R$, còn độ dài của cung không vượt quá $2\pi R$. Vậy sau khi chia cho $2\pi$, tích phân trên cung không vượt quá $y^b$. Với $0 < y < 1$, ta lấy cung bên phải. Ở đó ta cũng có $|y^s| \le y^b$, và không có cực điểm nào.
:::

::: pitfall pit:anxf-principal-value (Tích phân trên cả đường thẳng)
Tích phân của $\frac{y^s}{s}$ trên đường thẳng $\sigma = b$ không hội tụ tuyệt đối, vì $\int \frac{dt}{|b + it|}$ phân kỳ. Tích phân này chỉ có giá trị khi ta hiểu nó là giới hạn của tích phân trên các đoạn đối xứng từ $b - iT$ đến $b + iT$. Trong chương này, $\int_{b - i\infty}^{b + i\infty}$ là ký hiệu của giới hạn đó.
:::

## Công thức với một sai số

Với một dãy $a_n$ và một số thực $x > 0$, ta đặt
$$ A_0(x) = \sum_{n < x} a_n + \tfrac12 a_x , $$ {#eq:anxf-half-sum}
trong đó $a_x = 0$ nếu $x$ không phải là số nguyên. Vậy một bước nhảy tại $x$ được tính một nửa. Nếu $a_n = \Lambda(n)$, ta viết tổng này là $\psi_0(x)$.

::: theorem thm:anxf-perron (Công thức Perron với một sai số)
Giả sử $F(s) = \sum a_n n^{-s}$ hội tụ tuyệt đối tại $s = b > 0$. Với $x > 0$ và $T > 0$,
$$ A_0(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} F(s) \, \frac{x^s}{s} \, ds + R , $$ {#eq:anxf-perron}
$$ |R| \le \sum_{n \neq x} |a_n| \Big( \frac xn \Big)^b \min\Big( 1, \frac{1}{\pi T |\log\frac xn|} \Big) + \frac{b \, |a_x|}{\pi T} . $$ {#eq:anxf-perron-error}
Nếu ngoài ra $b \le 3$, thì với một hằng số tuyệt đối,
$$ R = O\Big( \frac{x^b}{T} \sum_{n = 1}^\infty \frac{|a_n|}{n^b} + \sum_{\substack{x/2 < n < 2x \\ n \neq x}} |a_n| \min\Big( 1, \frac{x}{T|x - n|} \Big) + \frac{|a_x|}{T} \Big) . $$ {#eq:anxf-perron-clean}
:::

::: proof
Trên đoạn thẳng này $|a_n n^{-s}| = |a_n| n^{-b}$, nên chuỗi hội tụ đều ở đó, và ta có thể lấy tích phân từng số hạng. Tích phân trong @eq:anxf-perron là $\sum_n a_n I(\frac xn, T)$. Theo định nghĩa, $A_0(x) = \sum_n a_n \delta(\frac xn)$. Bây giờ @lem:anxf-perron-kernel với $y = \frac xn$ cho @eq:anxf-perron-error.

Với cận thứ hai, trước hết ta xét $n \le \frac x2$ hoặc $n \ge 2x$. Khi đó $|\log\frac xn| \ge \log 2$, và các số hạng này không vượt quá $\frac{x^b}{\pi T \log 2} \cdot \frac{|a_n|}{n^b}$. Bây giờ ta xét $\frac x2 < n < 2x$ và $n \neq x$. Khi đó $(\frac xn)^b \le 2^b \le 8$. Theo định lý giá trị trung bình, $|\log x - \log n| = \frac{|x - n|}{u}$ với một số $u$ nằm giữa $x$ và $n$, nên $u < 2x$. Giá trị nhỏ nhất này không vượt quá $\min\big( 1, \frac{2x}{\pi T |x - n|} \big)$, và $\frac2\pi < 1$. Số hạng cuối không vượt quá $\frac{3 |a_x|}{\pi T}$.
:::

Khi $x$ cố định và $T \to \infty$, mỗi số hạng của @eq:anxf-perron-error tiến tới $0$, và nó không vượt quá $|a_n| (\frac xn)^b$. Tổng của các cận này hội tụ, nên $R \to 0$. Từ đó ta được **công thức Perron**
$$ A_0(x) = \frac{1}{2\pi i} \int_{b - i\infty}^{b + i\infty} F(s) \, \frac{x^s}{s} \, ds . $$ {#eq:anxf-perron-limit}

Sai số có một cách hiểu tự nhiên. Một đoạn có độ cao $T$ chỉ nhìn được các số $n$ gần $x$ với độ phân giải $\frac xT$. Nếu $n$ ở gần $x$ hơn mức này, thì tích phân không cho biết $n$ nằm ở phía nào của $x$.

::: example ex:anxf-psi-perron (Sai số cho tổng của Λ)
Đặt $a_n = \Lambda(n)$, và cho $x \ge 2$, $T > 0$. Gọi $\langle x \rangle$ là khoảng cách từ $x$ tới lũy thừa nguyên tố gần nhất khác chính $x$. Chẳng hạn $\langle 97 \rangle = 4$, do số nguyên tố $101$, và $\langle 100.5 \rangle = 0.5$. Ta chọn $b = 1 + \frac{1}{\log x}$, nên $b < 3$ và $x^b = ex$. Ta khẳng định rằng
$$ \psi_0(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} -\frac{\zeta'}{\zeta}(s) \, \frac{x^s}{s} \, ds + O\Big( \frac{x \log^2 x}{T} + \log x \, \min\Big( 1, \frac{x}{T \langle x \rangle} \Big) \Big) $$ {#eq:anxf-psi-perron}
với một hằng số tuyệt đối. Tổng thứ nhất trong @eq:anxf-perron-clean là $-\frac{\zeta'}{\zeta}(b) = O\big( \frac{1}{b - 1} \big) = O(\log x)$, vì $\frac{\zeta'}{\zeta}$ có một cực điểm đơn tại $1$. Vậy số hạng thứ nhất là $O\big( \frac{x \log x}{T} \big)$.

Trong tổng thứ hai, $\Lambda(n) \le \log 2x \le 2 \log x$. Gọi $n_1$ là lũy thừa nguyên tố lớn nhất nhỏ hơn $x$. Số hạng ứng với nó không vượt quá $2 \log x \min\big( 1, \frac{x}{T \langle x \rangle} \big)$. Các lũy thừa nguyên tố khác nhỏ hơn $x$ cách $x$ ít nhất là $1, 2, 3, \dots$, vì $x - n > n_1 - n$. Chúng đóng góp không quá $2 \log x \cdot \frac xT \sum_{j \le x} \frac1j = O\big( \frac{x \log^2 x}{T} \big)$. Với các số lớn hơn $x$, ta làm tương tự.
:::

## Một trọng số trơn

Tích phân trong công thức Perron hội tụ chậm vì tổng $\sum_{n \le x} a_n$ kết thúc bằng một bước nhảy. Bây giờ ta thay bước nhảy bằng một trọng số trơn $w(n)$.

::: proposition prop:anxf-mellin-inversion (Phép nghịch đảo Mellin cho một trọng số trơn)
Cho $0 < A < B$, và cho $w \colon (0, \infty) \to \mathbb{C}$ là một hàm thuộc lớp $C^2$ với $w(u) = 0$ ở ngoài $[A, B]$. Đặt
$$ W(s) = \int_0^\infty w(u) \, u^{s - 1} \, du , \qquad C(\sigma) = \int_A^B |w''(u)| \, u^{\sigma + 1} \, du . $$ {#eq:anxf-mellin}

1. Hàm $W$ là hàm nguyên, và $|W(s)| \le \frac{C(\sigma)}{|s (s + 1)|}$ với $s \neq 0, -1$.
2. Với mọi số thực $c$ và mọi $u > 0$,
$$ w(u) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} W(s) \, u^{-s} \, ds , $$ {#eq:anxf-mellin-inversion}
và tích phân này hội tụ tuyệt đối.
3. Nếu $F(s) = \sum a_n n^{-s}$ hội tụ tuyệt đối tại $s = c$, thì
$$ \sum_{n = 1}^\infty a_n w(n) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} F(s) \, W(s) \, ds . $$ {#eq:anxf-smooth-perron}
:::

::: proof
*Phần 1.* Tích phân trên $[A, B]$ của một hàm liên tục theo $(u, s)$ và nguyên theo $s$ là một hàm nguyên (@prop:cif-integral-holomorphic). Hàm $w$ và các đạo hàm của nó bằng $0$ tại $A$ và $B$. Lấy tích phân từng phần hai lần, ta được
$$ s \, W(s) = - \int_A^B w'(u) \, u^s \, du , \qquad s (s + 1) \, W(s) = \int_A^B w''(u) \, u^{s + 1} \, du . $$ {#eq:anxf-mellin-parts}

*Phần 2 khi $c > 0$.* Ta thay công thức thứ nhất của @eq:anxf-mellin-parts vào tích phân trên đoạn từ $c - iT$ đến $c + iT$. Hàm dưới dấu tích phân liên tục trên một hình chữ nhật, nên ta có thể đổi thứ tự hai tích phân:
$$ \frac{1}{2\pi i} \int_{c - iT}^{c + iT} W(s) \, u^{-s} \, ds = - \int_A^B w'(v) \, I\Big( \frac vu, T \Big) \, dv \qquad \text{với } b = c . $$
Cho $T \to \infty$. Ở ngoài một khoảng nhỏ $|v - u| < \varepsilon$, nhân này tiến đều tới $\delta(\frac vu)$. Ở trong khoảng đó, nhân bị chặn theo @lem:anxf-perron-kernel, nên phần này là $O(\varepsilon)$. Do đó giới hạn là $-\int w'(v) \, \delta(\frac vu) \, dv$. Đây là tích phân của $-w'$ trên phần của $[A, B]$ ở bên phải $u$, và giá trị của nó là $w(u)$.

*Phần 2 với mọi $c$.* Hàm $W(s) u^{-s}$ là hàm nguyên. Hiệu của hai tích phân trên các đường thẳng $\sigma = c$ và $\sigma = c'$ là giới hạn của các tích phân trên hai đoạn ngang ở các độ cao $\pm T$. Theo phần 1, chúng là $O(T^{-2})$. Phần 1 cũng cho sự hội tụ tuyệt đối, vì $W$ liên tục gần $t = 0$.

*Phần 3.* Tổng ở vế trái là hữu hạn. Ta thay @eq:anxf-mellin-inversion với $u = n$ vào đó. Trên đường thẳng $\sigma = c$, các tổng riêng của $F(s)$ hội tụ đều tới $F(s)$, và $\int |W(c + it)| \, dt < \infty$. Vậy ta có thể đổi thứ tự lấy tổng và lấy tích phân.
:::

Hàm $W(s)$ là *biến đổi Mellin* của $w$, và @eq:anxf-mellin-inversion là công thức của **phép nghịch đảo Mellin**. Với bước nhảy $w(u) = 1$ trên $(0, x]$, biến đổi này là $\frac{x^s}{s}$. Nó chỉ giảm như $\frac{1}{|s|}$, còn với một trọng số thuộc lớp $C^2$, ta được $\frac{1}{|s|^2}$.

::: check chk:anxf-perron
1. Dùng @lem:anxf-perron-kernel để chặn $|I(2, 80) - 1|$ với $b = 1$. So sánh với bảng.
2. Bạn nhận được tổng nào từ @eq:anxf-perron-limit khi $F(s) = \zeta(s)$, $b = 2$ và $x = 7$?
3. Cho $w$ là một trọng số như trong @prop:anxf-mellin-inversion. Tìm biến đổi Mellin của $w_x(u) = w(\frac ux)$ với $x > 0$.
:::
