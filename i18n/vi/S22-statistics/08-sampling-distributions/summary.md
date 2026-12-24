---
title: Tóm tắt
source: content/S22-statistics/08-sampling-distributions/summary.md
source_hash: "98623b2e"
translator: agent
reviewed_by: ""
---

1. Một tham số là một số mô tả một tổng thể, chẳng hạn $p$, $\mu$ hay $\sigma$. Một thống kê là một số được tính từ một mẫu, chẳng hạn $\hat{p}$, $\bar{x}$ hay $s$. Ta dùng các thống kê để ước lượng các tham số.
2. Tỉ lệ mẫu là $\hat{p} = \frac{X}{n}$, trong đó $X$ là số phần tử của mẫu có tính chất. Với một mẫu ngẫu nhiên có hoàn lại, $X$ có phân phối nhị thức với $n$ và $p$.
3. Phân phối mẫu của một thống kê là phân phối xác suất của nó trên tất cả các mẫu ngẫu nhiên có thể có cỡ $n$. Một mô phỏng với nhiều mẫu cho thấy nó dưới dạng một biểu đồ tần số ghép nhóm.
4. Các biến ngẫu nhiên độc lập khi xác suất của mọi bộ giá trị của chúng bằng tích các xác suất riêng lẻ. Với $X$ và $Y$ độc lập, $E(XY) = E(X)E(Y)$.
5. Phương sai của một tổng các biến ngẫu nhiên độc lập bằng tổng các phương sai của chúng. Các độ lệch chuẩn thì không cộng được.
6. Một biến nhị thức có $E(X) = np$ và $\operatorname{Var}(X) = np(1 - p)$.
7. $E(\hat{p}) = p$ và $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$. Sai số chuẩn của một thống kê là độ lệch chuẩn của phân phối mẫu của nó.
8. $E(\bar{x}) = \mu$ và $\operatorname{SE}(\bar{x}) = \frac{\sigma}{\sqrt{n}}$. Khi không biết $\sigma$, ta dùng $\frac{s}{\sqrt{n}}$.
9. Luật căn bậc hai: mẫu gấp bốn lần cho sai số chuẩn bằng một nửa. Kích thước của tổng thể không xuất hiện trong các công thức.
10. Định lý giới hạn trung tâm: với $n$ lớn, phân phối mẫu của $\bar{x}$ gần với phân phối chuẩn, bất kể hình dạng của tổng thể. Với $\hat{p}$, quy tắc kinh nghiệm là $np \ge 10$ và $n(1 - p) \ge 10$.
11. Khi phân phối mẫu là chuẩn, thống kê cách tâm của nó không quá $1.96\operatorname{SE}$ trong 95% tất cả các mẫu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\hat{p}$ | tỉ lệ mẫu, tỉ lệ các phần tử của một mẫu có một tính chất | @sec:sdi-parameter |
| $\operatorname{SE}(T)$ | sai số chuẩn của một thống kê $T$, độ lệch chuẩn của phân phối mẫu của nó | @sec:sdi-proportion |
