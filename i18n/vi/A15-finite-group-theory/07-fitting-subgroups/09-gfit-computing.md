---
title: "Tính các mảnh"
source: content/A15-finite-group-theory/07-fitting-subgroups/09-gfit-computing.md
source_hash: "df8e7d7e"
translator: agent
reviewed_by: ""
---

Mọi nhóm con của chương này đều được định nghĩa bằng những từ như "lớn nhất" hoặc "mọi". Một chương trình thì cần một danh sách ngắn các bước. Với một nhóm hoán vị có vài nghìn phần tử, ta có thể liệt kê các phần tử và làm việc với các tập. Khi đó một vài phép toán đơn giản là đủ.

## Thuật toán

Phép toán cơ bản là lõi. Với một nhóm con $H$ của $G$, nhóm con chuẩn tắc lớn nhất của $G$ nằm trong $H$ là giao của mọi liên hợp của $H$. Để tìm nó, ta chỉ cần các phần tử sinh của $G$.

::: algorithm alg:gfit-fitting (Nhóm con Fitting, căn giải được và tầng) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một danh sách các phần tử của một nhóm hữu hạn $G$, một số phần tử sinh của $G$, và một $p$-nhóm con Sylow $P_p$ với mỗi số nguyên tố $p$ là ước của $|G|$. Đầu ra: $F(G)$, $R(G)$, $E(G)$ và $F^*(G)$.

1. *Lõi của một nhóm con $H$.* Chỉ giữ lại các $x \in H$ sao cho $sxs^{-1} \in H$ với mỗi phần tử sinh $s$. Lặp lại điều này với tập nhỏ hơn cho đến khi không có gì thay đổi.
2. *$p$-lõi của một thương.* Với một nhóm con chuẩn tắc $N$, tính lõi của $P_pN$. Nó là nghịch ảnh của $O_p(G/N)$.
3. *Nhóm con Fitting của một thương.* Tích của các nhóm từ bước 2, lấy theo mọi $p$, là nghịch ảnh của $F(G/N)$. Với $N = 1$, đó là $F(G)$.
4. *Căn giải được.* Bắt đầu với $N = 1$. Thay $N$ bằng nhóm từ bước 3 cho đến khi không có gì thay đổi. Kết quả là $R(G)$.
5. *Tầng.* Cho $F = F(G)$, $C = C_G(F)$ và $Z = C \cap F$. Tìm các nhóm con chuẩn tắc tối tiểu $M/Z$ của $G/Z$ với $M \le C$: với mỗi $x \in C$ ở ngoài $Z$, lấy tích của $Z$ và bao đóng chuẩn tắc của $x$ trong $G$, rồi giữ lại những nhóm không chứa nhóm nào khác trong số các nhóm này. Cho $S$ là tích của $Z$ và mọi nhóm $M$ này. Khi đó $E(G) = [S, S]$.
6. Tích $E(G)F(G)$ là $F^*(G)$.
:::

Ta hãy xem vì sao các bước là đúng. Mỗi tập trong bước 1 là giao của $H$ với một số liên hợp của nó, nên nó là một nhóm con. Khi quá trình kết thúc, mỗi phần tử sinh biến tập thu được thành chính nó, nên tập này chuẩn tắc trong $G$. Bước 1 không bao giờ bỏ đi một phần tử của một nhóm con chuẩn tắc của $G$ nằm trong $H$. Vậy kết quả là lõi.

Với bước 2, cho $P = P_p$. Nhóm $PN/N$ là một $p$-nhóm con Sylow của $G/N$, và giao của các liên hợp của nó là $O_p(G/N)$ theo @eq:gfit-core. Nghịch ảnh của các liên hợp này là các liên hợp của $PN$. Bước 3 là @eq:gfit-product, và bước 4 là dãy Fitting trong Mục 7.8.

Với bước 5, ta hãy nhìn lại chứng minh của @thm:gfit-bender. Không có $M/Z$ nào là abel, vì khi đó $M$ sẽ lũy linh và $M \le C \cap F = Z$. Vậy $M/Z$ là một tích của các nhóm đơn không abel $L/Z$. Theo @lem:gfit-lift, mỗi $[L, L]$ là một thành phần, và $L = [L, L]Z$. Vì $Z$ nằm trong tâm của $S$, nhóm $[S, S]$ là một tích của các thành phần, và $[S, S] \le E(G)$. Ngược lại, cho $K$ là một thành phần. Nó giao hoán với $F$, nên $K \le C$. Ta có $Z(K) \le Z(E(G)) \le F$, nên $K \cap Z = Z(K)$. Do đó $KZ/Z$ là đơn, và các liên hợp của nó sinh ra một nhóm con chuẩn tắc tối tiểu của $G/Z$, như trong Bước 2 của chứng minh của @thm:gfit-inner. Vậy $K \le S$, và $K = [K, K] \le [S, S]$.

