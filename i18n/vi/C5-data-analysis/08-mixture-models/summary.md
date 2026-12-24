---
title: "Tóm tắt"
source: content/C5-data-analysis/08-mixture-models/summary.md
source_hash: "3088bbff"
translator: agent
reviewed_by: ""
---

- Một hỗn hợp hữu hạn là phân phối của một phép thử hai giai đoạn có một nhãn ẩn (@def:gmm-mixture). Một hỗn hợp Gauss có $d = (k - 1) + kp + kp(p+1)/2$ tham số tự do (@def:gmm-gaussian-mixture, @eq:gmm-params).
- Hàm hợp lý như nhau với cả $k!$ thứ tự của các thành phần (@prop:gmm-label-switching). Nó không bị chặn, và một ngưỡng sàn $\varepsilon$ trên các trị riêng làm nó bị chặn (@thm:gmm-unbounded).
- EM cực đại hóa kỳ vọng của hàm log hợp lý của dữ liệu đầy đủ $Q(\theta \mid \theta_t)$ ở mỗi bước (@def:gmm-complete-likelihood, @def:gmm-em). Mỗi bước nâng $\ell$ lên ít nhất bằng mức tăng của $Q$, theo bất đẳng thức Gibbs (@thm:gmm-em-ascent).
- EM là phép tăng theo tọa độ trên ELBO $F(q, \theta) \le \ell(\theta)$ (@def:gmm-elbo, @prop:gmm-elbo, @prop:gmm-coordinate-ascent).
- Với một hỗn hợp Gauss, bước M là một trung bình có trọng số và một ma trận hiệp phương sai có trọng số cho mỗi thành phần (@thm:gmm-m-step, @alg:gmm-em).
- Với các trọng số bằng nhau và các ma trận hiệp phương sai $\sigma^2 I$, EM dần về thuật toán Lloyd khi $\sigma \to 0$ (@thm:gmm-hard-limit). Các độ trách nhiệm đo mức nghi ngờ.
- Các điểm giới hạn của EM là điểm tới hạn dưới các điều kiện của Wu (@thm:gmm-wu). Tốc độ hội tụ là tuyến tính. BIC chọn $k$, sau khi loại bỏ các lần khớp bị ngưỡng sàn giữ lại (@eq:gmm-bic, @alg:gmm-bic).
- Với một cặp chuẩn có các giá trị thiếu ngẫu nhiên, EM hội tụ về ước lượng hợp lý cực đại. Các giá trị điền của nó nằm trên đường hồi quy của các trường hợp đầy đủ (@thm:gmm-missing-normal, @alg:gmm-em-missing).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi_j$ | trọng số của thành phần $j$ của một hỗn hợp | @sec:gmm-mixtures |
| $f(x; \mu, \Sigma)$ | mật độ chuẩn | @sec:gmm-mixtures |
| $f(x; \theta)$ | mật độ của một hỗn hợp | @sec:gmm-mixtures |
| $\ell(\theta)$ | hàm log hợp lý của dữ liệu quan sát được | @sec:gmm-mixtures |
| $\gamma_{ij}$ | độ trách nhiệm của thành phần $j$ đối với điểm $i$ | @sec:gmm-mixtures |
| $N_j$ | số đếm mềm của thành phần $j$ | @sec:gmm-mixtures |
| $\varepsilon$ | ngưỡng sàn của phương sai | @sec:gmm-mixtures |
| $\ell_c(\theta; z)$ | hàm log hợp lý của dữ liệu đầy đủ | @sec:gmm-em |
| $Q(\theta \mid \theta')$ | kỳ vọng của hàm log hợp lý của dữ liệu đầy đủ | @sec:gmm-em |
| $F(q, \theta)$ | cận dưới của bằng chứng | @sec:gmm-em |
| $J$ | đạo hàm của ánh xạ EM tại giới hạn của nó | @sec:gmm-convergence |
| $\tau^2$ | phương sai có điều kiện của $y$ khi biết $x$ | @sec:gmm-missing |
