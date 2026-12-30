---
title: Căn bậc n của một số bất kỳ
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/02-nth-roots.md
source_hash: "3368a687"
translator: agent
reviewed_by: ""
---

Những số $z$ nào thỏa mãn $z^3 = 8i$? Trên tập số thực, câu hỏi này vô nghĩa, vì $8i$ không phải là số thực. Trên tập số phức, câu hỏi có ba đáp số, và dạng lượng giác tìm ra chúng theo cùng cách như ở Mục 1.

::: definition def:uni-nth-root (Căn bậc n)
Cho $w$ là một số phức và $n \ge 1$ là một số tự nhiên. Số phức $z$ thỏa mãn $z^n = w$ được gọi là một **căn bậc n** của $w$. Với $n = 2$ và $n = 3$, ta còn nói căn bậc hai và căn bậc ba.
:::

::: lean def:uni-nth-root
:::

Với một số thực dương $\rho$, ta viết $\rho^{1/n}$ cho căn bậc $n$ thực dương của nó, như ở các tập trước. Chẳng hạn $8^{1/3} = 2$ và $16^{1/4} = 2$.

::: theorem thm:uni-nth-roots (Các căn bậc n của một số phức)
Cho $w \ne 0$ có dạng lượng giác $w = \rho(\cos\varphi + i\sin\varphi)$, và cho $n \ge 1$. Khi đó $w$ có đúng $n$ căn bậc $n$ khác nhau,
$$ z_k = \rho^{1/n}\left(\cos\frac{\varphi + 2\pi k}{n} + i\sin\frac{\varphi + 2\pi k}{n}\right), \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-nth-roots}
Chúng là $z_k = z_0\,\omega^k$. Với $n \ge 3$, chúng là các đỉnh của một đa giác đều tâm $0$ nằm trên đường tròn bán kính $\rho^{1/n}$.
:::

::: proof
Theo công thức De Moivre, $z_0^n = \rho\,(\cos\varphi + i\sin\varphi) = w$. Vậy $z_0$ là một căn bậc $n$ của $w$, và $z_0 \ne 0$. Với mọi số phức $z$,
$$ z^n = w \iff z^n = z_0^n \iff \left(\frac{z}{z_0}\right)^n = 1. $$
Theo @thm:uni-roots-of-unity, đẳng thức cuối cùng đúng khi và chỉ khi $\frac{z}{z_0} = \omega^k$ với một $k$ trong các số $0, 1, \dots, n - 1$. Vậy các căn bậc $n$ của $w$ là $n$ số khác nhau $z_0\,\omega^k$.

Để nhân hai số ở dạng lượng giác, ta nhân các môđun và cộng các góc (Chương 8). Do đó $z_0\,\omega^k$ có môđun $\rho^{1/n}$ và góc $\frac{\varphi}{n} + \frac{2\pi k}{n}$, và đó chính là số $z_k$ trong @eq:uni-nth-roots. Phép nhân với $z_0$ quay mặt phẳng quanh $0$ và co giãn nó. Phép nhân này biến đa giác đều của các căn của đơn vị thành một đa giác đều có cùng hình dạng.
:::

::: lean thm:uni-nth-roots
:::

Số $0$ chỉ có một căn bậc $n$, đó là chính $0$, vì $z^n = 0$ kéo theo $|z|^n = 0$. Vậy @thm:uni-nth-roots cùng nhận xét này bao quát mọi số phức.

Định lý cho một cách làm ngắn gọn: tìm một căn bậc $n$ là $z_0$, rồi nhân nó với các căn bậc $n$ của đơn vị để được các căn còn lại (@fig:unity-copy).

::: figure fig:unity-copy {fig=s23-unity-copy width=0.9}
(a) Các căn bậc bốn của đơn vị. (b) Các căn bậc bốn của $-16$ là chính hình vuông đó nhân với $z_0 = \sqrt{2} + \sqrt{2}\,i$: hình vuông được quay một góc $\frac{\pi}{4}$ và giãn với hệ số $2$.
:::

::: example ex:uni-cube-roots-8i
Tìm mọi căn bậc ba của $8i$.

Số $8i$ có môđun $8$ và acgumen $\frac{\pi}{2}$. Theo @eq:uni-nth-roots, các căn bậc ba có môđun $8^{1/3} = 2$ và các góc $\frac{\pi/2 + 2\pi k}{3}$, tức là $\frac{\pi}{6}$, $\frac{5\pi}{6}$ và $\frac{3\pi}{2}$. Vậy
$$ z_0 = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) = \sqrt{3} + i, \quad z_1 = -\sqrt{3} + i, \quad z_2 = -2i. $$
Kiểm tra căn cuối cùng: $(-2i)^3 = -8\,i^3 = -8 \cdot (-i) = 8i$. Ba căn này là các đỉnh của một tam giác đều nội tiếp đường tròn bán kính $2$ (@fig:unity-cube-roots-8i).
:::

::: figure fig:unity-cube-roots-8i {fig=s23-unity-cube-roots-8i width=0.55}
Các căn bậc ba của $8i$. Căn thứ nhất có góc $\frac{\pi}{6}$, bằng một phần ba góc $\frac{\pi}{2}$ của $8i$, và các căn còn lại cách nhau những bước $\frac{2\pi}{3}$.
:::

