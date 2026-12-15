---
title: "Định lý về nghiệm và nhân tử"
source: content/S17-functions-and-graphs/08-remainder-factor/02-rft-factor.md
source_hash: "30477c95"
translator: agent
reviewed_by: ""
---

Đa thức $p(x) = x^3 - 4x^2 + x + 6$ ở đầu chương có giá trị 0 tại 2: $p(2) = 8 - 16 + 2 + 6 = 0$. Theo định lý Bézout, dư của $p$ khi chia cho $x - 2$ bằng 0, nên $x - 2$ là một nhân tử của $p$. Chia cho $x - 2$ bằng sơ đồ Horner cho hàng dưới cùng $1, -2, -3, 0$, nên
$$ x^3 - 4x^2 + x + 6 = (x - 2)\left(x^2 - 2x - 3\right) = (x - 2)(x - 3)(x + 1). $$
Một nghiệm cho một nhân tử bậc 1, và phần còn lại là một đa thức bậc hai mà ta phân tích được thành nhân tử. Trong mục này ta chứng minh rằng mỗi nghiệm đều cho một nhân tử theo cách này, và mỗi nhân tử $x - a$ đều cho một nghiệm.

## Định lý

Nhắc lại từ Chương 7 rằng $d$ là một *nhân tử* của $p$ khi $p = d\,q$ với một đa thức $q$ nào đó (@def:pdiv-quotient). Nói cách khác, dư của $p$ khi chia cho $d$ bằng 0.

::: theorem thm:rft-factor (Định lý về nghiệm và nhân tử)
Cho $p$ là một đa thức và $a$ là một số. Khi đó $x - a$ là một nhân tử của $p$ khi và chỉ khi $p(a) = 0$, nghĩa là khi $a$ là một nghiệm của $p$. Mệnh đề này là **định lý về nghiệm và nhân tử**.
:::

::: proof
Có hai chiều.

Giả sử $x - a$ là một nhân tử của $p$, tức là $p(x) = (x - a)\,q(x)$ với một đa thức $q$. Ta thay $x = a$: $p(a) = (a - a)\,q(a) = 0$. Vậy $a$ là một nghiệm.

Giả sử $p(a) = 0$. Theo định lý Bézout (@thm:rft-remainder), $p(x) = (x - a)\,q(x) + p(a) = (x - a)\,q(x)$. Vậy $x - a$ là một nhân tử của $p$.
:::

Định lý nối hai cách nhìn một đa thức. Một nghiệm là một sự kiện về giá trị: đồ thị cắt hoặc tiếp xúc với trục $x$ tại $a$. Một nhân tử là một sự kiện về đại số: $p$ là một tích. Mỗi nghiệm của $p$ cho một nhân tử, và mỗi nhân tử $x - a$ cho một nghiệm.

Với một nhân tử $ax - b$ trong đó $a \ne 0$, định lý cho cùng kết quả: $ax - b$ là một nhân tử của $p$ khi và chỉ khi $p\left(\frac{b}{a}\right) = 0$. Lý do là $ax - b = a\left(x - \frac{b}{a}\right)$, nên hai số chia này có cùng các bội.

## Phân tích thành nhân tử nhờ các nghiệm

Định lý về nghiệm và nhân tử cho ta một phương pháp phân tích một đa thức thành nhân tử. Hãy đoán một nghiệm $a$, kiểm tra rằng $p(a) = 0$, và chia cho $x - a$. Thương có bậc nhỏ hơn, và ta lặp lại. Chương 9 chỉ ra nên tìm các nghiệm ở đâu. Ở đây ta thử các số nguyên nhỏ.

