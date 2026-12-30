---
title: "Lời giải"
source: content/G27-dimension-and-continua/02-paracompact-spaces/solutions.md
source_hash: "2cd2a89b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcpt-opening
1. Không gian $[0, \omega) = \{ 0, 1, 2, \ldots \}$ là rời rạc. Các tập $\{ n \} \subseteq [0, n + 1)$ tạo thành một phủ mịn hơn mở, và lân cận $\{ n \}$ của $n$ chỉ giao một tập trong số đó. Vậy phủ mịn hơn này hữu hạn địa phương.
2. Bước đầu tiên dùng sự kiện $[0, \omega_1)$ compact dãy. G1 chứng minh điều này nhờ sự kiện sau: cận trên đúng của một dãy số thứ tự đếm được là đếm được, nên nó nhỏ hơn $\omega_1$.
3. Có. Cho $\beta$ là số thứ tự nhỏ nhất sao cho $[\beta, \omega_1]$ nằm trong hợp của hữu hạn tập của một phủ mở. Nếu $\beta > 0$, một tập chứa $\beta$ thì chứa một khoảng $(\gamma, \beta]$ với $\gamma < \beta$. Khi đó $[\gamma, \omega_1]$ được phủ bởi hữu hạn tập, thêm một tập cho điểm $\gamma$, trái với cách chọn $\beta$, vì $\gamma < \beta$. Vậy $\beta = 0$, không gian là compact, và một không gian compact là paracompact.
:::

::: answer chk:pcpt-recall
1. Có một phủ như vậy. Lấy $(0, 1)$ và các khoảng rời nhau $(\tfrac12 + \tfrac{1}{n+3}, \tfrac12 + \tfrac{1}{n+2})$ với $n \ge 1$. Mỗi điểm nằm trong nhiều nhất hai tập của phủ, và mỗi lân cận của $\tfrac12$ giao vô hạn tập.
2. Có. Một họ rời rạc là hữu hạn địa phương. Mỗi điểm có một lân cận mở chỉ giao hữu hạn tập của họ, và hữu hạn lân cận như vậy phủ không gian. Mỗi tập khác rỗng của họ giao một trong các lân cận đó, nên họ chỉ có hữu hạn tập.
3. Các khoảng $V_n = (n - \tfrac34, n + \tfrac34)$ phủ $\mathbb{R}$, và $\overline{V_n} = [n - \tfrac34, n + \tfrac34] \subseteq (n - 1, n + 1)$.
:::

::: answer chk:pcpt-michael
1. Lân cận $N_n$ chỉ giao hữu hạn tập của $\mathcal{V}_n$, nhưng nó có thể giao vô hạn tập của $\mathcal{V}_m$ với $m < n$. Các tập $N_m$ kiểm soát các họ với $m \le n$, còn $V$ kiểm soát các họ với $m > n$.
2. Cả bốn điều kiện đều không được thỏa. Điều kiện (3) không được thỏa theo @prop:pcpt-omega-one, vì chứng minh đó loại trừ mọi phủ mịn hơn hữu hạn địa phương, dù mở hay không. Không gian này chính quy, nên bốn điều kiện là tương đương.
3. Chứng minh dùng nó để chỉ ra rằng họ các bao đóng $\overline{C}$ hữu hạn địa phương. Một tập mở giao $\overline{C}$ thì giao $C$, nên một lân cận chỉ giao hữu hạn tập $C$ thì chỉ giao bao đóng của các tập đó.
:::

