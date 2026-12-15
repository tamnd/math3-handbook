---
title: "Các quy tắc tính lũy thừa"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/02-exp-laws.md
source_hash: "78141f2c"
translator: agent
reviewed_by: ""
---

$2^3 \cdot 2^4$ bằng bao nhiêu? Ta có thể tính $8 \cdot 16 = 128$. Nhưng ta cũng có thể đếm các thừa số. Lũy thừa $2^3$ có 3 thừa số 2, và $2^4$ có 4 thừa số 2. Gộp lại, chúng tạo thành một tích của $3 + 4 = 7$ thừa số 2 (@fig:exp-product). Vậy $2^3 \cdot 2^4 = 2^7 = 128$, và ta không cần nhân 8 với 16.

::: figure fig:exp-product {fig=s15-exp-product width=0.9}
Tích $2^3 \cdot 2^4$ được viết ra đầy đủ. 3 thừa số của $2^3$ và 4 thừa số của $2^4$ đứng trên một hàng gồm $3 + 4 = 7$ thừa số, nên tích là $2^7$.
:::

Những quy tắc như quy tắc này là các **quy tắc tính lũy thừa**. Có năm quy tắc. Trong mục này, các số mũ $m$ và $n$ là các số tự nhiên với $m, n \ge 1$, còn $a$ và $b$ là các số bất kỳ. Mỗi chứng minh đếm các thừa số, và dùng tính chất giao hoán và kết hợp của phép nhân: trong một tích nhiều thừa số, ta có thể đổi thứ tự các thừa số và đổi chỗ các dấu ngoặc.

## Tích và lũy thừa của lũy thừa

::: proposition prop:exp-product (Tích của hai lũy thừa cùng cơ số)
Với mọi số tự nhiên $m, n \ge 1$,
$$ a^m \cdot a^n = a^{m+n}. $$
:::

::: proof
Theo @def:exp-power, $a^m$ là một tích của $m$ thừa số $a$ và $a^n$ là một tích của $n$ thừa số $a$. Vậy $a^m \cdot a^n$ là một tích của $m$ thừa số $a$ theo sau bởi $n$ thừa số $a$. Theo tính chất kết hợp, ta có thể bỏ các dấu ngoặc quanh hai nhóm, và ta được một tích của $m + n$ thừa số $a$. Lại theo @def:exp-power, tích này là $a^{m+n}$.
:::

::: proposition prop:exp-power (Lũy thừa của một lũy thừa)
Với mọi số tự nhiên $m, n \ge 1$,
$$ \left(a^m\right)^n = a^{mn}. $$
:::

::: proof
Lũy thừa $\left(a^m\right)^n$ là một tích của $n$ thừa số, và mỗi thừa số là $a^m$, một tích của $m$ thừa số $a$. Viết $n$ nhóm thành $n$ hàng, mỗi hàng có $m$ thừa số $a$ (@fig:exp-power-grid). Các hàng chứa tất cả $n \cdot m$ thừa số $a$, và theo tính chất kết hợp, cả tích là $a^{mn}$.
:::

::: figure fig:exp-power-grid {fig=s15-exp-power-grid width=0.9}
(a) Lũy thừa $\left(a^4\right)^3$: ba hàng, và mỗi hàng là một thừa số $a^4$. Bảng chứa $3 \cdot 4 = 12$ thừa số $a$. (b) Lũy thừa $(ab)^3$: các thừa số $a$ và $b$ đứng thành từng cặp, và ta gom các thừa số $a$ vào một hàng và các thừa số $b$ vào một hàng khác, nên $(ab)^3 = a^3 b^3$.
:::

::: proposition prop:exp-product-base (Lũy thừa của một tích)
Với mỗi số tự nhiên $n \ge 1$,
$$ (ab)^n = a^n b^n. $$
:::

::: proof
Lũy thừa $(ab)^n$ là một tích của $n$ thừa số $ab$. Nó có $n$ thừa số $a$ và $n$ thừa số $b$. Theo tính chất giao hoán và kết hợp, ta đặt mọi thừa số $a$ lên trước và mọi thừa số $b$ sau chúng (@fig:exp-power-grid, hình (b)). Tích của $n$ thừa số $a$ là $a^n$, và tích của $n$ thừa số $b$ là $b^n$. Vậy $(ab)^n = a^n b^n$.
:::

