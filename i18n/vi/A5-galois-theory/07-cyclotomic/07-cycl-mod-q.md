---
title: Đa thức chia đường tròn modulo một số nguyên tố
source: content/A5-galois-theory/07-cyclotomic/07-cycl-mod-q.md
source_hash: "28499eaa"
translator: agent
reviewed_by: ""
---

$\Phi_n$ bất khả quy trên $\mathbb{Q}$, nhưng nó có thể phân tích được modulo một số nguyên tố $q$. A4 đã tìm bậc của các nhân tử khi $q \nmid n$ (@prop:irrt-cyclotomic-mod-q). Ở đây tự đẳng cấu Frobenius của Chương 5 cho cùng câu trả lời trong một dòng. Một hệ quả là lập luận của Euclid cho các số nguyên tố $q \equiv 1 \pmod n$.

## Sự phân tích

Cho $q$ là một số nguyên tố với $q \nmid n$, và cho $e$ là cấp của $q$ modulo $n$, tức là số $e \geq 1$ nhỏ nhất với $q^e \equiv 1 \pmod n$. Viết $\bar\Phi_n$ cho ảnh của $\Phi_n$ trong $\mathbb{F}_q[x]$.

::: theorem thm:cycl-mod-q (Đa thức chia đường tròn modulo một số nguyên tố)
Cho $q$ là một số nguyên tố với $q \nmid n$, và cho $e$ là cấp của $q$ modulo $n$. Khi đó $\bar\Phi_n$ là tích của $\varphi(n)/e$ đa thức monic bất khả quy phân biệt trong $\mathbb{F}_q[x]$, mỗi đa thức có bậc $e$. Đặc biệt:

1. $\bar\Phi_n$ là tích của các nhân tử bậc nhất đúng khi $q \equiv 1 \pmod n$;
2. $\bar\Phi_n$ bất khả quy đúng khi $q$ sinh ra $(\mathbb{Z}/n\mathbb{Z})^\times$.
:::

::: proof
Cho $F$ là một trường phân rã của $x^n - 1$ trên $\mathbb{F}_q$. Theo @prop:cycl-roots-cyclic, các căn bậc $n$ của đơn vị của nó tạo thành một nhóm cyclic cấp $n$. Trước hết ta chứng tỏ rằng, với mỗi $d \mid n$, $\bar\Phi_d$ là tích của các $x - \beta$ trên các $\beta \in F$ có cấp $d$. Rút gọn @prop:cycl-product modulo $q$ cho $x^d - 1 = \prod_{c \mid d} \bar\Phi_c$. Nhóm các nghiệm của $x^d - 1$ theo cấp của chúng cũng cho $x^d - 1 = \prod_{c \mid d} \prod_{\operatorname{ord}\beta = c} (x - \beta)$. Theo quy nạp trên $d$, các nhân tử với $c < d$ trùng nhau, và giản ước chúng trong $F[x]$ cho khẳng định với $d$.

Cho $\beta \in F$ có cấp $n$. Theo @prop:ffld-conjugates, các liên hợp của $\beta$ trên $\mathbb{F}_q$ là $\beta, \beta^q, \beta^{q^2}, \dots$, tức là quỹ đạo của nó dưới tự đẳng cấu Frobenius. Mà $\beta^{q^k} = \beta$ đúng khi $q^k \equiv 1 \pmod n$, nên quỹ đạo có $e$ phần tử. Vậy đa thức tối tiểu của $\beta$ có bậc $e$. Mỗi nhân tử bất khả quy của $\bar\Phi_n$ là đa thức tối tiểu của một trong các nghiệm của nó, nên nó có bậc $e$. Các nhân tử phân biệt, vì $x^n - 1$ không có nghiệm bội. Số các nhân tử là $\varphi(n)/e$.

Phần 1 là trường hợp $e = 1$. Phần 2 là trường hợp $e = \varphi(n)$, khi các lũy thừa của $q$ lấp đầy nhóm cấp $\varphi(n)$.
:::

::: lean thm:cycl-mod-q
:::

Chứng minh là tương ứng Galois ở quy mô nhỏ. Tự đẳng cấu Frobenius của $F$ tác động lên các căn nguyên thủy bởi $\beta \mapsto \beta^q$, tức là tác động của $q \in (\mathbb{Z}/n\mathbb{Z})^\times$. Các nhân tử của $\bar\Phi_n$ tương ứng với các lớp kề của nhóm con sinh bởi $q$.

::: example ex:cycl-phi7-mod-q (Đa thức Φ_7 modulo các số nguyên tố nhỏ)
Các lũy thừa của 2 modulo 7 là $2, 4, 1$, nên $e = 3$, và $\Phi_7$ là tích của hai đa thức bậc ba modulo 2:
$$ x^6 + x^5 + \dots + 1 \equiv (x^3 + x + 1)(x^3 + x^2 + 1) \pmod 2 . $$
Với $q = 3$, cấp là 6, và $\Phi_7$ bất khả quy modulo 3. Với $q = 13$, cấp là 2, cho ba đa thức bậc hai. Với $q = 29 = 4 \cdot 7 + 1$, cấp là 1, và $\Phi_7$ có sáu nghiệm trong $\mathbb{F}_{29}$, là các phần tử cấp 7. @fig:cycl-mod-q cho thấy quy luật với các số nguyên tố nhỏ hơn 50.
:::

