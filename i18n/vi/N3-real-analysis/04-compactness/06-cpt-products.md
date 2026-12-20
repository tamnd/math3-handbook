---
title: Tính chất giao hữu hạn và các tích
source: content/N3-real-analysis/04-compactness/06-cpt-products.md
source_hash: "b3328193"
translator: agent
reviewed_by: ""
---

Một phủ mở của một không gian $K$ là một họ các tập mở có hợp bằng $K$. Các phần bù của chúng là các tập đóng có giao rỗng. Vậy tính compact, một phát biểu về các tập mở và các hợp, có thể được phát biểu lại bằng các tập đóng và các giao. Cách phát biểu lại này cho dạng compact của các khoảng lồng nhau mà Chương 3 đã hứa.

::: definition def:cpt-fip (Tính chất giao hữu hạn)
Một họ các tập $(F_i)_{i \in I}$ có **tính chất giao hữu hạn** khi mỗi họ con hữu hạn có giao khác rỗng: $F_{i_1} \cap \dots \cap F_{i_n} \ne \emptyset$ với mọi $i_1, \dots, i_n \in I$.
:::

::: lean def:cpt-fip
:::

Các tập đóng $[n, \infty)$ của $\mathbb{R}$, với $n \ge 1$, có tính chất giao hữu hạn, vì một giao hữu hạn của chúng là tập có $n$ lớn nhất. Giao của chúng là rỗng. Trong $(0, 1]$, các tập đóng $(0, 1/n]$ cũng hành xử như vậy. Cả hai không gian đều không compact, và mệnh đề tiếp theo nói rằng đây là lý do.

::: proposition prop:cpt-fip (Tính compact qua các tập đóng)
Một không gian mêtric $K$ là compact khi và chỉ khi mỗi họ các tập đóng của $K$ có tính chất giao hữu hạn đều có giao khác rỗng.
:::

::: proof
Cho $K$ compact, và cho $(F_i)$ là một họ các tập đóng của $K$ có tính chất giao hữu hạn. Giả sử $\bigcap_i F_i$ rỗng. Các tập $U_i = K \setminus F_i$ là mở, và hợp của chúng là $K \setminus \bigcap_i F_i = K$. Một phủ con hữu hạn $U_{i_1}, \dots, U_{i_n}$ cho $F_{i_1} \cap \dots \cap F_{i_n} = K \setminus (U_{i_1} \cup \dots \cup U_{i_n}) = \emptyset$. Điều này mâu thuẫn với tính chất giao hữu hạn.

Ngược lại, cho $(U_i)$ là một phủ mở của $K$ không có phủ con hữu hạn. Các tập $F_i = K \setminus U_i$ là đóng. Một giao hữu hạn $F_{i_1} \cap \dots \cap F_{i_n}$ là phần bù của $U_{i_1} \cup \dots \cup U_{i_n}$, mà tập này không phải là toàn bộ $K$, nên giao đó khác rỗng. Nhưng $\bigcap_i F_i = K \setminus \bigcup_i U_i$ là rỗng. Vậy điều kiện không thỏa mãn.
:::

::: lean prop:cpt-fip
:::

Một dãy lồng nhau các tập khác rỗng có tính chất giao hữu hạn, vì một giao hữu hạn của chúng là tập nhỏ nhất trong số đó. Điều này cho dạng compact của các khoảng lồng nhau.

::: corollary cor:cpt-nested-compact (Các tập compact lồng nhau)
Cho $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ là các tập compact khác rỗng của một không gian mêtric $X$. Khi đó $\bigcap_n K_n$ khác rỗng và compact.
:::

::: proof
Mỗi $K_n$ đóng trong $X$ theo @prop:cpt-closed-bounded, nên nó là một tập đóng của không gian compact $K_1$. Các tập này lồng nhau và khác rỗng, nên chúng có tính chất giao hữu hạn. Theo @prop:cpt-fip, áp dụng cho không gian $K_1$, giao của chúng khác rỗng. Giao này đóng và nằm trong $K_1$, nên nó compact theo @prop:cpt-closed-subset.
:::

::: lean cor:cpt-nested-compact
:::

Hãy so sánh điều này với định lý giao Cantor (@thm:cmpl-cantor-intersection). Định lý đó cần một không gian đầy đủ và các đường kính dần tới $0$, và nó cho đúng một điểm chung. Ở đây tính compact của các tập thay cho cả hai điều kiện, và giao có thể lớn, như trong @fig:cpt-fip. Với các khoảng đóng bị chặn $K_n = [a_n, b_n]$, hệ quả cho tính chất khoảng lồng nhau của N1 (@prop:reals-nested-intervals) một cách đầy đủ, không cần điều kiện về độ dài.