::: example ex:exp-laws-use
(a) $x^5 \cdot x^3 = x^8$, theo @prop:exp-product.

(b) $\left(y^3\right)^4 = y^{12}$, theo @prop:exp-power.

(c) $(2x)^3 = 2^3 x^3 = 8x^3$, theo @prop:exp-product-base.

(d) $\left(3a^2 b\right)^2 = 3^2 \left(a^2\right)^2 b^2 = 9a^4 b^2$. Ở đây ta dùng @prop:exp-product-base cho ba thừa số $3$, $a^2$ và $b$, rồi dùng @prop:exp-power.

(e) $2^{10} \cdot 5^{10} = (2 \cdot 5)^{10} = 10^{10}$. Quy tắc của @prop:exp-product-base cũng dùng được từ phải sang trái.
:::

::: pitfall pit:exp-multiply-bases ($2^3 \cdot 2^4$ có bằng $4^7$ không?)
Không. Trong $a^m \cdot a^n = a^{m+n}$, cơ số giữ nguyên: $2^3 \cdot 2^4 = 2^7 = 128$, còn $4^7 = 16\,384$. Ngoài ra, các số mũ được cộng lại, không phải nhân với nhau: $2^3 \cdot 2^4$ không bằng $2^{12}$. Các số mũ chỉ được nhân với nhau trong một lũy thừa của một lũy thừa, như $\left(2^3\right)^4 = 2^{12}$.
:::

## Thương

Để chia hai lũy thừa cùng cơ số, ta giản ước các thừa số chung.

::: proposition prop:exp-quotient (Thương của hai lũy thừa cùng cơ số)
Cho $a \ne 0$ và $m > n \ge 1$ là các số tự nhiên. Khi đó
$$ \frac{a^m}{a^n} = a^{m-n}. $$
:::

::: proof
Vì $m > n$, số $m - n$ là một số tự nhiên với $m - n \ge 1$. Theo @prop:exp-product, $a^{m-n} \cdot a^n = a^{(m-n)+n} = a^m$. Vì $a \ne 0$, cũng có $a^n \ne 0$, vì một tích của các số khác 0 thì khác 0. Vậy ta có thể chia cả hai vế của $a^{m-n} \cdot a^n = a^m$ cho $a^n$, và ta được $a^{m-n} = \frac{a^m}{a^n}$.
:::

Chứng minh không đếm các thừa số, nhưng @fig:exp-quotient cho thấy cùng điều đó bằng cách đếm: ta giản ước $n$ thừa số $a$ của mẫu số với $n$ thừa số của tử số, và còn lại $m - n$ thừa số.

::: figure fig:exp-quotient {fig=s15-exp-quotient width=0.8}
Thương $\frac{2^5}{2^3}$. Mỗi thừa số 2 trong 3 thừa số 2 ở mẫu số giản ước với một thừa số 2 ở tử số, và còn lại $5 - 3 = 2$ thừa số: $\frac{2^5}{2^3} = 2^2$.
:::

::: proposition prop:exp-quotient-base (Lũy thừa của một thương)
Cho $b \ne 0$ và $n \ge 1$ là một số tự nhiên. Khi đó
$$ \left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}. $$
:::

::: proof
Lũy thừa $\left(\frac{a}{b}\right)^n$ là một tích của $n$ phân số $\frac{a}{b}$. Để nhân các phân số, ta nhân các tử số và nhân các mẫu số. Các tử số cho $n$ thừa số $a$, tức là $a^n$, và các mẫu số cho $n$ thừa số $b$, tức là $b^n$. Vậy tích là $\frac{a^n}{b^n}$.
:::

::: example ex:exp-quotients
(a) $\frac{7^9}{7^7} = 7^2 = 49$.

(b) $\frac{x^{10}}{x^4} = x^6$ với $x \ne 0$.

(c) $\left(\frac{2}{5}\right)^3 = \frac{2^3}{5^3} = \frac{8}{125}$.

(d) $\frac{12 a^5 b^3}{4 a^2 b} = \frac{12}{4} \cdot \frac{a^5}{a^2} \cdot \frac{b^3}{b} = 3 a^3 b^2$ với $a, b \ne 0$.
:::