::: figure fig:cycl-mod-q {fig=a5-cycl-mod-q width=0.95}
Bậc của các nhân tử của $\Phi_7$ modulo mỗi số nguyên tố $q < 50$ với $q \neq 7$, vẽ thành các thanh chia theo nhân tử. Màu là cấp $e$ của $q$ modulo 7: sáu nhân tử bậc nhất khi $e = 1$ ($q = 29, 43$), ba đa thức bậc hai khi $e = 2$, hai đa thức bậc ba khi $e = 3$, một đa thức bậc sáu khi $e = 6$. Các cấp chỉ phụ thuộc vào $q \bmod 7$.
:::

Có thể tính các bậc mà không cần phân tích. Thuật toán tìm cấp của $q$ và trả về $\varphi(n)/e$ bản sao của $e$. Phép thử `TestModQ` so sánh nó với sự phân tích bằng phép chia thử của A4. Nó kiểm tra 224 cặp với $n \leq 30$, $q < 50$, $q \nmid n$ và $q^{\varphi(n)/2} \leq 10^5$.

::: algorithm alg:cycl-mod-q (Bậc của các nhân tử của một đa thức chia đường tròn modulo q)
1. $e \gets$ số $k \geq 1$ nhỏ nhất với $q^k \equiv 1 \pmod n$
2. trả về $\varphi(n)/e$ bản sao của bậc $e$
:::

```go file=examples/A5/cyclotomic/cyclotomic.go region=modq
// ModQDegrees returns the degrees of the irreducible factors of Phi_n
// modulo a prime q that does not divide n: phi(n)/e factors, each of
// degree e, the order of q modulo n. The Frobenius map a -> a^q acts on
// the primitive n-th roots as zeta -> zeta^q, and its orbits have e
// elements.
func ModQDegrees(n, q int) []int {
    if n == 1 {
        return []int{1}
    }
    e := MultOrder(q, n)
    ds := make([]int, Totient(n)/e)
    for i := range ds {
        ds[i] = e
    }
    return ds
}
```

## Các số nguyên tố đồng dư với 1

Phần thứ nhất của định lý có một chiều đảo cho các giá trị của $\Phi_n$ tại các số nguyên.

::: proposition prop:cycl-primes-1-mod-n (Các số nguyên tố đồng dư với 1 modulo n)
1. Cho $a$ là một số nguyên và $q$ là một số nguyên tố với $q \nmid n$. Nếu $q$ chia hết $\Phi_n(a)$ thì $q \equiv 1 \pmod n$.
2. Với mọi $n \geq 1$ có vô số số nguyên tố $q \equiv 1 \pmod n$.
:::

::: proof
1. Lớp $\bar a \in \mathbb{F}_q$ là một nghiệm của $\bar\Phi_n$. Theo chứng minh của @thm:cycl-mod-q, nó có cấp $n$ trong $\mathbb{F}_q^\times$. Theo định lý Lagrange, $n$ chia hết $q - 1$.

2. Với $n = 1$ mọi số nguyên tố đều thỏa mãn, nên giả sử $n \geq 2$. Giả sử $q_1, \dots, q_r$ là tất cả các số nguyên tố $\equiv 1 \pmod n$, và đặt $a = nq_1 \cdots q_r$. Vì $\Phi_n(0) = 1$, ta có $\Phi_n(a) \equiv 1$ modulo mọi ước nguyên tố của $a$. Ngoài ra $\lvert\Phi_n(a)\rvert > 1$: mỗi căn nguyên thủy $\zeta$ khác 1, nên $\lvert a - \zeta\rvert^2 = a^2 - 2a\operatorname{Re}\zeta + 1 > (a - 1)^2 \geq 1$. Cho $q$ là một ước nguyên tố của $\Phi_n(a)$. Khi đó $q \nmid a$, nên $q \nmid n$ và $q$ không là số nào trong các $q_i$. Theo phần 1, $q \equiv 1 \pmod n$, mâu thuẫn.
:::

::: lean prop:cycl-primes-1-mod-n
:::

Với $n = 7$ và $a = 7$, $\Phi_7(7) = (7^7 - 1)/6 = 137257 = 29 \cdot 4733$, và cả hai nhân tử đều $\equiv 1 \pmod 7$. Phép thử `TestPrimeFactors` kiểm tra phần 1 với nhiều $n$ và $a$. Định lý Dirichlet cho vô số số nguyên tố trong mọi cấp số $a, a + n, a + 2n, \dots$ với $\gcd(a, n) = 1$. Chứng minh của nó cần giải tích, trong khi trường hợp $a = 1$ chỉ cần $\Phi_n$.

::: check chk:cycl-mod-q
1. Modulo 5, $\Phi_{12}$ phân rã thành bao nhiêu nhân tử, và có bậc bao nhiêu? Modulo 13 thì sao?
2. Với các số nguyên tố $q$ nào thì $\Phi_5$ bất khả quy modulo $q$?
3. Tìm một ước nguyên tố của $\Phi_5(2) = 31$ và của $\Phi_5(3)$, và kiểm tra rằng mỗi ước đều $\equiv 1 \pmod 5$.
:::
