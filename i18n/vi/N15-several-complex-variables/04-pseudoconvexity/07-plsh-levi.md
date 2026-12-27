---
title: "Điều kiện Levi"
source: content/N15-several-complex-variables/04-pseudoconvexity/07-plsh-levi.md
source_hash: "ec72d134"
translator: agent
reviewed_by: ""
---

Tại một biên trơn, ta có thể đọc tính giả lồi từ các đạo hàm cấp hai. Ta trở lại với số $c$ của Mục 4.1.

::: definition def:plsh-defining (Hàm xác định của biên) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subsetneq \mathbb{C}^n$ là tập mở, $p \in \partial\Omega$ và $k \ge 2$. Một hàm thực $\rho \in C^k(U)$ trên một lân cận mở $U$ của $p$ là một **hàm xác định của biên** ở gần $p$ nếu
$$ \Omega \cap U = \{ z \in U : \rho(z) < 0 \} \qquad \text{và} \qquad d\rho \ne 0 \text{ tại mỗi điểm của } U . $$ {#eq:plsh-defining}
Nếu với mỗi $p \in \partial\Omega$ đều có một hàm như vậy thì $\Omega$ có *biên thuộc lớp $C^k$*. Viết $\rho_j = \partial_j \rho$. Một vectơ $w \in \mathbb{C}^n$ là một *vectơ tiếp xúc phức* tại $p$ nếu
$$ \sum_{j=1}^n \rho_j(p) \, w_j = 0 . $$ {#eq:plsh-tangent}
:::

Vì $d\rho \ne 0$ nên ta có $\partial\Omega \cap U = \{ \rho = 0 \}$. Các vectơ tiếp xúc phức lập thành một không gian con phức có số chiều $n - 1$. Không gian tiếp xúc thực của $\partial\Omega$ tại $p$ có số chiều $2n - 1$, và các vectơ tiếp xúc phức là các vectơ $w$ sao cho cả $w$ và $iw$ đều thuộc không gian đó.

::: lemma lem:plsh-change (Đổi hàm xác định) {lean="none: thư viện không có bổ đề này"}
Cho $\rho$ và $\tilde\rho$ là các hàm xác định của biên ở gần $p$. Khi đó có một số $h > 0$ với $\tilde\rho_j(p) = h \rho_j(p)$ với mọi $j$, và
$$ L_{\tilde\rho}(p; w) = h \, L_\rho(p; w) \qquad \text{với mỗi vectơ tiếp xúc phức } w \text{ tại } p . $$ {#eq:plsh-change}
:::

::: proof
Theo @thm:inverse-function và @rem:inv-ck, ở gần $p$ có các tọa độ thực $(x, s)$ thuộc lớp $C^2$ với $s = \rho$. Trong các tọa độ này, $\tilde\rho(x, 0) = 0$. Vậy $\tilde\rho = h \rho$ với $h(x, s) = \int_0^1 \partial_s \tilde\rho(x, \theta s) \, d\theta$, và hàm $h$ thuộc lớp $C^1$. Vì $d\tilde\rho \ne 0$, và vì cả hai hàm đều âm ở cùng một phía, nên $h > 0$ tại $p$. Ta có $\bar\partial_k \tilde\rho = h \, \bar\partial_k \rho + \rho \, \bar\partial_k h$. Hàm $\bar\partial_k h$ liên tục và $\rho(p) = 0$, nên tích cuối cùng có đạo hàm $\partial_j \rho(p) \, \bar\partial_k h(p)$ tại $p$. Do đó tại $p$
$$ \tilde\rho_{j \bar k} = h \rho_{j \bar k} + \partial_j h \, \bar\partial_k \rho + \partial_j \rho \, \bar\partial_k h . $$
Nhân với $w_j \bar w_k$ rồi lấy tổng. Theo @eq:plsh-tangent, hai số hạng cuối cho ta 0.
:::

Ta nói rằng $\Omega$ thỏa mãn *điều kiện Levi* tại $p$ nếu $L_\rho(p; w) \ge 0$ với mọi vectơ tiếp xúc phức $w$ tại $p$. Theo bổ đề, việc chọn $\rho$ nào không quan trọng. Với miền @eq:plsh-model, các vectơ tiếp xúc tại 0 là $(s, 0)$, và dạng Levi ở đó là $c \lvert s \rvert^2$. Số $\alpha$ không xuất hiện. Trong @fig:plsh-levi ta thấy hai trường hợp của dấu.

::: figure fig:plsh-levi {fig=n15-plsh-levi width=0.95 panels=2}
Miền $\operatorname{Re} w + c \lvert z \rvert^2 < 0$ trong mặt phẳng của $\lvert z \rvert$ và $\operatorname{Re} w$, với $\operatorname{Im} w = 0$. Các đoạn nằm ngang là các đĩa có $w$ cố định. Bên trái: $c = 1$. Đĩa qua điểm biên 0 nằm ở ngoài miền. Bên phải: $c = -1$. Các đĩa trong miền di chuyển lên đến điểm 0, trong khi các đường tròn biên của chúng vẫn ở trong miền.
:::

## Hàm khoảng cách trơn ở gần biên

::: lemma lem:plsh-distance (Khoảng cách có dấu) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subsetneq \mathbb{C}^n$ có biên thuộc lớp $C^k$, $k \ge 2$. Đặt $s(z)$ là khoảng cách từ $z$ đến $\partial\Omega$ nếu $z \notin \Omega$, và là số đối của khoảng cách này nếu $z \in \Omega$. Khi đó $s \in C^k(W)$ với một tập mở $W \supseteq \partial\Omega$, và gradient của $s$ có độ dài 1 trên $W$. Vậy $s$ là một hàm xác định của biên ở gần mỗi $p \in \partial\Omega$, và $d_\Omega = -s$ trên $\Omega \cap W$.
:::

::: proof
Gọi $\nu(q)$ là vectơ pháp tuyến đơn vị hướng ra ngoài tại $q \in \partial\Omega$, tức là gradient của $\rho$ chia cho độ dài của gradient đó. Vectơ này thuộc lớp $C^{k-1}$ theo $q$. Ở gần $p \in \partial\Omega$, cho $x(u)$ với $u \in \mathbb{R}^{2n-1}$ là một tham số hóa của $\partial\Omega$ thuộc lớp $C^k$. Ánh xạ
$$ \Phi(u, \sigma) = x(u) + \sigma \, \nu(x(u)) $$ {#eq:plsh-normal-map}
thuộc lớp $C^{k-1}$, và đạo hàm của ánh xạ này khả nghịch với $\sigma = 0$. Theo @thm:inverse-function và @rem:inv-ck, ở gần $p$ ánh xạ này có ánh xạ ngược $z \mapsto (u(z), \sigma(z))$ thuộc lớp $C^{k-1}$. Cho $z$ là một điểm gần $p$, và cho $q$ là một điểm của $\partial\Omega$ có khoảng cách nhỏ nhất đến $z$. Khi đó $\lvert q - p \rvert \le 2 \lvert z - p \rvert$, nên $q = x(u)$ với $u$ gần $u(p)$. Hàm $\lvert z - x(u) \rvert^2$ có cực tiểu tại đó, nên $z - q$ trực giao với không gian tiếp xúc. Do đó $z = \Phi(u, \sigma)$ với $\lvert \sigma \rvert = \lvert z - q \rvert$. Dấu của $\sigma$ là dấu của $\rho$, vì $\rho$ tăng dọc theo $\nu$. Vậy $s = \sigma$ ở gần $p$, và $s$ thuộc lớp $C^{k-1}$.

Ta đã mất một cấp đạo hàm, và ta lấy lại cấp này từ gradient. Hàm $s$ thỏa mãn $\lvert s(z) - s(z') \rvert \le \lvert z - z' \rvert$ với các điểm gần nhau, vì một đoạn thẳng từ $\Omega$ đến phần bù cắt $\partial\Omega$. Vậy gradient của $s$ có độ dài không vượt quá 1. Dọc theo đường thẳng $\sigma \mapsto \Phi(u, \sigma)$ theo hướng của vectơ đơn vị $\nu$, đạo hàm của $s$ bằng 1. Do đó gradient của $s$ tại $z$ là $\nu(x(u(z)))$. Vectơ này thuộc lớp $C^{k-1}$ theo $z$, nên $s$ thuộc lớp $C^k$.
:::

## Định lý

::: theorem thm:plsh-levi (Điều kiện Levi) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subsetneq \mathbb{C}^n$ là tập mở, bị chặn hoặc không, có biên thuộc lớp $C^2$. Khi đó $\Omega$ giả lồi khi và chỉ khi với mỗi $p \in \partial\Omega$ và một (do đó với mỗi) hàm xác định $\rho$ của biên ở gần $p$
$$ \sum_{j, k = 1}^n \rho_{j \bar k}(p) \, w_j \bar w_k \ge 0 \qquad \text{với mọi } w \in \mathbb{C}^n \text{ có } \sum_{j=1}^n \rho_j(p) \, w_j = 0 . $$ {#eq:plsh-levi-condition}
:::

Một chiều là một phép lấy giới hạn: ta xét dạng Levi của $-\log d_\Omega$ tại các điểm $z \to p$. Ở chiều kia, điều kiện chỉ đúng trên $\partial\Omega$, và ta cần một bất đẳng thức tại các điểm ở trong miền. Nếu bất đẳng thức này sai tại $z$ thì ta lấy đĩa nhỏ qua $z$ mà trên đó bất đẳng thức sai, và di chuyển đĩa theo một vectơ đến điểm biên gần nhất. Đĩa mới chạm $\partial\Omega$ từ phía trong, và điều kiện Levi không cho phép như vậy.

::: proof
Cho $W$ và $s$ như trong @lem:plsh-distance. Theo @lem:plsh-change, ta có thể dùng $\rho = s$ tại mỗi $p$.

**Từ tính giả lồi suy ra điều kiện.** Theo @thm:plsh-pseudoconvex, $-\log(-s) = -\log d_\Omega$ đa điều hòa dưới trên $\Omega \cap W$. Theo @eq:plsh-levi-chi, với $z \in \Omega \cap W$ và $w \in \mathbb{C}^n$ ta có
$$ \frac{1}{d_\Omega(z)} \, L_s(z; w) + \frac{1}{d_\Omega(z)^2} \, \Bigl\lvert \sum_j s_j(z) \, w_j \Bigr\rvert^2 \ge 0 . $$ {#eq:plsh-log-distance}
Cho $w$ là một vectơ tiếp xúc phức tại $p$. Với $z \in \Omega$ ở gần $p$, gọi $w(z)$ là hình chiếu trực giao của $w$ lên không gian gồm mọi $w'$ có $\sum_j s_j(z) w_j' = 0$. Khi đó $L_s(z; w(z)) \ge 0$ theo @eq:plsh-log-distance. Khi $z \to p$ ta có $w(z) \to w$, và do đó $L_s(p; w) \ge 0$.

**Từ điều kiện suy ra tính giả lồi.** Theo phần 1 của @cor:plsh-local, chỉ cần chứng minh rằng $-\log d_\Omega$ đa điều hòa dưới trên $\Omega \cap W$. Giả sử hàm này không đa điều hòa dưới. Theo @prop:plsh-levi-form, có $z \in \Omega \cap W$ và $w \in \mathbb{C}^n$ sao cho số $c = \partial_\tau \bar\partial_\tau \log d_\Omega(z + \tau w)$ tại $\tau = 0$ là số dương. Công thức Taylor (@thm:taylor-second-order-rn) cho ta các số $A, B \in \mathbb{C}$ với
$$ \log d_\Omega(z + \tau w) = \log d_\Omega(z) + \operatorname{Re}(A \tau + B \tau^2) + c \lvert \tau \rvert^2 + o(\lvert \tau \rvert^2) . $$ {#eq:plsh-taylor}
Lấy $z_0 \in \partial\Omega$ với $\lvert z_0 - z \rvert = d_\Omega(z)$, và đặt
$$ \gamma(\tau) = z + \tau w + (z_0 - z) \, e^{A \tau + B \tau^2} . $$ {#eq:plsh-touching}
Ánh xạ này chỉnh hình theo $\tau$, với $\gamma(0) = z_0$. Điểm $z + \tau w$ có khoảng cách $d_\Omega(z + \tau w)$ đến phần bù, và $\gamma(\tau)$ cách điểm này một khoảng $d_\Omega(z) \, \lvert e^{A \tau + B \tau^2} \rvert$. Theo @eq:plsh-taylor, số thứ nhất bằng số thứ hai nhân với $e^{c \lvert \tau \rvert^2 + o(\lvert \tau \rvert^2)}$. Vậy với $c' = \frac12 c \, d_\Omega(z) > 0$, ta có $\gamma(\tau) \in \Omega$ và $d_\Omega(\gamma(\tau)) \ge c' \lvert \tau \rvert^2$ với mọi $\tau \ne 0$ đủ nhỏ. Hàm $g(\tau) = s(\gamma(\tau))$ thuộc lớp $C^2$ ở gần 0, với $g(0) = 0$ và $g(\tau) \le -c' \lvert \tau \rvert^2$. Hàm này có cực đại tại 0, nên $\partial_\tau g(0) = \sum_j s_j(z_0) \gamma_j'(0) = 0$. Do đó $\gamma'(0)$ là một vectơ tiếp xúc phức tại $z_0$. Trung bình của $g$ trên các đường tròn nhỏ cho ta $\partial_\tau \bar\partial_\tau g(0) \le -c'$. Theo @eq:plsh-levi-map, số này là $L_s(z_0; \gamma'(0))$, và theo điều kiện Levi số đó $\ge 0$. Ta gặp mâu thuẫn.
:::

::: example ex:plsh-spheres (Hai phía của một mặt cầu)
Với hình cầu $\lvert z \rvert < R$, lấy $\rho = \lvert z \rvert^2 - R^2$ với $L_\rho = \lvert w \rvert^2$. Điều kiện đúng, và dạng này dương với $w \ne 0$. Miền ngoài $\lvert z \rvert > R$ có hàm xác định $R^2 - \lvert z \rvert^2$ với dạng $-\lvert w \rvert^2$. Với $n \ge 2$ có các vectơ tiếp xúc phức $w \ne 0$, nên điều kiện sai tại mỗi điểm. Đây là kết quả của Mục 4.1 đối với mặt cầu trong của vỏ cầu. Với $n = 1$, vectơ tiếp xúc phức duy nhất là 0, nên điều kiện không đòi hỏi gì, và điều kiện đúng với mỗi biên thuộc lớp $C^2$ trong $\mathbb{C}$.
:::

## Các điểm giả lồi mạnh

::: definition def:plsh-strong (Giả lồi mạnh) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega$ có biên thuộc lớp $C^2$ ở gần $p \in \partial\Omega$. Điểm $p$ là *giả lồi mạnh* nếu $L_\rho(p; w) > 0$ với mọi vectơ tiếp xúc phức $w \ne 0$ tại $p$. Một **miền giả lồi mạnh** là một tập mở bị chặn có biên thuộc lớp $C^2$ sao cho mọi điểm biên đều giả lồi mạnh.
:::

Theo @lem:plsh-change, tính chất này không phụ thuộc vào $\rho$, và theo @thm:plsh-levi, một miền giả lồi mạnh là giả lồi. Nếu một miền giả lồi có biên thuộc lớp $C^2$, thì các điểm biên của nó mà không giả lồi mạnh được gọi là *điểm giả lồi yếu*.

::: lemma lem:plsh-strong (Một hàm xác định đa điều hòa dưới ngặt) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega$ có biên thuộc lớp $C^k$, $k \ge 2$.

1. Nếu $p \in \partial\Omega$ giả lồi mạnh và $\rho$ là một hàm xác định ở gần $p$ thì với mỗi $A$ đủ lớn, hàm $\rho + A \rho^2$ là một hàm xác định ở gần $p$ có dạng Levi xác định dương ở gần $p$.
2. Nếu $\Omega$ là một miền giả lồi mạnh thì có một lân cận $W$ của $\partial\Omega$ và một hàm chung $\rho \in C^k(W)$ đa điều hòa dưới ngặt trên $W$ và là một hàm xác định ở gần mỗi điểm biên.
:::

::: proof
*Phần 1.* Ở gần $p$, hàm $\rho + A \rho^2 = \rho (1 + A \rho)$ có cùng dấu với $\rho$. Theo @eq:plsh-levi-chi, dạng Levi của hàm này tại $p$ là $L_\rho(p; w) + 2A \, \lvert \sum_j \rho_j(p) w_j \rvert^2$. Trên tập compact gồm mọi $w$ có $\lvert w \rvert = 1$ và $L_\rho(p; w) \le 0$, số hạng thứ hai có giá trị nhỏ nhất dương, vì các vectơ $w$ này không phải là vectơ tiếp xúc phức. Vậy dạng này xác định dương với mọi $A$ đủ lớn, và khi đó cũng xác định dương tại mọi điểm ở gần $p$.

*Phần 2.* Lấy $\rho = s$ từ @lem:plsh-distance, và lặp lại lập luận trên tập compact gồm mọi $(p, w)$ có $p \in \partial\Omega$, $\lvert w \rvert = 1$ và $L_s(p; w) \le 0$.
:::

::: proposition prop:plsh-narasimhan (Lồi trong các tọa độ khác) {lean="none: thư viện không có mệnh đề này"}
Cho $p \in \partial\Omega$ là một điểm giả lồi mạnh. Khi đó có một lân cận mở $U$ của $p$, một ánh xạ song chỉnh hình $\Psi$ từ $U$ lên một hình cầu $B$, và một hàm thực $\tilde\rho \in C^2(B)$ có các ma trận Hesse thực xác định dương, sao cho $\Psi(\Omega \cap U) = \{ \zeta \in B : \tilde\rho(\zeta) < 0 \}$. Nói riêng, $\Psi(\Omega \cap U)$ lồi.
:::

::: proof
Cho $p = 0$, và lấy một hàm xác định $\rho$ như trong phần 1 của bổ đề. Công thức Taylor tại 0 là
$$ \rho(z) = \operatorname{Re} \Bigl( 2 \sum_j \rho_j z_j + \sum_{j, k} \rho_{jk} z_j z_k \Bigr) + L_\rho(0; z) + o(\lvert z \rvert^2) , $$ {#eq:plsh-second-order}
trong đó $\rho_j = \partial_j \rho(0)$ và $\rho_{jk} = \partial_j \partial_k \rho(0)$. Ta có thể giả sử $\rho_1 \ne 0$. Đặt $\zeta_1$ là đa thức chỉnh hình trong cặp ngoặc lớn, và đặt $\zeta_j = z_j$ với $j \ge 2$. Đạo hàm phức của ánh xạ $\Psi$ này tại 0 có định thức $2 \rho_1 \ne 0$. Theo @thm:hsev-inverse, $\Psi$ song chỉnh hình ở gần 0. Gọi $M$ là đạo hàm của $\Psi^{-1}$ tại 0. Khi đó $\tilde\rho = \rho \circ \Psi^{-1}$ thỏa mãn $\tilde\rho(\zeta) = \operatorname{Re} \zeta_1 + L_\rho(0; M \zeta) + o(\lvert \zeta \rvert^2)$. Vậy ma trận Hesse của $\tilde\rho$ tại 0 là ma trận của dạng toàn phương thực $2 L_\rho(0; M \zeta)$, và dạng này xác định dương. Theo tính liên tục, ma trận Hesse xác định dương trên một hình cầu nhỏ $B$ quanh 0. Theo @prop:ext-convex-hessian, $\tilde\rho$ lồi trên $B$. Đặt $U = \Psi^{-1}(B)$.
:::

::: example ex:plsh-ellipsoid (Một ellipsoid có các điểm giả lồi yếu)
Cho $E = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ với $\rho = \lvert z \rvert^2 + \lvert w \rvert^4 - 1$. Đối với một vectơ $(s, t)$, dạng Levi là $\lvert s \rvert^2 + 4 \lvert w \rvert^2 \lvert t \rvert^2 \ge 0$, nên $E$ giả lồi. Các vectơ tiếp xúc phức tại một điểm biên thỏa mãn
$$ \bar z s + 2 \lvert w \rvert^2 \bar w t = 0 , \qquad \text{nên} \quad (s, t) = \lambda \, (-2 \lvert w \rvert^2 \bar w , \bar z) . $$
Đặt $x = \lvert w \rvert^2$, khi đó $\lvert z \rvert^2 = 1 - x^2$. Với $\lambda = 1$, dạng này là $4x^3 + 4x(1 - x^2) = 4x$ và bình phương độ dài là $1 - x^2 + 4x^3$. Vậy tại các vectơ đơn vị
$$ L_\rho = \frac{4x}{1 - x^2 + 4x^3} , \qquad 0 \le x \le 1 . $$ {#eq:plsh-ellipsoid}
Giá trị này bằng 0 khi và chỉ khi $x = 0$. Các điểm $(z, 0)$ với $\lvert z \rvert = 1$ không giả lồi mạnh, còn mọi điểm biên khác đều giả lồi mạnh. Xem @fig:plsh-ellipsoid.
:::

::: figure fig:plsh-ellipsoid {fig=n15-plsh-ellipsoid width=0.95 panels=2}
Bên trái: miền $\lvert z \rvert^2 + \lvert w \rvert^4 < 1$ trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Điểm được đánh dấu biểu diễn đường tròn gồm các điểm giả lồi yếu. Bên phải: dạng Levi tại các vectơ tiếp xúc phức đơn vị, là một hàm của $x = \lvert w \rvert^2$. Giá trị là 0 tại $x = 0$ và 1 tại $x = 1$, với giá trị lớn nhất khoảng 1.614 ở gần $x = 0.545$.
:::

::: example ex:plsh-triangle (Một miền không có biên trơn)
Tam giác Hartogs $T$ ở @eq:dhol-triangle là một miền chỉnh hình, nên giả lồi. Nhưng không có hàm thực $\rho$ nào thuộc lớp $C^1$ ở gần 0 thỏa mãn $T \cap U = \{ \rho < 0 \}$ và $d\rho(0) \ne 0$. Nếu có một hàm như vậy thì có $h$ với $d\rho(0) h < 0$. Khi đó $\epsilon h \in T$ với $\epsilon > 0$ đủ nhỏ, và do đó $-\epsilon h \in T$, vì $T = -T$. Nhưng từ $d\rho(0)(-h) > 0$ ta có $-\epsilon h \notin T$. Vậy @thm:plsh-levi không áp dụng được cho $T$.
:::

## Hai kết quả không kèm chứng minh

Tại một điểm giả lồi yếu, @prop:plsh-narasimhan có thể không còn đúng. Kohn và Nirenberg nghiên cứu một ví dụ vào năm 1973 [@kohnnirenberg1973]. Theo cách viết của Kolář [@kolar2007], ví dụ này là
$$ D = \Bigl\{ (z, w) \in \mathbb{C}^2 : \operatorname{Im} w > \lvert z \rvert^8 + \tfrac{15}{7} \lvert z \rvert^2 \operatorname{Re} z^6 \Bigr\} . $$ {#eq:plsh-kohn-nirenberg}
Dạng Levi tại các vectơ tiếp xúc là $\bigl( 16 \lvert z \rvert^6 + 15 \operatorname{Re} z^6 \bigr) \lvert s \rvert^2 \ge \lvert z \rvert^6 \lvert s \rvert^2$, nên $D$ giả lồi, và chỉ các điểm biên có $z = 0$ là giả lồi yếu. *Phát biểu không kèm chứng minh*: không có hàm $h$ nào chỉnh hình ở gần 0 mà tập không điểm chỉ cắt $\overline D$ tại điểm 0. Vậy không có phép đổi tọa độ song chỉnh hình nào làm cho $D$ trở thành lồi ngặt ở gần 0.

Kết quả thứ hai có tính toàn cục. Theo @thm:plsh-exhaustion, trên mỗi miền giả lồi có một hàm đa điều hòa dưới ngặt dần tới $\infty$ tại biên. *Phát biểu không kèm chứng minh*: cho $\Omega$ là một tập giả lồi bị chặn có biên thuộc lớp $C^2$. Khi đó có một hàm $\rho < 0$ trên $\Omega$ là hàm xác định ở gần toàn bộ biên, và một số $\eta$ với $0 < \eta < 1$, sao cho $-(-\rho)^\eta$ đa điều hòa dưới ngặt trên $\Omega$. Đây là một hàm vét cạn bị chặn, có giá trị 0 tại biên. Diederich và Fornaess chứng minh kết quả này vào năm 1977 [@diederichfornaess1977]. Không có phần nào của cuốn sách này dựa vào hai kết quả trên.

::: check chk:plsh-levi
1. Tìm các vectơ tiếp xúc phức tại điểm $(1, 0)$ của mặt cầu trong $\mathbb{C}^2$, và so sánh chúng với đường thẳng trong Mục 4.1.
2. Trong chứng minh của @thm:plsh-levi, ta dùng ở chỗ nào giả thiết rằng biên thuộc lớp $C^2$, chứ không chỉ thuộc lớp $C^1$?
3. Cho $\Omega \subset \mathbb{C}^2$ là tập xác định bởi $\operatorname{Re} w < 0$. Tập này có giả lồi không? Các điểm biên của tập này có giả lồi mạnh không?
:::