::: answer chk:pcpt-stars
1. Các tập $(\tfrac{j}{4}, \tfrac{j}{4} + \tfrac12)$ chứa $0$ thỏa $-\tfrac12 < \tfrac{j}{4} < 0$, nên $j = -1$. Vậy $\operatorname{St}(0, \mathcal{V}) = (-\tfrac14, \tfrac14)$.
2. Lấy $\mathcal{U} = \{ \mathbb{N} \setminus \{ 0 \}, \mathbb{N} \setminus \{ 1 \} \}$. Hai tập mở khác rỗng của tôpô đối hữu hạn luôn giao nhau. Vậy với một phủ mịn hơn mở $\mathcal{W}$ và một tập khác rỗng $W \in \mathcal{W}$, sao $\operatorname{St}(W, \mathcal{W})$ là hợp của mọi tập của $\mathcal{W}$, tức là $\mathbb{N}$. Nó không nằm trong tập nào của $\mathcal{U}$.
3. Các tập $F_s$ phủ $X$, nên $x$ nằm trong một $F_s$ nào đó.
:::

::: answer chk:pcpt-examples
1. Ánh xạ $y \mapsto (x, y)$ là một phép đồng phôi từ $Y$ lên $\{ x \} \times Y$, và $Y$ compact.
2. Không. Tập $[0, \omega_1) \times \{ 0 \}$ đóng trong tích và đồng phôi với $[0, \omega_1)$. Một tập con đóng của một không gian paracompact là paracompact (@exr:pcpt-closed-subset), còn $[0, \omega_1)$ thì không (@prop:pcpt-omega-one).
3. Không gian $\mathbb{R}_{\ell}$ paracompact và Hausdorff (@ex:pcpt-sorgenfrey), và $[0, 1]$ compact. Vậy tích là paracompact theo @thm:pcpt-product-compact, và tích của các không gian Hausdorff là Hausdorff.
:::

::: answer chk:pcpt-nerves
1. Các khoảng $(n - 1, n + 1)$ và $(m - 1, m + 1)$ giao nhau khi và chỉ khi $|n - m| \le 1$, và không có ba khoảng nào có điểm chung. Vậy thần kinh có các đỉnh $n \in \mathbb{Z}$ và các cạnh $\{ n, n + 1 \}$. Không gian của nó là một bản sao của $\mathbb{R}$, với các đỉnh tại các số nguyên.
2. Nếu $U_s = \emptyset$ thì tập $\{ s \}$ không phải là một đơn hình, trong khi một phức đơn hình phải chứa mọi tập một điểm.
3. Điểm $\varphi(x)$ là đỉnh $1$ khi $\varphi_1(x) = 1$, tức là với $x \in [\tfrac23, \tfrac43]$. Tập $\varphi^{-1}(\operatorname{St} 1) = \{ \varphi_1 > 0 \}$ là $(\tfrac13, \tfrac53)$, và nó nằm trong $U_1 = (0, 2)$.
:::

::: answer chk:pcpt-cw
1. Cho $(B_n)$ là một cơ sở đếm được và $\mathcal{U}$ là một phủ mở. Với mỗi $n$ sao cho $B_n$ nằm trong một tập của $\mathcal{U}$, chọn một tập như vậy. Một điểm $x$ thuộc một tập $U$ của phủ có một $B_n$ với $x \in B_n \subseteq U$, nên họ đếm được các tập đã chọn phủ $X$.
2. Có. Nó là một không gian mêtric, nên nó paracompact theo @thm:metz-stone. Nó cũng là một đa tạp $2$ chiều.
:::

::: answer chk:pcpt-selection
1. Có. Tập $\{ x : [0, 1] \cap V \neq \emptyset \}$ là $X$ hoặc $\emptyset$. Các phép chọn liên tục là các ánh xạ liên tục $X \to [0, 1]$.
2. Có. Nếu $0 \in V$ thì tập $\{ x : \Phi(x) \cap V \neq \emptyset \}$ là $\mathbb{R}$. Nếu $0 \notin V$ và $V$ giao $[-1, 1]$ thì tập đó là $(0, \infty)$. Trong trường hợp còn lại, tập đó rỗng. Cả ba tập đều mở.
:::

::: answer chk:pcpt-next
1. Một điểm không nguyên nằm trong hai khoảng, còn một số nguyên $m$ chỉ nằm trong $(m - 1, m + 1)$. Vậy cấp bằng $1$.
:::

