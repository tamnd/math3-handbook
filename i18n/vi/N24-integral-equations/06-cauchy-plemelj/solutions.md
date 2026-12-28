---
title: "Lời giải"
source: content/N24-integral-equations/06-cauchy-plemelj/solutions.md
source_hash: "3754eb78"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plem-opening
1. Với $x = 0$, lôgarit trong @eq:plem-log-limits bằng 0. Vậy $\Phi^+(0) = \frac12$ và $\Phi^-(0) = -\frac12$.
2. Cả hai giới hạn đều là $\Phi(x) = \frac{1}{2\pi i} \log \frac{x - 1}{x + 1}$ với lôgarit thực. Điểm $x$ không nằm trên đoạn thẳng, và $\Phi$ liên tục ở đó.
3. Mọi thứ được nhân với 3, nên bước nhảy là 3. Đó chính là mật độ.
:::

::: answer chk:plem-hoelder
1. Ta có $|e^{i\sigma} - e^{is}| = 2 |\sin \frac{\sigma - s}{2}|$. Với $|\sigma - s| \le \pi$, số này nằm giữa $\frac2\pi |\sigma - s|$ và $|\sigma - s|$, và cả hai hằng số $c = \frac2\pi$ và $A = 1$ đều là tốt nhất: hằng số thứ nhất đạt được khi $|\sigma - s| = \pi$, hằng số thứ hai đạt được trong giới hạn $\sigma \to s$.
2. Câu trả lời thứ nhất là “có”, vì $\big| |t - 1|^{1/2} - |\tau - 1|^{1/2} \big| \le \big| |t - 1| - |\tau - 1| \big|^{1/2} \le |t - \tau|^{1/2}$. Câu trả lời thứ hai là “không”: hàm này không thuộc $C^\alpha(\Gamma)$ nào với $\alpha > \frac12$, vì với $\tau = 1$, tỉ số $\frac{|\varphi(t) - \varphi(1)|}{|t - 1|^\alpha} = |t - 1|^{1/2 - \alpha}$ không bị chặn.
3. Tại điểm mà đường cong tự cắt, có hai tham số khác nhau $s \ne \sigma$ với $\gamma(s) = \gamma(\sigma)$. Khi đó khoảng cách bằng 0, nhưng $c \, |\sigma - s| > 0$.
:::

::: answer chk:plem-principal-value
1. Ta có $\frac{\tau - t}{\tau - t} = 1$, và tích phân của $d\tau$ trên một đường cong kín bằng 0. Vậy $S\varphi(t) = t$.
2. Tích phân đổi dấu: $-\pi i$.
3. Câu trả lời là “không”. Ta có $\frac ab = 1 + \frac{a - b}{b} \to 1$, nên $\kappa = 1$ và $\log \kappa = 0$.
:::

::: answer chk:plem-jump
1. Hằng số 3 chỉnh hình trong $D$, và $\tau^{-2}$ chỉnh hình ở miền ngoài với giới hạn 0 tại $\infty$. Vậy $\Phi = 3$ trong $D$ và $\Phi(z) = -z^{-2}$ ở miền ngoài. Hiệu của hai giới hạn là $3 + t^{-2} = \varphi(t)$. Tổng là $3 - t^{-2}$, và theo cùng cách phân tích ấy, đây là $S\varphi$.
2. Ta có $\Phi^- = 0$, nên @eq:plem-jump cho $S\varphi = \varphi$.
3. Thừa số $\frac{|z - t|}{|\tau - z|}$ phải bị chặn. Với điểm gần nhất, $|\tau - z| \ge |z - t|$ đúng với mọi $\tau \in \Gamma$. Với một điểm $t$ khác, khoảng cách $|z - t|$ có thể lớn hơn nhiều so với khoảng cách từ $z$ đến $\Gamma$, chẳng hạn khi $z$ đến gần $t$ dọc theo một đường cong tiếp xúc với $\Gamma$.
:::

::: answer chk:plem-involution
1. Đẳng thức $S\varphi = \varphi$ đúng với $\tau^3$ và 1, còn $S\varphi = -\varphi$ đúng với $\tau^{-1}$. Hàm $\operatorname{Re} \tau = \frac12 (\tau + \tau^{-1})$ không thỏa mãn đẳng thức nào.
2. Trên đường tròn đơn vị, câu trả lời là “có”. Ở đó $P_+$ giữ lại các số hạng có $n \ge 0$ của chuỗi Fourier và bỏ các số hạng khác, và các hàm $e^{ins}$ trực giao trong $L^2$. Với một đường cong khác và tích vô hướng $\int_\Gamma \varphi \bar\psi \, ds$, phép chiếu này chỉ trực giao nếu $S$ tự liên hợp, và theo @exr:plem-self-adjoint, điều đó chỉ xảy ra trên các đường tròn.
3. Cả ba đều bằng 0. Ở vế trái, tích phân trong là $\int_\Gamma d\tau_1 = 0$. Giá trị $\varphi(t, t)$ bằng 0. Ở vế phải, tích phân trong là $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} = \pi i$, và $\int_\Gamma \pi i \, d\tau_1 = 0$.
:::

::: answer chk:plem-circle
1. Ta có $\sin 2s = \frac{1}{2i} (e^{2is} - e^{-2is})$, nên $S\varphi = \frac{1}{2i} (e^{2is} + e^{-2is}) = -i \cos 2s$.
2. Với $\gamma(s) = a + re^{is}$, các số $a$ và $r$ triệt tiêu trong $\frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$. Vậy theo @eq:plem-cot, $w = \frac i2$.
3. Câu trả lời là “có”. Trong hệ trực giao $e^{ins}$, toán tử này là một nhân tử với các giá trị thực 1 và $-1$.
:::

