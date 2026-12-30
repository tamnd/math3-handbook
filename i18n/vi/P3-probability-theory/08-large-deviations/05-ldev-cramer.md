---
title: Định lý Cramér
source: content/P3-probability-theory/08-large-deviations/05-ldev-cramer.md
source_hash: "28cff580"
translator: agent
reviewed_by: ""
---

Cận trên của @thm:ldev-upper có một cận dưới tương ứng, và hai cận cùng nói rằng $\frac1n \log \mathbb{P}(S_n/n \in A)$ dần tới $-\inf_A I$ với các tập $A$ đủ tốt. Mục này chứng minh điều đó bằng phép nghiêng, trước hết cho đồng xu, rồi cho mọi phân phối có hàm sinh mômen hữu hạn.

## Cận dưới cho một đồng xu

Quay lại @eq:ldev-coin-tilt, với $\theta = \log 1.5$ và $I = I(0.6)$. Cố định $\delta > 0$, và chỉ xét cửa sổ $0.6n \le S_n < (0.6 + \delta) n$. Trên đó
$$ W = e^{-\theta S_n + n\Lambda(\theta)} = e^{-nI} \, e^{-\theta (S_n - 0.6n)} \ge e^{-nI} \, e^{-\theta\delta n} , $$
và do đó
$$ \mathbb{P}(S_n \ge 0.6n) \ge e^{-n(I + \theta\delta)} \, \mathbb{P}_\theta\big(0.6n \le S_n < (0.6 + \delta) n\big) . $$ {#eq:ldev-window}
Dưới $\mathbb{P}_\theta$, các lần tung có kỳ vọng $0.6$ và phương sai $0.24$. Theo định lý giới hạn trung tâm (@thm:chf-clt), xác suất của cửa sổ dần tới $\frac12$: đó là xác suất để $(S_n - 0.6n)/\sqrt{0.24 n}$ nằm trong $[0, \delta\sqrt{n/0.24})$. Với $\delta = 0.05$, chương trình Go cho $0.36383$ tại $n = 100$ và $0.51308$ tại $n = 1000$. Lấy $\frac1n \log$ của @eq:ldev-window:
$$ \liminf_{n \to \infty} \frac1n \log \mathbb{P}(S_n \ge 0.6n) \ge -I - \theta\delta . $$
Điều này đúng với mỗi $\delta > 0$, nên vế trái ít nhất bằng $-I$, và @eq:ldev-coin-limit lại được suy ra mà không cần đếm.

@fig:ldev-proof minh họa ý tưởng. Phân phối cân đối tại một điểm $k$ bằng phân phối nghiêng tại $k$ nhân với trọng số $W(k)$. Gần $k = 60$, phân phối nghiêng lớn, và trọng số bằng $e^{-nI}$ sai khác thừa số $e^{-\theta(k - 60)}$, thừa số này gần $1$ trong một cửa sổ hẹp.

::: figure fig:ldev-proof {fig=p3-ldev-proof width=1.0 panels=2}
Cận dưới bằng phép nghiêng, với $n = 100$ lần tung và $x = 0.6$. (a) Phân phối của $S_n$ dưới đồng xu cân đối (các chấm) và dưới đồng xu nghiêng có xác suất ra mặt ngửa $0.6$ (các vòng tròn); cửa sổ tô bóng $60 \le k < 65$ chứa khối lượng $0.364$ của phân phối nghiêng. (b) Trên thang $\log_{10}$, phân phối cân đối (các chấm) là tổng của phân phối nghiêng (các vòng tròn) và trọng số $\log_{10} W(k)$ (đường liền), trọng số này bằng $-nI(0.6)/\log 10 = -0.874$ tại $k = 60$.
:::

## Nguyên lý độ lệch lớn

Các điểm đơn lẻ quá nhỏ cho một phát biểu tổng quát: nếu $X$ có hàm mật độ, thì $\mathbb{P}(S_n/n = x) = 0$ với mỗi $x$. Vì vậy phát biểu dùng các tập đóng cho cận trên và các tập mở cho cận dưới.

::: definition def:ldev-ldp (Nguyên lý độ lệch lớn)
Cho $I : \mathbb{R} \to [0, \infty]$ nửa liên tục dưới. Các độ đo xác suất $\nu_1, \nu_2, \ldots$ trên $\mathbb{R}$ thỏa mãn **nguyên lý độ lệch lớn** với hàm tốc độ $I$ nếu
$$ \begin{gathered} \limsup_{n \to \infty} \frac1n \log \nu_n(F) \le -\inf_{x \in F} I(x) \quad \text{với mỗi tập đóng } F , \\ \liminf_{n \to \infty} \frac1n \log \nu_n(G) \ge -\inf_{x \in G} I(x) \quad \text{với mỗi tập mở } G . \end{gathered} $$
Cùng định nghĩa đó áp dụng cho các độ đo xác suất trên một không gian mêtric, chẳng hạn tập các phân phối trên một tập hữu hạn trong @sec:ldev-sanov.
:::

::: lean def:ldev-ldp
:::

Nếu $A$ là một tập với $\inf_{\bar A} I = \inf_{A^\circ} I$, trong đó $\bar A$ là bao đóng và $A^\circ$ là phần trong, thì hai cận gặp nhau, và $\frac1n \log \nu_n(A) \to -\inf_A I$. Một khoảng $[x, \infty)$ với $x$ lớn hơn kỳ vọng và $I$ liên tục tại $x$ là một tập như vậy.

## Định lý và chứng minh

::: theorem thm:ldev-cramer (Định lý Cramér)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên thực độc lập cùng phân phối với hàm sinh tích lũy $\Lambda$ hữu hạn trên toàn bộ $\mathbb{R}$, kỳ vọng $m$ và hàm tốc độ $I$. Đặt $S_n = X_1 + \cdots + X_n$.

1. Các phân phối của $S_n / n$ thỏa mãn nguyên lý độ lệch lớn với hàm tốc độ $I$.
2. Với mỗi $x \ge m$ có $\mathbb{P}(X_1 \ge x) > 0$, ta có $\frac1n \log \mathbb{P}(S_n \ge nx) \to -I(x)$.
:::

::: lean thm:ldev-cramer
:::

Đây là **định lý Cramér**. Chứng minh có năm bước. Ký hiệu $r$ và $s$ là giá trị nhỏ nhất và giá trị lớn nhất của $X_1$ theo nghĩa cận dưới cốt yếu và cận trên cốt yếu: $\mathbb{P}(r \le X_1 \le s) = 1$, và $\mathbb{P}(X_1 \ge a) > 0$ với mỗi $a < s$ và $\mathbb{P}(X_1 \le b) > 0$ với mỗi $b > r$. Chúng có thể vô hạn. Nếu $X_1$ là hằng số, thì $S_n/n = m$ và $I$ bằng $0$ tại $m$ và bằng $\infty$ ở mọi điểm khác, và cả hai phần đều hiển nhiên. Vậy ta giả sử $r < s$.

::: proof
Bước 1, cận trên. Phần 3 của @thm:ldev-upper cho $\frac1n \log \mathbb{P}(S_n/n \in F) \le \frac1n \log 2 - I(F)$, và $\frac1n \log 2 \to 0$.

Bước 2, một phép quy về. Cho $G$ mở. Với mỗi $x \in G$ có một $\delta > 0$ với $(x - \delta, x + \delta) \subseteq G$. Vậy chỉ cần chứng minh, với mỗi $x$ có $I(x) < \infty$ và mỗi $\delta > 0$,
$$ \liminf_{n \to \infty} \frac1n \log \mathbb{P}\big(\lvert S_n/n - x \rvert < \delta\big) \ge -I(x) , $$ {#eq:ldev-local-lower}
rồi lấy supremum của $-I(x)$ theo $x \in G$.

Bước 3, các điểm có $I(x) < \infty$ nằm trong $[r, s]$. Cho $x > s$. Vì $X_1 \le s$, ta có $\Lambda(\theta) \le \theta s$ với $\theta \ge 0$, nên $\theta x - \Lambda(\theta) \ge \theta (x - s) \to \infty$ khi $\theta \to \infty$, và $I(x) = \infty$. Trường hợp $x < r$ tương tự.

Bước 4, các điểm $x$ với $r < x < s$. Đặt $g(\theta) = \theta x - \Lambda(\theta)$, hàm này lõm và khả vi trên $\mathbb{R}$ theo @prop:ldev-convex. Chọn $a$ với $x < a < s$. Khi đó $\mathbb{E}[e^{\theta X_1}] \ge e^{\theta a} \mathbb{P}(X_1 \ge a)$ với $\theta \ge 0$, nên
$$ g(\theta) \le \theta (x - a) - \log \mathbb{P}(X_1 \ge a) \to -\infty \qquad (\theta \to \infty) . $$
Tương tự, $g(\theta) \to -\infty$ khi $\theta \to -\infty$. Vậy hàm liên tục $g$ đạt cực đại tại một $\theta$ nào đó, tại đó $g'(\theta) = 0$, tức là $\Lambda'(\theta) = x$, và $I(x) = g(\theta)$. Nghiêng với $\theta$ này. Theo phần 3 của @prop:ldev-tilted-mean, với $A = \{\lvert S_n - nx \rvert < n\delta\}$,
$$ \mathbb{P}(A) = \mathbb{E}_\theta\big[ e^{-\theta S_n + n\Lambda(\theta)} \mathbf{1}_A \big] \ge e^{-n(\theta x - \Lambda(\theta)) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A) = e^{-n I(x) - n\lvert\theta\rvert\delta} \, \mathbb{P}_\theta(A) , $$
vì $-\theta S_n \ge -\theta n x - \lvert\theta\rvert n\delta$ trên $A$. Theo phần 2 của @prop:ldev-tilted-mean, dưới $\mathbb{P}_\theta$ các $X_i$ độc lập cùng phân phối với kỳ vọng $x$ và phương sai hữu hạn $\Lambda''(\theta)$. Theo luật yếu (@thm:weak-law), $\mathbb{P}_\theta(A) \to 1$. Vậy vế trái của @eq:ldev-local-lower ít nhất bằng $-I(x) - \lvert\theta\rvert\delta$. Xác suất của cửa sổ giảm khi $\delta$ giảm, nên cùng cận đó đúng với mỗi $\delta' > 0$ nhỏ hơn thay cho $\delta$ ở vế phải. Cho $\delta' \to 0$.

Bước 5, các đầu mút. Cho $s$ hữu hạn. Với $\theta \ge 0$, $\theta s - \Lambda(\theta) = -\log \mathbb{E}[e^{\theta(X_1 - s)}]$, và $e^{\theta(X_1 - s)}$ giảm tới $\mathbf{1}\{X_1 = s\}$ khi $\theta \to \infty$, với cận $1$. Theo định lý hội tụ bị trội và phần 3 của @prop:ldev-rate-properties (ở đây $s \ge m$), $I(s) = -\log \mathbb{P}(X_1 = s)$. Nếu giá trị này hữu hạn, thì
$$ \mathbb{P}\big(\lvert S_n/n - s \rvert < \delta\big) \ge \mathbb{P}(X_1 = \cdots = X_n = s) = e^{-n I(s)} , $$
điều này cho @eq:ldev-local-lower tại $x = s$. Điểm $r$ tương tự. Điều này chứng minh phần 1.

Với phần 2, cận trên là phần 1 của @thm:ldev-upper. Nếu $x < s$, thì $I$ hữu hạn trên $[m, s)$ theo Bước 4, và một hàm lồi liên tục bên trong một khoảng mà trên đó nó hữu hạn. Phần 1 với tập mở $G = (x, \infty)$ cho $\liminf \frac1n \log \mathbb{P}(S_n \ge nx) \ge -\inf_{y > x} I(y) = -I(x)$. Nếu $x = s$, thì $\mathbb{P}(S_n \ge ns) = \mathbb{P}(X_1 = s)^n = e^{-nI(s)}$ một cách chính xác.
:::

Vậy cận Chernoff là chặt về số mũ: không thể có tốc độ mũ nào tốt hơn. Chứng minh cũng gợi ra một hình ảnh. Với điều kiện $S_n/n$ nằm gần $x$, các số hạng hành xử như một mẫu từ phân phối nghiêng $\mu_\theta$, phân phối rẻ nhất có kỳ vọng $x$. @sec:ldev-sanov làm điều này chính xác cho các phân phối hữu hạn.

Định lý đúng mà không cần điều kiện nào trên $\Lambda$ [@dembozeitouni1998, Theorem 2.2.3]. Khi $D_\Lambda \ne \mathbb{R}$, miền giá trị của $\Lambda'$ có thể nhỏ hơn phần trong của giá. Một ví dụ là hàm mật độ tỉ lệ với $e^{-x}/(1 + x)^3$ trên $[0, \infty)$, trong đó $\Lambda'$ vẫn bị chặn tại đầu mút $\theta = 1$ của $D_\Lambda$. Khi đó Bước 4 không áp dụng được tại các điểm $x$ nằm ngoài miền giá trị của $\Lambda'$, và chứng minh tổng quát cắt cụt $X_1$ ở đó. Khi $D_\Lambda = \{0\}$, như với phân phối Cauchy, tốc độ bằng $0$ ở mọi nơi và định lý chỉ nói rằng các xác suất không giảm theo hàm mũ.

::: check chk:ldev-cramer
1. Với đồng xu cân đối, phần 2 của @thm:ldev-cramer cho gì khi $x = 1$? Đối chiếu với $\mathbb{P}(S_n = n)$.
2. Cho $X$ chuẩn tắc. Tính chính xác $\mathbb{P}(S_n \ge nx)$ bằng $\Phi$, và kiểm tra trực tiếp phần 2 với $x > 0$.
3. Vì sao Bước 4 cần $x < s$, mà không chỉ $x \le s$?
:::
