---
title: "Bài tập"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/exercises.md
source_hash: "5c7eeffa"
translator: agent
reviewed_by: ""
---

::: exercise exr:hcon-two-densities {level=1}
Tính $m_2(K_{3,3})$ và $m_2(K_5)$. Đừng quên các đồ thị con thực sự. Những lũy thừa $n^{-1/m_2(H)}$ nào ứng với các đồ thị này?
:::

::: exercise exr:hcon-four-cycles {level=1}
Cho $n \ge 5$. Gọi $\mathcal{C}_n$ là siêu đồ thị 4-đều có các đỉnh là các cặp trong $[n]$ và có các cạnh là các tập cạnh của các chu trình độ dài 4 trong $K_n$.

1. Siêu đồ thị này có bao nhiêu đỉnh và bao nhiêu cạnh?
2. Tính $\Delta_1, \Delta_2, \Delta_3$ và $\Delta_4$.
3. Số $r$ lớn nhất mà điều kiện @eq:hcon-condition với $\ell = 1$ cho phép là bao nhiêu?
:::

::: exercise exr:hcon-maximal-five {level=1}
Cho $G$ là một đồ thị có năm đỉnh và không chứa tam giác sao cho mỗi cạnh mới đều tạo ra một tam giác.

1. Chứng minh rằng $G$ là một chu trình độ dài 5 hoặc một đồ thị hai phía đầy đủ.
2. Có bao nhiêu đồ thị như vậy trên tập đỉnh $[5]$?
:::

::: exercise exr:hcon-sum-free-four {level=1}
Liệt kê mọi tập con không chứa tổng của $[4]$. Những tập nào trong số đó không nằm trong một tập lớn hơn cùng loại?
:::

::: exercise exr:hcon-path-seven {level=2}
Chạy @alg:hcon-graph-container với $R = 3$ trên đường đi có các đỉnh $1, 2, \dots, 7$ theo thứ tự này.

1. Tìm $S(I)$ và $A(I)$ với $I = \{2, 5, 7\}$ và với $I = \{1, 3, 7\}$.
2. Lập danh sách mọi dấu vân tay cùng với các tập $A(I)$ của chúng. Có bao nhiêu tập độc lập ứng với mỗi dấu vân tay?
:::

::: exercise exr:hcon-same-fingerprint {level=2}
Cho $G$ là một đồ thị với một thứ tự của các đỉnh, và cho $R \ge 0$.

1. Cho $I$ là một tập độc lập, và cho $S = S(I)$ và $A = A(I)$ như trong @alg:hcon-graph-container. Chứng minh rằng các tập độc lập có dấu vân tay $S$ đúng là các tập $S \cup T$, trong đó $T$ là một tập con độc lập của $A$. Dùng kết quả này để kiểm tra các số trong bảng của @ex:hcon-cycle.
2. Ta thay đổi bước 3. Nếu có những đỉnh bậc lớn nhất thuộc $I$, ta lấy đỉnh đầu tiên trong các đỉnh này. Nếu không, ta lấy đỉnh đầu tiên có bậc lớn nhất. Bây giờ lựa chọn phụ thuộc vào $I$. Chứng minh rằng hai tập độc lập có cùng dấu vân tay vẫn có cùng container. (Thuật toán lấy đỉnh nào nếu ta đưa vào $S$ thay cho $I$?)
:::

::: exercise exr:hcon-regular {level=2}
Cho $G$ là một đồ thị có $n$ đỉnh, trong đó mỗi đỉnh có bậc $d \ge 1$, và cho $0 < \varepsilon \le 1$.

