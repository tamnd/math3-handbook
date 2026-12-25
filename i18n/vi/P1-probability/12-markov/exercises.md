---
title: Bài tập
source: content/P1-probability/12-markov/exercises.md
source_hash: "24d9e1d1"
translator: agent
reviewed_by: ""
---

::: exercise exr:markov-weather-paths {level=1}
Trong xích thời tiết của @ex:markov-weather, hôm nay trời nắng.

1. Hãy tìm xác suất để ba ngày tới lần lượt là nhiều mây, nhiều mây, mưa.
2. Hãy tìm xác suất để trời mưa sau ba ngày, $P^3(0, 2)$, từ hàng của $P^2$ trong @ex:markov-weather-two.
3. Hãy tìm xác suất để trời không mưa vào ngày nào trong ba ngày tới.
:::

::: exercise exr:markov-two-state {level=1}
Một xích trên $\{0, 1\}$ có $P(0, 1) = a$ và $P(1, 0) = b$, với $0 < a + b < 2$.

1. Hãy chứng minh bằng quy nạp rằng $P^n(0, 0) = \frac{b}{a + b} + \frac{a}{a + b} (1 - a - b)^n$.
2. Hãy tìm phân phối dừng, và giới hạn của $P^n(0, 0)$.
3. Điều gì xảy ra khi $a = b = 1$?
:::

::: exercise exr:markov-doubly-stochastic {level=1}
Một ma trận chuyển trên một tập hữu hạn $S$ là ngẫu nhiên kép nếu các cột của nó cũng có tổng bằng 1. Hãy chứng minh rằng phân phối đều trên $S$ là dừng đối với nó. Một bộ bài được xáo theo một quy tắc chọn ngẫu nhiên một hoán vị của các lá bài, với cùng một phân phối ở mỗi lần xáo. Hãy giải thích vì sao phân phối đều trên $52!$ thứ tự của bộ bài là dừng.
:::

::: exercise exr:markov-classes-find {level=1}
Một xích trên $\{1, 2, 3, 4, 5, 6\}$ có các mũi tên $1 \to 2$, $2 \to 1$, $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 3$, $5 \to 6$ và $6 \to 6$, mỗi mũi tên với một xác suất dương và không có mũi tên nào khác. Hãy tìm các lớp liên thông, cho biết lớp nào đóng, và tìm chu kỳ của mỗi trạng thái.
:::

::: exercise exr:markov-roulette {level=1}
Một con bạc đặt cược một đơn vị vào màu đỏ trong trò roulette, trong đó cô ấy thắng với xác suất $p = \frac{18}{37}$. Cô ấy bắt đầu với 10 đơn vị và dừng tại 0 hoặc tại 20. Hãy tìm xác suất phá sản và số lần cược trung bình bằng @prop:gamblers-ruin. Hãy so sánh với một cuộc chơi công bằng.
:::

::: exercise exr:markov-function {level=2}
Cho $(X_n)$ là xích trên $\{1, 2, 3\}$ di chuyển $1 \to 2 \to 3 \to 1$ với xác suất 1, bắt đầu từ phân phối đều. Cho $Y_n = f(X_n)$ với $f(1) = f(2) = a$ và $f(3) = b$. Hãy chứng minh rằng $(Y_n)$ không phải là một xích Markov: hãy so sánh $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = a)$ với $\mathbb{P}(Y_2 = a \mid Y_1 = a, Y_0 = b)$.
:::

::: exercise exr:markov-patterns {level=2}
Tung một đồng xu cân đối.

1. Hãy chứng minh bằng phân tích bước đầu rằng số lần tung trung bình cho đến khi mẫu ngửa, sấp xuất hiện là 4.
2. Hãy tìm số lần tung trung bình cho đến khi ba lần ngửa liên tiếp xuất hiện.
3. Các mẫu HH và HT có cùng xác suất $\frac14$ tại mỗi cặp thời điểm. Hãy giải thích bằng lời vì sao HH trung bình mất lâu hơn.
:::

