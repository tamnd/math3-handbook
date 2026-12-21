---
title: Ánh xạ mở và ánh xạ đóng
source: content/G1-topology/02-maps-and-homeomorphisms/04-tmap-open-closed.md
source_hash: "1182fe28"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên tục kéo các tập mở về thành các tập mở. Các ánh xạ đẩy các tập mở đi tới thành các tập mở tạo thành một lớp thứ hai, và đó không phải là cùng một lớp.

::: definition def:tmap-open-map (Ánh xạ mở)
Một ánh xạ $f \colon X \to Y$ là một **ánh xạ mở** khi $f(U)$ mở trong $Y$ với mỗi tập mở $U$ của $X$.
:::

::: lean def:tmap-open-map
:::

::: definition def:tmap-closed-map (Ánh xạ đóng)
Một ánh xạ $f \colon X \to Y$ là một **ánh xạ đóng** khi $f(F)$ đóng trong $Y$ với mỗi tập đóng $F$ của $X$.
:::

::: lean def:tmap-closed-map
:::

Ảnh giữ nguyên hợp, $f(\bigcup_i U_i) = \bigcup_i f(U_i)$, nên $f$ mở khi $f(B)$ mở với mỗi $B$ trong một cơ sở của $X$. Ảnh không giữ nguyên giao hay phần bù, và đó là lý do ánh xạ mở và ánh xạ đóng khác nhau, trong khi với nghịch ảnh thì hai khái niệm trùng nhau.

::: proposition prop:tmap-open-bijection (Song ánh mở)
Với một song ánh liên tục $f \colon X \to Y$, các điều sau là tương đương: $f$ là một phép đồng phôi; $f$ mở; $f$ đóng.
:::

::: proof
Ánh xạ ngược $g = f^{-1}$ có $g^{-1}(U) = f(U)$ với mỗi $U \subseteq X$. Vậy $g$ liên tục đúng khi $f(U)$ mở với mỗi tập mở $U$, tức là khi $f$ mở. Theo (2) của @thm:tmap-equivalent-forms, $g$ liên tục đúng khi $f(F)$ đóng với mỗi tập đóng $F$, tức là khi $f$ đóng.
:::

::: lean prop:tmap-open-bijection
:::

::: example ex:tmap-projection (Phép chiếu của mặt phẳng)
Cho $p(x, y) = x$ từ $\mathbb{R}^2$ vào $\mathbb{R}$. Các hình chữ nhật mở $(a, b) \times (c, d)$ tạo thành một cơ sở của $\mathbb{R}^2$, và $p$ biến mỗi hình chữ nhật đó lên khoảng mở $(a, b)$. Vậy $p$ mở. Hypebol $H = \{ (x, y) : xy = 1 \}$ là tập đóng, vì là nghịch ảnh của tập đóng $\{ 1 \}$ qua ánh xạ liên tục $xy$. Ảnh $p(H) = \mathbb{R} \setminus \{ 0 \}$ của nó không đóng, như trong @fig:tmap-projection. Vậy $p$ không đóng.
:::

::: figure fig:tmap-projection {fig=g1-tmap-projection width=0.45}
Hypebol $xy = 1$ đóng trong mặt phẳng, và hình chiếu của nó lên trục $x$ là $\mathbb{R} \setminus \{ 0 \}$, một tập không đóng. Điểm $0$ là giới hạn của các điểm thuộc ảnh nhưng không nằm trong ảnh.
:::

Ba tính chất này độc lập với nhau. Ánh xạ $x \mapsto x^2$ trên $\mathbb{R}$ liên tục và đóng (@exr:tmap-open-closed-examples), nhưng không mở, vì nó biến $\mathbb{R}$ lên $[0, \infty)$. Phép bao hàm $[0, 1]$ vào $\mathbb{R}$ liên tục và đóng nhưng không mở. Ánh xạ đồng nhất từ $\mathbb{R}$ với tôpô thông thường vào $\mathbb{R}$ với tôpô rời rạc vừa mở vừa đóng, vì mỗi tập của tập đích vừa mở vừa đóng. Nó không liên tục, vì $\{ 0 \}$ mở trong tập đích nhưng không mở trong miền xác định.

::: check chk:tmap-open-closed
1. Chứng minh rằng ánh xạ mũ $\mathbb{R} \to \mathbb{R}$ là mở nhưng không đóng.
2. Cho $f \colon X \to Y$ là một ánh xạ bất kỳ và cho $Y$ có tôpô rời rạc. Chứng minh rằng $f$ vừa mở vừa đóng.
3. Chứng minh rằng hợp của hai ánh xạ mở là ánh xạ mở.
:::
