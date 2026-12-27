---
title: "Dung lượng"
source: content/P5-information-theory/07-channel-capacity/03-cpty-capacity.md
source_hash: "2643bcf5"
translator: agent
reviewed_by: ""
---

Tự nhiên cho kênh, còn bên gửi chọn phân phối của đầu vào. Vậy ta lấy thông tin lớn nhất trên mọi phân phối đầu vào.

::: definition def:cpty-capacity (Dung lượng của kênh) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$ với các bảng chữ cái hữu hạn. **Dung lượng của kênh** $W$ là
$$ C(W) = \max_{p} I(p, W) , $$ {#eq:cpty-capacity}
trong đó giá trị lớn nhất lấy trên mọi phân phối $p$ trên $\mathcal{X}$. Một phân phối $p$ với $I(p, W) = C(W)$ là một *phân phối đầu vào tốt nhất*.
:::

Đơn vị là bit trên mỗi lần dùng kênh. Ta viết $C$ nếu đã rõ kênh nào. Định nghĩa này cần một chứng minh, vì một tập số có thể có cận trên mà không có phần tử lớn nhất.

::: theorem thm:cpty-exists (Giá trị lớn nhất tồn tại) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$ với các bảng chữ cái hữu hạn.

1. Có một phân phối đầu vào tốt nhất. Tập tất cả các phân phối đầu vào tốt nhất là tập đóng và lồi.
2. Ta có $0 \le C \le \log \min(|\mathcal{X}|, |\mathcal{Y}|)$.
3. Ta có $C = 0$ khi và chỉ khi mọi hàng của $W$ bằng nhau.
:::

::: proof
*Phần 1.* Các phân phối trên $\mathcal{X}$ lập thành tập $\Delta$ gồm mọi vectơ trong $\mathbb{R}^{|\mathcal{X}|}$ có các thành phần ít nhất bằng 0 và có tổng bằng 1. Tập này bị chặn và đóng, nên nó compact theo @thm:cpt-heine-borel. Hàm $p \mapsto I(p, W)$ liên tục trên $\Delta$ theo @prop:mutu-continuous. Vậy hàm này có giá trị lớn nhất theo @thm:mcont-extreme-value.

Cho $p_k$ là các phân phối tốt nhất với $p_k \to p$. Khi đó $p \in \Delta$, và $I(p, W) = \lim I(p_k, W) = C$. Vậy tập các phân phối tốt nhất là đóng. Cho $p$ và $p'$ là các phân phối tốt nhất và $0 \le \lambda \le 1$. Hàm này lõm (@thm:mutu-concave-convex), nên
$$ I(\lambda p + (1 - \lambda) p', W) \ge \lambda C + (1 - \lambda) C = C . $$
Vế trái không vượt quá $C$, nên hỗn hợp này cũng là một phân phối tốt nhất.

*Phần 2.* Theo @prop:mutu-forms, $I(X; Y) \le H(X)$ và $I(X; Y) \le H(Y)$. Theo @thm:entr-bounds, hai entropy này lần lượt không vượt quá $\log |\mathcal{X}|$ và $\log |\mathcal{Y}|$. Và $I(p, W) \ge 0$ với mỗi $p$, vì đây là một trung bình của các độ phân kỳ.

*Phần 3.* Nếu mọi hàng đều bằng $r$, thì $pW = r$ với mỗi $p$, và mọi độ phân kỳ trong @eq:cpty-mean đều bằng 0. Vậy $C = 0$. Ngược lại, giả sử $C = 0$. Lấy phân phối đều $u$ trên $\mathcal{X}$. Khi đó
$$ 0 = I(u, W) = \sum_{x} \frac1{|\mathcal{X}|} D(W_x \,\Vert\, uW) . $$
Không có số hạng nào âm, nên mỗi số hạng đều bằng 0. Theo @thm:mutu-nonnegative, $W_x = uW$ với mỗi $x$, và mọi hàng bằng nhau.
:::

Một kênh chỉ có một chữ cái đầu vào có $C = 0$ theo phần 3, đúng như phải thế. Không có gì để chọn, nên không có gì để nói.

Phân phối tốt nhất không nhất thiết duy nhất. Với máy chữ, ta đã tìm được hai phân phối: phân phối đều trên mọi phím và phân phối đều trên các phím được chọn theo cách cứ hai phím lấy một phím. Theo phần 1, mỗi hỗn hợp của hai phân phối này cũng là một phân phối tốt nhất. Lý do là đối với máy chữ, thông tin chỉ phụ thuộc vào phân phối đầu ra, theo @eq:cpty-typewriter, và mọi phân phối đầu vào này đều cho đầu ra có phân phối đều.

@fig:cpty-mutual cho thấy hàm mà ta lấy giá trị lớn nhất, với ba kênh. Mỗi đường cong đều lõm, nên không có đỉnh thứ hai nào có thể đánh lừa việc tìm kiếm. Với hai kênh đầu tiên, phân phối tốt nhất là phân phối của bit cân đối. Với kênh Z thì không phải vậy. Đầu vào 1 chịu nhiễu, và bên gửi tốt nhất dùng đầu vào này ít hơn. Đường cong của kênh Z có đỉnh tại 0.4, như ta tính trong @sec:cpty-examples.

::: figure fig:cpty-mutual {fig=p5-cpty-mutual width=1.0}
Thông tin $I(p, W)$ của ba kênh với các đầu vào 0 và 1, theo xác suất của đầu vào 1. Kênh nhị phân đối xứng có nhiễu 0.1, kênh xóa có $\alpha = 0.6$, và kênh Z có sai số $\frac12$. Các chấm đánh dấu các giá trị lớn nhất.
:::

::: example ex:cpty-noiseless (Khi không có gì bị mất)
Giả sử không có hai hàng nào của $W$ cùng dương tại một cột. Khi đó đầu ra xác định đầu vào, nên $H(X \mid Y) = 0$ và $I(X; Y) = H(X)$. Giá trị lớn nhất là $\log |\mathcal{X}|$, và chỉ phân phối đều đạt tới giá trị này.

Mệnh đề đảo cũng đúng. Nếu $C = \log |\mathcal{X}|$, thì một phân phối tốt nhất có $H(X) - H(X \mid Y) = \log |\mathcal{X}|$. Vậy $H(X) = \log |\mathcal{X}|$ và $H(X \mid Y) = 0$. Phân phối này là phân phối đều, nên mỗi chữ cái đầu vào đều xuất hiện, và đầu ra xác định chữ cái đó. Vì vậy hai hàng khác nhau không có cột chung nào mà cả hai phần tử đều dương.
:::

::: pitfall pit:cpty-largest-entropy (Entropy đầu vào lớn nhất không phải là mục tiêu)
Phân phối đều đưa nhiều thông tin nhất vào kênh, nhưng phân phối tốt nhất lấy ra được nhiều thông tin nhất. Với kênh Z có sai số $\frac12$, phân phối đều cho 0.3113 bit, còn phân phối tốt nhất cho 0.3219 bit.
:::

::: check chk:cpty-capacity
1. Một kênh có ba đầu vào, và các hàng là $(\frac12, \frac12, 0, 0)$, $(0, 0, 1, 0)$ và $(0, 0, 0, 1)$. Tìm $C$ mà không cần tính toán.
2. Một kênh có 100 đầu vào và 2 đầu ra. Dung lượng $C$ có thể lớn đến đâu, và khi nào nó lớn như vậy?
3. Vì sao giá trị lớn nhất trong định nghĩa không thay đổi nếu ta chỉ cho phép các phân phối có các thành phần hữu tỉ và viết cận trên đúng?
:::
