---
title: Bài tập
source: content/P2-statistics/03-point-estimation/exercises.md
source_hash: "de04a2b8"
translator: agent
reviewed_by: ""
---

::: exercise exr:pest-three-biases {level=1}
Cho $X_1, \dots, X_n$ là một mẫu với trung bình $\mu$ và phương sai $\sigma^2$, với $n \ge 2$. Xét các ước lượng $T_1 = X_1$, $T_2 = \frac{X_1 + X_2}{2}$ và $T_3 = \frac{1}{n+1} \sum_{i=1}^n X_i$ của $\mu$.

1. Tìm độ chệch và phương sai của mỗi ước lượng.
2. Tìm sai số bình phương trung bình của mỗi ước lượng, và của $\bar X_n$.
3. Với $n = 9$ và $\sigma = 1$, với những $\mu$ nào thì $T_3$ có sai số bình phương trung bình nhỏ hơn $\bar X_n$?
:::

::: exercise exr:pest-mse-mean {level=1}
Cho $X_1, \dots, X_n$ có phân phối Bernoulli với tham số $p$.

1. Tìm sai số bình phương trung bình của $\bar X_n$ như một ước lượng của $p$.
2. Tìm giá trị lớn nhất của nó trên $p \in [0, 1]$.
3. $n$ phải lớn bao nhiêu để sai số bình phương trung bình không vượt quá $0.001$ với mọi $p$?
:::

::: exercise exr:pest-poisson-moments {level=1}
Kenji đếm số ô tô đi qua cửa sổ nhà cậu trong 8 khoảng thời gian một phút: 2, 0, 3, 1, 1, 4, 2, 3.

1. Giả sử một mô hình Poisson. Tìm giá trị ước lượng theo phương pháp mômen của $\lambda$ từ mômen thứ nhất.
2. Phân phối Poisson cũng có phương sai $\lambda$. Tìm giá trị ước lượng $\hat\sigma_n^2$ của phương sai. Mômen thứ hai có cho cùng giá trị ước lượng của $\lambda$ không?
3. Ước lượng xác suất của một phút không có ô tô nào, bằng cách thay giá trị ước lượng của phần 1 vào $e^{-\lambda}$.
:::

::: exercise exr:pest-s2-normal-mse {level=2}
Cho $X_1, \dots, X_{10}$ là một mẫu chuẩn với $\sigma^2 = 9$, và $W = \sum_i (X_i - \bar X)^2$.

1. Tìm độ chệch, phương sai và sai số bình phương trung bình của $\frac W9$, $\frac{W}{10}$ và $\frac{W}{11}$ như những ước lượng của $\sigma^2$.
2. Sai số bình phương trung bình của $\frac{W}{11}$ thấp hơn của $S^2$ bao nhiêu phần trăm?
3. Chứng minh rằng với mọi $n \ge 2$, tỉ số của các sai số bình phương trung bình của $\frac{W}{n+1}$ và $S_n^2$ là $\frac{n-1}{n+1}$.
:::

::: exercise exr:pest-uniform-multiple {level=2}
1. Trong mô hình đều trên $(0, \theta)$, tìm hằng số $c$ cực tiểu hóa sai số bình phương trung bình của $cM_n$, và chứng minh rằng sai số nhỏ nhất là $\frac{\theta^2}{(n+1)^2}$. So sánh với $\frac{\theta^2}{n(n+2)}$ của bội không chệch.
2. Trong mô hình số sê-ri, dùng $E_N M(M+1) = \frac{n(N+1)(N+2)}{n+2}$ từ chứng minh của @prop:pest-uniform-max để chứng minh rằng
$$ \operatorname{Var}_N M = \frac{n(N + 1)(N - n)}{(n + 1)^2 (n + 2)} , $$
và suy ra phương sai của $(1 + \frac1n)M - 1$.
:::

::: exercise exr:pest-factorization-four {level=2}
Dùng @thm:pest-factorization để tìm một thống kê đủ trong mỗi mô hình, với một mẫu $X_1, \dots, X_n$.

