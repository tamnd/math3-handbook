---
title: "Điểm chính quy và điểm kỳ dị"
source: content/N20-geometric-measure-theory/10-varifolds-allard/08-vrfd-singular.md
source_hash: "0594b58a"
translator: agent
reviewed_by: ""
---

Cho $V$ là một varifold nguyên với độ cong trung bình bị chặn, và cho $M$ là giá của $\lVert V \rVert$. Một điểm $x \in M$ là *chính quy* nếu $M \cap B(x, s)$ là một đa tạp con lớp $C^1$ và có số chiều $m$ với một $s > 0$ nào đó. Các điểm khác của $M$ là *kỳ dị*. Tập các điểm kỳ dị lớn đến đâu?

::: corollary cor:vrfd-dense (Các điểm chính quy là trù mật) {lean="none: Mathlib has no varifolds"}
Cho $V$ là một varifold nguyên trong $U$ với độ cong trung bình bị chặn bởi $\Lambda$, và cho $M$ là giá của $\lVert V \rVert$. Tập các điểm chính quy là mở trong $M$ và trù mật trong $M$.
:::

::: proof
Tập này là mở theo định nghĩa. Cho $\mu = \lVert V \rVert$ và $\Theta(x) = \Theta^m(\mu, x)$, và cho $W \subset U$ là một tập mở gặp $M$. Khi đó $\mu(W) > 0$. Ta tìm một điểm chính quy trong $W$.

*Một tập nhỏ hơn với số bội là hằng.* Mật độ là một số nguyên dương tại $\mu$-hầu hết mọi điểm. Cho $k$ là số nguyên nhỏ nhất mà $\{ x \in W : \Theta(x) = k \}$ có trọng lượng dương. Khi đó $\Theta \ge k$ hầu khắp nơi trong $W$, và theo @cor:vrfd-density, tại mọi điểm của $M \cap W$. Chọn $x \in M \cap W$ với $\Theta(x) = k$. Mật độ là nửa liên tục trên, nên có một hình cầu $W' = B(x, s) \subset W$ với $\Theta < k + 1$ trong $W'$. Do đó $\Theta = k$ hầu khắp nơi trong $W'$.

*Chia cho $k$.* Varifold $V' = \frac1k V$ trong $W'$ có mật độ $1$ hầu khắp nơi, nên nó là nguyên, và nó có cùng giá và cùng $\vec H$. Theo @cor:hcov-lebesgue-points, hầu hết mọi $x' \in M \cap W'$ là điểm Lebesgue của $y \mapsto P_{T_yM}$. Với một $x'$ như vậy có mật độ $1$ và với $T = T_{x'}M$, độ dôi của $V'$ trong $B(x', r)$ đối với $T$ tiến tới $0$ khi $r \to 0$. Thương $\frac{\lVert V' \rVert(B(x', r))}{\omega_m r^m}$ tiến tới $1$, và $\Lambda r \to 0$. Vậy @thm:vrfd-allard áp dụng được cho $V'$ trong $B(x', r)$ với $r$ nhỏ, và $x'$ là chính quy.
:::

Một tập mở trù mật có thể có độ đo nhỏ. Vậy hệ quả này không nói rằng hầu hết mọi điểm là chính quy, và với một độ cong trung bình bị chặn thì điều đó sai.

::: example ex:vrfd-big-singular (Một tập kỳ dị có độ đo dương)
Cho $K \subset \mathbb{R}^m$ là một tập compact có độ đo dương và không có điểm trong, chẳng hạn một tích các tập Cantor có độ dài dương. Có một hàm $u \ge 0$ lớp $C^\infty$ trên $\mathbb{R}^m$ với các đạo hàm bị chặn và $\{ u = 0 \} = K$. Để tìm nó, hãy phủ phần bù của $K$ bằng đếm được hình cầu $B_j$, lấy các hàm trơn $b_j$ dương đúng trên $B_j$, rồi cộng chúng với các hệ số nhỏ. Cho $T = \mathbb{R}^m \times \{0\}$, và cho $V$ là tổng của $\mathbf{v}(T)$ và $\mathbf{v}(\operatorname{graph} u)$ trong $\mathbb{R}^{m+1}$.

Cả hai phần có độ cong trung bình bị chặn, nên @eq:vrfd-bounded-curvature đúng với $V$. Các mặt phẳng tiếp xúc của hai phần trùng nhau trên $K$, vì $u$ có cực tiểu ở đó. Vậy $V$ là nguyên, với số bội $2$ trên $K \times \{0\}$ và $1$ ở những nơi khác.

Mọi điểm $x$ của $K \times \{0\}$ là kỳ dị. Giả sử giá $M$ là một đa tạp con $m$ chiều ở gần $x$. Nó chứa mặt phẳng $m$ chiều $T$, nên nó bằng $T$ ở gần $x$. Nhưng mọi hình cầu quanh $x$ chứa các điểm của đồ thị với $u > 0$. Đây là một mâu thuẫn. Tập kỳ dị có độ đo $\mathcal{H}^m(K) > 0$.
:::

Varifold này không dừng. Các điểm chính quy là những điểm mà ở gần chúng, một tấm nằm tách khỏi tấm kia.

## Phóng to một điểm

