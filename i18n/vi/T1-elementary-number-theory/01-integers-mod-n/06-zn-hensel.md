---
title: Nâng lên lũy thừa nguyên tố
source: content/T1-elementary-number-theory/01-integers-mod-n/06-zn-hensel.md
source_hash: "7cd9a454"
translator: agent
reviewed_by: ""
---

Theo @prop:zn-root-count, các nghiệm của $f$ modulo $n$ đến từ các nghiệm modulo các lũy thừa nguyên tố $p^k$ trong $n$. Mục này tìm các nghiệm đó từ các nghiệm modulo $p$, mỗi lần một lũy thừa của $p$.

## Một bước lên

Xét $x^2 \equiv 2 \pmod 7$. Các nghiệm của nó là 3 và 4, vì $9 = 7 + 2$ và $16 = 14 + 2$. Một nghiệm modulo 49 phải là một nghiệm modulo 7, nên nó có dạng $3 + 7t$ hoặc $4 + 7t$. Thử $3 + 7t$:
$$ (3 + 7t)^2 - 2 = 7 + 42t + 49t^2 \equiv 7(1 + 6t) \pmod{49} . $$
Số này bằng 0 modulo 49 khi và chỉ khi $1 + 6t \equiv 0 \pmod 7$, tức là $t \equiv 1$. Vậy 10 là một nghiệm modulo 49, và thật vậy $100 - 2 = 98 = 2 \cdot 49$. Điều kiện cho $t$ là bậc nhất, và hệ số 6 của nó là đạo hàm $2x$ tại $x = 3$. Điều này xảy ra trong trường hợp tổng quát.

Với một đa thức $f(x) = \sum c_k x^k$ có hệ số nguyên, đạo hàm của nó là $f'(x) = \sum k c_k x^{k-1}$, cũng có hệ số nguyên. Định lý nhị thức cho, với các số nguyên $a$ và $h$,
$$ f(a + h) = f(a) + h f'(a) + h^2 g(a, h) , $$
trong đó $g$ là một đa thức theo $a$ và $h$ với hệ số nguyên. Không cần phép chia nào, nên công thức đúng modulo mọi $n$.

::: theorem thm:zn-hensel (Nâng nghiệm Hensel)
Cho $p$ là một số nguyên tố, cho $f$ có hệ số nguyên, cho $j \geq 1$, và cho $f(a) \equiv 0 \pmod{p^j}$ với $p \nmid f'(a)$. Khi đó trong $p$ lớp $a + t p^j$ với $0 \leq t < p$, có đúng một lớp là nghiệm của $f$ modulo $p^{j+1}$. Nó có
$$ t \equiv -\frac{f(a)}{p^j} \cdot f'(a)^{-1} \pmod p . $$
Vậy mỗi nghiệm $a$ modulo $p$ với $p \nmid f'(a)$ đồng dư với đúng một nghiệm modulo $p^k$, với mỗi $k \geq 1$.
:::

