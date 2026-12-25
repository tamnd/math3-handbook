---
title: Môđun đơn
source: content/A6-modules/10-semisimple-modules/01-ssm-simple.md
source_hash: "af8c8b8e"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Chương 9 đã dùng các môđun đơn làm các thương của một dãy hợp thành (@def:flen-composition-series). Ở đây chúng là chủ đề chính. Chúng là các môđun không có mảnh nào nhỏ hơn, giống như các số nguyên tố là các số nguyên không có nhân tử nào nhỏ hơn.

::: definition def:ssm-simple-module (Môđun đơn)
Một $R$-môđun trái $S$ là một **môđun đơn** khi $S \neq 0$ và các môđun con duy nhất của nó là $0$ và $S$.
:::

::: lean def:ssm-simple-module
:::

Một môđun đơn được sinh bởi mỗi phần tử khác không của nó. Nếu $s \in S$ và $s \neq 0$, thì $Rs$ là một môđun con chứa $s = 1s$, nên $Rs = S$. Nói riêng, một môđun đơn là môđun cyclic. Kết quả tiếp theo tìm mọi môđun cyclic là môđun đơn.

::: proposition prop:ssm-simple-cyclic (Môđun đơn là thương của vành)
Một $R$-môđun trái $S$ là đơn khi và chỉ khi $S \cong R/\mathfrak{m}$ với một iđêan trái tối đại $\mathfrak{m}$ của $R$. Nếu $S$ đơn và $s \neq 0$ trong $S$, thì $\operatorname{Ann}(s) = \{ r \in R : rs = 0 \}$ là một iđêan như vậy, và $r \mapsto rs$ cho $R/\operatorname{Ann}(s) \cong S$.
:::

::: proof
Với một iđêan trái $I$, các môđun con của $R/I$ là các $L/I$ với $L$ là một iđêan trái và $I \subseteq L \subseteq R$, theo phép tương ứng của @thm:modh-isomorphism-theorems. Vậy $R/I$ đơn khi và chỉ khi $I \neq R$ và không có iđêan trái nào nằm ngặt giữa $I$ và $R$, tức là khi $I$ là một iđêan trái tối đại.

Cho $S$ đơn và $s \neq 0$. Ánh xạ $R \to S$, $r \mapsto rs$, là $R$-tuyến tính, và ảnh $Rs$ của nó là $S$. Hạt nhân của nó là $\operatorname{Ann}(s)$. Vậy $R/\operatorname{Ann}(s) \cong S$, và $\operatorname{Ann}(s)$ là một iđêan trái tối đại theo đoạn thứ nhất.
:::

::: lean prop:ssm-simple-cyclic
:::

## Số nguyên, đa thức và ma trận

Trên $\mathbb{Z}$, các iđêan tối đại là các $(p)$ với $p$ nguyên tố. Vậy các $\mathbb{Z}$-môđun đơn là các nhóm $\mathbb{Z}/p$, tức là các nhóm có cấp nguyên tố. Trên một trường $k$, các iđêan tối đại của $k[x]$ là các $(p)$ với $p$ bất khả quy (@prop:ufd-pid-irreducible-maximal). Vậy các $k[x]$-môđun đơn là các $k[x]/(p)$ với $p$ monic và bất khả quy, có số chiều $\deg p$ trên $k$. Với $k = \mathbb{C}$, chúng là các đường thẳng $\mathbb{C}[x]/(x - \lambda)$, trên đó $x$ tác động như $\lambda$. Với $k = \mathbb{R}$, còn có các mặt phẳng $\mathbb{R}[x]/(x^2 + bx + c)$ với $b^2 < 4c$. Trên $\mathbb{R}[x]/(x^2 + 1)$, với cơ sở $1, x$, biến tác động như phép quay một góc vuông, và không có đường thẳng nào bất biến.

Một môđun trên một vành không giao hoán có thể đơn và có số chiều lớn hơn $1$ trên một vành chia. Cho $D$ là một vành chia và $R = M_n(D)$. Môđun cột $D^n$ là một $R$-môđun trái với phép nhân một ma trận với một cột.

::: proposition prop:ssm-matrix-simple (Các cột của một vành ma trận) {lean="none: thư viện này chưa phát biểu rằng môđun cột là đơn"}
Cho $D$ là một vành chia và $n \geq 1$.

1. Môđun cột $D^n$ là một $M_n(D)$-môđun trái đơn.
2. Mỗi $M_n(D)$-môđun trái đơn đều đẳng cấu với $D^n$.
:::

::: proof
1. Cho $v \neq 0$ và $w$ là các cột. Có một phần tử $v_j$ khác $0$. Cho $A$ là ma trận có cột thứ $j$ là $w v_j^{-1}$ và mọi cột khác bằng $0$. Khi đó $Av = w v_j^{-1} v_j = w$. Vậy $M_n(D) v = D^n$ với mỗi $v \neq 0$. Một môđun con khác không chứa một $v \neq 0$ nào đó, nên nó là $D^n$.

2. Cho $C_j$ là tập các ma trận mà cột khác không duy nhất là cột thứ $j$. Mỗi $C_j$ là một iđêan trái, ánh xạ $A \mapsto A e_j$ là một đẳng cấu $C_j \cong D^n$, và $M_n(D) = C_1 \oplus \dots \oplus C_n$. Cho $S$ đơn và $s \neq 0$. Ánh xạ $r \mapsto rs$ là toàn ánh lên $S$, nên nó khác không trên một $C_j$ nào đó. Hạt nhân của nó trên $C_j$ là một môđun con của môđun đơn $C_j$ khác $C_j$, nên nó là $0$. Ảnh của nó là một môđun con khác không của $S$, nên nó là $S$. Vậy $S \cong C_j \cong D^n$.
:::

