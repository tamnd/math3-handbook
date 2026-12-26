---
title: Định lý phần dư Trung Hoa
source: content/F1-proofs/09-primes-congruences/06-chinese-remainder.md
source_hash: "19852ef7"
translator: agent
reviewed_by: ""
---

Một bà có một giỏ trứng. Khi bà lấy trứng ra mỗi lần ba quả, thì còn thừa hai quả. Khi bà lấy ra mỗi lần năm quả, thì còn thừa ba quả. Giỏ có thể có bao nhiêu quả trứng? Hãy thử các số có số dư 3 theo môđun 5: 3, 8, 13, 18, và cứ thế. Số dư của chúng theo môđun 3 là 0, 2, 1, 0, và cứ thế. Vậy 8 quả trứng thỏa mãn, và $8 + 15 = 23$, $38$, cùng mỗi số $\equiv 8 \pmod{15}$ cũng vậy. Gộp lại, hai điều kiện nói đúng một điều theo môđun 15.

## Hai đồng dư cùng lúc

::: theorem thm:chinese-remainder (Định lý phần dư Trung Hoa)
Cho $m, n \geq 1$ với $\gcd(m, n) = 1$, và cho $a$ và $b$ là các số nguyên. Khi đó có một số nguyên $x$ với
$$ x \equiv a \pmod{m} \quad \text{và} \quad x \equiv b \pmod{n} . $$
Nếu $x'$ là một số nguyên khác như vậy, thì $x' \equiv x \pmod{mn}$. Vậy có đúng một nghiệm $x$ với $0 \leq x < mn$.
:::

::: proof
Theo đẳng thức Bézout (@thm:bezout), có các số nguyên $u$ và $v$ với $um + vn = 1$. Khi đó $vn = 1 - um \equiv 1 \pmod{m}$ và $vn \equiv 0 \pmod{n}$. Tương tự, $um \equiv 0 \pmod{m}$ và $um \equiv 1 \pmod{n}$. Đặt
$$ x = a \cdot vn + b \cdot um . $$
Theo môđun $m$, số này là $a \cdot 1 + b \cdot 0 = a$, và theo môđun $n$, nó là $a \cdot 0 + b \cdot 1 = b$.

Về tính duy nhất, cho $x'$ là một nghiệm thứ hai. Khi đó $m \mid x' - x$ và $n \mid x' - x$. Vì $\gcd(m, n) = 1$, nên cũng có $mn \mid x' - x$ (@cor:div-coprime-product).
:::

::: lean thm:chinese-remainder
:::

Đây là **định lý phần dư Trung Hoa**. Tên của nó đến từ bài toán cổ nhất được biết thuộc loại này, trong cuốn sách Trung Hoa của Sunzi, viết vào khoảng giữa thế kỷ 3 và thế kỷ 5. Với bài toán quả trứng, $m = 3$ và $n = 5$, và $2 \cdot 3 + (-1) \cdot 5 = 1$, nên $u = 2$ và $v = -1$. Chứng minh cho
$$ x = 2 \cdot (-1) \cdot 5 + 3 \cdot 2 \cdot 3 = -10 + 18 = 8 . $$
@fig:crt-grid cho thấy toàn cảnh với $m = 3$ và $n = 5$. Đặt mỗi số từ 0 đến 14 vào hàng ứng với số dư của nó theo môđun 3 và cột ứng với số dư của nó theo môđun 5. Mỗi ô nhận đúng một số, và đó chính là điều định lý nói.

::: figure fig:crt-grid {fig=f1-crt-grid width=0.55}
Các số từ 0 đến 14 trong một lưới, xếp theo số dư của chúng theo môđun 3 (hàng) và theo môđun 5 (cột). Đi từ $x$ đến $x + 1$ là xuống một hàng và sang phải một cột, và quay vòng lại ở các mép. Đường đi qua mỗi ô trong 15 ô đúng một lần. Ô tô màu chứa 8, đáp số của bài toán quả trứng.
:::

Chứng minh cũng là một thuật toán: chạy thuật toán Euclid mở rộng để tìm $u$ và $v$, rồi tính $x$. Viết bằng Go:

```go file=examples/F1/crt/crt.go region=crt
// Solve returns the x with 0 <= x < m*n, x = a mod m and x = b mod n. The
// moduli must be coprime, with m, n >= 1; ok is false when gcd(m, n) != 1.
// With u*m + v*n = 1 from the extended algorithm, the number v*n is 1 mod m
// and 0 mod n, and u*m is 0 mod m and 1 mod n. So a*v*n + b*u*m works.
func Solve(a, m, b, n int64) (x int64, ok bool) {
    g, u, v := extendedGCD(m, n)
    if g != 1 {
        return 0, false
    }
    x = mod(a*v, m)*n + mod(b*u, n)*m
    return x % (m * n), true
}
```

Định lý mở rộng được cho nhiều hơn hai đồng dư, bằng quy nạp theo số đồng dư.

::: corollary cor:pc-crt-many (Nhiều đồng dư)
Cho $n_1, \dots, n_k \geq 1$ đôi một nguyên tố cùng nhau, nghĩa là $\gcd(n_i, n_j) = 1$ với $i \neq j$. Khi đó với các số nguyên $a_1, \dots, a_k$ bất kỳ, các đồng dư $x \equiv a_i \pmod{n_i}$ có một nghiệm chung, và nghiệm đó là duy nhất theo môđun $n_1 n_2 \cdots n_k$.
:::

