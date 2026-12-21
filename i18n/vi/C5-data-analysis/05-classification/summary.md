---
title: "Tóm tắt"
source: content/C5-data-analysis/05-classification/summary.md
source_hash: "b42cd1b4"
translator: agent
reviewed_by: ""
---

- Một bộ phân loại gọi tên một lớp từ các số đo. Các lỗi của nó trên một tập kiểm tra, xếp vào một ma trận nhầm lẫn, đo chất lượng của nó (@sec:clf-opening).
- Bộ phân loại Bayes chọn lớp có xác suất hậu nghiệm lớn nhất và có tỉ lệ lỗi nhỏ nhất, gọi là sai số Bayes (@thm:clf-bayes-optimal). Chi phí không bằng nhau dời ngưỡng tới $c_0 / (c_0 + c_1)$ (@prop:clf-cost-threshold).
- Các lớp Gauss có chung một ma trận hiệp phương sai cho các biên tuyến tính (@thm:clf-lda-linear). LDA và QDA đưa các ước lượng vào công thức Bayes (@def:clf-lda, @alg:clf-lda).
- Các hướng Fisher giải $B w = \lambda S_W w$, với nhiều nhất $K - 1$ trị riêng dương (@thm:clf-fisher). Với hai lớp, chúng cho vectơ pháp tuyến của LDA (@prop:clf-fisher-lda).
- Mô hình hồi quy logistic làm cho log tỉ số chênh là tuyến tính (@def:clf-logistic-model). Hàm log hợp lý của nó lõm với ma trận Hesse $-X^T W X$ (@prop:clf-concave), và điểm cực đại của nó tồn tại khi và chỉ khi các lớp không bị tách (@thm:clf-logistic-existence).
- Phương pháp Newton cho mô hình logistic chính là IRLS và hội tụ bậc hai (@thm:clf-irls-newton, @alg:clf-irls). Bước đầu tiên của nó từ $\beta = 0$ đã chỉ theo hướng của LDA (@prop:clf-first-step). Một số hạng phạt ridge cho một ước lượng duy nhất khi các lớp bị tách. Mô hình đa thức dùng hàm softmax và ma trận Hesse của nó (@def:clf-softmax, @prop:clf-softmax-hessian, @alg:clf-softmax-newton).
- Bộ phân loại k-NN bỏ phiếu giữa các điểm huấn luyện gần nhất (@def:clf-knn, @alg:clf-knn). Ở giới hạn, lỗi của 1-NN nhiều nhất bằng hai lần sai số Bayes (@prop:clf-cover-hart). Việc đổi thang đo làm thay đổi các khoảng cách của nó.
- Đường cong ROC cho thấy độ nhạy theo tỉ lệ dương tính giả với mọi ngưỡng, và diện tích dưới nó là xác suất để một điểm dương tính có điểm số cao hơn một điểm âm tính (@def:clf-roc, @thm:clf-auc).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi_k$ | xác suất tiên nghiệm của lớp $k$ | @sec:clf-bayes |
| $p_k(x)$ | xác suất hậu nghiệm của lớp $k$ tại $x$ | @sec:clf-bayes |
| $R^*$ | sai số Bayes, tỉ lệ lỗi của bộ phân loại Bayes | @sec:clf-bayes |
| $\sigma(t)$ | hàm logistic $1 / (1 + e^{-t})$ | @sec:clf-logistic |
| $\operatorname{softmax}(\eta)$ | hàm softmax của một vectơ, với các phần tử $e^{\eta_k}$ chia cho tổng của chúng | @sec:clf-irls |
