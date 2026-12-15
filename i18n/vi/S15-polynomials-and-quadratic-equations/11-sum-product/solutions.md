---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/solutions.md
source_hash: "fb458684"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vieta-formulas
1. (a) $D = 81 - 56 = 25 > 0$: tổng là 9 và tích là 14. (b) $D = 16 + 48 = 64 > 0$: tổng là $-1$ và tích là $-\frac34$. (c) $D = 4 - 20 < 0$: không có nghiệm, nên không có tổng và không có tích.
2. Tích các nghiệm là $-10$, nên nghiệm còn lại là $-10 \div 5 = -2$. Kiểm tra: $5 + (-2) = 3$.
3. $D = 9 + 16 = 25$, và các nghiệm là $\frac{3 \pm 5}{4}$, tức là $2$ và $-\frac12$. Vậy $2x^2 - 3x - 2 = 2(x - 2)\left(x + \frac12\right) = (x - 2)(2x + 1)$.
4. Theo hiệu hai bình phương, $(x - 3 - \sqrt2)(x - 3 + \sqrt2) = (x - 3)^2 - 2 = x^2 - 6x + 7$. Hoặc: các nghiệm của $x^2 - 6x + 7 = 0$ là $3 \pm \sqrt2$; dùng @thm:vieta-factor.
:::

::: answer chk:vieta-two-numbers
1. (a) $t^2 - 11t + 30 = 0$: các số 5 và 6. (b) $t^2 + 3t - 10 = 0$: các số 2 và $-5$. (c) $S^2 = 36 < 40 = 4P$: không có hai số như vậy.
2. (a) $3$ và $4$ (b) $4$ và $-5$ (c) $-2$ và $-7$.
3. Tổng là $\frac16$ và tích là $-\frac16$. Vậy $x^2 - \frac16 x - \frac16 = 0$, hay $6x^2 - x - 1 = 0$.
4. Các cạnh có tổng 13 và tích 40: $t^2 - 13t + 40 = 0$ cho 5 và 8.
:::

::: answer chk:vieta-symmetric
1. (a) Đối xứng. (b) Không đối xứng: phép đổi chỗ cho $s^2 - r^2$. (c) Đối xứng. (d) Không đối xứng.
2. $D = 36 - 16 = 20 > 0$, $S = 6$, $P = 4$. Vậy $r^2 + s^2 = 36 - 8 = 28$, $\frac1r + \frac1s = \frac64 = \frac32$, và $|r - s| = \sqrt{20} = 2\sqrt5$.
3. $(r + 1)(s + 1) = rs + r + s + 1 = P + S + 1$.
4. $D = 5 > 0$, $S = 3$, $P = 1$. Khi đó $p_2 = 9 - 2 = 7$, $p_3 = 3 \cdot 7 - 3 = 18$, $p_4 = 3 \cdot 18 - 7 = 47$.
:::

::: answer chk:vieta-signs
1. (a) $D = 64 - 20 > 0$, $S = 8$, $P = 5$: hai nghiệm dương. (b) $D = 81 - 32 > 0$, $S < 0$, $P > 0$: hai nghiệm âm. (c) $P = -\frac72 < 0$: hai nghiệm trái dấu. (d) $D = 9 - 16 < 0$: không có nghiệm.
2. (a) $3 - 7 + 4 = 0$: các nghiệm là $1$ và $\frac43$. (b) $4 - 3 - 1 = 0$: các nghiệm là $-1$ và $\frac14$.
3. Tổng phải là $2$, nhưng $-5 + 3 = -2$. Tích $-15$ là đúng. Các nghiệm là $5$ và $-3$.
:::

::: answer chk:vieta-parameter
1. $4 + 10 + q = 0$ cho $q = -14$. Tổng các nghiệm là 5, nên nghiệm còn lại là 7. Kiểm tra: $-2 \cdot 7 = -14$.
2. Gọi các nghiệm là $s$ và $3s$. Khi đó $4s = 12$, nên các nghiệm là 3 và 9, và $k = 27$.
3. Trái dấu: $P = m < 0$. Hai nghiệm dương phân biệt: $D' = 1 - m > 0$, $S = 2 > 0$ và $P = m > 0$, nên $0 < m < 1$.
4. $D' = m^2 - (m^2 - 4) = 4 > 0$ với mọi $m$. Khi đó $r^2 + s^2 = 4m^2 - 2(m^2 - 4) = 2m^2 + 8 = 26$, nên $m = 3$ hoặc $m = -3$. Cả hai giá trị đều thỏa mãn.
:::