::: proof
Quy nạp theo $k$. Trường hợp $k = 1$ là hiển nhiên. Với $k \geq 2$, giả thiết quy nạp cho một nghiệm $y$ của $k - 1$ đồng dư đầu tiên, duy nhất theo môđun $N = n_1 \cdots n_{k-1}$. Vậy $x$ là nghiệm của cả $k$ đồng dư khi và chỉ khi $x \equiv y \pmod{N}$ và $x \equiv a_k \pmod{n_k}$. Mỗi thừa số nguyên tố của $N$ chia hết một $n_i$ nào đó với $i < k$, nên nó không chia hết $n_k$. Do đó $\gcd(N, n_k) = 1$, và @thm:chinese-remainder cho một nghiệm, duy nhất theo môđun $N n_k$.
:::

::: lean cor:pc-crt-many
:::

::: example ex:pc-sunzi (Bài toán của Sunzi)
Sunzi hỏi một số chia cho 3 dư 2, chia cho 5 dư 3, và chia cho 7 dư 2. Hai điều kiện đầu cho $x \equiv 8 \pmod{15}$, như trong bài toán quả trứng. Bây giờ thử $8, 23, 38, \dots$ theo môđun 7: $8 \equiv 1$ và $23 \equiv 2$. Vậy $x \equiv 23 \pmod{105}$, và 23 là đáp số mà Sunzi đưa ra.
:::

## Lại nói về hàm phi Euler

Định lý giúp ta tính $\varphi$ dễ dàng. Trong @fig:crt-grid, một số $x$ nguyên tố cùng nhau với 15 khi và chỉ khi nó nguyên tố cùng nhau với 3 và với 5. Tức là khi hàng của nó không phải hàng 0 và cột của nó không phải cột 0. Có $2 \cdot 4 = 8$ ô như vậy, nên $\varphi(15) = 8 = \varphi(3) \varphi(5)$.

::: proposition prop:pc-phi-multiplicative (Phi của một tích)
Nếu $\gcd(m, n) = 1$ thì $\varphi(mn) = \varphi(m) \varphi(n)$.
:::

::: proof
Gửi mỗi $x$ với $0 \leq x < mn$ tới cặp $(x \bmod m, x \bmod n)$. Theo @thm:chinese-remainder, đây là một song ánh lên tập các cặp $(r, s)$ với $0 \leq r < m$ và $0 \leq s < n$. Một số $x$ nguyên tố cùng nhau với $mn$ khi và chỉ khi nó nguyên tố cùng nhau với $m$ và với $n$, vì một số nguyên tố chia hết $mn$ khi và chỉ khi nó chia hết $m$ hoặc $n$ (@thm:euclid-lemma). Ngoài ra $\gcd(x, m) = \gcd(x \bmod m, m)$ (@lem:gcd-step). Vậy song ánh gửi các $x$ nguyên tố cùng nhau với $mn$ đúng lên các cặp có $r$ nguyên tố cùng nhau với $m$ và $s$ nguyên tố cùng nhau với $n$. Có $\varphi(m) \varphi(n)$ cặp như vậy.
:::

::: lean prop:pc-phi-multiplicative
:::

Với một lũy thừa của số nguyên tố $p^k$, các số từ 1 đến $p^k$ không nguyên tố cùng nhau với $p^k$ là các bội của $p$, và có $p^{k-1}$ số như vậy. Vậy $\varphi(p^k) = p^k - p^{k-1}$. Nhờ mệnh đề trên, bạn tính được $\varphi(n)$ từ phân tích ra thừa số nguyên tố của $n$. Chẳng hạn, $\varphi(100) = \varphi(4) \varphi(25) = 2 \cdot 20 = 40$. Với hai số nguyên tố khác nhau $p$ và $q$,
$$ \varphi(pq) = (p - 1)(q - 1) . $$
Trường hợp này là nền tảng của mục sau.

::: pitfall pit:pc-crt-coprime
Định lý cần các môđun nguyên tố cùng nhau. Các đồng dư $x \equiv 1 \pmod{4}$ và $x \equiv 2 \pmod{6}$ không có nghiệm chung: đồng dư thứ nhất làm $x$ lẻ, còn đồng dư thứ hai làm $x$ chẵn. Khi các môđun không nguyên tố cùng nhau mà vẫn có nghiệm, thì nghiệm chỉ duy nhất theo môđun bội chung nhỏ nhất, không phải theo môđun tích. Đẳng thức $\varphi(mn) = \varphi(m) \varphi(n)$ cũng sai nếu thiếu điều kiện này: $\varphi(4) = 2$, nhưng $\varphi(2) \varphi(2) = 1$.
:::

::: check chk:pc-crt
1. Hãy giải $x \equiv 1 \pmod{4}$ và $x \equiv 2 \pmod{5}$.
2. Hãy tìm số $x$ dương nhỏ nhất chia cho 2, 3, 4, 5 và 6 đều dư 1, và là một bội của 7.
3. Hãy tính $\varphi(100)$ theo một cách thứ hai, bằng cách đếm các số từ 1 đến 100 không chia hết cho 2 và cũng không chia hết cho 5.
:::
