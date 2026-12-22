---
title: "Chỉ số của một đường trắc địa"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/04-svar-index.md
source_hash: "08df12f5"
translator: agent
reviewed_by: ""
---

Sau điểm liên hợp đầu tiên, ta có thể làm ngắn một đường trắc địa. Có bao nhiêu cách độc lập để làm điều đó?

::: definition def:svar-index (Chỉ số)
**Chỉ số của một đường trắc địa** $\gamma \colon [0, b] \to M$ là số chiều lớn nhất $i(\gamma)$ của một không gian con của $\mathcal{V}$ mà trên đó $I$ xác định âm.
:::

Nếu lấy mọi trường trơn từng khúc bằng $0$ tại hai đầu mút, thì chỉ số vẫn như vậy. Theo @eq:svar-tangential, $I(V, V) < 0$ kéo theo $I(V^\perp, V^\perp) < 0$. Vậy $V \mapsto V^\perp$ đơn ánh trên một không gian con mà ở đó $I$ xác định âm, và $I$ xác định âm trên ảnh.

::: theorem thm:svar-morse-index (Định lý chỉ số Morse)
Cho $\gamma \colon [0, b] \to M$ là một đường trắc địa có tốc độ đơn vị. Với $0 < t \le b$, gọi $m(t)$ là bội của $\gamma(t)$ khi xem là một điểm liên hợp của $\gamma(0)$ dọc theo $\gamma$, và $m(t) = 0$ nếu nó không liên hợp. Khi đó chỉ số hữu hạn, và
$$ i(\gamma) = \sum_{0 < t < b} m(t) . $$ {#eq:svar-morse}
:::

Theo @thm:jac-conjugate-critical, tổng này có hữu hạn số hạng khác $0$. Đầu mút $t = b$ không được tính.

## Các trường Jacobi gấp khúc

Bước đầu tiên thay $\mathcal{V}$ bằng một không gian hữu hạn chiều.

*Những đoạn ngắn.* Có một $\eta > 0$ sao cho với $0 < |\tau - \sigma| < \eta$, các điểm $\gamma(\sigma)$ và $\gamma(\tau)$ không liên hợp dọc theo đoạn của $\gamma$ nằm giữa chúng. Để thấy điều này, hãy phủ tập compact $\gamma([0, b])$ bằng hữu hạn tập $W$ của @lem:rgeo-uniformly-normal. Với $\eta$ nhỏ, mỗi đoạn như vậy có cả hai đầu mút trong cùng một $W$ và ngắn hơn bán kính của nó. Vậy $\exp_{\gamma(\sigma)}$ là một vi phôi gần vectơ của $\gamma(\tau)$, và @thm:jac-conjugate-critical áp dụng được. Ta gọi một phân hoạch là *mịn* nếu các phần của nó ngắn hơn $\eta$.

Cho $0 = \tau_0 < \tau_1 < \dots < \tau_k = b$ là một phân hoạch mịn, và gọi $\mathcal{T}$ là không gian các $X \in \mathcal{V}$ là trường Jacobi trên mỗi phần $[\tau_{i-1}, \tau_i]$. Gọi $\mathcal{T}'$ là không gian các $Y \in \mathcal{V}$ với $Y(\tau_i) = 0$ với mọi $i$. Theo @exr:jac-boundary-values, các giá trị $X(\tau_1), \dots, X(\tau_{k-1})$ xác định một trường $X \in \mathcal{T}$, và mọi giá trị trong $\gamma'(\tau_i)^\perp$ đều xuất hiện. Vậy $\mathcal{T}$ có số chiều hữu hạn $(k - 1)(n - 1)$.

::: lemma lem:svar-broken (Thu gọn về các trường Jacobi gấp khúc)
Ta có $\mathcal{V} = \mathcal{T} \oplus \mathcal{T}'$, $I(X, Y) = 0$ với $X \in \mathcal{T}$ và $Y \in \mathcal{T}'$, và $I$ xác định dương trên $\mathcal{T}'$. Vậy $I$ có cùng chỉ số trên $\mathcal{T}$ như trên $\mathcal{V}$, và cùng không gian null.
:::

::: proof
Với $V \in \mathcal{V}$, gọi $X \in \mathcal{T}$ là trường có các giá trị $V(\tau_i)$. Khi đó $V = X + (V - X)$ với $V - X \in \mathcal{T}'$. Một trường thuộc cả hai không gian là một trường Jacobi trên mỗi phần với giá trị $0$ tại hai đầu mút, nên nó bằng $0$. Trong @eq:svar-parts cho $I(X, Y)$, mọi số hạng đều triệt tiêu. Với $Y \in \mathcal{T}'$, khẳng định cuối cùng của @lem:svar-index-lemma đúng trên mỗi phần, nên $I(Y, Y) > 0$ nếu $Y \ne 0$.

Cho $I$ xác định âm trên một không gian con $N \subseteq \mathcal{V}$. Với $V = X + Y \in N$, $V \ne 0$, ta có $I(X, X) = I(V, V) - I(Y, Y) < 0$. Vậy phép chiếu từ $N$ đến $\mathcal{T}$ là đơn ánh, và $I$ xác định âm trên ảnh của nó. Do đó chỉ số trên $\mathcal{T}$ không nhỏ hơn chỉ số trên $\mathcal{V}$. Nó không lớn hơn, vì $\mathcal{T} \subseteq \mathcal{V}$. Nếu $X \in \mathcal{T}$ thuộc không gian null của $I$ trên $\mathcal{T}$, thì $I(X, V) = 0$ với mọi $V \in \mathcal{V}$. Ngược lại, các trường trong không gian null trên $\mathcal{V}$ là các trường Jacobi (@lem:svar-null), nên chúng thuộc $\mathcal{T}$.
:::

Vậy chỉ số hữu hạn. Định nghĩa của nó không dùng phân hoạch nào, nên mọi phân hoạch mịn đều cho cùng một số.

## Chỉ số như một hàm của điểm cuối

::: proof (Chứng minh @thm:svar-morse-index)
*Ý tưởng: gọi $i(t)$ là chỉ số của $\gamma$ trên $[0, t]$. Nó bằng $0$ với $t$ nhỏ. Ta chứng minh rằng nó không đổi ở bên trái một thời điểm $t_*$, và tăng thêm $m(t_*)$ ngay sau $t_*$.*

Với $t < \eta$, bổ đề chỉ số cho $i(t) = 0$. Nếu $t < t'$, thì một trường trên $[0, t]$ bằng $0$ tại hai đầu mút có thể kéo dài bằng $0$ lên $[0, t']$, với cùng giá trị của $I$. Vậy $i(t) \le i(t')$.

*Một họ dạng toàn phương.* Cố định $t_* \in (0, b]$. Chọn $0 = \tau_0 < \dots < \tau_j < t_*$ với $j \ge 1$ sao cho $\tau_0, \dots, \tau_j, t$ là một phân hoạch mịn của $[0, t]$ với mọi $t \in (0, b]$ gần $t_*$. Đặt $F = \gamma'(\tau_1)^\perp \oplus \dots \oplus \gamma'(\tau_j)^\perp$. Với $x = (x_1, \dots, x_j) \in F$ và $t$ gần $t_*$, gọi $X_t$ là trường Jacobi gấp khúc trên $[0, t]$ với $X_t(\tau_i) = x_i$ và $X_t(t) = 0$, và đặt $Q_t(x) = I(X_t, X_t)$. Theo @lem:svar-broken và @lem:svar-null, dạng toàn phương $Q_t$ trên $F$ có chỉ số $i(t)$, và không gian null của nó có số chiều $m(t)$. Theo @eq:svar-parts
$$ Q_t(x) = -\sum_{i=1}^{j} \langle \Delta X_t'(\tau_i), x_i \rangle . $$ {#eq:svar-form-family}
Chỉ đoạn cuối cùng của $X_t$ phụ thuộc $t$. Gọi $C$ và $S$ là các nghiệm ma trận của $Y'' + rY = 0$ với $C(\tau_j) = 1$, $C'(\tau_j) = 0$, $S(\tau_j) = 0$, $S'(\tau_j) = 1$. Ma trận $S(t)$ khả nghịch, và đoạn cuối cùng bắt đầu với đạo hàm $-S(t)^{-1} C(t) x_j$. Vậy $Q_t$ phụ thuộc liên tục vào $t$.

Theo định luật quán tính Sylvester (@thm:form-sylvester), $F = N \oplus N_0 \oplus P$, trong đó $Q_{t_*}$ xác định âm trên $N$ và xác định dương trên $P$, còn $N_0$ là không gian null của nó. Ba không gian này trực giao đối với $Q_{t_*}$. Ở đây $\dim N = i(t_*)$ và $\dim N_0 = m(t_*)$.

*Ở bên trái.* Mặt cầu đơn vị của $N$ là compact, nên $Q_t$ xác định âm trên $N$ với $t$ gần $t_*$. Do đó $i(t) \ge i(t_*)$. Với $t < t_*$ ta cũng có $i(t) \le i(t_*)$. Vậy $i(t) = i(t_*)$ với $t < t_*$ gần $t_*$.

*Ở bên phải, cận trên.* Với $t$ gần $t_*$, dạng $Q_t$ xác định dương trên $P$. Một không gian con mà trên đó nó xác định âm chỉ cắt $P$ tại $0$. Vậy $i(t) \le \dim F - \dim P = i(t_*) + m(t_*)$.

*Ở bên phải, cận dưới.* Cho $t > t_*$ gần $t_*$, và cho $x \in N \oplus N_0$, $x \ne 0$. Ta chứng minh rằng $Q_t(x) < 0$. Kéo dài $X_{t_*}$ bằng $0$ thành một trường $Y$ trên $[0, t]$. Khi đó $I(Y, Y) = Q_{t_*}(x) \le 0$, và $Y = X_t$ trên $[0, \tau_j]$. Trên $[\tau_j, t]$, cả hai trường có cùng các giá trị tại hai đầu mút, và $X_t$ là một trường Jacobi. Vậy $Q_t(x) \le I(Y, Y) = Q_{t_*}(x) \le 0$ theo bổ đề chỉ số. Giả sử cả hai dấu đều là đẳng thức. Khi đó $x \in N_0$, và $Y = X_t$ là một trường Jacobi trên $[\tau_j, t]$. Nó bằng $0$ trên $[t_*, t]$, nên bằng $0$ trên $[\tau_j, t]$. Vậy $X_{t_*}$, vốn là một trường Jacobi trên $[0, t_*]$ vì $x \in N_0$, bằng $0$ trên $[\tau_j, t_*]$ và do đó ở mọi nơi. Điều này mâu thuẫn với $x \ne 0$. Vậy $Q_t$ xác định âm trên $N \oplus N_0$, và $i(t) \ge i(t_*) + m(t_*)$.

Do đó $i(t) = i(t_*) + m(t_*)$ với $t > t_*$ gần $t_*$. Vậy $i$ là một hàm bậc thang, liên tục trái, với bước nhảy $m(t_*)$ ngay sau mỗi thời điểm liên hợp $t_*$. Tổng các bước nhảy trước $b$ là @eq:svar-morse.
:::

## Mặt cầu

::: example ex:svar-sphere-index (Chỉ số trên một mặt cầu)
Trên $S^n$, $n \ge 2$, các điểm liên hợp trên một đường trắc địa có tốc độ đơn vị nằm tại các thời điểm $j\pi$, mỗi điểm có bội $n - 1$ (@ex:jac-sphere). Vậy một đường trắc địa có độ dài $L$ có chỉ số $(n - 1) \cdot \#\{j \ge 1 : j\pi < L\}$. Ta có thể kiểm tra điều này mà không cần định lý. Với một trường đơn vị song song $E \perp \gamma'$ và $j \ge 1$, trường $V_j = \sin\frac{j\pi t}{L} E$ có
$$ I(V_j, V_j) = \lambda_j \int_0^L |V_j|^2 \, dt , \qquad \lambda_j = \frac{j^2 \pi^2}{L^2} - 1 . $$ {#eq:svar-eigenvalues}
Các trường $V_j$, với mọi $j$ và với $n - 1$ trường $E$ trực chuẩn, trực giao đối với $I$. Theo chuỗi Fourier, mỗi $V \in \mathcal{V}$ là một tổng $\sum a_j V_j$, và $V'$ là tổng của các $a_j V_j'$ theo trung bình. Vậy $I(V, V) = \sum a_j^2 I(V_j, V_j)$, và chỉ số là số các $\lambda_j$ âm, mỗi số được đếm $n - 1$ lần (@fig:svar-index). Trên $S^3$, chỉ số là $0$, $2$, $4$ và $6$ với $L = 3$, $4$, $7$ và $10$.
:::

::: figure fig:svar-index {fig=g8-svar-index width=1.0}
(a) Các số $\lambda_1, \lambda_2, \lambda_3$ của @eq:svar-eigenvalues như các hàm của độ dài $L$. Số $\lambda_j$ bằng $0$ tại $L = j\pi$. (b) Chỉ số của một đường trắc địa có độ dài $L$ trên $S^3$. Nó nhảy thêm $2$ tại mỗi bội số của $\pi$, và tại $L = j\pi$ nó vẫn còn có giá trị nhỏ hơn.
:::

Vậy chỉ số dương đúng khi có một điểm liên hợp ở bên trong. Nếu không có điểm nào như vậy, nhưng $\gamma(b)$ liên hợp với $\gamma(0)$, thì $I(V, V) = 0$ với một $V \ne 0$ nào đó trong $\mathcal{V}$, và biến phân bậc hai không cho kết luận.

::: check chk:svar-index
1. Chỉ số của một đường trắc địa có độ dài $10$ trong $\mathbb{R}^n$ là bao nhiêu, và trong $S^2 \times \mathbb{R}$ dọc theo một đường tròn lớn của nhân tử thứ nhất là bao nhiêu?
2. Một đường trắc địa có độ dài đúng $2\pi$ trên $S^4$: chỉ số của nó và số chiều của không gian null của $I$ là bao nhiêu?
3. Chứng minh của định lý chỉ số dùng ở đâu việc bội tại đầu mút $b$ không được tính?
:::
