---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/solutions.md
source_hash: "53143097"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fta-polynomials
1. Bậc là $2 + 1 = 3$, và hệ số cao nhất là $1 \cdot 2 = 2$.
2. $(1 + i)^2 - 2(1 + i) + 2 = 2i - 2 - 2i + 2 = 0$, nên câu trả lời là có. Vì $z^2 - 2z + 2 = (z - 1)^2 + 1 = (z - 1 - i)(z - 1 + i)$ nên $q(z) = z - 1 + i$.
3. $z^3 + 4z = z(z^2 + 4) = z(z - 2i)(z + 2i)$.
:::

::: answer chk:fta-fundamental
1. $2 + i$, theo @thm:fta-conjugate-roots.
2. Các nghiệm của $z^2 + 2z + 5$ là $-1 \pm 2i$, nên $z^2 + 2z + 5 = (z + 1 - 2i)(z + 1 + 2i)$. Tiếp theo, $x^3 - 8 = (x - 2)(x^2 + 2x + 4)$, và $x^2 + 2x + 4$ có $b^2 - 4d = -12 < 0$.
3. Không. Nghiệm thứ ba, đếm theo bội, không thể là một nghiệm không thực, vì khi đó số liên hợp của nó sẽ là nghiệm thứ tư. Vậy nó là số thực. Khi đó nó là nghiệm thực thứ ba, hoặc một trong hai nghiệm thực kia có bội $2$.
:::

::: answer chk:fta-winding
1. $M = |1| + |-3| = 4$ và $|a_2| = 1$. Mọi $R > 4$ đều được, chẳng hạn $R = 5$.
2. $L = |a_1| + |a_2| = 0 + 1 = 1$, và $r L = 1 < 3 = |a_0|$. Theo @lem:fta-small, số vòng quấn bằng $0$.
3. Ba nghiệm, nếu không có nghiệm nào nằm trên hai đường tròn: có $4$ nghiệm nằm trong $|z| = 2$, và $1$ trong số đó nằm trong $|z| = 1$.
:::

::: answer chk:fta-vieta
1. Tổng bằng $-\frac{-2}{1} = 2$, và tích bằng $(-1)^4\,\frac{5}{1} = 5$.
2. $(z - 1)(z + 1)(z - 2i) = (z^2 - 1)(z - 2i) = z^3 - 2iz^2 - z + 2i$.
3. $b = -(3 + i + 1 - 2i) = -4 + i$ và $c = (3 + i)(1 - 2i) = 3 - 6i + i + 2 = 5 - 5i$.
:::

## Bài tập

::: solution exr:fta-degree
(a) Bậc $4$, hệ số cao nhất $3$, hệ số tự do $2$. (b) $(z - i)^3 = z^3 - 3iz^2 - 3z + i$: bậc $3$, hệ số cao nhất $1$, hệ số tự do $i$. (c) Các số hạng bậc $2$ triệt tiêu nhau, nên đa thức là $5z - 1$: bậc $1$, hệ số cao nhất $5$, hệ số tự do $-1$. (d) $(2z + i)(iz - 1) = 2iz^2 - 3z - i$: bậc $2$, hệ số cao nhất $2i$, hệ số tự do $-i$.
:::

::: solution exr:fta-is-root
(a) $i^3 - i^2 + i - 1 = -i + 1 + i - 1 = 0$: có. (b) $(1 + i)^2 = 2i$, và $2i - 2 - 2i + 2 = 0$: có. (c) $(-1 + i)^2 = -2i$, và $-2i - 2 + 2i - 2 = -4$: không. (d) $(2i)^4 = 16$: có.
:::

::: solution exr:fta-factor
(a) $(z - 3i)(z + 3i)$. (b) Biệt thức bằng $-4$, có các căn bậc hai là $\pm 2i$. Vậy các nghiệm là $\frac{4 \pm 2i}{2} = 2 \pm i$, và các nhân tử là $(z - 2 - i)(z - 2 + i)$. (c) $z^4 - 16 = (z^2 - 4)(z^2 + 4) = (z - 2)(z + 2)(z - 2i)(z + 2i)$. (d) $z^3 + z^2 + z + 1 = (z + 1)(z^2 + 1) = (z + 1)(z - i)(z + i)$.
:::

