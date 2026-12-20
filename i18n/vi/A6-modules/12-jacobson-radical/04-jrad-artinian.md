---
title: Căn của một vành Artin
source: content/A6-modules/12-jacobson-radical/04-jrad-artinian.md
source_hash: "aeb27b31"
translator: agent
reviewed_by: ""
---

## Căn là lũy linh

Trong các ví dụ của Mục 12.2, căn của các vành hữu hạn đều lũy linh, còn căn $(x)$ của $k[[x]]$, một vành không Artin, thậm chí không nil. Điều kiện dây chuyền giảm giải thích sự khác biệt này.

::: theorem thm:jrad-artinian-nilpotent (Căn của một vành Artin là lũy linh)
Cho $R$ là một vành Artin trái và $J = J(R)$. Khi đó $J^k = 0$ với một $k$ nào đó. Vậy $J$ là iđêan trái lũy linh lớn nhất của $R$, và cũng là iđêan trái nil lớn nhất.
:::

::: proof
Dây chuyền iđêan trái $J \supseteq J^2 \supseteq J^3 \supseteq \cdots$ dừng, nên có một $k$ với $J^k = J^{k+1} = \cdots$. Đặt $I = J^k$, sao cho $I^2 = I$, và giả sử $I \neq 0$. Tập các iđêan trái $L$ với $IL \neq 0$ chứa $R$, nên nó có một phần tử tối tiểu $L$ (@def:flen-artinian-module). Vì $IL \neq 0$, có $a \in L$ với $Ia \neq 0$. Khi đó $Ia$ là một iđêan trái nằm trong $L$, và $I(Ia) = I^2 a = Ia \neq 0$. Do tính tối tiểu, $Ia = L$, nên $a = xa$ với một $x \in I \subseteq J$ nào đó. Khi đó $(1 - x)a = 0$, và $1 - x$ là một phần tử khả nghịch theo @thm:jrad-characterizations, nên $a = 0$. Điều này mâu thuẫn với $Ia \neq 0$. Vậy $J^k = 0$.

Một iđêan trái lũy linh là nil, và một iđêan trái nil nằm trong $J$ theo @prop:jrad-nil-in-radical. Vì $J$ lũy linh, nó là iđêan trái lớn nhất thuộc cả hai loại.
:::

Vậy trong một vành Artin trái, căn gồm các phần tử lũy linh. Mỗi môđun đơn bị $J$ linh hóa, nên các $R$-môđun đơn chính là các $R/J$-môđun đơn. Định lý tiếp theo cho thấy $R/J$ là nửa đơn, nên Chương 11 liệt kê chúng.

## Thương là nửa đơn

::: theorem thm:jrad-semisimple-quotient (Thương theo căn)
Cho $R$ là một vành Artin trái và $J = J(R)$.

1. $R/J$ là một vành nửa đơn.
2. $R$ là nửa đơn đúng khi $J = 0$.
:::

::: proof
1. Vành $R/J$ là Artin trái, như một thương của $R$ (@prop:flen-extension). Cho $L/J$ là một iđêan trái lũy linh của $R/J$, với $L^m \subseteq J$. Với $J^k = 0$ từ @thm:jrad-artinian-nilpotent, $L^{mk} \subseteq J^k = 0$, nên $L$ lũy linh và $L \subseteq J$. Vậy $L/J = 0$, và $R/J$ là nửa đơn theo @thm:artw-no-nilpotent.

2. Nếu $J = 0$, thì $R \cong R/J$ là nửa đơn theo 1. Nếu $R$ là nửa đơn, thì $J$ là một iđêan trái lũy linh theo @thm:jrad-artinian-nilpotent, nên $J = 0$ theo @thm:artw-no-nilpotent.
:::

Vậy một vành là nửa đơn đúng khi nó là Artin trái với $J(R) = 0$, vì một vành nửa đơn có độ dài hữu hạn (@cor:ssm-ring-finite). Cả hai điều kiện đều cần: $\mathbb{Z}$ có $J = 0$ nhưng không Artin, còn $T_2(k)$ là Artin với $J \neq 0$.

