---
title: Phương trình đồng dư đa thức và định lý Lagrange
source: content/T1-elementary-number-theory/01-integers-mod-n/05-zn-lagrange.md
source_hash: "5e738d89"
translator: agent
reviewed_by: ""
---

Trên các số thực, một đa thức bậc $d$ có nhiều nhất $d$ nghiệm. Modulo một số nguyên tố, cùng cận đó vẫn đúng, và sự kiện đơn giản này có những hệ quả mạnh. Modulo một hợp số thì nó sai.

::: definition def:zn-polynomial-congruence (Phương trình đồng dư đa thức)
Cho $n \geq 2$ và cho $f(x) = c_d x^d + \dots + c_1 x + c_0$ có hệ số nguyên. Một **phương trình đồng dư đa thức** là một đồng dư thức $f(x) \equiv 0 \pmod n$. Các nghiệm modulo $n$ của nó là các lớp $x$ của $\mathbb{Z}/n\mathbb{Z}$ với $f(x) = 0$. Bậc của $f$ modulo $n$ là số $k$ lớn nhất với $n \nmid c_k$.
:::

::: lean def:zn-polynomial-congruence
:::

Bậc modulo $n$ có thể nhỏ hơn bậc: $6x^2 + x + 1$ có bậc 1 modulo 3 và modulo 2. Nếu $f(a) \equiv 0$ và $a \equiv a'$, thì $f(a') \equiv 0$ theo @prop:pc-congruence-arithmetic, nên các nghiệm là các lớp, và ta đếm chúng trong $\mathbb{Z}/n\mathbb{Z}$.

## Nhiều nhất d nghiệm modulo một số nguyên tố

::: theorem thm:zn-lagrange (Định lý Lagrange về phương trình đồng dư đa thức)
Cho $p$ là một số nguyên tố và cho $f$ có hệ số nguyên và bậc $d \geq 0$ modulo $p$. Khi đó $f(x) \equiv 0 \pmod p$ có nhiều nhất $d$ nghiệm modulo $p$.
:::

::: proof
Bỏ các số hạng có hệ số là bội của $p$. Điều này không đổi giá trị nào của $f$ modulo $p$, nên ta có thể giả sử $p \nmid c_d$. Ta quy nạp theo $d$. Với $d = 0$, $f = c_0$ với $p \nmid c_0$ không có nghiệm. Cho $d \geq 1$, và cho $a$ là một nghiệm; nếu không có nghiệm nào, ta đã xong. Phép chia đa thức cho $x - a$ cho
$$ f(x) = (x - a) g(x) + f(a) , $$
trong đó $g$ có hệ số nguyên và hệ số cao nhất $c_d$, nên $g$ có bậc $d - 1$ modulo $p$. Cho $b$ là một nghiệm bất kỳ. Khi đó $(b - a) g(b) \equiv f(b) - f(a) \equiv 0 \pmod p$. Modulo $p$ không có ước của không, nên $b \equiv a$ hoặc $g(b) \equiv 0$. Theo giả thiết quy nạp $g$ có nhiều nhất $d - 1$ nghiệm, và do đó $f$ có nhiều nhất $d$ nghiệm.
:::

::: lean thm:zn-lagrange
:::

Đây là **định lý Lagrange về phương trình đồng dư đa thức**. Chứng minh dùng một sự kiện về $p$: tích của hai lớp khác không thì khác 0. Điều đó sai với $n$ là hợp số, và định lý cũng vậy. Modulo 8 phương trình đồng dư $x^2 \equiv 1$ có bốn nghiệm, 1, 3, 5 và 7, vì $(x - 1)(x + 1)$ là tích của hai số chẵn, một trong hai là bội của 4. @fig:zn-squares-mod-8 so sánh điều này với $p = 7$.

::: figure fig:zn-squares-mod-8 {fig=t1-zn-squares-mod-8 width=0.9}
Các bình phương $x^2$ với mọi lớp $x$. (a) Modulo 7, chỉ 1 và 6 có bình phương bằng 1 (màu xanh), như @thm:zn-lagrange cho phép với bậc 2. (b) Modulo 8, bốn lớp 1, 3, 5 và 7 có bình phương bằng 1.
:::

Định lý Fermat nói rằng mỗi lớp trong $p - 1$ lớp $1, \dots, p - 1$ là một nghiệm của $x^{p-1} - 1$. Khi đó định lý Lagrange cho sự phân tích của đa thức này modulo $p$.

