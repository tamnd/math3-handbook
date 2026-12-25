---
title: "Các nhóm compact đơn"
source: content/G12-lie-groups/10-compact-classification/07-ccls-table.md
source_hash: "76bc4a1a"
translator: agent
reviewed_by: ""
---

Hệ nghiệm của một nhóm nửa đơn là hợp của các thành phần bất khả quy. Vậy phép phân loại có hai bước: liệt kê các thành phần đơn, rồi chia các tích của chúng cho các nhóm con hữu hạn nằm trong tâm. Mục này lập danh sách ấy.

::: definition def:ccls-simple (Nhóm Lie compact đơn)
Một **nhóm Lie compact đơn** là một nhóm Lie compact liên thông mà đại số Lie của nó không abel và không có iđêan nào ngoài $0$ và chính nó.
:::

::: lean def:ccls-simple
:::

Một nhóm như vậy có thể có các nhóm con chuẩn tắc. Chẳng hạn $SU(n)$ có tâm $\mathbb{Z}/n$. Nhưng các nhóm con ấy đều nhỏ.

::: proposition prop:ccls-simple (Các nhóm đơn và các nghiệm của chúng) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Với một nhóm Lie compact liên thông $G \ne \{e\}$, các điều sau tương đương:

1. nhóm $G$ là một nhóm Lie compact đơn;
2. nhóm $G$ nửa đơn, và $\Phi$ bất khả quy;
3. nhóm $G$ không abel, và mỗi nhóm con chuẩn tắc đóng $N \ne G$ là hữu hạn.

Trong trường hợp này, mỗi $N$ như vậy nằm trong $Z(G)$.
:::

::: proof
*Từ 2 suy ra 1.* Nếu $\Phi$ bất khả quy, thì $\mathfrak{g}_{\mathbb{C}}$ là đơn (@thm:rsys-simple-irreducible). Một iđêan $\mathfrak{a}$ của $\mathfrak{g}$ cho iđêan $\mathfrak{a}_{\mathbb{C}}$, nên $\mathfrak{a}$ là $0$ hoặc $\mathfrak{g}$.

*Từ 1 suy ra 3.* Đại số Lie của $N$ là một iđêan của $\mathfrak{g}$ (@cor:gsub-quotient-group). Nếu nó là $\mathfrak{g}$, thì $N$ mở và $N = G$. Nếu nó là $0$, thì $N$ rời rạc và compact, nên hữu hạn, và nó nằm trong tâm theo @prop:gliea-components.

*Từ 3 suy ra 2.* Tâm của $G$ hữu hạn, nên $G$ nửa đơn theo @cor:ccls-semisimple. Giả sử $\Phi$ không bất khả quy. Khi đó $\mathfrak{g}_{\mathbb{C}}$ là tổng của hai iđêan khác $0$, mỗi iđêan là không gian sinh bởi các $\alpha^\vee$ và $\mathfrak{g}_\alpha$ ứng với một phần của $\Phi$. Vì $\sigma\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$, chúng là phức hóa của hai iđêan $\mathfrak{a}$ và $\mathfrak{b}$ với $\mathfrak{g} = \mathfrak{a} \oplus \mathfrak{b}$. Nhóm đơn liên với đại số $\mathfrak{a}$ là compact. Ảnh của nó trong $G$ là một nhóm con chuẩn tắc đóng, không hữu hạn và cũng không bằng $G$. Đây là một mâu thuẫn.
:::

