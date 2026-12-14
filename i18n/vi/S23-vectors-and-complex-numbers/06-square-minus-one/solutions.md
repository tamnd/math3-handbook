---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/solutions.md
source_hash: "c6bae97a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cx-cubic
1. $p = 9$ và $q = 28$, nên $\frac{q^2}{4} - \frac{p^3}{27} = 196 - 27 = 169$ và căn bậc hai của nó là 13. Các giá trị của $t$ là $14 + 13 = 27$ và $14 - 13 = 1$, với căn bậc ba là 3 và 1, nên $x = 3 + 1 = 4$. Thử lại: $64 = 36 + 28$.
2. Với $x^3 = 6x + 2$, số đó là $1 - 8 = -7$, là số âm. Với $x^3 = 3x + 5$, số đó là $\frac{25}{4} - 1 = \frac{21}{4}$, là số dương. Chỉ phương trình thứ nhất cần đến căn bậc hai của một số âm.
3. $1 + 2\sqrt{-1} + \left(\sqrt{-1}\right)^2 = 2\sqrt{-1}$.
:::

::: answer chk:cx-numbers
1. $-2$ và $5$; $7$ và $0$; $0$ và $-1$; $\frac{1}{2}$ và $-\frac{3}{2}$.
2. $0 + 4i$ và $-\frac{1}{3}i$ là số thuần ảo, $\pi$ là số thực, còn $2 - i$ không thuộc loại nào trong hai loại đó.
3. $2x = 6$ và $x + y = 1$, nên $x = 3$ và $y = -2$.
:::

::: answer chk:cx-arithmetic
1. $2 + 3i$, $4 - 7i$, và $-3 + 15i + 2i - 10i^2 = 7 + 17i$.
2. $i^7 = i^4 i^3 = -i$, $i^{100} = (i^4)^{25} = 1$, và $i^{2027} = -i$ vì $2027 = 4 \cdot 506 + 3$.
3. $(1 - i)^2 = 1 - 2i + i^2 = -2i$ và $(1 - i)^4 = (-2i)^2 = -4$.
:::

::: answer chk:cx-conjugate
1. $4 + 7i$, $3i$ và $6$.
2. $25 + 4 = 29$.
3. $\frac{(2 + 3i)(1 - i)}{2} = \frac{2 - 2i + 3i - 3i^2}{2} = \frac{5}{2} + \frac{1}{2}i$. Thử lại: $\left(\frac{5}{2} + \frac{1}{2}i\right)(1 + i) = \frac{5}{2} + \frac{5}{2}i + \frac{1}{2}i - \frac{1}{2} = 2 + 3i$. Và $\frac{1}{3 - 4i} = \frac{3 + 4i}{25}$.
:::

::: answer chk:cx-quadratics
1. $z = \pm 5i$, và $z = \pm i\sqrt{8} = \pm 2\sqrt{2}\,i$.
2. $D = 16 - 52 = -36$, nên $z = \frac{-4 \pm 6i}{2} = -2 \pm 3i$.
3. Nghiệm còn lại là $2 + 5i$. Tổng hai nghiệm là 4 và tích là $4 + 25 = 29$, nên $z^2 - 4z + 29 = 0$.
4. Không. $\sqrt{-2} \cdot \sqrt{-8} = i\sqrt{2} \cdot i\sqrt{8} = i^2 \sqrt{16} = -4$.
:::

## Bài tập

::: solution exr:cx-parts
(a) $6$ và $-1$, không thuộc loại nào. (b) $-4$ và $0$, số thực. (c) $0$ và $7$, số thuần ảo. (d) $\frac{2}{3}$ và $\frac{1}{3}$, không thuộc loại nào. (e) $i^2 = -1$, nên $-1$ và $0$, số thực. (f) $0$ và $0$, số thực. Số này không phải là số thuần ảo, vì phần ảo của nó bằng 0.
:::

::: solution exr:cx-compute
(a) $6 - 2i$. (b) $2 + 4i$. (c) $8 - 12i + 2i - 3i^2 = 11 - 10i$. (d) $1 + 4i + 4i^2 = -3 + 4i$. (e) $4 - i^2 = 5$. (f) $i - i^2 = 1 + i$. (g) $(1 + i)^2 (1 + i) = 2i(1 + i) = -2 + 2i$.
:::

::: solution exr:cx-powers
(a) $i^9 = i^8 \cdot i = i$. (b) $i^{15} = i^{12} \cdot i^3 = -i$. (c) $42 = 4 \cdot 10 + 2$, nên $i^{42} = -1$. (d) $(-i)^5 = -i^5 = -i$. (e) Hai vòng đầy đủ của chu kỳ, mỗi vòng có tổng $i - 1 - i + 1 = 0$, nên tổng bằng 0. (f) $i^3 = -i$, và $\frac{1}{-i} = i$ vì $(-i) \cdot i = 1$.
:::

