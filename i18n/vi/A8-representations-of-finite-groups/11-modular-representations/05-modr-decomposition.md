---
title: "Ma trận phân tích"
source: content/A8-representations-of-finite-groups/11-modular-representations/05-modr-decomposition.md
source_hash: "042cf04d"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $k \supseteq F$ là đóng đại số, và $S_1, \dots, S_l$ là các $k[G]$-môđun đơn, với các đặc trưng Brauer $\varphi_1, \dots, \varphi_l$. Theo @thm:modr-number-simples, $l$ là số lớp $p$-chính quy.

::: theorem thm:modr-brauer-basis (Các đặc trưng Brauer là một cơ sở) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Các hàm $\varphi_1, \dots, \varphi_l$ là một cơ sở của không gian các hàm lớp phức trên các phần tử $p$-chính quy của $G$.
:::

::: proof
Chúng độc lập tuyến tính theo @thm:modr-brauer-nesbitt, và không gian đó có số chiều $l$.
:::

Chứng minh dựa trên @thm:modr-brauer-nesbitt, mà ta chưa chứng minh.

## Ma trận D

::: definition def:modr-decomposition (Ma trận phân tích) {lean="none: định nghĩa đếm các nhân tử hợp thành của một phép rút gọn modulo p, mà Mathlib chưa có các số đếm như vậy cho biểu diễn, nên định nghĩa được để lại cho một lượt sau"}
Với $\chi \in \operatorname{Irr}(G)$, cho $d_{\chi j}$ là số lần $S_j$ là một nhân tử hợp thành của một rút gọn của $\chi$ modulo $p$. Khi đó **ma trận phân tích** của $G$ tại $p$ là $D = (d_{\chi j})$, với một hàng cho mỗi $\chi$ và một cột cho mỗi $S_j$.
:::

Theo @thm:modr-brauer-nesbitt, $d_{\chi j}$ không phụ thuộc vào phép rút gọn. Theo @prop:modr-reduction-character, nó được cho bởi phương trình
$$ \chi(g) = \sum_{j=1}^l d_{\chi j}\varphi_j(g) \qquad (g \text{ is } p\text{-regular}) . $$
Vậy một hàng của $D$ là thu hẹp của $\chi$ lên các lớp $p$-chính quy, viết theo cơ sở của @thm:modr-brauer-basis.

::: algorithm alg:modr-brauer (Các ma trận phân tích)
Đầu vào: các ma trận nguyên cho các phần tử sinh của $G$ trong một số biểu diễn, và một số nguyên tố $p$. Đầu ra: các đặc trưng Brauer của các nhân tử hợp thành modulo $p$, ma trận $D$, và ma trận $C$ của @sec:modr-cartan.

1. Rút gọn các ma trận modulo $p$ và tìm các nhân tử hợp thành bằng @alg:modr-spin. Bước này làm việc trên $\mathbb{F}_p$, nên nó cần mọi môđun đơn được định nghĩa trên $\mathbb{F}_p$. Điều này đúng với các nhóm đối xứng.
2. Với mỗi nhân tử và mỗi lớp $p$-chính quy, có cấp $e$, tính giá trị Brauer. Nếu $\Phi_d$ bất khả quy modulo $p$ với mọi $d \mid e$, các nghiệm của nó trong $F$ là các trị riêng có cấp $d$. Chúng được nâng lên thành mọi căn nguyên thủy bậc $d$ của đơn vị, mà tổng là $r_d(1)$ của @prop:bpq-primitive-sums.
3. Ghép các nhân tử có đặc trưng Brauer bằng nhau, tức là các môđun bằng nhau theo @thm:modr-brauer-nesbitt, và đếm chúng.
:::

Ở bước 2, cho $n_d$ là số chiều của hạt nhân của $\Phi_d(A)$, trong đó $A$ là ma trận của phần tử. Khi đó mỗi nghiệm của $\Phi_d$ là một trị riêng $n_d/\phi(d)$ lần, và giá trị Brauer là tổng các $r_d(1)n_d/\phi(d)$.

```go file=examples/A8/modular/modular.go region=brauer
for d := 1; d <= m; d++ {
    if m%d != 0 {
        continue
    }
    if orderMod(p, d) != totient(d) {
        return 0, false
    }
    f := cyclotomic(d)
    fa := make(fingroup.Mat, n) // Phi_d(a), by Horner's rule
    for i := range fa {
        fa[i] = make([]int, n)
    }
    for k := len(f) - 1; k >= 0; k-- {
        fa = fingroup.MulMod(fa, a, p)
        for i := range fa {
            fa[i][i] = mod(fa[i][i]+f[k], p)
        }
    }
    nd := n - rank(fa, p)
    val += mobius(d) * nd / totient(d)
}
```

Chương trình từ chối một lớp khi một $\Phi_d$ nào đó khả quy modulo $p$, như $\Phi_7$ modulo $2$. Với các nhóm dưới đây, điều này không xảy ra.

