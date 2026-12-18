---
title: Tóm tắt
source: content/N6-measure/06-convergence-theorems/summary.md
source_hash: "c9f972ab"
translator: agent
reviewed_by: ""
---

- Khối lượng có thể thoát đi trong giới hạn theo ba cách: một cái bướu trượt ra xa, một cái gai ngày càng cao và hẹp, một cái bệ trải rộng ra (@sec:mct-escape). Hàm bao nhỏ nhất $\sup_n |f_n|$ của mỗi dãy như vậy có tích phân $\infty$.
- Nếu $0 \le f_1 \le f_2 \le \cdots$ dần tới $f$, thì $\int f_n \to \int f$ (@thm:mct-monotone). Vậy một chuỗi các hàm $g_k \ge 0$ có thể được tích phân từng số hạng (@prop:mct-series), và $\nu(A) = \int_A g \, d\mu$ là một độ đo với $\int f \, d\nu = \int f g \, d\mu$ (@prop:mct-density-measure).
- Với $f_n \ge 0$, $\int \liminf_n f_n \le \liminf_n \int f_n$: khối lượng có thể bị mất trong giới hạn nhưng không bao giờ được tạo ra (@thm:mct-fatou).
- Nếu $f_n \to f$ hầu khắp nơi và $|f_n| \le g$ với $g$ khả tích, thì $\int |f_n - f| \to 0$ và $\int f_n \to \int f$ (@thm:mct-dominated). Trên một không gian độ đo hữu hạn, một chặn bằng hằng số là đủ (@cor:mct-bounded).
- Với một hàm bao khả tích, một tích phân phụ thuộc tham số là liên tục (@thm:mct-parameter-continuity), và một hàm bao cho đạo hàm cho phép ta lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative). Vậy $\int_0^\infty e^{-tx} \frac{\sin x}{x} \, dx = \frac{\pi}{2} - \arctan t$ với $t > 0$ (@prop:mct-sinc-laplace), và hàm gamma khả vi.
- Một họ là khả tích đều nếu $\sup_f \int_{\{|f| > M\}} |f| \to 0$ (@def:mct-uniformly-integrable). Trên một không gian độ đo hữu hạn, tính khả tích đều và hội tụ hầu khắp nơi cho $\int |f_n - f| \to 0$ mà không cần hàm bao (@thm:mct-vitali).
- Một chuỗi với $\sum_k \int |g_k| < \infty$ có thể được tích phân từng số hạng (@cor:mct-series-signed). Điều này cho $\int_0^1 x^{-x} \, dx = \sum_n n^{-n}$ (@prop:mct-sophomore, @alg:mct-sophomore) và bổ đề thứ nhất của Borel và Cantelli (@prop:mct-borel-cantelli).
- Với kỳ vọng, ba định lý chứng minh công thức đuôi, đẳng thức Wald với luật bất kỳ của các số hạng và quy tắc tháp cho một điều kiện rời rạc (@sec:mct-link-p1).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g \cdot \mu$ | độ đo có mật độ $g$ đối với $\mu$ | @sec:mct-monotone |
| $\tau(M)$ | hàm đuôi $\sup_{f \in \mathcal{F}} \int_{\{\lvert f \rvert > M\}} \lvert f \rvert \, d\mu$ của một họ | @sec:mct-uniform-integrability |
| $\varphi_M$ | phép cắt một số ở các mức $\pm M$ | @sec:mct-uniform-integrability |
