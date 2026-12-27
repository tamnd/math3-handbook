---
title: "Bổ đề Anderson"
source: content/P7-mathematical-statistics/12-convolution-theorem/04-cvlm-anderson.md
source_hash: "dd38b849"
translator: agent
reviewed_by: ""
---

Phân phối giới hạn của mọi ước lượng chính quy đều là $N(0, \Sigma)$ cộng thêm nhiễu. Có phải nhiễu luôn làm cho sai số xấu đi không? Đối với phương sai thì “có”. Đối với các tổn thất khác, ta cần một điều kiện về hàm tổn thất và một định lý về các tập lồi.

## Hàm tổn thất

::: definition def:cvlm-bowl (Hàm tổn thất hình bát)
Một hàm tổn thất $\ell \colon \mathbb{R}^m \to [0, \infty)$ cho sai số đã nhân với $\sqrt n$ là một **hàm tổn thất hình bát** (bowl-shaped loss) nếu với mọi $c \ge 0$, tập $\{x : \ell(x) \le c\}$ đóng, lồi và đối xứng quanh $0$. Tập này có thể rỗng.
:::

- Các hàm $\lvert x \rvert^2$, $\lvert x \rvert$ và $\mathbf{1}\{\lvert x \rvert > c\}$ với $c \ge 0$ có hình bát, và $\min \{\ell, K\}$ cũng vậy với $\ell$ có hình bát và $K > 0$. Các hàm $\mathbf{1}\{\lvert x \rvert > c\}$ và $\min \{\lvert x \rvert^2, K\}$ không lồi.
- Với $c > 0$, hàm $\mathbf{1}\{\lvert x \rvert \ge c\}$ không có hình bát, vì $\{\lvert x \rvert < c\}$ không đóng.

