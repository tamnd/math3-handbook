---
title: "Các bó khả nghịch"
source: content/G13-schemes/09-line-bundles-and-divisors/02-lbd-picard.md
source_hash: "65812459"
translator: agent
reviewed_by: ""
---

## Các bó có nghịch đảo

::: definition def:lbd-invertible (Bó khả nghịch) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một **bó khả nghịch** trên một lược đồ $X$ là một $\mathcal{O}_X$-môđun tự do địa phương hạng $1$ (@def:qcoh-locally-free). Ta cũng gọi nó là một [[algebraic-line-bundle|phân thớ đường]].
:::

Tên gọi này có lý do. Với một $\mathcal{O}_X$-môđun $\mathcal{L}$, ta viết $\mathcal{L}^\vee = \mathcal{H}om(\mathcal{L}, \mathcal{O}_X)$ cho [[sheaf-hom|đối ngẫu]] của nó.

::: proposition prop:lbd-inverse (Khả nghịch nghĩa là tự do địa phương hạng một) {lean="none: phát biểu dùng các bó khả nghịch, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ.

1. Nếu $\mathcal{L}$ là tự do địa phương hạng $1$ thì $\mathcal{L}^\vee$ cũng vậy, và $\mathcal{L}^\vee \otimes \mathcal{L} \to \mathcal{O}_X$, $\lambda \otimes s \mapsto \lambda(s)$, là một đẳng cấu.
2. Nếu $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun với $\mathcal{F} \otimes \mathcal{G} \cong \mathcal{O}_X$ thì $\mathcal{F}$ là tự do địa phương hạng $1$.
:::

::: proof
1. Khẳng định có tính địa phương, nên cho $\mathcal{L} = \mathcal{O}_X e$. Khi đó $\mathcal{L}^\vee = \mathcal{O}_X\lambda$ với $\lambda(e) = 1$, và $\lambda \otimes e \mapsto 1$.
2. Gọi $\varphi : \mathcal{F} \otimes \mathcal{G} \to \mathcal{O}_X$ là đẳng cấu đã cho, và lấy $x \in X$. Trên một lân cận mở afin $U$ của $x$, ta có $1 = \varphi(\sum_{i = 1}^r f_i \otimes g_i)$ với các lát cắt $f_i$ của $\mathcal{F}$ và $g_i$ của $\mathcal{G}$. Xét $\alpha : \mathcal{F}|_U \to \mathcal{O}_U^r$, $f \mapsto (\varphi(f \otimes g_i))_i$, và $\beta : \mathcal{O}_U^r \to \mathcal{F}|_U$, $(a_i) \mapsto \sum a_if_i$. Hợp thành $\beta\alpha$ gửi $f$ đến $\sum_i \varphi(f \otimes g_i)f_i$. Nó là hợp thành của đẳng cấu
$$ \mathcal{F} \to \mathcal{F} \otimes \mathcal{G} \otimes \mathcal{F}, \qquad f \mapsto \textstyle\sum_i f \otimes g_i \otimes f_i , $$
với đẳng cấu $\varphi \otimes 1$. Ánh xạ đầu là một đẳng cấu, vì $1 \mapsto \sum g_i \otimes f_i$ là nghịch đảo của $\mathcal{G} \otimes \mathcal{F} \to \mathcal{O}_X$, $g \otimes f \mapsto \varphi(f \otimes g)$. Vậy $\beta\alpha$ là một tự đẳng cấu của $\mathcal{F}|_U$, và $\mathcal{F}|_U$ đẳng cấu với một hạng tử trực tiếp của $\mathcal{O}_U^r$. Do đó nó tựa mạch lạc, và nó đến từ một môđun xạ ảnh hữu hạn sinh trên $\mathcal{O}_X(U)$. Môđun này có trình bày hữu hạn, và địa phương hóa của nó tại mỗi iđêan nguyên tố là tự do (@thm:flt-local-free). Vậy $\mathcal{F}|_U$ là tự do địa phương theo @prop:qcoh-free-modules. Điều tương tự đúng với $\mathcal{G}$. Tích của hai hạng là $1$, nên hạng của $\mathcal{F}$ là $1$.
:::

Tích tensor của hai bó khả nghịch là khả nghịch. Phép toán này kết hợp và giao hoán, sai khác một đẳng cấu, và $\mathcal{O}_X$ là phần tử trung hòa. Vậy ta được một nhóm.

::: definition def:lbd-picard (Nhóm Picard) {lean="none: Mathlib không có nhóm Picard của một lược đồ"}
**Nhóm Picard của một lược đồ** $X$ là nhóm $\operatorname{Pic}(X)$ gồm các lớp đẳng cấu của các bó khả nghịch trên $X$, với tích tensor. Nghịch đảo của lớp của $\mathcal{L}$ là lớp của $\mathcal{L}^\vee$.
:::

Ta viết $\mathcal{L}^{-n} = (\mathcal{L}^\vee)^n$ với $n \geq 1$, và $\mathcal{L}^0 = \mathcal{O}_X$. Phép kéo lùi theo một cấu xạ $f : X \to Y$ bảo toàn các tích tensor và tính tự do địa phương (@prop:qcoh-pullback-rules). Vậy nó cho một đồng cấu $f^\ast : \operatorname{Pic}(Y) \to \operatorname{Pic}(X)$. Với một đường cong xạ ảnh trơn, đây là nhóm Picard của G7.

## Các phần tử khả nghịch trên các phần giao

Cho $\mathcal{L}$ là một bó khả nghịch trên $X$ và $X = \bigcup_i U_i$ là một phủ mở với các cơ sở $e_i$ của $\mathcal{L}|_{U_i}$. Trên $U_i \cap U_j$ có đúng một phần tử khả nghịch $g_{ij}$ với $e_j = g_{ij}e_i$. Đó là các *hàm chuyển*. Một lát cắt $s = s_ie_i$ thỏa mãn $s_i = g_{ij}s_j$, và
$$ g_{ij}g_{jl} = g_{il} \quad \text{trên } U_i \cap U_j \cap U_l . $$ {#eq:lbd-cocycle}

::: proposition prop:lbd-transition (Các phân thớ đường từ các phần tử khả nghịch) {lean="none: phát biểu dùng các bó khả nghịch, mà thư viện này chưa phát biểu"}
Cho $X = \bigcup_i U_i$ là một phủ mở.

1. Mỗi họ các phần tử khả nghịch $g_{ij} \in \mathcal{O}_X(U_i \cap U_j)^\times$ với @eq:lbd-cocycle là họ các hàm chuyển của một bó khả nghịch tự do trên mỗi $U_i$.
2. Hai họ $(g_{ij})$ và $(g_{ij}')$ cho các bó đẳng cấu với nhau khi và chỉ khi có các $u_i \in \mathcal{O}_X(U_i)^\times$ với $g_{ij}' = g_{ij}u_j/u_i$.
3. Các tích $g_{ij}g_{ij}'$ là các hàm chuyển của tích tensor, và các $g_{ij}^{-1}$ là các hàm chuyển của đối ngẫu.
:::

::: proof
1. Dán các bó $\mathcal{O}_{U_i}e_i$ bằng $e_j \mapsto g_{ij}e_i$ (@thm:lrs-glue-sheaves). Điều kiện ở đó là @eq:lbd-cocycle. Các ánh xạ này là tuyến tính, nên bó dán được là một $\mathcal{O}_X$-môđun.
2. Một đẳng cấu gửi cơ sở $e_i'$ đến một cơ sở $u_ie_i$ của bó thứ nhất, và khi đó $u_je_j = g_{ij}'u_ie_i$. Ngược lại, các $u_i$ như vậy xác định một đẳng cấu trên mỗi $U_i$, và các đẳng cấu này trùng nhau trên các phần giao.
3. Ta có $e_j \otimes e_j' = g_{ij}g_{ij}'\,e_i \otimes e_i'$. Với các cơ sở đối ngẫu, $e_j^\vee = g_{ij}^{-1}e_i^\vee$.
:::

::: example ex:lbd-p1 (Đường thẳng xạ ảnh trên một trường)
Cho $k$ là một trường và $\mathcal{L}$ là một bó khả nghịch trên $\mathbb{P}^1_k = U_0 \cup U_1$. Một môđun tự do địa phương hạng $1$ trên miền iđêan chính $k[x_1/x_0]$ là tự do, theo @prop:lbd-dedekind dưới đây. Vậy $\mathcal{L}$ là tự do trên $U_0$ và trên $U_1$, và nó được cho bởi một phần tử khả nghịch $g_{01}$ của $k[t, t^{-1}]$ với $t = x_1/x_0$. Các phần tử khả nghịch là $ct^d$ với $c \in k^\times$ và $d \in \mathbb{Z}$. Các phần tử khả nghịch trên $U_0$ và trên $U_1$ là các hằng số. Vậy $\operatorname{Pic}(\mathbb{P}^1_k) \cong \mathbb{Z}$, và $d$ ứng với $\mathcal{O}(d)$, có các cơ sở là $x_0^d$ và $x_1^d$.
:::

Nếu hai đường thẳng được dán bằng $u = t$ chứ không phải bằng $u = t^{-1}$, thì cùng phép tính ấy cho $\mathbb{Z}$ với đường thẳng có hai gốc (@exr:lbd-two-origins).

## Các lớp iđêan

::: proposition prop:lbd-dedekind (Các iđêan phân và nhóm Picard)
Cho $A$ là một miền nguyên với trường các thương $K$. Quy tắc $I \mapsto \widetilde{I}$ cho một đẳng cấu từ nhóm các iđêan phân khả nghịch, chia cho nhóm các iđêan phân chính, lên $\operatorname{Pic}(\operatorname{Spec} A)$. Với một miền Dedekind $A$, đó là một đẳng cấu
$$ \operatorname{Cl}(A) \cong \operatorname{Pic}(\operatorname{Spec} A) $$ {#eq:lbd-dedekind}
từ nhóm lớp của A7 (@def:dede-class-group).
:::

::: proof
*Bó này khả nghịch.* Cho $I$ là một iđêan phân khả nghịch. Nó là một môđun xạ ảnh hữu hạn sinh theo @lem:dede-invertible. Vậy nó có trình bày hữu hạn, và $I_{\mathfrak{p}}$ là tự do với mỗi iđêan nguyên tố $\mathfrak{p}$ (@thm:flt-local-free). Hạng của nó là $1$, vì $I \otimes_A K = K$. Theo @prop:qcoh-free-modules, bó $\widetilde{I}$ khả nghịch.

*Đó là một đồng cấu.* Ánh xạ $I \otimes_A J \to IJ$ là toàn ánh. Tại một iđêan nguyên tố $\mathfrak{p}$ ta có $I_{\mathfrak{p}} = aA_{\mathfrak{p}}$ với $a \neq 0$, và ánh xạ trở thành $a \otimes b \mapsto ab$, là đơn ánh. Vậy nó là một đẳng cấu, và $\widetilde{I} \otimes \widetilde{J} \cong \widetilde{IJ}$.

*Hạt nhân.* Bó $\widetilde{I}$ là tự do khi và chỉ khi có một đẳng cấu môđun $A \to I$. Điều này nghĩa là $I = \alpha A$, trong đó $\alpha$ là ảnh của $1$.

*Đó là một toàn ánh.* Cho $\mathcal{L}$ là một bó khả nghịch, $\mathcal{L} = \widetilde{M}$. Môđun $M$ là hữu hạn sinh (@prop:qcoh-finite-type). Hạt nhân của một toàn ánh $A^n \to M$, xét một cách địa phương, là một hạng tử trực tiếp của $A^n$, nên nó hữu hạn sinh vì cùng lý do. Vậy $M$ có trình bày hữu hạn và tự do địa phương, do đó là xạ ảnh (@prop:flt-projective). Nó không có xoắn, vì điều này đúng tại mỗi iđêan nguyên tố. Vậy $M$ là một môđun con của $M \otimes_A K \cong K$, và như thế nó là một iđêan phân khác không hữu hạn sinh. Một iđêan phân xạ ảnh là khả nghịch, như ta đã thấy trong A7 sau @lem:dede-invertible.

Nếu $A$ là một miền Dedekind thì mỗi iđêan phân khác không đều khả nghịch (@thm:dede-invertible).
:::

::: lean prop:lbd-dedekind
:::

Với một miền iđêan chính, cả hai nhóm đều là $0$. Với $A = \mathbb{Z}[\sqrt{-5}]$, nhóm lớp có hai phần tử (@prop:dede-class-z-sqrt-5). Vậy sai khác một đẳng cấu, có hai phân thớ đường trên $\operatorname{Spec}\mathbb{Z}[\sqrt{-5}]$: bó cấu trúc và $\widetilde{P}$.

Trên phổ của một vành địa phương, mỗi bó khả nghịch đều tự do, vì tập mở duy nhất chứa điểm đóng là cả không gian. Vậy $\operatorname{Pic}$ thấy được các mảnh địa phương khớp với nhau thế nào, và không thấy gì khác.

::: check chk:lbd-picard
1. Cho $\mathcal{L}$ là một bó khả nghịch trên $X$ và $s \in \Gamma(X, \mathcal{L})$ là một lát cắt sinh ra mỗi thớ. Chứng tỏ rằng $\mathcal{L} \cong \mathcal{O}_X$.
2. Bó $\mathcal{L}$ có hàm chuyển $g_{01} = -t^2$ trên $\mathbb{P}^1_{\mathbb{Q}}$. Đó là $\mathcal{O}(d)$ nào? Tìm các lát cắt của nó.
3. Tính $\operatorname{Pic}$ của $\operatorname{Spec}\mathbb{Z}/12$ và của $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$.
4. Cho $f : \mathbb{P}^1_k \to \mathbb{P}^1_k$ là $(x_0 : x_1) \mapsto (x_0^3 : x_1^3)$. Mô tả $f^\ast$ trên $\operatorname{Pic}(\mathbb{P}^1_k) = \mathbb{Z}$.
:::
