---
title: Ba dạng của tính compact là một
source: content/N3-real-analysis/04-compactness/04-cpt-equivalence.md
source_hash: "e88d48a8"
translator: agent
reviewed_by: ""
---

Bây giờ ta có ba tính chất của một tập $K$ của một không gian mêtric: compact, compact theo dãy, và đầy đủ và hoàn toàn bị chặn. Mục này chứng minh rằng chúng là như nhau. Một công cụ nữa bắc cầu giữa phủ và dãy, một số đo xem một phủ mở chừa ra bao nhiêu chỗ.

::: definition def:cpt-lebesgue-number (Số Lebesgue)
Cho $\mathcal{U}$ là một phủ mở của một tập $K$ của một không gian mêtric. Một số $\delta > 0$ là một **số Lebesgue** của $\mathcal{U}$ khi với mỗi $x \in K$, hình cầu $B(x, \delta)$ nằm trong một phần tử nào đó của $\mathcal{U}$.
:::

::: lean def:cpt-lebesgue-number
:::

Mỗi số dương nhỏ hơn lại là một số Lebesgue. Một phủ không nhất thiết có số Lebesgue. Phủ của $(0, 1]$ bởi các khoảng $(1/n, 2)$ không có số Lebesgue nào: hình cầu $B(x, \delta)$ quanh một điểm $x < \delta$ chứa các điểm gần $0$ và không nằm trong $U_n$ nào.

::: theorem thm:cpt-lebesgue-number (Bổ đề số Lebesgue)
Cho $K$ là một tập compact theo dãy của một không gian mêtric $X$. Khi đó mỗi phủ mở của $K$ có một số Lebesgue.
:::

::: proof
Cho $\mathcal{U}$ là một phủ mở của $K$ không có số Lebesgue. Khi đó với mỗi $n$, số $1/n$ không thỏa mãn, nên có một điểm $x_n \in K$ có hình cầu $B(x_n, 1/n)$ không nằm trong phần tử nào của $\mathcal{U}$. Một dãy con $(x_{n_k})$ hội tụ về một điểm $x \in K$. Chọn một phần tử $U$ của $\mathcal{U}$ với $x \in U$, và $r > 0$ với $B(x, r) \subseteq U$.

Chọn $k$ với $d(x_{n_k}, x) < r/2$ và $1/n_k < r/2$. Với $y \in B(x_{n_k}, 1/n_k)$, bất đẳng thức tam giác cho $d(y, x) < 1/n_k + r/2 < r$. Vậy $B(x_{n_k}, 1/n_k) \subseteq B(x, r) \subseteq U$, điều này mâu thuẫn với cách chọn $x_{n_k}$.
:::

::: lean thm:cpt-lebesgue-number
:::

@fig:cpt-lebesgue-number cho thấy một số Lebesgue của một phủ của một hình chữ nhật. Chương trình vẽ hình này tính, với mỗi điểm $x$ của một lưới mịn trên $K$, số $\max_i (r_i - |x - c_i|)$, trong đó $U_i$ là hình tròn tâm $c_i$ bán kính $r_i$. Hình cầu bán kính này quanh $x$ nằm trong hình tròn tốt nhất. Số nhỏ nhất trong các số này trên $K$ là số Lebesgue lớn nhất, và nó vào khoảng $0.14$.

::: figure fig:cpt-lebesgue-number {fig=n3-cpt-lebesgue-number width=0.75}
Một hình chữ nhật $K$ được phủ bởi bốn hình tròn mở $U_1, \dots, U_4$. Số Lebesgue lớn nhất $\delta$ của phủ này là giá trị nhỏ nhất trên $K$ của độ sâu của một điểm bên trong hình tròn chứa nó tốt nhất. Đường tròn nhỏ là hình cầu $B(x, \delta)$ quanh điểm $x$ tại đó độ sâu này nhỏ nhất. Nó nằm trong $U_2$, vẽ có màu, và tiếp xúc với biên của nó.
:::

## Định lý chính

::: theorem thm:cpt-sequential-equivalence (Ba dạng của tính compact)
Với một tập con $K$ của một không gian mêtric $X$, các điều sau là tương đương.

1. $K$ compact.
2. $K$ compact theo dãy.
3. $K$ đầy đủ với mêtric cảm sinh và hoàn toàn bị chặn.
:::

::: proof
*(1) suy ra (2).* Cho $(x_n)$ là một dãy trong $K$, và giả sử không dãy con nào hội tụ về một điểm của $K$. Theo @lem:cpt-cluster, mỗi $y \in K$ có một hình cầu $B(y, r_y)$ chỉ chứa $x_n$ với hữu hạn $n$. Các hình cầu này tạo thành một phủ mở của $K$. Một phủ con hữu hạn bởi các hình cầu $B(y_1, r_1), \dots, B(y_m, r_m)$ tổng cộng chỉ chứa $x_n$ với hữu hạn $n$. Nhưng mỗi $x_n$ nằm trong $K$, nên nằm trong một trong các hình cầu này, và có vô hạn chỉ số $n$. Đây là một mâu thuẫn.

*(2) suy ra (3).* Theo @prop:cpt-sequential-complete, $K$ đầy đủ. Giả sử $K$ không hoàn toàn bị chặn. Theo @prop:cpt-net-inside, với một $\varepsilon > 0$ nào đó, không tập hữu hạn điểm nào của $K$ là một $\varepsilon$-lưới của $K$. Khi đó cách chọn tham lam ở cuối @sec:cpt-totally-bounded cho một dãy trong $K$ có các số hạng đôi một cách nhau ít nhất $\varepsilon$. Không dãy con nào của nó là một dãy Cauchy, nên không dãy con nào hội tụ. Điều này mâu thuẫn với (2).

