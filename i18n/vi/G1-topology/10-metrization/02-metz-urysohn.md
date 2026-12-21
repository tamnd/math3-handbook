---
title: Định lý mêtric hóa Urysohn
source: content/G1-topology/10-metrization/02-metz-urysohn.md
source_hash: "f6c50f52"
translator: agent
reviewed_by: ""
---

Khối lập phương $[0, 1]^{\mathbb{N}}$ là khả mêtric, và mọi không gian con của nó đều khả mêtric. Vậy một không gian là khả mêtric khi nó nhúng được vào khối lập phương này. Chương 7 đã nhúng mỗi không gian chính quy hoàn toàn vào một khối lập phương $[0, 1]^J$, với một tọa độ cho mỗi hàm liên tục vào $[0, 1]$. Với một khối lập phương có đếm được tọa độ, ta cần một họ đếm được các hàm vẫn tách các điểm khỏi các tập đóng.

::: lemma lem:metz-embedding (Phép nhúng bằng đếm được hàm)
Cho $X$ là một không gian $T_1$, và cho $f_1, f_2, \dots \colon X \to [0, 1]$ liên tục. Giả sử với mỗi tập mở $W$ và mỗi $x \in W$ có một $n$ với $f_n(x) > 0$ và $f_n = 0$ trên $X \setminus W$. Khi đó ánh xạ $F(x) = (f_n(x))_{n \ge 1}$ là một phép nhúng $X$ vào $[0, 1]^{\mathbb{N}}$.
:::

::: proof
Ánh xạ $F$ liên tục theo @thm:spq-product-universal, vì các tọa độ của nó liên tục. Cho $x \ne y$. Tập $W = X \setminus \{ y \}$ là mở, vì $X$ là một không gian $T_1$, và nó chứa $x$. Vậy có một $f_n$ với $f_n(x) > 0 = f_n(y)$, và $F(x) \ne F(y)$. Vậy $F$ là đơn ánh.

Còn phải chỉ ra rằng $F$ biến mỗi tập mở $W$ của $X$ thành một tập mở của không gian con $F(X)$. Cho $x \in W$, và chọn $n$ với $f_n(x) > 0$ và $f_n = 0$ bên ngoài $W$. Tập $V = \{ t : t_n > 0 \}$ mở trong khối lập phương, và $F(x) \in V$. Nếu $F(y) \in V$ thì $f_n(y) > 0$, nên $y \in W$. Vậy $V \cap F(X)$ là một tập mở của $F(X)$ với $F(x) \in V \cap F(X) \subseteq F(W)$. Vì $x$ là một điểm bất kỳ của $W$, tập $F(W)$ mở trong $F(X)$.
:::

Tính chính quy và một cơ sở đếm được cho ta một họ như vậy.

::: theorem thm:metz-urysohn (Định lý mêtric hóa Urysohn)
Một không gian chính quy thỏa tiên đề đếm được thứ hai $X$ nhúng được vào $[0, 1]^{\mathbb{N}}$. Do đó nó khả mêtric.
:::

