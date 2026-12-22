---
title: Bài tập
source: content/N3-real-analysis/06-connectedness/exercises.md
source_hash: "a3098a3f"
translator: agent
reviewed_by: ""
---

::: exercise exr:mcon-which-connected {level=1}
Những tập con nào sau đây của $\mathbb{R}^2$ là liên thông? Hãy chỉ ra một phép tách cho mỗi tập không liên thông, và một lý do cho mỗi tập liên thông.

1. Hypebol $\{ (x, y) : x^2 - y^2 = 1 \}$.
2. Hình tròn đơn vị đóng cùng với đoạn thẳng $\{ (x, 0) : 1 \le x \le 2 \}$.
3. Tập $\{ (x, y) : y = 0 \text{ hoặc } x \in \mathbb{Q} \}$.
4. Tập $\{ (x, y) : xy \ge 0 \}$.
5. Mặt phẳng bỏ đi trục $x$.
:::

::: exercise exr:mcon-components-practice {level=1}
Hãy tìm các thành phần liên thông của các tập sau, và cho biết thành phần nào mở trong tập đó.

1. Tập $\{ (x, y) \in \mathbb{R}^2 : xy \ne 0 \}$.
2. Tập $\mathbb{Z} \times \mathbb{R}$ trong $\mathbb{R}^2$.
3. Tập $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ trong $\mathbb{R}$.
4. Tập $\{ x \in \mathbb{R} : \sin(1/x) > 0 \}$.
:::

::: exercise exr:mcon-annulus-path {level=1}
Cho $A = \{ x \in \mathbb{R}^2 : 1 < \lVert x \rVert < 2 \}$.

1. Hãy viết một đường đi trong $A$ từ $(-\tfrac32, 0)$ đến $(\tfrac32, 0)$.
2. Chứng minh rằng $A$ liên thông đường: đi theo một tia đến đường tròn bán kính $\tfrac32$, rồi đi dọc đường tròn, rồi đi theo một tia.
3. Chứng minh rằng $A$ bỏ đi đoạn thẳng $\{ (x, 0) : 1 < x < 2 \}$ vẫn liên thông, còn $A$ bỏ đi đoạn thẳng này và đoạn thẳng $\{ (x, 0) : -2 < x < -1 \}$ thì không.
:::

::: exercise exr:mcon-closure-interior {level=2}
1. Hãy chứng minh lại @prop:mcon-closure bằng phép tách. Cho $U$ và $V$ là các tập mở tách $B$. Chứng minh rằng $A$ nằm trong một trong hai tập, chẳng hạn $U$, và khi đó $V$ không chứa điểm nào của $\overline{A}$.
2. Hai hình tròn đóng bán kính $1$ trong $\mathbb{R}^2$ có tâm $(-1, 0)$ và $(1, 0)$. Chứng minh rằng hợp của chúng liên thông, còn phần trong của hợp đó thì không.
3. Chứng minh rằng biên của một tập liên thông không nhất thiết liên thông.
4. Chứng minh rằng phần trong của một tập con liên thông của $\mathbb{R}$ là liên thông.
:::

::: exercise exr:mcon-countable {level=2}
Cho $X$ là một không gian mêtric liên thông có hai điểm $p \ne q$.

1. Chứng minh rằng hàm $f(x) = d(x, p)$ nhận mọi giá trị trong $[0, d(p, q)]$.
2. Suy ra $X$ không đếm được.
3. Suy ra mọi không gian mêtric đếm được đều hoàn toàn không liên thông.
:::

::: exercise exr:mcon-sphere {level=2}
Cho $n \ge 2$ và cho $S = \{ x \in \mathbb{R}^n : \lVert x \rVert = 1 \}$ là mặt cầu đơn vị.

1. Chứng minh rằng $x \mapsto x / \lVert x \rVert$ ánh xạ $\mathbb{R}^n \setminus \{ 0 \}$ lên $S$, và từ @ex:mcon-line-plane cùng câu cuối của nó, hãy suy ra $S$ liên thông.
2. Cho $N = (0, \dots, 0, 1)$. Chứng minh rằng ánh xạ $\sigma(x) = (x_1, \dots, x_{n-1}) / (1 - x_n)$ là một phép đồng phôi từ $S \setminus \{ N \}$ lên $\mathbb{R}^{n-1}$. Ánh xạ ngược của nó biến $u$ thành $\big( 2u, \lVert u \rVert^2 - 1 \big) / (\lVert u \rVert^2 + 1)$.
3. Suy ra $S$ không có điểm cắt, và $S \setminus \{ p \}$ không đồng phôi với $\mathbb{R}$ khi $n \ge 3$.
:::

::: exercise exr:mcon-product {level=2}
Cho $X$ và $Y$ liên thông, và trang bị cho $X \times Y$ mêtric tích $d_1$ của @def:ms-product-metric.

