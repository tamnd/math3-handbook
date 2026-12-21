---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/01-representations-modules/solutions.md
source_hash: "abc46a56"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgal-opening
1. $s_1 r = \begin{pmatrix} \tfrac{1}{2} & \tfrac{\sqrt{3}}{2} \\ \tfrac{\sqrt{3}}{2} & -\tfrac{1}{2} \end{pmatrix}$. Nó giữ nguyên đỉnh $2$ tại $(-\tfrac{\sqrt{3}}{2}, -\tfrac{1}{2})$: $r$ chuyển $2$ đến $3$, và $s_1$ chuyển $3$ trở lại $2$. Đây là $s_2$.
2. Các vết là $3, 0, 0, 1, 1, 1$ tại $1, r, r^2, s_1, s_2, s_3$. Vết đếm số đỉnh mà $g$ giữ cố định.
3. Có, vì $\det$ có tính nhân. Nó nhận giá trị $1$ trên các phép quay và $-1$ trên các phép phản xạ, nên nó là dấu của hoán vị các đỉnh.
:::

::: answer chk:rgal-examples
1. Nó bằng $0$, vì $gx = x$ buộc $g = 1$.
2. $r^2 = -I$, nên $r^2 s = \operatorname{diag}(-1, 1)$, phép phản xạ qua trục thẳng đứng. Nó giữ cố định từng điểm của đường thẳng đứng, và nó cũng biến đường nằm ngang thành chính nó.
3. Bậc là $4$. Một cơ sở là $e_1 - e_2$, $e_2 - e_3$, $e_3 - e_4$, $e_4 - e_5$.
:::

::: answer chk:rgal-intertwiners
1. $f$ tuyến tính, và $f(\rho(\sigma)x) = f(x)$ vì một hoán vị giữ nguyên tổng, và đó là tác động tầm thường trên không gian đích. Hạt nhân là $V_0$.
2. $\zeta^{2j} = 1$ khi $6 \mid 2j$, tức là $j \in \{0, 3\}$. Hạt nhân là $\{1, g^3\}$.
3. Có. Một đường thẳng bất biến sẽ là một đường thẳng riêng của $s = \operatorname{diag}(1, -1)$, tức là đường thẳng của $e_1$ hoặc của $e_2$. Nhưng $r$ đổi chỗ hai đường thẳng này.
:::

::: answer chk:rgal-modules
1. Phần tử $c = \sum_g g$ thỏa $hc = \sum_g hg = c = ch$ với mọi $h$. Vậy $v \mapsto cv$ giao hoán với mọi $\rho(h)$, và nó tuyến tính.
2. $Z(S_3) = \{1\}$, vì không có phần tử nào khác $1$ giao hoán với cả $r$, $s_1$, $s_2$, $s_3$. Vậy nó tác động bằng vô hướng $1$.
3. Cơ sở $(1, -i)$, $(1, i)$ của @sec:rgal-intertwiners. Phép quay trở thành $\operatorname{diag}(i, -i)$.
:::

::: answer chk:rgal-constructions
1. Nghịch đảo của chuyển vị của $\operatorname{diag}(i, -i)$ là $\operatorname{diag}(-i, i)$.
2. Bậc là $2^3 = 8$, và vết tại $r$ là $(-1)^3 = -1$.
3. $g \cdot \operatorname{id} = \rho(g)\operatorname{id}\rho(g)^{-1} = \operatorname{id}$.
:::

::: answer chk:rgal-invariants
1. $S_3$ tác động trên $6$ cặp có thứ tự với một quỹ đạo, vì mọi cặp có thể được chuyển đến mọi cặp khác và nhóm con ổn định là tầm thường. Vậy số chiều là $1$.
2. $V^G = 0$, vì $r$ không có trị riêng $1$ trên mặt phẳng.
3. Bốn, cho bởi $a \mapsto \pm 1$ và $b \mapsto \pm 1$.
:::

