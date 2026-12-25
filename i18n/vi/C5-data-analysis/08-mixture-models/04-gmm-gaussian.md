---
title: "EM cho hỗn hợp Gauss"
source: content/C5-data-analysis/08-mixture-models/04-gmm-gaussian.md
source_hash: "54f7dd1f"
translator: agent
reviewed_by: ""
---

Với một hỗn hợp Gauss, bước E là công thức Bayes @eq:gmm-responsibility, và bước M cũng có dạng đóng.

## Bước M

Bước M cực đại hóa @eq:gmm-q-mixture với các độ trách nhiệm $\gamma_{ij}$ cố định, trong đó $\gamma_{ij} \ge 0$ và $\sum_j \gamma_{ij} = 1$, và $N_j = \sum_i \gamma_{ij}$, sao cho $N_1 + \dots + N_k = n$.

::: theorem thm:gmm-m-step (Bước M của một hỗn hợp Gauss) {lean="none: thư viện này chỉ có công thức cho các trọng số, chưa có cho các trung bình và các ma trận hiệp phương sai"}
Cho $N_j > 0$ với mọi $j$, và đặt
$$ \hat\pi_j = \frac{N_j}{n} , \qquad \hat\mu_j = \frac{1}{N_j} \sum_{i=1}^{n} \gamma_{ij} x_i , \qquad \hat\Sigma_j = \frac{1}{N_j} \sum_{i=1}^{n} \gamma_{ij} (x_i - \hat\mu_j)(x_i - \hat\mu_j)^{\mathsf T} . $$ {#eq:gmm-m-step}
Nếu mọi $\hat\Sigma_j$ đều xác định dương, thì $\hat\theta$ là điểm cực đại duy nhất của @eq:gmm-q-mixture.
:::

::: proof
Hàm @eq:gmm-q-mixture là tổng của $\sum_j N_j \log \pi_j$, chỉ phụ thuộc vào các trọng số, và của một số hạng $Q_j(\mu_j, \Sigma_j) = \sum_i \gamma_{ij} \log f(x_i; \mu_j, \Sigma_j)$ cho mỗi thành phần. Cả ba phần đều dùng bất đẳng thức $\log u \le u - 1$ với $u > 0$, với dấu bằng chỉ tại $u = 1$.

Các trọng số. Cho $\pi_1, \dots, \pi_k > 0$ có tổng bằng 1. Khi đó
$$ \sum_j N_j \log \pi_j - \sum_j N_j \log \hat\pi_j = \sum_j N_j \log \frac{\pi_j}{\hat\pi_j} \le \sum_j N_j \Big( \frac{\pi_j}{\hat\pi_j} - 1 \Big) = n \sum_j \pi_j - n = 0 , $$
vì $N_j / \hat\pi_j = n$. Dấu bằng đòi hỏi $\pi_j = \hat\pi_j$ với mọi $j$.

Các trung bình. Cố định $j$ và một $\Sigma$ xác định dương, và đặt $A = \Sigma^{-1}$. Vì $\sum_i \gamma_{ij} (x_i - \hat\mu_j) = 0$, khai triển $x_i - \mu = (x_i - \hat\mu_j) + (\hat\mu_j - \mu)$ cho
$$ \sum_i \gamma_{ij} (x_i - \mu)^{\mathsf T} A (x_i - \mu) = \sum_i \gamma_{ij} (x_i - \hat\mu_j)^{\mathsf T} A (x_i - \hat\mu_j) + N_j (\hat\mu_j - \mu)^{\mathsf T} A (\hat\mu_j - \mu) . $$
Số hạng cuối dương trừ khi $\mu = \hat\mu_j$. Vì vậy với mọi $\Sigma$, $Q_j(\mu, \Sigma)$ lớn nhất tại $\mu = \hat\mu_j$.

Các ma trận hiệp phương sai. Tại $\mu = \hat\mu_j$, viết $S = \hat\Sigma_j$. Dạng toàn phương là một [[trace|vết]], $\sum_i \gamma_{ij} (x_i - \hat\mu_j)^{\mathsf T} \Sigma^{-1} (x_i - \hat\mu_j) = N_j \operatorname{tr}(\Sigma^{-1} S)$, nên
$$ Q_j(\hat\mu_j, \Sigma) = -\frac{N_j}{2} \big( g(\Sigma) + p \log(2\pi) \big) , \qquad g(\Sigma) = \log\det\Sigma + \operatorname{tr}(\Sigma^{-1} S) . $$
Ta chứng minh rằng $g(\Sigma) > g(S)$ với $\Sigma \ne S$. Đặt $B = S^{1/2} \Sigma^{-1} S^{1/2}$, một ma trận đối xứng xác định dương với các trị riêng $\lambda_1, \dots, \lambda_p > 0$. Khi đó $\operatorname{tr} B = \operatorname{tr}(\Sigma^{-1} S)$ và $\det B = \det S / \det \Sigma$, nên
$$ g(\Sigma) - g(S) = \operatorname{tr} B - \log\det B - p = \sum_{l=1}^{p} (\lambda_l - \log \lambda_l - 1) \ge 0 . $$
Dấu bằng đòi hỏi $\lambda_l = 1$ với mọi $l$, tức là $B = I$, tức là $\Sigma = S$.
:::

Khi mỗi $\gamma_{ij}$ bằng 0 hoặc 1, bước M cho trung bình mẫu và [[sample-covariance|ma trận hiệp phương sai mẫu]] của mỗi cụm, với số chia $N_j$.

Một thành phần trên ít hơn $p + 1$ điểm phân biệt có $\hat\Sigma_j$ kỳ dị. Ngưỡng sàn xử lý trường hợp này: sau bước M, ta viết $\hat\Sigma_j = U \Lambda U^{\mathsf T}$ và nâng mỗi trị riêng nhỏ hơn $\varepsilon$ lên $\varepsilon$. @exr:gmm-m-step-calculus cũng chứng tỏ rằng ma trận này cực đại hóa $Q_j$ trên các ma trận hiệp phương sai có mọi trị riêng ít nhất là $\varepsilon$, nên @thm:gmm-em-ascent vẫn đúng.

## Thuật toán

Các mật độ có thể bị tràn dưới, nên bước E dùng $a_{ij} = \log \pi_j + \log f(x_i; \mu_j, \Sigma_j)$ tính từ [[cholesky-factorization|nhân tử Cholesky]] của $\Sigma_j$, dùng [[log-sum-exp|log-sum-exp]] $\ell_i = \log \sum_j e^{a_{ij}}$ với $a_{ij}$ lớn nhất được rút ra trước, và $\gamma_{ij} = e^{a_{ij} - \ell_i}$.

::: algorithm alg:gmm-em (EM cho một hỗn hợp Gauss)
1. đầu vào: các điểm $x_1, \dots, x_n$, một điểm khởi đầu $\theta_0$, ngưỡng sàn $\varepsilon$, một dung sai $\tau$ và một cận $T$ cho số bước
2. bước E: tính $\gamma_{ij}$ và $\ell_0 = \ell(\theta_0)$ từ $\theta_0$ bằng log-sum-exp
3. với $t = 1, \dots, T$:
4. | bước M: tính $\hat\pi_j$, $\hat\mu_j$ và $\hat\Sigma_j$ theo @eq:gmm-m-step, và nâng mỗi trị riêng nhỏ hơn $\varepsilon$ của mỗi $\hat\Sigma_j$ lên $\varepsilon$
5. | bước E: tính $\gamma_{ij}$ và $\ell_t = \ell(\hat\theta)$ từ các tham số mới $\hat\theta$ bằng log-sum-exp
6. | nếu $\ell_t - \ell_{t-1} < \tau$: trả về $\hat\theta$ và $\gamma$
7. trả về $\hat\theta$ và $\gamma$
:::

Vòng lặp của chương trình Go:

```go file=examples/C5/mixture/mixture.go region=gmm-em
m := m0
gamma, ll := EStep(X, m)
trace := []float64{ll}
for t := 1; t <= iters; t++ {
    m = MStep(X, gamma, floor) // the M step
    gamma, ll = EStep(X, m)    // the E step, which also gives the log-likelihood
    trace = append(trace, ll)
    if ll-trace[t-1] < tol {
        return m, trace, t
    }
}
```

Mỗi bước tốn $O(nkp^2 + kp^3)$ phép toán. Gói bắt đầu với các trung bình từ khởi tạo k-means++ (@alg:kmc-plusplus), mỗi ma trận hiệp phương sai bằng ma trận hiệp phương sai của toàn bộ dữ liệu, và các trọng số bằng nhau.

## Old Faithful trong hai chiều

221 lần phun có thời lượng được đo cho các điểm $x_i \in \mathbb{R}^2$: thời gian chờ trước lần phun và thời lượng của nó, tính bằng phút.

@fig:gmm-steps theo dõi một lần chạy với $k = 2$ từ các trung bình $(50, 5.45)$ và $(70, 3.70)$.

::: figure fig:gmm-steps {fig=c5-gmm-steps width=0.95}
EM với $k = 2$ trên 221 lần phun đã đo của Old Faithful, thời gian chờ theo thời lượng, tính bằng phút. Bốn ô cho thấy điểm khởi đầu và phép khớp sau 3, 10 và 21 bước, với $\ell = -1262.39$, $-1108.49$, $-1054.88$ và $-1046.39$. Mỗi ellipse là tập các điểm có khoảng cách Mahalanobis 2 đến trung bình của một thành phần, ứng với ma trận hiệp phương sai của nó. Hai màu cho thấy các cụm cứng của phép khớp trong mỗi ô. Các ellipse lúc khởi đầu vượt ra ngoài khung.
:::

Các thành phần đã khớp là
$$ \pi_1 = 0.3706 , \quad \mu_1 = (83.98, 1.97) , \qquad \pi_2 = 0.6294 , \quad \mu_2 = (65.20, 4.38) . $$
Thành phần thứ nhất chứa các lần phun ngắn, sau những thời gian chờ dài. Thành phần thứ hai chứa các lần phun dài, sau những thời gian chờ có độ dài bất kỳ.

Trong @fig:gmm-responsibilities không điểm nào có độ trách nhiệm nằm giữa 0.1 và 0.9, và các cụm cứng chứa 82 và 139 lần phun. Với các thời gian chờ trên đường thẳng, 19 trong 299 điểm là không chắc chắn: thời lượng tách biệt các loại.

::: figure fig:gmm-responsibilities {fig=c5-gmm-responsibilities width=0.95}
Hai phép khớp với $k = 2$ thành phần cho 221 lần phun đã đo, với các ellipse ứng với khoảng cách Mahalanobis 2. Mỗi điểm được tô đậm nhạt theo độ trách nhiệm của nó đối với thành phần thứ nhất, thành phần có thời gian chờ trung bình dài hơn. Trái: lần chạy tốt nhất trong 20 lần chạy, với $\ell = -1046.39$. Phải: một cực đại địa phương với $\ell = -1094.62$, mà 7 trong 20 lần chạy đạt tới. Nó chia các lần phun theo thời gian chờ, với các trung bình $(82.01, 2.85)$ và $(55.63, 4.55)$.
:::

::: check chk:gmm-gaussian
1. Ba điểm trên đường thẳng có các độ trách nhiệm 1, 0.5 và 0 đối với thành phần 1 và các giá trị 0, 2 và 4. $N_1$ và $\hat\mu_1$ bằng bao nhiêu?
2. Vì sao bước E tính $\log \sum_j e^{a_{ij}}$ với $a_{ij}$ lớn nhất được rút ra trước?
3. Trong chứng minh của @thm:gmm-m-step, ma trận nào có mọi trị riêng bằng 1 tại điểm cực đại?
:::
