---
title: "Một quy tắc phân tích và các công bội âm"
source: content/S20-sequences-and-series/05-geometric-sums/02-gsm-factor.md
source_hash: "32684b49"
translator: agent
reviewed_by: ""
---

Đọc công thức của @thm:gsm-sum theo chiều ngược lại, và nó trở thành một quy tắc phân tích thành nhân tử. Quy tắc này cho thấy một số số lớn không phải là số nguyên tố mà không cần tìm ước rất lâu. Nó cũng xử lý được các tổng có dấu thay đổi từ số hạng này sang số hạng khác.

## Phân tích $x^n - 1$ thành nhân tử

::: proposition prop:gsm-factor (Các nhân tử của $x^n - 1$)
Với mọi số $x$ và mọi số tự nhiên $n \ge 1$,
$$ x^n - 1 = (x - 1)\left(x^{n-1} + x^{n-2} + \dots + x + 1\right). $$
:::

::: proof
Nhân phá ngoặc vế phải. Thừa số $x$ biến biểu thức trong ngoặc thành $x^n + x^{n-1} + \dots + x$, và thừa số $-1$ cho $-x^{n-1} - \dots - x - 1$. Các số hạng $x^{n-1}, \dots, x$ xuất hiện một lần với dấu $+$ và một lần với dấu $-$, nên chúng triệt tiêu. Phần còn lại là $x^n - 1$.
:::

Với $n = 2$, đây là $x^2 - 1 = (x - 1)(x + 1)$, [[difference-of-squares]] của S15. Với $n = 3$, nó là $x^3 - 1 = (x - 1)(x^2 + x + 1)$. Chứng minh này lại là chứng minh của @thm:gsm-sum, nhưng nó không có phép chia, nên nó cũng đúng với $x = 1$.

::: proposition prop:gsm-difference (Các nhân tử của $x^n - y^n$)
Với mọi số $x$ và $y$ và mọi số tự nhiên $n \ge 1$,
$$ x^n - y^n = (x - y)\left(x^{n-1} + x^{n-2}y + \dots + xy^{n-2} + y^{n-1}\right). $$
Trong mỗi số hạng của biểu thức trong ngoặc, tổng hai số mũ bằng $n - 1$.
:::

::: proof
Nếu $y = 0$ thì cả hai vế đều bằng $x^n$. Nếu $y \ne 0$, đặt $t = \frac{x}{y}$ trong @prop:gsm-factor:
$$ t^n - 1 = (t - 1)\left(t^{n-1} + \dots + t + 1\right). $$
Nhân cả hai vế với $y^n = y \cdot y^{n-1}$. Vế trái trở thành $x^n - y^n$. Ở vế phải, $y(t - 1) = x - y$, và $y^{n-1}t^k = x^k y^{n-1-k}$ với mỗi số hạng của biểu thức trong ngoặc.
:::

Vậy $x - y$ là ước của $x^n - y^n$ mỗi khi $x$ và $y$ là các số tự nhiên. Chẳng hạn, $7 - 3 = 4$ là ước của $7^n - 3^n$ với mọi $n$: $7^2 - 3^2 = 40$ và $7^3 - 3^3 = 316 = 4 \cdot 79$.

## Các số không phải là số nguyên tố

Các số $2^n - 1$ là $1, 3, 7, 15, 31, 63, 127, \dots$, tức là các tổng $1 + 2 + \dots + 2^{n-1}$ của @prop:dbl-sum. Một số trong chúng là số nguyên tố, một số khác thì không. Quy tắc phân tích cho thấy cần tìm ở đâu.

::: proposition prop:gsm-not-prime (Khi nào $2^n - 1$ không phải là số nguyên tố)
Cho $n = km$ với các số tự nhiên $k \ge 2$ và $m \ge 2$. Khi đó $2^k - 1$ là ước của $2^n - 1$, và $2^n - 1$ không phải là một [[prime-number]].
:::

::: proof
Đặt $x = 2^k$ trong @prop:gsm-factor, với $m$ thay cho $n$:
$$ 2^n - 1 = \left(2^k\right)^m - 1 = \left(2^k - 1\right)\left(2^{k(m-1)} + \dots + 2^k + 1\right). $$
Vì $k \ge 2$, thừa số thứ nhất ít nhất bằng 3. Vì $m \ge 2$, thừa số thứ hai ít nhất bằng $2^k + 1$, nên nó cũng lớn hơn 1. Vậy $2^n - 1$ là tích của hai số tự nhiên lớn hơn 1.
:::

Chẳng hạn, $2^6 - 1 = 63$, và cả $2^2 - 1 = 3$ lẫn $2^3 - 1 = 7$ đều là ước của 63. Mệnh đề đảo không đúng: 11 là số nguyên tố, nhưng $2^{11} - 1 = 2047 = 23 \cdot 89$. Vậy mệnh đề cho thấy một số số không phải là số nguyên tố, nhưng nó không bao giờ cho thấy một số là số nguyên tố.

## Các công bội âm

@thm:gsm-sum đúng với mọi công bội $r \ne 1$, kể cả công bội âm. Khi đó dấu của các số hạng thay đổi từ số hạng này sang số hạng khác.

::: example ex:gsm-negative (Các dấu thay đổi)
(a) Tính $1 - 3 + 9 - 27 + 81$. Ở đây $a = 1$, $r = -3$ và $n = 5$:
$$ S_5 = \frac{1 - (-3)^5}{1 - (-3)} = \frac{1 + 243}{4} = 61. $$
(b) Tính $1 - \frac12 + \frac14 - \frac18 + \dots$ với $n$ số hạng. Ở đây $r = -\frac12$, nên
$$ S_n = \frac{1 - \left(-\frac12\right)^n}{1 + \frac12} = \frac23\left(1 - \left(-\frac12\right)^n\right). $$
:::

Trong (b), các tổng là $1, 0.5, 0.75, 0.625, 0.6875, \dots$. Chúng nhảy sang phải rồi sang trái của $\frac23$, và mỗi bước nhảy bằng một nửa bước nhảy trước. Vậy chúng tiến sát dần tới $\frac23$ từ cả hai phía.

## Một phần của một dãy số

Đôi khi một tổng bắt đầu ở giữa một cấp số nhân. Khi đó lấy số hạng đầu của phần đó làm $a$, và đếm số số hạng của phần đó.

::: example ex:gsm-part (Từ $2^{10}$ đến $2^{19}$)
Tổng $2^{10} + 2^{11} + \dots + 2^{19}$ có $19 - 10 + 1 = 10$ số hạng, số hạng đầu $2^{10}$ và công bội 2. Vậy nó bằng $2^{10}\left(2^{10} - 1\right) = 1024 \cdot 1023 = 1\,047\,552$.
:::

::: check chk:gsm-factor
1. Phân tích $x^4 - 1$ thành nhân tử bằng @prop:gsm-factor, rồi phân tích tiếp.
2. Không dùng máy tính, tìm một ước của $2^{15} - 1$ khác 1 và chính nó.
3. Tính $2 - 6 + 18 - 54 + 162 - 486$.
4. Tính $3^5 + 3^6 + \dots + 3^{12}$.
:::
