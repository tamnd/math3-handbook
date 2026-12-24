---
title: Tính đại số nhóm bằng tay
source: content/A6-modules/11-artin-wedderburn/06-artw-group-algebras.md
source_hash: "57c0ea08"
translator: agent
reviewed_by: ""
---

## Nhóm cyclic trên trường số hữu tỉ và trường số thực

Với một nhóm hữu hạn $G$ và một trường $k$ với $\operatorname{char} k \nmid |G|$, định lý Maschke nói rằng $k[G]$ nửa đơn [@maschke1899]. Chương 10 đã phát biểu định lý này, và A8 chứng minh nó. Vậy $k[G]$ là một tích các vành ma trận theo @thm:artw-artin-wedderburn. Mục này tìm tích đó cho các nhóm nhỏ, bằng tay và bằng các chương trình của `examples/A6/wedderburn`.

Với một nhóm cyclic, @thm:ssm-cyclic-group cho $\mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}[x]/(\Phi_d)$. Vì $\Phi_d$ là đa thức tối tiểu của $\zeta_d$ (@thm:cycl-irreducible), mỗi nhân tử là một trường:
$$ \mathbb{Q}[C_n] \cong \prod_{d \mid n} \mathbb{Q}(\zeta_d) , \qquad n = \sum_{d \mid n} \varphi(d) . $$ {#eq:artw-qcn}
Mọi $n_i$ đều bằng $1$, và các $D_i$ là các trường. Với $n = 12$, các bậc là $1, 1, 2, 2, 2, 4$ (@fig:artw-qcn). Các trường $\mathbb{Q}(\zeta_3)$ và $\mathbb{Q}(\zeta_6)$ bằng nhau, vì $\zeta_6 = -\zeta_3^2$. Dù vậy chúng là hai nhân tử, ứng với hai môđun đơn không đẳng cấu: một phần tử sinh $g$ của $C_{12}$ tác động trên môđun thứ nhất như $\zeta_3$ và trên môđun thứ hai như $\zeta_6$. Vậy các $D_i$ trong @thm:artw-artin-wedderburn có thể lặp lại.

::: figure fig:artw-qcn {fig=a6-artw-qcn width=1.0}
Vành $\mathbb{Q}[C_{12}]$ như một tích của sáu trường $\mathbb{Q}(\zeta_d)$, mỗi trường ứng với một ước $d$ của $12$, với $\zeta_1 = 1$, $\zeta_2 = -1$ và $\zeta_4 = i$. Bề rộng của mỗi ô là bậc $\varphi(d)$, và tổng các bề rộng bằng $12$.
:::

Trên $\mathbb{R}$, đa thức $x^n - 1$ có các nghiệm thực $1$, và $-1$ khi $n$ chẵn. Các nghiệm còn lại tạo thành các cặp $\zeta, \bar\zeta$, mỗi cặp ứng với nhân tử bất khả quy $x^2 - 2\cos(2\pi j/n) x + 1$, và $\mathbb{R}[x]$ modulo một nhân tử như vậy là $\mathbb{C}$. Theo định lý phần dư Trung Hoa (@thm:rcrt-crt),
$$ \mathbb{R}[C_n] \cong \mathbb{R}^a \times \mathbb{C}^b , \qquad a + 2b = n , $$
với $a = 1$ khi $n$ lẻ và $a = 2$ khi $n$ chẵn. Chẳng hạn $\mathbb{R}[C_{12}] \cong \mathbb{R}^2 \times \mathbb{C}^5$. Mỗi nhân tử $\mathbb{Q}(\zeta_d)$ với $d \geq 3$ của @eq:artw-qcn cho $\varphi(d)/2$ nhân tử $\mathbb{C}$.

## Nhóm đối xứng $S_3$

Cho $S_3$ hoán vị các tọa độ của $k^3$, và đặt $V = \{ v \in k^3 : v_1 + v_2 + v_3 = 0 \}$, với cơ sở chuẩn $b_1, b_2, b_3$ của $k^3$ và cơ sở $u_1 = b_1 - b_2$, $u_2 = b_2 - b_3$ của $V$. Với phép chuyển vị $t = (1\,2)$ và $3$-chu trình $c = (1\,2\,3)$, ta được $tu_1 = -u_1$, $tu_2 = u_1 + u_2$, $cu_1 = u_2$ và $cu_2 = -u_1 - u_2$. Vậy
$$ \rho(t) = \begin{bmatrix} -1 & 1 \\ 0 & 1 \end{bmatrix} , \qquad \rho(c) = \begin{bmatrix} 0 & -1 \\ 1 & -1 \end{bmatrix} , \qquad \rho(tc) = \begin{bmatrix} 1 & 0 \\ 1 & -1 \end{bmatrix} . $$
Hai môđun còn lại có số chiều $1$. Trên môđun tầm thường $\varepsilon(g) = 1$ với mọi $g$, và trên môđun dấu $g$ tác động như $\operatorname{sgn}(g) = \pm 1$.

::: proposition prop:artw-cs3 (Đại số nhóm của $S_3$) {lean="none: đẳng cấu cần các ma trận cụ thể cho biểu diễn hai chiều và một phép đếm số chiều, một phép tính dài mà Lean chưa có"}
Cho $k$ là $\mathbb{Q}$, $\mathbb{R}$ hoặc $\mathbb{C}$. Ánh xạ $\theta : x \mapsto (\varepsilon(x), \operatorname{sgn}(x), \rho(x))$ là một đẳng cấu
$$ k[S_3] \cong k \times k \times M_2(k) . $$
Môđun tầm thường, môđun dấu và môđun $2$ chiều là các $k[S_3]$-môđun đơn, và $6 = 1^2 + 1^2 + 2^2$.
:::

::: proof
Ánh xạ $\theta$ là một đồng cấu vành, vì $\varepsilon$, $\operatorname{sgn}$ và $\rho$ bảo toàn tích. Đặt $e_1 = \tfrac{1}{6} \sum_g g$, $e_2 = \tfrac{1}{6} \sum_g \operatorname{sgn}(g) g$ và $e_3 = 1 - e_1 - e_2 = \tfrac{1}{3}(2 - c - c^2)$. Với $v \in V$, vectơ $w = \sum_g gv$ được $c$ giữ cố định, nên $w_1 = w_2 = w_3$, và $w = 0$ vì $w \in V$. Vậy $\rho(\sum_g g) = 0$. Tương tự, $w = \sum_g \operatorname{sgn}(g) gv$ thỏa mãn $hw = \operatorname{sgn}(h) w$, nên $c$ giữ cố định $w$ và $w = 0$. Cùng với $\sum_g \operatorname{sgn}(g) = 0$, điều này cho
$$ \theta(e_1) = (1, 0, 0) , \qquad \theta(e_2) = (0, 1, 0) , \qquad \theta(e_3) = (0, 0, I) . $$
Các ma trận $I$, $\rho(t)$, $\rho(c)$, $\rho(tc)$ độc lập tuyến tính: xem như các vectơ $(a_{11}, a_{12}, a_{21}, a_{22})$, định thức của chúng là $-3 \neq 0$. Vậy $\rho$ ánh xạ $k[S_3]$ lên $M_2(k)$, và $\theta(e_3 x) = (0, 0, \rho(x))$ lấp đầy nhân tử thứ ba. Cùng với $\theta(e_1)$ và $\theta(e_2)$, ánh xạ $\theta$ là toàn ánh. Cả hai vế đều có số chiều $6$, nên $\theta$ là một đẳng cấu. Các môđun đơn của tích là $k$, $k$ và $k^2$ (@thm:artw-artin-wedderburn), và chúng là ba môđun ở trên.
:::

Trên $\mathbb{C}$, đây là bức tranh của @fig:artw-opening. Chứng minh cũng cho thấy $V$ đơn, vì $M_2(k)$ tác động trên $k^2$ mà không có đường thẳng bất biến nào. Các lũy đẳng cần đến $1/6$, nên chúng không dùng được trên $\mathbb{F}_2$ và $\mathbb{F}_3$. Trên $\mathbb{F}_3$, định thức $-3$ cũng bằng $0$, nên bốn ma trận không còn là một cơ sở. Thực ra $\mathbb{F}_2[S_3]$ và $\mathbb{F}_3[S_3]$ không nửa đơn (@sec:artw-nilpotent).

## Nhóm quaternion

Cho $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ là nhóm quaternion (@def:cos-quaternion), và viết $z = -1 \in Q_8$. Trong $\mathbb{R}[Q_8]$, phần tử $z$ là một vectơ cơ sở, không phải số $-1$. Nó nằm trong tâm với $z^2 = 1$, và các lũy đẳng $\tfrac{1}{2}(1 \pm z)$ tách đại số thành hai phần (@fig:artw-rq8).

::: proposition prop:artw-rq8 (Đại số nhóm thực của $Q_8$) {lean="none: đẳng cấu cần biểu diễn quaternion và một phép đếm số chiều, một phép tính dài mà Lean chưa có"}
$\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$. Vậy $\mathbb{R}[Q_8]$ có năm môđun đơn: bốn môđun có số chiều $1$, và $\mathbb{H}$ có số chiều $4$.
:::

::: proof
Đặt $e_{\pm} = \tfrac{1}{2}(1 \pm z)$. Đây là các lũy đẳng tâm với $e_+ + e_- = 1$ và $e_+ e_- = 0$, nên $\mathbb{R}[Q_8] = \mathbb{R}[Q_8] e_+ \times \mathbb{R}[Q_8] e_-$ như các vành. Ánh xạ $g \mapsto g$ từ $Q_8$ vào các quaternion mở rộng thành một đồng cấu đại số $\psi : \mathbb{R}[Q_8] \to \mathbb{H}$, đồng cấu này gửi $z$ thành số $-1$. Nó là toàn ánh, vì $1, i, j, k$ nằm trong ảnh, và $\psi(e_+) = 0$. Lúc này $e_-(zg) = -e_- g$, nên $\mathbb{R}[Q_8] e_-$ được sinh bởi $e_-$, $e_- i$, $e_- j$, $e_- k$. Vậy $\psi$ ánh xạ nhân tử có số chiều không quá $4$ này lên $\mathbb{H}$, và nó là một đẳng cấu.

Nhân tử còn lại là $\mathbb{R}[Q_8] e_+ \cong \mathbb{R}[Q_8/\langle z \rangle]$, vì $g \mapsto g\langle z \rangle$ là toàn ánh với hạt nhân $\mathbb{R}[Q_8] e_-$. Nhóm thương là $C_2 \times C_2$, sinh bởi ảnh của $i$ và $j$. Bốn đặc trưng dấu $\chi$ của nó, với $\chi(i), \chi(j) \in \{\pm 1\}$, cho một ánh xạ $\mathbb{R}[C_2 \times C_2] \to \mathbb{R}^4$. Ma trận của ánh xạ này là một ma trận dấu $4 \times 4$ có các hàng trực giao, nên nó khả nghịch, và $\mathbb{R}[Q_8] e_+ \cong \mathbb{R}^4$.
:::

::: figure fig:artw-rq8 {fig=a6-artw-rq8 width=0.85}
Năm nhân tử của $\mathbb{R}[Q_8]$. Lũy đẳng $e_+$ cho bốn bản sao của $\mathbb{R}$, mỗi bản sao ứng với một cách chọn dấu cho $i$ và $j$. Lũy đẳng $e_-$ cho $\mathbb{H}$, có số chiều $4$.
:::

Nhóm nhị diện $D_4$ của hình vuông cũng có cấp $8$, và @exr:artw-d4-q8 chứng tỏ $\mathbb{R}[D_4] \cong \mathbb{R}^4 \times M_2(\mathbb{R})$. Vậy hai đại số nhóm thực khác nhau: $M_2(\mathbb{R})$ có phần tử lũy linh khác không $E_{12}$, còn $\mathbb{R}^4 \times \mathbb{H}$ không có phần tử nào như vậy. Trên $\mathbb{C}$, sự khác biệt biến mất, như định lý tiếp theo cho thấy.

## Tổng bình phương

::: theorem thm:artw-sum-of-squares (Công thức tổng bình phương)
Cho $G$ là một nhóm hữu hạn. Khi đó $\mathbb{C}[G] \cong M_{n_1}(\mathbb{C}) \times \dots \times M_{n_r}(\mathbb{C})$, trong đó $r$ là số lớp liên hợp của $G$, và
$$ |G| = n_1^2 + \dots + n_r^2 . $$ {#eq:artw-sum-of-squares}
Các tổng lớp $z_C = \sum_{g \in C} g$, mỗi tổng ứng với một lớp $C$, tạo thành một cơ sở của tâm của $\mathbb{C}[G]$.
:::

::: proof
Theo định lý Maschke, $\mathbb{C}[G]$ là một $\mathbb{C}$-đại số nửa đơn. Theo @cor:artw-closed, nó là $\prod_{i=1}^{r} M_{n_i}(\mathbb{C})$ với một $r$ nào đó, và $|G| = \sum n_i^2$. Tâm của $M_n(\mathbb{C})$ là $\mathbb{C} I$ (@prop:rng-matrix-center), nên tâm của tích có số chiều $r$. Đặt $x = \sum_g a_g g$. Với $h \in G$, $hxh^{-1} = \sum_g a_g \, hgh^{-1}$. Vì $G$ sinh $\mathbb{C}[G]$, $x$ nằm trong tâm khi và chỉ khi nó giao hoán với mọi $h \in G$. Vì $G$ là một cơ sở, điều này đúng khi và chỉ khi $a_{hgh^{-1}} = a_g$ với mọi $g$ và $h$, tức là khi $g \mapsto a_g$ là hằng trên mỗi lớp liên hợp (@def:act-conjugacy-class). Các tổng lớp là một cơ sở của tập các $x$ này, nên $r$ là số lớp.
:::

::: lean thm:artw-sum-of-squares
:::

Môđun tầm thường cho một $n_i = 1$. Với $S_3$, có $3$ lớp, $6 = 1 + n_2^2 + n_3^2$ buộc phải là $1 + 1 + 4$. Các nhóm $D_4$ và $Q_8$ đều có $5$ lớp, với cỡ $1, 1, 2, 2, 2$. Khi đó $8 = 1 + n_2^2 + \dots + n_5^2$ buộc $8 = 1 + 1 + 1 + 1 + 4$, nên
$$ \mathbb{C}[D_4] \cong \mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C}) . $$
Hai nhóm này không đẳng cấu, vì $D_4$ có $5$ phần tử cấp $2$ còn $Q_8$ có một (@fig:artw-dimensions). Vậy đại số nhóm phức không xác định được nhóm.

