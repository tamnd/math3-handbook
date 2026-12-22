---
title: Một khoảng nói gì
source: content/P2-statistics/05-interval-estimation/01-cint-meaning.md
source_hash: "acb0c4aa"
translator: agent
reviewed_by: ""
---

S22 đã gặp khoảng tin cậy dưới dạng một giá trị ước lượng cộng trừ một biên sai số, và P1 cho nó một định nghĩa bằng xác suất (@def:confidence-interval). Mục này phát biểu lại định nghĩa cho một mô hình có tham số, và làm rõ mức có nghĩa gì.

Cho $X = (X_1, \ldots, X_n)$ là dữ liệu, với một phân phối $P_\theta$ thuộc một mô hình $\{P_\theta : \theta \in \Theta\}$. Một khoảng cho $\theta$ có các đầu mút ngẫu nhiên $L(X)$ và $U(X)$, tính từ dữ liệu. Sau khi có dữ liệu, ta tính các số $L(x)$ và $U(x)$.

::: definition def:cint-confidence-set (Tập tin cậy)
Cho $0 < \alpha < 1$. Một tập tin cậy cho $\theta$ với mức $1 - \alpha$ là một tập $C(X) \subseteq \Theta$, tính từ dữ liệu, sao cho
$$ P_\theta\bigl(\theta \in C(X)\bigr) \ge 1 - \alpha \quad \text{với mọi } \theta \in \Theta . $$
Khi $C(X) = [L(X), U(X)]$, nó là một [[confidence-interval|khoảng tin cậy]]. Mức là chính xác khi đẳng thức xảy ra với mọi $\theta$.
:::

::: lean def:cint-confidence-set
:::

Điều kiện phải đúng với mọi $\theta$, vì ta không biết $\theta$ nào đã sinh ra dữ liệu. Một tập phủ giá trị thật thường xuyên với một số $\theta$ và hiếm khi với những $\theta$ khác thì có mức bằng mức của trường hợp xấu nhất của nó.

::: definition def:cint-coverage (Xác suất phủ)
**Xác suất phủ** của một tập tin cậy $C$ là hàm
$$ \gamma(\theta) = P_\theta\bigl(\theta \in C(X)\bigr), \quad \theta \in \Theta . $$
Cận dưới đúng của nó trên $\Theta$ là hệ số tin cậy của $C$. Một tập có mức $1 - \alpha$ khi và chỉ khi hệ số tin cậy của nó ít nhất là $1 - \alpha$.
:::

::: lean def:cint-coverage
:::

Trong $\gamma(\theta)$, cùng một $\theta$ xuất hiện hai lần: nó cho phân phối của dữ liệu, và nó là điểm mà tập phải phủ. Với dữ liệu liên tục, ta thường có thể làm cho $\gamma$ bằng $1 - \alpha$ với mọi $\theta$. Với dữ liệu rời rạc, $\gamma$ nhảy khi $\theta$ di chuyển, và @sec:cint-proportion cho thấy nó có thể tụt xuống đến đâu.

::: example ex:cint-uniform-max (Một khoảng chính xác từ giá trị lớn nhất)
Năm số 2.1, 4.7, 0.8, 3.9, 3.2 của Tom có phân phối đều trên $(0, \theta)$ (@ex:mle-uniform). Đặt $M = \max_i X_i$. Với $0 < t < 1$, $P_\theta(M \le t\theta) = t^5$, và số này không phụ thuộc vào $\theta$. Lấy $t = \alpha^{1/5}$. Khi đó
$$ P_\theta\Bigl(M \le \theta \le \frac{M}{\alpha^{1/5}}\Bigr) = P_\theta(M \ge \alpha^{1/5} \theta) = 1 - \alpha $$
với mọi $\theta$, vì luôn có $M \le \theta$. Vậy $[M, M \alpha^{-1/5}]$ là một khoảng có mức chính xác $1 - \alpha$. Với $\alpha = 0.05$, $\alpha^{1/5} = 0.5493$, và dữ liệu của Tom cho $[4.7, 8.56]$. Khoảng này không đối xứng quanh giá trị ước lượng nào. Nó bắt đầu tại giá trị nhỏ nhất của $\theta$ mà dữ liệu cho phép.
:::