::: example ex:uni-fourth-roots
Giải phương trình $z^4 = -16$.

Số $-16$ có môđun $16$ và acgumen $\pi$. Một căn bậc bốn là $z_0 = 2\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right) = \sqrt{2} + \sqrt{2}\,i$. Các căn bậc bốn của đơn vị là $1, i, -1, -i$. Vậy bốn nghiệm là
$$ \sqrt{2} + \sqrt{2}\,i, \quad -\sqrt{2} + \sqrt{2}\,i, \quad -\sqrt{2} - \sqrt{2}\,i, \quad \sqrt{2} - \sqrt{2}\,i. $$
:::

## Căn bậc hai dưới dạng a + bi

Với căn bậc hai, có một cách thứ hai không dùng góc. Cách này cho đáp số chính xác khi góc của $w$ không phải là một góc quen thuộc.

::: example ex:uni-square-root
Tìm các căn bậc hai của $w = 3 + 4i$.

Đặt $z = a + bi$ với $a$ và $b$ là số thực. Khi đó $z^2 = a^2 - b^2 + 2abi$, nên $z^2 = w$ nghĩa là $a^2 - b^2 = 3$ và $2ab = 4$. Phương trình thứ ba đến từ môđun: $|z|^2 = |z^2| = |w| = 5$, nên $a^2 + b^2 = 5$. Cộng phương trình thứ nhất với phương trình thứ ba: $2a^2 = 8$, nên $a = 2$ hoặc $a = -2$. Khi đó $b = \frac{2}{a}$ cho $b = 1$ hoặc $b = -1$. Các căn bậc hai là $2 + i$ và $-2 - i$.

Phép thử lại chỉ là một phép tính ngắn: $(2 + i)^2 = 4 + 4i + i^2 = 3 + 4i$. Căn $2 + i$ có góc bằng một nửa góc của $w$ (@fig:unity-square-root).
:::

::: figure fig:unity-square-root {fig=s23-unity-square-root width=0.55}
Các căn bậc hai của $w = 3 + 4i$. Căn $2 + i$ có góc bằng một nửa góc $\varphi$ của $w$, và môđun $\sqrt{5}$ của nó là căn bậc hai của $|w| = 5$. Căn còn lại là $-2 - i$.
:::

## Phương trình bậc hai với hệ số phức

Cho $a \ne 0$, $b$ và $c$ là các số phức. Cách đưa về bình phương đúng vẫn dùng được như với số thực:
$$ az^2 + bz + c = 0 \iff \left(z + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$
Gọi $s$ là một căn bậc hai của biệt thức $D = b^2 - 4ac$. Khi đó vế phải có hai căn bậc hai là $\pm\frac{s}{2a}$, và các nghiệm là
$$ z = \frac{-b \pm s}{2a}. $$ {#eq:uni-quadratic}
Đây là công thức nghiệm của phương trình bậc hai, với $s$ thay cho $\sqrt{D}$. Vì mọi số phức đều có căn bậc hai, mọi phương trình bậc hai đều có nghiệm trong $\mathbb{C}$. Phương trình có hai nghiệm, và có một nghiệm khi $D = 0$.

::: example ex:uni-quadratic
Giải phương trình $z^2 - 2z + (1 - 2i) = 0$.

Ở đây $D = 4 - 4(1 - 2i) = 8i$. Một căn bậc hai của $8i$ là $s = 2 + 2i$, vì $(2 + 2i)^2 = 4 + 8i - 4 = 8i$. Theo @eq:uni-quadratic, $z = \frac{2 \pm (2 + 2i)}{2}$, nên $z = 2 + i$ hoặc $z = -i$. Kiểm tra nghiệm thứ hai: $(-i)^2 - 2(-i) + 1 - 2i = -1 + 2i + 1 - 2i = 0$.

Hai nghiệm này không phải là liên hợp của nhau. Các cặp nghiệm liên hợp xuất hiện ở các phương trình có hệ số thực, như Chương 11 sẽ chỉ ra.
:::

::: pitfall pit:uni-root-sign (Dấu căn)
Với một số thực dương $\rho$, $\sqrt{\rho}$ là căn bậc hai dương. Với $a > 0$, Chương 6 đã chọn $\sqrt{-a} = i\sqrt{a}$ (@def:cx-sqrt-negative). Với các số phức khác, không có căn bậc hai nào tốt hơn căn kia, và cuốn sách này không dùng dấu $\sqrt{\phantom{x}}$ cho chúng. Quy tắc $\sqrt{a}\,\sqrt{b} = \sqrt{ab}$ đúng với $a$ và $b$ dương và nói chung là sai: với $\sqrt{-1} = i$, nó sẽ cho $i \cdot i = \sqrt{(-1)(-1)} = \sqrt{1} = 1$, nhưng $i \cdot i = -1$.
:::

::: check chk:uni-nth-roots
1. Tìm các căn bậc ba của $-8$.
2. Tìm các căn bậc hai của $-5 + 12i$ dưới dạng $a + bi$.
3. Một căn bậc sáu của một số $w$ là $1 + i$. Hãy chỉ ra thêm hai căn bậc sáu của $w$ mà không cần tính $w$.
:::
