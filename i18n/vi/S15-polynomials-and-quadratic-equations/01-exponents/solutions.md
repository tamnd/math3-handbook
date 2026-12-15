---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/solutions.md
source_hash: "9279592f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exp-powers
1. $3^5 = 243$, $(-1)^9 = -1$, $\left(-\frac{1}{2}\right)^4 = \frac{1}{16}$ và $(0.2)^3 = 0.008$.
2. Với $x = -1$: $-(-1)^2 + (-1)^3 = -1 - 1 = -2$. Với $x = 2$: $-4 + 8 = 4$.
3. $(-5)^6$ là số dương, vì số mũ 6 là số chẵn (@prop:exp-sign). $-5^6 = -(5^6)$ là số âm, vì số mũ chỉ thuộc về số 5.
4. $3^4 = 81$ và $4^3 = 64$, nên $3^4$ lớn hơn.
:::

::: answer chk:exp-laws
1. $a^{10}$, $b^{15}$, $c^{8}$ và $3^6$.
2. $(-2a^3)^3 = (-2)^3 \left(a^3\right)^3 = -8a^9$ và $\left(\frac{x^2}{3}\right)^2 = \frac{x^4}{9}$.
3. Lũy thừa của một tích, $a^n b^n = (ab)^n$, đọc từ phải sang trái.
4. $3^2 + 3^2 + 3^2 = 3 \cdot 3^2 = 3^3$ là đúng. $3^2 + 3^2 = 18$, nhưng $3^4 = 81$, nên khẳng định thứ hai là sai.
:::

::: answer chk:exp-zero-negative
1. $7^0 = 1$, $3^{-2} = \frac{1}{9}$, $(-2)^{-3} = \frac{1}{-8} = -\frac{1}{8}$ và $\left(\frac{1}{5}\right)^{-2} = 5^2 = 25$.
2. $a^{-4} b^2 = \frac{b^2}{a^4}$ và $\frac{1}{c^{-3}} = c^3$.
3. $x^{-2 + 7 - 3} = x^2$.
4. @def:exp-power chỉ dành cho các số mũ $n \ge 1$, nên nó không nói gì về $2^0$. Ta chọn ý nghĩa của $2^0$, và cách chọn duy nhất giữ được quy tắc tích là 1: từ $2^1 \cdot 2^0 = 2^1$ ta được $2^0 = 1$. Dãy chia đôi $8, 4, 2$ cũng tiếp tục với 1, không phải với 0.
:::

::: answer chk:exp-scientific
1. $9.3 \times 10^7$, $4.8 \times 10^{-4}$ và $6.02 \times 10^2$.
2. $0.0041$ và $725\,000$.
3. $20 \times 10^{-3} = 2 \times 10^{-2}$, và $3 \times 10^{-3}$.
4. $3 \times 10^{-4} = 30 \times 10^{-5}$, số này lớn hơn $9 \times 10^{-5}$.
:::

## Bài tập

::: solution exr:exp-compute
(a) $128$ (b) $81$ (c) $-81$ (d) $-1$ (e) $\frac{4}{25}$ (f) $0.09$ (g) $-0.001$
:::

::: solution exr:exp-one-power
(a) $a^8$ (b) $x^{20}$ (c) $y^6$ (d) $2^{10}$ (e) $3^4 \cdot 3^2 = 3^6$ (f) $5^3 \cdot \left(5^2\right)^2 = 5^3 \cdot 5^4 = 5^7$
:::

::: solution exr:exp-zero-neg
(a) $1$ (b) $\frac{1}{16}$ (c) $\frac{1}{25}$ (d) $3^3 = 27$ (e) $\frac{1}{10\,000}$ (f) $\frac{1}{2} + \frac{1}{4} = \frac{3}{4}$ (g) $\frac{4}{3}$
:::

::: solution exr:exp-value
Với $x = -3$: (a) $-9$ (b) $9$ (c) $-27 - 18 = -45$ (d) $-\frac{2}{3}$ (e) $\frac{1}{-6} = -\frac{1}{6}$.

