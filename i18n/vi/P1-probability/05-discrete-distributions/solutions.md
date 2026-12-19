---
title: Lời giải
source: content/P1-probability/05-discrete-distributions/solutions.md
source_hash: "dbcdf402"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dl-binomial
1. Số mặt sáu có phân phối $\operatorname{Bin}(6, \frac16)$. Vậy $\mathbb{P}(X = 2) = \binom62 \frac{1}{36} \big(\frac56\big)^4 = \frac{9375}{46656} \approx 0.201$, và kỳ vọng là $6 \cdot \frac16 = 1$.
2. Ít nhất một mặt sáu trong 4 lần gieo có xác suất $1 - (\frac56)^4 \approx 0.518$. Ít nhất một lần ra hai mặt sáu trong 24 lần gieo hai con xúc xắc có xác suất $1 - (\frac{35}{36})^{24} \approx 0.491$. Điều thứ nhất có khả năng xảy ra cao hơn.
3. $n - X$ đếm số lần thất bại. Mỗi phép thử thất bại với xác suất $1 - p$, một cách độc lập, nên $n - X \sim \operatorname{Bin}(n, 1 - p)$. Bằng công thức, $\mathbb{P}(n - X = k) = \binom{n}{n-k} p^{n-k} (1-p)^k$, và $\binom{n}{n-k} = \binom{n}{k}$.
:::

::: answer chk:dl-geometric
1. Lần ném trượt đầu tiên có phân phối $\operatorname{Geom}(0.2)$. Vậy xác suất là $0.8^4 \cdot 0.2 = 0.08192$, và kỳ vọng là $1/0.2 = 5$ lần ném.
2. Theo @thm:geometric-memoryless, $\mathbb{P}(T > 10 \mid T > 4) = \mathbb{P}(T > 6) = (1 - p)^6$. Ngoài ra $\mathbb{P}(T \text{ là số chẵn}) = \sum_{j \ge 1} (1 - p)^{2j - 1} p = \frac{p(1 - p)}{1 - (1 - p)^2} = \frac{1 - p}{2 - p}$.
3. Với $r = 1$, $\binom{n - 1}{0} p (1 - p)^{n - 1} = (1 - p)^{n-1} p$ với $n \ge 1$, đó chính là xác suất hình học.
:::

::: answer chk:dl-hypergeometric
1. Số nữ có phân phối $\operatorname{Hyp}(10, 6, 4)$. Vậy $\mathbb{P}(X = 2) = \binom62 \binom42 / \binom{10}{4} = \frac{90}{210} = \frac37 \approx 0.429$, và kỳ vọng là $4 \cdot \frac{6}{10} = 2.4$.
2. Số lá át có phân phối $\operatorname{Hyp}(52, 4, 13)$, với $p = \frac{1}{13}$. Kỳ vọng là $13 \cdot \frac{1}{13} = 1$, và phương sai là $13 \cdot \frac{1}{13} \cdot \frac{12}{13} \cdot \frac{39}{51} = \frac{12}{17} \approx 0.706$.
3. Nếu ta rút cả $N$ quả bóng thì ta rút được cả $K$ quả đỏ. Vậy $X = K$ với mọi kết cục.
:::

::: answer chk:dl-poisson
1. $\mathbb{P}(X = 0) = e^{-3} \approx 0.050$, và $\mathbb{P}(X \ge 2) = 1 - e^{-3}(1 + 3) \approx 0.801$.
2. $\lambda e^{-\lambda} = \frac{\lambda^2}{2} e^{-\lambda}$ cho $\lambda = 2$, vì $\lambda > 0$. Khi đó $\operatorname{Var}(X) = 2$.
3. Kỳ vọng là $1000 \cdot 0.003 = 3$. Vậy $\mathbb{P}(X \le 1) \approx e^{-3}(1 + 3) \approx 0.199$. Giá trị nhị thức chính xác khoảng $0.1987$.
:::

