---
title: Định lý Wedderburn
source: content/A6-modules/11-artin-wedderburn/03-artw-wedderburn.md
source_hash: "aff4008f"
translator: agent
reviewed_by: ""
---

## Một vành Artin đơn là một vành ma trận

Các vành ma trận $M_n(D)$ là đơn và Artin trái. Năm 1908, Wedderburn chứng minh rằng với các đại số hữu hạn chiều thì không có vành nào khác [@wedderburn1908], và năm 1927 Artin mở rộng kết quả này cho các vành thỏa mãn cả hai điều kiện dây chuyền trên các iđêan trái [@artin1927]. Về sau Hopkins chỉ ra rằng điều kiện dây chuyền giảm là đủ [@hopkins1939], như Chương 12 giải thích. Chứng minh dưới đây chỉ dùng điều kiện đó.

::: theorem thm:artw-wedderburn (Định lý Wedderburn)
Cho $R$ là một vành đơn Artin trái. Khi đó $R \cong M_n(D)$ với một vành chia $D$ và một số nguyên $n \geq 1$. Số nguyên $n$ là duy nhất, và $D$ là duy nhất sai khác một đẳng cấu.
:::

::: lean thm:artw-wedderburn
:::

Chứng minh gồm bốn bước (@fig:artw-wedderburn-plan). Vành $R$ có một iđêan trái tối tiểu $L$. Khi đó ${}_R R$ là tổng của các bản sao của $L$. Các tự đồng cấu của ${}_R R$ lập thành vành $R^{\mathrm{op}}$, và các tự đồng cấu của $L^n$ là các ma trận.

::: figure fig:artw-wedderburn-plan {fig=a6-artw-wedderburn-plan width=1.0}
Bốn bước của chứng minh @thm:artw-wedderburn, với $E = \operatorname{End}_R(L)$. Điều kiện Artin cho $L$, @lem:artw-minimal-semisimple cho $R \cong L^n$, @thm:lmod-end-of-r cho $\operatorname{End}_R({}_R R) \cong R^{\mathrm{op}}$, và @thm:ssm-end-isotypic cho các ma trận.
:::

::: proof
Bước 1. Vì $R \neq 0$ là Artin trái, tập các iđêan trái khác không có một phần tử tối tiểu $L$ (@def:flen-artinian-module). Đó là một iđêan trái tối tiểu.

Bước 2. Theo @lem:artw-minimal-semisimple, ${}_R R \cong L^n$ với một $n \geq 1$ nào đó.

Bước 3. Theo @thm:lmod-end-of-r, $R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R)$.

Bước 4. Đặt $E = \operatorname{End}_R(L)$, một vành chia theo bổ đề Schur (@thm:ssm-schur). Theo @thm:ssm-end-isotypic với một loại duy nhất, $\operatorname{End}_R(L^n) \cong M_n(E)$. Gộp lại,
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong \operatorname{End}_R(L^n) \cong M_n(E) . $$
Lấy vành đối của cả hai vế. Phép chuyển vị $A \mapsto A^{\mathsf{T}}$ là một đẳng cấu $M_n(E)^{\mathrm{op}} \cong M_n(E^{\mathrm{op}})$, vì $(AB)^{\mathsf{T}}$ tính trong $E$ bằng $B^{\mathsf{T}} A^{\mathsf{T}}$ tính trong $E^{\mathrm{op}}$. Vậy $R \cong M_n(D)$ với $D = E^{\mathrm{op}}$, một vành chia.

