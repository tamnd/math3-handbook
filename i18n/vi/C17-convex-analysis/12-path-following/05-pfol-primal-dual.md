---
title: "Gốc và đối ngẫu cùng một lúc"
source: content/C17-convex-analysis/12-path-following/05-pfol-primal-dual.md
source_hash: "494d5a92"
translator: agent
reviewed_by: ""
---

Phương pháp của @sec:pfol-milestone chỉ làm việc với bài toán gốc. Điểm đối ngẫu $y_i = 1/(t s_i)$ của nó ở @sec:pfol-opening có được mà không tốn gì, nhưng tại một điểm nằm ngoài đường trung tâm, điểm đối ngẫu này không thỏa đúng các ràng buộc của bài toán đối ngẫu. Với các [[conic-program|quy hoạch nón]], điểm đối ngẫu chấp nhận được một cách chính xác, và nó cho một chứng chỉ ở mọi bước.

Từ đây trở đi, $K \subset \mathbb{R}^N$ là một nón chính thường (@def:cprg-proper-cone) và $\varphi$ là một hàm chắn tự tương hợp thuần nhất lôgarit với tham số $\nu$ cho $K$ (@def:scbr-log-homogeneous). Vậy $\varphi(\tau x) = \varphi(x) - \nu \log \tau$. Khi đó $\varphi$ là một hàm chắn với tham số $\nu$, và $\langle \varphi'(x), x \rangle = - \nu$ (@prop:scbr-homogeneous). Bài toán gốc và bài toán đối ngẫu (@def:cprg-conic-program) là
$$ \text{(P)} \ \min \{ \langle c, x \rangle : A x = b, \ x \in K \} , \qquad \text{(D)} \ \max \{ \langle b, y \rangle : s = c - A^* y \in K^* \} , $$
trong đó ánh xạ tuyến tính $A$ là toàn ánh. Ta giả sử cả hai bài toán chấp nhận được ngặt: có $\hat x \in \operatorname{int} K$ với $A \hat x = b$, và có $\hat y$ với $\hat s = c - A^* \hat y \in \operatorname{int} K^*$.

Theo @prop:scbr-homogeneous, $\varphi''(x)$ xác định dương và $- \varphi'(x) \in \operatorname{int} K^*$ với mọi $x \in \operatorname{int} K$. Vậy gradient của hàm chắn cho một điểm đối ngẫu.

::: theorem thm:pfol-conic-path (Đường trung tâm gốc-đối ngẫu) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Với mọi $t > 0$, hàm $t \langle c, x \rangle + \varphi(x)$ có một điểm cực tiểu duy nhất $x(t)$ trên tập các $x \in \operatorname{int} K$ với $A x = b$. Có một $y(t)$ duy nhất với
$$ t \, s(t) = - \varphi'(x(t)) , \qquad s(t) = c - A^* y(t) , $$ {#eq:pfol-conic-centrality}
và $s(t) \in \operatorname{int} K^*$. [[duality-gap|Khe đối ngẫu]] bằng đúng
$$ \langle c, x(t) \rangle - \langle b, y(t) \rangle = \langle s(t), x(t) \rangle = \frac{\nu}{t} . $$
:::

::: proof
Với $x$ chấp nhận được ta có $\langle c, x \rangle = \langle \hat s, x \rangle + \langle b, \hat y \rangle$. Vì $\hat s \in \operatorname{int} K^*$, tính compact cho một $\delta > 0$ với $\langle \hat s, x \rangle \ge \delta \lvert x \rvert$ trên $K$. Viết $x = \rho z$ với $\rho = \langle \hat s, x \rangle$. Khi đó $z$ nằm trong tập compact $\{ z \in K : \langle \hat s, z \rangle = 1 \}$, trên đó hàm lồi $\varphi$ bị chặn dưới bởi một hàm afin, nên bởi một hằng số $m$ nào đó. Tính thuần nhất lôgarit cho
$$ t \langle c, x \rangle + \varphi(x) \ge t \rho - \nu \log \rho + m + t \langle b, \hat y \rangle . $$
Vế phải tiến tới $+\infty$ khi $\rho \to 0$ và khi $\rho \to \infty$, và $\varphi$ tiến tới $+\infty$ tại biên của $K$. Vậy các tập mức dưới trên tập chấp nhận được là compact, và có một điểm cực tiểu. Nó là duy nhất, vì $\varphi''$ xác định dương.

Tại điểm cực tiểu, gradient $t c + \varphi'(x(t))$ triệt tiêu trên hạt nhân của $A$, nên nó nằm trong ảnh của $A^*$. Vì $A$ là toàn ánh nên $A^*$ là đơn ánh, và có một $y(t)$ duy nhất với $t c + \varphi'(x(t)) = t A^* y(t)$. Đây là @eq:pfol-conic-centrality, và $s(t) \in \operatorname{int} K^*$ theo @prop:scbr-homogeneous. Cuối cùng, $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle = \langle s, x \rangle$ với $x$ chấp nhận được, và $\langle s(t), x(t) \rangle = - \langle \varphi'(x(t)), x(t) \rangle / t = \nu / t$.
:::

