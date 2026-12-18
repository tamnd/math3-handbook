---
title: Lời giải
source: content/P3-probability-theory/04-strong-law/solutions.md
source_hash: "5a142cb7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:slaw-random-series
1. $\operatorname{Var}(\varepsilon_k / k^a) = k^{-2a}$, và $\sum_k k^{-2a}$ hữu hạn khi và chỉ khi $2a > 1$, tức là $a > \frac12$.
2. $\mathbb{E}[X_k] = 0$ và $\operatorname{Var}(X_k) = \mathbb{E}[X_k^2] = 2^{2k} \cdot 2^{-k} = 2^k$, nên tổng các phương sai bằng $\infty$. Nhưng $\sum_k \mathbb{P}(X_k \ne 0) = \sum_k 2^{-k} = 1 < \infty$, nên theo @thm:borel-cantelli-first, hầu chắc chắn chỉ hữu hạn $X_k$ khác $0$. Chuỗi hội tụ hầu chắc chắn, như @ex:slaw-rare-terms xác nhận.
3. Một biến đuôi không thay đổi khi một số hữu hạn số hạng thay đổi. Tổng $S$ thay đổi $2$ khi $\varepsilon_1$ đổi dấu, nên nó không phải là một biến đuôi. Biến cố chuỗi hội tụ không thay đổi khi một số hữu hạn số hạng thay đổi. Ngoài ra, theo @thm:indep-kolmogorov-01 một biến đuôi là hằng số hầu chắc chắn, còn $S$ có phương sai $\pi^2/6$.
:::

::: answer chk:slaw-maximal
1. Hai dấu đầu tiên trùng nhau với xác suất $\frac12$, và khi đó $|S_2| = 2$. Nếu không thì $S_2 = 0$, và $|S_4| = 2$ khi và chỉ khi dấu thứ $3$ và dấu thứ $4$ trùng nhau, với xác suất $\frac12$. Vậy xác suất là $\frac12 + \frac14 = \frac34$. Cận Kolmogorov là $4 / 2^2 = 1$.
2. Tính độc lập cho $\mathbb{E}[S_k \mathbf{1}_{A_k} (S_n - S_k)] = \mathbb{E}[S_k \mathbf{1}_{A_k}] \, \mathbb{E}[S_n - S_k]$, qua @thm:indep-grouping. Kỳ vọng bằng $0$ làm cho thừa số thứ hai bằng $0$, và nó cho $\mathbb{E}[S_n^2] = \operatorname{Var}(S_n)$ ở bước cuối.
3. Ở đây $|X_k| \le c = 1$, $\lambda = 4$ và $\operatorname{Var}(S_{100}) = 100$, nên cận là $(4 + 1)^2 / 100 = \frac14$.
:::

::: answer chk:slaw-variance-series
1. Các phương sai là $1/(n \log^2 n)$ và $1/(n \log n)$. Tổng thứ nhất hữu hạn và tổng thứ hai vô hạn, theo tiêu chuẩn tích phân, vì $\int dx / (x \log^2 x) = -1/\log x$ và $\int dx / (x \log x) = \log \log x$. Theo @prop:slaw-rademacher, chuỗi thứ nhất hội tụ hầu chắc chắn và chuỗi thứ hai phân kỳ hầu chắc chắn.
2. Một cận cho $\mathbb{P}(|S_n - S_m| > \varepsilon)$ kiểm soát từng $n$ riêng lẻ. Nó cho sự hội tụ theo xác suất, chứ không cho sự hội tụ của hầu hết mọi quỹ đạo: một quỹ đạo có thể rời khỏi dải tại những thời điểm tiến ra vô cùng. Bất đẳng thức cực đại kiểm soát mọi $k$ giữa $m$ và $n$ cùng một lúc, và điều này cho tính chất Cauchy của quỹ đạo.
3. Viết $X_n = 1/n + Z_n$ với $Z_n = X_n - 1/n$. Các $Z_n$ độc lập, có kỳ vọng $0$ và $\sum_n \operatorname{Var}(Z_n) = \sum_n 1/n^2 < \infty$, nên $\sum_n Z_n$ hội tụ hầu chắc chắn. Vì $\sum_n 1/n = \infty$, chuỗi $\sum_n X_n$ phân kỳ tới $\infty$ hầu chắc chắn.
:::

