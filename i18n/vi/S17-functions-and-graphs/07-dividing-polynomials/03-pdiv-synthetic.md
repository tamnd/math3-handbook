---
title: "Sơ đồ Horner"
source: content/S17-functions-and-graphs/07-dividing-polynomials/03-pdiv-synthetic.md
source_hash: "b6d3c119"
translator: agent
reviewed_by: ""
---

Trong S15, Chương 3, ta đã tìm giá trị của $p(x) = 2x^3 - 5x^2 + x - 4$ tại $x = 3$ bằng cách tính lồng nhau của Horner (@ex:poly-value). Bắt đầu với 2, nhân với 3 rồi cộng hệ số tiếp theo, cứ lặp lại như vậy:
$$ 2, \qquad 2 \cdot 3 - 5 = 1, \qquad 1 \cdot 3 + 1 = 4, \qquad 4 \cdot 3 - 4 = 8. $$
Bây giờ hãy chia chính $p(x)$ đó cho $x - 3$ theo cột. Thương là $2x^2 + x + 4$ và dư là 8:
$$ 2x^3 - 5x^2 + x - 4 = (x - 3)\left(2x^2 + x + 4\right) + 8. $$
Các số 2, 1, 4 và 8 của cách tính Horner là các hệ số của thương và dư (@fig:pdiv-compare). Trong mục này ta xem vì sao, và ta có được một cách ngắn gọn để chia cho $x - a$.

::: figure fig:pdiv-compare {fig=s17-pdiv-compare width=1}
Phép chia $2x^3 - 5x^2 + x - 4$ cho $x - 3$, làm hai lần. (a) Chia theo cột: các hạng tử được đánh dấu là hạng tử cao nhất của các dư tạm thời, với các hệ số 2, 1, 4, và dư 8. (b) Sơ đồ Horner chỉ giữ lại những số này, trên một hàng.
:::

## Một bước của phép chia theo cột cho $x - a$

Hãy xem một bước của phép chia theo cột cho $x - a$. Giả sử dư tạm thời là $c\,x^k + e\,x^{k-1} + (\text{các hạng tử bậc thấp hơn})$. Hạng tử mới của thương là $c\,x^{k-1}$, và tích là $c\,x^{k-1}(x - a) = c\,x^k - ac\,x^{k-1}$. Ta trừ nó đi:
$$ \left(c\,x^k + e\,x^{k-1} + \cdots\right) - \left(c\,x^k - ac\,x^{k-1}\right) = (e + ac)\,x^{k-1} + \cdots. $$
Các hạng tử bậc thấp hơn không thay đổi. Vậy ở mỗi bước, hệ số cao nhất mới bằng hệ số tiếp theo cũ cộng với $a$ nhân hệ số cao nhất cũ. Đây chính là bước của cách tính Horner: nhân với $a$, rồi cộng hệ số tiếp theo. Phần còn lại của phép chia theo cột chỉ chép lại các hạng tử, nên ta có thể bỏ nó đi.

## Phương pháp

::: definition def:pdiv-synthetic (Sơ đồ Horner)
Cho $p(x) = a_nx^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0$ là một đa thức bậc $n \ge 1$, và cho $a$ là một số. Phép chia $p$ cho $x - a$ theo **sơ đồ Horner** tính các số $b_{n-1}, b_{n-2}, \ldots, b_0$ và $r$ theo quy tắc
$$ b_{n-1} = a_n, \qquad b_{k-1} = a_k + a\,b_k \ \text{ với } k = n - 1, \ldots, 1, \qquad r = a_0 + a\,b_0. $$
:::

Trên giấy, ta viết các hệ số của $p$ thành một hàng, với $a$ ở bên trái (@fig:pdiv-synthetic). Số đầu tiên được hạ xuống. Sau đó ta nhân mỗi số của hàng dưới với $a$, viết tích dưới hệ số tiếp theo, và cộng cột đó lại.

::: figure fig:pdiv-synthetic {fig=s17-pdiv-synthetic width=0.8}
Phép chia $2x^3 - 5x^2 + x - 4$ cho $x - 3$ theo sơ đồ Horner. Mỗi số của hàng dưới được nhân với 3 và chuyển sang cột tiếp theo (các mũi tên xiên), và mỗi cột được cộng lại. Hàng dưới 2, 1, 4 cho thương $2x^2 + x + 4$, và số cuối cùng, 8, là dư.
:::

::: theorem thm:pdiv-synthetic (Sơ đồ Horner cho thương và dư)
Cho $b_{n-1}, \ldots, b_0$ và $r$ là các số có được từ phép chia $p(x) = a_nx^n + \cdots + a_0$ cho $x - a$ theo sơ đồ Horner. Khi đó
$$ p(x) = (x - a)\left(b_{n-1}x^{n-1} + \cdots + b_1x + b_0\right) + r. $$
Vậy $q(x) = b_{n-1}x^{n-1} + \cdots + b_0$ là thương và số $r$ là dư của $p$ chia cho $x - a$.
:::

