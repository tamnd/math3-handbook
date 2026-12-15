---
title: "Định lý về phép chia"
source: content/S17-functions-and-graphs/07-dividing-polynomials/02-pdiv-theorem.md
source_hash: "d1532cde"
translator: agent
reviewed_by: ""
---

Cả hai đẳng thức
$$ 47 = 5 \cdot 9 + 2 \qquad \text{và} \qquad 47 = 5 \cdot 8 + 7 $$
đều đúng. Nhưng chỉ đẳng thức thứ nhất là phép chia có dư 47 cho 5. Trong đẳng thức thứ hai, 7 không nhỏ hơn 5, nên phần còn dư vẫn chứa được thêm một lần 5 (@fig:pdiv-number-line). Với các số tự nhiên, quy tắc là: số dư lớn hơn hoặc bằng 0 và nhỏ hơn số chia. Với quy tắc này, thương và số dư là duy nhất.

::: figure fig:pdiv-number-line {fig=s17-pdiv-number-line width=1}
Hai cách viết 47 bằng các bước nhảy 5. Chín bước nhảy còn dư 2, nhỏ hơn 5. Tám bước nhảy còn dư 7, vẫn chứa được thêm một bước nhảy.
:::

Với đa thức, độ lớn của phần còn dư là bậc của nó. Trong mục này ta chứng minh rằng quy tắc của Mục 1 cho một đáp số duy nhất, dù ta dùng phương pháp nào để tìm nó.

## Thương và dư

::: definition def:pdiv-quotient (Thương và dư)
Cho $p$ và $d$ là các đa thức, với $d \ne 0$. Giả sử $q$ và $r$ là các đa thức với
$$ p = d\,q + r, \qquad r = 0 \ \text{ hoặc } \ \text{(bậc của } r) < (\text{bậc của } d). $$
Khi đó $q$ là **thương** và $r$ là **dư** của phép chia $p$ cho $d$. Ta gọi $p$ là *đa thức bị chia* và $d$ là *đa thức chia*. Nếu $r = 0$, thì $p$ *chia hết* cho $d$, và $d$ là một *nhân tử* của $p$.
:::

Dư có thể là một số, như dư 3 của phép chia đầu tiên trong Mục 1. Với một đa thức chia bậc 2, dư có thể có bậc 1, như dư $7 - 2x$ trong @ex:pdiv-long-examples[(b)].

::: example ex:pdiv-not-remainder
Đẳng thức
$$ x^3 - 2x^2 - 5x + 6 = (x - 2)\left(x^2 - 4\right) + (-x - 2) $$
đúng với mọi $x$. Nhưng $-x - 2$ không phải là dư của phép chia cho $x - 2$, vì bậc 1 của nó không nhỏ hơn bậc 1 của $x - 2$. Vậy $x^2 - 4$ không phải là thương. Thương là $x^2 - 5$, và dư là $-4$.
:::

@fig:pdiv-graphs cho thấy dư là một khoảng cách giữa hai đồ thị. Nếu $p = d\,q + r$, thì tại mỗi số $x$, đồ thị của $p$ nằm cao hơn đồ thị của $d\,q$ một đoạn $r(x)$ (thấp hơn nếu $r(x) < 0$).

::: figure fig:pdiv-graphs {fig=s17-pdiv-graphs width=1}
(a) Đồ thị của $p(x) = x^3 - 2x^2 - 5x + 6$ và của $(x - 2)\left(x^2 - 5\right)$. Dư là $-4$, nên đồ thị thứ nhất là đồ thị thứ hai dịch xuống dưới 4 đơn vị. (b) Đồ thị của $2x^3 - 3x^2 + 4$ và của $\left(x^2 + 1\right)(2x - 3)$. Dư là $7 - 2x$, nên khoảng cách thay đổi theo $x$: nó bằng 9 tại $x = -1$ và bằng 3 tại $x = 2$.
:::

## Định lý về phép chia