## Bài tập

::: solution exr:vieta-read
(a) $D = 9$: tổng 7, tích 10. (b) $D = 25 + 24 = 49$: tổng $-\frac52$, tích $-\frac32$. (c) $D = 16 + 4 = 20$: tổng $-4$, tích $-1$. (d) $D = 1 - 24 < 0$: không có nghiệm.
:::

::: solution exr:vieta-mental
(a) $3$ và $5$ (b) $4$ và $-7$ (c) $6$ và $-5$ (d) $-3$ và $-8$.
:::

::: solution exr:vieta-other-root
(a) Tích là 18, nên nghiệm còn lại là 9. (b) $16 + 6 - 22 = 0$. Tích là $-\frac{22}{4} = -\frac{11}{2}$, nên nghiệm còn lại là $-\frac{11}{4}$. Kiểm tra: $2 - \frac{11}{4} = -\frac34 = -\frac{b}{a}$.
:::

::: solution exr:vieta-build
(a) $x^2 + 5x - 36 = 0$ (b) $x^2 - \frac72 x + \frac32 = 0$, hay $2x^2 - 7x + 3 = 0$ (c) tổng 6, tích $9 - 2 = 7$: $x^2 - 6x + 7 = 0$ (d) tổng $-\frac23$, tích $\frac19$: $9x^2 + 6x + 1 = 0$.
:::

::: solution exr:vieta-numbers
(a) 5 và 8. (b) $3 + \sqrt2$ và $3 - \sqrt2$. (c) $16 < 20$: không có. (d) $3$ và $-4$.
:::

::: solution exr:vieta-one-root
(a) $7 - 9 + 2 = 0$: các nghiệm là $1$ và $\frac27$. (b) $3 - 5 + 2 = 0$: các nghiệm là $-1$ và $-\frac23$. (c) $1 - 2027 + 2026 = 0$: các nghiệm là $1$ và $2026$. (d) $5 - 4 - 1 = 0$: các nghiệm là $-1$ và $\frac15$.
:::

::: solution exr:vieta-symmetric
$D = 9 + 20 = 29 > 0$, $S = 3$, $P = -5$. (a) $9 + 10 = 19$ (b) $-\frac35$ (c) $9 + 20 = 29$ (d) $27 - 3(-5)(3) = 72$ (e) $\frac{19}{-5} = -\frac{19}{5}$.
:::

::: solution exr:vieta-new-equation
$D = 8 > 0$, $S = 4$, $P = 2$. (a) Tổng $S + 2 = 6$, tích $P + S + 1 = 7$: $t^2 - 6t + 7 = 0$. (b) Tổng $\frac{S}{P} = 2$, tích $\frac1P = \frac12$: $2t^2 - 4t + 1 = 0$. (c) Tổng $S^2 - 2P = 12$, tích $P^2 = 4$: $t^2 - 12t + 4 = 0$.
:::

::: solution exr:vieta-signs
(a) $D = 81 - 52 = 29 > 0$, $S = 9$, $P = 13$: hai nghiệm dương. (b) $D = 49 - 32 = 17 > 0$, $S = -\frac72$, $P = 2$: hai nghiệm âm. (c) $P = -\frac95 < 0$: trái dấu. Tổng $\frac25$ là số dương, nên nghiệm dương ở xa 0 hơn. (d) $D = 4 - 20 < 0$: không có nghiệm.
:::

::: solution exr:vieta-rectangle
(a) Các cạnh có tổng 25 và tích 150. Phương trình $t^2 - 25t + 150 = 0$ có các nghiệm 10 và 15: các cạnh là 10 cm và 15 cm. (b) Không. Các cạnh sẽ có tổng 10 và tích 30, nhưng $10^2 = 100 < 120 = 4 \cdot 30$. Ngoài ra, theo @prop:mm-square-largest, một hình chữ nhật có chu vi 20 cm có diện tích nhiều nhất là 25 cm$^2$.
:::

::: solution exr:vieta-error
Lan: tổng $3 + \frac13 = \frac{10}{3}$ và tích $1$ khớp với $\frac{10}{3}$ và $\frac33$. Lan đúng. Minh: tích $-21$ là đúng, nhưng tổng $7 - 3 = 4$ phải là $-4$. Các nghiệm là $-7$ và $3$.
:::