::: solution exr:cx-conjugates
$\overline{z} = 2 + 5i$, $\overline{w} = -1 - 3i$, $z\overline{z} = 4 + 25 = 29$, $z + \overline{z} = 4$ và $z - \overline{z} = -10i$. Tiếp theo, $zw = -2 + 6i + 5i - 15i^2 = 13 + 11i$, nên $\overline{zw} = 13 - 11i$. Ngoài ra $\overline{z}\,\overline{w} = (2 + 5i)(-1 - 3i) = -2 - 6i - 5i - 15i^2 = 13 - 11i$. Hai số này bằng nhau, đúng như @prop:cx-conj-rules (c) khẳng định.
:::

::: solution exr:cx-solve-simple
(a) $\pm 4i$. (b) $\pm i\sqrt{7}$. (c) $\pm 3i$. (d) $D = 4 - 8 = -4$, nên $z = \frac{-2 \pm 2i}{2} = -1 \pm i$.
:::

::: solution exr:cx-root-pitfall
(a) $\sqrt{-3} \cdot \sqrt{-12} = i\sqrt{3} \cdot i\sqrt{12} = i^2 \sqrt{36} = -6$, nhưng $\sqrt{(-3)(-12)} = \sqrt{36} = 6$.

(b) $\sqrt{-3} \cdot \sqrt{12} = i\sqrt{36} = 6i$, và $\sqrt{-36} = 6i$. Hai kết quả bằng nhau.

(c) Quy tắc sai ở câu (a), vì cả hai số dưới dấu căn đều âm, và hai thừa số $i$ cho $i^2 = -1$.
:::

::: solution exr:cx-divide
(a) $\frac{(1 + 3i)(1 + i)}{2} = \frac{1 + i + 3i + 3i^2}{2} = \frac{-2 + 4i}{2} = -1 + 2i$. Thử lại: $(-1 + 2i)(1 - i) = -1 + i + 2i - 2i^2 = 1 + 3i$.

(b) $\frac{(4 - 2i)(-i)}{i \cdot (-i)} = -4i + 2i^2 = -2 - 4i$.

(c) $\frac{5(2 + i)}{5} = 2 + i$.

(d) $\frac{(2 + i)(3 - 4i)}{25} = \frac{6 - 8i + 3i - 4i^2}{25} = \frac{10 - 5i}{25} = \frac{2}{5} - \frac{1}{5}i$.
:::

::: solution exr:cx-equal-solve
(a) $2x - y = 1$ và $x + y = 5$. Cộng lại: $3x = 6$, nên $x = 2$ và $y = 3$.

(b) $x + yi = \frac{7 + 4i}{1 + 2i} = \frac{(7 + 4i)(1 - 2i)}{5} = \frac{7 - 14i + 4i - 8i^2}{5} = \frac{15 - 10i}{5} = 3 - 2i$, nên $x = 3$ và $y = -2$.
:::

::: solution exr:cx-real-condition
$(1 + ti)(2 + i) = 2 + i + 2ti + ti^2 = (2 - t) + (1 + 2t)i$. Số này là số thực khi $1 + 2t = 0$, tức là $t = -\frac{1}{2}$, và khi đó nó bằng $\frac{5}{2}$. Số này là số thuần ảo khi $2 - t = 0$ và $1 + 2t \ne 0$, tức là $t = 2$, và khi đó nó bằng $5i$.
:::

::: solution exr:cx-quadratics
(a) $D = 36 - 52 = -16$, nên $z = \frac{6 \pm 4i}{2} = 3 \pm 2i$.

(b) $D = 4 - 12 = -8$, nên $z = \frac{2 \pm i\sqrt{8}}{6} = \frac{1 \pm i\sqrt{2}}{3}$.

(c) $D = 1 - 4 = -3$, nên $z = \frac{-1 \pm i\sqrt{3}}{2}$. Tổng hai nghiệm là $-1 = -\frac{b}{a}$, và tích là $\frac{1}{4} + \frac{3}{4} = 1 = \frac{c}{a}$.
:::

::: solution exr:cx-from-roots
(a) Nghiệm còn lại là $-1 - 4i$. Tổng hai nghiệm là $-2$ và tích là $1 + 16 = 17$, nên $z^2 + 2z + 17 = 0$.

(b) Tổng hai nghiệm là 0 và tích là $-4i^2 = 4$, nên $z^2 + 4 = 0$.

(c) Không. Với hệ số thực, hoặc cả hai nghiệm đều là số thực, hoặc biệt thức âm và hai nghiệm là hai số phức liên hợp. Số $i$ không phải là số thực, nên nghiệm còn lại phải là $\overline{i} = -i$, chứ không phải $1 + i$.
:::

