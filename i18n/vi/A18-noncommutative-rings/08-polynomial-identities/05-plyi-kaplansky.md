---
title: "Định lý Kaplansky"
source: content/A18-noncommutative-rings/08-polynomial-identities/05-plyi-kaplansky.md
source_hash: "6753ffbc"
translator: agent
reviewed_by: ""
---

Một đại số nguyên thủy có một đồng nhất thức đa thức là một đại số ma trận trên một vành chia. Chiều của đại số đó trên tâm của nó là một số chính phương $n^2$, và bậc của đồng nhất thức ít nhất là $2n$.

Trong mục này, $k$ là một trường, và mọi đại số đều có đơn vị. Ta dùng các quy ước của Chương 5. Cho $A$ là một vành nguyên thủy trái, cho $V$ là một $A$-môđun trái đơn trung thành, và cho $D$ là vành chia của $V$. Vậy $D = \operatorname{End}_A(V)^{\mathrm{op}}$ tác động lên $V$ từ bên phải, và $V$ là một không gian vectơ phải trên $D$ (@sec:prmt-primitive).

## Kích thước của các ma trận

::: lemma lem:plyi-primitive-bound (Các đại số nguyên thủy có một đồng nhất thức) {lean="none: Mathlib has no primitive rings"}
Cho $A$ là một $k$-đại số, đồng thời là một vành nguyên thủy trái, và thỏa một đồng nhất thức bậc $d$. Cho $V$ là một $A$-môđun trái đơn trung thành với vành chia $D$.

1. Với $\lambda \in k$, ánh xạ $v \mapsto (\lambda 1) v$ là một phần tử $\lambda_D$ của tâm của $D$. Ánh xạ $\lambda \mapsto \lambda_D$ làm cho $D$ thành một $k$-đại số.
2. Chiều $m = \dim V_D$ là hữu hạn, và $2m \leq d$.
3. Có một đẳng cấu $k$-đại số $A \cong M_m(D)$, trong đó $\lambda \in k$ tác động lên $M_m(D)$ như ma trận $\lambda_D I$.
4. $k$-đại số $D$ thỏa mọi đồng nhất thức của $A$.
:::

::: proof
1. Phần tử $\lambda 1$ nằm trong tâm của $A$, nên $v \mapsto (\lambda 1) v$ là $A$-tuyến tính: $(\lambda 1)(av) = a((\lambda 1) v)$. Vậy ánh xạ này nằm trong $\operatorname{End}_A(V)$, và $\lambda_D$ ký hiệu phần tử tương ứng của $D$. Mỗi $\delta \in D$ là $A$-tuyến tính, nên $\delta$ giao hoán với $\lambda_D$ như các ánh xạ, và $\lambda_D$ nằm trong tâm của $D$. Ánh xạ $\lambda \mapsto \lambda_D$ là một đồng cấu vành vào tâm, nên nó làm cho $D$ thành một $k$-đại số. Tác động của $\lambda 1$ lên $V$ là $v \mapsto v \lambda_D$.

2. Cho $W$ là một không gian con của $V$ với $\dim W_D = t$ hữu hạn và $t \geq 1$. Theo phần 2 của @thm:prmt-structure, tập $A_W = \{ a \in A : aW \subseteq W \}$ là một vành con của $A$, tập $\operatorname{Ann}(W)$ là một iđêan của $A_W$, và phép thu hẹp cho một đẳng cấu vành $\pi : A_W / \operatorname{Ann}(W) \to M_t(D)$. Ở đây ta dùng một cơ sở $w_1, \dots, w_t$ của $W_D$ và @eq:prmt-end-matrices. Vì $(\lambda 1) W = W \lambda_D \subseteq W$, vành $A_W$ là một $k$-đại số con của $A$. Phần tử $\lambda 1$ tác động lên $W$ bởi $w_j \mapsto w_j \lambda_D$, nên $\pi$ biến lớp của $\lambda 1$ thành ma trận vô hướng $\lambda_D I$. Vậy $\pi$ là $k$-tuyến tính khi $\lambda$ tác động lên $M_t(D)$ như $\lambda_D I$.

