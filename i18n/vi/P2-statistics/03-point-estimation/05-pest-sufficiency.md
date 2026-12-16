---
title: Tính đủ
source: content/P2-statistics/03-point-estimation/05-pest-sufficiency.md
source_hash: "e5b81d4c"
translator: agent
reviewed_by: ""
---

Lan tung một đồng xu 5 lần và ghi lại dãy 0, 1, 0, 0, 1, trong đó 1 là mặt ngửa. Thứ tự của các kết quả có cho cô biết gì về $p$ không, hay chỉ số lần ngửa là đủ? Xác suất của dãy là $p^2(1 - p)^3$. Mỗi dãy trong $\binom52 = 10$ dãy có hai lần ngửa có cùng xác suất này, và @fig:pest-sufficiency biểu diễn tất cả chúng. Vậy, biết rằng có hai lần ngửa, mỗi dãy trong 10 dãy có xác suất có điều kiện
$$ \frac{p^2 (1 - p)^3}{10 \, p^2 (1 - p)^3} = \frac{1}{10} , $$
dù $p$ là gì. Một khi Lan biết số đếm, thứ tự hoàn toàn là may rủi với một phân phối đã biết. Nó không thể mang thông tin về $p$.

::: figure fig:pest-sufficiency {fig=p2-pest-sufficiency width=0.75}
Mười dãy gồm năm phép thử Bernoulli có tổng bằng 2. Một ô vuông được tô là một số 1. Mỗi dãy có xác suất $p^2(1 - p)^3$, nên khi biết tổng, mười dãy đồng khả năng với mọi $p$.
:::

## Thống kê đủ

::: definition def:pest-sufficient (Thống kê đủ)
Cho $\{P_\theta : \theta \in \Theta\}$ là một mô hình cho dữ liệu $X$. Một thống kê $T = t(X)$ là một **thống kê đủ** cho $\theta$ khi phân phối có điều kiện của $X$ khi biết $T$ là như nhau với mọi $\theta$. Với một mô hình rời rạc, điều này nghĩa là
$$ P_\theta(X = x \mid T = s) \quad \text{không phụ thuộc vào } \theta , $$
với mọi $x$ và mọi $s$ với $P_\theta(T = s) > 0$. Tổng quát, nó nghĩa là với mỗi biến cố $B$ có một hàm $q_B$ với $P_\theta(X \in B \mid T) = q_B(T)$ với mọi $\theta$ (@def:conditional-expectation).
:::

Fisher đặt tên này trong cùng bài báo năm 1922. Tiêu chuẩn đủ của ông đòi hỏi rằng “no other statistic which can be calculated from the same sample provides any additional information as to the value of the parameter to be estimated” [@fisher1922, p. 310], tức là không thống kê nào khác tính được từ cùng mẫu đó cung cấp thêm thông tin gì về giá trị của tham số cần ước lượng.