::: proof
Một không gian thỏa tiên đề đếm được thứ hai là một không gian Lindelöf theo @thm:sax-second-countable, nên $X$ chuẩn tắc theo @thm:sax-lindelof-normal. Cho $\mathcal{B}$ là một cơ sở đếm được. Gọi một cặp $(B, B')$ các tập của $\mathcal{B}$ là tốt khi $\overline{B} \subseteq B'$. Có đếm được cặp tốt. Với mỗi cặp tốt, @thm:ury-urysohn cho một hàm liên tục $g \colon X \to [0, 1]$ với $g = 1$ trên $\overline{B}$ và $g = 0$ trên tập đóng $X \setminus B'$. Liệt kê các hàm này thành $f_1, f_2, \dots$, có lặp lại nếu chỉ có hữu hạn hàm.

Cho $W$ mở và $x \in W$. Chọn $B' \in \mathcal{B}$ với $x \in B' \subseteq W$. Theo @prop:sax-regular-nbhd có một tập mở $O$ với $x \in O$ và $\overline{O} \subseteq B'$. Chọn $B \in \mathcal{B}$ với $x \in B \subseteq O$. Khi đó $\overline{B} \subseteq \overline{O} \subseteq B'$, nên $(B, B')$ là một cặp tốt, và hàm $f_n$ của nó có $f_n(x) = 1$ và $f_n = 0$ bên ngoài $B'$, do đó bên ngoài $W$. Theo @lem:metz-embedding ánh xạ $F = (f_n)_n$ nhúng $X$ vào $[0, 1]^{\mathbb{N}}$. Khối lập phương là khả mêtric, chẳng hạn với mêtric $\sum_n 2^{-n} |s_n - t_n|$ của Mục 3, và mọi không gian con của nó cũng vậy.
:::

::: lean thm:metz-urysohn
:::

@fig:metz-hilbert-cube cho thấy hai bước của chứng minh. Khối lập phương Hilbert $H$ của @def:cpt-hilbert-cube đồng phôi với $[0, 1]^{\mathbb{N}}$, nên định lý đặt $X$ vào bên trong $H$.

::: figure fig:metz-hilbert-cube {fig=g1-metz-hilbert-cube width=1.0}
(a) Một cặp tốt $(B, B')$ với $\overline{B} \subseteq B'$, và hàm Urysohn của nó: hàm bằng $1$ trên $\overline{B}$ và bằng $0$ bên ngoài $B'$. (b) Ba tọa độ đầu của phép nhúng: một bản sao của $X$ trong hộp $[0, 1] \times [0, 1/2] \times [0, 1/3]$, là mặt đầu tiên của khối lập phương Hilbert $H$.
:::

Urysohn đã chứng minh định lý cho các không gian chuẩn tắc, trong một bài báo xuất hiện năm 1925, sau khi ông mất. Tychonoff chỉ ra trong một bài báo ngắn năm 1926 rằng một không gian chính quy thỏa tiên đề đếm được thứ hai là chuẩn tắc, đó là bước đầu tiên của chứng minh trên.

::: corollary cor:metz-separable (Các không gian khả mêtric khả li)
Với một không gian chính quy $X$, các tính chất sau tương đương.

1. $X$ thỏa tiên đề đếm được thứ hai.
2. $X$ khả mêtric và khả li.
3. $X$ đồng phôi với một không gian con của $[0, 1]^{\mathbb{N}}$.
:::

::: proof
Định lý cho thấy 1 kéo theo 3. Một không gian con của $[0, 1]^{\mathbb{N}}$ là khả mêtric. Khối lập phương thỏa tiên đề đếm được thứ hai theo @prop:sax-products, và mọi không gian con của nó cũng vậy, nên nó khả li. Vậy 3 kéo theo 2. Một không gian khả mêtric khả li thì thỏa tiên đề đếm được thứ hai theo @prop:metz-necessary, nên 2 kéo theo 1.
:::

::: lean cor:metz-separable
:::

Vậy trong các không gian chính quy, các không gian thỏa tiên đề đếm được thứ hai đúng là các không gian khả mêtric khả li. Một không gian khả mêtric không nhất thiết thỏa tiên đề đếm được thứ hai: một không gian rời rạc không đếm được là khả mêtric, và các điểm của nó tạo thành một họ không đếm được các tập mở rời nhau. Mục 5 bỏ điều kiện đếm được khỏi định lý.

::: check chk:metz-urysohn
1. Bước nào trong chứng minh của @thm:metz-urysohn dùng điều kiện $T_1$?
2. Mặt phẳng $\mathbb{R}^2$ có cơ sở đếm được gồm các đĩa mở có tâm hữu tỉ và bán kính hữu tỉ. Hãy nêu một cặp tốt, và phác họa hàm Urysohn của nó.
3. Đường thẳng Sorgenfrey là chính quy và có một tập đếm được trù mật. Tại sao định lý không áp dụng được?
:::
