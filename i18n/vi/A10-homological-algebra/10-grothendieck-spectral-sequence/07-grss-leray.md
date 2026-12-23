---
title: "Ánh xạ liên tục và phủ mở"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/07-grss-leray.md
source_hash: "6dd3df96"
translator: agent
reviewed_by: ""
---

## Dãy phổ của một ánh xạ

Cho $f\colon X \to Y$ là một ánh xạ liên tục. Ảnh trực tiếp $f_\ast\mathcal{F}$ của một bó $\mathcal{F}$ trên $X$ có $f_\ast\mathcal{F}(V) = \mathcal{F}(f^{-1}(V))$. Với $V = Y$, điều này nói rằng $\Gamma(Y, f_\ast\mathcal{F}) = \Gamma(X, \mathcal{F})$. Vậy một lần nữa, một hàm tử là một hợp thành.

::: theorem thm:grss-leray (Dãy phổ Leray) {lean="none: phát biểu dùng ảnh trực tiếp dẫn xuất của các bó, mà Mathlib không có"}
Cho $\mathcal{F}$ là một bó các nhóm abel trên $X$. Có một dãy phổ tự nhiên ở góc phần tư thứ nhất
$$ E_2^{p,q} = H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F}) , $$ {#eq:grss-leray}
và $R^qf_\ast\mathcal{F}$ là bó hóa của tiền bó $V \mapsto H^q(f^{-1}(V), \mathcal{F})$.
:::

::: proof
Hàm tử $f_\ast$ có hàm tử liên hợp trái $f^{-1}$, và hàm tử này là khớp, vì nó không thay đổi các thớ. Vậy $f_\ast$ là khớp trái và gửi các bó nội xạ đến các bó nội xạ (@prop:resl-adjoint). Bây giờ dùng @thm:grss-grothendieck.

Cho $\mathcal{F} \to \mathcal{I}$ là một giải thức nội xạ. Bó đối đồng điều $R^qf_\ast\mathcal{F}$ của $f_\ast\mathcal{I}$ là bó hóa của tiền bó gửi $V$ đến đối đồng điều của $\mathcal{I}(f^{-1}(V))$ ở bậc $q$. Các bó nội xạ là bó nhão, nên đối đồng điều này là $H^q(f^{-1}(V), \mathcal{F})$ theo @thm:drvf-flasque.
:::

Trong **dãy phổ Leray**, thớ của bó $R^qf_\ast\mathcal{F}$ tại $y$ là giới hạn thuận của các nhóm $H^q(f^{-1}(V), \mathcal{F})$ trên các lân cận $V$ của $y$. Vậy nó nói đối đồng điều ở gần thớ của ánh xạ thay đổi thế nào theo $y$ (@fig:grss-fibers).

::: figure fig:grss-fibers {fig=a10-grss-fibers width=0.95}
Hàm độ cao từ một mặt cầu đến một đoạn thẳng, với độ cao được vẽ từ trái sang phải. Trên một điểm trong, thớ là một đường tròn, và trên một đầu mút, nó là một điểm. Bên dưới: các thớ của các bó $f_\ast\mathbb{Z}$ và $R^1f_\ast\mathbb{Z}$.
:::

::: example ex:grss-maps (Một mặt cầu và một phủ hai lá)
*Hàm độ cao.* Cho $f\colon S^2 \to Y = [-1, 1]$ gửi một điểm đến tọa độ cuối của nó, và cho $\mathcal{F} = \mathbb{Z}$. Với một khoảng nhỏ $V$, tập $f^{-1}(V)$ là một đĩa nếu $V$ chứa một đầu mút của $Y$, và là một hình vành khăn mở nếu không. Ta dùng việc một đĩa có đối đồng điều của một điểm và một hình vành khăn có đối đồng điều của một đường tròn, như trong tôpô đại số. Vậy $f_\ast\mathbb{Z} = \mathbb{Z}$. Bó $R^1f_\ast\mathbb{Z}$ có thớ $\mathbb{Z}$ trên $U = (-1, 1)$ và $0$ tại hai đầu mút, và nó là $j_!\mathbb{Z}$ với phép nhúng $j\colon U \to Y$. Thật vậy, trên $U$ nó là hằng địa phương, nên nó là hằng trên khoảng này. Các $R^qf_\ast\mathbb{Z}$ khác bằng $0$. Theo @thm:drvf-interval, hàng $q = 0$ là $\mathbb{Z}$ tại $p = 0$. Theo @exr:drvf-extension-by-zero, hàng $q = 1$ là $\mathbb{Z}$ tại $p = 1$. Vậy
$$ H^0(S^2, \mathbb{Z}) = \mathbb{Z} , \qquad H^1(S^2, \mathbb{Z}) = 0 , \qquad H^2(S^2, \mathbb{Z}) = \mathbb{Z} . $$

*Phủ hai lá.* Cho $f\colon S^1 \to S^1$ là $z \mapsto z^2$. Một cung nhỏ có nghịch ảnh là hai cung rời nhau, nên $R^qf_\ast\mathbb{Z} = 0$ với $q > 0$. Do đó $H^n(S^1, f_\ast\mathbb{Z}) \cong H^n(S^1, \mathbb{Z})$. Các thớ của $f_\ast\mathbb{Z}$ là $\mathbb{Z}^2$, nhưng bó này không phải là bó hằng $\mathbb{Z}^2$, vì nhóm các lát cắt toàn cục của nó là $\mathbb{Z}$. Một vòng đi quanh đường tròn đổi chỗ hai cung.
:::

## Phức Čech

Bây giờ cho $\mathcal{U} = (U_i)_{i \in S}$ là một phủ mở của $X$ với tập chỉ số $S$ được sắp thứ tự toàn phần. Ta viết $U_{i_0 \dots i_p} = U_{i_0} \cap \dots \cap U_{i_p}$. **Phức Čech** của $\mathcal{U}$ với giá trị trong một tiền bó $\mathcal{G}$ là
$$ \check{C}^p(\mathcal{U}, \mathcal{G}) = \prod_{i_0 < \dots < i_p} \mathcal{G}(U_{i_0 \dots i_p}) , \qquad (dc)_{i_0 \dots i_{p+1}} = \sum_{k=0}^{p+1} (-1)^k \, c_{i_0 \dots \widehat{i_k} \dots i_{p+1}} \big|_{U_{i_0 \dots i_{p+1}}} . $$ {#eq:grss-cech}
Dấu mũ có nghĩa là chỉ số đó bị bỏ đi. Đối đồng điều của phức này là $\check{H}^p(\mathcal{U}, \mathcal{G})$. Với một bó $\mathcal{F}$, tiên đề dán nói rằng $\check{H}^0(\mathcal{U}, \mathcal{F}) = \mathcal{F}(X)$. Cho $\mathcal{H}^q(\mathcal{F})$ là tiền bó $V \mapsto H^q(V, \mathcal{F})$.

::: theorem thm:grss-cech (Từ Čech đến các hàm tử dẫn xuất) {lean="none: Mathlib không có sự so sánh đối đồng điều Čech với đối đồng điều bó"}
Cho $\mathcal{F}$ là một bó các nhóm abel trên $X$ và $\mathcal{U}$ là một phủ mở.

1. Nếu $\mathcal{F}$ là bó nhão, thì $\check{H}^p(\mathcal{U}, \mathcal{F}) = 0$ với $p > 0$.
2. Có một dãy phổ tự nhiên ở góc phần tư thứ nhất
$$ E_2^{p,q} = \check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F})) \Rightarrow H^{p+q}(X, \mathcal{F}) . $$ {#eq:grss-cech-spectral}
:::

::: proof
*Phần 1.* Với $V \subseteq X$ mở, cho $\mathcal{C}^p(V)$ là nhóm $\check{C}^p$ của phủ của $V$ bởi các tập $U_i \cap V$. Khi đó $\mathcal{C}^p$ là một bó, và nó là tích của các ảnh trực tiếp của các bó $\mathcal{F}|_{U_{i_0 \dots i_p}}$. Nếu $\mathcal{F}$ là bó nhão, thì mỗi nhân tử cũng vậy, và $\mathcal{C}^p$ cũng vậy.

Ta chỉ ra rằng $0 \to \mathcal{F} \to \mathcal{C}^0 \to \mathcal{C}^1 \to \cdots$ là khớp. Cho $V \subseteq U_j$ với một $j$ nào đó. Đặt $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$, trong đó $c$ được mở rộng lên mọi dãy chỉ số như một hàm thay phiên. Điều này có nghĩa vì $V \cap U_j = V$. Một phép tính trực tiếp cho $dh + hd = 1$ trên các lát cắt trên $V$, với $h\colon \mathcal{C}^0(V) \to \mathcal{F}(V)$ là thành phần $c_j$. Vậy dãy là khớp trên mỗi $V$ như vậy. Các tập này là một cơ sở của tôpô, nên dãy các bó là khớp.

Theo @thm:drvf-flasque, phức $\mathcal{C}(X)$ có đối đồng điều $H^p(X, \mathcal{F})$, và đối đồng điều này bằng $0$ với $p > 0$.

*Phần 2.* Cho $\mathcal{F} \to \mathcal{I}$ là một giải thức nội xạ, và xét phức kép $K^{p,q} = \check{C}^p(\mathcal{U}, \mathcal{I}^q)$. Theo Phần 1, các hàng của nó chỉ có đối đồng điều tại $p = 0$, và ở đó nó là $\mathcal{I}^q(X)$. Vậy một trong hai dãy phổ của @thm:dbcx-double chỉ có một hàng, và $H^n(\operatorname{Tot}(K)) \cong H^n(X, \mathcal{F})$. Với dãy kia, ta lấy đối đồng điều của các cột trước. Các tích của các nhóm abel là khớp, nên cột $p$ có đối đồng điều $\prod H^q(U_{i_0 \dots i_p}, \mathcal{F}) = \check{C}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F}))$. Bước tiếp theo cho $\check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F}))$.
:::

