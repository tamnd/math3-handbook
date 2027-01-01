---
title: "Tính các lớp"
source: content/G11-characteristic-classes/02-stiefel-whitney/09-swhc-computing.md
source_hash: "e86508ce"
translator: agent
reviewed_by: ""
---

Các lớp của chương này là các đa thức với hệ số trong $\mathbb{Z}/2$, nên một chương trình ngắn tính được chúng. Mục này tính các lớp của $\mathbb{R}P^n$ với $n \leq 16$ và các hệ thức trong đối đồng điều của các đa tạp Grassmann $\operatorname{Gr}_2(\mathbb{R}^N)$. Mã là gói Go `examples/G11/swclasses`, có kèm các phép thử, và lệnh `swclasses/cmd/swtable` in ra các bảng dưới đây.

## Không gian xạ ảnh

Một lớp trong $H^*(\mathbb{R}P^n)$ là một danh sách $n + 1$ bit, các hệ số của $1, a, \dots, a^n$. Theo @prop:swhc-projective, ta có $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$. Một phép nhân với $1 + a$ cộng mỗi bit vào bit tiếp theo, như trong các hàng của tam giác Pascal ở @fig:swhc-pascal. Lớp đối ngẫu $\bar w$ với $w \bar w = 1$ được tính lần lượt theo từng bậc từ $\bar w_0 = 1$ và $\bar w_i = w_1 \bar w_{i-1} + \cdots + w_i \bar w_0$.

```go file=examples/G11/swclasses/swclasses.go region=classes
// Mul returns the product of two classes of RP^n, with n+1 = len(c).
func Mul(c, d []bool) []bool {
    p := make([]bool, len(c))
    for i, x := range c {
        if !x {
            continue
        }
        for j := 0; i+j < len(p) && j < len(d); j++ {
            if d[j] {
                p[i+j] = !p[i+j]
            }
        }
    }
    return p
}

// Power returns (1 + a)^e in the cohomology of RP^n, one row of
// Pascal's triangle modulo 2 at a time.
func Power(n, e int) []bool {
    c := make([]bool, n+1)
    c[0] = true
    for range e {
        for i := n; i >= 1; i-- {
            c[i] = c[i] != c[i-1]
        }
    }
    return c
}

// Tangent returns w(T RP^n) = (1 + a)^(n+1).
func Tangent(n int) []bool { return Power(n, n+1) }

// Inverse returns the class v with w v = 1, degree by degree:
// v_0 = 1 and v_i = w_1 v_(i-1) + ... + w_i v_0. It needs w[0] = true.
func Inverse(w []bool) []bool {
    v := make([]bool, len(w))
    v[0] = true
    for i := 1; i < len(w); i++ {
        for j := 1; j <= i; j++ {
            if w[j] && v[i-j] {
                v[i] = !v[i]
            }
        }
    }
    return v
}

// Top returns the largest i with c[i] set.
func Top(c []bool) int {
    for i := len(c) - 1; i >= 0; i-- {
        if c[i] {
            return i
        }
    }
    return -1
}

// NoImmersion returns the largest N such that the dual class shows that
// RP^n does not immerse in R^N: N = n + d - 1, where d is the top degree of
// the inverse of w(T RP^n).
func NoImmersion(n int) int {
    return n + Top(Inverse(Tangent(n))) - 1
}
```

Bảng liệt kê các bậc $i$ với $w_i \neq 0$ và với $\bar w_i \neq 0$. Cột cuối là số $n + d - 1$, trong đó $d$ là bậc cao nhất của $\bar w$. Theo @prop:swhc-dual-classes, $\mathbb{R}P^n$ không dìm được vào $\mathbb{R}^{n + d - 1}$.