::: figure fig:artw-dimensions {fig=a6-artw-dimensions width=0.95}
Các nhóm $D_4$ và $Q_8$. Bên trái, các cỡ $1, 1, 2, 2, 2$ của các lớp liên hợp của chúng. Bên phải, các khối của $\mathbb{C}[G]$: bốn khối $1 \times 1$ và một khối $2 \times 2$. Hai hàng trùng nhau, dù $D_4$ có $5$ phần tử cấp $2$ còn $Q_8$ có $1$.
:::

## Hai thuật toán

Chứng minh của @thm:artw-sum-of-squares cho tâm của một đại số nhóm từ các lớp. Nó cũng dùng được trên $\mathbb{Q}$.

::: algorithm alg:artw-center (Tâm của một đại số nhóm) {lean="none: chứng minh rằng phương pháp đúng cần sự kiện các tổng lớp tạo thành một cơ sở của tâm của đại số nhóm, mà Lean chưa có"}
Đầu vào: bảng nhân của một nhóm hữu hạn $G$. Đầu ra: một cơ sở của tâm của $\mathbb{Q}[G]$.

1. chia $G$ thành các lớp liên hợp $C_1, \dots, C_r$
2. với mỗi $j$, lập tổng lớp $z_j = \sum_{g \in C_j} g$
3. trả về $z_1, \dots, z_r$
:::