::: answer chk:rgal-small
1. $g \mapsto 1, i, -1, -i$. Các biểu diễn trung thành là $g \mapsto i$ và $g \mapsto -i$.
2. $sr = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \operatorname{diag}(\omega, \omega^2) = \begin{pmatrix} 0 & \omega^2 \\ \omega & 0 \end{pmatrix}$.
3. $0$, đường thẳng của $e_1$, và $\mathbb{F}_2^2$.
:::

## Bài tập

::: solution exr:rgal-cyclic-shift
1. $g$ là ma trận hoán vị có số $1$ ở các vị trí $(1, 0), (2, 1), (3, 2), (0, 3)$; $g^2$ đổi chỗ $e_0, e_2$ và $e_1, e_3$; $g^3$ là chuyển vị của $g$. Các vết của $1, g, g^2, g^3$ là $4, 0, 0, 0$.
2. $gu_\lambda = \sum_i \lambda^{-i}e_{i+1} = \sum_j \lambda^{-(j-1)}e_j = \lambda u_\lambda$, trong đó phép dịch chỉ số là hợp lệ vì $\lambda^{-4} = 1$.
3. Bốn vectơ $u_1, u_i, u_{-1}, u_{-i}$ là các vectơ riêng của $g$ với các trị riêng phân biệt, nên chúng là một cơ sở. Mỗi vectơ sinh ra một đường thẳng được $g$ giữ, và do đó được cả $C_4$ giữ.
:::

::: solution exr:rgal-determinant
$\det\rho(gh) = \det(\rho(g)\rho(h)) = \det\rho(g)\det\rho(h)$, và $\det\rho(g) \ne 0$, nên $g \mapsto \det\rho(g)$ là một đồng cấu $G \to k^{\times}$. Với tam giác, các phép quay có định thức $1$ và các phép phản xạ có định thức $-1$, nên đó là dấu. Với các ma trận hoán vị của $S_n$, một phép chuyển vị có định thức $-1$, vì nó đổi chỗ hai cột của $I$. Các phép chuyển vị sinh ra $S_n$, nên $\det P(\sigma) = \operatorname{sgn}(\sigma)$.
:::

::: solution exr:rgal-regular-c3
Trong cơ sở $1, g, g^2$, phần tử $g$ biến $1 \mapsto g \mapsto g^2 \mapsto 1$, nên $\rho_{\mathrm{reg}}(g) = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$, $\rho_{\mathrm{reg}}(g^2)$ là bình phương của nó, và $\rho_{\mathrm{reg}}(1) = I$. Hoán vị $(1\ 2\ 3)$ biến $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$, và cho cùng các ma trận đó. Vậy ánh xạ tuyến tính với $g^{j} \mapsto e_{j+1}$ là một ánh xạ đan xen song ánh.
:::

::: solution exr:rgal-q8-check
1. $I_i^2 = \operatorname{diag}(-1, -1)$, $J^2 = -I$ và $K^2 = \operatorname{diag}(i^2, i^2) = -I$. Các tích là $I_iJ = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix} = K$ và $JI_i = \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix} = -K$.
2. Các ma trận $\pm I$ và $\pm I_i$ là ma trận chéo và phân biệt, còn $\pm J$ và $\pm K$ có đường chéo bằng không và các hệ số khác nhau. Từ phần 1, $JK = I_i$, $KJ = -I_i$, $KI_i = J$ và $I_iK = -J$. Các quy tắc này, cùng với các bình phương, cho mọi tích trong $Q_8$, và các ma trận tuân theo cùng các quy tắc, nên ánh xạ là một đồng cấu. Nó là đơn ánh vì tám ma trận phân biệt.
3. Một đường thẳng bất biến là một đường thẳng riêng của $I_i = \operatorname{diag}(i, -i)$, nên nó là đường thẳng của $e_1$ hoặc của $e_2$. Nhưng $J$ đổi chỗ hai đường thẳng này.
:::

