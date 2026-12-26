---
title: "Phức đơn hình và phức Delta"
source: content/G5-algebraic-topology/06-singular-homology/03-shom-simplicial.md
source_hash: "c914e09f"
translator: agent
reviewed_by: ""
---

Để tính đồng điều, ta cắt một không gian thành các đơn hình: điểm, đoạn thẳng, tam giác, tứ diện và các tương tự của chúng ở chiều cao hơn. Các đỉnh của mỗi đơn hình được sắp thứ tự, và thứ tự đó cho các dấu của biên. Mục này dựng phức xích của một cách cắt như vậy và tính đồng điều của mặt xuyến, mặt phẳng xạ ảnh và chai Klein.

## Các đơn hình

::: definition def:shom-standard-simplex (Đơn hình chuẩn)
**Đơn hình chuẩn** $n$ chiều là tập
$$ \Delta^n = \{ (t_0, \ldots, t_n) \in \mathbb{R}^{n+1} : t_i \ge 0 \text{ for all } i, \ t_0 + \cdots + t_n = 1 \} . $$
Các đỉnh của nó là các vectơ đơn vị $e_0, \ldots, e_n$. Với $0 \le i \le n$, ánh xạ mặt $\delta_i \colon \Delta^{n-1} \to \Delta^n$ đặt một số $0$ vào vị trí $i$:
$$ \delta_i (t_0, \ldots, t_{n-1}) = (t_0, \ldots, t_{i-1}, 0, t_i, \ldots, t_{n-1}) . $$
:::

::: lean def:shom-standard-simplex
:::

Như vậy $\Delta^0$ là một điểm, $\Delta^1$ là một đoạn thẳng, $\Delta^2$ là một tam giác và $\Delta^3$ là một tứ diện (@fig:shom-simplices). Đơn hình $\Delta^n$ lồi và compact. Ánh xạ mặt $\delta_i$ là ánh xạ afin gửi các đỉnh $e_0, \ldots, e_{n-1}$ của $\Delta^{n-1}$ tới các đỉnh của $\Delta^n$ khác $e_i$, giữ nguyên thứ tự của chúng. Ảnh của nó là mặt đối diện với $e_i$.

::: figure fig:shom-simplices {fig=g5-shom-simplices width=0.95}
Các đơn hình $\Delta^0$, $\Delta^1$, $\Delta^2$ và $\Delta^3$ với các đỉnh được sắp thứ tự. Mỗi cạnh có một mũi tên từ đỉnh thấp hơn tới đỉnh cao hơn. Mặt của $\Delta^3$ đối diện với $e_0$ được tô bóng.
:::