Phương thức `Center` của `examples/A6/wedderburn` làm theo thuật toán. Nó cũng kiểm tra rằng mỗi tổng lớp giao hoán với mọi $h \in G$, và rằng $r$ là số chiều của tâm, được tính như một hạng:

```go file=examples/A6/wedderburn/wedderburn.go region=center
var sums []Elem
for _, c := range g.Classes() {
    z := g.Zero()
    for _, a := range c {
        z[a].SetInt64(1) // the coefficients are constant on the class
    }
    for h := range g.Elems {
        if !Equal(g.Prod(g.Basis(h), z), g.Prod(z, g.Basis(h))) {
            panic("wedderburn: a class sum is not central")
        }
    }
    sums = append(sums, z)
}
if g.CenterDim() != len(sums) {
    panic("wedderburn: the center has the wrong dimension")
}
return sums
```

Với một nhóm abel $G = C_{n_1} \times \dots \times C_{n_k}$, vành $\mathbb{Q}[G]$ giao hoán, nên mọi nhân tử của nó đều là trường. Mỗi nhân tử $K$ được sinh bởi ảnh của $G$, một nhóm con hữu hạn của $K^\times$. Nhóm con này là cyclic (@prop:fab-field-cyclic), giả sử có cấp $d$, nên $K = \mathbb{Q}(\zeta)$ với một căn nguyên thủy bậc $d$ của đơn vị $\zeta \in K$. Vì $\Phi_d$ bất khả quy (@thm:cycl-irreducible), $K \cong \mathbb{Q}(\zeta_d)$. Hãy đếm các đồng cấu vành $\mathbb{Q}[G] \to \mathbb{C}$. Chúng là các đồng cấu nhóm $G \to \mathbb{C}^\times$, gửi mỗi phần tử sinh của $C_{n_i}$ thành một căn bậc $n_i$ của đơn vị. Vậy chúng tạo thành một nhóm đẳng cấu với $G$, và số đồng cấu có ảnh cấp $d$ bằng số phần tử cấp $d$. Mặt khác, mỗi đồng cấu như vậy phân tích qua đúng một trường $\mathbb{Q}(\zeta_d)$, trường này có $\varphi(d)$ phép nhúng vào $\mathbb{C}$. Vậy $\mathbb{Q}(\zeta_d)$ xuất hiện $a_d$ lần, trong đó $a_d \varphi(d)$ là số phần tử cấp $d$ trong $G$.

