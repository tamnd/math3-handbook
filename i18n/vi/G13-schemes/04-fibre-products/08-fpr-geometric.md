---
title: "Điểm hình học"
source: content/G13-schemes/04-fibre-products/08-fpr-geometric.md
source_hash: "e1c987ad"
translator: agent
reviewed_by: ""
---

## Một điểm thực với hai đường thẳng phức

Đa thức $x^2 + y^2$ bất khả quy trên $\mathbb{R}$. Vậy $X = \operatorname{Spec}\mathbb{R}[x, y]/(x^2 + y^2)$ là một lược đồ nguyên. Trên $\mathbb{C}$ nó là $(x + iy)(x - iy)$, và $X_{\mathbb{C}}$ là hợp của hai đường thẳng. Hai đường thẳng cắt nhau tại gốc tọa độ, điểm duy nhất của $X$ có trường thặng dư $\mathbb{R}$ (@fig:fpr-geometric). Phép liên hợp phức đổi chỗ hai đường thẳng. Vậy trên $\mathbb{R}$ chúng là một đường cong.

::: figure fig:fpr-geometric {fig=g13-fpr-geometric width=0.9}
Lược đồ $x^2 + y^2 = 0$. Phía dưới: trên $\mathbb{R}$ có một đường cong bất khả quy với một điểm thực. Phía trên: trên $\mathbb{C}$ có hai đường thẳng, và phép liên hợp $\sigma$ đổi chỗ chúng. Các chấm rỗng là một điểm đóng của $X$ với trường thặng dư $\mathbb{C}$ và hai điểm nằm trên nó.
:::

Một tính chất vẫn còn đúng sau mọi mở rộng của trường cho biết nhiều hơn về các phương trình và ít hơn về trường. Ta đặt tên cho các tính chất như vậy bằng cụm từ *hình học*. Một điểm cũng có thể được lấy cùng với một trường đủ lớn.

::: definition def:fpr-geometric-point (Điểm hình học)
Một **điểm hình học** của một lược đồ $X$ là một cấu xạ $\operatorname{Spec}\Omega \to X$ với một trường đóng đại số $\Omega$.
:::

::: lean def:fpr-geometric-point
:::

Một điểm hình học là một điểm $x \in X$ cùng với một đồng cấu $\kappa(x) \to \Omega$ (@prop:schm-points). Cho $k$ là một trường với một bao đóng đại số $\overline{k}$, và cho $X$ là một $k$-lược đồ có một phủ gồm các phổ của các $k$-đại số hữu hạn sinh. Theo @eq:fpr-base-change, các $k$-cấu xạ $\operatorname{Spec}\overline{k} \to X$ là các điểm $\overline{k}$-hữu tỉ của $X_{\overline{k}}$. Theo @prop:nlst-residue-fields, chúng là các điểm đóng của các mảnh afin của $X_{\overline{k}}$. Với $X = \operatorname{Spec} k[x_1, \dots, x_n]/(F_1, \dots, F_r)$ chúng là các nghiệm trong $\overline{k}^n$. Một điểm đóng $x$ của $X$ là ảnh của nhiều nhất $[\kappa(x) : k]$ điểm trong số đó, mỗi $k$-đồng cấu $\kappa(x) \to \overline{k}$ cho một điểm.

## Các tính chất hình học

::: definition def:fpr-geometrically (Bất khả quy, rút gọn, liên thông hình học)
Cho $X$ là một lược đồ trên một trường $k$. Nó là một **lược đồ bất khả quy hình học** trên $k$ nếu $X_K$ là bất khả quy với mỗi trường mở rộng $K$ của $k$. Nó là *rút gọn hình học* nếu mỗi $X_K$ là rút gọn, và *liên thông hình học* nếu mỗi $X_K$ là liên thông. Nó là *nguyên hình học* nếu mỗi $X_K$ là nguyên.
:::

::: lean def:fpr-geometrically
:::

Trường $k$ là một phần của định nghĩa. Lược đồ $\operatorname{Spec}\mathbb{C}$ là bất khả quy hình học trên $\mathbb{C}$ nhưng không bất khả quy hình học trên $\mathbb{R}$. Định nghĩa đòi hỏi điều kiện với mọi trường $K$. Ta chứng tỏ rằng $K = \overline{k}$ là đủ. Phần đại số lấy từ G7.

::: lemma lem:fpr-domain (Các miền nguyên trên một trường đóng đại số) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một trường đóng đại số, và cho $A$ và $B$ là các $k$-đại số đều là miền nguyên. Khi đó $A \otimes_k B$ là một miền nguyên.
:::

::: proof
Cho $uv = 0$ trong $A \otimes_k B$. Chỉ có hữu hạn phần tử của $A$ và $B$ xuất hiện trong $u$ và $v$. Chúng sinh ra các đại số con $A_0$ và $B_0$, và $A_0 \otimes_k B_0 \to A \otimes_k B$ là đơn ánh, vì các môđun trên một trường là phẳng (@prop:injf-projective-flat). Vậy $uv = 0$ trong $A_0 \otimes_k B_0$. Vành này là một miền nguyên theo @cor:avar-tensor-domain. Do đó $u = 0$ hoặc $v = 0$.
:::