Đây là một cách để thấy định nghĩa cho ta điều gì. Giả sử Minh chỉ giữ giá trị $T = s$ và vứt dữ liệu đi. Vì phân phối có điều kiện của $X$ khi biết $T = s$ không phụ thuộc vào $\theta$, cậu có thể rút một tập dữ liệu mới $X'$ từ nó bằng máy tính, mà không cần biết $\theta$. Khi đó $X'$ có cùng phân phối đồng thời với $X$, với mọi $\theta$:
$$ P_\theta(X' = x) = \sum_s P_\theta(T = s) \, P(X = x \mid T = s) = P_\theta(X = x) . $$
Mọi ước lượng tính từ $X$ có cùng phân phối khi nó được tính từ $X'$. Vậy không có gì có giá trị cho suy luận về $\theta$ bị mất. @sec:pest-rao-blackwell biến điều này thành một phương pháp để cải thiện các ước lượng.

Toàn bộ dữ liệu $X$ luôn đủ, với $T = X$. Điều đáng quan tâm là những thống kê làm gọn dữ liệu, chẳng hạn một tổng thay cho $n$ giá trị. Nếu $T$ đủ và $T = \phi(T')$ với một thống kê khác $T'$ thì $T'$ cũng đủ. Đặc biệt, một hàm một đối một của một thống kê đủ là đủ: $\bar X_n$ tốt như $\sum_i X_i$.

::: example ex:pest-poisson-sufficient
Cho $X_1, \dots, X_n$ độc lập với phân phối $\operatorname{Poisson}(\lambda)$, và $T = X_1 + \dots + X_n$. Theo @thm:jd-poisson-sum, $T$ có phân phối $\operatorname{Poisson}(n\lambda)$. Với $x_1 + \dots + x_n = s$,
$$ P_\lambda(X = x \mid T = s) = \frac{\prod_i e^{-\lambda} \lambda^{x_i} / x_i!}{e^{-n\lambda} (n\lambda)^s / s!} = \frac{s!}{x_1! \cdots x_n!} \Big( \frac1n \Big)^s . $$
Biểu thức này không phụ thuộc vào $\lambda$, nên $T$ đủ. Khi biết tổng, các số đếm được rải trên $n$ quan sát như $s$ quả bóng được thả ngẫu nhiên vào $n$ cái hộp.
:::

## Định lý phân tích nhân tử

Tính một phân phối có điều kiện tốn công. Định lý tiếp theo tìm các thống kê đủ chỉ bằng cách nhìn vào hàm khối xác suất hoặc hàm mật độ đồng thời.

::: theorem thm:pest-factorization (Định lý phân tích nhân tử)
Cho mô hình có các hàm khối xác suất $f(x; \theta)$ trên một không gian mẫu đếm được. Một thống kê $T = t(X)$ đủ cho $\theta$ khi và chỉ khi có các hàm $g$ và $h$ với
$$ f(x; \theta) = g\big(t(x); \theta\big) \, h(x) \qquad \text{với mọi } x \text{ và mọi } \theta . $$
Điều tương tự đúng với một mô hình có các hàm mật độ $f(x; \theta)$ trên $\mathbb{R}^n$, với điều kiện đúng với hầu hết $x$.
:::

::: proof
Ta chứng minh trường hợp rời rạc. Giả sử $f$ phân tích được. Cố định $s$ và $\theta$ với $P_\theta(T = s) > 0$. Với $x$ có $t(x) \ne s$, xác suất có điều kiện bằng 0. Với $x$ có $t(x) = s$,
$$ P_\theta(X = x \mid T = s) = \frac{f(x; \theta)}{\sum_{y : t(y) = s} f(y; \theta)} = \frac{g(s; \theta) h(x)}{g(s; \theta) \sum_{y : t(y) = s} h(y)} = \frac{h(x)}{\sum_{y : t(y) = s} h(y)} , $$
không phụ thuộc vào $\theta$. Vậy $T$ đủ.

Ngược lại, giả sử $T$ đủ, và cho $q(x) = P_\theta(X = x \mid T = t(x))$, như nhau với mọi $\theta$ mà $P_\theta(T = t(x)) > 0$. Đặt $g(s; \theta) = P_\theta(T = s)$ và $h(x) = q(x)$, với $h(x) = 0$ khi $P_\theta(T = t(x)) = 0$ với mọi $\theta$. Nếu $P_\theta(T = t(x)) > 0$ thì
$$ f(x; \theta) = P_\theta(X = x, \ T = t(x)) = P_\theta(T = t(x)) \, q(x) = g(t(x); \theta) \, h(x) . $$
Nếu $P_\theta(T = t(x)) = 0$ thì $f(x; \theta) = 0$ và $g(t(x); \theta) = 0$, nên cả hai vế bằng 0.
:::

Với các hàm mật độ, chứng minh cần các phân phối có điều kiện khi biết những biến cố có xác suất 0, và ta không trình bày nó. Lehmann và Casella xét trường hợp tổng quát [@lehmann1998, Section 1.6], và P7 chứng minh nó. Phép phân tích nhân tử cho phép ta đọc ra các thống kê đủ từ công thức của hàm mật độ đồng thời.

::: example ex:pest-factorization-cases
Viết hàm khối xác suất hoặc hàm mật độ đồng thời của một mẫu dưới dạng một tích, và gom các nhân tử chứa $\theta$.

1. Bernoulli: $\prod_i p^{x_i} (1 - p)^{1 - x_i} = p^s (1 - p)^{n - s}$ với $s = \sum_i x_i$. Vậy $T = \sum_i X_i$ đủ, với $h = 1$.
2. Chuẩn với cả hai tham số chưa biết:
$$ \prod_i \frac{1}{\sqrt{2\pi}\sigma} e^{-(x_i - \mu)^2/(2\sigma^2)} = (2\pi\sigma^2)^{-n/2} \exp\Big( -\frac{\sum_i x_i^2 - 2\mu \sum_i x_i + n\mu^2}{2\sigma^2} \Big) . $$
Biểu thức này chỉ phụ thuộc vào dữ liệu qua $(\sum_i x_i, \sum_i x_i^2)$, vốn là thống kê đủ. Cặp $(\bar X_n, S_n^2)$ là một hàm một đối một của nó, nên cặp này cũng đủ.
3. Đều trên $(0, \theta)$: $\prod_i \theta^{-1} 1\{0 < x_i < \theta\} = \theta^{-n} \, 1\{\max_i x_i < \theta\} \cdot 1\{\min_i x_i > 0\}$. Hai nhân tử đầu chỉ phụ thuộc vào $x$ qua giá trị lớn nhất, nên $M_n$ đủ. [[indicator-variable|Biến chỉ thị]] của biến cố $\{\max_i x_i < \theta\}$ mang thông tin rằng $\theta$ phải vượt mọi quan sát.
4. Mũ: $\prod_i \lambda e^{-\lambda x_i} = \lambda^n e^{-\lambda \sum_i x_i}$ với $x_i > 0$, nên $\sum_i X_i$ đủ.
:::

Trường hợp thứ ba giải thích kết quả của @prop:pest-uniform-max. Ước lượng $2\bar X_n$ dùng tổng, vốn không đủ trong mô hình đều, và nó trả giá bằng một sai số lớn hơn. Ước lượng từ giá trị lớn nhất dùng thống kê đủ.

Các mô hình khác nhau cho cùng một dữ liệu có thể có những thống kê đủ khác nhau. Trung bình mẫu đủ cho kỳ vọng của phân phối chuẩn với phương sai đã biết, nhưng không đủ cho tâm của một phân phối Cauchy (@def:cauchy-law). Với tâm Cauchy, không cách làm gọn dữ liệu nào gọn hơn mẫu đã sắp xếp là đủ [@lehmann1998]. Mẫu đã sắp xếp đủ trong mọi mô hình như vậy (@exr:pest-order-sufficient).

::: pitfall pit:pest-sufficiency-model (Tính đủ chỉ đúng bên trong mô hình)
“Cặp $(\bar X_n, S_n^2)$ là đủ” là một phát biểu về mô hình chuẩn. Nếu dữ liệu có một giá trị ngoại lai, một độ lệch hoặc một đỉnh thứ hai, cặp này che giấu nó, và một phép kiểm tra mô hình cần toàn bộ dữ liệu. Chỉ làm gọn dữ liệu về một thống kê đủ sau khi bạn tin vào mô hình, và giữ dữ liệu thô cho những phép kiểm tra của @pit:pest-model-assumption.
:::

::: check chk:pest-sufficiency
1. Cho $X_1, X_2$ có phân phối Bernoulli với tham số $p$. Chứng minh rằng riêng $X_1$ không đủ: tìm $P_p(X = (1, 0) \mid X_1 = 1)$.
2. Dùng định lý phân tích nhân tử để tìm một thống kê đủ cho mô hình hình học $P_p(X = k) = (1 - p)^{k-1}p$.
3. Với một mẫu chuẩn có $\mu$ đã biết, tìm một thống kê đủ cho $\sigma^2$ có một thành phần.
:::
