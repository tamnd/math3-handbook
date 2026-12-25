---
title: Tóm tắt
source: content/P4-stochastic-processes/05-poisson-processes/summary.md
source_hash: "96edd85f"
translator: agent
reviewed_by: ""
---

- Một quá trình điểm trên một không gian Ba Lan là một độ đo đếm ngẫu nhiên (@def:ppp-point-process). Các phân phối đồng thời của các số đếm của nó, hoặc phiếm hàm Laplace của nó, xác định phân phối của nó (@prop:ppp-law).
- Mỗi độ đo σ-hữu hạn $\Lambda$ là cường độ của một quá trình điểm Poisson với phân phối duy nhất (@thm:ppp-existence). Khi biết số điểm trong $B$, các điểm đó độc lập với phân phối $\Lambda(\cdot \cap B)/\Lambda(B)$ (@prop:ppp-conditional).
- Phép thu hẹp, phép chồng chất, phép ánh xạ, phép tỉa và phép đánh dấu bảo toàn tính chất Poisson và làm thay đổi cường độ (@prop:ppp-restriction, @thm:ppp-mapping, @prop:ppp-thinning, @thm:ppp-marking).
- Một tổng của $f$ lấy trên các điểm có trung bình $\int f \, d\Lambda$ và phương sai $\int f^2 \, d\Lambda$ (@thm:ppp-campbell).
- Một cường độ $\lambda(t)$ là một phép đổi thời gian (@prop:ppp-time-change). Hàm hợp lý @eq:ppp-likelihood khớp nó với dữ liệu.
- Các quá trình Poisson phức hợp là các quá trình Lévy (@prop:ppp-compound, @def:ppp-levy). Với các khoản bồi thường mũ, một martingale cho xác suất phá sản @eq:ppp-ruin.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$, $N(A)$ | một quá trình điểm, một độ đo đếm ngẫu nhiên; số đếm của một quá trình điểm trong $A$ | @sec:ppp-point-processes |
| $\kappa$ | số điểm của một quá trình điểm | @sec:ppp-point-processes |
| $\Lambda$ | độ đo cường độ | @sec:ppp-point-processes |
| $L_N(f)$ | phiếm hàm Laplace | @sec:ppp-point-processes |
| $K$, $M$ | hạch và không gian của các dấu | @sec:ppp-campbell |
| $\hat N$, $\hat\Lambda$ | quá trình có đánh dấu và cường độ của nó | @sec:ppp-campbell |
| $h$, $I(t)$ | xung của một electron; dòng điện của nhiễu bắn tại thời điểm $t$ | @sec:ppp-campbell |
| $\lambda(t)$, $m(t)$ | hàm cường độ của một quá trình Poisson không thuần nhất; tích phân của một hàm cường độ từ $0$ đến $t$ | @sec:ppp-nonhomogeneous |
| $\nu$ | độ đo Lévy của một quá trình Lévy, và một phân phối của các dấu | @sec:ppp-campbell, @sec:ppp-levy |
| $\rho$ | phân phối bước nhảy | @sec:ppp-levy |
| $\psi(u)$ | số mũ của một quá trình Lévy | @sec:ppp-levy |
| $U_t$, $R$ | thặng dư của một công ty bảo hiểm tại thời điểm $t$; hệ số điều chỉnh của xác suất phá sản | @sec:ppp-levy |
