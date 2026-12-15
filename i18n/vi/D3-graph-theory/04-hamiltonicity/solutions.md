---
title: Lời giải
source: content/D3-graph-theory/04-hamiltonicity/solutions.md
source_hash: "6acce493"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ham-ore
1. Trong $K_{3,3}$ hai đỉnh không kề nhau nằm cùng một phía và có bậc $3 + 3 = 6 = n$, nên định lý áp dụng được. Trong $K_{3,4}$ hai đỉnh ở phía có 4 đỉnh có bậc $3 + 3 = 6 < 7$, nên nó không áp dụng được. Thực ra $K_{3,4}$ không là đồ thị Hamilton, theo @prop:ham-bipartite-count.
2. Chỉ số $n - 1$ nằm trong $A$ đúng khi $v_1 v_n$ là một cạnh, và bổ đề giả thiết rằng nó không phải.
3. Đồ thị có $n = 7$, và $\deg(x) + \deg(y) = 4 < 7$, nên định lý Ore không áp dụng được. Đồ thị không là đồ thị Hamilton: bỏ $a$ và $b$ để lại ba thành phần, một tam giác, $x$ và $y$, trong khi @prop:conn-hamilton-components chỉ cho phép nhiều nhất hai.
:::

::: answer chk:ham-closure
1. Trong $P_4$ tổng bậc của các cặp không kề nhau là 2 và 3, nhỏ hơn 4. Trong $C_5$ chúng bằng 4, nhỏ hơn 5. Vậy cả hai đồ thị đều là bao đóng của chính chúng.
2. Gọi các phía là $\{u, x_1, x_2\}$ và $\{v, y_1, y_2\}$, với $uv$ bị bỏ đi. Trước hết $x_1 x_2$ và $y_1 y_2$ có tổng $3 + 3 = 6$, nên chúng được thêm vào. Khi đó $x_1$, $x_2$, $y_1$, $y_2$ có bậc 4, và các cạnh $u x_1$, $u x_2$, $v y_1$, $v y_2$ theo sau, với tổng $2 + 4 = 6$. Cuối cùng, $u$ và $v$ có bậc 4, nên $uv$ được thêm vào. Bao đóng là $K_6$.
3. Với $2, 2, 4, 4, 4, 4$: $d_1 = 2 > 1$, và $d_2 = 2 \le 2$ với $d_4 = 4 \ge 4$. Nó thỏa. Với tám số 3: $d_3 = 3 \le 3$ nhưng $d_5 = 3 < 5$. Nó không thỏa. Khối lập phương $Q_3$ có các bậc này và là đồ thị Hamilton; hai bản sao rời nhau của $K_4$ có các bậc này và không là đồ thị Hamilton.
:::

::: answer chk:ham-chvatal-erdos
1. Với $C_n$: $\kappa = 2$ và $\alpha = \lfloor n/2 \rfloor$, nên định lý áp dụng được với $n \le 5$. Với $W_n$: $\kappa = 3$, và $\alpha = \lfloor n/2 \rfloor$ với $n \ge 4$, còn $W_3 = K_4$ có $\alpha = 1$. Định lý áp dụng được với $n \le 7$. Với $Q_3$: $\kappa = 3$ và $\alpha = 4$, nên nó không áp dụng được, dù $Q_3$ là đồ thị Hamilton.
2. Mỗi $u_i^+$ nằm trên $C$, còn $x$ thì không.
3. @cor:ham-path-chvatal-erdos, vì $\kappa = 3 \ge \alpha - 1 = 3$.
:::

::: answer chk:ham-toughness
1. Bỏ $s$ đỉnh khỏi $C_n$ để lại nhiều nhất $s$ thành phần, và hai đỉnh không kề nhau để lại hai. Vậy $t(C_n) = 1$. Bỏ $s$ đỉnh khỏi $P_n$ để lại nhiều nhất $s + 1$ thành phần, nên tỉ số ít nhất là $s/(s + 1) \ge 1/2$. Một đỉnh trong cho $1/2$, nên $t(P_n) = 1/2$.
2. Cho $v$ có bậc $\delta = \delta(G)$. Nếu $\delta = n - 1$, mọi đỉnh có bậc $n - 1$ và $G$ đầy đủ. Vậy có một đỉnh không là láng giềng của $v$, và $G - N(v)$ có thành phần $\{v\}$ và ít nhất một thành phần nữa. Điều này cho $t(G) \le \delta/2$.
3. Chẳng hạn $f, s, d, e, t, c, a, b$.
:::