Tính duy nhất. Giả sử $R \cong M_n(D) \cong M_m(D')$. Theo @thm:artw-matrix-simple, sai khác một đẳng cấu, $R$ có đúng một môđun đơn $S$, và $S \cong D^n$. Vành tự đồng cấu của nó là $D^{\mathrm{op}}$, và cũng là $D'^{\mathrm{op}}$, nên $D \cong D'$. Các cột cho ${}_R R \cong S^n$ và ${}_R R \cong S^m$. Theo định lý Jordan-Hölder (@thm:flen-jordan-holder), độ dài của ${}_R R$ là duy nhất, nên $n = m$.
:::

Với $R = M_2(\mathbb{Q})$, chứng minh cho lại điều ta đã biết. Cột thứ nhất $L = C_1$ là một iđêan trái tối tiểu, ${}_R R = C_1 \oplus C_2 \cong L^2$, và $E = \operatorname{End}_R(L) \cong \mathbb{Q}$. Vậy $R \cong M_2(\mathbb{Q})$ với $n = 2$.

Sau @def:flen-left-artinian, Chương 9 đã lưu ý rằng điều kiện dây chuyền trái và điều kiện dây chuyền phải có thể khác nhau (@prop:flen-left-not-right). Với các vành đơn, chúng trùng nhau: một vành đơn Artin trái cũng là Artin phải, vì $M_n(D)$ là như vậy. Một vành đơn không Artin, chẳng hạn đại số Weyl, không phải là một vành ma trận trên một vành chia (@prop:artw-weyl-simple).

::: pitfall pit:artw-artinian-needed
Không thể bỏ điều kiện Artin, và cũng không thể bỏ tính đơn. Đại số Weyl là đơn và không Artin. Vành $\mathbb{Z}/4$ là Artin và không đơn, và nó không có dạng $M_n(D)$. Nó giao hoán, một $M_n(D)$ giao hoán là một trường, còn $\mathbb{Z}/4$ có phần tử lũy linh khác không $2$. Ngoài ra $2\mathbb{Z}/4$ là một iđêan lũy linh khác không (@sec:artw-nilpotent). Lưu ý rằng định lý dùng điều kiện Artin trái, không phải điều kiện trên các iđêan hai phía: một vành đơn chỉ có hai iđêan hai phía, nên điều kiện đó đúng với mọi vành đơn.
:::

## Quaternion trên các vành khác

Định lý Wedderburn cũng giúp phân biệt một vành ma trận với một vành chia bằng cách đếm. Cho $R$ là một vành đơn chứa một trường $k$ nằm trong tâm của nó, với $\dim_k R = 4$. Các iđêan trái của nó là các không gian con, nên $R$ là Artin trái, và $R \cong M_n(D)$ theo @thm:artw-wedderburn. Đẳng cấu này là $k$-tuyến tính, vì $k$ nằm trong tâm và được gửi vào các ma trận vô hướng của $Z(D)$. Vậy $4 = n^2 \dim_k D$, và $R$ là một vành chia ($n = 1$), hoặc $R \cong M_2(k)$. Một ước của không khác không loại trừ trường hợp thứ nhất.

Cho $\mathbb{H}_{\mathbb{Z}} = \{ a + bi + cj + dk : a, b, c, d \in \mathbb{Z} \}$, một vành con của $\mathbb{H}$, và cho $\mathbb{H}_m = \mathbb{H}_{\mathbb{Z}} / m \mathbb{H}_{\mathbb{Z}}$. Với một số nguyên tố lẻ $p$, vành $\mathbb{H}_p$ là đơn. Cho $J \neq 0$ là một iđêan và $x = a + bi + cj + dk \in J$, $x \neq 0$. Phép liên hợp bởi $i$ cố định $1$ và $i$, và đổi dấu $j$ và $k$. Vậy $x + ixi^{-1} = 2(a + bi)$ nằm trong $J$, và sau đó phép liên hợp bởi $j$ cho $4a, 4bi \in J$. Tương tự, $4cj, 4dk \in J$. Có một hệ số khác không, và $4$, $i$, $j$, $k$ là các phần tử khả nghịch, nên $J$ chứa một phần tử khả nghịch.

Với $p = 3$, vành $\mathbb{H}_3$ là đơn, có số chiều $4$ trên $\mathbb{F}_3$, và $\mathbb{F}_3$ nằm trong tâm của nó. Nó có một ước của không:
$$ (1 + i + j)(1 - i - j) = 1 - (i + j)^2 = 1 - (i^2 + ij + ji + j^2) = 1 + 2 = 3 = 0 . $$
Vậy $\mathbb{H}_3 \cong M_2(\mathbb{F}_3)$. Điều tương tự đúng với mọi số nguyên tố lẻ $p$, vì một vành chia hữu hạn là giao hoán (@exr:rng-wedderburn) và $ij \neq ji$ trong $\mathbb{H}_p$. Trên $\mathbb{Q}$, các quaternion hữu tỉ lập thành một vành chia, vì $(a + bi + cj + dk)(a - bi - cj - dk) = a^2 + b^2 + c^2 + d^2$.

## Chứng minh của Rieffel

Năm 1965, Rieffel đưa ra một chứng minh dài một trang không dùng đến các môđun nửa đơn [@rieffel1965]. Cho $L$ là một iđêan trái khác không của một vành $R$, và đặt $E = \operatorname{End}_R(L)$. Khi đó $L$ là một $E$-môđun trái với $f \cdot x = f(x)$. Mỗi $r \in R$ cho ánh xạ $\lambda(r) : L \to L$, $x \mapsto rx$. Ánh xạ này giao hoán với mọi $f \in E$, nên $\lambda(r) \in \operatorname{End}_E(L)$, và $\lambda : R \to \operatorname{End}_E(L)$ là một đồng cấu vành.

::: proposition prop:artw-rieffel (Định lý Rieffel) {lean="none: chứng minh của Rieffel cần một chuỗi bước với một iđêan hai phía, một lập luận dài mà Lean chưa có"}
Cho $R$ là một vành đơn, $L$ là một iđêan trái khác không, và $E = \operatorname{End}_R(L)$. Khi đó $\lambda : R \to \operatorname{End}_E(L)$ là một đẳng cấu vành.
:::

::: proof
Hạt nhân của $\lambda$ là một iđêan hai phía. Nó không chứa $1$, vì $\lambda(1)$ là ánh xạ đồng nhất của $L \neq 0$. Vậy hạt nhân bằng $0$, và $\lambda$ là đơn ánh.

Với $x \in L$, phép nhân bên phải $\rho_x : L \to L$, $y \mapsto yx$, là một đồng cấu $R$-môđun trái, nên $\rho_x \in E$. Cho $\varphi \in \operatorname{End}_E(L)$ và $l \in L$. Vì $\varphi$ giao hoán với $\rho_x$, ta có $\varphi(lx) = \varphi(l)x$ với mọi $x \in L$, tức là
$$ \varphi \circ \lambda(l) = \lambda(\varphi(l)) . $$ {#eq:artw-rieffel}
Vậy $\lambda(L)$ là một iđêan trái của $\operatorname{End}_E(L)$. Giờ $LR$ là một iđêan hai phía khác không của $R$, nên $LR = R$, và $1 = \sum_i l_i r_i$ với $l_i \in L$, $r_i \in R$. Theo @eq:artw-rieffel,
$$ \varphi = \varphi \circ \lambda(1) = \sum_i \varphi \circ \lambda(l_i) \circ \lambda(r_i) = \lambda\Bigl( \sum_i \varphi(l_i) r_i \Bigr) . $$
Vậy $\lambda$ là toàn ánh.
:::

Định lý Rieffel cho một chứng minh thứ hai của @thm:artw-wedderburn. Lấy $L$ tối tiểu. Khi đó $E$ là một vành chia theo bổ đề Schur, và $L$ là một không gian vectơ trên $E$. Giả sử $x_1, x_2, \dots$ độc lập tuyến tính trên $E$. Gọi $I_m$ là tập các $r \in R$ với $r x_1 = \dots = r x_m = 0$. Các iđêan trái này giảm dần. Bổ sung $x_1, \dots, x_{m+1}$ thành một cơ sở của $L$. Ánh xạ $E$-tuyến tính linh hóa $x_1, \dots, x_m$ và cố định các vectơ cơ sở còn lại thì không linh hóa $x_{m+1}$. Theo định lý Rieffel, nó là $\lambda(r)$ với một $r$ nào đó, nên $r \in I_m$ và $r \notin I_{m+1}$. Điều này mâu thuẫn với điều kiện Artin. Vậy $L \cong E^n$ với một $n$ nào đó, và theo @thm:lmod-end-free
$$ R \cong \operatorname{End}_E(E^n) \cong M_n(E^{\mathrm{op}}) . $$

::: check chk:artw-wedderburn
1. Với $R = M_3(\mathbb{H})$, $n$ và $D$ trong @thm:artw-wedderburn là gì?
2. Cho $R$ là vành đơn và Artin trái, có một môđun đơn với số chiều $6$ trên một trường $k$ nằm trong tâm. Nếu $\dim_k R = 36$, hãy tìm $n$ và $\dim_k D$, trong đó $R \cong M_n(D)$.
3. Trong định lý Rieffel với $R = M_2(\mathbb{Q})$ và $L = R$, $E$ là gì?
:::
