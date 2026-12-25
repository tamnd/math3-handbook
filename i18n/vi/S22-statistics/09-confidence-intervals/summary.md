---
title: Tóm tắt
source: content/S22-statistics/09-confidence-intervals/summary.md
source_hash: "b5a4918a"
translator: agent
reviewed_by: ""
---

1. Một ước lượng điểm là một con số đơn lẻ dùng để ước lượng một tham số. Biên sai số ở mức 95% là $1.96\operatorname{SE}$, và một ước lượng được báo cáo dưới dạng “ước lượng $\pm$ biên”.
2. Một thống kê là một ước lượng không chệch khi giá trị kỳ vọng của nó bằng tham số. $\hat{p}$, $\bar{x}$ và $s^2$ với số chia $n - 1$ là không chệch; $s$ thì không.
3. Biên sai số chỉ bao gồm sai số ngẫu nhiên của một mẫu ngẫu nhiên. Nó không bao gồm sai lệch.
4. $x$ cách $p$ không quá $m$ khi và chỉ khi $p$ cách $x$ không quá $m$. Vậy nếu $\hat{p}$ cách $p$ không quá $1.96\operatorname{SE}$ trong 95% tất cả các mẫu, thì khoảng $\hat{p} \pm 1.96\operatorname{SE}$ chứa $p$ trong 95% tất cả các mẫu.
5. Một khoảng tin cậy đến từ một phương pháp cho ra một khoảng chứa tham số trong một tỉ lệ $C$ đã biết của tất cả các mẫu. $C$ là độ tin cậy.
6. Khoảng 95% cho một tỉ lệ là $\hat{p} \pm 1.96\sqrt{\frac{\hat{p}(1 - \hat{p})}{n}}$. Nó cần ít nhất 10 lần thành công và 10 lần thất bại.
7. “Tin cậy 95%” là một phát biểu về phương pháp. Một khoảng đã tính hoặc chứa $p$, hoặc không. Khoảng không nói điều gì chắc chắn về mẫu tiếp theo.
8. Giá trị tới hạn $z^{*}$ có diện tích $C$ giữa $-z^{*}$ và $z^{*}$: 1.645 cho 90%, 1.960 cho 95% và 2.576 cho 99%. Một mức cao hơn cho một khoảng dài hơn.
9. $p(1 - p) \le \frac14$, nên $n \ge \left(\frac{z^{*}}{2m}\right)^2$ cho biên không quá $m$ với mọi $p$. Với mức 95% và 3 điểm, $n = 1068$.
10. Khoảng cho một trung bình là $\bar{x} \pm z^{*}\frac{s}{\sqrt{n}}$ với các mẫu lớn. Với các mẫu nhỏ từ một tổng thể chuẩn, hãy dùng $t^{*}$ với $n - 1$ bậc tự do.
11. Với các mẫu độc lập, các phương sai cộng lại, nên $\operatorname{SE}(\hat{p}_1 - \hat{p}_2) = \sqrt{\frac{p_1(1 - p_1)}{n_1} + \frac{p_2(1 - p_2)}{n_2}}$. Hãy so sánh hai tỉ lệ bằng khoảng cho hiệu, không phải bằng việc hai khoảng có chồng lên nhau hay không.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $z^{*}$ | giá trị tới hạn ứng với mức $C$, với diện tích $C$ dưới đường cong chuẩn tắc giữa số đối của nó và chính nó | @sec:cfi-meaning |
| $t^{*}$ | giá trị tới hạn của phân phối $t$ ứng với mức $C$ | @sec:cfi-mean |