::: answer chk:plem-line
1. Đặt $x = 1 + x'$. Theo @eq:plem-i-zero với dấu dưới và $\psi(x') = e^{-(1 + x')^2}$, giới hạn là $\operatorname{PV} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - 1} \, dx - \frac{\pi i}{e}$.
2. Câu trả lời là “không”. Ta có $S\varphi = iH\varphi$, và $H\varphi$ là hàm thực nếu $\varphi$ là hàm thực. Vậy $\varphi = iH\varphi$ vừa thực vừa thuần ảo, và $\varphi = 0$.
3. Các tích phân phải hội tụ ở vô cực. Chẳng hạn với mật độ $\varphi = 1$, $\int_0^R \frac{d\tau}{\tau - z}$ tăng như $\log R$.
:::

::: answer chk:plem-arcs
1. Ta có $\varphi(0) = 0$, nên $\Phi$ có giới hạn tại 0. Tại 1, ta có $\varphi(1) = 1$, nên $\Phi(z)$ là $\frac{1}{2\pi i} \log(z - 1)$ cộng với một hàm có giới hạn. Môđun của $\Phi$ tăng như $\frac{1}{2\pi} \log \frac{1}{|z - 1|}$.
2. Với mọi $\gamma$. Các thừa số là $\lambda$ và $\lambda e^{-2\pi i\gamma}$, và cả hai có môđun $\frac{1}{2 \sin \pi\gamma}$.
3. Theo phần 1 của @prop:plem-ends, $\Phi^- = \frac12 (S\varphi - \varphi) = 0$ tại các điểm trong. Lấy một điểm trong $t$ và một hình tròn nhỏ quanh $t$ bị $\Gamma$ cắt thành một phần bên trái và một phần bên phải. Đặt $G = 0$ trong phần bên trái và trên $\Gamma$, và $G = \Phi$ trong phần bên phải. Khi đó $G$ liên tục trong hình tròn này, nên chỉnh hình theo @lem:plem-glue, và $G$ bằng 0 trên một tập mở. Vậy $\Phi = 0$ trong phần bên phải. Phần bù của $\Gamma$ liên thông, như chứng minh của @prop:plem-ends đã chỉ ra, nên $\Phi = 0$ ở mọi nơi ngoài $\Gamma$. Khi đó $\varphi = \Phi^+ - \Phi^- = 0$ tại các điểm trong, và do tính liên tục, cả tại các đầu mút.
:::

## Bài tập

::: solution exr:plem-square
1. Hàm $\tau^2$ chỉnh hình, nên $\Phi(z) = z^2$ với $|z| < 1$ và $\Phi(z) = 0$ với $|z| > 1$. Vậy $\Phi^+(t) = t^2$, $\Phi^-(t) = 0$ và $S\varphi(t) = t^2$.
2. Trên đường tròn, $\operatorname{Re} \tau = \frac12 (\tau + \tau^{-1})$, nên $\varphi(\tau) = \frac14 \tau^2 + \frac12 + \frac14 \tau^{-2}$. Hai số hạng đầu chỉnh hình trong hình tròn, và số hạng cuối chỉnh hình ở miền ngoài với giới hạn 0. Vậy $\Phi(z) = \frac14 z^2 + \frac12$ với $|z| < 1$ và $\Phi(z) = -\frac{1}{4z^2}$ với $|z| > 1$. Các giới hạn là $\Phi^+(t) = \frac14 t^2 + \frac12$ và $\Phi^-(t) = -\frac14 t^{-2}$, và tổng của chúng là $S\varphi(t) = \frac14 t^2 + \frac12 - \frac14 t^{-2}$.
:::

::: solution exr:plem-inverse
1. Vì $\frac1\tau - \frac1t = -\frac{\tau - t}{\tau t}$, tích phân trong @eq:plem-subtracted là
$$ \frac{1}{\pi i} \int_\Gamma \frac{-1}{\tau t} \, d\tau = -\frac{1}{\pi i t} \cdot 2\pi i \, n(\Gamma, 0) = -\frac2t . $$
Vậy $S\varphi(t) = \frac1t - \frac2t = -\frac1t$.
2. Khi đó $n(\Gamma, 0) = 0$ và $S\varphi = \varphi$. Cả hai kết quả phù hợp với @eq:plem-pole.
:::

::: solution exr:plem-segment-value
1. Hàm dưới dấu tích phân là đạo hàm của $\frac12 \log \big( (t - x)^2 + \varepsilon^2 \big)$. Vậy tích phân là
$$ \frac12 \log \frac{(1 - x)^2 + \varepsilon^2}{(1 + x)^2 + \varepsilon^2} \to \log \frac{1 - x}{1 + x} \qquad (\varepsilon \to 0) . $$
Đây là giá trị chính. Hàm dưới dấu tích phân là phần thực của $\frac{1}{t - x - i\varepsilon}$, tức là trung bình của $\frac{1}{t - z}$ với $z = x + i\varepsilon$ và $z = x - i\varepsilon$. Vậy giá trị chính là giới hạn của trung bình của hai phía.
2. Ta có $\frac{t}{t - x} = 1 + \frac{x}{t - x}$, nên giá trị cần tìm là $2 + x \log \frac{1 - x}{1 + x}$.
3. Như trong @eq:plem-log-principal, tích phân là $\log \frac{\varepsilon}{1 + x} + \log \frac{1 - x}{\varepsilon^2} = \log \frac{1 - x}{1 + x} + \log \frac1\varepsilon$. Tích phân này tiến tới $\infty$.
:::

::: solution exr:plem-ray
1. Bên trái của tia là phía trên tia. Ở đó phần ảo tiến tới 0, và ở phía dưới, phần ảo tiến tới $2\pi$. Các phần thực bằng nhau. Vậy bước nhảy là $-2\pi i$.
2. Bên trái lại là phía trên. Ở đó phần ảo tiến tới $\pi$, và ở phía dưới tiến tới $-\pi$. Vậy bước nhảy là $2\pi i$.
3. Ở gần $a$, cung là một vết cắt của $\log(z - a)$. Nếu ta đi vòng quanh $a$ từ bên trái sang bên phải, thì phần ảo tăng thêm $2\pi$, như trong phần 1, nên $\log(z - a)$ có bước nhảy $-2\pi i$. Khi đó hàm $-\frac{\varphi(a)}{2\pi i} \log(z - a)$ có bước nhảy $\varphi(a)$. Đây là bước nhảy mà $\Phi$ phải có ở gần $a$.
:::

::: solution exr:plem-small-circle
1. Với $\varepsilon$ nhỏ, phần bỏ ra là một khoảng tham số từ $s - a$ đến $s + b$, như trong chứng minh của @prop:plem-principal-value. Đặt $p = \gamma(s - a)$, $q = \gamma(s + b)$, gọi $\delta_\varepsilon$ là phần của $\Gamma$ từ $p$ đến $q$ trong hình tròn, và gọi $\Gamma'$ là đường cong kín gồm $\Gamma_\varepsilon$ và $c_\varepsilon$.

   Lấy $z = z_\rho(s)$ với $\rho > 0$ nhỏ đến mức $z$ ở trong hình tròn $|\tau - t| < \varepsilon$. Không có điểm nào của $\Gamma'$ ở trong hình tròn mở này, nên $\Gamma'$ có cùng chỉ số đối với $t$ và đối với $z$. Các chỉ số của $\Gamma$ và của $\Gamma'$ đối với $z$ khác nhau một lượng bằng chỉ số của đường cong kín gồm $\delta_\varepsilon$ và $c_\varepsilon$ theo chiều ngược lại. Đường cong này nằm trong hình tròn đóng. Từ $z$, ta đi dọc theo pháp tuyến, qua các điểm $z_{\rho'}(s)$ với $\rho'$ tăng dần, cho đến khi ra khỏi hình tròn. Theo @lem:plem-chord-arc, trên đường đi này ta không gặp $\Gamma$. Ta ra khỏi hình tròn theo hướng $i\gamma'(s)$, ở bên trái, trong khi $c_\varepsilon$ ở bên phải. Vậy ta không gặp $c_\varepsilon$. Ở ngoài hình tròn, chỉ số bằng 0, và do đó chỉ số đối với $z$ cũng bằng 0. Vậy $n(\Gamma', t) = n(\Gamma', z) = n(\Gamma, z) = 1$.
2. Trên $c_\varepsilon$, ta có $\tau = t + \varepsilon e^{i\vartheta}$ và $\frac{d\tau}{\tau - t} = i \, d\vartheta$. Ta đo các góc từ hướng $\gamma'(s)$. Khi $\varepsilon \to 0$, hướng của $p - t$ tiến tới góc $\pi$ và hướng của $q - t$ tiến tới góc $2\pi$. Cung ở bên phải dẫn từ $\pi$ qua $\frac{3\pi}{2}$ đến $2\pi$. Vậy tích phân trên $c_\varepsilon$ tiến tới $\pi i$. Theo phần 1,
$$ \int_{\Gamma_\varepsilon} \frac{d\tau}{\tau - t} = 2\pi i - \int_{c_\varepsilon} \frac{d\tau}{\tau - t} \to \pi i , $$
và đây là $S1 = 1$.
3. Tại một đỉnh của hình vuông, cung $c_\varepsilon$ ở ngoài hình vuông có góc $2\pi - \frac\pi2 = \frac{3\pi}{2}$. Lập luận vẫn như cũ, với một điểm $z$ ở bên trong hình vuông, trên đường chéo đi qua $t$. Vậy giá trị chính là $2\pi i - \frac{3\pi i}{2} = \frac{\pi i}{2}$, như @pit:plem-corner đã nói.
:::

::: solution exr:plem-unequal
1. Ở đây $a = \varepsilon$ và $b = 3\varepsilon$, nên $\kappa = \frac13$. Theo @ex:plem-real-part, $S\varphi(t) = i \sin s$. Vậy phần 3 của @prop:plem-principal-value cho giới hạn $\pi i \cdot i \sin s + \cos s \, \log \frac13 = -\pi \sin s - \cos s \, \log 3$. Với $s = 1$, giới hạn này là $-3.23714$. Một chương trình tính tích phân cho $-3.23377 - 0.00108 i$ với $\varepsilon = 0.001$.
2. Theo @eq:plem-gap, tích phân của $\frac{d\tau}{\tau - t}$ là $\log \frac{\varepsilon}{\varepsilon^2} + \pi i + O(\varepsilon)$. Vậy theo @eq:plem-split-value, tích phân cần xét là $\varphi(t) \log \frac1\varepsilon$ cộng với một số hạng có giới hạn. Giới hạn tồn tại khi và chỉ khi $\varphi(t) = \cos s = 0$, tức là tại $t = \pm i$.
3. Độ dài của $\Gamma$ giữa các tham số $s - a$ và $s$ là $\int_{s-a}^s |\gamma'(\sigma)| \, d\sigma = |\gamma'(s)| \, a \, (1 + O(a))$, và ở phía kia, độ dài là $|\gamma'(s)| \, b \, (1 + O(b))$. Nếu hai độ dài này bằng nhau, thì $\frac ab \to 1$. Vậy $\kappa = 1$, và phần 3 của @prop:plem-principal-value cho giá trị chính.
:::

::: solution exr:plem-from-jump
1. Phân tích thành phân thức đơn giản, ta được $\varphi(t) = -\frac13 \Big( \frac{1}{t - \frac12} - \frac{1}{t - 2} \Big)$. Phân thức thứ hai chỉnh hình trong hình tròn, và phân thức thứ nhất chỉnh hình ở miền ngoài. Vậy
$$ \Phi(z) = \frac{1}{3(z - 2)} \quad (|z| < 1) , \qquad \Phi(z) = \frac{1}{3 \big( z - \frac12 \big)} \quad (|z| > 1) $$
có bước nhảy $\varphi$ và có giới hạn 0 tại $\infty$. Nếu $\Phi_1$ là một hàm khác như thế, thì $\Phi - \Phi_1$ không có bước nhảy, nên theo @lem:plem-glue, hiệu này mở rộng được thành một hàm nguyên. Hàm nguyên này tiến tới 0 tại $\infty$, nên bằng 0 theo định lý Liouville.
2. Hiệu $E$ của hai hàm như thế là một hàm nguyên có $|E(z)| \le B'(1 + |z|)$. Khi đó $\frac{E(z) - E(0)}{z}$, với giá trị $E'(0)$ tại 0, là hàm nguyên và bị chặn, nên là hằng số. Vậy mọi hàm cần tìm là $\Phi(z) + c_0 + c_1 z$ với $c_0, c_1 \in \mathbb{C}$, trong đó $\Phi$ là hàm của phần 1.
3. Câu trả lời là “không”. Hàm của phần 1 là hàm duy nhất, và $\Phi(0) = -\frac16$.
:::

::: solution exr:plem-double-pole
1. Hàm $\frac{1}{(x - i\varepsilon)^2}$ là đạo hàm của $-\frac{1}{x - i\varepsilon}$, và $\psi$ có giá compact. Vậy tích phân từng phần cho $\int \frac{\psi(x)}{(x - i\varepsilon)^2} \, dx = \int \frac{\psi'(x)}{x - i\varepsilon} \, dx$. Hàm $\psi'$ khả vi liên tục và có giá compact. Vậy áp dụng @eq:plem-i-zero cho $\psi'$, ta được giới hạn cần tìm.
2. Ta lấy tích phân từng phần ở cả hai bên phần bỏ ra:
$$ \int_{|x| > \varepsilon} \frac{\psi(x)}{x^2} \, dx = \frac{\psi(\varepsilon) + \psi(-\varepsilon)}{\varepsilon} + \int_{|x| > \varepsilon} \frac{\psi'(x)}{x} \, dx . $$
Theo công thức Taylor, $\psi(\varepsilon) + \psi(-\varepsilon) - 2\psi(0) = O(\varepsilon^2)$. Vậy sau khi trừ đi $\frac{2\psi(0)}{\varepsilon}$, giới hạn là giá trị chính.
3. Hàm $\psi$ này không có giá compact, nhưng hàm này và các đạo hàm của nó giảm nhanh đến mức chứng minh vẫn như cũ. Ở đây $\psi'(x) = -2x e^{-x^2}$, nên $\psi'(0) = 0$ và giới hạn là $-2 \int_{-\infty}^\infty e^{-x^2} \, dx = -2\sqrt\pi = -3.54491$. Một chương trình cho $-3.48278$ với $\varepsilon = 0.01$ và $-3.53863$ với $\varepsilon = 0.001$. Các tích phân của $\frac{\psi(x)}{x^2}$ trong phần 2 đều dương, nhưng chúng tiến tới $\infty$, và ta trừ $\frac2\varepsilon$ khỏi các tích phân đó. Trong phần 1 cũng vậy, phần thực của $\frac{1}{(x - i\varepsilon)^2}$ âm với $|x| < \varepsilon$. Ở đó phần thực này có dáng điệu như $-\frac{1}{\varepsilon^2}$.
:::

::: solution exr:plem-transpose
1. Với $\varepsilon > 0$, hàm $\frac{\varphi(\tau) \psi(t)}{\tau - t}$ bị chặn trên tập mọi $(t, \tau)$ có $|\tau - t| > \varepsilon$. Theo @thm:fub-fubini,
$$ \int_\Gamma \psi(t) \int_{|\tau - t| > \varepsilon} \frac{\varphi(\tau)}{\tau - t} \, d\tau \, dt = -\int_\Gamma \varphi(\tau) \int_{|t - \tau| > \varepsilon} \frac{\psi(t)}{t - \tau} \, dt \, d\tau . $$
Khi $\varepsilon \to 0$, tích phân trong ở vế trái hội tụ đến $\pi i (S\varphi)(t)$ với mỗi $t$. Tích phân này cũng bị chặn bởi một số không phụ thuộc vào $\varepsilon$ và $t$: trong @eq:plem-split-value, tích phân thứ nhất bị chặn theo phần 4 của @prop:plem-principal-value, và tích phân thứ hai có môđun không vượt quá $\lVert \varphi \rVert_\alpha \int_\Gamma |\tau - t|^{\alpha - 1} \, |d\tau|$. Vậy theo @thm:mct-dominated, vế trái hội tụ đến $\pi i \int_\Gamma \psi \, S\varphi \, dt$. Tương tự, vế phải hội tụ đến $-\pi i \int_\Gamma \varphi \, S\psi \, d\tau$. Chứng minh này cũng đúng với $\alpha = 1$.
2. Lấy $\psi = 1$. Vì $S1 = 1$, @eq:plem-pairing là đẳng thức thứ nhất. Với $\psi = \varphi$, đẳng thức đó nói rằng $\int_\Gamma \varphi \, S\varphi \, dt$ bằng số đối của chính nó.
:::

::: solution exr:plem-conjugate
1. Trong @eq:plem-circle-kernel, số hạng thứ hai là $m$. Trong số hạng thứ nhất, ta đặt $\sigma = s - u$. Hàm cotang là hàm lẻ, nên
$$ \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i\sigma}) \cot \frac{\sigma - s}{2} \, d\sigma = -\frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i(s - u)}) \cot \frac u2 \, du = i \tilde\varphi(e^{is}) . $$
Mọi số trong tích phân cuối cùng đều là số thực.
2. Hàm $C\varphi$ chỉnh hình trong hình tròn với các giá trị biên $\frac12 (\varphi + S\varphi)$. Vậy $F$ có các giá trị biên $\varphi + S\varphi - m = \varphi + i\tilde\varphi$. Ngoài ra $F(0) = 2 \cdot \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau} \, d\tau - m = 2m - m = m$ là số thực.
3. Hàm $F(z) = z^n$ có các giá trị biên $\cos ns + i \sin ns$ và $F(0) = 0$. Phần 2 cho một hàm khác $F_1$ có phần thực $\cos ns$ trên đường tròn và có giá trị thực tại 0. Phần thực của hiệu $F_1 - F$ điều hòa với các giá trị biên 0, nên bằng 0. Khi đó $F_1 - F$ là hằng số thuần ảo, mà giá trị tại 0 lại là số thực. Vậy $F_1 = F$ và $\tilde\varphi = \sin ns$.

   Với hàm thứ hai,