::: answer chk:dl-rare-events
1. Bốn trang là một khoảng có độ dài 4, nên số lỗi có phân phối $\operatorname{Poisson}(2)$. Xác suất không có lỗi nào là $e^{-2} \approx 0.135$, và kỳ vọng là 2.
2. Các khoảng $[0, 1]$ và $[1, 2]$ dùng các tập khe rời nhau, không kể một khe ở đầu mút. Các khoảng $[0, 2]$ và $[1, 3]$ có chung các khe của $[1, 2]$. Nhiều biến cố trong $[1, 2]$ làm cả hai số đếm cùng lớn. Chẳng hạn, trong giới hạn, cả hai số đếm cùng bằng 0 với xác suất $e^{-3\lambda}$, nhưng tích của hai xác suất là $e^{-4\lambda}$.
3. $200 \big(1 - e^{-0.61}(1 + 0.61)\big) \approx 25.0$. Dữ liệu có $22 + 3 + 1 = 26$ quân đoàn-năm như vậy.
:::

::: answer chk:dl-table
1. (a) $\operatorname{Geom}(\frac16)$. (b) $\operatorname{Hyp}(52, 13, 5)$. (c) Gần với $\operatorname{Poisson}(\lambda)$, với $\lambda$ là số lỗi in trung bình trong cuốn sách. (d) $\operatorname{Bin}(20, \frac12)$.
2. $T_2 > 5$ nghĩa là 5 lần tung cho nhiều nhất một mặt ngửa. Vậy $\mathbb{P}(T_2 > 5) = \mathbb{P}(X_5 \le 1) = \frac{1 + 5}{32} = \frac{3}{16}$.
3. $\operatorname{Poisson}(4)$ có kỳ vọng 4 và phương sai 4. $\operatorname{NegBin}(2, \frac12)$ cũng vậy: $r/p = 4$ và $rq/p^2 = 4$. Phân phối nhị thức sẽ cần $q = 1$, và phân phối Bernoulli có kỳ vọng không quá 1. Phân phối hình học với kỳ vọng 4 có phương sai 12, và phân phối siêu bội có phương sai nhỏ hơn kỳ vọng của nó.
:::

## Bài tập

::: solution exr:dl-classic
1. $\operatorname{Bin}(6, \frac12)$: $1 - \frac{1 + 6}{64} = \frac{57}{64} \approx 0.891$.
2. $\operatorname{Bin}(10, \frac16)$: $\binom{10}{4} \big(\frac16\big)^4 \big(\frac56\big)^6 \approx 0.0543$.
3. $\operatorname{Geom}(\frac16)$: $\big(\frac56\big)^3 \frac16 = \frac{125}{1296} \approx 0.0965$.
4. $\operatorname{Poisson}(1.5)$: $1 - e^{-1.5}(1 + 1.5 + 1.125) \approx 0.191$.
:::

::: solution exr:dl-lotto-prizes
1. $\mathbb{P}(X = 4) = \binom64 \binom{43}{2} / \binom{49}{6} = \frac{13\,545}{13\,983\,816} \approx 0.00097$, và $\mathbb{P}(X = 5) = \binom65 \binom{43}{1} / \binom{49}{6} = \frac{258}{13\,983\,816} \approx 0.000018$.
2. Cộng $\mathbb{P}(X = 3) \approx 0.017650$, $\mathbb{P}(X = 4)$, $\mathbb{P}(X = 5)$ và $\mathbb{P}(X = 6)$: xác suất trúng giải khoảng $0.0186$, tức là 1 trên 54.
3. $\mathbb{E}[X] = 6 \cdot \frac{6}{49} = \frac{36}{49} \approx 0.73$.
:::

::: solution exr:dl-which-law
1. $\operatorname{Hyp}(52, 26, 8)$.
2. $\operatorname{NegBin}(5, \frac12)$.
3. Chính xác là $\operatorname{Hyp}(N, N/10, 40)$ với một thành phố $N$ người, và gần với $\operatorname{Bin}(40, 0.1)$ theo @prop:hypergeometric-binomial-limit.
4. Gần với $\operatorname{Poisson}(\lambda)$: có nhiều thiên thạch có thể rơi, mỗi thiên thạch có một khả năng nhỏ. Kỳ vọng $\lambda$ phải lấy từ dữ liệu.
5. Không phân phối nào. Các biến cố “hai mặt ngửa liên tiếp” ở những vị trí kề nhau có chung một lần tung, nên chúng không phải là các phép thử độc lập với cùng một khả năng.
6. $\operatorname{Ber}(0.05)$.
:::

::: solution exr:dl-typos-book
1. $e^{-0.4} \approx 0.670$.
2. Mỗi trang không có lỗi in với xác suất $e^{-0.4}$, độc lập với các trang khác. Vậy số trang như vậy có phân phối $\operatorname{Bin}(300, e^{-0.4})$, với kỳ vọng $300 e^{-0.4} \approx 201$.
3. $1 - e^{-0.4}(1 + 0.4) \approx 0.062$.
:::

