---
title: "Hàm Green của một toán tử thô"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/07-edg-green.md
source_hash: "d5357f7a"
translator: agent
reviewed_by: ""
---

## Một điện tích điểm trong một môi trường thô

Tính liên tục Hölder so sánh hai giá trị của một nghiệm. Dưới đây là một kết quả cùng loại cho một nguồn điểm. Trong mục này ma trận $A$ đối xứng, và $n \ge 3$. Chúng tôi phát biểu các kết quả và không chứng minh chúng. Không chương nào về sau dùng đến chúng.

::: example ex:edg-green-constant (Một ma trận hằng)
Cho $A$ là một ma trận hằng, đối xứng và xác định dương. Phép thế $x = A^{1/2} y$ biến $\operatorname{div}(A \nabla u)$ thành $\Delta u$ theo biến $y$. Vậy nghiệm cơ bản của $-\operatorname{div}(A \nabla)$ trên $\mathbb{R}^n$ là
$$ \Phi_A(x) = \frac{1}{n (n - 2) \, \omega_n \sqrt{\det A}} \, \big( A^{-1} x \cdot x \big)^{\frac{2 - n}{2}} . $$ {#eq:edg-constant-green}
Các mặt mức của nó là các elipxoit. Nếu $a_0 |\xi|^2 \le A \xi \cdot \xi \le a_1 |\xi|^2$, thì $\frac{|x|^2}{a_1} \le A^{-1} x \cdot x \le \frac{|x|^2}{a_0}$. Vậy $\Phi_A$ nằm giữa hai bội của $|x|^{2-n}$, và các thừa số chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
:::

Với một ma trận thay đổi từ điểm này sang điểm khác thì không có công thức nào. Nhưng hai cận vẫn đúng.

::: remark rem:edg-green (Các cận cho hàm Green)
Cho $U$ bị chặn và liên thông. Có đúng một hàm $G_A(x, y) > 0$ với $x \ne y$ trong $U$ sao cho với mỗi $f$ bị chặn, nghiệm yếu $u \in H_0^1(U)$ của $-\operatorname{div}(A \nabla u) = f$ là $u(x) = \int_U G_A(x, y) f(y) \, dy$. Nó đối xứng, và với $x \ne y$ trong $U$
$$ c \, |x - y|^{2 - n} \le G_A(x, y) \le C \, |x - y|^{2 - n} , \qquad \text{bất đẳng thức bên trái đúng nếu } |x - y| \le \tfrac12 \operatorname{dist}(y, \partial U) . $$ {#eq:edg-green}
Các hằng số $c, C > 0$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$. Năm 1963, Littman, Stampacchia và Weinberger chứng minh các cận loại này [@littman1963]. Ở dạng @eq:edg-green, chúng có trong bài báo của Grüter và Widman [@gruterwidman1982].
:::

Số mũ Hölder của $u$ phụ thuộc vào $A$, và nó có thể rất nhỏ. Số mũ $2 - n$ của điểm kỳ dị thì hoàn toàn không phụ thuộc vào $A$. Đây là lý do. Thông lượng của một điện tích đơn vị qua mỗi mặt cầu nhỏ quanh $y$ là $1$, và bất đẳng thức Harnack cho thấy trên mỗi mặt cầu $\{ |x - y| = r \}$, các giá trị của $G_A(\cdot, y)$ chỉ sai khác nhau một thừa số bị chặn. Nếu độ lớn của nó ở đó là $s(r)$, thì năng lượng giữa hai bán kính $r$ và $2r$ xấp xỉ $r^{n-2} s(r)^2$. Cùng năng lượng đó bằng độ giảm của $G_A$ nhân với thông lượng, nên nó xấp xỉ $s(r)$. Hai số này khớp nhau nếu $s(r)$ xấp xỉ $r^{2-n}$.

## Cùng những điểm chính quy

Một điểm biên $x_0 \in \partial U$ là *chính quy* đối với $-\operatorname{div}(A \nabla)$ nếu nghiệm nhận giá trị $g(x_0)$ tại $x_0$ với mỗi $g$ liên tục. Theo tiêu chuẩn Wiener (@rem:pgn-wiener), các điểm chính quy đối với $\Delta$ được xác định bởi điện dung của các tập $E_j = \{ y \notin U : |y - x_0| \le 2^{-j} \}$. Với một tập compact $E$, đặt
$$ \operatorname{cap}_A(E) = \inf \int_{\mathbb{R}^n} A \nabla v \cdot \nabla v \, dx , $$
trong đó $v$ chạy trên các hàm trong $C_c^\infty(\mathbb{R}^n)$ với $v \ge 1$ trên $E$. Khi $A = I$, đây là điện dung của N9 dưới dạng một năng lượng, và
$$ a_0 \operatorname{cap}(E) \le \operatorname{cap}_A(E) \le a_1 \operatorname{cap}(E) . $$ {#eq:edg-capacity}
Vậy chuỗi Wiener của $\operatorname{cap}_A$ và chuỗi Wiener của $\operatorname{cap}$ cùng hội tụ hoặc cùng phân kỳ. Một định lý khác trong [@littman1963] nói rằng tiêu chuẩn Wiener cũng đúng cho $-\operatorname{div}(A \nabla)$. Do đó *một điểm chính quy đối với $-\operatorname{div}(A \nabla)$ khi và chỉ khi nó chính quy đối với $\Delta$*. Nếu một căn phòng với một hình dạng nào đó không có góc lạnh khi làm bằng một vật liệu, thì nó cũng không có góc lạnh khi làm bằng bất kỳ hỗn hợp vật liệu nào.

Một phần bù dày là nhiều hơn hẳn những gì tiêu chuẩn Wiener cần. Nếu $|E_j| \ge \theta \, 2^{-jn}$, thì áp dụng @thm:esm-sobolev cho các hàm $v$, ta được $\operatorname{cap}(E_j) \ge c \, |E_j|^{(n-2)/n} \ge c' \, 2^{-j(n-2)}$, và mỗi số hạng của chuỗi ít nhất là $c'$.

## Con đường của Nash

Nash tìm ra định lý về tính liên tục Hölder bằng một con đường khác, qua phương trình truyền nhiệt $\partial_t u = \operatorname{div}(A \nabla u)$. Gọi $u$ là nghiệm của nó trên $\mathbb{R}^n$ với toàn bộ nhiệt lúc đầu tập trung tại một điểm: $u \ge 0$ và $\int u \, dx = 1$ với mọi $t > 0$. Đặt $E(t) = \int u^2 \, dx$. Khi đó
$$ E'(t) = -2 \int A \nabla u \cdot \nabla u \, dx \le -2 a_0 \lVert \nabla u \rVert^2 . $$
Bất đẳng thức Nash $\lVert v \rVert^{2 + 4/n} \le C \lVert \nabla v \rVert^2 \, \lVert v \rVert_{L^1}^{4/n}$ biến điều này thành $E' \le -c E^{1 + 2/n}$. Vậy $E(t) \le C t^{-n/2}$. Đây là tốc độ giảm của nhân nhiệt, với mỗi $A$ đo được. @exr:edg-nash chứng minh các bước này. Phần khó trong bài báo của Nash là một cận dưới: nhiệt không ở lại trong một tập mỏng. Từ cận này, ông suy ra rằng $u$ liên tục Hölder.

Aronson hoàn thiện bức tranh năm 1967 [@aronson1967]. Gọi $p_t(x, y)$ là nhiệt độ tại $x$ vào thời điểm $t$, nếu một đơn vị nhiệt xuất phát từ $y$. Khi đó
$$ c \, t^{-n/2} e^{-|x - y|^2 / (ct)} \le p_t(x, y) \le C \, t^{-n/2} e^{-|x - y|^2 / (Ct)} . $$ {#eq:edg-aronson}
Vậy nhiệt lan truyền qua mỗi môi trường thô giống như qua một môi trường đồng đều, sai khác các hằng số. Thế của một điện tích đứng yên là tổng theo mọi thời điểm của lượng nhiệt mà một nguồn điểm tạo ra. Với mỗi $b > 0$
$$ \int_0^\infty t^{-n/2} e^{-b r^2 / t} \, dt = b^{1 - n/2} \, \Gamma \big( \tfrac n2 - 1 \big) \, r^{2 - n} , $$ {#eq:edg-time-integral}
điều này thấy được bằng phép thế $s = b r^2 / t$. Vậy @eq:edg-aronson cho hai cận $r^{2-n}$ của @eq:edg-green trên toàn không gian.

::: check chk:edg-green
1. Trong @eq:edg-constant-green, cho $A = 4I$ và $n = 3$. Hãy so sánh $\Phi_A$ với $\Phi$.
2. Vì sao bất đẳng thức bên trái trong @eq:edg-green cần một điều kiện về $y$?
3. Phương trình $E' = -c E^{1 + 2/n}$ cho lũy thừa nào của $t$ khi $t$ lớn, nếu $n = 3$?
4. @eq:edg-capacity có chứng tỏ rằng đầu mút của gai Lebesgue không chính quy với mỗi $A$ không?
:::
