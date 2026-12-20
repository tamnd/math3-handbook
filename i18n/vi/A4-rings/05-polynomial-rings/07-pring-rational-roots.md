---
title: Nghiệm hữu tỉ
source: content/A4-rings/05-polynomial-rings/07-pring-rational-roots.md
source_hash: "9027b0ff"
translator: agent
reviewed_by: ""
---

Định lý về nghiệm hữu tỉ của S17 nói rằng một nghiệm hữu tỉ tối giản $p/q$ của một đa thức hệ số nguyên có $p \mid a_0$ và $q \mid a_n$ (@thm:rrt-rational-root). S17 chứng minh nó bằng cách khử mẫu và dùng bổ đề Euclid. Ở đây cùng khẳng định đó suy ra từ bổ đề Gauss, và nó đúng trên mọi UFD.

## Định lý trên một UFD

Như trước, $R$ là một UFD và $K = \operatorname{Frac} R$. Mọi phần tử của $K$ đều viết được dưới dạng $a/b$ với $a, b \in R$ và $\gcd(a, b) \sim 1$: viết một phân số bất kỳ, rồi giản ước ước chung lớn nhất của tử số và mẫu số.

::: corollary cor:pring-rational-roots (Nghiệm trong trường các thương)
Cho $f = a_0 + a_1 x + \dots + a_n x^n$ trong $R[x]$ với $n \geq 1$ và $a_n \neq 0$. Cho $a/b \in K$ là một nghiệm của $f$, với $a, b \in R$ và $\gcd(a, b) \sim 1$. Khi đó $a \mid a_0$ và $b \mid a_n$. Đặc biệt, khi $f$ là monic, mọi nghiệm của $f$ trong $K$ đều thuộc $R$.
:::

::: proof
Theo định lý về nghiệm và nhân tử trên trường $K$ (@prop:pring-factor-theorem), $x - a/b$ chia hết $f$ trong $K[x]$, nên $bx - a$ cũng vậy. Đa thức $bx - a$ là nguyên bản, vì các hệ số của nó có ước chung lớn nhất bằng $1$. Theo @lem:pring-divides-primitive, $f = (bx - a) g$ với $g = c_0 + \dots + c_{n-1} x^{n-1}$ trong $R[x]$. So sánh các hệ số cao nhất và các hệ số tự do: $a_n = b c_{n-1}$ và $a_0 = -a c_0$. Vậy $b \mid a_n$ và $a \mid a_0$. Nếu $f$ là monic, thì $b \mid 1$, nên $b$ khả nghịch và $a/b \in R$.
:::

::: lean cor:pring-rational-roots
:::

Với $R = \mathbb{Z}$ đây là @thm:rrt-rational-root, và trường hợp monic là @cor:rrt-monic. Chứng minh ở đây không dùng bất đẳng thức nào và không dùng bổ đề Euclid, chỉ dùng bổ đề Gauss, nên nó cũng dùng được trên $F[t]$.

::: example ex:pring-rational-roots (Những nghiệm không tồn tại)
1. Một nghiệm hữu tỉ của $x^2 - 2$ sẽ là một số nguyên, vì đa thức là monic, và nó sẽ chia hết $2$. Không số nào trong $\pm 1$, $\pm 2$ là nghiệm, nên $\sqrt 2$ là số vô tỉ. Cùng lập luận đó chỉ ra rằng $\sqrt m$ là số vô tỉ với mọi số nguyên dương $m$ không phải số chính phương.
2. Cho $R = \mathbb{Q}[t]$ và $f = x^2 - t$ trong $R[x]$. Một nghiệm của $f$ trong $K = \mathbb{Q}(t)$ sẽ là một đa thức $r(t)$ với $r^2 = t$. Khi đó $2 \deg r = 1$, điều này không thể xảy ra. Vậy $t$ không có căn bậc hai trong $\mathbb{Q}(t)$.
:::

## Tìm mọi nghiệm hữu tỉ

Trên $\mathbb{Z}$ định lý cho một danh sách hữu hạn các ứng viên. Nếu $a_0 = 0$, thì $0$ là một nghiệm, và ta chia $f$ cho lũy thừa lớn nhất của $x$ chia hết nó. Sau đó $a_0 \neq 0$, và mọi nghiệm hữu tỉ đều có dạng $\pm p/q$ với $p$ là một ước dương của $a_0$ và $q$ là một ước dương của $a_n$.

