---
title: "Lời giải"
source: content/C21-game-theory/03-nash-fixed-points/solutions.md
source_hash: "17ef8b60"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nfix-opening
1. Tổng các tử số là $1 + \sum_{t'} g_{i t'}(\sigma)$, tức là mẫu số.
2. Với người chơi hàng, $g_{1 H} = 2 \cdot 0 \cdot 1 = 0$ và $g_{1 T} = 2 \max(0, -1) = 0$, nên $p' = 1$. Người chơi cột được $-1$ với mặt ngửa và $1$ với mặt sấp, nên các phần lợi của cô là $0$ và $2$, và $q' = (1 + 0)/(1 + 2) = \frac13$. Vậy $\varphi(\sigma) = (1, \frac13)$.
:::

::: answer chk:nfix-sperner
1. Các ô là $k$ đoạn thẳng $\{ (k - j, j), (k - j - 1, j + 1) \}$. Một mặt tối đa của một đoạn thẳng là một điểm, và một cửa là một điểm có nhãn $0$.
2. Hai cửa. Các cửa là các mặt tối đa có các nhãn $\{ 0, 1 \}$, và mỗi điểm trong hai điểm có nhãn $0$ lập thành một cửa với điểm có nhãn $1$.
:::

::: answer chk:nfix-brouwer
1. $f(x) = (1 + x)/2$ ánh xạ $[0, 1)$ vào $[\frac12, 1)$, và $f(x) = x$ chỉ khi $x = 1$. Tập $[0, 1)$ không đóng.
2. Bước cuối dùng $\sum_i f_i(x) = 1 = \sum_i x_i$. Với một ánh xạ vào một tập lớn hơn, $f(x) = x/2$ có $f_i(x) \le x_i$ với mọi $i$ và mọi $x$.
:::

::: answer chk:nfix-nash
1. Nếu $\sigma_i(s) = 0$, phương trình điểm bất động tại $s$ là $0 = 0/(1 + G_i)$. Nó đúng với mọi $G_i$ và không cho biết gì.
2. $u_1(O, q) - u_1 = 2 q (1 - p) - (1 - p)(1 - q) = (1 - p)(3 q - 1)$, và $1 - p \ge 0$, nên $g_{1 O} = (1 - p) \max(0, 3 q - 1)$.
:::

::: answer chk:nfix-correspondences
1. Có cả hai. Nếu $x_k \to x$ và $0 \le y_k \le |x_k|$, một dãy con hội tụ về một $y \in [0, |x|]$ nào đó. Với $y \in F(x)$, lấy $y_k = \min(y, |x_k|)$.
2. Ở đây $m(\theta) = 0$ khi $\theta \ne 0$ và $m(0) = 1$, nên $m$ không liên tục.
:::

::: answer chk:nfix-kakutani
1. Theo Bước 1, có một $j$ với $|x - x_j| < \varepsilon$, và khi đó $\psi_j(x) > 0$.
2. Ở Bước 2, khi chọn các điểm $y_j \in F(x_j)$.
:::

::: answer chk:nfix-concave
1. Hàm này tăng, nên mỗi tập $\{ t : t^3 \ge \alpha \}$ là một khoảng, và $t^3$ tựa lõm. Nó không lõm: $(\frac12)^3 = \frac18 < \frac12 = \frac12 (0^3 + 1^3)$.
2. Mỗi phản ứng tốt nhất là $\min(2, (9 - q_j)/2)$, và $q_j \le 2$ cho $(9 - q_j)/2 \ge \frac72 > 2$. Vậy $q = (2, 2)$, với giá $6$.
:::

::: answer chk:nfix-complexity
1. $k + 1 = 4$, $z = (3, 3)$ và $\pi = (2, 1)$. Chuỗi $(3, 3)$, $(3, 4)$, $(4, 4)$ cho các điểm $(3, 0, 1)$, $(3, 1, 0)$ và $(4, 0, 0)$. Trên mặt $w_2 = 0$, các nhãn là $\mu(3, 1, 0) = 1$ và $\mu(4, 0, 0) = 0$.
2. Cận dưới cho tọa độ $i$ đến từ các cận trên cho $n$ tọa độ khác, qua $\sum_j (f_j(x) - x_j) = 0$.
:::

