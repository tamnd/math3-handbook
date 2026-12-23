---
title: "Tính toán"
source: content/G12-lie-groups/10-compact-classification/09-ccls-computing.md
source_hash: "a9082fc7"
translator: agent
reviewed_by: ""
---

Một dữ liệu nghiệm là một danh sách hữu hạn các số nguyên. Vậy một chương trình có thể tìm nhóm cơ bản và tâm mà không cần nhóm ma trận nào. Ta chọn một cơ sở của $X$ và cơ sở đối ngẫu của $X^\vee$. Khi đó các nghiệm và các đối nghiệm là các vectơ trong $\mathbb{Z}^r$, và phép ghép cặp là tích vô hướng thông thường.

::: algorithm alg:ccls-lattice-invariants (Nhóm cơ bản và tâm từ một dữ liệu nghiệm)
Đầu vào: hạng $r$, các nghiệm đơn $\alpha_1, \dots, \alpha_\ell$ và các đối nghiệm của chúng, dưới dạng các vectơ trong $\mathbb{Z}^r$. Đầu ra: $\pi_1(G)$, $Z(G)$ và dữ liệu nghiệm đối ngẫu.

1. Viết các đối nghiệm vào các hàng của một ma trận cỡ $\ell \times r$. Tìm các phần tử đường chéo $d_1 \mid d_2 \mid \dots \mid d_\ell$ của [[smith-normal-form|dạng chuẩn Smith]] của nó.
2. Khi đó $\pi_1(G) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_\ell \times \mathbb{Z}^{r - \ell}$.
3. Làm bước 1 với các nghiệm đơn. Nếu các phần tử đường chéo là $c_1, \dots, c_\ell$, thì $Z(G) \cong \mathbb{Z}/c_1 \times \dots \times \mathbb{Z}/c_\ell \times U(1)^{r - \ell}$.
4. Để có dữ liệu nghiệm đối ngẫu, đổi chỗ hai ma trận.
:::

Phương pháp này đúng, vì các đối nghiệm đơn sinh ra $\mathbb{Z}\Phi^\vee$ (@lem:ccls-simply-connected-lattice), và dạng chuẩn Smith cho thương của $\mathbb{Z}^r$ theo nhóm con sinh bởi các hàng (@cor:snf-quotient-of-stacked). Bước 3 là @thm:ccls-center.

```go file=examples/G12/rootdata/datum.go region=invariants
// Quotient describes Z^rank modulo the span of the rows: the orders of its
// finite cyclic parts, and the rank of its free part.
func Quotient(rank int, rows [][]int) (finite []int, free int) {
    diagonal := Smith(rows)
    for _, d := range diagonal {
        if d > 1 {
            finite = append(finite, d)
        }
    }
    return finite, rank - len(diagonal)
}

// Pi1 gives the fundamental group. Center gives the orders of the finite
// cyclic parts of the center, and the dimension of its torus part.
func (d Datum) Pi1() ([]int, int)    { return Quotient(d.Rank, d.Coroots) }
func (d Datum) Center() ([]int, int) { return Quotient(d.Rank, d.Roots) }
func (d Datum) Dual() Datum          { return Datum{d.Rank, d.Coroots, d.Roots} }
```

Với nhóm đơn liên của một kiểu, ta dùng cơ sở $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ của $X^\vee$. Khi đó ma trận của các đối nghiệm là ma trận đơn vị, và ma trận của các nghiệm là ma trận Cartan. Chương trình đã tìm các tâm của mọi kiểu đơn đến hạng $8$ theo cách này, và chúng khớp với @prop:ccls-centers. Nó cũng tìm mọi dàn nằm giữa $\mathbb{Z}\Phi$ và $P$. Một số kết quả:

| Dữ liệu nghiệm | Các nghiệm đơn | Các đối nghiệm đơn | $\pi_1$ | Tâm |
|---|---|---|---|---|
| $SU(2) \times U(1)$ | $(2, 0)$ | $(1, 0)$ | $\mathbb{Z}$ | $\mathbb{Z}/2 \times U(1)$ |
| $U(2)$ | $(1, -1)$ | $(1, -1)$ | $\mathbb{Z}$ | $U(1)$ |
| $SO(5)$ | $(1, -1)$, $(0, 1)$ | $(1, -1)$, $(0, 2)$ | $\mathbb{Z}/2$ | $0$ |
| $Sp(2)$ | $(1, -1)$, $(0, 2)$ | $(1, -1)$, $(0, 1)$ | $0$ | $\mathbb{Z}/2$ |

## Các số octonion

Bước đi từ $\mathbb{H}$ đến $\mathbb{O}$ giống như bước đi từ $\mathbb{R}$ đến $\mathbb{C}$ và từ $\mathbb{C}$ đến $\mathbb{H}$. Vậy một hàm ngắn thực hiện phép nhân trong cả bốn đại số.

::: algorithm alg:ccls-octonion (Các số octonion và các phép suy dẫn của chúng)
Đầu vào: $x, y \in \mathbb{R}^n$ với $n = 1, 2, 4$ hoặc $8$. Đầu ra: tích $xy$, và số chiều của đại số Lie của $\operatorname{Aut}(\mathbb{R}^n)$.

1. Nếu $n = 1$, nhân hai số. Nếu không, cắt $x = (a, b)$ và $y = (c, d)$ thành các nửa, và tính $(ac - \bar db, da + b\bar c)$ theo cùng quy tắc ấy cho $n/2$.
2. Lấy $n^2$ phần tử của một ma trận $D$ làm các ẩn. Với mọi cặp đơn vị, viết ra $n$ phương trình tuyến tính trong $D(e_ie_j) = D(e_i)e_j + e_iD(e_j)$.
3. Tính hạng $\rho$ của hệ này bằng các phân số chính xác. Số chiều là $n^2 - \rho$.
:::

```go file=examples/G12/rootdata/octonion.go region=octonion
// Mul multiplies two vectors of length 1, 2, 4 or 8 as real numbers, complex
// numbers, quaternions or octonions.
func Mul(x, y []int) []int {
    n := len(x) / 2
    if n == 0 {
        return []int{x[0] * y[0]}
    }
    a, b, c, d := x[:n], x[n:], y[:n], y[n:]
    first := add(Mul(a, c), Mul(Conj(d), b), -1)
    second := add(Mul(d, a), Mul(b, Conj(c)), 1)
    return append(first, second...)
}
```

Với $n = 8$ có $512$ phương trình cho $64$ ẩn. Hạng của chúng là $50$, nên các phép suy dẫn có số chiều $14$, như @thm:ccls-g2 khẳng định. Với điều kiện $D(e_4) = 0$, số chiều là $8 = \dim SU(3)$. Với $n = 4$, số chiều là $3 = \dim SO(3)$, và với $n = 2$, nó là $0$.

::: check chk:ccls-computing
1. Dùng @alg:ccls-lattice-invariants cho dữ liệu nghiệm với nghiệm đơn $(1, 1)$ và đối nghiệm đơn $(2, 0)$. Đó là nhóm nào của @prop:ccls-one-root?
2. Thuật toán trả về gì với một xuyến có số chiều $r$?
3. Bạn dự đoán số chiều nào cho các phép suy dẫn $D$ với $D(e_1) = D(e_2) = 0$?
:::