## Bài tập

::: solution exr:pcpt-closed-subset
Cho $\mathcal{U}$ là một phủ của $F$ bởi các tập mở trong $F$, và viết mỗi tập của phủ thành $U' \cap F$ với $U'$ mở trong $X$. Các tập $U'$ và $X \setminus F$ tạo thành một phủ mở của $X$. Cho $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương của phủ này. Một tập của $\mathcal{V}$ giao $F$ thì không nằm trong $X \setminus F$, nên nó nằm trong một $U'$ nào đó. Các tập $V \cap F$ với $V \in \mathcal{V}$ mở trong $F$, phủ $F$, nằm trong các tập của $\mathcal{U}$ và tạo thành một họ hữu hạn địa phương trong $F$.

Không gian $[0, \omega_1]$ compact (lời giải của @chk:pcpt-opening, câu 3), nên nó paracompact. Tập $[0, \omega_1) = [0, \omega_1] \setminus \{ \omega_1 \}$ mở, và nó không paracompact theo @prop:pcpt-omega-one. Vậy một không gian con mở của một không gian paracompact không nhất thiết paracompact.
:::

::: solution exr:pcpt-discrete-family
Trong một họ rời rạc, mỗi điểm có một lân cận giao nhiều nhất một tập của họ, nên họ này hữu hạn địa phương. Trong một họ hữu hạn địa phương, mỗi điểm có một lân cận chỉ giao hữu hạn tập của họ, nên điểm đó chỉ nằm trong hữu hạn tập. Các khoảng $(\tfrac{1}{n+1}, \tfrac1n)$ đôi một rời nhau, nên mỗi điểm nằm trong nhiều nhất một khoảng. Mỗi lân cận $(-\delta, \delta)$ của $0$ chứa mọi khoảng với $\tfrac1n < \delta$, nên họ này không hữu hạn địa phương tại $0$.
:::

::: solution exr:pcpt-two-sets
Các đơn hình là $\{ U \}$, $\{ V \}$ và $\{ U, V \}$, nên thần kinh là một cạnh. Không gian của nó là tập các cặp $(t_U, t_V)$ với $t_U, t_V \ge 0$ và $t_U + t_V = 1$, và $t \mapsto t_V$ đồng nhất nó với $[0, 1]$. Ánh xạ chính tắc là $x \mapsto (\varphi_U(x), \varphi_V(x)) = (1 - \varphi_V(x), \varphi_V(x))$, và nó trở thành $\varphi_V$.

Nếu $U \cap V = \emptyset$ thì thần kinh có hai đỉnh và không có cạnh. Trên $U$ ta có $\varphi_V = 0$, vì $\operatorname{supp} \varphi_V \subseteq V$, nên $\varphi_U = 1$. Ánh xạ chính tắc đưa $U$ tới đỉnh $U$ và $V$ tới đỉnh $V$, và $|N(\mathcal{U})|$ là một không gian hai điểm.
:::

::: solution exr:pcpt-bary-interval
Trước hết, mỗi tập $I = (c, d) \cap [0, 1]$ với $d - c \le \tfrac14$ nằm trong một tập của $\mathcal{U}$. Nếu $d \le \tfrac12$ thì $I \subseteq [0, \tfrac12)$. Nếu $c \ge \tfrac12$ thì $I \subseteq (\tfrac12, 1]$. Trong trường hợp còn lại, $c < \tfrac12 < d$, nên $c \ge d - \tfrac14 > \tfrac14$ và $d \le c + \tfrac14 < \tfrac34$, và $I \subseteq (\tfrac14, \tfrac34)$.

