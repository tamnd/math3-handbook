---
title: Phép thử Miller-Rabin
source: content/T1-elementary-number-theory/11-primality-factoring/04-prt-miller-rabin.md
source_hash: "3fa8a071"
translator: agent
reviewed_by: ""
---

Modulo một số nguyên tố $p$, các căn bậc hai duy nhất của 1 là $\pm 1$, vì $p \mid (x - 1)(x + 1)$ buộc $p \mid x - 1$ hoặc $p \mid x + 1$. Phép thử Miller-Rabin tìm một căn bậc hai khác của 1 trong các lũy thừa mà phép thử Fermat vốn đã tính.

Cho $n$ lẻ, và viết $n - 1 = 2^s d$ với $d$ lẻ. Với một cơ sở $a$, mỗi số hạng của dãy
$$
a^d, \ a^{2d}, \ a^{4d}, \ \dots, \ a^{2^s d} = a^{n-1} \pmod n
$$
là bình phương của số hạng trước nó. Nếu $n$ là số nguyên tố, dãy kết thúc bằng 1 theo định lý Fermat, và hoặc $a^d \equiv 1$, hoặc số hạng đứng trước số 1 đầu tiên là $-1$ (@exr:prt-chain-prime).

::: definition def:prt-strong-pseudoprime (Số giả nguyên tố mạnh)
Cho $n$ lẻ và là hợp số, với $n - 1 = 2^s d$ và $d$ lẻ, và cho $1 \leq a \leq n - 1$. Khi đó $n$ là một **số giả nguyên tố mạnh** cơ sở $a$, và $a$ là một cơ sở nói dối mạnh của $n$, nếu $a^d \equiv 1 \pmod n$ hoặc $a^{2^r d} \equiv -1 \pmod n$ với một $r$ nào đó thỏa $0 \leq r < s$.
:::

::: lean def:prt-strong-pseudoprime
:::

**Phép thử Miller-Rabin** kiểm tra điều này với các cơ sở ngẫu nhiên.

::: algorithm alg:prt-miller-rabin (Phép thử Miller-Rabin)
1. cho một số lẻ $n \geq 5$ và một số vòng $t$
2. viết $n - 1 = 2^s d$ với $d$ lẻ
3. lặp lại $t$ lần
4. | chọn ngẫu nhiên $a$ với $2 \leq a \leq n - 2$, và đặt $x = a^d \bmod n$
5. | nếu $x = 1$ hoặc $x = n - 1$, chuyển sang vòng tiếp theo
6. | lặp lại $s - 1$ lần: thay $x$ bằng $x^2 \bmod n$, và nếu $x = n - 1$, chuyển sang vòng tiếp theo
7. | trả về “hợp số”
8. trả về “có lẽ nguyên tố”
:::

Khi phép thử trả lời “hợp số”, hoặc dãy đã đến 1 mà không đi qua $-1$, hoặc nó không bao giờ đến 1. Trong trường hợp đầu, nó đã tìm được $x$ với $x^2 \equiv 1$ và $x \not\equiv \pm 1$, nên $\gcd(x - 1, n)$ là một ước thực sự của $n$, như với 561 trong @fig:prt-opening. Bản Go dưới đây dùng các cơ sở cố định, được giải thích ở cuối mục.

```go file=examples/T1/primality/primality.go region=miller-rabin
// Strong reports whether the odd n >= 3 passes the Miller-Rabin test to the
// base a, with 1 <= a < n. Write n - 1 = 2^s d with d odd. Then n passes
// when a^d ≡ 1 or a^(2^r d) ≡ -1 (mod n) for some r < s.
func Strong(n, a uint64) bool {
    d, s := n-1, 0
    for d%2 == 0 {
        d /= 2
        s++
    }
    x := modarith.PowMod(a, d, n)
    if x == 1 || x == n-1 {
        return true
    }
    for r := 1; r < s; r++ {
        x = modarith.MulMod(x, x, n)
        if x == n-1 {
            return true
        }
        if x == 1 {
            return false // a square root of 1 that is not ±1
        }
    }
    return false
}

// bases are the first twelve primes. No composite n < 3.18 × 10^23 passes
// the test to all twelve, so they decide every n < 2^64.
var bases = []uint64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}

// IsPrime reports whether n is prime, for every n < 2^64.
func IsPrime(n uint64) bool {
    if n < 2 {
        return false
    }
    for _, p := range bases {
        if n%p == 0 {
            return n == p
        }
    }
    for _, a := range bases {
        if !Strong(n, a) {
            return false
        }
    }
    return true
}
```

Số giả nguyên tố mạnh cơ sở 2 nhỏ nhất là $2047 = 23 \cdot 89$. Ở đây $2046 = 2 \cdot 1023$ và $2^{11} = 2048 \equiv 1$, nên $2^{1023} = (2^{11})^{93} \equiv 1 \pmod{2047}$. Cơ sở 3 vạch trần nó.

## Phép thử nói dối thường xuyên đến đâu

Lập luận của @sec:prt-fermat chặn số cơ sở nói dối khi đã biết một phần tử khả nghịch trung thực. Với các cơ sở nói dối mạnh, phần tử khả nghịch trung thực luôn tồn tại.

::: lemma lem:prt-half (Một nửa số cơ sở vạch trần một hợp số)
Cho $n$ lẻ và là hợp số. Khi đó nhiều nhất $\varphi(n)/2$ phần tử khả nghịch modulo $n$ là cơ sở nói dối mạnh. Nếu $n = p^e$ với $e \geq 2$, thì nhiều nhất $p - 1$ phần tử là cơ sở nói dối mạnh, và $p - 1 \leq (n - 1)/4$.
:::

