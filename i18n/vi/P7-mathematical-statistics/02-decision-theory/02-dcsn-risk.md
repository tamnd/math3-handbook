---
title: "Tổn thất và rủi ro"
source: content/P7-mathematical-statistics/02-decision-theory/02-dcsn-risk.md
source_hash: "815366c7"
translator: agent
reviewed_by: ""
---

Trong một bài toán ước lượng cũng như trong một kiểm định, một người nhìn dữ liệu rồi làm một việc gì đó, và cái giá phải trả phụ thuộc vào phân phối đúng.

## Bài toán và các quy tắc của nó

::: definition def:dcsn-problem (Bài toán quyết định và quy tắc quyết định)
Một **bài toán quyết định thống kê** gồm ba phần:

1. một [[statistical-model|mô hình]] $\{P_\theta : \theta \in \Theta\}$ trên một tập con Borel $\mathcal{X}$ của một không gian Euclid;
2. một tập con Borel khác rỗng $A$ của một không gian Euclid, gọi là *tập các hành động*;
3. một [[loss-function|hàm tổn thất]] $L \colon \Theta \times A \to [0, \infty)$ sao cho $a \mapsto L(\theta, a)$ đo được với mỗi $\theta$.

Một **quy tắc quyết định** là một ánh xạ đo được $\delta \colon \mathcal{X} \to A$. Một **quy tắc quyết định ngẫu nhiên hóa** là một [[probability-kernel|hạch xác suất]] $\delta(x, da)$ từ $\mathcal{X}$ đến $A$.
:::

Người dùng một quy tắc ngẫu nhiên hóa nhìn thấy $x$, rồi rút một hành động từ phân phối $\delta(x, \cdot)$. Quy tắc quyết định là trường hợp riêng trong đó $\delta(x, \cdot)$ là khối lượng điểm tại $\delta(x)$. Từ “quy tắc” chỉ cả hai loại, và một quy tắc không cần rút ngẫu nhiên được gọi là *không ngẫu nhiên hóa*.

