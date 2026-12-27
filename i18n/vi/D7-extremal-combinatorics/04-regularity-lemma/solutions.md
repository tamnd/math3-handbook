---
title: "Lời giải"
source: content/D7-extremal-combinatorics/04-regularity-lemma/solutions.md
source_hash: "18fdf30c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:szrl-opening
1. Số tam giác khoảng $20^3 \cdot 0.5^3 = 1000$.
2. Nếu lấy hai bản sao làm các nhóm thì hai số trên đường chéo là $\frac{20 \cdot 19}{400} = 0.95$, và hai số còn lại bằng 0. Với một nhóm, số duy nhất là $\frac{40 \cdot 19}{1600} = 0.475$. Nó đúng với cả ma trận và sai với mỗi khối trong bốn khối.
3. Không. Các ô $(v, v)$ đều trắng, vì một đồ thị không có khuyên. Với một nhóm có $s$ đỉnh, số trong bảng không quá $\frac{s(s-1)}{s^2} = 1 - \frac{1}{s}$.
:::

::: answer chk:szrl-regular-pairs
1. Ta có $d(A, B) = \frac{4}{16} = \frac{1}{4}$. Cho $X = \{a\}$ và $Y = \{b\}$ với một cạnh $ab$. Mỗi tập chứa một phần tư số đỉnh, và $d(X, Y) = 1$ khác $\frac{1}{4}$ một lượng $\frac{3}{4} > \frac{1}{4}$.
2. Ta có $\lvert A_i \rvert \, \lvert B_j \rvert \, d(A_i, B_j) = e(A_i, B_j)$. Tổng theo mọi $i$ và $j$ là $e(A, B)$, vì mỗi cặp $(a, b)$ nằm trong đúng một tích $A_i \times B_j$. Chia cho $\lvert A \rvert \, \lvert B \rvert$.
3. Ở đây $(d - \varepsilon) \lvert Y \rvert = 0.55 \cdot 200 = 110$ và $\lvert Y \rvert \ge 0.05 \cdot 1000 = 50$. Theo @lem:szrl-degrees, có ít hơn 50 đỉnh có ít hơn 110 đỉnh kề trong $Y$. Một tập có 40 đỉnh thì quá nhỏ, và bổ đề không cho biết gì.
:::

::: answer chk:szrl-energy
1. Cả bốn trọng số đều là $\frac{1}{4}$, nên năng lượng là $\frac{1}{4} (0.04 + 0.36 + 0.36 + 0.04) = 0.2$. Mật độ của đồ thị là $0.4$, và phân hoạch có một phần có năng lượng $0.16$.
2. Một nhân chứng có thể có $X = V_i$ hoặc $Y = V_j$. Khi đó một trong các tập $V_i \setminus X$ và $V_j \setminus Y$ là rỗng, và chỉ có hai khối. Cả hai điều này không thể cùng xảy ra, vì $d(V_i, V_j)$ không khác chính nó.
3. Theo @eq:szrl-energy-pair với $A = B = V$, hiệu $q(\mathcal{P}) - d(V, V)^2$ là một tổng các số hạng có thừa số $(d(V_i, V_j) - d(V, V))^2$. Hiệu này bằng 0 khi và chỉ khi mọi mật độ $d(V_i, V_j)$, kể cả khi $i = j$, đều bằng $d(V, V)$.
:::

::: answer chk:szrl-regularity
1. Nhiều nhất là $\varepsilon^{-5} = 10^5$ bước.
2. Năng lượng của mọi phân hoạch không quá trung bình có trọng số của các mật độ, tức là $d(V, V) = \frac{1}{2}$. Phân hoạch có một phần có năng lượng $\frac{1}{4}$. Vậy $s \varepsilon^5 \le \frac{1}{2} - \frac{1}{4}$.
3. Mọi phần đều có $\frac{n}{200}$ đỉnh, nên $\beta = 0.005$. Mỗi cặp có trọng số $\frac{1}{k^2}$, nên phân hoạch là $0.01$-chính quy. Theo @prop:szrl-cleaning, tỉ lệ này không quá $0.005 + 0.01 + 0.05 = 0.065$, tức là $6.5$ phần trăm.
:::

::: answer chk:szrl-bounds
1. Ta có $k_1 = 2 \cdot 2^3 = 16$ và $k_2 = 16 \cdot 2^{17} = 2^{21} = 2\,097\,152$.
2. Có $n + (n - 1) + \dots + 1 = \frac{n(n+1)}{2}$ cạnh, nên mật độ là $\frac{n+1}{2n}$. Giới hạn là $\frac{1}{2}$.
3. Đồ thị có 48 đỉnh, và mỗi phần có 4 đỉnh. Một cặp phần có trọng số $\left( \frac{4}{48} \right)^2 = \frac{1}{144}$, nên 12 cặp có thứ tự có tổng trọng số $\frac{12}{144} = \frac{1}{12}$.
:::

::: answer chk:szrl-weak
1. Có $4^4 = 256$ phần và 4 hình chữ nhật.
2. Đặt $X_i = V_i \cap X$ và $Y_j = V_j \cap Y$. Với một cặp $\varepsilon$-chính quy $(V_i, V_j)$, các số $e(X_i, Y_j)$ và $d(V_i, V_j) \lvert X_i \rvert \lvert Y_j \rvert$ khác nhau không quá $\varepsilon \lvert V_i \rvert \lvert V_j \rvert$. Với các tập lớn, đây chính là định nghĩa. Nếu $\lvert X_i \rvert < \varepsilon \lvert V_i \rvert$ hoặc $\lvert Y_j \rvert < \varepsilon \lvert V_j \rvert$ thì cả hai số đều nằm giữa 0 và $\lvert X_i \rvert \lvert Y_j \rvert \le \varepsilon \lvert V_i \rvert \lvert V_j \rvert$. Tổng của các sai số này không quá $\varepsilon n^2$. Mỗi cặp khác có sai số không quá $\lvert V_i \rvert \lvert V_j \rvert$, tổng cộng không quá $\varepsilon n^2$.
3. Với $X = Y = V$, tổng là $\sum_{i,j} d(V_i, V_j) \lvert V_i \rvert \lvert V_j \rvert = \sum_{i, j} e(V_i, V_j) = e(V, V)$.
:::

