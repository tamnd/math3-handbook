---
title: Những môđun nào có căn nguyên thủy
source: content/T1-elementary-number-theory/02-primitive-roots/04-ord-which-n.md
source_hash: "e46d27e3"
translator: agent
reviewed_by: ""
---

@fig:ord-orders-table cho thấy có căn nguyên thủy modulo 9, 18 và 2, 4, nhưng không có modulo 8, 12, 15, 16 và 20. Mục này giải thích quy luật đó. Ta đi từ một số nguyên tố $p$ tới các lũy thừa $p^k$ của nó, rồi tới $2p^k$, và sau đó chỉ ra rằng không môđun nào khác có căn nguyên thủy.

## Từ p tới các lũy thừa của nó

Bước từ $p$ tới $p^k$ dựa trên một phép tính với định lý nhị thức.

::: proposition prop:ord-lift-step (Nâng 1 cộng một bội của một lũy thừa nguyên tố lên lũy thừa p)
Cho $p$ là một số nguyên tố, $m \geq 1$, và $x = 1 + p^m u$ với $p \nmid u$. Nếu $p$ lẻ, hoặc nếu $p = 2$ và $m \geq 2$, thì $x^p = 1 + p^{m+1} u'$ với $p \nmid u'$.
:::

::: proof
Theo định lý nhị thức,
$$
x^p = 1 + p \cdot p^m u + \binom{p}{2} p^{2m} u^2 + \sum_{i=3}^{p} \binom{p}{i} p^{im} u^i.
$$
Số hạng thứ hai là $p^{m+1} u$. Với $p$ lẻ, $p$ chia hết $\binom{p}{2}$, nên số hạng thứ ba chia hết cho $p^{2m+1}$, và $2m + 1 \geq m + 2$. Các số hạng với $i \geq 3$ chia hết cho $p^{3m}$, và $3m \geq m + 2$. Vậy $x^p = 1 + p^{m+1}(u + pt)$ với một số nguyên $t$, và $p \nmid u + pt$. Với $p = 2$ tổng là $x^2 = 1 + 2^{m+1} u + 2^{2m} u^2 = 1 + 2^{m+1}(u + 2^{m-1} u^2)$, và $u + 2^{m-1} u^2$ lẻ khi $u$ lẻ và $m \geq 2$.
:::

::: proposition prop:ord-lift-prime-power (Căn nguyên thủy modulo lũy thừa của số nguyên tố lẻ)
Cho $p$ là một số nguyên tố lẻ và $g$ là một căn nguyên thủy modulo $p$.

1. Nếu $g^{p-1} \not\equiv 1 \pmod{p^2}$, thì $g$ là một căn nguyên thủy modulo $p^k$ với mọi $k \geq 1$.
2. Nếu $g^{p-1} \equiv 1 \pmod{p^2}$, thì $g + p$ là một căn nguyên thủy modulo $p$ với $(g + p)^{p-1} \not\equiv 1 \pmod{p^2}$.

Vậy $p^k$ có một căn nguyên thủy với mọi $k \geq 1$.
:::

::: proof
1. Viết $g^{p-1} = 1 + pu$. Khi đó $p \nmid u$, vì $g^{p-1} \not\equiv 1 \pmod{p^2}$. Áp dụng @prop:ord-lift-step $j$ lần: $g^{(p-1)p^j} = 1 + p^{j+1} u_j$ với $p \nmid u_j$. Bây giờ cho $d$ là cấp của $g$ modulo $p^k$. Từ $g^d \equiv 1 \pmod{p^k}$ ta được $g^d \equiv 1 \pmod p$, nên $p - 1$ chia hết $d$. Đồng thời $d$ chia hết $\varphi(p^k) = p^{k-1}(p - 1)$. Vậy $d = (p - 1)p^j$ với $j \leq k - 1$. Nhưng $g^{(p-1)p^j} \equiv 1 \pmod{p^k}$ đòi hỏi $j + 1 \geq k$. Vậy $j = k - 1$, và $d = \varphi(p^k)$.
2. Theo định lý nhị thức, $(g + p)^{p-1} \equiv g^{p-1} + (p - 1) g^{p-2} p \equiv 1 - p g^{p-2} \pmod{p^2}$, và $p g^{p-2} \not\equiv 0 \pmod{p^2}$, vì $p \nmid g$. Lớp của $g + p$ modulo $p$ là lớp của $g$, nên nó là một căn nguyên thủy modulo $p$.
:::