::: answer chk:nfix-next
1. @thm:nfix-kakutani cần các giá trị lồi. @thm:nfix-brouwer, và do đó chứng minh của @thm:nfix-nash bằng ánh xạ Nash, cần một ánh xạ liên tục.
2. Đường đi qua các cửa trong chứng minh của @thm:nfix-sperner, phép đi của @alg:nfix-door-walk, và phép đi dọc theo biên giữa đen và trắng trong @exr:nfix-hex-no-draw.
:::

## Bài tập

::: solution exr:nfix-sperner-line
Hai điểm đầu mút có các nhãn $0$ và $1$, và mỗi điểm trong ba điểm bên trong có nhãn $0$ hoặc $1$, nên có $8$ phép gán nhãn. Một ô là một đoạn thẳng giữa hai điểm kề nhau, và ô đó đủ nhãn nếu hai nhãn khác nhau. Với các nhãn bên trong $000$, $001$, $010$, $011$, $100$, $101$, $110$, $111$, các số đếm là $1, 1, 3, 1, 3, 3, 3, 1$. Mọi số đều lẻ.
:::

::: solution exr:nfix-ivt
Cho $g(x) = f(x) - x$. Hàm này liên tục, $g(0) = f(0) \ge 0$ và $g(1) = f(1) - 1 \le 0$. Theo @thm:intermediate-value, có một $c \in [0, 1]$ với $g(c) = 0$, tức là $f(c) = c$.
:::

::: solution exr:nfix-disc-circle
Trên hình tròn mở, cho $f(x) = (x + e_1)/2$. Khi đó $|f(x)| \le (|x| + 1)/2 < 1$, và $f(x) = x$ chỉ khi $x = e_1$, điểm này không nằm trong hình tròn mở. Hình tròn mở không đóng. Trên đường tròn, cho $f(x) = -x$. Ánh xạ này không có điểm bất động, và đường tròn không lồi.
:::

::: solution exr:nfix-pd-map
Ở đây $u_1(C, q) = 3 q$ và $u_1(D, q) = 1 + 4 q$, nên $u_1(C, q) - u_1 = -(1 - p)(1 + q) \le 0$ và $u_1(D, q) - u_1 = p (1 + q)$. Theo tính đối xứng,
$$ p' = \frac{p}{1 + p (1 + q)} , \qquad q' = \frac{q}{1 + q (1 + p)} . $$
Vậy $p' = p$ nghĩa là $p^2 (1 + q) = 0$, tức là $p = 0$, và theo cùng cách đó $q = 0$: đó là cân bằng $(D, D)$.
:::