::: answer chk:szrl-quasirandom
1. Ta có $\hom(K_2, G) = 2m$ và $\hom(K_3, G) = 6t$.
2. Cả ba đều sai. Gọi $N = 2n$ là số đỉnh. Với (a), cho $X = Y$ là một phía: $e(X, Y) = 0$, còn $\frac{1}{2} n^2 = \frac{N^2}{8}$. Với (c), hai đỉnh cùng phía có $n$ đỉnh kề chung, và hai đỉnh khác phía không có đỉnh kề chung nào. Vậy $\hom(C_4, K_{n,n}) = 2n^2 \cdot n^2 = \frac{N^4}{8}$, nhưng (c) đòi hỏi $\frac{N^4}{16}$. Với (e), trị riêng nhỏ nhất là $-n = -\frac{N}{2}$.
3. Ở tổng của tất cả các bậc, $\sum_w d(w) = 2e(G_n) = pn^2 + o(n^2)$. Nếu không có đẳng thức này, (d) chỉ cho tổng các bình phương của các bậc.
:::

::: answer chk:szrl-computing
1. Ở đây $d = \frac{1}{k}$ và $d^2 b = \frac{1}{k}$. Mỗi số hạng trong $k$ số hạng có $u = v$ bằng $1 - \frac{1}{k}$, và mỗi số hạng trong $k(k-1)$ số hạng khác bằng $\frac{1}{k}$. Vậy $\sigma(A, B) = (k - 1) + (k - 1) = 2(k-1)$.
2. Với $\frac{\varepsilon^5}{4} \ge 0.02$, tức là $\varepsilon \ge 0.08^{1/5} \approx 0.603$.
3. Tính chính quy không phụ thuộc vào thứ tự của hai tập, vì $d(X, Y) = d(Y, X)$. Vậy một cặp đạt là chính quy theo cả hai thứ tự. Nếu $(X, Y)$ là một nhân chứng cho $(V_i, V_j)$ thì $(Y, X)$ là một nhân chứng cho $(V_j, V_i)$, với cùng phần năng lượng tăng thêm.
:::

## Bài tập

::: solution exr:szrl-three-densities
Mỗi đỉnh có 3 đỉnh kề, nên $d(V, V) = \frac{24}{64} = \frac{3}{8}$. Giữa $A$ và $B$ có các cạnh $15$, $26$, $37$, $48$ (hiệu bằng 4), $45$ và $18$ (hiệu bằng $\pm 1$ modulo 8). Vậy $d(A, B) = \frac{6}{16} = \frac{3}{8}$. Bốn cặp $15$, $18$, $45$, $48$ đều là cạnh, nên $d(\{1, 4\}, \{5, 8\}) = 1$.

Hai tập nhỏ chứa một nửa số đỉnh của $A$ và của $B$, và hai mật độ khác nhau $\frac{5}{8}$. Vậy ta cần $\varepsilon \le \frac{1}{2}$ cho kích thước và $\varepsilon < \frac{5}{8}$ cho hiệu. Cặp này là một nhân chứng với mọi $\varepsilon \le \frac{1}{2}$.
:::

::: solution exr:szrl-complement
1. Với $X$ và $Y$ rời nhau, mỗi cặp trong $\lvert X \rvert \lvert Y \rvert$ cặp là một cạnh của đúng một trong hai đồ thị. Vậy mật độ trong đồ thị bù là $\bar d(X, Y) = 1 - d(X, Y)$. Khi đó $\lvert \bar d(X, Y) - \bar d(A, B) \rvert = \lvert d(X, Y) - d(A, B) \rvert$ với mọi $X \subseteq A$ và $Y \subseteq B$, và ta phải kiểm tra cùng những tập đó.
2. Cho $V = \{1, 2\}$, và cho $G$ không có cạnh nào. Mọi mật độ đều bằng 0, nên $(V, V)$ là $\varepsilon$-chính quy với mỗi $\varepsilon > 0$. Đồ thị bù là $K_2$ với $d(V, V) = \frac{2}{4} = \frac{1}{2}$. Với $X = Y = \{1\}$, mật độ bằng 0. Vậy trong đồ thị bù, $(V, V)$ không $\varepsilon$-chính quy với bất kỳ $\varepsilon < \frac{1}{2}$ nào. Lý do là các cặp $(v, v)$ không phải là cạnh trong đồ thị nào trong hai đồ thị này.
:::

::: solution exr:szrl-single-vertices
Mỗi trọng số là $\frac{1}{n^2}$, và mỗi mật độ là 1 với một cạnh và 0 trong trường hợp khác. Có $2m$ cặp có thứ tự là cạnh, nên năng lượng là $\frac{2m}{n^2}$. Phân hoạch thành các đỉnh đơn lẻ mịn hơn mọi phân hoạch, nên theo @lem:szrl-energy-pair, không năng lượng nào lớn hơn.

Với chu trình 4 đỉnh, $\frac{2m}{n^2} = \frac{8}{16} = \frac{1}{2}$. Phân hoạch có một phần có mật độ $\frac{1}{2}$ và năng lượng $\frac{1}{4}$. Với hai cặp đỉnh đối nhau, các mật độ là $0, 1, 1, 0$, và năng lượng là $\frac{1}{4} \cdot 2 = \frac{1}{2}$. Phân hoạch thành các đỉnh đơn lẻ cũng có năng lượng $\frac{1}{2}$.
:::

::: solution exr:szrl-sparse-pair
Cho $X \subseteq A$ và $Y \subseteq B$ với $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ và $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$. Khi đó
$$ 0 \le d(X, Y) \le \frac{e(A, B)}{\lvert X \rvert \, \lvert Y \rvert} \le \frac{d(A, B)}{\varepsilon^2} \le \varepsilon . $$
Ta cũng có $0 \le d(A, B) \le \varepsilon^3 \le \varepsilon$. Hai số trong $[0, \varepsilon]$ khác nhau không quá $\varepsilon$.

Khi $d(A, B) \ge 1 - \varepsilon^3$, ta đếm các cặp $(x, y)$ không phải là cạnh. Tỉ lệ của chúng là $1 - d(A, B) \le \varepsilon^3$ với $(A, B)$ và là $1 - d(X, Y)$ với $(X, Y)$. Cùng lập luận đó cho thấy cả hai tỉ lệ đều nằm trong $[0, \varepsilon]$.
:::

