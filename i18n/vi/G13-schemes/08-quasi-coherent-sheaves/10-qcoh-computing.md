---
title: "Tính hạng bằng máy"
source: content/G13-schemes/08-quasi-coherent-sheaves/10-qcoh-computing.md
source_hash: "5d723f2d"
translator: agent
reviewed_by: ""
---

## Hạng từ một ma trận

Cho $A$ là một vành và $M$ là một $A$-môđun trình bày hữu hạn, đối hạt nhân của một ma trận $\Phi$ với $n$ hàng và $m$ cột. Vậy $A^m \to A^n \to M \to 0$ là khớp. Tích tensor với $\kappa(x)$ là khớp phải. Gọi $\Phi(x)$ là ma trận gồm các giá trị của các phần tử tại $x$. Khi đó
$$ \operatorname{rk}_x \widetilde{M} = n - \operatorname{rank}\Phi(x) . $$ {#eq:qcoh-rank-matrix}
Một ma trận trên một trường có hạng nhỏ hơn $s$ đúng khi mọi định thức con cấp $s$ của nó là $0$. Vậy tập các điểm với $\operatorname{rk}_x\widetilde{M} \ge r$ là tập đóng mà trên đó mọi định thức con cấp $n - r + 1$ của $\Phi$ triệt tiêu. Đây lại là @thm:qcoh-semicontinuous, bây giờ cùng với các phương trình. Iđêan do các định thức con này sinh ra là iđêan Fitting của A7 (@prop:lclz-fitting-generators), và nó không phụ thuộc vào ma trận. Các *tầng*, tức là các tập với $\operatorname{rk}_x\widetilde{M} = r$, là đóng địa phương.

::: algorithm alg:qcoh-rank (Hạng tại các điểm hữu tỉ)
*Đầu vào:* một số nguyên tố $p$ và một ma trận $\Phi$ trên $\mathbb{F}_p[x, y]$ với $n$ hàng. *Đầu ra:* với mỗi $r$, các điểm của $\mathbb{F}_p^2$ mà tại đó đối hạt nhân của $\Phi$ có hạng $r$.

1. Với mỗi điểm $v$ trong $p^2$ điểm, tính ma trận $\Phi(v)$ trên $\mathbb{F}_p$.
2. Tìm hạng của nó bằng phép rút gọn hàng, và đặt $v$ vào danh sách ứng với số $n - \operatorname{rank}\Phi(v)$.
:::

*Vì sao thuật toán đúng.* Đây là @eq:qcoh-rank-matrix, vì trường thặng dư của một điểm hữu tỉ là $\mathbb{F}_p$.

```go file=examples/G13/modules/modules.go region=rank
// Strata returns for each r the points (x, y) of the plane over F_p where the cokernel of phi has the rank r.
func Strata(phi [][]Poly, p int) [][][2]int {
    n := len(phi)
    out := make([][][2]int, n+1)
    for x := range p {
        for y := range p {
            var a [][]int
            for _, row := range phi {
                var v []int
                for _, f := range row {
                    v = append(v, f.value([3]int{x, y}, p))
                }
                a = append(a, v)
            }
            r := n - Rank(a, p)
            out[r] = append(out[r], [2]int{x, y})
        }
    }
    return out
}
```

Với ma trận của @eq:qcoh-opening-presentation, chương trình tìm được hạng $2$ tại một điểm và hạng $1$ tại $p^2 - 1$ điểm còn lại.

::: example ex:qcoh-strata (Một ma trận tuần hoàn)
Gọi $M$ là đối hạt nhân của
$$ \Phi = \begin{pmatrix} x & y & 1 \\ y & 1 & x \\ 1 & x & y \end{pmatrix}, \qquad \det\Phi = -(x + y + 1)(x^2 + y^2 + 1 - xy - x - y) . $$
Giá của $M$ là đường cong $\det\Phi = 0$. Các định thức con cấp $2$ cho biết hạng ít nhất là $2$ ở đâu: trong số đó có $x - y^2$ và $y - x^2$, sai khác một dấu. Vậy một điểm như vậy có $x = y^2$ và $y = x^2$, và $xy - 1$ cũng là một định thức con. Điều này cho $x^3 = 1$ và $y = x^2$. Ngược lại, tại một điểm như vậy, ba hàng là các bội của $(1, x, x^2)$, nên hạng của $M$ là $2$ ở đó.

Trên $\mathbb{F}_5$, nghiệm duy nhất của $x^3 = 1$ là $1$. Kết quả của chương trình được vẽ trong @fig:qcoh-strata: hạng là $0$ tại $19$ điểm, là $1$ tại $5$ điểm và là $2$ tại $(1, 1)$. Trên $\mathbb{F}_7$, các nghiệm là $1$, $2$ và $4$, và có ba điểm với hạng $2$.
:::

::: figure fig:qcoh-strata {fig=g13-qcoh-strata width=0.8}
Hạng của đối hạt nhân của ma trận $\Phi$ trong @ex:qcoh-strata tại $25$ điểm của mặt phẳng trên $\mathbb{F}_5$. Năm điểm có hạng $1$ nằm trên đường thẳng $x + y + 1 = 0$. Điểm $(1, 1)$ có hạng $2$.
:::

Hình vẽ che khuất một phần của giá. Nhân tử thứ hai của $\det\Phi$ là tích của hai đường thẳng $x + \omega y + \omega^2 = 0$ với các nghiệm $\omega \in \mathbb{F}_{25}$ của $\omega^2 + \omega + 1 = 0$. Chúng cắt nhau tại $(1, 1)$, và đây là điểm duy nhất của chúng trên $\mathbb{F}_5$. Vậy điểm $(1, 1)$ không cô lập trong giá.

## Các số chiều của một môđun phân bậc

Với một môđun phân bậc hữu hạn sinh trên $S = k[x_0, \dots, x_n]$, mỗi phần $M_d$ là một không gian vectơ có số chiều hữu hạn. Gọi $M$ là đối hạt nhân của $\Phi : \bigoplus_j S(-b_j) \to \bigoplus_i S(-a_i)$, như trong @cor:qcoh-graded-presentation.

::: algorithm alg:qcoh-degree (Số chiều trong một bậc)
*Đầu vào:* một trường $k$, các bậc $a_i$ và $b_j$, ma trận $\Phi$ với các phần tử $\Phi_{ij} \in S_{b_j - a_i}$, và $d \in \mathbb{Z}$. *Đầu ra:* số $\dim_k M_d$.

1. Liệt kê các cặp $(i, e)$ gồm một chỉ số $i$ và một đơn thức $e$ bậc $d - a_i$. Chúng là một cơ sở của $\bigoplus_i S(-a_i)_d$.
2. Với mỗi $j$ và mỗi đơn thức $e$ bậc $d - b_j$, viết vectơ $(e\,\Phi_{ij})_i$ trong cơ sở này.
3. Trả về số các cặp của bước 1 trừ đi hạng của các vectơ của bước 2.
:::

*Vì sao thuật toán đúng.* Phần bậc $d$ của một dãy khớp các môđun phân bậc là khớp. Vậy $M_d$ là đối hạt nhân của ánh xạ tuyến tính $\Phi_d$, và các vectơ của bước 2 là ảnh của một cơ sở. Hàm `Dim` trong `examples/G13/modules/` là thuật toán này trên $\mathbb{F}_p$ với $n \le 2$.

Với iđêan $I = (x_1, x_2)$ của một điểm trong mặt phẳng, $\dim I_d = \binom{d + 2}{2} - 1$ với $d \ge 1$, vì $S/I = k[x_0]$. Trong cách trình bày $S(-2) \to S(-1)^2 \to I \to 0$, như trong @eq:qcoh-koszul, ánh xạ thứ nhất là đơn ánh, vì $S$ là một miền nguyên. Vậy ta được $2\binom{d + 1}{2} - \binom{d}{2}$, đúng bằng số ấy. Chương trình tìm được $0, 2, 5, 9, 14, 20, 27$ với $d = 0, \dots, 6$.

::: check chk:qcoh-computing
1. Tìm các tầng của đối hạt nhân của ma trận $\begin{pmatrix} x & 0 \\ 0 & y \end{pmatrix}$ trên $k[x, y]$, và số các điểm của chúng trên $\mathbb{F}_p$.
2. Cho $\Phi$ có $n$ hàng và $m < n$ cột. Hạng nhỏ nhất có thể có của đối hạt nhân tại một điểm là bao nhiêu?
3. Cho $M = S/(x_0^2, x_1)$ trên $\mathbb{P}^1$. Tìm $\dim M_d$ với mọi $d$ bằng @alg:qcoh-degree hoặc bằng tay. Bó $\widetilde{M}$ là bó nào?
4. Đối hạt nhân của $\Phi$ có hạng $1$ tại mọi điểm của $\mathbb{F}_p^2$. Có suy ra được rằng bó của nó là tự do địa phương trên mặt phẳng không?
:::
