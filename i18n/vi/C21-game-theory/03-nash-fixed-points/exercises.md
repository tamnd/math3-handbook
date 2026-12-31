---
title: "Bài tập"
source: content/C21-game-theory/03-nash-fixed-points/exercises.md
source_hash: "f4302a2d"
translator: agent
reviewed_by: ""
---

::: exercise exr:nfix-sperner-line {level=1}
Cho $n = 1$ và $k = 4$. Lưới $V_4$ có các điểm $(4 - j, j)$, $j = 0, \dots, 4$. Liệt kê mọi phép gán nhãn Sperner của $V_4$, đếm các ô đủ nhãn của chúng, và kiểm tra rằng mỗi số đếm được là lẻ.
:::

::: exercise exr:nfix-ivt {level=1}
Chứng minh @thm:nfix-brouwer cho $K = [0, 1]$ bằng @thm:intermediate-value, áp dụng cho $f(x) - x$.
:::

::: exercise exr:nfix-disc-circle {level=1}
Tìm một ánh xạ liên tục từ hình tròn đơn vị mở của $\mathbb{R}^2$ vào chính nó mà không có điểm bất động, và một ánh xạ như vậy từ đường tròn đơn vị vào chính nó. Trong mỗi trường hợp, giả thiết nào của @thm:nfix-brouwer không thỏa?
:::

::: exercise exr:nfix-pd-map {level=1}
Trong thế lưỡng nan của người tù của Chương 1, với các lợi ích $(3, 3)$ tại $(C, C)$, $(0, 5)$ tại $(C, D)$, $(5, 0)$ tại $(D, C)$ và $(1, 1)$ tại $(D, D)$, cho $p$ và $q$ là các xác suất chọn $C$. Tính ánh xạ Nash, và chứng minh rằng điểm bất động duy nhất của nó là $p = q = 0$.
:::

::: exercise exr:nfix-cube {level=2}
Với một hoán vị $\pi$ của $\{ 1, \dots, n \}$, cho $T_\pi = \{ t \in [0, 1]^n : t_{\pi(1)} \ge t_{\pi(2)} \ge \dots \ge t_{\pi(n)} \}$. Chứng minh rằng $n!$ tập $T_\pi$ phủ khối lập phương, rằng hai tập khác nhau chỉ gặp nhau tại các điểm có hai tọa độ bằng nhau, và rằng các đỉnh của $T_\pi$ là chuỗi của $(0, \pi)$.
:::

::: exercise exr:nfix-odd-count {level=2}
Cho $n = 2$. Với mọi số lẻ $r \ge 1$, tìm một $k$ và một phép gán nhãn Sperner của $V_k$ có đúng $r$ ô đủ nhãn. Gợi ý: gán nhãn $2$ cho mọi điểm có $v_2 \ge 1$.
:::

::: exercise exr:nfix-ball-radial {level=2}
Cho $P = \{ x \in \mathbb{R}^d : a_i \cdot x \le b_i , \ i = 1, \dots, r \}$ bị chặn, với mọi $b_i > 0$, và cho $p(x) = \max_i (a_i \cdot x) / b_i$.

1. Chứng minh rằng $p(x) > 0$ với $x \ne 0$, rằng $p(t x) = t p(x)$ với $t \ge 0$, và rằng $p$ liên tục.
2. Chứng minh rằng $h(x) = p(x) \, x / |x|$, với $h(0) = 0$, ánh xạ $P$ lên hình cầu đơn vị đóng, rằng nó là một song ánh, và rằng $h$ và $h^{-1}$ liên tục.
3. Suy ra định lý Brouwer cho hình cầu từ Bước 2 của chứng minh của @thm:nfix-brouwer, không dùng phép chiếu.
:::

::: exercise exr:nfix-continuum {level=2}
Cho $S_1 = S_2 = [0, 1]$, $u_1(x, y) = -(x - y)^2$ và $u_2(x, y) = (x - y)^2$. Chứng minh rằng trò chơi không có cân bằng thuần. Sau đó chứng minh rằng $x = \frac12$, đối với hỗn hợp của $y = 0$ và $y = 1$ với xác suất $\frac12$ mỗi giá trị, là một cân bằng theo nghĩa của @prop:nfix-glicksberg.
:::