$$ \frac{1 + re^{is}}{1 - re^{is}} = \frac{(1 + re^{is})(1 - re^{-is})}{1 - 2r \cos s + r^2} = \frac{1 - r^2 + 2ir \sin s}{1 - 2r \cos s + r^2} . $$
   Với $r = 2 - \sqrt3$, ta có $1 + r^2 = 4r$ và $1 - r^2 = 2\sqrt3 \, r$. Vậy phần thực là $\frac{\sqrt3}{2 - \cos s}$, và phần ảo là $\frac{\sin s}{2 - \cos s}$. Ta chia cho $\sqrt3$. Hàm $\frac{1}{\sqrt3} \cdot \frac{1 + rz}{1 - rz}$ chỉnh hình với $|z| \le 1$ và nhận giá trị thực tại 0. Vậy $\tilde\varphi(e^{is}) = \frac{\sin s}{\sqrt3 \, (2 - \cos s)}$. Với $s = 1$, giá trị này là 0.33282, và một chương trình tính @eq:plem-conjugate-kernel cho cùng kết quả.
:::

::: solution exr:plem-lorentz
1. Ta có $\frac{1}{1 + x^2} = \frac i2 \Big( \frac{1}{x + i} - \frac{1}{x - i} \Big)$. Đặt $F(z) = \frac{i}{2(z + i)}$. Hàm này thỏa mãn các điều kiện của @cor:plem-half-plane, nên $SF = F$ và $HF = -iF$ trên đường thẳng. Toán tử $H$ biến các hàm thực thành các hàm thực, nên $H\bar F = \overline{HF} = i\bar F$. Trên đường thẳng, $\varphi = F + \bar F$, vì $\bar F(x) = \frac{-i}{2(x - i)}$. Do đó
$$ H\varphi = -iF + i\bar F = 2 \operatorname{Im} F = \operatorname{Im} \frac{i(x - i)}{x^2 + 1} = \frac{x}{1 + x^2} . $$
Ở đây $\Phi^+ = F$ và $\Phi^- = -\bar F$.
2. Với $x = \tan \vartheta$, các tích phân của $\frac{1}{(1 + x^2)^2}$ và $\frac{x^2}{(1 + x^2)^2}$ là $\int_{-\pi/2}^{\pi/2} \cos^2 \vartheta \, d\vartheta$ và $\int_{-\pi/2}^{\pi/2} \sin^2 \vartheta \, d\vartheta$. Cả hai đều bằng $\frac\pi2$. Vì $H^2 = -I$, biến đổi Hilbert của $\frac{x}{1 + x^2}$ là $-\frac{1}{1 + x^2}$.
3. Câu trả lời là “không”. Hàm $\frac{x}{1 + x^2}$ có dáng điệu như $\frac1x$ khi $x$ lớn, và tích phân của hàm này trên $[0, R]$ là $\frac12 \log(1 + R^2)$.
:::

