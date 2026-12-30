---
title: Tóm tắt
source: content/S22-statistics/10-significance-tests/summary.md
source_hash: "5ee46f6f"
translator: agent
reviewed_by: ""
---

1. Một phép kiểm định bắt đầu với một giả thuyết không $H_0$, nói rằng chỉ có ngẫu nhiên tác động, và một giả thuyết đối $H_a$. Cả hai đều là về tổng thể, và cả hai đều được cố định trước khi ta thấy dữ liệu.
2. Một thống kê kiểm định đo xem dữ liệu cách điều mà $H_0$ dự đoán bao xa. Trong phép thử trà với 8 tách, một người đoán tìm được cả 4 tách cho sữa trước với xác suất $\frac{1}{70}$.
3. Giá trị p là xác suất nhận được một kết quả ít nhất cũng cực đoan như kết quả của ta, nếu giả thuyết không đúng. Nó không phải là xác suất để $H_0$ đúng.
4. Một kết quả có ý nghĩa thống kê ở mức $\alpha$ khi giá trị p của nó nhỏ hơn $\alpha$. Mức thông dụng 0.05 là một thói quen có từ thời Fisher.
5. Với một tỉ lệ, $z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}}$; với một trung bình, $z = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}$. Với $n$ lớn, giá trị p là $1 - \Phi(z)$ hoặc $\Phi(z)$ với một kiểm định một phía và $2\bigl(1 - \Phi(|z|)\bigr)$ với một kiểm định hai phía.
6. Một kiểm định hai phía ở mức 5% bác bỏ $\mu_0$ khi và chỉ khi $\mu_0$ nằm ngoài khoảng 95% $\bar{x} \pm 1.96\operatorname{SE}$. Với một tỉ lệ, sự khớp nhau là gần đúng nhưng không chính xác.
7. Một sai lầm loại I bác bỏ một $H_0$ đúng, và xác suất của nó là $\alpha$. Một sai lầm loại II giữ một $H_0$ sai. Lực là xác suất bác bỏ $H_0$ tại một giá trị cho trước của tham số, và nó tăng theo $n$.
8. Với một mẫu lớn, ngay cả một khác biệt nhỏ cũng có thể có ý nghĩa. Hãy báo cáo độ lớn của một hiệu ứng bằng một khoảng tin cậy.
9. Với $k$ phép kiểm định độc lập ở mức $\alpha$ và mọi $H_0$ đều đúng, xác suất có ít nhất một kết quả có ý nghĩa là $1 - (1 - \alpha)^k$, xấp xỉ 0.64 với 20 phép kiểm định ở mức 0.05.
10. Một phép kiểm định chỉ đo sai số ngẫu nhiên. Nó không sửa được một mẫu bị sai lệch, và nó không tìm ra nguyên nhân của một khác biệt.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $H_0$ | giả thuyết không của một phép kiểm định | @sec:tst-hypotheses |
| $H_a$ | giả thuyết đối của một phép kiểm định | @sec:tst-hypotheses |
| $\alpha$ | mức ý nghĩa của một phép kiểm định | @sec:tst-pvalue |
