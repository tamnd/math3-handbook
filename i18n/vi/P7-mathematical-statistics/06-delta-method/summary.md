---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/06-delta-method/summary.md
source_hash: "f828d6e9"
translator: agent
reviewed_by: ""
---

- Nếu $r_n (T_n - \theta) \Rightarrow T$, thì $r_n (\varphi(T_n) - \varphi(\theta)) \Rightarrow \dot\varphi_\theta T$ (@thm:dlth-delta). Ở nơi đạo hàm bằng $0$, số hạng bậc hai quyết định (@thm:dlth-second-order).
- Một phân vị mẫu gần như là một trung bình của các hàm chỉ thị (@thm:dlth-bahadur), nên nhiều phân vị có một phân phối giới hạn chuẩn đồng thời (@cor:dlth-quantiles).
- Hình chiếu Hájek là tổng tốt nhất (@thm:dlth-hajek-projection). Hình chiếu này cho phân phối giới hạn của các thống kê $U$ (@thm:dlth-u-statistics) và của thống kê Wilcoxon với hai phân phối bất kỳ (@prop:dlth-wilcoxon-projection).
- Khi các phân phối bằng nhau, một thống kê hạng tuyến tính gần như là một tổng của các hàm của các biến có phân phối đều (@thm:dlth-rank).
- Với một giả thuyết đặt ra $r$ điều kiện, các thống kê tỉ số hợp lý, Wald và theo hàm điểm gần bằng nhau, và phân phối giới hạn của chúng là $\chi^2_r$ (@thm:dlth-wilks). Mỗi tham số được ước lượng từ các ô làm thống kê Pearson mất một bậc tự do (@thm:dlth-pearson).
- Với một tham số trên biên, phân phối giới hạn gồm một nửa khối lượng tại $0$ và một nửa $\chi^2_1$ (@thm:dlth-boundary).
- Trong giới hạn, kiểm định $F$ không cần các sai số có phân phối chuẩn nếu giá trị mũ lớn nhất tiến tới $0$ (@thm:dlth-f-test).
- Bootstrap là vững đối với các hàm trơn của trung bình nếu phân phối giới hạn không phải là một điểm (@thm:dlth-bootstrap). Độ xiên cho số hạng hiệu chỉnh đầu tiên của phân phối chuẩn (@thm:dlth-edgeworth).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $o_P(\cdot)$, $O_P(\cdot)$ | nhỏ theo xác suất, bị chặn theo xác suất | @sec:dlth-delta |
| $\varphi$ | ánh xạ trong phương pháp delta | @sec:dlth-delta |
| $\hat T$ | phép chiếu Hájek của $T$ | @sec:dlth-projections |
| $\zeta_1$ | phương sai của $h_1(X_1)$ | @sec:dlth-projections |
| $Q_n^L$ | thống kê tỉ số hợp lý | @sec:dlth-wilks |
| $Q_n^W$ | thống kê Wald | @sec:dlth-wilks |
| $Q_n^S$ | thống kê theo hàm điểm | @sec:dlth-wilks |
| $P^*$ | xác suất khi biết dữ liệu | @sec:dlth-bootstrap |
