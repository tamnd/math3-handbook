---
title: Bài tập
source: content/P2-statistics/09-bootstrap/exercises.md
source_hash: "55303023"
translator: agent
reviewed_by: ""
---

::: exercise exr:boot-small-laws {level=1}
1. Với dữ liệu 1, 2, 6 của @ex:boot-three-points, tìm phân phối bootstrap của giá trị lớn nhất $X_{(3)}^*$ của một mẫu lấy lại, và của giá trị nhỏ nhất $X_{(1)}^*$.
2. Với dữ liệu 3, 7, tìm phân phối bootstrap của phương sai thế vào $\hat\sigma^{2*}$ của một mẫu lấy lại, và ước lượng bootstrap của độ chệch của $\hat\sigma^2$.
:::

::: exercise exr:boot-plug-in-data {level=1}
Mai ghi lại số phút cô chờ xe buýt trong tám buổi sáng: 3, 5, 5, 6, 8, 9, 12, 16.

1. Tìm các ước lượng thế vào của trung bình, phương sai và trung vị, và phương sai mẫu $s^2$.
2. Tìm ước lượng thế vào của $P(X > 10)$.
3. Tìm ước lượng thế vào của mômen trung tâm bậc ba $E(X - \mu)^3$, và của độ xiên, tức mômen trung tâm bậc ba chia cho $\sigma^3$.
:::

::: exercise exr:boot-percentile-given {level=1}
Hai mươi trung bình bootstrap của dữ liệu giấc ngủ được rút ra và sắp xếp. Mười giá trị đầu là 0.97, 0.98, 1.09, 1.17, 1.20, 1.34, 1.37, 1.44, 1.50 và 1.73. Mười giá trị cuối là 1.75, 1.77, 1.89, 1.90, 1.90, 1.98, 2.03, 2.05, 2.22, 2.69. Trung bình dữ liệu là 1.58.

1. Tìm khoảng phân vị 90% và khoảng cơ bản 90%, với quy ước phân vị của @alg:boot-percentile.
2. Độ lệch chuẩn của hai mươi giá trị là 0.455. Tìm khoảng chuẩn 90%, với $z_{0.05} = 1.645$.
3. Tìm khoảng phân vị 80%. Vì sao $B = 20$ là quá nhỏ cho một khoảng 95%?
:::

::: exercise exr:boot-count-resamples {level=2}
1. Có bao nhiêu mẫu lấy lại có thứ tự của $n$ điểm? So sánh với số $\binom{2n-1}{n}$ mẫu lấy lại phân biệt của @thm:boot-distinct-resamples khi $n = 5$.
2. Dùng @eq:boot-multinomial để chứng tỏ rằng trong các mẫu lấy lại phân biệt của $n$ giá trị phân biệt, chính dữ liệu, với mọi số đếm bằng 1, có xác suất lớn nhất.
:::

::: exercise exr:boot-median-three {level=2}
Lại lấy dữ liệu 1, 2, 6, và trung vị $\hat\theta = x_{(2)} = 2$.

1. Chứng tỏ rằng trung vị của một mẫu lấy lại bằng 1 với xác suất $\frac{7}{27}$, bằng 6 với xác suất $\frac{7}{27}$ và bằng 2 với xác suất $\frac{13}{27}$.
2. Tìm sai số chuẩn bootstrap lý tưởng và ước lượng bootstrap của độ chệch của trung vị.
:::

::: exercise exr:boot-jackknife-linear {level=2}
Cho $g$ là một hàm và $\hat\theta = \frac1n \sum_{i=1}^n g(x_i)$.

1. Chứng tỏ rằng ước lượng jackknife của độ chệch của $\hat\theta$ bằng 0.
2. Chứng tỏ rằng $v_J = \frac{S_g^2}{n}$, trong đó $S_g^2$ là phương sai mẫu của các giá trị $g(x_1), \dots, g(x_n)$.
3. Dùng phần 2 để tìm sai số chuẩn jackknife của ước lượng thế vào của $P(X > 10)$ với dữ liệu của @exr:boot-plug-in-data.
:::

