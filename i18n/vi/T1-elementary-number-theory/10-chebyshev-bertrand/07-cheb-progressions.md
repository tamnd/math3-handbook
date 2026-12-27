---
title: Số nguyên tố trong cấp số cộng
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/07-cheb-progressions.md
source_hash: "666439b7"
translator: agent
reviewed_by: ""
---

Chứng minh của Euclid thích nghi được với một số cấp số cộng. F1 tìm vô hạn số nguyên tố $\equiv 3 \pmod 4$ (@exr:pc-4k3), và @prop:qres-primes-4k1 tìm vô hạn số nguyên tố $\equiv 1 \pmod 4$. Mục này tìm vô hạn số nguyên tố $\equiv 1 \pmod n$ với mọi $n$, bằng các đa thức có nghiệm là các căn của đơn vị.

## Đa thức chia đường tròn

Một số phức $\zeta$ với $\zeta^n = 1$ là một căn bậc $n$ của đơn vị. Nó là nguyên thủy nếu $\zeta^d \neq 1$ với $0 < d < n$. Các căn nguyên thủy bậc $n$ của đơn vị là các số $e^{2\pi i k/n}$ với $1 \leq k \leq n$ và $\gcd(k, n) = 1$, nên có $\varphi(n)$ căn như vậy.

::: definition def:cheb-cyclotomic (Đa thức chia đường tròn)
Với $n \geq 1$, **đa thức chia đường tròn** thứ $n$ là
$$
\Phi_n(x) = \prod_{\zeta} (x - \zeta) ,
$$
trong đó $\zeta$ chạy qua các căn nguyên thủy bậc $n$ của đơn vị.
:::

::: lean def:cheb-cyclotomic
:::

Vậy $\Phi_1(x) = x - 1$, $\Phi_2(x) = x + 1$ và $\Phi_4(x) = x^2 + 1$. Với một số nguyên tố $p$, $\Phi_p(x) = 1 + x + \cdots + x^{p - 1}$, đa thức của @sec:rcp-gauss-sums. Mỗi căn bậc $n$ của đơn vị là một căn nguyên thủy bậc $d$ của đơn vị với đúng một ước $d$ của $n$, đó là cấp của nó. Nhóm $n$ nghiệm của $x^n - 1$ theo cấp của chúng cho
$$
x^n - 1 = \prod_{d \mid n} \Phi_d(x) ,
$$
hệ thức mà @sec:arf-mobius đã dùng để mô tả $\Phi_n$. Hệ thức này chứng tỏ, bằng quy nạp theo $n$, rằng $\Phi_n$ có hệ số nguyên. Thật vậy, $\Phi_n$ là $x^n - 1$ chia cho tích các $\Phi_d$ với $d \mid n$, $d < n$. Tích đó có hệ số nguyên và hệ số cao nhất bằng 1, và phép chia dài cho một đa thức như vậy vẫn ở trong các số nguyên. Hàm Go chia theo cách này:

```go file=examples/T1/primes/primes.go region=cyclotomic
// Cyclotomic returns the coefficients c[0], ..., c[phi(n)] of Phi_n(x),
// lowest degree first. It divides x^n - 1 by Phi_d(x) for every proper
// divisor d of n. Each Phi_d is monic with integer coefficients, so the
// long division stays in the integers.
func Cyclotomic(n int) []int64 {
    num := make([]int64, n+1)
    num[0], num[n] = -1, 1
    for d := 1; d < n; d++ {
        if n%d == 0 {
            num = divide(num, Cyclotomic(d))
        }
    }
    return num
}

// divide returns a / b for a monic b that divides a exactly.
func divide(a, b []int64) []int64 {
    r := append([]int64(nil), a...)
    q := make([]int64, len(a)-len(b)+1)
    for i := len(q) - 1; i >= 0; i-- {
        c := r[i+len(b)-1]
        q[i] = c
        for j, bj := range b {
            r[i+j] -= c * bj
        }
    }
    return q
}
```

Chẳng hạn $\Phi_{12}(x) = x^4 - x^2 + 1$. Các hệ số của $\Phi_n$ là $0$ và $\pm 1$ với mọi $n < 105$, nhưng $\Phi_{105}$ có hệ số $-2$ tại $x^7$ và tại $x^{41}$. Ngoài ra $\Phi_n(0) = 1$ với $n \geq 2$, vì các hệ số tự do trong $x^n - 1 = \prod_{d \mid n} \Phi_d(x)$ nhân lại bằng $-1$, và $\Phi_1(0) = -1$.

## Các ước nguyên tố của các giá trị

Các giá trị của $\Phi_n$ tại các số nguyên có những ước nguyên tố đặc biệt.

::: proposition prop:cheb-cyclotomic-divisors (Các ước nguyên tố của các giá trị của đa thức chia đường tròn)
Cho $n \geq 1$ và $a$ là các số nguyên, và cho $q$ là một số nguyên tố với $q \mid \Phi_n(a)$ và $q \nmid n$. Khi đó $a$ có cấp $n$ modulo $q$, và $q \equiv 1 \pmod n$.
:::

::: proof
Mọi đa thức trong chứng minh này đều có hệ số nguyên, và ta xét chúng modulo $q$. Vì $\Phi_n(a)$ chia hết $a^n - 1$, ta có $a^n \equiv 1 \pmod q$ và $q \nmid a$. Cho $d$ là cấp của $a$ modulo $q$ (@def:ord-order). Theo @prop:ord-divides, $d \mid n$.

