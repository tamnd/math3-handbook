---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/solutions.md
source_hash: "3c88d4e3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:poly-monomials
1. $-x^4$ là một đơn thức bậc 4. $\frac{x}{5} = \frac{1}{5}x$ là một đơn thức bậc 1. $\sqrt{3}\,x^2$ là một đơn thức bậc 2. $\frac{5}{x} = 5x^{-1}$ không phải là đơn thức, và $x^2 - 1$ là tổng của hai đơn thức.
2. $7x^2y^5$ có bậc $2 + 5 = 7$, và $-y$ có bậc 1.
3. $\left(-3x^2\right)\left(4x^5\right) = -12x^7$, $\left(2x^3\right)^3 = 8x^9$ và $\frac{15x^6}{5x^2} = 3x^4$.
4. $6x^3 - 2x^3 + x^3 = 5x^3$. Tổng $6x^3 + 2x^2$ không có dạng ngắn hơn, vì các đơn thức không đồng dạng.
:::

::: answer chk:poly-polynomials
1. $4 - x + 3x^2 - 2x^2 + x = x^2 + 4$. Bậc là 2, hệ số cao nhất là 1, và hạng tử tự do là 4.
2. $\frac{x^2 - 4}{2} = \frac{1}{2}x^2 - 2$ là một đa thức. $\frac{2}{x^2 - 4}$ thì không, vì chữ nằm ở mẫu.
3. Với mọi $k \ne 1$. Với $k = 1$, đa thức là $3x - 2$, là đa thức bậc nhất.
4. $p(0) = 5$, $p(2) = 8 - 4 + 5 = 9$ và $p(-1) = -1 + 2 + 5 = 6$.
:::

::: answer chk:poly-adding
1. Tổng là $4x^3 + x^2 - 3$. Hiệu là $4x^3 - x + 2 - x^2 - x + 5 = 4x^3 - x^2 - 2x + 7$.
2. Dấu trừ phải đổi dấu cả ba hạng tử của $2x^2 - x + 1$: $x^2 - 3x - 2x^2 + x - 1 = -x^2 - 2x - 1$.
3. Bậc bất kì từ 0 đến 5, hoặc $p + q = 0$. Bậc là 5, trừ khi tổng các hệ số cao nhất bằng 0.
4. $q = (x + 4) - \left(3x^2 - x\right) = -3x^2 + 2x + 4$.
:::

::: answer chk:poly-multiplying
1. $-4x^3 + 12x^2 - 8x$ và $2x^2 + 6x - 5x - 15 = 2x^2 + x - 15$.
2. Sáu ô là $x^3$, $x^2$, $-x^2$, $-x$, $2x$ và $2$. Tích là $x^3 + x + 2$.
3. Bậc là $3 + 2 = 5$, hệ số cao nhất là $2 \cdot 3 = 6$, và hạng tử tự do là $(-1) \cdot 5 = -5$.
4. Có: $(x - 1)(x + 1) = x^2 + x - x - 1 = x^2 - 1$.
:::

::: answer chk:poly-place-value
1. $4x^3 + 0x^2 + 2x + 7 = 4x^3 + 2x + 7$.
2. $(x + 4)(x + 5) = x^2 + 9x + 20$. Tại $x = 10$: $14 \cdot 15 = 100 + 90 + 20 = 210$.
3. Tại $x = 1$: $(-1) \cdot 7 = -7$ và $1 - 8 = -7$. Tại $x = -1$: $(-3) \cdot 3 = -9$ và $-1 - 8 = -9$. Cả hai phép kiểm tra đều thành công.
4. Tổng các chữ số là 21, và 21 chia cho 9 dư 3. Vậy 123456 chia cho 9 dư 3.
:::

## Bài tập

