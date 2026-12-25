---
title: "Tóm tắt"
source: content/P8-high-dimensional-probability/09-vc-dimension/summary.md
source_hash: "daa24d2a"
translator: agent
reviewed_by: ""
---

- Các dấu thay cho phân phối: kỳ vọng của $\sup_f (P_N f - Pf)$ không vượt quá hai lần độ phức tạp Rademacher (@thm:vcu-symmetrization), và sai số lớn nhất gần kỳ vọng của nó (@prop:vcu-tail).
- Các nửa đường thẳng có số chiều VC là $1$, các hình chữ nhật có số chiều $4$, các nửa không gian của $\mathbb{R}^n$ có số chiều $n + 1$ (@prop:vcu-half-spaces), và các tập lồi compact của mặt phẳng có số chiều $\infty$.
- Một lớp có số chiều $d$ cắt ra nhiều nhất $\sum_{k \le d} \binom Nk$ tập từ $N$ điểm (@thm:vcu-sauer), vì số tập mà lớp tách hoàn toàn ít nhất bằng số phần tử của lớp (@lem:vcu-pajor).
- Kỳ vọng của sai số lớn nhất không vượt quá $2 \sqrt{2 \log(2\Pi(N))/N}$ với mọi phân phối (@thm:vcu-uniform). Có một tốc độ chung cho mọi phân phối khi và chỉ khi số chiều hữu hạn (@thm:vcu-characterization).
- Một lớp có số chiều hữu hạn có các số phủ chỉ tăng như một lũy thừa của $1/\varepsilon$, với một cận chung cho mọi phân phối (@thm:vcu-covering).
- Một hàm Lipschitz làm tăng một trung bình Rademacher nhiều nhất một nhân tử bằng hằng số Lipschitz của hàm đó (@thm:vcu-contraction). Với các hàm tuyến tính, cận $BR/\sqrt N$ không chứa số chiều (@prop:vcu-linear-functions).
- Phần tử tốt nhất trên mẫu gần như tốt nhất đối với phân phối (@prop:vcu-learning), và một tập gồm ít điểm cắt mọi tập lớn (@prop:vcu-net).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P_N$ | độ đo thực nghiệm của mẫu $X_1, \ldots, X_N$ | @sec:vcu-opening |
| $Pf$ | tích phân của $f$ theo phân phối $P$ | @sec:vcu-opening |
| $\varepsilon_i$ | các dấu ngẫu nhiên độc lập với nhau và độc lập với mẫu | @sec:vcu-symmetrization |
| $r(T)$ | trung bình Rademacher của tập $T \subset \mathbb{R}^N$, có nhân tử $\frac1N$ | @sec:vcu-symmetrization |
| $R_N(\mathcal{F})$ | độ phức tạp Rademacher của $\mathcal{F}$, kỳ vọng của $r(\mathcal{F}(X))$ | @sec:vcu-symmetrization |
| $\Pi(N)$ | hàm tăng trưởng, số lớn nhất các dạng khác nhau của lớp trên $N$ điểm | @sec:vcu-dimension |
| $c(N)$ | số tập con mà các nửa mặt phẳng cắt ra từ $N$ điểm ở vị trí tổng quát | @sec:vcu-sauer |
| $d_P(A, A')$ | khoảng cách giữa hai tập trong $L^2(P)$, căn bậc hai của xác suất của hiệu đối xứng của chúng | @sec:vcu-covering |