::: algorithm alg:pring-rational-roots (Mọi nghiệm hữu tỉ của một đa thức hệ số nguyên)
1. nếu $a_0 = 0$
2. | ghi lại nghiệm $0$
3. | $f \gets f / x^k$, trong đó $x^k$ là lũy thừa lớn nhất của $x$ chia hết $f$
4. với mỗi ước dương $p$ của $a_0$
5. | với mỗi ước dương $q$ của $a_n$ với $\gcd(p, q) = 1$
6. | | với mỗi dấu $s$ trong $\{1, -1\}$
7. | | | nếu $f(sp/q) = 0$, ghi lại nghiệm $sp/q$
8. trả về các nghiệm đã ghi theo thứ tự tăng dần
:::

Mỗi nghiệm được ghi lại một lần, vì mỗi phân số tối giản chỉ gặp một lần ở các bước 4 đến 6. Số giá trị cần thử không quá hai lần số ước của $a_0$ nhân với số ước của $a_n$. Gói tìm các ước bằng phép chia thử tới căn bậc hai, cách này nhanh với các hệ số nhỏ. Với các hệ số lớn, bước khó là phân tích $a_0$ và $a_n$.

```go file=examples/A4/zpoly/zpoly.go region=roots
// RationalRoots returns the distinct rational roots of f in increasing
// order. By the rational root theorem, a root p/q in lowest terms of a
// polynomial with a_0 != 0 has p | a_0 and q | a_n. A factor x^k of f gives
// the root 0 and is removed first. It panics when f is the zero polynomial.
func RationalRoots(f Poly) []*big.Rat {
    if f.IsZero() {
        panic("zpoly: every number is a root of the zero polynomial")
    }
    var roots []*big.Rat
    k := 0
    for f.c[k].Sign() == 0 {
        k++
    }
    if k > 0 {
        roots = append(roots, new(big.Rat))
        f = Poly{f.c[k:]} // f / x^k
    }
    a0, an := f.c[0], f.Lead()
    g := new(big.Int)
    for _, p := range divisors(a0) {
        for _, q := range divisors(an) {
            if g.GCD(nil, nil, p, q).Cmp(big.NewInt(1)) != 0 {
                continue // p/q is not in lowest terms
            }
            for _, s := range []int64{1, -1} {
                r := new(big.Rat).SetFrac(new(big.Int).Mul(p, big.NewInt(s)), q)
                if f.EvalRat(r).Sign() == 0 {
                    roots = append(roots, r)
                }
            }
        }
    }
    sort.Slice(roots, func(i, j int) bool { return roots[i].Cmp(roots[j]) < 0 })
    return roots
}
```

::: example ex:pring-rational-roots-run (Một lần chạy của phép tìm kiếm)
Cho $f = 6x^3 - 5x^2 - 2x + 1$. Ở đây $a_0 = 1$ và $a_3 = 6$, nên $p = 1$ và $q \in \{1, 2, 3, 6\}$, và có tám ứng viên $\pm 1, \pm \tfrac12, \pm \tfrac13, \pm \tfrac16$ (@fig:pring-rational-roots). Các giá trị là
$$ f(1) = 0, \quad f(\tfrac13) = 0, \quad f(-\tfrac12) = 0 , $$
và năm giá trị còn lại khác không. Một đa thức bậc ba có nhiều nhất ba nghiệm (@thm:pring-roots), nên đây là tất cả. Theo định lý về nghiệm và nhân tử và bổ đề Gauss, các nhân tử $x - 1$, $3x - 1$ và $2x + 1$ chia hết $f$ trong $\mathbb{Z}[x]$, và
$$ 6x^3 - 5x^2 - 2x + 1 = (x - 1)(3x - 1)(2x + 1) . $$
Các bài kiểm thử của gói dựng các tích của những nhân tử tuyến tính đã biết $qx - p$, nhân với $x^2 + 1$, và kiểm tra rằng phép tìm kiếm tìm ra đúng các nghiệm $p/q$.
:::

::: figure fig:pring-rational-roots {fig=a4-pring-rational-roots width=0.9}
Tám ứng viên $\pm 1, \pm \tfrac12, \pm \tfrac13, \pm \tfrac16$ cho các nghiệm hữu tỉ của $6x^3 - 5x^2 - 2x + 1$, trên một trục số phía trên đồ thị của đa thức. Ba ứng viên $-\tfrac12$, $\tfrac13$ và $1$ là nghiệm và được vẽ tô đặc. Năm ứng viên còn lại được vẽ rỗng.
:::

::: check chk:pring-rational-roots
1. Liệt kê các ứng viên cho nghiệm hữu tỉ của $2x^3 + x^2 - 2x - 1$, và tìm các nghiệm.
2. Chỉ ra rằng $x^3 + x + 1$ không có nghiệm hữu tỉ.
3. Chỉ ra rằng $\sqrt[3]{5}$ là số vô tỉ.
:::
