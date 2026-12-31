---
title: Lũy thừa của một số phức
source: content/S23-vectors-and-complex-numbers/09-de-moivre/01-powers.md
source_hash: "65f879c3"
translator: agent
reviewed_by: ""
---

Với số phức $z$ và số nguyên dương $n$, lũy thừa $z^n$ là tích của $n$ thừa số $z$. Cũng như với số thực, $z^0 = 1$, và với $z \ne 0$, lũy thừa với số mũ âm $z^{-n}$ là $1/z^n$. Các quy tắc quen thuộc $z^m z^n = z^{m + n}$ và $(z^m)^n = z^{mn}$ đúng với mọi số nguyên $m$ và $n$, với cùng cách chứng minh như cho số thực.

## Công thức

@thm:polar-product nhân các môđun và cộng các acgumen. Một lũy thừa là phép nhân cùng một số nhiều lần.

::: theorem thm:moivre-formula (Công thức De Moivre)
Cho $z = r(\cos\theta + i\sin\theta)$ với $r > 0$. Với mọi số nguyên $n$,
$$ z^n = r^n(\cos n\theta + i\sin n\theta). $$ {#eq:moivre-power}
Nói riêng, $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.
:::

Công thức thứ hai, tức là trường hợp $r = 1$, được gọi là **công thức De Moivre**. Hướng chứng minh: quy nạp theo $n$ với $n \ge 0$, dùng @thm:polar-product ở bước quy nạp, rồi dùng quy tắc chia cho $n$ âm.

::: proof
Với $n = 0$, cả hai vế đều bằng $1$. Giả sử công thức đúng với một $n \ge 0$ nào đó. Theo @thm:polar-product,
$$ z^{n + 1} = z^n \cdot z = r^n(\cos n\theta + i\sin n\theta) \cdot r(\cos\theta + i\sin\theta) = r^{n + 1}\big(\cos(n + 1)\theta + i\sin(n + 1)\theta\big). $$
Vậy công thức đúng với mọi $n \ge 0$.

Bây giờ cho $n = -m$ với $m > 0$. Khi đó $z^m = r^m(\cos m\theta + i\sin m\theta)$, và theo @prop:polar-quotient,
$$ z^{-m} = \frac{1}{z^m} = r^{-m}\big(\cos(-m\theta) + i\sin(-m\theta)\big). $$
Đây chính là @eq:moivre-power với $n = -m$.
:::

::: lean thm:moivre-formula
:::

Vậy muốn nâng một số lên lũy thừa $n$, ta nâng môđun lên lũy thừa $n$ và nhân acgumen với $n$. Góc $n\theta$ là một acgumen của $z^n$, nhưng thường không phải là acgumen chính.

::: example ex:moivre-powers
Với $\sqrt{3} + i = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$,
$$ (\sqrt{3} + i)^6 = 2^6(\cos\pi + i\sin\pi) = -64. $$
Với $1 - i = \sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$ và $n = -4$, ta được $(\sqrt{2})^{-4}(\cos\pi + i\sin\pi) = -\frac{1}{4}$. Kiểm tra: $(1 - i)^2 = -2i$, nên $(1 - i)^4 = (-2i)^2 = -4$.
:::

## Lũy thừa trên đường tròn đơn vị

Khi $|z| = 1$, mọi lũy thừa của $z$ đều nằm trên đường tròn đơn vị, và mỗi lũy thừa quay thêm một bước.

::: example ex:moivre-unit-powers
Cho $w = \cos 40^\circ + i\sin 40^\circ$. Các lũy thừa $w$, $w^2$, $w^3$, ... của nó mỗi lần quay thêm $40^\circ$ (@fig:moivre-powers-unit). Vì $9 \cdot 40^\circ = 360^\circ$,
$$ w^9 = \cos 360^\circ + i\sin 360^\circ = 1. $$
Do đó $w^{10} = w$, $w^{11} = w^2$, và các lũy thừa lặp lại với chu kỳ $9$. Chín số $1, w, \dots, w^8$ là các đỉnh của một đa giác đều chín cạnh. Chương 10 nghiên cứu những số như vậy.
:::

::: figure fig:moivre-powers-unit {fig=s23-moivre-powers-unit width=0.5}
Các lũy thừa của $w = \cos 40^\circ + i\sin 40^\circ$. Mỗi lũy thừa quay thêm $40^\circ$, và $w^9 = 1$. Các điểm là các đỉnh của một đa giác đều chín cạnh.
:::

::: remark rem:moivre-spiral
Theo @eq:moivre-power, $|z^n| = |z|^n$. Nếu $|z| > 1$, các lũy thừa đi ra xa $0$. Nếu $|z| = 1$, chúng nằm yên trên đường tròn đơn vị. Nếu $|z| < 1$, chúng tiến dần về $0$. Khi $z$ không phải là số thực và $|z| \ne 1$, chúng đi vòng quanh $0$ theo một đường xoắn ốc (@fig:moivre-spiral).
:::

::: figure fig:moivre-spiral {fig=s23-moivre-spiral width=0.95}
Các lũy thừa $z^0, z^1, \dots, z^{12}$ với $\arg z = 30^\circ$ và ba giá trị của môđun. (a) $|z| = 1.1$: các lũy thừa xoắn ra ngoài. (b) $|z| = 1$: chúng nằm trên đường tròn đơn vị. (c) $|z| = 0.9$: chúng xoắn vào trong, tiến về $0$.
:::

## Chỉ với số mũ nguyên

::: pitfall pit:moivre-integer-only (Chỉ với số mũ nguyên)
@thm:moivre-formula chỉ dành cho số nguyên $n$. Nó không cho một giá trị duy nhất khi $n = 1/2$. Chẳng hạn, $1 = \cos 0 + i\sin 0$ và cũng có $1 = \cos 2\pi + i\sin 2\pi$. Chia đôi các góc, ta được $\cos 0 + i\sin 0 = 1$ và $\cos\pi + i\sin\pi = -1$. Bình phương của cả hai số đều bằng $1$. Hai góc $\theta$ và $\theta + 2\pi$ cho cùng một số, nhưng $\theta/2$ và $\theta/2 + \pi$ cho hai số khác nhau. Với $n$ nguyên thì điều này không xảy ra, vì $n\theta$ và $n\theta + 2\pi n$ cho cùng một số.
:::

Vậy một số có hai căn bậc hai, và có nhiều căn bậc cao hơn. Chương 10 tìm tất cả các căn đó.

::: check chk:moivre-powers
1. Tính $\left(\cos\frac{\pi}{12} + i\sin\frac{\pi}{12}\right)^6$.
2. Tính $(1 - i)^8$.
3. Tính $\left(2\left(\cos\frac{\pi}{5} + i\sin\frac{\pi}{5}\right)\right)^{-5}$.
4. $(-1 + i)^{10}$ có phải là số thực không?
:::
