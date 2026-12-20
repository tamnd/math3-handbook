---
title: Tóm tắt
source: content/P3-probability-theory/09-conditional-expectations/summary.md
source_hash: "a5e6f869"
translator: agent
reviewed_by: ""
---

- Trên một phân hoạch thành các biến cố có xác suất dương, $\mathbb{E}[X \mid \mathcal{G}]$ là giá trị trung bình của $X$ trên mỗi ô (@prop:cexp-partition, @alg:cexp-partition). Trong trường hợp tổng quát, nó là biến $\mathcal{G}$-đo được có tính chất định nghĩa @eq:cexp-defining, duy nhất hầu chắc chắn. Với ví dụ mở đầu, từ $k = 4$ trở đi, sai số giảm một nửa với mỗi mức thông tin nhị phân mới.
- Với $X \in L^2$, $\mathbb{E}[X \mid \mathcal{G}]$ là phép chiếu trực giao lên không gian con đóng $L^2(\mathcal{G})$ (@thm:cexp-l2-projection), và do đó là dự đoán tốt nhất theo bình phương trung bình (@prop:cexp-best-predictor). Phép cắt cụt và định lý hội tụ đơn điệu mở rộng nó lên $L^1$ (@thm:cexp-existence-l1).
- Các quy tắc: tính tuyến tính, tính đơn điệu, kỳ vọng, lấy ra phần đã biết và quy tắc tháp (@thm:cexp-properties). Tính độc lập cho hằng số $\mathbb{E}[X]$ (@prop:cexp-independent). Tiếp theo là bất đẳng thức Jensen có điều kiện (@thm:cexp-conditional-jensen), tính co trong $L^p$ (@prop:cexp-contraction) và các định lý hội tụ có điều kiện (@prop:cexp-convergence).
- $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$ (@def:cexp-conditional-probability) chỉ thỏa mãn các tiên đề hầu chắc chắn, với một tập có độ đo không cho mỗi dãy biến cố, và các tập có độ đo không này có thể phủ $\Omega$ (@ex:cexp-bad-versions).
- $\mathcal{A}$ và $\mathcal{B}$ độc lập có điều kiện theo $\mathcal{G}$ khi quy tắc nhân đúng cho các xác suất có điều kiện (@def:cexp-conditional-independence), hay khi $\mathcal{B}$ không thêm gì vào $\mathcal{G}$ để dự đoán $\mathcal{A}$ (@prop:cexp-ci-forms). Các lần tung một đồng xu có độ lệch ngẫu nhiên phân phối đều là độc lập có điều kiện theo độ lệch nhưng không độc lập, và quy tắc Laplace cho xác suất $\frac{S_n + 1}{n + 2}$ để lần tung tiếp theo ra mặt ngửa (@prop:cexp-random-bias).
- Một hạch xác suất (@def:cexp-kernel) cho một phiên bản của $\mathbb{P}(X \in B \mid Y)$ đồng thời với mọi $B$ là một phân phối có điều kiện chính quy (@def:cexp-regular). Nó tồn tại với $X$ thực (@thm:cexp-regular-exists), và nó phân rã các kỳ vọng (@thm:cexp-disintegration). Giá trị của nó tại một điểm đơn lẻ có xác suất bằng không không có ý nghĩa, và giới hạn của các điều kiện co lại phụ thuộc vào cách chúng co lại (@prop:cexp-borel-kolmogorov).
- Với một vectơ Gauss, $\mathbb{E}[X \mid Y]$ là hàm afin của $Y$ và phân phối có điều kiện là phân phối Gauss với phương sai không phụ thuộc vào $Y$ (@prop:cexp-gaussian). Bộ lọc Kalman cập nhật kỳ vọng và phương sai có điều kiện của một trạng thái ẩn với mỗi phép đo mới (@prop:cexp-kalman, @eq:cexp-kalman, @alg:cexp-kalman).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{E}[X \mid \mathcal{G}]$ | kỳ vọng có điều kiện của $X$ theo σ-đại số $\mathcal{G}$ | @sec:cexp-partition |
| $\mathbb{E}[X \mid Z]$ | kỳ vọng có điều kiện theo $\sigma(Z)$ | @sec:cexp-partition |
| $L^2(\mathcal{G})$ | các biến bình phương khả tích và $\mathcal{G}$-đo được | @sec:cexp-projection |
| $\mathbb{P}(A \mid \mathcal{G})$ | xác suất có điều kiện $\mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$ | @sec:cexp-probability |
| $\operatorname{Var}(X \mid \mathcal{G})$ | phương sai có điều kiện | @sec:cexp-properties |
| $\kappa(y, B)$ | một hạch xác suất, hoặc một phân phối có điều kiện chính quy của $X$ khi $Y = y$ | @sec:cexp-regular |
| $\mathbb{P}_Y$ | phân phối của $Y$ | @sec:cexp-regular |
| $m_k$, $p_k$ | kỳ vọng và phương sai có điều kiện của trạng thái trong bộ lọc Kalman | @sec:cexp-gaussian |
| $p_k^-$, $g_k$ | phương sai trước phép đo, và hệ số Kalman tại bước $k$ | @sec:cexp-gaussian |
| $q$ | phương sai của nhiễu trạng thái | @sec:cexp-gaussian |
| $r$ | phương sai của nhiễu đo | @sec:cexp-gaussian |
