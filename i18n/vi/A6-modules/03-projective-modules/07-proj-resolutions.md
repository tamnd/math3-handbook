---
title: Giải thức
source: content/A6-modules/03-projective-modules/07-proj-resolutions.md
source_hash: "66bf385c"
translator: agent
reviewed_by: ""
---

## Giải thức của một môđun

Một trình bày @eq:proj-presentation mô tả một môđun bằng các phần tử sinh và các quan hệ. Bản thân các quan hệ lại có các quan hệ của chúng, và cứ thế tiếp tục. Tiếp tục như vậy ta được một giải thức.

::: definition def:proj-resolution (Giải thức xạ ảnh)
Một **giải thức xạ ảnh** của một $R$-môđun trái $M$ là một dãy khớp
$$ \cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} M \to 0 $$
trong đó mọi $P_i$ đều xạ ảnh. Nó là một giải thức tự do khi mọi $P_i$ đều tự do. Nó có độ dài $t$ khi $P_t \neq 0$ và $P_i = 0$ với $i > t$.
:::

::: lean def:proj-resolution
:::

Bỏ $M$ đi. Khi đó $P$ là một phức xích theo nghĩa của @def:exsq-chain-complex, và tính khớp nói rằng $H_k(P) = 0$ với $k \geq 1$ và $H_0(P) = P_0 / \operatorname{im} d_1 \cong M$. Vậy một giải thức thay $M$ bằng một phức gồm các môđun xạ ảnh có cùng đồng điều. A10 tính toán với những phức như vậy.

Mọi môđun đều có một giải thức tự do. Chọn một toàn ánh $\varepsilon: F_0 \to M$ từ một môđun tự do (@prop:modh-quotient-of-free). Chọn một toàn ánh từ một môđun tự do $F_1$ lên $\ker \varepsilon$, và cho $d_1$ là ánh xạ hợp của nó với phép nhúng $\ker \varepsilon \to F_0$. Khi đó $\operatorname{im} d_1 = \ker \varepsilon$. Tiếp tục với $\ker d_1$, và cứ thế. Nếu $R$ là giao hoán và Noether và $M$ là hữu hạn sinh, thì mỗi hạt nhân đều hữu hạn sinh, nên mỗi $F_i$ có thể chọn là $R^{n_i}$.

::: example ex:proj-resolution-zn (Trên các số nguyên)
Với $n \geq 1$, dãy $0 \to \mathbb{Z} \xrightarrow{\ n\ } \mathbb{Z} \to \mathbb{Z}/n \to 0$ là một giải thức tự do của $\mathbb{Z}/n$ có độ dài $1$. Tổng quát hơn, cho $R$ là một miền iđêan chính và $M = R^p / AR^q$. Ảnh $AR^q$ là một môđun con của $R^p$, nên nó là tự do (@thm:snf-submodule-free), chẳng hạn có hạng $r$. Một cơ sở của nó cho một đơn ánh $d_1: R^r \to R^p$ có ảnh $AR^q$, và
$$ 0 \to R^r \xrightarrow{d_1} R^p \to M \to 0 $$
là một giải thức tự do có độ dài nhiều nhất là $1$. Vậy trên một miền iđêan chính, mọi môđun hữu hạn sinh đều có một giải thức tự do có độ dài nhiều nhất là $1$.
:::

Dạng chuẩn Smith tìm ra $d_1$. Nếu $D = PAQ$ với $P$ và $Q$ khả nghịch và $D$ là ma trận đường chéo hạng $r$, thì $AQ = P^{-1}D$. Các cột của nó sau $r$ cột đầu tiên đều bằng $0$, và $r$ cột đầu tiên của nó là $P^{-1}$ áp dụng vào $d_je_j$ với $d_j \neq 0$, nên chúng độc lập tuyến tính. Vì $Q$ khả nghịch, $AQ$ và $A$ có cùng ảnh.

::: algorithm alg:proj-resolution (Một giải thức tự do trên một miền Euclid) {lean="none: thư viện này chưa phát biểu các bước của thuật toán"}
Đầu vào: một ma trận $A$ cỡ $n \times m$ trên $\mathbb{Z}$ hoặc $\mathbb{Q}[x]$. Đầu ra: một ma trận $d_1$ cỡ $n \times r$ có các cột độc lập tuyến tính và có cùng ảnh với $A$, sao cho $0 \to R^r \xrightarrow{d_1} R^n \to R^n/AR^m \to 0$ là một giải thức tự do.

1. Tính dạng chuẩn Smith $D = PAQ$ và hạng $r$ của nó.
2. Tính $AQ$, và kiểm tra rằng các cột của nó sau $r$ cột đầu tiên đều bằng $0$.
3. Trả về $r$ cột đầu tiên của $AQ$.
:::

