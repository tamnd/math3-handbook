---
title: "Tính các nhóm Tate"
source: content/T6-class-field-theory/01-tate-cohomology/09-tcoh-computing.md
source_hash: "c892d616"
translator: agent
reviewed_by: ""
---

Gói `examples/T6/tate` tính các nhóm Tate ở các bậc từ $-3$ đến $3$ bằng các ma trận nguyên, và tính các thương Herbrand, đồng cấu chuyển và các phần tử chuẩn tắc.

## Phức

Một nhóm được cho bởi bảng nhân của nó, với phần tử đơn vị là phần tử $0$. Một môđun là thương của $\mathbb{Z}^r$ theo một dàn con $L$ được $G$ giữ nguyên, và mỗi $g \in G$ tác động bằng một ma trận nguyên. Với một dàn, $L = 0$.

Chương trình dùng giải thức bar chuẩn hóa $P$. Môđun $P_k$ của nó là tự do trên các ký hiệu $[g_1 | \cdots | g_k]$ với mọi $g_i \neq 1$, và nó là một giải thức tự do của $\mathbb{Z}$ theo @exr:grco-normalized. Ta lấy giải thức đầy đủ chuẩn $X(P)$ của @eq:tcoh-standard. Theo @prop:tcoh-agree và chứng minh của nó, phức $\operatorname{Hom}_G(X(P), M)$ có các số hạng sau:

1. ở bậc $q \geq 0$, các đối xích chuẩn hóa $f(g_1, \dots, g_q)$, với đối bờ của @thm:grco-bar;
2. ở bậc $q = -k - 1 \leq -1$, nhóm $P_k \otimes_G M$, là một tổng các bản sao của $M$, mỗi bản sao cho một ký hiệu;
3. giữa các bậc $-1$ và $0$, chuẩn $N_G\colon M \to M$, theo @eq:tcoh-joint.