::: answer chk:slaw-three-series
1. Lấy $c = 1$. (i) $\sum_n \mathbb{P}(X_n > 1) = \sum_n e^{-n^2} < \infty$. (ii) $0 \le \mathbb{E}[Y_n] \le \mathbb{E}[X_n] = 1/n^2$. (iii) $\operatorname{Var}(Y_n) \le \mathbb{E}[X_n^2] = 2/n^4$. Cả ba chuỗi đều hội tụ, nên $\sum_n X_n$ hội tụ hầu chắc chắn. Trực tiếp: các $X_n$ không âm và $\mathbb{E}[\sum_n X_n] = \sum_n 1/n^2 < \infty$ theo @prop:mct-series, nên $\sum_n X_n < \infty$ hầu chắc chắn.
2. $\mathbb{P}(|X_n| > 2) \le \mathbb{P}(|X_n| > 1)$, nên chuỗi (i) với $c = 2$ không vượt quá chuỗi (i) với $c = 1$.
3. Lấy $c = \frac12$. Khi đó (i) là $\sum_n 1/n^2 < \infty$, và $Y_n = 0$, nên (ii) và (iii) bằng $0$. Chuỗi hội tụ hầu chắc chắn. Dùng bổ đề: $\sum_n \mathbb{P}(X_n \ne 0) < \infty$, nên theo @thm:borel-cantelli-first chỉ hữu hạn số hạng khác $0$.
:::

::: answer chk:slaw-kolmogorov
1. $\sum_n (-1)^n / n$ hội tụ, nên $\frac1n \sum_{k \le n} (-1)^k \to 0$. Điều này dễ thấy trực tiếp: tổng bằng $0$ hoặc $-1$.
2. Có. $\sum_n \operatorname{Var}(X_n) / n^2 = \sum_n n^{-3/2} < \infty$, nên @thm:slaw-kolmogorov áp dụng được.
3. Bước 2 vẫn đúng với một mức cố định $c$: các phương sai không vượt quá $c^2$. Bước 1 không còn đúng. Trừ khi $|X_1| \le c$ hầu chắc chắn, ta có $\sum_n \mathbb{P}(|X_n| > c) = \infty$, nên $X_n \ne Y_n$ vô hạn lần. Các trung bình của $X_k - Y_k$ không dần tới $0$, và để tìm giới hạn của chúng, ta cần luật mạnh cho các biến không bị chặn $X_k \mathbf{1}\{|X_k| > c\}$, đó chính là điều ta muốn chứng minh. Mức $n$ làm cho $\sum_n \mathbb{P}(|X_n| > n) \le \mathbb{E}[|X_1|]$ hữu hạn.
:::

::: answer chk:slaw-converse
1. $\mathbb{E}[X] = \sum_k 2^k \cdot 2^{-k} = \infty$, và $X \ge 0$, nên $S_n / n \to \infty$ hầu chắc chắn.
2. $\mathbb{E}[|X|] = \int_0^\infty \mathbb{P}(|X| > x) \, dx = 1 + \int_1^\infty dx / x = \infty$. Theo @thm:slaw-converse, $\limsup_n |S_n| / n = \infty$, nên $S_n / n$ không có giới hạn hữu hạn. Nó cũng không dần tới $\infty$ hay tới $-\infty$. Biến cố $\{S_n / n \to \infty\}$ không thay đổi dưới một hoán vị của hữu hạn số hạng, nên theo @thm:indep-hewitt-savage xác suất của nó bằng $0$ hoặc $1$. Do tính đối xứng, nó có cùng xác suất với $\{S_n / n \to -\infty\}$, và hai biến cố này rời nhau. Vậy cả hai đều có xác suất $0$.
3. Các biến cố $A_n = \{|X_n| > C n\}$ phải độc lập thì mới dùng được @thm:borel-cantelli-second. Phân phối chung cho $\mathbb{P}(A_n) = \mathbb{P}(Y > n)$.
:::

::: answer chk:slaw-uses
1. Khoảng thời gian trung bình giữa hai chuyến là $10$ phút, và $1000$ giờ là $60000$ phút. Theo @prop:slaw-renewal, có khoảng $60000 / 10 = 6000$ chuyến xe buýt đến.
2. Cần đến các giới hạn trái. Khi có một nguyên tử tại $0$, một điểm lưới $x_j$ có thể bằng $0$, và cận cho $x$ hơi nhỏ hơn $x_j$ dùng $F_n(x_j-)$. Các giá trị $F_n(x)$ với $x < 0$ gần $0$ không được kiểm soát bởi $F_n(0)$, giá trị đã chứa nguyên tử.
3. $H = \frac12 \log_2 2 + \frac14 \log_2 4 + \frac14 \log_2 4 = \frac12 + \frac12 + \frac12 = 1.5$ bit trên một chữ cái.
:::

## Bài tập

::: solution exr:slaw-two-variances
1. Các số hạng độc lập và có kỳ vọng $0$, nên $\operatorname{Var}(S_n) = \sum_{k \le n} 1/k^2$ và $\operatorname{Var}(T_n) = \sum_{k \le n} 1/k$. Với $n = 100$, các giá trị này là $1.6350$ và $5.1874$.
2. $\operatorname{Var}(S_n) \to \pi^2/6 = 1.6449$, còn $\operatorname{Var}(T_n) \to \infty$ như $\log n$. Trong @fig:slaw-opening, các quỹ đạo của hình (a) giữ một độ phân tán bị chặn, còn các quỹ đạo của hình (b) tản ra ngày càng rộng.
:::