Các bước trong `examples/A6/projective`, với dạng chuẩn Smith của `examples/A4/smith`:

```go file=examples/A6/projective/projective.go region=resolution
s := smith.Smith(R, a)
aq := smith.MatMul(R, a, s.Q)
d1 := make([][]T, len(a))
for i := range a {
    for j := range aq[i] {
        if j >= s.Rank && !R.IsZero(aq[i][j]) {
            return nil, errors.New("projective: a Q has a nonzero column after the rank")
        }
    }
    d1[i] = aq[i][:s.Rank]
}
```

Các phép thử giải $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$ với ma trận $A$ của @ex:proj-presentations, trong đó $d_1$ là ma trận vuông với $|\det d_1| = 8$, bằng cấp của môđun. Chúng cũng giải $\mathbb{Z}/2$, được trình bày bởi hàng $(2\ 4)$, và môđun không, được trình bày bởi $(2\ 3)$, trong đó $d_1 = (\pm 1)$. Trên $\mathbb{Q}[x]$, hàng $(x^2\ x^3)$ trình bày $\mathbb{Q}[x]/(x^2)$, và phép thử tìm được $d_1 = (x^2)$ sai khác một phần tử khả nghịch.

## Hai biến

Trên $R = k[x, y]$, môđun $k = R/(x, y)$, trên đó $x$ và $y$ tác động bằng $0$, cần một giải thức dài hơn.

