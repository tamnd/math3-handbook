---
title: "Tiếp theo là gì"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/09-lnag-next.md
source_hash: "89ba4b3f"
translator: agent
reviewed_by: ""
---

Bây giờ ta có ngôn ngữ của sách: các nhóm đại số, các nhóm con đóng của chúng, các tác động của chúng với các quỹ đạo đóng, và các đại số Lie của chúng cùng với biểu diễn phụ hợp. Các chương tiếp theo nhìn vào bên trong một nhóm.

Chương 3 tách mỗi phần tử thành một phần nửa đơn và một phần lũy đơn, đó là phân tích Jordan. Ma trận $1 + E_{12}$ của Mục 2.6 là lũy đơn, và $\operatorname{diag}(a, a^{-1})$ là nửa đơn; hai ma trận này ứng xử khác nhau dưới $\operatorname{Ad}$, như @ex:lnag-centralizer-char2 đã bắt đầu cho thấy. Chương 4 nghiên cứu các nhóm gồm các phần tử nửa đơn, tức là các xuyến, và các đặc trưng của chúng. Chương đó chứng minh rằng $\operatorname{Lie} Z_G(s) = \mathfrak{g}^{\operatorname{Ad} s}$ với $s$ nửa đơn, nên ở đó bao hàm thức của @prop:lnag-centralizer-lie là một đẳng thức.

Chương 5 dựng thương $G/H$ của một nhóm theo một nhóm con đóng như một đa tạp. Chương đó dùng @cor:lnag-closed-orbit để tìm một quỹ đạo đóng, @prop:lnag-image cho các ảnh, và @thm:lnag-homomorphism-dimension cho các số chiều. Trong đặc số $p$, ánh xạ thương có thể là song ánh mà không là một đẳng cấu, như Frobenius của Mục 2.8. Chương 5 chứng minh, bằng lập luận riêng của chương, tiêu chuẩn mà chương đó cần: một cấu xạ đẳng biến song ánh có vi phân song ánh tại một điểm là một đẳng cấu, như trong @thm:lnag-equivariant.

::: check chk:lnag-next
1. Những kết quả nào của chương này cần $\operatorname{char} k = 0$?
2. Hãy nêu một đồng cấu nhóm đại số song ánh mà không là một đẳng cấu.
3. Hãy nêu một nhóm con đóng $H \subseteq G$ với $\operatorname{Lie}(H) = \operatorname{Lie}(G)$ và $H \neq G$.
:::