::: solution exr:szrl-slicing-constants
1. Ta có $d(A, B) = \rho^2 = \frac{1}{64} = \varepsilon^3$. Theo @exr:szrl-sparse-pair, cặp này là $\frac{1}{4}$-chính quy.
2. Tập $A_0$ chứa $\frac{1}{8} \cdot 2 = \frac{1}{4}$ số đỉnh của $A'$, và $B_0$ chứa một phần tư số đỉnh của $B'$. Vậy $d(A', B') = \frac{1}{16}$. Cặp $(A_0, B_0)$ có mật độ 1 và đủ lớn với $\varepsilon = \frac{1}{4}$. Vì $1 - \frac{1}{16} > \frac{1}{4}$, nó là một nhân chứng. Bổ đề với $\alpha = \frac{1}{2}$ chỉ bảo đảm rằng $(A', B')$ là $\frac{1}{2}$-chính quy. Vậy tham số buộc phải kém đi.
3. Đặt $\rho = \varepsilon^{3/2} = s^{-3}$, và cho $\lvert A \rvert = \lvert B \rvert$ là một số sao cho $\rho \lvert A \rvert$ và $\alpha \lvert A \rvert$ là số nguyên. Mật độ là $\rho^2 = \varepsilon^3$, nên $(A, B)$ là $\varepsilon$-chính quy. Cho $A' \supseteq A_0$ và $B' \supseteq B_0$ chiếm tỉ lệ $\alpha$. Khi đó $A_0$ chiếm tỉ lệ $t = \frac{\rho}{\alpha} = \frac{\varepsilon^{3/2}}{\alpha} \le \sqrt{\varepsilon} \le \frac{1}{2}$ trong $A'$, và điều đó cũng đúng với $B_0$ trong $B'$. Các mật độ là $d(A_0, B_0) = 1$ và $d(A', B') = t^2$. Chúng khác nhau $1 - t^2 \ge \frac{3}{4} > t$. Vậy $(A', B')$ không $t$-chính quy. Ta không thể thay số $\varepsilon' = \frac{\varepsilon}{\alpha}$ của bổ đề bằng $\frac{\varepsilon^{3/2}}{\alpha}$.
:::

::: solution exr:szrl-random-pair
1. Cho $X \subseteq A$ và $Y \subseteq B$ có ít nhất $\varepsilon k$ đỉnh mỗi tập. Khi đó $d(X, Y)$ là trung bình của $N = \lvert X \rvert \lvert Y \rvert \ge \varepsilon^2 k^2$ biến ngẫu nhiên độc lập có giá trị 0 và 1 và có kỳ vọng $p$. Theo @thm:hoeffding,
$$ P \Big( \lvert d(X, Y) - p \rvert > \frac{\varepsilon}{2} \Big) \le 2 \exp \Big( -2N \cdot \frac{\varepsilon^2}{4} \Big) \le 2 e^{-\varepsilon^4 k^2/2} . $$
Có không quá $2^k \cdot 2^k = 4^k$ cặp $(X, Y)$, và $(A, B)$ là một trong số đó. Vậy với xác suất ít nhất $1 - 2 \cdot 4^k e^{-\varepsilon^4 k^2/2}$, mọi mật độ này đều nằm giữa $p - \frac{\varepsilon}{2}$ và $p + \frac{\varepsilon}{2}$. Khi đó hai mật độ bất kỳ trong số chúng khác nhau không quá $\varepsilon$, và $(A, B)$ là $\varepsilon$-chính quy.
2. Ở đây $\frac{\varepsilon^4 k^2}{2} = \frac{10^{-4} \cdot 7.84 \cdot 10^8}{2} = 39\,200$, và $k \log 4 < 28\,000 \cdot 1.3863 < 38\,817$. Xác suất thất bại không quá $2 e^{-383}$, nhỏ hơn $0.01$ rất nhiều.
:::

::: solution exr:szrl-variance
1. Cặp $(u, v)$ nằm trong $V_i \times V_j$ với xác suất $w_{ij} = \lvert V_i \rvert \lvert V_j \rvert / n^2$. Vậy $\mathbb{E}[Z_{\mathcal{P}}] = \sum_{i,j} w_{ij} \, d(V_i, V_j) = d(V, V)$ theo @eq:szrl-density-mean, và $\mathbb{E}[Z_{\mathcal{P}}^2] = q(\mathcal{P})$. Phương sai là $\mathbb{E}[Z^2] - \mathbb{E}[Z]^2$.
2. Chia @eq:szrl-energy-pair cho $n^2$ và cộng theo tất cả các cặp phần của $\mathcal{P}$. Kết quả là $q(\mathcal{Q}) = q(\mathcal{P}) + \mathbb{E}[(Z_{\mathcal{Q}} - Z_{\mathcal{P}})^2]$. Trừ $d(V, V)^2$ ở cả hai vế và dùng phần 1.
3. Ta có $\frac{2m}{n^2} = d(V, V) = \mathbb{E}[Z_{\mathcal{P}}]$, nên $\frac{2m}{n^2} - q(\mathcal{P}) = \mathbb{E}[Z_{\mathcal{P}} (1 - Z_{\mathcal{P}})]$. Mọi giá trị của $Z_{\mathcal{P}}$ đều nằm trong $[0, 1]$, nên số này bằng 0 khi và chỉ khi mỗi mật độ $d(V_i, V_j)$ là 0 hoặc 1. Mật độ $d(V_i, V_i)$ nhỏ hơn 1, vì các cặp $(v, v)$ không phải là cạnh. Vậy bên trong các phần không có cạnh nào, và giữa hai phần khác nhau thì có tất cả các cạnh hoặc không có cạnh nào. Đồ thị $G$ thu được từ một đồ thị trên tập các phần khi ta thay mỗi đỉnh bằng một tập độc lập.
:::