::: solution exr:poly-classify
(a) Một đa thức bậc 3 với hệ số cao nhất 5. (b) $\frac{1}{4}x + 1$ là một đa thức bậc 1 với hệ số cao nhất $\frac{1}{4}$. (c) Không phải đa thức: $\frac{4}{x} = 4x^{-1}$. (d) Không phải đa thức: $2^x$ có chữ ở số mũ. (e) Một đa thức bậc 2 với hệ số cao nhất $\sqrt{5}$. (f) $(x + 1) - x = 1$ là một đa thức bậc 0 với hệ số cao nhất 1.
:::

::: solution exr:poly-standard
(a) $x^2 - 6x + 7$: bậc 2, hệ số cao nhất 1, hạng tử tự do 7.

(b) $-x^4 + 5$: bậc 4, hệ số cao nhất $-1$, hạng tử tự do 5.

(c) $x^2 - 6x + 9$: bậc 2, hệ số cao nhất 1, hạng tử tự do 9.

(d) $2x^3 - 3x^3 + x = -x^3 + x$: bậc 3, hệ số cao nhất $-1$, hạng tử tự do 0.
:::

::: solution exr:poly-values
$p(0) = -3$, $p(1) = 2 - 1 + 4 - 3 = 2$, $p(-1) = -2 - 1 - 4 - 3 = -10$, $p(2) = 16 - 4 + 8 - 3 = 17$ và $p\!\left(\frac{1}{2}\right) = \frac{1}{4} - \frac{1}{4} + 2 - 3 = -1$. Dạng lồng nhau là $\left((2x - 1)x + 4\right)x - 3$. Tại $x = 2$: $2 \cdot 2 - 1 = 3$, rồi $3 \cdot 2 + 4 = 10$, rồi $10 \cdot 2 - 3 = 17$.
:::

::: solution exr:poly-add-subtract
$p + q = 4x^2 + 2x - 5$. $p - q = 3x^2 - 2x + 1 - x^2 - 4x + 6 = 2x^2 - 6x + 7$. $q - p = -(p - q) = -2x^2 + 6x - 7$. $2p - 3q = 6x^2 - 4x + 2 - 3x^2 - 12x + 18 = 3x^2 - 16x + 20$.
:::

::: solution exr:poly-multiply
(a) $-6x^4 + 3x^3 - 15x^2$.

(b) $x^2 - 2x + 7x - 14 = x^2 + 5x - 14$.

(c) $8x^2 - 4x - 6x + 3 = 8x^2 - 10x + 3$.

(d) Chín ô cho $x^4 + x^3 - x^2 - 3x^3 - 3x^2 + 3x + 2x^2 + 2x - 2 = x^4 - 2x^3 - 2x^2 + 5x - 2$.

(e) $x^5 + 3x^3 - x^3 - 3x + 2x^2 + 6 = x^5 + 2x^3 + 2x^2 - 3x + 6$.
:::

::: solution exr:poly-degree-quick
Theo @prop:poly-degree-product, và vì hạng tử tự do của một tích là tích của các hạng tử tự do:

(a) bậc 3, hệ số cao nhất 6, hạng tử tự do $-5$.

(b) bậc 10, hệ số cao nhất 1, hạng tử tự do 1.

(c) $(1 - x)^3$ có bậc 3 và hệ số cao nhất $(-1)^3 = -1$. Vậy tích có bậc 5, hệ số cao nhất $-2$ và hạng tử tự do $1 \cdot 3 = 3$.

(d) bậc 4, hệ số cao nhất 1, hạng tử tự do 0.
:::

::: solution exr:poly-box
(a) Đáy là $40 - 2x$ nhân $25 - 2x$ và chiều cao là $x$. Trước hết $(40 - 2x)(25 - 2x) = 1000 - 80x - 50x + 4x^2 = 4x^2 - 130x + 1000$. Khi đó $V = x\left(4x^2 - 130x + 1000\right) = 4x^3 - 130x^2 + 1000x$.

(b) Mọi độ dài phải dương: $x > 0$ và $25 - 2x > 0$. Vậy $0 < x < 12.5$.

