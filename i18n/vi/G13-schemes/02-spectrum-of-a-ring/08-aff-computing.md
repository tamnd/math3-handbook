---
title: "Dán các phân thức bằng máy"
source: content/G13-schemes/02-spectrum-of-a-ring/08-aff-computing.md
source_hash: "39d0db90"
translator: agent
reviewed_by: ""
---

## Một phần tử từ nhiều phân thức

Chứng minh của @thm:aff-exact là một thuật toán. Nó cần một vành mà ở đó ta tính toán được. Ta cũng phải quyết định được một phần tử có bằng $0$ hay không, và viết được $1$ thành một tổ hợp các phần tử cho trước. Các vành $R$ và $R/(m)$ thuộc loại này nếu $R$ là $\mathbb{Z}$ hoặc $\mathbb{F}_p[x]$, vì thuật toán Euclid cho ta tổ hợp đó.

::: algorithm alg:aff-glue (Một phần tử từ các phân thức trùng nhau)
Đầu vào: $A = R/(m)$ như trên, và $a_i, f_i \in A$ với $i = 1, \dots, n$. Đầu ra: phần tử $b \in A$ với $b = a_i/f_i$ trong $A_{f_i}$ với mọi $i$, hoặc câu trả lời rằng có hai phân thức khác nhau trên một phần giao, hoặc rằng các tập $D(f_i)$ không phủ $\operatorname{Spec} A$.

1. Tìm $N \ge 0$ nhỏ nhất với $(f_if_j)^N(a_if_j - a_jf_i) = 0$ trong $A$ với mọi $i, j$. Nếu không có số nào như vậy thì có hai phân thức khác nhau.
2. Tìm $c_1, \dots, c_n$ với $c_1f_1^{N + 1} + \dots + c_nf_n^{N + 1} = 1$ trong $A$. Nếu không có thì các tập không phủ.
3. Trả về $b = \sum_i c_ia_if_i^N$.
:::

Đây là @eq:aff-glued với $r = 1$. Trong bước 1, việc tìm kiếm là hữu hạn. Với $m = 0$ vành là một miền nguyên, nên $N \le 1$ là đủ, và $N = 1$ chỉ cần thiết khi có một $f_i$ bằng $0$. Với $m \ne 0$, gọi $e$ là số mũ lớn nhất trong phân tích của $m$. Với mỗi lũy thừa nguyên tố $q^s$ trong $m$, phần tử $f^e$ là $0$ modulo $q^s$ nếu $q$ chia hết $f$, và là một phần tử khả nghịch nếu không. Vậy nếu một lũy thừa nào đó của $f$ triệt tiêu một phần tử của $A$ thì $f^e$ cũng triệt tiêu nó, và $N \le e$ là đủ. Chương trình không phân tích $m$. Nó dừng ở một cận cố định `limit`, bằng $1$ với $m = 0$ và bằng $62$ với $m \ne 0$. Ta có $e \le 62$ với các số nguyên nhỏ hơn $2^{63}$ và với các đa thức có bậc nhiều nhất $62$. Trong chương trình, $d$ là ước chung lớn nhất của $m$ và các lũy thừa $f_i^{N + 1}$.

```go file=examples/G13/spec/spec.go region=glue
for N = 0; !A.agree(a, f, N); N++ { // (f_i f_j)^N (a_i f_j - a_j f_i) = 0 for all i, j
    if N == limit {
        return b, N, ErrAgree
    }
}
d, c := m, make([]E, len(f)) // d = c_0 f_0^(N+1) + ... in A
for i := range f {
    var s, t E
    d, s, t = Gcd(R, d, A.pow(f[i], N+1))
    for j := range i {
        c[j] = A.mul(s, c[j])
    }
    c[i] = A.mod(t)
}
if R.IsZero(d) {
    return b, N, ErrCover
}
u, r := R.DivMod(R.Const(1), d)
if !R.IsZero(r) {
    return b, N, ErrCover // d is not a unit
}
b = R.Const(0)
for i := range f { // b is the sum of the c_i a_i f_i^N
    b = A.mod(R.Add(b, A.mul(A.mul(u, c[i]), A.mul(a[i], A.pow(f[i], N)))))
}
return b, N, nil
```

::: example ex:aff-glue-z12 (Dán trên hai điểm)
Trên $\operatorname{Spec}\mathbb{Z}/12$, lấy $1/2$ trên $D(2)$ và $1/3$ trên $D(3)$. Phần giao là $D(6) = \varnothing$, nên các phân thức trùng nhau ở đó. Nhưng $a_1f_2 - a_2f_1 = 3 - 2 = 1$ khác $0$ trong $\mathbb{Z}/12$. Phần tử $6^2 = 0$ triệt tiêu nó còn $6$ thì không, nên $N = 2$. Một hệ thức cho các lũy thừa bậc ba là $2 \cdot 2^3 + 7 \cdot 3^3 = 205 = 1$. Vậy
$$ b = 2 \cdot 1 \cdot 2^2 + 7 \cdot 1 \cdot 3^2 = 71 = 11 . $$
Kiểm tra: $11 \cdot 2 = 22 = 1$ trong $\mathbb{Z}/3 = A_2$, và $11 \cdot 3 = 33 = 1$ trong $\mathbb{Z}/4 = A_3$. Trên một phổ hữu hạn rời rạc, phép dán chính là định lý phần dư Trung Hoa.
:::