Với $x = 2$: (a) $-4$ (b) $4$ (c) $8 - 8 = 0$ (d) $1$ (e) $\frac{1}{4}$.

Các phần (d) và (e) khác nhau: trong $2x^{-1}$, số mũ chỉ thuộc về $x$.
:::

::: solution exr:exp-sci-write
(a) $3.84 \times 10^8$ m (b) $1 \times 10^{-7}$ m (c) $5.97 \times 10^{24}$ kg (d) $3.5 \times 10^{-3}$ (e) $1.25 \times 10^{7}$ (f) $4 \times 10^{-4}$
:::

::: solution exr:exp-true-false
(a) Sai: các cơ số khác nhau, nên không quy tắc nào áp dụng được. $2^3 \cdot 3^2 = 8 \cdot 9 = 72$. (b) Sai: $(-2)^4 = 16 = 2^4$, còn $-2^4 = -16$. (c) Đúng, theo tính chất phân phối. (d) Sai: $\left(3^2\right)^3 = 3^6$. (e) Sai: $\frac{10^6}{10^2} = 10^4$. (f) Sai: $7^{-1} = \frac{1}{7}$.
:::

::: solution exr:exp-simplify
(a) $8a^6 b^3$ (b) $\frac{9x^4}{9x^5} = \frac{1}{x}$ (c) $x^6 y^{-3} = \frac{x^6}{y^3}$ (d) $a^{-5} b^{5} = \frac{b^5}{a^5}$ (e) $\left(2m^3 n^2\right)^2 \cdot \frac{1}{4m^5} = \frac{4m^6 n^4}{4m^5} = m n^4$ (f) $x^6 \cdot \left(-x^3\right) = -x^9$
:::

::: solution exr:exp-compute-tricky
(a) $2^{10} \cdot 5^8 = 2^2 \cdot (2 \cdot 5)^8 = 4 \times 10^8 = 400\,000\,000$.

(b) $4^5 \cdot 8^{-3} \cdot 2^{-1} = 2^{10} \cdot 2^{-9} \cdot 2^{-1} = 2^0 = 1$.

(c) $12^3 = 2^6 \cdot 3^3$, nên thương bằng $2^{6-5} \cdot 3^{3-2} = 6$.

(d) Tử số là $2^{-2} \cdot 3^{-2} \cdot 3^4 = 2^{-2} \cdot 3^2$, nên thương bằng $2^{-2-(-2)} \cdot 3^{2-3} = 3^{-1} = \frac{1}{3}$.

(e) $\frac{5^6 \cdot 2^{-4}}{2^4 \cdot 5^4} = 5^2 \cdot 2^{-8} = \frac{25}{256}$.
:::

::: solution exr:exp-compare-powers
Ta có $x^{n+1} = x^n \cdot x$. Vì $x^n \ge 0$ và $x \le y$, ta được $x^n \cdot x \le x^n \cdot y$. Vì $x^n < y^n$ và $y > 0$, ta được $x^n \cdot y < y^n \cdot y = y^{n+1}$. Gộp lại, $x^{n+1} < y^{n+1}$. Khẳng định đúng với $n = 1$, vì $x < y$. Bước trên cho ta khẳng định với $n = 2$, rồi với $n = 3$, và cứ thế: mỗi số tự nhiên đều đạt tới được sau hữu hạn bước.
:::

::: solution exr:exp-sci-compute
(a) $9.6 \times 10^{15}$ m (b) $0.8 \times 10^2 = 8 \times 10^1$, nên khoảng 80 lần (c) $8 \times 10^{-9}$ m³ (d) $4.5 \times 10^6 - 0.8 \times 10^6 = 3.7 \times 10^6$
:::

