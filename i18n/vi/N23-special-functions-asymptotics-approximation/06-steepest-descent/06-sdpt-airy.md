---
title: "Các hàm Airy"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/06-sdpt-airy.md
source_hash: "ddaf1db0"
translator: agent
reviewed_by: ""
---

## Tích phân cho Ai và Bi

Các nghiệm $\mathrm{Ai}$ và $\mathrm{Bi}$ của [[airy-equation|phương trình Airy]] $w'' = xw$ được định nghĩa trong N4 bằng các chuỗi lũy thừa của chúng (@eq:frob-ai-bi). N4 cũng phát biểu dạng của chúng khi $|x|$ lớn, và để phần chứng minh cho cuốn này. Ta cần các tích phân. Hàm $e^{t^3/3}$ giảm nhanh về 0 trong ba hình quạt mà ở đó $\operatorname{Re} t^3 < 0$, tức là quanh các hướng $e^{\pm i\pi/3}$ và $-1$.

::: proposition prop:sdpt-airy-integral (Tích phân cho các hàm Airy) {lean="none: các hàm Airy chưa có trong Mathlib"}
Cho $C$ gồm tia đi từ $\infty e^{-i\pi/3}$ đến 0 và tia đi từ 0 đến $\infty e^{i\pi/3}$. Cho $D_\pm$ gồm nửa đường thẳng đi từ $-\infty$ đến 0 và tia đi từ 0 đến $\infty e^{\pm i\pi/3}$. Khi đó với mọi $x \in \mathbb{C}$
$$ \mathrm{Ai}(x) = \frac{1}{2\pi i} \int_C e^{t^3/3 - xt} \, dt , \qquad \mathrm{Bi}(x) = \frac{1}{2\pi} \int_{D_+} e^{t^3/3 - xt} \, dt + \frac{1}{2\pi} \int_{D_-} e^{t^3/3 - xt} \, dt . $$ {#eq:sdpt-airy-integral}
:::

::: proof
*Ba tia.* Trên các tia $t = re^{\pm i\pi/3}$ và $t = -r$, ta có $t^3 = -r^3$ và $|e^{t^3/3 - xt}| \le e^{-r^3/3 + |x| r}$. Vậy theo @lem:gmfn-parameter, tích phân trên mỗi tia là một hàm nguyên của $x$, và ta có thể lấy đạo hàm dưới dấu tích phân.

*Phương trình.* Đặt $w(x) = \int_P e^{t^3/3 - xt} \, dt$, trong đó $P$ là $C$, $D_+$ hoặc $D_-$. Khi đó
$$ w''(x) - xw(x) = \int_P (t^2 - x) \, e^{t^3/3 - xt} \, dt = 0 , $$
vì hàm dưới dấu tích phân là đạo hàm của $e^{t^3/3 - xt}$, và hàm này tiến tới 0 ở cả hai đầu của $P$. Vậy cả hai vế phải trong @eq:sdpt-airy-integral đều là hàm nguyên và là nghiệm của $w'' = xw$. Phương trình cho mọi hệ số của chuỗi lũy thừa của $w$ từ $w(0)$ và $w'(0)$. Vậy ta chỉ phải so sánh hai giá trị này.

*Các giá trị tại 0.* Với $m = 0, 1$ đặt
$$ k_m = \int_0^\infty r^m e^{-r^3/3} \, dr = 3^{(m-2)/3} \, \Gamma \Big( \frac{m+1}{3} \Big) , $$
theo phép thế $u = \frac{r^3}{3}$. Tích phân của $t^m e^{t^3/3}$ trên tia xuất phát từ 0 theo hướng $e^{\pm i\pi/3}$ là $e^{\pm i(m+1)\pi/3} \, k_m$, và trên nửa đường thẳng từ $-\infty$ đến 0 là $(-1)^m k_m$. Tích phân thứ nhất của @eq:sdpt-airy-integral và đạo hàm của nó có tại 0 các giá trị
$$ \frac1\pi \sin \frac\pi3 \; k_0 = \frac{\sqrt3}{2\pi} \, 3^{-2/3} \, \Gamma \big( \tfrac13 \big) , \qquad - \frac1\pi \sin \frac{2\pi}3 \; k_1 = - \frac{\sqrt3}{2\pi} \, 3^{-1/3} \, \Gamma \big( \tfrac23 \big) . $$
Vì $\Gamma(\frac13) \Gamma(\frac23) = \frac{2\pi}{\sqrt3}$ (@thm:gz-reflection), các giá trị này là $c_1 = \frac{3^{-2/3}}{\Gamma(2/3)}$ và $-c_2 = - \frac{3^{-1/3}}{\Gamma(1/3)}$, tức là các giá trị $\mathrm{Ai}(0)$ và $\mathrm{Ai}'(0)$ của @eq:frob-ai-bi. Đối với công thức thứ hai, các giá trị là
$$ \frac{1}{2\pi} \Big( 2k_0 + 2\cos\frac\pi3 \; k_0 \Big) = \frac{3k_0}{2\pi} = \sqrt3 \, c_1 , \qquad - \frac{1}{2\pi} \Big( {-2k_1} + 2\cos\frac{2\pi}3 \; k_1 \Big) = \frac{3k_1}{2\pi} = \sqrt3 \, c_2 , $$
và đây là $\mathrm{Bi}(0)$ và $\mathrm{Bi}'(0)$.
:::

Ta có thể dời đường $C$. Với $\delta > 0$ và $|\arg t \mp \frac\pi3| \le \frac\pi6 - \delta$, ta có $\operatorname{Re} t^3 \le -|t|^3 \sin 3\delta$. Vậy một cung của đường tròn $|t| = R$ trong một hình quạt như vậy không đóng góp gì trong giới hạn $R \to \infty$. Theo định lý Cauchy, có thể thay $C$ bằng bất kỳ đường nào nằm trong các hình quạt này ở gần hai đầu của nó.

## Các khai triển

Với $x > 0$, số mũ $\frac{t^3}3 - xt$ có các điểm yên ngựa $\pm\sqrt x$. Đường $C$ có thể đi qua $\sqrt x$, và ở đó đường đơn giản tốt nhất là đường thẳng đứng. Đối với $\mathrm{Ai}(-x)$, số mũ là $\frac{t^3}3 + xt$ với các điểm yên ngựa $\pm i\sqrt x$, và đường phải đi qua cả hai điểm này. @fig:sdpt-airy-paths cho thấy hai trường hợp.

::: figure fig:sdpt-airy-paths {fig=n23-sdpt-airy-paths width=1}
Các đường dốc nhất trong mặt phẳng của $\frac{t}{\sqrt x}$. Phần tô màu: các hình quạt mà ở đó $\operatorname{Re} t^3 < 0$. Bên trái, đối với $\mathrm{Ai}(x)$: đường là một nhánh của một hypebol đi qua điểm yên ngựa 1. Điểm yên ngựa còn lại $-1$ không nằm trên đường này. Bên phải, đối với $\mathrm{Ai}(-x)$: đường đến từ phía dưới qua $-i$, đi sang trái ra $-\infty$, quay lại, và đi qua $i$.
:::

::: theorem thm:sdpt-airy (Các hàm Airy với đối số lớn) {lean="none: các hàm Airy chưa có trong Mathlib"}
Đặt
$$ u_k = \frac{(2k + 1)(2k + 3) \cdots (6k - 1)}{216^k \, k!} \quad (k \ge 1) , \qquad u_0 = 1 , $$ {#eq:sdpt-uk}
nên $u_1 = \frac{5}{72}$ và $u_2 = \frac{385}{10368}$. Đặt $\zeta = \frac23 x^{3/2}$ và cho $x \to +\infty$. Khi đó
$$ \mathrm{Ai}(x) \sim \frac{e^{-\zeta}}{2 \sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty (-1)^k \frac{u_k}{\zeta^k} , \qquad \mathrm{Bi}(x) \sim \frac{e^{\zeta}}{\sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty \frac{u_k}{\zeta^k} , $$ {#eq:sdpt-airy-plus}
và
$$ \mathrm{Ai}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( \cos \big( \zeta - \tfrac\pi4 \big) + O \Big( \frac1\zeta \Big) \Big) , \quad \mathrm{Bi}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( {-\sin} \big( \zeta - \tfrac\pi4 \big) + O \Big( \frac1\zeta \Big) \Big) . $$ {#eq:sdpt-airy-minus}
Khai triển của $\mathrm{Ai}$ cũng đúng với $x$ phức, đều với $|\operatorname{Arg} x| \le \pi - \delta$ cho mỗi $\delta > 0$, trong đó các lũy thừa của $x$ lấy giá trị chính.
:::

Trước hết, chứng minh dời đường lấy tích phân đến đường thẳng đứng đi qua $\sqrt x$. Trên đường đó, bổ đề Watson cho mọi số hạng. Ba trường hợp còn lại được suy ra từ $\mathrm{Ai}$ theo các hướng phức.

::: proof
*Đường thẳng đứng.* Cho $x > 0$. Ta khẳng định rằng có thể thay $C$ bằng đường thẳng $\operatorname{Re} t = \sqrt x$, đi từ dưới lên trên. Với $R$ lớn, xét cung của $|t| = R$ từ đường thẳng này đến tia theo hướng $e^{i\pi/3}$. Trên cung đó, $a = \operatorname{Re} t$ thỏa mãn $\sqrt x \le a \le \frac R2$, và với $(\operatorname{Im} t)^2 = R^2 - a^2$, ta được
$$ \operatorname{Re} \Big( \frac{t^3}3 - xt \Big) = a \Big( \frac{4a^2}{3} - R^2 - x \Big) \le - \frac{2a R^2}{3} \le - \frac{2 \sqrt x}{3} \, R^2 . $$
Độ dài của cung không vượt quá $R$, nên tích phân trên cung tiến tới 0. Điều này cũng đúng ở phía dưới trục thực. Với $t = \sqrt x + is$, số mũ là $\frac{t^3}{3} - xt = -\zeta - \sqrt x \, s^2 - \frac{is^3}3$. Vậy
$$ \mathrm{Ai}(x) = \frac{e^{-\zeta}}{2\pi} \int_{-\infty}^\infty e^{-\sqrt x \, s^2 - is^3/3} \, ds = \frac{e^{-\zeta}}{2\pi} \int_0^\infty e^{-\sqrt x \, u} \, u^{-1/2} \cos \Big( \frac{u^{3/2}}3 \Big) \, du , $$ {#eq:sdpt-airy-watson}
trong đó ta đã gộp hai dấu của $s$ lại và đặt $u = s^2$. Tích phân cuối hội tụ với $\operatorname{Re} \sqrt x > 0$, và theo @lem:gmfn-parameter, nó chỉnh hình ở đó. Vậy theo định lý đồng nhất, @eq:sdpt-airy-watson đúng với mọi $x$ trong mặt phẳng có vết cắt.

*Các số hạng.* Với $u$ nhỏ, ta có $u^{-1/2} \cos \big( \frac13 u^{3/2} \big) = \sum_k \frac{(-1)^k}{9^k (2k)!} \, u^{3k - 1/2}$. Bổ đề Watson (@thm:asxp-watson) với biến $z = \sqrt x$ cho
$$ \int_0^\infty e^{-\sqrt x \, u} \, u^{-1/2} \cos \Big( \frac{u^{3/2}}3 \Big) \, du \sim x^{-1/4} \sum_{k=0}^\infty (-1)^k \, \frac{\Gamma(3k + \frac12)}{9^k (2k)!} \, x^{-3k/2} , $$
đều với $|\operatorname{Arg} \sqrt x| \le \frac\pi2 - \frac\delta2$. Ta có $x^{-3/2} = \frac{2}{3\zeta}$. Vậy số hạng thứ $k$ là $(-1)^k \sqrt\pi \, u_k \, \zeta^{-k}$ với
$$ u_k = \Big( \frac{2}{27} \Big)^k \frac{\Gamma(3k + \frac12)}{\sqrt\pi \, (2k)!} . $$ {#eq:sdpt-uk-gamma}
Đây là @eq:sdpt-uk, vì ta có $\Gamma(3k + \frac12) = \sqrt\pi \; 2^{-3k} \cdot 1 \cdot 3 \cdots (6k - 1)$ và $(2k)! = 2^k \, k! \cdot 1 \cdot 3 \cdots (2k - 1)$. Như vậy khai triển của $\mathrm{Ai}$ đã được chứng minh.

*Ba hướng.* Đặt $\omega = e^{2\pi i/3}$, và với $x \in \mathbb{C}$, gọi $L_+$, $L_-$ và $L_0$ là các tích phân của $e^{t^3/3 - xt}$ trên các tia xuất phát từ 0 theo các hướng $e^{i\pi/3}$, $e^{-i\pi/3}$ và $-1$. Khi đó $\mathrm{Ai}(x) = \frac{1}{2\pi i} (L_+ - L_-)$ và $\mathrm{Bi}(x) = \frac{1}{2\pi} (L_+ + L_- - 2L_0)$. Trong tích phân cho $\mathrm{Ai}(\omega x)$, ta đặt $s = \omega t$. Khi đó $s^3 = t^3$, và các tia quay một góc $\frac{2\pi}3$:
$$ \omega \, \mathrm{Ai}(\omega x) = \frac{1}{2\pi i} (L_0 - L_+) , \qquad \bar\omega \, \mathrm{Ai}(\bar\omega x) = \frac{1}{2\pi i} (L_- - L_0) . $$
Ta lấy tổng và hiệu:
$$ \mathrm{Ai}(x) = -\omega \, \mathrm{Ai}(\omega x) - \bar\omega \, \mathrm{Ai}(\bar\omega x) , \qquad \mathrm{Bi}(x) = e^{i\pi/6} \, \mathrm{Ai}(\omega x) + e^{-i\pi/6} \, \mathrm{Ai}(\bar\omega x) . $$ {#eq:sdpt-airy-connection}

*Hàm* $\mathrm{Bi}$. Cho $x > 0$. Các số $\omega x$ và $\bar\omega x$ có acgumen $\pm\frac{2\pi}3$, và ở đó khai triển của $\mathrm{Ai}$ đúng. Tại đó $\frac23 (\omega x)^{3/2} = \zeta e^{i\pi} = -\zeta$ và $(\omega x)^{1/4} = x^{1/4} e^{i\pi/6}$. Vậy $e^{i\pi/6} \, \mathrm{Ai}(\omega x) \sim \frac{e^\zeta}{2\sqrt\pi \, x^{1/4}} \sum \frac{u_k}{\zeta^k}$. Số hạng còn lại của $\mathrm{Bi}(x)$ là liên hợp của số hạng này và có cùng khai triển.

*Đối số âm.* Ta thế $-x$ vào @eq:sdpt-airy-connection. Vì $\bar\omega \cdot (-x) = x e^{i\pi/3}$ và $\omega \cdot (-x) = xe^{-i\pi/3}$, và vì $\mathrm{Ai}(\bar z) = \overline{\mathrm{Ai}(z)}$, ta có
$$ \mathrm{Ai}(-x) = 2\operatorname{Re} \big( e^{i\pi/3} \, \mathrm{Ai}(x e^{i\pi/3}) \big) , \qquad \mathrm{Bi}(-x) = 2 \operatorname{Re} \big( e^{-i\pi/6} \, \mathrm{Ai}(x e^{i\pi/3}) \big) . $$ {#eq:sdpt-airy-negative}
Tại $xe^{i\pi/3}$, số $\zeta$ trở thành $i\zeta$, và $x^{-1/4}$ trở thành $x^{-1/4} e^{-i\pi/12}$. Vậy
$$ 2 e^{i\pi/3} \, \mathrm{Ai}(xe^{i\pi/3}) \sim \frac{e^{-i(\zeta - \pi/4)}}{\sqrt\pi \, x^{1/4}} \sum_{k=0}^\infty i^k \, \frac{u_k}{\zeta^k} . $$ {#eq:sdpt-airy-phase}
Phần thực của số hạng đầu tiên cho $\mathrm{Ai}(-x)$ trong @eq:sdpt-airy-minus. Đối với $\mathrm{Bi}(-x)$, có thêm thừa số $e^{-i\pi/2} = -i$, và $\operatorname{Re} (-i e^{-i\eta}) = -\sin\eta$.
:::

Ở gần một không điểm của cosin, thương của $\mathrm{Ai}(-x)$ và dạng tiệm cận của nó không tiến tới 1. Vì lý do này, N4 viết @eq:sdpt-airy-minus với dấu $\sim$ theo một nghĩa rộng hơn: hiệu của hai vế nhỏ so với $x^{-1/4}$. Cả hai cuốn nói cùng một điều. @eq:sdpt-airy-phase cũng cho các số hạng tiếp theo. Chẳng hạn
$$ \mathrm{Ai}(-x) = \frac{1}{\sqrt\pi \, x^{1/4}} \Big( \cos\eta + \frac{5}{72\zeta} \sin\eta + O \Big( \frac{1}{\zeta^2} \Big) \Big) , \qquad \eta = \zeta - \frac\pi4 . $$ {#eq:sdpt-airy-next}

Sai số trong @eq:sdpt-airy-minus có một cận tường minh. Với $v$ thực, ta có $|\cos v - 1| \le \frac{v^2}2$. Ta dùng bất đẳng thức này trong @eq:sdpt-airy-watson tại $x e^{i\pi/3}$, ở đó $\operatorname{Re} \sqrt{x e^{i\pi/3}} = \frac{\sqrt3}{2} \sqrt x$. Cùng với @eq:sdpt-airy-negative, với mọi $x > 0$ ta được
$$ \big| \sqrt\pi \, x^{1/4} \, \mathrm{Ai}(-x) - \cos\eta \big| \le \frac{x^{1/4}}{\sqrt\pi} \int_0^\infty e^{-\frac{\sqrt3}2 \sqrt x \, u} \, \frac{u^{5/2}}{18} \, du = \frac{5}{72 \zeta} \Big( \frac{2}{\sqrt3} \Big)^{7/2} < \frac{0.115}{\zeta} . $$ {#eq:sdpt-airy-bound}
Cận này cũng đúng đối với $\mathrm{Bi}(-x)$ và $-\sin\eta$. @fig:sdpt-airy so sánh các hàm với các số hạng chính của chúng.

::: figure fig:sdpt-airy {fig=n23-sdpt-airy width=0.95}
Các hàm $\mathrm{Ai}$ và $\mathrm{Bi}$ trên $[-8, 3]$ (nét liền), và các số hạng chính của @thm:sdpt-airy (nét đứt). Các đường nét đứt chỉ tách khỏi các đường nét liền ở gần 0, nơi $x^{-1/4}$ tiến ra vô cùng.
:::

::: example ex:sdpt-airy-numbers (Các dạng tại 5 và -5)
Với $x = 5$, ta có $\zeta = 7.453560$.

| Hàm | Giá trị | Số hạng chính | Có thêm số hạng $u_1$ |
| --- | --- | --- | --- |
| $\mathrm{Ai}(5)$ | $1.083444 \cdot 10^{-4}$ | $1.092981 \cdot 10^{-4}$ | $1.082798 \cdot 10^{-4}$ |
| $\mathrm{Bi}(5)$ | $657.7920$ | $651.2122$ | $657.2795$ |
| $\mathrm{Ai}(-5)$ | $0.350761$ | $0.349681$ | $0.351001$ |
| $\mathrm{Bi}(-5)$ | $-0.138369$ | $-0.141689$ | $-0.138431$ |

Sai số tương đối của số hạng chính bằng khoảng $\frac{u_1}{\zeta} = 0.0093$ trong hai hàng đầu. Trong hai hàng cuối, hãy so sánh các sai số với biên độ $\frac{1}{\sqrt\pi \, 5^{1/4}} = 0.377$.
:::

Các không điểm của $\mathrm{Ai}$ nằm gần các không điểm của $\cos\eta$. Không điểm đầu tiên là $-2.338107$. Dạng tiệm cận có không điểm đầu tiên tại chỗ $\zeta = \frac{3\pi}4$, tức là tại $- \big( \frac{9\pi}8 \big)^{2/3} = -2.320251$. @exr:sdpt-airy-zeros chứng minh rằng mọi không điểm đều được tìm thấy theo cách này.

::: check chk:sdpt-airy
1. Kiểm tra định thức Wronski $\mathrm{Ai} \, \mathrm{Bi}' - \mathrm{Ai}' \, \mathrm{Bi} = \frac1\pi$ bằng các số hạng chính khi $x \to +\infty$. (Ở đây được phép lấy đạo hàm các khai triển.)
2. Tính $u_2$ từ @eq:sdpt-uk và từ @eq:sdpt-uk-gamma.
3. Khai triển của $\mathrm{Ai}(x)$ đúng theo các hướng gần nửa trục âm. Vì sao nó không đúng trên nửa trục âm?
:::
