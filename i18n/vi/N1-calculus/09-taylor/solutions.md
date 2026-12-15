---
title: Lời giải
source: content/N1-calculus/09-taylor/solutions.md
source_hash: "b3d463fc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tay-polynomial
1. Đặt $f(x) = x^3 - 2x$ và $h = x - 2$. Khi đó $f(2) = 4$, $f'(2) = 3 \cdot 4 - 2 = 10$, $f''(2) = 12$ và $f''' = 6$. Vậy $T_3 = 4 + 10h + 6h^2 + h^3$, và đây chính là $f$, theo @ex:tay-polynomials.
2. Các đạo hàm của $1/x$ tại 1 là $1$, $-1$ và $2$. Vậy $T_2(x) = 1 - (x - 1) + (x - 1)^2$.
3. Với $\cos$, $T_4(x) = 1 - x^2/2 + x^4/24$. Với $1/(1 - x)$, $T_4(x) = 1 + x + x^2 + x^3 + x^4$.
:::

::: answer chk:tay-remainder
1. Ở đây $f''(t) = 2/(1 - t)^3$, nên @eq:tay-lagrange cho $R_1(x) = x^2/(1 - \xi)^3$ với một $\xi$ nào đó giữa 0 và $x$. Phần dư chính xác là $x^2/(1 - x)$. Vậy $(1 - \xi)^3 = 1 - x$, và $\xi = 1 - \sqrt[3]{1 - x}$.
2. Vì $T_3 = T_4$, ta dùng @cor:tay-bound với $n = 4$. Đạo hàm cấp năm là $\cos$, với $|\cos| \le 1$. Vậy sai số không quá $|x|^5/120 \le 1/120$ trên $[-1, 1]$.
3. Khi đó $f^{(n+1)} = 0$, nên $R_n = 0$ và $f = T_n$. Điều này phù hợp với @ex:tay-polynomials.
:::

::: answer chk:tay-bounds
1. Ta cần $3/(n+1)! < 10^{-12}$. Với $n = 14$, chặn là $2.3 \times 10^{-12}$, và với $n = 15$ nó là $1.4 \times 10^{-13}$. Vậy $n = 15$.
2. $T_1(0.02) = 1.01$. Đạo hàm cấp hai là $-\tfrac14 (1 + t)^{-3/2}$, có giá trị tuyệt đối không quá $\tfrac14$ với $t \ge 0$. Vậy sai số không quá $\tfrac18 (0.02)^2 = 5 \times 10^{-5}$, và $\sqrt{1.02} < 1.01$. Giá trị đúng là $1.0099505\ldots$.
3. Nó cho sai số không quá $10^5/120 > 833$. Điều này đúng nhưng vô ích, vì $|\sin 10| \le 1$ và $T_3(10) = 10 - 1000/6 < -156$. Đa thức $T_3$ chỉ là một xấp xỉ tốt ở gần 0.
:::

::: answer chk:tay-extrema
1. $f'(x) = 4x^3 - 4x = 4x(x - 1)(x + 1)$ và $f''(x) = 12x^2 - 4$. Vì $f''(0) = -4$, có một cực đại địa phương tại 0. Vì $f''(\pm 1) = 8$, có các cực tiểu địa phương tại $-1$ và 1.
2. Ta có $\cos 0 = 1$, $\cos'(0) = -\sin 0 = 0$ và $\cos''(0) = -1 \ne 0$. Vậy cấp tiếp xúc là 1.
3. Chẳng hạn $-x^4$, như trong @fig:tay-second-derivative-test.
:::

::: answer chk:tay-little-o
1. Có, cả hai. Vì $|x^2 \sin(1/x)| \le x^2$, thương khi chia cho $x$ không quá $|x|$, dần tới 0, và thương khi chia cho $x^2$ bị chặn bởi 1.
2. $(1 + x)^2/(1 - x) = (1 + 2x + x^2)\big(1 + x + x^2 + o(x^2)\big) = 1 + 3x + 4x^2 + o(x^2)$. Vậy $T_2 = 1 + 3x + 4x^2$.
3. $1/(1 - x) - 1 - x = x^2/(1 - x)$, nên thương là $1/(1 - x)$, và giới hạn bằng 1.
:::