::: exercise exr:markov-reflecting-walk {level=2}
Một bước ngẫu nhiên trên $\{0, 1, \dots, N\}$ di chuyển từ 0 đến 1 với xác suất 1, và từ $0 < i < N$ đến $i \pm 1$ với xác suất $\frac12$ mỗi trạng thái. Cho $k_i$ là thời gian trung bình để chạm $N$ từ $i$. Hãy viết các phương trình bước đầu và chứng minh rằng $k_i = N^2 - i^2$. Vậy một bước ngẫu nhiên từ 0 cần trung bình $N^2$ bước để đạt đến khoảng cách $N$.
:::

::: exercise exr:markov-period-gcd {level=2}
Một trạng thái $i$ nằm trên hai chu trình của đồ thị chuyển, có độ dài 3 và 5. Xích không có cách nào khác để quay lại $i$ ngoài việc đi vòng quanh các chu trình này theo một thứ tự nào đó. Hãy tìm chu kỳ của $i$. Hãy tìm tập $R(i)$, và số $N$ nhỏ nhất với $n \in R(i)$ với mọi $n \ge N$. Hãy so sánh với cận $q^2$ của @exr:markov-large-returns.
:::

::: exercise exr:markov-biased-walk {level=2}
Cho $(X_n)$ là bước ngẫu nhiên trên $\mathbb{Z}$ với $P(i, i + 1) = p$ và $P(i, i - 1) = q = 1 - p$, với $p \ne \frac12$.

1. Hãy chứng minh rằng $P^{2n}(0, 0) = \binom{2n}{n} (pq)^n \le (4pq)^n$, và $4pq < 1$.
2. Hãy kết luận rằng bước ngẫu nhiên là tạm thời, bằng @thm:recurrence-criterion.
3. Hãy giải thích kết quả bằng luật mạnh số lớn.
:::

::: exercise exr:markov-king {level=2}
Một quân vua di chuyển trên một bàn cờ trống, ở mỗi bước đến một ô được chọn đều trong số các nước đi hợp lệ của nó. Một quân vua ở góc có 3 nước đi, ở cạnh có 5 và ở bên trong bàn cờ có 8. Hãy tìm phân phối dừng, và số nước đi trung bình để một quân vua bắt đầu ở một góc quay lại góc đó.
:::

::: exercise exr:markov-restart {level=2}
Chứng minh @prop:markov-restart. Viết $A$ thành hợp rời của các biến cố $\{X_0 = i_0, \dots, X_m = i_m\}$ với $i_m = i$, và lấy tổng @eq:markov-path theo các đường đi này.
:::

::: exercise exr:markov-large-returns {level=2}
Chứng minh @lem:markov-aperiodic-power. Trước hết viết 1 thành một tổ hợp nguyên $c_1 a_1 + \dots + c_r a_r$ của hữu hạn phần tử của $A$, bằng @thm:bezout và quy nạp theo $r$. Sau đó gom các số hạng dương và các số hạng âm thành $p$ và $q$ với $p - q = 1$, và viết mỗi $n \ge q^2$ thành một tổng các bản sao của $p$ và $q$.
:::

::: exercise exr:markov-mean-time-eq {level=2}
Chứng minh phần 2 của @thm:first-step-analysis. Bắt đầu từ $k_i = \sum_{m \ge 1} \mathbb{P}_i(H_A \ge m)$ (@prop:tail-formula), và với tính nhỏ nhất, làm theo phép quy nạp của phần 1.
:::

::: exercise exr:markov-central-binomial {level=2}
Chứng minh @lem:markov-central-binomial. Chỉ ra rằng $a_n = \prod_{k=1}^{n} \frac{2k - 1}{2k}$, và so sánh bình phương của mỗi thừa số với $\frac{2k - 1}{2k + 1}$ và với $\frac{k - 1}{k}$.
:::

::: exercise exr:markov-geometric-tail {level=2}
Chứng minh @lem:markov-geometric-tail. Chọn $m_i$ với $P^{m_i}(i, k) > 0$, cho $m$ là số $m_i$ lớn nhất và $\varepsilon$ là số $P^{m_i}(i, k)$ nhỏ nhất, và chứng minh cận của $\mathbb{P}_i(H_k > tm)$ bằng quy nạp theo $t$ với @prop:markov-restart. Sau đó dùng công thức đuôi và phân tích bước đầu.
:::