1. $\mathcal{N}(\mu, 1)$ với $\mu$ chưa biết.
2. $\mathcal{N}(0, \sigma^2)$ với $\sigma^2$ chưa biết.
3. Phân phối gamma với hình dạng $\alpha$ đã biết và tốc độ $\beta$ chưa biết.
4. Phân phối đều trên $(\theta, \theta + 1)$ với $\theta \in \mathbb{R}$. Ở đây thống kê đủ có hai thành phần, dù $\theta$ chỉ có một.
:::

::: exercise exr:pest-beta-family {level=2}
1. Viết phân phối beta với hàm mật độ $\frac{x^{\alpha - 1}(1 - x)^{\beta - 1}}{B(\alpha, \beta)}$ trên $(0, 1)$ (@def:beta-law) dưới dạng một họ mũ hai tham số. Chỉ ra $h$, $T$, $\eta$ và $B(\theta)$.
2. Tìm một thống kê đủ cho một mẫu cỡ $n$.
3. Với $\beta = 1$ cố định, tìm $A(\eta)$ cho tham số tự nhiên $\eta = \alpha$ và dùng @prop:pest-expfam-moments để tìm $E \log X$.
:::

::: exercise exr:pest-s2-consistent {level=2}
Cho $X_1, X_2, \dots$ là một mẫu với $E X_1^4 < \infty$, phương sai $\sigma^2$ và mômen trung tâm bậc bốn $\mu_4$. Có thể chứng minh rằng
$$ \operatorname{Var} S_n^2 = \frac1n \Big( \mu_4 - \frac{n - 3}{n - 1} \sigma^4 \Big) . $$

1. Dùng công thức này và @prop:pest-mse-consistent để chứng minh rằng $S_n^2$ vững cho $\sigma^2$.
2. Kiểm tra công thức với dữ liệu chuẩn, khi $\mu_4 = 3\sigma^4$, đối chiếu với @prop:pest-s2-mse.
:::

::: exercise exr:pest-identifiable {level=2}
Ana cân một vật có khối lượng chưa biết $\mu_1$ trên một cái cân có độ lệch chưa biết $\mu_2$. Mỗi lần đọc là $X_i \sim \mathcal{N}(\mu_1 + \mu_2, 1)$, độc lập.

1. Chứng minh rằng mô hình với $\theta = (\mu_1, \mu_2) \in \mathbb{R}^2$ không khả định.
2. Những hàm $g(\mu_1, \mu_2)$ nào có thể có một ước lượng vững?
3. Ana cũng cân một vật chuẩn có khối lượng đã biết 1 kg, với các lần đọc $Y_j \sim \mathcal{N}(1 + \mu_2, 1)$. Chứng minh rằng mô hình đồng thời cho các $X_i$ và $Y_j$ khả định, và đưa ra các ước lượng vững của $\mu_1$ và $\mu_2$.
:::

::: exercise exr:pest-capture-bias {level=2}
Trong mô hình bắt thả, cho $K$ có phân phối siêu bội với các tham số $N$, $M$ và $n$.

1. Chứng minh rằng $P_N(K = 0) > 0$ khi $N - M \ge n$. Giải thích vì sao $\hat N = \frac{nM}{K}$ không có trung bình hữu hạn.
2. Dùng $\frac{1}{k+1} \binom Mk = \frac{1}{M+1} \binom{M+1}{k+1}$ và đẳng thức Vandermonde để chứng minh rằng
$$ E_N \Big[ \frac{(M + 1)(n + 1)}{K + 1} \Big] = N + 1 - \frac{(n + 1) \binom{N - M}{n + 1}}{\binom Nn} . $$
3. Suy ra rằng $\tilde N = \frac{(M + 1)(n + 1)}{K + 1} - 1$ không chệch cho $N$ khi $M + n \ge N$. Tính $\tilde N$ với dữ liệu của Minh.
:::

::: exercise exr:pest-compute {level=2 compute=true}
Dùng gói `examples/P2/estimate` với bộ lấy mẫu `Uniform(1)`, $n = 10$ và $R = 100000$ lần lặp để ước lượng độ chệch, phương sai và sai số bình phương trung bình của bốn ước lượng của $\theta = 1$: $2\bar X_n$, $M_n$, $\frac{n+1}{n} M_n$ và $\frac{n+2}{n+1} M_n$. Viết ước lượng cuối cùng và $2\bar X_n$ thành những hàm nhỏ có kiểu `Estimator`.

