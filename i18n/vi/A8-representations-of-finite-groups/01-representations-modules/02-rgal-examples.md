---
title: "Các ví dụ"
source: content/A8-representations-of-finite-groups/01-representations-modules/02-rgal-examples.md
source_hash: "51dcc0a9"
translator: agent
reviewed_by: ""
---

Mục này tập hợp các biểu diễn mà cuốn sách dùng đi dùng lại. Mỗi nhóm của cuốn sách xuất hiện cùng một hoặc hai biểu diễn trong số đó.

## Biểu diễn tầm thường và biểu diễn dấu

Mọi nhóm đều có **biểu diễn tầm thường**, trên $V = k$ với $\rho(g) = 1$ cho mọi $g$. Nhóm đối xứng $S_n$ còn có **biểu diễn dấu**, trên $V = k$ với $\rho(\sigma) = \operatorname{sgn}(\sigma)$, đây là một đồng cấu theo A3, @prop:alt-sign-hom. Cả hai đều có bậc $1$, và một biểu diễn bậc $1$ là một đồng cấu $G \to k^{\times} = \mathrm{GL}_1(k)$.

## Biểu diễn hoán vị

::: definition def:rgal-permutation (Biểu diễn hoán vị)
Cho $G$ tác động lên một tập hữu hạn $X$. **Biểu diễn hoán vị** của tác động là không gian $k^X$ với cơ sở $e_x$, $x \in X$, và $\rho(g)e_x = e_{gx}$.
:::

::: lean def:rgal-permutation
:::

Đây là một biểu diễn, vì $\rho(g)\rho(h)e_x = e_{g(hx)} = e_{(gh)x} = \rho(gh)e_x$. Mỗi $\rho(g)$ hoán vị cơ sở, nên ma trận của nó là một ma trận hoán vị. Hệ số đường chéo của nó tại $x$ bằng $1$ khi $gx = x$ và bằng $0$ trong trường hợp còn lại, nên $\operatorname{tr}\rho(g)$ là số điểm của $X$ mà $g$ giữ nguyên. Bậc là $|X|$. Nếu tác động là bắc cầu, thì $|X| = [G : G_x]$ với một điểm $x$ có nhóm con ổn định $G_x$, theo A3, @thm:act-orbit-stabilizer. Các đỉnh của tam giác cho các ma trận $P(g)$ của @sec:rgal-opening.

::: definition def:rgal-regular (Biểu diễn chính quy)
**Biểu diễn chính quy** của một nhóm hữu hạn $G$ là biểu diễn hoán vị của tác động của $G$ lên chính nó bằng phép nhân bên trái. Không gian của nó là $k[G]$, với cơ sở $G$, và $\rho_{\mathrm{reg}}(g)$ là phép nhân với $g$ từ bên trái.
:::

::: lean def:rgal-regular
:::

Bậc là $|G|$. Vì $gx = x$ kéo theo $g = 1$, vết của $\rho_{\mathrm{reg}}(g)$ bằng $|G|$ tại $g = 1$ và bằng $0$ tại mọi phần tử khác. Với tư cách một không gian vectơ, $k[G]$ là đại số nhóm của A6, @def:lmod-group-algebra. @fig:rgal-regular cho thấy sáu ma trận của $S_3$.

::: figure fig:rgal-regular {fig=a8-rgal-regular width=0.95}
Biểu diễn chính quy của $S_3$. Mỗi lưới trong sáu lưới $6 \times 6$ là một ma trận hoán vị $\rho_{\mathrm{reg}}(g)$, với một ô vuông tô màu ở hàng $gx$ và cột $x$. Lưới lớn gộp cả sáu lại: ô vuông ở hàng $y$ và cột $x$ có màu của phần tử $g = yx^{-1}$, đó là bảng nhân của $S_3$ được đọc theo một cách mới.
:::

::: algorithm alg:rgal-regular (Các ma trận của biểu diễn chính quy)
Đầu vào: một nhóm hữu hạn $G$ cùng bảng nhân của nó. Đầu ra: các ma trận $\rho_{\mathrm{reg}}(x)$ với $x \in G$.

1. Với mỗi $x$, bắt đầu với ma trận không cỡ $|G|$.
2. Với mỗi $y$, đặt $1$ vào hàng của $xy$ và cột của $y$.
:::