::: solution exr:vieta-parameter-root
Thay $x = -\frac32$: $\frac92 - \frac32 m - 6 = 0$, nên $m = -1$. Tích các nghiệm là $-3$, nên nghiệm còn lại là $-3 \div \left(-\frac32\right) = 2$. Kiểm tra: $-\frac32 + 2 = \frac12 = -\frac{m}{2}$.
:::

::: solution exr:vieta-twice
(a) Các nghiệm $s$ và $2s$ có tổng $3s = 9$, nên chúng là 3 và 6, và $k = 18$. (b) $(r - s)^2 = S^2 - 4P = 81 - 4k = 25$, nên $k = 14$. Các nghiệm là 7 và 2.
:::

::: solution exr:vieta-babylon
(a) Chiều dài là 12 và chiều rộng là 5, và $12 \cdot 5 = 60$. (b) $w(w + 7) = w^2 + 7w = (w + 3.5)^2 - 3.5^2$. Vậy $(w + 3.5)^2 = 60 + 12.25 = 72.25$, và $w + 3.5 = 8.5$ (một độ dài là số dương). Chiều dài là $w + 7 = 8.5 + 3.5$, và chiều rộng là $w = 8.5 - 3.5$. Trong hình, một nửa của dải chuyển lên trên, và hình vuông cạnh 3.5 lấp đầy góc. (c) $l$ và $-w$ là các nghiệm của $t^2 - 7t - 60 = 0$, đó là 12 và $-5$.
:::

::: hint exr:vieta-power-sums
(a) Dùng @prop:vieta-power-sums với $S = 1$ và $P = -1$. Các giá trị là $1, 3, 4, 7, 11, 18, 29, 47$. (b) $s = \frac{1 - \sqrt5}{2}$, và $2 < \sqrt5 < 3$. (c) $r^8 = 47 - s^8$, và $0 < s^8 < 1$; thực ra $s^8 \approx 0.02$. Số nguyên gần nhất là 47.
:::

::: hint exr:vieta-relation
$S = 2m + 2$ và $P = m^2 + 3$. Từ hệ thức thứ nhất, $m = \frac{S}{2} - 1$. Thay vào hệ thức thứ hai: $4P = (S - 2)^2 + 12$, tức là $4rs = (r + s - 2)^2 + 12$. Với $m = 2$: $rs = 7$ và $r + s = 6$, và $28 = 16 + 12$.
:::

::: hint exr:vieta-positive-roots
Bạn cần $m \ne 1$, $D' = 1 - (m - 1)(m + 3) = 4 - 2m - m^2 > 0$, $S = -\frac{2}{m - 1} > 0$ và $P = \frac{m + 3}{m - 1} > 0$. Điều kiện thứ nhất cho $-1 - \sqrt5 < m < -1 + \sqrt5$. Điều kiện thứ hai cho $m < 1$. Điều kiện thứ ba cho $m < -3$ hoặc $m > 1$. Kết hợp lại: $-1 - \sqrt5 < m < -3$.
:::

::: hint exr:vieta-integer-roots
$r + s = a$ và $rs = 2a$, nên $rs - 2r - 2s + 4 = 4$, tức là $(r - 2)(s - 2) = 4$. Các cặp ước nguyên của 4 cho $(r, s) = (3, 6), (4, 4), (1, -2), (0, 0)$ và các cặp đó với thứ tự đổi chỗ. Vậy $a = 9, 8, -1, 0$.
:::

::: hint exr:vieta-common-root
Trừ hai phương trình: $(m - 1)x + (1 - m) = 0$, nên $(m - 1)(x - 1) = 0$. Nếu $m = 1$, cả hai phương trình là $x^2 + x + 1 = 0$, phương trình này không có nghiệm. Nếu không, nghiệm chung là $x = 1$, và $1 + m + 1 = 0$ cho $m = -2$. Kiểm tra: $x^2 - 2x + 1 = (x - 1)^2$ và $x^2 + x - 2 = (x - 1)(x + 2)$.
:::

::: hint exr:vieta-cubic
(a) $(x - r)(x - s)(x - q) = x^3 - (r + s + q)x^2 + (rs + rq + sq)x - rsq$. Hai đa thức bằng nhau với mọi $x$ thì có cùng các hệ số (S17 chứng minh điều này); hãy so sánh chúng. (b) $1 + 2 + 3 = 6$, $2 + 3 + 6 = 11$, $1 \cdot 2 \cdot 3 = 6$. (c) Bình phương $r + s + q$. (d) Ở đây $b^2 - 2c = 9 - 10 = -1$. Nhưng một tổng các bình phương của các số thực không bao giờ âm.
:::