## Chương trình

Trong Go, một nhóm con là một tập các vị trí trong danh sách các phần tử. Phương thức `Conj(s, x)` cho $sxs^{-1}$, và `Join` cho nhóm con sinh bởi một số tập.

```go file=examples/A15/fitting/fitting.go region=core
// Core returns the largest normal subgroup of G in the subgroup h.
func (g *Group) Core(h Set) Set {
    for size := h.Len(); ; {
        d := make(Set, len(h))
        for x := range h {
            d[x] = h[x]
            for _, s := range g.Gens {
                d[x] = d[x] && h[g.Conj(s, x)]
            }
        }
        h = d
        if h.Len() == size {
            return h
        }
        size = h.Len()
    }
}

// PCore returns the preimage in G of O_p(G/N): the core of PN, for a Sylow
// p-subgroup P.
func (g *Group) PCore(p int, n Set) Set {
    pn, _ := g.Span(append(n.List(), g.sylow[p]...)...)
    return g.Core(pn)
}

// Fitting returns the preimage in G of the Fitting subgroup of G/N.
func (g *Group) Fitting(n Set) Set {
    f := n
    for _, p := range primes(len(g.Elems)) {
        f = g.Join(f, g.PCore(p, n))
    }
    return f
}

// Radical returns the solvable radical of G, the last member of the Fitting
// series 1 < F(G) < ...
func (g *Group) Radical() Set {
    r := g.One()
    for {
        f := g.Fitting(r)
        if f.Len() == r.Len() {
            return r
        }
        r = f
    }
}
```

Tầng được tính theo bước 5. Phương thức `Minimal` trả về các nhóm con $M$, và với $N = 1$ và $C = G$, tích của chúng là đế của $G$.

```go file=examples/A15/fitting/fitting.go region=star
// Layer returns E(G), the derived subgroup of S, where S/Z is the product of
// the minimal normal subgroups of G/Z in C/Z, C = C_G(F) and Z = the
// intersection of C and F.
func (g *Group) Layer() Set {
    f := g.Fitting(g.One())
    c := g.Centralizer(f)
    z := Meet(c, f)
    return g.Derived(g.Join(append(g.Minimal(z, c), z)...))
}

// Star returns the generalized Fitting subgroup F^*(G) = E(G)F(G).
func (g *Group) Star() Set { return g.Join(g.Layer(), g.Fitting(g.One())) }
```

## Kết quả

| Nhóm $G$ | $\lvert G \rvert$ | $\lvert F(G) \rvert$ | Cấp của các thành phần | $\lvert F^*(G) \rvert$ | $\lvert R(G) \rvert$ |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{GL}_2(3)$ | 48 | 8 | không có | 8 | 48 |
| $A_4 \times S_3$ | 72 | 12 | không có | 12 | 72 |
| $\mathrm{SL}_2(5)$ | 120 | 2 | 120 | 120 | 2 |
| $\mathrm{GL}_2(5)$ | 480 | 4 | 120 | 240 | 4 |
| $S_6$ | 720 | 1 | 360 | 360 | 1 |
| $A_5 \times S_4$ | 1440 | 4 | 60 | 240 | 24 |
| $A_5 \wr \mathbb{Z}/2$ | 7200 | 1 | 60, 60 | 3600 | 1 |
| nhóm của @ex:gfit-two-sl25 | 7200 | 2 | 120, 120 | 7200 | 2 |

Các phép kiểm thử so sánh các kết quả này với các định lý của chương. Với mỗi nhóm trong bảng, chương trình kiểm tra $C_G(F^*(G)) \le F^*(G)$. Nó cũng tính $F(G)$ theo một cách thứ hai, là tập mọi $x$ có bao đóng chuẩn tắc lũy linh. Định lý Baer được kiểm tra theo cùng cách đó cho một nhóm con từ mỗi lớp trong 56 lớp các nhóm con của $S_6$.

::: check chk:gfit-computing
1. Cho $G = S_4$ với các phần tử sinh $(1\ 2\ 3\ 4)$ và $(1\ 2)$, và cho $H$ là nhóm con ổn định của điểm 4. Hãy làm bước 1 bằng tay. Những phần tử nào còn lại sau vòng thứ nhất, và lõi là gì?
2. Bảng cho $|F(G)| = 1$ với $S_6$ và với $A_5 \wr \mathbb{Z}/2$. Khi đó ta biết gì về $F^*(G)$?
3. Với những hàng nào của bảng thì $G$ giải được? Nhìn vào bảng, làm sao thấy được điều này?
:::