| $n$ | $w_i \neq 0$ với $i =$ | $\bar w_i \neq 0$ với $i =$ | không dìm được vào |
|---|---|---|---|
| 1 | 0 | 0 | $\mathbb{R}^{0}$ |
| 2 | 0 đến 2 | 0, 1 | $\mathbb{R}^{2}$ |
| 3 | 0 | 0 | $\mathbb{R}^{2}$ |
| 4 | 0, 1, 4 | 0 đến 3 | $\mathbb{R}^{6}$ |
| 5 | 0, 2, 4 | 0, 2 | $\mathbb{R}^{6}$ |
| 6 | 0 đến 6 | 0, 1 | $\mathbb{R}^{6}$ |
| 7 | 0 | 0 | $\mathbb{R}^{6}$ |
| 8 | 0, 1, 8 | 0 đến 7 | $\mathbb{R}^{14}$ |
| 9 | 0, 2, 8 | 0, 2, 4, 6 | $\mathbb{R}^{14}$ |
| 10 | 0, 1, 2, 3, 8, 9, 10 | 0, 1, 4, 5 | $\mathbb{R}^{14}$ |
| 11 | 0, 4, 8 | 0, 4 | $\mathbb{R}^{14}$ |
| 12 | 0, 1, 4, 5, 8, 9, 12 | 0 đến 3 | $\mathbb{R}^{14}$ |
| 13 | 0, 2, 4, 6, 8, 10, 12 | 0, 2 | $\mathbb{R}^{14}$ |
| 14 | 0 đến 14 | 0, 1 | $\mathbb{R}^{14}$ |
| 15 | 0 | 0 | $\mathbb{R}^{14}$ |
| 16 | 0, 1, 16 | 0 đến 15 | $\mathbb{R}^{30}$ |

Các hàng khớp với các mục trước. Lớp $w$ bằng $1$ với $n = 1, 3, 7, 15$, như @prop:swhc-parallelizable nói. Với $n = 5$ và $n = 9$, các hàng là các hàng của @ex:swhc-small-rp và @ex:swhc-rp9. Với $n = 2^r$, cột cuối là $\mathbb{R}^{2n-2}$, như trong @prop:swhc-immersion.

Cột cuối cho thấy một quy luật. Gọi $2^s$ là lũy thừa nhỏ nhất của $2$ với $2^s > n$. Khi đó cột này là $\mathbb{R}^{2^s - 2}$, và các phép thử kiểm tra điều này với mọi $n \leq 200$. @exr:swhc-immersion chứng minh điều đó với mọi $n$. Vậy các lớp đối ngẫu cho cùng một cận với mọi $n$ từ $2^{s-1}$ đến $2^s - 1$, và cận này yếu nhất ngay bên dưới một lũy thừa của $2$.

## Đa tạp Grassmann của các mặt phẳng

