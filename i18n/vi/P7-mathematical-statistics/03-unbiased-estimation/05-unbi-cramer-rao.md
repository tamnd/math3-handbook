---
title: "Cận Cramér-Rao cho nhiều tham số"
source: content/P7-mathematical-statistics/03-unbiased-estimation/05-unbi-cramer-rao.md
source_hash: "449276fd"
translator: agent
reviewed_by: ""
---

Cho $E_\theta T = \psi(\theta)$ với mọi $\theta$. Lấy đạo hàm hai vế, ta được hiệp phương sai của $T$ với hàm điểm. Một hiệp phương sai lớn cần một phương sai lớn.

## Cận

::: theorem thm:unbi-cramer-rao (Cận Cramér-Rao) {lean="none: Mathlib không có thông tin Fisher"}
Cho mô hình thỏa mãn các điều kiện thông tin. Cho $T$ là một thống kê trong $\mathbb{R}^m$ sao cho mỗi $\theta_0 \in \Theta$ có một lân cận mà trên đó $E_\theta \lvert T \rvert^2$ bị chặn, và đặt $\psi(\theta) = E_\theta T$. Khi đó $\psi$ khả vi liên tục với $\dot\psi(\theta) = E_\theta(T s_\theta^{\mathsf T})$. Tại mỗi $\theta$ mà $I = I(\theta)$ khả nghịch, ta có
$$ \operatorname{Cov}_\theta T \ge \dot\psi(\theta) \, I^{-1} \, \dot\psi(\theta)^{\mathsf T} . $$ {#eq:unbi-cramer-rao}
Dấu bằng xảy ra tại $\theta$ khi và chỉ khi $T = \psi(\theta) + \dot\psi(\theta) I^{-1} s_\theta$ $P_\theta$-hầu chắc chắn.
:::

::: proof
Áp dụng @lem:unbi-interchange, phần 3, cho mỗi tọa độ của $T$. Ta được khẳng định thứ nhất. Cố định $\theta$ với $I$ khả nghịch. Ta bỏ $\theta$ trong ký hiệu, và đặt $W = T - \psi - \dot\psi I^{-1} s$. Vì $E s = 0$, ta có $E W = 0$ và $E(W s^{\mathsf T}) = \dot\psi - \dot\psi I^{-1} I = 0$. Vậy $T - \psi$ là tổng của hai vectơ không tương quan $W$ và $\dot\psi I^{-1} s$, và
$$ \operatorname{Cov} T = E \, W W^{\mathsf T} + \dot\psi \, I^{-1} \dot\psi^{\mathsf T} . $$ {#eq:unbi-pythagoras}
Ma trận thứ nhất nửa xác định dương. Nó bằng $0$ khi và chỉ khi vết $E \lvert W \rvert^2$ của nó bằng $0$, tức là khi $W = 0$ hầu chắc chắn.
:::

Đây là định lý Pythagoras trong $L^2(P_\theta)$: $\dot\psi I^{-1} s_\theta$ là hình chiếu của $T - \psi(\theta)$ lên không gian sinh bởi hàm điểm (@thm:lsp-projection).

Với $n$ quan sát độc lập, thay $I$ bằng $nI$. Với $\theta$ thực, đây là cận trong @thm:mle-cramer-rao, nhưng ở đây ta chứng minh được rằng đạo hàm của $E_\theta T$ tồn tại. Một ước lượng của $\theta$ thực có độ chệch $b(\theta)$ có $\psi(\theta) = \theta + b(\theta)$. Vậy một độ chệch có độ dốc nằm giữa $-2$ và $0$ làm cho cận nhỏ hơn.

::: example ex:unbi-equality (Khi nào cận được đạt)
Trong họ mũ của @ex:unbi-expfam-information, thống kê $T$ là một ước lượng không chệch của $\psi(\eta) = \nabla A(\eta)$. Ở đây $\dot\psi = \nabla^2 A = I$ và $s_\eta = T - \psi(\eta)$. Vậy cận được đạt với mọi $\eta$ có $I$ khả nghịch.

Ngược lại, nếu một thống kê thực $T$, không phải là hằng, đạt cận tại mỗi điểm của một khoảng, thì mô hình là một họ mũ với thống kê $T$ (@exr:unbi-equality-family).
:::

## Cái giá của một tham số phiền nhiễu

Thường thì ta chỉ quan tâm đến một phần $\theta_1$ của tham số, nhưng phần còn lại $\theta_2$ cũng chưa biết. Khi đó $\theta_2$ là một **tham số phiền nhiễu** (nuisance parameter).

Cho $\theta = (\theta_1, \theta_2)$ với $\theta_1 \in \mathbb{R}^{l}$, $1 \le l < k$. Chia hàm điểm theo cùng cách đó thành $s_1$ và $s_2$, và gọi $I_{ij} = E_\theta \, s_i s_j^{\mathsf T}$ là các khối của $I(\theta)$. Cho $I(\theta)$ khả nghịch. Khi đó nó xác định dương, và $I_{11}$ và $I_{22}$ cũng vậy. Phần của $s_1$ mà $s_2$ không giải thích được là *hàm điểm hiệu quả*
$$ \tilde s_1 = s_1 - I_{12} I_{22}^{-1} s_2 . $$ {#eq:unbi-efficient-score}
Ma trận hiệp phương sai của nó là **thông tin hiệu quả** cho $\theta_1$,
$$ I_{11 \cdot 2} = I_{11} - I_{12} I_{22}^{-1} I_{21} . $$ {#eq:unbi-efficient-information}

::: proposition prop:unbi-nuisance (Thông tin hiệu quả) {lean="none: Mathlib không có thông tin Fisher"}
Cho mô hình thỏa mãn các điều kiện thông tin, và cho $I(\theta)$ khả nghịch.

1. Ta có $E_\theta \, \tilde s_1 s_2^{\mathsf T} = 0$. Với mọi ma trận $B$, ta có $E_\theta (s_1 - B s_2)(s_1 - B s_2)^{\mathsf T} \ge I_{11 \cdot 2}$, và dấu bằng chỉ xảy ra với $B = I_{12} I_{22}^{-1}$.
2. Ma trận $I_{11 \cdot 2}$ khả nghịch, và nghịch đảo của nó là khối của $I(\theta)^{-1}$ ứng với $\theta_1$. Vậy @eq:unbi-cramer-rao với $\psi(\theta) = \theta_1$ là $\operatorname{Cov}_\theta T \ge I_{11 \cdot 2}^{-1}$.
3. Ta có $I_{11 \cdot 2}^{-1} \ge I_{11}^{-1}$, và hai ma trận này bằng nhau khi và chỉ khi $I_{12} = 0$.
:::

::: proof
Đặt $B_0 = I_{12} I_{22}^{-1}$.

1. Ta có $E_\theta \, \tilde s_1 s_2^{\mathsf T} = I_{12} - B_0 I_{22} = 0$. Vì $s_1 - B s_2 = \tilde s_1 + (B_0 - B) s_2$, ma trận đang xét là $I_{11 \cdot 2} + (B_0 - B) I_{22} (B_0 - B)^{\mathsf T}$. Số hạng cuối nửa xác định dương, và nó chỉ bằng $0$ với $B = B_0$, vì $I_{22}$ xác định dương.
2. Đặt $C = \begin{pmatrix} 1 & -B_0 \\ 0 & 1 \end{pmatrix}$ theo khối. Khi đó $C s_\theta = (\tilde s_1, s_2)$, nên phần 1 cho $C \, I \, C^{\mathsf T} = \operatorname{diag}(I_{11 \cdot 2}, I_{22})$. Mọi ma trận ở vế trái đều khả nghịch, nên $I_{11 \cdot 2}$ khả nghịch. Do đó $I^{-1} = C^{\mathsf T} \operatorname{diag}(I_{11 \cdot 2}^{-1}, I_{22}^{-1}) \, C$, và khối đầu tiên của nó là $I_{11 \cdot 2}^{-1}$. Đạo hàm của $\theta \mapsto \theta_1$ là $(1, 0)$ theo khối, nên cận chính là khối này.
3. Theo @eq:unbi-efficient-information, $I_{11 \cdot 2} \le I_{11}$. Với các ma trận xác định dương, $A \le D$ kéo theo $D^{-1} \le A^{-1}$. Dấu bằng nghĩa là $B_0 I_{22} B_0^{\mathsf T} = 0$, nên $B_0 = 0$ và $I_{12} = 0$.
:::

Nếu $\theta_2$ đã biết, thì cận cho $\theta_1$ là $I_{11}^{-1}$.

Với $N(\mu, \sigma^2)$, hàm điểm theo $\mu$ là một hàm lẻ của $x - \mu$, còn hàm điểm theo $\sigma$ là một hàm chẵn. Trung bình của tích của chúng là $0$. Vậy tham số vị trí và tham số tỉ lệ không gây thêm cái giá nào cho nhau.

::: example ex:unbi-gamma (Tham số hình dạng và tham số tỉ lệ của một phân phối gamma)
Phân phối gamma với tham số hình dạng $a > 0$ và tham số tỉ lệ $b > 0$ có mật độ $\frac{x^{a - 1} e^{-x/b}}{\Gamma(a) \, b^a}$ với $x > 0$. Mô hình là một họ mũ theo các tham số $a$ và $-\frac1b$, nên nó thỏa mãn các điều kiện thông tin (@ex:unbi-expfam-information và @prop:unbi-information-rules). Các hàm điểm là $s_a = \ln \frac xb - (\ln \Gamma)'(a)$ và $s_b = \frac{x}{b^2} - \frac ab$. Với $v = (\ln \Gamma)''$, hàm trigamma,
$$ I(a, b) = \begin{pmatrix} v(a) & \frac1b \\ \frac1b & \frac{a}{b^2} \end{pmatrix} , \qquad I_{11 \cdot 2} = v(a) - \frac{1}{b} \cdot \frac{b^2}{a} \cdot \frac1b = v(a) - \frac1a . $$ {#eq:unbi-gamma}
Ở đây $\operatorname{Var} s_a$ là đạo hàm cấp hai của $A$ theo $a$, và $\operatorname{Var} s_b = \frac{ab^2}{b^4}$. Theo @lem:unbi-interchange, đạo hàm $b$ của $E \, X = ab$ theo $a$ là $E(X s_a)$, nên $E \, s_a s_b = \frac{b}{b^2}$.

| $a$ | $v(a)$ | $v(a) - \frac1a$ | hệ số cho phương sai |
| --- | --- | --- | --- |
| $1$ | $1.6449$ | $0.6449$ | $2.55$ |
| $2$ | $0.6449$ | $0.1449$ | $4.45$ |
| $5$ | $0.2213$ | $0.0213$ | $10.4$ |

Với $a = 5$ và tham số tỉ lệ chưa biết, ta cần số giá trị nhiều gấp khoảng mười lần để có cùng một cận (@fig:unbi-score-projection, @fig:unbi-ellipses).
:::

::: figure fig:unbi-score-projection {fig=p7-unbi-score-projection width=0.7}
Các hàm điểm của phân phối gamma với $a = 2$ và $b = 1$ được xem như các vectơ trong $L^2$. Các độ dài là độ lệch chuẩn. Hàm điểm $s_a$ có độ dài $0.803$ và hợp với $s_b$ một góc $28.3°$. Phần của nó trực giao với $s_b$ là hàm điểm hiệu quả $\tilde s_a$, có độ dài $0.381$.
:::

::: figure fig:unbi-ellipses {fig=p7-unbi-ellipses width=1.0 panels=3}
Các elip $\{z : z^{\mathsf T} I(a, b) z \le 1\}$ của phân phối gamma với $b = 1$ và (a) $a = 1$, (b) $a = 2$, (c) $a = 5$. Các đường nét đứt ở $\pm I_{11 \cdot 2}^{-1/2}$, cận cho độ lệch chuẩn nếu $b$ chưa biết. Đoạn thẳng đậm có nửa độ dài $I_{11}^{-1/2}$, cận khi $b$ đã biết.
:::

::: check chk:unbi-cramer-rao
1. Với $\theta \in \mathbb{R}^2$, cho $I = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Các cận cho phương sai của một ước lượng không chệch của $\theta_1$ là bao nhiêu, khi $\theta_2$ đã biết và khi chưa biết?
2. Với cùng ma trận đó, tìm cận cho $\theta_1 - \theta_2$.
3. Cho $X$ có phân phối $N(\theta, 1)$, và cho $0 < c < 1$. Phương sai của $cX$ nhỏ hơn $\frac{1}{I} = 1$. Vì sao điều này không mâu thuẫn với @thm:unbi-cramer-rao?
:::
