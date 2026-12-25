---
title: Giải thức
source: content/A5-galois-theory/10-computing-galois-groups/06-cgal-resolvents.md
source_hash: "5ea5e716"
translator: agent
reviewed_by: ""
---

Căn bậc hai của biệt thức và giải thức bậc ba là hai trường hợp của cùng một ý tưởng. Lấy một biểu thức đa thức theo các nghiệm, và xem nhóm có giữ cố định nó không. Mục này phát biểu ý tưởng đó một cách tổng quát và dùng nó cho các đa thức bậc năm.

Với $F \in K[x_1, \dots, x_n]$ và $\tau \in S_n$, viết $\tau F$ cho đa thức $F(x_{\tau(1)}, \dots, x_{\tau(n)})$. Nhóm con ổn định của $F$ là nhóm con $H$ gồm các $\tau$ với $\tau F = F$. Nếu $\tau' = \tau h$ với $h \in H$ thì $\tau' F = \tau F$, nên $\tau F$ chỉ phụ thuộc vào lớp kề $\tau H$.

::: definition def:cgal-resolvent (Giải thức của một đa thức)
Cho $f \in K[x]$ tách được, bậc $n$, với các nghiệm $\alpha_1, \dots, \alpha_n$. Cho $F \in K[x_1, \dots, x_n]$ có nhóm con ổn định $H$ trong $S_n$, và cho $\tau_1H, \dots, \tau_mH$ là các lớp kề của $H$. **Giải thức của đa thức** $f$ ứng với $F$ là
$$ R_F(y) = \prod_{k=1}^m \big(y - (\tau_kF)(\alpha_1, \dots, \alpha_n)\big) , $$
có bậc $m = [S_n : H]$.
:::

::: lean def:cgal-resolvent
:::

Mọi $\sigma \in S_n$ hoán vị các lớp kề $\tau_kH$ bằng phép nhân trái. Vậy các hệ số của $R_F$ là các đa thức đối xứng theo các $\alpha_i$, và chúng nằm trong $K$ theo @cor:splf-symmetric-roots. Với $F = \delta = \prod_{i<j}(x_i - x_j)$, nhóm con ổn định là $A_n$, các lớp kề cho $\pm\delta$, và $R_F = y^2 - \delta^2$, tức là $y^2 - \Delta$ với $f$ monic. Với $F = x_1x_2 + x_3x_4$, nhóm con ổn định là nhóm $D_4$ của @sec:cgal-quartics, và $R_F$ là giải thức bậc ba.

::: proposition prop:cgal-resolvent-root (Một nghiệm hữu tỉ của giải thức cho biết gì) {lean="none: phát biểu cần tác động của nhóm của f lên các nghiệm theo một thứ tự cố định, và chứng minh được để lại cho một lượt sau"}
Trong @def:cgal-resolvent, cho $G \leq S_n$ là nhóm của $f$, tác động theo $\sigma(\alpha_i) = \alpha_{\sigma(i)}$.

1. Nếu $G \subseteq \tau H\tau^{-1}$ với một $\tau \in S_n$ nào đó thì $(\tau F)(\alpha)$ là một nghiệm của $R_F$ trong $K$.
2. Nếu $R_F$ có một nghiệm $(\tau F)(\alpha)$ trong $K$ là nghiệm đơn thì $G \subseteq \tau H\tau^{-1}$.
:::

::: proof
Với $\sigma \in G$, áp dụng $\sigma$ cho $(\tau F)(\alpha) = F(\alpha_{\tau(1)}, \dots, \alpha_{\tau(n)})$, ta được $F(\alpha_{\sigma\tau(1)}, \dots, \alpha_{\sigma\tau(n)}) = (\sigma\tau F)(\alpha)$.

1. Nếu $\sigma = \tau h\tau^{-1}$ với $h \in H$ thì $\sigma\tau = \tau h$ nằm trong $\tau H$, và $\sigma$ giữ cố định $(\tau F)(\alpha)$. Vậy $G$ giữ cố định nó, và nó nằm trong $K$ theo @thm:ftgt-galois-equiv.
2. Cho $c = (\tau F)(\alpha) \in K$. Mọi $\sigma \in G$ giữ cố định $c$, nên $(\sigma\tau F)(\alpha) = c$. Đây là nghiệm của $R_F$ thuộc về lớp kề $\sigma\tau H$. Vì $c$ là nghiệm đơn, chỉ một lớp kề cho nó, nên $\sigma\tau H = \tau H$ và $\tau^{-1}\sigma\tau \in H$.
:::