1. So sánh mỗi giá trị ước lượng với giá trị chính xác từ @prop:pest-uniform-max và @exr:pest-uniform-multiple. Các chênh lệch có nằm trong 3 sai số chuẩn không?
2. Lặp lại với $n = 100$. Các sai số bình phương trung bình thay đổi theo $n$ như thế nào?
3. Chạy cùng chương trình với bộ lấy mẫu `Normal(0, 1)` thay cho `Uniform(1)` và các ước lượng $\bar X_n$ và `Median` của $\mu = 0$, với $n = 11$. So sánh tỉ số của các phương sai với giới hạn $\frac2\pi$ và với giá trị chính xác trong @pit:pest-efficiency-asymptotic.
:::

::: exercise exr:pest-rb-convex {level=3}
Cho $L$ là một hàm lồi trên $\mathbb{R}$, và định nghĩa rủi ro $R_\delta(\theta) = E_\theta L\big(\delta - g(\theta)\big)$. Cho $T$ đủ và $\delta^* = E(\delta \mid T)$.

1. Chứng minh rằng $R_{\delta^*}(\theta) \le R_\delta(\theta)$ với mọi $\theta$, bằng dạng có điều kiện của bất đẳng thức Jensen, $L(E(Y \mid T)) \le E(L(Y) \mid T)$.
2. Suy ra phần 2 của @thm:pest-rao-blackwell, dưới dạng một bất đẳng thức, từ phần 1.
3. Cho một ví dụ về một hàm tổn thất không lồi mà kết luận không đúng. (Thử $L(u) = 1\{|u| > c\}$ trong mô hình Bernoulli.)
:::

::: exercise exr:pest-order-sufficient {level=3}
Cho $X_1, \dots, X_n$ độc lập với một hàm khối xác suất chung $f(x; \theta)$ trên một tập đếm được, và cho $X_{(1)} \le \dots \le X_{(n)}$ là mẫu đã sắp xếp, các [[sample-order-statistic|thống kê thứ tự]] của @def:desc-order-statistics.

1. Chứng minh bằng @thm:pest-factorization rằng mẫu đã sắp xếp đủ cho $\theta$, dù mô hình là gì.
2. Tính trực tiếp phân phối có điều kiện của $(X_1, \dots, X_n)$ khi biết mẫu đã sắp xếp, khi $n$ giá trị phân biệt. Điều gì thay đổi khi một số giá trị lặp lại?
:::

::: exercise exr:pest-mvu-poisson-one {level=3}
Cho $X_1, \dots, X_n$ là một mẫu Poisson, $n \ge 2$, và $T = \sum_i X_i$. Ta muốn ước lượng $g(\lambda) = P_\lambda(X_1 = 1) = \lambda e^{-\lambda}$.

1. Bắt đầu từ $\delta = 1\{X_1 = 1\}$ và chứng minh rằng $E(\delta \mid T) = \frac Tn \big( 1 - \frac1n \big)^{T - 1}$.
2. Chứng minh rằng đây là ước lượng không chệch phương sai nhỏ nhất của $\lambda e^{-\lambda}$.
3. Kiểm tra trực tiếp tính không chệch bằng hàm sinh xác suất của $T$.
:::

::: exercise exr:pest-gamma-consistency {level=3}
1. Chứng minh rằng các ước lượng theo phương pháp mômen $\hat\alpha$ và $\hat\beta$ của @ex:pest-gamma-moments vững mạnh. Nêu rõ những mômen nào của phân phối gamma bạn dùng.
2. Trong mô hình mũ ($\alpha = 1$ đã biết), phương pháp mômen cho $\hat\lambda = \frac{1}{\bar X_n}$. Dùng phân phối gamma của $\sum_i X_i$ (@thm:gamma-mean-variance và hàm mật độ của nó), chứng minh rằng $E_\lambda \hat\lambda = \frac{n}{n - 1} \lambda$ với $n \ge 2$.
3. Chứng minh rằng $\frac{n - 1}{\sum_i X_i}$ là ước lượng không chệch phương sai nhỏ nhất của $\lambda$, và nó vững.
:::

