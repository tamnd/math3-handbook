---
title: "Các ước lượng hiệu quả"
source: content/P7-mathematical-statistics/12-convolution-theorem/07-cvlm-efficient.md
source_hash: "ec4ca80c"
translator: agent
reviewed_by: ""
---

Nếu bỏ qua một sai số nhỏ, chỉ một ước lượng chính quy đạt cận. Dưới các điều kiện cổ điển, một không điểm vững của phương trình hợp lý là một ước lượng như vậy.

## Một hàm ảnh hưởng

Các **ước lượng hiệu quả tiệm cận** của $\psi$ tại $\theta_0$ là các ước lượng chính quy của $\psi$ tại $\theta_0$ với phân phối giới hạn $L = N(0, \Sigma)$. Vậy nhiễu $M$ của @thm:cvlm-convolution là khối lượng $1$ tại điểm $0$. Theo @eq:cvlm-regular-loss, trong giới hạn các ước lượng này có tổn thất kỳ vọng nhỏ nhất trong các ước lượng chính quy, với mọi hàm tổn thất hình bát. Theo @cor:cvlm-attained, các ước lượng này đạt cận minimax đối với các hàm tổn thất liên tục, bị chặn.

::: theorem thm:cvlm-best-regular (Hàm ảnh hưởng hiệu quả) {lean="none: dựa trên thm:cvlm-convolution"}
Trong bối cảnh của Mục 12.2, cho $I$ khả nghịch. Các ước lượng $T_n$ hiệu quả tiệm cận đối với $\psi$ tại $\theta_0$ khi và chỉ khi dưới $\theta_0$
$$ \sqrt n \, (T_n - \psi(\theta_0)) = \frac{1}{\sqrt n} \sum_{i=1}^n \dot\psi I^{-1} s(X_i) + o_P(1) . $$ {#eq:cvlm-efficient}
:::

::: proof
Giả sử $T_n$ hiệu quả tiệm cận. Khi đó $R$ trong @eq:cvlm-split có khối lượng $1$ tại $0$. Vậy $\sqrt n \, (T_n - \psi(\theta_0)) - \dot\psi I^{-1} \Delta_n$ hội tụ đến $0$ theo phân phối, và do đó theo xác suất. Đây là @eq:cvlm-efficient.

Giả sử @eq:cvlm-efficient đúng. Khi đó $T_n$ tuyến tính tiệm cận với $a = \dot\psi I^{-1} s$, và
$$ E_{\theta_0} [a \, s^{\mathsf T}] = \dot\psi I^{-1} I = \dot\psi , \qquad E_{\theta_0} [a \, a^{\mathsf T}] = \dot\psi I^{-1} I \, I^{-1} \dot\psi^{\mathsf T} = \Sigma . $$
Theo @prop:cvlm-linear-regular, $T_n$ chính quy với $L = N(0, \Sigma)$.
:::

Hàm $\dot\psi I^{-1} s$ là **hàm ảnh hưởng hiệu quả**. Hai ước lượng hiệu quả tiệm cận $T_n$ và $T_n'$ thỏa mãn $\sqrt n \, (T_n - T_n') \to 0$ theo xác suất dưới $\theta_0$. Do tính liền kề, điều này cũng đúng dưới mỗi $\theta_0 + h/\sqrt n$.

## Hợp lý cực đại

::: theorem thm:cvlm-mle-efficient (Tính hiệu quả của hợp lý cực đại) {lean="none: Mathlib không có mô hình thống kê"}
Giả sử mô hình thỏa mãn các điều kiện thông tin của @def:unbi-regular trên một hình cầu quanh $\theta_0$, và hàm điểm thỏa mãn các điều kiện cổ điển của @def:mzes-classical tại $\theta_0$ dưới $P_{\theta_0}$.

1. Giả sử $\hat\theta_n \to \theta_0$ theo xác suất dưới $\theta_0$, và $P_n s_{\hat\theta_n} = o_P(1/\sqrt n)$. Khi đó $\hat\theta_n$ hiệu quả tiệm cận đối với $\theta$ tại $\theta_0$.
2. Giả sử $\sqrt n \, (\tilde\theta_n - \theta_0) = O_P(1)$ dưới $\theta_0$. Khi đó ước lượng một bước @eq:mzes-one-step từ $\tilde\theta_n$ với $\psi_\theta = s_\theta$ hiệu quả tiệm cận đối với $\theta$ tại $\theta_0$.
3. Nếu $\hat\theta_n$ hiệu quả tiệm cận đối với $\theta$ tại $\theta_0$ và $\psi$ khả vi tại $\theta_0$, thì $\psi(\hat\theta_n)$ hiệu quả tiệm cận đối với $\psi$ tại $\theta_0$.
:::

::: proof
Theo @prop:cgla-dqm-sufficient trên hình cầu này, mô hình khả vi theo trung bình bình phương tại $\theta_0$, với hàm điểm $s = s_{\theta_0}$. Thông tin $I$ khả nghịch, vì đó là ma trận $V$ của các điều kiện cổ điển (@cor:mzes-mle).