Phần thứ hai cần một nghiệm đơn. Nếu $R_F$ có nghiệm bội, ta đổi các nghiệm: đặt $\beta_i = T(\alpha_i)$ với một $T \in K[x]$ nào đó sao cho các $\beta_i$ phân biệt. Khi đó $\sigma(\beta_i) = \beta_{\sigma(i)}$ với $\sigma \in G$, nên mệnh đề cũng áp dụng được cho các $\beta_i$. Trong thực hành, một $T$ ngẫu nhiên làm cho giải thức mới tách được.

## Đa thức bậc năm và nhóm cấp 20

Đánh số các nghiệm của một đa thức bậc năm bằng $\mathbb{Z}/5$, là $\alpha_0, \dots, \alpha_4$. Chương 8 đã gặp nhóm $F_{20}$ gồm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/5$ với $a \neq 0$, là nhóm của $x^5 - 2$ (@prop:kumm-x5-minus-2). Nó giải được: các phép tịnh tiến $k \mapsto k + b$ tạo thành một nhóm con chuẩn tắc $C_5$ với nhóm thương $(\mathbb{Z}/5)^\times \cong C_4$. Nhóm con $D_5$ của nó gồm các ánh xạ $k \mapsto \pm k + b$ có cấp 10.

::: proposition prop:cgal-quintic-f20 (Các nhóm bắc cầu giải được bậc 5) {lean="none: phát biểu cần các nhóm con bắc cầu của S_5 và tiêu chuẩn Galois theo cả hai chiều, mà Mathlib không có"}
Một nhóm con bắc cầu của $S_5$ khác $A_5$ và $S_5$ nằm trong một liên hợp của $F_{20}$. Đặc biệt, một đa thức bậc năm bất khả quy trên một trường có đặc số 0 giải được bằng căn thức đúng khi nhóm của nó nằm trong một liên hợp của $F_{20}$.
:::

::: proof
Cho $G$ bắc cầu. Khi đó 5 chia hết $\lvert G\rvert$, nên $G$ chứa một nhóm con $P$ cấp 5, sinh bởi một 5-chu trình. Trước hết giả sử $P$ chuẩn tắc trong $G$. Đánh số lại các nghiệm để $P$ được sinh bởi $k \mapsto k + 1$. Với $\sigma \in G$, $\sigma(k + 1) = \sigma(k) + a$ với một $a \neq 0$ nào đó, vì $\sigma P\sigma^{-1} = P$. Vậy $\sigma(k) = ak + \sigma(0)$, và $\sigma \in F_{20}$.

Bây giờ giả sử $P$ không chuẩn tắc. Số các 5-nhóm con Sylow của $G$ chia hết $\lvert G\rvert / 5$, là một ước của $24$, và nó bằng $1 \bmod 5$ (@thm:syl-third). Vậy nó bằng 6, và $6 \cdot 5$ chia hết $\lvert G\rvert$. Khi đó $\lvert G\rvert$ là 30, 60 hoặc 120. Một nhóm con chỉ số 2 trong $S_5$ là $A_5$ (@cor:alt-normal-sn), và toàn bộ nhóm là $S_5$. Một nhóm con $G$ cấp 30 sẽ có 4 lớp kề, và $S_5$ tác động lên chúng sẽ cho một đồng cấu vào $S_4$. Hạt nhân của nó nằm trong $G$ và có cấp ít nhất $120/24 = 5$, nên nó là một nhóm con chuẩn tắc của $S_5$ khác $1$, $A_5$ và $S_5$, mâu thuẫn với @cor:alt-normal-sn. Cùng lập luận với 3 lớp kề và $S_3$ cho thấy $S_5$ không có nhóm con cấp 40.

Về khẳng định cuối: $A_5$ đơn và không abel (@thm:alt-a5-simple), nên $A_5$ và $S_5$ không giải được. Các nhóm con của nhóm giải được $F_{20}$ là giải được. Tiêu chuẩn Galois (@thm:kumm-criterion) hoàn tất chứng minh.
:::