::: solution exr:slaw-maximal-five
1. Với $\lambda = 2$: nếu hai dấu đầu tiên trùng nhau thì $|S_2| = 2$. Nếu không thì $S_2 = 0$, và quỹ đạo đạt tới $\pm 2$ chậm nhất ở bước $4$ nếu dấu thứ $3$ và dấu thứ $4$ trùng nhau. Nếu chúng khác nhau thì $S_4 = 0$ và $|S_5| = 1$. Vậy xác suất là $\frac12 + \frac14 = \frac34$. Với $\lambda = 3$: vì $S_k$ có cùng tính chẵn lẻ với $k$, quỹ đạo đạt tới $\pm 3$ lần đầu tại $k = 3$ hoặc $k = 5$. Tại $k = 3$, điều này cần ba dấu bằng nhau, với xác suất $\frac14$. Nếu không, quỹ đạo phải ở $\pm 2$ tại $k = 4$ và bước ra ngoài. Các quỹ đạo có $|S_4| = 2$ mà chưa đạt tới $\pm 3$ là các quỹ đạo có ba dấu bằng nhau trong bốn dấu nhưng không phải ba dấu đầu tiên, tức là $6$ trong $16$ quỹ đạo. Một nửa trong số đó bước ra ngoài, nên xác suất là $\frac14 + \frac{6}{16} \cdot \frac12 = \frac{7}{16} = 0.4375$.
2. Cận là $5/\lambda^2$: bằng $\frac54$ với $\lambda = 2$, không cho thông tin gì, và bằng $\frac59 = 0.556$ với $\lambda = 3$, so với $0.4375$.
:::

::: solution exr:slaw-power-06
$\sum_n \operatorname{Var}(\varepsilon_n / n^{0.6}) = \sum_n n^{-1.2} < \infty$, nên $\sum_n \varepsilon_n / n^{0.6}$ hội tụ hầu chắc chắn theo @thm:slaw-variance-series. Với $n^{0.4}$, $\sum_n n^{-0.8} = \infty$, nên chuỗi phân kỳ hầu chắc chắn theo @prop:slaw-rademacher.
:::

::: solution exr:slaw-uniform-power
Chuỗi hội tụ hầu chắc chắn khi và chỉ khi $a > \frac12$. Lấy $c = 1$. Khi đó $|X_n| \le n^{-a} \le 1$, nên $Y_n = X_n$ và (i) bằng $0$. Phân phối đối xứng, nên (ii) bằng $0$. Với (iii), $\operatorname{Var}(X_n) = \frac13 n^{-2a}$, và $\sum_n n^{-2a}$ hội tụ khi và chỉ khi $a > \frac12$. Theo @thm:slaw-three-series, chuỗi hội tụ hầu chắc chắn khi $a > \frac12$ và phân kỳ hầu chắc chắn khi $a \le \frac12$.
:::

::: solution exr:slaw-biased-signs
1. $\mathbb{E}[X_n] = n^{-a} \big( \frac12 (1 + n^{-b}) - \frac12 (1 - n^{-b}) \big) = n^{-a-b}$, và $\operatorname{Var}(X_n) = n^{-2a} - n^{-2a-2b} = n^{-2a}(1 - n^{-2b})$.
2. Lấy $c = 1$. Vì $|X_n| \le 1$, (i) bằng $0$ và $Y_n = X_n$. Chuỗi (ii) là $\sum_n n^{-a-b}$, hội tụ khi và chỉ khi $a + b > 1$. Với $n \ge 2$, $1 - 2^{-2b} \le 1 - n^{-2b} \le 1$, nên (iii) hội tụ khi và chỉ khi $\sum_n n^{-2a}$ hội tụ, tức là $a > \frac12$. Theo @thm:slaw-three-series, chuỗi hội tụ hầu chắc chắn khi và chỉ khi cả hai điều kiện đều thỏa mãn.
3. Với $a = 0.6$, chuỗi hội tụ khi và chỉ khi $b > 0.4$.
:::

::: solution exr:slaw-kronecker-weights
1. Lấy $b_n = n$, dãy này tăng tới $\infty$, trong @lem:slaw-kronecker.
2. Vì $1/\log(n+1) \to 0$, các trung bình dần tới $0$, như trong bước cuối của chứng minh @lem:slaw-kronecker. Nhưng $\sum_n 1/(n \log(n+1))$ phân kỳ theo tiêu chuẩn tích phân, vì $\int dx / (x \log x) = \log \log x$.
3. Lấy $x_1 = 1$ và $x_n = 0$ với $n \ge 2$. Khi đó $\sum_n x_n / b_n = 1$ hội tụ, và $\sum_{k \le n} x_k = 1$ với mọi $n$. Chứng minh dùng $b_n \to \infty$ để làm cho trọng số $b_K / b_n$ của $K$ số hạng đầu tiên nhỏ đi.
:::