Phủ mịn hơn trọng tâm: một điểm của $(\tfrac{k}{8}, \tfrac{k+1}{8})$ nằm trong các tập ứng với $j = k$ và $j = k + 1$, nên sao của nó là $(\tfrac{k-1}{8}, \tfrac{k+2}{8}) \cap [0, 1]$. Với $k = 0, 1, 2$, sao này nằm trong $[0, \tfrac12)$; với $k = 3, 4$, nó nằm trong $(\tfrac14, \tfrac34)$; và với $k = 5, 6, 7$, nó nằm trong $(\tfrac12, 1]$. Sao của điểm $\tfrac{k}{8}$ là tập ứng với $j = k$, một tập nhỏ hơn.

Không phải phủ mịn hơn hình sao: các tập giao $V = (\tfrac28, \tfrac48)$ ứng với $j = 2, 3, 4$, nên $\operatorname{St}(V, \mathcal{V}) = (\tfrac18, \tfrac58)$. Tập này không nằm trong tập nào của $\mathcal{U}$.

Một phủ mịn hơn hình sao: cho $\mathcal{W}$ là phủ bởi các tập $(\tfrac{j-1}{16}, \tfrac{j+1}{16}) \cap [0, 1]$ với $j = 0, \ldots, 16$. Sao của tập ứng với $j$ là $(\tfrac{j-2}{16}, \tfrac{j+2}{16}) \cap [0, 1]$, có độ dài nhiều nhất là $\tfrac14$, nên nó nằm trong một tập của $\mathcal{U}$ theo đoạn văn đầu tiên của lời giải này.
:::

::: solution exr:pcpt-sigma-compact
Cho $X = \bigcup_n C_n$ với $C_n$ compact. Mỗi tập compact trong một không gian Hausdorff compact địa phương có một lân cận mở có bao đóng compact. Đặt $K_1 = C_1$, và cho $K_{n+1}$ là bao đóng của một lân cận như vậy của $K_n \cup C_{n+1}$. Khi đó $K_n \subseteq \operatorname{int} K_{n+1}$ và $\bigcup K_n = X$. Đặt $K_0 = K_{-1} = \emptyset$.

Cho $\mathcal{U}$ là một phủ mở. Với $n \ge 1$, tập compact $K_n \setminus \operatorname{int} K_{n-1}$ nằm trong tập mở $O_n = \operatorname{int} K_{n+1} \setminus K_{n-2}$. Phủ nó bởi hữu hạn tập $U \cap O_n$ với $U \in \mathcal{U}$. Tất cả các tập này gộp lại tạo thành một phủ mịn hơn mở $\mathcal{V}$. Nó phủ $X$: nếu $n$ là chỉ số nhỏ nhất với $x \in K_n$ thì $x \in K_n \setminus \operatorname{int} K_{n-1}$. Mỗi tập của tầng $n$ có bao đóng nằm trong tập compact $K_{n+1}$. Một điểm $x$ nằm trong một $\operatorname{int} K_m$ nào đó, và một tập của tầng $n \ge m + 2$ không giao $K_{n-2} \supseteq K_m$. Vậy $\operatorname{int} K_m$ chỉ giao hữu hạn tập của các tầng $n \le m + 1$, và $\mathcal{V}$ hữu hạn địa phương. Trong Mathlib, kết quả này được suy ra tự động bởi `paracompact_of_locallyCompact_sigmaCompact`.
:::

::: solution exr:pcpt-sorgenfrey-disjoint
Cho $\mathcal{U}$ là một phủ mở của $\mathbb{R}_{\ell}$. Các khoảng $[a, b)$ nằm trong một tập của $\mathcal{U}$ tạo thành một phủ mở. Vì $\mathbb{R}_{\ell}$ là Lindelöf, đếm được khoảng trong số đó, $C_1, C_2, \ldots$, phủ nó. Đặt $D_n = C_n \setminus (C_1 \cup \dots \cup C_{n-1})$. Mỗi $C_i$ đóng, vì phần bù $(-\infty, a) \cup [b, \infty)$ của nó mở, nên $D_n$ mở. Các tập $D_n$ đôi một rời nhau, $D_n \subseteq C_n$, và một điểm $x$ nằm trong $D_n$ với $n$ nhỏ nhất sao cho $x \in C_n$. Một điểm $x \in D_n$ có lân cận $D_n$, và lân cận này không giao tập nào khác của họ. Vậy phủ mịn hơn này hữu hạn địa phương, và $\mathbb{R}_{\ell}$ paracompact.
:::