::: solution exr:dl-binomial-indicators
1. $\mathbb{E}[I_i] = \mathbb{P}(I_i = 1) = p$, nên $\mathbb{E}[X] = np$ theo tính tuyến tính.
2. $I_i I_j$ là hàm chỉ thị của $\{I_i = 1\} \cap \{I_j = 1\}$. Với $i \ne j$, hai biến cố này độc lập, nên $\mathbb{E}[I_i I_j] = p^2$. Ngoài ra $I_i^2 = I_i$, nên $\mathbb{E}[I_i^2] = p$.
3. $X^2 = \sum_i I_i^2 + \sum_{i \ne j} I_i I_j$, với $n(n-1)$ cặp có thứ tự trong tổng thứ hai. Vậy $\mathbb{E}[X^2] = np + n(n-1)p^2$, và $\operatorname{Var}(X) = np + n(n-1)p^2 - n^2 p^2 = np - np^2 = np(1 - p)$. Chứng minh của @thm:binomial-mean-variance tính cùng tổng đó bằng các hệ số nhị thức; các hàm chỉ thị thay đẳng thức $k \binom{n}{k} = n \binom{n-1}{k-1}$ bằng tính độc lập.
:::

::: solution exr:dl-memoryless-characterization
1. Theo định nghĩa của xác suất có điều kiện, tính chất này nói rằng $\mathbb{P}(N > m + n) = \mathbb{P}(N > m) \, \mathbb{P}(N > n)$ khi $\mathbb{P}(N > m) > 0$. Khi $\mathbb{P}(N > m) = 0$, cả hai vế đều bằng 0, vì $\{N > m + n\} \subseteq \{N > m\}$. Vậy đẳng thức đúng với mọi $m, n \ge 0$. Ngoài ra $\mathbb{P}(N > 0) = 1$, vì $N \ge 1$. Quy nạp theo $n$, với $m = n$ và bước 1, cho $\mathbb{P}(N > n + 1) = \mathbb{P}(N > n) \, q = q^{n+1}$.
2. Với $n \ge 1$, $\mathbb{P}(N = n) = \mathbb{P}(N > n - 1) - \mathbb{P}(N > n) = q^{n - 1}(1 - q)$. Vì $q < 1$, đây là $\operatorname{Geom}(1 - q)$. Khi $q = 0$, $\mathbb{P}(N = 1) = 1$, đó là $\operatorname{Geom}(1)$.
3. Lấy $m = 0$ và giả sử $\mathbb{P}(N > 0) > 0$. Khi đó $\mathbb{P}(N > n) = \mathbb{P}(N > n) \, \mathbb{P}(N > 0)$ với mọi $n$. Nếu $\mathbb{P}(N = 0) > 0$ thì $\mathbb{P}(N > 0) < 1$, nên $\mathbb{P}(N > n) = 0$ với mọi $n$, và với $n = 0$ điều này mâu thuẫn với $\mathbb{P}(N > 0) > 0$. Vậy $\mathbb{P}(N > 0) = 0$, tức là $N = 0$ với xác suất 1.
:::

::: solution exr:dl-poisson-mode
1. $\frac{\mathbb{P}(X = k)}{\mathbb{P}(X = k - 1)} = \frac{\binom{n}{k}}{\binom{n}{k-1}} \cdot \frac{p}{q} = \frac{(n - k + 1) p}{k q}$. Tỉ số này lớn hơn 1 khi và chỉ khi $(n - k + 1) p > k(1 - p)$, tức là khi $k < (n + 1)p$. Vậy các xác suất tăng đến $\lfloor (n+1)p \rfloor$ rồi giảm, với hai giá trị bằng nhau khi $(n + 1)p$ là số nguyên. Đây là @prop:dl-binomial-mode với $k$ thay cho $k + 1$.
2. Đạo hàm của $\lambda \mapsto e^{-\lambda} \lambda^k$ là $e^{-\lambda} \lambda^{k-1} (k - \lambda)$. Nó dương khi $\lambda < k$ và âm khi $\lambda > k$. Vậy $\lambda = k$ làm cho $\mathbb{P}(X = k)$ lớn nhất.
3. $\lambda = 3$, theo phần 2. Đây là ví dụ đầu tiên của một ước lượng hợp lý cực đại.
:::

