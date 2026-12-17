---
title: Căn của đơn vị
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/01-unity-equation.md
source_hash: "3eba03bf"
translator: agent
reviewed_by: ""
---

Phương trình $z^2 = 1$ có hai nghiệm là $1$ và $-1$. Phương trình $z^4 = 1$ có bốn nghiệm: $1$, $i$, $-1$ và $-i$. Chẳng hạn $i^4 = (i^2)^2 = (-1)^2 = 1$. Phương trình $z^n = 1$ có bao nhiêu nghiệm, và chúng nằm ở đâu trong mặt phẳng?

## Giải bằng dạng lượng giác

Một nghiệm không thể bằng $0$, vì $0^n = 0$. Do đó ta có thể viết nghiệm ở [[polar-form|dạng lượng giác]] $z = r(\cos\theta + i\sin\theta)$ với $r > 0$. Theo [[de-moivre-formula|công thức De Moivre]],
$$ z^n = r^n(\cos n\theta + i\sin n\theta). $$
Số $1$ có môđun $1$ và acgumen $0$. Hai số ở dạng lượng giác bằng nhau khi và chỉ khi chúng có cùng môđun và các góc của chúng sai khác nhau một bội nguyên của $2\pi$ (Chương 8). Vậy $z^n = 1$ khi và chỉ khi
$$ r^n = 1 \quad\text{và}\quad n\theta = 2\pi k \text{ với một số nguyên } k. $$
Môđun $r$ là một số thực dương, và số thực dương duy nhất thỏa mãn $r^n = 1$ là $r = 1$. Góc là $\theta = \frac{2\pi k}{n}$.

Vậy mọi nghiệm đều nằm trên đường tròn đơn vị, tại các góc $0, \frac{2\pi}{n}, \frac{4\pi}{n}, \dots$. Mỗi lần $k$ tăng thêm 1, góc tăng thêm $\frac{2\pi}{n}$. Khi $k = n$, góc bằng $2\pi$, và ta quay về điểm $1$ ứng với $k = 0$. Do đó các giá trị $k = 0, 1, \dots, n - 1$ cho tất cả các nghiệm. Chúng cho $n$ điểm khác nhau, vì các góc tương ứng nằm trong khoảng $[0, 2\pi)$ và đôi một khác nhau.

::: definition def:uni-root-of-unity (Căn của đơn vị)
Cho $n \ge 1$ là một số tự nhiên. Số phức $z$ thỏa mãn $z^n = 1$ được gọi là một **căn của đơn vị** bậc $n$.
:::

::: lean def:uni-root-of-unity
:::

Chữ “đơn vị” ở đây là một cách gọi cũ của số một. Căn bậc $n$ đầu tiên của đơn vị sau $1$ có một chữ cái riêng:
$$ \omega = \cos\frac{2\pi}{n} + i\sin\frac{2\pi}{n}. $$ {#eq:uni-omega}
Theo công thức De Moivre, các lũy thừa của $\omega$ là $\omega^k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}$. Đây chính là các nghiệm ta đã tìm được. Mỗi lần nhân với $\omega$, mặt phẳng quay quanh $0$ một góc $\frac{2\pi}{n}$ (@fig:unity-powers).

::: figure fig:unity-powers {fig=s23-unity-powers width=0.55}
Các căn bậc tám của đơn vị là các lũy thừa của $\omega = \cos\frac{2\pi}{8} + i\sin\frac{2\pi}{8}$. Mỗi lần nhân với $\omega$ là một lần quay $\frac{2\pi}{8} = 45^\circ$, và sau tám lần quay thì $\omega^8 = 1$.
:::

::: theorem thm:uni-roots-of-unity (Các căn bậc n của đơn vị)
Cho $n \ge 1$ là một số tự nhiên, và $\omega$ như trong @eq:uni-omega. Phương trình $z^n = 1$ có đúng $n$ nghiệm,
$$ \omega^k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-roots}
Chúng nằm trên đường tròn đơn vị. Với $n \ge 3$, chúng là các đỉnh của một đa giác đều có $n$ cạnh và có một đỉnh tại $1$.
:::

::: proof
Phép tính trước định nghĩa cho thấy $z^n = 1$ khi và chỉ khi $z = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}$ với một số nguyên $k$ nào đó. Nó cũng cho thấy các giá trị $k = 0, 1, \dots, n - 1$ cho $n$ số khác nhau, và đó là tất cả các nghiệm. Theo công thức De Moivre, các số này là $\omega^k$.

Về đa giác, phép nhân với $\omega$ quay mặt phẳng quanh $0$ một góc $\frac{2\pi}{n}$ (Chương 8). Nó biến $\omega^k$ thành $\omega^{k + 1}$ với mọi $k$, và biến $\omega^{n - 1}$ thành $\omega^n = 1$. Do đó nó biến mỗi cạnh của đa giác $1, \omega, \dots, \omega^{n - 1}$ thành cạnh kế tiếp, và mỗi góc thành góc kế tiếp. Phép quay giữ nguyên độ dài và góc. Vậy mọi cạnh bằng nhau, mọi góc bằng nhau, và đa giác là đa giác đều (@fig:unity-polygons).
:::

::: lean thm:uni-roots-of-unity
:::

::: figure fig:unity-polygons {fig=s23-unity-polygons width=1.0}
Các căn bậc $n$ của đơn vị với $n = 3, 4, 5, 6$. Trong mỗi hình, chúng là các đỉnh của một đa giác đều nội tiếp đường tròn đơn vị, có một đỉnh tại $1$, và đỉnh kế tiếp là $\omega$.
:::