::: answer chk:tay-flat
1. $p_1(u) = 2u^3$, và $p_2(u) = 2u^3 \cdot 2u^3 - u^2 \cdot 6u^2 = 4u^6 - 6u^4$. Vậy $f''(x) = (4x^{-6} - 6x^{-4}) \exp(-1/x^2)$.
2. Không. Các đạo hàm của $\exp(-1/x^2)$ tại 0 bằng 0, nên $g$ có chuỗi Taylor của $\exp$ tại 0. Tại $x = 1$, chuỗi này hội tụ về $e$, nhưng $g(1) = e + 1/e$.
3. Ở đây $R_n(x) = f(x)$ với mọi $n$, một số dương cố định khi $x \ne 0$. Vậy không chặn nào của $R_n(x)$ có thể dần tới 0. Các đạo hàm của $f$ ở gần 0 tăng nhanh theo $n$ đến mức $M/(n+1)!$ không dần tới 0.
:::

## Bài tập

::: solution exr:tay-polynomial-practice
Với $h = x - a$:

1. Các đạo hàm của $x^4$ tại 1 là $1, 4, 12, 24$, nên $T_3 = 1 + 4h + 6h^2 + 4h^3$.
2. Các đạo hàm của $1/x$ tại 1 là $1, -1, 2, -6$, nên $T_3 = 1 - h + h^2 - h^3$.
3. Các đạo hàm của $\sqrt x$ tại 4 là $2$, $\tfrac14$, $-\tfrac1{32}$ và $\tfrac{3}{256}$. Vậy $T_3 = 2 + \tfrac14 h - \tfrac1{64} h^2 + \tfrac1{512} h^3$.
4. Bằng quy nạp, $f^{(k)}(x) = (-1)^k (k + 1)!\, (1 + x)^{-k-2}$, nên $f^{(k)}(0)/k! = (-1)^k (k + 1)$ và $T_3 = 1 - 2x + 3x^2 - 4x^3$.
:::