::: proposition prop:ccls-table (Bảng các nhóm compact đơn) {lean="none: chứng minh cần phép phân loại bằng dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Mỗi nhóm Lie compact đơn đẳng cấu với $\widetilde S/\Gamma$, trong đó $\widetilde S$ là đúng một nhóm của bảng sau và $\Gamma$ là một nhóm con của $Z(\widetilde S)$. Cột cuối cho số các nhóm thương này, sai khác một đẳng cấu.

| Kiểu | $\widetilde S$ | $\dim$ | $\lvert W\rvert$ | $Z(\widetilde S)$ | Số nhóm thương |
|---|---|---|---|---|---|
| $A_n$, $n \ge 1$ | $SU(n + 1)$ | $n(n + 2)$ | $(n + 1)!$ | $\mathbb{Z}/(n + 1)$ | một nhóm với mỗi ước của $n + 1$ |
| $B_n$, $n \ge 2$ | $\mathrm{Spin}(2n + 1)$ | $n(2n + 1)$ | $2^nn!$ | $\mathbb{Z}/2$ | $2$ |
| $C_n$, $n \ge 3$ | $Sp(n)$ | $n(2n + 1)$ | $2^nn!$ | $\mathbb{Z}/2$ | $2$ |
| $D_n$, $n \ge 5$ lẻ | $\mathrm{Spin}(2n)$ | $n(2n - 1)$ | $2^{n-1}n!$ | $\mathbb{Z}/4$ | $3$ |
| $D_n$, $n \ge 4$ chẵn | $\mathrm{Spin}(2n)$ | $n(2n - 1)$ | $2^{n-1}n!$ | $(\mathbb{Z}/2)^2$ | $3$ với $n = 4$, $4$ với $n \ge 6$ |
| $G_2$ | $G_2$ | $14$ | $12$ | $0$ | $1$ |
| $F_4$ | $F_4$ | $52$ | $1152$ | $0$ | $1$ |
| $E_6$ | $E_6$ | $78$ | $51840$ | $\mathbb{Z}/3$ | $2$ |
| $E_7$ | $E_7$ | $133$ | $2903040$ | $\mathbb{Z}/2$ | $2$ |
| $E_8$ | $E_8$ | $248$ | $696729600$ | $0$ | $1$ |

Với một kiểu ngoại lệ, tên của kiểu cũng là ký hiệu của nhóm đơn liên.
:::

::: proof
Theo @prop:ccls-simple và @thm:ccls-classification, các nhóm vừa đơn liên vừa đơn tương ứng với các hệ nghiệm bất khả quy, và đây là các kiểu của @thm:dynk-root-systems. Các nhóm $SU(n + 1)$ và $Sp(n)$ đơn liên (@thm:gsub-pi1-classical), và $\mathrm{Spin}(m)$ đơn liên theo định nghĩa. Các hệ nghiệm của chúng nằm trong @prop:mtor-classical. Số chiều là hạng cộng với $|\Phi|$, và với các kiểu ngoại lệ, nó nằm trong @thm:dynk-classification. Các cấp của các nhóm Weyl là các cấp trong @prop:wgrp-classical và @sec:wgrp-orders. Các tâm nằm trong @prop:ccls-centers.

*Số các nhóm thương.* Hai nhóm thương $\widetilde S/\Gamma$ và $\widetilde S/\Gamma'$ đẳng cấu với nhau khi và chỉ khi một tự đẳng cấu của $\widetilde S$ đưa $\Gamma$ đến $\Gamma'$ (@cor:lcor-equivalence). Các tự đẳng cấu trong giữ cố định từng phần tử của tâm. Một nhóm cyclic có một nhóm con với mỗi ước của cấp của nó, và mỗi tự đẳng cấu bảo toàn nhóm con ấy. Điều này giải quyết mọi kiểu trừ $D_n$ với $n$ chẵn. Ở đó tâm có năm nhóm con, và ba trong số đó có cấp $2$. Tâm là $\operatorname{Hom}(P/\mathbb{Z}\Phi, U(1))$ (@thm:ccls-center). Vậy một nhóm con cấp $2$ ứng với lớp khác $0$ của $P/\mathbb{Z}\Phi$ mà trên đó nó tầm thường, và một tự đẳng cấu di chuyển cả hai theo cùng một cách. Các lớp khác $0$ của $P/\mathbb{Z}\Phi$ là $\mathbf{e}_1$, $\mathbf{s}$ và $\mathbf{s} + \mathbf{e}_1$ từ chứng minh của @prop:ccls-centers. Theo @cor:ccls-automorphisms, các tự đẳng cấu ngoài đến từ các phép đối xứng của sơ đồ Dynkin.

Với $n \ge 6$, sơ đồ chỉ có một phép đối xứng không tầm thường, và nó đổi chỗ đầu của hai nhánh ngắn. Đó là phép đổi dấu của tọa độ cuối cùng. Nó giữ cố định lớp của $\mathbf{e}_1$ và đổi chỗ hai lớp kia. Vậy có bốn lớp các nhóm con. Với $n = 4$, sơ đồ có ba nhánh bằng nhau, với các trọng cơ bản $\mathbf{e}_1$, $\mathbf{s}$ và $\mathbf{s} - \mathbf{e}_4$ ở đầu các nhánh. Một phép đối xứng cấp $3$ hoán vị chúng, và do đó hoán vị ba lớp khác $0$. Vậy có ba lớp các nhóm con.
:::

Các số chiều nằm trong @fig:ccls-table.

::: figure fig:ccls-table {fig=g12-ccls-table width=1.0}
Các kiểu đơn có hạng không quá $8$, theo hạng và số chiều, với thang lôgarit cho số chiều. Bốn họ cổ điển nằm trên các đường cong $n(n + 2)$, $n(2n + 1)$ và $n(2n - 1)$. Các kiểu $B_n$ và $C_n$ có cùng số chiều. Năm kiểu ngoại lệ được đánh dấu bằng các hình vuông.
:::

Các cận cho $n$ tránh các mục bị lặp lại. Trong hạng thấp có các đẳng cấu của @thm:lcor-low-rank: $\mathrm{Spin}(3) \cong SU(2) = Sp(1)$, $\mathrm{Spin}(4) \cong SU(2) \times SU(2)$, $\mathrm{Spin}(5) \cong Sp(2)$ và $\mathrm{Spin}(6) \cong SU(4)$. Vậy $B_2 = C_2$ và $D_3 = A_3$, và $SO(4)$ không là nhóm đơn.

::: example ex:ccls-so8 (Ba nhóm của $\mathfrak{so}(8)$)
Tâm của $\mathrm{Spin}(8)$ có năm nhóm con, nhưng chỉ có ba nhóm: $\mathrm{Spin}(8)$, $SO(8)$ và $PSO(8) = SO(8)/\{\pm I\}$. Các thương của $\mathrm{Spin}(8)$ theo ba nhóm con cấp $2$ đều đẳng cấu với $SO(8)$. Với $\mathfrak{so}(12)$, điều này không còn đúng. Ở đó thương theo một nhóm con cấp $2$ ứng với $\mathbf{s}$ là một nhóm thứ tư. Nó được gọi là nhóm nửa spin, và nó không đẳng cấu với $SO(12)$.
:::

Bây giờ một nhóm compact liên thông tổng quát là một thương của một tích.

::: corollary cor:ccls-product (Mọi nhóm compact liên thông) {lean="none: chứng minh cần phép phân loại bằng dữ liệu nghiệm, mà thư viện này chưa phát biểu"}
Mỗi nhóm Lie compact liên thông đẳng cấu với $(A \times S_1 \times \dots \times S_m)/\Gamma$ với một xuyến $A$, các nhóm $S_j$ từ bảng, và một nhóm con hữu hạn $\Gamma$ nằm trong tâm.
:::

::: proof
Cho $\Phi_1, \dots, \Phi_m$ là các thành phần bất khả quy của $\Phi$, và cho $S_j$ là nhóm đơn liên với hệ nghiệm $\Phi_j$. Tích của các $S_j$ đơn liên và có hệ nghiệm $\Phi$. Vậy nó đẳng cấu với nhóm $\widetilde S$ của @thm:ccls-structure theo @cor:ccls-isomorphic, vì dữ liệu nghiệm của một nhóm đơn liên được xác định bởi $\Phi$.
:::

::: check chk:ccls-table
1. Có bao nhiêu nhóm compact đơn có đại số Lie $\mathfrak{su}(12)$?
2. Những kiểu nào có số chiều $78$? Hãy so sánh số các nhóm thương của chúng.
3. Nhóm $SO(4)$ có là một nhóm Lie compact đơn không? Còn $SO(3)$ thì sao?
4. Vì sao bảng không có dòng nào cho $B_1$ và cho $D_2$?
:::