::: solution exr:dl-geometric-variance
1. Với $q = 1 - p$, lấy đạo hàm hai lần $\sum_{n \ge 0} q^n = \frac{1}{1-q}$ (@thm:power-series-differentiable): $\sum_{n \ge 2} n(n-1) q^{n-2} = \frac{2}{(1 - q)^3}$. Vậy $\mathbb{E}[N(N-1)] = \sum_{n \ge 2} n(n-1) q^{n-1} p = pq \frac{2}{p^3} = \frac{2q}{p^2}$. Khi đó $\mathbb{E}[N^2] = \frac{2q}{p^2} + \frac1p$, và $\operatorname{Var}(N) = \frac{2q}{p^2} + \frac1p - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$.
2. $\mathbb{P}(N \ge n) = q^{n-1}$. Vậy $\mathbb{E}[N^2] = \sum_{n \ge 1} (2n - 1) q^{n-1} = \frac{2}{p^2} - \frac1p = \frac{2 - p}{p^2}$, cùng giá trị như ở phần 1.
3. Không có $p$ nào: độ lệch chuẩn $\frac{\sqrt{q}}{p}$ nhỏ hơn kỳ vọng $\frac1p$, vì $q < 1$.
:::

::: solution exr:dl-hypergeometric-symmetry
1. Viết các hệ số nhị thức bằng giai thừa:
$$ \frac{\binom{K}{k} \binom{N-K}{n-k}}{\binom{N}{n}} = \frac{K! \, (N - K)! \, n! \, (N - n)!}{k! \, (K - k)! \, (n - k)! \, (N - K - n + k)! \, N!} . $$
Vế phải không đổi khi đổi chỗ $K$ và $n$.
2. Cả hai phân phối đều đếm các quả bóng vừa đỏ vừa được rút. Ta có thể tô màu $K$ quả trước rồi rút ngẫu nhiên $n$ quả, hoặc đánh dấu $n$ quả trước rồi tô màu ngẫu nhiên $K$ quả. Trong cả hai trường hợp, cặp tập hợp là một cặp ngẫu nhiên đều gồm một tập $K$ phần tử và một tập $n$ phần tử, nên kích thước giao của chúng có cùng phân phối.
3. Với $p = K/N$, $np(1 - p)\frac{N - n}{N - 1} = \frac{nK(N - K)(N - n)}{N^2 (N - 1)}$, biểu thức này đối xứng theo $K$ và $n$.
:::

::: solution exr:dl-lean-poisson-limit
Định lý nhận số $k$ và giả thiết về $n p_n$, nên chứng minh chỉ có một dòng:

```lean
open Filter Topology ProbabilityTheory

example (p : ℕ → ℝ) (r : ℝ) (k : ℕ)
    (hr : Tendsto (fun n : ℕ => (n : ℝ) * p n) atTop (𝓝 r)) :
    Tendsto (fun n : ℕ => (n.choose k : ℝ) * p n ^ k * (1 - p n) ^ (n - k)) atTop
      (𝓝 (Real.exp (-r) * r ^ k / k.factorial)) := by
  exact tendsto_choose_mul_pow_of_tendsto_mul_atTop k hr
```

Phát biểu trong Mathlib không đòi hỏi $p_n \in [0, 1]$, cũng không đòi hỏi $r > 0$. Giới hạn là một sự kiện về các số thực. Từ $n p_n \to r$ suy ra $p_n \to 0$, nên $p_n \in [0, \frac12]$ với $n$ lớn, và các số hạng đầu không ảnh hưởng tới giới hạn. Sách cần $p_n \in [0, 1]$ chỉ để nói về phân phối $\operatorname{Bin}(n, p_n)$.
:::

::: solution exr:dl-horsekick-compute
1. Các phép kiểm thử `TestFit` và `TestExpected` của gói kiểm tra các giá trị $n = 200$, trung bình 0.61, phương sai 0.6079 và các số đếm dự đoán.
2. Các hàm `Merge`, `ChiSquare` và `Statistic` của gói làm việc này. Với dữ liệu, `Statistic(Deaths, 4)` vào khoảng 0.32.
3. Hàm `Exceed` mô phỏng các bảng. Nó sinh các giá trị Poisson bằng phương pháp nghịch đảo, khớp lại từng bảng và tính tổng của bảng đó trên 4 ô. Với hạt giống $(2026, 5)$ và 10000 bảng, tỉ lệ các tổng có giá trị ít nhất 0.32 vào khoảng 0.85. Vậy 85% các bảng sinh từ một phân phối Poisson thật khớp kém hơn dữ liệu. Dữ liệu không cho lý do nào để nghi ngờ mô hình Poisson.
:::

