---
title: Lời giải
source: content/D4-probabilistic-method/02-alterations/solutions.md
source_hash: "f9634b1c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:altr-opening
1. Một phép tô màu với $X = 0$ chỉ tồn tại khi trung bình nhỏ. Khi $\mathbb{E}[X] \ge 1$ có thể không có phép tô màu như vậy, nhưng luôn có một phép tô màu với $X \le \mathbb{E}[X]$, và bước sửa xử lý các tập xấu của nó.
2. Một đỉnh, nếu đó là một đỉnh chung của hai tập. Chương trình xóa một đỉnh của tập thứ nhất, và nếu đỉnh này nằm trong tập thứ hai thì nó không xóa gì cho tập thứ hai. Trong trường hợp xấu nhất nó xóa hai đỉnh.
3. Các giá trị với $n = 6, 7, 8$ là $5.53$, $5.91$ và $5.81$, nên $n = 7$ là tốt nhất. Cận là $R(4, 4) > 5.9$, nên $R(4, 4) \ge 6$. Giá trị thật là 18.
:::

::: answer chk:altr-independent
1. Ở cách chọn $p = 1/d$, giá trị này phải không vượt quá 1.
2. Ở đây $d = 6$. Định lý cho $\alpha \ge 1000/12$, nên $\alpha \ge 84$. Caro và Wei cho $\alpha \ge 1000/7$, nên $\alpha \ge 143$.
3. Việc xóa đỉnh chung phá hủy cả hai cạnh. Chứng minh tính một lần xóa cho mỗi cạnh, nên nó có thể xóa ít đỉnh hơn $Y$, và cận vẫn đúng.
:::