::: figure fig:cpt-fip {fig=n3-cpt-fip width=1}
Các tập compact lồng nhau $K_1 \supseteq K_2 \supseteq K_3 \supseteq \cdots$ trong mặt phẳng, mỗi tập là một hình elip đóng, được tô đậm dần khi $n$ tăng. Các đường kính của chúng không dần tới $0$. Giao của chúng, vẽ bằng màu, là cả một hình elip chứ không phải một điểm.
:::

## Tích của hai không gian

Cho $X$ và $Y$ là các không gian mêtric, và trang bị cho $X \times Y$ một trong các mêtric tích $d_1$, $d_2$ hoặc $d_\infty$ của @def:ms-product-metric. Theo @eq:ms-product-comparison, ba mêtric có cùng các dãy hội tụ. Với $d_\infty$, dãy $(x_n, y_n)$ hội tụ tới $(x, y)$ khi và chỉ khi $x_n \to x$ trong $X$ và $y_n \to y$ trong $Y$, vì $d_\infty$ là khoảng cách lớn hơn trong hai khoảng cách.

::: proposition prop:cpt-product-two (Tích của hai không gian compact)
Nếu $X$ và $Y$ là các không gian mêtric compact, thì $X \times Y$ compact với mỗi mêtric trong ba mêtric tích.
:::

::: proof
Ta chứng minh rằng $X \times Y$ compact theo dãy, rồi dùng @thm:cpt-sequential-equivalence. Cho $(x_n, y_n)$ là một dãy trong $X \times Y$. Vì $X$ compact theo dãy, một dãy con $(x_{n_k})$ hội tụ trong $X$. Vì $Y$ compact theo dãy, dãy $(y_{n_k})$ có một dãy con $(y_{n_{k_j}})$ hội tụ trong $Y$. Dãy $(x_{n_{k_j}})$ là một dãy con của một dãy hội tụ, nên nó vẫn hội tụ. Vậy $(x_{n_{k_j}}, y_{n_{k_j}})$ hội tụ trong $X \times Y$.
:::

::: lean prop:cpt-product-two
:::

Bằng quy nạp, tích của hữu hạn không gian compact là compact. Điều này cho một chứng minh thứ ba rằng các khối lập phương $[-R, R]^m$ của $\mathbb{R}^m$ là compact, như tích của $m$ khoảng compact.

## Tích đếm được

Với vô hạn thừa số, các mêtric tích $d_1$, $d_2$ và $d_\infty$ có thể nhận giá trị vô hạn. Một tổng với các trọng số giảm nhanh tránh được điều này.