::: exercise exr:boot-jackknife-variance {level=2}
Cho $\hat\theta = \hat\sigma_n^2$, phương sai thế vào của @prop:boot-plug-in-variance.

1. Chứng tỏ rằng $\sum_{j \ne i} (x_j - \bar x_{(i)})^2 = n\hat\sigma_n^2 - \frac{n}{n-1}(x_i - \bar x)^2$, trong đó $\bar x_{(i)}$ là trung bình khi bỏ $x_i$. Suy ra $\hat\theta_{(i)} = \frac{n}{n-1}\hat\sigma_n^2 - \frac{n}{(n-1)^2}(x_i - \bar x)^2$.
2. Suy ra $\hat\theta_{(\cdot)} = \frac{n(n-2)}{(n-1)^2} \hat\sigma_n^2$ và ước lượng đã hiệu chỉnh độ chệch $\hat\theta_J$ đúng bằng $S_n^2$.
3. Kiểm tra kết quả trên dữ liệu 1, 2, 6 của @chk:boot-jackknife.
:::

::: exercise exr:boot-percentile-monotone {level=2}
1. Khoảng phân vị 95% cho trung bình của dữ liệu giấc ngủ là $[0.96, 2.42]$, từ @ex:boot-sleep-intervals. Dùng @prop:boot-percentile-invariance để viết khoảng phân vị cho $e^{\mu}$ từ cùng các mẫu lấy lại.
2. Giả sử $\hat\theta = 0$, $q_{0.025}^* = -1$ và $q_{0.975}^* = 3$. Tìm khoảng cơ bản cho $\theta$, và khoảng cơ bản cho $e^\theta$ từ các bản lặp $e^{\hat\theta_b^*}$. Khoảng thứ hai có phải là ảnh của khoảng thứ nhất qua $u \mapsto e^u$ không?
:::

::: exercise exr:boot-bias-correction {level=2}
1. Chứng tỏ rằng ước lượng bootstrap lý tưởng của độ chệch của $\hat\sigma_n^2$ là $-\frac{\hat\sigma_n^2}{n}$. Dùng sự kiện rằng, dưới $P^*$, mẫu lấy lại là i.i.d. với phương sai $\hat\sigma_n^2$.
2. Chứng tỏ rằng ước lượng đã hiệu chỉnh độ chệch $2\hat\theta - E^*\hat\theta^*$ bằng $\hat\sigma_n^2 \big(1 + \frac1n\big)$, và nó không bằng $S_n^2$.
3. Tìm độ chệch của ước lượng đã hiệu chỉnh khi xem nó là một ước lượng của $\sigma^2$, và so sánh với @exr:boot-jackknife-variance.
:::

::: exercise exr:boot-compute {level=2 compute=true}
Dùng gói `examples/P2/bootstrap` để ước lượng xác suất phủ của các khoảng 95% bằng mô phỏng. Với mỗi mẫu trong $R = 1000$ mẫu, gọi `Percentile` và `BootstrapT` với $B = 999$, và lập khoảng cơ bản từ khoảng phân vị và ước lượng. Rút các mẫu bằng `rng.ExpFloat64` hoặc `rng.Float64` từ `math/rand/v2`.

1. Với trung bình của các mẫu mũ có trung bình 1 và $n = 10$, ước lượng xác suất phủ của khoảng phân vị, khoảng cơ bản và khoảng bootstrap-t. So sánh với @fig:boot-coverage.
2. Với trung vị của các mẫu mũ có $n = 11$, trung vị thật là $\log 2$. Ước lượng xác suất phủ của khoảng phân vị và khoảng cơ bản, với thống kê `Median`.
:::