::: solution exr:rgal-kernel-image
1. Nếu $v - v' \in U$ thì $\rho(g)v - \rho(g)v' \in U$, nên lớp $\rho(g)v + U$ không phụ thuộc vào cách chọn $v$. Ánh xạ này tuyến tính, và các quy tắc $\rho(gh) = \rho(g)\rho(h)$ và $\rho(1) = I$ chuyển sang các lớp.
2. Ánh xạ $\bar f(v + \ker f) = f(v)$ là một song ánh tuyến tính $V/\ker f \to \operatorname{im} f$ theo định lý đẳng cấu thứ nhất của đại số tuyến tính. Nó là một ánh xạ đan xen, vì $\bar f(g(v + \ker f)) = f(\rho(g)v) = \sigma(g)f(v)$.
3. Theo @prop:rgal-kernel-image, $\ker f$ là $0$ hoặc $V$, và $\operatorname{im} f$ là $0$ hoặc $W$. Nếu $f \ne 0$ thì $\ker f \ne V$, nên $\ker f = 0$, và $\operatorname{im} f \ne 0$, nên $\operatorname{im} f = W$. Khi đó $f$ là song ánh, và nghịch đảo của nó là một ánh xạ đan xen theo @prop:rgal-kernel-image.
:::

::: solution exr:rgal-dual-tensor-hom
1. Trong các cơ sở, $g$ biến ma trận $F$ cỡ $m \times n$ thành $\sigma(g)F\rho(g^{-1})$. Hệ số của $E_{ij}$ trong $\sigma(g)E_{ij}\rho(g^{-1})$ là $\sigma(g)_{ii}\rho(g^{-1})_{jj}$. Lấy tổng theo $i$ và $j$ được $\operatorname{tr}\sigma(g) \cdot \operatorname{tr}\rho(g^{-1})$.
2. Cho $e_1, \dots, e_n$ là một cơ sở với cơ sở đối ngẫu $e_i^{*}$, và $t = \sum_i e_i^{*} \otimes e_i$. Khi đó $\Phi(t)(v) = \sum_i e_i^{*}(v)e_i = v$, nên $\Phi(t) = \operatorname{id}$. Vì $g\operatorname{id} = \rho(g)\rho(g)^{-1} = \operatorname{id}$ và $\Phi$ là một song ánh đan xen, nên $gt = t$.
:::

::: solution exr:rgal-linear-d4-q8
Với $D_4$, $srs^{-1}r^{-1} = r^{-2} = r^2$, nên $r^2 \in D_4'$. Nhóm con $N = \{1, r^2\}$ nằm trong tâm, nên nó chuẩn tắc. Trong $D_4/N$, các ảnh $\bar r$ và $\bar s$ giao hoán, vì hoán tử của chúng là $\bar r^2 = 1$, và chúng sinh ra nhóm thương này. Vậy $D_4/N$ là nhóm abel, $D_4' \subseteq N$ theo A3, @prop:hom-abelianization, và $D_4' = N$. Nhóm thương có cấp $4$, và các phần tử $\bar r, \bar s, \bar r\bar s$ của nó có bình phương bằng $1$, nên nó là $C_2 \times C_2$. Các đặc trưng tuyến tính của nó là bốn ánh xạ $\bar r \mapsto \pm 1$, $\bar s \mapsto \pm 1$, và theo @prop:rgal-linear-abelianization chúng cho bốn đặc trưng tuyến tính của $D_4$.

Với $Q_8$, $iji^{-1}j^{-1} = ij(-i)(-j) = (ij)^2 = k^2 = -1$, nên $-1 \in Q_8'$. Nhóm con $\{\pm 1\}$ nằm trong tâm, và trong nhóm thương $\bar i\bar j = \bar k = \bar j\bar i$ vì $ji = -k$. Vậy nhóm thương là nhóm abel, $Q_8' = \{\pm 1\}$, và $Q_8/Q_8'$ có cấp $4$ với $\bar i^2 = \bar j^2 = 1$. Nó là $C_2 \times C_2$, và $Q_8$ có bốn đặc trưng tuyến tính, với $i \mapsto \pm 1$ và $j \mapsto \pm 1$.
:::