::: theorem thm:cpt-countable-product (Tích đếm được của các không gian compact)
Với mỗi $n \ge 1$, cho $(X_n, d_n)$ là một không gian mêtric, và cho $X$ là tập các dãy $x = (x_1, x_2, \dots)$ với $x_n \in X_n$ với mỗi $n$. Đặt
$$ d(x, y) = \sum_{n=1}^{\infty} 2^{-n} \min\big(d_n(x_n, y_n), 1\big) . $$ {#eq:cpt-product-metric}

1. Hàm $d$ là một mêtric trên $X$. Một dãy $(x^{(k)})$ của $X$ hội tụ tới $x$ theo $d$ khi và chỉ khi $x^{(k)}_n \to x_n$ trong $X_n$ với mỗi $n$.
2. Nếu mỗi $X_n$ là compact, thì $X$ là compact.
:::

::: proof
*Phần 1.* Các số hạng của chuỗi không vượt quá $2^{-n}$, nên chuỗi hội tụ, và $d(x, y) \le 1$. Mỗi hàm $\min(d_n, 1)$ là một mêtric trên $X_n$ theo @exr:ms-truncated-metric. Vậy các số hạng của chuỗi đối xứng và thỏa mãn bất đẳng thức tam giác, và tổng cũng vậy. Tổng bằng $0$ chỉ khi mỗi số hạng bằng $0$, tức là khi $x = y$.

Nếu $d(x^{(k)}, x) \to 0$, thì $\min(d_n(x^{(k)}_n, x_n), 1) \le 2^n d(x^{(k)}, x) \to 0$, nên $x^{(k)}_n \to x_n$ với mỗi $n$. Ngược lại, giả sử mỗi số hạng hội tụ, và cho $\varepsilon > 0$. Chọn $N$ với $2^{-N} < \varepsilon/2$, để các số hạng với $n > N$ có tổng nhỏ hơn $\varepsilon/2$. Với mỗi $n \le N$ có một $k_n$ sao cho $d_n(x^{(k)}_n, x_n) < \varepsilon/2$ với $k \ge k_n$. Với $k \ge \max(k_1, \dots, k_N)$, $N$ số hạng đầu có tổng nhỏ hơn $\tfrac{\varepsilon}{2} \sum_{n \le N} 2^{-n} < \varepsilon/2$. Vậy $d(x^{(k)}, x) < \varepsilon$.

*Phần 2.* Cho $(x^{(k)})$ là một dãy trong $X$. Ta tìm một dãy con mà dọc theo nó mỗi tọa độ hội tụ. Vì $X_1$ compact theo dãy, có một tập vô hạn $N_1$ các chỉ số mà dọc theo nó các tọa độ thứ nhất $x^{(k)}_1$ hội tụ. Vì $X_2$ compact theo dãy, có một tập vô hạn $N_2 \subseteq N_1$ mà dọc theo nó các tọa độ thứ hai cũng hội tụ. Tiếp tục như vậy, ta được các tập vô hạn $N_1 \supseteq N_2 \supseteq \cdots$, trong đó dọc theo $N_n$ các tọa độ $1, \dots, n$ hội tụ.

Bây giờ lấy đường chéo. Chọn $k_1 \in N_1$, và $k_{j+1} \in N_{j+1}$ với $k_{j+1} > k_j$. Với $n$ cố định, các chỉ số $k_j$ với $j \ge n$ nằm trong $N_n$ và tăng. Vậy dãy $(x^{(k_j)}_n)_{j \ge n}$ là một dãy con của dãy hội tụ các tọa độ thứ $n$ dọc theo $N_n$, và nó hội tụ. Theo phần 1, $(x^{(k_j)})$ hội tụ trong $X$. Vậy $X$ compact theo dãy, và compact theo @thm:cpt-sequential-equivalence.
:::

Chứng minh của phần 2 là lập luận đường chéo của Cantor trong một cách dùng mới. Trong F1, nó dựng một dãy chữ số khác với mỗi dãy của một danh sách (@thm:cantor-diagonal). Ở đây nó dựng một dãy con phục vụ mọi tọa độ cùng một lúc. Chứng minh hữu hạn chiều của @prop:cpt-rm-sequential chuyển sang một dãy con mới cho mỗi tọa độ và dừng sau $m$ bước. Đường chéo làm tất cả vô hạn bước trong một dãy.

::: example ex:cpt-products (Các tích compact)
1. Tập $\{0, 1\}^{\mathbb{N}}$ các dãy vô hạn gồm các số 0 và 1, với $d(\sigma, \tau) = \sum_n 2^{-n} |\sigma_n - \tau_n|$, là compact. Mỗi thừa số $\{0, 1\}$ là hữu hạn, nên compact. Hai dãy trùng nhau ở $n$ số hạng đầu cách nhau không quá $2^{-n}$. @sec:cpt-cantor-set tìm một bản sao của không gian này bên trong $[0, 1]$.
2. Tập $[0, 1]^{\mathbb{N}}$ gồm mọi dãy có các số hạng trong $[0, 1]$ là compact với mêtric @eq:cpt-product-metric. Nó không nằm trong $\ell^2$, và trong nó các vectơ đơn vị $e^{(n)}$ hội tụ tới $0$, vì mỗi tọa độ cũng vậy.
3. Khối lập phương Hilbert là tích của các khoảng $[0, 1/n]$. Trên nó, mêtric @eq:cpt-product-metric và mêtric $d_2$ của $\ell^2$ có cùng các dãy hội tụ (@exr:cpt-hilbert-diagonal). Điều này cho một chứng minh thứ hai của @prop:cpt-hilbert-cube.
:::

Định lý Tychonoff trong G1 nói rằng một tích bất kỳ của các không gian compact là compact, với một khái niệm tập mở thích hợp trên tích. Với không đếm được thừa số thì không có mêtric, và chứng minh cần tiên đề chọn thay cho đường chéo.

::: check chk:cpt-products
1. Chứng minh rằng các tập đóng $F_n = \{ x \in \ell^2 : d_2(x, 0) \le 1, \ x_1 = \dots = x_n = 0 \}$ lồng nhau và khác rỗng. Giao của chúng là gì?
2. Trong $\ell^2$, cho $G_n = \{ e^{(k)} : k \ge n \}$. Chứng minh rằng các tập $G_n$ đóng, bị chặn, lồng nhau và khác rỗng, và giao của chúng là rỗng. Vì sao điều này không mâu thuẫn với @cor:cpt-nested-compact?
3. Trong $\{0, 1\}^{\mathbb{N}}$, khoảng cách giữa các dãy $0, 0, 0, \dots$ và $1, 1, 1, \dots$ là bao nhiêu? Giữa $\sigma$ và dãy chỉ khác $\sigma$ ở vị trí $n$ là bao nhiêu?
:::