::: solution exr:pcpt-star-of-star
Chọn $V_0 \in \mathcal{V}$ với $\operatorname{St}(W, \mathcal{W}) \subseteq V_0$. Cho $W''$ là một tập của $\mathcal{W}$ giao $\operatorname{St}(W, \mathcal{W})$. Khi đó $W''$ giao một tập $W' \in \mathcal{W}$ nào đó, và $W'$ giao $W$, nên $W' \ne \emptyset$ và $W' \subseteq V_0$. Chọn $V' \in \mathcal{V}$ với $\operatorname{St}(W', \mathcal{W}) \subseteq V'$. Khi đó $W'' \subseteq V'$, và $V'$ giao $V_0$ theo tập khác rỗng $W'$. Vậy $W'' \subseteq \operatorname{St}(V_0, \mathcal{V})$, và tập này nằm trong một tập của $\mathcal{U}$.
:::

::: solution exr:pcpt-star-finite
Một đơn hình chứa đỉnh $s$ là một tập các chỉ số $t$ với $U_t \cap U_s \ne \emptyset$. Trong một phủ hữu hạn sao, chỉ có hữu hạn chỉ số $t$ như vậy, nên chỉ có hữu hạn đơn hình như vậy.

Trong không gian rời rạc $\mathbb{N}$, lân cận $\{ n \}$ của $n$ chỉ giao các tập $\mathbb{N}$ và $\{ n \}$ của phủ. Vậy phủ này hữu hạn địa phương. Tập $\mathbb{N}$ giao mỗi $\{ n \}$, nên $\{ \mathbb{N}, \{ n \} \}$ là một cạnh với mỗi $n$, và đỉnh $\mathbb{N}$ nằm trong vô hạn cạnh.
:::

::: solution exr:pcpt-two-partitions
Các tập $U_s \times [0, 1]$ tạo thành một phủ mở của $X \times [0, 1]$ bởi các tập khác rỗng, có cùng thần kinh $N(\mathcal{U})$. Đặt $\chi_s(x, \lambda) = (1 - \lambda) \varphi_s(x) + \lambda \psi_s(x)$. Các hàm này liên tục, có giá trị trong $[0, 1]$, và tổng của chúng bằng $1$. Giá của $\chi_s$ nằm trong $(\operatorname{supp} \varphi_s \cup \operatorname{supp} \psi_s) \times [0, 1] \subseteq U_s \times [0, 1]$. Các tập này tạo thành một họ hữu hạn địa phương: một lân cận $N$ của $x$ chỉ giao hữu hạn giá của mỗi họ thì cho lân cận $N \times [0, 1]$. Vậy $(\chi_s)$ là một phân hoạch đơn vị phụ thuộc phủ đó, ánh xạ chính tắc của nó là $H$, và @thm:pcpt-nerve-map chỉ ra rằng $H$ liên tục vào $|N(\mathcal{U})|_w$. Nó là một đồng luân từ $\varphi$ đến $\psi$.
:::

::: solution exr:pcpt-sigma-compact-regular
Cho $X = \bigcup_n K_n$ với $K_n$ compact, và cho $\mathcal{U}$ là một phủ mở. Mỗi $K_n$ được phủ bởi hữu hạn tập của phủ, và hợp của đếm được họ hữu hạn này là một phủ con đếm được. Vậy $X$ là Lindelöf, và theo @thm:pcpt-michael, một không gian Lindelöf chính quy là paracompact, như Mục 2.5 đã ghi chú. Tập các số hữu tỉ $\mathbb{Q}$ là hợp của đếm được điểm và là một không gian mêtric, nên nó chính quy. Không có lân cận nào của $0$ có bao đóng compact, vì $[-\delta, \delta] \cap \mathbb{Q}$ chứa một dãy dần tới một số vô tỉ.
:::