::: solution exr:rgal-standard-s4
Cho $U \ne 0$ là một biểu diễn con của $V_0$ và $w \in U$ với $w \ne 0$. Các tọa độ của $w$ có tổng bằng $0$ và không đều bằng $0$, nên chúng không bằng nhau hết: $w_i \ne w_j$ với một cặp $i, j$ nào đó. Phép chuyển vị $(i\ j)$ đổi chỗ tọa độ $i$ và tọa độ $j$, nên $w - (i\ j)w = (w_i - w_j)(e_i - e_j)$. Vectơ này nằm trong $U$, nên $e_i - e_j \in U$. Một hoán vị $\pi$ biến $e_i - e_j$ thành $e_{\pi(i)} - e_{\pi(j)}$, nên mọi $e_a - e_b$ đều nằm trong $U$. Các vectơ này sinh ra $V_0$, nên $U = V_0$. Lập luận này dùng được với mọi $n \ge 2$ trên mọi trường có đặc số không chia hết $n$. Điều kiện đó cần cho bước "không bằng nhau hết": nếu đặc số chia hết $n$ thì $(1, \dots, 1) \in V_0$.
:::

::: solution exr:rgal-tensor-square
1. Phép đổi chỗ $\tau$ giao hoán với $g$, nên $\mathrm{Sym}$ và $\mathrm{Alt}$ là các biểu diễn con theo @prop:rgal-kernel-image. Theo A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ như các không gian vectơ, nên cũng như các biểu diễn.
2. Cho $A = \rho(g)$ và $T = A \otimes A$. Vết của $T$ trên $V \otimes V$ là $(\operatorname{tr}A)^2$. Vết của $\tau T$ là $\sum_{i, j} (\tau T)_{(i,j),(i,j)} = \sum_{i,j} a_{ji}a_{ij} = \operatorname{tr}(A^2)$. Trên $\mathrm{Sym}$, $\tau T = T$, và trên $\mathrm{Alt}$, $\tau T = -T$. Vậy $\operatorname{tr}T|_{\mathrm{Sym}} + \operatorname{tr}T|_{\mathrm{Alt}} = (\operatorname{tr}A)^2$ và $\operatorname{tr}T|_{\mathrm{Sym}} - \operatorname{tr}T|_{\mathrm{Alt}} = \operatorname{tr}(A^2)$. Do đó vết trên $\mathrm{Sym}$ là $\tfrac{1}{2}((\operatorname{tr}A)^2 + \operatorname{tr}A^2)$ và vết trên $\mathrm{Alt}$ là $\tfrac{1}{2}((\operatorname{tr}A)^2 - \operatorname{tr}A^2)$.
3. Với tam giác, $(\operatorname{tr}, \operatorname{tr}(g^2))$ bằng $(2, 2)$ tại $1$, $(-1, -1)$ tại $r$ và $(0, 2)$ tại $s_1$. Các vết trên $\mathrm{Sym}$ là $3, 0, 1$ và trên $\mathrm{Alt}$ là $1, 1, -1$, như trong @sec:rgal-constructions.
:::

::: solution exr:rgal-lift-s4
1. Một biểu diễn $\rho$ có $N \subseteq \ker\rho$ thì không đổi trên các lớp kề của $N$, nên $\bar\rho(gN) = \rho(g)$ xác định tốt, và nó là một đồng cấu vì $\rho$ là một đồng cấu. Phép này là nghịch đảo của phép nâng. Hai biểu diễn có cùng không gian và cùng tập các ánh xạ $\rho(g)$, nên chúng có cùng các biểu diễn con, và biểu diễn này bất khả quy khi và chỉ khi biểu diễn kia bất khả quy.
2. Ánh xạ $S_4 \to S_3$ biến $(1\ 2)$ thành một phép chuyển vị, $(1\ 2\ 3)$ thành một $3$-chu trình, $(1\ 2)(3\ 4)$ thành $1$, và $(1\ 2\ 3\ 4)$ thành một phép chuyển vị, vì nó đổi chỗ $\{12|34\}$ và $\{14|23\}$ và giữ nguyên $\{13|24\}$. Các vết là $0$, $-1$, $2$ và $0$. $V$ không trung thành, vì hạt nhân của nó là $V_4$. Theo phần 1 và @prop:rgal-s3-irreducible, nó bất khả quy.
:::