::: hint exr:dl-poisson-sum
1. Tổng bằng $e^{-(\lambda + \mu)} \frac{1}{n!} \sum_{k} \binom{n}{k} \lambda^k \mu^{n-k}$.
2. Chia $\mathbb{P}(X = k) \mathbb{P}(Y = n - k)$ cho $\mathbb{P}(X + Y = n)$ ở phần 1. Các giai thừa cho $\binom{n}{k}$.
3. Cắt thời gian thành các khe với khả năng $(\lambda + \mu)/n$ có một biến cố, và gán cho mỗi biến cố loại $X$ với xác suất $\frac{\lambda}{\lambda + \mu}$.
:::

::: hint exr:dl-poisson-thinning
1. $\{B = b, L = l\} = \{N = b + l\} \cap \{\text{đúng } b \text{ trong } b + l \text{ khách mua hàng}\}$.
2. Viết $e^{-\lambda} = e^{-\lambda p} e^{-\lambda(1-p)}$ và $\lambda^{b + l} = (\lambda p)^b (\lambda(1-p))^l / (p^b (1-p)^l)$. Xác suất đồng thời tách thành tích của một hàm theo $b$ và một hàm theo $l$.
3. Với $N = n$ cố định, $B + L = n$, nên $L$ là một hàm của $B$. Khi đó một giá trị $B$ lớn buộc $L$ phải nhỏ.
:::

::: hint exr:dl-matchbox
1. Gọi túi thứ nhất là “thành công”. Ông thấy hộp thứ nhất rỗng ở lần chọn túi thứ nhất thứ $M + 1$, khi túi thứ hai đã được chọn $M - r$ lần. Vậy số lần chọn cho đến lúc đó là $2M - r + 1$, và lần cuối cùng là một lần thành công. Điều này cho $\binom{2M - r}{M} 2^{-(2M - r + 1)}$. Điều tương tự đúng khi đổi vai trò hai túi, và hai trường hợp rời nhau.
2. $u_0 = \binom{100}{50} 2^{-100} \approx 0.0796$.
3. Với xác suất 1, đến một lúc nào đó ông thấy một hộp rỗng, và khi đó hộp kia có một số que $r$ nào đó từ 0 đến $M$.
:::

::: hint exr:dl-binomial-parity
1. $(q + p)^n + (q - p)^n = 2 \sum_{k \text{ chẵn}} \binom{n}{k} p^k q^{n-k}$.
2. $|1 - 2p| < 1$, nên giới hạn là $\frac12$. Với $p = 1$, $X = n$, và xác suất bằng 1 hoặc 0 tùy theo tính chẵn lẻ của $n$.
3. $\sum_{k \text{ chẵn}} e^{-\lambda} \frac{\lambda^k}{k!} = e^{-\lambda} \cosh \lambda = \frac12(1 + e^{-2\lambda})$, và $(1 - 2\lambda/n)^n \to e^{-2\lambda}$.
:::

::: hint exr:dl-horse-kicks-corps
1. $\mathbb{E}[X] = \sum_j w_j \lambda_j$ và $\mathbb{E}[X(X - 1)] = \sum_j w_j \lambda_j^2$, theo các công thức của @thm:poisson-mean-variance với mỗi $j$. Chương 8 cho công thức tổng quát với phương sai có điều kiện.
2. Phần 1 cho $\operatorname{Var}(X) \ge \mathbb{E}[X]$. Phương sai mẫu thấp hơn trung bình một chút, nên dữ liệu không cho thấy dấu hiệu nào của sự phân tán rủi ro. Với 200 quân đoàn-năm, không thể loại trừ một sự phân tán nhỏ.
3. So sánh 10 trung bình, mỗi trung bình tính trên 20 năm. Nếu có chung một cường độ 0.61, mỗi trung bình có phương sai $0.61/20$, theo @thm:poisson-mean-variance và phương sai của trung bình các giá trị độc lập (Chương 7). Hãy xét xem 10 trung bình đó có phân tán nhiều hơn mức này không.
:::
