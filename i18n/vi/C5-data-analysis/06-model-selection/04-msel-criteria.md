---
title: "AIC và BIC"
source: content/C5-data-analysis/06-model-selection/04-msel-criteria.md
source_hash: "c9f97eba"
translator: agent
reviewed_by: ""
---

Cp cần một bộ làm trơn tuyến tính và mất mát bình phương. Với một mô hình được khớp bằng hợp lý cực đại, hàm log hợp lý thay thế sai số huấn luyện, và số tham số thay thế vết. Hai số hạng phạt cho hai tiêu chuẩn với những mục đích khác nhau.

## Hai tiêu chuẩn

Cho một mô hình có $p$ tham số tự do có ước lượng hợp lý cực đại $\hat\theta$ trên $n$ quan sát, và cho $\ell(\hat\theta)$ là hàm log hợp lý tại đó.

::: definition def:msel-aic (AIC)
Với mô hình đó, **tiêu chuẩn thông tin Akaike** là
$$ \operatorname{AIC} = -2\ell(\hat\theta) + 2p . $$
:::

::: lean def:msel-aic
:::

::: definition def:msel-bic (BIC)
Với mô hình đó, **tiêu chuẩn thông tin Bayes** là
$$ \operatorname{BIC} = -2\ell(\hat\theta) + p \log n . $$
:::

::: lean def:msel-bic
:::

Trong số nhiều mô hình, mỗi tiêu chuẩn chọn mô hình có giá trị nhỏ nhất. Với $n \ge 8$ ta có $\log n > 2$, nên BIC phạt mỗi tham số nặng hơn AIC và chọn các mô hình nhỏ hơn.