::: solution exr:tay-cbrt-bound
1. Đặt $f(x) = (1 + x)^{1/3}$. Khi đó $f'(0) = \tfrac13$, $f''(0) = -\tfrac29$ và $T_2(x) = 1 + x/3 - x^2/9$.
2. $f'''(t) = \tfrac{10}{27} (1 + t)^{-8/3}$, không quá $\tfrac{10}{27}$ với $t \ge 0$. Vậy sai số không quá $\tfrac{10}{27 \cdot 6} (0.1)^3 = \tfrac{5}{81} \times 10^{-3} < 6.2 \times 10^{-5}$.
3. $T_2(0.1) = 1.0322222\ldots$, và sai số thực là $5.79 \times 10^{-5}$, nhỏ hơn chặn một chút.
:::

::: solution exr:tay-second-test-practice
1. $f'(x) = 4x^3 - 12x^2 + 8x = 4x(x - 1)(x - 2)$ và $f''(x) = 12x^2 - 24x + 8$. Vậy $f''(0) = 8$, $f''(1) = -4$ và $f''(2) = 8$: cực tiểu địa phương tại 0 và 2, và cực đại địa phương tại 1. Thực ra $f(x) = x^2 (x - 2)^2 \ge 0$.
2. Như trong @ex:tay-second-test: một cực đại địa phương tại $-1$ và một cực tiểu địa phương tại 1.
3. Điểm tới hạn duy nhất là 0, với $f''(0) = 0$, nên tiêu chuẩn không cho câu trả lời. Hàm số tăng ngặt, nên 0 không phải là điểm cực trị.
4. Lại có $f''(0) = 0$ và tiêu chuẩn không cho câu trả lời. Ở đây 0 là điểm cực tiểu, vì $x^4 \ge 0$.
:::

::: solution exr:tay-o-practice
1. Đúng: $(x^3 + x^4)/x^2 = x + x^2 \to 0$.
2. Sai: $x^2/x^3 = 1/x$ không bị chặn ở gần 0.
3. Đúng: $|1/(1 + x)| \le 2$ khi $|x| \le \tfrac12$.
4. Đúng: $|x|^{3/2}/|x| = |x|^{1/2} \to 0$.
5. Nói chung là sai. Hàm $|x|^{5/2}$ là $o(x^2)$ nhưng không phải $o(x^3)$. Quy tắc đúng là $o(x^2) + o(x^3) = o(x^2)$.
:::

::: solution exr:tay-sin-cubic
1. Các đa thức Taylor của $\sin$ tại 0 thỏa mãn $T_3 = T_4 = x - x^3/6$, và đạo hàm cấp năm là $\cos$, với $|\cos| \le 1$. Theo @cor:tay-bound với $n = 4$, sai số không quá $|x|^5/120 \le 0.5^5/120 = 2.604 \times 10^{-4}$.
2. $T_3(0.5) = 0.4791667$, nên sai số thực là $2.589 \times 10^{-4}$. Chặn rất sát, vì $\cos$ gần 1 trên $[0, 0.5]$.
3. Số hạng bậc 4 bằng 0, nên $T_3 = T_4$ và ta có thể dùng $R_4$. Phần dư $R_3$ với chặn $|\sin| \le 1$ cho đạo hàm cấp bốn chỉ cho $0.5^4/24 = 2.6 \times 10^{-3}$, lớn gấp mười lần.
:::

::: solution exr:tay-limits
1. $\sin x = x - x^3/6 + o(x^3)$, nên thương bằng $-\tfrac16 + o(x^3)/x^3 \to -\tfrac16$.
2. $\cos x = 1 - x^2/2 + o(x^2)$, nên giới hạn bằng $\tfrac12$.
3. $\exp(x) = 1 + x + x^2/2 + o(x^2)$, nên giới hạn bằng $\tfrac12$.
4. Theo @exr:tay-cbrt-bound, $\sqrt[3]{1 + x} = 1 + x/3 - x^2/9 + o(x^2)$, nên giới hạn bằng $-\tfrac19$.
:::

::: solution exr:tay-derivatives-from-series
1. Theo @ex:tay-uniqueness với $m = 5$, $T_{11} = 1 - x^2 + x^4 - x^6 + x^8 - x^{10}$. Hệ số của $x^{10}$ là $f^{(10)}(0)/10! = -1$, nên $f^{(10)}(0) = -10! = -3628800$. Hệ số của $x^{11}$ bằng 0, nên $f^{(11)}(0) = 0$.
2. Với $u = x^3$ trong tổng hình học, $g(x) = x^2 + x^5 + x^8 + x^{11}/(1 - x^3)$. Số hạng cuối là $o(x^9)$, nên $T_9 = x^2 + x^5 + x^8$ theo @prop:taylor-uniqueness. Hệ số của $x^8$ bằng 1, nên $g^{(8)}(0) = 8! = 40320$.
:::

::: solution exr:tay-inequalities
1. Theo @thm:taylor-lagrange với $n = 1$ tại 0, $\exp(x) = 1 + x + \exp(\xi) x^2/2$. Số hạng cuối dương khi $x \ne 0$.
2. Với $n = 1$ cho $\cos$ tại 0, $\cos x = 1 - \cos(\xi) x^2/2$. Vì $\cos \xi \le 1$, biểu thức này không nhỏ hơn $1 - x^2/2$.
3. Với $n = 2$ cho $\sin$ tại 0, $T_2(x) = x$ và đạo hàm cấp ba là $-\cos$. Vậy $\sin x = x - \cos(\xi) x^3/6 \ge x - x^3/6$ với $x \ge 0$, vì $\cos \xi \le 1$.
:::

::: solution exr:tay-compute-e
Bằng Python:

```python
from fractions import Fraction
from math import factorial

n = 0
while Fraction(3, factorial(n + 1)) >= Fraction(1, 10**51):
    n += 1
s = sum(Fraction(1, factorial(k)) for k in range(n + 1))
hi = s + Fraction(3, factorial(n + 1))
digits = lambda q: str(q.numerator * 10**55 // q.denominator)
print(n, digits(s), digits(hi))
```

Vòng lặp dừng tại $n = 42$. Hai số trùng nhau ở 51 chữ số thập phân đầu tiên, và do đó
$$ e = 2.71828182845904523536028747135266249775724709369995\ldots $$
với 50 chữ số thập phân đã được chứng minh. Với phần 4: một sai số nhỏ hơn $10^{-50}$ không quyết định được chữ số thập phân thứ 50 khi các chữ số sau nó gần với $000\ldots$ hoặc $999\ldots$. Với $n = 41$, chặn dưới và chặn trên khác nhau ở chữ số thập phân thứ 50. Vậy ta phải kiểm tra rằng hai chặn có chung các chữ số.
:::

::: hint exr:tay-higher-test
Theo @thm:taylor-peano, $f(x) - f(c) = \big(f^{(n)}(c)/n!\big) (x - c)^n + o\big((x - c)^n\big)$. Chọn $\delta$ sao cho số hạng $o\big((x - c)^n\big)$ có giá trị tuyệt đối nhỏ hơn một nửa số hạng thứ nhất. Khi đó $f(x) - f(c)$ cùng dấu với $f^{(n)}(c) (x - c)^n$ khi $0 < |x - c| < \delta$. Với phần 4, $x^5 - x^4$ có $f^{(4)}(0) = -24$, một cực đại địa phương, và $x^3 + x^5$ có $f'''(0) = 6$, không có cực trị.
:::

