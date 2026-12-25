---
title: "Khi không có nghiệm"
source: content/N9-partial-differential-equations/04-green-poisson/07-pgn-irregular.md
source_hash: "52c191ad"
translator: agent
reviewed_by: ""
---

## Một điểm duy nhất

Tập đơn giản nhất có một điểm biên không chính quy là một hình cầu bỏ đi tâm của nó.

::: example ex:pgn-punctured-ball (Hình cầu thủng)
Cho $U = \{ x \in \mathbb{R}^3 : 0 < |x| < 1 \}$. Biên của nó là mặt cầu đơn vị cùng với điểm $0$. Cho $g = 0$ trên mặt cầu và $g(0) = 1$. Hàm $g$ này liên tục trên $\partial U$, vì $0$ là một điểm cô lập của $\partial U$. Ta tính nghiệm Perron. Hằng số $0$ thuộc $S_g$, nên $u_g \ge 0$.

Cho $v \in S_g$ và $\varepsilon > 0$. Hàm $q(x) = \varepsilon \big( \frac{1}{|x|} - 1 \big)$ điều hòa trên $U$ và bằng $0$ trên mặt cầu. Với $|x| = s$ và $s \le \frac{\varepsilon}{1 + \varepsilon}$, nó không nhỏ hơn $1$. Vì $v \le 1$, phép so sánh trên vỏ cầu $s < |x| < 1$ cho $v \le q$ ở đó. Điều này đúng với mọi $s$ nhỏ, nên $v \le q$ trên $U$. Cho $\varepsilon \to 0$. Khi đó $v \le 0$.

Vậy $u_g = 0$, và $u_g(x)$ không dần tới $g(0) = 1$. Điểm $0$ không chính quy. Theo @thm:pgn-perron, bài toán Dirichlet với $g$ này không có nghiệm.
:::

Nói theo ngôn ngữ vật lý, ta không thể giữ một điểm duy nhất ở nhiệt độ $1$ và dùng nó để làm ấm hình cầu. Nhiệt lượng mà một hình cầu ấm rất nhỏ tỏa ra dần tới $0$ cùng với bán kính của nó. Cùng chứng minh đó dùng được trong mỗi số chiều $n \ge 2$, với $\Phi$ thay cho $\frac{1}{|x|}$, và @exr:pgn-punctured-disc xét trường hợp $n = 2$.

## Một cái gai mảnh

Một tập cũng có thể không chính quy tại đầu mút của một cây kim mảnh chĩa vào trong nó. Lebesgue đã tìm ra một miền như vậy trong không gian [@lebesgue1912].