::: pitfall pit:ord-lift-fails (Một căn nguyên thủy modulo p có thể không còn là căn nguyên thủy modulo p bình phương)
Trường hợp của phần 2 có xảy ra, nhưng hiếm. Số 10 là một căn nguyên thủy modulo 487, và đồng thời $10^{486} \equiv 1 \pmod{487^2}$. Vậy 10 có cấp 486 modulo $487^2$, không phải $\varphi(487^2) = 486 \cdot 487$, và $10 + 487 = 497$ là một căn nguyên thủy modulo mọi lũy thừa của 487. Với cơ số 2, các số nguyên tố duy nhất nhỏ hơn $10^{15}$ với $2^{p-1} \equiv 1 \pmod{p^2}$ là 1093 và 3511.
:::

Với $2p^k$, lưu ý rằng $\varphi(2p^k) = \varphi(p^k)$. Cho $g$ là một căn nguyên thủy modulo $p^k$, và cho $h$ là số lẻ trong hai số $g$ và $g + p^k$. Khi đó $h$ là khả nghịch modulo $2p^k$, và $\operatorname{ord}_{2p^k}(h) = \operatorname{lcm}(\operatorname{ord}_2(h), \operatorname{ord}_{p^k}(h)) = \operatorname{lcm}(1, \varphi(p^k)) = \varphi(2p^k)$. Vậy $h$ là một căn nguyên thủy modulo $2p^k$. Ví dụ 2 là một căn nguyên thủy modulo 9, nên $2 + 9 = 11$ là một căn nguyên thủy modulo 18.

## Các lũy thừa của 2

Modulo 2 phần tử khả nghịch 1 là một căn nguyên thủy, và modulo 4 phần tử khả nghịch 3 là một căn nguyên thủy. Từ 8 trở đi, không phần tử khả nghịch nào là căn nguyên thủy.

::: proposition prop:ord-two-power (Các phần tử khả nghịch modulo một lũy thừa của 2)
Cho $k \geq 3$. Mọi số lẻ $a$ đều có $a^{2^{k-2}} \equiv 1 \pmod{2^k}$, và 5 có cấp $2^{k-2}$ modulo $2^k$. Mỗi phần tử khả nghịch modulo $2^k$ đồng dư với đúng một trong các số $\pm 5^j$ với $0 \leq j < 2^{k-2}$. Đặc biệt $2^k$ không có căn nguyên thủy.
:::

::: proof
Với $a$ lẻ, $a^2 - 1 = (a - 1)(a + 1)$ là tích của hai số chẵn liên tiếp, nên $8 \mid a^2 - 1$. Nếu $x \equiv 1 \pmod{2^m}$ với $m \geq 1$, thì $x^2 - 1 = (x - 1)(x + 1)$ và $x + 1$ chẵn, nên $x^2 \equiv 1 \pmod{2^{m+1}}$. Bắt đầu từ $a^2 \equiv 1 \pmod 8$ và bình phương $k - 3$ lần cho $a^{2^{k-2}} \equiv 1 \pmod{2^k}$.

Bây giờ $5 = 1 + 2^2 \cdot 1$, và @prop:ord-lift-step với $p = 2$ cho $5^{2^j} = 1 + 2^{j+2} u_j$ với $u_j$ lẻ. Vậy $5^{2^{k-3}} \not\equiv 1 \pmod{2^k}$. Cấp của 5 chia hết $2^{k-2}$ và không chia hết $2^{k-3}$, nên nó bằng $2^{k-2}$.