::: exercise exr:markov-tv-formula {level=2}
Chứng minh @prop:markov-tv-formula. Với một biến cố $B$, so sánh $\mu(B) - \nu(B)$ với tổng của $\mu(i) - \nu(i)$ theo $B \cap B^*$, và dùng việc cả hai phân phối có tổng khối lượng 1.
:::

::: exercise exr:markov-lean {level=2 lean=true}
Trong Mathlib, `Matrix.rowStochastic R n` là tập các ma trận vuông có các phần tử không âm và các hàng có tổng bằng 1, tức các ma trận chuyển của @def:transition-matrix trên một tập hữu hạn. Nó là một vị nhóm con của các ma trận với phép nhân. Hãy hoàn thành các chứng minh.

```lean
open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (P Q : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (hQ : Q ∈ rowStochastic ℝ n) :
    P * Q ∈ rowStochastic ℝ n := by
  sorry

example {n : Type*} [Fintype n] [DecidableEq n] (P : Matrix n n ℝ)
    (hP : P ∈ rowStochastic ℝ n) (k : ℕ) :
    P ^ k ∈ rowStochastic ℝ n := by
  sorry
```

Sau đó hãy giải thích ví dụ thứ hai diễn đạt phát biểu nào của chương, và vì sao ví dụ thứ nhất là bước quy nạp của nó.
:::

::: lean exr:markov-lean
:::

::: exercise exr:markov-pagerank-compute {level=2 compute=true}
Hãy dùng các hàm `Google` và `PowerIteration` của `examples/P1/markov` cho web của @ex:markov-pagerank với hệ số tắt dần $d = 0.5$, $0.85$ và $0.99$ và dung sai $10^{-12}$. Hãy báo cáo PageRank và số bước với mỗi $d$. Thứ hạng của các trang 3, 4 và 5 thay đổi thế nào khi $d$ tăng, và vì sao?
:::

::: exercise exr:markov-return-compute {level=2 compute=true}
Hãy dùng hàm `ReturnFraction` của `examples/P1/markov` để ước lượng xác suất bước ngẫu nhiên đơn giản trên $\mathbb{Z}^d$ quay lại 0 trong vòng $10^4$ bước, với $d = 1, 2, 3$, với $10^4$ bước ngẫu nhiên. Hãy so sánh với các xác suất quay lại 1, 1 và $0.3405$. Với $d = 1$, hãy so sánh tỉ lệ các bước ngẫu nhiên không quay lại với $a_{5000} = \binom{10000}{5000} 2^{-10000}$.
:::

::: exercise exr:markov-excursions {level=3}
Cho $(X_n)$ là một xích hồi quy tối giản bắt đầu tại $k$, và cho $\tau_1 < \tau_2 < \cdots$ là các thời điểm $n \ge 1$ nó thăm $k$. Cho $L_1 = \tau_1$ và $L_r = \tau_r - \tau_{r-1}$ với $r \ge 2$. Hãy chứng minh bằng @prop:markov-restart rằng với mọi số nguyên dương $l_1, \dots, l_r$,
$$ \mathbb{P}_k(L_1 = l_1, \dots, L_r = l_r) = \prod_{s=1}^{r} \mathbb{P}_k(T_k = l_s) . $$
Vậy các độ dài chuyến đi là độc lập, mỗi độ dài có phân phối của $T_k$. Đây là bước mà chứng minh của @thm:markov-ergodic để lại cho bạn.
:::

::: exercise exr:markov-coupling-glue {level=3}
Trong chứng minh của @thm:markov-convergence, cho $Z_n = Y_n$ với $n < T$ và $Z_n = X_n$ với $n \ge T$.

