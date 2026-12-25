---
title: "Tính các dạng Killing"
source: content/A9-lie-algebras/04-killing-form/03-kill-computing.md
source_hash: "a3a7ce69"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là một trường bất kỳ, và ta nêu đặc số của nó ở những chỗ cần đến.

## Đại số tuyến tính tổng quát

::: lemma lem:kill-sandwich (Vết của một tích hai phía) {lean="none: a trace computation over the basis of matrix units; Mathlib does not state the trace of the maps z to azb and z to azᵀb"}
Cho $a$ và $b$ là các ma trận $n \times n$ trên $k$. Ánh xạ tuyến tính $z \mapsto azb$ trên các ma trận $n \times n$ có vết $\operatorname{tr} a \operatorname{tr} b$. Ánh xạ $z \mapsto az^{\mathsf T}b$ có vết $\operatorname{tr}(ab^{\mathsf T})$.
:::

::: proof
Vết của một ánh xạ tuyến tính là tổng, trên một cơ sở, của hệ số của mỗi vectơ cơ sở trong ảnh của chính nó. Cơ sở là $E_{ij}$. Phần tử $(i, j)$ của $aE_{ij}b$ là $a_{ii}b_{jj}$, và tổng theo $i$ và $j$ là $\operatorname{tr} a \operatorname{tr} b$. Phần tử $(i, j)$ của $aE_{ji}b$ là $a_{ij}b_{ij}$, và tổng là $\sum_{i,j} a_{ij}b_{ij} = \operatorname{tr}(ab^{\mathsf T})$.
:::

::: proposition prop:kill-sl-n (Các dạng Killing của $\mathfrak{gl}_n$ và $\mathfrak{sl}_n$) {lean="none: a computation of the Killing form in a basis; Mathlib does not state the Killing form of gl n or sl n"}
Cho $k$ là một trường bất kỳ.

1. Trên $\mathfrak{gl}_n$, $\kappa(x, y) = 2n\operatorname{tr}(xy) - 2\operatorname{tr} x \operatorname{tr} y$.
2. Trên $\mathfrak{sl}_n$, $\kappa(x, y) = 2n\operatorname{tr}(xy)$.
:::

::: proof
Với $z \in \mathfrak{gl}_n$,
$$ \operatorname{ad} x \operatorname{ad} y \, z = x(yz - zy) - (yz - zy)x = xyz - xzy - yzx + zyx . $$
Theo @lem:kill-sandwich bốn số hạng có các vết $n\operatorname{tr}(xy)$, $\operatorname{tr} x \operatorname{tr} y$, $\operatorname{tr} y \operatorname{tr} x$ và $n\operatorname{tr}(yx)$. Với các dấu, đây là phần 1. Bây giờ $\mathfrak{sl}_n$ là một iđêan của $\mathfrak{gl}_n$, nên theo @prop:kill-ideal-restriction dạng Killing của nó là thu hẹp của dạng ở phần 1, trong đó vết của $x$ và của $y$ bằng $0$.
:::

Phần 1 cho thấy ma trận đơn vị nằm trong căn trên $\mathfrak{gl}_n$: $\kappa(I, y) = 2n\operatorname{tr} y - 2n\operatorname{tr} y = 0$. Trên $\mathfrak{gl}_2$, ngoài đặc số $2$, dạng có hạng $3$, và căn của nó là đường thẳng của $I$ (@fig:kill-gl2).

::: figure fig:kill-gl2 {fig=a9-kill-gl2 width=0.85}
Dạng Killing của $\mathfrak{gl}_2$ trên $\mathbb{R}$. Trái: ma trận của nó trong cơ sở $E_{11}$, $E_{12}$, $E_{21}$, $E_{22}$, với sáu phần tử khác không được tô đậm. Phải: mặt phẳng của các ma trận chéo $\operatorname{diag}(a, d)$, ở đó $\kappa(x, x) = 2(a - d)^2$. Đường đậm là căn, đường thẳng của ma trận đơn vị. Trên mỗi đường mảnh trong hai đường $a - d = 1$ và $a - d = -1$, $\kappa(x, x) = 2$.
:::

