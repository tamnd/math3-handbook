---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/05-m-estimators/summary.md
source_hash: "05df8ded"
translator: agent
reviewed_by: ""
---

- Một ước lượng M làm cho $P_n m_\theta$ gần như lớn nhất có thể, và một ước lượng Z là nghiệm của $P_n \psi_\theta = 0$ (@def:mzes-estimators). Đích của ước lượng là điểm tương ứng đối với $P$.
- Tính vững suy ra từ hội tụ đều và một cực đại tách biệt (@thm:mzes-argmax), từ một tập compact và tính nửa liên tục (@thm:mzes-wald), hoặc từ tính lồi (@thm:mzes-convex).
- Dưới các điều kiện cổ điển, $\sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N(0, V^{-1} S V^{-\mathsf T})$ (@thm:mzes-asymptotic-normal). Trong một mô hình đúng thỏa mãn các điều kiện thông tin, $V = S = I$ (@cor:mzes-mle).
- Trong một mô hình sai, phương pháp hợp lý cực đại ước lượng phân phối gần nhất, và ta ước lượng được ma trận sandwich từ dữ liệu (@prop:mzes-sandwich-consistent).
- Một bước của phương pháp Newton từ một ước lượng ban đầu có sai số cấp $1/\sqrt n$ cho cùng phân phối giới hạn với không điểm (@thm:mzes-one-step).
- Một tiêu chuẩn lồi không cần có đạo hàm tại mỗi $x$ (@thm:mzes-convex-normal). Các ví dụ là phân vị và sai số tuyệt đối.
- Một giá trị sai có thể làm hỏng trung bình. Trung vị, MAD và ước lượng Huber chịu được gần một nửa dữ liệu sai (@prop:mzes-breakdown). Ước lượng Huber có phương sai lớn nhất trên các nhiễm bẩn đối xứng là nhỏ nhất (@thm:mzes-huber-minimax).
- Khi chỉ biết phương sai hữu hạn, trung vị của các trung bình có sai số nhiều nhất là $2 \sigma \sqrt{K/n}$ với xác suất ít nhất $1 - e^{-K/8}$ (@thm:mzes-median-of-means).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P f$, $P_n f$, $G_n f$ | kỳ vọng dưới $P$, trung bình trên dữ liệu, hiệu đã nhân với $\sqrt n$ | @sec:mzes-definition |
| $m_\theta$, $\psi_\theta$, $\rho$ | tiêu chuẩn, hàm của phương trình ước lượng, tổn thất | @sec:mzes-definition |
| $V$, $S$ | $-P \dot\psi_{\theta_0}$, $P \psi_{\theta_0} \psi_{\theta_0}^{\mathsf T}$ | @sec:mzes-normality |
| $\operatorname{IF}(x)$ | hàm ảnh hưởng | @sec:mzes-robustness |
| $\mathcal{P}_\varepsilon$ | lân cận nhiễm bẩn | @sec:mzes-huber |
| $K$ | số khối | @sec:mzes-heavy-tails |
