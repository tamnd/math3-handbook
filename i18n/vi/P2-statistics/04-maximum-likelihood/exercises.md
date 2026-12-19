---
title: Bài tập
source: content/P2-statistics/04-maximum-likelihood/exercises.md
source_hash: "b5cc5b8a"
translator: agent
reviewed_by: ""
---

::: exercise exr:mle-three-models {level=1}
Tìm MLE trong mỗi trường hợp, và kiểm tra bằng đạo hàm cấp hai rằng đó là một cực đại.

1. Các phép thử Bernoulli với 7 lần thành công trong 20 lần.
2. Các số đếm Poisson 2, 0, 3, 1, 1, 4, 2, 3.
3. Tuổi thọ của bốn cục pin, tính bằng năm, được mô hình hóa bằng phân phối mũ với cường độ $\lambda$: 3.1, 5.4, 2.2, 4.3.
:::

::: exercise exr:mle-uniform-max {level=1}
Cho $X_1, \dots, X_n$ có phân phối đều trên $(0, \theta)$, và $M = \max_i X_i$.

1. Chứng minh rằng $P(M \le t) = (\frac t\theta)^n$ với $0 \le t \le \theta$, và $E M = \frac{n}{n+1}\theta$.
2. Tìm MLE của trung bình $\frac\theta2$ của phân phối với dữ liệu của Tom 2.1, 4.7, 0.8, 3.9, 3.2, và so sánh nó với $\bar x$.
3. MLE của $\theta$ có không chệch không? Nó có vững không?
:::

::: exercise exr:mle-bernoulli-information {level=1}
1. Chứng minh rằng một phép thử Bernoulli có thông tin $I(p) = \frac{1}{p(1-p)}$.
2. Với $p$ nào thì thông tin nhỏ nhất, và giá trị của nó khi đó là bao nhiêu?
3. Cần bao nhiêu phép thử để sai số chuẩn tiệm cận của $\hat p$ không vượt quá $0.02$ với mọi $p$?
:::

::: exercise exr:mle-normal-hessian {level=2}
Cho $x_1, \dots, x_n$ là một mẫu từ $\mathcal N(\mu, v)$, với $v = \sigma^2$.

1. Tìm MLE của $(\mu, v)$ bằng cách giải hai phương trình hợp lý.
2. Tính ma trận Hesse của $\ell_n(\mu, v)$ tại MLE, và chứng minh rằng nó xác định âm.
3. Tính ma trận Hesse theo tọa độ $(\mu, \sigma)$ tại MLE, và so sánh với @ex:mle-normal.
:::

::: exercise exr:mle-function {level=2}
Dùng tuổi thọ pin của @exr:mle-three-models với mô hình mũ.

1. Tìm MLE của tuổi thọ trung vị $\frac{\ln 2}{\lambda}$.
2. Tìm MLE của xác suất một cục pin dùng được hơn 5 năm.
3. Dùng phương pháp delta để tìm phương sai tiệm cận của ước lượng ở phần 2.
:::

::: exercise exr:mle-normal-information {level=2}
1. Với $\mathcal N(\mu, \sigma^2)$ khi $\sigma$ đã biết, chứng minh rằng $I(\mu) = \frac{1}{\sigma^2}$ và $\bar X$ là hiệu quả.
2. Với $\mathcal N(0, v)$ khi $v$ chưa biết, tìm $I(v)$, MLE $\hat v$ và phương sai của nó. $\hat v$ có hiệu quả không?
3. Với $\mathcal N(0, \sigma^2)$, tìm thông tin về $\sigma$, bằng quy tắc đổi tham số.
:::

::: exercise exr:mle-poisson-cr {level=2}
Cho $X_1, \dots, X_n$ có phân phối Poisson với trung bình $\lambda$, và $T = \sum_i X_i$.

1. Tìm cận Cramér-Rao cho $\lambda$ và cho $g(\lambda) = e^{-\lambda}$.
2. Chứng minh rằng $\big(1 - \frac1n\big)^T$ không chệch cho $e^{-\lambda}$, bằng hàm sinh $E s^T = e^{n\lambda(s - 1)}$.
3. Chứng minh rằng phương sai của nó là $e^{-2\lambda}(e^{\lambda/n} - 1)$, và giá trị này lớn hơn cận.
:::

