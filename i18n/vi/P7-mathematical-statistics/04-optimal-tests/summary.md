---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/04-optimal-tests/summary.md
source_hash: "449e762b"
translator: agent
reviewed_by: ""
---

- Một kiểm định là tốt nhất dưới nhiều điều kiện nếu nó bác bỏ tại những nơi $f_0 > \sum_i k_i f_i$ (@thm:umpt-generalized). Một hỗn hợp bất lợi nhất đưa một giả thuyết lớn về một phân phối (@thm:umpt-least-favorable).
- Trong một họ mũ một tham số, kiểm định tốt nhất cho “$\theta$ nằm giữa $\theta_1$ và $\theta_2$” bác bỏ bên trong một khoảng (@thm:umpt-equivalence).
- Đối với hai phía, không có kiểm định UMP. Kiểm định UMPU có hai ngưỡng thỏa mãn các điều kiện @eq:umpt-two-sided (@thm:umpt-two-sided). Hai đuôi bằng nhau có thể cho một kiểm định chệch.
- Các tham số khác được loại bỏ bằng cách lấy điều kiện theo một thống kê đầy đủ (@thm:umpt-neyman-structure, @thm:umpt-umpu-nuisance). Các ví dụ là kiểm định t (@prop:umpt-t), và kiểm định Fisher có rút thăm tại ngưỡng (@prop:umpt-fisher).
- Một kiểm định bất biến là một hàm của một bất biến cực đại (@prop:umpt-maximal-invariant). Kiểm định F là UMP trong các kiểm định bất biến (@thm:umpt-f-test).
- Các kiểm định tốt nhất dẫn tới các tập tin cậy chính xác nhất (@thm:umpt-accurate), và theo đồng nhất thức Pratt, dẫn tới độ dài trung bình nhỏ nhất (@prop:umpt-pratt).
- Tổng nhỏ nhất của hai sai lầm là $1 - d_{TV}(P, Q)$. Độ tương hợp chặn tổng này từ cả hai phía (@prop:umpt-affinity-bounds). Với kích thước cố định, sai lầm loại II giảm như $e^{-n D(P \Vert Q)}$ (@thm:umpt-stein).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\phi$ | kiểm định: xác suất bác bỏ với dữ liệu cho trước | @sec:umpt-opening |
| $\phi^*$ | kiểm định tốt nhất | @sec:umpt-generalized |
| $\beta(\theta)$ | hàm lực | @sec:umpt-unbiased |
| $\psi_a$ | cửa sổ trên thang xác suất | @sec:umpt-one-sided |
| $\rho(P, Q)$ | độ tương hợp | @sec:umpt-hellinger |
| $H(P, Q)$ | khoảng cách Hellinger | @sec:umpt-hellinger |
| $\beta_n(\alpha)$ | sai lầm loại II nhỏ nhất với kích thước $\alpha$ | @sec:umpt-hellinger |