::: solution exr:slaw-renewal-exponential
1. $N_t \ge n$ nghĩa là lần thay thế thứ $n$ xảy ra không muộn hơn thời điểm $t$, tức là $T_1 + \cdots + T_n \le t$. Tổng này có phân phối gamma với tham số hình dạng $n$, và tích phân từng phần cho
$$ \mathbb{P}(T_1 + \cdots + T_n \le t) = 1 - \sum_{j < n} e^{-t} \frac{t^j}{j!} . $$
Vậy $\mathbb{P}(N_t = n) = \mathbb{P}(N_t \ge n) - \mathbb{P}(N_t \ge n + 1) = e^{-t} t^n / n!$, tức là phân phối Poisson với kỳ vọng $t$.
2. $\mathbb{E}[N_t / t] = 1$ và $\operatorname{Var}(N_t / t) = t / t^2 = 1/t$. Các độ lệch chuẩn là $0.1$, $0.032$, $0.01$ và $0.0032$ tại $t = 10^2, \ldots, 10^5$. Các độ lệch $0.2$, $0.054$, $0.019$ và $0.002$ của mô phỏng có cỡ như vậy: khoảng $2$, $1.7$, $1.9$ và $0.7$ độ lệch chuẩn.
3. Theo @prop:slaw-infinite-mean, $S_n / n \to \infty$ hầu chắc chắn. Như trong chứng minh của @prop:slaw-renewal, $S_{N_t} \le t$, nên $t / N_t \ge S_{N_t} / N_t \to \infty$ khi $N_t \to \infty$. Nếu $N_t$ bị chặn thì $N_t / t \to 0$ ngay lập tức.
:::

::: solution exr:slaw-not-necessary
1. $\mathbb{E}[X_n] = n^2 \cdot \frac{1}{2n^2} - n^2 \cdot \frac{1}{2n^2} = 0$, và $\operatorname{Var}(X_n) = n^4 \cdot \frac{1}{n^2} = n^2$. Vậy $\sum_n \operatorname{Var}(X_n) / n^2 = \sum_n 1 = \infty$.
2. $\sum_n \mathbb{P}(X_n \ne 0) = \sum_n 1/n^2 < \infty$, nên theo @thm:borel-cantelli-first, hầu chắc chắn chỉ hữu hạn $X_n$ khác $0$. Khi đó $S_n$ là hằng số với $n$ lớn, và $S_n / n \to 0$.
:::

::: solution exr:slaw-cauchy-median
1. Gọi $F$ là hàm phân phối Cauchy. Hàm mật độ của nó dương tại $0$, nên $F(\varepsilon) > \frac12$. Theo luật mạnh cho các hàm chỉ thị, tỉ lệ các $X_k$, $k \le n$, có $X_k \le \varepsilon$ dần tới $F(\varepsilon)$ hầu chắc chắn, nên tỉ lệ này lớn hơn $\frac12$ với $n$ lớn. Nếu $M_n > \varepsilon$ thì ít nhất một nửa số giá trị lớn hơn hoặc bằng $M_n > \varepsilon$, và hơn một nửa số giá trị nhỏ hơn hoặc bằng $\varepsilon$. Hai tập này rời nhau, nên điều này không thể xảy ra. Vậy $M_n \le \varepsilon$ với $n$ lớn.
2. Tương tự, $M_n \ge -\varepsilon$ với $n$ lớn, vì $F(-\varepsilon) < \frac12$. Lấy $\varepsilon = 1/j$ với $j = 1, 2, \ldots$. Chứng minh chỉ dùng $F(-\varepsilon) < \frac12 < F(\varepsilon)$ với mỗi $\varepsilon > 0$, điều này đúng vì hàm mật độ dương gần $0$ và phân phối đối xứng.
:::

::: solution exr:slaw-st-petersburg
1. $\min(X, 2^m) = X$ khi $X \le 2^m$, và bằng $2^m$ trong trường hợp ngược lại. Vậy
$$ \mathbb{E}[\min(X, 2^m)] = \sum_{k \le m} 2^k \cdot 2^{-k} + 2^m \, \mathbb{P}(X > 2^m) = m + 2^m \cdot 2^{-m} = m + 1 . $$
2. Chứng minh của @prop:slaw-infinite-mean với $M = 2^m$ cho $\liminf_n S_n / n \ge \mathbb{E}[\min(X_1, 2^m)] = m + 1$ hầu chắc chắn.
3. Tiền lãi ròng sau $n$ ván là $S_n - n f = n (S_n / n - f)$. Chọn $m$ với $m + 1 > f + 1$. Khi đó $S_n / n - f > 1$ với $n$ lớn, nên tiền lãi ròng ít nhất bằng $n$ với $n$ lớn.
:::

