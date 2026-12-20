---
title: Bài tập
source: content/N3-real-analysis/08-contractions/exercises.md
source_hash: "09c49c61"
translator: agent
reviewed_by: ""
---

::: exercise exr:cmap-constants {level=1}
Xác định các ánh xạ nào là ánh xạ co. Với mỗi ánh xạ co, hãy cho một hằng số co và điểm bất động.

1. Ánh xạ $f(x) = \tfrac12 \sin x + 1$ của $\mathbb{R}$.
2. Ánh xạ $f(x) = 1/(1 + x)$ của $[0, \infty)$, và cùng ánh xạ đó trên $[\tfrac12, 1]$.
3. Ánh xạ $f(x, y) = (y/2, \, x/3 + 1)$ của $\mathbb{R}^2$ với chuẩn max.
4. Ánh xạ $f(x) = \sqrt{x}$ của $[1, \infty)$, và cùng ánh xạ đó trên $[0, 1]$.
:::

::: exercise exr:cmap-cosine {level=1}
Cho $x_0 = 0$ và $x_{n+1} = \cos x_n$, như trong @fig:cmap-opening.

1. Tìm $x_1, \dots, x_5$ với bốn chữ số thập phân.
2. Dùng @eq:cmap-apriori với $L = \sin 1$ để tìm một $n$ với $|x_n - p| \le 10^{-6}$.
3. Dùng cận hậu nghiệm của @prop:cmap-a-posteriori để dừng phép lặp. So sánh hai số bước.
:::

::: exercise exr:cmap-neumann-matrix {level=1}
Cho $T$ là ma trận có các hàng $(a, b)$ và $(0, a)$, trong đó $|a| < 1$.

1. Chứng minh bằng quy nạp rằng $T^k$ có các hàng $(a^k, \, k a^{k-1} b)$ và $(0, a^k)$.
2. Tính tổng chuỗi Neumann, và kiểm tra rằng tổng là nghịch đảo của $I - T$.
3. Cho $a = \tfrac12$ và $b = 4$. Chứng minh rằng $\lVert T \rVert > 1$ với chuẩn max trên $\mathbb{R}^2$, trong khi $\sum_k \lVert T^k \rVert < \infty$. Giả thiết nào của @prop:cmap-neumann thỏa mãn ở đây?
:::

::: exercise exr:cmap-jacobi-practice {level=1}
Xét hệ $4x + y + z = 6$, $x + 5y + 2z = 8$, $x + 2y + 6z = 9$, với nghiệm $(1, 1, 1)$.

1. Tìm hằng số $L$ của phép lặp Jacobi với chuẩn max.
2. Thực hiện ba bước của phép lặp Jacobi từ $0$. So sánh cận tiên nghiệm, cận hậu nghiệm và sai số thực.
3. Thực hiện ba bước của phương pháp Gauss-Seidel từ $0$, trong đó mỗi tọa độ mới được dùng ngay trong các phương trình tiếp theo.
4. Cho $A$ chéo trội ngặt theo hàng, với hằng số Jacobi $L$. Chứng minh rằng một bước của phương pháp Gauss-Seidel là một ánh xạ co với hằng số $L$ theo chuẩn max.
:::

::: exercise exr:cmap-a-posteriori {level=2}
Cho $f$ là một ánh xạ co của một không gian mêtric đầy đủ với hằng số $L$, điểm bất động $p$ và các bước lặp $x_n$.

1. Chứng minh rằng $d(x_n, p) \ge d(x_n, x_{n+1})/(1 + L)$.
2. Chứng minh rằng cận hậu nghiệm $L \, d(x_{n-1}, x_n)/(1 - L)$ không bao giờ vượt quá cận tiên nghiệm của @eq:cmap-apriori.
3. Với $f(x) = Lx$ trên $\mathbb{R}$, $0 < L < 1$ và $x_0 = 1$, tìm $d(x_n, p)$ và hai cận. Những cận nào là chính xác?
:::