Ánh xạ $\lambda \mapsto \lambda_D$ là đơn ánh, vì $D \neq 0$ và $k$ là một trường. Cho $\varphi_0 : M_t(k) \to M_t(D)$ là ánh xạ áp dụng ánh xạ đó cho từng phần tử. Khi đó $\varphi_0$ là đơn ánh, $k$-tuyến tính và bảo toàn phép nhân, vì các phần tử $\lambda_D$ giao hoán với nhau. Ảnh của $\varphi_0$ là một $k$-đại số con của $M_t(D)$. Đặt $S = \pi^{-1}(\varphi_0(M_t(k)))$ và $\varphi = \pi^{-1} \circ \varphi_0 : M_t(k) \to S$. Khi đó @cor:plyi-staircase-bound, áp dụng cho đại số con $A_W$ và iđêan $\operatorname{Ann}(W)$ của nó, cho $2t \leq d$.

Nếu $\dim V_D$ vô hạn, thì với mỗi $t$ có $t$ vectơ của $V$ độc lập tuyến tính trên $D$. Các vectơ này sinh một không gian con $W$ với $\dim W_D = t$, nên $2t \leq d$ với mọi $t$. Điều này sai với $t = d$. Vậy $m = \dim V_D$ hữu hạn, và $W = V$ cho $2m \leq d$.

3. Theo phần 1 của @thm:prmt-structure, ánh xạ $\rho$ là một đẳng cấu vành $A \to M_m(D)$. Đây là trường hợp $W = V$ của phần 2, nên $\rho(\lambda 1) = \lambda_D I$, và $\rho$ là $k$-tuyến tính.

4. Các ma trận vô hướng $\delta I$ với $\delta \in D$ tạo thành một $k$-đại số con của $M_m(D)$, và $\delta \mapsto \delta I$ là một đẳng cấu $k$-đại số từ $D$ lên đại số con này. Theo phần 3 và phần 4 của @prop:plyi-standard, $D$ thỏa mọi đồng nhất thức của $A$.
:::

Vậy một đồng nhất thức bậc $d$ buộc $A \cong M_m(D)$ với $m \leq d/2$. Còn phải chặn $D$. Ta dùng một trường con tối đại của $D$ và mở rộng trường vô hướng đến trường con đó.

Với một tập con $K$ của một vành $D$, tâm hóa tử của $K$ là $C_D(K) = \{ z \in D : z \kappa = \kappa z \text{ với mọi } \kappa \in K \}$. Một trường con của $D$ là một vành con đồng thời là một trường.

::: lemma lem:plyi-maximal-subfield (Các trường con tối đại) {lean="none: Mathlib has Subalgebra.centralizer but not this lemma"}
Cho $D$ là một vành chia với tâm $F$. Khi đó $D$ có một trường con $K$ với $F \subseteq K$ và $C_D(K) = K$.
:::

::: proof
Cho $\mathcal{S}$ là tập các trường con $L$ của $D$ với $F \subseteq L$, sắp thứ tự theo quan hệ bao hàm. Tập này chứa $F$. Cho $\mathcal{C}$ là một xích khác rỗng trong $\mathcal{S}$, và cho $U$ là hợp của các phần tử của $\mathcal{C}$. Hai phần tử của $U$ nằm trong một phần tử chung của $\mathcal{C}$. Vậy chúng giao hoán với nhau, tổng, hiệu và tích của chúng nằm trong $U$, và nghịch đảo của một phần tử khác không cũng vậy. Vậy $U \in \mathcal{S}$ là một cận trên của $\mathcal{C}$. Theo bổ đề Zorn (A2, @thm:fld-zorn), $\mathcal{S}$ có một phần tử tối đại $K$.

