---
title: Tóm tắt
source: content/P2-statistics/07-bayesian-inference/summary.md
source_hash: 4b13da71
translator: agent
reviewed_by: ""
---

- Một tiên nghiệm $\pi(\theta)$ và một mô hình $f(x \mid \theta)$ cho một phân phối đồng thời. Hậu nghiệm là phân phối có điều kiện của $\theta$ khi biết dữ liệu: $\pi(\theta \mid x) \propto \pi(\theta)L(\theta)$ (@def:conj-prior, @def:conj-posterior). Một giá trị có xác suất tiên nghiệm 0 thì mãi bằng 0 (@pit:conj-zero-prior).
- Một tiên nghiệm beta và dữ liệu nhị thức cho một hậu nghiệm beta: $\operatorname{Beta}(a + k, b + n - k)$. Kỳ vọng hậu nghiệm là một trung bình có trọng số của kỳ vọng tiên nghiệm và $\frac kn$, và trọng số của dữ liệu dần về 1 (@thm:conj-beta-binomial, @prop:conj-posterior-mean-weights).
- Cập nhật từng quan sát một cho cùng hậu nghiệm với cập nhật bằng toàn bộ dữ liệu (@prop:conj-sequential). Với tiên nghiệm đều, phép thử tiếp theo thành công với xác suất $\frac{k+1}{n+2}$ (@prop:conj-rule-of-succession).
- Tiên nghiệm gamma liên hợp với dữ liệu Poisson và dữ liệu mũ, và tiên nghiệm chuẩn liên hợp với dữ liệu chuẩn có phương sai đã biết, khi đó các độ chính xác cộng lại. Mọi họ mũ đều có một họ liên hợp (@prop:conj-gamma-poisson, @thm:conj-normal-normal, @thm:conj-expfam-conjugate).
- Một khoảng tin cậy Bayes chứa $\theta$ với một xác suất hậu nghiệm đã nêu. Khoảng HPD là khoảng ngắn nhất, và @alg:conj-hpd tìm nó từ các phân vị. Một khoảng tin cậy Bayes không phải là một khoảng tin cậy (@def:conj-credible, @def:conj-hpd, @pit:conj-credible-confidence).
- Kỳ vọng hậu nghiệm làm cực tiểu rủi ro Bayes cho tổn thất bình phương, và trung vị hậu nghiệm làm cực tiểu nó cho tổn thất tuyệt đối. Các ước lượng Bayes bị chệch, và chúng đổi độ chệch lấy phương sai (@thm:conj-posterior-mean-optimal, @prop:conj-posterior-median).
- Phân phối dự báo lấy trung bình mô hình theo hậu nghiệm. Nó rộng hơn phân phối thế vào; với dữ liệu nhị thức, nó là phân phối beta-nhị thức (@def:conj-predictive, @prop:conj-beta-binomial-predictive).
- Một tiên nghiệm phi chính quy có thể cho một hậu nghiệm chính quy, nhưng điều này phải được kiểm tra. Tiên nghiệm Jeffreys $\sqrt{I(\theta)}$ không phụ thuộc vào cách chọn tham số (@def:conj-improper, @pit:conj-improper-posterior, @prop:conj-jeffreys-invariant).
- Với dữ liệu chuẩn có cả hai tham số chưa biết, tiên nghiệm chuẩn-gamma là liên hợp, và hậu nghiệm biên của $\mu$ là một phân phối $t$. Tiên nghiệm $\frac{1}{\sigma^2}$ cho lại khoảng $t$ (@thm:conj-normal-gamma, @cor:conj-flat-t).
- Hậu nghiệm tập trung tại giá trị thật và trở nên chuẩn. Các hệ số Bayes so sánh các mô hình, và chúng có thể mâu thuẫn với các giá trị p khi mẫu lớn (@prop:conj-concentration, @def:conj-bayes-factor, @ex:conj-lindley).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi(\theta)$ | mật độ tiên nghiệm của tham số; $\pi(\theta \mid x)$ là mật độ hậu nghiệm | @sec:conj-posterior |
| $m(x)$ | mật độ biên của dữ liệu, kỳ vọng tiên nghiệm của hàm hợp lý | @sec:conj-posterior |
| $\operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$ | phân phối chuẩn-gamma của kỳ vọng và độ chính xác của phân phối chuẩn | @sec:conj-normal-gamma |
| $L(\theta, a)$ | tổn thất của giá trị ước lượng $a$ khi tham số là $\theta$ | @sec:conj-decision |
| $r(\pi, \delta)$ | rủi ro Bayes của ước lượng $\delta$ dưới tiên nghiệm $\pi$ | @sec:conj-decision |
| $\operatorname{BetaBin}(m, a, b)$ | phân phối beta-nhị thức với $m$ phép thử và các tham số $a$ và $b$ | @sec:conj-predictive |
| $\pi_J$ | tiên nghiệm Jeffreys, tỉ lệ với căn bậc hai của thông tin Fisher | @sec:conj-priors |
| $B_{01}$ | hệ số Bayes của mô hình $M_0$ so với mô hình $M_1$ | @sec:conj-large-samples |
