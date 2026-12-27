---
title: Một giá có nhiễu
source: content/P6-stochastic-calculus/05-strong-solutions/01-ssde-opening.md
source_hash: "799fed13"
translator: agent
reviewed_by: ""
---

Một khoản tiền gửi ngân hàng tăng theo phương trình $s' = \mu s$, nên $s(t) = s(0) e^{\mu t}$. Một cổ phiếu tăng với một tốc độ thay đổi theo từng thời điểm. Mô hình đơn giản nhất thêm vào tốc độ đó một nhiễu $\sigma \, dB_t$, với tác động tỉ lệ với giá:
$$ dS_t = \mu S_t \, dt + \sigma S_t \, dB_t . $$ {#eq:ssde-gbm-equation}
Đây là một phương trình vi phân ngẫu nhiên, cách viết gọn của phương trình tích phân $S_t = S_0 + \int_0^t \mu S_u \, du + \int_0^t \sigma S_u \, dB_u$. Chương 3 đã giải nó: theo @thm:itof-exponential với $X = \mu t + \sigma B$, quá trình $S_t = S_0 \, \mathcal{E}(X)_t$ là nghiệm duy nhất, và
$$ S_t = S_0 \exp \Big( \big( \mu - \tfrac12 \sigma^2 \big) t + \sigma B_t \Big) . $$ {#eq:ssde-gbm-solution}

::: example ex:ssde-stock (Trung bình và trung vị của một giá)
Cho $\mu = 0.05$, $\sigma = 0.2$ và $S_0 = 100$. Số mũ trong @eq:ssde-gbm-solution có phân phối Gauss với trung bình $(\mu - \frac12 \sigma^2) t = 0.03 t$ và phương sai $\sigma^2 t = 0.04 t$. Trung vị của $S_t$ là giá trị ứng với trung vị $0$ của $\sigma B_t$, tức là $100 e^{0.03 t}$. Để tính trung bình, ta dùng $\mathbb{E} e^{\sigma B_t} = e^{\sigma^2 t/2}$ và được $100 e^{0.05 t}$. Tại $t = 1$, trung bình là $105.13$ và trung vị là $103.05$. Trung bình tăng với tốc độ $\mu$ của ngân hàng, còn quỹ đạo điển hình chỉ tăng với tốc độ $\mu - \frac12 \sigma^2$. Tại $t = 10$, hai giá trị đó là $164.87$ và $134.99$ (@fig:ssde-gbm).
:::

Một số ít quỹ đạo lớn kéo trung bình lên, còn một nửa số quỹ đạo nằm dưới trung vị. Trong phép kiểm tra của `GBMMeanMedian` trong `examples/P6/sde`, một mẫu gồm $200000$ giá trị chính xác của $S_1$ có trung bình $105.10$, và $50.1$ phần trăm số giá trị nằm dưới $103.05$.

Với $dX_t = \sin(X_t) \, dt + \sqrt{1 + X_t^2} \, dB_t$, hiện chưa có công thức nào được biết. Chương này hỏi: một quá trình giải một phương trình như vậy theo nghĩa nào? Khi nào có nghiệm, và khi nào chỉ có một nghiệm? Những tính chất nào của phương trình vi phân thường vẫn còn khi có nhiễu?

::: check chk:ssde-opening
1. Trong @ex:ssde-stock, tìm xác suất để $S_1 > 105.13$.
2. Giá trị nào của $\sigma$ làm cho trung vị của $S_t$ không đổi, với $\mu = 0.05$?
:::
