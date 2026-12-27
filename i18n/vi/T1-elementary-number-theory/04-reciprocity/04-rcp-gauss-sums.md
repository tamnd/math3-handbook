---
title: Tổng Gauss
source: content/T1-elementary-number-theory/04-reciprocity/04-rcp-gauss-sums.md
source_hash: "21fb616c"
translator: agent
reviewed_by: ""
---

Chứng minh thứ hai của luật cần một đối tượng mới. Cho $p$ là một số nguyên tố lẻ và $\zeta = e^{2\pi i/p} = \cos(2\pi/p) + i \sin(2\pi/p)$. Khi đó $\zeta^p = 1$, nên $\zeta^a$ chỉ phụ thuộc vào $a$ modulo $p$, và $1, \zeta, \dots, \zeta^{p-1}$ là các đỉnh của một đa giác đều $p$ cạnh trên đường tròn đơn vị. Với một số nguyên $m$ thỏa $p \nmid m$, tổng của cấp số nhân cho
$$
\sum_{a=0}^{p-1} \zeta^{am} = \frac{\zeta^{pm} - 1}{\zeta^m - 1} = 0.
$$

::: definition def:rcp-gauss-sum
Cho $p$ là một số nguyên tố lẻ. **Tổng Gauss** modulo $p$ là số phức
$$
g = \sum_{a=1}^{p-1} \left(\frac{a}{p}\right) \zeta^a.
$$
Nó là giá trị $g = G(\zeta)$ của đa thức $G(x) = \sum_{a=1}^{p-1} \left(\frac{a}{p}\right) x^a$, có các hệ số là $\pm 1$.
:::

::: lean def:rcp-gauss-sum
:::

Vậy $g$ cộng các đỉnh $\zeta^a$ ứng với các thặng dư $a$ và trừ các đỉnh ứng với các phi thặng dư.

::: example ex:rcp-gauss-five
Với $p = 5$, các thặng dư là 1 và 4, nên $g = \zeta - \zeta^2 - \zeta^3 + \zeta^4$. Vì $\zeta^4 = \overline{\zeta}$ và $\zeta^3 = \overline{\zeta^2}$, tổng này là $2 \cos 72^\circ - 2 \cos 144^\circ$. Với $\cos 72^\circ = (\sqrt 5 - 1)/4$ và $\cos 144^\circ = -(\sqrt 5 + 1)/4$,
$$
g = \frac{\sqrt 5 - 1}{2} + \frac{\sqrt 5 + 1}{2} = \sqrt 5.
$$
@fig:rcp-gauss-sum-five vẽ bốn số hạng dưới dạng vectơ.
:::

::: figure fig:rcp-gauss-sum-five {fig=t1-rcp-gauss-sum-five width=0.5}
Tổng Gauss với $p = 5$. Các số hạng $\zeta$ và $\zeta^4$ (màu xanh) là các đỉnh của ngũ giác đều, còn $-\zeta^2$, $-\zeta^3$ (màu cam) là các đỉnh được quay $180^\circ$. Nối đầu với đuôi, bốn vectơ kết thúc tại $\sqrt 5 \approx 2.236$ trên trục thực.
:::

Với $p = 13$, các thặng dư 1, 3, 4, 9, 10, 12 đi theo từng cặp $a$, $13 - a$, vì $-1$ là một thặng dư. Vậy
$$
g = 2\bigl(\cos\tfrac{2\pi}{13} + \cos\tfrac{6\pi}{13} + \cos\tfrac{8\pi}{13}\bigr) - 2\bigl(\cos\tfrac{4\pi}{13} + \cos\tfrac{10\pi}{13} + \cos\tfrac{12\pi}{13}\bigr) \approx 3.6056,
$$
và $\sqrt{13} \approx 3.6056$. @fig:rcp-gauss-sum cho thấy mười hai số hạng. Trong cả hai ví dụ, $g^2 = p$. Với $p = 3$, $g = \zeta - \zeta^2 = i\sqrt 3$, và $g^2 = -3$. Quy tắc tổng quát là kết quả chính của mục này.

::: figure fig:rcp-gauss-sum {fig=t1-rcp-gauss-sum width=0.6}
Mười hai số hạng $\left(\frac{a}{13}\right) \zeta^a$ của tổng Gauss modulo 13, nối đầu với đuôi. Các số hạng ứng với $a$ và $13 - a$ là ảnh gương của nhau, nên đường đi đối xứng qua đường thẳng đứng đi qua trung điểm của nó. Nó kết thúc tại $\sqrt{13}$.
:::

## Phép thế

Đồng dư của đa thức modulo $x^p - 1$ ghi lại quy tắc $\zeta^p = 1$. Hai đa thức $A$ và $B$ có hệ số nguyên được gọi là đồng dư modulo $x^p - 1$ nếu $A - B = (x^p - 1) U$ với một đa thức $U$ có hệ số nguyên. Vì $x^p - 1$ chia hết $x^m - x^{m-p}$ với $m \geq p$, mọi lũy thừa $x^m$ đều đồng dư với $x^r$, trong đó $r$ là số dư của $m$ modulo $p$. Thế $x = \zeta$ vào một đồng dư như vậy cho ta một đẳng thức, vì $\zeta^p - 1 = 0$.

