---
title: Góc bội
source: content/S23-vectors-and-complex-numbers/09-de-moivre/02-multiple-angles.md
source_hash: "1adce967"
translator: agent
reviewed_by: ""
---

Công thức De Moivre cho cùng một số theo hai cách. Đặt $c = \cos\theta$ và $s = \sin\theta$. Khi đó
$$ \cos n\theta + i\sin n\theta = (c + is)^n. $$
Vế trái ở dạng đại số. Ta khai triển vế phải bằng công thức nhị thức Newton rồi so sánh phần thực với phần thực, phần ảo với phần ảo. Cách này cho các công thức tính $\cos n\theta$ và $\sin n\theta$ theo $c$ và $s$.

## Côsin và sin của $3\theta$

::: proposition prop:moivre-triple (Góc nhân ba)
Với mọi số thực $\theta$,
$$ \cos 3\theta = 4\cos^3\theta - 3\cos\theta, $$ {#eq:moivre-cos3}
$$ \sin 3\theta = 3\sin\theta - 4\sin^3\theta. $$ {#eq:moivre-sin3}
:::

::: proof
Theo @thm:moivre-formula và công thức nhị thức Newton, với $i^2 = -1$ và $i^3 = -i$,
$$ \cos 3\theta + i\sin 3\theta = (c + is)^3 = c^3 + 3c^2(is) + 3c(is)^2 + (is)^3 = (c^3 - 3cs^2) + i(3c^2 s - s^3). $$
Hai số phức bằng nhau khi phần thực của chúng bằng nhau và phần ảo của chúng bằng nhau. Vậy $\cos 3\theta = c^3 - 3cs^2$ và $\sin 3\theta = 3c^2 s - s^3$. Thay $s^2 = 1 - c^2$, đẳng thức thứ nhất cho $c^3 - 3c(1 - c^2) = 4c^3 - 3c$. Thay $c^2 = 1 - s^2$, đẳng thức thứ hai cho $3(1 - s^2)s - s^3 = 3s - 4s^3$.
:::

::: lean prop:moivre-triple
:::

Cách làm này dùng được với mọi $n$. Khai triển của $(c + is)^n$ có $n + 1$ số hạng, và các số hạng chứa lũy thừa bậc chẵn của $i$ là số thực.

::: example ex:moivre-cos4
Với $n = 4$,
$$ (c + is)^4 = c^4 + 4ic^3 s - 6c^2 s^2 - 4ics^3 + s^4. $$
Phần thực là $\cos 4\theta = c^4 - 6c^2 s^2 + s^4$. Thay $s^2 = 1 - c^2$, biểu thức này bằng
$$ c^4 - 6c^2(1 - c^2) + (1 - c^2)^2 = 8c^4 - 8c^2 + 1. $$
Kiểm tra tại $\theta = 0$: cả hai vế đều bằng $1$. Kiểm tra tại $\theta = \pi/4$: $\cos\pi = -1$ và $8 \cdot \frac{1}{4} - 8 \cdot \frac{1}{2} + 1 = -1$.
:::

## Một phương trình bậc ba

@eq:moivre-cos3 biến một câu hỏi về góc thành một phương trình bậc ba.

::: example ex:moivre-cos20
Đặt $x = \cos 20^\circ$. Vì $\cos 60^\circ = \frac{1}{2}$, @eq:moivre-cos3 với $\theta = 20^\circ$ cho $4x^3 - 3x = \frac{1}{2}$, nên
$$ 8x^3 - 6x - 1 = 0. $$
Các góc $100^\circ$ và $140^\circ$ cũng thỏa mãn $\cos 3\theta = \frac{1}{2}$, vì $300^\circ$ và $420^\circ$ chỉ cùng hướng với $-60^\circ$ và $60^\circ$. Vậy ba nghiệm của phương trình bậc ba này là $\cos 20^\circ$, $\cos 100^\circ$ và $\cos 140^\circ$ (@fig:moivre-triple-angle). Đó là ba số thực khác nhau.
:::

::: figure fig:moivre-triple-angle {fig=s23-moivre-triple-angle width=0.7}
Đường cong $y = 4x^3 - 3x$ và đường thẳng $y = \frac{1}{2}$. Chúng cắt nhau tại $x = \cos 20^\circ$, $\cos 100^\circ$ và $\cos 140^\circ$, ba nghiệm thực của $8x^3 - 6x - 1 = 0$.
:::

Phương trình bậc ba này có ba nghiệm thực. Chương 6 đã kể rằng công thức nghiệm của phương trình bậc ba chỉ cho những nghiệm thực như thế sau một đường vòng qua số phức. Ở đây ta tìm các nghiệm bằng côsin.

## Lũy thừa của côsin

Ta cũng có thể đi theo chiều ngược lại, và viết $\cos^n\theta$ qua côsin của $n\theta$, $(n - 2)\theta$, và cứ thế. Những công thức như vậy giúp tính tích phân của $\cos^n\theta$ trong giải tích. Công cụ là mệnh đề sau.

::: proposition prop:moivre-z-plus-inverse (Tổng với nghịch đảo)
Cho $z = \cos\theta + i\sin\theta$. Với mọi số nguyên $n$,
$$ z^n + \frac{1}{z^n} = 2\cos n\theta \quad\text{và}\quad z^n - \frac{1}{z^n} = 2i\sin n\theta. $$ {#eq:moivre-z-plus-inverse}
:::

::: proof
Theo @thm:moivre-formula, $z^n = \cos n\theta + i\sin n\theta$ và $z^{-n} = \cos(-n\theta) + i\sin(-n\theta) = \cos n\theta - i\sin n\theta$. Cộng và trừ hai đẳng thức này.
:::

::: lean prop:moivre-z-plus-inverse
:::

Vậy $z^n$ và $z^{-n}$ đối xứng nhau qua trục thực, và tổng của chúng là số thực (@fig:moivre-z-plus-inverse).

::: figure fig:moivre-z-plus-inverse {fig=s23-moivre-z-plus-inverse width=0.55}
Với $|z| = 1$, hai điểm $z$ và $1/z = \bar z$ đối xứng nhau qua trục thực. Tổng của chúng là đỉnh thứ tư của một hình thoi, tức là số thực $2\cos\theta$.
:::

::: example ex:moivre-cos-cubed
Cho $z = \cos\theta + i\sin\theta$, khi đó $2\cos\theta = z + z^{-1}$. Theo công thức nhị thức Newton,
$$ (z + z^{-1})^3 = z^3 + 3z + 3z^{-1} + z^{-3} = (z^3 + z^{-3}) + 3(z + z^{-1}). $$
Theo @eq:moivre-z-plus-inverse, đẳng thức này nói rằng $8\cos^3\theta = 2\cos 3\theta + 6\cos\theta$, nên
$$ \cos^3\theta = \tfrac{1}{4}(\cos 3\theta + 3\cos\theta). $$
Tương tự, $(z + z^{-1})^4 = (z^4 + z^{-4}) + 4(z^2 + z^{-2}) + 6$ cho
$$ \cos^4\theta = \tfrac{1}{8}(\cos 4\theta + 4\cos 2\theta + 3). $$
:::

::: check chk:moivre-multiple
1. Nếu $\cos\theta = \frac{1}{3}$ thì $\cos 3\theta$ bằng bao nhiêu?
2. Dùng @eq:moivre-sin3 để tính $\sin 3\theta$ với $\theta = \pi/6$, rồi so sánh với $\sin(\pi/2)$.
3. Khai triển $(z - z^{-1})^3$ để chứng minh $\sin^3\theta = \frac{1}{4}(3\sin\theta - \sin 3\theta)$.
:::