::: exercise exr:pest-pearson-crabs {level=4 source=pearson1894}
Năm 1894 Karl Pearson khớp một hỗn hợp của hai phân phối chuẩn với các số đo của loài cua bằng cách cân bằng năm mômen, và đưa bài toán về một phương trình bậc 9. Sau đây là một phiên bản nhỏ hơn. Cho một quan sát có hàm mật độ $\lambda \varphi(x - \mu) + (1 - \lambda) \varphi(x - \nu)$, với các phương sai đơn vị đã biết và $\mu < \nu$, như trong @ex:pest-mixture-labels.

1. Viết $X = Y + Z$, trong đó $Y$ nhận giá trị $\mu$ với xác suất $\lambda$ và $\nu$ với xác suất $1 - \lambda$, và $Z \sim \mathcal{N}(0, 1)$ độc lập với $Y$. Tìm trung bình $m$, phương sai $v$ và mômen trung tâm bậc ba $k_3$ của $X$ theo $\lambda$, $\mu$ và $d = \nu - \mu$.
2. Chứng minh rằng $v - 1 = \lambda(1 - \lambda) d^2$ và $k_3 = \lambda(1 - \lambda)(2\lambda - 1) d^3$. Giải tìm $\lambda$, $d$ và $\mu$ khi $v > 1$ và $k_3 \ne 0$. Có bao nhiêu nghiệm?
3. Điều gì hỏng khi mẫu cho $\hat v \le 1$? Liên hệ điều này với @pit:pest-moments-outside.
4. Với các phương sai chưa biết, Pearson cần năm mômen và phương trình bậc 9, phương trình này có thể có nhiều hơn một nghiệm chấp nhận được [@amendola2016]. Giải thích vì sao một mômen thứ sáu có thể chọn giữa hai nghiệm, và vì sao bản thân lựa chọn này là ngẫu nhiên.
:::

::: exercise exr:pest-tanks {level=4 source=ruggles1947}
Trong Chiến tranh thế giới thứ hai, các nhà phân tích ở Đại sứ quán Mỹ tại London ước lượng sản lượng lốp xe, xe tăng và các thiết bị khác của Đức từ số sê-ri trên những món đồ thu được [@ruggles1947]. Sau chiến tranh các giá trị ước lượng được so sánh với hồ sơ của Đức, và chúng gần đúng hơn các ước tính của tình báo thông thường [@simon2023].

1. Giả sử số sê-ri của 4 xe tăng thu được trong một tháng là 31, 116, 68 và 140, trong số $1, \dots, N$. Tính hai giá trị ước lượng không chệch của @prop:pest-uniform-max và sai số chuẩn ước lượng của chúng.
2. Chứng minh rằng giá trị lớn nhất $M$ đủ cho $N$ trong mô hình số sê-ri.
3. Chứng minh rằng $M$ đầy đủ.
4. Kết luận rằng $(1 + \frac1n)M - 1$ là ước lượng không chệch phương sai nhỏ nhất của $N$. Mô hình thay đổi thế nào khi nhiều nhà máy dùng các dải số riêng?
:::

## Cùng trao đổi

- Bạn có thể dùng một ước lượng có độ chệch 0 và phương sai lớn, hoặc một ước lượng có độ chệch nhỏ và phương sai nhỏ. Bạn sẽ chọn ước lượng nào để ước lượng kích thước một đàn cá nhằm đặt hạn ngạch đánh bắt? Câu trả lời có phụ thuộc vào ai phải trả giá cho một sai số theo mỗi chiều không?
- Tính đủ nói rằng thứ tự các lần tung đồng xu không mang thông tin nào về $p$. Thảo luận trong nhóm một trường hợp mà thứ tự các kết quả có ý nghĩa, và điều đó nói gì về mô hình.
- Phương pháp số sê-ri đã thắng các báo cáo tình báo trong chiến tranh. Thảo luận vì sao một mô hình thống kê đơn giản có thể thắng phán đoán của chuyên gia, và khi nào thì có thể không.
