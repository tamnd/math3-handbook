---
title: Tóm tắt
source: content/N6-measure/08-lp-spaces/summary.md
source_hash: "3bfa5ce2"
translator: agent
reviewed_by: ""
---

- Với $1 \le p < \infty$ độ lớn của $f$ là $\lVert f \rVert_p = (\int |f|^p \, d\mu)^{1/p}$, và $\lVert f \rVert_\infty$ là cận trên cốt yếu của $|f|$ (@def:lsp-norm, @def:lsp-ess-sup). Không gian $L^p(\mu)$ chứa các hàm với $\lVert f \rVert_p < \infty$, trong đó hai hàm được coi là bằng nhau khi chúng bằng nhau hầu khắp nơi (@def:lsp-space). Với độ đo đếm nó là $\ell^p$.
- Với các số mũ liên hợp $p$ và $q$ với $1 < p < \infty$, bất đẳng thức Young $ab \le \frac{a^p}{p} + \frac{b^q}{q}$ cho bất đẳng thức Hölder $\int |fg| \le \lVert f \rVert_p \lVert g \rVert_q$, và từ đó bất đẳng thức Minkowski $\lVert f + g \rVert_p \le \lVert f \rVert_p + \lVert g \rVert_p$ (@prop:lsp-young-ab, @thm:lsp-holder, @thm:lsp-minkowski). Bất đẳng thức Jensen đúng với một độ đo xác suất (@prop:lsp-jensen). Trên một không gian độ đo hữu hạn $L^r \subseteq L^p$ với $p < r$, và $\ell^p \subseteq \ell^r$ (@prop:lsp-inclusions).
- Mỗi $L^p$ đầy đủ, và một dãy hội tụ trong $L^p$ có một dãy con hội tụ hầu khắp nơi (@thm:lsp-riesz-fischer). Với $p < \infty$, các hàm đơn giản, các hàm bậc thang và các hàm liên tục có giá compact trù mật trong $L^p(\mathbb{R}^n)$, và phép tịnh tiến liên tục (@thm:lsp-dense, @prop:lsp-translation).
- Hội tụ trong $L^p$ cho hội tụ theo độ đo, và trên một không gian độ đo hữu hạn hội tụ hầu khắp nơi cũng vậy. Hội tụ theo độ đo cho một dãy con hội tụ hầu khắp nơi, và hội tụ hầu khắp nơi cùng với một hàm trội trong $L^p$ cho hội tụ trong $L^p$. Dãy máy đánh chữ, các gai, các bệ và các bướu chạy ra xa cho thấy không có mũi tên nào khác đúng trong trường hợp tổng quát (@def:lsp-in-measure, @prop:lsp-modes, @prop:lsp-riesz-subsequence).
- $\lVert f * g \rVert_p \le \lVert f \rVert_1 \lVert g \rVert_p$ (@prop:lsp-young-convolution). Một hàm làm trơn $\varphi_\varepsilon$ làm trơn $g$, và $g * \varphi_\varepsilon \to g$ trong $L^p$ với $p < \infty$ (@def:lsp-mollifier, @prop:lsp-mollify, @alg:lsp-mollify).
- $L^2$ là một không gian Hilbert. Mỗi điểm có đúng một điểm gần nhất trong một tập lồi đóng khác rỗng (@thm:lsp-projection), và mỗi phiếm hàm tuyến tính bị chặn trên $L^2$ là $f \mapsto \langle f, g \rangle$ (@prop:lsp-l2-functional).
- Một tập của $L^p(\mathbb{R}^n)$, $p < \infty$, hoàn toàn bị chặn đúng khi nó bị chặn, các tịnh tiến của nó gần nhau một cách đều và các đuôi của nó nhỏ một cách đều (@thm:lsp-kolmogorov-riesz).
- Với một xác suất, các chuẩn $\lVert X \rVert_p$ tăng theo $p$, hội tụ theo xác suất là hội tụ theo độ đo, và luật yếu số lớn là hội tụ trong $L^2$ (@sec:lsp-link-p1).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert f \rVert_p$ | chuẩn $L^p$ của $f$, với $1 \le p \le \infty$ | @sec:lsp-norms |
| $\operatorname*{ess\,sup} \lvert f \rvert$ | cận trên cốt yếu của $\lvert f \rvert$ | @sec:lsp-norms |
| $L^p(\mu)$ | không gian các hàm với $\lVert f \rVert_p < \infty$, sai khác đẳng thức hầu khắp nơi | @sec:lsp-norms |
| $\tau_h f$ | tịnh tiến $x \mapsto f(x + h)$ | @sec:lsp-dense |
| $\varphi_\varepsilon$ | hàm làm trơn $\varepsilon^{-n} \varphi(x / \varepsilon)$ | @sec:lsp-convolution |
| $\langle f, g \rangle$ | tích trong $\int f g \, d\mu$ của $L^2(\mu)$ | @sec:lsp-hilbert |
