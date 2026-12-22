---
title: Bài tập
source: content/D11-olympiad-combinatorics/06-counting-twice/exercises.md
source_hash: "a091ad1c"
translator: agent
reviewed_by: ""
---

::: exercise exr:dbc-table {level=1}
Một bảng các số 0 và 1 có 12 hàng và 9 cột. Mỗi hàng chứa ba số 1, và với mỗi hai cột có đúng một hàng có số 1 ở cả hai cột. (a) Chứng tỏ rằng mỗi cột chứa bốn số 1. (b) Viết một bảng như vậy, với 12 đường của @ex:dbc-grid làm các hàng.
:::

::: exercise exr:dbc-sum-sizes {level=1}
(a) Đếm các cặp $(A, i)$ với $A \subseteq \{1, \dots, n\}$ và $i \in A$ theo hai cách, và chứng tỏ rằng $\sum_{A} \lvert A \rvert = n \, 2^{n-1}$, trong đó tổng chạy trên mọi tập con $A$. (b) Theo cùng cách đó, chứng tỏ rằng $\sum_{A} \binom{\lvert A \rvert}{2} = \binom{n}{2} 2^{n-2}$ với $n \ge 2$. Kiểm tra cả hai với $n = 3$.
:::

::: exercise exr:dbc-k33 {level=1}
(a) Kiểm tra @eq:dbc-cherries cho đồ thị hai phía đầy đủ $K_{3,3}$: đếm các quả anh đào của nó theo đỉnh giữa và theo đầu mút. (b) Trong đồ thị Petersen của @fig:dbc-no-c4, chứng tỏ rằng hai đỉnh không kề nhau có đúng một láng giềng chung. Dùng phép đếm của hình: 30 quả anh đào, 30 cặp không kề nhau, và nhiều nhất một quả anh đào cho mỗi cặp.
:::

::: exercise exr:dbc-triangles {level=1}
(a) Gọi $T$ là số tam giác của một đồ thị. Chứng tỏ rằng $3T$ là tổng, trên các cạnh $uv$, của số láng giềng chung của $u$ và $v$. (b) Tính cả hai vế cho đồ thị đầy đủ $K_4$ và cho đồ thị của @fig:dbc-cherries.
:::

::: exercise exr:dbc-judges-small {level=1}
Ba giám khảo đánh giá bốn thí sinh, như trong @prop:dbc-judges. (a) Chứng tỏ rằng có hai giám khảo đồng ý về ít nhất hai thí sinh. (b) Tìm một bảng trong đó không có hai giám khảo nào đồng ý về nhiều hơn hai thí sinh.
:::

::: exercise exr:dbc-chains-between {level=1}
(a) Có bao nhiêu xích tối đại các tập con của $\{1, \dots, 5\}$ đi qua cả $\{1\}$ lẫn $\{1, 2, 3\}$? (b) Cho $A \subseteq B \subseteq \{1, \dots, n\}$. Chứng tỏ rằng số xích tối đại đi qua cả $A$ lẫn $B$ là $\lvert A \rvert! \, (\lvert B \rvert - \lvert A \rvert)! \, (n - \lvert B \rvert)!$.
:::

::: exercise exr:dbc-cycles-four {level=1}
Kiểm tra @ex:dbc-cycles với $n = 4$. Phân loại 24 hoán vị của $\{1, 2, 3, 4\}$ theo số chu trình của chúng, và chứng tỏ rằng tổng cộng có $24 \bigl( 1 + \frac12 + \frac13 + \frac14 \bigr) = 50$ chu trình.
:::

::: exercise exr:dbc-second-moment {level=2}
Cho $n \ge 2$. (a) Đếm các bộ ba $(\sigma, i, j)$, trong đó $i \ne j$ đều là điểm bất động của hoán vị $\sigma$, theo hai cách, và chứng tỏ rằng $\sum_k k (k - 1) \, p_n(k) = n!$. (b) Suy ra $\sum_k k^2 \, p_n(k) = 2 \cdot n!$, và số $X$ điểm bất động của một hoán vị ngẫu nhiên có phương sai $\mathbb{E}[X^2] - \mathbb{E}[X]^2 = 1$.
:::