$2^{k-2}$ lũy thừa $5^j$ với $0 \leq j < 2^{k-2}$ khác nhau theo @prop:ord-divides, và tất cả đều $\equiv 1 \pmod 4$. Các số đối của chúng cũng khác nhau, và tất cả đều $\equiv 3 \pmod 4$. Đây là $2^{k-1} = \varphi(2^k)$ phần tử khả nghịch khác nhau, nên chúng là mọi phần tử khả nghịch. Cấp lớn nhất là $2^{k-2} < \varphi(2^k)$.
:::

@fig:ord-power-cycles cho thấy trường hợp $k = 4$. Modulo 16, các lũy thừa của 5 là 1, 5, 9, 13, và các số đối 15, 11, 7, 3 của chúng cho các phần tử khả nghịch còn lại.

::: figure fig:ord-power-cycles {fig=t1-ord-power-cycles width=0.45}
Tám phần tử khả nghịch modulo 16. Các lũy thừa của 3 (màu xanh) là 1, 3, 9, 11, và các lũy thừa của 5 (màu cam) là 1, 5, 9, 13. Cả hai chu trình đều có độ dài 4, một nửa của $\varphi(16) = 8$, và không phần tử khả nghịch nào có cấp 8.
:::

## Định lý chính

::: theorem thm:ord-which-n (Những môđun nào có căn nguyên thủy)
Cho $n \geq 2$. Có một căn nguyên thủy modulo $n$ khi và chỉ khi $n$ là 2, 4, $p^k$ hoặc $2p^k$, với một số nguyên tố lẻ $p$ và $k \geq 1$.
:::

::: proof
Với 2 và 4 ta có các căn nguyên thủy 1 và 3, và với $p^k$ và $2p^k$ ta đã chỉ ra rằng một căn nguyên thủy tồn tại. Mọi $n \geq 2$ khác hoặc là $2^k$ với $k \geq 3$, không có căn nguyên thủy theo @prop:ord-two-power, hoặc là một tích $n = m_1 m_2$ với $\gcd(m_1, m_2) = 1$, $m_1 > 2$ và $m_2 > 2$. Thật vậy, một cách tách như vậy tồn tại khi $n$ có hai thừa số nguyên tố lẻ, hoặc khi $4 \mid n$ và $n$ có một thừa số nguyên tố lẻ.

Trong trường hợp thứ hai $\varphi(m_1)$ và $\varphi(m_2)$ đều chẵn, vì $\varphi(m)$ chẵn với mọi $m > 2$. Cho $L = \operatorname{lcm}(\varphi(m_1), \varphi(m_2))$. Cả hai $\varphi(m_i)$ đều chẵn, nên $L \leq \varphi(m_1)\varphi(m_2)/2 < \varphi(n)$. Với mỗi phần tử khả nghịch $a$ modulo $n$, định lý Euler cho $a^L \equiv 1$ modulo $m_1$ và modulo $m_2$, nên modulo $n$. Vậy mọi cấp đều nhiều nhất là $L < \varphi(n)$.
:::

::: lean thm:ord-which-n
:::

Các môđun đến 20 không có căn nguyên thủy là 8, 12, 15, 16 và 20, như @fig:ord-orders-table cho thấy. Chẳng hạn modulo 15, $L = \operatorname{lcm}(2, 4) = 4$, và mọi phần tử khả nghịch đều có $a^4 \equiv 1$.

::: check chk:ord-which-n
1. Số nào trong các số 18, 25, 28, 50, 54 và 100 có căn nguyên thủy?
2. 2 là một căn nguyên thủy modulo 3. Nó có là căn nguyên thủy modulo 9 và modulo 27 không?
3. Hãy viết 7 modulo 16 dưới dạng $\pm 5^j$.
:::