1. Theo @eq:mzes-mle-law, $\sqrt n \, (\hat\theta_n - \theta_0) = I^{-1} \Delta_n + o_P(1)$. Đây là @eq:cvlm-efficient cho $\psi(\theta) = \theta$, với $\dot\psi = \mathbf{1}_k$.
2. Theo @thm:mzes-one-step, ước lượng một bước thỏa mãn cùng phương trình đó.
3. Theo @eq:cvlm-efficient, $\hat\theta_n - \theta_0 = O_P(1/\sqrt n)$. Đạo hàm cho ta $\sqrt n \, (\psi(\hat\theta_n) - \psi(\theta_0)) = \dot\psi \sqrt n \, (\hat\theta_n - \theta_0) + o_P(1)$. Thay @eq:cvlm-efficient vào đây.
:::

Một ước lượng hợp lý cực đại ở trong hình cầu thỏa mãn $P_n s_{\hat\theta_n} = 0$. Trước hết phải chỉ ra rằng ước lượng này vững, và Mục 5.3 có các định lý cho việc đó. Nếu thiếu các điều kiện này, khẳng định có thể sai. Đối với các phân phối đều trên $(0, \theta)$, ngay cả tốc độ cũng không phải là $\sqrt n$ (@exr:cvlm-uniform).

*Các ước lượng Bayes.* Dưới các điều kiện của @thm:brvm-bayes-estimators, với một vectơ cố định $b \ne 0$ trong $\mathbb{R}^k$, trung vị hậu nghiệm của $b^{\mathsf T} \theta$ thỏa mãn @eq:cvlm-efficient. Nếu tiên nghiệm có kỳ vọng hữu hạn, thì kỳ vọng hậu nghiệm cũng thỏa mãn phương trình này. Vậy các ước lượng này hiệu quả tiệm cận tại $\theta_0$.

## Cái giá của một tham số phiền nhiễu

Cho $\theta = (\theta_1, \theta_2)$, trong đó $\theta_1$ là tham số quan tâm. Vậy $\psi(\theta) = \theta_1$ và $\dot\psi = (1, 0)$ theo khối. Viết $s = (s_1, s_2)$ và $I$ theo cùng các khối đó. **Hàm điểm hiệu quả** của $\theta_1$ là hàm $\tilde s_1$ của @eq:unbi-efficient-score,
$$ \tilde s_1 = s_1 - I_{12} I_{22}^{-1} s_2 , \qquad E_{\theta_0} \, \tilde s_1 \tilde s_1^{\mathsf T} = I_{11 \cdot 2} . $$ {#eq:cvlm-efficient-score}
Đây là phần của $s_1$ không tương quan với $s_2$. Theo công thức nghịch đảo theo khối (@prop:unbi-nuisance), hàng khối thứ nhất của $I^{-1}$ là $I_{11 \cdot 2}^{-1} (1, \, - I_{12} I_{22}^{-1})$. Vậy hàm ảnh hưởng hiệu quả và cận cho $\theta_1$ là
$$ \dot\psi I^{-1} s = I_{11 \cdot 2}^{-1} \, \tilde s_1 , \qquad \Sigma = I_{11 \cdot 2}^{-1} . $$ {#eq:cvlm-nuisance}
Nếu $\theta_2$ đã biết, thì hàm điểm là $s_1$ và cận là $I_{11}^{-1}$.

::: example ex:cvlm-gamma (Tham số hình dạng của một phân phối gamma)
Cho dữ liệu có phân phối gamma với tham số hình dạng $a = 2$ và tham số tỉ lệ $b$. Theo @eq:unbi-gamma, $I_{11} = v(2) = 0.6449$ với hàm trigamma $v$, và $I_{11 \cdot 2} = v(2) - \frac12 = 0.1449$. Ba phương sai giới hạn của các ước lượng cho tham số hình dạng là:

| ước lượng | phương sai |
| --- | --- |
| hiệu quả, tham số tỉ lệ đã biết | $1/v(2) = 1.551$ |
| hiệu quả, tham số tỉ lệ chưa biết | $1/(v(2) - \frac12) = 6.900$ |
| $\bar X^2$ chia cho phương sai mẫu | $2 a (a + 1) = 12$ |

Giá trị cuối lấy từ @exr:mzes-gamma-shape. Ước lượng mômen này là một hàm trơn của hai trung bình mẫu. Vậy nó tuyến tính tiệm cận, và theo @lem:unbi-interchange và quy tắc dây chuyền, nó thỏa mãn @eq:cvlm-condition. Ước lượng này chính quy, với nhiễu có phương sai $12 - 6.900 = 5.100$.
:::

::: check chk:cvlm-efficient
1. Trong mô hình $N(\theta, 1)$, cho $T_n = \bar X + n^{-3/4}$. Ước lượng $T_n$ có hiệu quả tiệm cận không?
2. Cho $I_{12} = 0$. Hàm điểm hiệu quả là gì, và việc không biết $\theta_2$ phải trả giá bao nhiêu?
3. Cho $T_n$ hiệu quả tiệm cận đối với $\theta$ tại $\theta_0 = 0$, trong đó $k = 1$. Đối với $\psi$ nào thì $\cos T_n$ hiệu quả tiệm cận tại $0$, và $\Sigma$ là gì?
:::