Đường cong $t \mapsto (x(t), y(t), s(t))$ là **đường trung tâm của quy hoạch nón**. Với $K = \mathbb{R}^n_+$ và $\varphi(x) = - \sum_i \log x_i$, @eq:pfol-conic-centrality nói rằng $x_i(t) s_i(t) = 1/t$ với mỗi $i$. Với $K = \mathbb{S}^n_+$ và $\varphi(X) = - \log \det X$, nó nói rằng $X(t) S(t) = I/t$. Trong cả hai trường hợp $\nu = n$. Một phương pháp bám theo đường này biết khe chính xác $\nu/t$ tại các điểm của đường, và gần đường nó có một điểm đối ngẫu chấp nhận được.

::: example ex:pfol-sdp-path (Một đường nửa xác định)
Cực đại hóa $2 x_{12}$ trên các ma trận $X \in \mathbb{S}^2_+$ với $x_{11} = x_{22} = 1$. Ở dạng (P), $C = - \left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$ và $S = C - \operatorname{Diag}(y)$. Viết $x = x_{12}$. Phần tử ngoài đường chéo của $S = X^{-1}/t$ cho $x = t (1 - x^2)$, nên
$$ x(t) = \frac{\sqrt{1 + 4 t^2} - 1}{2 t} , \qquad S(t) = \begin{pmatrix} 1/x & -1 \\ -1 & 1/x \end{pmatrix} , $$
và $\langle S, X \rangle = 2/x - 2x = 2/t$. Khi $t \to \infty$, $X(t)$ tiến tới ma trận $X^*$ gồm toàn số một và $S(t)$ tiến tới $S^* = \left( \begin{smallmatrix} 1 & -1 \\ -1 & 1 \end{smallmatrix} \right)$. Cả hai có hạng $1$, và $X^* + S^* = 2I$. Vậy giới hạn là một cặp [[strict-complementarity|bù chặt]]: $X^* S^* = 0$, như điều kiện bù đòi hỏi (@prop:cdfr-slackness), và $X^* + S^*$ xác định dương.
:::

## Giới hạn của đường

Với quy hoạch tuyến tính và [[semidefinite-program|quy hoạch nửa xác định]], đường có một điểm giới hạn tốt hơn một nghiệm tùy ý. Viết $\preceq$ cho thứ tự của $\mathbb{S}^n$, và coi một vectơ $x \ge 0$ là ma trận đường chéo có các phần tử $x_i$.

::: theorem thm:pfol-limit (Giới hạn của đường trung tâm) {lean="none: Mathlib không có đường trung tâm"}
Cho (P) là một quy hoạch tuyến tính ở dạng chuẩn hoặc một quy hoạch nửa xác định, cả hai chấp nhận được ngặt, với $\nu = n$. (a) Đường bị chặn với $t \ge 1$. Mọi điểm giới hạn $(X^*, S^*)$ khi $t \to \infty$ là một cặp nghiệm tối ưu với $X' \preceq n X^*$ và $S' \preceq n S^*$ với mọi $X'$ và $S'$ tối ưu. Vậy $X^*$ có hạng lớn nhất trong các nghiệm tối ưu, và cặp này bù chặt khi có một cặp tối ưu bù chặt. (b) Với một quy hoạch tuyến tính, đường hội tụ. Cho $B$ là tập các $i$ sao cho $x'_i > 0$ với một $x'$ tối ưu nào đó. Khi đó $x^*$ là điểm cực đại duy nhất của $\prod_{i \in B} x_i$ trên mặt tối ưu, và $s^*$ có cùng tính chất đó với bài toán đối ngẫu.
:::