::: example ex:kill-sl3 (Dạng Killing của $\mathfrak{sl}_3$)
Trên $\mathfrak{sl}_3$, $\kappa(x, y) = 6\operatorname{tr}(xy)$. Ta dùng cơ sở gồm sáu $E_{ij}$ với $i \neq j$, và $h_1 = E_{11} - E_{22}$, $h_2 = E_{22} - E_{33}$. Khi đó $\kappa(E_{ij}, E_{ji}) = 6$, $\kappa(h_1, h_1) = \kappa(h_2, h_2) = 12$ và $\kappa(h_1, h_2) = -6$. Các giá trị khác bằng $0$. Vậy ma trận có ba khối cho các cặp $E_{ij}$, $E_{ji}$ và một khối cho $h_1$, $h_2$ (@fig:kill-gram-sl3), và
$$ \det = \begin{vmatrix} 0 & 6 \\ 6 & 0 \end{vmatrix}^3 \begin{vmatrix} 12 & -6 \\ -6 & 12 \end{vmatrix} = (-36)^3 \cdot 108 = -5038848 = -3 \cdot 6^8 . $$
Vậy $\kappa$ không suy biến khi và chỉ khi đặc số của $k$ khác $2$ và khác $3$.
:::

::: figure fig:kill-gram-sl3 {fig=a9-kill-gram-sl3 width=0.55}
Ma trận $8 \times 8$ của $\kappa$ trên $\mathfrak{sl}_3$ trong cơ sở $E_{12}$, $E_{13}$, $E_{21}$, $E_{23}$, $E_{31}$, $E_{32}$, $h_1$, $h_2$. Mười phần tử khác không được tô đậm và in ra, còn $54$ phần tử kia bằng $0$.
:::

## Các đại số trực giao và symplectic

Viết $\mathfrak{so}_n$ cho các ma trận phản đối xứng $n \times n$, và $\mathfrak{sp}_{2n}$ cho các ma trận $2n \times 2n$ $x$ với $x^{\mathsf T}J + Jx = 0$. Ở đây $J$ có các khối $0$, $I_n$ ở các hàng trên và $-I_n$, $0$ ở các hàng dưới. Vậy $J^{\mathsf T} = -J = J^{-1}$.

::: proposition prop:kill-classical (Các dạng Killing của $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$) {lean="none: a computation of the Killing forms of so n and sp 2n in a basis; Mathlib does not state them"}
Cho đặc số của $k$ khác $2$.

1. Trên $\mathfrak{so}_n$, $\kappa(x, y) = (n - 2)\operatorname{tr}(xy)$.
2. Trên $\mathfrak{sp}_{2n}$, $\kappa(x, y) = (2n + 2)\operatorname{tr}(xy)$.
:::

::: proof
Cho $N$ là cỡ của các ma trận, nên $N = n$ trong phần 1 và $N = 2n$ trong phần 2. Đặt $\sigma(z) = -z^{\mathsf T}$ trong phần 1 và $\sigma(z) = Jz^{\mathsf T}J$ trong phần 2. Khi đó $\sigma$ tuyến tính và $\sigma(\sigma(z)) = z$, do $J^{\mathsf T} = -J$ và $J^2 = -I$. Đại số $L$ của mỗi phần là không gian các $z$ với $\sigma(z) = z$: nhân $z^{\mathsf T}J = -Jz$ với $J$ từ bên trái.

Cho $x, y \in L$ và cho $T$ là ánh xạ $\operatorname{ad} x \operatorname{ad} y$ trên toàn bộ $\mathfrak{gl}_N$. Ánh xạ $P = \tfrac12(\mathrm{id} + \sigma)$ đưa $\mathfrak{gl}_N$ lên $L$ và là ánh xạ đồng nhất trên $L$. Vậy $TP$ đưa $\mathfrak{gl}_N$ vào $L$ và trùng với $T$ trên $L$, và
$$ \kappa_L(x, y) = \operatorname{tr}(T|_L) = \operatorname{tr}(TP) = \tfrac12\operatorname{tr} T + \tfrac12\operatorname{tr}(T\sigma) . $$
Một phần tử của $L$ có vết $0$, vì $\operatorname{tr} \sigma(z) = -\operatorname{tr} z$. Trong phần 2 điều này dùng $\operatorname{tr}(Jz^{\mathsf T}J) = \operatorname{tr}(z^{\mathsf T}J^2)$. Vậy $\operatorname{tr} T = 2N\operatorname{tr}(xy)$ theo @prop:kill-sl-n.

Trong phần 1, $T\sigma(z) = -xyz^{\mathsf T} + xz^{\mathsf T}y + yz^{\mathsf T}x - z^{\mathsf T}yx$. Theo @lem:kill-sandwich vết của nó là $-\operatorname{tr}(xy) + \operatorname{tr}(xy^{\mathsf T}) + \operatorname{tr}(yx^{\mathsf T}) - \operatorname{tr}((yx)^{\mathsf T})$. Với $x^{\mathsf T} = -x$ và $y^{\mathsf T} = -y$ đây là $-4\operatorname{tr}(xy)$. Vậy $\kappa_L(x, y) = \tfrac12(2n - 4)\operatorname{tr}(xy)$.

