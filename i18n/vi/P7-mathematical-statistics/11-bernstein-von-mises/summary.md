---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/11-bernstein-von-mises/summary.md
source_hash: "4b503e87"
translator: agent
reviewed_by: ""
---

- Phân phối hậu nghiệm là vững nếu tiên nghiệm gán khối lượng dương cho mỗi lân cận Kullback-Leibler của giá trị đúng và có các kiểm định có sai lầm nhỏ theo hàm mũ (@thm:brvm-schwartz).
- Chỉ cần có các kiểm định có sai lầm tiến tới $0$ là ta có các kiểm định như vậy (@lem:brvm-tests). Chúng tồn tại đối với các tập tham số compact và đối với các họ mũ (@prop:brvm-tests-exist).
- *Bernstein-von Mises.* Cho mô hình khả vi theo trung bình bình phương tại điểm trong tách biệt $\theta_0$ với thông tin khả nghịch, và cho mật độ tiên nghiệm liên tục và dương tại đó. Khi đó $d_{TV}(\Pi_n, N(\hat\theta_n, (n \hat I_n)^{-1})) \to 0$ theo xác suất với một tâm tốt $\hat\theta_n$ (@thm:brvm-main).
- Vậy các khoảng giữa hai phân vị hậu nghiệm và các ellipsoid quanh $\hat\theta_n$ có xác suất phủ đúng trong giới hạn (@cor:brvm-credible). Không phải mọi tập tin cậy Bayes đều có tính chất này (@pit:brvm-any-set).
- Trung vị hậu nghiệm, và kỳ vọng hậu nghiệm khi tiên nghiệm có kỳ vọng, có phân phối giới hạn $N(0, I^{-1})$ (@thm:brvm-bayes-estimators).
- Trong một mô hình sai, tâm thì đúng còn độ rộng thì sai (@thm:brvm-misspecified, phát biểu mà không chứng minh).
- Bằng chứng là $(2\pi/n)^{k/2} L_n(\hat\theta_n) \pi(\hat\theta_n)/\sqrt{\det I}$, sai khác một thừa số tiến tới $1$ (@thm:brvm-laplace). Mỗi tham số thêm vào có cái giá $\frac12 \ln n$ (@cor:brvm-bic).
- Với đầu mút của một phân phối đều, giới hạn là phân phối mũ (@prop:brvm-uniform). Tại biên của $\Theta$, các tập tin cậy Bayes có thể không có xác suất phủ đúng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pi_n$ | phân phối hậu nghiệm | @sec:brvm-posterior |
| $K_\varepsilon$ | lân cận Kullback-Leibler | @sec:brvm-posterior |
| $\tilde\Pi_n$ | phân phối hậu nghiệm của $\sqrt n \, (\theta - \theta_0)$ | @sec:brvm-theorem |
| $\hat\ell_j$ | giá trị lớn nhất của lôgarit của hàm hợp lý của mô hình $M_j$ | @sec:brvm-laplace |
| $B_{10}$ | hệ số Bayes của $M_1$ so với $M_0$ | @sec:brvm-laplace |
