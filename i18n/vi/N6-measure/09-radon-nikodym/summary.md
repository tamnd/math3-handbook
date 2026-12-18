---
title: Tóm tắt
source: content/N6-measure/09-radon-nikodym/summary.md
source_hash: "596ff1a5"
translator: agent
reviewed_by: ""
---

- Một độ đo có dấu là một hàm tập cộng tính đếm được với giá trị thực, chẳng hạn $\mu_1 - \mu_2$ hoặc $f \cdot \mu$ với một hàm khả tích $f$ (@def:radn-signed). Một tập là tập dương khi mọi tập con đo được của nó có $\nu \ge 0$ (@def:radn-positive-set).
- Mỗi độ đo có dấu hữu hạn tách không gian thành một tập dương $P$ và một tập âm $N$, duy nhất sai khác các tập không (@thm:radn-hahn, @alg:radn-hahn).
- Mỗi độ đo có dấu hữu hạn viết được thành $\nu = \nu^+ - \nu^-$ với $\nu^+ \perp \nu^-$, theo đúng một cách, và $|\nu| = \nu^+ + \nu^-$ (@thm:radn-jordan, @def:radn-total-variation). Với $\nu = f \cdot \mu$ các phần là $f^+ \cdot \mu$ và $f^- \cdot \mu$ (@prop:radn-density-parts). Trên $\mathbb{R}$ nó là phân tích Jordan của một hàm có biến phân bị chặn (@prop:radn-distribution-jordan).
- $\nu \ll \mu$ khi các tập không đối với $\mu$ là tập không đối với $\nu$ (@def:radn-absolutely-continuous). Với $\nu$ hữu hạn, điều này tương đương với một điều kiện ε-δ (@thm:radn-epsilon-delta).
- Nếu $\mu$ và $\nu$ là σ-hữu hạn và $\nu \ll \mu$, thì $\nu = g \cdot \mu$, với $g = \frac{d\nu}{d\mu}$ duy nhất hầu khắp nơi (@thm:radn-radon-nikodym, @def:radn-derivative). Chứng minh của von Neumann dùng biểu diễn Riesz trên $L^2(\mu + \nu)$. Các đạo hàm tuân theo quy tắc dây chuyền (@prop:radn-chain-rule).
- Nếu $\mu$ và $\nu$ là σ-hữu hạn, thì $\nu = \nu_a + \nu_s$ theo đúng một cách, với $\nu_a \ll \mu$ và $\nu_s \perp \mu$ (@thm:radn-lebesgue-decomposition). Trên $\mathbb{R}$ một độ đo hữu hạn trên các tập bị chặn là $\nu_{ac} + \nu_{sc} + \nu_d$, tổng của một phần liên tục tuyệt đối, một phần kỳ dị liên tục và một phần nguyên tử (@prop:radn-line-decomposition).
- Nếu $\mu$ là σ-hữu hạn trên $\mathcal{G}$, thì $\mathbb{E}[f \mid \mathcal{G}]$ là hàm $\mathcal{G}$-đo được có cùng các tích phân như $f$ trên các tập của $\mathcal{G}$ (@def:radn-conditional). Nó tồn tại dưới dạng một đạo hàm Radon-Nikodym, và nó tuân theo quy tắc tháp (@thm:radn-conditional-exists, @prop:radn-tower).
- Một mật độ của một biến ngẫu nhiên là đạo hàm $\frac{d\mu_X}{dm}$, và $\mathbb{E}[Y \mid X]$ đến từ đạo hàm của $B \mapsto \mathbb{E}[Y \mathbf{1}_{\{X \in B\}}]$ đối với $\mu_X$ (@sec:radn-link-p1).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f \cdot \mu$ | độ đo có dấu $A \mapsto \int_A f \, d\mu$ | @sec:radn-signed |
| $\nu^+$ | phần dương của một độ đo có dấu $\nu$ | @sec:radn-jordan |
| $\nu^-$ | phần âm của một độ đo có dấu $\nu$ | @sec:radn-jordan |
| $\lvert \nu \rvert$ | độ đo biến phân toàn phần $\nu^+ + \nu^-$ của một độ đo có dấu | @sec:radn-jordan |
| $\mu \perp \nu$ | hai độ đo kỳ dị lẫn nhau | @sec:radn-jordan |
| $\nu \ll \mu$ | độ đo $\nu$ liên tục tuyệt đối đối với $\mu$ | @sec:radn-absolute |
| $\frac{d\nu}{d\mu}$ | đạo hàm Radon-Nikodym của $\nu$ đối với $\mu$ | @sec:radn-theorem |
| $\nu_a$ | phần liên tục tuyệt đối của $\nu$ trong phân tích Lebesgue của nó | @sec:radn-lebesgue-decomposition |
| $\nu_s$ | phần kỳ dị của $\nu$ trong phân tích Lebesgue của nó | @sec:radn-lebesgue-decomposition |
| $\nu_{ac}$ | phần liên tục tuyệt đối của một độ đo trên $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\nu_{sc}$ | phần kỳ dị liên tục của một độ đo trên $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\nu_d$ | phần nguyên tử của một độ đo trên $\mathbb{R}$ | @sec:radn-lebesgue-decomposition |
| $\mathbb{E}[f \mid \mathcal{G}]$ | kỳ vọng có điều kiện của $f$ theo một σ-đại số | @sec:radn-conditional |
