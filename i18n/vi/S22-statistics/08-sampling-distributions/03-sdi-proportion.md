---
title: "Độ phân tán của một tỉ lệ mẫu"
source: content/S22-statistics/08-sampling-distributions/03-sdi-proportion.md
source_hash: "106eb201"
translator: agent
reviewed_by: ""
---

Mô phỏng ở Mục 2 cho thấy $\hat{p}$ có tâm tại $p$, và một mẫu lớn gấp bốn lần có độ phân tán bằng một nửa. Trong mục này, ta chứng minh cả hai điều đó. Công cụ là một quy tắc cho phương sai của một tổng các biến ngẫu nhiên độc lập.

Nhắc lại từ S21: một biến ngẫu nhiên $X$ với giá trị kỳ vọng $\mu = E(X)$ có phương sai $\operatorname{Var}(X) = E\big((X - \mu)^2\big)$ và độ lệch chuẩn $\sqrt{\operatorname{Var}(X)}$. Nếu $c$ là một số, thì $cX$ có giá trị kỳ vọng $c\mu$, nên $\operatorname{Var}(cX) = E\big((cX - c\mu)^2\big) = c^2\operatorname{Var}(X)$.

## Các biến ngẫu nhiên độc lập

::: definition def:sdi-independent (Các biến ngẫu nhiên độc lập)
Các biến ngẫu nhiên $X_1, X_2, \ldots, X_n$ trên cùng một không gian mẫu là **các biến ngẫu nhiên độc lập** nếu với mọi giá trị $a_1, a_2, \ldots, a_n$
$$ P(X_1 = a_1 \text{ và } X_2 = a_2 \text{ và } \ldots \text{ và } X_n = a_n) = P(X_1 = a_1)P(X_2 = a_2) \cdots P(X_n = a_n) . $$
:::

Gọi $X_i$ là 1 khi lần rút thứ $i$ của một mẫu có hoàn lại có tính chất, và 0 khi không có. Các lần rút là các phép thử độc lập, nên các biến cố “$X_1 = a_1$”, ..., “$X_n = a_n$” độc lập, và $X_1, \ldots, X_n$ là các biến ngẫu nhiên độc lập. Điều tương tự cũng đúng cho các giá trị của $n$ lần rút thuộc loại bất kỳ, chẳng hạn khối lượng của $n$ quả táo được rút ngẫu nhiên có hoàn lại.

Nếu $X_1, \ldots, X_n$ độc lập, thì hai biến bất kỳ trong số chúng cũng độc lập. Với $X_1$ và $X_2$, ta cộng đẳng thức của định nghĩa theo mọi giá trị $a_3, \ldots, a_n$. Ở vế trái, ta được $P(X_1 = a_1 \text{ và } X_2 = a_2)$, vì các biến cố ứng với các giá trị khác nhau của $(a_3, \ldots, a_n)$ không giao nhau và cùng nhau phủ biến cố “$X_1 = a_1$ và $X_2 = a_2$”. Ở vế phải, mỗi tổng $\sum_{a} P(X_i = a)$ bằng 1, và ta được $P(X_1 = a_1)P(X_2 = a_2)$.

::: lemma lem:sdi-product (Giá trị kỳ vọng của một tích)
Nếu $X$ và $Y$ là các biến ngẫu nhiên độc lập có hữu hạn giá trị, thì $E(XY) = E(X)E(Y)$.
:::

::: proof
Nhóm các kết quả của không gian mẫu theo cặp giá trị $(X, Y) = (a, b)$. Trên nhóm của cặp $(a, b)$, tích $XY$ có giá trị $ab$, và nhóm đó có xác suất $P(X = a \text{ và } Y = b)$. Vậy
$$ E(XY) = \sum_{a}\sum_{b} ab \, P(X = a \text{ và } Y = b) = \sum_{a}\sum_{b} a P(X = a) \cdot b P(Y = b) . $$
Tổng kép này là tích $\left(\sum_a aP(X = a)\right)\left(\sum_b bP(Y = b)\right) = E(X)E(Y)$.
:::

