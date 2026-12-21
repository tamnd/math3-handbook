---
title: Định lý mở rộng Tietze
source: content/G1-topology/07-urysohn-tietze/03-ury-tietze.md
source_hash: "6b63e6f1"
translator: agent
reviewed_by: ""
---

Bổ đề Urysohn mở rộng một hàm đặc biệt: hàm bằng $0$ trên $A$ và bằng $1$ trên $B$, cho trên tập đóng $A \cup B$. Định lý Tietze mở rộng mọi hàm liên tục bị chặn trên một tập đóng. Với không gian mêtric đây là @exr:mcont-tietze, và cùng chứng minh đó đúng trong một không gian chuẩn tắc khi bổ đề Urysohn thay cho công thức khoảng cách.

Tập phải đóng. Hàm $\sin(1/x)$ trên $(0, 1]$ liên tục và bị chặn, nhưng nó không có mở rộng liên tục lên $[0, 1]$, vì các giá trị của nó gần $0$ không có giới hạn.

::: example ex:ury-line (Các tập đóng của đường thẳng)
Cho $A$ là một tập đóng của $\mathbb{R}$ và cho $f \colon A \to [-1, 1]$ liên tục. Phần bù của $A$ mở, nên nó là một hợp của các khoảng mở rời nhau, các khe của $A$. Đặt $F = f$ trên $A$. Trên một khe bị chặn $(a, b)$, hai đầu mút thuộc $A$, và $F$ là hàm tuyến tính từ $f(a)$ đến $f(b)$. Trên một khe không bị chặn, $F$ là hằng, bằng giá trị tại đầu mút duy nhất của khe. Khi đó $F$ nhận giá trị trong $[-1, 1]$. Nó liên tục tại mỗi điểm của một khe. Tại một điểm của $A$ nó cũng liên tục, vì các giá trị của $F$ trên một khe gần điểm đó nằm giữa các giá trị của $f$ gần điểm đó. @fig:ury-tietze-1d cho thấy một trường hợp có vô hạn khe.
:::

::: figure fig:ury-tietze-1d {fig=g1-ury-tietze-1d width=0.8}
Tập đóng $A = \{ 0 \} \cup \{ 1/n : n \ge 1 \} \cup [\tfrac32, \tfrac52]$, một hàm $f$ trên $A$ với $f(1/n) = (-1)^n/n$, và mở rộng $F$ của nó, tuyến tính trên mỗi khe. Các khe dồn lại tại $0$, nhưng các giá trị của $F$ trên $[0, 1/n]$ cách $0$ không quá $1/n$, nên $F$ liên tục tại $0$.
:::

Trong một không gian chuẩn tắc tổng quát không có khe và không có hàm tuyến tính. Chứng minh dựng $F$ như một tổng của các hàm Urysohn, mỗi hàm có độ lớn bằng một phần ba sai số trước đó.

::: theorem thm:ury-tietze (Định lý mở rộng Tietze)
Cho $A$ là một tập đóng của một không gian chuẩn tắc $X$ và cho $f \colon A \to [-1, 1]$ liên tục. Khi đó có một hàm liên tục $F \colon X \to [-1, 1]$ với $F = f$ trên $A$.
:::

::: proof
Trước hết là một bước. Cho $u \colon A \to [-c, c]$ liên tục, với $c > 0$. Các tập $A_- = \{ x \in A : u(x) \le -c/3 \}$ và $A_+ = \{ x \in A : u(x) \ge c/3 \}$ đóng trong $A$, nên chúng đóng trong $X$, vì $A$ đóng. Chúng rời nhau. Khi cả hai khác rỗng, @thm:ury-urysohn cho một hàm liên tục $g \colon X \to [0, 1]$ với $g = 0$ trên $A_-$ và $g = 1$ trên $A_+$, và ta đặt $v = \tfrac{c}{3} (2g - 1)$. Khi $A_-$ rỗng ta đặt $v = c/3$, khi $A_+$ rỗng thì $v = -c/3$, và khi cả hai rỗng thì $v = 0$. Trong mọi trường hợp $v \colon X \to [-c/3, c/3]$ liên tục và
$$ |u(x) - v(x)| \le \tfrac{2c}{3} \qquad \text{với } x \in A . $$
Với $x \in A_-$, cả $u(x)$ và $v(x)$ đều nằm trong $[-c, -c/3]$; với $x \in A_+$ cả hai nằm trong $[c/3, c]$; với các điểm khác của $A$, $|u(x)| < c/3$ và $|v(x)| \le c/3$.

