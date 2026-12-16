---
title: Tóm tắt
source: content/P2-statistics/04-maximum-likelihood/summary.md
source_hash: "a80967ce"
translator: agent
reviewed_by: ""
---

- Hàm hợp lý là xác suất hoặc mật độ của dữ liệu quan sát được, xem như một hàm của tham số, và hàm log hợp lý là lôgarit của nó (@def:mle-likelihood). Chỉ các tỉ số hợp lý mới có ý nghĩa, và hàm hợp lý không phải là một mật độ của $\theta$ (@pit:mle-not-probability).
- Ước lượng hợp lý cực đại cực đại hóa hàm hợp lý (@def:mle-mle). Nó có thể nằm tại một biên (@ex:mle-uniform), có thể không tồn tại (@pit:mle-may-not-exist), và giao hoán với mọi hàm của tham số (@prop:mle-invariance). Trong một họ mũ, nó làm khớp trung bình của thống kê đủ (@prop:mle-expfam).
- Hàm điểm là đạo hàm của hàm log hợp lý, với trung bình 0 tại giá trị thật (@def:mle-score, @prop:mle-score-mean-zero). Thông tin Fisher là phương sai của nó, bằng độ cong trung bình (@def:mle-fisher-information, @thm:mle-information-identity), và cộng lại qua các quan sát độc lập (@prop:mle-information-additive).
- Cận Cramér-Rao $\frac{g'(\theta)^2}{nI(\theta)}$ chặn phương sai của mọi ước lượng không chệch trong một mô hình chính quy (@thm:mle-cramer-rao). Một ước lượng đạt cận là hiệu quả, và điều này buộc mô hình là một họ mũ (@def:mle-efficient, @cor:mle-efficiency). Khi không có các điều kiện chính quy, cận có thể sai (@pit:mle-cr-regularity).
- Độ phân kỳ Kullback-Leibler không âm, và bằng 0 chỉ khi hai phân phối bằng nhau (@def:mle-kl, @thm:mle-gibbs). Hàm log hợp lý trung bình hội tụ tới một hàm có đỉnh tại giá trị thật, nên MLE vững: với một không gian tham số hữu hạn (@prop:mle-consistency-finite) và với một hàm log hợp lý lõm (@thm:mle-consistency).
- Trong một mô hình chính quy, $\sqrt n(\hat\theta_n - \theta_0)$ dần tới $\mathcal N(0, \frac{1}{I(\theta_0)})$ (@def:mle-asymptotic-normal, @thm:mle-asymptotic-normal). Giới hạn chuẩn có thể kém ở các đuôi (@pit:mle-asymptotic-tails).
- Phương pháp Newton và phương pháp điểm Fisher tính MLE khi không có công thức (@alg:mle-newton); trong một họ mũ chúng trùng nhau (@prop:mle-fisher-scoring). Một nghiệm của hàm điểm có thể là một cực đại địa phương nhưng không toàn cục (@ex:mle-cauchy, @pit:mle-local-maximum).
- Sai số chuẩn là $\frac{1}{\sqrt{I_n(\hat\theta)}}$ hoặc $\frac{1}{\sqrt{J_n(\hat\theta)}}$, với thông tin quan sát $J_n$ (@def:mle-observed-information). Hàm hợp lý profile xử lý các tham số phiền nhiễu và cho các khoảng đi theo độ xiên của hàm hợp lý (@def:mle-profile).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L_n(\theta)$ | hàm hợp lý của một mẫu cỡ $n$, mật độ đồng thời hoặc hàm khối xác suất đồng thời của dữ liệu xem như một hàm của tham số | @sec:mle-likelihood |
| $\ell_n(\theta)$ | hàm log hợp lý của một mẫu cỡ $n$, lôgarit của hàm hợp lý | @sec:mle-likelihood |
| $S_n(\theta)$ | hàm điểm của một mẫu cỡ $n$, đạo hàm của hàm log hợp lý theo tham số | @sec:mle-information |
| $I(\theta)$ | thông tin Fisher của một quan sát, phương sai của hàm điểm của nó | @sec:mle-information |
| $I_n(\theta)$ | thông tin Fisher của một mẫu cỡ $n$, bằng $n$ lần thông tin của một quan sát | @sec:mle-information |
| $D(f \,\|\, g)$ | độ phân kỳ Kullback-Leibler của một mật độ hoặc hàm khối xác suất $g$ so với $f$ | @sec:mle-consistency |
| $J_n(\theta)$ | thông tin quan sát của một mẫu cỡ $n$, đạo hàm cấp hai của hàm log hợp lý đổi dấu | @sec:mle-standard-errors |
| $\ell_p(\psi)$ | hàm log hợp lý profile của một tham số, giá trị log hợp lý lớn nhất theo các tham số còn lại | @sec:mle-standard-errors |
