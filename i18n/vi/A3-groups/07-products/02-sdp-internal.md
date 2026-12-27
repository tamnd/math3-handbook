---
title: Tích trực tiếp trong
source: content/A3-groups/07-products/02-sdp-internal.md
source_hash: "357e5eb2"
translator: agent
reviewed_by: ""
---

Một tích trực tiếp được xây từ bên ngoài: ta lấy hai nhóm và lập các cặp. Thường thì một nhóm được cho trước, và câu hỏi là nó có phải là tích trực tiếp của hai nhóm con của nó hay không. Trong $\mathbb{Z}/6$, lấy $H = \{0, 2, 4\}$ và $K = \{0, 3\}$. Mọi phần tử của $\mathbb{Z}/6$ là một tổng $h + k$ theo đúng một cách:
$$ 0 = 0 + 0, \quad 1 = 4 + 3, \quad 2 = 2 + 0, \quad 3 = 0 + 3, \quad 4 = 4 + 0, \quad 5 = 2 + 3 . $$
Vậy nhìn từ bên trong, $\mathbb{Z}/6$ trông giống $H \times K \cong \mathbb{Z}/3 \times \mathbb{Z}/2$. Mục này tìm các điều kiện cho hiện tượng này.

## Định nghĩa

::: definition def:sdp-internal-direct (Tích trực tiếp trong)
Một nhóm $G$ là **tích trực tiếp trong** của hai nhóm con $H$ và $K$ khi

1. $H$ và $K$ chuẩn tắc trong $G$,
2. $H \cap K = \{e\}$, và
3. $HK = G$, tức là mọi phần tử của $G$ là một tích $hk$ với $h \in H$ và $k \in K$.
:::

::: lean def:sdp-internal-direct
:::

Tích trực tiếp $G \times H$ của @def:sdp-direct-product là tích trực tiếp trong của các nhóm con $G \times \{e\}$ và $\{e\} \times H$ của nó. Cả hai đều chuẩn tắc, như ta đã thấy ở @sec:sdp-external, chúng chỉ giao nhau tại $(e, e)$, và $(g, e)(e, h) = (g, h)$. Định lý dưới đây cho chiều ngược lại.

::: lemma lem:sdp-commute (Các nhóm con chuẩn tắc chỉ giao nhau tại phần tử đơn vị)
Cho $H$ và $K$ là các nhóm con chuẩn tắc của $G$ với $H \cap K = \{e\}$. Khi đó $hk = kh$ với mọi $h \in H$ và $k \in K$.
:::

::: proof
Xét hoán tử $c = h k h^{-1} k^{-1}$. Nhóm nó thành $c = (h k h^{-1}) k^{-1}$. Vì $K$ chuẩn tắc, $h k h^{-1} \in K$, nên $c \in K$. Nhóm nó thành $c = h (k h^{-1} k^{-1})$. Vì $H$ chuẩn tắc, $k h^{-1} k^{-1} \in H$, nên $c \in H$. Do đó $c \in H \cap K = \{e\}$, và $hk = kh$.
:::

::: lean lem:sdp-commute
:::

::: theorem thm:sdp-internal-direct (Tích trực tiếp trong và ngoài)
Cho $G$ là tích trực tiếp trong của $H$ và $K$. Khi đó ánh xạ
$$ f \colon H \times K \to G, \qquad f(h, k) = hk $$
là một đẳng cấu. Mọi phần tử của $G$ là một tích $hk$ với $h \in H$ và $k \in K$ theo đúng một cách.
:::

::: proof
Ánh xạ $f$ là một đồng cấu. Theo @lem:sdp-commute ta có thể chuyển $k_1$ qua $h_2$:
$$ f(h_1, k_1) f(h_2, k_2) = h_1 k_1 h_2 k_2 = h_1 h_2 k_1 k_2 = f(h_1 h_2, k_1 k_2) . $$
Ánh xạ là toàn ánh, vì $HK = G$. Hạt nhân của nó là tập các cặp với $hk = e$, tức là $h = k^{-1}$. Một phần tử như vậy nằm trong $H \cap K = \{e\}$, nên $h = k = e$, và $f$ là đơn ánh. Một đồng cấu song ánh là một đẳng cấu. Tính duy nhất của các thừa số chính là tính đơn ánh của $f$.
:::

::: lean thm:sdp-internal-direct
:::

Với các nhóm hữu hạn, ta có thể thay điều kiện thứ ba bằng một phép đếm. Nếu $H$ và $K$ chuẩn tắc với $H \cap K = \{e\}$, thì $|HK| = |H| \cdot |K|$ theo công thức tích (@prop:cos-product-formula). Vậy $HK = G$ khi và chỉ khi $|H| \cdot |K| = |G|$.