::: solution exr:plem-residue-line
1. Cho $\operatorname{Im} z > 0$ và $R > 2|z|$. Biên của nửa hình tròn $|\tau| \le R$, $\operatorname{Im} \tau \ge 0$ có chỉ số 1 đối với $z$. Vậy theo @thm:cif-general-formula, tích phân của $\frac{F(\tau)}{\tau - z}$ dọc theo biên này là $2\pi i F(z)$. Trên nửa đường tròn, hàm dưới dấu tích phân có môđun không vượt quá $\frac BR \cdot \frac2R$ và độ dài là $\pi R$, nên phần này tiến tới 0 khi $R \to \infty$. Trên đường thẳng, hàm dưới dấu tích phân là $O(|\tau|^{-2})$, nên tích phân trên $[-R, R]$ hội tụ đến tích phân trên cả đường thẳng. Với $\operatorname{Im} z < 0$, hàm dưới dấu tích phân chỉnh hình trên một tập mở chứa nửa hình tròn, và tích phân bằng 0 với mỗi $R$.
2. Hàm $F$ trên đường thẳng liên tục và có $|F(x)| \le \frac{B}{1 + |x|}$, nên thuộc $L^2(\mathbb{R})$. Các giả thiết không cho một điều kiện Hölder nào của $F$ trên đường thẳng đúng đều với $|x|$ lớn. Vì vậy đặt $F_\eta(z) = F(z + i\eta)$ với $0 < \eta \le 1$. Đánh giá Cauchy trên các hình tròn bán kính $\frac\eta2$ cho thấy rằng $F_\eta'$ bị chặn trên đường thẳng. Vậy $F_\eta$ thỏa mãn @eq:plem-line-class, và theo phần 1, tích phân Cauchy của $F_\eta$ bằng 0 trong nửa mặt phẳng dưới. Khi đó $\Phi^- = 0$ trong @eq:plem-line-jump cho $SF_\eta = F_\eta$, và $HF_\eta = -iF_\eta$. Khi $\eta \to 0$, ta có $F_\eta \to F$ tại mỗi điểm của đường thẳng, với $|F_\eta(x)| \le \frac{B}{1 + |x|}$. Vậy $F_\eta \to F$ trong $L^2(\mathbb{R})$ theo @thm:mct-dominated. Toán tử $H$ liên tục trên $L^2(\mathbb{R})$, nên $HF = -iF$. Đây là $H(u + iv) = v - iu$, và so sánh các phần thực và các phần ảo, ta được $Hu = v$ và $Hv = -u$.
3. Hàm $\frac{1}{(z + i)^2}$ chỉnh hình với $\operatorname{Im} z > -1$, và thỏa mãn cận trên vì $|z + i| \ge \max(1, |z|)$ với $\operatorname{Im} z \ge 0$. Trên đường thẳng,
$$ \frac{1}{(x + i)^2} = \frac{(x - i)^2}{(1 + x^2)^2} = \frac{x^2 - 1}{(1 + x^2)^2} - i \, \frac{2x}{(1 + x^2)^2} . $$
Vậy $H$ của $\frac{x^2 - 1}{(1 + x^2)^2}$ là $-\frac{2x}{(1 + x^2)^2}$, và $H$ của $\frac{2x}{(1 + x^2)^2}$ là $\frac{x^2 - 1}{(1 + x^2)^2}$. Tại $x = 0.7$, hai giá trị này là $-0.63060$ và $-0.22972$, và một chương trình tính các giá trị chính cho cùng kết quả.
:::