::: exercise exr:mle-kl-normal {level=2}
1. Chứng minh rằng $D\big(\mathcal N(\mu_1, \sigma_1^2) \,\|\, \mathcal N(\mu_2, \sigma_2^2)\big) = \ln\frac{\sigma_2}{\sigma_1} + \frac{\sigma_1^2 + (\mu_1 - \mu_2)^2}{2\sigma_2^2} - \frac12$.
2. Rút gọn khi $\sigma_1 = \sigma_2$.
3. Tính cả hai độ phân kỳ giữa $\mathcal N(0, 1)$ và $\mathcal N(0, 4)$.
:::

::: exercise exr:mle-hardy-weinberg {level=2}
Trong một quần thể ở trạng thái cân bằng, các kiểu gen AA, Aa và aa có xác suất $\theta^2$, $2\theta(1 - \theta)$ và $(1 - \theta)^2$. Một mẫu gồm $n$ người có các số đếm $n_1$, $n_2$ và $n_3$.

1. Chứng minh rằng MLE là $\hat\theta = \frac{2n_1 + n_2}{2n}$, tỉ lệ A trong $2n$ gen.
2. Chứng minh rằng thông tin của một người là $\frac{2}{\theta(1 - \theta)}$.
3. Với các số đếm giả định 298, 489 và 213, tính $\hat\theta$ và sai số chuẩn của nó.
:::

::: exercise exr:mle-gamma-compute {level=2 compute=true}
Dùng gói `examples/P2/mle`.