::: solution exr:slaw-hajek-renyi
1. Đặt $\sigma_k^2 = \operatorname{Var}(X_k)$, để $\mathbb{E}[S_k^2] = \sum_{i \le k} \sigma_i^2$. Đặt
$$ Z = \sum_{k=m}^{n-1} (c_k^2 - c_{k+1}^2) S_k^2 + c_n^2 S_n^2 \ge 0 . $$
Hệ số của $\sigma_i^2$ trong $\mathbb{E}[Z]$ là $c_m^2$ với $i \le m$ và $c_i^2$ với $m < i \le n$, vì các tổng thu gọn lại. Vậy $\mathbb{E}[Z]$ bằng vế phải nhân với $\lambda^2$. Gọi $\tau$ là chỉ số $j \in \{m, \ldots, n\}$ đầu tiên có $c_j |S_j| \ge \lambda$, và đặt $A_j = \{\tau = j\}$. Như trong chứng minh của @thm:slaw-maximal, $\mathbb{E}[S_k^2 \mathbf{1}_{A_j}] \ge \mathbb{E}[S_j^2 \mathbf{1}_{A_j}]$ với $k \ge j$. Vì $c_k^2 - c_{k+1}^2 \ge 0$,
$$ \mathbb{E}[Z \mathbf{1}_{A_j}] \ge \Big( \sum_{k=j}^{n-1} (c_k^2 - c_{k+1}^2) + c_n^2 \Big) \mathbb{E}[S_j^2 \mathbf{1}_{A_j}] = c_j^2 \, \mathbb{E}[S_j^2 \mathbf{1}_{A_j}] \ge \lambda^2 \, \mathbb{P}(A_j) . $$
Cộng theo $j$: $\mathbb{E}[Z] \ge \lambda^2 \, \mathbb{P}(\max_{m \le k \le n} c_k |S_k| \ge \lambda)$.
2. Với $c_k = 1$ và $m = 1$, vế phải là $\sum_{k \le n} \sigma_k^2 / \lambda^2 = \operatorname{Var}(S_n) / \lambda^2$.
3. Áp dụng nó cho $X_k - \mathbb{E}[X_k]$ với $c_k = 1/k$, và cho $n \to \infty$:
$$ \mathbb{P}\Big( \sup_{k \ge m} \frac{|S_k|}{k} \ge \lambda \Big) \le \frac{1}{\lambda^2} \Big( \frac{1}{m^2} \sum_{k \le m} \sigma_k^2 + \sum_{k > m} \frac{\sigma_k^2}{k^2} \Big) . $$
Số hạng thứ hai dần tới $0$ khi $m \to \infty$. Với số hạng thứ nhất, cố định $K < m$. Khi đó $\frac{1}{m^2} \sum_{k \le m} \sigma_k^2 \le \frac{1}{m^2} \sum_{k \le K} \sigma_k^2 + \sum_{k > K} \sigma_k^2 / k^2$, và vế phải nhỏ khi $K$ lớn rồi $m$ lớn. Vậy xác suất dần tới $0$ khi $m \to \infty$. Biến cố $\{\limsup_k |S_k| / k > \lambda\}$ nằm trong mỗi biến cố này, nên nó có xác suất $0$, với mỗi $\lambda > 0$.
:::

::: solution exr:slaw-levy-equivalence
1. Gọi $S$ là giới hạn theo xác suất. Chọn $m_0$ sao cho $\mathbb{P}(|S_n - S| \ge \varepsilon/2) \le \varepsilon/2$ với mọi $n \ge m_0$. Với $m, n \ge m_0$, $\mathbb{P}(|S_n - S_m| \ge \varepsilon) \le \mathbb{P}(|S_n - S| \ge \varepsilon/2) + \mathbb{P}(|S_m - S| \ge \varepsilon/2) \le \varepsilon$.
2. Các số hạng $X_{m+1}, \ldots, X_n$ độc lập và đối xứng, với các tổng riêng $S_k - S_m$. Theo @prop:slaw-levy-inequality, $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \varepsilon) \le 2 \, \mathbb{P}(|S_n - S_m| \ge \varepsilon) \le 2 \varepsilon$.
3. Cho $n \to \infty$. Các biến cố tăng, nên $\mathbb{P}(\sup_{k > m} |S_k - S_m| \ge \varepsilon) \le 2 \varepsilon$. Đặt $W = \lim_m \sup_{k, l > m} |S_k - S_l|$. Vì $|S_k - S_l| \le |S_k - S_m| + |S_l - S_m|$, ta có $\mathbb{P}(W \ge 2\varepsilon) \le 2\varepsilon$ với mỗi $\varepsilon > 0$. Vậy $W = 0$ hầu chắc chắn, quỹ đạo là một dãy Cauchy, và $S_n$ hội tụ hầu chắc chắn.
:::

