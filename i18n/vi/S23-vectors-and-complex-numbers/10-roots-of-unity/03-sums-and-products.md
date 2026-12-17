---
title: Tổng và tích của các căn của đơn vị
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/03-sums-and-products.md
source_hash: "8fcd11be"
translator: agent
reviewed_by: ""
---

Hãy vẽ năm căn bậc năm của đơn vị thành các mũi tên xuất phát từ $0$, rồi cộng chúng như cộng vectơ, nối đuôi nhau. Đường đi kết thúc tại đúng điểm xuất phát (@fig:unity-sum-zero). Vậy tổng của năm số này bằng $0$. Điều tương tự đúng với mọi $n \ge 2$.

::: figure fig:unity-sum-zero {fig=s23-unity-sum-zero width=0.75}
(a) Các căn bậc năm của đơn vị vẽ thành các mũi tên từ $0$. (b) Cũng các mũi tên ấy, nối đuôi nhau. Mỗi mũi tên là ảnh của mũi tên đứng trước nó qua phép quay $72^\circ$, đường đi là một ngũ giác đều, và nó khép kín tại $0$.
:::

::: theorem thm:uni-sum-zero (Tổng các căn của đơn vị bằng 0)
Cho $n \ge 2$, và $\omega$ như trong @eq:uni-omega. Khi đó
$$ 1 + \omega + \omega^2 + \dots + \omega^{n - 1} = 0. $$ {#eq:uni-sum-zero}
:::

::: proof
Gọi $S$ là tổng này. Nhân nó với $\omega$:
$$ \omega S = \omega + \omega^2 + \dots + \omega^{n - 1} + \omega^n = \omega + \omega^2 + \dots + \omega^{n - 1} + 1 = S, $$
vì $\omega^n = 1$. Do đó $(\omega - 1)\,S = 0$. Góc của $\omega$ là $\frac{2\pi}{n}$, nằm hẳn giữa $0$ và $2\pi$ khi $n \ge 2$, nên $\omega \ne 1$. Tích của hai số phức chỉ bằng $0$ khi một trong hai số bằng $0$, vì $|uv| = |u|\,|v|$. Vậy $S = 0$.
:::

::: lean thm:uni-sum-zero
:::

Chứng minh này có một hình ảnh. Phép nhân với $\omega$ quay cả tập các căn thành chính nó, nên nó quay tổng $S$ thành chính nó. Một phép quay quanh $0$ với góc nằm hẳn giữa $0$ và $2\pi$ làm dịch chuyển mọi điểm trừ $0$. Vậy $S = 0$.

Phần thực và phần ảo của @eq:uni-sum-zero cho hai tổng của côsin và sin:
$$ \sum_{k = 0}^{n - 1} \cos\frac{2\pi k}{n} = 0, \qquad \sum_{k = 0}^{n - 1} \sin\frac{2\pi k}{n} = 0 \qquad (n \ge 2). $$
Với $n = 3$, tổng thứ nhất là $1 - \frac{1}{2} - \frac{1}{2} = 0$.

Cùng chứng minh đó cũng dùng được cho tổng các lũy thừa của $\omega$ với một bước nhảy cố định.

::: proposition prop:uni-power-sums (Tổng các lũy thừa)
Cho $n \ge 1$ và $m$ là một số nguyên. Khi đó
$$ 1 + \omega^m + \omega^{2m} + \dots + \omega^{(n - 1)m} = \begin{cases} n & \text{nếu } n \text{ chia hết } m, \\ 0 & \text{trong các trường hợp còn lại.} \end{cases} $$
:::

::: proof
Đặt $\zeta = \omega^m$. Nếu $n$ chia hết $m$ thì $\zeta = 1$ theo @prop:uni-powers, và mỗi số hạng trong $n$ số hạng đều bằng $1$. Trong trường hợp còn lại, $\zeta \ne 1$ và $\zeta^n = (\omega^n)^m = 1$. Như trong chứng minh của @thm:uni-sum-zero, tổng $S$ thỏa mãn $\zeta S = S$, nên $S = 0$.
:::

::: lean prop:uni-power-sums
:::

::: example ex:uni-cos72
Tính chính xác $\cos 72^\circ$.

Lấy $n = 5$, khi đó $\omega = \cos 72^\circ + i\sin 72^\circ$. Ghép mỗi căn với số liên hợp của nó, $\overline{\omega} = \omega^4$ và $\overline{\omega^2} = \omega^3$, và đặt
$$ a = \omega + \omega^4 = 2\cos 72^\circ, \qquad b = \omega^2 + \omega^3 = 2\cos 144^\circ. $$
Theo @thm:uni-sum-zero, $1 + a + b = 0$, nên $a + b = -1$. Nhân ra và dùng $\omega^5 = 1$:
$$ ab = \omega^3 + \omega^4 + \omega^6 + \omega^7 = \omega^3 + \omega^4 + \omega + \omega^2 = -1. $$
Vậy $a$ và $b$ là hai nghiệm của $t^2 + t - 1 = 0$, tức là $\frac{-1 \pm \sqrt{5}}{2}$. Vì $72^\circ < 90^\circ$ nên $a > 0$ (@fig:unity-cos72). Do đó $a = \frac{\sqrt{5} - 1}{2}$, và
$$ \cos 72^\circ = \frac{\sqrt{5} - 1}{4} \approx 0.309. $$ {#eq:uni-cos72}
:::

::: figure fig:unity-cos72 {fig=s23-unity-cos72 width=0.55}
Các tổng $a = \omega + \omega^4$ và $b = \omega^2 + \omega^3$ của các cặp căn bậc năm liên hợp của đơn vị nằm trên trục thực. Vì $a + b = -1$ và $ab = -1$, chúng là các nghiệm của $t^2 + t - 1 = 0$, nên $a \approx 0.618$ và $b \approx -1.618$.
:::

## Tích của các căn

::: proposition prop:uni-product (Tích các căn bậc n của đơn vị)
Cho $n \ge 1$. Tích của $n$ căn bậc $n$ khác nhau của đơn vị bằng $(-1)^{n - 1}$.
:::

::: proof
Theo @thm:uni-roots-of-unity, tích này là $\omega^0\,\omega^1 \cdots \omega^{n - 1} = \omega^{0 + 1 + \dots + (n - 1)} = \omega^{n(n - 1)/2}$. Nếu $n$ lẻ thì $\frac{n - 1}{2}$ là một số tự nhiên và $\omega^{n(n - 1)/2} = (\omega^n)^{(n - 1)/2} = 1 = (-1)^{n - 1}$. Nếu $n$ chẵn thì $\omega^{n/2} = \cos\pi + i\sin\pi = -1$, và $\omega^{n(n - 1)/2} = (\omega^{n/2})^{n - 1} = (-1)^{n - 1}$.
:::

::: lean prop:uni-product
:::

Với $n = 4$: $1 \cdot i \cdot (-1) \cdot (-i) = i^2 = -1 = (-1)^3$. Một chứng minh thứ hai ghép mỗi căn $z$ không thực với số liên hợp của nó: $z\,\overline{z} = |z|^2 = 1$. Phần còn lại là tích của các căn thực, bằng $1$ khi $n$ lẻ và bằng $1 \cdot (-1) = -1$ khi $n$ chẵn.

## Căn nguyên thủy của đơn vị

Các căn bậc bốn của đơn vị là $1, i, -1, -i$. Các lũy thừa của $i$ là $i, -1, -i, 1$: đủ cả bốn số. Các lũy thừa của $-1$ chỉ là $-1$ và $1$. Vậy có những căn của đơn vị mà các lũy thừa của nó cho tất cả các căn còn lại, và có những căn không như vậy.

::: definition def:uni-primitive (Căn nguyên thủy của đơn vị)
Cho $n \ge 1$. Một căn bậc $n$ của đơn vị $\zeta$ được gọi là **nguyên thủy** nếu $\zeta^m \ne 1$ với $m = 1, 2, \dots, n - 1$. Nói cách khác, $n$ là số mũ dương nhỏ nhất làm cho lũy thừa của $\zeta$ bằng $1$.
:::

::: lean def:uni-primitive
:::

Số $i$ là một căn nguyên thủy bậc bốn của đơn vị, còn $-1$ thì không, vì $(-1)^2 = 1$. Số $\omega$ trong @eq:uni-omega là một căn nguyên thủy bậc $n$ của đơn vị, vì các lũy thừa $\omega, \omega^2, \dots, \omega^{n - 1}$ của nó có các góc $\frac{2\pi}{n}, \dots, \frac{2\pi(n - 1)}{n}$, và không lũy thừa nào bằng $1$.

::: proposition prop:uni-primitive (Căn nguyên thủy)
Cho $n \ge 1$.

1. Nếu $\zeta$ là một căn nguyên thủy bậc $n$ của đơn vị thì $1, \zeta, \zeta^2, \dots, \zeta^{n - 1}$ là tất cả các căn bậc $n$ của đơn vị, mỗi căn xuất hiện đúng một lần.
2. Với $0 \le k \le n - 1$, căn $\omega^k$ là nguyên thủy khi và chỉ khi $k$ và $n$ không có ước chung nào lớn hơn $1$.
:::

::: proof
1. Mỗi lũy thừa $\zeta^j$ là một căn bậc $n$ của đơn vị, vì $(\zeta^j)^n = (\zeta^n)^j = 1$. Giả sử $\zeta^j = \zeta^l$ với $0 \le j < l \le n - 1$. Khi đó $\zeta^{l - j} = 1$ với $0 < l - j < n$, điều này không thể xảy ra với một căn nguyên thủy. Vậy $n$ lũy thừa này khác nhau. Chỉ có $n$ căn của đơn vị (@thm:uni-roots-of-unity), nên các lũy thừa này là tất cả các căn.

2. Theo @prop:uni-powers, $(\omega^k)^m = \omega^{km}$ bằng $1$ khi và chỉ khi $n$ chia hết $km$. Gọi $d$ là ước chung lớn nhất của $k$ và $n$. Nếu $d > 1$, lấy $m = \frac{n}{d}$. Khi đó $1 \le m < n$ và $km = \frac{k}{d}\,n$ là một bội của $n$, nên $\omega^k$ không nguyên thủy. Nếu $d = 1$ và $n$ chia hết $km$ thì $n$ chia hết $m$. Đây là một sự kiện của số học các số tự nhiên: nếu một số chia hết một tích và không có ước chung nào với một thừa số thì nó chia hết thừa số còn lại. Vậy số $m \ge 1$ nhỏ nhất thỏa mãn $(\omega^k)^m = 1$ là $m = n$, và $\omega^k$ là nguyên thủy. @fig:unity-primitive minh họa cả hai trường hợp với $n = 12$.
:::

::: lean prop:uni-primitive
:::

::: figure fig:unity-primitive {fig=s23-unity-primitive width=1.0}
Các căn bậc mười hai của đơn vị. (a) Các căn nguyên thủy là $\omega$, $\omega^5$, $\omega^7$ và $\omega^{11}$, vì $1$, $5$, $7$ và $11$ không có ước chung nào với $12$. (b) Các lũy thừa của $\omega^5$ đi qua cả mười hai điểm. (c) Các lũy thừa của $\omega^4$ chỉ đi qua ba điểm, vì $(\omega^4)^3 = 1$.
:::

Trong @fig:unity-primitive (c), $\omega^4$ là một căn bậc mười hai của đơn vị, nhưng nó cũng là một căn nguyên thủy bậc ba của đơn vị. Mỗi căn bậc $n$ của đơn vị là căn nguyên thủy bậc $d$ của đơn vị với đúng một số $d$, và $d$ chia hết $n$ (@exr:uni-order-divides).

::: check chk:uni-sums
1. Tính $1 + i + i^2 + \dots + i^{99}$.
2. Liệt kê các căn nguyên thủy bậc tám của đơn vị dưới dạng $a + bi$.
3. Tính tích của ba căn bậc ba của đơn vị theo hai cách.
:::