1. Chứng minh rằng $2 e(G[U]) \ge d (2 \lvert U \rvert - n)$ với mỗi tập đỉnh $U$.
2. Dùng @alg:hcon-graph-container với $R = (1 + \varepsilon) \frac n2$. Chứng minh rằng mỗi dấu vân tay có không quá $\frac{n}{\varepsilon d}$ phần tử.
3. Suy ra rằng số tập độc lập của $G$ không vượt quá $2^{(1/2 + \eta(d)) n}$, trong đó $\eta(d)$ không phụ thuộc vào $n$ và $G$, và $\eta(d) \to 0$ khi $d \to \infty$.
4. Cho $n$ chia hết cho $2d$. Tìm một đồ thị có ít nhất $2^{n/2}$ tập độc lập.
:::

::: exercise exr:hcon-few-triangles {level=2}
Cho $W$ là một đồ thị có 1000 đỉnh và có không quá $10^6$ tam giác.

1. Cho $W$ có $245\,000$ cạnh. Chứng minh rằng $W$ trở thành đồ thị hai phía nếu ta xóa một tập thích hợp gồm không quá $11\,000$ cạnh.
2. Theo @lem:tstb-far, $W$ có thể có nhiều nhất bao nhiêu cạnh?
3. Đồ thị $K_{1000}$ có $\binom{1000}{3}$ tam giác. Số $10^6$ chiếm tỉ lệ bao nhiêu trong số đó?
:::

::: exercise exr:hcon-lower-bound {level=2}
Các đồ thị con của một đồ thị cố định cho cận dưới $F_n(K_3) \ge 2^{\lfloor n^2/4 \rfloor}$. Bây giờ ta dùng mọi đồ thị đẳng cấu với đồ thị Turán.

1. Với $n \ge 4$, cho $A \cup B = [n]$ là một phân hoạch với $\lvert A \rvert = \lfloor n/2 \rfloor$. Nối mỗi cặp gồm một đỉnh trong $A$ và một đỉnh trong $B$ với xác suất $\frac12$, một cách độc lập. Chứng minh rằng đồ thị này liên thông với xác suất tiến đến 1 khi $n \to \infty$. (Khi nào hai đỉnh trong $A$ có một đỉnh kề chung?)
2. Suy ra rằng $F_n(K_3) \ge \big( \frac12 - o(1) \big) \binom{n}{\lfloor n/2 \rfloor} 2^{\lfloor n^2/4 \rfloor}$.
3. Tại sao kết quả này không mâu thuẫn với @thm:hcon-count?
:::

::: exercise exr:hcon-density {level=2}
Cho $H$ là một đồ thị có chứa chu trình.

1. Chứng minh rằng $m_2(H) > 1$.
2. Chứng minh rằng $m_2(H) > \frac{e(H)}{v(H)}$, và suy ra rằng $m_2(H) > \frac{e(F)}{v(F)}$ với mỗi đồ thị con $F$ của $H$ có ít nhất một đỉnh.
3. Kết quả này nói gì về mật độ $n^{-1/m_2(H)}$ và ngưỡng để $G(n, p)$ có một bản sao của $H$ (@thm:gnp-subgraph-threshold)?
4. Trong các đồ thị $H$ có ít nhất một cạnh và ít nhất ba đỉnh, những đồ thị nào thỏa mãn $m_2(H) < \frac{e(H)}{v(H)}$?
:::

::: exercise exr:hcon-progression-degrees {level=2}
Cho $k \ge 3$ và $n \ge 4(k-1)$. Gọi $\mathcal{P}$ là siêu đồ thị $k$-đều có tập đỉnh $[n]$ và có các cạnh là các cấp số cộng $\{a, a + d, \dots, a + (k-1) d\} \subseteq [n]$ với $d \ge 1$.

1. Chứng minh rằng $e(\mathcal{P}) \ge \frac{n^2}{4(k-1)}$.
2. Chứng minh rằng $\Delta_1(\mathcal{P}) \le 2n$, và $\Delta_\ell(\mathcal{P}) \le \binom k2$ với $2 \le \ell \le k$.
3. Cho $n \ge 8(k-1)$. Chứng minh rằng điều kiện @eq:hcon-condition đúng với $r = \big\lfloor \frac{n}{8(k-1)} \big\rfloor$ và $b = \big\lceil k^2 n^{1 - 1/(k-1)} \big\rceil$.
:::

