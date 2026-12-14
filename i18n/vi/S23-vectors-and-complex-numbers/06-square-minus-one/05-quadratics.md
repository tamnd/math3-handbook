---
title: Căn bậc hai và phương trình bậc hai
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/05-quadratics.md
source_hash: "74dd4c1c"
translator: agent
reviewed_by: ""
---

Phương trình $z^2 = -9$ không có nghiệm thực. Trong $\mathbb{C}$ nó có hai nghiệm: $(3i)^2 = 9i^2 = -9$ và $(-3i)^2 = 9i^2 = -9$. Ngoài ra không còn nghiệm nào khác. Nếu $z^2 = -9$ thì $z^2 - (3i)^2 = 0$, nên $(z - 3i)(z + 3i) = 0$. Tích của hai số phức bằng 0 chỉ khi một trong hai số bằng 0. Thật vậy, nếu $uv = 0$ và $u \ne 0$ thì $v = \frac{1}{u}\,uv = 0$. Vậy $z = 3i$ hoặc $z = -3i$.

## Căn bậc hai của số âm

::: definition def:cx-sqrt-negative (Căn bậc hai của một số âm)
Với số thực $a > 0$,
$$ \sqrt{-a} = i\sqrt{a}. $$
:::

::: lean def:cx-sqrt-negative
:::

Như vậy $\sqrt{-9} = 3i$, $\sqrt{-121} = 11i$ và $\sqrt{-2} = i\sqrt{2}$. Số $\sqrt{-a}$ là một nghiệm của $z^2 = -a$, và $-\sqrt{-a} = -i\sqrt{a}$ là nghiệm còn lại. Đây cũng là cách chọn như với số dương: $\sqrt{9}$ là 3, còn nghiệm kia của $x^2 = 9$ là $-3$.

Quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ ở các tập trước chỉ được chứng minh với $a, b \ge 0$. Nó vẫn đúng khi một trong hai số là số âm. Khi cả hai đều âm thì quy tắc sai.

::: pitfall pit:cx-root-product (Tích hai căn bậc hai của số âm)
$\sqrt{-4} \cdot \sqrt{-9}$ bằng $-6$, không phải $6$. Theo @def:cx-sqrt-negative,
$$ \sqrt{-4} \cdot \sqrt{-9} = 2i \cdot 3i = 6i^2 = -6, \qquad \text{nhưng} \qquad \sqrt{(-4)(-9)} = \sqrt{36} = 6. $$
Vậy $\sqrt{a}\sqrt{b} = \sqrt{ab}$ sai khi $a$ và $b$ đều âm. Trước khi tính toán với $\sqrt{-a}$, hãy viết nó thành $i\sqrt{a}$.
:::

## Phương trình bậc hai

Công thức nghiệm ở các tập trước giải phương trình $az^2 + bz + c = 0$ khi [biệt thức]{.idx} $D = b^2 - 4ac$ bằng 0 hoặc dương. Với số phức, công thức này dùng được cả khi $D$ âm.

