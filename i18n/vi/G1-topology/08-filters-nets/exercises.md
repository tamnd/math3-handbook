---
title: Bài tập
source: content/G1-topology/08-filters-nets/exercises.md
source_hash: "ed75f6e7"
translator: agent
reviewed_by: ""
---

::: exercise exr:fil-directed-which {level=1}
Những cái nào sau đây là tập định hướng?

1. $\mathbb{Z}$ với thứ tự của nó.
2. Các tập con của $\{ 1, 2, 3 \}$ có nhiều nhất hai phần tử, sắp theo quan hệ bao hàm.
3. Các tập mở khác rỗng của $\mathbb{R}$, với $U \le V$ khi $V \subseteq U$.
4. $\mathbb{R} \setminus \{ 0 \}$, với $x \le y$ khi $|x| \le |y|$.
:::

::: exercise exr:fil-tails {level=1}
Mô tả bộ lọc các phần đuôi của mỗi dãy sau trong $\mathbb{R}$, và cho biết nó có hội tụ không.

1. $x_n = 1/n$.
2. $x_n = 5$ với mỗi $n$.
3. $0, 1, 0, 1, \dots$
:::

::: exercise exr:fil-finite-nbhd {level=1}
Cho $X = \{ a, b, c \}$ với tôpô $\{ \emptyset, \{ a \}, \{ a, b \}, X \}$. Viết các bộ lọc lân cận $\mathcal{N}(a)$, $\mathcal{N}(b)$ và $\mathcal{N}(c)$ dưới dạng bộ lọc chính (@def:club-principal). Siêu lọc chính tại $a$ hội tụ tới những điểm nào?
:::

::: exercise exr:fil-open-nets {level=2}
Chứng tỏ rằng một tập $U$ của một không gian $X$ là mở khi và chỉ khi mỗi lưới hội tụ tới một điểm của $U$ thì cuối cùng nằm trong $U$. Dùng điều này để chứng minh lại rằng một ánh xạ giữ nguyên giới hạn của mọi lưới là liên tục.
:::

::: exercise exr:fil-unique-limit {level=2}
Chứng minh rằng trong một không gian Hausdorff, một lưới có nhiều nhất một giới hạn. Sau đó cho $\mathbb{R}_c$ là đường thẳng đối đếm được và dựng, như trong chứng minh của @thm:fil-hausdorff-nets, một lưới hội tụ tới $0$ và tới $1$.
:::

::: exercise exr:fil-image-ultra {level=2}
Chứng minh @prop:fil-image-ultrafilter. Chứng tỏ rằng ảnh của siêu lọc chính tại $a$ là siêu lọc chính tại $f(a)$.
:::

::: exercise exr:fil-riemann {level=2}
Cho $f(x) = x$ trên $[0, 1]$, và cho $S(P) = \sum_i s_i (t_i - t_{i-1})$ là tổng Riemann của một phân hoạch có đánh dấu $P$ (@sec:fil-nets).

1. Chứng tỏ rằng $|S(P) - \tfrac12| \le \tfrac12 \max_i (t_i - t_{i-1})$. (So sánh mỗi điểm đánh dấu với trung điểm của khoảng chứa nó.)
2. Chứng tỏ rằng lưới $(S(P))$, có chỉ số là các phân hoạch có đánh dấu sắp theo quan hệ mịn hơn, hội tụ tới $\tfrac12$.
3. Cho $g$ bằng $1$ trên các số hữu tỉ và bằng $0$ trên các số còn lại. Chứng tỏ rằng lưới các tổng Riemann của $g$ không có giới hạn.
:::

::: exercise exr:fil-cocountable-net {level=2}
Cho $D$ là họ các tập con đếm được của $\mathbb{R}$, sắp theo quan hệ bao hàm. Với mỗi $C \in D$, chọn một điểm $x_C \in [0, 1] \setminus C$. Chứng tỏ rằng $D$ là một tập định hướng, và lưới $(x_C)_{C \in D}$ hội tụ trong đường thẳng đối đếm được $\mathbb{R}_c$ tới mỗi điểm của $\mathbb{R}$.
:::

::: exercise exr:fil-universal-sequence {level=2}
Chứng minh rằng một dãy phổ dụng là hằng kể từ một chỉ số nào đó. (Nếu dãy không nhận giá trị nào vô hạn lần, hãy chọn các chỉ số $n_1 < n_2 < \dots$ với các giá trị đôi một khác nhau, và xét tập các giá trị $x_{n_1}, x_{n_3}, x_{n_5}, \dots$)
:::