::: exercise exr:hcon-count-containers {level=2}
Có một chứng minh ngắn hơn của @thm:hcon-random-turan không dùng việc $S$ nằm trong $G(n, p)$. Chứng minh này lấy cận hợp trên tất cả các container, với xác suất $\exp \big( {-\frac{\varepsilon^2}{20} p \binom n2} \big)$ cho mỗi container. Chứng minh này đúng với những $p$ nào? So sánh với định lý.
:::

::: exercise exr:hcon-two-uniform {level=3}
Cho $G$ là một đồ thị có $N$ đỉnh, trong đó mỗi đỉnh có bậc $d \ge 1$. Đồ thị này là một siêu đồ thị 2-đều.

1. Chọn $b$ và $r$ trong @lem:hcon-container, với $r$ lớn nhất có thể, rồi $b$ nhỏ nhất có thể. Bổ đề cho kết quả gì?
2. Dùng @alg:hcon-graph-container với $R = \frac34 N$ thay cho bổ đề. (Phần 1 của @exr:hcon-regular có ích ở đây.) Ta được những cận nào cho dấu vân tay và cho container?
3. Với $k = 2$, vòng thứ nhất của bổ đề khác @alg:hcon-graph-container chủ yếu ở điểm nào? Phần nào trong chứng minh của bổ đề không có phần tương ứng trong @sec:hcon-graphs?
:::

::: exercise exr:hcon-k2t {level=3}
Cho $t \ge 2$ cố định. Chứng minh rằng có không quá $2^{C n^{3/2}}$ đồ thị trên $[n]$ không có đồ thị con $K_{2,t}$, trong đó $C$ chỉ phụ thuộc vào $t$. Hãy làm theo chứng minh của @thm:hcon-c4-free với cùng các ký hiệu. Theo @thm:tur-kst, ta có $d \le c_0 \sqrt m$ với một hằng số $c_0$ phụ thuộc vào $t$, và cũng như trước, khi $m$ lớn ta chỉ cần xét $d > \sqrt m/\log(m+1)$. Đặt $D = d - 1$.

1. Chứng minh rằng không có $t$ phần tử nào của $I$ có một đỉnh kề chung trong $F_m$. Chứng minh thêm rằng mỗi tập gồm $\ell \ge 2$ đỉnh của $F_m$ có không quá $t - 1$ đỉnh kề chung.
2. Cho $U$ là một tập gồm $u \ge 2tm/D$ đỉnh của $F_m$, và đặt $w = \lfloor Du/(2m) \rfloor$. Với mỗi $x \in U$, chọn $D$ đỉnh kề của $x$ trong $F_m$. Với mỗi đỉnh $z$, gọi $U_z$ là tập mọi $x \in U$ đã chọn $z$. Chia $U_z$ thành các khối có đúng $w$ phần tử và một phần dư có ít hơn $w$ phần tử. Chứng minh rằng có ít nhất $\frac{Du}{2w}$ khối.
3. Gọi $\mathcal{H}$ là siêu đồ thị $t$-đều trên $U$ có các cạnh là mọi tập con có $t$ phần tử của các khối. Chứng minh rằng $\mathcal{H}$ có ít nhất $\frac{Du}{2t} \binom{w-1}{t-1}$ cạnh, rằng $\Delta_1(\mathcal{H}) \le D \binom{w-1}{t-1}$, và rằng $\Delta_\ell(\mathcal{H}) \le (t-1) \binom{w-\ell}{t-\ell}$ với $\ell \ge 2$.
4. Dùng @lem:hcon-container với $r = \lfloor \frac{u}{2t} \rfloor$ nhiều lần, cho đến khi còn lại ít hơn $2tm/D$ đỉnh. Chứng minh rằng tất cả các dấu vân tay cộng lại có không quá $m^{1/2 - \gamma}$ phần tử, với một hằng số $\gamma > 0$ và với mọi $m$ đủ lớn.
5. Hoàn thành chứng minh.
:::