::: solution exr:pcpt-selection-line
1. Với $V = (c, \infty)$, tập $\{ x : \Phi(x) \cap V \ne \emptyset \}$ là $\{ b > c \}$, một tập mở vì $b$ nửa liên tục dưới. Với $V = (-\infty, d)$, tập đó là $\{ a < d \}$, một tập mở vì $a$ nửa liên tục trên. Với $V = (c, d)$, tập đó là giao của hai tập trên, và một tập mở $V$ bất kỳ là hợp của các khoảng.
2. Với mỗi $x$, chọn $y_x \in [a(x), b(x)]$ và đặt $W_x = \{ z : a(z) < y_x + \varepsilon, \ b(z) > y_x - \varepsilon \}$, một tập mở chứa $x$. Lấy một phân hoạch đơn vị $(\varphi_x)$ phụ thuộc $(W_x)$ (@thm:metz-partition), và đặt $f = \sum_x \varphi_x y_x$. Tổng này hữu hạn địa phương, nên $f$ liên tục. Tại $z$, giá trị $f(z)$ là một tổ hợp lồi của các $y_x$ với $z \in W_x$, và mỗi $y_x$ như vậy nằm trong $(a(z) - \varepsilon, b(z) + \varepsilon)$. Vậy $f(z)$ cũng nằm trong khoảng đó.
3. Cho $f_1$ là hàm có được từ bước 2 với $\varepsilon = \tfrac12$. Với $f_n$ thỏa $a - 2^{-n} < f_n < b + 2^{-n}$, đặt $a_n = \max(a, f_n - 2^{-n})$ và $b_n = \min(b, f_n + 2^{-n})$. Khi đó $a_n$ nửa liên tục trên, $b_n$ nửa liên tục dưới, và $a_n \le b_n$ nhờ các cận của $f_n$. Bước 2 với $\varepsilon = 2^{-n-1}$ cho $f_{n+1}$ với $a_n - 2^{-n-1} < f_{n+1} < b_n + 2^{-n-1}$. Vậy $a - 2^{-n-1} < f_{n+1} < b + 2^{-n-1}$ và $|f_{n+1} - f_n| < 2^{-n} + 2^{-n-1}$. Dãy này hội tụ đều tới một hàm liên tục $f$ với $a \le f \le b$.
:::

::: solution exr:pcpt-torus-nerve
`Nerve(TorusSquares(4, 2))` trả về $16$ đỉnh, $64$ cạnh, $64$ tam giác và $16$ tứ diện, và `Homology` trả về $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$, $0$. Phép thử `TestTorusSquares` kiểm tra cả hai kết quả.

Tính bằng tay: trên mỗi trục, các cung $(i, i + 2)$ của $\mathbb{R} / 4 \mathbb{Z}$ chỉ giao nhau khi $i, i + 1$ liền nhau, và giao của chúng là cung $(i + 1, i + 2)$; không có ba cung nào giao nhau. Vậy một tập các hình vuông là một đơn hình khi và chỉ khi nó nằm trong một khối $\{ i, i + 1 \} \times \{ j, j + 1 \}$. Có $16$ khối, mỗi khối có $4$ hình vuông. Các cạnh là $16$ cặp ngang, $16$ cặp dọc và $2 \cdot 16$ cặp chéo. Một tập ba hình vuông của một khối xác định khối đó, nên có $4 \cdot 16$ tam giác và $16$ tứ diện. Đặc trưng Euler là $16 - 64 + 64 - 16 = 0$, giống như của mặt xuyến.