Đây là **dãy phổ từ Čech đến hàm tử dẫn xuất**. Trường hợp tốt nhất của nó là một phủ bởi các tập không có đối đồng điều.

::: corollary cor:grss-leray-cover (Các phủ không có đối đồng điều) {lean="none: phát biểu dùng sự so sánh đối đồng điều Čech với đối đồng điều bó, mà Mathlib không có"}
Cho $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ với mọi $q > 0$ và mọi $i_0 < \dots < i_p$. Khi đó $\check{H}^p(\mathcal{U}, \mathcal{F}) \cong H^p(X, \mathcal{F})$ với mọi $p$.
:::

Với một phủ bởi hai tập, trang có hai cột $0$ và $1$, và ta được dãy Mayer-Vietoris của @thm:drvf-mayer-vietoris.

::: example ex:grss-three-arcs (Ba cung)
Phủ $S^1$ bởi ba cung mở sao cho mỗi hai cung gặp nhau trong một cung, và cả ba không có điểm chung nào (@fig:grss-cover). Theo @thm:drvf-interval, các cung không có đối đồng điều ở các bậc dương. Vậy phức Čech của bó hằng $\mathbb{Z}$ tính $H^\ast(S^1, \mathbb{Z})$. Nó là
$$ \mathbb{Z}^3 \to \mathbb{Z}^3 , \qquad (c_0, c_1, c_2) \mapsto (c_1 - c_0,\ c_2 - c_0,\ c_2 - c_1) $$
với các tọa độ $01$, $02$, $12$. Hạt nhân là $\mathbb{Z}$. Ảnh là tập mọi $(u, v, w)$ với $u - v + w = 0$, nên đối hạt nhân là $\mathbb{Z}$. Đây lại là @prop:drvf-circle. Phức này là phức đối xích của một tam giác không có phần trong.
:::