## Các điểm của một đường cong trong các thớ

Chương trình thứ hai tìm các điểm của $V(I) \subseteq \operatorname{Spec}\mathbb{Z}[x]$ trên một số nguyên tố $p$. A7 đã làm điều này cho một đa thức, bằng phép chia thử (@alg:prsp-fibre-zx). Với nhiều đa thức, ta lấy giao của các đường cong.

::: algorithm alg:aff-arithmetic-plane (Các điểm của một đường cong trên $\mathbb{Z}$)
Đầu vào: các đa thức $F_1, \dots, F_n \in \mathbb{Z}[x]$ và một số nguyên tố $p$. Đầu ra: các điểm $(p, g)$ của $V(F_1, \dots, F_n)$ trên $p$, mỗi điểm cùng với bậc $\deg g$ và bội của nó, hoặc câu trả lời rằng cả thớ nằm trong tập này.

1. Tính ước chung lớn nhất $h$ của $\bar F_1, \dots, \bar F_n$ trong $\mathbb{F}_p[x]$. Nếu $h = 0$ thì cả thớ nằm trong tập đó.
2. Phân tích $h$ thành nhân tử. Mỗi nhân tử bất khả quy $\bar g$ cho một điểm, và số mũ của nó trong $h$ là bội.
:::

```go file=examples/G13/spec/spec.go region=fibre
R := Poly{p}
var h []int // a generator of the image of I in F_p[x]
for _, f := range eqs {
    h, _, _ = Gcd(R, h, R.Reduce(f))
}
factors, ok := zx.FibreZx(h, p) // the irreducible factors of h, by trial division
var out []Point
for _, g := range factors {
    out = append(out, Point{P: p, G: g.G, Deg: g.G.Deg(), Mult: g.Mult})
}
return out, ok
```

Với $x^2 + 1$ và các số nguyên tố đến $29$, đầu ra có ba dạng.

| $p$ | các điểm của $V(x^2 + 1)$ trên $p$ | bậc | bội |
| --- | --- | --- | --- |
| $2$ | một: $(2, x + 1)$ | $1$ | $2$ |
| $5$, $13$, $17$, $29$ | hai, với $p = 13$: $(13, x + 5)$ và $(13, x + 8)$ | $1$ | $1$ |
| $3$, $7$, $11$, $19$, $23$ | một: $(p, x^2 + 1)$ | $2$ | $1$ |

Với mọi $p < 100$, tổng các tích của bậc với bội là $2$, như @prop:aff-fibre-degree khẳng định, và các trường hợp đúng là những trường hợp mà các số nguyên tố Gauss cho trong @sec:aff-fibres.

Với cả $x^2 + 1$ và $2x - 1$, chương trình tìm được điểm $(5, x - 3)$ và không tìm được điểm nào trên một số nguyên tố $p < 200$ khác. Điều này phù hợp với vành $\mathbb{Z}/5$ trong @sec:aff-nilpotents. Với $x^2 + 1$ và $x - 7$, nó tìm được các điểm trên $2$ và $5$, cả hai có bội $1$. Ở đây vành là $\mathbb{Z}[x]/(x^2 + 1, x - 7) = \mathbb{Z}/50$, vì $7^2 + 1 = 50$. Thớ của bó cấu trúc tại điểm trên $5$ là $\mathbb{Z}/25$. Vậy các đường cong tiếp xúc ở đó, và chương trình không thấy điều này: phép làm dày đi theo hướng của $\mathbb{Z}$, không theo hướng của thớ.

::: check chk:aff-computing
1. Trên $\operatorname{Spec}\mathbb{Z}/6$, dán $1/2$ trên $D(2)$ và $1/3$ trên $D(3)$. Thuật toán dùng $N$ nào?
2. Vì sao @alg:aff-glue từ chối $a_1/4$ và $a_2/6$ trên $\operatorname{Spec}\mathbb{Z}$, ngay cả khi chúng bằng nhau?
3. Tìm các điểm của $V(x^2 - 2)$ trên $2$, $3$ và $7$, cùng với bậc và bội.
4. Tìm vành của giao của $x^2 + 1 = 0$ với $x = 3$. Các đường cong gặp nhau trên những số nguyên tố nào?
:::