Mỗi giao khác rỗng là một hình chữ nhật mở, và nó co rút được. Vậy định lý thần kinh [@hatcher2002, Corollary 4G.3] nói rằng không gian của thần kinh tương đương đồng luân với mặt xuyến, và đồng điều khớp với đồng điều của mặt xuyến. Phủ bởi $9$ hình vuông của `TorusSquares(3, 2)` cho $9$, $36$, $36$, $9$ đơn hình và cùng đồng điều đó.
:::

::: solution exr:pcpt-collectionwise
Cho $X$ paracompact và Hausdorff. Theo @thm:metz-paracompact-normal, không gian $X$ chuẩn tắc, nên nó là $T_1$ và chính quy. Cho $(F_s)$ là một họ rời rạc gồm các tập đóng. Mỗi $x$ có một lân cận mở $O_x$ giao nhiều nhất một $F_s$, và nhờ tính chính quy, có một tập mở $W_x \ni x$ với $\overline{W_x} \subseteq O_x$. Cho $\mathcal{V}$ là một phủ mịn hơn mở hữu hạn địa phương của $\{ W_x \}$. Mỗi $\overline{V}$ với $V \in \mathcal{V}$ giao nhiều nhất một $F_s$. Đặt
$$ U_s = X \setminus \bigcup \{ \overline{V} : V \in \mathcal{V}, \ \overline{V} \cap F_s = \emptyset \} . $$
Các bao đóng tạo thành một họ hữu hạn địa phương các tập đóng, nên hợp trên đóng theo @lem:metz-closure-union, và $U_s$ mở. Một điểm của $F_s$ không nằm trong $\overline{V}$ nào không giao $F_s$, nên $F_s \subseteq U_s$. Cho $s \ne t$ và $x \in X$, và chọn $V \in \mathcal{V}$ với $x \in V$. Tập $\overline{V}$ không giao $F_s$ hoặc không giao $F_t$, chẳng hạn $F_t$. Khi đó $x \notin U_t$. Vậy $U_s \cap U_t = \emptyset$.
:::

::: solution exr:pcpt-long-line
Sự kiện ban đầu. Cho $p_1 < p_2 < \cdots$ trong $L$, với $p_n = (\alpha_n, s_n)$. Nếu các $\alpha_n$ là hằng kể từ một $n$ nào đó, bằng $\alpha$, thì các $s_n$ tăng tới một số $s \le 1$, và cận trên đúng là $(\alpha, s)$ nếu $s < 1$ và là $(\alpha + 1, 0)$ nếu $s = 1$. Trong trường hợp còn lại, $\lambda = \sup \alpha_n$ là một số thứ tự giới hạn đếm được, và cận trên đúng là $(\lambda, 0)$. Trong mỗi trường hợp, mỗi khoảng $(c, p]$ nằm dưới cận trên đúng $p$ chứa mọi $p_n$ kể từ một $n$ nào đó, nên $p_n \to p$.

