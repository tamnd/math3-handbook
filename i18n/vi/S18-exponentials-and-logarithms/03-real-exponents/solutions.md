---
title: "Lời giải"
source: content/S18-exponentials-and-logarithms/03-real-exponents/solutions.md
source_hash: "fd2ae41d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rexp-order
1. $0.6 < 0.65 < \frac{2}{3}$ và $3 > 1$, nên $3^{0.6} < 3^{0.65} < 3^{2/3}$.
2. Cơ số $0.8$ nhỏ hơn 1 và $\frac{1}{3} < \frac{1}{2}$, nên $0.8^{1/3} > 0.8^{1/2}$.
3. $9^r = 3^{2r} = 3^{-1/2}$, nên $2r = -\frac{1}{2}$ và $r = -\frac{1}{4}$.
4. Đặt $c = b^{1/3}$. Nếu $c \le 1$, thì $c^3 \le 1$. Nhưng $c^3 = b > 1$. Vậy $c > 1$.
:::

::: answer chk:rexp-squeeze
1. $2^{1.7} < 2^{\sqrt{3}} < 2^{1.8}$, tức là $3.249 < 2^{\sqrt{3}} < 3.482$.
2. $9^{1/2} - 1 = 2$ và $\frac{9 - 1}{2} = 4$, và $2 \le 4$.
3. Nhỏ hơn $\frac{3}{10^6} = 0.000003$.
4. Nếu hai số $u < v$ cùng nằm trong mọi khoảng, thì mỗi độ rộng ít nhất bằng $v - u$. Nhưng các độ rộng trở nên nhỏ hơn mọi số dương.
:::

::: answer chk:rexp-laws
1. $5^{\sqrt{3} + 2 - \sqrt{3}} = 5^2 = 25$ và $7^{\sqrt{2} \cdot \sqrt{8}} = 7^{4} = 2401$.
2. $4^{\pi} = 2^{2\pi}$, nên $\frac{4^{\pi}}{2^{\pi}} = 2^{2\pi - \pi} = 2^{\pi}$.
3. $\left(3^{\sqrt{2}}\right)^2 = 3^{2\sqrt{2}}$, theo quy tắc của lũy thừa.
4. Chẳng hạn $1.4143$ và $1.4145$. Vì $1.4143^2 = 2.00024\ldots > 2$, cả hai số đều nằm trên $\sqrt{2}$.
:::

::: answer chk:rexp-bases
1. $\left(\frac{1}{3}\right)^{\pi} = 3^{-\pi}$. Cơ số $\frac{1}{3}$ nhỏ hơn 1 và $\pi > 3$, nên $\left(\frac{1}{3}\right)^{\pi} < \left(\frac{1}{3}\right)^3$.
2. $(0, 1)$ và $(-1, 2)$ nằm trên đồ thị. Điểm $(1, 2)$ thì không, vì $\left(\frac{1}{2}\right)^1 = \frac{1}{2}$.
3. $\sqrt[3]{-2} \approx -1.26$, nằm dưới trục. $\left(\sqrt[3]{-2}\right)^2 \approx 1.59$, nằm trên trục. $(-2)^1 = -2$, nằm dưới trục.
4. Ở gần số mũ $\sqrt{2}$, các lũy thừa của $-3$ với mẫu số lẻ tiến gần tới $3^{\sqrt{2}}$ và tới $-3^{\sqrt{2}}$, nên không có phép kẹp nào. Các quy tắc về số mũ cũng sẽ không còn đúng, như trong @prop:rexp-no-negative.
:::

::: answer chk:rexp-compare
1. $5^{30} = 125^{10}$ và $2^{70} = 128^{10}$, nên $2^{70}$ lớn hơn.
2. $0.5^{-\sqrt{2}} = 2^{\sqrt{2}}$ và $0.5^{-1.5} = 2^{1.5}$. Vì $\sqrt{2} < 1.5$, số $0.5^{-1.5}$ lớn hơn.
3. $\sqrt{2}^{\,2} = 2 = 2^1$, và $\sqrt{2} > 1$, nên $2^{\sqrt{2}}$ lớn hơn.
4. $4 < 5 < 9$ cho $2 < \sqrt{5} < 3$, nên $3^2 < 3^{\sqrt{5}} < 3^3$.
:::