```go file=examples/A8/fingroup/fingroup.go region=regular
for i := range G.Elems {
    R := make(Mat, m)
    for r := range R {
        R[r] = make([]int, m)
    }
    for j := range G.Elems {
        R[G.Table[i][j]][j] = 1
    }
    out[i] = R
}
```

Các phép kiểm thử kiểm tra rằng các vết của $S_3$ là $6, 0, 0, 0, 0, 0$, và rằng các ma trận qua được @alg:rgal-check-rep.

## Nhóm cyclic

Cho $C_n = \langle g \rangle$ và $\zeta = e^{2\pi i/n}$. Với mỗi $m = 0, 1, \dots, n - 1$, ánh xạ $g^j \mapsto \zeta^{mj}$ là một biểu diễn bậc $1$ trên $\mathbb{C}$. Nó được xác định tốt, vì $g^j = g^{j'}$ nghĩa là $n$ chia hết $j - j'$, và khi đó $\zeta^{mj} = \zeta^{mj'}$. Trên $\mathbb{R}$, cùng quy tắc ấy với $\zeta^{m}$ được thay bằng phép quay mặt phẳng một góc $2\pi m/n$ cho một biểu diễn bậc $2$. @fig:rgal-cyclic cho thấy sáu trường hợp của $C_6$.

::: figure fig:rgal-cyclic {fig=a8-rgal-cyclic width=0.95}
Sáu biểu diễn bậc $1$ của $C_6$ trên $\mathbb{C}$. Với $m = 0, \dots, 5$, đường tròn cho thấy các điểm $\zeta^{mj}$ với $j = 0, \dots, 5$, được nối theo thứ tự của $j$. Với $m = 1$ và $m = 5$, sáu điểm phân biệt, và phần tử sinh xoay đường tròn một bước tới hoặc lùi. Với $m = 0$, cả sáu điểm nằm tại $1$.
:::

## Hình vuông và $D_4$

Đánh số các đỉnh của một hình vuông là $0, 1, 2, 3$ tại $(1, 0)$, $(0, 1)$, $(-1, 0)$ và $(0, -1)$. Nhóm $D_4$ gồm tám phép đối xứng của nó (A3, @def:grp-dihedral) được sinh bởi phép quay $r$ một góc $90^\circ$ và phép phản xạ $s$ qua trục nằm ngang. Mỗi phép đối xứng là một ánh xạ tuyến tính của mặt phẳng, nên các ma trận
$$ r = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad s = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} $$
sinh ra một biểu diễn bậc $2$ của $D_4$. Chúng thỏa mãn $r^4 = s^2 = I$ và $srs^{-1} = r^{-1}$. Vết bằng $2$ tại $1$, bằng $-2$ tại $r^2$, và bằng $0$ tại sáu phần tử còn lại. @fig:rgal-d4-square cho thấy tám ma trận.

::: figure fig:rgal-d4-square {fig=a8-rgal-d4-square width=0.95}
Nhóm $D_4$ tác động lên hình vuông. Ô bên trái cho thấy hình vuông với các đỉnh $0, 1, 2, 3$ và bốn trục phản xạ của nó. Ô bên phải liệt kê tám ma trận: các phép quay $1, r, r^2, r^3$ ở trên và các phép phản xạ $s, rs, r^2s, r^3s$ ở dưới.
:::

Trên các đỉnh, $r$ là hoán vị $(0\ 1\ 2\ 3)$ và $s$ là $(1\ 3)$. Các phép kiểm thử đưa hai hoán vị này vào @alg:rgal-check-rep cùng hai ma trận trên, và phép kiểm tra qua được. Với ma trận sai $\begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$ cho $s$, phép kiểm tra thất bại, dù ma trận này cũng có bình phương bằng $I$: nó không thỏa mãn $srs^{-1} = r^{-1}$.

## Nhóm quaternion

Nhóm quaternion $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ của A3, @def:cos-quaternion, có $i^2 = j^2 = k^2 = -1$ và $ij = k = -ji$. Nó có một biểu diễn bậc $2$ trên $\mathbb{C}$:
$$ i \mapsto \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}, \qquad j \mapsto \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad k \mapsto \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}, $$
với $\pm 1 \mapsto \pm I$ và $-x \mapsto$ ma trận đối của ma trận của $x$. @exr:rgal-q8-check kiểm tra rằng đây là một đồng cấu. Ma trận của $k$ là tích của các ma trận của $i$ và $j$, đúng như phải có.