::: answer chk:ham-obstructions
1. Lưới là đồ thị hai phía. Tô màu $(i, j)$ theo tính chẵn lẻ của $i + j$. Các phía có 5 đỉnh (các góc và tâm) và 4 đỉnh. Theo @prop:ham-bipartite-count lưới không là đồ thị Hamilton.
2. Các nan hoa là tất cả các cạnh giữa các đỉnh ngoài và các đỉnh trong, và một chu trình đi qua lại giữa hai tập một số chẵn lần. Một và năm là số lẻ.
3. Bên trong chu trình, $\sum (k - 2) f'_k = 2 f'_4 = n - 2 = 6$. Vậy ba mặt nằm bên trong và ba mặt nằm bên ngoài.
:::

::: answer chk:ham-algorithms
1. Có $2^{19}$ tập chứa $0$ và 20 cách chọn $v$, nên khoảng $10^7$ giá trị. Con số này nhỏ hơn nhiều so với $19! \approx 1.2 \cdot 10^{17}$.
2. Đầu mút $6$ kề với $3$, nên đường đi mới là $1, 2, 3, 6, 5, 4$, với đầu mút mới $4$.
3. Một phép quay tại đỉnh đứng trước $v$ đảo ngược một phần chỉ có một đỉnh. Đường đi không thay đổi.
:::

## Bài tập

::: solution exr:ham-small
Hình sao $K_{1,3}$ không có đường đi Hamilton: bỏ tâm để lại ba thành phần, nhiều hơn $1 + 1$ (@thm:ham-tough-necessary). Đồ thị $K_{2,3}$ có đường đi Hamilton, là đường đi $y_1 x_1 y_2 x_2 y_3$, nhưng không là đồ thị Hamilton, vì các phía của nó khác kích thước. Bánh xe $W_n$ là đồ thị Hamilton: với trục $h$ và vành $v_1 \dots v_n$, lấy $h, v_1, \dots, v_n, h$. Khối lập phương là đồ thị Hamilton, nhờ mã Gray $000, 001, 011, 010, 110, 111, 101, 100$. Lăng trụ là đồ thị Hamilton, nhờ chu trình của @fig:ham-grinberg. Mọi đồ thị Hamilton đều có đường đi Hamilton.
:::

::: solution exr:ham-closure-small
1. `Closure` trả về một đồ thị có $\binom{7}{2} = 21$ cạnh. `Chvatal` trả về false, vì các bậc $2, 3, 3, 3, 3, 4, 4$ không thỏa tại $i = 3$.
2. `HeldKarp` trả về một chu trình Hamilton cho đồ thị thứ nhất, như @cor:ham-dirac-again dự đoán, và nil cho đồ thị Petersen, như @thm:ham-petersen dự đoán.
3. `Toughness` trả về một phân số bằng 1 với $C_8$ và bằng $3/5$ với $K_{3,5}$.
:::

::: solution exr:ham-tough-kmn
Gọi $X$ và $Y$ là các phía, với $\lvert X \rvert = m$. Bỏ $X$ để lại $n$ đỉnh cô lập, nên $t \le m/n$. Cho $S$ là một tập với $c(G - S) \ge 2$. Nếu cả hai phía đều còn giữ một đỉnh, thì $G - S$ là một đồ thị hai phía đầy đủ và liên thông. Vậy $S$ chứa trọn một phía. Nếu $X \subseteq S$ và $a = \lvert S \cap Y \rvert$, thì tỉ số là $(m + a)/(n - a) \ge m/n$. Nếu $Y \subseteq S$ và $b = \lvert S \cap X \rvert$, thì tỉ số là $(n + b)/(m - b) \ge n/m \ge m/n$. Vậy $t(K_{m,n}) = m/n$, và $K_{m,n}$ là 1-bền đúng khi $m = n$.
:::

