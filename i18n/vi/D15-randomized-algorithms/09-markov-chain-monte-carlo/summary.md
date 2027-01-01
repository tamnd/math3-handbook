---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/summary.md
source_hash: "8b29e2a2"
translator: agent
reviewed_by: ""
---

- Xích Metropolis đề xuất một nước đi bằng một ma trận đối xứng và chấp nhận nó với xác suất $\min(1, \pi(y)/\pi(x))$. Nó khả nghịch đối với $\pi$ (@def:mcmc-metropolis).
- Động lực học Glauber chọn một vị trí theo phân phối đều và rút giá trị của nó từ phân phối đích khi biết các vị trí khác. Nó khả nghịch đối với phân phối đích (@def:mcmc-glauber, @prop:mcmc-glauber-reversible). Với các cách tô màu đúng bằng $q \ge \Delta + 2$ màu, nó tối giản (@prop:mcmc-colouring-irreducible).
- Ghép cặp theo đường: nếu một bước từ mỗi cặp trạng thái láng giềng làm khoảng cách đường đi trung bình giảm theo thừa số $1 - \alpha$, thì $d(t) \le D(1 - \alpha)^t$ và $t_{\mathrm{mix}}(\varepsilon) \le \lceil \ln(D/\varepsilon)/\alpha \rceil$ (@thm:mcmc-path-coupling).
- Động lực học Glauber cho các cách tô màu đúng bằng $q$ màu với $q > 2\Delta$ có $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{q - \Delta}{q - 2\Delta} \, n \ln(n/\varepsilon) \rceil$ (@thm:mcmc-colourings).
- Động lực học Glauber cho mô hình hạt cứng với $\lambda < 1/(\Delta - 1)$ có $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{(1 + \lambda) n}{1 - (\Delta - 1)\lambda} \ln(n/\varepsilon) \rceil$ (@prop:mcmc-hardcore-fast).
- Trên $K_{n, n}$, các tập độc lập ở một phía tạo thành một chỗ thắt cổ chai, và với mỗi $\lambda > 0$ cố định, thời gian trộn tăng ít nhất như $(1 + \lambda)^n$ (@prop:mcmc-bipartite-bottleneck).
- Ghép cặp từ quá khứ chạy một ánh xạ ngẫu nhiên từ những thời điểm ngày càng xa trong quá khứ. Đây là một thuật toán Las Vegas, và khi nó dừng, đầu ra của nó có phân phối đúng bằng $\pi$ (@alg:mcmc-cftp, @thm:mcmc-cftp).
- Với một ánh xạ ngẫu nhiên đơn điệu, chỉ cần theo dõi trạng thái trên cùng và trạng thái dưới cùng (@def:mcmc-monotone-coupling, @prop:mcmc-monotone). Bể nhiệt cho mô hình Ising là đơn điệu (@prop:mcmc-ising-monotone).
- Tính đến ngày 2026-12-31, với mô hình hạt cứng trên các đồ thị có bậc lớn nhất $\Delta \ge 3$, ngưỡng tính duy nhất $\lambda_c(\Delta)$ phân tách vùng lấy mẫu nhanh khỏi vùng khó (@sec:mcmc-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_v(x)$ | tập các màu mà không láng giềng nào của $v$ có trong cách tô màu $x$ | @sec:mcmc-rules |
| $Z(\lambda)$ | hàm phân hoạch của mô hình hạt cứng, tổng của $\lambda^{\lvert J \rvert}$ trên các tập độc lập $J$ | @sec:mcmc-rules |
| $\rho(x, y)$ | mêtric đường đi của một đồ thị $H$, độ dài của một đường đi ngắn nhất từ $x$ tới $y$ trong $H$ | @sec:mcmc-path-coupling |
| $F^{0}_{-T}$ | hợp $f_{-1} \circ f_{-2} \circ \cdots \circ f_{-T}$ của các ánh xạ ngẫu nhiên của các thời điểm $-1, \dots, -T$ | @sec:mcmc-cftp |
| $\sigma \preceq \tau$ | thứ tự của các trạng thái của một xích đơn điệu; với các spin, $\sigma_v \le \tau_v$ tại mỗi vị trí $v$ | @sec:mcmc-cftp |
| $\hat{0}$ | trạng thái nhỏ nhất của một xích đơn điệu; $\hat{1}$ là trạng thái lớn nhất | @sec:mcmc-cftp |
| $\lambda_c(\Delta)$ | ngưỡng tính duy nhất $(\Delta - 1)^{\Delta - 1}/(\Delta - 2)^{\Delta}$ của mô hình hạt cứng với bậc lớn nhất $\Delta$ | @sec:mcmc-known |