::: solution exr:exp-solve
(a) $n = 6$ (b) $81 = 3^4$, nên $n = -4$ (c) $n = -3$ (d) $16 = \left(\frac{1}{2}\right)^{-4}$, nên $n = -4$ (e) $4^n = 2^{2n}$, nên $2n = 10$ và $n = 5$ (f) $9^n \cdot 3 = 3^{2n+1}$, nên $2n + 1 = 7$ và $n = 3$
:::

::: solution exr:exp-error
Có ba lỗi. Thứ nhất, số 2 trong $\left(2x^3\right)^2$ cũng phải được bình phương, theo quy tắc lũy thừa của một tích. Thứ hai, lũy thừa của một lũy thừa thì nhân các số mũ: $\left(x^3\right)^2 = x^{3 \cdot 2} = x^6$, không phải $x^9$. Vậy tử số là $4x^6$. Thứ ba, quy tắc thương trừ đi số mũ của mẫu số, là $-1$: $\frac{x^6}{x^{-1}} = x^{6 - (-1)} = x^7$. Kết quả đúng là $\frac{4x^6}{2x^{-1}} = 2x^7$.
:::

::: solution exr:exp-paper
(a) $0.1 \cdot 1024 = 102.4$ mm, khoảng 10 cm.

(b) Ta cần $0.1 \cdot 2^n > 1000$ mm, tức là $2^n > 10\,000$. Vì $2^{13} = 8192$ và $2^{14} = 16\,384$, ta cần 14 lần gấp.

(c) Độ dày là $10^{-4} \cdot 2^n$ m, nên ta cần $2^n > 3.84 \times 10^{12}$. Lần đoán đầu là $2^{40} = \left(2^{10}\right)^4 \approx 10^{12}$, số này quá nhỏ. Thực ra $2^{40}$ lớn hơn $1.0 \times 10^{12}$ một chút, nên $2^{41}$ khoảng $2.2 \times 10^{12}$ và $2^{42}$ khoảng $4.4 \times 10^{12}$. Vậy 42 lần gấp là đủ.
:::

::: solution exr:exp-digits
(a) $2^{20} \cdot 5^{17} = 2^3 \cdot 10^{17} = 8 \times 10^{17}$, có 18 chữ số.

(b) $4^{10} \cdot 5^{25} = 2^{20} \cdot 5^{25} = 5^5 \cdot 10^{20} = 3125 \times 10^{20}$, có 24 chữ số.

(c) $8^5 \cdot 5^{14} = 2^{15} \cdot 5^{14} = 2 \times 10^{14}$, có 15 chữ số.
:::

::: solution exr:exp-integer-check
Tích: $2^{-1} \cdot 2^2 = \frac{1}{2} \cdot 4 = 2 = 2^1$. Thương: $\frac{2^{-1}}{2^2} = \frac{1}{8} = 2^{-3}$. Lũy thừa của một lũy thừa: $\left(2^{-1}\right)^2 = \frac{1}{4} = 2^{-2}$. Lũy thừa của một tích: $(2 \cdot 3)^2 = 36 = 4 \cdot 9$. Lũy thừa của một thương: $\left(\frac{2}{3}\right)^2 = \frac{4}{9} = \frac{2^2}{3^2}$.
:::

::: hint exr:exp-last-digit
Chữ số tận cùng của $2^{n+1}$ chỉ phụ thuộc vào chữ số tận cùng của $2^n$: nhân đôi nó và giữ lại chữ số tận cùng. Khi một chữ số tận cùng quay lại, các chữ số sau nó lặp lại. Hãy chia số mũ cho độ dài của chu kỳ và xem số dư.
:::

::: solution exr:exp-last-digit
(a) Các chữ số tận cùng là $2, 4, 8, 6, 2, 4, 8, 6, 2$. Vì $2^5$ tận cùng bằng 2, giống $2^1$, và mỗi chữ số tận cùng quyết định chữ số tiếp theo, nên chu kỳ $2, 4, 8, 6$ lặp lại mãi mãi.

(b) $2026 = 4 \cdot 506 + 2$, nên $2^{2026}$ tận cùng bằng 4, giống $2^2$. Các lũy thừa của 3 tận cùng bằng $3, 9, 7, 1$, và $100 = 4 \cdot 25$, nên $3^{100}$ tận cùng bằng 1.