::: solution exr:slaw-marcinkiewicz
Đặt $b_n = n^{1/p}$ và $Y_n = X_n \mathbf{1}\{|X_n| \le b_n\}$.

Bước 1. $\sum_n \mathbb{P}(|X_n| > b_n) = \sum_n \mathbb{P}(|X_1|^p > n) \le \mathbb{E}[|X_1|^p] < \infty$ theo @prop:fub-tail-formula. Vậy $X_n = Y_n$ với $n$ lớn, và $\frac{1}{b_n} \sum_{k \le n} (X_k - Y_k) \to 0$ hầu chắc chắn.

Bước 2. Với $y \ge 1$, $\sum_{n \ge y} n^{-2/p} \le C y^{1 - 2/p}$ với một hằng số $C$, vì $2/p > 1$. Chỗ này dùng $p < 2$. Vậy, với $y = \max(|X_1|^p, 1)$,
$$ \sum_n \frac{\operatorname{Var}(Y_n)}{b_n^2} \le \mathbb{E}\Big[ X_1^2 \sum_{n \ge y} n^{-2/p} \Big] \le C \, \mathbb{E}\big[ X_1^2 \, y^{1 - 2/p} \big] \le C \, \mathbb{E}[|X_1|^p] + C . $$
Theo @thm:slaw-variance-series, $\sum_n (Y_n - \mathbb{E}[Y_n]) / b_n$ hội tụ hầu chắc chắn.

Bước 3. Vì $\mathbb{E}[X_1] = 0$, $|\mathbb{E}[Y_n]| = |\mathbb{E}[X_1 \mathbf{1}\{|X_1| > b_n\}]| \le \mathbb{E}[|X_1| \mathbf{1}\{|X_1|^p > n\}]$. Với $y > 0$, $\sum_{n < y} n^{-1/p} \le y^{1 - 1/p} / (1 - 1/p)$, vì $1/p < 1$. Chỗ này dùng $p > 1$. Vậy
$$ \sum_n \frac{|\mathbb{E}[Y_n]|}{b_n} \le \mathbb{E}\Big[ |X_1| \sum_{n < |X_1|^p} n^{-1/p} \Big] \le \frac{\mathbb{E}[|X_1|^p]}{1 - 1/p} < \infty . $$
Do đó $\sum_n Y_n / b_n$ hội tụ hầu chắc chắn, và @lem:slaw-kronecker cho $\frac{1}{b_n} \sum_{k \le n} Y_k \to 0$. Kết hợp với Bước 1, $S_n / n^{1/p} \to 0$ hầu chắc chắn.
:::

::: solution exr:slaw-glivenko-free
1. Đặt $F^{-1}(u) = \inf\{x : F(x) \ge u\}$. Vì $F$ tăng và liên tục phải, $F^{-1}(u) \le x$ khi và chỉ khi $u \le F(x)$. Vậy $\mathbb{P}(X_k \le x) = \mathbb{P}(U_k \le F(x)) = F(x)$.
2. Gọi $G_n$ là hàm phân phối thực nghiệm của $U_1, \ldots, U_n$. Theo phần 1, $F_n(x) = G_n(F(x))$, nên $D_n = \sup_x |G_n(F(x)) - F(x)|$. Vì $F$ liên tục, $F(\mathbb{R})$ chứa $(0, 1)$. Hầu chắc chắn không có $U_k$ nào bằng $0$ hoặc $1$, và khi đó cận trên đúng của $|G_n(u) - u|$ trên $(0, 1)$ bằng cận trên đúng trên $[0, 1]$. Vậy, hầu chắc chắn, $D_n$ bằng khoảng cách ứng với mẫu đều, và phân phối của nó không phụ thuộc vào $F$.
3. Với phân phối đều, lấy $x \in [j/m, (j+1)/m]$. Vì $G_n$ và $x$ tăng,
$$ G_n(j/m) - j/m - 1/m \le G_n(x) - x \le G_n((j+1)/m) - (j+1)/m + 1/m . $$
Vậy $D_n \le \max_{j \le m} |G_n(j/m) - j/m| + 1/m$, và giá trị lớn nhất trên $m + 1$ điểm cố định dần tới $0$ hầu chắc chắn theo luật mạnh. Do đó $\limsup_n D_n \le 1/m$ với mỗi $m$. Theo phần 2, điều này chứng minh kết quả cho mỗi $F$ liên tục.
:::