## Năm quy tắc cùng nhau

Ta tập hợp năm quy tắc lại. Với các số tự nhiên $m, n \ge 1$:

| Quy tắc | Tên | Điều kiện |
| --- | --- | --- |
| $a^m a^n = a^{m+n}$ | tích của các lũy thừa | không có |
| $\left(a^m\right)^n = a^{mn}$ | lũy thừa của một lũy thừa | không có |
| $(ab)^n = a^n b^n$ | lũy thừa của một tích | không có |
| $\frac{a^m}{a^n} = a^{m-n}$ | thương của các lũy thừa | $a \ne 0$, $m > n$ |
| $\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}$ | lũy thừa của một thương | $b \ne 0$ |

Mỗi bước của một phép tính với lũy thừa dùng một trong các quy tắc này. Khi rút gọn, hãy viết quy tắc mà bạn dùng, ít nhất là trong vài bài tập đầu. Trong chứng minh tiếp theo, ta viết các lí do ở cột thứ hai.

::: example ex:exp-two-column
Rút gọn $\frac{\left(2x^3\right)^2 \cdot x}{4x^5}$ với $x \ne 0$.

| Bước | Lí do |
| --- | --- |
| $\left(2x^3\right)^2 = 2^2 \left(x^3\right)^2$ | lũy thừa của một tích |
| $= 4x^6$ | lũy thừa của một lũy thừa, $3 \cdot 2 = 6$ |
| $4x^6 \cdot x = 4x^7$ | tích của các lũy thừa, $x = x^1$ |
| $\frac{4x^7}{4x^5} = \frac{4}{4} \cdot \frac{x^7}{x^5} = x^2$ | thương của các lũy thừa, $7 - 5 = 2$ |

Vậy biểu thức bằng $x^2$ với mọi $x \ne 0$.
:::

## Hai quy tắc sai

Không có quy tắc tính lũy thừa nào nói về tổng. Đây là hai quy tắc sai trông giống như các quy tắc đúng.

::: pitfall pit:exp-sum-power ($(a + b)^2$ có bằng $a^2 + b^2$ không?)
Không. Quy tắc $(ab)^2 = a^2 b^2$ nói về một tích. Với một tổng, nó sai: với $a = 3$ và $b = 4$ ta được $(3 + 4)^2 = 49$, nhưng $3^2 + 4^2 = 25$. Chương 4 cho thấy $(a + b)^2 = a^2 + 2ab + b^2$. Một ví dụ bằng số là đủ để cho thấy một quy tắc là sai. Một ví dụ như vậy là một phản ví dụ.
:::

::: pitfall pit:exp-sum-same-base ($2^3 + 2^4$ có bằng $2^7$ không?)
Không. Quy tắc $a^m a^n = a^{m+n}$ nói về một tích. Ở đây $2^3 + 2^4 = 8 + 16 = 24$, còn $2^7 = 128$. Điều đúng là $2^3 + 2^4 = 2^3 + 2^3 \cdot 2 = 2^3(1 + 2) = 3 \cdot 2^3$, theo tính chất phân phối.
:::

::: example ex:exp-sum-power-of-two
Chứng tỏ rằng $2^n + 2^n = 2^{n+1}$ với mỗi số tự nhiên $n \ge 1$. Theo tính chất phân phối, $2^n + 2^n = 2 \cdot 2^n$. Theo @prop:exp-product với $2 = 2^1$, tích này là $2^{n+1}$. Vậy $2^{10} + 2^{10} = 2^{11}$. Ở đây một tổng các lũy thừa là một lũy thừa, nhưng chỉ vì hai lũy thừa bằng nhau.
:::

::: check chk:exp-laws
1. Viết thành một lũy thừa: $a^4 \cdot a^6$, $\left(b^5\right)^3$, $\frac{c^{12}}{c^{4}}$ (với $c \ne 0$) và $3^5 \cdot 3$.
2. Rút gọn $(-2a^3)^3$ và $\left(\frac{x^2}{3}\right)^2$.
3. Quy tắc nào cho biết $5^7 \cdot 2^7 = 10^7$?
4. $3^2 + 3^2 + 3^2 = 3^3$ có đúng không? $3^2 + 3^2 = 3^4$ có đúng không?
:::