::: proposition prop:fpr-geometric-test (Bao đóng đại số là đủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ trên một trường $k$. Nếu $X_{\overline{k}}$ là bất khả quy thì $X$ là bất khả quy hình học.
:::

::: proof
*Một trường chung.* Cho $K$ là một trường mở rộng của $k$. Vành $\overline{k} \otimes_k K$ khác $0$. Gọi $L$ là một trường thặng dư của nó. Khi đó $L$ chứa $\overline{k}$ và $K$. Ta có $X_L = (X_K)_L$, và phép chiếu $X_L \to X_K$ là toàn ánh theo @prop:fpr-points. Ảnh của một không gian bất khả quy là bất khả quy. Vậy chỉ cần chứng tỏ $X_L$ là bất khả quy. Lược đồ này là $(X_{\overline{k}})_L$. Vậy ta có thể giả sử $k = \overline{k}$ và $X$ là bất khả quy.

*Chỉ cần xét các lược đồ rút gọn.* Phép nhúng đóng $X_{\mathrm{red}} \to X$ có phép đổi cơ sở $(X_{\mathrm{red}})_L \to X_L$. Đây là một phép nhúng đóng, và nó là toàn ánh theo @prop:fpr-points. Vậy nó là một phép đồng phôi, và ta có thể thay $X$ bằng $X_{\mathrm{red}}$. Lược đồ này là nguyên (@prop:schm-integral).

*Các mảnh nguyên.* Cho $U = \operatorname{Spec} A$ là một tập mở afin khác rỗng của $X$. Khi đó $A$ là một miền nguyên, và mảnh mở $U_L = \operatorname{Spec}(A \otimes_k L)$ của $X_L$ là bất khả quy theo @lem:fpr-domain. Hai mảnh như vậy $U_L$ và $V_L$ cắt nhau, vì $U \cap V \ne \varnothing$ và $X_L \to X$ là toàn ánh. Cho $O$ và $O'$ là các tập mở khác rỗng của $X_L$. Khi đó $O$ cắt một $U_L$ nào đó, và $O'$ cắt một $V_L$ nào đó. Trong không gian bất khả quy $U_L$, các tập mở khác rỗng $O \cap U_L$ và $U_L \cap V_L$ cắt nhau. Vậy $O$ cắt $V_L$. Trong $V_L$, các tập mở khác rỗng $O \cap V_L$ và $O' \cap V_L$ cắt nhau. Vậy $O \cap O' \ne \varnothing$.
:::

Điều tương tự đúng với các lược đồ liên thông. Bước cuối của lời giải của @exr:fpr-rational-connected chứng minh điều này. Với các lược đồ rút gọn, nó là một phần của kết quả tiếp theo.

## Rút gọn trên một trường hoàn chỉnh

::: proposition prop:fpr-perfect (Các lược đồ rút gọn trên một trường hoàn chỉnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ trên một trường $k$.

1. Nếu $k$ là hoàn chỉnh và $X$ là rút gọn thì $X$ là rút gọn hình học.
2. Với mỗi trường $k$: nếu $X_{\overline{k}}$ là rút gọn thì $X$ là rút gọn hình học.
:::

Nhắc lại rằng $k$ là hoàn chỉnh nếu mỗi đa thức bất khả quy trên $k$ là tách được (@def:sepn-perfect). Điều này đúng trong đặc số $0$, và trong đặc số $p$ nó đúng khi và chỉ khi mỗi phần tử là một lũy thừa bậc $p$ (@thm:sepn-perfect-fields).

::: proof
1. Lược đồ $X$ được phủ bởi các tập mở afin, nên ta cho $X = \operatorname{Spec} A$ với một $k$-đại số rút gọn $A$, và cho $K$ là một trường mở rộng của $k$. Ta chứng tỏ rằng $A \otimes_k K$ là rút gọn. Nhiều lần ta dùng việc $M \mapsto M \otimes_k N$ bảo toàn các đơn ánh trên trường $k$.

   *Các đại số hữu hạn sinh.* Một phần tử lũy linh của $A \otimes_k K$ là một tổng hữu hạn các tensor. Vậy nó nằm trong $A_0 \otimes_k K$ với một đại số con hữu hạn sinh $A_0$ của $A$. Đây là một vành con, và $A_0$ là rút gọn. Vậy ta có thể giả sử $A$ là hữu hạn sinh.

   *Các trường.* Bây giờ $A$ là vành Noether, nên nó có hữu hạn iđêan nguyên tố tối tiểu $\mathfrak{p}_1, \dots, \mathfrak{p}_m$ (@thm:prsp-components). Giao của chúng là căn lũy linh $(0)$. Gọi $F_i$ là trường các thương của $A/\mathfrak{p}_i$. Khi đó $A \to F_1 \times \dots \times F_m$ là đơn ánh, và $A \otimes_k K \to \prod_i F_i \otimes_k K$ cũng vậy. Vậy chỉ cần chứng tỏ $F \otimes_k K$ là rút gọn với mọi trường mở rộng hữu hạn sinh $F$ của $k$.

   *Một mở rộng tách được.* Vì $k$ là hoàn chỉnh, @lem:vdim-separating cho các phần tử $t_1, \dots, t_r$ của $F$ độc lập đại số trên $k$, sao cho $F$ là hữu hạn và tách được trên $E = k(t_1, \dots, t_r)$. Theo @thm:sepn-primitive-element ta có $F = E[y]/(G)$ với một đa thức bất khả quy tách được $G$. Vành $E \otimes_k K$ là một vành các phân thức của $k[t_1, \dots, t_r] \otimes_k K = K[t_1, \dots, t_r]$, với các mẫu số khác không. Vậy nó là một vành con của $M = K(t_1, \dots, t_r)$. Bây giờ $F$ là một $E$-môđun tự do. Vậy
   $$ F \otimes_k K = F \otimes_E (E \otimes_k K) \subseteq F \otimes_E M = M[y]/(G) . $$ {#eq:fpr-separable}
   Các đa thức $G$ và $G'$ có ước chung lớn nhất là $1$ trên $E$, và do đó cả trên $M$ (@thm:sepn-multiple-root). Vậy $G$ không có nhân tử bất khả quy bội nào trên $M$. Theo @thm:tnsm-fields, vành $M[y]/(G)$ là một tích các trường, và nó là rút gọn.
2. Cho $K$ là một trường mở rộng của $k$, và cho $L$ là một trường chứa $\overline{k}$ và $K$ như trong chứng minh của @prop:fpr-geometric-test. Trường $\overline{k}$ là hoàn chỉnh. Theo phần 1, lược đồ $X_L = (X_{\overline{k}})_L$ là rút gọn. Với một tập mở afin $\operatorname{Spec} A$ của $X$, vành $A \otimes_k K$ là một vành con của $A \otimes_k L$. Vậy $X_K$ là rút gọn.
:::

Một trường không hoàn chỉnh luôn có một phản ví dụ cho phần 1. Cho $a \in k$ không có căn bậc $p$ trong $k$, và cho $K = k(u)$ với $u^p = a$. Vì $a$ không có căn bậc $p$, đa thức $x^p - a$ là bất khả quy, và phép tính giống như trong phần 2 của @ex:fpr-fields: $K \otimes_k K = K[\varepsilon]/(\varepsilon^p)$. Vậy $\operatorname{Spec} K$ là rút gọn nhưng không rút gọn hình học trên $k$.

::: example ex:fpr-geometric (Các đường cong trên trường số hữu tỉ)
1. Đường tròn $C_{\mathbb{Q}}$ là nguyên hình học. Trên $\overline{\mathbb{Q}}$ đặt $u = x + iy$ và $v = x - iy$. Khi đó $x^2 + y^2 - 1 = uv - 1$, và vành là $\overline{\mathbb{Q}}[u, u^{-1}]$, một miền nguyên. Vậy $C_{\overline{\mathbb{Q}}}$ là bất khả quy và rút gọn, và ta áp dụng được hai mệnh đề trên.
2. Lược đồ $x^2 - 2y^2 = 0$ trên $\mathbb{Q}$ là nguyên. Trên $\mathbb{Q}(\sqrt{2})$ nó là hợp của hai đường thẳng. Nó là liên thông hình học, vì cả hai đường thẳng đều chứa gốc tọa độ.
3. Lược đồ $x^2 = 2$ trong $\mathbb{A}^2_{\mathbb{Q}}$ là nguyên với vành $\mathbb{Q}(\sqrt{2})[y]$. Trên $\mathbb{Q}(\sqrt{2})$ nó là hợp rời của hai đường thẳng. Nó không liên thông hình học.
:::

Trong ví dụ thứ ba không có điểm nào với trường thặng dư $\mathbb{Q}$. Điều này không phải ngẫu nhiên: một $k$-lược đồ liên thông có một điểm $k$-hữu tỉ là liên thông hình học (@exr:fpr-rational-connected).

::: check chk:fpr-geometric
1. Với những $c \in \mathbb{Q}$ nào thì lược đồ $x^2 - cy^2 = 0$ trong $\mathbb{A}^2_{\mathbb{Q}}$ là bất khả quy hình học? Với những $c$ nào thì nó là rút gọn hình học?
2. Lược đồ $\operatorname{Spec}\mathbb{Q}[x]/(x^3 - 2)$ có bao nhiêu điểm hình học với $\Omega = \mathbb{C}$? Lược đồ này có bao nhiêu điểm?
3. Cho $X$ là một lược đồ bất khả quy hình học trên $k$ và $K$ là một trường mở rộng của $k$. Lược đồ $X_K$ có bất khả quy hình học trên $K$ không?
4. Chứng minh của @prop:fpr-perfect dùng ở đâu việc $k$ là hoàn chỉnh?
:::