(c) $V(2) = 1512$, $V(4) = 2176$, $V(5) = 2250$, $V(6) = 2184$ và $V(8) = 1728$. Trong các cách cắt này, $x = 5$ cho chiếc hộp lớn nhất, với $2250$ cm³.
:::

::: solution exr:poly-frame
Kể cả khung, bức ảnh rộng $x + 6$ cm và cao $x + 2 + 3 = x + 5$ cm. Diện tích của khung là
$$ (x + 6)(x + 5) - x(x + 2) = x^2 + 11x + 30 - x^2 - 2x = 9x + 30 \text{ cm}^2. $$
Bậc là 1. Cả hai diện tích đều là đa thức bậc hai với hệ số cao nhất 1, nên các hạng tử $x^2$ triệt tiêu nhau (@prop:poly-degree-sum).
:::

::: solution exr:poly-error
(a) Tích thứ hai phải được trừ đi như một khối: $-(x^2 - x - 6) = -x^2 + x + 6$. Kết quả đúng là $2x^2 - 7x - 4 - x^2 + x + 6 = x^2 - 6x + 2$.

(b) $\left(3x^2\right)^2 = 9x^4$ và $2x \cdot 4x = 8x^2$. Kết quả đúng là $9x^4 + 8x^2$.

(c) Tổng là $6$, nên bậc của nó là 0. Các hệ số cao nhất 1 và $-1$ có tổng bằng 0.
:::

::: solution exr:poly-compare
(a) $(x + 3)(ax + b) = ax^2 + (3a + b)x + 3b$. Ta so sánh các hệ số: $a = 2$, $3b = -3$ và $3a + b = 5$. Vậy $a = 2$ và $b = -1$, và phương trình thứ ba được thỏa mãn: $6 - 1 = 5$. Số $c$ không xuất hiện.

(b) $(x - 1)\left(x^2 + ax + b\right) = x^3 + (a - 1)x^2 + (b - a)x - b$. Ta so sánh các hệ số với $x^3 + c$: $a - 1 = 0$, $b - a = 0$ và $-b = c$. Vậy $a = 1$, $b = 1$ và $c = -1$.
:::

::: solution exr:poly-three
(a) $(x + 1)(x + 2) = x^2 + 3x + 2$, và $\left(x^2 + 3x + 2\right)(x + 3) = x^3 + 6x^2 + 11x + 6$.

(b) Một tích của bốn thừa số cho $x^2$ khi ta lấy $x$ từ hai thừa số và lấy số từ hai thừa số còn lại. Các số của hai thừa số còn lại được nhân với nhau. Vậy hệ số là tổng các tích của hai trong bốn số 1, 2, 3, 4: $1 \cdot 2 + 1 \cdot 3 + 1 \cdot 4 + 2 \cdot 3 + 2 \cdot 4 + 3 \cdot 4 = 35$.
:::

::: solution exr:poly-mental
$(2x + 7)(3x + 8) = 6x^2 + 37x + 56$. Nhớ tại $x = 10$: $6x^2 + 42x + 6$, rồi $10x^2 + 2x + 6$. Vậy $27 \cdot 38 = 1026$. Phép thử với số 9: 27 chia cho 9 dư 0, nên tích phải chia cho 9 dư 0, và $1 + 0 + 2 + 6 = 9$ chia cho 9 dư 0.

$\left(x^2 + 3\right)\left(x^2 + 7\right) = x^4 + 10x^2 + 21$. Nhớ: $x^4 + 10x^2 + 2x + 1$, rồi $x^4 + x^3 + 0x^2 + 2x + 1$. Vậy $103 \cdot 107 = 11021$. Phép thử với số 9: $4 \cdot 8 = 32$ chia cho 9 dư 5, và $1 + 1 + 0 + 2 + 1 = 5$.
:::

