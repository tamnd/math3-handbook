---
title: "Nghiệm thứ hai"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/02-bsfn-second-solution.md
source_hash: "1ef79e7b"
translator: agent
reviewed_by: ""
---

## Cấp phức và đối số phức

N4 định nghĩa $J_\nu(x)$ với $\nu$ thực và $x > 0$. Đối với các tích phân của chương này, ta cần $\nu$ phức và $z$ phức. Đặt
$$ G_\nu(w) = \sum_{m=0}^{\infty} \frac{(-1)^m}{m! \, \Gamma(\nu + m + 1)} \Big( \frac w4 \Big)^m , \qquad J_\nu(z) = \Big( \frac z2 \Big)^\nu G_\nu(z^2) , $$ {#eq:bsfn-series}
trong đó $1/\Gamma$ là hàm nguyên có các không điểm $0, -1, -2, \dots$, và $z$ thuộc mặt phẳng có vết cắt. Lũy thừa ở đây là $(z/2)^\nu = e^{\nu \operatorname{Log}(z/2)}$. Với $\nu$ thực và $z > 0$, đây là hàm của @def:frob-bessel.

*Chuỗi hội tụ nhanh.* Cho $|\nu| \le R$. Với $j \ge 2R$ ta có $|\nu + j| \ge j - R \ge \frac j2$. Từ $\Gamma(\nu + m + 1) = (\nu + m)(\nu + m - 1) \cdots \Gamma(\nu + N + 1)$ với một $N \ge 2R$ cố định, ta được một hằng số $C$, chỉ phụ thuộc $R$, sao cho
$$ \Big| \frac{1}{\Gamma(\nu + m + 1)} \Big| \le C \, \frac{2^m}{m!} \qquad (|\nu| \le R , \; m \ge 0) . $$ {#eq:bsfn-gamma-bound}
Vậy các số hạng của $G_\nu(w)$ có môđun không vượt quá $C (|w|/2)^m/(m!)^2$. Chuỗi hội tụ đều với $|\nu| \le R$ và $|w| \le R$. Theo @cor:cif-series, $G_\nu(w)$ là hàm nguyên theo $w$ với $\nu$ cố định, và là hàm nguyên theo $\nu$ với $w$ cố định. Hàm này cũng liên tục theo cặp $(\nu, w)$.

*Các công thức của N4 đúng với $\nu$ và $z$ phức.* Lấy một trong các công thức
$$ \big( z^\nu J_\nu \big)' = z^\nu J_{\nu - 1} , \qquad \big( z^{-\nu} J_\nu \big)' = - z^{-\nu} J_{\nu + 1} , $$ {#eq:bsfn-derivative}
$$ J_{\nu - 1} + J_{\nu + 1} = \frac{2\nu}{z} J_\nu , \qquad J_{\nu - 1} - J_{\nu + 1} = 2 J_\nu' , $$ {#eq:bsfn-three-term}
$$ z^2 J_\nu'' + z J_\nu' + (z^2 - \nu^2) J_\nu = 0 . $$ {#eq:bsfn-equation}
N4 chứng minh công thức ấy với $\nu$ thực và $z = x > 0$ (@prop:frob-bessel-recurrence, @thm:frob-bessel-series). Với $x$ cố định, cả hai vế là hàm nguyên theo $\nu$: ta có thể lấy đạo hàm theo $z$ của từng số hạng, và chuỗi mới hội tụ theo cùng cách. Theo [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), công thức đúng với mọi $\nu$ phức. Với $\nu$ cố định, bây giờ cả hai vế chỉnh hình theo $z$ trên mặt phẳng có vết cắt và bằng nhau khi $z > 0$, nên chúng bằng nhau trên mặt phẳng có vết cắt.

Với $n$ nguyên, hàm $J_n(z) = (z/2)^n G_n(z^2)$ là hàm nguyên. Hàm này chẵn khi $n$ chẵn và lẻ khi $n$ lẻ. Trong chuỗi của $J_{-n}$, $n$ số hạng đầu tiên bằng 0, và như trong N4
$$ J_{-n} = (-1)^n J_n , \qquad J_n(-z) = (-1)^n J_n(z) \qquad (n \in \mathbb{Z}) . $$ {#eq:bsfn-minus-n}

## Định thức Wronski

Với hai hàm, đặt $W(f, g) = f g' - f' g$. Giả sử $f$ và $g$ là nghiệm của @eq:bsfn-equation với cùng $\nu^2$. Ta nhân phương trình của $g$ với $f$, nhân phương trình của $f$ với $g$, rồi trừ. Kết quả là $z^2 (f g'' - f'' g) + z (f g' - f' g) = 0$, tức là $(z \, W(f, g))' = 0$. Mặt phẳng có vết cắt là liên thông, nên
$$ W(f, g) = \frac cz \qquad \text{với một hằng số } c . $$ {#eq:bsfn-abel}
Nếu $c \ne 0$ thì $f$ và $g$ cho mọi nghiệm. Thật vậy, với một nghiệm thứ ba $w$, đồng nhất thức
$$ w \, W(f, g) = W(w, g) \, f + W(f, w) \, g $$
đúng với mọi hàm, và mỗi định thức Wronski trong ba định thức này là một hằng số chia cho $z$. Vậy $w = \alpha f + \beta g$ với các hằng số $\alpha$ và $\beta$.

::: proposition prop:bsfn-wronskian (Định thức Wronski của $J_\nu$ và $J_{-\nu}$) {lean="none: Mathlib có hàm Bessel loại một nhưng không có phương trình vi phân nào cho nó; mối liên kết sẽ có cùng với tệp Lean của tập này"}
Với mỗi $\nu \in \mathbb{C}$ và mỗi $z$ trong mặt phẳng có vết cắt,
$$ W(J_\nu, J_{-\nu})(z) = - \frac{2 \sin \nu\pi}{\pi z} . $$ {#eq:bsfn-wronskian}
:::

::: proof
Khi $\nu$ là số nguyên, cả hai vế bằng 0, theo @eq:bsfn-minus-n. Giả sử $\nu$ không phải là số nguyên. Cả hai hàm là nghiệm của @eq:bsfn-equation, nên $z W = c$ là hằng số, và ta tính hằng số này từ giới hạn khi $z \to 0$ dọc theo $z > 0$. Theo @eq:bsfn-series và đạo hàm của nó,
$$ J_{\pm\nu}(z) = \frac{(z/2)^{\pm\nu}}{\Gamma(1 \pm \nu)} \big( 1 + O(z^2) \big) , \qquad z \, J_{\pm\nu}'(z) = \frac{\pm\nu \, (z/2)^{\pm\nu}}{\Gamma(1 \pm \nu)} \big( 1 + O(z^2) \big) . $$
Trong $z W = J_\nu \cdot z J_{-\nu}' - z J_\nu' \cdot J_{-\nu}$, các lũy thừa $(z/2)^\nu$ và $(z/2)^{-\nu}$ triệt tiêu nhau, và
$$ c = \frac{-\nu - \nu}{\Gamma(1 + \nu) \, \Gamma(1 - \nu)} = - \frac{2 \nu}{\Gamma(1 + \nu) \, \Gamma(1 - \nu)} . $$
Theo công thức phản xạ (@thm:gz-reflection), $\Gamma(1 + \nu) \Gamma(1 - \nu) = \nu \, \Gamma(\nu) \Gamma(1 - \nu) = \frac{\nu\pi}{\sin \nu\pi}$. Từ đó $c = -\frac{2 \sin \nu\pi}{\pi}$.
:::

Vậy $J_\nu$ và $J_{-\nu}$ cho mọi nghiệm nếu $\nu$ không phải là số nguyên. Khi $\nu$ là số nguyên, mỗi hàm là một bội của hàm kia, và ta còn thiếu một nghiệm. Một tổ hợp của hai hàm này với thừa số $1/\sin \nu\pi$ khắc phục được điều đó.

## Các hàm Bessel loại hai

::: definition def:bsfn-second (Hàm Bessel loại hai) {lean="none: Mathlib không có hàm Bessel loại hai"}
Cho $z$ thuộc mặt phẳng có vết cắt. Nếu $\nu$ không phải là số nguyên thì
$$ Y_\nu(z) = \frac{J_\nu(z) \cos \nu\pi - J_{-\nu}(z)}{\sin \nu\pi} . $$ {#eq:bsfn-second}
Với $n$ nguyên, ta đặt $Y_n(z) = \lim_{\nu \to n} Y_\nu(z)$. Hàm $Y_\nu$ là hàm Bessel loại hai cấp $\nu$.
:::

::: theorem thm:bsfn-second-solution (Nghiệm thứ hai) {lean="none: Mathlib không có hàm Bessel loại hai"}

1. Giới hạn trong @def:bsfn-second tồn tại, và với mỗi $z$ trong mặt phẳng có vết cắt, $\nu \mapsto Y_\nu(z)$ là hàm nguyên.
2. Với mỗi $\nu \in \mathbb{C}$, hàm $Y_\nu$ chỉnh hình trên mặt phẳng có vết cắt và là nghiệm của @eq:bsfn-equation, và
$$ W(J_\nu, Y_\nu)(z) = \frac{2}{\pi z} . $$ {#eq:bsfn-second-wronskian}
3. Với $\nu = 0$ và $z = x > 0$, hàm $Y_0$ là hàm của @eq:frob-y0.
:::

::: proof
*Phần 1.* Cố định $z$. Tử số của @eq:bsfn-second là hàm nguyên theo $\nu$. Tại $\nu = n$, tử số là $(-1)^n J_n(z) - J_{-n}(z) = 0$, theo @eq:bsfn-minus-n. Hàm $\sin \nu\pi$ có các không điểm đơn tại các số nguyên và không có không điểm nào khác. Vậy thương chỉ có các điểm kỳ dị bỏ được (@prop:cif-factor), và khi lấy các giới hạn làm giá trị, thương là hàm nguyên.

*Phần 2.* Giả sử $\nu$ không phải là số nguyên. Khi đó $Y_\nu$ là một tổ hợp của hai nghiệm, nên là một nghiệm. Theo @prop:bsfn-wronskian
$$ W(J_\nu, Y_\nu) = - \frac{W(J_\nu, J_{-\nu})}{\sin \nu\pi} = \frac{2}{\pi z} . $$
Bây giờ cho $\nu = n$ là số nguyên. Theo phần 1 và công thức tích phân Cauchy theo biến $\nu$ (@thm:cif-integral-formula), với $|\nu - n| < \frac12$
$$ Y_\nu(z) = \frac{1}{2\pi i} \oint_{|\mu - n| = 1/2} \frac{Y_\mu(z)}{\mu - \nu} \, d\mu . $$
Trên đường tròn này, $\sin \mu\pi$ không có không điểm, nên hàm dưới dấu tích phân liên tục theo $(\mu, \nu, z)$. Do đó $Y_\nu(z)$ liên tục theo $(\nu, z)$, kể cả tại $\nu = n$. Nếu $\nu_k \to n$ là một dãy gồm các số không nguyên thì $Y_{\nu_k} \to Y_n$ đều trên mỗi tập con compact của mặt phẳng có vết cắt. Theo @thm:cif-weierstrass, $Y_n$ chỉnh hình, và hai đạo hàm đầu tiên cũng hội tụ. Vậy phương trình @eq:bsfn-equation và công thức @eq:bsfn-second-wronskian vẫn đúng khi qua giới hạn.

*Phần 3.* Ta dùng quy tắc L'Hôpital theo biến $\nu$ tại $\nu = 0$. Tại đó, đạo hàm của tử số của @eq:bsfn-second là
$$ \partial_\nu J_\nu \big|_{\nu = 0} - \partial_\nu ( J_{-\nu} ) \big|_{\nu = 0} = 2 \, \partial_\nu J_\nu \big|_{\nu = 0} , $$
và đạo hàm của $\sin \nu\pi$ là $\pi$. Vậy $Y_0 = \frac2\pi \, \partial_\nu J_\nu |_{\nu = 0}$. Ta có thể lấy đạo hàm từng số hạng (@cor:cif-series). Với [[digamma-function|hàm digamma]] $\psi = \Gamma'/\Gamma$ và các giá trị $\psi(m + 1) = H_m - \gamma$ của nó (@sec:gmfn-digamma),
$$ \partial_\nu \, \frac{(z/2)^{\nu + 2m}}{\Gamma(\nu + m + 1)} \bigg|_{\nu = 0} = \frac{(z/2)^{2m}}{m!} \Big( \operatorname{Log} \frac z2 + \gamma - H_m \Big) . $$
Ta nhân với $(-1)^m/m!$ rồi lấy tổng:
$$ Y_0(z) = \frac2\pi \bigg[ \Big( \operatorname{Log} \frac z2 + \gamma \Big) J_0(z) - \sum_{m=1}^{\infty} \frac{(-1)^m H_m}{(m!)^2} \Big( \frac z2 \Big)^{2m} \bigg] . $$ {#eq:bsfn-y0}
Với $z = x > 0$, từng số hạng của công thức này trùng với số hạng của @eq:frob-y0.
:::

@fig:bsfn-first cho thấy các hàm đầu tiên của cả hai loại. Khi $x \to 0$, các hàm $Y_n$ tiến tới $-\infty$, và mặt trống không thể dùng chúng.

::: figure fig:bsfn-first {fig=n23-bsfn-first width=1}
Trái: $J_0$ (nét đậm) và $J_1$ với $0 \le x \le 15$. Phải: $Y_0$ (nét đậm) và $Y_1$ với $0 < x \le 15$, bị cắt tại $-1.2$. Tại 0, hàm $Y_0$ tiến tới $-\infty$ như $\frac2\pi \ln x$, và $Y_1$ như $-\frac{2}{\pi x}$.
:::

::: remark rem:bsfn-second (Các công thức cho $Y_\nu$)
1. Hàm $Y_\nu$ thỏa mãn @eq:bsfn-derivative và @eq:bsfn-three-term, với $Y$ thay cho $J$ ở mọi chỗ. Để chứng minh, ta lấy $\nu$ không nguyên. Khi đó $\sin (\nu \pm 1)\pi = -\sin \nu\pi$ và $\cos (\nu \pm 1)\pi = -\cos \nu\pi$. Định nghĩa cho
$$ Y_{\nu \pm 1} = \frac{J_{\nu \pm 1} \cos \nu\pi + J_{-\nu \mp 1}}{\sin \nu\pi} . $$
Bây giờ @eq:bsfn-three-term đối với $J_\nu$ và đối với $J_{-\nu}$ cho cả hai hệ thức đối với $Y_\nu$. Tổng và hiệu của hai hệ thức này cho @eq:bsfn-derivative. Khi $\nu$ là số nguyên, ta lấy giới hạn.
2. Với $\nu > 0$ ta có $Y_\nu(x) \sim -\frac{\Gamma(\nu)}{\pi} \big( \frac2x \big)^\nu$ khi $x \to 0+$. Nếu $\nu$ không phải là số nguyên, điều này đến từ số hạng $-J_{-\nu}/\sin \nu\pi$ của @eq:bsfn-second và công thức phản xạ. Với $\nu = 1$, điều này đến từ $Y_1 = -Y_0'$ và @eq:bsfn-y0. Với $\nu = n + 1$, điều này suy ra bằng quy nạp từ $Y_{n+1} = \frac{2n}{x} Y_n - Y_{n-1}$, vì khi $x \to 0+$, $Y_{n-1}$ nhỏ so với số hạng thứ nhất ở vế phải.
3. Với $\nu = \frac12$, côsin trong @eq:bsfn-second bằng 0, nên $Y_{1/2} = -J_{-1/2}$. Cùng với @prop:frob-bessel-half
$$ J_{1/2}(z) = \sqrt{\frac{2}{\pi z}} \, \sin z , \qquad Y_{1/2}(z) = - \sqrt{\frac{2}{\pi z}} \, \cos z . $$ {#eq:bsfn-half}
:::

::: example ex:bsfn-wronskian (Kiểm tra một bảng số)
Định thức Wronski là một phép thử tốt cho các giá trị đã tính. Theo @eq:bsfn-derivative với $\nu = 0$, ta có $J_0' = -J_1$ và $Y_0' = -Y_1$. Vậy @eq:bsfn-second-wronskian là
$$ J_1(x) \, Y_0(x) - J_0(x) \, Y_1(x) = \frac{2}{\pi x} . $$
Với $x = 1$, một bảng số có $J_0 = 0.765198$, $J_1 = 0.440051$, $Y_0 = 0.088257$ và $Y_1 = -0.781213$. Vế trái là $0.038838 + 0.597782 = 0.636620$, và $\frac2\pi = 0.636620$.
:::

::: check chk:bsfn-second-solution
1. Tìm $W(J_\nu, Y_\nu)$ với $\nu = \frac12$ từ @eq:bsfn-half, và so sánh với @eq:bsfn-second-wronskian.
2. Những nghiệm nào của phương trình Bessel cấp $\nu \ge 0$ bị chặn ở gần 0?
3. Chỉ ra rằng $J_\nu$ và $Y_\nu$ không có không điểm chung trong mặt phẳng có vết cắt.
:::