Theo @thm:artw-artin-wedderburn, $R/J \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$, và $R$ có đúng $r$ môđun đơn sai khác một đẳng cấu. Ba ví dụ:

- $T_n(k)/J \cong k^n$, nên $T_n(k)$ có $n$ môđun đơn $S_1, \dots, S_n$. Mỗi môđun là $k$, trên đó $a$ tác động như phần tử đường chéo $a_{ii}$ của nó.
- $\mathbb{F}_p[C_p]/J \cong \mathbb{F}_p$, nên môđun đơn duy nhất là $\mathbb{F}_p$ với $g$ tác động như $1$.
- $\mathbb{F}_2[C_6]/J \cong \mathbb{F}_2[t]/(t^3 - 1) \cong \mathbb{F}_2 \times \mathbb{F}_4$, vì $t^3 - 1 = (t - 1)(t^2 + t + 1)$. Vậy có hai môđun đơn, có số chiều $1$ và $2$.

## Các đại số hữu hạn chiều

Cho $A$ là một đại số hữu hạn chiều trên một trường $k$. Khi đó $A$ là Artin trái, vì một iđêan trái là một không gian con.

::: proposition prop:jrad-finite-dimensional (Căn của một đại số)
Cho $A$ là một đại số hữu hạn chiều trên một trường $k$.

1. $x \in J(A)$ đúng khi $ax$ lũy linh với mỗi $a \in A$.
2. Nếu $\operatorname{char} k = 0$, thì $x \in J(A)$ đúng khi $\operatorname{tr}(L_{ax}) = 0$ với mỗi $a \in A$, trong đó $L_y : A \to A$ là ánh xạ $z \mapsto yz$.
:::

::: proof
1. Nếu $x \in J(A)$, thì $ax \in J(A)$ lũy linh theo @thm:jrad-artinian-nilpotent. Ngược lại, nếu mỗi $ax$ lũy linh, thì $Ax$ là một iđêan trái nil. Nó nằm trong $J(A)$ theo @prop:jrad-nil-in-radical, và $x = 1 \cdot x \in J(A)$.

2. Nếu $x \in J(A)$, thì $ax$ lũy linh, nên $L_{ax}$ lũy linh và có vết $0$. Ngược lại, cho $I$ là tập các $x$ với $\operatorname{tr}(L_{ax}) = 0$ với mọi $a$. Nó là một không gian con, và là một iđêan trái, vì $\operatorname{tr}(L_{a(bx)}) = \operatorname{tr}(L_{(ab)x}) = 0$. Cho $y \in I$. Vì $L_{y^j} = L_y^j$, lấy $a = y^{j-1}$ cho $\operatorname{tr}(L_y^j) = 0$ với mọi $j \geq 1$. Cho $\mu_1, \dots, \mu_s$ là các trị riêng khác không phân biệt của $L_y$ trong một bao đóng đại số, với các bội $c_1, \dots, c_s$. Khi đó $\sum_i c_i \mu_i^j = 0$ với $j = 1, \dots, s$. Ma trận $(\mu_i^j)$ là một ma trận Vandermonde nhân với ma trận đường chéo của các $\mu_i$, nên nó khả nghịch, và mỗi $c_i = 0$ trong $k$. Trong đặc số $0$, điều này buộc $s = 0$. Vậy $L_y$ lũy linh, và $y^N = L_y^N(1) = 0$ với $N$ đủ lớn, nên $y$ lũy linh. Vậy $I$ là nil, và $I \subseteq J(A)$ theo @prop:jrad-nil-in-radical.
:::

Phần 2 không còn đúng trong đặc số $p$. Trong $\mathbb{F}_2[C_2]$, ánh xạ $L_1$ là ánh xạ đồng nhất của một mặt phẳng, với vết $2 = 0$, và $L_g$ hoán đổi cơ sở $1, g$, với vết $0$. Vậy mọi vết đều bằng không, trong khi $J = \mathbb{F}_2(1 + g)$ là một đường thẳng.