Trong $P_k \otimes_G M$ ta có $g_1[g_2 | \cdots | g_k] \otimes m = [g_2 | \cdots | g_k] \otimes g_1^{-1}m$, vì $pg = g^{-1}p$. Vậy toán tử bờ là
$$ \begin{aligned} [g_1 | \cdots | g_k] \otimes m \mapsto {} & [g_2 | \cdots | g_k] \otimes g_1^{-1}m + \sum_{j=1}^{k-1} (-1)^j [\cdots | g_jg_{j+1} | \cdots] \otimes m \\ & + (-1)^k [g_1 | \cdots | g_{k-1}] \otimes m , \end{aligned} $$ {#eq:tcoh-boundary}
trong đó một ký hiệu có một thành phần bằng $1$ thì bằng $0$. Hàm `Differential` trong vùng `complex` của `tate.go` trả về ma trận của ánh xạ từ bậc $q$ đến bậc $q + 1$. Nó đánh số các bộ như các số viết trong cơ số $\lvert G \rvert - 1$.

Số hạng ở bậc $q$ có hạng $r(\lvert G \rvert - 1)^{k}$, với $k = q$ khi $q \geq 0$ và $k = -q - 1$ khi $q < 0$. Với một dàn, các nhóm ở các bậc từ $-3$ đến $3$ dùng các số hạng ở các bậc từ $-4$ đến $3$. Một môđun có quan hệ còn dùng số hạng ở bậc $4$. Với $G = Q_8$, số hạng này có hạng $2401r$, và số hạng ở bậc $5$ sẽ có hạng $16807r$, nên chương trình dừng ở bậc $\pm 3$.

## Các nhóm

::: algorithm alg:tcoh-tate (Các nhóm Tate của một dàn)
Đầu vào: một nhóm hữu hạn $G$, một dàn $M$ được cho bởi các ma trận của tác động, và một bậc $q$ với $-3 \leq q \leq 3$. Đầu ra: các nhân tử bất biến $d_1 \mid d_2 \mid \cdots$ với $\widehat{H}^q(G, M) \cong \bigoplus_i \mathbb{Z}/d_i$.

1. Dựng ma trận $D$ của ánh xạ từ bậc $q - 1$ đến bậc $q$.
2. Tính dạng chuẩn Smith của $D$.
3. Trả về các phần tử trên đường chéo lớn hơn $1$.
:::

Vì sao thuật toán đúng? Cho $Z$ là hạt nhân của ánh xạ đi ra từ bậc $q$, và $B$ là ảnh của $D$. Nhóm $Z$ là bão hòa: nếu $mx \in Z$ với $m \neq 0$, thì $x \in Z$. Thương $Z/B = \widehat{H}^q(G, M)$ bị $\lvert G \rvert$ triệt tiêu (@cor:tcoh-killed). Vậy $Z$ gồm các vectơ $x$ có một bội nằm trong $B$, và $Z/B$ là phần xoắn của đối hạt nhân của $D$. Theo @thm:fab-smith, phần xoắn này là $\bigoplus \mathbb{Z}/d_i$ lấy trên các phần tử đường chéo $d_i > 1$. Với một môđun có quan hệ $L \neq 0$, chương trình tính thương của các dàn $\{x : \partial x \in L'\}$ và $B + L$. Ở đây $L'$ là dàn các quan hệ ở bậc tiếp theo, và chương trình dùng các dạng bậc thang nguyên và một dạng chuẩn Smith.

```go file=examples/T6/tate/tate.go region=tate
// TateGroup returns the invariant factors d_1 | d_2 | ... of \hat H^q(G, M) = Z/d_1 + Z/d_2 + ..., for -3 <= q <= 3.
// For a lattice, \hat H^q is finite and the kernel in degree q is a saturated sublattice, so \hat H^q is the torsion
// part of the cokernel of the map into degree q; its invariant factors are the Smith invariants greater than 1.
func TateGroup(g Group, m Module, q int) ([]int64, error) {
    if q < -3 || q > 3 {
        return nil, errors.New("tate: the degree must lie between -3 and 3")
    }
    if m.Rel == nil {
        var out []int64
        for _, d := range smith(toBig(Differential(g, m, q-1))) {
            if d.Cmp(big.NewInt(1)) > 0 {
                out = append(out, d.Int64())
            }
        }
        return out, nil
    }
    return homology(Differential(g, m, q-1), Differential(g, m, q), relations(g, m, q), relations(g, m, q+1))
}

```

Các phép kiểm thử kiểm tra rằng hợp của hai vi phân bằng $0$, rằng các môđun cảm sinh cho $0$ ở cả bảy bậc, và rằng hai cách tính cho cùng kết quả trên các dàn. Bảng sau liệt kê các nhóm $\widehat{H}^q(G, \mathbb{Z})$ với tác động tầm thường. Một ô $2^2$ nghĩa là $(\mathbb{Z}/2)^2$, và $0$ nghĩa là nhóm không.

| $G$ | $q = -3$ | $q = -2$ | $q = -1$ | $q = 0$ | $q = 1$ | $q = 2$ | $q = 3$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $C_n$, $2 \leq n \leq 5$ | $0$ | $\mathbb{Z}/n$ | $0$ | $\mathbb{Z}/n$ | $0$ | $\mathbb{Z}/n$ | $0$ |
| $(\mathbb{Z}/2)^2$ | $\mathbb{Z}/2$ | $2^2$ | $0$ | $\mathbb{Z}/4$ | $0$ | $2^2$ | $\mathbb{Z}/2$ |
| $S_3$ | $0$ | $\mathbb{Z}/2$ | $0$ | $\mathbb{Z}/6$ | $0$ | $\mathbb{Z}/2$ | $0$ |
| $Q_8$ | $0$ | $2^2$ | $0$ | $\mathbb{Z}/8$ | $0$ | $2^2$ | $0$ |

Cột $q = -2$ là $G^{\mathrm{ab}}$ (@prop:grco-h1-homology). Hàng của $(\mathbb{Z}/2)^2$ không có chu kỳ $2$. Hàng của $Q_8$ phù hợp với quy luật của @exr:tcoh-period-four.

## Các thương Herbrand

Hàm `Herbrand` chia cấp của $\widehat{H}^0$ cho cấp của $\widehat{H}^1$. Các phép kiểm thử xác nhận các giá trị của @ex:tcoh-herbrand-first, @ex:tcoh-units-gaussian và @ex:tcoh-units-sqrt2. Chúng cũng tìm ra $h = 2$ với $\mathbb{Z}[G/C_2]$ khi $G = C_4$, và $h = 1/2$ với $\mathbb{Z}[\sqrt 3]^\times$. Với $0 \to \mathbb{Z} \to \mathbb{Z}[C_2] \to \mathbb{Z}^- \to 0$, chúng tìm ra các cấp $2, 1, 1$ ở bậc $0$ và $1, 1, 2$ ở bậc $1$, như trong @fig:tcoh-hexagon.

## Đồng cấu chuyển

::: algorithm alg:tcoh-transfer (Đồng cấu chuyển bằng các đại diện của lớp kề)
Đầu vào: một nhóm hữu hạn $G$, các phần tử của một nhóm con $H$, và $x \in G$. Đầu ra: $\operatorname{Ver}(x)$ trong $H$, sai khác các hoán tử của $H$.

1. Liệt kê một tập đại diện $T$ của các lớp kề phải $Ht$, với $1$ đứng đầu.
2. Với mỗi $t \in T$, tìm $s \in T$ với $tx\,s^{-1} \in H$, và đặt $h(x, t) = tx\,s^{-1}$.
3. Trả về tích của các $h(x, t)$ theo thứ tự của $T$.
:::

```go file=examples/T6/tate/tate.go region=transfer
// RightCosets returns representatives t with G the disjoint union of the cosets Ht. The first one is 1.
func RightCosets(g Group, h []int) []int {
    seen := make([]bool, g.Order())
    var reps []int
    for t := range g.Order() {
        if !seen[t] {
            reps = append(reps, t)
            for _, x := range h {
                seen[g.Mul[x][t]] = true
            }
        }
    }
    return reps
}

// Transfer returns V(x), the product of the elements h(x, t) of H, where t x = h(x, t) t' for the representatives t
// and t'. The product is taken in the order of the representatives; its class modulo [H, H] does not depend on it.
func Transfer(g Group, h []int, reps []int, x int) int {
    inH := make([]bool, g.Order())
    for _, y := range h {
        inH[y] = true
    }
    v := 0
    for _, t := range reps {
        tx := g.Mul[t][x]
        for _, s := range reps {
            if hx := g.Mul[tx][g.Inv[s]]; inH[hx] { // t x = hx s
                v = g.Mul[v][hx]
            }
        }
    }
    return v
}

```

Thuật toán là @eq:tcoh-transfer. Các phép kiểm thử xác nhận @ex:tcoh-transfer-s3 và @ex:tcoh-transfer-q8 trên mọi phần tử. Chúng cũng kiểm tra rằng $\operatorname{Ver}$ là một đồng cấu với $Q_8$, và rằng $\operatorname{Ver}(x) = x^{[G : H]}$ với ba cặp gồm một nhóm abel $G$ và một nhóm con $H$.

## Cơ sở chuẩn tắc

Hàm `NormalElements` đếm các phần tử chuẩn tắc của $\mathbb{F}_{2^n}$ trên $\mathbb{F}_2$ bằng phép khử Gauss trên $\mathbb{F}_2$. Nó tìm ra $3$ phần tử như vậy trong $\mathbb{F}_8$, như trong @ex:tcoh-normal-basis-f8, và $8$ phần tử trong $\mathbb{F}_{16}$. Hàm `CyclotomicNormalDet` cho các định thức của @ex:tcoh-normal-basis-zeta.

::: check chk:tcoh-computing
1. Hạng của số hạng ở bậc $-3$ của phức với $G = S_3$ và $M = \mathbb{Z}$ là bao nhiêu?
2. Tính ma trận của ánh xạ từ bậc $-2$ đến bậc $-1$ theo @eq:tcoh-boundary với $G = C_2$ và $M = \mathbb{Z}$, và tìm $\widehat{H}^{-1}$ và $\widehat{H}^{-2}$ bằng tay.
3. Kiểm tra bằng tay giá trị $h = 1/2$ với $\mathbb{Z}[\sqrt 3]^\times$, với phần tử khả nghịch cơ bản $2 + \sqrt 3$ có chuẩn $1$.
:::