::: theorem thm:sdi-variance-sum (Phương sai của một tổng)
Nếu $X_1, X_2, \ldots, X_n$ là các biến ngẫu nhiên độc lập có hữu hạn giá trị, thì
$$ \operatorname{Var}(X_1 + X_2 + \cdots + X_n) = \operatorname{Var}(X_1) + \operatorname{Var}(X_2) + \cdots + \operatorname{Var}(X_n) . $$
:::

::: proof
Đặt $\mu_i = E(X_i)$ và $D_i = X_i - \mu_i$, khi đó $E(D_i) = 0$ và $E(D_i^2) = \operatorname{Var}(X_i)$. Theo tính tuyến tính của kỳ vọng, tổng $S = X_1 + \cdots + X_n$ có $E(S) = \mu_1 + \cdots + \mu_n$, nên $S - E(S) = D_1 + \cdots + D_n$. Khai triển bình phương:
$$ (D_1 + \cdots + D_n)^2 = \sum_{i} D_i^2 + \sum_{i \ne j} D_iD_j . $$
Với $i \ne j$, các biến $D_i$ và $D_j$ độc lập, vì $D_i = a - \mu_i$ đúng khi $X_i = a$, và $X_i$ và $X_j$ độc lập. Theo @lem:sdi-product, $E(D_iD_j) = E(D_i)E(D_j) = 0$. Vậy theo tính tuyến tính của kỳ vọng
$$ \operatorname{Var}(S) = E\big((S - E(S))^2\big) = \sum_i E(D_i^2) + 0 = \sum_i \operatorname{Var}(X_i) . $$
:::

Với một tổng các biến không độc lập, quy tắc này sai. Gọi $X$ là số lần ngửa trong một lần tung một đồng xu cân đối, và $Y = X$. Khi đó $\operatorname{Var}(X + Y) = \operatorname{Var}(2X) = 4\operatorname{Var}(X)$, chứ không phải $2\operatorname{Var}(X)$.

## Phân phối nhị thức và tỉ lệ mẫu

::: corollary cor:sdi-binomial (Trung bình và phương sai của phân phối nhị thức)
Nếu $X$ có phân phối nhị thức với $n$ và $p$, thì $E(X) = np$ và $\operatorname{Var}(X) = np(1 - p)$.
:::

::: proof
Viết $X = X_1 + \cdots + X_n$, trong đó $X_i$ là 1 khi phép thử $i$ thành công và 0 khi thất bại. Mỗi $X_i$ có $E(X_i) = 1 \cdot p + 0 \cdot (1 - p) = p$. Vì $X_i^2 = X_i$, ta cũng có $E(X_i^2) = p$, nên $\operatorname{Var}(X_i) = E(X_i^2) - E(X_i)^2 = p - p^2 = p(1 - p)$. Các phép thử độc lập, nên các $X_i$ độc lập. Tính tuyến tính của kỳ vọng cho $E(X) = np$, và @thm:sdi-variance-sum cho $\operatorname{Var}(X) = np(1 - p)$.
:::

::: theorem thm:sdi-proportion (Tâm và độ phân tán của một tỉ lệ mẫu)
Gọi $\hat{p}$ là tỉ lệ mẫu của một mẫu ngẫu nhiên cỡ $n$, rút có hoàn lại từ một tổng thể có tỉ lệ $p$. Khi đó
$$ E(\hat{p}) = p \quad \text{và} \quad \text{độ lệch chuẩn của } \hat{p} \text{ là } \sqrt{\frac{p(1 - p)}{n}} . $$
:::

::: proof
Theo Mục 1, $\hat{p} = \frac{X}{n}$, trong đó $X$ có phân phối nhị thức với $n$ và $p$. Theo @cor:sdi-binomial, $E(\hat{p}) = \frac{np}{n} = p$ và
$$ \operatorname{Var}(\hat{p}) = \frac{1}{n^2}\operatorname{Var}(X) = \frac{np(1 - p)}{n^2} = \frac{p(1 - p)}{n} . $$
Độ lệch chuẩn là căn bậc hai của phương sai.
:::