::: solution exr:slaw-kolmogorov-1928
Bài báo chứng minh hai bất đẳng thức cho các biến độc lập có kỳ vọng $0$ và phương sai hữu hạn: cận trên của @thm:slaw-maximal, và một cận dưới cho các số hạng bị chặn, có dạng như @lem:slaw-lower-maximal. Với hai bất đẳng thức này, bài báo chứng minh định lý ba chuỗi: chuỗi hội tụ hầu chắc chắn khi và chỉ khi ba chuỗi của @thm:slaw-three-series hội tụ, và trong trường hợp ngược lại nó phân kỳ hầu chắc chắn. Phần điều kiện đủ giống như ở đây, qua kết quả của Khinchin và Kolmogorov cho các chuỗi có tổng các phương sai hữu hạn [@khinchinkolmogorov1925].

Chương này chứng minh định lý chuỗi dưới dạng @thm:slaw-three-series. Với điều kiện cần, trước hết chương này đối xứng hóa bằng một bản sao độc lập, để chuỗi (ii) không còn vai trò gì, và dùng bất đẳng thức cực đại dưới để chỉ ra rằng chuỗi (iii) hội tụ. Sau đó chuỗi (ii) suy ra từ @thm:slaw-variance-series.

Với ghi chú năm 1930 [@kolmogorov1930], đặt $Z_n = (X_n - \mathbb{E}[X_n]) / n$. Các $Z_n$ độc lập và đã quy tâm, với $\sum_n \operatorname{Var}(Z_n) = \sum_n \operatorname{Var}(X_n) / n^2 < \infty$. Vậy $\sum_n Z_n$ hội tụ hầu chắc chắn, theo nửa điều kiện đủ của định lý chuỗi (@thm:slaw-variance-series). Trên mỗi quỹ đạo mà chuỗi này hội tụ, @lem:slaw-kronecker với $b_n = n$ cho $(S_n - \mathbb{E}[S_n]) / n \to 0$. Đây chính là @thm:slaw-kolmogorov.
:::

::: solution exr:slaw-khinchin-1924
Bài báo chứng minh rằng, với các phép thử Bernoulli có xác suất thành công $p$ và số lần thành công $m_n$ trong $n$ phép thử, $\limsup_n (m_n - np) / \sqrt{2 p (1 - p) n \log \log n} = 1$ hầu chắc chắn. Với các dấu cân đối, $S_n = 2 m_n - n$ với $p = \frac12$, và đây là @prop:slaw-lil với $\sigma^2 = 1$.

Với nửa cận trên, đặt $h(n) = \sqrt{2 n \log \log n}$, hàm này tăng khi $n \ge 3$. Trước hết là cận đuôi: $\mathbb{E}[e^{t S_n}] = \cosh(t)^n \le e^{n t^2 / 2}$, vì $\cosh t = \sum_j t^{2j}/(2j)! \le \sum_j t^{2j} / (2^j j!)$. Bất đẳng thức Markov với $t = x/n$ cho $\mathbb{P}(S_n \ge x) \le e^{-x^2/(2n)}$.

Cố định $\varepsilon > 0$ và $1 < \theta < (1 + \varepsilon)^2$, và đặt $n_k = \lfloor \theta^k \rfloor$. Theo @prop:slaw-levy-inequality,
$$ \mathbb{P}\Big( \max_{n \le n_{k+1}} S_n \ge (1 + \varepsilon) h(n_k) \Big) \le 2 \exp\Big( -\frac{(1 + \varepsilon)^2 n_k \log \log n_k}{n_{k+1}} \Big) . $$
Vì $n_k / n_{k+1} \to 1/\theta$, số mũ ít nhất bằng $\gamma \log \log n_k$ với $k$ lớn, trong đó $\gamma = (1 + \varepsilon)^2 / \theta' > 1$ với một $\theta' > \theta$ nào đó thỏa $(1+\varepsilon)^2 > \theta'$. Vậy cận không vượt quá $2 (\log n_k)^{-\gamma}$, đại lượng có cấp $k^{-\gamma}$ và có tổng hữu hạn. Theo @thm:borel-cantelli-first, với $k$ lớn, $\max_{n \le n_{k+1}} S_n < (1 + \varepsilon) h(n_k)$. Với $n_k \le n \le n_{k+1}$, điều này cho $S_n < (1 + \varepsilon) h(n_k) \le (1 + \varepsilon) h(n)$.
:::

::: solution exr:slaw-table-compute
1. Chương trình in ra, cho ba chuỗi (i), (ii) và (iii):

| $b$ | $N$ | (i) | (ii) | (iii) |
| --- | --- | --- | --- | --- |
| $0.5$ | $10^3$ | $0.3220$ | $2.9906$ | $3.5838$ |
| $0.5$ | $10^6$ | $0.3225$ | $4.2404$ | $4.5241$ |
| $0.3$ | $10^3$ | $0.3220$ | $5.4560$ | $3.4937$ |
| $0.3$ | $10^6$ | $0.3225$ | $15.3845$ | $4.4328$ |