Ở dạng mũ của Chương 9, $\omega = e^{2\pi i/n}$ và $\omega^k = e^{2\pi i k/n}$. Hai cách viết nói cùng một điều: môđun bằng $1$, góc bằng $\frac{2\pi k}{n}$.

::: example ex:uni-cube
Với $n = 3$, @eq:uni-roots cho
$$ 1, \qquad \omega = \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i, \qquad \omega^2 = -\frac{1}{2} - \frac{\sqrt{3}}{2}\,i. $$
Ta có thể kiểm tra kết quả này mà không cần dùng góc. Vì $z^3 - 1 = (z - 1)(z^2 + z + 1)$, các nghiệm là $1$ và các nghiệm của $z^2 + z + 1 = 0$. Biệt thức bằng $-3$, và $i\sqrt{3}$ là một căn bậc hai của nó. Do đó công thức nghiệm của phương trình bậc hai cho $z = \frac{-1 \pm i\sqrt{3}}{2}$, đúng là hai số trên. Chúng là các đỉnh của một tam giác đều, như trong hình đầu tiên của @fig:unity-polygons.
:::

::: example ex:uni-sixth
Với $n = 6$, $\omega = \cos 60^\circ + i\sin 60^\circ = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$. Sáu căn bậc sáu của đơn vị là
$$ \pm 1, \qquad \pm\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right), \qquad \pm\left(\frac{1}{2} - \frac{\sqrt{3}}{2}\,i\right). $$
Ở đây $\omega^3 = \cos 180^\circ + i\sin 180^\circ = -1$, và $\omega^{k + 3} = -\omega^k$. Sáu điểm này là các đỉnh của lục giác đều trong @fig:unity-opening.
:::

## Lũy thừa và số liên hợp

Các lũy thừa của $\omega$ lặp lại: $\omega^n = 1$, nên $\omega^{k + n} = \omega^k\,\omega^n = \omega^k$. Do đó $\omega^k$ chỉ phụ thuộc vào số dư của $k$ khi chia cho $n$. Với $n = 6$, $\omega^{20} = \omega^{18}\,\omega^2 = \omega^2$, vì $18 = 3 \cdot 6$.

::: proposition prop:uni-powers (Các quy tắc cho căn của đơn vị)
Cho $n \ge 1$, và $\omega$ như trong @eq:uni-omega.

1. $\omega^j = 1$ khi và chỉ khi $n$ chia hết $j$.
2. Tích của hai căn bậc $n$ của đơn vị là một căn bậc $n$ của đơn vị.
3. Với mỗi căn bậc $n$ của đơn vị $z$, ta có $\frac{1}{z} = \overline{z}$, và số này cũng là một căn bậc $n$ của đơn vị. Đặc biệt, $\overline{\omega^k} = \omega^{n - k}$.
:::

::: proof
1. Theo @eq:uni-roots, $\omega^j = \cos\frac{2\pi j}{n} + i\sin\frac{2\pi j}{n}$, và số này bằng $1$ khi và chỉ khi $\frac{2\pi j}{n}$ là một bội nguyên của $2\pi$, tức là khi $\frac{j}{n}$ là một số nguyên.

2. Nếu $z^n = 1$ và $w^n = 1$ thì $(zw)^n = z^n w^n = 1$.

3. Một căn của đơn vị có môđun bằng $1$, nên $z\overline{z} = |z|^2 = 1$ và $\frac{1}{z} = \overline{z}$. Ngoài ra $\overline{z}^{\,n} = \overline{z^n} = \overline{1} = 1$. Cuối cùng $\omega^k\,\omega^{n - k} = \omega^n = 1$, nên $\omega^{n - k} = \frac{1}{\omega^k} = \overline{\omega^k}$.
:::

::: lean prop:uni-powers
:::

Ý 3 nói rằng các căn bậc $n$ của đơn vị đi thành từng cặp liên hợp, đối xứng với nhau qua trục thực. Một căn của đơn vị bằng chính số liên hợp của nó thì là số thực. Các căn thực là $1$, và $-1$ khi $n$ chẵn.

::: pitfall pit:uni-real-root (Đừng lấy căn thực của cả hai vế)
Từ $z^4 = 1$ không suy ra được $z = 1$ hoặc $z = -1$. Đó chỉ là các nghiệm thực. Quy tắc “lấy căn bậc bốn của cả hai vế” đến từ tập số thực, nơi $x^4 = 1$ có hai nghiệm. Trên tập số phức, $z^4 = 1$ có bốn nghiệm, và quy tắc đó làm mất $i$ và $-i$.
:::

::: pitfall pit:uni-count (Mỗi nghiệm chỉ đếm một lần)
Các góc $\frac{2\pi k}{n}$ với $k = 0, 1, \dots, n$ là $n + 1$ giá trị, nhưng $k = n$ cho cùng một điểm với $k = 0$. Có $n$ nghiệm, không phải $n + 1$. Một hình vẽ sẽ giúp ích: đa giác có $n$ đỉnh.
:::

::: check chk:uni-roots
1. Viết các căn bậc tám của đơn vị dưới dạng $a + bi$.
2. Với $n = 5$, viết $\omega^{12}$, $\omega^{-1}$ và $\overline{\omega^2}$ dưới dạng $\omega^k$ với $0 \le k \le 4$.
3. $-i$ có phải là một căn bậc sáu của đơn vị không? Nó có phải là một căn bậc mười hai của đơn vị không?
:::