1. Rút 100 giá trị bằng `GammaSample` từ phân phối gamma với hình dạng 2.5 và cường độ 1, với một hạt giống cố định. Khớp chúng bằng `GammaFit`, và chạy `Newton` trên `GammaProfile` có và không có hàm thông tin. So sánh các đường đi.
2. Lặp lại 2000 lần. So sánh phương sai của $\hat a$ với công thức $\frac{a}{n(a\psi'(a) - 1)}$.
3. Tính ước lượng mômen $\frac{m^2}{v}$ trên cùng các mẫu, và so sánh phương sai của nó với công thức $\frac{2a(a+1)}{n}$ từ phương pháp delta. Ước lượng nào tốt hơn, và tốt hơn bao nhiêu?
:::

::: exercise exr:mle-biased-bound {level=3}
1. Cho $T$ có trung bình $g(\theta) + b(\theta)$. Chứng minh rằng $\operatorname{Var}_\theta T \ge \frac{(g'(\theta) + b'(\theta))^2}{n I(\theta)}$, dưới các giả thiết của @thm:mle-cramer-rao.
2. Với các số đếm Poisson và $T = \frac{n}{n+1}\bar X$, so sánh phương sai của $T$ với cận này và với $\frac{\lambda}{n}$.
3. Chứng minh rằng sai số bình phương trung bình của $T$ nhỏ hơn $\frac\lambda n$ khi $\lambda < 2 + \frac1n$. Vì sao điều này không mâu thuẫn với cận Cramér-Rao?
:::

::: exercise exr:mle-gibbs-discrete {level=3}
1. Chứng minh @thm:mle-gibbs cho hàm khối xác suất bằng bất đẳng thức $\ln u \le u - 1$, với dấu bằng chỉ khi $u = 1$, thay cho bất đẳng thức Jensen.
2. Với các phân phối Bernoulli, chứng minh rằng $D(\operatorname{Ber}(p) \,\|\, \operatorname{Ber}(q)) \ge 2(p - q)^2$.
:::

::: exercise exr:mle-exponential-asymptotic {level=3}
Cho $X_1, \dots, X_n$ có phân phối mũ với cường độ $\lambda$, và $\hat\lambda_n = \frac{1}{\bar X_n}$.

1. Tìm phân phối tiệm cận của $\sqrt n(\hat\lambda_n - \lambda)$ từ định lý giới hạn trung tâm và phương pháp delta, rồi một lần nữa từ @thm:mle-asymptotic-normal.
2. Dùng việc $G = \sum_i X_i$ có phân phối $\operatorname{Gamma}(n, \lambda)$, chứng minh rằng $E \hat\lambda_n = \frac{n\lambda}{n-1}$ và $\operatorname{Var} \hat\lambda_n = \frac{n^2 \lambda^2}{(n-1)^2(n-2)}$ với $n \ge 3$.
3. Chứng minh rằng $\frac{n-1}{G}$ không chệch với phương sai $\frac{\lambda^2}{n-2}$. Nó có hiệu quả không? Nó có hiệu quả tiệm cận không?
:::

::: exercise exr:mle-cauchy-two {level=3}
Hai quan sát $-a$ và $a$, với $a > 0$, đến từ phân phối Cauchy với tâm $\theta$ và tỉ lệ 1.

1. Chứng minh rằng hàm điểm bằng 0 đúng tại $\theta = 0$ và, khi $a > 1$, tại $\theta = \pm\sqrt{a^2 - 1}$.
2. Chứng minh rằng với $a > 1$ MLE không duy nhất, và $\theta = 0$ là một cực tiểu địa phương.
3. Điều gì xảy ra khi $a \le 1$?
:::

::: exercise exr:mle-laplace-median {level=3}
Phân phối Laplace với tâm $\theta$ có mật độ $\frac12 e^{-|x - \theta|}$.

1. Chứng minh rằng mọi MLE của $\theta$ đều là một trung vị mẫu, và MLE là duy nhất khi $n$ lẻ.
2. Lôgarit mật độ không khả vi tại $x = \theta$. Chứng minh rằng hàm điểm $\operatorname{sign}(x - \theta)$ vẫn có trung bình 0, và $I(\theta) = 1$.
3. Trung vị mẫu của một phân phối với mật độ $f$ và trung vị $\theta$ có phương sai tiệm cận $\frac{1}{4f(\theta)^2}$. Chứng minh rằng MLE ở đây là hiệu quả tiệm cận, dù @thm:mle-asymptotic-normal không áp dụng được.
:::

::: exercise exr:mle-fisher-likelihood {level=4 source=fisher1922}
Fisher đưa ra phương pháp hợp lý cực đại năm 1922 [@fisher1922]. Trong thập niên trước đó, cách ông biện minh cho phương pháp đã thay đổi, và ông từ bỏ xác suất ngược, cách coi $\theta$ là ngẫu nhiên với một phân phối tiên nghiệm [@aldrich1997]. Bài tập này cho thấy một hàm hợp lý hành xử khác với một mật độ của $\theta$. Lấy 7 lần thành công trong 20 phép thử.

1. Chứng minh rằng $\int_0^1 \binom{20}{7} p^7 (1-p)^{13} \, dp = \frac{1}{21}$.
2. Với phân phối tiên nghiệm đều trên $p$, mật độ hậu nghiệm của $p$ là $21 \binom{20}{7} p^7 (1-p)^{13}$. Chứng minh rằng mốt của nó là $\hat p = 0.35$.
3. Đặt $\phi = \ln\frac{p}{1-p}$. Tìm MLE của $\phi$. Rồi tìm mật độ của $\phi$ dưới phân phối hậu nghiệm của phần 2, và chứng minh rằng mốt của nó không nằm tại MLE của $\phi$.
:::

::: exercise exr:mle-rao-cramer {level=4 source=rao1945}
C. R. Rao chứng minh cận của @thm:mle-cramer-rao năm 1945 bằng bất đẳng thức Cauchy-Schwarz, và Harald Cramér tìm ra nó một cách độc lập trong cuốn sách năm 1946 của ông [@rao1945; @cramer1946; @kannan2021]. Bài tập này chứng minh dạng cho một tham số $\theta \in \mathbb R^k$.

1. Cho $T$ không chệch cho $g(\theta)$, với gradient $u = \nabla g(\theta)$, và cho $I_n$ khả nghịch. Chứng minh rằng $\operatorname{Cov}(T, c \cdot S_n) = c \cdot u$ với mọi $c \in \mathbb R^k$, trong đó $S_n$ là vectơ hàm điểm.
2. Suy ra $(c \cdot u)^2 \le \operatorname{Var} T \; c^\top I_n c$, và $\operatorname{Var} T \ge u^\top I_n^{-1} u$.
3. Với một mẫu chuẩn có cả hai tham số chưa biết, tìm cận cho $\mu$ và cho $\sigma^2$. Ước lượng nào trong $\bar X$ và $S^2$ đạt cận của nó?
:::

## Cùng trao đổi

- MLE của một phương sai bị chệch, và $S^2$ không chệch thì không phải MLE. Bạn sẽ báo cáo cái nào, và câu trả lời có thay đổi khi bạn chỉ muốn một sai số chuẩn không?
- Một chương trình khớp một mô hình bằng hợp lý cực đại và in ra một giá trị ước lượng cùng một sai số chuẩn. Hãy lập danh sách các câu hỏi bạn sẽ đặt ra trước khi tin vào kết quả.
- @pit:mle-consistency-model nói rằng một mô hình sai vẫn có một khớp tốt nhất. Hãy bàn xem khi nào khớp tốt nhất trong một mô hình sai là hữu ích, và khi nào nó gây hiểu lầm.