1. Chứng minh rằng $X \times \{ y \}$ và $\{ x \} \times Y$ liên thông với mọi $x \in X$ và $y \in Y$.
2. Cố định $y_0 \in Y$. Chứng minh rằng tập $T_x = (X \times \{ y_0 \}) \cup (\{ x \} \times Y)$ liên thông, và hợp của các tập $T_x$ là $X \times Y$. Suy ra $X \times Y$ liên thông.
3. Chứng minh rằng nếu $X \times Y$ liên thông và khác rỗng thì $X$ và $Y$ liên thông.
4. Hãy đưa ra một chứng minh thứ hai cho việc $\mathbb{R}^n$ liên thông.
:::

::: exercise exr:mcon-discrete-values {level=2}
Cho $X$ là một không gian mêtric liên thông.

1. Ta gọi $f \colon X \to \mathbb{R}$ là hằng địa phương khi mỗi điểm có một hình cầu mà trên đó $f$ là hằng. Chứng minh rằng một hàm hằng địa phương trên $X$ là hàm hằng.
2. Cho $f, g \colon X \to \mathbb{R}$ liên tục với $f^2 = g^2$, và giả sử $g$ không có không điểm. Chứng minh rằng $f = g$ hoặc $f = -g$.
3. Hãy tìm các hàm liên tục $f, g \colon \mathbb{R} \to \mathbb{R}$ với $f^2 = g^2$ mà không có $f = g$ và cũng không có $f = -g$.
:::

::: exercise exr:mcon-lean {level=2 lean=true}
Hãy phát biểu các sự kiện sau trong Lean 4 với Mathlib, và chứng minh mỗi sự kiện bằng một bổ đề của thư viện. Mathlib gọi một tập là tiền liên thông (preconnected) khi nó không có phép tách, và gọi là liên thông khi nó còn khác rỗng.

1. Ảnh của $[a, b]$ qua một hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}$ là tiền liên thông (`IsPreconnected`).
2. Định lý giá trị trung gian của @cor:mcon-ivt trên một không gian tiền liên thông.
3. Một tập liên thông đường thì liên thông (@thm:mcon-path-connected).
:::

::: lean exr:mcon-lean
:::

::: exercise exr:mcon-comb {level=3}
Cho $K = ([0, 1] \times \{ 0 \}) \cup \bigcup_{n \ge 1} (\{ 1/n \} \times [0, 1])$, một cái lược gồm đế và các răng, và cho $C = K \cup \{ (0, 1) \}$.

1. Chứng minh rằng $K$ liên thông đường, và $C$ liên thông.
2. Cho $\gamma$ là một đường đi trong $C$ với $\gamma(0) = (0, 1)$, và cho $T = \{ t : \gamma(t) = (0, 1) \}$. Chứng minh rằng $T$ đóng.
3. Cho $t_0 \in T$. Lấy $\delta > 0$ sao cho $\gamma(t)$ nằm trong hình cầu bán kính $\tfrac12$ tâm $(0, 1)$ khi $\lvert t - t_0 \rvert < \delta$. Dùng @prop:mcon-constant, chứng minh rằng tọa độ thứ nhất của $\gamma$ là hằng ở gần $t_0$. Suy ra $T$ mở trong $[0, 1]$.
4. Suy ra $C$ không liên thông đường.
:::

::: exercise exr:mcon-injections {level=3}
1. Chứng minh rằng không có đơn ánh liên tục nào từ đường tròn $S$ vào $\mathbb{R}$. Hãy dùng @thm:mcont-compact-bijection và @ex:mcon-intervals-circle.
2. Chứng minh rằng không có đơn ánh liên tục nào từ $\mathbb{R}^2$ vào $\mathbb{R}$.
3. Cho $I$ là một khoảng và $f \colon I \to \mathbb{R}$ là một đơn ánh liên tục. Chứng minh rằng $f$ đơn điệu ngặt. Nếu không, có $p < q$ trong $I$ với $f(p) > f(q)$ và $r < s$ trong $I$ với $f(r) < f(s)$. Hãy áp dụng @cor:mcon-ivt cho $f(y(t)) - f(x(t))$ trên $[0, 1]$, với $x(t) = (1 - t) p + t r$ và $y(t) = (1 - t) q + t s$.
:::

::: exercise exr:mcon-letters {level=3}
Hãy vẽ các chữ cái in hoa bằng các nét thẳng và các cung tròn, không có chân (serif), như trong @fig:mcon-letters. Trong chữ K, hai nét xiên gặp nét đứng tại một điểm.