::: example ex:rft-factor-cubic
Phân tích $p(x) = x^3 - 6x^2 + 11x - 6$ thành nhân tử. Thử $x = 1$: $p(1) = 1 - 6 + 11 - 6 = 0$. Vậy $x - 1$ là một nhân tử. Chia cho $x - 1$ bằng sơ đồ Horner cho hàng dưới cùng $1, -5, 6, 0$, nên
$$ p(x) = (x - 1)\left(x^2 - 5x + 6\right) = (x - 1)(x - 2)(x - 3). $$
@fig:rft-cubic-factors cho thấy đồ thị. Nó cắt trục $x$ tại 1, 2 và 3, và mỗi nghiệm này cho một nhân tử.
:::

::: figure fig:rft-cubic-factors {fig=s17-rft-cubic-factors width=0.8}
Đồ thị của $y = x^3 - 6x^2 + 11x - 6$. Mỗi nghiệm $a$ cho nhân tử $x - a$, và ba nhân tử cho $(x - 1)(x - 2)(x - 3)$.
:::

Định lý cũng có thể cho thấy một đa thức có một nhân tử khi phép chia dài.

::: example ex:rft-powers
(a) Với mỗi số tự nhiên $n \ge 1$ và mỗi số $a$, đa thức $x^n - a^n$ có nghiệm $a$. Vậy $x - a$ là một nhân tử của $x^n - a^n$. Với $a = 1$ đó là $x^n - 1$ (@fig:rft-powers (a)), với
$$ x^n - 1 = (x - 1)\left(x^{n-1} + x^{n-2} + \cdots + x + 1\right). $$
(b) Cho $n$ lẻ. Khi đó $(-1)^n = -1$, nên $x^n + 1$ có nghiệm $-1$, và $x + 1$ là một nhân tử của $x^n + 1$. Chẳng hạn, $x^3 + 1 = (x + 1)\left(x^2 - x + 1\right)$. Với $n$ chẵn, giá trị tại $-1$ bằng 2, và $x + 1$ không phải là một nhân tử (@fig:rft-powers (b)).
:::

::: figure fig:rft-powers {fig=s17-rft-powers width=1}
(a) Các đồ thị của $y = x^n - 1$ với $n = 2, 3, 4, 5$ đều đi qua điểm $(1, 0)$, nên $x - 1$ là một nhân tử của mỗi đa thức. (b) Các đồ thị của $y = x^n + 1$: với $n$ lẻ chúng đi qua $(-1, 0)$, và với $n$ chẵn chúng nằm phía trên trục $x$.
:::

Ta kiểm tra công thức ở (a) bằng phép nhân. Tích $(x - 1)\left(x^{n-1} + \cdots + x + 1\right)$ bằng $\left(x^n + x^{n-1} + \cdots + x\right) - \left(x^{n-1} + \cdots + x + 1\right)$, và mọi hạng tử triệt tiêu nhau trừ $x^n - 1$.

## Nhiều nghiệm

Nếu $p$ có hai nghiệm khác nhau $a$ và $b$, thì $x - a$ và $x - b$ đều là nhân tử. Tích của chúng có phải cũng là một nhân tử không? Có. Viết $p(x) = (x - a)\,q(x)$. Tại $b$ ta được $0 = p(b) = (b - a)\,q(b)$, và $b - a \ne 0$, nên $q(b) = 0$. Vậy $b$ là một nghiệm của $q$, và $q(x) = (x - b)\,s(x)$. Khi đó $p(x) = (x - a)(x - b)\,s(x)$. Cùng bước đó dùng được với bất kỳ số nghiệm nào.

::: corollary cor:rft-distinct-roots (Các nghiệm khác nhau cho một tích các nhân tử)
Cho $a_1, a_2, \ldots, a_k$ là các nghiệm khác nhau của một đa thức $p$. Khi đó có một đa thức $s$ sao cho
$$ p(x) = (x - a_1)(x - a_2) \cdots (x - a_k)\,s(x). $$
:::

::: proof
Ta dùng quy nạp theo $k$. Với $k = 1$, đây là định lý về nghiệm và nhân tử (@thm:rft-factor).