2. Giá trị $n$ vượt quá $c = 1$ chỉ khi $n \ge 2$, nên (i) là $\sum_{n \ge 2} 1/(2n^2) = (\pi^2/6 - 1)/2 = 0.3225$. Với $n \ge 2$, $\mathbb{E}[Y_n] = (1 - q_n) n^{-0.6} \cdot \frac12 n^{-b}$, có cấp $\frac12 n^{-0.6-b}$. Vậy (ii) hội tụ khi $b = 0.5$, với phần đuôi sau $N$ vào khoảng $\int_N^\infty \frac12 x^{-1.1} \, dx = 5 N^{-0.1}$. Phần đuôi này bằng $2.51$ tại $N = 10^3$ và $1.26$ tại $N = 10^6$, và cả hai ước lượng đều cho giới hạn $5.50$. Với $b = 0.3$, các số hạng có cấp $\frac12 n^{-0.9}$ và (ii) phân kỳ như $5 N^{0.1}$, tăng thêm $9.9$ từ $N = 10^3$ đến $N = 10^6$; chương trình cho thấy $9.93$. Chuỗi (iii) có các số hạng cấp $n^{-1.2}$ và hội tụ với cả hai giá trị của $b$. Vậy $\sum_n X_n$ hội tụ hầu chắc chắn khi $b = 0.5$ và phân kỳ hầu chắc chắn khi $b = 0.3$.
3. Các quỹ đạo tại $n = 10, 10^2, \ldots, 10^6$:

| $b$ | hạt giống | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $0.5$ | $14$ | $1.350$ | $0.962$ | $2.314$ | $2.812$ | $3.550$ | $3.709$ |
| $0.5$ | $15$ | $3.116$ | $2.717$ | $4.906$ | $5.563$ | $5.572$ | $5.637$ |
| $0.5$ | $16$ | $0.801$ | $1.617$ | $2.129$ | $2.320$ | $2.632$ | $2.904$ |
| $0.3$ | $14$ | $2.220$ | $3.276$ | $6.098$ | $8.693$ | $12.206$ | $16.185$ |
| $0.3$ | $15$ | $3.877$ | $4.384$ | $7.840$ | $10.443$ | $13.282$ | $17.095$ |
| $0.3$ | $16$ | $2.120$ | $3.735$ | $5.503$ | $7.738$ | $10.801$ | $14.881$ |

Với $b = 0.5$, các bước nhỏ dần, và độ trôi còn lại là phần đuôi $1.26$ của (ii). Với $b = 0.3$, ở gần cuối các quỹ đạo tăng khoảng $4$ mỗi khi nhân lên $10$ lần, và chúng bám theo chuỗi (ii), có giá trị $15.38$ tại $10^6$. Theo @thm:borel-cantelli-first, các giá trị hiếm $X_n = n$ chỉ xuất hiện vài lần, và chúng làm dịch chuyển quỹ đạo nhưng không thay đổi xu hướng của nó.
:::

::: solution exr:slaw-lean
```lean
open MeasureTheory ProbabilityTheory Filter Topology Finset

example {Ω : Type*} {m : MeasurableSpace Ω} (μ : Measure Ω) [IsProbabilityMeasure μ]
    (X : ℕ → Ω → ℝ) (hint : Integrable (fun ω ↦ X 0 ω ^ 2) μ)
    (hindep : iIndepFun X μ) (hident : ∀ i, IdentDistrib (X i) (X 0) μ μ) :
    ∀ᵐ ω ∂μ, Tendsto (fun n : ℕ ↦ (n : ℝ)⁻¹ • ∑ i ∈ range n, X i ω ^ 2) atTop
      (𝓝 μ[fun ω ↦ X 0 ω ^ 2]) := by
  have hsq : iIndepFun (fun i ω ↦ X i ω ^ 2) μ :=
    hindep.comp (fun _ x ↦ x ^ 2) (fun _ ↦ measurable_id.pow_const 2)
  exact strong_law_ae (fun i ω ↦ X i ω ^ 2) hint
    (fun i j hij ↦ hsq.indepFun hij)
    (fun i ↦ (hident i).comp (measurable_id.pow_const 2))
```

Các bình phương nhận được bằng cách hợp các $X_i$ với ánh xạ đo được $x \mapsto x^2$. `iIndepFun.comp` giữ nguyên tính độc lập toàn phần, và `iIndepFun.indepFun` cho tính độc lập đôi một mà `strong_law_ae` yêu cầu. `IdentDistrib.comp` cho biết mỗi $X_i^2$ có phân phối của $X_0^2$. Luật mạnh trong Mathlib là dạng của Etemadi (@thm:fub-strong-law), dạng này chỉ cần tính độc lập đôi một.
:::