Giờ áp dụng bước này cho $u = f$ với $c = 1$, rồi cho sai số $f - v_1$ với $c = \tfrac23$, và cứ thế. Ta được các hàm liên tục $v_n \colon X \to \mathbb{R}$ với
$$ |v_n| \le \tfrac13 \big( \tfrac23 \big)^{n-1} \quad \text{trên } X, \qquad |f - S_n| \le \big( \tfrac23 \big)^n \quad \text{trên } A, $$
trong đó $S_n = v_1 + \dots + v_n$. Chuỗi $\sum_n v_n$ hội tụ tại mỗi điểm, vì các số hạng của nó bị chặn bởi một chuỗi hình học. Cho $F$ là tổng của nó. Khi đó $|F| \le \tfrac13 \sum_n (\tfrac23)^{n-1} = 1$, và $F = f$ trên $A$, vì tại đó $|f - S_n| \to 0$. Phần đuôi sau $N$ số hạng cho $|F - S_N| \le (\tfrac23)^N$ tại mỗi điểm của $X$.

Còn phải chứng minh $F$ liên tục tại một điểm $x$. Cho $\varepsilon > 0$, và chọn $N$ với $(\tfrac23)^N < \varepsilon/3$. Hàm $S_N$ liên tục, nên có một tập mở $W \ni x$ với $|S_N(y) - S_N(x)| < \varepsilon/3$ khi $y \in W$. Với những $y$ như vậy,
$$ |F(y) - F(x)| \le |F(y) - S_N(y)| + |S_N(y) - S_N(x)| + |S_N(x) - F(x)| < \varepsilon . $$
:::

::: lean thm:ury-tietze
:::

@fig:ury-tietze-steps cho thấy ba tổng riêng đầu tiên cho một hàm trên hai khoảng. Mỗi bước dùng bổ đề Urysohn một lần, cho hai tập đóng nơi sai số lớn.

::: figure fig:ury-tietze-steps {fig=g1-ury-tietze-steps width=0.95}
Các tổng riêng $S_1$, $S_2$ và $S_3$ của chứng minh @thm:ury-tietze, cho $f(x) = \sin 2x$ trên tập đóng $A = [0, \tfrac32] \cup [\tfrac52, 4]$, vẽ nét đậm. Ở đây mỗi $v_n$ đến từ hàm Urysohn mêtric. Trên $A$ sai số của $S_n$ nhiều nhất là $(\tfrac23)^n$, và ngoài $A$ mỗi $S_n$ là một hàm liên tục trên toàn đường thẳng.
:::

Có thể bỏ điều kiện bị chặn. Với một hàm vào $\mathbb{R}$, ta dùng một phép đồng phôi từ $\mathbb{R}$ lên $(-1, 1)$, rồi đẩy mở rộng ra khỏi các giá trị $\pm 1$.

::: theorem thm:ury-tietze-unbounded (Mở rộng các hàm thực)
Cho $A$ là một tập đóng của một không gian chuẩn tắc $X$ và cho $f \colon A \to \mathbb{R}$ liên tục. Khi đó có một hàm liên tục $F \colon X \to \mathbb{R}$ với $F = f$ trên $A$. Nếu $f$ nhận giá trị trong $(-1, 1)$, ta có thể chọn $F$ nhận giá trị trong $(-1, 1)$.
:::

::: proof
Ta chứng minh khẳng định thứ hai trước. Theo @thm:ury-tietze, $f$ có một mở rộng liên tục $G \colon X \to [-1, 1]$. Tập $D = G^{-1}(\{ -1, 1 \})$ đóng và không giao $A$, vì $|G| = |f| < 1$ trên $A$. Nếu $D$ rỗng, lấy $F = G$. Nếu không, @thm:ury-urysohn cho một hàm liên tục $\varphi \colon X \to [0, 1]$ với $\varphi = 1$ trên $A$ và $\varphi = 0$ trên $D$. Đặt $F = \varphi G$. Khi đó $F = G = f$ trên $A$. Tại một điểm của $D$, $F = 0$; tại mọi điểm khác $|F| \le |G| < 1$.

Với khẳng định thứ nhất, cho $h \colon \mathbb{R} \to (-1, 1)$ là phép đồng phôi $h(t) = t/(1 + |t|)$. Mở rộng $h \circ f$ thành $F' \colon X \to (-1, 1)$ theo khẳng định thứ hai, và đặt $F = h^{-1} \circ F'$.
:::

::: lean thm:ury-tietze-unbounded
:::

Một ánh xạ vào $\mathbb{R}^n$, hay vào một khối lập phương $[0, 1]^J$, được mở rộng từng tọa độ một, theo @thm:spq-product-universal. Không phải tập đích nào cũng được. Ánh xạ đồng nhất của đường tròn $S^1$, một tập đóng của mặt phẳng, không có mở rộng liên tục thành một ánh xạ từ đĩa đóng lên $S^1$. Chứng minh điều này dùng các công cụ của tôpô đại số.

::: check chk:ury-tietze
1. Cho $A = \{ 0, 1 \} \subseteq \mathbb{R}$ với $f(0) = 1$ và $f(1) = -1$. Hãy cho một mở rộng của $f$ thành $\mathbb{R} \to [-1, 1]$.
2. Chứng minh của @thm:ury-tietze dùng việc $A$ đóng ở đâu?
3. Trong chứng minh, tổng riêng $S_N$ không nhất thiết bằng $f$ trên $A$. Vì sao $F$ bằng $f$ tại đó?
:::