## Biểu diễn chuẩn của $S_n$

Nhóm $S_n$ tác động lên $\{1, \dots, n\}$, nên nó tác động lên $k^n$ bằng cách hoán vị các tọa độ. Biểu diễn hoán vị này giữ không gian con $V_0 = \{x : x_1 + \dots + x_n = 0\}$, vì một hoán vị không làm thay đổi tổng các tọa độ. **Biểu diễn chuẩn** của $S_n$ là $V_0$ với tác động này, và nó có bậc $n - 1$.

Với $n = 3$ trên $\mathbb{R}$, không gian $V_0$ là mặt phẳng $x + y + z = 0$. Các vectơ $v_i = e_i - \tfrac{1}{3}(1, 1, 1)$ nằm trong đó, có tổng bằng $0$, và tạo thành một tam giác đều, mà $S_3$ hoán vị giống như nó hoán vị $e_1, e_2, e_3$ (@fig:rgal-sum-zero). Trong cơ sở $v_1, v_2$, các ma trận là các ma trận nguyên của @sec:rgal-opening. Vậy biểu diễn chuẩn của $S_3$ chính là mặt phẳng của tam giác.

::: figure fig:rgal-sum-zero {fig=a8-rgal-sum-zero width=0.95}
Mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$. Các điểm $e_1, e_2, e_3$ tạo thành một tam giác trong mặt phẳng $x + y + z = 1$, và vectơ $(1, 1, 1)$ vuông góc với cả hai mặt phẳng. Dời tam giác dọc theo $(1, 1, 1)$ một đoạn $-\tfrac{1}{3}(1, 1, 1)$ cho tam giác $v_1, v_2, v_3$ có tâm $0$. Một hoán vị các trục tác động lên nó như một phép đối xứng của tam giác.
:::

## Tứ diện và hình lập phương

Nhóm $A_4$ là nhóm các phép quay của một tứ diện đều, và $S_4$ là nhóm các phép quay của một hình lập phương (@sec:a8-groups). Cả hai đều cho các biểu diễn bậc $3$ trên $\mathbb{R}$. Lấy tứ diện có các đỉnh $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$ và $(-1, -1, 1)$. $12$ phép quay của nó là các ma trận hoán vị các tọa độ và đổi một số chẵn dấu, với định thức $1$.

Hình lập phương $[-1, 1]^3$ có $24$ phép quay. Chúng hoán vị bốn đường chéo của nó, tức các đường thẳng qua $\pm d_1, \dots, \pm d_4$ với $d_1 = (1, 1, 1)$, $d_2 = (-1, 1, 1)$, $d_3 = (1, -1, 1)$ và $d_4 = (1, 1, -1)$. Một phép quay giữ nguyên mỗi đường chéo thì đưa mỗi $d_i$ tới $\pm d_i$. Vì $d_4 = d_1 - d_2 - d_3$, ba dấu trên cơ sở $d_1, d_2, d_3$ phải bằng nhau, nên phép quay là $\pm I$, và nó là $I$ vì $\det(-I) = -1$. Vậy tác động lên các đường chéo là một đơn ánh từ một nhóm cấp $24$ vào $S_4$, và nó là một đẳng cấu. @fig:rgal-permutation cho thấy một phép quay một phần tư vòng như một $4$-chu trình của các đường chéo.

::: figure fig:rgal-permutation {fig=a8-rgal-permutation width=0.95}
Bốn đường chéo của một hình lập phương, mỗi đường một màu riêng. Phép quay một phần tư vòng quanh trục thẳng đứng đưa đường chéo $d_1$ tới $d_2$, $d_2$ tới $d_4$, $d_4$ tới $d_3$ và $d_3$ tới $d_1$, một $4$-chu trình trong $S_4$. Phép quay một phần ba vòng quanh $d_1$ giữ nguyên $d_1$ và hoán vị ba đường còn lại theo một $3$-chu trình.
:::

::: check chk:rgal-examples
1. Tìm vết của $\rho_{\mathrm{reg}}(g)$ với $g \ne 1$ trong biểu diễn chính quy của $C_4$.
2. $r^2 s$ nhận ma trận nào trong biểu diễn của $D_4$ ở trên, và nó giữ nguyên đường thẳng nào?
3. Tìm bậc của biểu diễn chuẩn của $S_5$ và một cơ sở của nó.
:::