::: exercise exr:nfix-not-uhc {level=2}
1. Cho $F \colon \mathbb{R} \rightrightarrows \mathbb{R}$ là $F(x) = \{ 1/x \}$ với $x \ne 0$ và $F(0) = \{ 0 \}$. Chứng minh rằng $F$ có đồ thị đóng và không nửa liên tục trên theo Berge tại $0$.
2. Cho $F \colon X \rightrightarrows Y$ có các giá trị compact. Chứng minh rằng $F$ nửa liên tục trên theo Berge tại $x$ khi và chỉ khi với mọi tập mở $U \supseteq F(x)$ có một $\delta > 0$ với $F(x') \subseteq U$ với mọi $x' \in X$ có $|x' - x| < \delta$.
:::

::: exercise exr:nfix-kakutani-convex {level=2}
Cho $F \colon [0, 1] \rightrightarrows [0, 1]$ là $F(x) = \{ 1 \}$ với $x < \frac12$, $F(\frac12) = \{ 0, 1 \}$ và $F(x) = \{ 0 \}$ với $x > \frac12$. Chứng minh rằng $F$ có đồ thị đóng và các giá trị khác rỗng, và không có điểm bất động.
:::

::: exercise exr:nfix-door-walk-compute {level=2 compute=true}
Cho $n = 2$ và
$$ f(x) = \frac{1}{1 + |x|^2} \bigl( x_0 + x_1^2 , \ x_1 + x_2^2 , \ x_2 + x_0^2 \bigr) . $$
Chứng minh rằng $f$ ánh xạ $\Delta_3$ vào chính nó và giữ nguyên tâm. Chạy @alg:nfix-door-walk bằng gói `examples/C21/fixedpoint` với $k = 10$, $100$ và $1000$. Cho biết số bước, ô tìm được, và $|f(x) - x|_\infty$ tại các điểm của ô đó.
:::

::: exercise exr:nfix-hex-no-draw {level=3}
Chứng minh phần 1 của @prop:nfix-gale-hex. Gợi ý: vẽ bàn cờ bằng các hình lục giác, và thêm một khung gồm các ô: đen ở bên trái và bên phải, trắng ở trên và dưới. Đi theo các cạnh nằm giữa một hình lục giác đen và một hình lục giác trắng, bắt đầu từ một góc của khung.
:::

::: exercise exr:nfix-kkm {level=3}
Cho $C_0, \dots, C_n$ là các tập con đóng của $\Delta_{n + 1}$ sao cho với mỗi $I \subseteq \{ 0, \dots, n \}$, bao lồi của các đỉnh $e_i$, $i \in I$, nằm trong $\bigcup_{i \in I} C_i$. Chứng minh rằng $C_0 \cap \dots \cap C_n \ne \emptyset$. Đây là bổ đề KKM, mang tên Knaster, Kuratowski và Mazurkiewicz [@knaster1929].
:::

::: exercise exr:nfix-kakutani-brouwer {level=3}
1. Suy ra @thm:nfix-brouwer từ @thm:nfix-kakutani.
2. Suy ra sự tồn tại của một giá trị và của các chiến lược tối ưu trong @thm:zsum-minimax từ @thm:nfix-nash, áp dụng cho trò chơi hai ma trận $(A, -A)$.
:::

::: exercise exr:nfix-hex-brouwer {level=3}
Chứng minh phần 2 của @prop:nfix-gale-hex. Gợi ý: nếu $f$ không có điểm bất động, thì $|f(x) - x|_\infty \ge \varepsilon > 0$ trên hình vuông. Tô đen một điểm lưới nếu $|f_1(x) - x_1| \ge \varepsilon$ và tô trắng nếu không, và xét dấu của $f_1(x) - x_1$ dọc theo một chuỗi đen.
:::

::: exercise exr:nfix-sperner-lean {level=2 lean=true}
Bổ đề Sperner với $n = 1$ trong Lean: với $f \colon \mathbb{N} \to \mathrm{Bool}$ có $f(0) = \mathrm{false}$ và $f(n) = \mathrm{true}$, số các $i < n$ với $f(i) \ne f(i + 1)$ là lẻ. Trước hết, chứng minh bằng quy nạp theo $n$ rằng số này lẻ khi và chỉ khi $f(0) \ne f(n)$.
:::