::: solution exr:plem-not-continuous
1. Với $|z| < 1$, số $1 - z$ có phần thực dương và có môđun nhỏ hơn 2. Vậy $L(z) = \log \frac{4}{1 - z}$ có $\operatorname{Re} L > \log 2 > 0$ và $|\operatorname{Im} L| < \frac\pi2$. Do đó lôgarit chính của $L$ xác định, và $f = \log L$ chỉnh hình. Tại một điểm biên khác 1, cũng các công thức ấy xác định một thác triển chỉnh hình. Khi $z \to 1$, ta có $\operatorname{Re} L = \log \frac{4}{|1 - z|} \to \infty$, trong khi $\operatorname{Im} L$ vẫn bị chặn. Vậy $v = \arg L = \arctan \frac{\operatorname{Im} L}{\operatorname{Re} L} \to 0$, và $v$ liên tục trên hình tròn đóng với $v(1) = 0$. Nhưng $u = \log |L| \to \infty$. Hàm này tăng chậm: tại $z = 1 - 10^{-6}$, ta có $u = 2.72$.
2. Với $z = \varrho e^{is}$, trong đó $0 \le \varrho \le 1$ và $|s| \le \frac\pi2$, khoảng cách đến 1 ít nhất là $|\sin s| \ge \frac2\pi |s|$, và với $\frac\pi2 \le |s| \le \pi$, khoảng cách này ít nhất là 1. Vậy $|L| \le \log \frac{2\pi}{|s|} + \frac\pi2$ với $|s| \le \frac\pi2$, và
$$ |f(\varrho e^{is})| \le |v| + |\log |L|| \le \frac\pi2 + |\log \log 2| + \log \Big( 1 + \frac\pi2 + \log \frac{2\pi}{|s|} \Big) . $$
Một cận có dạng này đúng với mọi $s$, và bình phương của cận đó khả tích. Khi $\varrho \to 1$, ta có $f(\varrho e^{is}) \to f(e^{is})$ với $s \ne 0$, nên theo @thm:mct-dominated, sự hội tụ này đúng trong $L^2(\Gamma)$. Với $\varrho < 1$, chuỗi lũy thừa $f(z) = \sum_{n \ge 0} c_n z^n$ cho thấy rằng $f(\varrho e^{is})$ có các hệ số Fourier $c_n \varrho^n$ với $n \ge 0$ và 0 với $n < 0$. Khi qua giới hạn, $f$ có các hệ số $c_n$ và 0.
3. Theo @thm:plem-l2 và @eq:plem-circle, $Sf = f$ trong $L^2(\Gamma)$. Hàm $\bar f$ có hệ số $\bar c_0$ với $n = 0$, và mọi hệ số khác ứng với $n < 0$. Vậy $S(\bar f - \bar c_0) = -(\bar f - \bar c_0)$ và $S\bar f = -\bar f + 2\bar c_0$. Ở đây $c_0 = f(0) = \log \log 4$ là số thực. Với $v = \frac{1}{2i} (f - \bar f)$, ta có
$$ Sv = \frac{1}{2i} \big( f + \bar f - 2c_0 \big) = \frac1i \big( u - f(0) \big) . $$
Hàm $u$ không bị chặn ở gần 1, và liên tục ở các chỗ khác. Vậy không có hàm bị chặn nào bằng $Sv$ hầu khắp nơi, mặc dù $v$ liên tục.
4. Hàm $P_+ v = \frac12 (v + Sv)$ là $\frac{1}{2i} (f - c_0)$. Với $|z| < 1$, ta khai triển $\frac{1}{\tau - z}$ thành một chuỗi hình học. Từ đó ta được $(Cv)(z) = \sum_{n \ge 0} \hat v(n) z^n$, và $\hat v(n)$ là hệ số của $P_+ v$ với $n \ge 0$. Vậy $(Cv)(z) = \frac{1}{2i} (f(z) - f(0))$ trong hình tròn. Môđun của hàm này tiến tới $\infty$ khi $z \to 1$.
:::