::: algorithm alg:artw-blocks (Các khối của các đại số nhóm nhỏ) {lean="none: chứng minh cần phép tách đại số nhóm hữu tỉ của một nhóm cyclic theo các đa thức chia đường tròn, một lập luận dài mà Lean chưa có"}
Đầu vào: một nhóm abel $G = C_{n_1} \times \dots \times C_{n_k}$, hoặc $G = S_3$. Đầu ra: các nhân tử của $\mathbb{Q}[G]$.

1. nếu $G$ abel: với mỗi $d$, đặt $a_d$ là số phần tử cấp $d$ chia cho $\varphi(d)$, và trả về các nhân tử $\mathbb{Q}(\zeta_d)^{a_d}$
2. nếu $G = S_3$: lập $e_1 = \tfrac{1}{6} \sum_g g$, $e_2 = \tfrac{1}{6} \sum_g \operatorname{sgn}(g) g$ và $e_3 = 1 - e_1 - e_2$, và trả về các khối $\mathbb{Q}[S_3] e_i$
3. kiểm tra kết quả: với $G$ abel, $a_d$ cũng là số nhóm con cyclic cấp $d$, vì mỗi nhóm con như vậy có $\varphi(d)$ phần tử sinh; với $G = S_3$, tổng các số chiều bằng $|G|$
:::