::: answer chk:altr-girth
1. Một chu trình độ dài 4 trong $K_5$ dùng 4 trong 5 đỉnh, và 4 đỉnh mang 3 chu trình. Vậy có $5 \cdot 3 = 15$ chu trình. Với $p = 1$, @eq:altr-cycles-mean cho $(5)_4 / 8 = 120 / 8 = 15$.
2. Ví dụ chỉ đếm cạnh, và xóa một cạnh cho mỗi chu trình rẻ hơn xóa một đỉnh cùng mọi cạnh của nó. Chứng minh của D3 cần $\alpha(G') < a$, và chỉ một đồ thị con cảm sinh mới giữ cho các tập độc lập của $G$ vẫn độc lập.
3. Bước dùng @lem:vcol-random-pairs. Nó cần một tập $F$ gồm $\ell$ cặp phân biệt, nên xác suất là $p^\ell$.
:::

::: answer chk:altr-dominating
1. Ở đây $\delta = 2$, nên cận là $30 (1 + \ln 3)/3 \approx 21.0$, và $\gamma(C_{30}) \le 20$. Giá trị thật 10 bằng một nửa số này.
2. Một đỉnh của $Y$ không bị $X$ thống trị. Xóa đỉnh khỏi một tập thống trị có thể để lại những đỉnh không bị thống trị, còn thêm đỉnh thì vẫn giữ cho tập là tập thống trị.
3. Khi còn một đỉnh $w$ chưa bị thống trị, cách chọn $v = w$ có $c(w) \ge 1$. Vậy lựa chọn tham lam có $c(v) \ge 1$, và nó thống trị thêm ít nhất một đỉnh mới.
:::

::: answer chk:altr-crossing
1. Với $K_{3,3}$ cận là $9 - 18 + 6 = -3$, và với đồ thị Petersen cận là $15 - 30 + 6 = -9$. Vậy cận không cho biết gì, dù cả hai đồ thị đều không phẳng. Các đồ thị không có chu trình ngắn cần cận mạnh hơn của @exr:altr-crossing-bipartite.
2. Ở hai chỗ. Một giao điểm có bốn đầu mút phân biệt, điều này cho xác suất $p^4$. Và hình vẽ của $H$ là tốt, nên số giao điểm của nó ít nhất là $\operatorname{cr}(H)$.
3. Nếu lấy mọi cặp, các cạnh trên một đường thẳng chồng lên nhau, nên hình vẽ không tốt. Các điểm liên tiếp cho số đếm $m = I(P, L) - \lvert L \rvert$ và các đoạn thẳng chỉ gặp nhau tại các đầu mút chung.
:::

::: answer chk:altr-codes
1. $V(10, 2) = 1 + 10 + 45 = 56$. Cận là $512 / 56 \approx 9.1$, nên có một mã có ít nhất 10 từ mã.
2. Hai từ mã của một cặp gần không thể cùng nằm trong mã, cũng như hai đầu mút của một cạnh không thể cùng nằm trong một tập độc lập. Một mã có khoảng cách nhỏ nhất $d$ là một tập độc lập của đồ thị các cặp gần.
3. Với $d = 1$ ta có $V = 1$ và $q = 1$. Vậy $S$ chứa mọi từ, không có cặp nào gần, và chứng minh cho $2^n$ từ mã. Toàn bộ khối lập phương $\{0, 1\}^n$ là mã tốt nhất.
:::

::: answer chk:altr-limits
1. Trong cận $\mathbb{E}[J] \le n^{-a}$. Nó làm cho cơ số $n e^{-p(a - 1)/2}$ không vượt quá $1/n$.
2. Đồ thị còn lại là một đồ thị con cảm sinh. Hai đỉnh của nó kề nhau trong nó đúng khi chúng kề nhau trong đồ thị ngẫu nhiên.
3. Với $k = 1000$, $k / \ln k \approx 144.8$. Khi đó $(k / \ln k)^{3/2} \approx 1742$ và $(k / \ln k)^2 \approx 20957$, lớn hơn khoảng 12 lần.
:::

## Bài tập

::: solution exr:altr-ramsey-k6
Các giá trị với $n = 17, \dots, 22$ là $16.24$, $16.87$, $17.34$, $17.63$, $17.69$ và $17.45$. Lớn nhất là tại $n = 21$, và $R(6, 6) > 17.69$, nên $R(6, 6) \ge 18$. Trung bình $\binom{n}{6} 2^{-14}$ bằng $0.76$ với $n = 17$ và $1.13$ với $n = 18$. Vậy phương pháp mômen bậc nhất cho $R(6, 6) > 17$, cùng một cận. Cận của Erdős cho $R(6, 6) > 8$. Với $k = 6$ phép xóa không đem lại lợi ích gì. Lợi ích của nó xuất hiện khi $k$ lớn hơn, như với $k = 10$ trong @ex:altr-ramsey-k10.
:::

::: solution exr:altr-dominating-cubic
Cận là $(1 + \ln 4)/4 \approx 0.597$ lần $n$. Đồ thị Petersen có $n = 10$ và $\delta = \Delta = 3$, nên $\gamma \le 5.97$, tức là $\gamma \le 5$, và $\gamma \ge 10/4$, tức là $\gamma \ge 3$. Lấy các đỉnh là các tập con 2 phần tử của $\{1, \dots, 5\}$, hai đỉnh kề nhau khi chúng rời nhau. Tập $D = \{12, 13, 23\}$ là tập thống trị. Một đỉnh giao cả ba cặp của $D$ thì có hai phần tử của $\{1, 2, 3\}$, nên nó nằm trong $D$. Mọi đỉnh khác rời nhau với một cặp của $D$. Vậy $\gamma = 3$.
:::

::: solution exr:altr-crossing-k6
Với $K_6$ cận là $15 - 18 + 6 = 3$. Hình vẽ trong @fig:altr-crossing (b) có 3 giao điểm, nên $\operatorname{cr}(K_6) = 3$. Với $K_7$ cận là $21 - 21 + 6 = 6$, trong khi $H(7) = \tfrac{1}{4} \cdot 3 \cdot 3 \cdot 2 \cdot 2 = 9$, chính là số giao cắt của $K_7$.
:::

::: solution exr:altr-codes-15
$V(15, 4) = 1 + 15 + 105 + 455 + 1365 = 1941$. Cận xóa là $2^{14} / 1941 \approx 8.4$, tức 9 từ mã, và cận tham lam là $2^{15} / 1941 \approx 16.9$, tức 17 từ mã. Với $t = 2$, cận Hamming là $2^{15} / V(15, 2) = 32768 / 121 \approx 270.8$, nên có nhiều nhất 270 từ mã. Mã BCH nhị phân độ dài 15 với $d = 5$ có 128 từ mã.
:::

::: solution exr:altr-independent-p
1. Với $S$, $X$ và $Y$ như trong chứng minh, $\mathbb{E}[X - Y] = np - mp^2$. Có một kết cục có $X - Y$ ít nhất bằng trung bình, và việc xóa một đầu mút của mỗi cạnh bên trong để lại một tập độc lập có ít nhất $X - Y$ đỉnh.
2. Đạo hàm $n - 2mp$ bằng không tại $p = n/(2m)$, điều này cho $n^2/(2m) - n^2/(4m) = n^2/(4m)$. Với $m = nd/2$ số này là $n/(2d)$.
3. Giá trị $p$ tốt nhất phải nằm trong $[0, 1]$, và $n/(2m) \le 1$ đúng khi $m \ge n/2$.
:::

::: solution exr:altr-hypergraph-independent
Đưa mỗi đỉnh vào $S$ với xác suất $p$. Đặt $X = \lvert S \rvert$ và gọi $Y$ là số cạnh nằm trong $S$. Một cạnh nằm trong $S$ với xác suất $p^3$, nên $\mathbb{E}[X - Y] = np - mp^3$. Lấy $p = \sqrt{n/(3m)}$, giá trị này không vượt quá 1 vì $m \ge n/3$. Khi đó $mp^3 = mp \cdot n/(3m) = np/3$, và $\mathbb{E}[X - Y] = \tfrac{2}{3} np$. Cố định một kết cục với $X - Y \ge \tfrac{2}{3} np$, và xóa một đỉnh khỏi mỗi cạnh nằm trong $S$. Phần còn lại không chứa cạnh nào và có ít nhất $\tfrac{2}{3} n \sqrt{n/(3m)}$ đỉnh.
:::

::: solution exr:altr-short-cycles-count
1. Có $\binom{n}{4}$ tập 4 đỉnh, và mỗi tập sinh ra một bản sao của $K_4$ khi cả 6 cặp của nó đều là cạnh, với xác suất $p^6$ theo @lem:vcol-random-pairs.
2. Một chu trình độ dài $\ell$ đi qua 1 đến từ các dãy $(1, v_2, \dots, v_\ell)$ gồm các đỉnh phân biệt. Có $(n - 1)^{\underline{\ell - 1}}$ dãy như vậy, và mỗi chu trình đến từ hai dãy, một dãy cho mỗi chiều. Mỗi chu trình xuất hiện với xác suất $p^\ell$.
3. Tổng bằng $n (n - 1)^{\underline{\ell - 1}} p^\ell / 2 = n^{\underline{\ell}} \, p^\ell / 2$. Mỗi chu trình có $\ell$ đỉnh, nên tổng theo các đỉnh đếm mỗi chu trình $\ell$ lần. Chia cho $\ell$ ta được @eq:altr-cycles-mean.
:::

::: solution exr:altr-greedy-steps
1. Sau $t$ bước tập có $t$ đỉnh, và mỗi bước sau đó thống trị ít nhất một trong $u_t$ đỉnh chưa bị thống trị. Vậy còn nhiều nhất $u_t$ bước tiếp theo.
2. Đây là bất đẳng thức $u_{i + 1} \le u_i (1 - (\delta + 1)/n)$ trong chứng minh của @prop:altr-greedy-dominating, dùng $t$ lần.
3. Các giá trị với $t = 21, 22, 23$ là $31.94$, $31.85$ và $31.86$, nên $t = 22$ là tốt nhất, và tập tham lam có nhiều nhất 31 đỉnh. @thm:altr-dominating cho $10 (1 + \ln 10) \approx 33.0$. Cận với $(1 - (\delta + 1)/n)^t$ tốt hơn một chút so với cận với hàm mũ.
:::

::: solution exr:altr-crossing-bipartite
1. Trường hợp đồ thị liên thông được @prop:planar-edge-bound xử lý. Nếu không, có $c \ge 2$ thành phần liên thông, với $n_1, \dots, n_c$ đỉnh. Một thành phần với $n_i \ge 3$ có nhiều nhất $2 n_i - 4 \le 2 n_i - 2$ cạnh, và một thành phần với $n_i \le 2$ có $n_i - 1 \le 2 n_i - 2$ cạnh. Tổng không vượt quá $2n - 2c \le 2n - 4$.
2. Xóa một cạnh của mỗi giao điểm trong một hình vẽ tốt có $\operatorname{cr}(G)$ giao điểm. Đồ thị phẳng $H$ còn lại có $n$ đỉnh và không có tam giác. Theo phần 1 nó có nhiều nhất $2n - 4$ cạnh, nên $m - \operatorname{cr}(G) \le 2n - 4$.
3. $K_{3,3}$ có $n = 6$ và $m = 9$, nên $\operatorname{cr} \ge 1$. $K_{4,4}$ có $n = 8$ và $m = 16$, nên $\operatorname{cr} \ge 4$. Cả hai cận đều là giá trị thật.
:::

::: solution exr:altr-rich-lines
Gọi $L$ là tập các đường thẳng có ít nhất $r$ điểm, và $\ell = \lvert L \rvert$. Khi đó $r \ell \le I(P, L) \le 4 (n \ell)^{2/3} + 4n + \ell$, nên $(r - 1) \ell \le 4 (n \ell)^{2/3} + 4n$. Nếu $4n \ge 4 (n \ell)^{2/3}$ thì $(r - 1) \ell \le 8n$ và $\ell \le 16 n / r$, vì $r - 1 \ge r/2$. Nếu không thì $(r - 1) \ell \le 8 (n \ell)^{2/3}$, nên $\ell^{1/3} \le 8 n^{2/3} / (r - 1)$ và $\ell \le 512 n^2 / (r - 1)^3 \le 4096 n^2 / r^3$. Trong cả hai trường hợp $\ell$ không vượt quá tổng.
:::

::: solution exr:altr-dominating-exact
1. Trong chứng minh, $\mathbb{E}\lvert Y \rvert \le n (1 - p)^{\delta + 1}$ trước bước $1 - p \le e^{-p}$.
2. Đạo hàm $n - n (\delta + 1)(1 - p)^\delta$ bằng không khi $1 - p = (\delta + 1)^{-1/\delta}$. Tại đó $(1 - p)^{\delta + 1} = (\delta + 1)^{-1} (1 - p)$, và giá trị là $n \bigl( 1 - (1 - p) + (1 - p)/(\delta + 1) \bigr) = n \bigl( 1 - \tfrac{\delta}{\delta + 1} (\delta + 1)^{-1/\delta} \bigr)$.
3. Với $\delta = 3$ giá trị này là $n (1 - 0.75 \cdot 4^{-1/3}) \approx 0.528 n$, so với $0.597 n$ từ @eq:altr-dominating.
:::

::: solution exr:altr-crossing-best-p
Đặt $g(p) = m/p^2 - 3n/p^3$. Khi đó $g'(p) = -2m/p^3 + 9n/p^4$, bằng không tại $p = 9n/(2m)$. Giá trị $p$ này không vượt quá 1 khi $m \ge 9n/2$. Tại đó
$$ g(p) = \frac{4 m^3}{81 n^2} - \frac{3n \cdot 8 m^3}{729 n^3} = \frac{36 m^3 - 24 m^3}{729 n^2} = \frac{4 m^3}{243 n^2} . $$
Hằng số $4/243 \approx 1/60.75$ lớn hơn $1/64$ một chút, nhưng nó cần $m \ge 4.5 n$ thay cho $m \ge 4n$.
:::

::: hint exr:altr-unit-circles
1. Bỏ các đường tròn chứa nhiều nhất hai điểm của $P$. Chúng cho nhiều nhất $2 \lvert C \rvert$ liên thuộc. Trên mỗi đường tròn còn lại, nối các điểm liên tiếp bằng các cung, nên một đường tròn có $k$ điểm cho $k$ cạnh. Hai điểm nằm trên nhiều nhất hai đường tròn đơn vị, nên mỗi cặp được nối nhiều nhất hai lần. Giữ lại một cạnh cho mỗi cặp: còn lại ít nhất một nửa số cạnh, và chúng tạo thành một đồ thị. Hai đường tròn gặp nhau nhiều nhất hai lần, và nhiều cung có thể đi qua một điểm, nên ta đếm các cặp cung chứ không đếm điểm. Một cặp cạnh cắt nhau nằm trên hai đường tròn phân biệt, và mỗi cặp đường tròn cho nhiều nhất 2 cặp cung cắt nhau. Vậy hình vẽ có nhiều nhất $2 \binom{\lvert C \rvert}{2} \le \lvert C \rvert^2$ cặp cạnh cắt nhau. Hình vẽ không nhất thiết là tốt, nhưng theo sự kiện được nêu sau @def:altr-crossing-number, $\operatorname{cr}(G)$ không vượt quá số này. Áp dụng bổ đề giao cắt như trong chứng minh của @thm:altr-szemeredi-trotter.
2. Lấy $C$ là $n$ đường tròn đơn vị có tâm tại các điểm của $P$. Một cặp điểm có khoảng cách 1 cho hai liên thuộc, nên số các cặp như vậy nhiều nhất là $I(P, C)/2 \le c'' n^{4/3}$.
:::

::: hint exr:altr-r4k
Đặt $p = n^{-1/2}$. Số trung bình các bản sao của $K_4$ nhiều nhất là $n^4 p^6 / 24 = n/24$. Với $a = \lceil 4 n^{1/2} \ln n \rceil + 1$ ta có $p (a - 1)/2 \ge 2 \ln n$, nên số trung bình các tập độc lập $a$ phần tử nhiều nhất là $n^{-a}$. Xóa một đỉnh khỏi mỗi bản sao của $K_4$ và mỗi tập độc lập $a$ phần tử: còn lại nhiều hơn $n/2$ đỉnh, nên $R(4, a) > n/2$. Sau đó đảo ngược hệ thức $a \approx 4 n^{1/2} \ln n$ như trong chứng minh của @prop:altr-r3k, điều này cho $n \ge c (k / \ln k)^2$.
:::

::: hint exr:altr-ajtai-averaging
Đặt $N = \binom{n}{s}$. Một đỉnh nằm trong $\binom{n - 1}{s - 1}$ tập, một cạnh nằm trong $\binom{n - 2}{s - 2}$ tập, và một giao điểm nằm trong $\binom{n - 4}{s - 4}$ tập, vì bốn đầu mút của nó phân biệt. Vậy lấy trung bình ta được
$$ \operatorname{cr}(G) \frac{s^{\underline{4}}}{n^{\underline{4}}} \ge m \frac{s^{\underline{2}}}{n^{\underline{2}}} - 3s . $$
Lấy $s$ gần $8 n^2 / m$, số này nằm giữa 4 và $n$ khi $m \ge 8n$, và dùng $s^{\underline{4}} / n^{\underline{4}} \le (s/n)^4$ và $s^{\underline{2}} / n^{\underline{2}} \ge \bigl( (s - 1)/n \bigr)^2$. Trường hợp $4n \le m < 8n$ suy ra từ $\operatorname{cr}(G) \ge m - 3n$, vì khi đó $m - 3n \ge m/4 \ge m^3 / (256 n^2)$.
:::

::: hint exr:altr-distinct-distances
Bỏ các đường tròn chứa nhiều nhất hai điểm, chúng làm mất nhiều nhất $2nt$ liên thuộc trong tổng số $n(n - 1)$. Nối các điểm liên tiếp trên mỗi đường tròn còn lại. Một cặp điểm $u, v$ được nối bởi một cung của một đường tròn chỉ khi tâm nằm trên đường trung trực của $u v$. Nếu cặp này được nối nhiều hơn $k$ lần thì đường trung trực chứa nhiều hơn $k$ tâm. Dùng @exr:altr-rich-lines để chặn số đường trung trực có nhiều tâm, và xóa các cạnh có bội cao. Phần còn lại tạo thành một đồ thị có bội nhiều nhất $k$ và có ít nhất $c n^2$ cạnh. Mỗi cặp đường tròn gặp nhau nhiều nhất hai lần, nên, khi đếm các cặp cung như trong @exr:altr-unit-circles, hình vẽ có nhiều nhất $2 \binom{nt}{2} \le (nt)^2$ cặp cạnh cắt nhau, và $\operatorname{cr}$ không vượt quá số này. Một bổ đề giao cắt cho đa đồ thị có bội nhiều nhất $k$ nói rằng $\operatorname{cr} \ge m^3 / (64 k n^2)$ khi $m \ge 4kn$. Ở đây $m \ge c n^2 \ge 4kn$ với $n$ lớn, vì $k$ nhỏ hơn $n$ rất nhiều. Điều này cho $n^4 / k \le c \, n^2 t^2$, nên $t \ge c \, n / \sqrt{k}$. Với $k$ gần $n^{2/5}$ điều này cho $t \ge c \, n^{4/5}$.
:::

::: solution exr:altr-dominating-compute
Với bộ sinh `rand.NewPCG(2026, 2)` và một đồ thị cho mỗi $q$, chương trình cho các kích thước sau.

| $q$ | $\delta$ | cận | ngẫu nhiên, trung bình của 20 lần | tham lam |
| --- | --- | --- | --- | --- |
| 0.02 | 2 | 279.8 | 161.8 | 67 |
| 0.05 | 10 | 123.6 | 90.2 | 33 |
| 0.10 | 25 | 65.5 | 53.0 | 20 |
| 0.20 | 58 | 34.4 | 27.9 | 11 |

Trung bình của phương pháp ngẫu nhiên nằm dưới cận, đúng như chứng minh khẳng định. Phương pháp tham lam cho các tập nhỏ hơn nhiều. Cận chỉ phụ thuộc vào $\delta$, còn một đồ thị ngẫu nhiên có một vài đỉnh bậc thấp và nhiều đỉnh bậc cao hơn, nên cận này lỏng đối với nó. @fig:altr-dominating-greedy cho thấy cùng phép so sánh đó.
:::

::: solution exr:altr-lean-complement
Trong Mathlib, `G.IsIndepSet s` nói rằng hai đỉnh phân biệt bất kỳ của `s` không kề nhau trong `G`, và `Gᶜ.Adj u v` đúng khi `u ≠ v` và không có `G.Adj u v`. Vậy hai tính chất nói cùng một điều về mỗi cặp. Bổ đề `SimpleGraph.isClique_compl` phát biểu điều này, và chứng minh thứ hai khai triển các định nghĩa.

```lean
import Mathlib.Combinatorics.SimpleGraph.Clique

open SimpleGraph

variable {V : Type*} (G : SimpleGraph V) (s : Set V)

/-- An independent set of `G` is a clique of the complement `Gᶜ`, and back. -/
example : G.IsIndepSet s ↔ Gᶜ.IsClique s :=
  (isClique_compl G).symm

/-- The same fact, from the definitions. -/
example (h : G.IsIndepSet s) : Gᶜ.IsClique s := by
  intro u hu v hv huv
  exact ⟨huv, h hu hv huv⟩
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib. Theo @thm:altr-independent, $G$ có một tập độc lập gồm ít nhất $n/(2d)$ đỉnh, và theo sự kiện này nó là một clique của $\overline{G}$.
:::