::: solution exr:plem-not-lipschitz
1. Ta có $1 - e^{is} = -2i \sin \frac s2 \, e^{is/2} = r \, e^{i(s - \pi)/2}$, vì $-i = e^{-i\pi/2}$. Góc $\beta = \frac{s - \pi}{2}$ nằm giữa $-\frac\pi2$ và $\frac\pi2$, nên $\log(1 - z) = \log r + i\beta$. Với $\cos \beta = \sin \frac s2 = \frac r2$ và $\sin \beta = -\cos \frac s2$, ta được
$$ \begin{aligned} u &= r \, (\log r \, \cos \beta - \beta \sin \beta) = \frac{r^2}{2} \log r + \beta r \cos \frac s2 , \\ v &= r \, (\beta \cos \beta + \log r \, \sin \beta) = \frac{\beta r^2}{2} - r \log r \, \cos \frac s2 . \end{aligned} $$
2. Các hàm $r$, $\beta$ và $\cos \frac s2$ của $s \in [0, 2\pi]$ có đạo hàm bị chặn. Đạo hàm của $r^2 \log r$ theo $r$ là $2r \log r + r$, và đạo hàm này bị chặn với $0 < r \le 2$. Vậy $u$ có đạo hàm bị chặn trên $(0, 2\pi)$. Hàm này liên tục trên $[0, 2\pi]$ với giá trị 0 tại cả hai đầu. Vậy $u$ liên tục Lipschitz khi được xem là một hàm có chu kỳ $2\pi$. Nhưng $\frac{v(e^{is})}{s} = \frac{\beta r^2}{2s} - \frac rs \log r \, \cos \frac s2$ có dáng điệu như $\log \frac1s$ khi $s \to 0+$, vì $\frac rs \to 1$. Tỉ số này không bị chặn, trong khi $v(1) = 0$. Vậy $v$ không liên tục Lipschitz. Chẳng hạn với $s = 0.001$, ta có $\frac us = -1.574$ và $\frac vs = 6.907$.
3. Hàm $f$ liên tục trên hình tròn đóng, vì $w \log w \to 0$ khi $w \to 0$, và chỉnh hình trong hình tròn mở. Đặt $F = \frac12 f$ với $|z| \le 1$ và $G(z) = -\frac12 \overline{f(1/\bar z)}$ với $|z| \ge 1$. Hàm $G$ chỉnh hình với $|z| > 1$, vì $\overline{f(\bar w)}$ có một chuỗi lũy thừa theo $w$. Hàm này tiến tới $-\frac12 \overline{f(0)} = 0$ tại $\infty$. Trên đường tròn, $F - G = \frac12 (f + \bar f) = u$. Theo tính duy nhất trong chứng minh của @thm:plem-boundary-values, $F$ và $G$ là các giá trị của $Cu$ ở hai phía. Vậy $Su = F + G = \frac12 (f - \bar f) = iv$.
4. Trong @eq:plem-privalov-split, chỉ số hạng thứ ba dùng $\alpha < 1$. Với $\alpha = 1$, số hạng này không vượt quá $B\delta \int_{2\delta}^{2\pi} \frac{du}{u} = B\delta \log \frac\pi\delta$. Các số hạng khác không vượt quá $B\delta$. Vậy $|S\varphi(t) - S\varphi(t')| \le B \, \lVert \varphi \rVert_1 \, |t - t'| \, \big( 1 + \log \frac{1}{|t - t'|} \big)$ nếu $|t - t'|$ nhỏ. Theo phần 2, không thể bỏ lôgarit này.
:::

::: solution exr:plem-bertrand-product
1. Ở vế trái, tích phân trong là $\pi i \, \varphi(\tau) (S\psi)(\tau)$, nên vế trái là $(\pi i)^2 S(\varphi \, S\psi)(t) = -\pi^2 S(\varphi \, S\psi)(t)$. Ở vế phải, @eq:plem-fractions cho
$$ \operatorname{PV} \int_\Gamma \frac{\varphi(\tau) \psi(\tau_1)}{(\tau - t)(\tau_1 - \tau)} \, d\tau = \pi i \, \psi(\tau_1) \, \frac{(S\varphi)(t) - (S\varphi)(\tau_1)}{\tau_1 - t} . $$
Tích phân theo $\tau_1$ là $(\pi i)^2 \big( S\varphi \, S\psi - S(\psi \, S\varphi) \big)(t)$. Vậy @eq:plem-poincare-bertrand chia cho $-\pi^2$ là $S(\varphi \, S\psi) = \varphi\psi + S\varphi \, S\psi - S(\psi \, S\varphi)$, và đây là @eq:plem-tricomi.
2. Đặt $\Phi = C\varphi$ và $\Psi = C\psi$. Theo @eq:plem-products, $\varphi \, S\psi + \psi \, S\varphi = 2\Phi^+ \Psi^+ - 2\Phi^- \Psi^-$. Tích thứ nhất là một giá trị biên từ phía trong, và tích thứ hai là một giá trị biên từ phía ngoài với giới hạn 0 tại $\infty$. Theo @thm:plem-boundary-values, $S$ của tổng này là $2\Phi^+ \Psi^+ + 2\Phi^- \Psi^-$. Ở vế phải,
$$ \varphi\psi + S\varphi \, S\psi = (\Phi^+ - \Phi^-)(\Psi^+ - \Psi^-) + (\Phi^+ + \Phi^-)(\Psi^+ + \Psi^-) = 2\Phi^+ \Psi^+ + 2\Phi^- \Psi^- . $$
3. Với $S = iH$, vế trái là $i^2 H(\varphi \, H\psi + \psi \, H\varphi)$ và $S\varphi \, S\psi = -H\varphi \, H\psi$. Vậy
$$ H(\varphi \, H\psi + \psi \, H\varphi) = H\varphi \, H\psi - \varphi\psi . $$
Với $\varphi = \psi = \frac{1}{1 + x^2}$, ta có $H\varphi = \frac{x}{1 + x^2}$. Vế trái là $H$ của $\frac{2x}{(1 + x^2)^2}$, tức là $\frac{x^2 - 1}{(1 + x^2)^2}$. Vế phải là $\frac{x^2}{(1 + x^2)^2} - \frac{1}{(1 + x^2)^2}$. Hai vế bằng nhau.
:::

::: solution exr:plem-double-layer
1. Đường cong có $D$ ở bên trái, nên vectơ tiếp tuyến đơn vị tại $y$ là $i\nu(y)$ và $dy = i\nu(y) \, ds$. Do đó
$$ \frac{1}{2\pi i} \cdot \frac{dy}{y - x} = \frac{\nu(y)}{2\pi (y - x)} \, ds = \frac{\overline{(y - x)} \, \nu(y)}{2\pi \, |y - x|^2} \, ds . $$
Với các số phức $p$ và $q$, phần thực của $\bar p q$ là tích vô hướng $p \cdot q$. Vậy phần thực của phân thức cuối cùng là $\frac{(y - x) \cdot \nu(y)}{2\pi |y - x|^2}$. Nhân với số thực $\varphi(y)$ rồi lấy tích phân, ta được $\operatorname{Re} C\varphi(x) = -W(x)$.
2. Theo tham số, nhân cùng với $ds$ là $-\operatorname{Re} \frac{1}{2\pi i} \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} = -\frac{1}{2\pi} \operatorname{Im} \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} = -\frac{1}{2\pi} \operatorname{Im} w(s, \sigma)$, vì cotang trong @eq:plem-difference-kernel là số thực. Theo @prop:plem-hilbert-kernel, $w$ liên tục, nên nhân bị chặn. Đây cũng là một phần của @lem:layr-kernel. Trong tích phân trên $|\tau - t| > \varepsilon$, phép tính của phần 1 đúng với $x = t$. Khi $\varepsilon \to 0$, phép tính này cho $K\varphi = -\operatorname{Re} \frac{1}{2\pi i} \cdot \pi i S\varphi = -\frac12 \operatorname{Re} S\varphi$.
3. Theo @eq:plem-jump, các giới hạn của $W = -\operatorname{Re} \Phi$ là $-\frac12 \varphi - \frac12 \operatorname{Re} S\varphi = K\varphi - \frac12 \varphi$ từ phía trong và $K\varphi + \frac12 \varphi$ từ phía ngoài. Với $\varphi = 1$, ta có $K1 = -\frac12$ theo phần 2 (xem cả @lem:layr-gauss), nên các giới hạn là $-1$ và 0. Đây là các công thức bước nhảy của Chương 5 (@eq:layr-double-jump), đúng với mỗi mật độ liên tục. Điều này không mâu thuẫn với @exr:plem-not-continuous: với một mật độ liên tục nhận giá trị thực, $\operatorname{Re} \Phi$ có các giới hạn trên $\Gamma$, và chỉ $\operatorname{Im} \Phi$ mới có thể không có giới hạn.
4. Theo @eq:plem-ellipse, $\Phi^+ = \frac23 \tau$, nên $W$ có giới hạn $-\frac23 \varphi$ từ phía trong. Theo phần 3, $K\varphi = -\frac23 \varphi + \frac12 \varphi = -\frac16 \varphi$. Vậy $\varphi$ là một hàm riêng của $K$ với trị riêng $-\frac16$. Trong @prop:layr-ellipse, đây là trường hợp $n = 1$ với $q = \frac13$. Một chương trình cho $K\varphi(\gamma(1)) = -0.18010$, và $\varphi(\gamma(1)) = 1.08060$.
:::

::: solution exr:plem-self-adjoint
1. Cho $\varphi, \psi \in C^\alpha(\Gamma)$ với $\alpha < 1$. Vì $ds = \bar T \, dt$ và $T$ có đạo hàm liên tục theo tham số, ta có $\bar\psi \bar T \in C^\alpha(\Gamma)$. Theo @eq:plem-pairing,
$$ \int_\Gamma S\varphi \; \bar\psi \, ds = \int_\Gamma S\varphi \; \bar\psi \bar T \, dt = -\int_\Gamma \varphi \, S(\bar\psi \bar T) \, dt = -\int_\Gamma \varphi \, T \, S(\bar\psi \bar T) \, ds . $$
Vậy $S^* \psi$ là liên hợp phức của $-T \, S(\bar\psi \bar T)$. Trong $S(\bar\psi \bar T)$, ta có $\bar\psi \bar T \, d\tau = \bar\psi \, ds$. Liên hợp phức của $-\frac{1}{\pi i}$ là $\frac{1}{\pi i}$. Từ đó ta được công thức cần chứng minh.
2. Với $\psi \in C^\alpha(\Gamma)$, hiệu của hai toán tử là
$$ (S\psi - S^* \psi)(t) = \frac{1}{\pi i} \int_\Gamma k(t, \tau) \, \psi(\tau) \, ds(\tau) , \qquad k(t, \tau) = \frac{T(\tau)}{\tau - t} - \frac{\overline{T(t)}}{\bar\tau - \bar t} . $$
Gọi $\sigma$ là độ dài có dấu từ $t$ đến $\tau$ dọc theo $\Gamma$. Khi đó $\tau - t = T(t) \sigma + O(\sigma^2)$ và $T(\tau) = T(t) + O(\sigma)$, nên cả hai phân thức đều là $\frac1\sigma + O(1)$. Do đó $k$ bị chặn, và tích phân hội tụ tuyệt đối. Nếu $S^* = S$, thì với mỗi $\psi \in C^1(\Gamma)$, tích phân này bằng 0 với hầu khắp $t$. Với $t \ne \tau$, hàm $k$ liên tục, và hàm này bị chặn, nên theo @thm:mct-dominated, tích phân liên tục theo $t$ và bằng 0 với mọi $t$. Với $t$ cố định, ta lấy các hàm $\psi$ bằng 0 ở ngoài một cung nhỏ. Từ đó suy ra $k(t, \tau) = 0$ với mọi $\tau \ne t$, và vì $|T(t)| = 1$, đây là khẳng định cần chứng minh.
3. Ta tịnh tiến và quay mặt phẳng sao cho $t = 0$ và $T(0) = 1$. Phương trình của phần 2 không thay đổi: nếu ta quay một góc $\vartheta$, thì cả hai vế được nhân với thừa số $e^{2i\vartheta}$. Bây giờ $T(\tau) = \frac{\tau}{\bar\tau} = e^{2i\beta}$ với $\tau = re^{i\beta} \ne 0$. Gọi $\sigma$ là độ dài trên $\Gamma$ từ 0 đến $\tau$, và cho $0 < \sigma < \ell$, trong đó $\ell$ là độ dài của $\Gamma$. Khi đó $r > 0$, và $r$ và $\beta$ là các hàm khả vi của $\sigma$ nếu ta chọn $\beta$ một cách liên tục. Từ $T = \frac{d\tau}{d\sigma} = (r' + ir\beta') e^{i\beta}$, ta được $r' + ir\beta' = e^{i\beta}$, tức là $r' = \cos \beta$ và $r\beta' = \sin \beta$. Vậy
$$ \Big( \frac{\sin \beta}{r} \Big)' = \frac{\cos \beta \; r\beta' - \sin \beta \; r'}{r^2} = \frac{\cos \beta \sin \beta - \sin \beta \cos \beta}{r^2} = 0 . $$
4. Vậy $\sin \beta = \kappa r$ với một hằng số $\kappa$. Nhân với $r$, ta được: với $\tau = x + iy$, mọi điểm của $\Gamma$ thỏa mãn $y = \kappa (x^2 + y^2)$. Nếu $\kappa = 0$, thì $\Gamma$ nằm trên một đường thẳng. Điều này không thể xảy ra, vì tại điểm có $x$ lớn nhất, đạo hàm $\gamma'$ sẽ bằng 0. Vậy $\Gamma$ nằm trên đường tròn có bán kính $\frac{1}{2|\kappa|}$ và tâm $\frac{i}{2\kappa}$. Nếu có một điểm của đường tròn này không thuộc $\Gamma$, thì ta có thể dùng góc trên đường tròn làm một hàm thực liên tục trên $\Gamma$. Tại giá trị lớn nhất của góc này, $\gamma'$ lại bằng 0. Vậy $\Gamma$ là cả đường tròn.

   Ngược lại, cho $\Gamma$ là một đường tròn bán kính $R$. Với $\gamma(s) = a + Re^{is}$, toán tử $S$ theo tham số không phụ thuộc vào $a$ và $R$, và $ds$ bằng $R$ lần độ dài trên đường tròn đơn vị. Vậy chỉ cần xét đường tròn đơn vị. Ở đó $S$ là unita theo @thm:plem-l2, nên $S^* = S^{-1}$, và từ $S^2 = I$ suy ra $S^{-1} = S$.
:::

::: solution exr:plem-compute-near
1. Theo @ex:plem-one-over với $a = 0$ và $b = 3$, ta có $\varphi(\tau) = -\frac{1}{3\tau} + \frac{1}{3(\tau - 3)}$. Số hạng thứ hai chỉnh hình ở miền trong của $\Gamma$, và số hạng thứ nhất chỉnh hình ở miền ngoài. Vậy $C\varphi(z) = \frac{1}{3(z - 3)}$ ở miền trong.
2. Các sai số nằm trong các cột “trực tiếp” và “$\varphi(t)$” của bảng này.

| $d$ | $n$ | trực tiếp | $\varphi(t)$ | số hạng bậc nhất |
| --- | --- | --- | --- | --- |
| 0.1 | 64 | $9.4 \cdot 10^{-3}$ | $5.9 \cdot 10^{-4}$ | $2.6 \cdot 10^{-5}$ |
| 0.1 | 256 | $1.5 \cdot 10^{-7}$ | $9.3 \cdot 10^{-9}$ | $4.0 \cdot 10^{-10}$ |
| 0.1 | 1024 | $< 10^{-15}$ | $< 10^{-15}$ | $< 10^{-15}$ |
| 0.01 | 64 | $0.25$ | $1.6 \cdot 10^{-3}$ | $6.8 \cdot 10^{-6}$ |
| 0.01 | 256 | $7.9 \cdot 10^{-2}$ | $5.2 \cdot 10^{-4}$ | $2.1 \cdot 10^{-6}$ |
| 0.01 | 1024 | $1.1 \cdot 10^{-3}$ | $6.9 \cdot 10^{-6}$ | $2.9 \cdot 10^{-8}$ |
| 0.001 | 64 | $0.31$ | $2.0 \cdot 10^{-4}$ | $8.3 \cdot 10^{-8}$ |
| 0.001 | 256 | $0.22$ | $1.5 \cdot 10^{-4}$ | $6.0 \cdot 10^{-8}$ |
| 0.001 | 1024 | $0.43$ | $2.8 \cdot 10^{-4}$ | $1.2 \cdot 10^{-7}$ |

3. Hai số hạng đầu là một đa thức của $\tau$, nên ở bên trong $\Gamma$, tích phân Cauchy của chúng là $\varphi(t) + \varphi'(t)(z - t)$, với $\varphi'(t) = -\frac{2t - 3}{t^2 (t - 3)^2}$. Các sai số nằm trong cột cuối. Với $d = 0.01$ và $d = 0.001$, mỗi phép trừ làm sai số nhỏ đi, tức là nhân sai số với một thừa số khoảng $d$. Sai số đến từ các nút ở gần $t$ và xấp xỉ bằng độ lớn của mật độ ở khoảng cách $d$ tính từ $t$. Độ lớn này là 1 với $\varphi$, khoảng $d$ với $\varphi - \varphi(t)$ và khoảng $d^2$ với $\varphi_2$. Nhưng cách này cần một mật độ có đạo hàm mà ta tính được.
:::

::: solution exr:plem-lean
Tập $|x| > \varepsilon$ không thay đổi qua $x \mapsto -x$, và $\frac{f(x)}{x}$ là hàm lẻ. Vậy với mỗi $\varepsilon$, tích phân bằng số đối của chính nó, theo `integral_neg_eq_self`, và do đó bằng 0. Điều này cũng đúng khi $\frac{f(x)}{x}$ không khả tích, vì khi đó Mathlib gán cho tích phân giá trị 0.

```lean
import Mathlib.MeasureTheory.Group.Integral
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Haar.Unique
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter Topology

theorem pv_even (f : ℝ → ℝ) (hf : ∀ x, f (-x) = f x) :
    Tendsto (fun ε : ℝ => ∫ x in {x : ℝ | ε < |x|}, f x / x) (𝓝[>] 0) (𝓝 0) := by
  have h (ε : ℝ) : ∫ x in {x : ℝ | ε < |x|}, f x / x = 0 := by
    have hm : MeasurableSet {x : ℝ | ε < |x|} :=
      (isOpen_lt continuous_const continuous_abs).measurableSet
    rw [← integral_indicator hm]
    set g : ℝ → ℝ := Set.indicator {x : ℝ | ε < |x|} fun x => f x / x with hg
    have odd (x : ℝ) : g (-x) = -g x := by
      by_cases hx : ε < |x|
      · simp [hg, hx, hf, div_neg]
      · simp [hg, hx]
    have key := integral_neg_eq_self g volume
    simp only [odd, integral_neg] at key
    linarith
  simp only [h]
  exact tendsto_const_nhds
```
:::
