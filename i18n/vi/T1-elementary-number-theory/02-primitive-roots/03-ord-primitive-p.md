---
title: Căn nguyên thủy modulo một số nguyên tố
source: content/T1-elementary-number-theory/02-primitive-roots/03-ord-primitive-p.md
source_hash: "bd402ced"
translator: agent
reviewed_by: ""
---

Một phần tử khả nghịch mà các lũy thừa của nó cho mọi phần tử khả nghịch là loại có ích nhất. Mục này chỉ ra rằng mọi số nguyên tố đều có một phần tử như vậy, và đưa ra một phép thử nhanh cùng một chương trình để tìm nó.

::: definition def:ord-primitive-root (Căn nguyên thủy)
Cho $n \geq 2$. Một số nguyên $g$ với $\gcd(g, n) = 1$ là một **căn nguyên thủy** modulo $n$ nếu $\operatorname{ord}_n(g) = \varphi(n)$.
:::

::: lean def:ord-primitive-root
:::

Nếu $g$ là một căn nguyên thủy modulo $n$, thì $\varphi(n)$ lũy thừa $1, g, \dots, g^{\varphi(n)-1}$ là các phần tử khả nghịch khác nhau theo @prop:ord-divides. Chỉ có $\varphi(n)$ phần tử khả nghịch, nên mọi phần tử khả nghịch là một lũy thừa của $g$. Modulo 11, 2 là một căn nguyên thủy, còn 3 thì không.

::: theorem thm:ord-primitive-p (Căn nguyên thủy modulo một số nguyên tố)
Mọi số nguyên tố $p$ đều có một căn nguyên thủy. Có đúng $\varphi(p - 1)$ căn nguyên thủy modulo $p$ trong các số $1, \dots, p - 1$. Nếu $g$ là một trong số đó, thì các căn còn lại là các lũy thừa $g^k$ với $1 \leq k < p - 1$ và $\gcd(k, p - 1) = 1$.
:::

::: proof
Lấy $d = p - 1$ trong @prop:ord-count-of-order-d: có $\varphi(p - 1) \geq 1$ phần tử khả nghịch cấp $p - 1$. Mỗi phần tử khả nghịch là một lũy thừa $g^k$ với $0 \leq k < p - 1$, và theo @prop:ord-order-of-power nó có cấp $p - 1$ khi và chỉ khi $\gcd(k, p - 1) = 1$.
:::

::: lean thm:ord-primitive-p
:::

Modulo 11 có $\varphi(10) = 4$ căn nguyên thủy: $2$, $2^3 = 8$, $2^7 \equiv 7$ và $2^9 \equiv 6$. Modulo 13 có $\varphi(12) = 4$ căn: 2, 6, 7 và 11. Chứng minh không cho ta biết cách tìm một căn. Nó đếm chúng, và phép đếm cho thấy chúng phổ biến. Chúng chiếm tỉ lệ $\varphi(p - 1)/(p - 1)$ của mọi phần tử khả nghịch, tỉ lệ này ít nhất là một phần tư khi $p - 1$ chỉ có các thừa số nguyên tố 2 và 3.

## Một phép thử căn nguyên thủy

Kiểm tra $g$ là một căn nguyên thủy bằng cách tính mọi lũy thừa của nó tốn $p - 2$ phép nhân. Một vài lũy thừa là đủ.

::: proposition prop:ord-test (Một phép thử căn nguyên thủy)
Cho $n \geq 2$ và $\gcd(g, n) = 1$. Khi đó $g$ là một căn nguyên thủy modulo $n$ khi và chỉ khi
$$
g^{\varphi(n)/q} \not\equiv 1 \pmod n
$$
với mỗi số nguyên tố $q$ chia hết $\varphi(n)$.
:::

::: proof
Cho $d = \operatorname{ord}_n(g)$, một ước của $\varphi(n)$. Nếu $d = \varphi(n)$, thì $d$ không chia hết $\varphi(n)/q$, nên $g^{\varphi(n)/q} \not\equiv 1$ theo @prop:ord-divides. Nếu $d < \varphi(n)$, thì $\varphi(n)/d > 1$ có một thừa số nguyên tố $q$. Số $q$ này chia hết $\varphi(n)$, và $d$ chia hết $\varphi(n)/q$, nên $g^{\varphi(n)/q} \equiv 1$.
:::

::: example ex:ord-test-41 (Căn nguyên thủy nhỏ nhất modulo 41)
Ở đây $p - 1 = 40 = 2^3 \cdot 5$, nên ta thử các số mũ $40/2 = 20$ và $40/5 = 8$. Vì $2^{10} = 1024 = 25 \cdot 41 - 1$, ta được $2^{20} \equiv 1$, và 2 không đạt. Vì $3^4 = 81 \equiv -1$, ta được $3^8 \equiv 1$, và 3 không đạt. Bình phương $4 = 2^2$ cũng không đạt, vì $4^{20} = 2^{40}$. Với 5, $5^4 = 625 \equiv 10$ và $5^{20} = (5^4)^5 \equiv 10^5 \equiv 1$, và 5 không đạt. Với 6, $6^2 \equiv -5$, $6^4 \equiv 25$, $6^8 \equiv 625 \equiv 10$ và $6^{20} = (6^4)^5 \equiv 25^5 \equiv -1$. Vậy 6 là căn nguyên thủy nhỏ nhất modulo 41.
:::