::: solution exr:szrl-unequal-parts
1. Một cặp gồm hai đỉnh đơn lẻ là $\varepsilon$-chính quy với mỗi $\varepsilon > 0$. Các cặp có thứ tự khác đều chứa $W$. Có $1 + 2(k-1) = 2k - 1$ cặp như thế. Với $k \ge \frac{2}{\varepsilon}$, ta có $2k - 1 < 2k \le \varepsilon k^2$.
2. Đặt $w = \lvert W \rvert = n - (k - 1) \ge \frac{3n}{4}$, và gọi $W_1$ và $W_2$ là các phần của $W$ nằm trong hai bản sao. Mỗi bản sao có $\frac{n}{2}$ đỉnh, nên $\lvert W_1 \rvert \ge w - \frac{n}{2} \ge w - \frac{2}{3} w = \frac{w}{3}$, và tương tự $\lvert W_2 \rvert \ge \frac{w}{3}$. Không có cạnh nào giữa $W_1$ và $W_2$, nên $d(W_1, W_2) = 0$. Mặt khác,
$$ d(W, W) = \frac{\lvert W_1 \rvert^2 + \lvert W_2 \rvert^2 - w}{w^2} \ge \frac{1}{2} - \frac{1}{w} \ge \frac{1}{2} - \frac{1}{30} = \frac{7}{15} > \frac{1}{3} . $$
Vậy $(W, W)$ không $\frac{1}{3}$-chính quy. Trọng số của nó là $\frac{w^2}{n^2} \ge \frac{9}{16} > \frac{1}{3}$, nên $\mathcal{P}$ không $\frac{1}{3}$-chính quy.

Một phép đếm các cặp sẽ chấp nhận phân hoạch này với $k$ lớn, dù nó không cho biết gì về phần $W$ có nhiều đỉnh. Với các phần có kích thước khác nhau, các trọng số là cần thiết. Trong một phân hoạch cân bằng, mọi cặp đều có trọng số gần như nhau, và một phép đếm là đủ.
:::

::: solution exr:szrl-sparse-graphs
1. Nếu $2m \le \varepsilon^3 n^2$ thì $d(V, V) \le \varepsilon^3$. Theo @exr:szrl-sparse-pair, cặp $(V, V)$ là $\varepsilon$-chính quy, và nó là cặp duy nhất của phân hoạch $\{V\}$. Với $m \le n^{1.9}$, ta có $\frac{2m}{n^2} \le 2 n^{-0.1}$, và số này không quá $\varepsilon^3$ nếu $n^{0.1} \ge \frac{2}{\varepsilon^3}$.
2. Với $n \ge k$, mỗi phần có ít nhất $\lfloor \frac{n}{k} \rfloor \ge \frac{n}{2k}$ đỉnh. Vậy mật độ của mỗi cặp gồm hai phần khác nhau không quá
$$ \frac{m}{(n/2k)^2} \le 4k^2 \, n^{-0.1} . $$
Với $k$ và $\delta$ cố định và $n$ lớn, số này nhỏ hơn $\delta$, nên đồ thị rút gọn không có cạnh. Bổ đề chỉ cho ta biết rằng đồ thị có ít cạnh, điều mà ta đã biết từ trước. Các mật độ không cho thấy cấu trúc của một đồ thị có $o(n^2)$ cạnh.
:::

::: solution exr:szrl-four-cycles
1. Gọi $c(u, v)$ là số đỉnh kề chung và $d(w)$ là bậc. Theo @eq:szrl-hom-c4 và hai lần dùng bất đẳng thức Cauchy-Schwarz,
$$ \begin{aligned} \hom(C_4, G) = \sum_{u, v} c(u, v)^2 &\ge \frac{1}{n^2} \Big( \sum_{u, v} c(u, v) \Big)^2 = \frac{1}{n^2} \Big( \sum_w d(w)^2 \Big)^2 \\ &\ge \frac{1}{n^2} \Big( \frac{(2m)^2}{n} \Big)^2 = \frac{(d n^2)^4}{n^4} = d^4 n^4 . \end{aligned} $$
2. Một ánh xạ $u, x, v, y$ được đếm trong $\hom(C_4, G)$ mà không đơn ánh thì có $u = v$ hoặc $x = y$, vì hai đỉnh kề nhau có ảnh khác nhau. Khi $u = v$, có không quá $n$ cách chọn cho mỗi đỉnh $u$, $x$ và $y$, nên có không quá $n^3$ ánh xạ. Điều đó cũng đúng khi $x = y$. Vậy có ít nhất $d^4 n^4 - 2n^3$ ánh xạ là đơn ánh.
3. Ở đây $d = \frac{5000}{10^4} = \frac{1}{2}$. Có ít nhất $\frac{10^8}{16} - 2 \cdot 10^6 = 4\,250\,000$ chu trình 4 đỉnh có nhãn. Mỗi chu trình 4 đỉnh được đếm 8 lần, nên có ít nhất $531\,250$ chu trình. Trong $K_{50,50}$, một chu trình 4 đỉnh được xác định bởi hai đỉnh ở mỗi phía. Có $\binom{50}{2}^2 = 1225^2 = 1\,500\,625$ chu trình như vậy.
:::

::: solution exr:szrl-paley-17
1. Các số chính phương khác 0 là $1, 2, 4, 8, 9, 13, 15, 16$. Bậc là 8. Theo @thm:srg-paley, hai đỉnh kề nhau có $\frac{17 - 5}{4} = 3$ đỉnh kề chung, và các cặp khác có $\frac{17 - 1}{4} = 4$. Với $u$ cố định, có một đỉnh $v = u$, 8 đỉnh kề và 8 đỉnh khác. Vậy $\hom(C_4, P(17)) = 17 \cdot (8^2 + 8 \cdot 3^2 + 8 \cdot 4^2) = 17 \cdot 264 = 4488$.
2. Các trị riêng là $8$, một lần, và $\frac{-1 \pm \sqrt{17}}{2}$, mỗi số tám lần. Bình phương của hai số cuối là $\frac{9 \mp \sqrt{17}}{2}$, và các lũy thừa bậc bốn của chúng có tổng $\frac{2(81 + 17)}{4} = 49$. Tổng của tất cả các lũy thừa bậc bốn là $8^4 + 8 \cdot 49 = 4096 + 392 = 4488$.
3. Các trị riêng là $\frac{n-1}{2}$, một lần, và $\frac{-1 \pm \sqrt{n}}{2}$, mỗi số với bội $\frac{n-1}{2}$. Bình phương của hai số cuối là $\frac{n + 1 \mp 2 \sqrt{n}}{4}$, và các lũy thừa bậc bốn của chúng có tổng
$$ \frac{2 \big( (n+1)^2 + 4n \big)}{16} = \frac{n^2 + 6n + 1}{8} . $$
Nhân với $\frac{n-1}{2}$ rồi cộng thêm $\left( \frac{n-1}{2} \right)^4$. Với $n = 17$, kết quả là $4096 + \frac{16 \cdot 392}{16} = 4488$.
4. Có $\frac{17 \cdot 8}{2} = 68$ cạnh, mỗi cạnh nằm trong 3 tam giác, và mỗi tam giác có 3 cạnh. Vậy có 68 tam giác. Con số từ (b) là $\frac{4913}{48} \approx 102$. Với $n$ nhỏ như vậy, sai số $o(n^3)$ vẫn còn lớn. Số tam giác chính xác của $P(n)$ là $\frac{1}{3} \cdot \frac{n(n-1)}{4} \cdot \frac{n-5}{4} = \frac{n(n-1)(n-5)}{48}$, và thương của nó với $\frac{n^3}{48}$ dần tới 1.
:::