::: exercise exr:dbc-steiner {level=2}
Giả sử $n$ người lập các ủy ban ba người, sao cho hai người bất kỳ ngồi cùng nhau trong đúng một ủy ban. Dùng @prop:dbc-design để chứng tỏ rằng $n$ chia cho 6 dư 1 hoặc 3. Những ví dụ nào của chương này có $n = 7$ và $n = 9$?
:::

::: exercise exr:dbc-inversions {level=2}
Một nghịch thế của một hoán vị $\sigma$ của $\{1, \dots, n\}$ là một cặp $i < j$ với $\sigma(i) > \sigma(j)$, như trong @sec:ivt-permutations. Chứng tỏ rằng số nghịch thế trung bình trên mọi $n!$ hoán vị là $n(n - 1)/4$. (Ghép mỗi hoán vị với hoán vị liệt kê cùng các giá trị theo thứ tự ngược lại.)
:::

::: exercise exr:dbc-mantel-sharp {level=2}
(a) Với $n$ lẻ, chứng tỏ rằng một đồ thị trên $n$ đỉnh không có tam giác có nhiều nhất $(n^2 - 1)/4$ cạnh. (b) Với mọi $n$, tìm một đồ thị không có tam giác và có $\lfloor n^2/4 \rfloor$ cạnh. (c) Chứng tỏ rằng trong chứng minh của @ex:dbc-mantel, dấu bằng với $n$ chẵn buộc mọi bậc đều bằng $n/2$.
:::

::: exercise exr:dbc-ekr-star {level=2}
(a) Chứng tỏ rằng hình sao của 1 trong @thm:dbc-ekr là một họ giao nhau với $\binom{n-1}{k-1}$ tập. (b) Với $k < n < 2k$, chứng tỏ rằng họ mọi tập $k$ phần tử là giao nhau, và nó lớn hơn hình sao. (c) Với $n = 2k$, tìm một họ giao nhau kích thước $\binom{n-1}{k-1}$ không phải là một hình sao. (Ghép mỗi tập $k$ phần tử với phần bù của nó.)
:::

::: exercise exr:dbc-intersecting-all {level=2}
Một họ các tập con của $\{1, \dots, n\}$ là giao nhau. Chứng tỏ rằng nó có nhiều nhất $2^{n-1}$ tập, và tìm một họ giao nhau có đúng $2^{n-1}$ tập.
:::

::: exercise exr:dbc-tournament {level=2}
Một giải đấu trên $n$ người chơi là một đồ thị đầy đủ với một hướng trên mỗi cạnh: trong mỗi cặp, một người thắng người kia. Gọi $s_v$ là số người chơi mà $v$ thắng. Một bộ ba người chơi là bộ ba vòng nếu mỗi người trong đó thắng đúng một trong hai người kia. Chứng tỏ rằng số bộ ba vòng là
$$ \binom{n}{3} - \sum_{v} \binom{s_v}{2} . $$
(Một bộ ba không phải bộ ba vòng có đúng một người chơi thắng cả hai người kia.)
:::

::: exercise exr:dbc-random-judges {level=2 compute=true}
Lấy 10000 bảng ngẫu nhiên với $b = 5$ giám khảo và $a = 20$ thí sinh, trong đó mỗi đánh giá là đạt hoặc trượt với xác suất $\frac12$. Tính $k$ cho mỗi bảng, bằng hàm `Agreement` của examples/D11/doublecount hoặc một chương trình của riêng bạn. Ghi lại giá trị nhỏ nhất và giá trị trung bình của $k$, và so sánh chúng với cận $k \ge 8$ của @prop:dbc-judges. Rồi dựng một bảng với $a = 20$ và $k = 8$ từ các cột có đúng hai đánh giá đạt.
:::

::: exercise exr:dbc-imo1989 {level=3}
Cho $n$ và $k$ là các số nguyên dương, và cho $S$ là một tập gồm $n$ điểm trong mặt phẳng. Không có ba điểm nào của $S$ nằm trên một đường thẳng, và với mỗi điểm $P$ của $S$ có ít nhất $k$ điểm của $S$ cách đều $P$. Chứng minh rằng $k < \frac12 + \sqrt{2n}$. Đây là IMO 1989, Bài 3 [@imo1989].
:::