Mỗi điều kiện của định nghĩa đều cần thiết. Trong $S_3$, các nhóm con $A_3 = \langle (1\ 2\ 3) \rangle$ và $K = \langle (1\ 2) \rangle$ giao nhau tại $\{e\}$, và $|A_3| \cdot |K| = 6$, nên $A_3 K = S_3$. Nhưng $K$ không chuẩn tắc, và $S_3$ không abel, nên nó không đẳng cấu với $\mathbb{Z}/3 \times \mathbb{Z}/2$. Khung bên trái của @fig:sdp-opening trong phần mở đầu cho thấy $\mathbb{Z}/3 \times \mathbb{Z}/2$, và khung bên phải cho thấy $S_3$. Mục sau tìm một tích phù hợp với $S_3$.

## Ví dụ

::: example ex:sdp-internal (Tích trực tiếp trong)
1. Nhóm bốn Klein $V_4 = \{e, a, b, c\}$ của @def:grp-klein-four là abel, nên mọi nhóm con đều chuẩn tắc. Các nhóm con $\langle a \rangle$ và $\langle b \rangle$ giao nhau tại $\{e\}$, và tích của chúng có $2 \cdot 2 = 4$ phần tử. Vậy $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. Cặp $\langle a \rangle$, $\langle c \rangle$ cũng dùng được, nên các thừa số không được xác định bởi nhóm.
2. Trong $\mathbb{Z}/6$, các nhóm con $\{0, 2, 4\} \cong \mathbb{Z}/3$ và $\{0, 3\} \cong \mathbb{Z}/2$ giao nhau tại $\{0\}$, và $3 \cdot 2 = 6$. Đây lại là $\mathbb{Z}/6 \cong \mathbb{Z}/3 \times \mathbb{Z}/2$, như trong @thm:sdp-crt.
3. Nhóm cyclic $\mathbb{Z}/4$ không phải là tích trực tiếp trong của hai nhóm con thực sự. Nhóm con cấp 2 duy nhất của nó là $\{0, 2\}$, mà hai nhóm con cấp 2 thì phải giao nhau tại $\{0\}$.
4. Cho $G$ là nhóm abel cấp $mn$ với $\gcd(m, n) = 1$. Đặt $H = \{g : g^m = e\}$ và $K = \{g : g^n = e\}$. Khi đó $G$ là tích trực tiếp trong của $H$ và $K$ (@exr:sdp-coprime-split). Chương 8 bắt đầu từ phép tách này.
:::

## Hình lục giác

Nhóm nhị diện $D_6$ của hình lục giác đều có 12 phần tử: các phép quay $e, r, \dots, r^5$ và các phép phản xạ $s, rs, \dots, r^5 s$ (@thm:grp-dihedral-elements). Ta tìm hai nhóm con chuẩn tắc trong nó.

Phép quay nửa vòng $r^3$ giao hoán với mọi phần tử. Nó giao hoán với các phép quay, và $s r^3 = r^{-3} s = r^3 s$ theo quy tắc $s r^k = r^{-k} s$ của @prop:grp-dihedral-relations, vì $r^6 = e$. Vậy $K = \{e, r^3\}$ là một nhóm con chuẩn tắc cấp 2.

Đặt $H = \{e, r^2, r^4, s, r^2 s, r^4 s\}$. Các phép quay $120$ và $240$ độ và ba phép phản xạ trong $H$ biến tam giác có các đỉnh $p_1, p_3, p_5$ thành chính nó. Vậy $H$ là nhóm $D_3$ của tam giác này, và $D_3 \cong S_3$ qua tác động của nó lên ba đỉnh. Nhóm con $H$ có chỉ số 2 trong $D_6$, nên nó chuẩn tắc theo @prop:hom-index-two. Cuối cùng $r^3 \notin H$, nên $H \cap K = \{e\}$, và $|H| \cdot |K| = 12$.

::: proposition prop:sdp-hexagon (Nhóm của hình lục giác)
$D_6 \cong S_3 \times \mathbb{Z}/2$. Thừa số $S_3$ là nhóm của tam giác $p_1 p_3 p_5$, và thừa số $\mathbb{Z}/2$ được sinh bởi phép quay nửa vòng.
:::

Chứng minh là phép đếm ở trên cùng với @thm:sdp-internal-direct. Cùng lập luận đó dùng được cho $D_n$ với $n = 2m$ và $m$ lẻ (@exr:sdp-dihedral-product). Với $D_4$ nó không dùng được. Mọi nhóm con cấp 4 trong $D_4$ đều chứa phép quay nửa vòng $r^2$, và nhóm con chuẩn tắc cấp 2 duy nhất là $\{e, r^2\}$. Thực ra $D_4$ hoàn toàn không phải là tích trực tiếp của hai nhóm con thực sự (@chk:sdp-internal).

::: check chk:sdp-internal
1. Trong $\mathbb{Z}/12$, chứng tỏ rằng $\langle 4 \rangle$ và $\langle 3 \rangle$ cho một tích trực tiếp trong. Đó là tích nào của các nhóm cyclic?
2. Viết $U(8) = \{1, 3, 5, 7\}$ thành tích trực tiếp trong của hai nhóm con cấp 2.
3. Giải thích vì sao $D_4$ không đẳng cấu với $H \times K$ với bất kỳ nhóm $H$ cấp 4 và $K$ cấp 2 nào.
:::
