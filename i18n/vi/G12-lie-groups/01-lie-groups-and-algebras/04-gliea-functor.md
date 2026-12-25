---
title: "Đại số Lie xem như một hàm tử"
source: content/G12-lie-groups/01-lie-groups-and-algebras/04-gliea-functor.md
source_hash: "4f4b0dae"
translator: agent
reviewed_by: ""
---

G4 đã cho thấy một [[lie-group-homomorphism|đồng cấu]] $F$ giữa các nhóm Lie cho một đồng cấu $dF_e$ giữa các đại số Lie (@thm:lgp-homomorphism). Điều mới ở đây: một ánh xạ như vậy có hạng hằng, nên hạt nhân của nó là một nhóm Lie, và nếu nó là song ánh thì nó là một đẳng cấu.

Hãy lấy $\det \colon U(n) \to U(1)$. Vi phân của nó tại $I$ là $\operatorname{tr} \colon \mathfrak{u}(n) \to i\mathbb{R}$. Hạt nhân của $\det$ là $SU(n)$, và hạt nhân của $\operatorname{tr}$ là $\mathfrak{su}(n)$. Đây không phải là ngẫu nhiên. Một đồng cấu trông giống nhau ở gần mỗi điểm, như ở gần $e$.

::: proposition prop:gliea-constant-rank (Các đồng cấu có hạng hằng) {lean="none: chứng minh cần định lý hạng hằng cho các đa tạp, mà Mathlib không có"}
Cho $F \colon G \to H$ là một đồng cấu giữa các nhóm Lie, với $\varphi = dF_e \colon \mathfrak{g} \to \mathfrak{h}$.

1. $F$ có hạng bằng hạng của $\varphi$ tại mỗi điểm của $G$.
2. Hạt nhân của $F$ là một đa tạp con nhúng đóng của $G$ và là một nhóm Lie. Đại số Lie của nó là $\ker \varphi$, và số chiều của nó là $\dim G - \operatorname{rank} \varphi$.
3. Nếu $F$ là đơn ánh thì $\varphi$ là đơn ánh và $F$ là một phép dìm.
:::

::: proof
1. Từ $F(gh) = F(g)F(h)$ ta được $F \circ L_g = L_{F(g)} \circ F$. Các vi phân tại $e$ thỏa mãn
$$ dF_g \circ d(L_g)_e = d(L_{F(g)})_e \circ \varphi . $$ {#eq:gliea-equivariant}
Các phép tịnh tiến là các vi phôi, nên $dF_g$ và $\varphi$ có cùng hạng $r$.
2. $K = \ker F$ đóng, vì nó là nghịch ảnh của một điểm. Cho $k \in K$. Theo @thm:sie-rank-theorem, có các bản đồ tại $k$ và tại $e \in H$ mà trong đó $F$ là $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^r, 0, \dots, 0)$. Trong bản đồ này, $K$ là tập các điểm mà tại đó $x^1, \dots, x^r$ có cùng giá trị như tại $k$. Vậy $K$ là một đa tạp con nhúng có số chiều $m - r$. Phép nhân và phép nghịch đảo của $G$ thu hẹp thành các ánh xạ trơn của $K$ theo @thm:sie-immersed-smooth. Vì $F$ là hằng trên $K$, ta có $T_eK \subseteq \ker \varphi$, và cả hai có số chiều $m - r$. Phép bao hàm $K \to G$ là một đồng cấu. Vậy móc của $T_eK$ là móc của $\mathfrak{g}$.
3. Nếu $K = \{e\}$ thì $m - r = 0$. Vậy $\varphi$ là đơn ánh, và theo phần 1 mỗi $dF_g$ cũng vậy.
:::

Trường hợp $\det \colon GL(n, \mathbb{R}) \to \mathbb{R}^\times$ lại cho $SL(n, \mathbb{R})$, lần này không cần phép tính nào tại các điểm khác $I$.

::: corollary cor:gliea-bijective (Các đồng cấu song ánh) {lean="none: chứng minh cần định lý hạng hằng cho các đa tạp, mà Mathlib không có"}
Cho $F \colon G \to H$ là một đồng cấu song ánh giữa các nhóm Lie, ở đó tôpô của $G$ có cơ sở đếm được. Khi đó $F$ là một đẳng cấu giữa các nhóm Lie.
:::

