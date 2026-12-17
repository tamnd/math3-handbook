---
title: Tóm tắt
source: content/P2-statistics/10-least-squares-regression/summary.md
source_hash: 1e3911d7
translator: agent
reviewed_by: ""
---

- Đường bình phương tối thiểu cực tiểu hóa tổng bình phương các sai số theo phương thẳng đứng. Hệ số góc của nó là $\frac{S_{xy}}{S_{xx}} = r\frac{s_y}{s_x}$, nên giá trị $y$ dự đoán dịch đi ít độ lệch chuẩn hơn $x$: đó là hiệu ứng hồi quy (@eq:ols-line, @pit:ols-regression-fallacy).
- Mô hình hồi quy tuyến tính là $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ với một ma trận thiết kế đã biết có hạng $p$ và các sai số không tương quan có phương sai $\sigma^2$ (@def:ols-linear-model, @def:ols-design-matrix).
- Ước lượng bình phương tối thiểu là $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y}$, và các giá trị khớp $H\mathbf{Y}$ là hình chiếu trực giao của dữ liệu lên không gian cột (@thm:ols-estimator-formula, @prop:ols-hat-properties).
- $\hat{\boldsymbol{\beta}}$ không chệch với hiệp phương sai $\sigma^2(X^{\mathsf T}X)^{-1}$, và $s^2 = \frac{\operatorname{RSS}}{n - p}$ là một ước lượng không chệch của $\sigma^2$ (@thm:ols-moments, @prop:ols-rss-expectation).
- Khi sai số có phân phối chuẩn, $\frac{\hat\beta_j - \beta_j}{\operatorname{se}_j}$ có phân phối $t(n - p)$. Điều này cho các khoảng cho các hệ số, cho đáp ứng trung bình và cho một đáp ứng mới (@thm:ols-normal-inference, @prop:ols-mean-response, @prop:ols-prediction-interval). Các khoảng này giả thiết mô hình đúng (@pit:ols-extrapolation).
- Giá trị mũ $h_{ii}$ nằm trong $[0, 1]$ và đo hàng $i$ cách các hàng khác bao xa. Khoảng cách Cook kết hợp nó với phần dư, và bằng độ dịch chuyển của phép khớp khi xóa điểm đó (@def:ols-hat-value, @def:ols-cooks-distance, @lem:ols-delete-one).
- Các cột gần phụ thuộc tuyến tính làm phương sai phóng đại lên $\operatorname{VIF}_j = \frac{1}{1 - R_j^2}$ lần (@prop:ols-vif). Hồi quy ridge co ước lượng lại, thêm độ chệch, và với một $\lambda$ thích hợp có sai số bình phương trung bình nhỏ hơn bình phương tối thiểu (@def:ols-ridge, @thm:ols-ridge-mse).
- Sai số huấn luyện luôn giảm khi thêm cột. Kiểm định chéo bỏ một ước lượng sai số dự báo, với chi phí của một lần khớp, bằng lối tắt $\frac1n\sum_i\big(\frac{e_i}{1 - h_{ii}}\big)^2$ (@def:ols-loocv, @thm:ols-loocv-shortcut).
- Hãy tính phép khớp bằng QR Householder, không bằng hệ phương trình chuẩn, vì $\kappa(X^{\mathsf T}X) = \kappa(X)^2$ (@alg:ols-qr, @ex:ols-ill-conditioned).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_{xx}$ | tổng bình phương độ lệch của các giá trị $x$ so với trung bình của chúng | @sec:ols-line |
| $\hat{\boldsymbol{\beta}}$ | ước lượng bình phương tối thiểu của vectơ hệ số của một mô hình hồi quy tuyến tính | @sec:ols-estimator |
| $H$ | ma trận mũ $X(X^{\mathsf T} X)^{-1}X^{\mathsf T}$ | @sec:ols-estimator |
| $\operatorname{RSS}$ | tổng bình phương phần dư, tổng các bình phương của các phần dư | @sec:ols-estimator |
| $s^2$ | phương sai phần dư $\operatorname{RSS}/(n - p)$, một ước lượng không chệch của phương sai sai số | @sec:ols-moments |
| $h_{ii}$ | giá trị mũ của quan sát $i$, phần tử đường chéo $(i, i)$ của ma trận mũ | @sec:ols-diagnostics |
| $r_i$ | phần dư chuẩn hóa của quan sát $i$ | @sec:ols-diagnostics |
| $\hat{\boldsymbol{\beta}}_{(i)}$ | ước lượng bình phương tối thiểu từ dữ liệu không có quan sát $i$ | @sec:ols-diagnostics |
| $D_i$ | khoảng cách Cook của quan sát $i$ | @sec:ols-diagnostics |
| $\operatorname{TSS}$ | tổng bình phương toàn phần, tổng bình phương độ lệch của các đáp ứng so với trung bình của chúng | @sec:ols-diagnostics |
| $R^2$ | hệ số xác định $1 - \operatorname{RSS}/\operatorname{TSS}$ | @sec:ols-diagnostics |
| $\operatorname{VIF}_j$ | hệ số phóng đại phương sai của biến hồi quy $j$ | @sec:ols-ridge |
| $\hat{\boldsymbol{\beta}}_\lambda$ | ước lượng hồi quy ridge với tham số phạt $\lambda$ | @sec:ols-ridge |
| $\bar R^2$ | R bình phương hiệu chỉnh, $1 - \frac{\operatorname{RSS}/(n - p)}{\operatorname{TSS}/(n - 1)}$ | @sec:ols-model-choice |
| $\operatorname{CV}$ | sai số kiểm định chéo bỏ một của một mô hình | @sec:ols-model-choice |
