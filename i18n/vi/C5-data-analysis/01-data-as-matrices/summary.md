---
title: Tóm tắt
source: content/C5-data-analysis/01-data-as-matrices/summary.md
source_hash: "5727a1d1"
translator: agent
reviewed_by: ""
---

- Một ma trận dữ liệu $X \in \mathbb{R}^{n \times p}$ có một đối tượng ở mỗi hàng và một biến ở mỗi cột. 342 con chim cánh cụt có đủ số đo cho một ma trận $342 \times 4$.
- Một biến phân loại đi vào $X$ qua mã hóa one-hot. Khi có hệ số chặn, một bộ đầy đủ $k$ biến chỉ thị có hạng $k$ chứ không phải $k + 1$ (@prop:dmx-one-hot-rank).
- Dữ liệu chuẩn hóa $Z = X_c D_s^{-1}$ có ma trận tương quan $R = D_s^{-1} S D_s^{-1}$ làm ma trận hiệp phương sai, và $R$ không thay đổi theo đơn vị (@prop:dmx-correlation-scaling). Các thành phần chính thì có thay đổi: khối lượng chim cánh cụt chưa co giãn chiếm 99.99 phần trăm phương sai, còn thành phần thứ nhất sau khi chuẩn hóa chiếm 68.84 phần trăm.
- Khoảng cách Mahalanobis dùng $S^{-1}$ và bất biến dưới các ánh xạ afin khả nghịch (@thm:dmx-mahalanobis-invariance). Phép làm trắng bằng nhân tử Cholesky của $S$ biến nó thành khoảng cách Euclid (@prop:dmx-whitening).
- Các bình phương khoảng cách suy ra từ ma trận Gram, $D = g \mathbf{1}^{\mathsf T} + \mathbf{1} g^{\mathsf T} - 2G$ (@thm:dmx-gram-distance). Có những ma trận bất tương đồng, như độ dài đường đi của một hình sao, không đến từ điểm nào cả.
- Các giá trị có thể thiếu hoàn toàn ngẫu nhiên, thiếu ngẫu nhiên hoặc thiếu không ngẫu nhiên (@def:dmx-missing-mechanisms). Điền khuyết bằng trung bình làm co phương sai theo hệ số $(m - 1)/(n - 1)$ (@prop:dmx-mean-imputation).
- Quả cầu chiếm một tỷ phần dần về không của hình lập phương (@prop:dmx-ball-volume), và với các tọa độ độc lập, mọi khoảng cách từ một điểm trở nên gần bằng nhau khi $d$ tăng (@thm:dmx-distance-concentration). Dữ liệu thực như các chữ số tập trung ít hơn nhiều.
- Ma trận biểu đồ phân tán, tọa độ song song và bản đồ nhiệt của $R$ cho thấy nhiều hơn hai cột, và mỗi biểu đồ là một phép chiếu có thể che giấu cấu trúc.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bar{x}$ | trung bình của các hàng | @sec:dmx-opening |
| $X_c$ | dữ liệu đã quy tâm $X - \mathbf{1} \bar{x}^{\mathsf T}$ | @sec:dmx-opening |
| $S$ | ma trận hiệp phương sai mẫu | @sec:dmx-opening |
| $E$ | một mã hóa one-hot | @sec:dmx-variables |
| $D_s$ | ma trận đường chéo của các độ lệch chuẩn | @sec:dmx-scaling |
| $Z$ | dữ liệu chuẩn hóa | @sec:dmx-scaling |
| $R$ | ma trận tương quan mẫu | @sec:dmx-scaling |
| $d_M(x, y)$ | khoảng cách Mahalanobis | @sec:dmx-distances |
| $G$ | ma trận Gram $X X^{\mathsf T}$ | @sec:dmx-distances |
| $D$ | ma trận các bình phương khoảng cách | @sec:dmx-distances |
| $J$ | ma trận quy tâm $I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$ | @sec:dmx-distances |
| $V_d$ | thể tích của quả cầu đơn vị trong $\mathbb{R}^d$ | @sec:dmx-dimension |