::: solution exr:szrl-wrong-eigenvalues
1. Mỗi bậc là $\frac{n}{2} - 1$, nên $2e(G_n) = \frac{n^2}{2} - n$.

(a) sai: cho $X$ và $Y$ là các tập đỉnh của hai bản sao. Khi đó $e(X, Y) = 0$, còn $p \lvert X \rvert \lvert Y \rvert = \frac{n^2}{8}$.

(d) sai: hai đỉnh thuộc hai bản sao khác nhau không có đỉnh kề chung. Có $\frac{n^2}{2}$ cặp có thứ tự như vậy, và mỗi cặp đóng góp $\frac{n}{4}$. Vậy tổng ít nhất là $\frac{n^3}{8}$.

(e) sai: các trị riêng của $K_s$ là $s - 1$, một lần, và $-1$. Vậy $\lambda_1 = \lambda_2 = \frac{n}{2} - 1$. Điều kiện thứ nhất của (e) đúng, nhưng $\lambda_2$ không phải là $o(n)$.

(c) sai: tổng các lũy thừa bậc bốn là $2 \left( \frac{n}{2} - 1 \right)^4 + (n - 2) = \frac{n^4}{8} + o(n^4)$, còn (c) đòi hỏi $\frac{n^4}{16}$.

2. Đặt $s = \frac{n}{3}$. Ta tìm các vectơ riêng không đổi trên mỗi phần, với các giá trị $x_1, x_2, x_3$. Tại một đỉnh của phần 1, ma trận cho $s (x_2 + x_3)$. Với $x = (1, 1, 1)$, trị riêng là $2s = \frac{2n}{3}$. Với mỗi $x$ khác 0 có $x_1 + x_2 + x_3 = 0$, trị riêng là $-s = -\frac{n}{3}$, và các vectơ này tạo thành một không gian có số chiều 2. Các trị riêng còn lại, có $n - 3$ số, đều bằng 0, với các vectơ có tổng bằng 0 trên mỗi phần. Vậy $\lambda_2 = 0$ với $n > 3$. Mật độ là đúng, vì $2 e(T_n) = n \cdot \frac{2n}{3}$. Nhưng khi $X = Y$ là một phần, ta có $e(X, Y) = 0$ và $\frac{2}{3} \lvert X \rvert \lvert Y \rvert = \frac{2 n^2}{27}$. Vậy các đồ thị này không tựa ngẫu nhiên. Trong (e), ta phải xét các giá trị tuyệt đối, và $\lvert \lambda_n \rvert = \frac{n}{3}$ không phải là $o(n)$. Tổng các lũy thừa bậc bốn là $\frac{16 + 1 + 1}{81} n^4$, lớn hơn $\frac{16}{81} n^4$ của (c).
:::

::: solution exr:szrl-compute-energy
Lập danh sách các nhóm ẩn từ kết quả thứ hai của `Hidden`, và tính năng lượng của nó. Sau đó bắt đầu với danh sách gồm một phần chứa tất cả các đỉnh, và in ra số phần và năng lượng trước mỗi lần gọi `Greedy`.

1. Mật độ là $0.4257$, và các nhóm ẩn có năng lượng $0.2653$. Các bước cho kết quả sau:

| bước | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| số phần | 1 | 4 | 5 | 7 | 9 | 11 | 13 |
| năng lượng | 0.1812 | 0.2164 | 0.2360 | 0.2521 | 0.2551 | 0.2608 | 0.2641 |

Sau ba bước, năng lượng đã đạt $\frac{0.2521 - 0.1812}{0.2653 - 0.1812} \approx 84$ phần trăm của mức tăng có thể có. Khi đó bốn phần lớn nhất có 60, 56, 56 và 34 đỉnh.

2. Với một nhóm có xác suất $0.5$, mật độ là $0.5032$, và các năng lượng là:

| bước | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| số phần | 1 | 4 | 6 | 8 | 10 | 12 | 14 |
| năng lượng | 0.2532 | 0.2550 | 0.2559 | 0.2566 | 0.2575 | 0.2582 | 0.2589 |

Năng lượng tăng ít hơn $0.002$ trong mỗi bước, ngay từ bước đầu tiên. Trong phần 1, bước đầu tiên cho $0.035$. Chương trình vẫn tìm được chỗ để cắt, vì $\eta = 0.02$ hơi nhỏ với một đồ thị ngẫu nhiên có 240 đỉnh. Với cặp $(V, V)$, thương $\sigma(V, V) / n^3$ là $0.0240$. Với $\eta = 0.03$, cặp này vượt qua phép kiểm tra, và phân hoạch vẫn chỉ có một phần.
:::

::: solution exr:szrl-lean-energy
Mathlib định nghĩa `P.energy G` là tổng của $d(A, B)^2$ trên các cặp có thứ tự gồm hai phần *khác nhau*, chia cho bình phương của số phần. Vậy các cặp $(V_i, V_i)$ không có mặt, và mọi cặp đều có cùng trọng số. Điều này phù hợp với các phân hoạch cân bằng. Bất đẳng thức cần chứng minh là `Finpartition.energy_le_one`.

Với năng lượng của bài, ta thay mỗi bình phương bằng cận trên 1 của nó rồi cộng các trọng số.