::: solution exr:fta-conjugate-given
Các hệ số là số thực, nên theo @thm:fta-conjugate-roots, $1 - 2i$ là một nghiệm. Tổng các nghiệm bằng $-\frac{-3}{1} = 3$, nên nghiệm thứ ba là $3 - (1 + 2i) - (1 - 2i) = 1$. Kiểm tra: $1 - 3 + 7 - 5 = 0$.
:::

::: solution exr:fta-sum-product
(a) Tổng $3 + i$, tích $4$. (b) Tổng $-\frac{-4}{2} = 2$, tích $(-1)^3\,\frac{6}{2} = -3$. (c) Tổng $0$, tích $(-1)^5 \cdot (-1) = 1$.
:::

::: solution exr:fta-build-roots
(a) $(z - 2)(z - i)(z + i) = (z - 2)(z^2 + 1) = z^3 - 2z^2 + z - 2$.

(b) $(z - i)(z - 2 - i) = z^2 - (2 + 2i)\,z + i(2 + i) = z^2 - (2 + 2i)\,z + (-1 + 2i)$.

(c) Với hệ số thực, $-3i$ cũng phải là một nghiệm. Vậy đa thức là $(z - 1)(z^2 + 9) = z^3 - z^2 + 9z - 9$.
:::

::: solution exr:fta-multiplicity
$1 - 3 + 2 = 0$. Viết $z^3 - 3z + 2 = (z^3 - 1) - 3(z - 1) = (z - 1)(z^2 + z + 1 - 3) = (z - 1)(z^2 + z - 2)$, và $z^2 + z - 2 = (z - 1)(z + 2)$. Vậy $z^3 - 3z + 2 = (z - 1)^2(z + 2)$. Nghiệm $1$ có bội $2$, và $-2$ có bội $1$. Tổng $1 + 1 - 2 = 0$ khớp với $-\frac{a_2}{a_3} = 0$.
:::

::: solution exr:fta-real-sixth
Các căn bậc sáu của đơn vị là $\pm 1$, $\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$ và $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. Theo @eq:fta-real-quadratic, cặp nghiệm không thực thứ nhất cho $x^2 - x + 1$, và cặp thứ hai cho $x^2 + x + 1$. Vậy
$$ x^6 - 1 = (x - 1)(x + 1)(x^2 + x + 1)(x^2 - x + 1). $$
:::

::: solution exr:fta-odd
(a) $x^4 + 1$, hoặc $(x^2 + 1)^2$.

(b) Theo @cor:fta-real-factors, $5$ bằng số nhân tử $x - r$ cộng hai lần số nhân tử bậc hai. Vậy số nhân tử $x - r$ là số lẻ: $1$, $3$ hoặc $5$. Mỗi nhân tử $x - r$ cho một nghiệm thực, đếm theo bội, còn các nhân tử bậc hai không cho nghiệm thực nào.
:::

::: solution exr:fta-symmetric
Theo @thm:fta-vieta, $z_1 + z_2 + z_3 = 2$, $z_1 z_2 + z_1 z_3 + z_2 z_3 = 3$ và $z_1 z_2 z_3 = 4$. Như trong @ex:fta-sum-squares, $z_1^2 + z_2^2 + z_3^2 = 2^2 - 2 \cdot 3 = -2$. Bình phương của một số thực không âm, nên nếu cả ba nghiệm đều là số thực thì tổng phải lớn hơn hoặc bằng $0$.
:::

::: solution exr:fta-two-circles
Với $r = 1$: $L = |a_1| + |a_2| = 1$ và $1 \cdot 1 < 2 = |a_0|$, nên số vòng quấn bằng $0$. Với $R = 3$: $M = |a_0| + |a_1| = 2$, và $3 > 1$, $3 > 2$, nên số vòng quấn bằng $2$. Các nghiệm $\pm\sqrt{2}\,i$ có môđun $\sqrt{2}$, nằm giữa $1$ và $3$: không có nghiệm nào nằm trong đường tròn nhỏ, và cả hai nghiệm đều nằm trong đường tròn lớn.
:::

