---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/01-maximal-function/summary.md
source_hash: "221fd701"
translator: agent
reviewed_by: ""
---

- Các hình lập phương nhị phân lớn nhất có trung bình lớn hơn $\alpha$ thì rời nhau. Điều này cho cận yếu với hằng số $1$ và cận $L^p$ với hằng số $p'$, với mỗi độ đo Radon (@thm:hmx-dyadic).
- Hàm phân phối cho tích phân của mỗi lũy thừa của $|f|$ (@eq:hmx-power). Không gian $L^p$ yếu được định nghĩa bởi $d_f(\alpha) \le C \alpha^{-p}$ (@def:hmx-weak-lp), và trên các tập có độ đo hữu hạn nó nằm trong $L^q$ với $q < p$ (@prop:hmx-kolmogorov).
- Tập mà trên đó các trung bình trên các hình lập phương có tâm lớn hơn $4^n \alpha$ nằm trong các hình lập phương dừng phóng to gấp đôi (@prop:hmx-compare). Với $2^n$ lưới dịch chuyển ta có một cận tại mỗi điểm (@lem:hmx-shifted-grids).
- Trên đường thẳng, cận yếu cho các trung bình một phía là một đẳng thức (@lem:hmx-rising-sun). Vậy hằng số $2$ là đủ với mọi khoảng.
- Theo định lý Besicovitch (@thm:hmx-besicovitch), hàm cực đại có tâm của mỗi độ đo Radon có các cận thông thường (@thm:hmx-radon). Ta cũng có thể lấy đạo hàm của một độ đo Radon theo một độ đo Radon khác (@cor:hmx-differentiation).
- Với $f = 0$ ngoài một hình cầu $B$, $Mf$ khả tích trên $B$ khi và chỉ khi $|f| \log^+ |f|$ khả tích (@thm:hmx-llogl).
- Với $w$ ở vế trái và $Mw$ ở vế phải, $M$ bị chặn với mỗi hàm trọng $w$ (@thm:hmx-weighted).
- Các trung bình trên các hình chữ nhật song song với các trục bị chặn trên $L^p$ với $p > 1$ (@thm:hmx-strong), nhưng không có cận yếu tại $p = 1$. Với các hình chữ nhật theo mọi hướng trong mặt phẳng, không có cận nào với $p \le 2$ (@prop:hmx-all-directions).
- Một tích chập với $k_t$ không quá $\lVert \psi \rVert_1 Mf$ với một hàm trội xuyên tâm $\psi$ của $k$ (@thm:hmx-majorant). Mở rộng Poisson của $f \in L^p$ có giới hạn không tiếp tuyến $f(x)$ tại mỗi điểm Lebesgue (@thm:hmx-fatou).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Mf$ | hàm cực đại Hardy-Littlewood của $f$ | @sec:hmx-opening |
| $\widetilde{M}f$ | hàm cực đại không tâm của $f$ | @sec:hmx-opening |
| $\mathcal{D}$ | tập mọi hình lập phương nhị phân | @sec:hmx-dyadic |
| $M_d f$, $M_d^\mu f$ | hàm cực đại nhị phân, đối với độ đo Lebesgue và đối với một độ đo $\mu$ | @sec:hmx-dyadic |
| $d_f$ | hàm phân phối của $f$ | @sec:hmx-weak-spaces |
| $L^{p,\infty}$ | không gian $L^p$ yếu | @sec:hmx-weak-spaces |
| $M_c f$ | hàm cực đại trên các hình lập phương có tâm | @sec:hmx-comparison |
| $M_+ f$, $M_- f$ | các hàm cực đại một phía trên đường thẳng | @sec:hmx-comparison |
| $M_\mu f$ | hàm cực đại có tâm đối với một độ đo $\mu$ | @sec:hmx-besicovitch |
| $M_s f$ | hàm cực đại mạnh | @sec:hmx-strong |
| $P_t$ | nhân Poisson của nửa không gian | @sec:hmx-kernels |