Mệnh đề cho ta một cách tính $J(A)$.

::: algorithm alg:jrad-radical (Căn của một đại số nhỏ)
Đầu vào: một đại số $A$ trên $\mathbb{Q}$ hoặc trên một trường nhỏ $\mathbb{F}_p$, cho bởi các hằng số cấu trúc $e_i e_j = \sum_l c_{ijl} e_l$. Đầu ra: một cơ sở của $J(A)$.

1. trên $\mathbb{Q}$: lập ma trận $T_{ij} = \operatorname{tr}(L_{e_i e_j})$, và trả về một cơ sở của hạt nhân $\{ x : Tx = 0 \}$
2. trên $\mathbb{F}_p$: liệt kê các phần tử $x$ của $A$ là lũy linh; giữ lại những phần tử có $ax$ lũy linh với mỗi $a \in A$, hoặc tất cả chúng khi $A$ giao hoán; trả về một cơ sở của tập được giữ lại
3. kiểm tra rằng kết quả là một không gian con, một iđêan hai phía và lũy linh
:::

Vì $\operatorname{tr}(L_{ax})$ tuyến tính theo $a$ và theo $x$, bước 1 chỉ cần $a = e_i$, và $\operatorname{tr}(L_{e_i x}) = \sum_j T_{ij} x_j$. Hàm `RadicalQ` của `examples/A6/radical` thực hiện bước 1:

```go file=examples/A6/radical/radical.go region=trace
// T[i][j] = tr(L_{e_i e_j}), the sum over k of the e_k-coefficient
// of (e_i e_j) e_k.
t := make([][]*big.Rat, a.N)
for i := range a.N {
    t[i] = zeroRat(a.N)
    for j := range a.N {
        for k := range a.N {
            prod := a.Mul(a.Table[i][j], unitRat(a.N, k))
            t[i][j].Add(t[i][j], prod[k])
        }
    }
}
basis := kernelQ(t) // the x with T x = 0
```

Hàm `RadicalFp` thực hiện bước 2 trên $\mathbb{F}_p$, bằng cách tìm kiếm qua tất cả $p^{\dim A}$ phần tử. Trong số chiều $N$, một phần tử $y$ lũy linh đúng khi $y^{N+1} = 0$.

```go file=examples/A6/radical/radical.go region=search
all := a.Elements()
comm := a.Commutative()
var rad [][]int
for _, x := range all {
    if !a.IsNilpotent(x) {
        continue // each element of J(A) is nilpotent
    }
    in := true
    if !comm { // else r x is nilpotent with x
        for _, r := range all {
            if !a.IsNilpotent(a.Mul(r, x)) {
                in = false
                break
            }
        }
    }
    if in {
        rad = append(rad, x)
    }
}
```

Cả hai hàm kết thúc bằng bước 3, và các phép thử cho thấy phép kiểm tra loại bỏ một tập không phải iđêan, một tập không phải không gian con và toàn bộ đại số. Với $T_4(\mathbb{Q})$, chương trình tìm được $\dim J = 6$. Với nhóm đối xứng $S_3$, nó tìm được $\dim J(\mathbb{F}_3[S_3]) = 4$, và $J(\mathbb{F}_2[S_3])$ có số chiều $1$, sinh bởi tổng các phần tử của nhóm. Vậy thương nửa đơn $\mathbb{F}_2[S_3]/J$ có số chiều $5$, và $\mathbb{F}_3[S_3]/J$ có số chiều $2$.

::: check chk:jrad-artinian
1. Tìm $k$ nhỏ nhất với $J^k = 0$ cho $R = \mathbb{Z}/72$, và các môđun đơn của $R$.
2. Tính $\operatorname{tr}(L_1)$, $\operatorname{tr}(L_g)$ và $\operatorname{tr}(L_{g^2})$ trong $\mathbb{F}_3[C_3]$. Phần 2 của @prop:jrad-finite-dimensional có đúng ở đó không?
:::
