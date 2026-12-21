---
title: "Tóm tắt"
source: content/C5-data-analysis/06-model-selection/summary.md
source_hash: "992db3e3"
translator: agent
reviewed_by: ""
---

- Sai số huấn luyện của một mô hình khớp là mất mát trung bình của nó trên chính dữ liệu của nó (@def:msel-training-error), và sai số kiểm tra là mất mát trung bình của nó trên một lần rút mới (@def:msel-test-error). Trên 50 xe huấn luyện, sai số huấn luyện của các đa thức giảm từ 25.4 xuống 17.2. Sai số kiểm tra trên 342 xe nhỏ nhất ở bậc 2, bằng 19.1, rồi tăng nhanh. Một mô hình khớp bám theo nhiễu là bị quá khớp.
- Tại một điểm, sai số kiểm tra kỳ vọng bằng nhiễu cộng bình phương độ chệch cộng phương sai (@thm:msel-bias-variance). Với một bộ làm trơn tuyến tính, cả hai số hạng đều có dạng hiển (@eq:msel-smoother-bv), và mô hình khớp k láng giềng gần nhất có phương sai $\sigma^2/k$ (@prop:msel-knn-bias-variance).
- Với một thiết kế cố định, độ lạc quan kỳ vọng của sai số huấn luyện là $\frac2n \sum_i \operatorname{Cov}(\hat y_i, y_i)$ (@thm:msel-optimism), và bằng $2\sigma^2 \operatorname{tr}(S)/n$ với một bộ làm trơn tuyến tính $\hat y = Sy$ (@prop:msel-smoother-optimism). Tiêu chuẩn Cp của Mallows cộng đại lượng này vào sai số huấn luyện (@def:msel-cp) và không chệch đối với sai số trong mẫu (@thm:msel-cp-unbiased).
- AIC cộng $2p$ vào $-2\ell(\hat\theta)$ và ước lượng mất mát Kullback-Leibler kỳ vọng (@def:msel-aic, @thm:msel-aic). BIC cộng $p \log n$ và xấp xỉ log hợp lý biên (@def:msel-bic). Trong một họ lồng nhau, BIC tìm ra mô hình thật với xác suất tiến tới 1, còn AIC thì không (@thm:msel-bic-consistent). Trên dữ liệu các xe, AIC chọn bậc 7 và BIC chọn bậc 2.
- Kiểm định chéo k phần khớp $k$ lần, mỗi lần bỏ ra một phần (@def:msel-kfold, @alg:msel-kfold). Với bình phương tối thiểu có phạt bậc hai, phần dư bỏ một là $(y_i - \hat y_i)/(1 - S_{ii})$ (@thm:msel-smoother-loocv, @alg:msel-loocv-smoother), nhưng với láng giềng gần nhất thì không. GCV thay mỗi $S_{ii}$ bằng trung bình của chúng (@def:msel-gcv, @alg:msel-gcv).
- Quy tắc một sai số chuẩn chọn mô hình đơn giản nhất nằm trong phạm vi một sai số chuẩn quanh sai số kiểm định chéo nhỏ nhất. Với lasso trên các mẫu rượu vang, nó giữ bảy phép đo, với sai số kiểm tra 0.434.
- Những lựa chọn được thực hiện với mọi hàng trước kiểm định chéo làm cho ước lượng của nó không trung thực: trên nhiễu thuần túy với 1000 đặc trưng, ước lượng giảm xuống 0.010 trong khi sai số thật là 1/2. Kiểm định chéo lồng nhau ước lượng sai số của một quy trình bao gồm cả việc chọn. Thứ tự thời gian và các nhóm cần những cách chia phần tôn trọng chúng.
- Một mẫu bootstrap chứa một hàng cho trước với xác suất $1 - (1 - 1/n)^n \to 0.632$ (@prop:msel-bootstrap-distinct), nên ước lượng bootstrap đơn thuần của sai số dự đoán quá nhỏ. Bootstrap bỏ một và bộ ước lượng .632 hiệu chỉnh điều đó, và trên các mẫu rượu vang chúng phù hợp với kiểm định chéo.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{\operatorname{err}}$ | sai số huấn luyện | @sec:msel-opening |
| $\operatorname{Err}_{\mathcal T}$, $\operatorname{Err}$ | sai số kiểm tra khi biết dữ liệu huấn luyện $\mathcal T$, và trung bình của nó | @sec:msel-opening |
| $N_k(x_0)$ | $k$ điểm thiết kế gần $x_0$ nhất | @sec:msel-bias-variance |
| $\operatorname{Err}_{\text{in}}$ | sai số trong mẫu | @sec:msel-optimism |
| $\omega$ | độ lạc quan kỳ vọng của sai số huấn luyện | @sec:msel-optimism |
| $S$ | ma trận làm trơn với $\hat y = Sy$ | @sec:msel-optimism |
| $C_p$ | tiêu chuẩn Cp của Mallows | @sec:msel-optimism |
| $\operatorname{AIC}$, $\operatorname{BIC}$ | tiêu chuẩn thông tin Akaike và tiêu chuẩn thông tin Bayes | @sec:msel-criteria |
| $\kappa(i)$ | phần chứa hàng $i$ | @sec:msel-cv |
| $\operatorname{CV}$, $\operatorname{GCV}$ | sai số kiểm định chéo và sai số kiểm định chéo tổng quát hóa | @sec:msel-cv |
| $\widehat{\operatorname{Err}}^{(1)}$, $\widehat{\operatorname{Err}}^{(.632)}$ | ước lượng bootstrap bỏ một và ước lượng .632 | @sec:msel-bootstrap |