::: solution exr:poly-check
(a) Các phép thử tại $x = 1$ ($4 \cdot 7 = 28$) và $x = -1$ ($2 \cdot 13 = 26$) đều thành công. Phép khai triển là đúng: bảng cho $x^3 - 3x^2 + 9x + 3x^2 - 9x + 27 = x^3 + 27$.

(b) Tại $x = 1$: $1$ và $3$. Vậy nó sai. Tích đúng là $4x^2 - 4x + 1$.

(c) Các phép thử tại $x = 1$ (cả hai vế bằng 0) và $x = 2$ ($1 \cdot 4 \cdot (-1) = -4$ và $8 - 8 - 10 + 6 = -4$) đều thành công. Phép khai triển là đúng: $(x^2 + x - 2)(x - 3) = x^3 - 2x^2 - 5x + 6$.
:::

::: solution exr:poly-degree-question
$p + q$ và $p - q$ có bậc 4, theo @prop:poly-degree-sum, vì $4 \ne 2$. $pq$ có bậc $4 + 2 = 6$ và $p^2 = pp$ có bậc $4 + 4 = 8$, theo @prop:poly-degree-product. Không có trường hợp nào khác.
:::

::: hint exr:poly-equal-quadratic
Xét $d = p - q$. Nó có giá trị 0 tại mọi số. Nếu $d \ne 0$ thì bậc của nó là 0, 1 hoặc 2 (@prop:poly-degree-sum). Hãy chứng tỏ rằng trong mỗi trường hợp, $d$ có giá trị 0 tại nhiều nhất hai số. Vậy $d = 0$, và mọi hệ số của nó bằng 0.
:::

::: hint exr:poly-four-consecutive
(a) Các kết quả là 25, 121 và 361. (b) Khai triển cả hai vế. Ở vế trái, hãy nhân $n(n + 3) = n^2 + 3n$ và $(n + 1)(n + 2) = n^2 + 3n + 2$ trước. Cả hai vế đều bằng $n^4 + 6n^3 + 11n^2 + 6n + 1$.
:::

::: hint exr:poly-eleven
(a) $10 = 11 - 1$. Xét $10^k - (-1)^k$, và viết $10^{k+1} - (-1)^{k+1} = 10\left(10^k - (-1)^k\right) + 11 \cdot (-1)^k$. (b) $N = p(10)$ và tổng đan dấu là $p(-1)$, nên $N - p(-1)$ là một tổng các hạng tử $a_k\left(10^k - (-1)^k\right)$. (c) $2 - 8 + 0 - 8 + 1 - 9 = -22$ chia hết cho 11, nên 918082 chia hết cho 11. Thật vậy, $918082 = 11 \cdot 83462$.
:::

::: hint exr:poly-coefficient
Một tích cho $x^2$ khi các số mũ của các hạng tử được chọn có tổng bằng 2. Với bình phương: $x^2 \cdot 1$, $1 \cdot x^2$ và $x \cdot x$, nên hệ số là 3. Với lập phương: một thừa số cho $x^2$ và hai thừa số kia cho 1 (3 cách), hoặc hai thừa số cho $x$ và thừa số thứ ba cho 1 (3 cách). Hệ số là 6.
:::

::: hint exr:poly-zero-product
Từ $pq = pr$ ta được $pq - pr = 0$, nên $p(q - r) = 0$. Vì $p \ne 0$, @cor:poly-product-nonzero cho $q - r = 0$.
:::

::: hint exr:poly-even-coefficients
(a) Tổng các hệ số là $p(1) = 2^4 = 16$. (b) Gọi $E$ là tổng các hệ số của các lũy thừa chẵn và $O$ là tổng các hệ số của các lũy thừa lẻ. Khi đó $p(1) = E + O$ và $p(-1) = E - O$. Ở đây $p(-1) = 6^4 = 1296$, nên $E = \frac{16 + 1296}{2} = 656$.
:::