::: exercise exr:boot-max-general {level=3}
Cho $X_1, \dots, X_n$ là i.i.d. từ một phân phối có hàm phân phối liên tục, sao cho dữ liệu phân biệt với xác suất 1.

1. Chứng tỏ rằng $P^*(X_{(n)}^* = X_{(n)}) \to 1 - e^{-1}$, như trong @thm:boot-max-fails, với mọi phân phối như vậy.
2. Chứng tỏ rằng giá trị lớn thứ hai của một mẫu lấy lại bằng $X_{(n)}$ với xác suất $1 - (1 - \frac1n)^n - (1 - \frac1n)^{n-1}$, và tìm giới hạn của nó.
:::

::: exercise exr:boot-jackknife-square {level=3}
Cho $\hat\theta = \bar x^2$, một ước lượng của $\mu^2$.

1. Chứng tỏ rằng $E\, \bar X_n^2 = \mu^2 + \frac{\sigma^2}{n}$, và từ @thm:boot-jackknife-bias kết luận rằng $\hat\theta_J$ không chệch.
2. Viết $\hat\theta_{(i)} = \big(\bar x + \frac{\bar x - x_i}{n-1}\big)^2$ và chứng tỏ rằng $\hat\theta_{(\cdot)} = \bar x^2 + \frac{S_n^2}{n(n-1)}$.
3. Suy ra $\hat\theta_J = \bar x^2 - \frac{S_n^2}{n}$, và kiểm tra trực tiếp kỳ vọng của nó.
:::

::: exercise exr:boot-basic-coverage {level=3}
Giả sử các điều kiện của @thm:boot-mean-consistent, và cho $q_p^*$ là các phân vị chính xác của phân phối bootstrap của $\bar X_n^*$, với $B = \infty$.

1. Chứng tỏ rằng khoảng cơ bản chứa $\mu$ khi và chỉ khi $q_{\alpha/2}^* - \bar X_n \le \bar X_n - \mu \le q_{1-\alpha/2}^* - \bar X_n$.
2. Dùng định lý và định lý giới hạn trung tâm để chứng tỏ rằng $\sqrt n (q_p^* - \bar X_n) \to \sigma z_{1-p}$ hầu chắc chắn, với $0 < p < 1$.
3. Kết luận rằng xác suất phủ của khoảng cơ bản tiến tới $1 - \alpha$. Chứng minh tương tự có dùng được cho khoảng phân vị không?
:::

::: exercise exr:boot-mc-se {level=3}
Khi biết dữ liệu, các bản lặp $\hat\theta_1^*, \dots, \hat\theta_B^*$ là i.i.d. với phương sai $\sigma^2$ và mômen trung tâm bậc bốn $\mu_4$.

1. Chứng tỏ rằng phương sai mẫu $V_B$ của các bản lặp thỏa mãn $\sqrt B (V_B - \sigma^2) \to \mathcal{N}(0, \mu_4 - \sigma^4)$ theo phân phối khi $B \to \infty$. Dùng khai triển của phương sai mẫu quanh trung bình của phân phối.
2. Áp dụng [[delta-method|phương pháp delta]] với $h(v) = \sqrt v$ để suy ra @eq:boot-se-mc, và chứng tỏ rằng nó cho $\frac{\sigma}{\sqrt{2B}}$ với một phân phối chuẩn.
3. Phân phối bootstrap của trung vị giấc ngủ có $\sigma = 0.229$ và độ nhọn $\frac{\mu_4}{\sigma^4} = 20.9$. Tính độ lệch chuẩn Monte Carlo với $B = 200$, và so sánh với giá trị chuẩn.
:::

::: exercise exr:boot-efron-median {level=4 source=efron1979}
Ví dụ đầu tiên về bootstrap của Efron là trung vị [@efron1979, Section 3]. Cho $n = 2m - 1$ lẻ, dữ liệu $x_{(1)} < \dots < x_{(n)}$ phân biệt, và $X_{(m)}^*$ là trung vị của một mẫu lấy lại.

