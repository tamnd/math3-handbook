---
title: "Tóm tắt"
source: content/P2-statistics/12-normal-linear-model/summary.md
source_hash: 565ee7f1
translator: agent
reviewed_by: ""
---

- Mô hình tuyến tính chuẩn là $\mathbf{Y} \sim \mathcal{N}_n(X\boldsymbol{\beta}, \sigma^2 I_n)$. Các ước lượng hợp lý cực đại của nó là $\hat{\boldsymbol{\beta}}$ của bình phương tối thiểu và $\hat{\sigma}^2 = \frac{\operatorname{RSS}}{n}$, ước lượng này bị chệch xuống (@def:nlm-normal-linear-model, @prop:nlm-mle, @pit:nlm-mle-variance).
- Một ước lượng tuyến tính $\mathbf{c}^{\mathsf T}\mathbf{Y}$ không chệch đối với $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ khi $X^{\mathsf T}\mathbf{c} = \mathbf{a}$. Một hàm tuyến tính ước lượng được khi $\mathbf{a}$ nằm trong không gian hàng của $X$ (@def:nlm-linear-unbiased, @eq:nlm-unbiased, @prop:nlm-estimable).
- Gauss-Markov: với các sai số không tương quan có cùng phương sai, $\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}}$ có phương sai nhỏ nhất trong các ước lượng tuyến tính không chệch, và $\operatorname{Cov}\tilde{\boldsymbol{\beta}} - \operatorname{Cov}\hat{\boldsymbol{\beta}}$ nửa xác định dương. Khẳng định này không nói gì về các ước lượng chệch hay phi tuyến (@thm:nlm-gauss-markov, @pit:nlm-best-in-class).
- Với $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2V$, bình phương tối thiểu tổng quát $(X^{\mathsf T}V^{-1}X)^{-1}X^{\mathsf T}V^{-1}\mathbf{Y}$ là tốt nhất. Nó là bình phương tối thiểu trên dữ liệu đã được làm trắng bởi $V^{-1/2}$, và là bình phương tối thiểu có trọng số khi $V$ chéo (@def:nlm-gls, @thm:nlm-aitken, @alg:nlm-gls).
- Với $\mathbf{Z}$ chuẩn tắc và $A$ đối xứng, $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ có phân phối khi bình phương đúng khi $A^2 = A$, với $\operatorname{rank}A$ bậc tự do. Hai dạng như vậy độc lập khi $AB = 0$ (@thm:nlm-idempotent-chi-squared, @prop:nlm-craig).
- Cochran: nếu $I_n = \sum_i A_i$ với các $A_i$ đối xứng và $\sum_i\operatorname{rank}A_i = n$, thì các dạng $\mathbf{Z}^{\mathsf T}A_i\mathbf{Z}$ là các biến khi bình phương độc lập (@thm:nlm-cochran, @eq:nlm-three-pieces).
- Ra khỏi giả thuyết không, các dạng là không trung tâm, với kỳ vọng $r + \lambda$ đối với $\chi^2(r, \lambda)$; lực của một kiểm định tăng theo $\lambda$ (@def:nlm-noncentral-chi-squared, @prop:nlm-noncentral-mean).
- Thống kê $F$ của $H_0 : C\boldsymbol{\beta} = \mathbf{0}$ là $\frac{(\operatorname{RSS}_0 - \operatorname{RSS})/q}{\operatorname{RSS}/(n - p)}$. Nó có phân phối $F(q, n - p, \lambda)$, nó là kiểm định tỉ số hợp lý, và kiểm định $t$ cùng phân tích phương sai một nhân tố là các trường hợp đặc biệt (@thm:nlm-f-test, @prop:nlm-f-lrt, @cor:nlm-t-test, @cor:nlm-anova-f).
- Ellipsoid tin cậy cho $\boldsymbol{\beta}$ đến từ cùng phân phối $F$. Bóng của nó trên mọi hướng cho các khoảng Scheffé, và trên đường hồi quy cho dải Working-Hotelling (@prop:nlm-ellipsoid, @prop:nlm-scheffe-shadows, @prop:nlm-working-hotelling).
- Không có tính chuẩn, các ước lượng vẫn giữ kỳ vọng và ma trận hiệp phương sai của chúng, và kiểm định $F$ đúng với mẫu lớn khi các giá trị mũ nhỏ. Với các phương sai không bằng nhau, ước lượng sandwich cho các sai số chuẩn vững, nhưng chúng quá nhỏ với mẫu nhỏ (@prop:nlm-large-sample, @prop:nlm-sandwich, @pit:nlm-sandwich-small-n).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{\sigma}^2$ | ước lượng hợp lý cực đại $\operatorname{RSS}/n$ của phương sai sai số | @sec:nlm-model |
| $\hat{\boldsymbol{\beta}}_{\mathrm{GLS}}$ | ước lượng bình phương tối thiểu tổng quát | @sec:nlm-gls |
| $s_V^2$ | ước lượng không chệch của $\sigma^2$ từ các phần dư của bình phương tối thiểu tổng quát | @sec:nlm-gls |
| $\operatorname{RSS}_0$ | tổng bình phương phần dư của mô hình rút gọn | @sec:nlm-f-test |
| $P_0$ | ma trận mũ của mô hình rút gọn | @sec:nlm-f-test |
| $\hat V$ | ước lượng sandwich của ma trận hiệp phương sai của ước lượng bình phương tối thiểu | @sec:nlm-robustness |