Cho $V$ có độ cong trung bình bị chặn và cho $x \in U$. Một giới hạn của các varifold $(\eta_{x, r_j})_\# V$ với một dãy $r_j \to 0$ là một *varifold tiếp xúc* của $V$ tại $x$.

::: proposition prop:vrfd-tangent-varifold (Varifold tiếp xúc có trọng lượng hình nón) {lean="none: Mathlib has no varifolds"}
Mỗi dãy $r_j \to 0$ có một dãy con mà với nó $(\eta_{x,r_j})_\# V$ hội tụ tới một varifold $V_0$ trong $\mathbb{R}^n$. Nó là dừng, $\lVert V_0 \rVert(B(0, r)) = \Theta^m(\lVert V \rVert, x) \, \omega_m r^m$ với mọi $r > 0$, và $\lVert V_0 \rVert(\lambda A) = \lambda^m \lVert V_0 \rVert(A)$ với mọi tập Borel $A$ và mọi $\lambda > 0$.
:::

::: proof
Theo @cor:vrfd-density, các khối lượng của $V_j = (\eta_{x, r_j})_\# V$ trong $B(0, r)$ hội tụ tới $\Theta^m(\lVert V \rVert, x) \, \omega_m r^m$. Độ cong trung bình của $V_j$ bị chặn bởi $\Lambda r_j \to 0$. Các $V_j$ sống trên những tập mở lớn dần tới $\mathbb{R}^n$. Vậy @thm:vrfd-compactness và một dãy con đường chéo cho một giới hạn dừng $V_0$. Nó có các khối lượng này, vì $\Theta^m(\lVert V \rVert, x) \, \omega_m r^m$ liên tục theo $r$. Thương của nó là hằng, và @thm:vrfd-monotonicity cho $P_{S^\perp} y = 0$ với $V_0$-hầu hết mọi $(y, S)$.

Cho $\psi$ là một hàm lớp $C^1$ trên $\mathbb{R}^n \setminus \{0\}$ với $\psi(\lambda y) = \psi(y)$ khi $\lambda > 0$, và cho $g \in C_c^1((0, \infty))$. Với trường $X = g(|y|) \psi(y) y$ và $P_S y = y$, ta được $\operatorname{div}_S X = \psi \cdot (m g + |y| g')$, vì $P_S y \cdot \nabla \psi = y \cdot \nabla \psi = 0$. Cho $\nu$ là ảnh của độ đo $\psi \lVert V_0 \rVert$ qua $y \mapsto |y|$. Khi đó $\int (m g + s g') \, d\nu(s) = 0$. Với $g(s) = s^{-m} k(s)$, đây là $\int k'(s) s^{1-m} \, d\nu(s) = 0$ với mọi $k \in C_c^1((0, \infty))$. Vậy $d\nu = c \, s^{m-1} ds$ với một hằng số $c$. Điều này đúng với mọi $\psi$, và nó là khẳng định cuối cho các tập $A$ không chứa điểm $0$. Điểm $0$ có trọng lượng $0$.
:::

Nếu $V$ là nguyên thì $V_0$ là nguyên theo @thm:vrfd-integral-compactness. Vậy trọng lượng của nó xác định nó, và các phép vị tự không làm nó thay đổi: nó là một nón. Với một varifold bất kỳ, các mặt phẳng có thể thay đổi từ tỉ lệ này sang tỉ lệ khác.

Tại một điểm chính quy, varifold tiếp xúc duy nhất là mặt phẳng tiếp xúc với một số bội là hằng. Với ba nửa mặt phẳng và một điểm của cạnh chung, varifold tiếp xúc là chính $V$. Taylor đã nghiên cứu các màng xà phòng trong $\mathbb{R}^3$ như các tập thuộc một lớp do Almgren định nghĩa. Chúng chỉ có hai loại nón tiếp xúc kỳ dị: ba nửa mặt phẳng, và nón trên các cạnh của một tứ diện đều [@taylor1976].

## Điều gì còn mở

Cho $V$ là một varifold nguyên *dừng*. Tập kỳ dị của nó có độ đo $\mathcal{H}^m$ bằng không hay không? Năm 2025, Brena, Decio và De Lellis nêu điều này như một giả thuyết mở, và nêu một giả thuyết mạnh hơn rằng số chiều không quá $m - 1$ [@brenadeciodelellis2025]. Ba nửa mặt phẳng có một tập kỳ dị có số chiều $m - 1$, nên không thể có cận nào tốt hơn. Hai bản thảo của OpenAI tuyên bố có chứng minh: cho độ đo không, vào tháng 9 năm 2026 [@openai2026sa], và cho cận về số chiều, vào tháng 10 năm 2026 [@openai2026sb]. Chúng chưa được phản biện, và không có gì trong cuốn sách này phụ thuộc vào chúng. Với các mặt có diện tích *nhỏ nhất*, người ta biết nhiều hơn hẳn. Chương 11 xét trường hợp siêu mặt.

::: check chk:vrfd-singular
1. Vì sao chứng minh của @cor:vrfd-dense chia cho $k$ mà không chia cho mật độ tại mỗi điểm?
2. Cho $V$ là hai đường thẳng trong mặt phẳng cắt nhau tại $0$. Tìm tập kỳ dị và mọi varifold tiếp xúc tại $0$.
3. Với một varifold nguyên dừng, có phải mọi điểm có mật độ $1$ là chính quy không?
:::