Trong phần 2, $T\sigma(z) = xyJz^{\mathsf T}J - xJz^{\mathsf T}Jy - yJz^{\mathsf T}Jx + Jz^{\mathsf T}Jyx$. Số hạng thứ nhất có vết $\operatorname{tr}(xyJJ^{\mathsf T}) = \operatorname{tr}(xy)$. Số hạng thứ hai có vết $-\operatorname{tr}(xJ(Jy)^{\mathsf T}) = -\operatorname{tr}(xJy^{\mathsf T}J^{\mathsf T}) = \operatorname{tr}(xJy^{\mathsf T}J) = \operatorname{tr}(xy)$, và số hạng thứ ba có vết $\operatorname{tr}(yx)$ theo cùng cách. Số hạng thứ tư có vết $\operatorname{tr}(J(Jyx)^{\mathsf T}) = \operatorname{tr}((yx)^{\mathsf T}J^{\mathsf T}J) = \operatorname{tr}(yx)$. Tổng là $4\operatorname{tr}(xy)$, và $\kappa_L(x, y) = \tfrac12(4n + 4)\operatorname{tr}(xy)$.
:::

Các hằng số của ba họ nằm trong @fig:kill-constants. Với $n = 2$ hằng số của $\mathfrak{so}_n$ bằng $0$, vì $\mathfrak{so}_2$ là abel. Trên $\mathfrak{so}_3$, với $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$ và $[e_3, e_1] = e_2$, @exr:kill-so3 tìm ra $\kappa(u, v) = -2\, u \cdot v$, với định thức $-8$.

::: figure fig:kill-constants {fig=a9-kill-constants width=0.8}
Các hằng số $c$ với $\kappa(x, y) = c\operatorname{tr}(xy)$, khi $n$ từ $2$ đến $6$: $2n$ cho $\mathfrak{sl}_n$, $n - 2$ cho $\mathfrak{so}_n$ và $2n + 2$ cho $\mathfrak{sp}_{2n}$. Mỗi hằng số được viết cạnh điểm của nó.
:::

## Dạng Killing từ các hằng số cấu trúc

Cho $x_1, \dots, x_d$ là một cơ sở của $L$ với $[x_i, x_j] = \sum_l c_{ij}^l x_l$. Hệ số của $x_a$ trong $\operatorname{ad} x_i \operatorname{ad} x_j \, x_a$ là $\sum_b c_{ja}^b c_{ib}^a$. Lấy tổng theo $a$ ta được
$$ \kappa(x_i, x_j) = \sum_{a, b = 1}^{d} c_{ia}^{b}\, c_{jb}^{a}, $$ {#eq:kill-gram}
trong đó ta đã đổi tên $a$ và $b$ cho nhau.

::: algorithm alg:kill-gram (Ma trận của dạng Killing)
Đầu vào: các hằng số cấu trúc $c_{ij}^l$ của một đại số Lie với một cơ sở $x_1, \dots, x_d$. Đầu ra: ma trận $d \times d$ với các phần tử $\kappa(x_i, x_j)$.

1. với mỗi cặp $(i, j)$, bắt đầu với tổng $0$.
2. với mỗi cặp $(a, b)$, cộng $c_{ia}^{b} c_{jb}^{a}$ vào tổng.
3. trả về ma trận gồm các tổng.
:::

Gói Go chạy thuật toán này trên $\mathbb{Q}$, với `c[i][a][b]` cho $c_{ia}^{b}$.

```go file=examples/A9/killing/killing.go region=gram
t := new(big.Rat)
for i := range d {
    for j := range d {
        for a := range d {
            for b := range d { // the entry (a, b) of ad x_j times the entry (b, a) of ad x_i
                k[i][j].Add(k[i][j], t.Mul(c[i][a][b], c[j][b][a]))
            }
        }
    }
}
return k
```

Các phép kiểm thử của gói tìm ra các định thức $-128$ cho $\mathfrak{sl}_2$, $-5038848$ cho $\mathfrak{sl}_3$ và $-8$ cho $\mathfrak{so}_3$. Chúng cũng tìm ra $4096$ cho $\mathfrak{so}_4$ trong cơ sở gồm các $E_{ij} - E_{ji}$ với $i < j$.

::: check chk:kill-computing
1. Tìm $\kappa(h, h)$ trong $\mathfrak{sl}_n$ với $h = E_{11} - E_{22}$ và $n \ge 2$.
2. Với những $n \ge 1$ nào dạng Killing của $\mathfrak{sp}_{2n}$ trên $\mathbb{F}_5$ bằng $0$?
3. Dùng @eq:kill-gram để tìm $\kappa(x, x)$ trong đại số với cơ sở $x$, $y$ và $[x, y] = y$.
:::