::: solution exr:rgal-cube-diagonals
Phép kiểm thử `TestCubeDiagonals` trong `examples/A8/fingroup/fingroup_test.go` làm việc này. Nó liệt kê $8$ đỉnh của $[-1, 1]^3$ và viết hai phép quay thành các hoán vị của các đỉnh. Sau đó `Closure` tìm ra $24$ phép quay. Mỗi đường chéo được gọi tên theo đỉnh của nó có tọa độ thứ nhất bằng $1$. Một phép quay biến đường chéo của $v$ thành đường chéo chứa ảnh của đỉnh đó. `CheckRep` với hai ma trận $4 \times 4$ của các phần tử sinh trả về cả $24$ ma trận và xác nhận một biểu diễn. $24$ ma trận này phân biệt, như @sec:rgal-examples đã chứng minh. Các vết là số đường chéo được giữ cố định. Vết bằng $4$ một lần, tại phép đồng nhất, và bằng $2$ sáu lần, tại các phép quay nửa vòng quanh các trục đi qua trung điểm của hai cạnh đối nhau. Vết bằng $1$ tám lần, tại các phép quay một phần ba vòng, và bằng $0$ chín lần, tại sáu phép quay một phần tư vòng và ba phép quay nửa vòng quanh các trục qua tâm các mặt.
:::

::: solution exr:rgal-lean-inverse
```lean
import Mathlib

example {k G V : Type*} [CommRing k] [Group G] [AddCommGroup V] [Module k V]
    (ρ : Representation k G V) (g : G) : ρ g⁻¹ * ρ g = 1 := by
  rw [← map_mul, inv_mul_cancel, map_one]
```
Phép viết lại thứ nhất biến $\rho(g^{-1})\rho(g)$ thành $\rho(g^{-1}g)$, phép thứ hai biến $g^{-1}g$ thành $1$, và phép thứ ba dùng $\rho(1) = 1$.
:::

::: solution exr:rgal-abelian-closed
1. Nếu $\dim V = 1$ thì mọi vectơ khác không đều dùng được. Ngược lại, nếu mọi ánh xạ trong tập là một vô hướng thì mọi $v \ne 0$ đều dùng được. Nếu không, gọi $T$ là một ánh xạ trong tập không phải là vô hướng. Nó có một trị riêng $\lambda$, vì $k$ đóng đại số, và $E = \ker(T - \lambda I)$ thỏa $0 \ne E \ne V$. Với $S$ trong tập và $v \in E$, $TSv = STv = \lambda Sv$, nên $SE \subseteq E$. Theo quy nạp, các ánh xạ thu hẹp trên $E$ có một vectơ riêng chung, và đó là một vectơ riêng chung trong $V$.
2. Cho $V$ bất khả quy. Các ánh xạ $\rho(g)$ giao hoán với nhau, nên chúng có một vectơ riêng chung $v$, và đường thẳng của $v$ là một biểu diễn con. Vậy $V$ là đường thẳng đó.
3. $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ có $A^2 = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ và $A^3 = I$ trên $\mathbb{F}_2$, nên $g \mapsto A$ là một biểu diễn. Đa thức đặc trưng của nó là $x^2 + x + 1$, không có nghiệm trong $\mathbb{F}_2$, nên $A$ không có vectơ riêng và không có đường thẳng bất biến. Vậy biểu diễn này bất khả quy bậc $2$, và phần 2 không đúng trên trường $\mathbb{F}_2$, vốn không đóng đại số.
:::