Phần thứ nhất nói rằng $\hat{p}$ không bị chệch: tính trung bình trên tất cả các mẫu, nó trúng đích. Phần thứ hai đo xem một mẫu đơn lẻ thường cách đích bao xa.

::: definition def:sdi-standard-error (Sai số chuẩn)
**Sai số chuẩn** của một thống kê là độ lệch chuẩn của phân phối mẫu của nó. Ta viết nó là $\operatorname{SE}$. Theo @thm:sdi-proportion, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$.
:::

::: example ex:sdi-se-school (Lại ngôi trường)
Với $p = 0.4$ và $n = 25$, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.4 \cdot 0.6}{25}} = \sqrt{0.0096} \approx 0.098$. Với $n = 100$, $\operatorname{SE}(\hat{p}) = \sqrt{0.0024} \approx 0.049$. Các độ lệch chuẩn của mô phỏng ở Mục 2 là 0.095 và 0.049, gần với các giá trị này.
:::

## Luật căn bậc hai

::: proposition prop:sdi-square-root (Luật căn bậc hai)
Với $p$ cố định, một mẫu lớn gấp $k^2$ lần có sai số chuẩn nhỏ đi $k$ lần. Đặc biệt, mẫu gấp bốn lần cho sai số chuẩn bằng một nửa.
:::

::: proof
$\sqrt{\frac{p(1 - p)}{k^2 n}} = \frac{1}{k}\sqrt{\frac{p(1 - p)}{n}}$.
:::

@fig:sdi-sqrt cho thấy luật này với $p = 0.5$. Vài trăm người đầu tiên của một mẫu làm sai số nhỏ đi rất nhiều. Sau đó, mỗi bước tiếp theo tốn kém hơn: để đi từ sai số 0.025 xuống 0.0125, một cuộc thăm dò phải hỏi thêm 1200 người.

::: figure fig:sdi-sqrt {fig=s22-sdi-sqrt width=1}
Sai số chuẩn của $\hat{p}$ với $p = 0.5$ như một hàm số của cỡ mẫu $n$. Từ $n = 100$ đến $n = 400$ rồi đến $n = 1600$, nó giảm từ 0.05 xuống 0.025 rồi xuống 0.0125.
:::

::: example ex:sdi-poll-se (Sai số của một cuộc thăm dò)
Một cuộc thăm dò hỏi $n = 1000$ cử tri, và tỉ lệ thật gần 0.5. Khi đó $\operatorname{SE}(\hat{p}) \approx \sqrt{\frac{0.25}{1000}} \approx 0.0158$, khoảng 1.6 điểm phần trăm. Thừa số $p(1 - p)$ lớn nhất khi $p = 0.5$, nên với mọi $p$, sai số nhiều nhất là khoảng 1.6 điểm.
:::

Hãy để ý điều mà công thức không chứa: kích thước của tổng thể. Một mẫu ngẫu nhiên gồm 1000 cử tri có cùng sai số chuẩn ở một thị trấn có 50000 cử tri và ở một nước có 50 triệu cử tri. Điều này làm phần lớn mọi người ngạc nhiên. Xác suất của mỗi mẫu phụ thuộc vào tỉ lệ $p$ và vào $n$, chứ không phụ thuộc vào số người không được hỏi.

::: pitfall
Mẫu gấp đôi không cho sai số bằng một nửa. Nó cho sai số chia cho $\sqrt{2} \approx 1.41$. Để giảm sai số đi một nửa, hãy lấy mẫu gấp bốn lần.
:::

::: check chk:sdi-proportion
1. Tìm $\operatorname{SE}(\hat{p})$ với $p = 0.1$ và $n = 400$.
2. Một cuộc thăm dò 600 người có sai số chuẩn khoảng 0.02. Một cuộc thăm dò phải hỏi bao nhiêu người để có sai số chuẩn khoảng 0.01?
3. Cho $X$ và $Y$ độc lập, với $\operatorname{Var}(X) = 4$ và $\operatorname{Var}(Y) = 9$. Tìm $\operatorname{Var}(X + Y)$ và độ lệch chuẩn của $X + Y$. Độ lệch chuẩn của $X + Y$ có bằng $2 + 3$ không?
:::