::: proof
Viết $f(a) = c p^j$ và đặt $h = t p^j$. Vì $2j \geq j + 1$, $p^{j+1}$ chia hết $h^2$, và công thức trên cho
$$ f(a + t p^j) \equiv p^j (c + t f'(a)) \pmod{p^{j+1}} . $$
Số này bằng 0 khi và chỉ khi $c + t f'(a) \equiv 0 \pmod p$. Vì $f'(a)$ là khả nghịch modulo $p$, @thm:zn-linear-congruence cho đúng một $t$ modulo $p$, chính là giá trị trong phát biểu. Nghiệm mới $a + t p^j$ có $f'(a + t p^j) \equiv f'(a) \not\equiv 0 \pmod p$, nên có thể lặp lại bước này từ $j = 1$ đến $j = k - 1$. Một nghiệm modulo $p^k$ đồng dư với $a$ modulo $p$ rút gọn thành một nghiệm modulo mỗi $p^j$ với $j < k$, nên nó chính là nghiệm mà các bước tạo ra.
:::

Bước này là **nâng nghiệm Hensel**. Một nghiệm $a$ với $p \nmid f'(a)$ là một nghiệm đơn modulo $p$. Định lý nói rằng một nghiệm đơn nâng lên thành đúng một nghiệm modulo mỗi lũy thừa của $p$. Dạng của nó cho các số $p$-adic được gọi là bổ đề Hensel.

::: algorithm alg:zn-hensel (Nâng một nghiệm đơn)
1. cho $f$, một số nguyên tố $p$, một nghiệm $a$ của $f$ modulo $p$ với $p \nmid f'(a)$, và $k \geq 1$
2. cho $u$ là nghịch đảo của $f'(a)$ modulo $p$, và cho $q = p$
3. lặp lại $k - 1$ lần
4. | cho $c = f(a)/q$, tính modulo $p$
5. | thay $a$ bằng $a + q \cdot (-c u \bmod p)$, và $q$ bằng $qp$
6. trả về $a$, nghiệm của $f$ modulo $p^k$ đồng dư với $a$ ban đầu modulo $p$
:::

Thuật toán giữ $u$ cố định, vì $f'$ của nghiệm mới bằng $f'(a)$ modulo $p$. Trong gói Go, nghịch đảo đến từ `Inverse` của @sec:zn-computing, và `Eval` tính $f(a)$ modulo $pq$.

```go file=examples/T1/modarith/modarith.go region=hensel
    q := p // a is a root of f modulo q = p^j
    for j := 1; j < k; j++ {
        c := Eval(f, a, q*p) / q // f(a) ≡ c·q (mod pq)
        t := MulMod(p-c, u, p)   // t ≡ -c / f'(a) (mod p)
        a += t * q               // a root modulo pq
        q *= p
    }
    return a, true
```

::: example ex:zn-hensel-two (Các căn bậc hai của 2 modulo $7^4$)
Với $f(x) = x^2 - 2$ và $a = 3$, $f'(3) = 6 \equiv -1$, nên $u = -1$ và $t \equiv c$. Bước một: $c = 7/7 = 1$, nên $a = 3 + 7 = 10$. Bước hai: $f(10) = 98 = 2 \cdot 49$, nên $a = 10 + 2 \cdot 49 = 108$. Bước ba: $f(108) = 11662 = 34 \cdot 343$ và $34 \equiv 6$, nên $a = 108 + 6 \cdot 343 = 2166$. Thật vậy $2166^2 - 2 = 1954 \cdot 2401$. Trong cơ số 7 các nghiệm được viết là $(3)_7$, $(13)_7$, $(213)_7$ và $(6213)_7$: mỗi bước thêm một chữ số ở bên trái, như @fig:zn-hensel-tree cho thấy.
:::

::: figure fig:zn-hensel-tree {fig=t1-zn-hensel-tree width=0.9}
Các nghiệm của $x^2 \equiv 2$ modulo $7$, $7^2$, $7^3$ và $7^4$, trong cơ số 7. Mỗi nghiệm modulo $7^j$ có đúng một con modulo $7^{j+1}$, tìm được bằng một chữ số mới. Nghiệm 3 lớn lên thành 10, 108 và 2166, và nghiệm 4 thành 39, 235 và 235, với chữ số mới là 0. Hai nghiệm modulo $7^k$ có tổng bằng $7^k$.
:::

## Khi đạo hàm triệt tiêu

Nếu $p \mid f'(a)$, chứng minh cho thấy $f(a + t p^j) \equiv f(a) \pmod{p^{j+1}}$ với mọi $t$. Vậy hoặc cả $p$ lớp $a + t p^j$ đều là nghiệm modulo $p^{j+1}$, khi $p^{j+1} \mid f(a)$, hoặc không lớp nào là nghiệm. Các nghiệm có thể nhân lên hoặc biến mất.

::: example ex:zn-hensel-singular (Các căn bậc hai của 1 modulo 16)
Với $f(x) = x^2 - 1$ và $p = 2$, $f'(x) = 2x$ luôn chẵn. Modulo 8 các nghiệm là 1, 3, 5 và 7. Vì $f(1) = 0$ và $f(7) = 48$ là bội của 16, các nghiệm 1 và 7 cho $1, 9$ và $7, 15$ modulo 16. Vì $f(3) = 8$ và $f(5) = 24$ không là bội của 16, các nghiệm 3 và 5 không cho gì. Vậy $x^2 \equiv 1 \pmod{16}$ lại có bốn nghiệm: 1, 7, 9 và 15.
:::

Bây giờ ta có thể đếm các nghiệm của $x^2 \equiv 1$. Với một số nguyên tố lẻ $p$ các nghiệm $\pm 1$ là đơn, vì $f'(\pm 1) = \pm 2$, nên có hai nghiệm modulo mỗi $p^k$. Modulo $2^k$ có 1, 2 và 4 nghiệm với $k = 1$, $k = 2$ và $k \geq 3$ (@exr:zn-square-roots-of-one). Theo @prop:zn-root-count, $N(n)$ là một lũy thừa của 2, và @fig:zn-root-counts cho thấy các giá trị với $n \leq 100$.

::: figure fig:zn-root-counts {fig=t1-zn-root-counts width=0.95}
Số $N(n)$ các nghiệm của $x^2 \equiv 1 \pmod n$ với $2 \leq n \leq 100$. Mỗi lũy thừa nguyên tố lẻ trong $n$ nhân đôi số nghiệm, và lũy thừa của 2 trong $n$ nhân nó với 1, 2 hoặc 4. Giá trị lớn nhất, 8, xuất hiện tại 24, 40, 48, 56, 60, 72, 80, 84, 88 và 96.
:::

::: check chk:zn-hensel
1. Hãy nâng nghiệm 2 của $x^2 + 1 \equiv 0 \pmod 5$ thành một nghiệm modulo 25.
2. Hãy tìm các nghiệm của $x^2 \equiv 1 \pmod{36}$.
3. Tại sao phép nâng nghiệm Hensel không thể bắt đầu từ nghiệm 0 của $x^2 \equiv 0 \pmod p$?
:::