::: proposition prop:zn-fermat-factor (Phân tích $x^{p-1} - 1$)
Cho $p$ là một số nguyên tố. Mỗi hệ số của đa thức
$$ h(x) = x^{p-1} - 1 - (x - 1)(x - 2) \cdots (x - (p - 1)) $$
là một bội của $p$.
:::

::: proof
Các số hạng $x^{p-1}$ triệt tiêu nhau, nên $h$ có bậc nhiều nhất $p - 2$. Mỗi $k$ với $1 \leq k \leq p - 1$ là một nghiệm của $h$ modulo $p$, vì $k^{p-1} \equiv 1$ (@thm:fermat-little) và tích có thừa số $k - k = 0$. Nếu một hệ số nào đó của $h$ không là bội của $p$, thì $h$ sẽ có bậc nhiều nhất $p - 2$ modulo $p$ và có $p - 1$ nghiệm, trái với @thm:zn-lagrange.
:::

## Định lý Wilson

So sánh các hạng tử tự do trong @prop:zn-fermat-factor: $-1 \equiv (-1)^{p-1} (p - 1)! \pmod p$. Với $p$ lẻ, $(-1)^{p-1} = 1$, và với $p = 2$ cả hai vế đều lẻ. Điều này cho **định lý Wilson**, cùng với chiều đảo của nó.

::: theorem thm:zn-wilson (Định lý Wilson)
Một số nguyên $n \geq 2$ là số nguyên tố khi và chỉ khi $(n - 1)! \equiv -1 \pmod n$.
:::

::: proof
Với $n$ nguyên tố, định lý suy ra từ @prop:zn-fermat-factor, như trên. Đây là một chứng minh thứ hai, mà @fig:zn-wilson-pairs minh họa với $p = 13$. Ghép mỗi phần tử khả nghịch modulo $p$ với nghịch đảo của nó. Một phần tử khả nghịch là nghịch đảo của chính nó khi $a^2 \equiv 1$, tức là khi $p \mid (a - 1)(a + 1)$, nên chỉ với $a \equiv 1$ và $a \equiv -1$. Các phần tử khả nghịch còn lại chia thành các cặp có tích bằng 1. Vậy tích của mọi phần tử khả nghịch $1, \dots, p - 1$ là $1 \cdot (-1) = -1$.

Với chiều đảo, cho $n$ là hợp số, $n = ab$ với $1 < a < n$. Khi đó $a \leq n - 1$, nên $a$ chia hết $(n - 1)!$. Nếu $(n - 1)! \equiv -1 \pmod n$, thì $a$ cũng chia hết $(n - 1)! + 1$, và do đó $a \mid 1$. Điều này sai, nên $(n - 1)! \not\equiv -1$.
:::

::: lean thm:zn-wilson
:::

::: figure fig:zn-wilson-pairs {fig=t1-zn-wilson-pairs width=0.45}
Các phần tử khả nghịch modulo 13 trên một mặt đồng hồ, mỗi cặp nghịch đảo được nối bởi một dây cung: $2 \cdot 7$, $3 \cdot 9$, $4 \cdot 10$, $5 \cdot 8$ và $6 \cdot 11$ đều bằng $1$ modulo 13. Chỉ 1 và 12 (vòng tròn màu cam) là nghịch đảo của chính chúng. Vậy $12! \equiv 1 \cdot 12 \equiv -1 \pmod{13}$.
:::

Định lý Wilson là một phép thử tính nguyên tố, nhưng là một phép thử chậm. Tính $(n - 1)!$ modulo $n$ cần $n - 2$ phép nhân, nhiều hơn nhiều so với phép chia thử. Chương 11 đưa ra các phép thử chỉ cần khoảng một nghìn phép nhân cho mỗi lần thử trên một số nguyên có một trăm chữ số.

::: example ex:zn-wilson-composite (Chiều đảo với $n = 9$)
$8! = 40320 = 4480 \cdot 9$, nên $8! \equiv 0 \pmod 9$, không phải $-1$. Thật ra $(n - 1)! \equiv 0 \pmod n$ với mọi hợp số $n$ khác 4, và $3! = 6 \equiv 2 \pmod 4$.
:::

::: check chk:zn-lagrange
1. $x^2 + x \equiv 0$ có bao nhiêu nghiệm modulo 7, và modulo 6?
2. Hãy tìm $16! \bmod 17$ và $15! \bmod 17$.
3. Tại sao $x^3 \equiv x \pmod 6$ đúng với cả sáu lớp, dù bậc là 3?
:::