::: theorem thm:proj-koszul (Giải thức Koszul) {lean="none: tính khớp của phức Koszul cần phức đó và một lập luận đồng luân dài, mà Lean chưa có"}
Cho $R = k[x, y]$ với $k$ là một trường, và cho $\varepsilon: R \to k$ biến mỗi đa thức thành hạng tử tự do của nó. Dãy
$$ 0 \to R \xrightarrow{d_2} R^2 \xrightarrow{d_1} R \xrightarrow{\varepsilon} k \to 0, \qquad d_2(r) = \begin{pmatrix} -yr \\ xr \end{pmatrix}, \quad d_1\begin{pmatrix} a \\ b \end{pmatrix} = xa + yb , $$ {#eq:proj-koszul}
là khớp. Vậy nó là một giải thức tự do của $k$ có độ dài $2$.
:::

::: proof
Ánh xạ $\varepsilon$ là toàn ánh, và hạt nhân của nó là tập các đa thức có hạng tử tự do bằng $0$, tức là iđêan $(x, y) = \operatorname{im} d_1$. Ánh xạ $d_2$ là đơn ánh, vì $xr = 0$ kéo theo $r = 0$ trong miền nguyên $R$. Ngoài ra $d_1d_2(r) = -xyr + yxr = 0$, nên $\operatorname{im} d_2 \subseteq \ker d_1$. Ngược lại, giả sử $xa + yb = 0$. Vành $R$ là một miền phân tích duy nhất (@thm:pring-ufd), và $y$ là một phần tử nguyên tố không chia hết $x$. Vì $y$ chia hết $xa = -yb$, nó chia hết $a$: $a = yc$. Khi đó $xyc = -yb$ cho $b = -xc$, và $(a, b) = (yc, -xc) = d_2(-c)$.
:::

@fig:proj-koszul minh họa giải thức trên các đơn thức. Iđêan $\ker \varepsilon = (x, y)$ không phải iđêan chính, vì một phần tử sinh sẽ chia hết cả $x$ lẫn $y$ và do đó là một hằng số khác không. Vậy $P_1$ cần có hạng $2$; phần chung của $xR$ và $yR$ chính là cái mà $d_2$ ghi lại.

::: figure fig:proj-koszul {fig=a6-proj-koszul width=0.95}
Phức Koszul $0 \to R \to R^2 \to R \to k \to 0$ trên $R = k[x, y]$, với các ánh xạ $(-y, x)^{\mathsf{T}}$ và $(x\ y)$. Các ảnh $xR$ và $yR$ phủ mọi đơn thức trừ $1$, điều này cho đối hạt nhân $k$. Chúng chồng lên nhau ở $xyR$, đẳng cấu với $\ker (x\ y) = R(-y, x)$, và đó là ảnh của ánh xạ thứ nhất.
:::

Giải thức @eq:proj-koszul là trường hợp $n = 2$ của một phép dựng tổng quát. Với các phần tử $x_1, \dots, x_n$ của một vành giao hoán $R$, **phức Koszul** có lũy thừa ngoài $\Lambda^p R^n$ ở bậc $p$, được định nghĩa như trong A2 cho không gian vectơ. Chứng minh của @thm:wedge-basis cho cơ sở $e_S$ của $\Lambda^p R^n$ nguyên văn như vậy. Vi phân của phức là
$$ d(e_{i_1} \wedge \cdots \wedge e_{i_p}) = \sum_{j = 1}^{p} (-1)^{j + 1} x_{i_j} \, e_{i_1} \wedge \cdots \wedge \widehat{e_{i_j}} \wedge \cdots \wedge e_{i_p} , $$
trong đó dấu mũ đánh dấu nhân tử bị bỏ đi. Với $n = 2$, nó biến $e_1 \wedge e_2$ thành $x_1e_2 - x_2e_1$ và $e_i$ thành $x_i$, đó chính là @eq:proj-koszul. Với $R = k[x_1, \dots, x_n]$, phức Koszul của $x_1, \dots, x_n$ là một giải thức tự do của $k$ có độ dài $n$. Hilbert đã chứng minh rằng không môđun nào cần nhiều hơn thế [@hilbert1890].

::: theorem thm:proj-syzygy (Định lý syzygy của Hilbert) {lean="none: định lý syzygy của Hilbert không có trong Mathlib"}
Cho $k$ là một trường. Mọi môđun hữu hạn sinh trên $k[x_1, \dots, x_n]$ đều có một giải thức tự do có độ dài nhiều nhất là $n$ gồm các môđun tự do hữu hạn sinh.
:::

Ta phát biểu định lý mà không chứng minh; A10 chứng minh nó.

## Một giải thức không bao giờ dừng

::: proposition prop:proj-periodic (Một giải thức tuần hoàn) {lean="none: giải thức tuần hoàn cần một phức vô hạn và một chứng minh rằng nó khớp, mà Lean chưa có"}
Cho $k$ là một trường, $R = k[x]/(x^2)$, và $\varepsilon: R \to k$, $a + bx \mapsto a$.

1. Dãy $\cdots \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{\varepsilon} k \to 0$, trong đó mọi ánh xạ sau $\varepsilon$ đều là phép nhân với $x$, là một giải thức tự do của $k$.
2. $k$ không có giải thức tự do nào có độ dài hữu hạn gồm các $R$-môđun tự do hữu hạn sinh.
:::

::: proof
1. Phép nhân với $x$ biến $a + bx$ thành $ax$. Vậy hạt nhân và ảnh của nó đều là đường thẳng $kx$, và $kx$ cũng là hạt nhân của $\varepsilon$. Vậy dãy khớp tại mọi vị trí.

2. Giả sử $0 \to R^{n_t} \to \cdots \to R^{n_0} \to k \to 0$ là khớp. Mỗi số hạng là một không gian vectơ hữu hạn chiều trên $k$, và $\dim_k R^{n_i} = 2n_i$. Tổng đan dấu của các số chiều trong một dãy khớp bằng $0$ (@exr:exsq-alternating), nên $1 = \dim_k k = 2n_0 - 2n_1 + 2n_2 - \cdots \pm 2n_t$. Vế phải là số chẵn, điều này không thể xảy ra.
:::

@fig:proj-periodic minh họa giải thức này. Vành $k[x]/(x^2)$ không phải là một vành đa thức, và định lý của Hilbert không đúng cho nó. Vành $R$ là vành địa phương (@exr:proj-kaplansky, phần 4), nên mọi $R$-môđun xạ ảnh hữu hạn sinh đều tự do theo @exr:proj-kaplansky, do đó phần 2 cũng loại trừ các giải thức xạ ảnh hữu hạn gồm các môđun hữu hạn sinh. A10 đo hiện tượng này bằng chiều xạ ảnh: $k$ có chiều xạ ảnh $1$ trên $k[x]$, $2$ trên $k[x, y]$, và chiều xạ ảnh vô hạn trên $k[x]/(x^2)$.

::: figure fig:proj-periodic {fig=a6-proj-periodic width=0.95}
Trên $R = k[x]/(x^2)$, phép nhân với $x$ biến $1 \mapsto x$ và $x \mapsto 0$. Hạt nhân và ảnh của nó đều là đường thẳng $kx$, cũng là hạt nhân của ánh xạ bổ sung $\varepsilon: R \to k$. Vậy $\cdots \to R \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{\varepsilon} k \to 0$ là một giải thức tự do của $k$ không bao giờ dừng.
:::

::: check chk:proj-resolutions
1. Viết một giải thức tự do của $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ trên $\mathbb{Z}$.
2. Trong @eq:proj-koszul, tìm ảnh qua $d_1$ của phần tử $(y, -x)$ và một phần tử $r$ với $d_2(r) = (y, -x)$.
3. Trên $R = k[x]/(x^2)$, dãy $0 \to kx \to R \to k \to 0$ có phải là một giải thức tự do của $k$ không?
:::