```lean
import Mathlib

open Finset

variable {V : Type*} [DecidableEq V] [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
  (P : Finpartition (univ : Finset V))

/-- The energy of Mathlib is at most 1. -/
example : P.energy G ≤ 1 := P.energy_le_one G

/-- The energy of the text, with the weights `|A| |B| / n²`. -/
def textEnergy : ℚ :=
  ∑ A ∈ P.parts, ∑ B ∈ P.parts,
    (#A * #B / (Fintype.card V : ℚ) ^ 2) * G.edgeDensity A B ^ 2

theorem textEnergy_le_one [Nonempty V] : textEnergy G P ≤ 1 := by
  have hn : (Fintype.card V : ℚ) ≠ 0 := by
    exact_mod_cast Fintype.card_ne_zero
  have hsum : ∑ A ∈ P.parts, (#A : ℚ) = Fintype.card V := by
    rw [← Finset.card_univ]
    exact_mod_cast P.sum_card_parts
  calc textEnergy G P
      ≤ ∑ A ∈ P.parts, ∑ B ∈ P.parts, (#A * #B / (Fintype.card V : ℚ) ^ 2) := by
        refine sum_le_sum fun A _ => sum_le_sum fun B _ => ?_
        refine mul_le_of_le_one_right (by positivity) ?_
        exact pow_le_one₀ (G.edgeDensity_nonneg A B) (G.edgeDensity_le_one A B)
    _ = (∑ A ∈ P.parts, (#A : ℚ)) * (∑ B ∈ P.parts, (#B : ℚ)) /
          (Fintype.card V : ℚ) ^ 2 := by
        rw [sum_mul_sum, sum_div]
        exact sum_congr rfl fun A _ => (sum_div _ _ _).symm
    _ = 1 := by
        rw [hsum]
        field_simp
```
:::

::: solution exr:szrl-several-graphs
1. Gọi $q_t$ là năng lượng đối với đồ thị $G_t$, và đặt $Q(\mathcal{P}) = q_1(\mathcal{P}) + \dots + q_r(\mathcal{P})$. Khi đó $0 \le Q(\mathcal{P}) \le r$. Bắt đầu với $\{V\}$. Nếu phân hoạch $\mathcal{P}$ không $\varepsilon$-chính quy với một $G_t$ nào đó, lấy phân hoạch mịn hơn của @lem:szrl-energy-boost cho đồ thị này. Năng lượng $q_t$ tăng hơn $\varepsilon^5$, và các năng lượng khác không giảm, theo @lem:szrl-energy-pair. Vậy $Q$ tăng hơn $\varepsilon^5$, và có không quá $S = \lfloor r \varepsilon^{-5} \rfloor$ bước. Cuối cùng, phân hoạch là $\varepsilon$-chính quy với mọi $G_t$. Với $k_0 = 1$ và $k_{s+1} = k_s 2^{k_s + 1}$, số phần không quá $M(\varepsilon, r) = k_S$. Cận của số bước bằng $r$ lần cận cho một đồ thị.
2. Cho $n = 2\ell$ là số chẵn, cho $V$ được chia thành $\ell$ cặp đỉnh cố định, và nối mỗi hai đỉnh với xác suất $\frac{1}{2}$, mọi lựa chọn đều độc lập với nhau.

*Phân hoạch có một phần.* Theo @ex:szrl-random-graph với $\eta = \frac{1}{200}$, với một xác suất dần tới 1, mọi số $e(X, Y)$ khác $\frac{1}{2} \lvert X \rvert \lvert Y \rvert$ không quá $\left( \frac{1}{200} + \frac{1}{n} \right) n^2$. Với $\lvert X \rvert, \lvert Y \rvert \ge \frac{n}{4}$, mật độ $d(X, Y)$ khác $\frac{1}{2}$ không quá $16 \left( \frac{1}{200} + \frac{1}{n} \right)$, và $d(V, V)$ khác $\frac{1}{2}$ không quá $\frac{1}{200} + \frac{1}{n}$. Tổng của hai cận này là $\frac{17}{200} + \frac{17}{n} < \frac{1}{4}$ với $n$ lớn. Vậy $\{V\}$ là $\frac{1}{4}$-chính quy.

*Phân hoạch thành các cặp.* Cho $A \ne B$ là hai trong số các cặp đỉnh. Với $\varepsilon = \frac{1}{4}$, các đỉnh đơn lẻ đã đủ lớn để làm các tập $X$ và $Y$. Nếu bốn cạnh có thể có không cùng có mặt và cũng không cùng vắng mặt, thì có một cặp $(X, Y)$ có mật độ 0 và một cặp $(X, Y)$ khác có mật độ 1. Một trong hai mật độ đó khác $d(A, B)$ ít nhất $\frac{1}{2}$. Vậy $(A, B)$ là $\frac{1}{4}$-chính quy với xác suất chỉ bằng $\frac{2}{16} = \frac{1}{8}$. Gọi $N = \binom{\ell}{2}$ là số các cặp không có thứ tự $\{A, B\}$. Kỳ vọng của số cặp chính quy là $\frac{N}{8}$. Theo bất đẳng thức Markov, xác suất để ít nhất $\frac{N}{2}$ cặp trong số đó là chính quy không quá $\frac{1}{4}$. Vậy với xác suất ít nhất $\frac{3}{4}$, có nhiều hơn $\frac{N}{2}$ cặp không chính quy. Tổng trọng số của chúng, tính theo cả hai thứ tự, lớn hơn
$$ 2 \cdot \frac{N}{2} \cdot \frac{4}{n^2} = \frac{\ell (\ell - 1)}{2} \cdot \frac{1}{\ell^2} = \frac{1}{2} \Big( 1 - \frac{1}{\ell} \Big) \ge \frac{1}{4} $$
với $\ell \ge 2$. Với $n$ lớn, cả hai biến cố cùng xảy ra với một xác suất dương, nên có một đồ thị $G_1$ có cả hai tính chất.

Cho $G_2$ là đồ thị không có cạnh nào trên cùng các đỉnh đó. Mọi phân hoạch đều chính quy với $G_2$. Vậy ta được phép lấy phân hoạch $\{V\}$ cho $G_1$ và phân hoạch thành các cặp cho $G_2$, nhưng phân hoạch mịn chung của chúng không $\frac{1}{4}$-chính quy với $G_1$.
:::

