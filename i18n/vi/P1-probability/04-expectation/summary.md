---
title: Tóm tắt
source: content/P1-probability/04-expectation/summary.md
source_hash: "b74175ae"
translator: agent
reviewed_by: ""
---

- Kỳ vọng của một biến ngẫu nhiên rời rạc là $\mathbb{E}[X] = \sum_x x \, p_X(x)$, khi chuỗi này hội tụ tuyệt đối (@def:expectation-discrete). Sự hội tụ tuyệt đối làm cho tổng không phụ thuộc vào thứ tự của các giá trị.
- Kỳ vọng của một biến ngẫu nhiên có mật độ là $\mathbb{E}[X] = \int x \, f_X(x) \, dx$, khi $\int |x| f_X(x) \, dx < \infty$ (@def:expectation-density). Phân phối Cauchy không có giá trị trung bình, và các trung bình lũy tiến của nó không ổn định.
- Với mọi biến ngẫu nhiên, kỳ vọng là giới hạn của các giá trị trung bình của các biến được làm tròn xuống trên các lưới ngày càng mịn. Một biến khả tích khi $\mathbb{E}[|X|] < \infty$ (@def:expectation-general). Định nghĩa này trùng với hai trường hợp kia (@thm:exp-general-agrees).
- Kỳ vọng tuyến tính và đơn điệu, không cần điều kiện độc lập nào (@thm:linearity-expectation). Tổng các hàm chỉ thị cho nhiều giá trị trung bình mà không tốn nhiều công sức. Giá trị trung bình của $g(X)$ là $\sum g(x) p_X(x)$ hoặc $\int g(x) f_X(x) \, dx$ (@thm:lotus).
- Phương sai $\operatorname{Var}(X) = \mathbb{E}[(X - \mu)^2] = \mathbb{E}[X^2] - \mu^2$ đo độ phân tán, và $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ (@prop:variance-formula). Độ lệch chuẩn là căn bậc hai của phương sai, và các mômen là các giá trị trung bình $\mathbb{E}[X^k]$.
- Markov: $\mathbb{P}(X \ge a) \le \mathbb{E}[X]/a$ với $X \ge 0$. Chebyshev: $\mathbb{P}(|X - \mu| \ge k\sigma) \le 1/k^2$ (@thm:markov-inequality, @thm:chebyshev-inequality).
- Jensen: $\varphi(\mathbb{E}[X]) \le \mathbb{E}[\varphi(X)]$ với $\varphi$ lồi (@thm:jensen). Chứng minh dùng một đường thẳng tựa tại giá trị trung bình.
- Công thức đuôi: $\mathbb{E}[N] = \sum_{n \ge 1} \mathbb{P}(N \ge n)$ với $N$ nhận giá trị trong $\{0, 1, 2, \ldots\}$, và $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$ với $X \ge 0$ (@prop:tail-formula). Trò chơi St Petersburg có giá trị trung bình vô hạn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{E}[X]$ | kỳ vọng của biến ngẫu nhiên $X$ | @sec:exp-discrete |
| $\operatorname{Var}(X)$ | phương sai của biến ngẫu nhiên $X$ | @sec:exp-variance |
| $\sigma$ | độ lệch chuẩn của một biến ngẫu nhiên, căn bậc hai của phương sai | @sec:exp-variance |
