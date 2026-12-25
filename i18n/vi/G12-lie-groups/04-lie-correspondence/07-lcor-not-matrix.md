---
title: "Một nhóm không phải là nhóm ma trận"
source: content/G12-lie-groups/04-lie-correspondence/07-lcor-not-matrix.md
source_hash: "16e5fe01"
translator: agent
reviewed_by: ""
---

Mỗi đại số Lie hữu hạn chiều là một đại số các ma trận, theo định lý Ado. Bây giờ ta chứng minh rằng một nhóm Lie liên thông không nhất thiết là một nhóm các ma trận.

Theo phân tích cực (@thm:gsub-polar), mỗi $g \in SL(2, \mathbb{R})$ là $R(\theta)e^X$ với đúng một phép quay $R(\theta)$ và đúng một ma trận đối xứng $X$ có vết $0$, và $(R(\theta), X) \mapsto R(\theta)e^X$ là một vi phôi. Các ma trận $X$ tạo thành một mặt phẳng, và mặt phẳng này vi phôi với một đĩa mở. Vậy $SL(2, \mathbb{R})$ vi phôi với $S^1 \times \mathbb{R}^2$, một xuyến đặc mở (@fig:lcor-sl2). Nhóm phủ phổ dụng của nó vi phôi với $\mathbb{R} \times \mathbb{R}^2$, và hạt nhân của phép phủ là $\mathbb{Z}$, được sinh bởi điểm cuối của phép nâng của $\theta \mapsto R(\theta)$, $0 \le \theta \le 2\pi$.

::: figure fig:lcor-sl2 {fig=g12-lcor-sl2 width=1.0}
(a) $SL(2, \mathbb{R})$ như một xuyến đặc mở. Đường tròn ở giữa là nhóm các phép quay. (b) Một phần của nhóm phủ phổ dụng, như một hình trụ đặc vô hạn. Các điểm được đánh dấu trên trục nằm trên $I$. Chúng là hạt nhân của phép phủ, và một vòng quanh xuyến đi lên một bậc.
:::

::: theorem thm:lcor-not-matrix (Nhóm phủ phổ dụng của $SL(2, \mathbb{R})$ không phải là một nhóm ma trận) {lean="none: phát biểu dùng nhóm phủ phổ dụng, mà Mathlib không có"}
Cho $p \colon \widetilde G \to SL(2, \mathbb{R})$ là phép phủ phổ dụng, và cho $F \colon \widetilde G \to GL(n, \mathbb{C})$ là một đồng cấu liên tục, với $n \ge 1$ bất kỳ. Khi đó $F$ tầm thường trên $\ker p \cong \mathbb{Z}$. Vậy $F$ không phải là đơn ánh, và với mọi $n$, nhóm $\widetilde G$ không đẳng cấu, với tư cách nhóm Lie, với một nhóm con Lie nào của $GL(n, \mathbb{C})$.
:::

Ý tưởng là $F$ có một cách mô tả thứ hai. Vi phân của nó mở rộng được lên $\mathfrak{sl}(2, \mathbb{C})$, và ở đó nhóm đơn liên và là một nhóm các ma trận.

::: proof
Theo @thm:gexp-continuous-smooth, đồng cấu $F$ trơn. Đồng nhất đại số của $\widetilde G$ với $\mathfrak{sl}(2, \mathbb{R})$ qua $dp$, và cho $\varphi = dF \colon \mathfrak{sl}(2, \mathbb{R}) \to \mathfrak{gl}(n, \mathbb{C})$. Đặt
$$ \varphi_{\mathbb{C}}(X + iY) = \varphi(X) + i\varphi(Y) , \qquad X, Y \in \mathfrak{sl}(2, \mathbb{R}) . $$
Đây là một ánh xạ tuyến tính phức trên $\mathfrak{sl}(2, \mathbb{C})$. Nó giữ móc, vì hai vế của $\varphi_{\mathbb{C}}([Z, Z']) = [\varphi_{\mathbb{C}}(Z), \varphi_{\mathbb{C}}(Z')]$ song tuyến tính phức và trùng nhau với $Z$ và $Z'$ thực.

Nhóm $SL(2, \mathbb{C})$ đơn liên (@ex:lcor-integrate). Theo @thm:lcor-integrate, ánh xạ $\varphi_{\mathbb{C}}$ tích phân được thành một đồng cấu $\Phi \colon SL(2, \mathbb{C}) \to GL(n, \mathbb{C})$ giữa các nhóm Lie thực. Cho $j \colon SL(2, \mathbb{R}) \to SL(2, \mathbb{C})$ là phép bao hàm. Các đồng cấu $\Phi \circ j \circ p$ và $F$ từ nhóm liên thông $\widetilde G$ có cùng vi phân $\varphi$. Vậy $F = \Phi \circ j \circ p$, và $F$ tầm thường trên $\ker p$. Vì $\ker p$ không tầm thường, $F$ không phải là đơn ánh.
:::

Chứng minh cho thấy mỗi biểu diễn hữu hạn chiều của $\mathfrak{sl}(2, \mathbb{R})$ tích phân được lên $SL(2, \mathbb{R})$, mặc dù nhóm này không đơn liên. Các vòng của $SL(2, \mathbb{R})$ có thể co lại được trong $SL(2, \mathbb{C})$.

::: check chk:lcor-not-matrix
1. Chứng minh dùng tính chất nào của $SL(2, \mathbb{C})$ mà $SL(2, \mathbb{R})$ không có?
2. Nhóm phủ phổ dụng của $U(n)$ có phải là một nhóm các ma trận không?
3. Đại số của $\widetilde G$ có một biểu diễn trung thành không?
:::
