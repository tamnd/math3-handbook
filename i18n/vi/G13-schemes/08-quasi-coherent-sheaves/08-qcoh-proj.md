---
title: "Các bó trên không gian xạ ảnh"
source: content/G13-schemes/08-quasi-coherent-sheaves/08-qcoh-proj.md
source_hash: "80da7728"
translator: agent
reviewed_by: ""
---

## Bó của một môđun phân bậc

Trên $\operatorname{Spec} A$, một môđun cho một bó. Trên không gian xạ ảnh, một môđun phân bậc cho một bó. Cho $A$ là một vành bất kỳ, $n \ge 0$, và $S = A[x_0, \dots, x_n]$ với phân bậc theo bậc của đa thức. Ta viết $\mathbb{P} = \mathbb{P}^n_A$. Theo @def:schm-projective-space, nó được dán từ các lược đồ afin $U_i = \operatorname{Spec} A_i$, trong đó $A_i = A[x_0/x_i, \dots, x_n/x_i]$ là vành các phần tử bậc $0$ trong $S_{x_i}$.

Trong A7, một môđun phân bậc có các bậc $n \ge 0$ (@def:hsam-graded-module). Ở đây ta cho phép các bậc âm. Một $S$-*môđun phân bậc* là một $S$-môđun với một phân tích $M = \bigoplus_{d \in \mathbb{Z}} M_d$ thành các nhóm con sao cho $S_e M_d \subseteq M_{d + e}$. Các môđun của A7 là các môđun có $M_d = 0$ với mọi $d < 0$. Với $e \in \mathbb{Z}$, *môđun dịch chuyển* $M(e)$ là $M$ với các bậc mới $M(e)_d = M_{d + e}$.

Với một phần tử thuần nhất $f \in S$ có bậc $e \geq 1$, môđun $M_f$ là phân bậc trên $S_f$: phân thức $m/f^r$ với $m \in M_d$ có bậc $d - re$. Ta viết $M_{(f)}$ cho phần bậc $0$ của nó. Vậy $S_{(x_i)} = A_i$, và $M_{(x_i)}$ là một môđun trên $A_i$.

::: lemma lem:qcoh-graded-pieces (Phần giao nhau) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M$ là một $S$-môđun phân bậc. Môđun $M_{(x_ix_j)}$ là địa phương hóa của $A_i$-môđun $M_{(x_i)}$ tại phần tử $x_j/x_i$ của $A_i$.
:::

::: proof
Trong $S_{x_i}$ các phần tử $x_j$ và $x_j/x_i$ chỉ khác nhau một nhân tử khả nghịch. Vậy $M_{x_ix_j}$ là địa phương hóa của $M_{x_i}$ tại $x_j/x_i$. Phần tử này có bậc $0$. Vậy phép địa phương hóa có thể làm trong từng bậc, và trong bậc $0$ nó chính là khẳng định.
:::

Trên phần giao $U_i \cap U_j$, tức là tập mở $D(x_j/x_i)$ của $U_i$, bó của $M_{(x_i)}$ là bó của $M_{(x_ix_j)}$. Bó của $M_{(x_j)}$ thu hẹp thành cùng bó ấy. Vậy các bó trên các $U_i$ dán được với nhau, khi ta lấy ánh xạ đồng nhất của $M_{(x_ix_j)}$ làm ánh xạ dán. Điều kiện đối chu trình trên $U_i \cap U_j \cap U_l$ đúng, vì mọi ánh xạ ở đó là ánh xạ đồng nhất của $M_{(x_ix_jx_l)}$. Theo @thm:lrs-glue-sheaves, ta được một bó.

::: definition def:qcoh-graded (Bó của một môđun phân bậc) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
*Bó của một môđun phân bậc* $M$ là bó tựa mạch lạc $\widetilde{M}$ trên $\mathbb{P}^n_A$ với $\Gamma(U_i, \widetilde{M}) = M_{(x_i)}$ và phép dán ở trên. **Bó xoắn Serre** là $\mathcal{O}(1) = \widetilde{S(1)}$, và ta đặt $\mathcal{O}(d) = \widetilde{S(d)}$ với mỗi $d \in \mathbb{Z}$. Với một $\mathcal{O}_{\mathbb{P}}$-môđun $\mathcal{F}$, ta viết $\mathcal{F}(d) = \mathcal{F} \otimes \mathcal{O}(d)$.
:::