::: solution exr:ham-ore-edges
Cho $u$ và $v$ là hai đỉnh không kề nhau. Đồ thị $G - u - v$ có nhiều nhất $\binom{n-2}{2}$ cạnh, và các cạnh khác của $G$ gặp $u$ hoặc $v$, nhưng không gặp cả hai. Vậy
$$ \binom{n-1}{2} + 2 \le e(G) \le \binom{n-2}{2} + \deg(u) + \deg(v) = \binom{n-1}{2} - (n - 2) + \deg(u) + \deg(v) . $$
Điều này cho $\deg(u) + \deg(v) \ge n$, và @thm:ham-ore áp dụng được. Đồ thị $K_{n-1}$ thêm một đỉnh kề với một đỉnh của nó có $\binom{n-1}{2} + 1$ cạnh. Nó có một đỉnh bậc 1, nên nó không là đồ thị Hamilton.
:::

::: solution exr:ham-kmn
Nếu $K_{m,n}$ là đồ thị Hamilton, thì $m = n$ theo @prop:ham-bipartite-count, và $n \ge 2$, vì một chu trình có ít nhất 3 đỉnh. Nếu nó có đường đi Hamilton, thì $\lvert m - n \rvert \le 1$. Ngược lại, cho $X = \{x_1, \dots, x_m\}$ và $Y = \{y_1, \dots, y_n\}$. Với $m = n \ge 2$, chu trình $x_1 y_1 x_2 y_2 \dots x_n y_n x_1$ là chu trình Hamilton. Với $n = m + 1$, đường đi $y_1 x_1 y_2 x_2 \dots x_m y_{m+1}$ là đường đi Hamilton. Với $m = n$, bỏ một cạnh khỏi chu trình, hoặc lấy cạnh $x_1 y_1$ khi $m = n = 1$.
:::

::: solution exr:ham-petersen-path
Đường đi $u_0 u_1 u_2 u_3 u_4 v_4 v_1 v_3 v_0 v_2$ thỏa mãn: $v_4 v_1$, $v_1 v_3$, $v_3 v_0$ và $v_0 v_2$ nối các đỉnh trong có chỉ số chênh nhau 2. Nếu một đường đi Hamilton có hai đầu mút kề nhau, thì cạnh giữa chúng sẽ khép nó thành một chu trình Hamilton, trái với @thm:ham-petersen.
:::

::: solution exr:ham-herschel
1. Bỏ phía có 5 đỉnh để lại 6 đỉnh cô lập, nên $t(G) \le 5/6$.
2. Một đường đi luân phiên giữa các phía. Một đường đi qua 11 đỉnh bắt đầu ở phía có 5 đỉnh dùng nhiều nhất 5 đỉnh của phía kia. Vậy nó bắt đầu, và theo cùng lập luận thì kết thúc, ở phía có 6 đỉnh.
3. Không. Hệ quả cần $\kappa \ge \alpha - 1 = 5$, mà $\kappa = 3$. Dù vậy đồ thị vẫn có đường đi Hamilton.
:::

::: solution exr:ham-degree-sequences
Dãy thứ hai thỏa, và các dãy khác không thỏa: $2, 2, 2, 2, 2$ tại $i = 2$, vì $d_3 = 2 < 3$; $1, 3, 3, 3, 4, 4$ tại $i = 1$, vì $d_5 = 4 < 5$; và $2, 2, 3, 4, 4, 5, 5, 5$ tại $i = 2$, vì $d_6 = 5 < 6$. Với dãy thứ hai, lấy một chu trình 5 đỉnh $v_1 \dots v_5$ và một đỉnh $h$ kề với $v_1, \dots, v_4$. Chu trình $v_5 v_1 h v_2 v_3 v_4 v_5$ là chu trình Hamilton. Dãy thứ nhất là dãy bậc của $C_5$, là đồ thị Hamilton. Vậy việc điều kiện Chvátal không thỏa không cho biết điều gì: điều kiện là đủ, không phải cần.
:::

::: solution exr:ham-closure-traceable
Đặt $G' = G \vee K_1$, với $n + 1 \ge 3$ đỉnh. Trong $G'$, bậc của $u$ và $v$ lớn hơn một, nên tổng của chúng ít nhất là $n + 1$. Theo @thm:ham-closure, $G'$ là đồ thị Hamilton khi và chỉ khi $G' + uv$ là đồ thị Hamilton. Vì $G' + uv = (G + uv) \vee K_1$, @prop:ham-traceable cho khẳng định. Dưới điều kiện của câu cuối, mọi cạnh còn thiếu đều có thể được thêm vào, nên $G$ có đường đi Hamilton khi và chỉ khi $K_n$ có, và $K_n$ có đường đi Hamilton.
:::