::: exercise exr:fil-lean {level=2 lean=true}
Chứng minh trong Lean rằng một dãy trong một không gian Hausdorff có nhiều nhất một giới hạn, với `tendsto_nhds_unique`. Sau đó chứng minh rằng một tập $s$ compact khi mỗi siêu lọc $\mathcal{U}$ với $s \in \mathcal{U}$ hội tụ tới một điểm của $s$, với `isCompact_iff_ultrafilter_le_nhds`.
:::

::: lean exr:fil-lean
:::

::: exercise exr:fil-nets-filters-proof {level=3}
1. Chứng minh phần 4 của @thm:fil-nets-filters.
2. Cho $(x_d)_{d \in D}$ là một lưới, và cho $\mathcal{G}$ là một bộ lọc chứa bộ lọc các phần đuôi của nó. Cho $E$ là tập các cặp $(d, A)$ với $A \in \mathcal{G}$ và $x_d \in A$, với $(d, A) \le (d', A')$ khi $d \le d'$ và $A' \subseteq A$. Chứng tỏ rằng $E$ là định hướng, và $y_{(d, A)} = x_d$ là một lưới con có bộ lọc các phần đuôi là $\mathcal{G}$.
:::

::: exercise exr:fil-compact-proof {level=3}
Chứng minh rằng phát biểu 3 của @thm:fil-compact-ultrafilters kéo theo phát biểu 1. (Cho $\mathcal{C}$ là một họ các tập đóng có tính chất giao hữu hạn. Mở rộng bộ lọc mà nó sinh ra thành một siêu lọc, và dùng @thm:tcpt-fip.)
:::

::: exercise exr:fil-universal-subnet {level=3}
Dùng @exr:fil-nets-filters-proof và @thm:club-ultrafilter-exists để chứng tỏ rằng mỗi lưới có một lưới con phổ dụng. Sau đó chứng minh rằng một không gian compact khi và chỉ khi mỗi lưới phổ dụng trong nó hội tụ.
:::

::: exercise exr:fil-arens {level=3 source=arens1950}
Không gian Arens $X$ có các điểm $\infty$, $a_n$ và $a_{n, m}$ với $n, m \ge 1$. Một tập $U \subseteq X$ là mở khi hai điều kiện sau thỏa mãn: nếu $a_n \in U$ thì $a_{n, m} \in U$ với mọi $m$ đủ lớn; và nếu $\infty \in U$ thì $a_n \in U$ với mọi $n$ đủ lớn.

1. Kiểm tra rằng các tập này tạo thành một tôpô.
2. Cho $A$ là tập các điểm $a_{n, m}$. Chứng tỏ rằng $\infty \in \overline{A}$, và không có dãy nào gồm các điểm của $A$ hội tụ tới $\infty$.
3. Chứng tỏ rằng $X$ là một không gian dãy.
4. Kết luận rằng $X$ không thỏa tiên đề đếm được thứ nhất.
:::

::: exercise exr:fil-product-convergence {level=3}
Cho $X = \prod_i X_i$ với các phép chiếu $p_i$.

1. Chứng tỏ rằng một lưới $(x_d)$ trong $X$ hội tụ tới $x$ khi và chỉ khi $p_i(x_d) \to p_i(x)$ với mỗi $i$.
2. Chứng tỏ rằng một bộ lọc $\mathcal{F}$ trên $X$ hội tụ tới $x$ khi và chỉ khi $p_i(\mathcal{F}) \to p_i(x)$ với mỗi $i$.
:::

::: exercise exr:fil-moore-smith {level=4 source=moore1922}
Đọc các mục đầu của bài báo của Moore và Smith [@moore1922]. Viết lại định nghĩa hệ định hướng của họ và so sánh nó với @def:fil-directed-set. Sau đó chứng minh tiêu chuẩn Cauchy cho các lưới số thực: một lưới $(x_d)$ trong $\mathbb{R}$ hội tụ khi và chỉ khi với mỗi $\varepsilon > 0$ có một $d_0$ với $|x_d - x_e| < \varepsilon$ với mọi $d, e \ge d_0$.
:::

::: exercise exr:fil-cartan {level=4 source=cartan1937}
Đọc hai ghi chú năm 1937 của Cartan [@cartan1937]. So sánh định nghĩa bộ lọc của ông với @def:club-filter, và sự hội tụ của bộ lọc của ông với @def:fil-filter-limit. Sau đó chỉ dùng siêu lọc, chứng minh rằng ảnh liên tục của một không gian compact là compact.
:::
