---
title: "Liên kết: hạch trong C5"
source: content/P4-stochastic-processes/09-gaussian-processes/08-gpr-link-c5.md
source_hash: "a913bcd3"
translator: agent
reviewed_by: ""
---

Mục này đọc các công thức của chương bằng ngôn ngữ của C5. Không phần nào về sau phụ thuộc vào nó.

## Hồi quy ridge hạch {#sec:gpr-ridge-link link=C5}

Chương 11 của C5 bắt đầu từ một [[positive-definite-kernel|hạch xác định dương]] trên một tập $\mathcal{X}$, tức là một hàm đối xứng có các dạng toàn phương không âm (@def:krn-kernel). Đây là @def:gpr-covariance-function với $\mathcal{X} = T$. Vậy theo @thm:gpr-existence, các hạch xác định dương chính là các hàm hiệp phương sai của các quá trình Gauss. C5 chứng minh các quy tắc cho tổng, tích và giới hạn bằng ma trận (@prop:krn-closure). @prop:gpr-closure chứng minh chúng bằng biến ngẫu nhiên. C5 gọi là xác định cả những dạng có thể bằng $0$, mà ở đây ta gọi là nửa xác định.

[[kernel-ridge-regression|Hồi quy ridge hạch]] tìm một hàm $f$ trong một không gian hàm gắn với $K$. Phương pháp này cực tiểu hóa $\sum_i (y_i - f(t_i))^2 + \lambda \|f\|^2$ với $\lambda > 0$. Theo @prop:krn-ridge, nghiệm là
$$ f(s) = \sum_{i=1}^{n} \alpha_i K(s, t_i) , \qquad (K_n + \lambda I) \alpha = y , \qquad K_n = (K(t_i, t_j))_{i, j} . $$
Với $m = 0$ và $\sigma^2 = \lambda$, đây chính là $\hat m_y(s)$ trong @eq:gpr-posterior.

| | C5 | chương này |
| --- | --- | --- |
| $K$ | đo mức giống nhau của hai đầu vào | là một hiệp phương sai |
| $\lambda$ | cái giá của một chuẩn lớn | phương sai của nhiễu |
| câu trả lời | một hàm | một phân phối trên các hàm, với kỳ vọng $\hat m_y$ |

Quá trình bổ sung phương sai $\hat K$ và hàm hợp lý, và nó trả giá bằng một giả thiết mạnh hơn. Nếu mô hình sai, $\hat m_y$ vẫn là nghiệm ridge, nhưng dải không còn ý nghĩa gì.