1. Chứng tỏ rằng $P^*(X_{(m)}^* > x_{(l)}) = P\big( \operatorname{Bin}(n, \frac ln) \le m - 1 \big)$ với $l = 1, \dots, n$.
2. Suy ra một công thức cho $P^*(X_{(m)}^* = x_{(l)})$ và cho sai số chuẩn bootstrap lý tưởng của trung vị, không cần lấy mẫu lại.
3. Với trường hợp $n = 13$ của Efron, tính $P^*(X_{(7)}^* = x_{(7)})$.
:::

::: exercise exr:boot-bickel-freedman {level=4 source=bickel1981}
Bickel và Freedman chứng minh rằng bootstrap hợp lệ tiệm cận với nhiều thống kê, trong đó có trung bình chuẩn hóa Student, và đưa ra các phản ví dụ [@bickel1981]. Giả sử $E X_1^4 < \infty$ và $\sigma^2 > 0$, để chứng minh ngắn gọn.

1. Cho $S_n^{*2}$ là phương sai mẫu của một mẫu lấy lại. Chứng tỏ rằng, với hầu hết mọi dãy dữ liệu, $S_n^{*2} - \hat\sigma_n^2 \to 0$ theo xác suất $P^*$. Dùng bất đẳng thức Chebyshev khi biết dữ liệu.
2. Kết hợp phần 1 với @thm:boot-mean-consistent và bổ đề Slutsky, áp dụng dưới $P^*$, để chứng tỏ rằng phân phối bootstrap của $\frac{\sqrt n (\bar X_n^* - \bar X_n)}{S_n^*}$ tiến tới $\mathcal{N}(0, 1)$, đều theo $x$.
3. Suy ra rằng khoảng bootstrap-t cho trung bình có xác suất phủ tiệm cận $1 - \alpha$.
:::

::: exercise exr:boot-quenouille {level=4 source=quenouille1956}
Phép hiệu chỉnh độ chệch của Quenouille kết hợp các ước lượng từ mẫu và từ các mẫu nhỏ hơn [@quenouille1956]. @thm:boot-jackknife-bias khử số hạng $\frac ak$. Bây giờ giả sử $E\, \hat\theta = \theta + \frac ak + \frac{b}{k^2} + \frac{c}{k^3}$ với mọi cỡ mẫu $k$.

1. Cho $\hat\theta_{(\cdot\cdot)}$ là trung bình của thống kê trên $\binom n2$ mẫu bỏ đi hai giá trị. Tìm các trọng số $w_0, w_1, w_2$ sao cho $w_0 \hat\theta + w_1 \hat\theta_{(\cdot)} + w_2 \hat\theta_{(\cdot\cdot)}$ không còn các số hạng chứa $a$ và $b$.
2. Chứng tỏ rằng các trọng số là $\frac{n^2}{2}$, $-(n-1)^2$ và $\frac{(n-2)^2}{2}$, và tìm độ chệch còn lại.
:::

## Cùng trao đổi

- Một câu trả lời bootstrap phụ thuộc vào một hạt giống ngẫu nhiên. Hãy bàn xem một báo cáo nên nêu những gì để người đọc có thể tin vào một sai số chuẩn bootstrap.
- Lấy mẫu lại từ dữ liệu là coi mẫu như thể nó là tổng thể. Hãy bàn về một trường hợp mà một mẫu cỡ 1000 là bức tranh kém về tổng thể của nó, và khi đó bootstrap cho ta biết điều gì.
- Phương pháp jackknife và bootstrap đồng ý với nhau ở các thống kê trơn và bất đồng ở trung vị. Hãy thảo luận theo nhóm xem bạn sẽ chọn giữa hai phương pháp cho các câu trả lời khác nhau như thế nào, trước khi bạn thấy các câu trả lời.