1. Hãy chứng minh rằng $(Z_n)$ là một xích Markov với ma trận chuyển $P$ và phân phối ban đầu $\nu$. Gợi ý: biết quá khứ của cặp cho đến thời điểm $n$, trạng thái tiếp theo của $Z$ có phân phối $P(Z_n, \cdot)$, dù $T \le n$ hay không.
2. Hãy suy ra $d_{TV}(\mu P^n, \nu P^n) \le \mathbb{P}(T > n)$ từ @lem:coupling-inequality.
:::

::: exercise exr:markov-pagerank-rate {level=3}
Cho $G$ là ma trận PageRank với hệ số tắt dần $d$ trên $m$ trang. Viết $G = (1 - d) U + d Q$, trong đó mỗi hàng của $U$ là phân phối đều và $Q$ là ma trận của người lướt web chỉ đi theo liên kết, với một hàng đều cho một trang không có liên kết.

1. Hãy chứng minh rằng $\mu U = \nu U$ với hai phân phối bất kỳ $\mu$ và $\nu$, nên $\mu G - \nu G = d (\mu - \nu) Q$.
2. Hãy chứng minh rằng $\sum_j |(\mu - \nu) Q (j)| \le \sum_i |\mu(i) - \nu(i)|$ với mọi ma trận chuyển $Q$.
3. Hãy kết luận rằng $d_{TV}(\mu G^n, \pi) \le d^n$, trong đó $\pi$ là PageRank.
:::

::: exercise exr:markov-tree-reversible {level=3}
Cho $P$ là một ma trận chuyển tối giản trên một tập hữu hạn với $P(i, j) > 0$ đúng khi $P(j, i) > 0$. Giả sử đồ thị có một cạnh $ij$ cho mỗi cặp như vậy với $i \ne j$ là một cây. Hãy chứng minh rằng xích là khả nghịch. Gợi ý: cố định một gốc $r$, đặt $\pi(r) = 1$, và định nghĩa $\pi$ dọc theo đường đi duy nhất từ $r$ đến mỗi đỉnh bằng @eq:markov-detailed-balance. Sau đó chuẩn hóa.
:::

::: exercise exr:markov-polya-three {level=4 source=polya1921}
Bài tập này hoàn thành chứng minh của @thm:polya-recurrence với $d = 3$. Cho $Q_n$ là số lớn nhất trong các số $\frac{n!}{i! \, j! \, k!} 3^{-n}$ với $i + j + k = n$.

1. Hãy chứng minh rằng giá trị lớn nhất đạt được khi $i$, $j$, $k$ sai khác nhau không quá 1. Gợi ý: nếu $i \ge j + 2$, hãy so sánh các số hạng ứng với $(i, j, k)$ và $(i - 1, j + 1, k)$.
2. Hãy dùng công thức Stirling (@thm:stirling) để chứng minh $Q_n \le \frac{c}{n}$ với một hằng số $c$ và mọi $n \ge 1$.
3. Hãy kết luận rằng $\sum_n P^{2n}(0, 0) < \infty$ với bước ngẫu nhiên trên $\mathbb{Z}^3$.
4. Pólya cũng chứng minh rằng bước ngẫu nhiên trên $\mathbb{Z}^d$ là tạm thời với mọi $d \ge 3$. Hãy điều chỉnh lập luận cho $\mathbb{Z}^4$.
:::

## Cùng trao đổi

1. Một trò chơi bàn cờ di chuyển một quân cờ theo kết cục của một lần gieo xúc xắc. Vị trí của quân cờ có phải là một xích Markov không? Còn một trò chơi bài trong đó các lá bài đã chơi không được đặt lại thì sao?
2. Xích thời tiết không khả nghịch. Thời tiết thật có khả nghịch không? Một bộ phim về bầu trời chiếu ngược sẽ trông như thế nào?
3. PageRank nói rằng một trang là quan trọng nếu các trang quan trọng liên kết đến nó. Định nghĩa này có vòng quanh không? Phân phối dừng giải quyết điều này như thế nào?
4. Một con bạc trong một cuộc chơi công bằng với một sòng bạc giàu có phá sản với xác suất 1, nhưng kỳ vọng tài sản của cô ấy vẫn giữ ở mức ban đầu. Làm sao cả hai điều đều có thể đúng?