Các ánh xạ mặt thỏa mãn một đồng nhất thức. Với $i < j$, hợp thành $\delta_j \circ \delta_i \colon \Delta^{n-2} \to \Delta^n$ đặt các số không vào các vị trí $i$ và $j$. Hợp thành $\delta_i \circ \delta_{j-1}$ trước hết đặt một số không vào vị trí $j - 1$, rồi đặt một số không vào vị trí $i \le j - 1$, việc này đẩy số không thứ nhất sang vị trí $j$. Vậy
$$ \delta_j \circ \delta_i = \delta_i \circ \delta_{j-1} \qquad \text{for } i < j . $$ {#eq:shom-face-identity}

Tổng quát hơn, cho $v_0, \ldots, v_n$ là các điểm của $\mathbb{R}^m$. Ta viết $[v_0, \ldots, v_n] \colon \Delta^n \to \mathbb{R}^m$ cho ánh xạ afin $(t_0, \ldots, t_n) \mapsto t_0 v_0 + \cdots + t_n v_n$. Khi đó $[v_0, \ldots, v_n] \circ \delta_i = [v_0, \ldots, \hat{v}_i, \ldots, v_n]$, trong đó dấu mũ có nghĩa là bỏ $v_i$ đi.

## Phức đơn hình

::: definition def:shom-simplicial-complex (Phức đơn hình)
Một **phức đơn hình** $\mathcal{K}$ trên một tập $V$ là một tập các tập con hữu hạn khác rỗng của $V$, gọi là các đơn hình. Mỗi tập một điểm $\{ v \}$ phải là một đơn hình, và mỗi tập con khác rỗng của một đơn hình phải là một đơn hình. Một đơn hình có $n + 1$ phần tử có số chiều $n$. Phức được gọi là có thứ tự nếu $V$ có một thứ tự toàn phần.
:::

::: lean def:shom-simplicial-complex
:::

Với một tập hữu hạn $V = \{ 0, 1, \ldots, m \}$, không gian của $\mathcal{K}$ là hợp $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$ của các bao lồi của các tập $\{ e_v : v \in s \}$ với $s \in \mathcal{K}$. Chẳng hạn, các tập con khác rỗng của $\{ 0, 1, 2, 3 \}$ có nhiều nhất ba phần tử tạo thành một phức đơn hình, và không gian của nó là biên của tứ diện $\Delta^3$, một mặt cầu. $14$ tam giác $\{ i, i+1, i+3 \}$ và $\{ i, i+2, i+3 \}$ theo modulo $7$ của @fig:cw-triangulation, cùng với mọi tập con khác rỗng của chúng, tạo thành một phức đơn hình có không gian là mặt xuyến. Một phức đơn hình có không gian đồng phôi với $X$ là một phép tam giác phân của $X$.

Một phức đơn hình là cứng nhắc. Hai cạnh phân biệt có các cặp đầu mút phân biệt, nên một phức có $V$ đỉnh có nhiều nhất $V(V-1)/2$ cạnh. Trong một phép tam giác phân của mặt xuyến, mỗi cạnh nằm trong hai tam giác, nên $2E = 3F$. Cùng với $V - E + F = 0$ (@prop:shom-euler), điều này cho $E = 3V$, và khi đó $3V \le V(V-1)/2$ cho $V \ge 7$. Khái niệm tiếp theo cho phép dán một đơn hình vào chính nó, và nó cho mặt xuyến với một đỉnh.

## Phức Delta

::: definition def:shom-delta-complex (Phức Delta)
Một **phức Delta** $X$ là một họ các tập $X_0, X_1, X_2, \ldots$ cùng với các ánh xạ $d_i \colon X_n \to X_{n-1}$ với $n \ge 1$ và $0 \le i \le n$, gọi là các ánh xạ mặt, sao cho
$$ d_i \circ d_j = d_{j-1} \circ d_i \qquad \text{for } i < j . $$ {#eq:shom-delta-identity}
Các phần tử của $X_n$ là các đơn hình $n$ chiều. Không gian $|X|$ của $X$ là thương của hợp rời của các không gian $X_n \times \Delta^n$, với $X_n$ rời rạc, theo quan hệ $(d_i x, t) \sim (x, \delta_i t)$ với mọi $x \in X_n$ và $t \in \Delta^{n-1}$. Ánh xạ $\sigma_x \colon \Delta^n \to |X|$, $t \mapsto [x, t]$, là ánh xạ đặc trưng của $x$.
:::

::: lean def:shom-delta-complex
:::

Một cấu trúc phức Delta trên một không gian $Y$ là một phức Delta $X$ cùng với một phép đồng phôi $|X| \cong Y$. Phức là hữu hạn nếu mọi $X_n$ đều hữu hạn và $X_n$ rỗng khi $n$ lớn. Quan hệ trên dán mặt thứ $i$ của mỗi đơn hình $n$ chiều $x$ vào đơn hình $d_i x$. Đồng nhất thức @eq:shom-delta-identity khớp với @eq:shom-face-identity, nên các phép dán ăn khớp trên các mặt của các mặt: $\sigma_x \circ \delta_j \circ \delta_i = \sigma_x \circ \delta_i \circ \delta_{j-1}$ là ánh xạ đặc trưng của $d_i d_j x = d_{j-1} d_i x$.

Không gian $|X|$ là một phức CW với một ô $n$ chiều cho mỗi $x \in X_n$. Khung $n$ chiều của nó nhận được từ khung $(n-1)$ chiều bằng cách dán một bản sao của $\Delta^n$ cho mỗi $x \in X_n$, dọc theo hạn chế của $\sigma_x$ trên biên của $\Delta^n$. Đơn hình $\Delta^n$ đồng phôi với đĩa $D^n$, với biên của nó nằm trên mặt cầu, nên đây là một phép dán ô như trong @def:cw-complex. Ô mở là ảnh của đơn hình mở, tức là các điểm có mọi $t_i > 0$.

Một phức đơn hình có thứ tự $\mathcal{K}$ là một phức Delta. Cho $X_n$ là tập các đơn hình $n$ chiều của nó. Viết mỗi đơn hình dưới dạng $[v_0, \ldots, v_n]$ với $v_0 < \cdots < v_n$, và cho $d_i$ bỏ $v_i$ đi. Với $i < j$, cả hai vế của @eq:shom-delta-identity đều bỏ $v_i$ và $v_j$. Không gian $|X|$ đồng phôi với $|\mathcal{K}|$ qua ánh xạ $[x, t] \mapsto [v_0, \ldots, v_n](t)$, trong đó $v_k$ được hiểu là $e_{v_k}$.

Đường tròn có một cấu trúc phức Delta với một đỉnh $v$ và một cạnh $e$, với $d_0 e = d_1 e = v$. Không gian của nó là $\Delta^1$ với hai đầu được dán lại, tức là $S^1$. Một phức đơn hình cần ba đỉnh cho đường tròn.

## Đồng điều đơn hình

Cho $X$ là một phức Delta. Nhóm $C^\Delta_n(X)$ các xích đơn hình $n$ chiều là nhóm abel tự do với cơ sở $X_n$. Các phần tử của nó là các tổng hữu hạn $\sum_x m_x x$ với các số nguyên $m_x$. Biên của một đơn hình $n$ chiều là tổng đan dấu của các mặt của nó,
$$ \partial x = \sum_{i=0}^{n} (-1)^i \, d_i x , $$ {#eq:shom-boundary}
và $\partial$ được mở rộng lên các xích theo tính tuyến tính. Với một cạnh $e$, ta được $\partial e = d_0 e - d_1 e$, điểm cuối trừ điểm đầu của nó. Với một tam giác $[v_0, v_1, v_2]$, ta được $[v_1, v_2] - [v_0, v_2] + [v_0, v_1]$. Cạnh $[v_0, v_2]$ chạy ngược chiều đi quanh tam giác, nên nó mang dấu $-1$ (@fig:shom-boundary).

::: figure fig:shom-boundary {fig=g5-shom-boundary width=0.75}
Biên của đơn hình $2$ chiều $[v_0, v_1, v_2]$. Bên trái là tam giác với các mũi tên của nó. Bên phải là biên $[v_1, v_2] - [v_0, v_2] + [v_0, v_1]$ của nó: cạnh $[v_0, v_2]$ mang dấu $-1$, và với dấu này ba cạnh chạy một vòng quanh tam giác. Biên của xích $1$ chiều này là $(v_2 - v_1) - (v_2 - v_0) + (v_1 - v_0) = 0$.
:::

::: proposition prop:shom-dd (Lấy biên hai lần cho không)
Cho $X$ là một họ các tập $X_n$ cùng với các ánh xạ $d_i \colon X_n \to X_{n-1}$ thỏa mãn @eq:shom-delta-identity, và cho $\partial$ được xác định bởi @eq:shom-boundary trên các nhóm abel tự do với các cơ sở $X_n$. Khi đó $\partial \circ \partial = 0$.
:::

::: proof
Với $x \in X_n$,
$$ \partial \partial x = \sum_{j=0}^{n} \sum_{i=0}^{n-1} (-1)^{i+j} \, d_i d_j x . $$
Tách tổng thành các số hạng với $i < j$ và các số hạng với $i \ge j$. Với $i < j$, @eq:shom-delta-identity cho $d_i d_j x = d_{j-1} d_i x$, đó là số hạng với cặp chỉ số $(i', j') = (j - 1, i)$. Cặp này có $i' \ge j'$, và dấu $(-1)^{i + j - 1}$ của nó ngược với $(-1)^{i+j}$. Ánh xạ $(i, j) \mapsto (j - 1, i)$ là một song ánh từ các cặp có $i < j$ lên các cặp có $i' \ge j'$, với ánh xạ ngược $(i', j') \mapsto (j', i' + 1)$. Vậy các số hạng triệt tiêu theo từng cặp, và $\partial \partial x = 0$.
:::

::: lean prop:shom-dd
:::

Như vậy các nhóm $C^\Delta_n(X)$ cùng với biên @eq:shom-boundary tạo thành một phức xích theo nghĩa của @def:shom-chain-complex.

::: definition def:shom-simplicial-homology (Đồng điều đơn hình)
**Đồng điều đơn hình** của một phức Delta $X$ là đồng điều của phức xích của nó: $H^\Delta_n(X) = H_n(C^\Delta(X))$.
:::

::: lean def:shom-simplicial-homology
:::

Nếu $X$ hữu hạn thì $C^\Delta_n(X) \cong \mathbb{Z}^{c_n}$, với $c_n$ là số đơn hình $n$ chiều, và @thm:shom-snf-homology tính được $H^\Delta_n(X)$. Thoạt nhìn, các nhóm này phụ thuộc vào phức Delta, không chỉ vào không gian của nó. Mục 6.7 phát biểu rằng chúng chỉ phụ thuộc vào không gian.

::: example ex:shom-tetrahedron (Biên của một tứ diện)
Cho $X$ là phức đơn hình có thứ tự gồm các tập con thực sự khác rỗng của $\{ 0, 1, 2, 3 \}$. Nó có $4$ đỉnh, $6$ cạnh và $4$ tam giác, và không gian của nó là mặt cầu $S^2$. Mỗi cặp đỉnh được nối bởi một cạnh, nên mỗi đỉnh $j$ đồng điều với đỉnh $0$, và $H^\Delta_0(X) \cong \mathbb{Z}$.

Cho $z$ là một chu trình $1$ chiều. Với $1 \le i < j \le 3$, tam giác $[0, i, j]$ có biên $[i, j] - [0, j] + [0, i]$. Vậy ta có thể trừ khỏi $z$ các bội của các biên này cho tới khi không còn cạnh $[i, j]$ nào với $1 \le i < j$. Phần còn lại là một chu trình $\sum_i m_i [0, i]$, với biên $\sum_i m_i \, i - (\sum_i m_i) \, 0$. Biên này bằng $0$ chỉ khi mọi $m_i = 0$. Vậy mỗi chu trình là một biên, và $H^\Delta_1(X) = 0$.

Một chu trình $2$ chiều $\sum m_s s$ có hệ số $0$ tại mỗi cạnh trong biên của nó. Mỗi cạnh nằm trong đúng hai tam giác, nên điều này xác định hệ số của mỗi tam giác theo hệ số của tam giác kề nó, và cả bốn hệ số được xác định bởi một hệ số. Xích
$$ [1, 2, 3] - [0, 2, 3] + [0, 1, 3] - [0, 1, 2] = \partial [0, 1, 2, 3] $$
là một chu trình, và nó sinh ra các chu trình. Không có đơn hình $3$ chiều nào, nên $H^\Delta_2(X) \cong \mathbb{Z}$.
:::

## Ba mặt

Mỗi mặt dưới đây là một hình vuông được một đường chéo cắt thành hai tam giác, với các cạnh được dán lại. Các góc của hình vuông là $(0, 0)$, $(1, 0)$, $(1, 1)$ và $(0, 1)$. Đường chéo $c$ chạy từ $(0, 0)$ tới $(1, 1)$. Tam giác dưới $\sigma$ và tam giác trên $\tau$ có các đỉnh được sắp theo một thứ tự khớp với mọi mũi tên. Vậy mỗi mặt là không gian của một phức Delta với hai đơn hình $2$ chiều và ba đơn hình $1$ chiều $a$, $b$, $c$. Trong mỗi trường hợp, họ gồm hai từ của hai tam giác là một họ các từ theo nghĩa của @def:cw-polygon-word, nên @prop:cw-word-surface cho thấy không gian là một mặt đóng.

::: proposition prop:shom-torus (Đồng điều của mặt xuyến) {lean="none: chứng minh cần đồng điều qua dạng chuẩn Smith, mà thư viện này chưa phát biểu"}
Mặt xuyến có $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z}^2$, $H^\Delta_2 \cong \mathbb{Z}$, và $H^\Delta_n = 0$ khi $n \ge 3$, với phức Delta của @fig:shom-torus-delta.
:::

::: figure fig:shom-torus-delta {fig=g5-shom-torus-delta width=0.45}
Mặt xuyến dưới dạng một phức Delta. Các cạnh $a$ và $b$ được dán với các mũi tên khớp nhau, nên cả bốn góc là một đỉnh $v$. Đường chéo $c$ cắt hình vuông thành tam giác dưới $\sigma$ và tam giác trên $\tau$. Các số nhỏ cho thứ tự các đỉnh của mỗi tam giác.
:::

::: proof
Cạnh $a$ chạy dọc theo cạnh đáy và cạnh trên từ trái sang phải. Cạnh $b$ chạy dọc theo cạnh trái và cạnh phải đi lên. Cả bốn góc được dán thành một đỉnh $v$, nên $\partial a = \partial b = \partial c = v - v = 0$. Tam giác dưới là $\sigma = [(0, 0), (1, 0), (1, 1)]$, với các mặt $d_0 \sigma = b$, $d_1 \sigma = c$ và $d_2 \sigma = a$. Tam giác trên là $\tau = [(0, 0), (0, 1), (1, 1)]$, với $d_0 \tau = a$, $d_1 \tau = c$ và $d_2 \tau = b$. Vậy
$$ \partial \sigma = a + b - c , \qquad \partial \tau = a + b - c . $$
Vì $\partial_1 = 0$ nên ta được $H^\Delta_0 = \mathbb{Z} v$. Các chu trình bậc $1$ là toàn bộ $\mathbb{Z}^3$, và các biên là các bội của $a + b - c$. Các vectơ $a$, $b$, $a + b - c$ tạo thành một cơ sở của $\mathbb{Z}^3$, nên $H^\Delta_1 \cong \mathbb{Z}^2$, với các lớp của $a$ và $b$ làm cơ sở. Một xích $2$ chiều $m \sigma + n \tau$ có biên $(m + n)(a + b - c)$, biên này bằng $0$ đúng khi $n = -m$. Vậy $H^\Delta_2 = \mathbb{Z} (\sigma - \tau) \cong \mathbb{Z}$.
:::

::: proposition prop:shom-rp2 (Đồng điều của mặt phẳng xạ ảnh) {lean="none: chứng minh cần đồng điều qua dạng chuẩn Smith, mà thư viện này chưa phát biểu"}
Mặt phẳng xạ ảnh có $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z}/2$ và $H^\Delta_n = 0$ khi $n \ge 2$, với phức Delta của @fig:shom-rp2-delta.
:::

::: figure fig:shom-rp2-delta {fig=g5-shom-rp2-delta width=0.45}
Mặt phẳng xạ ảnh dưới dạng một phức Delta. Các cạnh đối diện của hình vuông được dán bởi phép đối xứng qua tâm của nó, nên các góc tạo thành hai đỉnh: $v$ tại $(0, 0)$ và $(1, 1)$, và $w$ tại $(1, 0)$ và $(0, 1)$. Mỗi cạnh $a$ và $b$ chạy từ $v$ tới $w$, và đường chéo $c$ chạy từ $v$ tới $v$.
:::

::: proof
Hình vuông với mỗi điểm biên $p$ được dán vào điểm $(1, 1) - p$ là đĩa với các điểm biên xuyên tâm đối được dán lại, tức là $\mathbb{R}P^2$. Cạnh $a$ chạy từ $(0, 0)$ tới $(1, 0)$ và từ $(1, 1)$ tới $(0, 1)$. Cạnh $b$ chạy từ $(0, 0)$ tới $(0, 1)$ và từ $(1, 1)$ tới $(1, 0)$. Vậy $\partial a = \partial b = w - v$ và $\partial c = 0$. Các tam giác là $\sigma = [(0, 0), (1, 1), (1, 0)]$ và $\tau = [(0, 0), (1, 1), (0, 1)]$, và
$$ \partial \sigma = b - a + c , \qquad \partial \tau = a - b + c . $$
Ảnh của $\partial_1$ là $\mathbb{Z} (w - v)$, nên $H^\Delta_0 \cong \mathbb{Z}^2 / \mathbb{Z} (w - v) \cong \mathbb{Z}$. Các chu trình $1$ chiều $x a + y b + z c$ là những xích có $x + y = 0$. Chúng tạo thành một nhóm tự do với cơ sở $a - b$ và $c$. Trong cơ sở này $\partial \sigma = -(a - b) + c$ và $\partial \tau = (a - b) + c$. Ma trận với các cột $(-1, 1)$ và $(1, 1)$ có định thức $-2$, và dạng Smith của nó là $\operatorname{diag}(1, 2)$. Vậy $H^\Delta_1 \cong \mathbb{Z}/2$, sinh bởi lớp của $c$. Cuối cùng, $\partial (m \sigma + n \tau) = (n - m)(a - b) + (m + n) c$ bằng $0$ chỉ khi $m = n = 0$, nên $H^\Delta_2 = 0$.
:::

::: proposition prop:shom-klein (Đồng điều của chai Klein) {lean="none: chứng minh cần đồng điều qua dạng chuẩn Smith, mà thư viện này chưa phát biểu"}
Chai Klein có $H^\Delta_0 \cong \mathbb{Z}$, $H^\Delta_1 \cong \mathbb{Z} \oplus \mathbb{Z}/2$ và $H^\Delta_n = 0$ khi $n \ge 2$, với phức Delta của @fig:shom-klein-delta.
:::

::: figure fig:shom-klein-delta {fig=g5-shom-klein-delta width=0.45}
Chai Klein dưới dạng một phức Delta. Cạnh đáy và cạnh trên mang cạnh $a$ từ trái sang phải. Cạnh trái mang $b$ đi lên và cạnh phải mang $b$ đi xuống, nên phép dán các cạnh có một chỗ xoắn. Mọi góc tạo thành một đỉnh $v$.
:::

::: proof
Phép dán là $(s, 0) \sim (s, 1)$ và $(0, t) \sim (1, 1 - t)$. Đọc biên ngược chiều kim đồng hồ từ $(0, 0)$ cho từ $a b^{-1} a^{-1} b^{-1}$. Nếu ta đổi tên $b^{-1}$ thành $a$ và $a$ thành $b$, từ này trở thành $b a b^{-1} a$, một hoán vị vòng của $a b a b^{-1}$. Vậy không gian là chai Klein $K$ của @prop:svk-surfaces. Mọi góc là một đỉnh, nên $\partial_1 = 0$ và $H^\Delta_0 \cong \mathbb{Z}$. Các tam giác là $\sigma = [(0, 0), (1, 1), (1, 0)]$ và $\tau = [(0, 0), (0, 1), (1, 1)]$, với
$$ \partial \sigma = b - a + c , \qquad \partial \tau = a - c + b . $$
Các vectơ $e_1 = a + b - c$, $b$ và $c$ tạo thành một cơ sở của $\mathbb{Z}^3$, vì $a = e_1 - b + c$. Trong cơ sở này $\partial \tau = e_1$ và $\partial \sigma = 2b - e_1$. Vậy các biên được sinh bởi $e_1$ và $2b$, và $H^\Delta_1 \cong \mathbb{Z}/2 \oplus \mathbb{Z}$, với $b$ có cấp $2$ và $c$ có cấp vô hạn. Biên $\partial (m \sigma + n \tau) = (n - m) a + (m + n) b + (m - n) c$ bằng $0$ chỉ khi $m = n = 0$, nên $H^\Delta_2 = 0$.
:::

Ba mặt này khác nhau ở $H_2$ và ở phần xoắn của $H_1$. Mặt xuyến có một chu trình $2$ chiều, là tổng các tam giác của nó với các dấu triệt tiêu nhau trên mỗi cạnh. Hai mặt còn lại không có chu trình nào như vậy: với chúng, mỗi tổng như thế để lại một cạnh có hệ số $\pm 2$. Đây là dấu vết đại số của các dải một phía của chúng. Phần xoắn của $\mathbb{R}P^2$ đến từ cạnh $c$: hai tam giác cùng nhau có biên $2c$, nên $2c$ là một biên nhưng $c$ thì không.

## Tính các ma trận biên bằng máy

Một phức đơn hình hữu hạn được cho bởi các mặt cực đại của nó, tức là các đơn hình không nằm trong đơn hình nào lớn hơn. Chương trình liệt kê các mặt và dựng các ma trận.

::: algorithm alg:shom-boundary (Các ma trận biên từ các mặt cực đại)
1. đầu vào: một danh sách các mặt cực đại, mỗi mặt là một tập các đỉnh lấy từ một tập có thứ tự
2. với mỗi mặt cực đại, thêm mọi tập con khác rỗng của nó vào một tập các đơn hình; viết mỗi đơn hình thành một danh sách đã sắp xếp $[v_0, \ldots, v_n]$
3. sắp xếp các đơn hình của mỗi chiều $n$ và đánh số chúng $0, 1, \ldots, c_n - 1$
4. với mỗi $n \ge 1$, bắt đầu với ma trận không $D_n$ cỡ $c_{n-1} \times c_n$
5. với mỗi đơn hình $n$ chiều $s$ có số thứ tự $k$ và mỗi $i$ từ $0$ tới $n$, tìm số thứ tự $j$ của $s$ khi bỏ $v_i$ đi. Đặt phần tử $(j, k)$ của $D_n$ bằng $(-1)^i$
6. trả về $c_0, c_1, \ldots$ và $D_1, D_2, \ldots$
:::

Hàm `Boundary` của `examples/G5/homology/homology.go` thực hiện @alg:shom-boundary, rồi `Homology` thực hiện @alg:shom-homology. Với mặt xuyến $7$ đỉnh của @fig:cw-triangulation, các số đếm là $c = (7, 21, 14)$. Các hạng là $r_1 = 6$ và $r_2 = 13$, và mọi nhân tử bất biến đều bằng $1$. @fig:shom-snf cho thấy $D_1$ và dạng chuẩn Smith của nó. Vậy $b_0 = 7 - 6 = 1$, $b_1 = 21 - 6 - 13 = 2$ và $b_2 = 14 - 13 = 1$, cùng các nhóm $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$ như với phức Delta có một đỉnh (@prop:shom-torus).

::: figure fig:shom-snf {fig=g5-shom-snf width=0.95}
Ma trận biên $D_1$ của mặt xuyến $7$ đỉnh, với $7$ hàng cho các đỉnh và $21$ cột cho các cạnh, trước và sau @alg:shom-snf. Một ô sẫm là $+1$ và một ô nhạt là $-1$. Mỗi cột của $D_1$ có một số $-1$ và một số $+1$. Dạng chuẩn Smith của nó có sáu phần tử $1$ trên đường chéo, nên $r_1 = 6$.
:::

Các phép thử của gói cũng chạy mặt phẳng xạ ảnh $6$ đỉnh. Mười tam giác của nó là $\{0,1,2\}$, $\{0,2,3\}$, $\{0,3,4\}$, $\{0,4,5\}$, $\{0,1,5\}$, $\{1,2,4\}$, $\{2,3,5\}$, $\{1,3,4\}$, $\{2,4,5\}$, $\{1,3,5\}$. Các số đếm của nó là $(6, 15, 10)$, với $r_1 = 5$ và $r_2 = 10$. Các nhân tử bất biến của $D_2$ là chín lần $1$ và một lần $2$. Vậy $H_0 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}/2$ và $H_2 = 0$, như với phức Delta có hai tam giác.

::: check chk:shom-simplicial
1. Hãy tính $\partial [v_0, v_1, v_2, v_3]$ và kiểm tra bằng tay rằng biên của nó bằng $0$.
2. Hãy cho một cấu trúc phức Delta trên $S^2$ với hai tam giác. Nó cần bao nhiêu đỉnh và bao nhiêu cạnh?
3. Trong @prop:shom-rp2, hãy chứng minh rằng $c$ không phải là một biên nhưng $2c$ thì là.
:::