::: solution exr:cx-sqrt
Với $-5 + 12i$: $x^2 - y^2 = -5$ và $xy = 6$. Thay $y = \frac{6}{x}$, ta được $x^4 + 5x^2 - 36 = 0$, nên $(x^2 + 9)(x^2 - 4) = 0$ và $x^2 = 4$. Các căn là $2 + 3i$ và $-2 - 3i$. Thử lại: $(2 + 3i)^2 = 4 + 12i - 9 = -5 + 12i$.

Với $2i$: $x^2 - y^2 = 0$ và $xy = 1$. Vậy $y = x$ hoặc $y = -x$, và $xy = 1 > 0$ loại trường hợp $y = -x$. Khi đó $x^2 = 1$, và các căn là $1 + i$ và $-1 - i$. Thử lại: $(1 + i)^2 = 2i$.
:::

::: solution exr:cx-false-proof
Bước thứ ba, $\sqrt{-1} \cdot \sqrt{-1} = \sqrt{(-1)(-1)}$, là bước sai. Bước này dùng quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ với $a$ và $b$ đều âm, và khi đó quy tắc này sai (@pit:cx-root-product). Giá trị đúng là $\sqrt{-1} \cdot \sqrt{-1} = i \cdot i = -1$.
:::

::: solution exr:cx-cardano-use
$p = 6$ và $q = 6$, nên $\frac{q^2}{4} - \frac{p^3}{27} = 9 - 8 = 1$. Các giá trị của $t$ là $3 + 1 = 4$ và $3 - 1 = 2$, nên $x = \sqrt[3]{4} + \sqrt[3]{2}$. Thử lại: $uv = \sqrt[3]{8} = 2$, nên $3uv = 6$, và $u^3 + v^3 = 4 + 2 = 6$. Theo khai triển của $(u + v)^3$ ở Mục 1, $x^3 = 3uv \cdot x + (u^3 + v^3) = 6x + 6$.
:::

::: solution exr:cx-bombelli-other
$x^3 - 15x - 4 = (x - 4)(x^2 + 4x + 1)$. Phương trình $x^2 + 4x + 1 = 0$ có $D = 16 - 4 = 12$, nên $x = \frac{-4 \pm \sqrt{12}}{2} = -2 \pm \sqrt{3}$. Đó là hai điểm còn lại mà đồ thị ở @fig:cx-opening cắt trục $x$, gần $-3.73$ và $-0.27$.
:::

::: hint exr:cx-associative
Tính $zw$ trước rồi nhân với $u$, sau đó tính $wu$ trước. Mỗi phần của kết quả là tổng của bốn tích, mỗi tích gồm ba chữ cái.
:::

::: solution exr:cx-associative
$zw = (ac - bd) + (ad + bc)i$, nên
$$ (zw)u = (ace - bde - adf - bcf) + (acf - bdf + ade + bce)i. $$
$wu = (ce - df) + (cf + de)i$, nên
$$ z(wu) = (ace - adf - bcf - bde) + (acf + ade + bce - bdf)i. $$
Hai phần thực có cùng bốn số hạng, và hai phần ảo cũng vậy.
:::

::: hint exr:cx-sqrt-general
Ở câu (a), hai phương trình thực là $x^2 - y^2 = a$ và $2xy = b$. Hãy tính $(x^2 + y^2)^2 = (x^2 - y^2)^2 + (2xy)^2$.
:::

::: solution exr:cx-sqrt-general
(a) $(x^2 + y^2)^2 = (x^2 - y^2)^2 + 4x^2 y^2 = a^2 + b^2$. Vì $x^2 + y^2 \ge 0$, ta được $x^2 + y^2 = \sqrt{a^2 + b^2}$.

(b) Cộng và trừ với $x^2 - y^2 = a$:
$$ x^2 = \frac{\sqrt{a^2 + b^2} + a}{2}, \qquad y^2 = \frac{\sqrt{a^2 + b^2} - a}{2}. $$
Vì $b \ne 0$ nên $\sqrt{a^2 + b^2} > |a|$, do đó cả hai số đều dương. Vậy có hai cách chọn $x$, và với mỗi cách chọn, $y = \frac{b}{2x}$ được xác định. Ta được đúng hai căn bậc hai, $x + yi$ và $-x - yi$, và chúng là hai số đối nhau. Mỗi số đó đều là một căn bậc hai: $x$ và $y$ của nó thỏa mãn $2xy = b$, và $x^2 - y^2 = a$ theo hai công thức trên.

(c) Với $3 + 4i$: $\sqrt{9 + 16} = 5$, nên $x^2 = 4$ và $y^2 = 1$. Với $x = 2$, ta được $y = \frac{4}{4} = 1$. Các căn là $\pm(2 + i)$, như trong @ex:cx-sqrt-3-4i.
:::

