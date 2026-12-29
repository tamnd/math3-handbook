---
title: "Các điều kiện dây chuyền"
source: content/A18-noncommutative-rings/01-weyl-algebra/05-weya-noetherian.md
source_hash: "228ad51f"
translator: agent
reviewed_by: ""
---

Một vành đa thức giao hoán là vành Noether theo định lý cơ sở Hilbert. Đại số Weyl thừa hưởng tính chất này qua vành phân bậc liên kết của nó, bằng một phép chuyển dùng được cho mọi vành lọc. Điều kiện dây chuyền giảm thì sai trong mọi đặc số.

## Trái và phải

Một vành $R$ là vành Noether trái khi mọi dây chuyền tăng các iđêan trái đều dừng, và theo @thm:noeth-equivalent điều này đúng khi và chỉ khi mọi iđêan trái đều hữu hạn sinh. Với các iđêan phải, ta có định nghĩa tương tự của vành Noether phải. Trong cuốn sách này, một [[noetherian-ring|vành Noether]] không nêu phía là vành Noether trái và Noether phải. Quy ước đó cũng áp dụng cho vành Artin, với các dây chuyền giảm (@def:flen-left-artinian).

Với một iđêan trái $L$ của một vành lọc $R$, ta lập dạng phân bậc của nó. Với mỗi $m$, đặt $\operatorname{gr}_m L = (L \cap F_m R + F_{m-1} R) / F_{m-1} R$, một nhóm con của $\operatorname{gr}_m R$, và gọi $\operatorname{gr} L$ là tổng của các nhóm con này. Nói cách khác, $\operatorname{gr} L$ gồm $0$ và các tổng của những ký hiệu của các phần tử khác không của $L$.

Tập $\operatorname{gr} L$ là một iđêan trái của $\operatorname{gr} R$. Nó là một tổng các nhóm con, nên nó đóng với phép cộng. Cho $r \in F_i R$ và $u \in L \cap F_m R$. Theo @eq:weya-graded-product, $(r + F_{i-1} R)(u + F_{m-1} R) = ru + F_{i+m-1} R$, và $ru \in L \cap F_{i+m} R$. Vậy tích của một phần tử thuần nhất của $\operatorname{gr} R$ với một phần tử thuần nhất của $\operatorname{gr} L$ nằm trong $\operatorname{gr} L$, và theo tính chất phân phối, mọi tích đều như vậy.

## Tiêu chuẩn qua lọc

::: theorem thm:weya-noetherian (Tính Noether qua vành phân bậc liên kết) {lean="none: Mathlib has IsNoetherianRing, the left Noetherian property, but no filtered ring with its associated graded ring"}
Cho $R$ là một vành lọc, với $F_{-1} R = 0$ như mọi khi. Nếu $\operatorname{gr} R$ là vành Noether trái, thì $R$ là vành Noether trái. Hệ quả là, với mọi trường $k$ và mọi $n \geq 1$, đại số Weyl $A_n(k)$ là một vành Noether.
:::

::: proof
Trước hết ta chỉ ra: nếu $L \subseteq L'$ là các iđêan trái của $R$ với $\operatorname{gr} L = \operatorname{gr} L'$, thì $L = L'$. Giả sử điều đó sai. Mỗi phần tử khác không của $R$ có một bậc, là số $d \geq 0$ nhỏ nhất sao cho phần tử nằm trong $F_d R$; số này tồn tại vì $F_{-1} R = 0$ và các $F_m R$ phủ $R$. Chọn $u \in L' \setminus L$ có bậc $d$ nhỏ nhất. Ký hiệu của nó nằm trong $\operatorname{gr}_d L' = \operatorname{gr}_d L$. Vậy có $v \in L \cap F_d R$ với $u - v \in F_{d-1} R$. Khi đó $u - v \in L'$, và $u - v \notin L$, vì $v \in L$ và $u \notin L$. Nói riêng $u - v \neq 0$, nên nó có một bậc, và bậc đó nhỏ hơn $d$. Điều này mâu thuẫn với cách chọn $u$.

Bây giờ cho $L_1 \subseteq L_2 \subseteq \cdots$ là một dây chuyền các iđêan trái của $R$. Khi đó $\operatorname{gr} L_1 \subseteq \operatorname{gr} L_2 \subseteq \cdots$ là một dây chuyền các iđêan trái của $\operatorname{gr} R$. Dây chuyền này dừng, nên có $N$ với $\operatorname{gr} L_j = \operatorname{gr} L_N$ cho mọi $j \geq N$. Theo bước đầu, $L_j = L_N$ với mọi $j \geq N$. Vậy $R$ là vành Noether trái.

Với đại số Weyl, trang bị cho $A_n(k)$ lọc theo cấp, với lọc này $F_{-1} A_n = 0$. Theo @prop:weya-graded, $\operatorname{gr} A_n(k)$ là một vành đa thức $2n$ biến trên $k$. Nó là vành Noether theo định lý cơ sở Hilbert (@cor:noeth-polynomials). Vậy $A_n(k)$ là vành Noether trái.

Với phía phải, ta dùng [[opposite-ring|vành đối]] $A_n^{\mathrm{op}}$ của @def:lmod-opposite-ring, với phép nhân $P * Q = QP$. Trong $A_n^{\mathrm{op}}$, các phần tử $x_i$ giao hoán, các phần tử $-\partial_i$ giao hoán, và

$$
(-\partial_i) * x_j - x_j * (-\partial_i) = -x_j \partial_i + \partial_i x_j = \delta_{ij} .
$$