::: solution exr:rgal-p-group
1. Vì $k$ có đặc số $p$, nó chứa $\mathbb{F}_p$. Bao tuyến tính $W$ của hữu hạn vectơ $gv$ có số chiều $d \ge 1$ trên $\mathbb{F}_p$, nên $|W| = p^d$. Mỗi $\rho(h)$ là $\mathbb{F}_p$-tuyến tính và hoán vị các vectơ $gv$, nên nó biến $W$ vào chính nó, và $G$ tác động trên tập $W$.
2. Theo A3, @prop:act-fixed-points-mod-p, $|W^G| \equiv |W| = p^d \equiv 0 \pmod p$. Vectơ $0$ được giữ cố định, nên $|W^G| \ge 1$ và do đó $|W^G| \ge p \ge 2$. Vậy có một vectơ cố định $w \ne 0$, và $w \in V^G$.
3. Nếu $V$ bất khả quy thì $V^G$ là một biểu diễn con khác không, nên $V = V^G$, và mỗi $g$ tác động trên $V$ như phép đồng nhất. Khi đó mỗi đường thẳng là một biểu diễn con, nên $\dim V = 1$ và $V$ là biểu diễn tầm thường.
:::

::: solution exr:rgal-faithful-cyclic
Cho $\rho$ trung thành và bất khả quy. Theo @thm:rgal-abelian-degree-one, nó có bậc $1$, nên $\rho$ là một đồng cấu đơn ánh $G \to \mathbb{C}^{\times}$, và $H = \rho(G)$ có $m = |G|$ phần tử. Theo định lý Lagrange, mỗi $z \in H$ thỏa $z^m = 1$. Đa thức $z^m - 1$ có đúng $m$ nghiệm $e^{2\pi i j/m}$. Vậy $H$ là tập các nghiệm này, tức là nhóm cyclic sinh bởi $e^{2\pi i/m}$, và $G \cong H$ là nhóm cyclic. Ngược lại, $C_n$ có biểu diễn trung thành $g \mapsto \zeta$, nên mọi nhóm cyclic đều có một biểu diễn như vậy.
:::

::: solution exr:rgal-klein-f2
1. $\mathrm{GL}_2(\mathbb{F}_2)$ có $6$ phần tử: $I$, ba ma trận đã cho, và $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ và $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. Hai ma trận sau cùng có cấp $3$, như trong @exr:rgal-abelian-closed. Ba ma trận đã cho có bình phương bằng $I$. Với hai ma trận trong số đó, tích của chúng là một trong hai phần tử cấp $3$, và tích theo thứ tự ngược lại là nghịch đảo của nó, tức là phần tử cấp $3$ còn lại. Vậy không có hai ma trận nào giao hoán với nhau.
2. Một đồng cấu biến $a$ và $b$ thành các ma trận giao hoán với nhau có bình phương bằng $I$. Theo phần 1, cặp $(\rho(a), \rho(b))$ là $(I, I)$, hoặc $(t, I)$, $(I, t)$ hay $(t, t)$ với một trong ba ma trận $t$. Mỗi cặp như vậy cho một đồng cấu, vì $C_2 \times C_2$ chỉ đòi hỏi $a^2 = b^2 = 1$ và $ab = ba$. Như vậy có $1 + 3 \cdot 3 = 10$ đồng cấu.
3. Cho $t \ne I$ với $t^2 = I$. Trên $\mathbb{F}_2$, $(t - I)^2 = t^2 - I = 0$, nên $t - I$ có hạng $1$, và hạt nhân của nó là một đường thẳng $L_t$, cũng là đường thẳng riêng duy nhất của $t$. Vậy một đồng cấu không tầm thường giữ $L_t$ và không giữ đường thẳng nào khác, và $L_t$ không có phần bù bất biến. Các biểu diễn tương đương có cùng hạt nhân, là một trong ba nhóm con cấp $2$: $\langle b \rangle$, $\langle a \rangle$ hoặc $\langle ab \rangle$. Hai biểu diễn có cùng hạt nhân chỉ khác nhau ở cách chọn $t$, và ba ma trận $t$ liên hợp với nhau trong $\mathrm{GL}_2(\mathbb{F}_2)$, vì nhóm này tác động trên ba vectơ khác không như $S_3$. Vậy có đúng $3$ lớp.
:::