::: solution exr:nfix-cube
Sắp xếp các tọa độ của $t$ cho một $\pi$ với $t \in T_\pi$. Nếu $t \in T_\pi \cap T_{\pi'}$ và $j$ là chỉ số đầu tiên với $a = \pi(j) \ne \pi'(j) = b$, thì $b$ đứng sau $a$ trong $\pi$ và $a$ đứng sau $b$ trong $\pi'$, nên $t_a = t_b$.

Chuỗi của $(0, \pi)$ là $y^j = e_{\pi(1)} + \dots + e_{\pi(j)}$. Với $t \in T_\pi$, các số $s_0 = 1 - t_{\pi(1)}$, $s_j = t_{\pi(j)} - t_{\pi(j + 1)}$ và $s_n = t_{\pi(n)}$ đều $\ge 0$, có tổng bằng $1$, và cho $\sum_j s_j y^j = t$. Vậy tập lồi $T_\pi$ là bao lồi của chuỗi, và nó là một đơn hình, vì các $y^j - y^0$ độc lập tuyến tính.
:::

::: solution exr:nfix-odd-count
Lấy $k = r$, nhãn $2$ tại các điểm có $v_2 \ge 1$, và nhãn $j \bmod 2$ tại $(k - j, j, 0)$; vì $k$ lẻ, đây là một phép gán nhãn Sperner. Một ô đủ nhãn có hai điểm trên cạnh $v_2 = 0$, và một chuỗi chỉ tăng $y_2$ một lần, nên hai điểm này kề nhau và có các nhãn khác nhau. Mỗi đoạn trong $k$ đoạn của cạnh nằm trong đúng một ô (@lem:nfix-kuhn-cells, phần 3), và điểm thứ ba của ô đó có nhãn $2$. Vậy có $r$ ô đủ nhãn.
:::

::: solution exr:nfix-ball-radial
1. $p$ là giá trị lớn nhất của hữu hạn hàm tuyến tính. Nếu $x \ne 0$ và $p(x) \le 0$, thì mọi $t x$, $t \ge 0$, nằm trong $P$, và khi đó tập này không bị chặn.
2. $P = \{ p \le 1 \}$ và $|h(x)| = p(x)$. Ánh xạ $g(y) = |y| \, y / p(y)$, $g(0) = 0$, có $p(g(y)) = |y|$, $h(g(y)) = y$ và $g(h(x)) = x$. Theo @thm:extreme-value-rn, $c = \min_{|u| = 1} p(u) > 0$, nên $p(y) \ge c |y|$, và $|h(x)| \to 0$, $|g(y)| \le |y| / c \to 0$ tại $0$.
3. Đơn hình $S$ của Bước 2 là một tập $P$ như vậy, với mọi $b_i = M$. Đi từ $S$ sang hình cầu bằng $h$, như trong Bước 2.
:::

::: solution exr:nfix-continuum
Phản ứng tốt nhất của người chơi 1 đối với $y$ là $x = y$, và các phản ứng tốt nhất của người chơi 2 đối với $x$ cho $\max(x, 1 - x)^2 \ge \frac14$. Vậy một cân bằng thuần sẽ có $x = y$ và lợi ích $0$ cho người chơi 2, đây không phải là một phản ứng tốt nhất.

Cho $\nu$ gán cho $0$ và $1$ xác suất $\frac12$ mỗi điểm. Đối với $x = \frac12$, mỗi $y$ được $(\frac12 - y)^2 \le \frac14$, không hơn mức mà $\nu$ được. Đối với $\nu$, điểm $x$ được $-\frac12 (x^2 + (1 - x)^2) \le -\frac14$, với dấu bằng tại $x = \frac12$.
:::

::: solution exr:nfix-not-uhc
1. Cho $(x_k, y_k) \to (x, y)$ trong đồ thị. Hoặc $x_k = 0$ với vô hạn chỉ số và $(x, y) = (0, 0)$, hoặc $x_k = 1/y_k$ với $k$ lớn; khi đó $|y_k| \ge 1/(|x| + 1)$, nên $y \ne 0$ và $x = 1/y$. Các điểm $x_k = 1/k$, $y_k = k$ cho thấy $F$ không nửa liên tục trên theo Berge tại $0$.
2. Nếu điều kiện sai với $U$, thì có $x'_k \to x$ và $y_k \in F(x'_k) \setminus U$, và một dãy con hội tụ về một điểm của $F(x) \subseteq U$, điều này mâu thuẫn vì $U$ mở. Ngược lại, cho $x_k \to x$ và $y_k \in F(x_k)$. Với $U = \emptyset$, trường hợp $F(x) = \emptyset$ là rõ ràng. Nếu không, các tập mở $\{ y : \operatorname{dist}(y, F(x)) < 1/m \}$ cho $\operatorname{dist}(y_k, F(x)) \to 0$. Theo @cor:mcont-nearest-point, có các $z_k \in F(x)$ cách $y_k$ đúng khoảng cách này, và nếu $z_{k_j} \to z \in F(x)$, thì $y_{k_j} \to z$.
:::

::: solution exr:nfix-kakutani-convex
Đồ thị là $[0, \frac12] \times \{ 1 \} \cup [\frac12, 1] \times \{ 0 \}$, hợp của hai đoạn thẳng đóng, nên nó đóng. Mọi giá trị đều khác rỗng. Một điểm bất động $x < \frac12$ sẽ cần $x = 1$, một điểm bất động $x > \frac12$ sẽ cần $x = 0$, và $\frac12 \notin \{ 0, 1 \}$. Giá trị $F(\frac12)$ không lồi.
:::