::: solution exr:szrl-equitable-refinement
1. Cho $n \ge k_0$. Viết các đỉnh thành một dãy, hết phần này đến phần khác của $\mathcal{A}$, và cắt dãy thành $k_0$ đoạn như trong chứng minh của @lem:szrl-equalize. Một đoạn không nằm trọn trong một phần của $\mathcal{A}$ chứa một chỗ mà một phần mới bắt đầu, và có không quá $m_0 - 1$ chỗ như thế. Vậy có ít hơn $m_0 \le \varepsilon k_0$ đoạn như vậy.
2. Cho $\mathcal{P}_s$ là một phân hoạch cân bằng với $k = k_s \le n$ phần, và giả sử trong các cặp phần có thứ tự, có nhiều hơn $\varepsilon k^2$ cặp không $\varepsilon$-chính quy. Như trong chứng minh của @thm:szrl-equitable, tổng trọng số của chúng lớn hơn $\frac{\varepsilon}{4}$, và @lem:szrl-energy-boost cho một phân hoạch mịn hơn với không quá $k \, 2^{k+1}$ phần và với năng lượng tăng thêm hơn $\frac{\varepsilon^5}{4}$. Gọi $\mathcal{Q}$ là phân hoạch mịn chung của phân hoạch này và $\mathcal{A}$. Theo @lem:szrl-energy-pair, năng lượng không giảm. Số phần không quá $\ell = m_0 \, k \, 2^{k+1}$.
3. Đặt $c = \lceil 32 \varepsilon^{-5} \rceil$, $k_{s+1} = c \, m_0 \, k_s \, 2^{k_s + 1}$, $S = \lfloor 8 \varepsilon^{-5} \rfloor$ và $M = k_S$. Cho $n \ge M$. Bắt đầu với phân hoạch của phần 1. Nếu trong các cặp phần có thứ tự của $\mathcal{P}_s$ có nhiều hơn $\varepsilon k_s^2$ cặp không chính quy và $s < S$, ta áp dụng @lem:szrl-equalize cho $\mathcal{Q}$ với $K = k_{s+1} = c \ell \le M \le n$. Phân hoạch mới $\mathcal{P}_{s+1}$ là cân bằng, và như trong bài,
$$ q(\mathcal{P}_{s+1}) > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4} - \frac{4}{c} \ge q(\mathcal{P}_s) + \frac{\varepsilon^5}{8} . $$
Theo chứng minh của bổ đề, có ít hơn $\ell$ phần của $\mathcal{P}_{s+1}$ không nằm trọn trong một phần của $\mathcal{Q}$. Mỗi phần còn lại nằm trọn trong một phần của $\mathcal{A}$. Và $\ell = \frac{K}{c} \le \frac{\varepsilon^5}{32} K \le \varepsilon K$. Vậy mỗi phân hoạch $\mathcal{P}_s$ có tính chất về $\mathcal{A}$. Nếu quá trình không dừng ở một $s \le S$ nào đó thì sẽ có một phân hoạch mịn hơn $\mathcal{P}_S$ với năng lượng lớn hơn $S \frac{\varepsilon^5}{8} + \frac{\varepsilon^5}{4} > 1$, và điều này là không thể. Vậy quá trình dừng, với không quá $M$ phần.
:::

::: solution exr:szrl-half-graph-count
1. Đặt $\varepsilon = \frac{1}{16}$. Theo chứng minh của @prop:szrl-half-graph,
$$ \lvert I \rvert > n - 4 \varepsilon n - k = \frac{3n}{4} - k \ge \frac{3n}{4} - \frac{n}{8} = \frac{5n}{8} , $$
và điều đó cũng đúng với $J$. Cả hai đều là tập con của $\{1, \dots, n\}$, nên $\lvert I \cap J \rvert > \frac{5n}{4} - n = \frac{n}{4}$. Với mỗi $x \in I \cap J$, gọi $P$ là phần chứa $a_x$ và $Q$ là phần chứa $b_x$. Chứng minh đó cho thấy $(P, Q)$ không $\frac{1}{16}$-chính quy. Mọi $x$ có cùng cặp $(P, Q)$ đều thỏa mãn $a_x \in P$, nên có không quá $\lvert P \rvert$ số như thế. Phân hoạch là cân bằng, nên $\lvert P \rvert \le \frac{2n}{k} + 1 \le \frac{2n}{k} + \frac{n}{8k} = \frac{17n}{8k}$. Vậy số các cặp $(P, Q)$ khác nhau lớn hơn
$$ \frac{n}{4} \cdot \frac{8k}{17n} = \frac{2k}{17} > \frac{k}{9} . $$
2. Đặt $r = \frac{k}{2}$ và chia $\{1, \dots, n\}$ thành $r$ đoạn $T_1, \dots, T_r$, mỗi đoạn có $\frac{n}{r}$ số, theo thứ tự tăng dần. Đặt $A_i = \{a_x : x \in T_i\}$ và $B_i = \{b_x : x \in T_i\}$. Đây là $k$ phần có cùng kích thước. Các cặp gồm hai tập $A_i, A_j$ hoặc hai tập $B_i, B_j$ không có cạnh nào. Với $i < j$, cặp $(A_i, B_j)$ có tất cả các cạnh, và với $i > j$, nó không có cạnh nào. Mọi cặp này đều $\varepsilon$-chính quy với mỗi $\varepsilon > 0$. Còn lại $r$ cặp $(A_i, B_i)$, tính theo cả hai thứ tự là $k$ cặp có thứ tự.
3. Lấy các đoạn $T_i$ có độ dài hơn kém nhau không quá 1. Trong các cặp phần có thứ tự, mọi cặp không chính quy đều nằm trong $k$ cặp $(A_i, B_i)$ và $(B_i, A_i)$, và với $n$ lớn, tổng trọng số của $k$ cặp này gần bằng $k \cdot \frac{1}{k^2} = \frac{1}{k}$. Vậy phân hoạch là $\varepsilon$-chính quy nếu $k > \frac{1}{\varepsilon}$ và $n$ lớn. Số chẵn nhỏ nhất $k > \frac{1}{\varepsilon}$ không quá $\frac{1}{\varepsilon} + 2$. Số này nhỏ hơn rất nhiều so với tháp của @prop:szrl-tower. Đồ thị nửa cho thấy không thể tránh được các cặp không chính quy, nhưng không cho thấy rằng cần nhiều phần.
:::

::: solution exr:szrl-bipartite
Đặt $d_n = d(A_n, B_n) = p + o(1)$.

