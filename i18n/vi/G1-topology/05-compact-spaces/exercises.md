---
title: Bài tập
source: content/G1-topology/05-compact-spaces/exercises.md
source_hash: "d2fe05ba"
translator: agent
reviewed_by: ""
---

::: exercise exr:tcpt-which {level=1}
Những không gian nào sau đây là compact? Nêu lý do cho từng không gian.

1. Tập $\{ 0, 1, 2 \}$ với một tôpô bất kỳ.
2. Tập $\{ (x, y) : x^2 + y^2 < 1 \}$ của mặt phẳng.
3. Mặt cầu đơn vị $S^2$.
4. Một tập vô hạn với tôpô đối đếm được.
5. Tập $[0, 1]$ trong đường thẳng Sorgenfrey.
6. Tập $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ trong đường thẳng Sorgenfrey.
7. Tập $\mathbb{Z}$ với tôpô đối hữu hạn.
:::

::: exercise exr:tcpt-no-subcover {level=1}
Với mỗi không gian sau, hãy cho một phủ mở không có phủ con hữu hạn: $\mathbb{R}$; hình tròn mở của mặt phẳng; $\mathbb{Q} \cap [0, 1]$; không gian $[0, \omega_1)$.
:::

::: exercise exr:tcpt-interval-circle {level=1}
Chứng minh rằng compact hóa một điểm của $(0, 1)$ đồng phôi với $S^1$, và compact hóa một điểm của $[0, 1)$ đồng phôi với $[0, 1]$.
:::

::: exercise exr:tcpt-tube-proof {level=2}
Chứng minh @thm:tcpt-tube. Với mỗi $y \in Y$, chọn một tập mở cơ sở $U_y \times V_y$ với $(x, y) \in U_y \times V_y \subseteq N$, và dùng tính compact của $Y$.
:::

::: exercise exr:tcpt-two-compact {level=2}
Cho $K$ và $L$ là hai tập con compact rời nhau của một không gian Hausdorff $X$. Chứng minh rằng có các tập mở rời nhau $U \supseteq K$ và $V \supseteq L$.
:::

::: exercise exr:tcpt-intersection {level=2}
1. Chứng minh rằng giao của hai tập con compact của một không gian Hausdorff là compact.
2. Trong đường thẳng có hai gốc, tìm hai tập compact có giao không compact.
:::

::: exercise exr:tcpt-order-max {level=2}
Cho $Y$ là một tập sắp thứ tự toàn phần với tôpô thứ tự của nó, cho $X$ là compact, và cho $f \colon X \to Y$ liên tục. Chứng minh rằng $f$ có một giá trị lớn nhất. (Nếu không, các tập $f^{-1}((-\infty, y))$ với $y \in f(X)$ phủ $X$.)
:::

::: exercise exr:tcpt-product-factors {level=2}
Cho $X \times Y$ là compact, và cho $Y$ khác rỗng. Chứng minh rằng $X$ là compact. Sau đó dùng bổ đề ống để chứng minh rằng phép chiếu $X \times Y \to X$ là một ánh xạ đóng khi $Y$ compact, và tìm một tập đóng của $\mathbb{R} \times \mathbb{R}$ có hình chiếu lên nhân tử thứ nhất không đóng.
:::

::: exercise exr:tcpt-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng một tập con đóng của một không gian compact là compact, và một tập con compact của một không gian Hausdorff là đóng. Các phát biểu là `IsClosed s → IsCompact s` với `[CompactSpace X]`, và `IsCompact s → IsClosed s` với `[T2Space X]`.
:::

::: lean exr:tcpt-lean
:::

::: exercise exr:tcpt-omega-one-closed {level=3}
1. Chứng minh rằng $[0, \omega_1]$ với tôpô thứ tự của nó là compact. (Cho $\mathcal{U}$ là một phủ mở, và cho $\beta$ là số thứ tự nhỏ nhất sao cho $[\beta, \omega_1]$ được phủ bởi hữu hạn tập của $\mathcal{U}$. Chứng minh rằng $\beta = 0$.)
2. Suy ra rằng $[0, \omega_1]$ là compact hóa một điểm của $[0, \omega_1)$.
3. Chứng minh rằng $[0, \omega_1]$ là compact theo dãy.
:::

::: exercise exr:tcpt-q-star {level=3}
Chứng minh rằng compact hóa một điểm $\mathbb{Q}^*$ của $\mathbb{Q}$ là compact nhưng không phải là một không gian Hausdorff. Phần nào của chứng minh @thm:tcpt-one-point không còn đúng?
:::

::: exercise exr:tcpt-closed-fibres {level=3}
Cho $f \colon X \to Y$ là một ánh xạ liên tục và đóng sao cho mỗi thớ $f^{-1}(y)$ là compact. Chứng minh rằng $f$ là riêng. (Cho $K \subseteq Y$ là compact, và cho $\mathcal{U}$ phủ $f^{-1}(K)$. Với mỗi $y \in K$, cho $U_y$ là một hợp hữu hạn các tập của $\mathcal{U}$ chứa $f^{-1}(y)$. Tập $V_y = Y \setminus f(X \setminus U_y)$ là mở và chứa $y$.)
:::

::: exercise exr:tcpt-compact-nbhds {level=3}
Cho $X$ là một không gian Hausdorff compact địa phương, cho $x \in X$, và cho $W$ là một tập mở chứa $x$. Chứng minh rằng có một tập mở $V$ chứa $x$ có bao đóng compact $\overline{V} \subseteq W$. (Áp dụng @thm:tcpt-compact-closed trong một tập compact $K$ chứa một lân cận của $x$.)
:::

::: exercise exr:tcpt-not-sequential {level=3}
Cho $X = \{ 0, 1 \}^{\mathcal{P}(\mathbb{N})}$, tích của các bản sao của không gian rời rạc $\{ 0, 1 \}$ đánh chỉ số bởi các tập con của $\mathbb{N}$. Chương 9 chứng minh rằng $X$ là compact. Cho $x_n \in X$ là điểm với $x_n(S) = 1$ khi $n \in S$ và $x_n(S) = 0$ khi $n \notin S$. Chứng minh rằng dãy $(x_n)$ không có dãy con hội tụ nào. (Với một dãy con $(x_{n_k})$, xét tọa độ $S = \{ n_2, n_4, n_6, \dots \}$.)
:::

::: exercise exr:tcpt-bicompact {level=4 source=alexandroffurysohn1924}
Fréchet gọi một không gian là compact khi mỗi tập con vô hạn có một điểm giới hạn, tức là tính compact theo điểm tụ của @def:tcpt-limit-point-compact. Alexandroff và Urysohn gọi một không gian là song compact khi mỗi phủ mở có một phủ con hữu hạn. Hãy đọc các định nghĩa trong bài báo của họ. Sau đó chứng minh rằng hai khái niệm này trùng nhau với một không gian Hausdorff có một cơ sở đếm được. (Một cơ sở đếm được cho mỗi phủ mở một phủ con đếm được; sau đó dùng @thm:tcpt-variants.)
:::

::: exercise exr:tcpt-alexandroff {level=4 source=alexandroff1924}
Alexandroff đưa ra điểm thêm vào trong một bài báo về sự mêtric hóa các không gian compact địa phương. Cho $X$ là một không gian Hausdorff compact địa phương có compact hóa một điểm $X^*$ khả mêtric, với một mêtric $d$. Chứng minh rằng $X$ khả mêtric, và $X$ là hợp của các tập compact $K_n = \{ x \in X : d(x, \infty) \ge 1/n \}$. Tìm một không gian mêtric compact địa phương có compact hóa một điểm không khả mêtric.
:::