## Bài tập

::: solution exr:rexp-order-list
Các số mũ là $-0.5 < \frac{1}{4} < 0.3 < \frac{1}{3}$, và cơ số 4 lớn hơn 1. Vậy $4^{-0.5} < 4^{1/4} < 4^{0.3} < 4^{1/3}$.
:::

::: solution exr:rexp-order-small
Cơ số nhỏ hơn 1, nên số mũ lớn hơn cho lũy thừa nhỏ hơn: $\left(\frac{2}{3}\right)^{1.5} < \left(\frac{2}{3}\right)^{0.5} < \left(\frac{2}{3}\right)^{0} < \left(\frac{2}{3}\right)^{-1}$.
:::

::: solution exr:rexp-solve-rational
Viết hai vế với cùng một cơ số và dùng @prop:rexp-equal. (a) $2^{2r} = 2^3$, nên $r = \frac{3}{2}$. (b) $3^{3r} = 3^{-1}$, nên $r = -\frac{1}{3}$. (c) $2^{-r} = 2^4$, nên $r = -4$. (d) $10^{2r} = 10^{-3}$, nên $r = -\frac{3}{2}$.
:::

::: solution exr:rexp-squeeze-three
$5^{1.7} \approx 15.43$ và $5^{1.8} \approx 18.12$, với độ rộng $2.69$. Tiếp theo, $5^{1.73} \approx 16.19$ và $5^{1.74} \approx 16.45$, với độ rộng $0.26$.
:::

::: solution exr:rexp-simplify
(a) $4^0 = 1$. (b) $3^{5} = 243$. (c) $\left(\frac{6}{2}\right)^{\pi} = 3^{\pi}$. (d) $2^{(\sqrt{2} + 1)(\sqrt{2} - 1)} = 2^{2 - 1} = 2$.
:::

::: solution exr:rexp-graph-points
$\left(\frac{1}{3}\right)^{-1} = 3$, $\left(\frac{1}{3}\right)^{2} = \frac{1}{9}$ và $\left(\frac{1}{3}\right)^{1/2} = \frac{1}{\sqrt{3}} = \frac{\sqrt{3}}{3}$. Vậy mọi điểm, trừ $(0, 0)$, đều nằm trên đồ thị. Tại 0, giá trị bằng 1.
:::

::: solution exr:rexp-same-exponent
(a) $4^{\sqrt{2}}$, vì $\sqrt{2} > 0$ và $4 > 3$. (b) $0.7^{-\pi}$, vì số mũ âm và $0.7 < 0.8$. (c) $5^{0.3}$, vì cơ số lớn hơn 1 và $0.3 > -0.3$.
:::

::: solution exr:rexp-races
(a) $2^{300} = 8^{100}$ và $3^{200} = 9^{100}$, nên $3^{200}$ lớn hơn. (b) $5^{40} = 25^{20}$ và $3^{60} = 27^{20}$, nên $3^{60}$ lớn hơn. (c) $2^{\sqrt{8}} = 2^{2\sqrt{2}}$ và $4^{\sqrt{2}} = 2^{2\sqrt{2}}$. Chúng bằng nhau.
:::

::: solution exr:rexp-roots-bases
$\sqrt{2}^{\,\sqrt{3}} = 2^{\sqrt{3}/2}$ và $\sqrt{3}^{\,\sqrt{2}} = 3^{\sqrt{2}/2}$. Bình phương của chúng là $2^{\sqrt{3}}$ và $3^{\sqrt{2}}$, và $3^{\sqrt{2}}$ lớn hơn theo @ex:rexp-roots-race. Với các số dương, bình phương lớn hơn thuộc về số lớn hơn. Vậy $\sqrt{3}^{\,\sqrt{2}}$ lớn hơn.
:::