::: definition def:dcsn-risk (Hàm rủi ro)
**Hàm rủi ro** của một quy tắc $\delta$ là
$$ R(\theta, \delta) = E_\theta L(\theta, \delta(X)) = \int_{\mathcal{X}} \int_A L(\theta, a) \, \delta(x, da) \, P_\theta(dx) , \quad \theta \in \Theta , $$ {#eq:dcsn-risk}
với giá trị trong $[0, \infty]$.
:::

Để ước lượng một tham số trong $\mathbb{R}^k$, ta lấy $A = \mathbb{R}^k$. Với tổn thất bình phương $L(\theta, a) = \lvert a - \theta \rvert^2$, rủi ro là [[mean-squared-error|sai số bình phương trung bình]]. Với một kiểm định $\Theta_0$ đối với $\Theta_1 = \Theta \setminus \Theta_0$, ta lấy $A = \{0, 1\}$, trong đó $1$ nghĩa là ta bác bỏ $\Theta_0$, và cho tổn thất bằng $1$ nếu quyết định sai và $0$ nếu quyết định đúng. Khi đó một quy tắc là một hàm $\phi(x) = \delta(x, \{1\})$, tức xác suất ta bác bỏ sau khi nhìn thấy $x$. Đây là một [[randomized-test|kiểm định ngẫu nhiên hóa]], và
$$ \begin{aligned} R(\theta, \phi) &= E_\theta \, \phi(X) \ \text{ với } \theta \in \Theta_0 , \\ R(\theta, \phi) &= 1 - E_\theta \, \phi(X) \ \text{ với } \theta \in \Theta_1 . \end{aligned} $$ {#eq:dcsn-test-risk}

::: definition def:dcsn-admissible (Quy tắc tốt hơn hẳn và quy tắc chấp nhận được)
Một quy tắc $\delta'$ *tốt hơn hẳn* quy tắc $\delta$ nếu $R(\theta, \delta') \le R(\theta, \delta)$ với mọi $\theta \in \Theta$, và bất đẳng thức là ngặt với ít nhất một $\theta$. Một **quy tắc chấp nhận được** là một quy tắc mà không quy tắc nào, ngẫu nhiên hóa hay không, tốt hơn hẳn nó. Các quy tắc khác được gọi là *không chấp nhận được*.
:::

Một quy tắc chấp nhận được có thể vô dụng. Cho $X$ có phân phối $N(\theta, 1)$ với $\theta \in \mathbb{R}$, và cho tổn thất là sai số bình phương. Quy tắc hằng $\delta = 3$ bỏ qua dữ liệu. Giả sử một quy tắc $\delta'$ có $R(\theta, \delta') \le R(\theta, 3)$ với mọi $\theta$. Tại $\theta = 3$ ta được $R(3, \delta') = 0$, nên $\delta'(X) = 3$ hầu chắc chắn dưới $P_3$. Mọi phân phối $N(\theta, 1)$ có cùng các tập không đáng kể. Do đó $\delta'(X) = 3$ hầu chắc chắn dưới mỗi $P_\theta$, và $\delta'$ không tốt hơn hẳn.

## Tổn thất lồi không cần rút ngẫu nhiên

P2 chứng minh @thm:pest-rao-blackwell cho biến thực và tổn thất bình phương. Kết quả này đúng cho vectơ và cho mọi tổn thất lồi. Ta cần bất đẳng thức Jensen cho một hàm chỉ xác định trên một tập lồi.

::: lemma lem:dcsn-jensen (Bất đẳng thức Jensen cho vectơ) {lean="none: Mathlib có ConvexOn.map_integral_le, cho một hàm liên tục trên một tập lồi đóng"}
Cho $A \subseteq \mathbb{R}^k$ là một tập Borel lồi, và cho $Z$ là một vectơ ngẫu nhiên có giá trị trong $A$ với $\mathbb{E} \lvert Z \rvert < \infty$.

1. Trung bình $m = \mathbb{E} Z$ thuộc $A$.
2. Nếu $\phi \colon A \to [0, \infty)$ đo được và lồi thì $\phi(m) \le \mathbb{E} \, \phi(Z)$.
3. Nếu $\phi$ lồi ngặt và $\phi(m) = \mathbb{E} \, \phi(Z) < \infty$ thì $Z = m$ hầu chắc chắn.
:::

::: proof
Gọi $H$ là một không gian con afin của $\mathbb{R}^k$ có số chiều nhỏ nhất với $\mathbb{P}(Z \in H) = 1$. Một phương trình tuyến tính đúng cho $Z$ hầu chắc chắn thì đúng cho trung bình của nó, nên $m \in H$. Nếu $H$ là một điểm thì $Z = m$ hầu chắc chắn, và cả ba khẳng định đều đúng. Giả sử $\dim H = r \ge 1$. Tập $C = A \cap H$ là lồi, và $\mathbb{P}(Z \in C) = 1$. Theo cách chọn $H$, không có không gian con afin nào nhỏ hơn chứa $C$. Vậy $C$ chứa $r + 1$ điểm sinh ra $H$, và do đó chứa một đơn hình. Suy ra phần trong $C^\circ$ của $C$ trong $H$ khác rỗng.

*Trung bình thuộc $C^\circ$.* Giả sử không phải vậy. Các tập $C^\circ$ và $\{m\}$ lồi và rời nhau, và $C^\circ$ mở trong $H$. Theo @thm:hahn-separation-open có một hàm tuyến tính $\ell$ trên không gian $H - m$ với $\ell(z - m) < 0$ với mọi $z \in C^\circ$. Mỗi điểm $z \in C$ là giới hạn của các điểm của $C^\circ$, nằm trên đoạn thẳng từ $z$ đến một điểm của $C^\circ$. Vậy $\ell(z - m) \le 0$ trên $C$. Biến $\ell(Z - m)$ không vượt quá $0$ và có trung bình $0$, nên nó bằng $0$ hầu chắc chắn. Khi đó $Z$ thuộc không gian con nhỏ hơn $\{z \in H : \ell(z - m) = 0\}$ hầu chắc chắn, trái với cách chọn $H$. Điều này chứng minh $m \in C^\circ \subseteq A$.

*Một hàm afin nằm dưới $\phi$.* Xét tập lồi $G = \{(z, s) : z \in C, \, s \ge \phi(z)\}$ trong $H \times \mathbb{R}$. Trên đơn hình ở trên, $\phi$ không vượt quá giá trị lớn nhất $M$ tại các đỉnh. Vậy $G$ chứa một tập mở, gồm các điểm $(z, s)$ với $z$ trong phần trong của đơn hình và $s > M$. Điểm $(m, \phi(m))$ không nằm trong phần trong của $G$, vì $(m, s) \notin G$ với $s < \phi(m)$. Như trên, @thm:hahn-separation-open cho một hàm tuyến tính $\ell$ trên $H - m$ và một số $b$, không đồng thời bằng $0$, với
$$ \ell(z - m) + b \, (s - \phi(m)) \le 0 \qquad \text{với mọi } (z, s) \in G . $$
Ở đây $s$ có thể lớn tùy ý, nên $b \le 0$. Nếu $b = 0$ thì $\ell(z - m) \le 0$ trên $C$, mà $C$ chứa một hình cầu của $H$ quanh $m$, nên $\ell$ cũng bằng $0$. Điều này bị loại trừ, nên $b < 0$. Chia cho $\lvert b \rvert$ và lấy $s = \phi(z)$. Với $\ell' = \ell/\lvert b \rvert$, ta có
$$ \phi(z) \ge \phi(m) + \ell'(z - m) \qquad \text{với mọi } z \in C . $$ {#eq:dcsn-support}
Đặt $z = Z$ và lấy trung bình: $\mathbb{E} \, \phi(Z) \ge \phi(m)$.

*Dấu bằng.* Cho $\phi$ lồi ngặt, và cho $z \in C$ với $z \ne m$. Theo @eq:dcsn-support tại trung điểm, $\phi(m) + \frac12 \ell'(z - m) \le \phi(\frac{z + m}{2}) < \frac12 \phi(z) + \frac12 \phi(m)$. Vậy bất đẳng thức trong @eq:dcsn-support là ngặt với $z \ne m$. Nếu hai vế có cùng một trung bình hữu hạn khi $z = Z$ thì $Z = m$ hầu chắc chắn.
:::

::: theorem thm:dcsn-rao-blackwell (Định lý Rao-Blackwell cho tổn thất lồi) {lean="none: Mathlib không có quy tắc quyết định là trung bình của một hạch"}
Cho tập các hành động $A \subseteq \mathbb{R}^k$ là lồi, và cho $a \mapsto L(\theta, a)$ lồi với mỗi $\theta$.

1. Cho $\delta$ là một quy tắc ngẫu nhiên hóa với $\int \int \lvert a \rvert \, \delta(x, da) \, P_\theta(dx) < \infty$ với mỗi $\theta$. Cố định $a_0 \in A$. Đặt $\bar\delta(x) = \int a \, \delta(x, da)$ ở những nơi $\int \lvert a \rvert \, \delta(x, da) < \infty$, và $\bar\delta(x) = a_0$ ở những nơi khác. Khi đó $\bar\delta$ là một quy tắc không ngẫu nhiên hóa, và $R(\theta, \bar\delta) \le R(\theta, \delta)$ với mọi $\theta$.
2. Cho $T$ là một [[sufficient-statistic|thống kê đủ]], và cho $\delta$ là một quy tắc không ngẫu nhiên hóa với $E_\theta \lvert \delta(X) \rvert < \infty$ với mỗi $\theta$. Khi đó có một hàm đo được $\eta \colon \mathcal{T} \to A$ với $\eta(T) = E_\theta(\delta(X) \mid T)$ $P_\theta$-hầu chắc chắn với mỗi $\theta$, và $R(\theta, \eta(T)) \le R(\theta, \delta)$ với mọi $\theta$.
3. Trong phần 2, cho $L(\theta, \cdot)$ lồi ngặt và $R(\theta, \delta) < \infty$ tại một $\theta$. Nếu $R(\theta, \eta(T)) = R(\theta, \delta)$ thì $\delta(X) = \eta(T)$ $P_\theta$-hầu chắc chắn.
:::

::: proof
*Phần 1.* Hàm $x \mapsto \int \lvert a \rvert \, \delta(x, da)$ đo được, và $\bar\delta$ cũng vậy. Theo @lem:dcsn-jensen, $\bar\delta(x) \in A$ với mọi $x$. Tập mà trên đó ta tự đặt $\bar\delta(x) = a_0$ là không đáng kể đối với mỗi $P_\theta$. Với mọi $x$ khác, bổ đề cho $L(\theta, \bar\delta(x)) \le \int L(\theta, a) \, \delta(x, da)$. Lấy tích phân đối với $P_\theta$.

*Phần 2.* Gọi $\kappa$ là hạch của @def:smod-sufficient, như nhau với mọi $\theta$. Đặt $\kappa_\delta(t, B) = \kappa(t, \delta^{-1}(B))$. Đây là một phân phối có điều kiện chính quy của $\delta(X)$ khi biết $T$ dưới mỗi $P_\theta$. Theo @thm:cexp-disintegration cho các hàm $\lvert a \rvert$ và $L(\theta, a)$ của $a = \delta(X)$,
$$ \begin{aligned} E_\theta \lvert \delta(X) \rvert &= \int \int \lvert a \rvert \, \kappa_\delta(t, da) \, P_\theta^T(dt) , \\ R(\theta, \delta) &= \int \int L(\theta, a) \, \kappa_\delta(t, da) \, P_\theta^T(dt) . \end{aligned} $$ {#eq:dcsn-rb-proof}
Vậy $\kappa_\delta$ là một quy tắc ngẫu nhiên hóa cho bài toán với dữ liệu $T$, và nó có cùng rủi ro với $\delta$. Gọi $\eta$ là trung bình của nó như trong phần 1, với chứng minh dùng được cho dữ liệu trong một không gian đo được bất kỳ. Điều này cho bất đẳng thức giữa các rủi ro. Với mỗi tọa độ, @thm:cexp-disintegration nói rằng $\eta(T)$ là một phiên bản của $E_\theta(\delta(X) \mid T)$.

*Phần 3.* Nếu hai rủi ro bằng nhau và hữu hạn thì $\int L(\theta, a) \, \kappa_\delta(t, da) - L(\theta, \eta(t))$ là một hàm của $t$ có giá trị $\ge 0$ và có tích phân $0$ đối với $P_\theta^T$. Vậy nó bằng $0$ với hầu mọi $t$. Theo phần 3 của bổ đề, $\kappa_\delta(t, \cdot)$ là khối lượng điểm tại $\eta(t)$ với những $t$ này. Khi đó $P_\theta(\delta(X) \ne \eta(T)) = \int \kappa_\delta(t, A \setminus \{\eta(t)\}) \, P_\theta^T(dt) = 0$.
:::

Đây là [[rao-blackwell-theorem|định lý Rao-Blackwell]] ở dạng tổng quát. Cho tổn thất lồi ngặt. Nếu rủi ro của $\delta$ hữu hạn tại $\theta$ và $\delta(X)$ không phải hầu chắc chắn là một hàm của $T$ dưới $P_\theta$, thì rủi ro của $\eta(T)$ tại $\theta$ này nhỏ hơn ngặt.

Tính lồi là cần thiết. Cho phân phối duy nhất là phân phối của $X = \pm 1$, mỗi giá trị có xác suất $\frac12$, và cho tổn thất bằng $0$ khi $\lvert a \rvert \ge 1$ và bằng $1$ trong các trường hợp khác. Quy tắc $X$ có rủi ro $0$. Ở đây một thống kê hằng là đủ, và trung bình $\eta = 0$ có rủi ro $1$.

## Mọi tổn thất: chỉ cần thống kê đủ

::: proposition prop:dcsn-sufficient-rules (Các quy tắc chỉ dùng $T$) {lean="none: Mathlib không có thống kê đủ"}
Cho $T$ là một thống kê đủ với hạch $\kappa$, và cho $\delta$ là một quy tắc với một tổn thất bất kỳ. Khi đó
$$ \delta'(t, B) = \int_{\mathcal{X}} \delta(x, B) \, \kappa(t, dx) $$ {#eq:dcsn-delta-prime}
là một quy tắc ngẫu nhiên hóa chỉ dùng $t = T(x)$, và $R(\theta, \delta') = R(\theta, \delta)$ với mọi $\theta \in \Theta$.
:::

::: proof
Với mỗi $B$, hàm $t \mapsto \delta'(t, B)$ đo được, và $\delta'(t, \cdot)$ là một độ đo xác suất trên $A$. Vậy $\delta'$ là một hạch. Với một hàm chỉ thị, rồi với mỗi hàm đo được $f \ge 0$ trên $A$, @eq:dcsn-delta-prime cho $\int f(a) \, \delta'(t, da) = \int \int f(a) \, \delta(x, da) \, \kappa(t, dx)$. Lấy $f = L(\theta, \cdot)$ và lấy tích phân theo $t$. Theo @thm:cexp-disintegration,
$$ R(\theta, \delta') = \int \int \Big( \int L(\theta, a) \, \delta(x, da) \Big) \kappa(t, dx) \, P_\theta^T(dt) = R(\theta, \delta) . $$
:::

Ta có thể thực hiện $\delta'$ nhờ @prop:smod-simulate: từ $T(X)$ và một số ngẫu nhiên, tạo dữ liệu mới $X'$ có phân phối $P_\theta$, rồi áp dụng $\delta$ cho $X'$. Vậy trong mọi bài toán quyết định, ta có thể thay dữ liệu bằng một thống kê đủ.

::: check chk:dcsn-risk
1. Gọi $X$ là số mặt ngửa trong $n$ lần tung, và cho một kiểm định $p \le \frac12$ đối với $p > \frac12$ bác bỏ khi $X = n$. Viết hàm rủi ro của nó với tổn thất $0$ hoặc $1$.
2. Với $n$ lần tung, cho $\delta$ là kết quả của lần tung đầu tiên, $1$ hoặc $0$, dùng làm ước lượng của $p$. Phần 2 của @thm:dcsn-rao-blackwell cho quy tắc nào với $T = X$, số mặt ngửa? So sánh các rủi ro với tổn thất bình phương.
3. Một quy tắc có rủi ro hữu hạn với mọi $\theta$ đối với tổn thất bình phương. Vì sao có thể áp dụng @thm:dcsn-rao-blackwell, phần 1, cho nó?
:::