::: figure fig:grss-cover {fig=a10-grss-cover width=0.95}
Trái: ba cung phủ một đường tròn. Phải: mỗi cung là một đỉnh của một tam giác, và mỗi phần chung là một cạnh. Ba cung không có điểm chung nào, nên tam giác không được tô kín.
:::

Nếu mọi giao khác rỗng đều liên thông, phức Čech của một bó hằng chỉ phụ thuộc vào danh sách các giao khác rỗng, tức là *thần kinh* của phủ. Hàm `Nerve` xây dựng phức này từ các giao cực đại.

```go file=examples/A10/grss/cech.go region=nerve
func Nerve(n int, facets []uint) chcx.Complex {
    basis := make([][]uint, n) // basis[p]: the sets of p+1 indices
    number := map[uint]int{}
    for s := uint(1); s < 1<<n; s++ {
        for _, f := range facets {
            if s&^f == 0 {
                p := bits.OnesCount(s) - 1
                number[s] = len(basis[p])
                basis[p] = append(basis[p], s)
                break
            }
        }
    }
    c := chcx.Complex{Dims: []int{len(basis[0])}}
    for p := 1; p < n && len(basis[p]) > 0; p++ {
        d := chcx.Zero(len(basis[p]), len(basis[p-1]))
        for row, s := range basis[p] {
            sign := int64(1)
            for rest := s; rest != 0; rest &= rest - 1 {
                i := rest & -rest // the next index of s
                d[row][number[s&^i]] = sign
                sign = -sign
            }
        }
        c.Dims = append(c.Dims, len(basis[p]))
        c.Diff = append(c.Diff, d)
    }
    return c
}
```