::: proposition prop:modr-small (Các ma trận phân tích nhỏ) {lean="none: phát biểu là một phép tính với một bảng đặc trưng cụ thể, được để lại cho một lượt sau"}
Với các đặc trưng xếp theo thứ tự $1, \operatorname{sgn}, \chi_2$ cho $S_3$ và $1, \operatorname{sgn}, \chi_2, \chi_3, \chi_3'$ cho $S_4$, như ở Chương 4, các ma trận là
$$ D_{S_3, 2} = \begin{pmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad D_{S_3, 3} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}, \quad D_{S_4, 2} = \begin{pmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 1 \\ 1 & 1 \\ 1 & 1 \end{pmatrix}, $$
và $D_{S_4, 3}$ có các hàng $(1, 0, 0, 0)$, $(0, 1, 0, 0)$, $(1, 1, 0, 0)$, $(0, 0, 1, 0)$ và $(0, 0, 0, 1)$.
:::

::: proof
Các môđun đơn là các môđun của @sec:modr-count. Với $S_3$ tại $p = 2$ và $S_4$ tại $p = 2$, lấy các lớp của $1$ và $(1\,2\,3)$. Môđun $V_0$ là rút gọn của dàn các vectơ có tổng $0$ trong $\mathbb{Z}^3$, nên $\varphi_{V_0}$ là $\chi_2$ của $S_3$ trên các lớp này, $(2, -1)$, và $\varphi_1 = (1, 1)$. Với $S_4$, ở đó $\chi_2 = (2, -1)$ và $\chi_3 = \chi_3' = (3, 0) = \varphi_1 + \varphi_{V_0}$. Với $S_3$ tại $p = 3$, lấy $1$ và $(1\,2)$: $\chi_2 = (2, 0) = \varphi_1 + \varphi_{\operatorname{sgn}}$. Với $S_4$ tại $p = 3$, $W$ là rút gọn của dàn các vectơ có tổng $0$ trong $\mathbb{Z}^4$, nên $\varphi_W = \chi_3$, và $\varphi_{W \otimes \operatorname{sgn}} = \chi_3'$, trên các lớp $p$-chính quy. Trên các lớp của $1$, $(1\,2)$, $(1\,2)(3\,4)$ và $(1\,2\,3\,4)$, ta có $\chi_2 = (2, 0, 2, 0) = \varphi_1 + \varphi_{\operatorname{sgn}}$.
:::

Các phép kiểm thử của gói tìm ra các ma trận này, và các ma trận của $S_5$ trong @exr:modr-specht. @fig:modr-decomposition vẽ hai ma trận của $S_4$.

::: figure fig:modr-decomposition {fig=a8-modr-decomposition width=0.9}
Các ma trận phân tích của $S_4$ tại $p = 2$ và $p = 3$, vẽ thành lưới ô. Một hàng là một đặc trưng, một cột là một môđun đơn, và một ô được tô là một phần tử bằng $1$.
:::

::: corollary cor:modr-coprime (Trường hợp nguyên tố cùng nhau) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Nếu $p \nmid |G|$ thì rút gọn của mỗi $\chi \in \operatorname{Irr}(G)$ là đơn, và $\chi \mapsto \bar\chi$ là một song ánh lên tập các môđun đơn. Vậy $D$ là ma trận đơn vị, với một thứ tự thích hợp của các cột.
:::

::: proof
Ở đây $k[G]$ là nửa đơn theo @thm:msk-maschke, nên $k[G] \cong \bigoplus_j S_j^{n_j}$ với $n_j = \dim S_j$ và $\sum_j n_j^2 = |G|$ (@cor:artw-closed). Hơn nữa $k[G]$ là rút gọn của dàn $R[G]$ của biểu diễn chính quy, có đặc trưng là $\sum_\chi \chi(1)\chi$. So sánh các đặc trưng Brauer, ta được $n_j = \sum_\chi d_{\chi j}\chi(1)$. Mỗi hàng của $D$ có một phần tử khác không. Vậy
$$ |G| = \sum_j n_j^2 \ge \sum_j\sum_\chi d_{\chi j}^2\chi(1)^2 \ge \sum_\chi \chi(1)^2 = |G| . $$
Đẳng thức buộc mỗi hàng có đúng một phần tử khác không, bằng $1$, và mỗi cột có nhiều nhất một phần tử khác không. Vì mọi lớp đều $p$-chính quy, $D$ là ma trận vuông, nên nó là một ma trận hoán vị.
:::

::: check chk:modr-decomposition
1. Hãy đọc ra số chiều của các môđun đơn của $S_4$ tại $p = 2$ từ cột đầu tiên của các đặc trưng và $D_{S_4, 2}$.
2. Vì sao tổng của mỗi hàng của $D$, có trọng số $\dim S_j$, bằng $\chi(1)$?
3. $D$ bằng gì với $C_3$ tại $p = 3$?
:::