1. Chứng minh rằng C, I, L, M, N, S, U, V, W và Z đồng phôi với $[0, 1]$.
2. Chứng minh rằng E, F, T và Y đồng phôi với nhau, nhưng không đồng phôi với các chữ cái của phần 1.
3. Chứng minh rằng K và X đồng phôi.
4. Chứng minh rằng D và O đồng phôi, và H không đồng phôi với bất kỳ chữ cái nào nêu ở trên.
:::

::: exercise exr:mcon-countable-complement {level=3}
Cho $A \subseteq \mathbb{R}^2$ đếm được.

1. Cho $x, y \notin A$ với $x \ne y$, và cho $L$ là đường thẳng gồm các điểm cách đều $x$ và $y$. Với $z \in L$, gọi $P_z$ là đường gấp khúc đi từ $x$ đến $z$ rồi đến $y$. Chứng minh rằng mỗi $a \in A$ nằm trên $P_z$ với nhiều nhất hai điểm $z$.
2. Suy ra $\mathbb{R}^2 \setminus A$ liên thông đường.
3. Suy ra $\mathbb{R}^2 \setminus \mathbb{Q}^2$ liên thông, trong khi $\mathbb{R} \setminus \mathbb{Q}$ hoàn toàn không liên thông.
:::

::: exercise exr:mcon-epsilon-chains {level=3}
Cho $K$ là một không gian mêtric compact.

1. Giả sử rằng với mọi $\varepsilon > 0$, hai điểm bất kỳ của $K$ được nối bởi một ε-xích. Chứng minh rằng $K$ liên thông. Nếu $(U, V)$ là một phép tách, hãy chứng minh rằng $U$ và $V$ compact, và dùng phần 3 của @cor:mcont-nearest-point.
2. Từ @prop:mcon-epsilon-chain, hãy suy ra rằng $K$ liên thông khi và chỉ khi với mọi $\varepsilon > 0$, hai điểm bất kỳ của nó được nối bởi một ε-xích.
3. Dùng $\mathbb{Q} \cap [0, 1]$, hãy chứng minh rằng phần 1 không còn đúng nếu thiếu tính compact.
4. Chứng minh rằng tập Cantor có hai điểm mà không ε-xích nào nối được với $\varepsilon = \tfrac13$.
:::

::: exercise exr:mcon-sierpinski {level=4 source=sierpinski1918}
Năm 1918, Sierpiński đã chứng minh rằng một không gian mêtric compact liên thông không phải là hợp của đếm được các tập đóng khác rỗng rời nhau, khi có ít nhất hai tập như vậy. Bài tập này chứng minh điều đó cho $[0, 1]$. Giả sử $[0, 1] = \bigcup_{k \ge 1} F_k$, với các tập đóng $F_k$ rời nhau, và có ít nhất hai tập trong số đó khác rỗng.

1. Chứng minh rằng không còn gì phải chứng minh khi chỉ có hữu hạn tập $F_k$ khác rỗng.
2. Cho $a < b$ nằm trong hai tập khác nhau của họ, và cho $k \ge 1$. Chứng minh rằng có $a' < b'$ trong $[a, b]$, thuộc hai tập khác nhau của họ, với $[a', b'] \cap F_k = \emptyset$. Nếu $a \notin F_k$ và $F_k$ giao $[a, b]$, gọi $c$ là điểm nhỏ nhất của $F_k \cap [a, b]$, giả sử $a \in F_i$, và gọi $a'$ là điểm lớn nhất của $F_i \cap [a, c]$. Lấy $b'$ trong $(a', c)$.
3. Hãy áp dụng phần 2 lần lượt với $k = 1, 2, 3, \dots$, và dùng @prop:reals-nested-intervals để tìm một điểm của $[0, 1]$ không thuộc $F_k$ nào.
4. Chứng minh rằng kết quả đúng cho $\mathbb{R}$ và sai cho $\mathbb{Q}$.
:::

::: exercise exr:mcon-epsilon-components-compute {level=2 compute=true}
1. Hãy viết một chương trình cho @alg:mcon-epsilon-chains. Kiểm tra nó trên $2^{11}$ đầu mút của các khoảng ở bước $10$ của phép dựng Cantor, trong đó kết quả đếm là $2^j$ khi $3^{-(j+1)} < \varepsilon \le 3^{-j}$ và $j < 10$.
2. Lấy hai đường tròn bán kính $1$ có tâm $(0, 0)$ và $(3, 0)$, và $100$ điểm cách đều trên mỗi đường tròn, bắt đầu từ góc $0$. Hãy tìm số ε-thành phần với $\varepsilon = 0.5$ và $\varepsilon = 1.5$, và giải thích các kết quả đó.
3. Lấy $n$ điểm ngẫu nhiên trong hình vuông đơn vị, với $n = 100, 1000$ và $10000$. Hãy tìm $\varepsilon$ nhỏ nhất mà với nó chỉ có một ε-thành phần. Giá trị này thay đổi thế nào theo $n$?
:::