::: example ex:pgn-spine (Gai Lebesgue)
Đặt các điện tích trên đoạn thẳng từ $0$ tới $e_1$ trong $\mathbb{R}^3$, với một mật độ bằng $0$ tại điểm $0$:
$$ w(x) = \int_0^1 \frac{t \, dt}{|x - t e_1|} . $$ {#eq:pgn-spine}
Hàm này điều hòa và dương ở ngoài đoạn thẳng. Tại các điểm $t e_1$ với $0 < t < 1$, nó dần tới $\infty$, vì mật độ dương ở đó. Ở phía bên kia, tại $x = -s e_1$ với $s > 0$, giá trị của nó là $\int_0^1 \frac{t}{t + s} \, dt < 1$, và giá trị này dần tới $1$ khi $s \to 0$. Các giá trị vô hạn và giá trị $1$ gặp nhau tại $0$, và mọi giá trị nằm giữa chúng đều xuất hiện gần $0$.

Gọi $U$ là tập các $x$ với $|x| < \frac12$ không nằm trên đoạn thẳng và có $w(x) < 2$. Ta đã bỏ đi khỏi hình cầu một cái gai đóng có đầu mút tại $0$ (@fig:pgn-spine). Tại độ cao $x_1 > 0$, bán kính của gai xấp xỉ bằng $2\sqrt{x_1(1 - x_1)} \, e^{-(1 + 2x_1)/(2x_1)}$. Với $x_1 = 0.3$ giá trị này là $0.064$, và với $x_1 = 0.1$ nó là $0.0015$.

Cho $g = w$ trên $\partial U$ ở xa $0$, và $g(0) = 2$. Trên mặt của gai thì $w = 2$, nên $g$ liên tục. Giả sử $u$ giải bài toán Dirichlet cho $U$ và $g$. Khi đó $u - w$ điều hòa và bị chặn trên $U$, và nó dần tới $0$ tại mọi điểm biên trừ $0$. Với $\varepsilon > 0$, các hàm $\pm(u - w) - \frac{\varepsilon}{|x|}$ có giới hạn không vượt quá $0$ tại các điểm này, và chúng dần tới $-\infty$ tại $0$. Nguyên lý cực đại cho thấy chúng không vượt quá $0$. Cho $\varepsilon \to 0$. Khi đó $u = w$. Nhưng $w \to 1$ trên nửa trục âm, còn $g(0) = 2$. Vậy không có nghiệm.
:::

::: figure fig:pgn-spine {fig=n9-pgn-spine width=0.75}
Một lát cắt qua trục của hình cầu bán kính $\frac12$ đã bỏ đi cái gai $w \ge 2$. Các đường cong $w = 0.8, 1, 1.2, 1.5$ được vẽ. Các tập mức nằm giữa $1$ và $2$ đều kết thúc tại đầu mút của gai, nên $w$ không có giới hạn ở đó.
:::

Nếu thay cái gai bằng một hình nón có đỉnh tại $0$ thì điểm này trở thành chính quy. Cái gai quá mảnh để giữ được nhiệt độ tại đầu mút của nó. Trong mặt phẳng, một cái gai không gây hại gì, như @exr:pgn-exterior-cone cho thấy.

## Tiêu chuẩn Wiener

Mảnh đến mức nào thì là quá mảnh? Wiener đã trả lời câu hỏi này vào năm 1924 [@wiener1924]. Cho $n \ge 3$, và cho $E$ là một tập compact. *Điện dung* $\operatorname{cap}(E)$ là tổng điện tích lớn nhất trên $E$ mà thế của nó không vượt quá $1$ ở mọi nơi. Với một hình cầu bán kính $\rho$, điện tích nằm trên mặt cầu, và $\operatorname{cap}(\bar B(0, \rho)) = n(n - 2)\omega_n \rho^{n-2}$, trong $\mathbb{R}^3$ giá trị này là $4\pi\rho$. Một điểm có điện dung $0$.

::: remark rem:pgn-wiener (Tiêu chuẩn Wiener)
Cho $U \subset \mathbb{R}^n$ bị chặn và mở, $n \ge 3$ và $x_0 \in \partial U$. Gọi $E_j$ là tập các điểm $y \notin U$ với $|y - x_0| \le 2^{-j}$. Khi đó $x_0$ là một điểm biên chính quy khi và chỉ khi
$$ \sum_{j=1}^\infty 2^{j(n-2)} \operatorname{cap}(E_j) = \infty . $$ {#eq:pgn-wiener}
Ta phát biểu điều này mà không chứng minh. Bạn có thể đọc thảo luận về nó trong [@gilbargtrudinger2001, Section 2.9], ở đó điện dung được định nghĩa qua một năng lượng. Không có kết quả nào về sau trong cuốn sách này dùng đến nó.
:::

Nếu $U$ có một hình cầu ngoài tại $x_0$ thì $E_j$ chứa một hình cầu bán kính $c \, 2^{-j}$ với một hằng số $c > 0$. Vậy mọi số hạng của chuỗi đều không nhỏ hơn một hằng số dương, và chuỗi phân kỳ. Điều tương tự đúng với một nón ngoài. Với một điểm biên cô lập, mọi số hạng từ một chỗ nào đó trở đi đều bằng $0$. Với cái gai, $E_j$ là một cây kim có độ dài $\ell = 2^{-j}$ và bán kính gần bằng $e^{-1/(2\ell)}$. Điện dung của một cây kim mảnh xấp xỉ bằng $\ell$ chia cho lôgarit của tỉ số độ dài trên bán kính, sai khác một thừa số hằng. Ở đây nó xấp xỉ bằng $\ell^2$. Vậy các số hạng xấp xỉ bằng $2^j \cdot 4^{-j}$, và chuỗi hội tụ.

::: check chk:pgn-irregular
1. Trong @ex:pgn-punctured-ball, cho $g(0) = -1$. Tìm nghiệm Perron.
2. Họ $S_g$ trong @ex:pgn-punctured-ball có một phần tử lớn nhất hay không?
3. Bỏ đi khỏi hình cầu đơn vị của $\mathbb{R}^3$ đoạn thẳng từ $0$ tới $e_1$. Các điểm của đoạn thẳng có thể chính quy được không, nếu một đoạn thẳng có điện dung $0$?
:::