Hàm `AbelianQ` thực hiện bước 1. Với $C_3 \times C_3$, nó trả về $\mathbb{Q} \times \mathbb{Q}(\zeta_3)^4$, vì có $8$ phần tử cấp $3$ và $\varphi(3) = 2$. Ở bước 3, nó đếm riêng các nhóm con cyclic và so sánh hai danh sách đã sắp xếp của các bậc $\varphi(d)$. `CyclicQ` so sánh các bậc đã sắp xếp với các bậc nhận được từ `Dims` của `examples/A6/semisimple`.

```go file=examples/A6/wedderburn/wedderburn.go region=abelian
order := 1
for _, n := range ns {
    order *= n
}
count := map[int]int{} // count[d] = the number of elements of order d
for x := range order {
    count[elemOrder(x, ns)]++
}
blocks := map[int]int{}
for d, c := range count {
    if c%phi(d) != 0 {
        panic("wedderburn: phi(d) does not divide the count")
    }
    blocks[d] = c / phi(d)
}
err := sameDegrees(degrees(blocks), degrees(cyclicSubgroups(ns)))
if err != nil {
    panic(err)
}
return blocks
```

Hàm `S3Blocks` thực hiện bước 2. Nó kiểm tra rằng các $e_i$ là các lũy đẳng tâm trực giao, và nó tìm các số chiều $1, 1, 4$ của các khối dưới dạng các hạng:

```go file=examples/A6/wedderburn/wedderburn.go region=s3
e[0], e[1], e[2] = g.Zero(), g.Zero(), g.Basis(0)
for a, p := range g.Elems {
    e[0][a].SetFrac64(1, 6)
    e[1][a].SetFrac64(int64(sign(p)), 6)
}
for a := range e[2] {
    e[2][a].Sub(e[2][a], new(big.Rat).Add(e[0][a], e[1][a]))
}
total := 0
for i := range 3 {
    for j := range 3 {
        want := g.Zero()
        if i == j {
            want = e[i]
        }
        if !Equal(g.Prod(e[i], e[j]), want) {
            panic("wedderburn: the idempotents are not orthogonal")
        }
    }
    for h := range g.Elems {
        if !Equal(g.Prod(g.Basis(h), e[i]), g.Prod(e[i], g.Basis(h))) {
            panic("wedderburn: an idempotent is not central")
        }
    }
    dims[i] = g.LeftRank(e[i])
    total += dims[i]
}
if dims != [3]int{1, 1, 4} || total != g.Order() {
    panic("wedderburn: the blocks of Q[S_3] are not 1, 1, 4")
}
return e, dims
```

::: check chk:artw-group-algebras
1. Viết $\mathbb{Q}[C_8]$ và $\mathbb{R}[C_8]$ thành tích của các trường.
2. Một nhóm cấp $10$ với $\mathbb{C}[G] \cong \mathbb{C}^2 \times M_2(\mathbb{C})^2$ có bao nhiêu lớp liên hợp? $G$ có abel không?
3. Vì sao không có nhóm cấp $12$ nào có đúng $2$ lớp liên hợp?
:::