(c) Các lũy thừa của 7 tận cùng bằng $7, 9, 3, 1$, và $7 = 4 + 3$, nên $7^7$ tận cùng bằng 3. Các lũy thừa của 9 tận cùng bằng $9, 1$, và 99 là số lẻ, nên $9^{99}$ tận cùng bằng 9.
:::

::: hint exr:exp-compare-big
Hãy viết cả hai số với cùng một số mũ, hay với cùng một cơ số. Với (a), $2^{300} = \left(2^3\right)^{100}$. Với (b), hãy dùng $2^{10} = 1024$. Với (c), hãy so sánh $5^{20}$ và $2^{50}$ như các lũy thừa bậc mười. Với (d), hãy so sánh cả hai số với các lũy thừa của 2.
:::

::: solution exr:exp-compare-big
(a) $2^{300} = 8^{100}$ và $3^{200} = 9^{100}$, nên $3^{200}$ lớn hơn, theo quy tắc của @exr:exp-compare-powers.

(b) $2^{100} = 1024^{10} > 1000^{10} = 10^{30}$, nên $2^{100}$ lớn hơn.

(c) $5^{20} = 25^{10}$ và $2^{50} = 32^{10}$, nên $5^{20} < 2^{50}$, và các số nghịch đảo có thứ tự ngược lại: $5^{-20} > 2^{-50}$.

(d) $31^{11} < 32^{11} = 2^{55}$ và $17^{14} > 16^{14} = 2^{56}$. Vì $2^{55} < 2^{56}$, số $17^{14}$ lớn hơn.
:::

::: hint exr:exp-geometric-sum
Trong $2S$, mỗi hạng tử của $S$ được nhân đôi, nên $2S = 2 + 2^2 + \ldots + 2^{n+1}$. Phần lớn các hạng tử của $2S$ và $S$ là giống nhau.
:::

::: hint exr:exp-monotone
Với (a), $a^k$ là một tích của $k$ thừa số lớn hơn 1. Với (b), hãy dùng $\frac{1}{a} > 1$ và phần (a).
:::

::: solution exr:exp-monotone
(a) Trước hết, $a^1 = a > 1$, và nếu $a^k > 1$ thì $a^{k+1} = a^k \cdot a > a^k > 1$. Vậy $a^k > 1$ với mọi số tự nhiên $k \ge 1$. Bây giờ $n - m \ge 1$, nên $a^n = a^m \cdot a^{n-m} > a^m$, vì $a^m > 0$ được nhân với một số lớn hơn 1.

(b) Nếu $0 < a < 1$ và $m < n$ thì $a^m > a^n$. Thật vậy, $b = \frac{1}{a} > 1$, nên $b^m < b^n$ theo (a), và $a^m = \frac{1}{b^m} > \frac{1}{b^n} = a^n$.

(c) $-3 < -2$ và $0 < 0.9 < 1$, nên $0.9^{-3} > 0.9^{-2}$.
:::

::: hint exr:exp-other-choice
Hãy thử $m = 1$ và $n = -1$. Với phần thứ hai, trước hết hãy tìm $2^0$ từ $2^1 \cdot 2^0 = 2^1$, rồi dùng $2^1 \cdot 2^{-1} = 2^0$.
:::

::: hint exr:exp-sand-reckoner
Với (a), 1 m chứa 2000 cạnh dài 0.5 mm. Thể tích của một hình lập phương có cạnh $e$ là $e^3$, và $(2 \times 10^3)^3 = 8 \times 10^9$. Với (b), hãy nhân thể tích của hình lập phương lớn tính bằng mét khối với đáp số của (a). Bạn sẽ được khoảng $2 \times 10^{50}$, nhỏ hơn $10^{63}$ rất nhiều: Archimedes đã hình dung một vũ trụ lớn hơn hình lập phương của ta.
:::