::: solution exr:fta-unity-vieta
Tổng này là $e_2$ đối với các nghiệm của $z^5 - 1$. Theo @thm:fta-vieta, nó bằng $(-1)^2\,\frac{a_3}{a_5} = 0$.
:::

::: hint exr:fta-diagonals
Viết $z^{n - 1} + z^{n - 2} + \dots + z + 1$ thành tích của các nhân tử bậc $1$, rồi thay $z = 1$.
:::

::: solution exr:fta-diagonals
Đặt $q(z) = z^{n - 1} + \dots + z + 1$. Khi đó $z^n - 1 = (z - 1)\,q(z)$. Với $k = 1, \dots, n - 1$ ta có $(\omega^k - 1)\,q(\omega^k) = 0$ và $\omega^k \ne 1$, nên $q(\omega^k) = 0$. Do đó $q$ có $n - 1$ nghiệm phân biệt $\omega, \dots, \omega^{n - 1}$. Đa thức này có bậc $n - 1$ và hệ số cao nhất bằng $1$, nên theo @cor:fta-linear-factors,
$$ q(z) = (z - \omega)(z - \omega^2) \cdots (z - \omega^{n - 1}). $$
Thay $z = 1$: $n = (1 - \omega)(1 - \omega^2) \cdots (1 - \omega^{n - 1})$. Lấy môđun hai vế.
:::

::: hint exr:fta-equal
Xét các nghiệm của $p - q$.
:::

::: solution exr:fta-equal
Đặt $d = p - q$. Các hệ số của nó là hiệu các hệ số của $p$ và $q$, và $d(c) = 0$ với $n + 1$ số $c$ phân biệt. Giả sử $d$ không phải là đa thức không. Nếu $d$ là hằng số thì nó khác $0$, và nó không có nghiệm. Ngược lại, $d$ có bậc từ $1$ đến $n$, và theo @cor:fta-at-most-n nó có nhiều nhất $n$ nghiệm. Cả hai trường hợp đều mâu thuẫn với $n + 1$ nghiệm. Vậy $d$ là đa thức không, và $p$ và $q$ có các hệ số như nhau.
:::

::: hint exr:fta-root-bound
Giả sử $|c|$ lớn hơn cận đó, và dùng phần đầu của chứng minh @lem:fta-large với $R = |c|$.
:::

::: solution exr:fta-root-bound
Đặt $R = |c|$, và giả sử $R > 1$ và $R > \frac{M}{|a_n|}$. Chứng minh của @lem:fta-large cho $|p(c) - a_n c^n| < |a_n c^n|$. Nếu $p(c) = 0$ thì bất đẳng thức này trở thành $|a_n c^n| < |a_n c^n|$, điều này sai. Vậy không có nghiệm nào có môđun lớn hơn cận đó. Với $z^3 - z + 1$, $M = 1 + 1 = 2$ và cận bằng $2$. Các nghiệm có môđun $1.32$ và $0.87$.
:::

::: hint exr:fta-cubes
Mỗi nghiệm thỏa mãn $z_j^3 = z_j - 1$. Với tổng thứ hai, hãy quy đồng mẫu số.
:::

::: solution exr:fta-cubes
Theo @thm:fta-vieta, $e_1 = 0$, $e_2 = -1$ và $e_3 = (-1)^3 \cdot 1 = -1$. Cộng các đẳng thức $z_j^3 = z_j - 1$ với $j = 1, 2, 3$: tổng các lập phương bằng $e_1 - 3 = -3$. Tiếp theo,
$$ \frac{1}{z_1} + \frac{1}{z_2} + \frac{1}{z_3} = \frac{z_2 z_3 + z_1 z_3 + z_1 z_2}{z_1 z_2 z_3} = \frac{e_2}{e_3} = 1. $$
Không có nghiệm nào bằng $0$, vì $e_3 \ne 0$.
:::

::: hint exr:fta-real-roots-pair
Dùng phần cuối của chứng minh @cor:fta-real-factors hai lần: nếu một đa thức thực bằng một đa thức bậc hai thực nhân với $t$ thì $t$ có hệ số thực.
:::

