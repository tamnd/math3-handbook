---
title: "Định lý bậc thầy Ramanujan"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/06-melh-ramanujan.md
source_hash: "b6a551d4"
translator: agent
reviewed_by: ""
---

## Các hệ số trở thành một hàm

Giả sử $\Phi(x) = \sum_{k \ge 0} \varphi(k) (-x)^k$ ở gần 0. Theo @thm:melh-direct, biến đổi của $\Phi$, nếu tồn tại, có một cực điểm tại $s = -k$ với thặng dư $(-1)^k \varphi(k)$. Hàm $\frac{\pi}{\sin \pi s}$ có thặng dư $(-1)^k$ ở đó. Vậy tích $\frac{\pi}{\sin \pi s} \varphi(-s)$ có đúng các cực điểm và đúng các thặng dư cần có, nếu các hệ số $\varphi(k)$ là các giá trị của một hàm $\varphi$ theo biến phức. Tích ấy có phải là biến đổi của $\Phi$ không? Ramanujan đã dùng quy tắc này rất thành công. Quy tắc đúng dưới một điều kiện về độ tăng của $\varphi$, và có thể sai nếu thiếu điều kiện đó.

::: theorem thm:melh-ramanujan (Định lý bậc thầy Ramanujan) {lean="none: Mathlib không có định lý nào thuộc loại này cho biến đổi Mellin"}
Cho $0 < \delta < 1$, và cho $\varphi$ chỉnh hình với $\operatorname{Re} s > -\delta$. Giả sử có các số thực $C$, $P$ và $0 \le A < \pi$ sao cho
$$ |\varphi(u + iv)| \le C \, e^{Pu + A|v|} \qquad (u > -\delta, \; v \in \mathbb{R}) . $$ {#eq:melh-ramanujan-bound}
Khi đó chuỗi $\sum_{k \ge 0} \varphi(k) (-x)^k$ hội tụ với $0 < x < e^{-P}$. Tổng của chuỗi có một thác triển duy nhất $\Phi$ chỉnh hình trong hình quạt $|\operatorname{Arg} x| < \pi - A$. Với $0 < \operatorname{Re} s < \delta$, biến đổi Mellin của $\Phi$ hội tụ tuyệt đối, và
$$ \int_0^\infty x^{s-1} \, \Phi(x) \, dx = \frac{\pi}{\sin \pi s} \, \varphi(-s) . $$ {#eq:melh-ramanujan}
:::

Tên gọi là **định lý bậc thầy Ramanujan**. Chứng minh có ba bước. Trước hết ta định nghĩa $\Phi$ bằng tích phân Mellin ngược của vế phải của @eq:melh-ramanujan trên một đường thẳng $\operatorname{Re} s = c$ với $0 < c < \delta$, và ta thấy rằng $\Phi$ chỉnh hình trong hình quạt. Sau đó ta dời đường thẳng về bên trái qua các cực điểm $0, -1, -2, \dots$ của $\frac{\pi}{\sin \pi s}$ và được chuỗi, xem @fig:melh-ramanujan. Cuối cùng ta trở lại biến đổi bằng định lý nghịch đảo Fourier.

::: figure fig:melh-ramanujan {fig=n23-melh-ramanujan width=0.85}
Các đường đi trong chứng minh của @thm:melh-ramanujan. Trong nửa mặt phẳng được tô màu $\operatorname{Re} s < \delta$, hàm $\varphi(-s)$ chỉnh hình, ở đây với $\delta = 0.6$. Đường thẳng $\operatorname{Re} s = c$ dời đến $\operatorname{Re} s = -N - \frac12$, ở đây với $N = 3$, và đi qua các cực điểm $0, -1, -2, -3$ của $\frac{\pi}{\sin \pi s}$. Thặng dư tại $-k$ là $\varphi(k) (-x)^k$.
:::

::: proof
Chuỗi hội tụ với $0 < x < e^{-P}$, vì $|\varphi(k)| \le C e^{Pk}$. Đặt $F(s) = \frac{\pi}{\sin \pi s} \varphi(-s)$. Hàm $F$ phân hình với $\operatorname{Re} s < \delta$, và chỉ có thể có các cực điểm đơn tại $0, -1, -2, \dots$ Với $s = \sigma + it$ ta dùng
$$ |\varphi(-s)| \le C \, e^{-P\sigma + A|t|} , \qquad |\sin \pi s|^2 = \sin^2 \pi\sigma + \sinh^2 \pi t . $$ {#eq:melh-sine}

*Bước 1.* Cho $0 < c < \delta$ và đặt
$$ \Phi_c(x) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} F(s) \, x^{-s} \, ds = \frac{1}{2\pi} \int_{-\infty}^\infty F(c + it) \, x^{-c - it} \, dt . $$ {#eq:melh-ramanujan-line}
Trên đường thẳng này, $|F(c + it)|$ không vượt quá một hằng số nhân với $e^{-(\pi - A)|t|}$. Với $x = \varrho e^{i\theta}$ và $|\theta| < \pi$ ta có $|x^{-c-it}| = \varrho^{-c} e^{\theta t}$. Vậy với $|\theta| \le \pi - A - \varepsilon$, hàm dưới dấu tích phân không vượt quá một hằng số nhân với $\varrho^{-c} e^{-\varepsilon|t|}$. Trên các tập con compact của hình quạt, đây là một cận không phụ thuộc $x$. Theo @lem:gmfn-parameter, áp dụng cho $t > 0$ và cho $t < 0$, hàm $\Phi_c$ chỉnh hình trong hình quạt. Với $x > 0$ thực
$$ |\Phi_c(x)| \le C_c \, x^{-c} . $$ {#eq:melh-ramanujan-size}
Hàm này không phụ thuộc $c$. Với $0 < c < c' < \delta$, không có cực điểm nào của $F$ giữa hai đường thẳng, và theo @eq:melh-sine, các tích phân trên các cạnh ngang ở độ cao $\pm T$ tiến tới 0. Ta viết $\Phi$ cho hàm chung này.

*Bước 2.* Cho $0 < x < e^{-P}$ và cho $N \ge 0$ là một số nguyên. Ta dời đường thẳng đến $\operatorname{Re} s = -N - \frac12$. Các tích phân trên các cạnh ngang tiến tới 0 như trước. Các cực điểm giữa hai đường thẳng là $0, -1, \dots, -N$, và thặng dư của $F(s) x^{-s}$ tại $-k$ là $(-1)^k \varphi(k) x^k$. Trên đường thẳng mới, $|\sin \pi s| = \cosh \pi t$ theo @eq:melh-sine, nên
$$ \Big| \Phi(x) - \sum_{k=0}^{N} \varphi(k) (-x)^k \Big| \le \big( x e^P \big)^{N + 1/2} \, \frac{C}{2} \int_{-\infty}^\infty \frac{e^{A|t|}}{\cosh \pi t} \, dt . $$
Tích phân này hữu hạn, vì $A < \pi$, và không phụ thuộc $N$. Vì $x e^P < 1$, vế phải tiến tới 0. Vậy $\Phi$ là tổng của chuỗi trên $(0, e^{-P})$. Đó là thác triển duy nhất lên hình quạt, theo [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity).

*Bước 3.* Cho $0 < \operatorname{Re} s < \delta$, và cho $0 < c' < \operatorname{Re} s < c'' < \delta$. Theo @eq:melh-ramanujan-size, $\Phi(x) = O(x^{-c'})$ khi $x \to 0+$ và $\Phi(x) = O(x^{-c''})$ khi $x \to \infty$. Vậy $\Phi^*(s)$ hội tụ tuyệt đối theo @prop:melh-strip. Đặt $c = \operatorname{Re} s$, $k(\xi) = F(c + 2\pi i \xi)$ và $h(u) = \Phi(e^{-u}) e^{-cu}$. Với $t = 2\pi\xi$, @eq:melh-ramanujan-line nói rằng
$$ h(u) = \int_{-\infty}^\infty k(\xi) \, e^{2\pi i u \xi} \, d\xi = \hat k(-u) . $$
Hàm $k$ liên tục và khả tích, và $\hat k$ khả tích vì $h$ khả tích. Vậy theo @thm:ftr-inversion, phần 2, với mọi $\xi$
$$ k(\xi) = \int_{-\infty}^\infty \hat k(u) \, e^{2\pi i u\xi} \, du = \int_{-\infty}^\infty h(u) \, e^{-2\pi i u\xi} \, du = \hat h(\xi) . $$
Theo @eq:melh-fourier, $\hat h(\xi) = \Phi^*(c + 2\pi i\xi)$. Đây chính là @eq:melh-ramanujan.
:::

Công thức @eq:melh-ramanujan có thể đúng trong một dải rộng hơn. Nếu biến đổi của $\Phi$ hội tụ với $0 < \operatorname{Re} s < b$ và $\varphi(-s)$ có thác triển lên dải này, thì hai vế bằng nhau ở đó, theo định lý đồng nhất.

::: example ex:melh-master (Hai hàm $\varphi$)
Cho $\varphi(s) = 1$. Khi đó $C = 1$, $P = 0$, $A = 0$, và $\delta$ là một số bất kỳ nhỏ hơn 1. Chuỗi là $\sum (-x)^k$, nên $\Phi(x) = \frac{1}{1 + x}$, và biến đổi của hàm này là $\frac{\pi}{\sin \pi s}$ với $0 < \operatorname{Re} s < 1$. Với $s = 0.3$, định lý nói rằng
$$ \int_0^\infty \frac{x^{-0.7}}{1 + x} \, dx = \frac{\pi}{\sin(0.3 \, \pi)} = 3.8832220775 . $$

Cho $\varphi(s) = \frac{1}{\Gamma(1 + s)}$ và $\delta = \frac12$. Ta cần cận @eq:melh-ramanujan-bound. Đặt $z = 1 + s = 1 + u + iv$, nên $\operatorname{Re} z > \frac12$. Theo @thm:eums-stirling với $m = 1$ và cận cho $R_1$ trong định lý ấy, ở đây không vượt quá $\frac13$,
$$ \ln \frac{1}{|\Gamma(z)|} \le -\big( u + \tfrac12 \big) \ln |z| + v \operatorname{Arg} z + 1 + u + \tfrac13 . $$
Ở đây $u + \frac12 > 0$. Với $|z| \ge 1$, số hạng thứ nhất không dương, còn với $\frac12 < |z| < 1$, số hạng này không vượt quá $\frac12 \ln 2$. Vì $|{\operatorname{Arg} z}| < \frac\pi2$, @eq:melh-ramanujan-bound đúng với $P = 1$ và $A = \frac\pi2$. Bây giờ $\Phi(x) = \sum \frac{(-x)^k}{k!} = e^{-x}$, và định lý cho
$$ \int_0^\infty x^{s-1} e^{-x} \, dx = \frac{\pi}{\sin (\pi s) \, \Gamma(1 - s)} = \Gamma(s) \qquad (0 < \operatorname{Re} s < \tfrac12) , $$
theo công thức phản xạ. Ta lại gặp tích phân Euler.
:::

::: pitfall pit:melh-ramanujan (Cách dùng hình thức có thể sai)
Cho $\varphi(s) = \sin \pi s$. Mọi hệ số $\varphi(k)$ bằng 0, nên $\Phi = 0$, và vế trái của @eq:melh-ramanujan bằng 0. Vế phải là $\frac{\pi}{\sin \pi s} \sin(-\pi s) = -\pi$. Hàm $\varphi$ này thỏa mãn cận với $P = 0$ và $A = \pi$, mà định lý chỉ cho phép $A < \pi$. Về mặt này, điều kiện của định lý không thể nới rộng.
:::

Các số $\varphi(k)$ không xác định một hàm $\varphi$, vì ta có thể cộng thêm một bội của $\sin \pi s$. Định lý cho thấy các số này xác định $\varphi$ trong số các hàm thỏa mãn @eq:melh-ramanujan-bound. Nếu $\varphi(k) = 0$ với mọi $k \ge 0$, thì $\Phi = 0$, nên $\varphi(-s) = 0$ với $0 < \operatorname{Re} s < \delta$, và $\varphi = 0$ theo định lý đồng nhất. Đây là một dạng của một định lý của Carlson.

::: check chk:melh-ramanujan
1. Dùng $\varphi(s) = \frac{1}{2s + 1}$ để tìm biến đổi Mellin của $\frac{\arctan \sqrt x}{\sqrt x}$.
2. Hàm $\varphi(s) = 2^s$ thỏa mãn các điều kiện với $P$ và $A$ nào? Kiểm tra trực tiếp định lý cho hàm này.
3. Có thể dùng định lý với $\varphi(s) = \Gamma(1 + s)$ không? Chuỗi có vấn đề gì?
:::