Một tập $\{\ell \le c\}$ khác rỗng chứa một điểm $x$, chứa $-x$ và do đó chứa $0$. Vậy $\ell(0)$ là giá trị nhỏ nhất. Vì các tập này đóng, $\ell$ *nửa liên tục dưới*: nếu $x_n \to x$, thì $\liminf \ell(x_n) \ge \ell(x)$. Với một hàm tổn thất như vậy, một giới hạn theo phân phối cho ta một bất đẳng thức một chiều:
$$ Y_n \Rightarrow Y \quad \text{kéo theo} \quad \liminf_{n \to \infty} E \, \ell(Y_n) \ge E \, \ell(Y) . $$ {#eq:cvlm-lsc}
Thật vậy, $E \, \ell(Y_n) = \int_0^\infty P(\ell(Y_n) > c) \, dc$. Tập $\{\ell > c\}$ mở, nên $\liminf P(\ell(Y_n) > c) \ge P(\ell(Y) > c)$ (@thm:wconv-portmanteau). Bây giờ ta dùng bổ đề Fatou. Ở đây và ở phần sau, các kỳ vọng có thể là $\infty$.

## Một bất đẳng thức tích phân

::: lemma lem:cvlm-prekopa-leindler (Prékopa và Leindler) {lean="none: không có trong Mathlib"}
Cho $0 < \lambda < 1$, và cho $f, g, q \colon \mathbb{R}^d \to [0, \infty]$ là các hàm Borel thỏa mãn
$$ q \big( (1 - \lambda) x + \lambda y \big) \ge f(x)^{1 - \lambda} g(y)^\lambda \qquad \text{với mọi } x, y . $$ {#eq:cvlm-pl-condition}
Khi đó
$$ \int q \, dx \ge \Big( \int f \, dx \Big)^{1 - \lambda} \Big( \int g \, dx \Big)^\lambda . $$ {#eq:cvlm-pl}
Ở đây $0 \cdot \infty = 0$.
:::

::: proof
Ta viết $\lvert C \rvert$ cho độ đo Lebesgue của một tập $C$.

*Các tập trên đường thẳng.* Cho $C, D \subset \mathbb{R}$ compact và khác rỗng. Khi đó $\lvert C + D \rvert \ge \lvert C \rvert + \lvert D \rvert$. Các phép dịch chuyển của $C$ và $D$ không làm thay đổi các độ đo, nên ta có thể giả sử $\max C = 0 = \min D$. Khi đó $C + D$ chứa $C$ và $D$, và hai tập này chỉ có điểm chung là $0$.

*Số chiều 1, hàm bị chặn.* Nếu $\int f$ hoặc $\int g$ bằng $0$, thì không có gì phải chứng minh. Nếu cả hai khác $0$, gọi $F$ và $G$ là supremum của $f$ và của $g$, và giả sử $F, G < \infty$. Ta chia $f$ cho $F$, chia $g$ cho $G$ và chia $q$ cho $F^{1 - \lambda} G^\lambda$. Khi đó @eq:cvlm-pl-condition vẫn đúng, và hai vế của @eq:cvlm-pl có cùng một thừa số. Vậy ta có thể giả sử $F = G = 1$. Với $0 < t < 1$, các tập $\{f > t\}$ và $\{g > t\}$ khác rỗng. Nếu $f(x) > t$ và $g(y) > t$, thì $q((1 - \lambda) x + \lambda y) > t$. Vậy với mọi tập compact khác rỗng $C \subseteq \{f > t\}$ và $D \subseteq \{g > t\}$
$$ \lvert \{q > t\} \rvert \ge \lvert (1 - \lambda) C + \lambda D \rvert \ge (1 - \lambda) \lvert C \rvert + \lambda \lvert D \rvert . $$
Độ đo Lebesgue của một tập Borel là supremum của độ đo các tập con compact của nó. Vậy $\lvert \{q > t\} \rvert \ge (1 - \lambda) \lvert \{f > t\} \rvert + \lambda \lvert \{g > t\} \rvert$. Ta lấy tích phân theo $t \in (0, 1)$. Vì $f, g \le 1$,
$$ \int q \ge (1 - \lambda) \int f + \lambda \int g \ge \Big( \int f \Big)^{1 - \lambda} \Big( \int g \Big)^\lambda , $$
trong đó bước cuối là bất đẳng thức giữa trung bình cộng và trung bình nhân có trọng số.

*Số chiều 1, mọi hàm.* Các hàm $\min \{f, K\}$ và $\min \{g, K\}$ thỏa mãn @eq:cvlm-pl-condition với cùng một hàm $q$. Cho $K \to \infty$ và dùng định lý hội tụ đơn điệu.

*Số chiều cao hơn.* Giả sử bổ đề đúng với số chiều $d - 1$, và viết các điểm của $\mathbb{R}^d$ dưới dạng $(x, r)$ với $r \in \mathbb{R}$. Đặt $\bar f(r) = \int f(x, r) \, dx$, và định nghĩa $\bar g$ và $\bar q$ theo cùng cách đó. Đây là các hàm Borel (@thm:fub-tonelli). Cố định $r_0, r_1$ và $r = (1 - \lambda) r_0 + \lambda r_1$. Các hàm $f(\cdot, r_0)$, $g(\cdot, r_1)$ và $q(\cdot, r)$ thỏa mãn điều kiện với số chiều $d - 1$, nên $\bar q(r) \ge \bar f(r_0)^{1 - \lambda} \bar g(r_1)^\lambda$. Đây là điều kiện cho $\bar f, \bar g, \bar q$ trên đường thẳng. Trường hợp số chiều 1 cho ta @eq:cvlm-pl.
:::

@fig:cvlm-prekopa cho thấy một trường hợp trên đường thẳng.

::: figure fig:cvlm-prekopa {fig=p7-cvlm-prekopa width=0.8}
Hai mật độ $f$ (nét liền) và $g$ (nét đứt) trên đường thẳng, và hàm $q$ nhỏ nhất (đường đậm có màu) thỏa mãn @eq:cvlm-pl-condition với $\lambda = \frac12$. Tại điểm $z$, giá trị của hàm này là giá trị lớn nhất của $\sqrt{f(x) g(y)}$ trên mọi cặp có $\frac{x + y}{2} = z$. Diện tích dưới $q$ là $1.19$, và bổ đề nói rằng diện tích này ít nhất là $1$.
:::

## Bổ đề

Kết quả tiếp theo là **bổ đề Anderson**.

::: lemma lem:cvlm-anderson (Anderson) {lean="none: không có trong Mathlib"}
Cho $Z$ có phân phối $N(0, \Sigma)$ trên $\mathbb{R}^m$, trong đó $\Sigma$ có thể suy biến.

1. Cho $C \subseteq \mathbb{R}^m$ đóng, lồi và đối xứng quanh $0$. Khi đó với mọi $\theta \in \mathbb{R}^m$
$$ P(Z + \theta \in C) \le P(Z \in C) . $$ {#eq:cvlm-anderson}
2. Cho $\ell$ có hình bát, và cho $W$ là một vectơ ngẫu nhiên độc lập với $Z$. Khi đó
$$ E \, \ell(Z + W) \ge E \, \ell(Z) . $$ {#eq:cvlm-noise}
:::

::: proof
*Phần 1.* Viết $Z = A U$ với $U$ có phân phối chuẩn tắc trên $\mathbb{R}^m$ và $A A^{\mathsf T} = \Sigma$. Gọi $p(x)$ là mật độ của $U$, tức một hằng số nhân với $e^{-\lvert x \rvert^2/2}$, và đặt
$$ \begin{aligned} f(x) &= p(x) \mathbf{1} \{A x + \theta \in C\} , \\ g(x) &= p(x) \mathbf{1} \{A x - \theta \in C\} , \\ q(x) &= p(x) \mathbf{1} \{A x \in C\} . \end{aligned} $$
Ta kiểm tra @eq:cvlm-pl-condition với $\lambda = \frac12$. Nếu $f(x) g(y) \ne 0$, thì $A x + \theta$ và $A y - \theta$ thuộc $C$, và trung điểm $A \frac{x + y}{2}$ của chúng cũng vậy. Ngoài ra $\lvert \frac{x + y}{2} \rvert^2 \le \frac12 \lvert x \rvert^2 + \frac12 \lvert y \rvert^2$, nên $p(\frac{x + y}{2}) \ge \sqrt{p(x) p(y)}$. Điều kiện này đúng, và @eq:cvlm-pl cho
$$ P(Z \in C) \ge \sqrt{P(Z + \theta \in C) \, P(Z - \theta \in C)} . $$
Tập $C$ đối xứng và $- Z$ có cùng phân phối với $Z$, nên hai xác suất ở vế phải bằng nhau.

*Phần 2.* Với mỗi $c \ge 0$, áp dụng phần 1 cho tập $\{\ell \le c\}$ và một giá trị cố định của $W$, rồi lấy kỳ vọng theo $W$. Ta được $P(\ell(Z + W) > c) \ge P(\ell(Z) > c)$. Lấy tích phân theo $c \in (0, \infty)$.
:::

Trên đường thẳng, ta có thể so sánh trực tiếp hai tích phân (@exr:cvlm-interval-lean).

::: example ex:cvlm-interval (Một khoảng và ba hàm tổn thất)
Cho $Z \sim N(0, 1)$ và $C = [-1, 1]$. Khối lượng của $C$ dưới $N(\theta, 1)$ là $\Phi(1 - \theta) - \Phi(-1 - \theta)$. Với $\theta = 0, 1, 2$, khối lượng này là $0.683$, $0.477$ và $0.157$. @fig:cvlm-anderson minh họa một tập trong mặt phẳng.

Với các hàm tổn thất $x^2$, $\lvert x \rvert$ và $\mathbf{1}\{\lvert x \rvert > 1\}$, tổn thất kỳ vọng của $Z$ là $1$, $\sqrt{2/\pi} = 0.798$ và $0.317$. Trong giới hạn, không ước lượng chính quy nào cho kỳ vọng của phân phối chuẩn có phương sai 1 có tổn thất kỳ vọng nhỏ hơn.
:::

::: figure fig:cvlm-anderson {fig=p7-cvlm-anderson width=0.98 panels=2}
Các đường mức của một mật độ chuẩn trong mặt phẳng (màu xám), và một tập lồi đối xứng $C$. (a) Tập ở vị trí ban đầu có khối lượng $0.662$. (b) Tập đã dời theo vectơ $- \theta$. Khối lượng của tập này, $0.343$, là xác suất của $Z + \theta \in C$.
:::

Cho $T_n$ chính quy như trong @thm:cvlm-convolution, nên $L$ là phân phối của $Z + R$ với $Z \sim N(0, \Sigma)$ và $R$ độc lập với $Z$. Theo @eq:cvlm-lsc và @eq:cvlm-noise, với mọi $\ell$ có hình bát và mọi $h$,
$$ \liminf_{n \to \infty} E_{n,h} \, \ell \big( \sqrt n \, ( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) ) \big) \ge E \, \ell(Z) . $$ {#eq:cvlm-regular-loss}
Vậy trong các ước lượng chính quy, $N(0, \Sigma)$ là phân phối giới hạn tốt nhất đồng thời cho mọi hàm tổn thất hình bát.

::: check chk:cvlm-anderson
1. Hàm $\ell(x) = \lvert x_1 \rvert + \mathbf{1}\{x_2 \ne 0\}$ có hình bát trên $\mathbb{R}^2$ không?
2. Cho $Z \sim N(0, 1)$ và $W = \pm 1$ với các xác suất $\frac12$. So sánh $P(\lvert Z + W \rvert \le 1)$ và $P(\lvert Z \rvert \le 1)$.
3. Bước nào trong chứng minh của phần 1 không còn đúng với $C = [0, 2]$?
:::