::: proof
Ta khai triển $(x - a)\,q(x)$. Tích $x \cdot q(x)$ cho các hạng tử $b_{k-1}x^k$ với $k = 1, \ldots, n$, và $-a \cdot q(x)$ cho các hạng tử $-a\,b_kx^k$ với $k = 0, \ldots, n - 1$. Vậy trong $(x - a)\,q(x)$:

- hệ số của $x^n$ là $b_{n-1} = a_n$;
- với $1 \le k \le n - 1$, hệ số của $x^k$ là $b_{k-1} - a\,b_k$, và quy tắc $b_{k-1} = a_k + a\,b_k$ làm cho nó bằng $a_k$;
- hạng tử tự do là $-a\,b_0$, và quy tắc $r = a_0 + a\,b_0$ làm cho nó bằng $a_0 - r$.

Vậy $(x - a)\,q(x) = p(x) - r$, tức là $p(x) = (x - a)\,q(x) + r$. Dư $r$ là một số, nên nó bằng 0 hoặc có bậc 0, nhỏ hơn bậc 1 của $x - a$. Theo @thm:pdiv-division, $q$ là thương và $r$ là dư.
:::

::: example ex:pdiv-synthetic-examples
(a) Chia $x^4 - 16$ cho $x - 2$. Các hệ số là $1, 0, 0, 0, -16$, và $a = 2$. Hàng dưới là
$$ 1, \quad 0 + 2 \cdot 1 = 2, \quad 0 + 2 \cdot 2 = 4, \quad 0 + 2 \cdot 4 = 8, \quad -16 + 2 \cdot 8 = 0. $$
Vậy $x^4 - 16 = (x - 2)\left(x^3 + 2x^2 + 4x + 8\right)$, và dư là 0.

(b) Bài toán mở đầu chương. Với $x^3 - 2x^2 - 5x + 6$ và $a = 3$, hàng dưới là $1, 1, -2, 0$: thương là $x^2 + x - 2$ và dư là 0. Với $a = 2$, hàng dưới là $1, 0, -5, -4$: thương là $x^2 + 0x - 5 = x^2 - 5$ và dư là $-4$.
:::

## Chia cho $ax - b$

Để chia cho $2x - 1$, hãy viết $2x - 1 = 2\left(x - \frac{1}{2}\right)$. Ta chia cho $x - \frac{1}{2}$ theo sơ đồ Horner, rồi chuyển thừa số 2.

::: proposition prop:pdiv-linear-divisor (Chia cho một đa thức bậc nhất)
Cho $a \ne 0$, và cho $Q$ và $r$ là thương và dư của $p$ chia cho $x - \frac{b}{a}$. Khi đó thương của $p$ chia cho $ax - b$ là $\frac{1}{a}Q$, và dư vẫn là số $r$ đó.
:::

::: proof
Ta có $p = \left(x - \frac{b}{a}\right)Q + r$. Vì $x - \frac{b}{a} = \frac{1}{a}(ax - b)$, đẳng thức này là $p = (ax - b) \cdot \frac{1}{a}Q + r$. Số $r$ bằng 0 hoặc có bậc 0, nhỏ hơn bậc 1 của $ax - b$. Theo @thm:pdiv-division, $\frac{1}{a}Q$ là thương và $r$ là dư.
:::

::: example ex:pdiv-synthetic-linear
Chia $6x^3 + x^2 - 4x + 1$ cho $2x - 1$. Phép chia cho $x - \frac{1}{2}$ theo sơ đồ Horner cho hàng dưới
$$ 6, \quad 1 + \tfrac{1}{2} \cdot 6 = 4, \quad -4 + \tfrac{1}{2} \cdot 4 = -2, \quad 1 + \tfrac{1}{2}(-2) = 0. $$
Vậy $Q = 6x^2 + 4x - 2$ và $r = 0$. Thương của phép chia cho $2x - 1$ là $\frac{1}{2}Q = 3x^2 + 2x - 1$.
:::

Sơ đồ Horner chỉ dùng được cho một đa thức chia có dạng $x - a$, hoặc $ax - b$ với bước ở trên. Với một đa thức chia bậc 2, như $x^2 + 1$, ta dùng phép chia theo cột.

::: pitfall pit:pdiv-synthetic-sign
Với đa thức chia $x + 2$, số ở bên trái là $-2$, không phải 2, vì $x + 2 = x - (-2)$. Với 2, bạn chia cho $x - 2$. Cũng hãy viết một số 0 cho mỗi lũy thừa bị thiếu. Với $x^4 - 16$, hàng trên là $1, 0, 0, 0, -16$, chứ không phải $1, -16$.
:::

Số cuối cùng của hàng dưới là $r = a_0 + a\,b_0$. Trong cách tính Horner, đây là giá trị $p(a)$. Vậy dư của $p$ chia cho $x - a$ là giá trị của $p$ tại $a$. Chương 8 bắt đầu từ sự kiện này.

::: check chk:pdiv-synthetic
1. Chia $x^3 + 4x^2 - 3x - 10$ cho $x - 2$ theo sơ đồ Horner.
2. Số nào được đặt ở bên trái khi bạn chia cho $x + 5$?
3. Chia $2x^3 - x + 3$ cho $x + 1$ theo sơ đồ Horner.
4. Chia $3x^2 + 5x - 2$ cho $3x - 1$.
:::