## Mức thuộc về phương pháp

Khoảng $[0.70, 2.46]$ của dữ liệu giấc ngủ là hai số cố định. Trung bình thật $\mu$ cũng là một số cố định. Vậy mệnh đề “$\mu$ nằm trong $[0.70, 2.46]$” đúng hoặc sai, và nó không có xác suất trong mô hình của chương này. Xác suất 0.95 nói về khoảng ngẫu nhiên $[L(X), U(X)]$, trước khi có dữ liệu. Nếu nhiều nghiên cứu cùng dùng phương pháp này, thì về lâu dài khoảng 95 phần trăm các khoảng của chúng chứa giá trị thật của chính chúng.

::: example ex:cint-hundred (Một trăm nghiên cứu)
Trong @fig:cint-hundred-intervals, mỗi nghiên cứu trong 100 nghiên cứu mô phỏng cho một khoảng 95 phần trăm. Các khoảng phủ trung bình thật một cách độc lập, mỗi khoảng với xác suất 0.95. Vậy số lần bỏ lỡ có phân phối nhị thức với $n = 100$ và $p = 0.05$, với trung bình 5 và độ lệch chuẩn $\sqrt{100 \cdot 0.05 \cdot 0.95} = 2.18$. Hình cho thấy sáu lần bỏ lỡ, một số đếm điển hình. Xác suất để cả 100 khoảng đều phủ là $0.95^{100} = 0.006$. Trong một báo cáo dài có nhiều khoảng, một số khoảng bỏ lỡ, và ta không biết đó là những khoảng nào. @sec:cint-simultaneous trở lại vấn đề này.
:::

::: pitfall pit:cint-probability-of-mu (Mức không phải là một xác suất cho $\mu$)
Sau khi có dữ liệu, nói “có xác suất 95 phần trăm để $\mu$ nằm trong $[0.70, 2.46]$” là sai. Nói “95 phần trăm bệnh nhân ngủ thêm từ 0.70 đến 2.46 giờ”, hay “95 phần trăm các nghiên cứu lặp lại cho một trung bình trong $[0.70, 2.46]$” cũng sai. Khoảng này nói về trung bình $\mu$, không nói về từng bệnh nhân, và các nghiên cứu khác cho các khoảng khác. Một phát biểu xác suất cho $\mu$ khi biết dữ liệu cần một phân phối tiên nghiệm, và đó là chủ đề của Chương 7.
:::

## Độ rộng và mức

Mức lớn hơn cho khoảng rộng hơn: toàn bộ không gian $\Theta$ là một tập tin cậy với mức 1, và nó vô dụng. Với một mức cố định, ta muốn một khoảng ngắn, hoặc một khoảng hiếm khi phủ các giá trị sai của $\theta$. Hai mục tiêu này thường thống nhất với nhau. Độ rộng co lại theo cỡ mẫu, phần lớn như $\frac{1}{\sqrt n}$, nên gấp bốn lần dữ liệu thì độ rộng giảm một nửa.

Có những cách khác để đọc một khoảng. Fisher đề xuất các khoảng fiducial năm 1930, và lý thuyết của Neyman năm 1934 và 1937 cho cách đọc theo lấy mẫu lặp lại mà chương này dùng (ghi chú). Các khoảng Bayes, trong Chương 7, mang một xác suất cho $\theta$ nhưng cần một phân phối tiên nghiệm.

::: check chk:cint-meaning
1. Một phương pháp cho các khoảng 90 phần trăm. Mười nghiên cứu độc lập dùng nó. Xác suất để cả mười khoảng đều phủ giá trị thật của chúng là bao nhiêu?
2. Tìm khoảng của @ex:cint-uniform-max với mức 0.99.
3. Một khoảng có độ phủ $\gamma(\theta) = 0.96$ với $\theta < 1$ và $\gamma(\theta) = 0.93$ với $\theta \ge 1$. Hệ số tin cậy của nó là bao nhiêu? Nó có phải là một khoảng 95 phần trăm không?
:::