*(a) kéo theo (b).* Tổng của tất cả các $c(u, v)^2$ là số các bộ bốn $(u, v, x, y)$ với $u, v \in A_n$, $x, y \in B_n$ mà $ux$, $vx$, $uy$ và $vy$ đều là cạnh. Gọi $\delta_n n^2$ là giá trị lớn nhất trong (a). Như trong chứng minh của @thm:szrl-quasirandom, ta thay lần lượt từng điều kiện trong bốn điều kiện bằng thừa số $p$. Khi hai đỉnh kia được cố định, mỗi lần thay làm tổng thay đổi không quá $\delta_n n^2$, và có $n^2$ cách chọn cho hai đỉnh này. Vậy tổng không quá $p^4 n^4 + 4 \delta_n n^4$.

*(b) kéo theo (c).* Với $y \in B_n$, gọi $d(y)$ là bậc của nó. Khi đó
$$ \sum_{u, v} c(u, v) = \sum_{y \in B_n} d(y)^2 \ge \frac{1}{n} \, e(A_n, B_n)^2 = p^2 n^3 + o(n^3) . $$
Cùng với (b), ta suy ra
$$ \sum_{u, v} \big( c(u, v) - p^2 n \big)^2 \le p^4 n^4 - 2 p^2 n \cdot p^2 n^3 + p^4 n^4 + o(n^4) = o(n^4) . $$
Có $n^2$ cặp $(u, v)$, và bất đẳng thức Cauchy-Schwarz cho (c).

*(c) kéo theo (d).* Ta có $\sigma(A_n, B_n) \le \sum_{u, v} \lvert c(u, v) - p^2 n \rvert + n^2 \cdot \lvert p^2 - d_n^2 \rvert \, n = o(n^3)$. Vậy với $\varepsilon$ cố định, $0 < \varepsilon \le 1$, và $n$ lớn, số này không quá $\frac{\varepsilon^5}{4} n^3$. Theo phần 1 của @prop:szrl-codegree-test, cặp này là $\varepsilon$-chính quy. Với $\varepsilon > 1$, mọi cặp đều $\varepsilon$-chính quy.

*(d) kéo theo (a).* Cho $0 < \varepsilon \le 1$, và cho $n$ lớn đến mức cặp này là $\varepsilon$-chính quy. Cho $X \subseteq A_n$ và $Y \subseteq B_n$. Nếu cả hai tập có ít nhất $\varepsilon n$ đỉnh thì $e(X, Y)$ và $d_n \lvert X \rvert \lvert Y \rvert$ khác nhau không quá $\varepsilon \lvert X \rvert \lvert Y \rvert \le \varepsilon n^2$. Nếu có một tập nhỏ hơn mức đó thì cả hai số đều nằm giữa 0 và $\varepsilon n^2$. Vậy giá trị trong (a) không quá $\varepsilon n^2 + \lvert d_n - p \rvert n^2 \le 2 \varepsilon n^2$ với $n$ lớn. Điều này đúng với mỗi $\varepsilon$, nên giá trị đó là $o(n^2)$.
:::

::: solution exr:szrl-common-neighbors
1. Một đỉnh $y \in B$ là đỉnh kề chung của $\lvert N(y) \cap A \rvert^2$ cặp có thứ tự $(u, v)$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \sum_{u, v \in A} c(u, v) = \sum_{y \in B} \lvert N(y) \cap A \rvert^2 \ge \frac{1}{b} \, e(A, B)^2 = \frac{(dab)^2}{b} = d^2 a^2 b . $$
2. Gọi $S^+$ là tổng của các số dương trong tất cả các số $c(u, v) - d^2 b$, và $S^-$ là tổng các giá trị tuyệt đối của các số âm. Mỗi cặp có $c(u, v) \le (d^2 + \theta) b$ đóng góp không quá $\theta b$ vào $S^+$. Có không quá $\theta a^2$ cặp khác, và mỗi cặp đó đóng góp không quá $b$. Vậy $S^+ \le 2 \theta a^2 b$. Theo phần 1, $S^- \le S^+$. Vậy $\sigma(A, B) = S^+ + S^- \le 4 \theta a^2 b = \frac{\varepsilon^5}{4} a^2 b$, và @prop:szrl-codegree-test nói rằng $(A, B)$ là $\varepsilon$-chính quy.
3. Với $u \in A$, đặt $Y_u = N(u) \cap B$. Theo @lem:szrl-degrees với $Y = B$, có ít hơn $2 \gamma a$ đỉnh $u$ không thỏa mãn $\big\lvert \lvert Y_u \rvert - db \big\rvert \le \gamma b$. Chúng thuộc ít hơn $2 \gamma a^2$ cặp có thứ tự $(u, v)$. Bây giờ cho $u$ thỏa mãn bất đẳng thức này.

Giả sử $\lvert Y_u \rvert \ge \gamma b$. Theo @lem:szrl-degrees với $Y = Y_u$, với mọi đỉnh $v$, trừ ít hơn $2 \gamma a$ đỉnh, số $c(u, v) = \lvert N(v) \cap Y_u \rvert$ khác $d \lvert Y_u \rvert$ không quá $\gamma \lvert Y_u \rvert \le \gamma b$. Và $d \lvert Y_u \rvert$ khác $d^2 b$ không quá $d \gamma b \le \gamma b$. Vậy $\lvert c(u, v) - d^2 b \rvert \le 2 \gamma b$.

Giả sử $\lvert Y_u \rvert < \gamma b$. Khi đó $0 \le c(u, v) \le \lvert Y_u \rvert < \gamma b$ với mọi $v$, và $0 \le d^2 b \le db \le \lvert Y_u \rvert + \gamma b < 2 \gamma b$. Vậy hiệu không quá $2 \gamma b$ với mọi $v$.

Tổng cộng có ít hơn $2 \gamma a^2 + a \cdot 2 \gamma a = 4 \gamma a^2$ ngoại lệ.

4. Gọi $N$ là số các cặp có thứ tự có $c(u, v) > (d^2 + \theta) b$. Nếu $N \le \theta a^2$ thì $(A, B)$ là $\varepsilon$-chính quy theo phần 2. Cho $N > \theta a^2$, và giả sử $(A, B)$ là $\gamma$-chính quy với $\gamma = \frac{\varepsilon^5}{64} = \frac{\theta}{4}$. Theo phần 3, có không quá $4 \gamma a^2 = \theta a^2$ cặp có $c(u, v) > d^2 b + 2 \gamma b = \left( d^2 + \frac{\theta}{2} \right) b$. Vậy $N \le \theta a^2$, mâu thuẫn.
:::