::: solution exr:nfix-door-walk-compute
Các tọa độ của $f(x)$ đều $\ge 0$ và có tổng $(\sum_i x_i + \sum_i x_i^2)/(1 + |x|^2) = 1$, và tại tâm mỗi tọa độ bằng $(\frac13 + \frac19)/\frac43 = \frac13$. Phép thử `TestExercise` cho bảng dưới đây. Cột điểm là điểm có nhãn $0$, và sai số là giá trị lớn nhất của $|f(x) - x|_\infty$ tại các điểm của ô.

| $k$ | bước | lần tính | điểm | sai số |
| --- | --- | --- | --- | --- |
| $10$ | $19$ | $15$ | $(0.3, 0.3, 0.4)$ | $0.0765$ |
| $100$ | $169$ | $120$ | $(0.33, 0.33, 0.34)$ | $0.00827$ |
| $1000$ | $1669$ | $1170$ | $(0.333, 0.333, 0.334)$ | $0.000833$ |

Sai số giảm như $1/k$, và số bước tăng như $k$, thấp hơn nhiều so với cận $2 (k + 1)^2$. Các điểm có $w_2 = 0$ không cần tính giá trị.
:::

::: solution exr:nfix-hex-no-draw
Thêm một khung gồm các ô có $a$ hoặc $b$ thuộc $\{ 0, m + 1 \}$: các ô $(0, b)$ và $(m + 1, b)$, $1 \le b \le m$, là đen, các ô khác là trắng. Cắt mỗi hình vuông đơn vị thành các tam giác $\{ z, z + e_1, z + e_1 + e_2 \}$ và $\{ z, z + e_2, z + e_1 + e_2 \}$, mà các cạnh của chúng nối các ô kề nhau. Một cạnh nằm trong hai tam giác, hoặc trong một tam giác nếu nó nằm trên biên.

Một cạnh là hỗn tạp nếu hai đầu của nó có màu khác nhau. Một tam giác có $0$ hoặc $2$ cạnh hỗn tạp, và trên biên, các cạnh hỗn tạp là bốn cạnh ở góc, như $\{ (0, 0), (0, 1) \}$. Đi từ cạnh này qua các tam giác và các cạnh hỗn tạp. Như với các cửa, phép đi không bao giờ quay lại, nên nó kết thúc tại một cạnh ở góc khác. Hai cạnh hỗn tạp của một tam giác có các đầu đen trùng nhau hoặc kề nhau, và điều đó cũng đúng với màu trắng. Vậy các đầu đen lập thành một chuỗi đen, và các đầu trắng lập thành một chuỗi trắng.

Nếu phép đi kết thúc tại $\{ (m + 1, 0), (m + 1, 1) \}$, thì chuỗi đen nối $a = 0$ với $a = m + 1$. Phần của nó sau lần cuối đi qua $a = 0$ và trước lần đầu đến $a = m + 1$ là một chuỗi đen trên bàn cờ từ $a = 1$ đến $a = m$. Nếu phép đi kết thúc tại một cạnh ở góc trên, thì theo cùng cách đó chuỗi trắng cho một chuỗi trắng từ $b = 1$ đến $b = m$.
:::

::: solution exr:nfix-kkm
Với $v \in V_k$, điểm $v / k$ nằm trong bao lồi của các $e_i$, $i \in \operatorname{supp} v$, nên nằm trong một $C_i$ nào đó với $i \in \operatorname{supp} v$; cho $\lambda(v)$ là một $i$ như vậy. Theo @thm:nfix-sperner, có các điểm $x^{k, i} \in C_i$ cách nhau không quá $1/k$. Như trong Bước 1 của @thm:nfix-brouwer, dọc theo một dãy con, mọi $x^{k, i}$ hội tụ về cùng một $x$, và $x$ nằm trong mọi $C_i$, vì các $C_i$ đóng.
:::