::: solution exr:ham-posa
Ta kiểm tra điều kiện Chvátal. Cho $1 \le i < n/2$ với $d_i \le i$. Khi đó có ít nhất $i$ đỉnh có bậc nhiều nhất là $i$. Theo điều kiện thứ nhất, điều này không thể xảy ra với $i < (n - 1)/2$. Vậy $i = (n - 1)/2$, và $n$ lẻ. Theo điều kiện thứ hai, có nhiều nhất $i$ đỉnh có bậc nhiều nhất là $i$, nên $d_{i+1} \ge i + 1$. Vì $n - i = i + 1$, đây là $d_{n-i} \ge n - i$. @thm:ham-chvatal-degree hoàn tất chứng minh.
:::

::: solution exr:ham-grinberg-mod3
Các giá trị của $k - 2$ là 3, 6 và 7. Giả sử $G$ có một chu trình Hamilton, và đặt mặt có độ dài 9 ở một phía. Khi đó
$$ \sum_k (k - 2)(f'_k - f''_k) = 3 (f'_5 - f''_5) + 6 (f'_8 - f''_8) \pm 7 \equiv \pm 7 \equiv \pm 1 \pmod 3 . $$
Giá trị này khác 0, trái với @thm:ham-grinberg.
:::

::: solution exr:ham-petersen-minus
1. Chu trình $u_1 u_2 u_3 u_4 v_4 v_2 v_0 v_3 v_1 u_1$ đi qua mọi đỉnh trừ $u_0$. Một tự đẳng cấu mang nó thành một chu trình Hamilton của $G - v$ với mỗi $v$. Cùng với @thm:ham-petersen, đồ thị Petersen là hypohamilton.
2. Cho $G$ là hypohamilton. Nó không đầy đủ, vì $K_n$ là đồ thị Hamilton. Với một đỉnh $a$, đồ thị $G - a$ có một chu trình Hamilton trên $n - 1 \ge 3$ đỉnh, nên nó 2-liên thông. Do đó $G - a - b$ liên thông với mọi hai đỉnh $a, b$, và $G - a$ liên thông. Vậy không tập nào có nhiều nhất hai đỉnh tách được $G$, và $\kappa(G) \ge 3$.
:::

::: solution exr:ham-line-graph
Cho $T = e_1 e_2 \dots e_k$, trong đó $e_i$ và $e_{i+1}$ có chung đỉnh $x_i$, với các chỉ số lấy modulo $k$. Một đường đi không lặp cạnh khép kín của một đồ thị đơn có $k \ge 3$. Mỗi cạnh $f$ không nằm trên $T$ có một đầu mút trên $T$, và đầu mút này là một $x_i$ nào đó. Đặt $f$ vào một tập $F_i$ với một $i$ như thế. Liệt kê các cạnh theo thứ tự $e_1, F_1, e_2, F_2, \dots, e_k, F_k$. Hai cạnh đứng cạnh nhau trong danh sách đều chứa đỉnh $x_i$, với $i$ thích hợp, và $F_k$ với $e_1$ cũng vậy. Vậy danh sách là một chu trình Hamilton của $L(G)$. Harary và Nash-Williams đã chứng minh tiêu chuẩn này, cùng với một chiều đảo.
:::

::: solution exr:ham-tough-bounds
Cho $S$ là một tập với $c(G - S) \ge 2$. Khi đó $S$ tách $G$, nên $\lvert S \rvert \ge \kappa(G)$. Lấy một đỉnh từ mỗi thành phần của $G - S$ ta được một tập độc lập, nên $c(G - S) \le \alpha(G)$. Do đó $\lvert S \rvert / c(G - S) \ge \kappa/\alpha$. Một tập tách có kích thước $\kappa$ để lại ít nhất hai thành phần, nên $t \le \kappa/2$. Với đồ thị Petersen, $3/4 \le 4/3 \le 3/2$, và không cận nào đạt được.
:::

::: solution exr:ham-bondy-paper
Nếu $G$ liên thông Hamilton thì $G + uv$ cũng vậy. Ngược lại, cho $x \ne y$, và cho $G'$ là $G$ thêm một đỉnh mới $z$ kề với $x$ và $y$. Một chu trình Hamilton của $G'$ dùng cả hai cạnh tại $z$, nên $G'$ là đồ thị Hamilton khi và chỉ khi $G$ có một đường đi Hamilton từ $x$ tới $y$. Điều tương tự đúng với $G' + uv = (G + uv) + z$. Đồ thị $G'$ có $n + 1$ đỉnh, và $\deg_{G'}(u) + \deg_{G'}(v) \ge n + 1$. Theo @thm:ham-closure, $G'$ là đồ thị Hamilton khi và chỉ khi $G' + uv$ là đồ thị Hamilton. Vậy một đường đi Hamilton từ $x$ tới $y$ của $G + uv$ cho một đường đi như thế của $G$.
:::

::: solution exr:ham-chvatal-erdos-paper
Nếu $G$ đầy đủ, nó liên thông Hamilton. Ngược lại $\alpha \ge 2$ và $k = \kappa(G) \ge 3$. Cho $x \ne y$, cho $P$ là một đường đi dài nhất từ $x$ tới $y$, và giả sử có một đỉnh $w$ không nằm trên $P$. Sắp thứ tự $P$ từ $x$ tới $y$, và gọi $u^+$ là đỉnh đứng sau $u$.

Nếu $P$ có ít hơn $k$ đỉnh, bổ đề quạt (@lem:kcon-fan) cho các đường đi từ $w$ tới mọi đỉnh của $P$, và hai trong số các đầu mút của chúng liên tiếp trên $P$. Ngược lại nó cho $k$ đường đi $P_1, \dots, P_k$ từ $w$ tới $P$, với các đầu mút $u_1, \dots, u_k$ theo thứ tự dọc theo $P$. Các đỉnh $u_1^+, \dots, u_{k-1}^+$ tồn tại và phân biệt. Như trong chứng minh của @thm:ham-chvatal-erdos, mỗi trường hợp sau cho một đường đi dài hơn từ $x$ tới $y$:

1. Một $u_i^+$ nào đó là một đầu mút $u_j$: đi từ $u_i$ dọc theo $P_i$ tới $w$ và dọc theo $P_j$ tới $u_j$.
2. Một $u_i^+$ nào đó kề với $w$: đi từ $u_i$ dọc theo $P_i$ tới $w$ rồi tới $u_i^+$.
3. Có $u_i^+$ và $u_j^+$ với $i < j$ kề nhau. Đi từ $x$ dọc theo $P$ tới $u_i$, dọc theo $P_i$ và $P_j$ tới $u_j$, ngược dọc theo $P$ tới $u_i^+$, theo cạnh tới $u_j^+$, và dọc theo $P$ tới $y$.

Vậy $\{w, u_1^+, \dots, u_{k-1}^+\}$ là một tập độc lập có $k \ge \alpha + 1$ đỉnh, mâu thuẫn. Do đó $P$ là một đường đi Hamilton.
:::

::: solution exr:ham-posa-lemma
Mọi đường đi trong quá trình đều có tập đỉnh của $P$, nên nó là một đường đi dài nhất, và mọi láng giềng của đầu mút của nó đều nằm trên nó. Một phép quay tại $x_i$ bỏ cạnh giữa $x_i$ và đỉnh kế tiếp, và đỉnh kế tiếp này trở thành một đầu mút, nên nó nằm trong $R$. Do đó một cạnh của $P$ không có đầu mút nào trong $R$ vẫn nằm trên mọi đường đi của quá trình.

Cho $u \in N(R)$, và giả sử $u \notin R^- \cup R^+$. Khi đó các láng giềng của $u$ trên $P$ không nằm trong $R$, và $u \notin R$, nên các cạnh của $P$ tại $u$ nằm trên mọi đường đi của quá trình. Cho $v \in R$ là một láng giềng của $u$, và cho $Q$ là một đường đi của quá trình có đầu mút $v$. Các cạnh của $Q$ tại $u$ đi tới các láng giềng của nó trên $P$, các đỉnh này khác $v$. Vậy $u$ không phải là đỉnh đứng trước $v$ trên $Q$, và ta có thể quay $Q$ tại $u$. Đầu mút mới là đỉnh đứng sau $u$ trên $Q$, một láng giềng của $u$ trên $P$. Nó nằm trong $R$, mâu thuẫn.

Vậy $N(R) \subseteq R^- \cup R^+$. Mỗi đỉnh của $R$ có nhiều nhất một đỉnh đứng trước nó và một đỉnh đứng sau nó, và $x_k \in R$ không có đỉnh nào đứng sau. Vậy $\lvert R^- \cup R^+ \rvert \le \lvert R \rvert + \lvert R \rvert - 1$.
:::