Theo @prop:ssm-simple-cyclic, $D^n \cong M_n(D)/\mathfrak{m}$ với một iđêan trái tối đại. Với $s = e_1$, iđêan $\mathfrak{m} = \operatorname{Ann}(e_1)$ gồm các ma trận có cột thứ nhất bằng $0$. Với $n \geq 2$, iđêan trái tối đại này không phải là iđêan hai phía, vì $E_{1n}$ nằm trong nó còn $E_{1n} E_{n1} = E_{11}$ thì không. Chương 11 chỉ ra rằng $M_n(D)$ không có iđêan hai phía nào ngoài $0$ và chính nó.

Với một đại số $R$ hữu hạn chiều trên một trường $k$, mỗi môđun đơn là một thương $R/\mathfrak{m}$, nên số chiều của nó không vượt quá $\dim_k R$. Lấy $R = T_2(k)$, các ma trận tam giác trên cỡ $2 \times 2$, và cho $N = kE_{12}$, một iđêan hai phía với $N^2 = 0$. Cho $S$ đơn. Khi đó $NS$ là một môđun con của $S$. Nếu $NS = S$, thì $S = N(NS) = N^2 S = 0$, điều này không thể xảy ra. Vậy $NS = 0$, và ma trận $\begin{bmatrix} a & b \\ 0 & d \end{bmatrix}$ tác động trên $S$ như $\operatorname{diag}(a, d)$. Các ma trận chéo tạo thành vành $k \times k$, nên $S$ là một trong hai đường thẳng trên đó ma trận tác động như $a$ hoặc như $d$. Cả hai đều xuất hiện, là môđun con $ke_1$ của $k^2$ và là thương $k^2/ke_1$.

## Thương đơn

@fig:ssm-simple so sánh dàn các môđun con của một môđun đơn với dàn các môđun con của $\mathbb{Z}/4$. Nhóm $\mathbb{Z}/4$ không đơn, nhưng nó có một môđun con đơn, $2\mathbb{Z}/4$, và một thương đơn, $(\mathbb{Z}/4)/(2\mathbb{Z}/4) \cong \mathbb{Z}/2$.

::: figure fig:ssm-simple {fig=a6-ssm-simple width=0.8}
Bên trái: các môđun con của một môđun đơn $S$, hai đầu mút $0$ và $S$. Bên phải: các môđun con của $\mathbb{Z}/4$, một dây chuyền gồm ba môđun con. Môđun con ở giữa $2\mathbb{Z}/4$ là đơn, và thương theo nó cũng vậy. Màu nhấn đánh dấu các bước đơn.
:::

::: corollary cor:ssm-simple-quotient (Môđun cyclic có thương đơn)
Cho $M \neq 0$ là một $R$-môđun trái cyclic. Khi đó $M$ có một môđun con $K$ với $M/K$ đơn.
:::

::: proof
Viết $M \cong R/I$ với $I = \operatorname{Ann}(m)$ cho một phần tử sinh $m$ (@prop:modh-cyclic). Khi đó $I \neq R$, vì $M \neq 0$. Cho $P$ là tập các iđêan trái $L$ với $I \subseteq L$ và $1 \notin L$, được sắp thứ tự theo bao hàm. Nó chứa $I$. Hợp của một xích trong $P$ là một iđêan trái chứa $I$ và không chứa $1$, nên nó là một cận trên trong $P$. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử tối đại $\mathfrak{m}$. Một iđêan trái chứa $1$ thì bằng $R$, nên $\mathfrak{m}$ là một iđêan trái tối đại. Khi đó $K = \mathfrak{m}/I$ có $M/K \cong R/\mathfrak{m}$, là môđun đơn theo @prop:ssm-simple-cyclic.
:::

::: lean cor:ssm-simple-quotient
:::

::: pitfall pit:ssm-no-simple-quotient (Một môđun không có thương đơn)
Hệ quả cần môđun là cyclic, hoặc ít nhất là hữu hạn sinh. Nhóm $\mathbb{Q}$ không có thương đơn. Một thương của $\mathbb{Q}$ là chia được: mỗi phần tử bằng $n$ lần một phần tử nào đó, với mỗi $n \geq 1$. Các nhóm đơn $\mathbb{Z}/p$ không chia được, vì $p \cdot \mathbb{Z}/p = 0$. Nhóm $\mathbb{Z}$ gặp vấn đề ngược lại: nó có thương đơn, nhưng không có môđun con đơn, vì mỗi nhóm con $n\mathbb{Z} \neq 0$ đều đẳng cấu với $\mathbb{Z}$.
:::

::: check chk:ssm-simple
1. Môđun nào sau đây là đơn: $\mathbb{Z}/6$ trên $\mathbb{Z}$, $\mathbb{Q}[x]/(x^2 - 2)$ trên $\mathbb{Q}[x]$, $\mathbb{C}[x]/(x^2 + 1)$ trên $\mathbb{C}[x]$?
2. Cho $T_2(k)$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên một trường $k$. Môđun cột $k^2$ có đơn trên $T_2(k)$ không?
3. Tìm iđêan trái tối đại $\operatorname{Ann}(e_2)$ của $M_2(k)$.
:::
