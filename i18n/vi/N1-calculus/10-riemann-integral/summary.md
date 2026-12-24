---
title: Tóm tắt
source: content/N1-calculus/10-riemann-integral/summary.md
source_hash: "cf048b04"
translator: agent
reviewed_by: ""
---

- Một phân hoạch $P$ của $[a, b]$ chia khoảng này thành các đoạn con. Trên mỗi đoạn con, cận dưới đúng $m_k$ và cận trên đúng $M_k$ của một hàm bị chặn $f$ cho tổng dưới $L(f, P) = \sum m_k \Delta x_k$ và tổng trên $U(f, P) = \sum M_k \Delta x_k$ (@def:lower-sum, @def:upper-sum).
- Một phân hoạch mịn hơn làm tăng tổng dưới và làm giảm tổng trên (@lem:ri-refinement), nên mỗi tổng dưới không vượt quá mỗi tổng trên, kể cả với hai phân hoạch khác nhau (@lem:ri-lower-upper).
- Tích phân dưới $L(f)$ là cận trên đúng của các tổng dưới, và tích phân trên $U(f)$ là cận dưới đúng của các tổng trên. Hàm khả tích Riemann khi hai số này bằng nhau, và giá trị chung là tích phân $\int_a^b f$ (@def:riemann-integrable, @def:riemann-integral).
- Tiêu chuẩn Riemann: $f$ khả tích khi và chỉ khi với mỗi $\varepsilon > 0$ có một phân hoạch với $U(f, P) - L(f, P) < \varepsilon$ (@thm:riemann-criterion). Với các đoạn con bằng nhau, $\int_0^1 x^2 \, dx = \tfrac13$ suy ra từ độ chênh $\tfrac1n$.
- Hàm đơn điệu (@thm:monotone-integrable) và hàm liên tục (@thm:continuous-integrable) thì khả tích. Chứng minh thứ nhất dùng một tổng rút gọn, và chứng minh thứ hai dùng tính liên tục đều.
- Tích phân có tính tuyến tính, cộng tính theo khoảng, và bảo toàn thứ tự, và $|f|$ khả tích với $|\int f| \le \int |f|$ (@thm:integral-properties). Với quy ước về hướng, $\int_a^b = \int_a^c + \int_c^b$ với mọi thứ tự của $a$, $b$ và $c$.
- Một hàm liên tục đạt giá trị trung bình $\frac{1}{b - a} \int_a^b f$ của nó tại một điểm nào đó (@prop:mean-value-integral). Một hàm liên tục $f \ge 0$ có một giá trị dương thì có tích phân dương.
- Các tổng Riemann $S(f, P, t) = \sum f(t_k) \Delta x_k$ với điểm đánh dấu tùy ý dần tới tích phân khi đường kính dần tới 0 (@thm:riemann-sums-converge). Vì vậy, các giới hạn của tổng như $\sum_{k=1}^{n} k^2/n^3$ là những tích phân.
- Hàm Dirichlet bị chặn và không khả tích (@prop:ri-dirichlet). Một hàm bị chặn khả tích đúng khi tập các điểm gián đoạn của nó có độ đo không (@rem:ri-lebesgue).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L(f, P)$ | tổng dưới $L(f, P)$ của một hàm bị chặn $f$ ứng với một phân hoạch $P$; khi chỉ có $f$, là tích phân dưới $L(f)$, cận trên đúng của các tổng dưới | @sec:ri-darboux |
| $U(f, P)$ | tổng trên $U(f, P)$ của một hàm bị chặn $f$ ứng với một phân hoạch $P$; khi chỉ có $f$, là tích phân trên $U(f)$, cận dưới đúng của các tổng trên | @sec:ri-darboux |
| $\int_{a}^{b} f$ | tích phân Riemann của $f$ từ $a$ đến $b$, còn viết là $\int_a^b f(x) \, dx$ | @sec:ri-definition |
| $S(f, P, t)$ | tổng Riemann của $f$ ứng với một phân hoạch $P$ với các điểm đánh dấu $t$ | @sec:ri-riemann-sums |
| $\operatorname{mesh}(P)$ | đường kính của một phân hoạch, độ rộng lớn nhất của các đoạn con của nó | @sec:ri-riemann-sums |