Giả sử $d < n$. Khi đó $q$ chia hết $a^d - 1 = \prod_{e \mid d} \Phi_e(a)$, nên $q \mid \Phi_e(a)$ với một $e \mid d$ nào đó. Bây giờ $e$ và $n$ là hai ước phân biệt của $n$, nên $\Phi_e(x)\Phi_n(x)$ chia hết $x^n - 1$. Cả hai nhân tử đều triệt tiêu tại $a$ modulo $q$, nên mỗi nhân tử có nhân tử $x - a$ modulo $q$, và
$$
x^n - 1 \equiv (x - a)^2 g(x) \pmod q
$$
với một đa thức $g$ nào đó. Lấy đạo hàm: $n x^{n - 1} \equiv (x - a)\bigl(2g(x) + (x - a)g'(x)\bigr)$. Tại $x = a$, điều này cho $n a^{n - 1} \equiv 0 \pmod q$. Nhưng $q \nmid n$ và $q \nmid a$, mâu thuẫn.

Vậy $d = n$. Theo định lý Fermat nhỏ, $a^{q - 1} \equiv 1$, nên $n \mid q - 1$.
:::

::: lean prop:cheb-cyclotomic-divisors
:::

Chẳng hạn $\Phi_{12}(2) = 13$ và $\Phi_{12}(10) = 9901$, và cả hai đều là số nguyên tố và $\equiv 1 \pmod{12}$.

::: theorem thm:cheb-primes-one-mod-n (Các số nguyên tố đồng dư với 1)
Với mọi $n \geq 1$, có vô hạn số nguyên tố $p \equiv 1 \pmod n$.
:::

::: proof
Cho $p_1, \dots, p_r$ là một danh sách hữu hạn bất kỳ các số nguyên tố $\equiv 1 \pmod n$, có thể rỗng. Ta tìm thêm một số nữa. Đặt $P = n p_1 \cdots p_r$. Với mọi số nguyên $k$, $\Phi_n(kP) \equiv \Phi_n(0) = \pm 1 \pmod P$. Vì $\Phi_n$ có hệ số cao nhất bằng 1 và bậc $\varphi(n) \geq 1$, nên $|\Phi_n(kP)| > 1$ với một $k$ nào đó. Cho $q$ là một ước nguyên tố của $\Phi_n(kP)$. Khi đó $q \nmid P$, nên $q \nmid n$ và $q$ không có trong danh sách. Theo @prop:cheb-cyclotomic-divisors, $q \equiv 1 \pmod n$.
:::

::: lean thm:cheb-primes-one-mod-n
:::

Với $n = 8 q_1 \cdots q_r$, điều này cung cấp các số nguyên tố mà @sec:qres-sums cần.

## Định lý Dirichlet

Với các lớp khác, các phương pháp sơ cấp chỉ cho các trường hợp riêng. Định lý tổng quát cần giải tích.

::: theorem thm:cheb-dirichlet (Định lý Dirichlet)
Cho $n \geq 1$ và $a$ là các số nguyên với $\gcd(a, n) = 1$. Khi đó có vô hạn số nguyên tố $p \equiv a \pmod n$.
:::

::: lean thm:cheb-dirichlet
:::

Đây là **định lý Dirichlet** về số nguyên tố trong cấp số cộng, được chứng minh năm 1837 bằng các đặc trưng của nhóm $(\mathbb{Z}/n\mathbb{Z})^\times$ và chuỗi $\sum \chi(m) m^{-s}$ [@dirichlet1837]. Ta không chứng minh nó ở đây. T3 chứng minh nó. Năm 1896, de la Vallée Poussin chứng minh khẳng định mạnh hơn rằng $\varphi(n)$ lớp chia đều các số nguyên tố: số các số nguyên tố $p \leq x$ với $p \equiv a \pmod n$, chia cho $\pi(x)$, dần tới $1/\varphi(n)$ [@vallee1896]. @fig:cheb-progressions cho thấy bốn lớp modulo 10 dưới 1000.

::: figure fig:cheb-progressions {fig=t1-cheb-progressions width=0.7}
Các số nguyên tố dưới 1000 trong bốn lớp $1$, $3$, $7$ và $9$ modulo 10. Các số đếm là 40, 42, 46 và 38, gần với trung bình $41.5$ của chúng (đường nét đứt). Các số nguyên tố 2 và 5 không nằm trong lớp nào.
:::

Các lớp 3 và 7, không là số chính phương modulo 10, dẫn trước một chút. Năm 1853, Chebyshev nhận thấy rằng các số nguyên tố $\equiv 3 \pmod 4$ dẫn trước các số nguyên tố $\equiv 1 \pmod 4$ theo cùng cách với hầu hết $x$. Độ lệch này không mâu thuẫn với định lý, vì phần dẫn trước nhỏ so với các số đếm.

Một cấp số cộng theo nghĩa khác là một danh sách các số nguyên tố có hiệu không đổi, chẳng hạn $5, 11, 17, 23, 29$. Năm 2004, Green và Tao chứng minh rằng các số nguyên tố chứa những danh sách như vậy với mọi độ dài hữu hạn [@greentao2008].

::: check chk:cheb-progressions
1. Tính $\Phi_3$, $\Phi_6$ và $\Phi_8$, và kiểm tra rằng bậc của chúng là $\varphi(3)$, $\varphi(6)$ và $\varphi(8)$.
2. Phân tích $\Phi_6(2) = 3$ và $\Phi_6(5) = 21$ thành thừa số nguyên tố. Ước nguyên tố nào không $\equiv 1 \pmod 6$, và vì sao điều này được phép?
3. Chạy chứng minh của @thm:cheb-primes-one-mod-n với $n = 4$ và danh sách rỗng. Giá trị $k = 1$ cho số nguyên tố nào?
:::