Hàm tử $M \mapsto \widetilde{M}$ là khớp, vì trên mỗi $U_i$ nó là một phép địa phương hóa rồi lấy phần bậc $0$. Nó giao hoán với các tổng trực tiếp.

Bó $\mathcal{O}(d)$ trên $U_i$ là gì? Một phần tử bậc $d$ trong $S_{x_i}$ là $x_i^d$ nhân với một phần tử bậc $0$. Vậy
$$ \Gamma(U_i, \mathcal{O}(d)) = x_i^d A_i , $$ {#eq:qcoh-twist-basis}
và $\mathcal{O}(d)$ là tự do địa phương hạng $1$ với cơ sở $x_i^d$ trên $U_i$.

Nếu một lát cắt là $s_i x_i^d$ trên $U_i$ và $s_j x_j^d$ trên $U_j$ thì $s_i = (x_j/x_i)^d s_j$. Trên một trường, đó là các hàm chuyển của phân thớ đường $\mathcal{O}(d)$ của G7 (@def:vspc-twist, @eq:vspc-section).

::: proposition prop:qcoh-twist (Các phép xoắn) {lean="none: phát biểu dùng bó trên Proj của một môđun phân bậc, mà thư viện này chưa phát biểu"}
Với một $S$-môđun phân bậc $M$ và $d \in \mathbb{Z}$, ta có $\widetilde{M} \otimes \mathcal{O}(d) \cong \widetilde{M(d)}$. Nói riêng, $\mathcal{O}(d) \otimes \mathcal{O}(e) \cong \mathcal{O}(d + e)$, và $\mathcal{F}(d)(e) \cong \mathcal{F}(d + e)$ với mỗi $\mathcal{O}_{\mathbb{P}}$-môđun $\mathcal{F}$.
:::

::: proof
Trên $U_i$, ánh xạ $M_{(x_i)} \otimes_{A_i} x_i^d A_i \to M(d)_{(x_i)}$, $m \otimes x_i^d \mapsto x_i^d m$, là một đẳng cấu, vì $x_i$ là phần tử khả nghịch trong $S_{x_i}$. Nó là phép nhân trong $M_{x_i}$, nên các ánh xạ này trùng nhau trên các phần giao. Khẳng định thứ hai là trường hợp $M = S(d)$, với $e$ thay cho $d$. Khẳng định thứ ba suy ra từ khẳng định thứ hai.
:::

## Các lát cắt là các dạng

::: theorem thm:qcoh-sections (Các lát cắt của $\mathcal{O}(d)$) {lean="none: phát biểu dùng các bó xoắn trên Proj, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành, $n \ge 1$ và $d \in \mathbb{Z}$. Ánh xạ
$$ S_d \to \Gamma(\mathbb{P}^n_A, \mathcal{O}(d)) , $$ {#eq:qcoh-sections}
gửi một dạng $F$ đến lát cắt với giá trị $F \in x_i^d A_i$ trên mỗi $U_i$, là một đẳng cấu của các $A$-môđun. Với $d < 0$, cả hai vế là $0$.
:::

::: proof
Cho $L = S_{x_0 \cdots x_n} = A[x_0^{\pm 1}, \dots, x_n^{\pm 1}]$. Nó có một $A$-cơ sở gồm mọi đơn thức $x^a = x_0^{a_0} \cdots x_n^{a_n}$ với $a \in \mathbb{Z}^{n + 1}$. Mọi môđun $x_i^dA_i$ và mọi môđun các lát cắt trên các phần giao đều là các môđun con của $L$, và phép thu hẹp là phép bao hàm. Vậy một lát cắt trên $\mathbb{P}^n_A$ là một phần tử $s$ của $L$ nằm trong mỗi $x_i^d A_i$.

Môđun $x_i^d A_i$ được sinh bởi các đơn thức $x^a$ với $a_0 + \dots + a_n = d$ và $a_j \ge 0$ với mọi $j \ne i$. Vì $n \ge 1$ nên có hai chỉ số $i$ khác nhau. Kết hợp lại, chúng cho $a_j \ge 0$ với mọi $j$. Vậy giao được sinh bởi các đơn thức bậc $d$ trong $S$, tức là nó bằng $S_d$.
:::

Trường hợp $n = 0$ thì khác. Khi đó có một mảnh và một điều kiện, và không có chỉ số thứ hai nào cấm một số mũ âm của $x_0$. Vậy $\Gamma(\mathbb{P}^0_A, \mathcal{O}(d)) = A x_0^d$ với mỗi $d \in \mathbb{Z}$, cả với $d$ âm. Định lý sai ở đó với $A \ne 0$ và $d < 0$.

Trên một trường, định lý này là @prop:vspc-sections, và bây giờ nó đúng trên $\mathbb{Z}$ và trên mỗi vành. Với $d = 0$, nó là @prop:schm-projective-functions.

::: example ex:qcoh-quadrics (Các dạng bậc 2)
Trên $\mathbb{P}^2_A$, các lát cắt của $\mathcal{O}(2)$ tạo thành một $A$-môđun tự do với cơ sở $x_0^2$, $x_0x_1$, $x_0x_2$, $x_1^2$, $x_1x_2$, $x_2^2$. Hạng là $6$. Nói chung, $S_d$ với $d \ge 0$ là tự do hạng $\binom{n + d}{n}$. Trong @fig:qcoh-twist có các cơ sở trên $\mathbb{P}^1$.
:::

::: figure fig:qcoh-twist {fig=g13-qcoh-twist width=0.95}
Các lát cắt của $\mathcal{O}(d)$ trên $\mathbb{P}^1$ với $d$ từ $-2$ đến $3$. Trong hàng của $d$, cột $a$ ứng với đơn thức $x_0^{d - a}x_1^a$. Trên $U_0$ số mũ của $x_1$ phải ít nhất là $0$: đó là các dấu ở bên phải đường thẳng thứ nhất. Trên $U_1$ số mũ của $x_0$ phải ít nhất là $0$: đó là các dấu ở bên trái đường thẳng thứ hai. Các dấu tô đặc thỏa mãn cả hai điều kiện, và dấu mờ không thỏa mãn điều kiện nào.
:::

::: example ex:qcoh-minus-one (Không có lát cắt, nhưng có đủ sau một phép xoắn)
Cho $A \ne 0$. Trên $\mathbb{P}^1_A$, bó $\mathcal{O}(-1)$ chỉ có lát cắt $0$. Bó này khác $0$, vì nó là tự do hạng $1$ trên mỗi mảnh. Vậy các lát cắt toàn cục không nhìn thấy nó. Nhưng $\mathcal{O}(-1) \otimes \mathcal{O}(1) = \mathcal{O}$ có lát cắt $1$, và lát cắt này sinh ra nó. Điều này cũng cho thấy tiền bó $U \mapsto \mathcal{F}(U) \otimes \mathcal{G}(U)$ không nhất thiết là một bó: tại $U = \mathbb{P}^1_A$, giá trị của nó với $\mathcal{O}(-1)$ và $\mathcal{O}(1)$ là $0$.
:::

## Từ một bó đến một môđun phân bậc

Một môđun các lát cắt toàn cục là không đủ để xác định một bó. Tất cả các phép xoắn cùng với nhau thì đủ. Với một $\mathcal{O}_{\mathbb{P}}$-môđun $\mathcal{F}$, đặt
$$ \Gamma_\ast(\mathcal{F}) = \bigoplus_{d \in \mathbb{Z}} \Gamma(\mathbb{P}^n_A, \mathcal{F}(d)) . $$ {#eq:qcoh-gamma-star}
Một dạng $F \in S_e$ là một lát cắt của $\mathcal{O}(e)$, và $s \mapsto s \otimes F$ biến $\Gamma(\mathbb{P}, \mathcal{F}(d))$ vào $\Gamma(\mathbb{P}, \mathcal{F}(d + e))$. Vậy $\Gamma_\ast(\mathcal{F})$ là một $S$-môđun phân bậc. Theo @thm:qcoh-sections, $\Gamma_\ast(\mathcal{O}) = S$ với $n \ge 1$.

::: theorem thm:qcoh-gamma-star (Mỗi bó tựa mạch lạc đến từ một môđun phân bậc) {lean="none: phát biểu dùng bó trên Proj của một môđun phân bậc, mà thư viện này chưa phát biểu"}
Cho $\mathcal{F}$ là một bó tựa mạch lạc trên $\mathbb{P}^n_A$, với một vành $A$ bất kỳ và $n \ge 0$. Bó của môđun phân bậc $\Gamma_\ast(\mathcal{F})$ đẳng cấu với $\mathcal{F}$.
:::

::: proof
Đặt $M = \Gamma_\ast(\mathcal{F})$. Trên $U_i$ lát cắt $x_i$ sinh ra $\mathcal{O}(1)$. Vậy với $s \in \Gamma(\mathbb{P}, \mathcal{F}(d))$, có đúng một $t \in \Gamma(U_i, \mathcal{F})$ với $s|_{U_i} = t \otimes x_i^d$. Ta gửi $s/x_i^d \in M_{(x_i)}$ đến $t$. Ánh xạ này được định nghĩa tốt, vì $s \otimes x_i$ và $x_i^{d + 1}$ cho cùng một $t$. Các ánh xạ này là tuyến tính, và chúng trùng nhau trên các phần giao. Vậy ta có một cấu xạ $\widetilde{M} \to \mathcal{F}$.

Cấu xạ này là song ánh trên $U_i$ theo @lem:qcoh-extend, áp dụng cho $\mathcal{L} = \mathcal{O}(1)$ và $f = x_i$. Ở đây $\mathbb{P}_{x_i} = U_i$, và $\mathbb{P}$ là tựa compact và tựa tách. *Đơn ánh*: nếu $t = 0$ thì $s|_{U_i} = 0$, nên $s \otimes x_i^r = 0$ với một $r$ nào đó, và $s/x_i^d = 0$. *Toàn ánh*: với mỗi $t$, một $t \otimes x_i^r$ nào đó mở rộng thành $s \in \Gamma(\mathbb{P}, \mathcal{F}(r))$, và $s/x_i^r$ đi đến $t$.
:::

Với một lược đồ con đóng $Z$ của $\mathbb{P}^n_A$ với $n \ge 1$, môđun $I = \Gamma_\ast(\mathcal{I}_Z)$ là một iđêan của $S$: nó gồm các tổng của các dạng triệt tiêu trên $Z$. Định lý cho $\widetilde{I} = \mathcal{I}_Z$. Vậy mỗi lược đồ con đóng của $\mathbb{P}^n_A$ được cho bởi các phương trình thuần nhất. Các iđêan thuần nhất khác nhau có thể cho cùng một lược đồ con (@exr:qcoh-large-degrees).

::: check chk:qcoh-proj
1. Tìm các lát cắt của $\mathcal{O}(2)$ trên $\mathbb{P}^3_{\mathbb{Z}}$, hạng của chúng, và thu hẹp của $x_0x_1$ lên $U_0$ như một bội của cơ sở.
2. Cho $M = S/(x_0)$ trên $\mathbb{P}^1_k$. Tính $M_{(x_0)}$ và $M_{(x_1)}$. Bó $\widetilde{M}$ là bó nào?
3. Điểm $Z = V(x_1)$ của $\mathbb{P}^1_k$ có $\mathcal{I}_Z \cong \mathcal{O}(-1)$. Lấy tích tensor của dãy @eq:qcoh-ideal-sequence với $\mathcal{O}(-1)$, và chứng tỏ rằng ánh xạ trên các lát cắt toàn cục không phải là toàn ánh.
4. Tìm một môđun phân bậc sao cho bó của nó là bó cấu trúc của điểm $(1 : 0)$ của $\mathbb{P}^1_k$ và nó là $0$ trong mọi bậc âm. Môđun nào là $\Gamma_\ast$ của bó này?
:::