::: solution exr:rgal-schur1905
1. Hạt nhân của $P$ là một không gian con của $\mathbb{C}^m$ được mọi $\rho(g)$ giữ, vì $P\rho(g)v = \sigma(g)Pv$. Tương tự, ảnh của $P$ được mọi $\sigma(g)$ giữ. Do tính bất khả quy, $\ker P$ là $0$ hoặc $\mathbb{C}^m$, và $\operatorname{im}P$ là $0$ hoặc $\mathbb{C}^n$. Nếu $P \ne 0$ thì $P$ là đơn ánh và toàn ánh, nên $m = n$ và $P$ khả nghịch. Nếu $\sigma = \rho$, gọi $c$ là một trị riêng của $P$. Khi đó $P - cI$ thỏa cùng điều kiện và không khả nghịch, nên $P - cI = 0$.
2. Với $h \in G$, $\sigma(h)P = \sum_g \sigma(hg)X\rho(g^{-1})$. Đặt $g' = hg$, khi đó $g^{-1} = g'^{-1}h$. Vậy $\sigma(h)P = \sum_{g'} \sigma(g')X\rho(g'^{-1})\rho(h) = P\rho(h)$.
3. Lấy $X = E_{jk}$. Phần tử $(i, l)$ của $P = \sum_g \sigma(g)E_{jk}\rho(g^{-1})$ là $\sum_g \sigma(g)_{ij}\rho(g^{-1})_{kl}$. Nếu $\rho$ và $\sigma$ không tương đương thì $P$ không thể khả nghịch, nên $P = 0$. Nếu $\sigma = \rho$ thì $P = cI$, và $mc = \operatorname{tr}P = \sum_g \operatorname{tr}(E_{jk}) = |G|\delta_{jk}$. Vậy phần tử $(i, l)$ là $c\delta_{il} = \tfrac{|G|}{m}\delta_{il}\delta_{jk}$. Đây là các hệ thức trực giao cho các phần tử ma trận, khởi đầu của Chương 3.
:::

::: solution exr:rgal-q8-real
1. Cho $U \ne 0$ là một biểu diễn con và $u \in U$ với $u \ne 0$. Khi đó $u, iu, ju, ku \in U$. Phép nhân bên phải với $u$ là một ánh xạ $\mathbb{R}$-tuyến tính khả nghịch của $\mathbb{H}$, vì $u$ có nghịch đảo $\bar u/|u|^2$, và nó biến cơ sở $1, i, j, k$ thành $u, iu, ju, ku$. Vậy bốn vectơ này sinh ra $\mathbb{H}$, và $U = \mathbb{H}$.
2. Một phép nhân bên phải $x \mapsto xq$ giao hoán với các phép nhân bên trái, vì phép nhân có tính kết hợp, nên nó là một ánh xạ đan xen. Ngược lại, cho $f$ là một ánh xạ đan xen và $q = f(1)$. Khi đó $f(i) = f(i \cdot 1) = iq$, $f(j) = jq$ và $f(k) = kq$, nên $f(x) = xq$ theo tính tuyến tính. Các phép nhân bên phải tạo thành một vành đẳng cấu với $\mathbb{H}^{\mathrm{op}} \cong \mathbb{H}$ (qua $x \mapsto \bar x$), một vành chia không giao hoán. Bổ đề Schur trên $\mathbb{R}$ cho một vành chia, không phải lúc nào cũng là $\mathbb{R}$.
3. Theo A6, @prop:artw-rq8, $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$, có năm môđun đơn: bốn môđun có số chiều $1$ và $\mathbb{H}$. Theo @thm:rgal-modules, $Q_8$ có năm biểu diễn bất khả quy trên $\mathbb{R}$: bốn đặc trưng tuyến tính với $i, j \mapsto \pm 1$, và biểu diễn $\mathbb{H}$ bậc $4$ của phần 1.
:::