Vì $K$ giao hoán, $K \subseteq C_D(K)$. Cho $c \in C_D(K)$. Vành con $K[c]$ của $D$ sinh bởi $K$ và $c$ là giao hoán, vì $c$ giao hoán với $K$. Cho $L$ là tập các tích $u v^{-1}$ với $u, v \in K[c]$ và $v \neq 0$. Nếu $uv = vu$, thì $v^{-1} u = u v^{-1}$. Vậy mọi phần tử của $K[c]$ và nghịch đảo của chúng giao hoán với nhau, và $L$ giao hoán. Tập $L$ đóng với các phép toán:
$$ u v^{-1} \pm u' v'^{-1} = (u v' \pm u' v)(v v')^{-1} , \qquad u v^{-1} \cdot u' v'^{-1} = u u' (v v')^{-1} , $$
và $(u v^{-1})^{-1} = v u^{-1}$ với $u \neq 0$. Vậy $L$ là một trường con của $D$ với $K \subseteq L$. Vì $K$ tối đại, $L = K$, và $c \in K$.
:::

Một trường con $K$ như trong @lem:plyi-maximal-subfield là một trường con tối đại của $D$. Với một trường con $K$ của $D$ chứa tâm $F$, cả $D$ và $K$ đều là $F$-đại số. Vậy $D \otimes_F K$ là một $F$-đại số với tích $(\delta \otimes \kappa)(\delta' \otimes \kappa') = \delta \delta' \otimes \kappa \kappa'$ (A6, @thm:tnsm-algebra).

::: lemma lem:plyi-split (Vành chia được phân rã) {lean="none: Mathlib has Algebra.TensorProduct but no primitive rings"}
Cho $D$ là một vành chia, đồng thời là một $k$-đại số, và thỏa một đồng nhất thức bậc $d$. Cho $F$ là tâm của $D$, $K$ là một trường con của $D$ với $F \subseteq K$ và $C_D(K) = K$, và $B = D \otimes_F K$.

1. Quy tắc $(\delta \otimes \kappa) z = \delta z \kappa$ làm cho $D$ thành một $B$-môđun trái đơn trung thành. Vành chia của môđun này là $K$, tác động lên $D$ bằng phép nhân bên phải.
2. Chiều $r = \dim D_K$ là hữu hạn, $2r \leq d$, và $B \cong M_r(K)$ như các vành và như các $K$-không gian vectơ. Ở đây $\kappa \in K$ tác động lên $B$ bằng tích với $1 \otimes \kappa$, và lên $M_r(K)$ bằng tích với $\kappa I$.
3. Ta có $\dim_F D = r^2$.
:::

::: proof
1. *Tác động.* Ánh xạ $(\delta, \kappa) \mapsto (z \mapsto \delta z \kappa)$ từ $D \times K$ vào tập các ánh xạ cộng tính từ $D$ vào $D$ là $F$-song tuyến tính. Ánh xạ này $F$-cân bằng, vì $\delta c z \kappa = \delta z c \kappa$ với $c$ trong tâm $F$. Vậy nó cho một ánh xạ $F$-tuyến tính từ $B$ vào tập các ánh xạ cộng tính từ $D$ vào $D$. Ánh xạ đó bảo toàn phép nhân: $\delta (\delta' z \kappa') \kappa = \delta \delta' z \kappa \kappa'$, vì $K$ giao hoán. Ngoài ra $1 \otimes 1$ tác động như ánh xạ đồng nhất. Vậy $D$ là một $B$-môđun trái.

*Tính đơn.* Cho $z \neq 0$. Với mọi $y \in D$, ta có $(y z^{-1} \otimes 1) z = y$. Vậy mọi phần tử khác không đều sinh $D$, và $D$ là môđun đơn.

*Vành chia.* Cho $\psi : D \to D$ là $B$-tuyến tính, và đặt $c = \psi(1)$. Từ $\delta \otimes 1$, ta được $\psi(\delta) = \psi(\delta \cdot 1) = \delta c$. Từ $1 \otimes \kappa$, ta được $\psi(\kappa) = \psi(1) \kappa$, nên $\kappa c = c \kappa$ với mọi $\kappa \in K$. Do đó $c \in C_D(K) = K$. Ngược lại, với $c \in K$, ánh xạ $z \mapsto zc$ là $B$-tuyến tính, vì $\delta (zc) \kappa = (\delta z \kappa) c$. Vậy $\operatorname{End}_B(D)$ là tập các ánh xạ $z \mapsto zc$ với $c \in K$. Vì $K$ giao hoán, $c \mapsto (z \mapsto zc)$ là một đẳng cấu từ $K$ lên vành này và lên vành đối của vành này. Theo @eq:prmt-right-action, vành chia $K$ tác động lên $D$ bởi $z \cdot c = zc$.

*Tính trung thành.* Giả sử có một $\beta \neq 0$ trong $B$ tác động như $0$. Trong mọi $\beta$ như vậy, chọn một phần tử là một tổng $\beta = \sum_{i=1}^{s} \delta_i \otimes c_i$ với $s$ nhỏ nhất có thể. Các $c_i$ độc lập tuyến tính trên $F$. Nếu không, chẳng hạn $c_s = \sum_{i < s} f_i c_i$ với $f_i \in F$, thì $\beta = \sum_{i < s} (\delta_i + f_i \delta_s) \otimes c_i$ ngắn hơn. Bổ sung $c_1, \dots, c_s$ thành một cơ sở của $K$ trên $F$. Theo A6, @prop:tnsm-direct-sums, một phần tử $\sum_i \delta_i' \otimes c_i$ bằng $0$ chỉ khi mọi $\delta_i' = 0$. Mọi $\delta_i \neq 0$, vì có thể bỏ một số hạng có $\delta_i = 0$, và việc đó cho một $\beta$ ngắn hơn. Nói riêng, $\delta_1 \neq 0$. Phần tử $(\delta_1^{-1} \otimes 1) \beta$ cũng tác động như $0$ và có cùng độ dài, nên ta có thể lấy $\delta_1 = 1$.

Với mọi $y, z \in D$, ta có $\sum_i \delta_i (yz) c_i = 0$ và $\sum_i y \delta_i z c_i = 0$. Trừ hai đẳng thức: $\sum_{i \geq 2} (\delta_i y - y \delta_i) z c_i = 0$. Vậy $\beta' = \sum_{i \geq 2} (\delta_i y - y \delta_i) \otimes c_i$ tác động như $0$, với ít hơn $s$ số hạng. Theo cách chọn $s$, ta có $\beta' = 0$, và do đó $\delta_i y = y \delta_i$ với mọi $i$. Vì $y$ tùy ý, mỗi $\delta_i$ nằm trong $F$. Khi đó $\beta = 1 \otimes c$ với $c = \sum_i \delta_i c_i$, và $c \neq 0$, vì $\delta_1 = 1$ và các $c_i$ độc lập. Nhưng $\beta \cdot 1 = c \neq 0$, mâu thuẫn. Vậy $D$ là môđun trung thành.

2. Ảnh của $k$ nằm trong $F$. Theo @prop:plyi-linearization, $D$ thỏa một đồng nhất thức đa tuyến tính $h$ bậc $d' \leq d$. Theo phần 2 của @prop:plyi-extension, đại số $B$ thỏa $h$. Theo phần 1, $B$ là một vành nguyên thủy trái với vành chia $K$. Vậy @lem:plyi-primitive-bound cho: $r = \dim D_K$ hữu hạn, $2r \leq d' \leq d$, và $\rho : B \to M_r(K)$ là một đẳng cấu vành. Phần tử $1 \otimes \kappa$ tác động lên $D$ bởi $z \mapsto z \kappa$, nên $\rho(1 \otimes \kappa) = \kappa I$. Do đó $\rho$ là $K$-tuyến tính.

3. Theo phần 2, $\dim_K B = \dim_K M_r(K) = r^2$. Cho $(\delta_j)_{j \in J}$ là một cơ sở của $D$ trên $F$. Theo A6, @prop:tnsm-direct-sums, $B$ là tổng trực tiếp của các không gian con $\delta_j \otimes K$, và $\kappa \mapsto \delta_j \otimes \kappa$ là một song ánh $K$-tuyến tính từ $K$ lên $\delta_j \otimes K$. Vậy $\dim_K B$ là số phần tử của $J$, và $\dim_F D = r^2$.
:::

## Định lý

::: theorem thm:plyi-kaplansky (Kaplansky) {lean="none: Mathlib has no primitive rings or polynomial identities"}
Cho $k$ là một trường, và cho $A$ là một $k$-đại số, đồng thời là một vành nguyên thủy trái, và thỏa một đồng nhất thức đa thức bậc $d$. Cho $F$ là tâm của $A$. Khi đó $F$ là một trường, $A$ là một vành đơn, và $\dim_F A = n^2$ với một số nguyên $n$ sao cho $2n \leq d$. Chính xác hơn, $A \cong M_m(D)$ với một vành chia $D$ có tâm đẳng cấu với $F$ và có chiều $r^2$ trên tâm đó, và $n = mr$.
:::

Ta gọi kết quả này là **định lý Kaplansky về PI-đại số**. Kế hoạch chứng minh:

1. @lem:plyi-primitive-bound cho $A \cong M_m(D)$.
2. Tâm của $M_m(D)$ là tâm của $D$, nên tâm đó là một trường.
3. @lem:plyi-split cho: $D$ có chiều $r^2$ trên tâm của $D$.
4. Mở rộng trường vô hướng đến một trường con tối đại $K$ biến $A$ thành $M_{mr}(K)$, và cầu thang cho $2mr \leq d$.

::: proof
*Bước 1.* Theo @lem:plyi-primitive-bound, $A \cong M_m(D)$ như các $k$-đại số, trong đó $D$ là vành chia của một môđun đơn trung thành. Ta có thể thay $A$ bằng $M_m(D)$. Vành $M_m(D)$ là vành đơn theo A6, @thm:artw-matrix-simple.

*Bước 2.* Cho $F_D$ là tâm của $D$. Ta chỉ ra rằng tâm của $M_m(D)$ là $\{ cI : c \in F_D \}$. Một ma trận $cI$ như vậy giao hoán với mọi ma trận. Ngược lại, cho $z$ nằm trong tâm. Với các ma trận đơn vị cơ sở $E_{pq}$, ta có $(z E_{pq})_{ij} = z_{ip} \delta_{qj}$ và $(E_{pq} z)_{ij} = \delta_{ip} z_{qj}$. Với $j = q$ và $i \neq p$, điều này cho $z_{ip} = 0$. Với $i = p$ và $j = q$, điều này cho $z_{pp} = z_{qq}$. Vậy $z = cI$ với một $c \in D$, và $c \in F_D$, vì $cI$ giao hoán với mọi $\delta I$. Vậy $c \mapsto cI$ là một đẳng cấu $F_D \to F$, và $F$ là một trường.

*Bước 3.* Theo phần 4 của @lem:plyi-primitive-bound, $D$ thỏa đồng nhất thức bậc $d$. Cho $K$ là một trường con của $D$ như trong @lem:plyi-maximal-subfield. Theo @lem:plyi-split, $\dim_{F_D} D = r^2$, $2r \leq d$, và $D \otimes_{F_D} K \cong M_r(K)$.

*Bước 4.* Viết $B = D \otimes_{F_D} K$. Ta xem $M_m(D)$ là một $F_D$-đại số, với $c$ tác động như $cI$. Cho $\Phi : M_m(D) \otimes_{F_D} K \to M_m(B)$ biến $a \otimes \kappa$ thành ma trận có các phần tử $a_{pq} \otimes \kappa$. Ánh xạ này tồn tại, vì $(a, \kappa) \mapsto (a_{pq} \otimes \kappa)_{p,q}$ là $F_D$-song tuyến tính và cân bằng. Như một $F_D$-môđun phải, $M_m(D)$ là tổng trực tiếp của $m^2$ bản sao của $D$ ở các vị trí của ma trận. Vậy $\Phi$ là song ánh theo A6, @prop:tnsm-direct-sums. Ánh xạ $\Phi$ bảo toàn phép nhân trên các tensor thuần:
$$ \Phi(aa' \otimes \kappa \kappa')_{ps} = \sum_{q} a_{pq} a'_{qs} \otimes \kappa \kappa' = \sum_{q} (a_{pq} \otimes \kappa)(a'_{qs} \otimes \kappa') , $$
và vế phải là phần tử $(p, s)$ của $\Phi(a \otimes \kappa) \Phi(a' \otimes \kappa')$. Theo tính cộng tính, $\Phi$ bảo toàn phép nhân trên mọi phần tử. Vậy $M_m(D) \otimes_{F_D} K \cong M_m(B) \cong M_m(M_r(K))$. Cắt một ma trận cỡ $mr$ thành $m^2$ khối cỡ $r$. Tích của hai ma trận như vậy được tính theo từng khối, nên $M_m(M_r(K)) \cong M_{mr}(K)$ như các vành. Qua mọi ánh xạ này, $1 \otimes \kappa$ được biến thành $\kappa I$.

Theo @prop:plyi-linearization, $M_m(D)$ thỏa một đồng nhất thức đa tuyến tính $h$ có bậc không lớn hơn $d$. Theo phần 2 của @prop:plyi-extension, $M_m(D) \otimes_{F_D} K$ thỏa $h$. Đặt $n = mr$. Trường $K$ chứa ảnh của $k$, nên $M_n(K)$ chứa $k$-đại số con gồm các ma trận có phần tử trong ảnh này. Đại số con này đẳng cấu với $M_n(k)$ qua một song ánh $k$-tuyến tính bảo toàn phép nhân. Vậy @cor:plyi-staircase-bound cho $2n \leq d$.

Cuối cùng, $M_m(D)$ là tổng trực tiếp của $m^2$ bản sao của $D$ như một $F_D$-không gian vectơ. Vậy $\dim_F A = m^2 \dim_{F_D} D = m^2 r^2 = n^2$.
:::

Với một đồng nhất thức bậc $d$, các cặp $(m, r)$ có thể xảy ra là các cặp với $2mr \leq d$. @fig:plyi-kaplansky cho thấy các cặp này với $d = 12$.

::: figure fig:plyi-kaplansky {fig=a18-plyi-kaplansky width=0.6}
Các cặp $(m, r)$ mà @thm:plyi-kaplansky cho phép với một đồng nhất thức bậc $12$. Khi đó $A \cong M_m(D)$ với $D$ có chiều $r^2$ trên tâm, và $2mr \leq 12$. Mười bốn chấm nằm trên hoặc dưới đường cong $mr = 6$.
:::

Cận trong @thm:plyi-kaplansky là chặt đối với đồng nhất thức chuẩn. Đây là một hệ quả của định lý.

::: corollary cor:plyi-kaplansky-standard (Một đồng nhất thức chuẩn) {lean="none: Mathlib has no polynomial identities"}
Cho $k$ là một trường, và cho $A$ là một $k$-đại số, đồng thời là một vành nguyên thủy trái, và thỏa một đồng nhất thức đa thức. Cho $F$ là tâm của $A$, và $\dim_F A = n^2$. Khi đó $A$ thỏa $s_{2n}$.
:::

::: proof
Theo chứng minh của @thm:plyi-kaplansky, $A \otimes_F K \cong M_n(K)$ với một trường $K$ chứa $F$. Bổ sung $1$ thành một cơ sở của $K$ trên $F$. Theo A6, @prop:tnsm-direct-sums, ánh xạ $a \mapsto a \otimes 1$ từ $A$ vào $A \otimes_F K$ là đơn ánh. Ánh xạ này là một đồng cấu $k$-đại số. Đại số $M_n(K)$ thỏa $s_{2n}$ theo @thm:plyi-amitsur-levitzki. Vậy $A$ thỏa $s_{2n}$ theo phần 4 của @prop:plyi-standard.
:::

::: example ex:plyi-quaternions-kaplansky (Lại là các quaternion)
Tâm của $\mathbb{H}$ là $\mathbb{R}$. Cho $z = \alpha + \beta i + \gamma j + \delta k$. Khi đó $iz - zi = 2\gamma k - 2\delta j$, nên $z$ giao hoán với $i$ chỉ khi $\gamma = \delta = 0$. Theo cùng cách đó, $z$ giao hoán với $j$ chỉ khi $\beta = \delta = 0$. Theo @ex:plyi-quaternions, $\mathbb{H}$ thỏa $s_4$. $\mathbb{H}$ là một vành chia, nên nó là vành nguyên thủy trái: $\mathbb{H}$ là một môđun đơn trung thành trên chính nó. Vậy @thm:plyi-kaplansky áp dụng được với $d = 4$ và $m = 1$. Định lý cho $\dim_{\mathbb{R}} \mathbb{H} = r^2$ với $2r \leq 4$. Ở đây $r \neq 1$, vì $\mathbb{H}$ không giao hoán, nên $r = 2$. Điều này khớp với $\dim_{\mathbb{R}} \mathbb{H} = 4$.

Trường con $K = \mathbb{R} + \mathbb{R} i \cong \mathbb{C}$ là tối đại. Tâm hóa tử của $K$ là $K$, theo phép tính với $i$ ở trên. @lem:plyi-split cho $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \cong M_2(\mathbb{C})$, và $\mathbb{H}$ là một không gian vectơ phải chiều $2$ trên $\mathbb{C}$, với cơ sở $1, j$.
:::

::: check chk:plyi-kaplansky

1. Xem $A = M_3(\mathbb{C})$ là một $\mathbb{R}$-đại số. Tìm $m$, $D$, $F$, $r$ và $n$ trong @thm:plyi-kaplansky.
2. Một vành chia $D$ thỏa $s_4$ nhưng không thỏa $s_2$. Chiều của $D$ trên tâm của nó là bao nhiêu?
3. Cho $V$ là một không gian vectơ có chiều vô hạn trên $k$. Vì sao $\operatorname{End}_k(V)$ không thỏa đồng nhất thức đa thức nào?
:::