::: proof
Cho $n = p^e$ với $e \geq 2$. Một cơ sở nói dối mạnh $a$ có $a^{n-1} \equiv 1$. Viết $a \equiv g^i$ với một căn nguyên thủy $g$ modulo $p^e$ (@thm:ord-which-n), có cấp $\varphi = p^{e-1}(p - 1)$. Khi đó $a^{n-1} \equiv 1$ khi và chỉ khi $\varphi \mid i(n - 1)$, điều này đúng với $\gcd(n - 1, \varphi)$ giá trị của $i$ trong $0 \leq i < \varphi$. Vì $p \nmid n - 1$, số này là $\gcd(n - 1, p - 1) \leq p - 1$. Ngoài ra $4(p - 1) \leq (p - 1)(p + 1) \leq n - 1$.

Nếu không thì $n = n_1 n_2$ với $n_1, n_2 \geq 3$ nguyên tố cùng nhau. Vì $(-1)^d = -1$, có một phần tử khả nghịch $b$ với $b^{2^j d} \equiv -1$ với một $j < s$ nào đó; lấy $j$ lớn nhất có thể, và đặt $m = 2^j d$. Mỗi cơ sở nói dối mạnh $a$ có $a^m \equiv \pm 1$: hoặc $a^d \equiv 1$, hoặc $a^{2^r d} \equiv -1$ với $r \leq j$, và khi đó $a^m$ là một lũy thừa của $-1$. Theo @thm:zn-crt-map, có $c$ với $c \equiv b \pmod{n_1}$ và $c \equiv 1 \pmod{n_2}$. Khi đó $c^m \equiv -1 \pmod{n_1}$ và $c^m \equiv 1 \pmod{n_2}$, nên $c^m \not\equiv \pm 1 \pmod n$. Nếu $a^m \equiv \pm 1$, thì $(ac)^m \equiv \pm c^m \not\equiv \pm 1$. Vậy $a \mapsto ac$ ánh xạ một đối một các phần tử khả nghịch có $a^m \equiv \pm 1$ vào các phần tử khả nghịch không có tính chất này, và nhiều nhất một nửa số phần tử khả nghịch có tính chất đó.
:::

Sự thật còn tốt hơn. Năm 1980, Rabin và Monier chứng minh, độc lập với nhau, rằng cận là một phần tư [@rabin1980; @monier1980]. Chứng minh đếm các nghiệm của $x^{2^r d} \equiv -1$ modulo mỗi lũy thừa nguyên tố của $n$ bằng căn nguyên thủy, và có trong [@crandall2005].

::: theorem thm:prt-miller-rabin (Rabin và Monier)
Một hợp số lẻ $n$ có nhiều nhất $(n - 1)/4$ cơ sở nói dối mạnh.
:::

Cận này đạt được với $n = 9$, mà các cơ sở nói dối mạnh là 1 và 8. @fig:prt-liars cho thấy phần lớn các hợp số có ít hơn rất nhiều. Vậy $t$ vòng của @alg:prt-miller-rabin trả lời “có lẽ nguyên tố” cho một hợp số $n$ với xác suất nhiều nhất $4^{-t}$. Số Carmichael 561 có 10 cơ sở nói dối mạnh, so với 80 cơ sở nói dối Euler và 320 cơ sở nói dối Fermat.

::: figure fig:prt-liars {fig=t1-prt-liars width=0.85}
Tỉ lệ các cơ sở nói dối mạnh trong số các cơ sở $1 \leq a \leq n - 1$, với các hợp số lẻ $n < 2000$. Không tỉ lệ nào vượt quá $1/4$, giá trị mà $n = 9$ đạt tới. Tỉ lệ lớn kế tiếp là $5/21$, với $1891 = 31 \cdot 61$. Ba phần tư số các số có tỉ lệ dưới $1/100$. Các số Carmichael 561, 1105 và 1729 được đánh dấu.
:::

## Các cơ sở cố định

Với $n$ dưới một cận đã biết, một vài cơ sở cố định quyết định được tính nguyên tố. Không có hợp số $n < 2047$ nào là số giả nguyên tố mạnh cơ sở 2, và không có hợp số $n < 341550071728321$ nào là số giả nguyên tố mạnh theo cả bảy cơ sở nguyên tố đến 17 [@jaeschke1993]. Năm 2017, Sorenson và Webster chứng tỏ rằng mười hai cơ sở nguyên tố đến 37 quyết định mọi $n < 3.18 \times 10^{23}$, và mười ba cơ sở đến 41 quyết định mọi $n < 3.31 \times 10^{24}$ [@sorenson2017]. Vậy `IsPrime` ở trên là một chứng minh tính nguyên tố với mọi $n < 2^{64}$.

Năm 1976, Miller chứng minh rằng nếu giả thuyết Riemann tổng quát đúng, thì các cơ sở đến một hằng số nhân $(\log n)^2$ quyết định được tính nguyên tố [@miller1976]. Rabin biến phép thử thành thuật toán ngẫu nhiên ở trên, không cần giả thuyết nào nhưng không cho chứng minh [@rabin1980].

::: check chk:prt-miller-rabin
1. Tính dãy với $n = 1105$ và $a = 2$, và dùng nó để tìm một ước thực sự của 1105.
2. Kiểm tra rằng 1 và 8 là các cơ sở nói dối mạnh của 9.
3. Cần bao nhiêu vòng của @alg:prt-miller-rabin để đưa khả năng trả lời sai xuống dưới $2^{-128}$?
:::