::: exercise exr:dbc-sperner {level=3}
(a) Suy ra từ @thm:dbc-lym rằng một phản xích các tập con của $\{1, \dots, n\}$ có nhiều nhất $\binom{n}{\lfloor n/2 \rfloor}$ tập. (b) Với $n$ chẵn, chứng tỏ rằng dấu bằng buộc phản xích là họ mọi tập kích thước $n/2$. (c) Với $n = 3$, tìm cả hai phản xích kích thước 3 gồm các tập cùng một kích thước.
:::

::: exercise exr:dbc-balanced {level=3}
Cho $x_1, \dots, x_n$ là các số nguyên có tổng $s = qn + r$, trong đó $0 \le r < n$. Chứng tỏ rằng
$$ \sum_{i=1}^{n} \binom{x_i}{2} \ge (n - r) \binom{q}{2} + r \binom{q + 1}{2} , $$
với dấu bằng khi $n - r$ số $x_i$ bằng $q$ và $r$ số còn lại bằng $q + 1$. (Nếu $x_i \ge x_j + 2$, thay $x_i$ bằng $x_i - 1$ và $x_j$ bằng $x_j + 1$, và theo dõi tổng.) Dùng điều này để kiểm tra khẳng định của @ex:dbc-overlap với các số nguyên.
:::

::: exercise exr:dbc-bipartite-c4 {level=3}
Một đồ thị hai phía có hai phần, mỗi phần $n$ đỉnh, và không có chu trình độ dài 4. Chứng tỏ rằng nó có nhiều nhất $\frac{n}{2} \bigl( 1 + \sqrt{4n - 3} \bigr)$ cạnh. Kiểm tra rằng đồ thị liên thuộc của mặt phẳng Fano, với 7 điểm ở một phía, 7 đường ở phía kia và một cạnh cho mỗi số 1 của @fig:dbc-opening, đạt cận này.
:::

::: exercise exr:dbc-max-cyclic {level=3}
Dùng @exr:dbc-tournament để chứng tỏ rằng một giải đấu trên $n = 2m + 1$ người chơi có nhiều nhất $\frac{n (n^2 - 1)}{24}$ bộ ba vòng. Tìm một giải đấu trên 5 người chơi có 5 bộ ba vòng.
:::

::: exercise exr:dbc-unit-distances {level=3}
Cho $n$ điểm nằm trong mặt phẳng. Chứng tỏ rằng nhiều nhất $\frac{n}{4} \bigl( 1 + \sqrt{8n - 7} \bigr)$ cặp trong số đó có khoảng cách 1. (Hai đường tròn bán kính 1 có tâm khác nhau gặp nhau tại nhiều nhất hai điểm.)
:::

::: exercise exr:dbc-kst {level=4 source=kovari1954}
Cho $t \ge 2$, và cho một đồ thị trên $n$ đỉnh không chứa bản sao nào của $K_{t,t}$: không có $t$ đỉnh nào có $t$ láng giềng chung. Chứng tỏ rằng nó có nhiều nhất
$$ \frac12 (t - 1)^{1/t} \, n^{2 - 1/t} + \frac12 (t - 1) \, n $$
cạnh. Đếm các cặp $(v, T)$ trong đó $T$ là một tập gồm $t$ láng giềng của $v$.
:::

## Cùng trao đổi

- Trong mỗi chứng minh của chương này, một vế của phép đếm là chính xác và vế kia là một cận. Chọn ba chứng minh, và trao đổi với một người bạn xem vế nào là vế nào. Bạn có thể đoán từ đề bài nên đếm tập nào không?
- @thm:dbc-lym và @prop:dbc-fixed-points đều có thể đọc như một kỳ vọng. Hãy bàn xem khi nào ngôn ngữ xác suất giúp tìm ra phép đếm bằng hai cách dễ hơn, và khi nào nó che giấu phép đếm đó.
- Giảng chứng minh của @prop:dbc-judges cho một người bạn. Bắt đầu với bảng của @fig:dbc-judges, để bạn của bạn đếm các lần đồng ý theo cột, rồi hỏi có bao nhiêu cặp giám khảo chia nhau các lần đồng ý đó.
- Một dự án nhỏ: viết một chương trình tìm một đồ thị trên $n$ đỉnh không có chu trình độ dài 4 với càng nhiều cạnh càng tốt, với $n = 5, 6, \dots, 10$. So sánh các đồ thị tốt nhất của bạn với cận của @prop:dbc-no-c4.