::: solution exr:fta-real-roots-pair
Đặt $s(z) = (z - c)(z - \overline{c}) = z^2 - 2\operatorname{Re} c\; z + |c|^2$, một đa thức bậc hai thực. Viết $p(z) = (z - c)^2\,q(z)$. Theo @thm:fta-conjugate-roots, $p(\overline{c}) = 0$. Vì $\overline{c} \ne c$ nên thừa số $(\overline{c} - c)^2$ khác $0$, do đó $q(\overline{c}) = 0$, và $q(z) = (z - \overline{c})\,q_1(z)$. Vậy $p = s\,t$ với $t(z) = (z - c)\,q_1(z)$. Như trong chứng minh của @cor:fta-real-factors, $t$ có hệ số thực. Bây giờ $t(c) = 0$, nên theo @thm:fta-conjugate-roots, $t(\overline{c}) = 0$, và tương tự $t = s\,t_1$ với $t_1$ có hệ số thực. Do đó $p = s^2\,t_1$, và bậc của $p$ ít nhất là $4$.
:::

::: hint exr:fta-min-modulus
Đặt $z = c + h$ và khai triển: $p(c + h) = p(c) + b_k h^k + b_{k + 1}h^{k + 1} + \dots + b_n h^n$, trong đó $b_k$ là hệ số khác $0$ đầu tiên sau $p(c)$. Theo Chương 10, có một số $u$ với $u^k = -\frac{p(c)}{b_k}$. Hãy thử $h = t\,u$ với một số thực $t > 0$ nhỏ.
:::

::: solution exr:fta-min-modulus
Đa thức $p(c + h)$ theo biến $h$ có bậc $n$ và hệ số cao nhất $a_n \ne 0$, nên có một $b_k$ với $k \ge 1$ khác $0$. Chọn $u$ như trong gợi ý. Với $0 < t \le 1$,
$$ p(c + tu) = p(c) - p(c)\,t^k + t^{k + 1}\left(b_{k + 1}u^{k + 1} + b_{k + 2}u^{k + 2}\,t + \dots\right). $$
Đặt $C = |b_{k + 1}|\,|u|^{k + 1} + \dots + |b_n|\,|u|^n$. Theo bất đẳng thức tam giác,
$$ |p(c + tu)| \le |p(c)|\,(1 - t^k) + C\,t^{k + 1} = |p(c)| - t^k\left(|p(c)| - C\,t\right). $$
Nếu thêm điều kiện $C\,t < |p(c)|$ thì vế phải nhỏ hơn $|p(c)|$. Vậy $z = c + tu$ thỏa mãn yêu cầu khi $t$ nhỏ. Theo một định lý của N3 Giải tích thực, $|p|$ có giá trị nhỏ nhất trên mặt phẳng. Theo bài tập này, giá trị đó bằng $0$, và ta lại được @thm:fta-fundamental.
:::

::: hint exr:fta-real-enough
Hệ số của $z^m$ trong $p\,\overline{p}$ là $\sum_{j + k = m} a_j\,\overline{a_k}$. Với phần thứ hai, hãy dùng chứng minh của @thm:fta-conjugate-roots: $\overline{p}(c) = \overline{p(\overline{c})}$.
:::

::: solution exr:fta-real-enough
Liên hợp của $\sum_{j + k = m} a_j\,\overline{a_k}$ là $\sum_{j + k = m} \overline{a_j}\,a_k$. Đây chính là tổng ban đầu với hai tên $j$ và $k$ đổi chỗ cho nhau. Vậy mỗi hệ số của $p\,\overline{p}$ bằng số liên hợp của nó, nên là số thực.

Cho $p$ có bậc $n \ge 1$ và hệ số phức. Khi đó $p\,\overline{p}$ có hệ số thực và bậc $2n \ge 1$, nên theo giả thiết nó có một nghiệm phức $c$. Khi đó $p(c)\,\overline{p}(c) = 0$. Nếu $p(c) = 0$ thì ta có điều phải chứng minh. Ngược lại, $\overline{p}(c) = 0$. Lấy liên hợp các số hạng như trong chứng minh của @thm:fta-conjugate-roots: $\overline{p}(c) = \overline{p(\overline{c})}$. Vậy $p(\overline{c}) = 0$, và $\overline{c}$ là một nghiệm của $p$.
:::