::: hint exr:tay-e-irrational
Với phần 1, $n!/k!$ là một số nguyên khi $k \le n$. Với phần 2, nhân @eq:tay-e-error với $n!$. Với phần 3, $n!\, e = n!\, p/q$ là một số nguyên vì $q \le n$. Vậy $n!(e - s_n)$ là một số nguyên trong khoảng $(0, 3/(n + 1))$, và $3/(n + 1) \le 1$ khi $n \ge 2$.
:::

::: hint exr:tay-log-series
Với phần 2, dạng Lagrange cho $|R_n(x)| = |x|^{n+1}/\big((n + 1)(1 + \xi)^{n+1}\big) \le 1/(n + 1)$. Với phần 3, điểm $\xi$ có thể nằm gần $-0.9$, và khi đó chặn vào khoảng $9^{n+1}/(n + 1)$. Với phần 4, dạng Cauchy cho $|R_n(x)| = |x| \big((\xi - x)/(1 + \xi)\big)^n/(1 + \xi)$ với $x < \xi < 0$. Chứng tỏ rằng $(\xi - x)/(1 + \xi) \le |x|$, và dùng $1 + \xi > 1 + x$.
:::

::: hint exr:tay-bump
Với phần 1, chứng minh bằng quy nạp rằng $g^{(k)}(x) = q_k(1/x) \exp(-1/x)$ với $x > 0$, với các đa thức $q_k$, và dùng $\exp(s) > s^m/m!$ với $s = 1/x$. Với $x < 0$, mọi đạo hàm đều bằng 0. Với phần 2, dùng quy tắc tích và quy tắc dây chuyền. Với phần 3, mẫu số dương tại mọi điểm, vì $x > 0$ hoặc $1 - x > 0$. Dùng quy tắc thương.
:::

::: hint exr:tay-borel
Gọi $H$ là hàm của @exr:tay-bump, và đặt $\varphi(x) = H(2 - 2|x|)$. Khi đó $\varphi$ trơn, $\varphi = 1$ trên $[-\tfrac12, \tfrac12]$, và $\varphi = 0$ bên ngoài $(-1, 1)$. Đặt $f_k(x) = a_k \varphi(\lambda_k x) x^k/k!$. Khi đó $f_k^{(j)}(0)$ bằng $a_k$ khi $j = k$ và bằng 0 khi $j \ne k$. Chọn $\lambda_k$ đủ lớn để $|f_k^{(j)}(x)| \le 2^{-k}$ với mọi $x$ và mọi $j < k$. Khi đó $f = \sum_k f_k$ và các chuỗi đạo hàm của nó hội tụ đều. Chương 14 chứng minh rằng $f$ trơn và ta có thể lấy đạo hàm từng số hạng.
:::