Với mô hình tuyến tính chuẩn có $q$ hệ số và phương sai chưa biết, $p = q + 1$, và tại điểm cực đại
$$ -2\ell(\hat\theta) = n \log \frac{2\pi \operatorname{RSS}}{n} + n . $$ {#eq:msel-gauss-loglik}
Nếu $\sigma^2$ đã biết, $-2\ell$ sẽ bằng $\operatorname{RSS}/\sigma^2$ cộng một hằng số, và AIC sẽ bằng $n/\sigma^2$ nhân $C_p$ cộng một hằng số. Vậy AIC và Cp là cùng một hiệu chỉnh trong hai bối cảnh.

## AIC ước lượng điều gì

Cho dữ liệu $Y_1, \dots, Y_n$ độc lập với mật độ $g$, và cho mô hình là họ $f_\theta$. Một mô hình tốt làm cho độ phân kỳ Kullback-Leibler $D(g \,\|\, f_{\hat\theta})$ của @def:mle-kl nhỏ. Sai khác một số hạng không phụ thuộc vào mô hình, $2n D(g \,\|\, f_{\hat\theta})$ bằng
$$ T(\hat\theta) = -2 n \, E_{Z}\big[\log f_{\hat\theta}(Z)\big] , $$
trong đó $Z$ là một lần rút mới từ $g$, độc lập với dữ liệu. Giá trị $-2\ell(\hat\theta)$ ước lượng $T(\hat\theta)$ bằng chính dữ liệu đã chọn ra $\hat\theta$, nên nó quá nhỏ, như sai số huấn luyện.

::: theorem thm:msel-aic (AIC ước lượng độ phân kỳ kỳ vọng) {lean="none: Mathlib không có tính chuẩn tiệm cận của các ước lượng hợp lý cực đại, cũng không có sự hội tụ theo phân phối của tỉ số hợp lý, mà khai triển của AIC cần"}
Cho $g = f_{\theta_0}$ với $\theta_0$ là một điểm trong của một tập tham số $p$ chiều, và cho các điều kiện của dạng nhiều tham số của @thm:mle-asymptotic-normal trong @sec:mle-asymptotic được thỏa mãn. Giả sử thêm rằng $2\ell(\hat\theta) - 2\ell(\theta_0)$ và $T(\hat\theta) - T(\theta_0)$ có trung bình hữu hạn, và các trung bình này hội tụ về trung bình của các phân phối giới hạn của chúng. Khi đó
$$ E\,T(\hat\theta) - E\big[-2\ell(\hat\theta)\big] \to 2p \qquad (n \to \infty) . $$
:::

Ta đưa ra một phác thảo, và @exr:msel-aic yêu cầu chứng minh chi tiết. Cho $I$ là thông tin Fisher của một quan sát (@def:mle-fisher-information). Khai triển Taylor của $\ell$ quanh $\hat\theta$ cho $-2\ell(\theta_0) \approx -2\ell(\hat\theta) + n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$. Khai triển Taylor của $T$ quanh $\theta_0$, nơi $T$ nhỏ nhất, cho $T(\hat\theta) \approx T(\theta_0) + n(\hat\theta - \theta_0)^{\mathsf T} I (\hat\theta - \theta_0)$. Theo dạng nhiều tham số của @thm:mle-asymptotic-normal, dạng toàn phương hội tụ theo phân phối về $\chi^2_p$, có trung bình $p$, nên cả hai hiệu đều có phân phối giới hạn này. Và $E[-2\ell(\theta_0)] = T(\theta_0)$. Theo giả thiết về các trung bình, mỗi hiệu đóng góp $p$, và hai hiệu cho $2p$.

Hội tụ theo phân phối không kiểm soát được các trung bình, nên giả thiết này là cần thiết. Với dữ liệu Bernoulli, $\hat\theta = 0$ có xác suất $(1 - \theta_0)^n > 0$, và khi đó $T(\hat\theta)$ cùng trung bình của nó là vô hạn.

## BIC xấp xỉ điều gì

Theo quan điểm Bayes, mỗi mô hình $M$ có một tiên nghiệm $\pi$ trên các tham số của nó, và hợp lý biên $m(y) = \int L(\theta)\pi(\theta)\,d\theta$ đo mức mô hình đã dự đoán dữ liệu tốt đến đâu. Xấp xỉ Laplace của tích phân quanh $\hat\theta$ cho
$$ -2 \log m(y) = -2\ell(\hat\theta) + p \log n + O(1) . $$
Vậy BIC bằng âm hai lần log hợp lý biên sai khác một số hạng bị chặn, và với các trọng số tiên nghiệm bằng nhau, mô hình có BIC nhỏ nhất có xác suất hậu nghiệm xấp xỉ lớn nhất.

::: theorem thm:msel-bic-consistent (BIC tìm ra mô hình thật) {lean="none: Mathlib không có tiệm cận của tỉ số hợp lý giữa các mô hình lồng nhau, tức định lý Wilks mà các giới hạn cho BIC và AIC dựa vào"}
Cho $M_1 \subset M_2 \subset \cdots \subset M_K$ là các mô hình lồng nhau với $p_1 < \cdots < p_K$ tham số, mỗi mô hình thỏa mãn các điều kiện của dạng nhiều tham số của @thm:mle-asymptotic-normal. Cho dữ liệu là các lần rút độc lập từ một phân phối thuộc $M_{d}$ nhưng không thuộc $M_{d-1}$. Khi đó xác suất để BIC chọn $M_d$ tiến tới 1 khi $n \to \infty$. Nếu $d < K$, xác suất để AIC chọn một mô hình lớn hơn $M_d$ tiến tới một giới hạn dương.
:::

Hastie, Tibshirani và Friedman phát biểu phần về BIC [@hastie2009]. Với một mô hình nhỏ hơn, $-2\ell$ tăng thêm một bội của $n$, và cả hai số hạng phạt đều quá nhỏ để bù lại điều đó. Với một mô hình lớn hơn, $-2\ell$ giảm đi một số hạng có phân phối giới hạn $\chi^2$, bị chặn theo xác suất, trong khi phần phạt thêm của BIC tăng như $\log n$. Phần phạt thêm của AIC thì cố định. Với một tham số thêm, AIC ưu tiên mô hình lớn hơn khi $\chi^2_1 > 2$, điều có xác suất 0.157.

AIC và BIC trả lời những câu hỏi khác nhau. BIC tìm mô hình thật trong danh sách. AIC tìm mô hình dự đoán tốt nhất, và một mô hình hơi quá lớn thường dự đoán tốt.

## Cả hai tiêu chuẩn trên dữ liệu các xe

Ta khớp các đa thức bậc $d = 1, \dots, 10$ với cả 392 xe, với $p = d + 2$ tham số: $d + 1$ hệ số và phương sai.

::: algorithm alg:msel-criteria (AIC và BIC của các đa thức khớp)
Đầu vào: dữ liệu $(x_i, y_i)$, $i = 1, \dots, n$, và bậc lớn nhất $D$.
1. với $d = 1, \dots, D$:
2. | khớp đa thức bậc $d$ bằng bình phương tối thiểu, và tính RSS của nó
3. | $m \leftarrow n \log(2\pi \operatorname{RSS}/n) + n$ và $p \leftarrow d + 2$
4. | $\operatorname{AIC}_d \leftarrow m + 2p$ và $\operatorname{BIC}_d \leftarrow m + p \log n$
5. trả về các bậc có $\operatorname{AIC}_d$ nhỏ nhất và $\operatorname{BIC}_d$ nhỏ nhất
:::

Hàm `Criteria` của `examples/C5/selection/selection.go` thực hiện các dòng 3 và 4. @fig:msel-criteria cho thấy kết quả.

::: figure fig:msel-criteria {fig=c5-msel-criteria width=0.85}
AIC và BIC của các đa thức bậc 1 đến 10 khớp với cả 392 xe. Cả hai giảm mạnh từ bậc 1 đến bậc 2. BIC nhỏ nhất ở bậc 2 rồi tăng. AIC có một thung lũng phẳng và nhỏ nhất ở bậc 7.
:::

RSS giảm từ 9385.9 ở bậc 1 xuống 7442.0 ở bậc 2, rồi giảm chậm xuống 7086.6 ở bậc 7. BIC nhỏ nhất ở bậc 2, bằng 2290.2. AIC nhỏ nhất ở bậc 7, bằng 2265.2, so với 2274.4 ở bậc 2. Vậy mức giảm 4.8 phần trăm của RSS từ bậc 2 đến bậc 7 đáng giá năm tham số thêm đối với AIC nhưng không đáng đối với BIC. Tập kiểm tra của @sec:msel-opening cũng chọn bậc 2, nhưng nó đo các mô hình khớp trên 50 xe, nơi phương sai của một mô hình lớn tốn kém hơn nhiều.

::: check chk:msel-criteria
1. Hai mô hình tuyến tính chuẩn lồng nhau trên $n = 100$ hàng chênh nhau một hệ số. $-2\ell$ phải giảm bao nhiêu để AIC ưu tiên mô hình lớn hơn? Với BIC thì sao?
2. Vì sao @eq:msel-gauss-loglik làm cho các tiêu chuẩn chỉ phụ thuộc vào RSS qua $\log \operatorname{RSS}$?
3. Có thể so sánh AIC của một mô hình trên dữ liệu các xe với AIC của một mô hình cho $\log \text{mpg}$ không?
:::