::: hint exr:cx-complex-coefficients
Hãy đưa về bình phương đủ: $\left(z - \frac{3}{2}\right)^2 = \frac{-3 + 4i}{4}$. Tìm các căn bậc hai của $-3 + 4i$ như trong @ex:cx-sqrt-3-4i.
:::

::: solution exr:cx-complex-coefficients
$z^2 - 3z + (3 - i) = \left(z - \frac{3}{2}\right)^2 - \frac{9}{4} + 3 - i$, nên phương trình là $\left(z - \frac{3}{2}\right)^2 = \frac{-3 + 4i}{4}$. Để $(x + yi)^2 = -3 + 4i$, ta cần $x^2 - y^2 = -3$ và $xy = 2$, nên $x^4 + 3x^2 - 4 = 0$, $(x^2 + 4)(x^2 - 1) = 0$, và các căn là $\pm(1 + 2i)$. Vậy $z - \frac{3}{2} = \pm\frac{1 + 2i}{2}$, và $z = 2 + i$ hoặc $z = 1 - i$. Kiểm tra bằng hệ thức Vieta: tổng hai nghiệm là 3, và $(2 + i)(1 - i) = 2 - 2i + i - i^2 = 3 - i$. Hai nghiệm này không phải là hai số phức liên hợp. Không áp dụng được @thm:cx-quadratic, vì hệ số $3 - i$ không phải là số thực.
:::

::: hint exr:cx-depress
Ở câu (c), chỉ khai triển các số hạng chứa $y^2$. Chúng đến từ $\left(y - \frac{b}{3}\right)^3$ và từ $b\left(y - \frac{b}{3}\right)^2$.
:::

::: solution exr:cx-depress
(a) $(y + 2)^3 - 6(y + 2)^2 + 9(y + 2) - 4 = (y^3 + 6y^2 + 12y + 8) - (6y^2 + 24y + 24) + (9y + 18) - 4 = y^3 - 3y - 2$. Vậy phương trình là $y^3 = 3y + 2$.

(b) $p = 3$ và $q = 2$, nên $\frac{q^2}{4} - \frac{p^3}{27} = 1 - 1 = 0$. Cả hai giá trị của $t$ đều bằng 1, nên $y = 1 + 1 = 2$ và $x = 4$. Thử lại: $64 - 96 + 36 - 4 = 0$.

(c) $\left(y - \frac{b}{3}\right)^3$ có số hạng chứa $y^2$ là $3 \cdot y^2 \cdot \left(-\frac{b}{3}\right) = -by^2$, và $b\left(y - \frac{b}{3}\right)^2$ có số hạng chứa $y^2$ là $by^2$. Các số hạng $cx$ và $d$ không sinh ra $y^2$. Vậy các số hạng chứa $y^2$ triệt tiêu nhau.
:::

::: hint exr:cx-conj-poly
Theo @prop:cx-conj-rules (c), số phức liên hợp của một lũy thừa là lũy thừa của số phức liên hợp. Số phức liên hợp của một số thực là chính số đó.
:::

::: solution exr:cx-conj-poly
(a) Theo @prop:cx-conj-rules (c) và (d), $\overline{z^3} = \overline{z}^3$, $\overline{bz^2} = \overline{b}\,\overline{z}^2 = b\overline{z}^2$, $\overline{cz} = c\overline{z}$ và $\overline{d} = d$. Số phức liên hợp của một tổng là tổng các số phức liên hợp, nên $\overline{p(z)} = \overline{z}^3 + b\overline{z}^2 + c\overline{z} + d = p(\overline{z})$.

(b) Nếu $p(z) = 0$ thì $p(\overline{z}) = \overline{0} = 0$.

(c) $(1 + i)^2 = 2i$ và $(1 + i)^3 = -2 + 2i$, nên $p(1 + i) = (-2 + 2i) - 8i + (6 + 6i) - 4 = 0$. Theo (b), $1 - i$ cũng là một nghiệm. Hai nghiệm này cho nhân tử $(z - 1 - i)(z - 1 + i) = z^2 - 2z + 2$, và $z^3 - 4z^2 + 6z - 4 = (z^2 - 2z + 2)(z - 2)$. Các nghiệm là $1 + i$, $1 - i$ và $2$.
:::

::: hint exr:cx-z-squared-conj
Viết $z = x + yi$ và so sánh các phần: $x^2 - y^2 = x$ và $2xy = -y$. Phương trình thứ hai cho $y = 0$ hoặc $x = -\frac{1}{2}$. Có bốn nghiệm. Ba nghiệm trong số đó sẽ xuất hiện lại ở Chương 10.
:::
