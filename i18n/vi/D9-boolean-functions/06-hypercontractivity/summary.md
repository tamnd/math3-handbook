---
title: "Tóm tắt"
source: content/D9-boolean-functions/06-hypercontractivity/summary.md
source_hash: "b7bd3a51"
translator: agent
reviewed_by: ""
---

- Với một dạng tuyến tính, $\mathbb{E}[\ell^4] = 3 \, \mathbb{E}[\ell^2]^2 - 2 \sum_i a_i^4$ (@eq:hypc-linear). Bổ đề Bonami: mọi hàm thực $f$ có bậc không quá $k$ đều có $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ (@lem:hypc-bonami). Vậy mọi hàm $f \ne 0$ có bậc $k$ đều có $\lvert f \rvert > \frac{1}{2} \lVert f \rVert_2$ với xác suất ít nhất $\frac{9}{16} \cdot 9^{-k}$ (@cor:hypc-anticoncentration).
- Với $\rho = 1/\sqrt{3}$, toán tử nhiễu ánh xạ $L^2$ vào $L^4$ và $L^{4/3}$ vào $L^2$ mà không làm tăng chuẩn (@thm:hypc-two-four).
- Bất đẳng thức hai điểm: trên một bit, $\lVert a + \rho b x \rVert_q \le \lVert a + b x \rVert_p$ với $1 < p < q$ và $0 \le \rho \le \rho^* = \sqrt{(p - 1)/(q - 1)}$, và không có $\rho$ nào lớn hơn dùng được (@thm:hypc-two-point).
- Các cận dạng $\lVert T u \rVert_q \le \lVert u \rVert_p$ với $p \le q$ chuyển sang các tích tensor, theo bất đẳng thức Minkowski với số mũ $q/p \ge 1$ (@prop:hypc-tensor). Từ đó có bất đẳng thức siêu co $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ với mọi hàm thực $f$ trên $n$ bit và $1 < p \le q < \infty$, và dạng của nó với hai hàm (@thm:hypc-main).
- Một hàm thực $f$ có bậc không quá $k$ có $\lVert f \rVert_q \le (q - 1)^{k/2} \lVert f \rVert_2$ với $q \ge 2$, $\lVert f \rVert_2 \le (p - 1)^{-k/2} \lVert f \rVert_p$ với $1 < p \le 2$ và $\lVert f \rVert_2 \le e^k \lVert f \rVert_1$ (@prop:hypc-norms). Xác suất để $\lvert f \rvert \ge t \lVert f \rVert_2$ không vượt quá $\exp(-\frac{k}{2e} t^{2/k})$ với $t \ge (2e)^{k/2}$ (@prop:hypc-tail).
- Một tập có độ đo $\alpha$ có $\Pr[x \in A, \ y \in A] \le \alpha^{2/(1 + \rho)}$ với một cặp đầu vào tương quan với hệ số $\rho$ (@prop:hypc-small-set). Với $\alpha \le e^{-k/2}$, trọng lượng của nó ở các mức không quá $k$ không vượt quá $(\frac{2e}{k} \ln \frac{1}{\alpha})^k \alpha^2$ (@prop:hypc-level-k).
- Định lý Friedgut-Kalai-Naor: một hàm Boole $f$ với $W^1[f] \ge 1 - \varepsilon$ trùng với một hàm $\pm x_i$ nào đó, trừ trên một tập có xác suất không vượt quá $14 \varepsilon$ (@thm:hypc-fkn). Cùng với @prop:nstb-robust, một quy tắc cho ba ứng viên có kết quả hợp lý với xác suất $1 - \varepsilon$ thì $63 \varepsilon$-gần một hàm $\pm x_i$ nào đó (@cor:hypc-robust-arrow).
- Với các biến độc lập có trung bình $0$, phương sai $1$ và xác suất nhỏ nhất của một giá trị là $\lambda$, bổ đề Bonami đúng với $9/\lambda$ thay cho $9$. Nó đúng với chính số $9$ nếu $\mathbb{E}[X_i^3] = 0$ và $\mathbb{E}[X_i^4] \le 9$ (@prop:hypc-biased). Nhiễu $\rho = \lambda^{1/4}/2$ ánh xạ $L^2$ vào $L^4$ và $L^{4/3}$ vào $L^2$ mà không làm tăng chuẩn (@prop:hypc-biased-noise).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert f \rVert_p$ | chuẩn bậc $p$, $(\mathbb{E} \lvert f(x) \rvert^p)^{1/p}$, theo độ đo đều trên hình lập phương | @sec:hypc-opening |
| $\rho^*$ | hệ số tương quan lớn nhất $\sqrt{(p - 1)/(q - 1)}$ mà với nó $T_\rho$ ánh xạ $L^p$ vào $L^q$ trên hình lập phương | @sec:hypc-two-point |
| $p'$ | số mũ liên hợp $p/(p - 1)$ | @sec:hypc-two-point |
| $W^{\le k}[f]$ | trọng lượng Fourier của $f$ ở các mức từ $0$ đến $k$ | @sec:hypc-consequences |
| $\lambda$ | xác suất nhỏ nhất của một giá trị của một biến ngẫu nhiên | @sec:hypc-biased |
| $X^S$ | tích $\prod_{i \in S} X_i$ của các biến độc lập | @sec:hypc-biased |