::: exercise exr:hcon-random-progressions {level=3}
Cho $0 < \delta \le 1$. Bài tập này chứng minh rằng có một hằng số $C$ với tính chất sau. Nếu $C n^{-1/2} \le p \le 1$, thì với xác suất tiến đến 1, một tập con ngẫu nhiên $V_p$ của $[n]$ có mật độ $p$ thỏa mãn điều sau: mỗi tập con của $V_p$ có ít nhất $\delta p n$ phần tử đều chứa một cấp số cộng ba số hạng. Đặt $\eta = \frac{\delta}{4}$.

1. Theo @cor:rmvl-roth, có một số $M$ sao cho mỗi tập con của $[M]$ có ít nhất $\frac{\eta}{4} M$ phần tử đều chứa một cấp số cộng ba số hạng. Cho $A \subseteq [n]$ là một tập có ít nhất $\eta n$ phần tử. Với mỗi $d \ge 1$, xét mọi cấp số cộng $Q = \{a, a + d, \dots, a + (M-1)d\} \subseteq [n]$. Chứng minh rằng với $d \le \frac{\eta n}{4M}$, ít nhất $\frac{\eta n}{4}$ cấp số cộng trong số đó chứa ít nhất $\frac \eta4 M$ phần tử của $A$.
2. Suy ra rằng với $n \ge 4M/\eta$, tập $A$ chứa ít nhất $c n^2$ cấp số cộng ba số hạng, trong đó $c = \frac{\eta^2}{32 M^3}$.
3. Tính các cận cho các bậc của siêu đồ thị gồm mọi cấp số cộng ba số hạng trong $[n]$, và dùng @cor:hcon-iterate.
4. Hoàn thành chứng minh bằng @lem:hcon-union.
:::

::: exercise exr:hcon-two-colors {level=3}
Chứng minh rằng có một hằng số $C$ với tính chất sau. Nếu $C n^{-1/2} \le p \le 1$, thì với xác suất tiến đến 1, mỗi cách tô các cạnh của $G(n, p)$ bằng hai màu đều có một tam giác có ba cạnh cùng màu. Dùng @thm:hcon-containers cho tam giác với $\varepsilon = \frac{1}{1000}$, và gọi $K$ là hằng số trong định lý đó.

1. Cho $W_1$ và $W_2$ là các đồ thị trên $[n]$, mỗi đồ thị có ít hơn $\varepsilon n^3$ tam giác, và gọi $D$ là tập các cặp trong $[n]$ không thuộc đồ thị nào trong hai đồ thị này. Chứng minh rằng $\lvert D \rvert \ge \frac{n^2}{60}$ với mọi $n$ đủ lớn. (Mỗi cách tô các cạnh của $K_6$ bằng hai màu đều có một tam giác đơn sắc.)
2. Giả sử có một cách tô màu $G(n, p)$ không có tam giác đơn sắc. Từ đó suy ra điều gì về các dấu vân tay $S_1$, $S_2$ của hai lớp màu và về tập $D$ của các container tương ứng?
3. Chứng minh rằng xác suất để có một cách tô màu như vậy không vượt quá
$$ e^{-p n^2/60} \sum_{s \le 2 K n^{3/2}} \binom{\binom n2}{s} (3p)^s , $$
và cận này tiến đến 0 với một $C$ thích hợp.
:::

::: exercise exr:hcon-explicit {level=4 source=baloghmorris2018}
Cho $0 < \varepsilon \le 1$. Bài tập này cho một số $C$ cụ thể đối với tam giác trong @thm:hcon-random-turan: nếu $C n^{-1/2} \le p \le 1$, trong đó $C = 3 \cdot 10^9/\varepsilon^4$, thì với xác suất tiến đến 1, mỗi đồ thị con không chứa tam giác của $G(n, p)$ có không quá $\big( \frac12 + \varepsilon \big) p \binom n2$ cạnh. Đặt $N = \binom n2$ và $\varepsilon' = \frac{\varepsilon}{100}$.