Giả sử mệnh đề đúng với $k - 1$ nghiệm khác nhau. Khi đó $p(x) = (x - a_1) \cdots (x - a_{k-1})\,t(x)$ với một đa thức $t$. Thay $x = a_k$. Vì $p(a_k) = 0$,
$$ (a_k - a_1)(a_k - a_2) \cdots (a_k - a_{k-1})\,t(a_k) = 0. $$
Các nghiệm khác nhau, nên mỗi số $a_k - a_i$ với $i < k$ đều khác 0. Theo tính chất tích bằng không (@thm:zp-zero-product), áp dụng nhiều lần, $t(a_k) = 0$. Theo định lý về nghiệm và nhân tử, $t(x) = (x - a_k)\,s(x)$ với một đa thức $s$. Vậy $p(x) = (x - a_1) \cdots (x - a_k)\,s(x)$.
:::

Các nghiệm trong hệ quả phải khác nhau. Đa thức $x^2 - 1$ có nghiệm 1, nhưng $(x - 1)(x - 1)$ không phải là một nhân tử của nó: $x^2 - 1 = (x - 1)(x + 1)$. Chương 10 nghiên cứu các nghiệm đi kèm một nhân tử bình phương, như 1 trong $(x - 1)^2(x + 1)$.

::: example ex:rft-build
Tìm một đa thức bậc 3 có các nghiệm 1, 2 và $-3$ và có giá trị 12 tại 0. Theo hệ quả, một đa thức như vậy có dạng $(x - 1)(x - 2)(x + 3)\,s(x)$, và bậc 3 buộc $s$ phải là một số $c$. Tại 0, giá trị là $(-1)(-2)(3)\,c = 6c$, nên $c = 2$. Đa thức cần tìm là $2(x - 1)(x - 2)(x + 3)$.
:::

## Đa thức không có nhân tử bậc nhất

Định lý về nghiệm và nhân tử chỉ tìm được các nhân tử bậc 1. Một đa thức không có nghiệm thực thì không có nhân tử $x - a$, nhưng nó vẫn có thể có các nhân tử bậc cao hơn.

::: example ex:rft-no-linear
Đây là một phản ví dụ cho phương pháp. Đa thức $x^2 + 1$ dương với mọi số $x$, nên nó không có nghiệm. Theo định lý về nghiệm và nhân tử, nó không có nhân tử $x - a$, và phương pháp không tìm được gì.

Đa thức $x^4 + 4$ cũng không có nghiệm, vì $x^4 + 4 \ge 4$. Nhưng nó là tích của hai đa thức bậc hai:
$$ x^4 + 4 = \left(x^4 + 4x^2 + 4\right) - 4x^2 = \left(x^2 + 2\right)^2 - (2x)^2 = \left(x^2 + 2x + 2\right)\left(x^2 - 2x + 2\right). $$
Vậy “không có nghiệm” có nghĩa là “không có nhân tử bậc 1”. Nó không có nghĩa là “không có nhân tử nào cả”.
:::

::: pitfall pit:rft-root-sign
Nghiệm $-3$ cho nhân tử $x + 3$, không phải $x - 3$: nhân tử là $x - a$ với $a = -3$, và $x - (-3) = x + 3$. Một phép thử lại có ích: thay nghiệm vào nhân tử của bạn, và bạn phải được 0. Ở đây $-3 + 3 = 0$, nhưng $-3 - 3 \ne 0$.
:::

::: check chk:rft-factor
1. $x - 2$ có phải là một nhân tử của $x^3 - 3x^2 + 4$ không? $x + 1$ có phải là một nhân tử không?
2. Phân tích $x^3 - 7x + 6$ thành nhân tử. Gợi ý: thử $x = 1$.
3. Với những số $k$ nào thì $x - 1$ là một nhân tử của $x^3 + kx^2 + kx - 6$?
4. Một đa thức $p$ có $p(3) = 0$ và $p(-1) = 0$. Đa thức bậc 2 nào là một nhân tử của $p$?
:::
