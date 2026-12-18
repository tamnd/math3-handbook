---
title: Tóm tắt
source: content/N6-measure/05-lebesgue-integral/summary.md
source_hash: "21eb11ac"
translator: agent
reviewed_by: ""
---

- Tích phân của một hàm đơn giản $\varphi = \sum a_i \mathbf{1}_{A_i} \ge 0$ là $\sum a_i \mu(A_i)$, với $0 \cdot \infty = 0$ (@def:lint-simple-integral). Nó không phụ thuộc vào dạng, và nó tuyến tính và đơn điệu (@prop:lint-well-defined, @alg:lint-simple).
- Tích phân của một hàm đo được $f \ge 0$ là cận trên đúng của $\int \varphi \, d\mu$ theo các hàm đơn giản $0 \le \varphi \le f$ (@def:lint-nonnegative). Các hàm đơn giản tăng tới $f$ có tích phân tăng tới $\int f \, d\mu$ (@thm:lint-simple-increasing), và do đó tích phân có tính cộng tính (@thm:lint-additive).
- Với $\mu = \sum w_k \delta_{x_k}$ tích phân là tổng $\sum w_k f(x_k)$, nên chuỗi là tích phân theo độ đo đếm (@prop:lint-counting).
- Một hàm đo được $f$ khả tích khi $\int |f| \, d\mu < \infty$ (@def:lint-integrable), và khi đó $\int f = \int f^+ - \int f^-$ (@def:lint-integral). Tích phân tuyến tính và đơn điệu (@thm:lint-linear). Bất đẳng thức Markov chặn $\mu\{|f| \ge t\}$ (@prop:lint-markov), các hàm khả tích hữu hạn hầu khắp nơi (@prop:lint-finite-ae), và một thay đổi trên một tập không không làm đổi tích phân (@prop:lint-zero-ae).
- Các hàm khả tích Riemann khả tích Lebesgue với cùng tích phân (@thm:lint-riemann), và tích phân của N3 cũng vậy. Một tích phân suy rộng là một tích phân Lebesgue đúng khi nó hội tụ tuyệt đối (@thm:lint-improper), nên $\sin x / x$ không khả tích trên $(0, \infty)$ (@prop:lint-sinc). Các tổng Lebesgue chia miền giá trị (@alg:lint-level-sum).
- Tích phân trên một tập là $\int_A f = \int f \mathbf{1}_A$ (@def:lint-set-integral). Tích phân di chuyển dọc theo ánh xạ theo $\int g \, d(T_*\mu) = \int g \circ T \, d\mu$, và độ đo Lebesgue cho các quy tắc với phép tịnh tiến và phép vị tự (@prop:lint-translation). Một hàm khả tích có tích phân nhỏ trên mỗi tập có độ đo nhỏ (@thm:lint-absolute-continuity).
- Kỳ vọng của P1 là tích phân $\int X \, d\mathbb{P}$, và bước mà P1 để lại cho tập sách này là @thm:lint-simple-increasing (@sec:lint-link-p1).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\int f \, d\mu$ | tích phân của $f$ theo $\mu$ | @sec:lint-nonnegative |
| $\int_A f \, d\mu$ | tích phân của $f$ trên một tập đo được $A$ | @sec:lint-functional |
| $f^{+}$ | phần dương $\max(f, 0)$ | @sec:lint-integrable |
| $f^{-}$ | phần âm $\max(-f, 0)$ | @sec:lint-integrable |