Với bốn tập của một phủ của $S^2$ gặp nhau như các mặt của một tứ diện, hàm trả về một phức có đối đồng điều là $\mathbb{Z}$, $0$, $\mathbb{Z}$.

## Nhóm đối đồng điều thứ nhất

Các nhóm Čech của một phủ có thể quá nhỏ. Với một bó $\mathcal{F}$, năm số hạng của @eq:grss-cech-spectral bắt đầu bằng
$$ 0 \to \check{H}^1(\mathcal{U}, \mathcal{F}) \to H^1(X, \mathcal{F}) \to \check{H}^0(\mathcal{U}, \mathcal{H}^1(\mathcal{F})) \subseteq \prod_i H^1(U_i, \mathcal{F}) . $$ {#eq:grss-cech-h1}
Vậy $\check{H}^1(\mathcal{U}, \mathcal{F})$ gồm các lớp trở thành $0$ trên mỗi $U_i$.

::: proposition prop:grss-cech-h1 (Các lớp Čech ở bậc một) {lean="none: phát biểu dùng sự so sánh đối đồng điều Čech với đối đồng điều bó, mà Mathlib không có"}
$H^1(X, \mathcal{F})$ là hợp của các nhóm con $\check{H}^1(\mathcal{U}, \mathcal{F})$ trên mọi phủ mở $\mathcal{U}$. Nó là giới hạn thuận của các nhóm này theo phép làm mịn phủ.
:::

Chứng minh là @exr:grss-cech-h1. Ở các bậc cao hơn, giới hạn thuận có thể khác $H^n(X, \mathcal{F})$, nhưng với các không gian Hausdorff paracompact, hai nhóm trùng nhau ở mọi bậc [@godement1958].

::: check chk:grss-leray
1. Cho $Y$ là một điểm. @eq:grss-leray nói gì?
2. Cho $i\colon Z \to X$ là phép nhúng của một tập con đóng. Chỉ ra rằng $R^qi_\ast = 0$ với $q > 0$. Phát biểu nào của Chương 4 suy ra từ đó?
3. Cho phủ gồm một tập, $U_0 = X$. $\check{H}^p(\mathcal{U}, \mathcal{F})$ và @eq:grss-cech-spectral là gì?
:::