::: theorem thm:pdiv-division (Định lý về phép chia)
Cho $p$ và $d$ là các đa thức, với $d \ne 0$. Khi đó có các đa thức $q$ và $r$ với
$$ p = d\,q + r, \qquad r = 0 \ \text{ hoặc } \ \text{(bậc của } r) < (\text{bậc của } d). $$
Chỉ có một cặp $q$, $r$ như vậy.
:::

::: proof
Sự tồn tại đến từ phép chia theo cột. Theo @prop:pdiv-stops, phép chia theo cột $p$ cho $d$ dừng, và khi kết thúc $p = d\,q + r$ với $r = 0$ hoặc bậc của $r$ nhỏ hơn bậc của $d$.

Để chứng minh sự duy nhất, gọi $n$ là bậc của $d$, và giả sử có hai cặp thỏa mãn:
$$ p = d\,q_1 + r_1 \qquad \text{và} \qquad p = d\,q_2 + r_2, $$
trong đó mỗi đa thức $r_1$ và $r_2$ bằng 0 hoặc có bậc nhỏ hơn $n$. Ta trừ hai đẳng thức cho nhau và được $0 = d\,(q_1 - q_2) + r_1 - r_2$, tức là
$$ d\,(q_1 - q_2) = r_2 - r_1. $$
Giả sử $q_1 \ne q_2$. Khi đó $q_1 - q_2 \ne 0$. Theo @prop:poly-degree-product, vế trái khác 0, và bậc của nó là $n + (\text{bậc của } q_1 - q_2)$, lớn hơn hoặc bằng $n$. Ở vế phải, $r_1$ và $r_2$ không có hạng tử nào có bậc $n$ trở lên, nên theo @prop:poly-degree-sum, $r_2 - r_1$ bằng 0 hoặc có bậc nhỏ hơn $n$. Vậy hai vế không thể bằng nhau, và điều này là không thể.

Vậy $q_1 = q_2$. Khi đó vế trái là $d \cdot 0 = 0$, nên $r_2 - r_1 = 0$ và $r_1 = r_2$.
:::

Sự duy nhất có một ứng dụng. Mọi phương pháp cho $p = d\,q + r$ với một dư có bậc đúng đều cho ta thương và dư. Ta thậm chí có thể đoán chúng.

::: example ex:pdiv-guess
Tìm thương và dư của $x^4 + 1$ chia cho $x^2 + 1$. Ta biết rằng $\left(x^2 + 1\right)\left(x^2 - 1\right) = x^4 - 1$. Vậy
$$ x^4 + 1 = \left(x^2 + 1\right)\left(x^2 - 1\right) + 2. $$
Số 2 có bậc 0, nhỏ hơn 2. Theo @thm:pdiv-division, thương là $x^2 - 1$ và dư là 2.
:::

::: pitfall pit:pdiv-remainder-degree
Quy tắc cho dư là một quy tắc về bậc. Khi bạn chia cho $x^2 + 1$, một dư như $7 - 2x$ là đúng. Khi bạn chia cho $x + 2$, dư phải là một số: nếu bạn được $x + 5$, bạn đã dừng sớm một bước.
:::

## Bậc của thương

Nếu đa thức bị chia có bậc nhỏ hơn đa thức chia, thì không có gì phải làm: $p = d \cdot 0 + p$, nên thương là 0 và dư là $p$. Trong trường hợp còn lại, bậc của thương là hiệu của các bậc.

::: proposition prop:pdiv-quotient-degree (Bậc của thương)
Cho $p$ và $d$ là các đa thức khác 0, có bậc $k$ và $n$ và hệ số cao nhất $a$ và $b$. Gọi $q$ là thương của $p$ chia cho $d$.

1. Nếu $k < n$, thì $q = 0$ và dư là $p$.
2. Nếu $k \ge n$, thì $q$ có bậc $k - n$ và hệ số cao nhất $\frac{a}{b}$.
:::