1. Trước hết, với mỗi $\varepsilon > 0$, có $q$ sao cho $|f(p) - f(p')| \le \varepsilon$ với mọi $p, p' \ge q$. Nếu không, chọn $p_1 < p'_1 < p_2 < p'_2 < \cdots$ với $|f(p_k) - f(p'_k)| > \varepsilon$, mỗi cặp nằm trên cặp trước nó. Dãy này có một cận trên đúng $s$, và $p_k \to s$, $p'_k \to s$. Khi đó $f(p_k) - f(p'_k) \to 0$, một mâu thuẫn. Lấy các $q_n$ như vậy với $\varepsilon = \tfrac1n$, và cho $q$ là cận trên đúng của $q_1, \max(q_1, q_2), \ldots$. Khi đó $|f(p) - f(p')| \le \tfrac1n$ với mọi $n$ và mọi $p, p' \ge q$, nên $f$ là hằng trên tập đó.
2. Với $b \in L$, áp dụng phần 1 cho $p \mapsto d(g(p), g(b))$, ta được $s_b$ và $c_b$ sao cho $d(g(p), g(b)) = c_b$ với mọi $p \ge s_b$. Chọn $a_1$, và chọn $a_{n+1} > \max(a_n, s_{a_n})$. Cho $a$ là cận trên đúng của các $a_n$. Với $p \ge a$ và mỗi $n$, ta có $p > s_{a_n}$, nên $d(g(p), g(a_n)) = c_{a_n} = d(g(a), g(a_n))$. Vì $a_n \to a$, vế phải dần tới $0$, nên $d(g(p), g(a)) = 0$. Vậy $g$ là hằng trên $\{ p : p \ge a \}$, và nó không đơn ánh.

Chương 3 chứng minh phần 1 cho $[0, \omega_1)$ theo một cách khác.
:::

::: solution exr:pcpt-dowker
Không gian $X$ đồng phôi với tập đóng $X \times \{ 0 \}$, và một không gian con đóng của một không gian chuẩn tắc là chuẩn tắc.

Cho $F_1 \supseteq F_2 \supseteq \cdots$ là các tập đóng có giao rỗng. Các tập $W_i = (X \setminus F_i) \times [0, \tfrac1i)$ mở trong $X \times [0, 1]$. Cho $A$ là phần bù của hợp của chúng và $B = X \times \{ 0 \}$. Một điểm $(x, 0)$ chỉ nằm trong $A$ nếu $x \in F_i$ với mọi $i$, nên $A \cap B = \emptyset$. Nhờ tính chuẩn tắc, chọn các tập mở rời nhau $U \supseteq A$ và $V \supseteq B$, và đặt $G_i = \{ x : (x, \tfrac1i) \in U \}$, một tập mở. Nếu $x \in F_i$ thì $x \in F_j$ với $j \le i$, và $\tfrac1i \ge \tfrac1j$ với $j \ge i$, nên $(x, \tfrac1i)$ không nằm trong $W_j$ nào. Vậy $(x, \tfrac1i) \in A \subseteq U$, và $F_i \subseteq G_i$. Với $x \in X$, tập mở $V$ chứa $(x, 0)$, nên nó chứa $N \times [0, \delta)$ với một lân cận $N$ của $x$ và một $\delta > 0$ nào đó. Với $\tfrac1j < \delta$, tập $N$ không giao $G_j$, nên $x \notin \overline{G_j}$. Do đó $\bigcap \overline{G_j} = \emptyset$. Thay $G_n$ bởi $G_1 \cap \dots \cap G_n$ để dãy giảm.

Bây giờ cho $V_1, V_2, \ldots$ là một phủ mở. Các tập đóng $F_n = X \setminus (V_1 \cup \dots \cup V_n)$ giảm và có giao rỗng. Lấy $G_n$ như trên, đặt $F_0 = G_0 = X$, và cho $W_n = V_n \cap G_{n-1}$. Nếu $n$ là chỉ số nhỏ nhất với $x \in V_n$ thì $x \in F_{n-1} \subseteq G_{n-1}$, nên $x \in W_n$. Một điểm $x$ nằm ngoài một $\overline{G_m}$ nào đó, và tập mở $X \setminus \overline{G_m}$ không giao $W_n$ với mọi $n > m$. Vậy $(W_n)$ là một phủ mịn hơn mở hữu hạn địa phương. Dowker cũng chứng minh chiều ngược lại [@dowker1951, Theorem 4].
:::

::: solution exr:pcpt-closed-lean
Bổ đề `IsClosed.isClosedEmbedding_subtypeVal` nói rằng phép bao hàm của một tập đóng là một phép nhúng đóng, và `Topology.IsClosedEmbedding.paracompactSpace` chuyển tính paracompact ngược lại dọc theo một phép nhúng đóng. Chúng tôi chưa chạy chứng minh này.

```lean
import Mathlib

example {X : Type*} [TopologicalSpace X] [ParacompactSpace X] (s : Set X)
    (hs : IsClosed s) : ParacompactSpace s :=
  hs.isClosedEmbedding_subtypeVal.paracompactSpace
```
:::