Vậy tính chất của @def:weya-weyl-algebra cho một đồng cấu $\tau \colon A_n \to A_n^{\mathrm{op}}$ với $\tau(x_i) = x_i$ và $\tau(\partial_i) = -\partial_i$. Xem như một ánh xạ giữa các tập $A_n \to A_n$, nó cộng tính và $\tau(PQ) = \tau(Q) \tau(P)$. Khi đó ánh xạ $\tau \circ \tau$ là một đồng cấu $A_n \to A_n$ giữ nguyên mọi phần tử sinh, nên theo tính duy nhất nó là ánh xạ đồng nhất. Do đó $\tau$ là song ánh. Nếu $J$ là một iđêan phải, thì $\tau(J)$ là một iđêan trái, vì $\tau(ja) = \tau(a) \tau(j)$. Ánh xạ $J \mapsto \tau(J)$ giữ quan hệ bao hàm theo cả hai chiều. Vậy một dây chuyền tăng các iđêan phải được chuyển thành một dây chuyền các iđêan trái, dây chuyền này dừng, và dây chuyền các iđêan phải cũng dừng.
:::

Ánh xạ $\tau$ là một phản tự đẳng cấu của $A_n(k)$: một song ánh đảo ngược thứ tự của tích. Nó biến $x\partial$ thành $(-\partial) x = -x \partial - 1$. Một ánh xạ như vậy tồn tại với mọi trường, nên trong chương này mỗi phát biểu về các iđêan trái của $A_n(k)$ có một phát biểu đối xứng về các iđêan phải.

## Không có điều kiện dây chuyền giảm

::: proposition prop:weya-not-artinian (Đại số Weyl không là vành Artin) {lean="none: Mathlib has IsArtinianRing but no Weyl algebra"}
Cho $k$ là một trường bất kỳ và $n \geq 1$. Khi đó $A_n x_1 \supsetneq A_n x_1^2 \supsetneq A_n x_1^3 \supsetneq \cdots$. Vậy $A_n(k)$ không là vành Artin trái, và nhờ $\tau$ nó cũng không là vành Artin phải.
:::

::: proof
Vì $x_1^{m+1} = x_1 \cdot x_1^m$, ta có $A_n x_1^{m+1} \subseteq A_n x_1^m$. Giả sử $x_1^m \in A_n x_1^{m+1}$, chẳng hạn $x_1^m = P x_1^{m+1}$. Khi đó $(1 - P x_1) x_1^m = 0$. Theo @thm:weya-simple, vành này là một miền và $x_1^m \neq 0$, nên $P x_1 = 1$. Bây giờ dùng lọc Bernstein. Vành phân bậc liên kết của nó là một miền, nên theo @lem:weya-symbol-product, bậc của $P x_1$ bằng bậc của $P$ cộng $1$, tức là ít nhất bằng $1$. Nhưng $1$ có bậc $0$. Mâu thuẫn này cho thấy mỗi bao hàm đều chặt. Với các iđêan phải, $\tau$ biến iđêan trái $A_n x_1^m$ thành iđêan phải $x_1^m A_n$, nên dây chuyền $x_1 A_n \supsetneq x_1^2 A_n \supsetneq \cdots$ cũng giảm chặt.
:::

Dễ thấy dạng phân bậc của dây chuyền này. Với lọc theo cấp, ký hiệu của $P x^m$ trong $A_1(k)$ là $\sigma(P) x^m$ theo @lem:weya-symbol-product. Vậy $\operatorname{gr}(A_1 x^m)$ là iđêan $x^m k[x, \xi]$, tập các tổ hợp của những đơn thức $x^a \xi^b$ với $a \geq m$. @fig:weya-noetherian cho thấy các iđêan lồng nhau này.

::: figure fig:weya-noetherian {fig=a18-weya-noetherian width=0.7}
Các iđêan trái $A_1 x \supsetneq A_1 x^2 \supsetneq A_1 x^3$ của $A_1(k)$, nhìn qua các ký hiệu của chúng. Trên lưới các đơn thức $x^a \xi^b$, iđêan phân bậc $\operatorname{gr}(A_1 x^m)$ là miền $a \geq m$. Các miền này co lại mãi không dừng, nên điều kiện dây chuyền giảm không được thỏa mãn.
:::

::: remark rem:weya-not-wedderburn (Một vành đơn không phải là vành ma trận)
Theo định lý Artin-Wedderburn trong A6, một vành đơn Artin trái là một vành ma trận $M_s(D)$ trên một vành chia $D$. Trong đặc số $0$, $A_n(k)$ là vành đơn và vành Noether, nhưng không là vành Artin (@prop:weya-not-artinian). Nó cũng không phải là một $M_s(D)$: nó là một miền, khác với $M_s(D)$ khi $s \geq 2$, và nó không là vành chia, vì theo chứng minh của @prop:weya-not-artinian, $x_1$ không có nghịch đảo. Định lý Goldie ở Chương 4 thay thế bức tranh Wedderburn cho các vành Noether.
:::

::: check chk:weya-noetherian
1. Cho $L = A_1 \partial$ trong $A_1(k)$, với lọc theo cấp. $\operatorname{gr} L$ là gì?
2. Tính $\tau(x^2 \partial)$ và viết nó theo thứ tự chuẩn.
3. Chứng minh của @thm:weya-noetherian dùng $F_{-1} R = 0$ ở đâu?
4. Nêu một dây chuyền giảm chặt các iđêan phải của $A_1(k)$ bắt đầu từ $\partial A_1$.
:::