*(3) suy ra (2).* Cho $(x_n)$ là một dãy trong $K$. Hữu hạn hình cầu bán kính $1$ phủ $K$, nên một trong số đó, $B_1$, chứa $x_n$ với mọi $n$ trong một tập chỉ số vô hạn $N_1$. Hữu hạn hình cầu bán kính $\tfrac12$ phủ $K$. Vậy một trong số đó, $B_2$, chứa $x_n$ với mọi $n$ trong một tập vô hạn $N_2 \subseteq N_1$. Tiếp tục như vậy, ta tìm được các hình cầu $B_k$ bán kính $1/k$ và các tập vô hạn $N_1 \supseteq N_2 \supseteq \cdots$ với $x_n \in B_k$ với $n \in N_k$. Chọn $n_1 < n_2 < \cdots$ với $n_k \in N_k$. Với $j, k \ge m$, cả $n_j$ và $n_k$ đều nằm trong $N_m$, nên $x_{n_j}$ và $x_{n_k}$ nằm trong $B_m$ và $d(x_{n_j}, x_{n_k}) < 2/m$. Vậy $(x_{n_k})$ là một dãy Cauchy của $K$, và nó hội tụ trong $K$ vì $K$ đầy đủ.

*(2) suy ra (1).* Cho $\mathcal{U}$ là một phủ mở của $K$. Theo @thm:cpt-lebesgue-number, nó có một số Lebesgue $\delta$. Theo phần đã chứng minh và @prop:cpt-net-inside, $K$ có một $\delta$-lưới hữu hạn $\{ s_1, \dots, s_m \}$ gồm các điểm của $K$. Mỗi hình cầu $B(s_j, \delta)$ nằm trong một phần tử $U_j$ nào đó của $\mathcal{U}$. Vì các hình cầu phủ $K$, các tập $U_1, \dots, U_m$ cũng vậy.
:::

::: lean thm:cpt-sequential-equivalence
:::

Chứng minh (3) suy ra (2) là phép chia đôi của N1 dưới một dạng mới. Ở đó, một khoảng được chia đôi, và nửa chứa vô hạn số hạng được giữ lại. Ở đây, một hình cầu bán kính $1/k$ chứa vô hạn số hạng được giữ lại. Tính đầy đủ của $K$ thay cho tính đầy đủ của $\mathbb{R}$.

Trong một không gian đầy đủ $X$, một tập con là đầy đủ khi và chỉ khi nó đóng, theo @thm:cmpl-closed-subspace. Điều này cho một dạng của định lý thường dễ kiểm tra nhất.

::: corollary cor:cpt-closed-totally-bounded (Các tập compact của một không gian đầy đủ)
Trong một không gian mêtric đầy đủ, một tập là compact khi và chỉ khi nó đóng và hoàn toàn bị chặn.
:::

::: lean cor:cpt-closed-totally-bounded
:::

Vậy trong một không gian đầy đủ, tính compact và các tập đóng bị chặn chỉ khác nhau ở khoảng cách giữa bị chặn và hoàn toàn bị chặn. @sec:cpt-heine-borel dùng điều này trong $\mathbb{R}^m$ và trong $\ell^2$.

## Các hệ quả

Sự tương đương cho phép ta chuyển tự do giữa phủ và dãy. Đây là ba hệ quả. Mỗi hệ quả dễ với một trong các dạng và khó hơn với các dạng còn lại.

::: proposition prop:cpt-separable (Không gian compact là khả li)
Mỗi không gian mêtric compact $K$ là khả li.
:::

::: proof
Theo định lý, $K$ hoàn toàn bị chặn. Với mỗi $n \ge 1$, chọn một $(1/n)$-lưới hữu hạn $S_n$ gồm các điểm của $K$, theo @prop:cpt-net-inside. Hợp $D = \bigcup_n S_n$ là đếm được. Mỗi hình cầu $B(x, r)$ của $K$ chứa một điểm của $S_n$ với $1/n < r$, nên $D$ trù mật trong $K$.
:::

::: lean prop:cpt-separable
:::

Vậy một không gian không khả li, chẳng hạn $\ell^\infty$ theo @thm:mtop-linf-not-separable, thì không compact. Hệ quả thứ hai là một dạng của định lý giao Cantor không cần các đường kính, được chứng minh trong @sec:cpt-products.

Hệ quả thứ ba là về khoảng cách. Một tập compact khác rỗng $K$ có hai điểm cách nhau $\operatorname{diam} K$. Chọn $x_n, y_n \in K$ với $d(x_n, y_n) \to \operatorname{diam} K$, là một số hữu hạn vì $K$ bị chặn. Chuyển sang một dãy con dọc theo đó $x_n \to x$, rồi sang một dãy con nữa dọc theo đó $y_n \to y$. Theo bất đẳng thức tam giác, $|d(x_n, y_n) - d(x, y)| \le d(x_n, x) + d(y_n, y)$, nên $d(x, y) = \operatorname{diam} K$. Tương tự, với một tập compact khác rỗng $K$ và một điểm $p$, có một điểm của $K$ gần $p$ nhất. Chương 5 suy ra cả hai sự kiện từ một định lý về các hàm liên tục trên các tập compact.

::: check chk:cpt-equivalence
1. Bước nào của chứng minh (1) suy ra (2) không còn đúng với dãy $x_n = n$ trong $\mathbb{R}$? Tìm phủ mở mà chứng minh dựng nên.
2. Tìm một số Lebesgue của phủ của $[0, 1]$ bởi hai khoảng $[0, \tfrac23)$ và $(\tfrac13, 1]$, là các khoảng mở trong $[0, 1]$.
3. Đưa ra một không gian mêtric đầy đủ và bị chặn nhưng không compact, và một không gian hoàn toàn bị chặn nhưng không compact.
:::