::: solution exr:rexp-bound-check
(a) Với $n = 1, 2, 3, 4$, vế trái là $2$, $0.732$, $0.442$ và $0.316$, còn vế phải là $2$, $1$, $0.667$ và $0.5$. (b) $10^{1/100} - 1 \le \frac{10 - 1}{100} = 0.09$.
:::

::: solution exr:rexp-width
Một hàng có các số mũ $r$ và $s = r + \frac{1}{10^k}$ với $r < 1.5$. Độ rộng của nó là $3^r\left(3^{1/10^k} - 1\right) \le 3^{1.5} \cdot \frac{2}{10^k}$ theo @prop:rexp-root-bound. Vì $3^{1.5} = 3\sqrt{3} < 5.2$, độ rộng nhỏ hơn $\frac{10.4}{10^k} < \frac{11}{10^k}$. Với $k = 5$, số này là $0.00011 < 0.001$, nên 5 chữ số thập phân là đủ.
:::

::: solution exr:rexp-solve-real
Theo @prop:rexp-order-real, hai số mũ khác nhau cho hai lũy thừa khác nhau. (a) $4 \cdot 2^{\sqrt{3}} = 2^{2 + \sqrt{3}}$, nên $x = 2 + \sqrt{3}$. (b) $3^{-x} = 3^{2\sqrt{2}}$, nên $x = -2\sqrt{2}$. (c) $x^2 = 4$, nên $x = 2$ hoặc $x = -2$.
:::

::: solution exr:rexp-base-order
Cho $q = \frac{1}{n}$, và đặt $p = u^{1/n}$ và $w = v^{1/n}$. Nếu $p \ge w$, thì $p^n \ge w^n$, như một tích của $n$ bất đẳng thức giữa các số dương. Điều đó nói rằng $u \ge v$, điều này sai. Vậy $p < w$. Với $q = \frac{m}{n}$, hãy nhân $m$ bản của $p < w$: $u^q = p^m < w^m = v^q$.
:::

::: solution exr:rexp-estimate-pi
$3 < \pi < 3.5$, nên $8 = 2^3 < 2^{\pi} < 2^{3.5} = 8\sqrt{2} < 8 \cdot 1.5 = 12$. Với $3.1 < \pi < 3.2$, ta được $8.57 < 2^{\pi} < 9.19$.
:::

::: solution exr:rexp-minus-27
(a) $\sqrt[3]{-27} = -3$ và $(-3)^2 = 9$. (b) $\sqrt[6]{(-27)^2} = \sqrt[6]{729} = 3$. Số mũ $\frac{1}{3}$ bằng $\frac{2}{6}$, nhưng hai cách đọc cho $-3$ và $3$. Vậy ký hiệu $(-27)^{1/3}$ sẽ có hai giá trị.
:::

::: hint exr:rexp-irrational-power
Gợi ý. Nếu $c$ hữu tỉ, hãy lấy $a = b = \sqrt{2}$. Nếu $c$ vô tỉ, hãy lấy $a = c$ và $b = \sqrt{2}$: khi đó $a^b = \sqrt{2}^{\,\sqrt{2} \cdot \sqrt{2}} = \sqrt{2}^{\,2} = 2$.
:::

::: hint exr:rexp-product-bases
Gợi ý. Với các số hữu tỉ $r \le x \le s$ sao cho $s - r \le \frac{1}{n}$, cả $(ab)^x$ và $a^x b^x$ đều nằm giữa $(ab)^r = a^r b^r$ và $(ab)^s = a^s b^s$. Độ rộng nhiều nhất bằng $(ab)^s \cdot \frac{ab - 1}{n}$ theo @prop:rexp-root-bound.
:::

::: hint exr:rexp-near-zero
Gợi ý. Với $0 \le x \le \frac{1}{n}$, hãy dùng $1 \le 2^x \le 2^{1/n}$ và @prop:rexp-root-bound. Với $x < 0$, hãy dùng $2^x \ge 2^{-1/n} = \frac{1}{2^{1/n}} \ge \frac{n}{n + 1}$.
:::