::: proposition prop:rcp-shift (Tổng Gauss với một thừa số)
Cho $p \nmid b$. Khi đó $G(x^b) \equiv \left(\frac{b}{p}\right) G(x)$ modulo $x^p - 1$. Do đó
$$
\sum_{a=1}^{p-1} \left(\frac{a}{p}\right) \zeta^{ab} = \left(\frac{b}{p}\right) g.
$$
:::

::: proof
$G(x^b) = \sum_a \left(\frac{a}{p}\right) x^{ab}$, và $x^{ab} \equiv x^{c}$ với $c \equiv ab \pmod p$, $0 < c < p$. Khi $a$ chạy qua $1, \dots, p - 1$, $c$ cũng vậy, vì $b$ là phần tử khả nghịch. Theo @prop:qres-multiplicative, $\left(\frac{c}{p}\right) = \left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$, nên $\left(\frac{a}{p}\right) = \left(\frac{b}{p}\right)\left(\frac{c}{p}\right)$. Do đó $G(x^b) \equiv \left(\frac{b}{p}\right) \sum_c \left(\frac{c}{p}\right) x^c$. Với khẳng định thứ hai, đặt $x = \zeta$.
:::

## Bình phương của một tổng Gauss

Đặt $\Phi_p(x) = 1 + x + x^2 + \dots + x^{p-1}$. Khi đó $(x - 1) \Phi_p(x) = x^p - 1$, và $\Phi_p(\zeta) = 0$, theo tổng ở trên với $m = 1$.

::: theorem thm:rcp-gauss-sum-square (Bình phương của một tổng Gauss)
Cho $p$ là một số nguyên tố lẻ. Khi đó
$$
G(x)^2 \equiv \left(\frac{-1}{p}\right) \bigl(p - \Phi_p(x)\bigr) \pmod{x^p - 1}, \qquad g^2 = \left(\frac{-1}{p}\right) p.
$$
:::

::: proof
Viết $\varepsilon = \left(\frac{-1}{p}\right)$. Khai triển $G(x)^2 = \sum_{a, b} \left(\frac{ab}{p}\right) x^{a+b}$ và rút gọn các số mũ modulo $p$. Hệ số của $x^m$, với $0 \leq m < p$, trở thành $c_m = \sum_{a} \left(\frac{a(m - a)}{p}\right)$, một tổng trên mọi $a$ modulo $p$, vì các số hạng với $a \equiv 0$ hoặc $a \equiv m$ bằng 0.

Với $m = 0$: $\left(\frac{-a^2}{p}\right) = \varepsilon$ với mỗi một trong $p - 1$ phần tử khả nghịch $a$, nên $c_0 = \varepsilon (p - 1)$.

Với $m \not\equiv 0$: đặt $a = mt$. Khi $a$ chạy qua các lớp modulo $p$, $t$ cũng vậy, và $a(m - a) = m^2 t(1 - t)$. Vậy
$$
c_m = \sum_t \left(\frac{t(1 - t)}{p}\right) = \varepsilon \sum_t \left(\frac{t^2 - t}{p}\right) = \varepsilon \sum_t \left(\frac{4t^2 - 4t}{p}\right) = \varepsilon \sum_t \left(\frac{(2t - 1)^2 - 1}{p}\right).
$$
Khi $t$ chạy qua các lớp, $2t - 1$ cũng vậy, nên @prop:qres-quadratic-sum với $a = -1$ cho $c_m = -\varepsilon$. Do đó
$$
G(x)^2 \equiv \varepsilon (p - 1) - \varepsilon (x + x^2 + \dots + x^{p-1}) = \varepsilon \bigl(p - \Phi_p(x)\bigr).
$$
Đặt $x = \zeta$ và dùng $\Phi_p(\zeta) = 0$ để được $g^2 = \varepsilon p$.
:::

Vậy $g = \pm\sqrt p$ với $p \equiv 1 \pmod 4$ và $g = \pm i \sqrt p$ với $p \equiv 3 \pmod 4$. Gauss biết điều này năm 1801, nhưng dấu đã tốn của ông thêm bốn năm. Năm 1805, ông chứng minh rằng dấu luôn là $+$, và công bố chứng minh năm 1811. Các ví dụ $p = 3, 5, 13$ ở trên đều khớp. Căn bậc hai $\sqrt{\pm p}$ giờ được viết thành một tổng các căn của đơn vị, và đây là sự kiện mà mục sau biến thành một chứng minh của luật.

::: check chk:rcp-gauss-sums
1. Hãy viết tổng Gauss modulo 7 dưới dạng tổng các lũy thừa của $\zeta$, và cho biết $g^2$ bằng bao nhiêu.
2. Với $p = 5$ và $b = 2$, hãy kiểm tra @prop:rcp-shift: viết ra $\sum_a \left(\frac{a}{5}\right) \zeta^{2a}$.
3. Hãy tìm hệ số $c_m$ của chứng minh với $p = 5$ và $m = 1$ bằng cách liệt kê các số hạng.
:::