::: proof
(a) Với $X'$ và $S'$ chấp nhận được, $X(t) - X'$ nằm trong hạt nhân của $A$ và $S(t) - S'$ nằm trong ảnh của $A^*$. Hai không gian này trực giao, nên $\langle X(t) - X', S(t) - S' \rangle = 0$, tức là
$$ \langle X', S(t) \rangle + \langle X(t), S' \rangle = \frac{n}{t} + \langle X', S' \rangle . $$ {#eq:pfol-orthogonal}
Với $X' = \hat X$ và $S' = \hat S$, số hạng $\langle X(t), \hat S \rangle$ bị chặn, và $\langle X, \hat S \rangle \ge \delta \lvert X \rvert$ trên $K$ chặn $X(t)$. Cùng lập luận đó chặn $S(t)$. Một điểm giới hạn chấp nhận được và có $\langle X^*, S^* \rangle = 0$, nên cả hai phần là tối ưu theo đối ngẫu yếu (@prop:cprg-weak-duality). Bây giờ cho $X'$ và $S'$ tối ưu. Cả hai bài toán chấp nhận được ngặt, nên các giá trị tối ưu của chúng bằng nhau (@thm:cdfr-conic-duality) và $\langle X', S' \rangle = 0$. Cả hai số hạng ở vế trái của @eq:pfol-orthogonal đều không âm. Vì $S(t) = X(t)^{-1}/t$, điều này cho $\operatorname{tr} \big( X(t)^{-1/2} X' X(t)^{-1/2} \big) \le n$. Một ma trận nửa xác định dương không lớn hơn vết của nó nhân với $I$, nên $X' \preceq n X(t)$, và khi qua giới hạn $X' \preceq n X^*$. Nếu $X^* v = 0$ thì $v^{\mathsf{T}} X' v = 0$ và $X' v = 0$. Vậy hạt nhân của $X^*$ nằm trong hạt nhân của $X'$. Cận cho $S'$ có được một cách đối xứng. Nếu $X' + S'$ xác định dương thì $X^* + S^* \succeq (X' + S')/n$ cũng vậy.

(b) Theo (a) và định lý Goldman và Tucker (@thm:lpcx-goldman-tucker), mỗi điểm giới hạn có $x^*_i > 0$ khi và chỉ khi $i \in B$ và $s^*_i > 0$ khi và chỉ khi $i \notin B$. Cố định một điểm giới hạn $(x^*, s^*)$ dọc theo $t_k \to \infty$, và cho $x'$ tối ưu. Đặt $S' = s^*$ trong @eq:pfol-orthogonal và nhân với $t$. Vì $t x_i(t) s_i(t) = 1$,
$$ \sum_i \frac{x'_i}{x_i(t)} + \sum_i \frac{s^*_i}{s_i(t)} = n . $$
Khi $t = t_k \to \infty$, tổng thứ hai tiến tới $n - \lvert B \rvert$, và $x'_i = 0$ với $i \notin B$. Vậy $\sum_{i \in B} x'_i / x^*_i = \lvert B \rvert$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $\prod_{i \in B} x'_i / x^*_i \le 1$, với dấu bằng chỉ khi $x'_B = x^*_B$. Vậy $x^*$ là điểm cực đại duy nhất, và mọi điểm giới hạn có cùng $x^*$. Vì đường bị chặn nên nó hội tụ. Phần đối ngẫu có được một cách đối xứng.
:::

Vậy đường của một quy hoạch tuyến tính kết thúc tại tâm giải tích của mặt tối ưu, ứng với hàm chắn lôgarit của các tọa độ trong $B$. Với bài toán quy hoạch của cuốn sách, các giá đối ngẫu $p = (2 - 3 \tau, \tau, 1 + 2 \tau)$, $0 \le \tau \le 2/3$, tạo thành mặt tối ưu (@ex:lpcx-volume-program). Điểm cực đại của $(2 - 3\tau) \tau (1 + 2\tau)$ là nghiệm của $9 \tau^2 - \tau - 1 = 0$, nên $\tau = (1 + \sqrt{37})/18$ và $p = (0.8195, 0.3935, 1.7870)$. Chương trình của chương này tìm ra các số này tại $t = 10^7$. @fig:pfol-elliptope vẽ một đường kết thúc tại một ma trận hạng $2$. Khi không có cặp tối ưu nào của một quy hoạch nửa xác định là bù chặt, đường có thể đến giới hạn của nó chậm hơn nhiều (@exr:pfol-not-strict).

::: figure fig:pfol-elliptope {fig=c17-pfol-elliptope width=0.85}
Đường trung tâm của $\min \{ 2 a + 2 b + 4 c \}$ trên các ma trận tương quan có các phần tử $a$, $b$, $c$ ở trên đường chéo. Đường cong nét đứt, bên trong khối, là đường trung tâm. Nó đi từ tâm giải tích $I$ tại gốc tọa độ đến nghiệm duy nhất $(-1/4, -1/4, -7/8)$, một ma trận hạng $2$ trên biên.
:::

Không cần biết trước các điểm chấp nhận được ngặt. Ye, Todd và Mizuno đặt một quy hoạch tuyến tính và bài toán đối ngẫu của nó vào trong một bài toán quy hoạch tự đối ngẫu lớn hơn [@yetoddmizuno1994]. Phương pháp của họ không cần giả thiết nào về các điểm chấp nhận được hay các điểm trong, và khi không có nghiệm, nó phát hiện rằng ít nhất một trong hai bài toán không có điểm chấp nhận được. @exr:pfol-embedding xét mô hình thuần nhất của Goldman và Tucker, phần cốt lõi của bài toán quy hoạch của họ.

::: check chk:pfol-primal-dual
(a) Với $K = \mathbb{R}^n_+$, hãy tính $- \varphi'(x)$ và kiểm tra trực tiếp rằng nó nằm trong $\operatorname{int} K^*$. (b) Trong @ex:pfol-sdp-path, hãy tính $x(1)$ và khe tại $t = 1$. (c) Tại sao @thm:pfol-limit (b) cần định lý Goldman và Tucker, mà không chỉ phần (a)?
:::