::: theorem thm:cx-quadratic (Phương trình bậc hai có biệt thức âm)
Cho $a$, $b$ và $c$ là các số thực với $a \ne 0$, và giả sử $D = b^2 - 4ac < 0$. Khi đó phương trình $az^2 + bz + c = 0$ có đúng hai nghiệm phức,
$$ z = \frac{-b + i\sqrt{-D}}{2a} \qquad \text{và} \qquad z = \frac{-b - i\sqrt{-D}}{2a}, $$ {#eq:cx-quadratic-formula}
và hai nghiệm này là hai số phức liên hợp của nhau.
:::

::: proof
Ta biến đổi thành bình phương đủ, như với số thực:
$$ az^2 + bz + c = a\left[\left(z + \frac{b}{2a}\right)^2 - \frac{D}{4a^2}\right]. $$
Đặt $w = z + \frac{b}{2a}$ và $r = \frac{\sqrt{-D}}{2a}$, là một số thực. Khi đó $\frac{D}{4a^2} = -r^2 = (ir)^2$. Vì $a \ne 0$, phương trình đúng khi và chỉ khi $w^2 - (ir)^2 = 0$, tức là khi $(w - ir)(w + ir) = 0$. Vậy $w = ir$ hoặc $w = -ir$, và $z = -\frac{b}{2a} \pm ir$. Đây là hai số trong @eq:cx-quadratic-formula. Chúng có cùng phần thực $-\frac{b}{2a}$ và phần ảo đối nhau, nên chúng là hai số liên hợp. Vì $r \ne 0$ nên hai số này khác nhau.
:::

::: lean thm:cx-quadratic
:::

Như vậy, trong $\mathbb{C}$ mọi phương trình bậc hai với hệ số thực đều có nghiệm: hai nghiệm thực khi $D > 0$, một nghiệm thực kép khi $D = 0$, và một cặp số liên hợp khi $D < 0$ (@fig:cx-parabolas).

::: figure fig:cx-parabolas {fig=s23-cx-parabolas width=0.95}
Các parabol $y = x^2 - 2x + c$ cùng với đỉnh của chúng. (a) Với $c = -3$, đồ thị cắt trục $x$ tại $-1$ và $3$. (b) Với $c = 1$, đồ thị tiếp xúc với trục tại $1$. (c) Với $c = 5$, đồ thị không cắt trục, và các nghiệm của $x^2 - 2x + 5 = 0$ là $1 \pm 2i$. Phần thực 1 là hoành độ $x$ của đỉnh, và đỉnh có độ cao $4 = 2^2$.
:::

::: example ex:cx-quadratic
Giải phương trình $z^2 - 2z + 5 = 0$. Ở đây $D = 4 - 20 = -16$ và $\sqrt{16} = 4$, nên
$$ z = \frac{2 \pm 4i}{2} = 1 \pm 2i. $$
Thử lại: $(1 + 2i)^2 - 2(1 + 2i) + 5 = (-3 + 4i) - 2 - 4i + 5 = 0$. Với $2z^2 + 2z + 1 = 0$, ta có $D = 4 - 8 = -4$ và $z = \frac{-2 \pm 2i}{4} = -\frac{1}{2} \pm \frac{1}{2}i$.
:::

Hệ thức Vieta vẫn đúng. Nếu $z_1$ và $z_2$ là các nghiệm của $az^2 + bz + c = 0$ thì $az^2 + bz + c = a(z - z_1)(z - z_2)$, nên $z_1 + z_2 = -\frac{b}{a}$ và $z_1 z_2 = \frac{c}{a}$. Với một cặp số liên hợp $p \pm qi$, tổng bằng $2p$ và tích bằng $p^2 + q^2$, theo @prop:cx-conj-rules.

::: example ex:cx-from-roots
Tìm một phương trình bậc hai với hệ số thực có nghiệm $3 + i$. Nghiệm còn lại phải là số liên hợp $3 - i$. Tổng hai nghiệm bằng 6 và tích bằng $9 + 1 = 10$, nên $z^2 - 6z + 10 = 0$.
:::

## Căn bậc hai của một số phức

Không chỉ các số thực âm, mà mọi số phức đều có căn bậc hai. Ta tìm chúng bằng @eq:cx-equal.

::: example ex:cx-sqrt-3-4i
Tìm tất cả các số $z$ sao cho $z^2 = 3 + 4i$. Đặt $z = x + yi$ với $x$ và $y$ là số thực. Khi đó $z^2 = (x^2 - y^2) + 2xyi$, và ta cần
$$ x^2 - y^2 = 3, \qquad xy = 2. $$
Các nghiệm là các giao điểm của hai đường cong (@fig:cx-sqrt-curves). Từ phương trình thứ hai, $x \ne 0$ và $y = \frac{2}{x}$. Thay vào phương trình thứ nhất: $x^2 - \frac{4}{x^2} = 3$, nên $x^4 - 3x^2 - 4 = 0$, và $(x^2 - 4)(x^2 + 1) = 0$. Vì $x$ là số thực nên $x^2 + 1 > 0$, do đó $x^2 = 4$. Khi đó $x = 2$, $y = 1$ hoặc $x = -2$, $y = -1$. Các căn bậc hai của $3 + 4i$ là $2 + i$ và $-2 - i$. Thử lại: $(2 + i)^2 = 4 + 4i + i^2 = 3 + 4i$.
:::

::: figure fig:cx-sqrt-curves {fig=s23-cx-sqrt-curves width=0.5}
Hai đường cong $x^2 - y^2 = 3$ và $xy = 2$ cắt nhau tại hai điểm $(2, 1)$ và $(-2, -1)$. Chúng cho hai căn bậc hai $2 + i$ và $-2 - i$ của $3 + 4i$.
:::

Cùng phương pháp đó tìm được hai căn bậc hai của mọi số phức khác 0 (@exr:cx-sqrt-general). Với chúng, công thức nghiệm của phương trình bậc hai cũng dùng được cho các phương trình có hệ số phức (@exr:cx-complex-coefficients). Chương 7 đưa ra một cách nhanh hơn để tìm $x$ và $y$, và Chương 11 chứng tỏ rằng mọi phương trình đa thức, bậc bao nhiêu cũng vậy, đều có một nghiệm phức ([[fundamental-theorem-of-algebra>|định lý cơ bản của đại số]]).

::: check chk:cx-quadratics
1. Giải các phương trình $z^2 = -25$ và $z^2 + 8 = 0$.
2. Giải phương trình $z^2 + 4z + 13 = 0$.
3. Tìm một phương trình bậc hai với hệ số thực có nghiệm $2 - 5i$.
4. $\sqrt{-2} \cdot \sqrt{-8}$ có bằng 4 không?
:::