1. Dùng @cor:hcon-iterate cho siêu đồ thị $\mathcal{T}_n$ của @ex:hcon-triangles với $E = \varepsilon' n^3$, $r = \lfloor \varepsilon' n^2 \rfloor$ và $b = \lceil n^{3/2} \rceil$. Chứng minh rằng khi $n$ lớn, các dấu vân tay có không quá $K n^{3/2}$ phần tử, trong đó $K = 100 \cdot 2^{14}/\varepsilon$.
2. Dùng @lem:tstb-far, chứng minh rằng với $n \ge 6/\varepsilon$, mỗi container có không quá $\big( \frac12 + \frac \varepsilon4 \big) N$ cạnh.
3. Cho $S$ là một dấu vân tay có $s$ cạnh, và gọi $P_S$ là xác suất để $G(n, p)$ chứa một đồ thị không chứa tam giác có dấu vân tay $S$ và có ít nhất $\big( \frac12 + \varepsilon \big) p N$ cạnh. Giả sử $s \le \frac{\varepsilon}{4} pN$. Chứng minh rằng $P_S \le p^s e^{-\varepsilon^2 p N/20}$.
4. Đặt $q = K n^{3/2}$. Chứng minh rằng với $n \ge 2$ và $p \ge C n^{-1/2}$, ta có $q \le \lambda p N$, trong đó $\lambda = \frac{\varepsilon^3}{400}$. Sau đó chứng minh rằng $\sum_{s \le q} \binom Ns p^s \le \big( \frac e\lambda \big)^{\lambda p N}$.
5. Hoàn thành chứng minh.
:::

::: exercise exr:hcon-count-sum-free {level=2 compute=true}
Gọi $s(n)$ là số tập con không chứa tổng của $[n]$.

1. Viết một chương trình tìm $s(n)$ với $0 \le n \le 24$.
2. Xét $s(n)/2^{n/2}$. Các giá trị với $n$ chẵn và với $n$ lẻ thay đổi như thế nào?
3. Tại sao $s(n) \ge s(n-1) + 2^{\lfloor n/2 \rfloor}$ với $n$ lẻ?
:::

::: exercise exr:hcon-lean-path {level=2 lean=true}
Phát biểu và chứng minh trong Lean với Mathlib: đường đi có 5 đỉnh có đúng 13 tập độc lập. Dùng `SimpleGraph.pathGraph` và `SimpleGraph.IsIndepSet`, và để kernel kiểm tra $2^5 = 32$ tập con của tập đỉnh.
:::

## Cùng trao đổi

- Một container được phép chứa một ít tam giác, và nhờ vậy mới có danh sách ngắn. Trong toán học, còn ở đâu một bài toán trở nên dễ hơn khi ta cho phép một sai số nhỏ?
- *Dạy lại cho người khác.* Chơi trò chơi trong @fig:hcon-graph-algorithm với một nhóm. Một người giấu một tập độc lập của chu trình độ dài 8. Những người khác hỏi về các đỉnh, lần nào cũng hỏi về một đỉnh có nhiều đỉnh kề còn mở nhất. Họ cần bao nhiêu câu trả lời “có” cho đến khi còn không quá bốn đỉnh mở? Sau đó, để một người chỉ viết ra các đỉnh có câu trả lời “có”, và để một nhóm khác tìm container từ các đỉnh này.
- Dự án nhỏ: Viết một chương trình cho @alg:hcon-round, và chạy nó với các bộ ba $\{x, y, x+y\}$ trong $[n]$. Chứng minh dùng cận $\delta = 2^{-k(k+1)}$ cho tỉ lệ các đỉnh bị loại. Trong các lần chạy của bạn, tỉ lệ này lớn bao nhiêu, và bước nào của chứng minh làm mất nhiều nhất?
