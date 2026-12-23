---
title: "Tính một đại số Lie"
source: content/G12-lie-groups/01-lie-groups-and-algebras/08-gliea-computing.md
source_hash: "911f0a07"
translator: agent
reviewed_by: ""
---

A9 tính toán với một đại số Lie được cho bởi một cơ sở (@alg:lalg-structure-constants). Điều mới ở đây là bước trước đó: một chương trình tìm cơ sở từ các phương trình của nhóm.

Cho $S_1, \dots, S_r$ là các ma trận thực $n \times n$, và cho $G$ là nhóm gồm mọi $A \in GL(n, \mathbb{R})$ có $A^{\mathsf{T}} S_i A = S_i$ với mọi $i$. Không $S_i$ nào bắt buộc phải khả nghịch. $G$ là một nhóm con đóng, nên nó là một nhóm Lie ma trận (@thm:lgp-closed-subgroup).

::: proposition prop:gliea-null-space (Đại số Lie là một không gian null) {lean="none: phát biểu dùng đại số Lie của một nhóm ma trận, mà thư viện này chưa định nghĩa"}
Đại số Lie của $G$ là $\mathfrak{g} = \{ X \in M(n, \mathbb{R}) : X^{\mathsf{T}} S_i + S_i X = 0 \text{ với } i = 1, \dots, r \}$.
:::

::: proof
Theo @thm:lgp-closed-subgroup, $X \in \mathfrak{g}$ đúng khi $e^{tX^{\mathsf{T}}} S_i \, e^{tX} = S_i$ với mọi $i$ và $t$. Đạo hàm tại $t = 0$ là $X^{\mathsf{T}} S_i + S_i X = 0$. Đảo lại, cho $X^{\mathsf{T}} S_i = -S_i X$. Khi đó $(X^{\mathsf{T}})^k S_i = S_i(-X)^k$ với mọi $k$, nên $e^{tX^{\mathsf{T}}} S_i = S_i e^{-tX}$, và $X \in \mathfrak{g}$.
:::

Đó là các phương trình tuyến tính cho $n^2$ phần tử của $X$, với hệ số hữu tỉ nếu các $S_i$ hữu tỉ.

::: algorithm alg:gliea-lie-algebra (Đại số Lie của nhóm bảo toàn các dạng đã cho)
Đầu vào: các ma trận hữu tỉ $S_1, \dots, S_r$ cỡ $n \times n$. Đầu ra: một cơ sở của $\mathfrak{g}$, các hằng số cấu trúc của nó, tâm của nó, và dạng Killing của nó cùng ký số.

1. Với mỗi $i$ và mỗi vị trí $(j, l)$, viết ra phương trình $\sum_k (S_i)_{kl} X_{kj} + \sum_k (S_i)_{jk} X_{kl} = 0$.
2. Tìm một cơ sở $B_1, \dots, B_d$ của không gian null bằng rút gọn hàng trên $\mathbb{Q}$.
3. Tính các hằng số cấu trúc $c_{ij}^k$ bằng @alg:lalg-structure-constants.
4. Tâm gồm các $\sum_i x_iB_i$ có $\sum_i x_i c_{ij}^k = 0$ với mọi $j$ và $k$. Tìm nó như một không gian null.
5. Tính ma trận của dạng Killing bằng @alg:kill-gram, và ký số của nó bằng @alg:kill-signature.
:::

Bước 3 luôn thành công, vì $\mathfrak{g}$ đóng với móc. Công việc nằm ở bước 2: một phép rút gọn hàng với $n^2$ ẩn cần cỡ $n^6$ phép toán. Gói chương trình lập các phương trình và chuyển chúng cho phép tính không gian null.

```go file=examples/G12/liealgebra/liealgebra.go region=algebra
func Algebra(n int, equations ...Matrix) []Matrix {
    all := Matrix{}
    for _, e := range equations {
        all = append(all, e...)
    }
    basis := []Matrix{}
    for _, v := range NullSpace(all, n*n) {
        x := New(n, n)
        for i := range v {
            x[i/n][i%n].Set(v[i])
        }
        basis = append(basis, x)
    }
    return basis
}
```

Ta được phép thêm các phương trình tuyến tính khác, chẳng hạn $\operatorname{tr} X = 0$ cho $SL$. Một dạng phức trên $\mathbb{C}^n = \mathbb{R}^{2n}$ là một cặp dạng thực, phần thực và phần ảo của nó. Hai dạng này cùng nhau buộc $A$ phải tuyến tính phức, nếu dạng không suy biến. Chẳng hạn, $h(Av, Aw) = h(v, w)$ với một dạng Hermite $h$ cho $h(iAv - A(iv), Aw) = 0$ với mọi $w$. Vậy $U(n)$, $O(n, \mathbb{C})$ và $Sp(2n, \mathbb{C})$ là các nhóm của hai dạng thực, và $Sp(n)$ là nhóm của bốn dạng thực. Các phép kiểm thử xác nhận các số chiều của @prop:gliea-classical-dimensions với mọi cỡ đến $5$. Bảng sau cho thấy thêm kết quả. Trong bốn hàng cuối, một cơ sở gồm các ma trận được cho trước, và chương trình bắt đầu từ bước 3.

| nhóm | số chiều | số chiều của tâm | ký số của $\kappa$ |
| --- | --- | --- | --- |
| $SU(2)$, $SO(3)$ | $3$ | $0$ | $(0, 3)$ |
| $SL(2, \mathbb{R})$ | $3$ | $0$ | $(2, 1)$ |
| $U(2)$ | $4$ | $1$ | $(0, 3)$ |
| $SO(1, 3)$ | $6$ | $0$ | $(3, 3)$ |
| $ax + b$ | $2$ | $0$ | $(1, 0)$ |
| $\mathrm{Heis}$ | $3$ | $1$ | $(0, 0)$ |
| $E(2)$ | $3$ | $0$ | $(0, 1)$ |
| Nhóm Poincaré | $10$ | $0$ | $(3, 3)$ |

Đại số của $E(2)$ và đại số của $SO(3)$ có cùng số chiều, và ký số phân biệt chúng. Kết quả không nói gì về các thành phần của $G$ hay về hình dạng của nó.

::: check chk:gliea-computing
1. Dạng $S = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ trên $\mathbb{R}^2$ có nhóm nào, và số chiều của đại số Lie của nó là bao nhiêu?
2. Bước 1 có bao nhiêu ẩn và bao nhiêu phương trình với $Sp(5)$ xem như một nhóm ma trận thực?
3. Hai nhóm có cùng một hàng trong một bảng như vậy. Các đại số Lie của chúng có nhất thiết đẳng cấu với nhau không?
:::