::: proof
Theo phần 3 của @prop:gliea-constant-rank, $F$ là một phép dìm, nên $\dim G \le \dim H$. Giả sử $\dim G < \dim H$. Vì $G$ có cơ sở đếm được, @prop:pou-mini-sard áp dụng được, và $F(G)$ có độ đo không trong $H$. Nhưng $F(G) = H$, và một tập mở khác rỗng không có độ đo không. Vậy các số chiều bằng nhau, và mỗi $dF_g$ khả nghịch. Theo định lý hàm ngược (@thm:tgt-inverse-function), ánh xạ ngược trơn ở gần mỗi điểm.
:::

Trong G4, mỗi đa tạp có cơ sở đếm được theo định nghĩa, và cuốn sách này giữ quy tắc đó. Hệ quả nêu tên giả thiết này vì ở đó giả thiết thật sự được dùng. Cho $\mathbb{R}_d$ là nhóm $\mathbb{R}$ với tôpô rời rạc. Nếu ta chấp nhận nó là một nhóm Lie có số chiều $0$ thì ánh xạ đồng nhất $\mathbb{R}_d \to \mathbb{R}$ sẽ là một đồng cấu trơn song ánh mà ánh xạ ngược không liên tục. Nhiều sách chấp nhận nó, và khi đó giả thiết là cần thiết.

::: pitfall pit:gliea-same-algebra
Nếu $dF_e$ là một đẳng cấu thì $F$ không nhất thiết là một đẳng cấu. Với $\rho \colon SU(2) \to SO(3)$, vi phân là một đẳng cấu, và hạt nhân là $\{I, -I\}$. Với phép bao hàm $SO(3) \to O(3)$, vi phân là ánh xạ đồng nhất của $\mathfrak{so}(3)$, và ánh xạ không là toàn ánh. Hạt nhân của $dF_e$ là đại số Lie của $\ker F$, nên $\ker dF_e = 0$ chỉ nói rằng $\ker F$ rời rạc.
:::

## Hợp thành và tích

Với các đồng cấu $F \colon G \to H$ và $F' \colon H \to K$, quy tắc dây chuyền cho $d(F' \circ F)_e = dF'_e \circ dF_e$, và ánh xạ đồng nhất của $G$ đi đến ánh xạ đồng nhất của $\mathfrak{g}$. Trong ngôn ngữ của các phạm trù, $G \mapsto \mathfrak{g}$, $F \mapsto dF_e$ là một hàm tử từ các nhóm Lie đến các đại số Lie thực. Phần còn lại của cuốn sách hỏi rằng ta có thể đi ngược lại xa đến đâu. Những đại số con nào đến từ các nhóm con (Chương 3), và những đồng cấu nào giữa các đại số đến từ các đồng cấu giữa các nhóm (Chương 4)?

Tích $G \times H$ của hai nhóm Lie là một nhóm Lie với đa tạp tích. Đại số Lie của nó là $\mathfrak{g} \oplus \mathfrak{h}$ với
$$ [(X, A), (Y, B)] = ([X, Y], [A, B]) . $$ {#eq:gliea-product}
Thật vậy, các phép chiếu xuống $G$ và $H$ là các đồng cấu, nên chúng bảo toàn các móc, và một vectơ của $T_eG \oplus T_eH$ được xác định bởi hai hình chiếu của nó.

::: example ex:gliea-u2 (Các nhóm $SU(2) \times U(1)$ và $U(2)$)
Ánh xạ $F(A, z) = zA$ từ $SU(2) \times U(1)$ đến $U(2)$ là một đồng cấu, vì các vô hướng giao hoán với các ma trận. Vi phân $(X, is) \mapsto X + isI$ của nó là một đẳng cấu, vì mỗi $Y \in \mathfrak{u}(2)$ là $\big( Y - \frac{\operatorname{tr} Y}{2} I \big) + \frac{\operatorname{tr} Y}{2} I$. Hạt nhân có hai phần tử, $(I, 1)$ và $(-I, -1)$. Vậy hai nhóm có các đại số Lie đẳng cấu với nhau. Hai nhóm không đẳng cấu, vì các tâm của chúng không đẳng cấu: tâm của nhóm thứ nhất là $\{I, -I\} \times U(1)$, có hai thành phần, và tâm của nhóm thứ hai là một đường tròn. @exr:gliea-un-quotient xét $U(n)$.
:::

::: check chk:gliea-functor
1. Tìm hạt nhân và hạng của đồng cấu $\mathbb{R} \to U(1)$, $t \mapsto e^{it}$, và kiểm tra phần 2 của @prop:gliea-constant-rank.
2. Có một đồng cấu đơn ánh từ $SU(2)$ đến một nhóm Lie có số chiều 2 không?
3. Nhóm $U(1) \times U(1)$ có đại số Lie $\mathbb{R}^2$. Hãy nêu hai nhóm Lie liên thông khác có đại số Lie này.
:::