::: exercise exr:cmap-volterra-sine {level=2}
Xét phương trình Volterra $f(t) = t - \int_0^t (t - s) f(s) \, ds$ trên $[0, b]$.

1. Tìm các bước lặp $f_1$, $f_2$ và $f_3$ từ $f_0 = 0$.
2. Đoán nghiệm từ các bước lặp, và kiểm tra nó.
3. Chứng minh rằng phương trình tương đương với $f'' = -f$ với $f(0) = 0$ và $f'(0) = 1$, cho $f \in C^2[0, b]$.
:::

::: exercise exr:cmap-segment-square {level=2}
Cho $S$ là đoạn thẳng từ $(0, 0)$ tới $(1, 0)$, cho $Q = [0, 1]^2$ là hình vuông đơn vị, và cho $V$ là tập bốn đỉnh của $Q$. Dùng khoảng cách Euclid.

1. Tìm $d_H(S, Q)$, $d_H(S, V)$ và $d_H(V, Q)$.
2. Tìm khoảng cách Hausdorff từ $Q$ tới biên của nó.
3. Chứng minh rằng $d_H(A, B)$ là số $\varepsilon \ge 0$ nhỏ nhất với $A \subseteq B_\varepsilon$ và $B \subseteq A_\varepsilon$.
:::

::: exercise exr:cmap-no-fixed-point {level=2}
Cho $f(x) = x + 1/x$ trên $X = [1, \infty)$.

1. Chứng minh rằng $f$ biến $X$ vào chính nó, và $|f(x) - f(y)| < |x - y|$ với mọi $x \ne y$ trong $X$.
2. Chứng minh rằng $f$ không có điểm bất động. Giả thiết nào của @thm:cmap-banach không thỏa mãn, và giả thiết nào của @prop:cmap-edelstein?
3. Chứng minh rằng $x_n^2 \ge 2n$ với các bước lặp từ $x_0 = 1$, nên $x_n \to \infty$.
:::

::: exercise exr:cmap-grid-constant {level=2}
Bài tập này chứng minh hằng số $q$ của @alg:cmap-picard. Cho $K = 2L$, cho $t_i = a + ih$, và cho $\lVert v \rVert_K = \max_i e^{-K(t_i - a)} |v_i|$ với các vectơ $v = (v_0, \dots, v_m)$ gồm các điểm của $\mathbb{R}^n$.

1. Chứng minh rằng công thức hình thang cho $e^{Ks}$ trên một ô $[t_{j-1}, t_j]$ vượt quá tích phân với hệ số $\tfrac12 Kh \coth(\tfrac12 Kh) = Lh \coth(Lh)$.
2. Cho bước 5 biến $y$ thành $z$ và $y'$ thành $z'$. Chứng minh rằng $\lVert z - z' \rVert_K \le q \lVert y - y' \rVert_K$ với $q = \tfrac12 Lh \coth(Lh)$.
3. Chứng minh rằng $q \to \tfrac12$ khi $h \to 0$, và $q < 0.55$ khi $Lh \le \tfrac12$.
:::

::: exercise exr:cmap-ode-dependence {level=2}
Cho $P$ là một không gian mêtric compact, và cho $f \colon [a, b] \times \mathbb{R}^n \times P \to \mathbb{R}^n$ liên tục. Cho $|f(t, y, \mu) - f(t, z, \mu)| \le L |y - z|$ với mọi $t$, $y$, $z$ và $\mu$. Cho $y_\mu$ là nghiệm của $y' = f(t, y, \mu)$, $y(a) = y_0$.

1. Với một $y \in C([a, b], \mathbb{R}^n)$ cố định, chứng minh rằng $\mu \mapsto \Phi_\mu y$ liên tục theo chuẩn max, trong đó $\Phi_\mu$ là toán tử Picard của $f(\cdot, \cdot, \mu)$.
2. Dùng @prop:cmap-parameter để chứng minh rằng $\mu \mapsto y_\mu$ liên tục từ $P$ vào $C([a, b], \mathbb{R}^n)$.
3. Với $y' = \mu y$, $y(0) = 1$ trên $[0, 1]$ và $P = [0, 1]$, chứng minh rằng @thm:cmap-dependence không áp dụng được như đã phát biểu. Hãy chặn $|y_\mu(t) - y_\nu(t)|$ một cách trực tiếp.
:::

