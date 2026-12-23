---
title: "Sự hội tụ và số thành phần"
source: content/C5-data-analysis/08-mixture-models/06-gmm-convergence.md
source_hash: "e71f92e2"
translator: agent
reviewed_by: ""
---

## EM hội tụ về đâu

C. F. J. Wu đã tìm ra các điều kiện để các giới hạn của EM là điểm tới hạn của $\ell$ [@wu1983].

::: theorem thm:gmm-wu (Định lý hội tụ của Wu) {lean="none: Mathlib không có thuật toán EM, cũng không có lý thuyết về các điểm giới hạn của dãy lặp của một ánh xạ điểm-tập, tức định lý Zangwill mà chứng minh dùng"}
Giả sử các tham số chạy trên một tập mở $\Theta \subseteq \mathbb{R}^d$, $f(x, z; \theta)$ khả vi theo $\theta$ với mọi $z$, và $Q(\theta \mid \theta')$ liên tục theo cả hai đối số. Giả thiết rằng với mọi $\theta' \in \Theta$ bước M có một điểm cực đại của $Q(\cdot \mid \theta')$ trong $\Theta$, và tập $\{\theta \in \Theta : \ell(\theta) \ge \ell(\theta_0)\}$ là compact. Khi đó mọi điểm giới hạn $\theta^*$ của một dãy EM $\theta_0, \theta_1, \dots$ là một [[critical-point|điểm tới hạn]] của $\ell$, và $\ell(\theta_t)$ tăng đến $\ell(\theta^*)$.
:::

@exr:gmm-wu cho chứng minh. Một điểm tới hạn có thể là một [[local-maximum|cực đại địa phương]] hoặc một điểm yên ngựa, thậm chí là một cực tiểu địa phương nếu lần chạy rơi đúng vào nó. Định lý không nói rằng dãy $\theta_t$ hội tụ. Wu còn chứng minh rằng dãy hội tụ khi tập các điểm tới hạn tại đó $\ell$ bằng giá trị giới hạn chỉ gồm một điểm, hoặc tạo thành một tập rời rạc và $\lVert \theta_{t+1} - \theta_t \rVert \to 0$.

Với một hỗn hợp Gauss thì không có tập compact như vậy, theo phần 1 của @thm:gmm-unbounded: một dãy có thể tiến tới một gai nhọn, nơi $\Sigma_j$ trở nên kỳ dị. Ngưỡng sàn chặn $\ell$, nhưng tập của định lý vẫn có thể không compact, chẳng hạn khi một trọng số dần về 0. Có ngưỡng sàn thì tập tham số cũng không còn mở, nên một giới hạn bị ngưỡng sàn giữ lại không nhất thiết là điểm tới hạn của $\ell$. Vì vậy ta kiểm tra từng lần khớp, và @alg:gmm-bic loại bỏ các lần khớp bị ngưỡng sàn giữ lại.

## EM hội tụ nhanh đến đâu

Gần một giới hạn $\theta^*$, ánh xạ EM $\theta_t \mapsto \theta_{t+1}$ hành xử như phần tuyến tính của nó:
$$ \theta_{t+1} - \theta^* \approx J (\theta_t - \theta^*) , $$
trong đó $J$ là đạo hàm của ánh xạ tại $\theta^*$. Dempster, Laird và Rubin đã chứng minh rằng khi thông tin quan sát $-\nabla^2 \ell(\theta^*)$ xác định dương, các trị riêng của $J$ nằm trong $[0, 1)$ và đo phần thông tin mà các biến ẩn che giấu [@dempster1977]. Sau mỗi bước, sai số co lại theo hệ số xấp xỉ bằng trị riêng lớn nhất. Vì vậy EM có [[order-of-convergence|bậc hội tụ]] 1, và tốc độ của nó kém khi các thành phần chồng lên nhau (@fig:gmm-convergence).

::: figure fig:gmm-convergence {fig=c5-gmm-convergence width=0.85}
Dữ liệu mô phỏng: 200 điểm từ $\mathcal{N}(0, 1)$ và 200 điểm từ $\mathcal{N}(\Delta, 1)$, hạt giống 20261221. Khoảng chênh $\ell^* - \ell(\theta_t)$ trên thang lôgarit theo bước $t$ của EM với $k = 2$, khởi đầu từ các trọng số $\frac12$, các trung bình $\bar x \pm s$ và cả hai phương sai bằng $s^2$. Với $\Delta = 4$ khoảng chênh co lại theo hệ số khoảng 0.55 mỗi bước và xuống dưới $10^{-6}$ sau 26 bước. Với $\Delta = 1.5$ nó co lại theo hệ số khoảng 0.9986 mỗi bước và cần 2288 bước.
:::

Với $\Delta = 4$ kết quả khớp gần với sự thật. Với $\Delta = 1.5$ các bướu hòa vào nhau, và kết quả khớp xa sự thật. EM chậm thường là dấu hiệu của một hàm hợp lý phẳng.

## Khởi động lại

@thm:gmm-wu cho phép bất kỳ điểm tới hạn nào, nên ta chạy EM từ 20 điểm khởi đầu của k-means++ và giữ $\ell$ lớn nhất. Cả 20 lần chạy đều đạt $-1157.54$ cho thời gian chờ, nhưng với Old Faithful trong hai chiều có 7 lần chạy dừng tại một cực đại địa phương (@fig:gmm-responsibilities). Lần chạy tốt nhất là cực đại địa phương tốt nhất mà ta tìm được, không phải một cực đại toàn cục đã được chứng minh.

## Chọn số thành phần

Một $k$ lớn hơn không bao giờ làm giảm giá trị hợp lý lớn nhất, nên hàm hợp lý không thể chọn $k$. Chương 6 nghiên cứu các tiêu chuẩn tính phí cho các tham số, chẳng hạn tiêu chuẩn thông tin Bayes của Schwarz [@schwarz1978],
$$ \mathrm{BIC} = -2 \ell(\hat\theta) + d \log n , $$ {#eq:gmm-bic}
trong đó $\hat\theta$ là kết quả khớp, $d$ là số tham số tự do @eq:gmm-params và $n$ là số điểm. Giá trị nhỏ hơn thì tốt hơn. Mỗi tham số thêm vào phải nâng $\ell$ lên hơn $\frac12 \log n$ thì mới bù được chi phí của nó.

::: algorithm alg:gmm-bic (Chọn $k$ bằng BIC)
1. đầu vào: các điểm, giá trị lớn nhất $k_{\max}$, số lần chạy $R$
2. với $k = 1, \dots, k_{\max}$:
3. | chạy @alg:gmm-em từ $R$ điểm khởi đầu của k-means++
4. | loại bỏ mỗi lần chạy bị ngưỡng sàn giữ lại: một trị riêng của một $\Sigma_j$ nào đó bằng $\varepsilon$, hoặc một $\pi_j < (p + 1)/n$ nào đó
5. | gọi $\ell_k$ là hàm log hợp lý cuối cùng lớn nhất của các lần chạy còn lại
6. | $\mathrm{BIC}_k \leftarrow -2 \ell_k + d_k \log n$, với $d_k$ lấy từ @eq:gmm-params
7. trả về $k$ có $\mathrm{BIC}_k$ nhỏ nhất
:::

Bước 4 loại bỏ các gai nhọn của @thm:gmm-unbounded, tức là các thành phần nằm trên ít hơn $p + 1$ điểm. Hàm `Fit` áp dụng bước này:

```go file=examples/C5/mixture/mixture.go region=gmm-fit
var best Model
bl := math.Inf(-1)
for range runs {
    m, trace, _ := EM(X, Start(r, X, k), iters, floor, tol)
    if Held(m, len(X), floor) {
        continue // a spike: discard the run
    }
    if ll := trace[len(trace)-1]; ll > bl {
        best, bl = m, ll
    }
}
```

| $k$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Old Faithful, $\ell_k$ | $-1191.28$ | $-1046.39$ | $-1015.68$ | $-993.76$ | $-984.45$ |
| Old Faithful, BIC | 2409.56 | 2152.16 | 2123.12 | 2111.68 | 2125.44 |
| chim cánh cụt, $\ell_k$ | $-1516.15$ | $-1206.79$ | $-1146.43$ | $-1121.63$ | $-1102.37$ |
| chim cánh cụt, BIC | 3113.99 | 2582.79 | 2549.60 | 2587.50 | 2636.51 |

Trong @fig:gmm-bic, BIC chọn $k = 3$ cho dữ liệu chim cánh cụt, đúng bằng số loài. Tại $k = 5$, 4 trong 20 lần chạy kết thúc ở một gai nhọn, với $\ell$ lên tới $-1081.30$, và bước 4 loại bỏ chúng. BIC không có ý nghĩa gì với một lần khớp bị ngưỡng sàn giữ lại. Mỗi lần $\varepsilon$ giảm đi 10 lần, $\ell$ của lần khớp đó tăng khoảng $\frac{N_j}{2} \log 10$ cho mỗi trị riêng của $\Sigma_j$ nằm ở ngưỡng sàn, trong đó $N_j$ là số đếm mềm của gai nhọn. Vì vậy một ngưỡng sàn đủ nhỏ sẽ làm lần khớp như vậy thắng.

::: figure fig:gmm-bic {fig=c5-gmm-bic width=0.95}
BIC theo số thành phần $k$, mỗi lần khớp là lần tốt nhất trong 20 lần chạy không bị ngưỡng sàn giữ lại. Trái: 221 lần phun đã đo của Old Faithful, với giá trị nhỏ nhất 2111.68 tại $k = 4$. Phải: 342 con chim cánh cụt đã chuẩn hóa, với giá trị nhỏ nhất 2549.60 tại $k = 3$.
:::

Với Old Faithful BIC chọn $k = 4$, và $k = 3$ theo sát ngay sau, và các thành phần này mô tả mật độ, nhưng không phải là các kiểu phun có thật về mặt vật lý.

::: check chk:gmm-convergence
1. Vì sao giá trị hợp lý lớn nhất không bao giờ giảm khi $k$ tăng?
2. Với $n = 221$, một tham số thêm vào phải nâng $\ell$ lên bao nhiêu để làm giảm BIC?
3. EM cần 2000 bước trên một tập dữ liệu. Điều này gợi ý gì về các thành phần?
:::