::: solution exr:nfix-kakutani-brouwer
1. $F(x) = \{ f(x) \}$ có các giá trị lồi khác rỗng, và đồ thị của nó đóng, vì $(x_k, f(x_k)) \to (x, y)$ cho $y = f(x)$. Một điểm $x \in F(x)$ là một điểm bất động của $f$.
2. Một cân bằng Nash $(x^*, y^*)$ của $(A, -A)$ có $x^{\mathsf T} A y^* \le x^{*\mathsf T} A y^* \le x^{*\mathsf T} A y$ với mọi $x$ và $y$. Vậy nó là một điểm yên ngựa, và @prop:zsum-saddle cho giá trị và các chiến lược tối ưu.
:::

::: solution exr:nfix-hex-brouwer
Cho $f$ không có điểm bất động. Theo @thm:extreme-value-rn, $|f(x) - x|_\infty \ge \varepsilon > 0$ trên hình vuông, và theo @thm:uniform-continuity-rn có một $m$ với $1/(m - 1) < \varepsilon / 2$ và $|f(x) - f(x')|_\infty < \varepsilon / 2$ khi $|x - x'|_\infty \le 1/(m - 1)$. Gán cho ô $(a, b)$ điểm $x = (a - 1, b - 1)/(m - 1)$, và tô ô đó màu đen nếu $|f_1(x) - x_1| \ge \varepsilon$; nếu ô đó trắng, thì $|f_2(x) - x_2| \ge \varepsilon$.

Nếu hai ô kề nhau $x$, $x'$ đều đen với $f_1(x) - x_1 \ge \varepsilon$ và $f_1(x') - x'_1 \le -\varepsilon$, thì $2 \varepsilon \le (f_1(x) - f_1(x')) - (x_1 - x'_1) < \varepsilon$. Vậy $f_1 - x_1$ giữ một dấu dọc theo một chuỗi đen. Nhưng nó $\ge 0$ tại nơi $x_1 = 0$ và $\le 0$ tại nơi $x_1 = 1$. Vậy không có chuỗi đen nào từ $a = 1$ đến $a = m$, và với $f_2$, không có chuỗi trắng nào từ $b = 1$ đến $b = m$, trái với phần 1.
:::

::: solution exr:nfix-sperner-lean
Khi đi từ $n$ đến $n + 1$, tập được thêm chỉ số $n$ đúng khi $f(n) \ne f(n + 1)$; sau đó kiểm tra tám trường hợp. Lean 4 với Mathlib chấp nhận tệp này.
```lean
import Mathlib

/-- The parity of the number of label changes along a path. -/
theorem changes_parity (f : ℕ → Bool) (n : ℕ) :
    ((Finset.range n).filter (fun i => f i ≠ f (i + 1))).card % 2 = 1 ↔ f 0 ≠ f n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.range_add_one, Finset.filter_insert]
    have hn : n ∉ (Finset.range n).filter (fun i => f i ≠ f (i + 1)) := by simp
    generalize ((Finset.range n).filter (fun i => f i ≠ f (i + 1))) = s at ih hn ⊢
    by_cases h : f n ≠ f (n + 1)
    · rw [ite_eq_left_of_eq_true _ _ (eq_true h), Finset.card_insert_of_notMem hn]
      revert ih h
      generalize f 0 = a
      generalize f n = b
      generalize f (n + 1) = c
      cases a <;> cases b <;> cases c <;> simp <;> omega
    · rw [ite_eq_right_of_eq_false _ _ (eq_false h)]
      revert ih h
      generalize f 0 = a
      generalize f n = b
      generalize f (n + 1) = c
      cases a <;> cases b <;> cases c <;> simp

/-- Sperner's lemma in dimension one: a path whose ends carry the labels
`false` and `true` has an odd number of steps where the label changes. -/
theorem sperner_one (f : ℕ → Bool) (n : ℕ) (h0 : f 0 = false) (hn : f n = true) :
    Odd ((Finset.range n).filter (fun i => f i ≠ f (i + 1))).card := by
  rw [Nat.odd_iff, changes_parity, h0, hn]
  decide
```
:::