::: exercise exr:cmap-ifs-compute {level=2 compute=true}
1. Viết chương trình cho @alg:cmap-chaos-game và @alg:cmap-set-iteration, và vẽ tam giác Sierpiński và cây dương xỉ bằng cả hai.
2. Chạy phép lặp trên các tập cho tam giác Sierpiński với các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ trên các lưới $2^k \times 2^k$ điểm ảnh. Đếm số điểm ảnh của kết quả, trước hết bắt đầu từ cả lưới và sau đó từ một điểm ảnh.
3. Với cây dương xỉ trên một lưới $98 \times 200$ điểm ảnh, đánh dấu các điểm của trò chơi hỗn loạn rồi chạy phép lặp trên các tập từ chúng. So sánh số điểm ảnh.
:::

::: exercise exr:cmap-lean {level=2 lean=true}
Phát biểu các sự kiện sau trong Lean 4 với Mathlib. Mathlib viết `ContractingWith K f` cho một ánh xạ co $f$ với hằng số $K$, trong đó $K$ có kiểu `NNReal`.

1. Một ánh xạ co của một không gian mêtric đầy đủ không rỗng có một điểm bất động, `ContractingWith.fixedPoint f hf`, và đó là điểm bất động duy nhất.
2. Cận tiên nghiệm @eq:cmap-apriori.
3. Với một ánh xạ $g$ của $[0, 1]$ vào chính nó có các giá trị $\cos x$, giả sử có một chứng minh của `ContractingWith K g`, và suy ra rằng $\cos p = p$ với đúng một $p \in [0, 1]$.
4. Trong một vành định chuẩn đầy đủ, $(1 - x) \sum_k x^k = 1$ khi $\lVert x \rVert < 1$.
:::

::: lean exr:cmap-lean
:::

::: exercise exr:cmap-power-contraction {level=3}
Cho $X$ là một không gian mêtric đầy đủ không rỗng, và cho $f \colon X \to X$ là một ánh xạ sao cho $f^m$ là một ánh xạ co với một $m \ge 1$ nào đó.

1. Chứng minh rằng $f$ có đúng một điểm bất động $p$. Gợi ý: chứng minh rằng $f$ biến điểm bất động của $f^m$ thành một điểm bất động của $f^m$.
2. Chứng minh rằng $f^n(x_0) \to p$ với mỗi $x_0 \in X$.
3. Với toán tử Picard của @thm:cmap-picard-lindelof, chứng minh rằng $\lVert \Phi^m y - \Phi^m z \rVert_\infty \le \dfrac{(L(b - a))^m}{m!} \lVert y - z \rVert_\infty$. Suy ra định lý với chuẩn max thay cho chuẩn có trọng.
:::

::: exercise exr:cmap-attractor-points {level=3}
Cho $F$ là tập hút của một hệ hàm lặp $f_1, \dots, f_m$ với hằng số $L$. Với mỗi từ $w = i_1 \cdots i_k$, đặt $f_w = f_{i_1} \circ \cdots \circ f_{i_k}$, và cho $p_w$ là điểm bất động của $f_w$.

1. Chứng minh rằng $f_w$ là một ánh xạ co với hằng số $L^k$, và $p_w \in F$.
2. Chứng minh rằng $F$ là hợp của các tập $f_w(F)$ theo các từ có độ dài $k$, và mỗi tập đó có đường kính không quá $L^k \operatorname{diam} F$.
3. Suy ra rằng $F$ là bao đóng của tập các điểm $p_w$.
4. Tìm các điểm $p_w$ cho hệ $x/2$, $x/2 + \tfrac12$ trên $\mathbb{R}$.
:::

::: exercise exr:cmap-cantor-ifs {level=3}
Cho $f_1(x) = x/3$ và $f_2(x) = x/3 + \tfrac23$ trên $\mathbb{R}$, và cho $C$ là tập Cantor với các bước dựng $C_n$.

