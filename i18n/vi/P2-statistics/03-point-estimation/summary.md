---
title: Tóm tắt
source: content/P2-statistics/03-point-estimation/summary.md
source_hash: "6ab29d24"
translator: agent
reviewed_by: ""
---

- Một mô hình thống kê là một họ $\{P_\theta : \theta \in \Theta\}$ các phân phối cho dữ liệu (@def:pest-model). Nó khả định khi các tham số khác nhau cho các phân phối khác nhau (@def:pest-identifiable). Mọi kết quả về một ước lượng chỉ đúng dưới mô hình (@pit:pest-model-assumption).
- Một ước lượng là một thống kê $T = t(X)$ dùng để đoán $g(\theta)$ (@def:pest-estimator). Độ chệch của nó là $E_\theta T - g(\theta)$, và nó không chệch khi độ chệch bằng 0 với mọi $\theta$ (@def:pest-bias).
- Sai số bình phương trung bình bằng phương sai cộng bình phương độ chệch (@def:pest-mse, @thm:pest-bias-variance). Với một mẫu chuẩn, $\hat\sigma_n^2$ chệch thắng $S_n^2$ không chệch (@prop:pest-s2-mse). Với số sê-ri, giá trị lớn nhất thắng trung bình (@prop:pest-uniform-max). Mô phỏng đo cả hai sai số khi không có công thức (@alg:pest-mse).
- Một ước lượng vững khi nó hội tụ theo xác suất tới $g(\theta)$ dưới mọi $P_\theta$ (@def:pest-consistent). Một sai số bình phương trung bình dần tới 0 là đủ (@prop:pest-mse-consistent), và các hàm liên tục giữ tính vững (@lem:pest-continuous-map).
- Phương pháp mômen cân bằng các mômen của mô hình với các mômen mẫu (@def:pest-method-of-moments). Nó vững mạnh khi ánh xạ mômen có nghịch đảo liên tục (@thm:pest-moments-consistent).
- Một thống kê là đủ khi phân phối có điều kiện của dữ liệu khi biết nó không phụ thuộc vào $\theta$ (@def:pest-sufficient). Định lý phân tích nhân tử tìm ra các thống kê đủ (@thm:pest-factorization), và các họ mũ có các tổng làm thống kê đủ (@def:pest-exponential-family, @prop:pest-expfam-sufficient).
- Lấy điều kiện theo một thống kê đủ giữ nguyên độ chệch và không làm tăng sai số (@thm:pest-rao-blackwell). Một hàm không chệch của một thống kê đủ đầy đủ là ước lượng không chệch phương sai nhỏ nhất (@def:pest-complete, @thm:pest-lehmann-scheffe).
- Các đường sai số cắt nhau, nên không có ước lượng nào tốt nhất tại mọi $\theta$. Hiệu quả tương đối so sánh hai ước lượng qua sai số của chúng, và trung vị thắng trung bình khi đuôi nặng (@prop:pest-median-efficiency).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{\theta}$ | một ước lượng của tham số $\theta$ | @sec:pest-estimators |
| $b_T(\theta)$ | độ chệch $E_\theta T - g(\theta)$ của ước lượng $T$ | @sec:pest-estimators |
| $\operatorname{MSE}_T(\theta)$ | sai số bình phương trung bình $E_\theta (T - g(\theta))^2$ của ước lượng $T$ | @sec:pest-estimators |