Cho $N \geq 2$. Theo phần 2 của @thm:clsp-schubert, $\operatorname{Gr}_2(\mathbb{R}^N)$ là một phức CW hữu hạn, nên nó là một đáy tốt. Phân thớ tự nhiên $\gamma$ là một phân thớ con của phân thớ tầm thường $\varepsilon^N$ với mêtric chính tắc. Theo phần 3 của @prop:clsp-metric, phân thớ bù $\gamma^\perp$ của nó là một phân thớ hạng $N - 2$ với $\gamma \oplus \gamma^\perp \cong \varepsilon^N$. Vậy theo @thm:swhc-axioms, ta có $w(\gamma) \, w(\gamma^\perp) = 1$. Viết $w_1, w_2$ cho các lớp của $\gamma$ và $v_j$ cho các lớp của $\gamma^\perp$. Khi đó
$$ v_0 = 1 , \qquad v_j = w_1 v_{j-1} + w_2 v_{j-2} \quad (j \geq 1) , $$ {#eq:swhc-dual-recursion}
với $v_{-1} = 0$. Hạng của $\gamma^\perp$ là $N - 2$, nên $v_j = 0$ với $j > N - 2$.

Theo @eq:swhc-dual-recursion, các hệ thức $v_{N-1} = v_N = 0$ kéo theo $v_j = 0$ với mọi $j \geq N - 1$. Do đó ánh xạ $w_i \mapsto w_i(\gamma)$ cho một đồng cấu vành
$$ (\mathbb{Z}/2)[w_1, w_2] / (v_{N-1}, v_N) \to H^*(\operatorname{Gr}_2(\mathbb{R}^N)) . $$ {#eq:swhc-gr2-map}
Chẳng hạn, $v_3 = w_1^3$, nên $w_1^3 = 0$ trong $H^*(\operatorname{Gr}_2(\mathbb{R}^4))$. Đoạn mã thứ hai tính số chiều của vế trái ở mỗi bậc. Một đa thức bậc $d$ theo $w_1, w_2$ là một danh sách $\lfloor d/2 \rfloor + 1$ bit, và ở bậc $d$ iđêan được sinh bởi các tích của $v_{N-1}$ và $v_N$ với các đơn thức. Phép khử Gauss trên $\mathbb{Z}/2$ cho số chiều của nó.

```go file=examples/G11/swclasses/grass.go region=grassmann
// DualClasses returns the classes v_0, ..., v_m of the inverse of
// 1 + w1 + w2, by v_j = w1 v_(j-1) + w2 v_(j-2).
func DualClasses(m int) []Hom {
    v := []Hom{{true}}
    for j := 1; j <= m; j++ {
        h := make(Hom, j/2+1)
        copy(h, v[j-1]) // w1 v_(j-1) keeps the power of w2
        if j >= 2 {
            for k, x := range v[j-2] { // w2 v_(j-2) raises it by one
                if x {
                    h[k+1] = !h[k+1]
                }
            }
        }
        v = append(v, h)
    }
    return v
}

// QuotientDims returns, for d = 0, ..., 2N, the dimension over Z/2 of the
// degree d part of Z/2[w1, w2] / (v_(N-1), v_N).
func QuotientDims(N int) []int {
    v := DualClasses(N)
    dims := make([]int, 2*N+1)
    for d := range dims {
        var rows []Hom
        for _, r := range []int{N - 1, N} {
            for j := 0; 2*j <= d-r; j++ { // the monomial w1^(d-r-2j) w2^j
                h := make(Hom, d/2+1)
                for k, x := range v[r] {
                    if x {
                        h[k+j] = true
                    }
                }
                rows = append(rows, h)
            }
        }
        dims[d] = d/2 + 1 - rank(rows)
    }
    return dims
}

// CellDims returns, for d = 0, ..., 2N, the number of cells of dimension d
// of Gr_2(R^N), from the Schubert symbols of Chapter 1.
func CellDims(N int) []int {
    dims := make([]int, 2*N+1)
    copy(dims, schubert.CellCounts(2, N))
    return dims
}
```

Theo @prop:coh-cellular, ở bậc $d$, số chiều của vế phải không lớn hơn số các ô $d$ chiều của $\operatorname{Gr}_2(\mathbb{R}^N)$. Với $N \leq 14$, chương trình thấy rằng vế trái có đúng các số chiều này. Với $N = 4$, các số chiều là $1, 1, 2, 1, 1$, và với $N = 6$ chúng là $1, 1, 2, 2, 3, 2, 2, 1, 1$. Điều này gợi ý rằng @eq:swhc-gr2-map là một đẳng cấu. Chương này không chứng minh điều đó với mọi $N$. @exr:swhc-gr24 chứng minh nó với $N = 4$.

::: check chk:swhc-computing

1. Với những $n \leq 16$ nào, bảng loại trừ một phép dìm $\mathbb{R}P^n$ vào $\mathbb{R}^{n+1}$?
2. Hãy tính $v_5$ và $v_6$ bằng @eq:swhc-dual-recursion.
3. Vì sao đoạn mã thứ hai chỉ cần hai hệ thức $v_{N-1}$ và $v_N$?
:::