Một giải thức phát hiện $F_{20}$. Cho
$$ s_1 = \sum_{k \in \mathbb{Z}/5} x_kx_{k+1}, \qquad s_2 = \sum_{k \in \mathbb{Z}/5} x_kx_{k+2}, \qquad F = (s_1 - s_2)^2 . $$
Một ánh xạ $k \mapsto ak + b$ với $a = \pm 1$ giữ nguyên các cặp ở khoảng cách 1, nên nó giữ cố định $s_1$ và $s_2$. Với $a = \pm 2$, nó đổi chỗ khoảng cách 1 và khoảng cách 2, nên nó đổi chỗ $s_1$ và $s_2$. Vậy $F_{20}$ giữ cố định $F$. Khi đó nhóm con ổn định của $F$ là $F_{20}$ hoặc $S_5$, vì không có nhóm con nào nằm thật sự giữa hai nhóm này. Một nhóm con như vậy sẽ có cấp 40 hoặc 60, và chứng minh ở trên loại trừ 40, còn nhóm con duy nhất cấp 60 là $A_5$, không chứa 4-chu trình $k \mapsto 2k$. Và $F$ không đối xứng: nó bằng $25$ tại $(1, 2, 3, 0, 0)$ và bằng $1$ tại $(1, 0, 3, 2, 0)$. Vậy nhóm con ổn định là $F_{20}$, và $R_F$ có bậc 6.

::: proposition prop:cgal-sextic-resolvent (Giải thức bậc sáu của một đa thức bậc năm) {lean="none: phát biểu dựa vào các nhóm con bắc cầu của S_5 và tiêu chuẩn Galois theo cả hai chiều, mà Mathlib không có"}
Cho $f \in K[x]$ là một đa thức bậc năm bất khả quy trên một trường có đặc số 0, và cho $R_F$ là giải thức của nó ứng với $F$ ở trên, gọi là *giải thức bậc sáu*. Nếu $f$ giải được bằng căn thức thì $R_F$ có một nghiệm trong $K$. Nếu $R_F$ có một nghiệm đơn trong $K$ thì $f$ giải được bằng căn thức.
:::

::: proof
Kết hợp @prop:cgal-quintic-f20 với hai phần của @prop:cgal-resolvent-root, với $H = F_{20}$.
:::

::: example ex:cgal-sextic-four (Bốn đa thức bậc năm)
Các hệ số của $R_F$ là số nguyên, vì $F$ có hệ số nguyên và $f$ monic trong $\mathbb{Z}[x]$. Bảng tính chúng từ các nghiệm với 80 chữ số rồi làm tròn.

| $f$ | $\Delta(f)$ | $R_F$ | nhóm |
| --- | --- | --- | --- |
| $x^5 - 2$ | $2^4 \cdot 5^5$ | $y(y^5 - 51200000)$ | $F_{20}$ |
| $x^5 - 5x + 12$ | $8000^2$ | $(y - 100)\,g(y)$ | $D_5$ |
| $x^5 + x^4 - 4x^3 - 3x^2 + 3x + 1$ | $121^2$ | $y\,h(y)$ | $C_5$ |
| $x^5 - 4x + 2$ | $-2^4 \cdot 13259$ | bất khả quy | $S_5$ |

Ở đây $g$ và $h$ là các đa thức bậc năm không có nghiệm $100$ và $0$. Với $x^5 - 4x + 2$,
$$ R_F = y^6 + 160y^5 + 14080y^4 + 573440y^3 + 11468800y^2 + 59949056y + 419430400 , $$
không có nghiệm hữu tỉ, nên $x^5 - 4x + 2$ không giải được bằng căn thức.
:::

Ở hai hàng giữa, biệt thức là một bình phương, nên $G$ nằm trong một liên hợp của $F_{20} \cap A_5$. Nhóm này là nhóm nhị diện $D_5$. Các nhóm con bắc cầu của nó là $D_5$ và $C_5$. Với $x^5 - 5x + 12$, mẫu modulo 3 là $1\,2\,2$, nên $G$ chứa một phần tử cấp 2, và $G = D_5$. Đa thức bậc năm cuối cùng có nghiệm $2\cos(2\pi/11)$, và trường phân rã của nó là trường con thực của $\mathbb{Q}(\zeta_{11})$, có bậc 5. Vậy nhóm của nó là $C_5$, và các mẫu của nó chỉ là $1^5$ và $5$.

Phương pháp này tổng quát hóa được. Phương pháp Stauduhar đi xuống dàn các nhóm con bắc cầu của $S_n$. Ở mỗi bước, nó tính một giải thức cho một nhóm con tối đại và kiểm tra xem giải thức có nghiệm không, với các nghiệm của $f$ được biết với độ chính xác cao. Các hệ đại số máy tính dùng những cải tiến của phương pháp này, cùng với định lý Dedekind.

::: check chk:cgal-resolvents
1. Nhóm con nào của $S_4$ là nhóm con ổn định của $F = x_1 + x_2$, và bậc của $R_F$ là bao nhiêu?
2. $R_F$ của phần 1 có thể có một nghiệm hữu tỉ đơn khi $f$ là một đa thức bậc bốn bất khả quy không?
3. Vì sao $F_{20} \cap A_5$ bằng $D_5$?
:::
