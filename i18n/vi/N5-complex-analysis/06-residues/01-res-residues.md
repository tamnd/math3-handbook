---
title: Thặng dư
source: content/N5-complex-analysis/06-residues/01-res-residues.md
source_hash: "dd854699"
translator: agent
reviewed_by: ""
---

Cho $f$ chỉnh hình trên một đĩa thủng $0 < |z - a| < r$. Theo định lý Laurent (@thm:laur-laurent), hàm có một khai triển
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n , \qquad 0 < |z - a| < r , $$ {#eq:res-laurent}
hội tụ đều trên mỗi đường tròn $C(a, \rho)$ với $0 < \rho < r$. Lấy tích phân từng số hạng trên một đường tròn như vậy (@prop:cint-uniform-limit). Theo @prop:cint-circle-powers, mỗi số hạng với $n \ne -1$ cho $0$, và số hạng với $n = -1$ cho $2\pi i \, c_{-1}$. Vậy tích phân của $f$ trên đường tròn phụ thuộc vào một hệ số của chuỗi.

## Định nghĩa

::: definition def:res-residue (Thặng dư)
Cho $f$ chỉnh hình trên $0 < |z - a| < r$, sao cho $a$ là một điểm bất thường cô lập của $f$ hoặc là một điểm tại đó $f$ chỉnh hình. **Thặng dư** của $f$ tại $a$ là hệ số $c_{-1}$ của @eq:res-laurent. Ta viết nó là $\operatorname{Res}(f, a)$. Với mỗi $\rho$ thỏa mãn $0 < \rho < r$,
$$ \operatorname{Res}(f, a) = \frac{1}{2\pi i} \oint_{C(a, \rho)} f(z) \, dz . $$ {#eq:res-residue-integral}
:::

::: lean def:res-residue
:::

Thặng dư chỉ phụ thuộc vào các giá trị của $f$ gần $a$, và nó tuyến tính: $\operatorname{Res}(\alpha f + \beta g, a) = \alpha \operatorname{Res}(f, a) + \beta \operatorname{Res}(g, a)$. Nếu $f$ chỉnh hình tại $a$, hoặc có một điểm bất thường bỏ được tại đó, thì mọi hệ số với $n < 0$ bằng $0$, và thặng dư bằng $0$. Thặng dư của $\frac{1}{z - a}$ tại $a$ là $1$, và thặng dư của $\frac{1}{(z - a)^2}$ là $0$. Vậy một cực điểm cấp $2$ có thể có thặng dư $0$.

::: example ex:res-essential (Thặng dư tại một điểm bất thường cốt yếu)
Chuỗi của hàm mũ cho $e^{1/z} = \sum_{n \ge 0} \frac{1}{n!} z^{-n}$ với $z \ne 0$. Hệ số của $z^{-1}$ là $1$, nên $\operatorname{Res}(e^{1/z}, 0) = 1$. Tương tự, $z^2 e^{1/z}$ có hệ số $\frac{1}{3!}$ tại $z^{-1}$, đến từ số hạng $z^2 \cdot \frac{1}{3!} z^{-3}$, và thặng dư của nó tại $0$ là $\frac16$.
:::

Tại một điểm bất thường cốt yếu, chuỗi là phương pháp tổng quát duy nhất. Tại một cực điểm có những quy tắc không cần đến chuỗi đầy đủ.

## Cực điểm đơn

::: proposition prop:res-simple-pole (Thặng dư tại cực điểm đơn)
1. Nếu $f$ có một cực điểm cấp $1$ tại $a$, thì $\operatorname{Res}(f, a) = \lim_{z \to a} (z - a) f(z)$.
2. Cho $g$ và $h$ chỉnh hình gần $a$, với $h(a) = 0$ và $h'(a) \ne 0$. Khi đó
$$ \operatorname{Res}\Big( \frac{g}{h}, a \Big) = \frac{g(a)}{h'(a)} . $$ {#eq:res-simple-pole}
:::

::: proof
Phần 1. Chuỗi @eq:res-laurent là $f(z) = \frac{c_{-1}}{z - a} + \sum_{n \ge 0} c_n (z - a)^n$, nên $(z - a) f(z) = c_{-1} + \sum_{n \ge 0} c_n (z - a)^{n+1}$. Chuỗi lũy thừa ở vế phải liên tục tại $a$, và giá trị của nó tại đó là $c_{-1}$.

Phần 2. Chuỗi Taylor của $h$ tại $a$ bắt đầu bằng $h'(a)(z - a)$, nên $h(z) = (z - a) h_1(z)$ với $h_1$ chỉnh hình gần $a$ và $h_1(a) = h'(a) \ne 0$. Khi đó $(z - a) \frac{g(z)}{h(z)} = \frac{g(z)}{h_1(z)} \to \frac{g(a)}{h'(a)}$. Nếu $g(a) \ne 0$, cực điểm là đơn và áp dụng được phần 1. Nếu $g(a) = 0$, điểm bất thường là bỏ được, và cả hai vế bằng $0$.
:::

::: lean prop:res-simple-pole
:::

::: example ex:res-quartic (Các cực điểm của $1/(1 + z^4)$)
Các không điểm của $1 + z^4$ là bốn số $a_k = e^{i\pi(2k+1)/4}$, $k = 0, 1, 2, 3$. Đạo hàm $4z^3$ khác $0$ tại đó, và @eq:res-simple-pole cho
$$ \operatorname{Res}\Big( \frac{1}{1 + z^4}, a_k \Big) = \frac{1}{4 a_k^3} = \frac{a_k}{4 a_k^4} = -\frac{a_k}{4} , $$
vì $a_k^4 = -1$. Tại $a_0 = e^{i\pi/4} = \frac{1 + i}{\sqrt2}$ thặng dư là $-\frac{1 + i}{4\sqrt2}$.
:::

::: example ex:res-cot (Các thặng dư của $\pi \cot \pi z$)
Đặt $g(z) = \pi \cos \pi z$ và $h(z) = \sin \pi z$. Các không điểm của $h$ là các số nguyên $n$ (@prop:cps-trig-zeros), và $h'(n) = \pi \cos \pi n = \pm \pi \ne 0$. Vậy $\pi \cot \pi z = g/h$ có một cực điểm đơn tại mỗi số nguyên, với thặng dư $\frac{\pi \cos \pi n}{\pi \cos \pi n} = 1$. Tương tự, $\frac{\pi}{\sin \pi z}$ có thặng dư $\frac{\pi}{\pi \cos \pi n} = (-1)^n$ tại $n$. @sec:res-sums dùng cả hai hàm.
:::

## Cực điểm cấp cao hơn

::: proposition prop:res-higher-pole (Thặng dư tại cực điểm cấp $m$) {lean="none: needs the iterated derivatives of a removable extension and the limit of these derivatives; the proof is long"}
Nếu $f$ có một cực điểm cấp $m$ tại $a$, thì
$$ \operatorname{Res}(f, a) = \frac{1}{(m - 1)!} \lim_{z \to a} \frac{d^{m-1}}{dz^{m-1}} \big( (z - a)^m f(z) \big) . $$ {#eq:res-higher-pole}
:::

::: proof
Chuỗi @eq:res-laurent bắt đầu bằng số hạng $n = -m$. Vậy $g(z) = (z - a)^m f(z) = \sum_{n \ge -m} c_n (z - a)^{n+m}$ là một chuỗi lũy thừa gần $a$. Hệ số $c_{-1}$ là hệ số của $(z - a)^{m-1}$ trong chuỗi này, bằng $g^{(m-1)}(a)/(m - 1)!$ theo công thức cho các hệ số Taylor của Chương 4. Đạo hàm $g^{(m-1)}$ liên tục tại $a$, nên giá trị của nó tại đó là giới hạn.
:::

Với $f(z) = \frac{1}{(z^2 + 1)^2}$, điểm $i$ là một cực điểm cấp $2$. Ở đây $g(z) = (z - i)^2 f(z) = (z + i)^{-2}$ và $g'(z) = -2(z + i)^{-3}$. Vậy $\operatorname{Res}(f, i) = -2 (2i)^{-3} = \frac{-2}{-8i} = -\frac{i}{4}$.

Công thức cần $m - 1$ đạo hàm, và một chuỗi ngắn thường nhanh hơn. Ta cần chuỗi của $\cot$ gần $0$. Với $\sin w = w (1 - \frac{w^2}{6} + \frac{w^4}{120} - \dots)$ và $\cos w = 1 - \frac{w^2}{2} + \frac{w^4}{24} - \dots$, phép chia các chuỗi cho
$$ \pi \cot \pi z = \frac{1}{z} - \frac{\pi^2}{3} z - \frac{\pi^4}{45} z^3 - \dots , \qquad 0 < |z| < 1 . $$ {#eq:res-cot-series}
Chương 5 viết mọi hệ số bằng các số Bernoulli (@prop:laur-bernoulli). Từ @eq:res-cot-series, hàm $\frac{\pi \cot \pi z}{z^2}$ có một cực điểm cấp $3$ tại $0$, và thặng dư của nó là hệ số của $z$ trong $\pi \cot \pi z$, tức là $-\frac{\pi^2}{3}$. Công thức @eq:res-higher-pole sẽ cần hai đạo hàm của $\pi z \cot \pi z$.

## Thặng dư tại vô cùng

Một hàm chỉnh hình trên $|z| > R$ có một chuỗi Laurent $f(z) = \sum_{n \in \mathbb{Z}} c_n z^n$ ở đó, và tích phân của nó trên một đường tròn $C(0, \rho)$ với $\rho > R$ là $2\pi i \, c_{-1}$, như trên. Đường tròn chạy ngược chiều kim đồng hồ quanh $0$, và vì vậy nó chạy theo chiều kim đồng hồ quanh điểm $\infty$ của mặt phẳng mở rộng. Điều này giải thích dấu trong định nghĩa tiếp theo.

::: definition def:res-residue-infinity (Thặng dư tại vô cùng)
Cho $f$ chỉnh hình trên $|z| > R$. Thặng dư của $f$ tại $\infty$ là
$$ \operatorname{Res}(f, \infty) = -\frac{1}{2\pi i} \oint_{C(0, \rho)} f(z) \, dz = -c_{-1} , \qquad \rho > R . $$ {#eq:res-residue-infinity}
:::

::: lean def:res-residue-infinity
:::

Phép thế $z = 1/w$ biến $C(0, \rho)$ thành $C(0, 1/\rho)$ chạy theo chiều kim đồng hồ, và $dz = -dw/w^2$. Do đó $\operatorname{Res}(f, \infty) = -\operatorname{Res}\big( f(1/w)/w^2, 0 \big)$. Chẳng hạn $\operatorname{Res}(\frac1z, \infty) = -1$, mặc dù $\frac1z$ chỉnh hình tại $\infty$ theo nghĩa của Chương 5 (@def:laur-infinity). Một hàm hữu tỉ $P/Q$ với $\deg Q \ge \deg P + 2$ thỏa mãn $|f(z)| \le K/|z|^2$ với $|z|$ lớn, nên $c_{-1} = 0$ và thặng dư của nó tại $\infty$ bằng $0$.

::: check chk:res-residues
1. Tìm các thặng dư của $\frac{z}{z^2 - 1}$ tại $1$ và tại $-1$.
2. Tìm thặng dư của $\frac{e^z}{z^2}$ tại $0$.
3. Tìm thặng dư của $z^3 e^{1/z}$ tại $0$ và thặng dư của $\frac{z^2 + 1}{z^3}$ tại $\infty$.
:::