1. Dùng các chữ số tam phân của @prop:cpt-cantor-digits để chứng minh rằng $f_1(C) \cup f_2(C) = C$. Suy ra rằng $C$ là tập hút của hệ.
2. Chứng minh rằng $H^n([0, 1]) = C_n$, và so sánh @thm:cmap-hutchinson với @ex:cmap-hausdorff-cantor.
3. Mô tả tập hút của hệ $x/4$, $x/4 + \tfrac34$ qua các chữ số cơ số $4$ của các điểm của nó, và so sánh nó với tập $D$ của @exr:cpt-box-dimension.
:::

::: exercise exr:cmap-edelstein-iterates {level=3}
Cho $X$, $f$ và $p$ như trong @prop:cmap-edelstein, và cho $x_n = f^n(x_0)$.

1. Chứng minh rằng dãy $d(x_n, p)$ giảm, và cho $r$ là giới hạn của nó.
2. Cho một dãy con $x_{n_k}$ hội tụ về $q$. Chứng minh rằng $d(q, p) = r$ và $d(f(q), p) = r$.
3. Suy ra rằng $r = 0$, nên $x_n \to p$.
4. Với $f = \sin$ trên $[0, 1]$, chứng minh rằng không số $L < 1$ nào là hằng số co của $f$ trên $[0, 1]$.
:::

::: exercise exr:cmap-bielecki {level=4 source=bielecki1956}
Cho $k$ liên tục trên $\Delta \times \mathbb{R}$, trong đó $\Delta = \{ (t, s) : a \le s \le t \le b \}$, với $|k(t, s, u) - k(t, s, v)| \le L |u - v|$. Cho $g \in C[a, b]$, và xét phương trình Volterra phi tuyến
$$ f(t) = g(t) + \int_a^t k(t, s, f(s)) \, ds . $$

1. Chứng minh rằng vế phải $Ff$ là một hàm liên tục với mỗi $f \in C[a, b]$.
2. Chứng minh rằng $F$ là một ánh xạ co với hằng số $\tfrac12$ theo chuẩn $\lVert \cdot \rVert_K$ với $K = 2L$. Suy ra rằng phương trình có đúng một nghiệm trong $C[a, b]$.
3. Chứng minh rằng $f(t) = t + \int_0^t e^{s - t} \arctan f(s) \, ds$ có đúng một nghiệm liên tục trên $[0, b]$ với mỗi $b > 0$.
4. Chứng minh rằng @thm:cmap-picard-lindelof với $n = 1$ là một trường hợp của phần 2.
:::

::: exercise exr:cmap-self-similar {level=4 source=hutchinson1981}
Cho $f_1, \dots, f_m$ là các phép đồng dạng của $\mathbb{R}^n$ với các tỉ số $r_1, \dots, r_m$ trong $(0, 1)$, nghĩa là $|f_i(x) - f_i(y)| = r_i |x - y|$.

1. Chứng minh rằng có đúng một số $s \ge 0$ với $r_1^s + \cdots + r_m^s = 1$. Đó là số chiều đồng dạng của hệ.
2. Tìm $s$ cho tập Cantor, cho tam giác Sierpiński, cho bốn ánh xạ tỉ số $\tfrac13$ của đường cong Koch, và cho các tỉ số $\tfrac12$ và $\tfrac14$.
3. Cho $F$ là tam giác Sierpiński với các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$, và cho $N(s)$ là số ít nhất các hình vuông cạnh $s$ phủ $F$. Chứng minh rằng $3^k/4 \le N(2^{-k}) \le 3^k$. Suy ra rằng số chiều đếm hộp của $F$ bằng số chiều đồng dạng của nó.
4. Tìm số chiều đồng dạng và tập hút của hệ $x/2$, $x/2 + \tfrac14$, $x/2 + \tfrac12$ trên $\mathbb{R}$. Vì sao hai số chiều khác nhau ở đây?
:::
