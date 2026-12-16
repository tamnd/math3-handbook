---
title: Tóm tắt
source: content/P2-statistics/05-interval-estimation/summary.md
source_hash: "05c0df81"
translator: agent
reviewed_by: ""
---

- Một tập tin cậy là một tập ngẫu nhiên $C(X)$, và xác suất phủ $\gamma(\theta)$ của nó là khả năng nó chứa giá trị thật (@def:cint-confidence-set, @def:cint-coverage). Mức là một tính chất của phương pháp, không phải một xác suất cho tham số sau khi đã có dữ liệu (@pit:cint-probability-of-mu).
- Một đại lượng trục là một hàm của dữ liệu và tham số có phân phối không phụ thuộc vào tham số, và các phân vị của nó cho các khoảng chính xác (@def:cint-pivot, @thm:cint-pivot-interval). Trong một mẫu chuẩn, khoảng $t$ phủ $\mu$ và khoảng khi bình phương phủ $\sigma^2$ (@thm:cint-t-interval, @prop:cint-variance-interval). Cả hai đều dựa vào tính chuẩn, khoảng cho phương sai dựa vào nhiều nhất (@pit:cint-normality).
- Hai mẫu độc lập cho khoảng gộp cho $\mu_1 - \mu_2$ khi các phương sai bằng nhau, và khoảng của Welch khi chúng có thể khác nhau (@thm:cint-two-sample-t, @prop:cint-welch). Dữ liệu ghép cặp cần khoảng cho trung bình của hiệu số (@prop:cint-paired, @pit:cint-paired-as-independent).
- Với một tỉ lệ, khoảng Wald phủ kém, ngay cả khi $n$ lớn (@pit:cint-wald-proportion). Khoảng Wilson nghịch đảo thống kê điểm và phủ gần với mức (@def:cint-wilson, @prop:cint-wilson-solves). Khoảng Clopper-Pearson nghịch đảo các đuôi nhị thức và không bao giờ phủ dưới mức (@def:cint-clopper-pearson, @thm:cint-clopper-pearson-coverage). Độ phủ chính xác là một tổng hữu hạn (@alg:cint-coverage).
- Trong một mô hình chính quy, ước lượng hợp lý cực đại cho khoảng Wald $\hat\theta_n \pm z_{\alpha/2} / \sqrt{n I(\hat\theta_n)}$ với mức tiệm cận $1 - \alpha$ (@thm:cint-wald-asymptotic). Một phép biến đổi ổn định phương sai làm cho sai số chuẩn không còn phụ thuộc vào $\theta$ (@prop:cint-variance-stabilizing).
- Khoảng hợp lý giữ các $\theta$ với $\ell_n(\theta) \ge \ell_n(\hat\theta_n) - \frac12 \chi^2_{1, \alpha}$. Nó có mức tiệm cận, đi theo độ lệch của hàm hợp lý và tôn trọng mọi phép đổi tham số (@def:cint-likelihood-interval, @prop:cint-likelihood-asymptotic, @pit:cint-wald-boundary).
- Một khoảng dự báo phủ một quan sát mới, và nó rộng hơn khoảng tin cậy cho trung bình một thừa số gần $\sqrt{n+1}$ (@def:cint-prediction-interval, @prop:cint-prediction, @pit:cint-prediction-normality). Độ rộng của một khoảng quyết định cỡ của một nghiên cứu (@prop:cint-sample-size).
- Nhiều khoảng, mỗi khoảng ở mức $1 - \alpha$, có thể cùng bỏ lỡ thường xuyên hơn $\alpha$ rất nhiều. Quy tắc Bonferroni dùng mức $1 - \frac\alpha k$ cho mỗi khoảng trong $k$ khoảng (@prop:cint-bonferroni), và các khoảng được chọn sau khi nhìn dữ liệu mất mức của chúng (@pit:cint-selected).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(X)$ | một tập tin cậy, một tập các giá trị tham số tính từ dữ liệu | @sec:cint-meaning |
| $\gamma(\theta)$ | xác suất phủ của một tập tin cậy tại giá trị tham số $\theta$ | @sec:cint-meaning |
| $t_{k, \alpha}$ | điểm $\alpha$ trên của phân phối $t$ với $k$ bậc tự do | @sec:cint-pivots |
| $\chi^2_{k, \alpha}$ | điểm $\alpha$ trên của phân phối khi bình phương với $k$ bậc tự do | @sec:cint-pivots |
| $S_p^2$ | phương sai gộp của hai mẫu | @sec:cint-two-samples |
| $F_{m, n, \alpha}$ | điểm $\alpha$ trên của phân phối $F$ với $m$ và $n$ bậc tự do | @sec:cint-two-samples |
| $z_\alpha$ | điểm $\alpha$ trên của phân phối chuẩn tắc | @sec:cint-proportion |
| $J_n(\theta)$ | thông tin quan sát của một mẫu cỡ $n$ | @sec:cint-wald |