::: proof
1. Đẳng thức $p = d \cdot 0 + p$ đúng, và $p$ có bậc $k < n$. Vậy $q = 0$ và $r = p$ là một thương và một dư, và theo sự duy nhất trong @thm:pdiv-division, chúng là những cái duy nhất.

2. Gọi $r$ là dư. Khi đó $p - r = d\,q$. Đa thức $r$ bằng 0 hoặc có bậc nhỏ hơn $n$, và $n \le k$. Vậy $r$ không có hạng tử bậc $k$, và $p - r$ có cùng hạng tử cao nhất $ax^k$ như $p$. Nói riêng, $d\,q = p - r \ne 0$, nên $q \ne 0$. Theo @prop:poly-degree-product, bậc của $d\,q$ là $n + (\text{bậc của } q)$, và hệ số cao nhất của nó là $b$ nhân với hệ số cao nhất của $q$. Hai số này phải là $k$ và $a$. Vậy $q$ có bậc $k - n$ và hệ số cao nhất $\frac{a}{b}$.
:::

## Hệ số nguyên

Trong @ex:pdiv-long-examples[(c)], phép chia $x^2 + 1$ cho $2x + 1$ cho một thương có phân số. Các phân số đến từ hệ số cao nhất 2 của đa thức chia.

::: definition def:pdiv-monic (Đa thức monic)
Một đa thức là **đa thức monic** nếu hệ số cao nhất của nó bằng 1.
:::

Vậy $x - 3$, $x^2 + 1$ và $x^3 - 2x^2 - 5x + 6$ là các đa thức monic. Các đa thức $2x - 1$ và $-x^2 + 4$ không phải là đa thức monic, và đa thức 0 cũng vậy, vì nó không có hệ số cao nhất.

::: proposition prop:pdiv-integer (Đa thức chia monic giữ nguyên các số nguyên)
Cho $p$ và $d$ là các đa thức có hệ số nguyên, và $d$ là đa thức monic. Khi đó thương và dư của $p$ chia cho $d$ có hệ số nguyên.
:::

::: proof
Ta xét phép chia theo cột $p$ cho $d$. Lúc bắt đầu, dư tạm thời là $r = p$, có hệ số nguyên. Giả sử trước một bước, $r$ có hệ số nguyên, và gọi $ax^k$ là hạng tử cao nhất của nó. Khi đó $a$ là một số nguyên. Hạng tử cao nhất của $d$ là $x^n$, nên hạng tử mới của thương là $m = \frac{a}{1}x^{k - n} = ax^{k - n}$, với một hệ số nguyên. Tích $m\,d$ có hệ số nguyên, vì mỗi hệ số của nó là một tổng các tích của những số nguyên. Vậy dư tạm thời mới $r - m\,d$ cũng có hệ số nguyên.

Vậy mọi dư tạm thời và mọi hạng tử mới của thương đều có hệ số nguyên. Theo @thm:pdiv-division, $q$ và $r$ cuối cùng là thương và dư.
:::

Điều kiện này là đủ, nhưng không cần thiết: $6x^3 + x^2 - 4x + 1 = (2x - 1)\left(3x^2 + 2x - 1\right)$, mặc dù $2x - 1$ không phải là đa thức monic. Chương 9 dùng @prop:pdiv-integer để tìm các nghiệm của những đa thức có hệ số nguyên.

::: check chk:pdiv-theorem
1. $x^3 + x = \left(x^2 + 1\right) \cdot x + 0$ có phải là một phép chia có dư không? Thương và dư của $x^3 + x$ chia cho $x^2 + 1$ là gì?
2. Tìm thương và dư của $x^4 + 3$ chia cho $x^2 - 1$ mà không dùng phép chia theo cột.
3. Một đa thức bậc 7 có hệ số cao nhất 6 được chia cho một đa thức bậc 3 có hệ số cao nhất 2. Hãy cho biết bậc và hệ số cao nhất của thương.
4. $x + 5$ có thể là dư của một phép chia cho $x^2 + 1$ không? Nó có thể là dư của một phép chia cho $x - 1$ không?
:::
