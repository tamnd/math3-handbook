---
title: "Các phép toán"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/03-asxp-operations.md
source_hash: "5206adb3"
translator: agent
reviewed_by: ""
---

## Đại số

Những phép tính nào với chuỗi lũy thừa hội tụ vẫn đúng đối với khai triển? Các phép tính đại số thì vẫn đúng. Ta phát biểu chúng cho các lũy thừa của $\frac1z$ khi $z \to \infty$. Với $z$ thay cho $\frac1z$, chúng đúng khi $z \to 0$, và với $D$ là một hình quạt, chúng đúng đều trong hình quạt này.

::: proposition prop:asxp-algebra (Tổng, tích và thương) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $f \sim \sum_{n \ge 0} a_n z^{-n}$ và $g \sim \sum_{n \ge 0} b_n z^{-n}$ khi $z \to \infty$ trong $D$.

1. Với $\alpha, \beta \in \mathbb{C}$, ta có $\alpha f + \beta g \sim \sum_{n \ge 0} (\alpha a_n + \beta b_n) z^{-n}$.
2. Ta có $f g \sim \sum_{n \ge 0} c_n z^{-n}$ với $c_n = \sum_{k=0}^{n} a_k b_{n-k}$.
3. Nếu $b_0 \ne 0$ thì $g$ không có không điểm ở gần $\infty$ trong $D$, và $\frac fg \sim \sum_{n \ge 0} d_n z^{-n}$, trong đó
$$ d_0 = \frac{a_0}{b_0} , \qquad d_n = \frac{1}{b_0} \Big( a_n - \sum_{k=1}^{n} b_k d_{n-k} \Big) \quad (n \ge 1) . $$ {#eq:asxp-quotient}
:::

::: proof
Cố định $N \ge 0$. Gọi $f_N$ và $g_N$ là tổng các số hạng với $n < N$. Mọi ký hiệu $O$ đều ứng với $z \to \infty$ trong $D$.

*Phần 1.* Sai số là $\alpha (f - f_N) + \beta (g - g_N) = O(z^{-N})$.

*Phần 2.* Ta có $f g - f_N g_N = f (g - g_N) + g_N (f - f_N)$. Với $N \ge 1$, các hàm $f$ và $g_N$ bị chặn ở gần $\infty$, nên vế phải là $O(z^{-N})$. Đa thức $f_N g_N$ theo $\frac1z$ có các hệ số $c_n$ với $n < N$, và các số hạng khác của đa thức này là $O(z^{-N})$. Với $N = 0$, khẳng định là $f g$ bị chặn ở gần $\infty$, và điều này đúng.

*Phần 3.* Vì $g \to b_0 \ne 0$, có $r$ sao cho $|g(z)| \ge \frac12 |b_0|$ với mọi $z \in D$ thỏa mãn $|z| > r$. Định nghĩa $d_n$ bằng @eq:asxp-quotient, và đặt $q_N = \sum_{n<N} d_n z^{-n}$. Các số $d_n$ thỏa mãn $\sum_{k=0}^{n} b_k d_{n-k} = a_n$ với mọi $n$. Vậy đa thức $g_N q_N$ theo $\frac1z$ có các hệ số $a_n$ với $n < N$, và $g_N q_N = f_N + O(z^{-N})$. Vì $q_N$ bị chặn ở gần $\infty$,
$$ f - g q_N = (f - f_N) + (f_N - g_N q_N) - (g - g_N) q_N = O(z^{-N}) . $$
Ta chia cho $g$, và $\frac1g$ bị chặn ở gần $\infty$. Vậy $\frac fg - q_N = O(z^{-N})$.
:::

::: example ex:asxp-quotient (Thương 1/S)
Đối với $S(x) \sim 1 - x + 2x^2 - 6x^3 + 24x^4 - 120 x^5 + \cdots$ khi $x \to 0+$, quy tắc @eq:asxp-quotient với $a_0 = 1$ và $a_n = 0$ với $n \ge 1$ cho $d_0 = 1$ và $d_n = -\sum_{k=1}^{n} (-1)^k k! \, d_{n-k}$. Vậy
$$ d_1 = 1 , \quad d_2 = d_1 - 2 d_0 = -1 , \quad d_3 = d_2 - 2 d_1 + 6 d_0 = 3 , \quad d_4 = d_3 - 2 d_2 + 6 d_1 - 24 d_0 = -13 , $$
và tương tự $d_5 = 71$:
$$ \frac{1}{S(x)} \sim 1 + x - x^2 + 3x^3 - 13 x^4 + 71 x^5 - \cdots , \qquad x \to 0+ . $$
Tại $x = 0.05$, giá trị của hàm là $1/S(x) = 1.0478106$. Bốn số hạng đầu tiên cho $1.047875$, với sai số $6.4 \cdot 10^{-5}$, và số hạng tiếp theo là $-8.1 \cdot 10^{-5}$.
:::

Thương với $b_0 = 0$ không gây khó khăn nếu có một $b_m \ne 0$: trước hết ta đưa thừa số $z^{-m}$ ra ngoài. Nhưng nếu mọi $b_n$ đều bằng 0 thì khai triển của $g$ thậm chí không cho ta biết $g$ có không điểm hay không.

## Tích phân

::: proposition prop:asxp-integration (Lấy tích phân từng số hạng) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $f \colon [x_0, \infty) \to \mathbb{C}$ liên tục, với $x_0 > 0$, và giả sử $f(x) \sim \sum_{n \ge 2} a_n x^{-n}$ khi $x \to \infty$. Khi đó $\int_x^\infty f(t) \, dt$ hội tụ tuyệt đối với $x \ge x_0$, và
$$ \int_x^\infty f(t) \, dt \sim \sum_{n=2}^{\infty} \frac{a_n}{n - 1} \, x^{1-n} , \qquad x \to \infty . $$ {#eq:asxp-integration}
:::

::: proof
Điều kiện cho sai số đầu tiên nói rằng $f(t) = O(t^{-2})$, nên tích phân hội tụ tuyệt đối. Cho $N \ge 2$. Có các hằng số $C$ và $X \ge x_0$ sao cho $\big| f(t) - \sum_{n=2}^{N-1} a_n t^{-n} \big| \le C t^{-N}$ với $t \ge X$. Với $x \ge X$, ta lấy tích phân trên $(x, \infty)$. Vì $\int_x^\infty t^{-n} \, dt = \frac{x^{1-n}}{n - 1}$ với $n \ge 2$, ta được
$$ \Big| \int_x^\infty f(t) \, dt - \sum_{n=2}^{N-1} \frac{a_n}{n - 1} \, x^{1-n} \Big| \le C \int_x^\infty t^{-N} \, dt = \frac{C}{N - 1} \, x^{1-N} . $$
Đây chính là @eq:asxp-integration.
:::

Các số hạng với $n = 0$ và $n = 1$ cần một cách xử lý khác. Cho $f \sim \sum_{n \ge 0} a_n x^{-n}$ và đặt $h(t) = f(t) - a_0 - \frac{a_1}{t}$. Khi đó $\int_{x_0}^x f(t) \, dt = a_0 (x - x_0) + a_1 \ln \frac{x}{x_0} + \int_{x_0}^\infty h \, dt - \int_x^\infty h \, dt$. Vậy tích phân có một khai triển chứa một lôgarit và một hằng số. Hằng số này phụ thuộc vào mọi giá trị của $f$, và các hệ số $a_n$ không xác định được nó.

## Đạo hàm

Một hàm có thể nhỏ trong khi đạo hàm của nó lớn. Đặt $f(x) = e^{-x} \sin(e^x)$ với $x$ thực. Khi đó $|f(x)| \le e^{-x}$, nên $f \sim 0 + \frac0x + \frac{0}{x^2} + \cdots$ khi $x \to \infty$. Nhưng
$$ f'(x) = \cos(e^x) - e^{-x} \sin(e^x) $$
không có giới hạn, nên đạo hàm này không có khai triển theo các lũy thừa của $\frac1x$. Đối với hàm thực, ta không thể lấy đạo hàm một khai triển nếu không biết gì thêm.

Đối với hàm chỉnh hình thì có thể. Đạo hàm tại $z$ là một tích phân trên một đường tròn quanh $z$, nên từ một cận của hàm ta suy ra một cận của đạo hàm. Đường tròn phải ở lại trong hình quạt, và đó là lý do hình quạt trở nên nhỏ hơn. @fig:asxp-sectors cho thấy đường tròn này.

::: figure fig:asxp-sectors {fig=n23-asxp-sectors width=0.38}
Hình quạt $\alpha < \arg z < \beta$ ở ngoài đường tròn $|z| = R$ (nhạt), với $\alpha = -40^\circ$ và $\beta = 65^\circ$, và một hình quạt đóng nhỏ hơn $\alpha' \le \arg z \le \beta'$ với $\alpha' = -15^\circ$ và $\beta' = 40^\circ$ (đậm). Đường tròn quanh một điểm $z$ trên biên của hình quạt nhỏ có bán kính $\varepsilon |z|$ với $\varepsilon = \frac12 \sin 25^\circ = 0.21$, và nằm trong hình quạt lớn.
:::

::: theorem thm:asxp-differentiation (Lấy đạo hàm trong một hình quạt) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $\alpha < \beta \le \alpha + 2\pi$ và $R \ge 0$, và cho $f$ chỉnh hình với $|z| > R$, $\alpha < \arg z < \beta$. Giả sử $f(z) \sim \sum_{n \ge 0} a_n z^{-n}$ khi $z \to \infty$, đều trong hình quạt này. Khi đó
$$ f'(z) \sim - \sum_{n=1}^{\infty} n \, a_n z^{-n-1} , \qquad z \to \infty , $$ {#eq:asxp-differentiation}
đều trong mỗi hình quạt đóng nhỏ hơn $\alpha' \le \arg z \le \beta'$ với $\alpha < \alpha' \le \beta' < \beta$.
:::

::: proof
Đặt $\gamma = \min(\alpha' - \alpha, \, \beta - \beta', \, \frac\pi2)$ và $\varepsilon = \frac12 \sin \gamma$, nên $0 < \varepsilon \le \frac12$. Cho $z$ thuộc hình quạt nhỏ với $|z| > 2R$. Mỗi $\zeta$ với $|\zeta - z| \le \varepsilon |z|$ thỏa mãn $|\zeta| \ge \frac12 |z| > R$. Hướng của $\zeta$ và hướng của $z$ lệch nhau không quá $\arcsin \varepsilon$, và $\arcsin \varepsilon < \gamma$ vì $\varepsilon < \sin \gamma$ và $\gamma \le \frac\pi2$. Vậy đĩa đóng $|\zeta - z| \le \varepsilon |z|$ nằm trong hình quạt lớn.

Cho $N \ge 0$ và đặt $r_N(z) = f(z) - \sum_{n<N} a_n z^{-n}$. Hàm này chỉnh hình trong hình quạt lớn, và có các hằng số $C$ và $R_1 \ge R$ sao cho $|r_N(\zeta)| \le C |\zeta|^{-N}$ với mọi $\zeta$ thuộc hình quạt đó thỏa mãn $|\zeta| > R_1$. Với $|z| > 2R_1$, ta có $|r_N(\zeta)| \le 2^N C |z|^{-N}$ trên đĩa. Ước lượng Cauchy (@thm:cif-estimates) trên đĩa cho
$$ |r_N'(z)| \le \frac{2^N C |z|^{-N}}{\varepsilon |z|} = \frac{2^N C}{\varepsilon} \, |z|^{-N-1} . $$
Vì $r_N'(z) = f'(z) + \sum_{n=1}^{N-1} n \, a_n z^{-n-1}$, đây là điều kiện cho sai số của @eq:asxp-differentiation khi dừng trước lũy thừa $z^{-N-1}$. Hằng số là như nhau trên toàn bộ hình quạt nhỏ.
:::

Cùng chứng minh đó dùng được khi $z \to 0$. Nếu $f$ chỉnh hình với $0 < |z| < r$ và $\alpha < \arg z < \beta$, và $f(z) \sim \sum a_n z^n$ đều trong hình quạt này, thì $f'(z) \sim \sum_{n \ge 1} n a_n z^{n-1}$, đều trong mỗi hình quạt đóng nhỏ hơn. Nói riêng, ta được phép lấy đạo hàm một khai triển trên trục thực nếu khai triển đó đúng trong một hình quạt nào đó quanh trục.

## Mọi hướng

Một hình quạt không thể là toàn bộ lân cận của vô cùng nếu chuỗi phân kỳ.

::: proposition prop:asxp-convergent (Mọi hướng) {lean="none: Mathlib không có khai triển tiệm cận"}
Cho $f$ chỉnh hình với $|z| > R$, trong đó $R \ge 0$, và giả sử $f(z) \sim \sum_{n \ge 0} a_n z^{-n}$ khi $z \to \infty$, đều theo mọi hướng. Khi đó chuỗi hội tụ tới $f(z)$ với mỗi $z$ thỏa mãn $|z| > R$.
:::

::: proof
Hàm $h(w) = f(1/w)$ chỉnh hình với $0 < |w| < \frac1R$, hoặc với mọi $w \ne 0$ nếu $R = 0$. Điều kiện với $N = 0$ nói rằng $h$ bị chặn ở gần 0. Vậy 0 là một điểm kỳ dị bỏ được (@thm:laur-riemann-removable). Sau khi ta định nghĩa $h(0)$ cho đúng, $h$ là tổng của chuỗi Taylor $\sum c_n w^n$ của nó với $|w| < \frac1R$. Một chuỗi lũy thừa hội tụ là một khai triển khi $w \to 0$, nên $f(z) \sim \sum c_n z^{-n}$. Theo @prop:asxp-unique, $a_n = c_n$ với mọi $n$.
:::

Dạng phản đảo mới là dạng có ích. Nếu chuỗi phân kỳ với mọi $z$ thì không hàm nào chỉnh hình với mọi $|z|$ lớn nhận chuỗi đó làm khai triển theo mọi hướng. Vậy một hàm có khai triển phân kỳ thì có một vết cắt, hoặc khai triển không đúng theo một hướng nào đó. @sec:asxp-stokes cho thấy điều này đối với hàm $S$.

::: check chk:asxp-operations
1. Tìm ba số hạng đầu tiên của khai triển của $S(x)^2$ khi $x \to 0+$.
2. Cho $f(x) = \frac{1}{x^2 + 1}$. Dùng @prop:asxp-integration để khai triển $\int_x^\infty f(t) \, dt = \frac\pi2 - \arctan x$.
3. Hàm $e^{-z}$ có khai triển với mọi hệ số bằng 0 khi $z \to \infty$ trong $|\arg z| \le \frac\pi2 - \delta$. Vì sao điều này không mâu thuẫn với @prop:asxp-convergent?
:::