Phép thử cần các thừa số nguyên tố của $\varphi(n)$. Với một số nguyên tố $p$ có hàng trăm chữ số, phân tích $p - 1$ có thể khó. Đây là lý do các chương trình cần một căn nguyên thủy thường chọn $p$ với $p - 1 = 2q$ cho một số nguyên tố $q$. Khi đó $g$ là một căn nguyên thủy khi và chỉ khi $g^2 \not\equiv 1$ và $g^q \not\equiv 1$.

## Hai thuật toán

Cùng ý tưởng đó tính được cấp của mọi phần tử khả nghịch. Bắt đầu từ $k = \varphi(n)$. Với mỗi số nguyên tố $q$ của $\varphi(n)$, chia $k$ cho $q$ chừng nào $q \mid k$ và $a^{k/q} \equiv 1$.

::: algorithm alg:ord-order (Cấp từ các thừa số của phi(n))
1. cho $n \geq 2$, một phần tử khả nghịch $a$, và các số nguyên tố $q_1, \dots, q_r$ chia hết $\varphi(n)$
2. cho $k = \varphi(n)$
3. với $i = 1$ đến $r$
4. | khi $q_i \mid k$ và $a^{k/q_i} \equiv 1 \pmod n$
5. | | thay $k$ bằng $k/q_i$
6. trả về $k$, chính là $\operatorname{ord}_n(a)$
:::

Ở mỗi bước $a^k \equiv 1$, nên cấp chia hết $k$. Khi vòng lặp cho $q_i$ kết thúc, số mũ của $q_i$ trong $k$ bằng số mũ của nó trong cấp, và các bước sau không thay đổi nó. Vậy kết quả là cấp. Hàm Go `Order` của gói `modarith` làm theo thuật toán, với $\varphi(n)$ và các số nguyên tố của nó lấy từ phép chia thử.

```go file=examples/T1/modarith/order.go region=order
    k := Phi(n) // a^k ≡ 1 by Euler's theorem
    qs, _ := Factor(k)
    for _, q := range qs {
        for k%q == 0 && PowMod(a, k/q, n) == 1 {
            k /= q // a^(k/q) ≡ 1 too, so the order divides k/q
        }
    }
    return k, true
```

Để tìm căn nguyên thủy nhỏ nhất modulo $p$, hãy thử $g = 2, 3, \dots$ bằng phép thử của @prop:ord-test.

::: algorithm alg:ord-primitive-root (Căn nguyên thủy nhỏ nhất modulo p)
1. cho một số nguyên tố lẻ $p$ và các số nguyên tố $q_1, \dots, q_r$ chia hết $p - 1$
2. với $g = 2, 3, \dots$
3. | nếu $g^{(p-1)/q_i} \not\equiv 1 \pmod p$ với $i = 1, \dots, r$, trả về $g$
:::

```go file=examples/T1/modarith/order.go region=primroot
    qs, _ := Factor(p - 1)
    for g := uint64(2); ; g++ {
        ok := true
        for _, q := range qs {
            if PowMod(g, (p-1)/q, p) == 1 {
                ok = false // the order of g divides (p-1)/q
                break
            }
        }
        if ok {
            return g
        }
    }
```

Vòng lặp kết thúc, theo @thm:ord-primitive-p. Các căn nguyên thủy nhỏ nhất của các số nguyên tố nhỏ hơn 100 là

$$
\begin{array}{c|ccccccccccccc} p & 3 & 5 & 7 & 11 & 13 & 17 & 19 & 23 & 29 & 31 & 37 & 41 & 43 \\ g & 2 & 2 & 3 & 2 & 2 & 3 & 2 & 5 & 2 & 3 & 2 & 6 & 3 \\ \hline p & 47 & 53 & 59 & 61 & 67 & 71 & 73 & 79 & 83 & 89 & 97 & & \\ g & 5 & 2 & 2 & 2 & 2 & 7 & 5 & 3 & 2 & 3 & 5 & & \end{array}
$$

@fig:ord-least-root vẽ căn nguyên thủy nhỏ nhất của mọi số nguyên tố nhỏ hơn 1000. Nó thường nhỏ, và giá trị lớn nhất trong khoảng này là 21, với $p = 409$. Chưa biết công thức nào cho nó, và tính đến tháng 12 năm 2026 chưa có chứng minh nào đã được bình duyệt rằng nó nhỏ hơn một lũy thừa cố định của $\log p$ với mọi $p$ lẻ.

::: figure fig:ord-least-root {fig=t1-ord-least-root width=0.95}
Căn nguyên thủy nhỏ nhất $g(p)$ của mỗi số nguyên tố $p < 1000$. Phần lớn các giá trị là 2, 3, 5 hoặc 6. Giá trị lớn nhất là $g(409) = 21$ (màu cam).
:::

::: check chk:ord-primitive-p
1. Hãy tìm mọi căn nguyên thủy modulo 7.
2. Hãy dùng @prop:ord-test để chỉ ra rằng 2 là một căn nguyên thủy modulo 29.
3. Biết rằng 3 là một căn nguyên thủy modulo 17, hãy liệt kê mọi căn nguyên thủy modulo 17.
:::
