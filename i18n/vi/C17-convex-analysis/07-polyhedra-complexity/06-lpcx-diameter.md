---
title: "Đường kính của một tập đa diện"
source: content/C17-convex-analysis/07-polyhedra-complexity/06-lpcx-diameter.md
source_hash: "be2f9835"
translator: agent
reviewed_by: ""
---

Một đa giác có $n$ cạnh có hai đỉnh cách nhau một khoảng $\lfloor n/2 \rfloor$. Một đa giác không bị chặn có $n$ cạnh là một đường đi gồm $n - 1$ đỉnh, và hai đỉnh đầu mút của nó cách nhau một khoảng $n - 2$. Khi số chiều là $d$, khoảng cách có bị chặn bởi một hàm chỉ của $n$ và $d$ không? Mục này chứng minh cận $(n - d)^{\log_2 d}$.

Trong mục này và mục sau, một tập đa diện $P = \{ x : A x \le b \}$ nằm trong $\mathbb{R}^d$, hệ có $m$ hàng, và $n$ đếm số mặt tối đa, như trong các bài báo của Todd và Santos.

::: definition def:lpcx-diameter (Đồ thị và đường kính) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $P$ là một tập đa diện có một đỉnh. Đồ thị $G(P)$ của nó có các đỉnh của $P$ làm nút, và có một cạnh giữa hai đỉnh kề nhau bất kỳ. Với các đỉnh $u$ và $w$, $\delta(u, w)$ là số cạnh nhỏ nhất của một hành trình từ $u$ đến $w$ trong $G(P)$, và $\delta(P)$ là giá trị lớn nhất của $\delta(u, w)$. Với $1 \le d \le n$, $\Delta(d, n)$ là giá trị lớn nhất của $\delta(P)$ trên mọi tập đa diện $P \subseteq \mathbb{R}^d$ số chiều $d$ có một đỉnh và có nhiều nhất $n$ mặt tối đa. Cả $P$ bị chặn lẫn $P$ không bị chặn đều được tính. Tập đa diện $P$ là đơn nếu mỗi đỉnh nằm trong đúng $d$ mặt tối đa.
:::

Ngay sau đây ta chứng minh rằng $G(P)$ liên thông, nên $\delta(P)$ hữu hạn. Theo @prop:lpcx-facets, một hệ không thừa mô tả $P$ có nhiều nhất $n$ hàng. Mỗi đỉnh là nghiệm của $d$ hàng chặt độc lập, nên $P$ có nhiều nhất $\binom{n}{d}$ đỉnh và $\Delta(d, n) < \binom{n}{d}$. Các hàng chặt tại một đỉnh có hạng $d$, nên $P$ có ít nhất $d$ mặt tối đa. Với $n = d$ chỉ có một đỉnh, nên $\Delta(d, d) = 0$. Todd đếm các tập đa diện có đúng $n$ mặt tối đa [@todd2014]. Với “nhiều nhất $n$”, $\Delta(d, n)$ tăng theo $n$, và cận của mục này vẫn không đổi, vì cận đó tăng theo $n$.

Một song ánh afin giữa hai không gian afin biến các mặt thành các mặt. Vậy một mặt tối đa của một tập đa diện trong $\mathbb{R}^d$ được coi là một tập đa diện trong $\mathbb{R}^{d - 1}$. Theo nhận xét sau @prop:lpcx-facets, nó có nhiều nhất $n - 1$ mặt tối đa, và nó có một đỉnh, vì nó không chứa đường thẳng nào. Các cạnh của nó là các cạnh của $P$ theo phần (4) của @prop:lpcx-faces, nên các khoảng cách trong một mặt tối đa ít nhất bằng các khoảng cách trong $P$.

::: lemma lem:lpcx-connected (Các đỉnh kề tốt hơn) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $v$ là một đỉnh của $P$, và cho $c^{\mathsf T} x$ bị chặn trên trên $P$. Nếu $v$ không làm cực đại $c^{\mathsf T} x$ trên $P$, thì $v$ có một đỉnh kề $v'$ với $c^{\mathsf T} v' > c^{\mathsf T} v$. Vậy $G(P)$ liên thông.
:::

::: proof
Cho $I = I(v)$. Có $x \in P$ với $c^{\mathsf T} x > c^{\mathsf T} v$, và $A_I (x - v) \le 0$. Vậy $Q = \{ e : A_I e \le 0, \ c^{\mathsf T} e = 1 \}$ khác rỗng. Một đường thẳng trong $Q$ có một vectơ chỉ phương $g \ne 0$ với $A_I g = 0$, trái với $\operatorname{rank} A_I = d$. Vậy $Q$ có một đỉnh $r$ theo @prop:cvxs-pointed. Tại $r$, các hàng chặt của $Q$ có hạng $d$, nên $T = \{ i \in I : a_i^{\mathsf T} r = 0 \}$ có hạng ít nhất $d - 1$, và hạng $d$ sẽ buộc $r = 0$. Vậy $\operatorname{rank} A_T = d - 1$. Cho $t^* = \sup \{ t \ge 0 : v + t r \in P \}$. Các hàng ngoài $I$ là ngặt tại $v$, nên $t^* > 0$. Vì $c^{\mathsf T}(v + t r) = c^{\mathsf T} v + t$, $t^*$ hữu hạn. Tại $v' = v + t^* r$, các hàng của $T$ là chặt, các hàng của $I \setminus T$ thì không, và có một hàng $j \notin I$ với $a_j^{\mathsf T} r > 0$ là chặt. Vì $A_T r = 0$, $a_j$ không nằm trong không gian hàng của $A_T$, nên $v'$ là một đỉnh. Ngoài ra $I(v) \cap I(v') = T$ có hạng $d - 1$, nên $v$ và $v'$ kề nhau theo phần (5) của @prop:lpcx-faces, và $c^{\mathsf T} v' = c^{\mathsf T} v + t^*$.

Với các đỉnh $v$ và $w$, đặt $c = \sum_{i \in I(w)} a_i$. Khi đó $c^{\mathsf T} x \le \sum_{i \in I(w)} b_i = c^{\mathsf T} w$ trên $P$, và dấu bằng chỉ xảy ra khi $A_{I(w)} x = b_{I(w)}$, tức là $x = w$. Từ $v$, đi sang các đỉnh kề tốt hơn. Các giá trị tăng, và chỉ có hữu hạn đỉnh, nên hành trình kết thúc tại điểm cực đại $w$.
:::

## Các tập đa diện đơn

::: proposition prop:lpcx-simple (Đưa về các tập đa diện đơn) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $P \subseteq \mathbb{R}^d$ có số chiều $d$, có một đỉnh và có nhiều nhất $n$ mặt tối đa. Khi đó có một tập đa diện đơn $P'$ số chiều $d$ có một đỉnh, có nhiều nhất $n$ mặt tối đa và có $\delta(P') \ge \delta(P)$. Vậy $\Delta(d, n)$ là giá trị lớn nhất của $\delta$ trên các tập đa diện đơn.
:::

::: proof
Lấy một hệ không thừa mô tả $P$ với $m \le n$ hàng. Với một tập chỉ số $B$ gồm $d$ hàng độc lập, đặt $p_B(\varepsilon) = A_B^{-1}(b_B + \varepsilon \beta_B)$, với một vectơ $\beta > 0$ mà ta chọn ngay sau đây. Với $j \notin B$, số $f_{B j}(\varepsilon) = a_j^{\mathsf T} p_B(\varepsilon) - b_j - \varepsilon \beta_j$ là hàm afin theo $\varepsilon$, và hệ số góc của nó là $a_j^{\mathsf T} A_B^{-1} \beta_B - \beta_j$. Hữu hạn hệ số góc này khác không ở ngoài hữu hạn siêu phẳng trong không gian của $\beta$, nên ta chọn $\beta > 0$ nằm ngoài các siêu phẳng đó. Khi đó mỗi $f_{B j}$ có nhiều nhất một không điểm. Cho $\varepsilon_0 > 0$ nhỏ hơn mọi không điểm dương, và cố định $0 < \varepsilon < \varepsilon_0$. Đặt $P' = \{ x : A x \le b + \varepsilon \beta \}$.

$P'$ chứa $P$, nên nó có số chiều $d$. Nó có cùng nón lùi xa $\{ e : A e \le 0 \}$ với $P$, và $\operatorname{rank} A = d$, nên nó không chứa đường thẳng nào và có một đỉnh. Một đỉnh $x$ của $P'$ có $d$ hàng chặt độc lập $B$, nên $x = p_B(\varepsilon)$, và $f_{B j}(\varepsilon) \ne 0$ với $j \notin B$. Vậy có đúng $d$ hàng chặt tại $x$. Bỏ các hàng thừa của hệ mô tả $P'$. Các hàng chặt tại $x$ vẫn có hạng $d$, nên còn lại đúng $d$ hàng trong số đó, và $x$ nằm trong đúng $d$ mặt tối đa. Vậy $P'$ là đơn, và nó có nhiều nhất $m \le n$ mặt tối đa.

Nếu $p_B(\varepsilon)$ là một đỉnh của $P'$, thì $f_{B j} \le 0$ trên $(0, \varepsilon_0)$ với mọi $j \notin B$, nên $f_{B j}(0) \le 0$, và $p_B(0)$ là một đỉnh của $P$. Đặt $\varphi(p_B(\varepsilon)) = p_B(0)$. Mỗi đỉnh $y$ của $P$ là một ảnh. Thật vậy, cho $I = I(y)$. Tập $\{ e : A_I e \le \beta_I \}$ chứa $0$ và không chứa đường thẳng nào, nên nó có một đỉnh $e^* = A_B^{-1} \beta_B$ với $B \subseteq I$. Khi đó $p_B(\varepsilon) = y + \varepsilon e^*$ thỏa mãn các hàng của $I$, và cũng thỏa mãn các hàng $j \notin I$ với $\varepsilon$ nhỏ, vì $a_j^{\mathsf T} y < b_j$. Dấu của $f_{B j}$ không đổi trên $(0, \varepsilon_0)$, nên $p_B(\varepsilon) \in P'$ với $\varepsilon$ đã chọn, và $\varphi(p_B(\varepsilon)) = y$.

Cho $x$ và $x'$ là các đỉnh kề nhau của $P'$ với các tập hàng chặt $B$ và $B'$. Theo phần (5) của @prop:lpcx-faces, $B \cap B'$ có hạng $d - 1$, nên nó có $d - 1$ hàng độc lập. Các điểm $\varphi(x)$ và $\varphi(x')$ nằm trong mặt $F_{B \cap B'}$ của $P$, mặt này có số chiều nhiều nhất là $1$ theo phần (3) của @prop:lpcx-faces. Nếu $\varphi(x) \ne \varphi(x')$, chúng là hai đỉnh của mặt này, nên mặt này là đoạn thẳng giữa chúng, một cạnh của $P$. Do đó $\varphi$ biến mỗi hành trình trong $G(P')$ thành một hành trình trong $G(P)$ không dài hơn, và $\delta(y, y') \le \delta(x, x')$ với các tạo ảnh $x$ và $x'$ của $y$ và $y'$. Vậy $\delta(P) \le \delta(P')$.
:::

## Công thức truy hồi

Cho $y$ là một đỉnh có đúng $d$ hàng chặt $I(y)$. Với $i \in I(y)$, cho $r_i$ là nghiệm của $a_l^{\mathsf T} r_i = 0$ với $l \in I(y) \setminus \{ i \}$ và $a_i^{\mathsf T} r_i = -1$. Cho $t_i$ là số $t$ lớn nhất với $y + t r_i \in P$, hoặc $\infty$. Nếu $t_i < \infty$, thì $y + t_i r_i$ là một đỉnh, như trong chứng minh của @lem:lpcx-connected, và nó kề với $y$. Mỗi đỉnh kề $y'$ của $y$ đều xuất hiện theo cách này. Thật vậy, $I(y) \cap I(y')$ có hạng $d - 1$, nên nó là $I(y) \setminus \{ i \}$ với một $i$ nào đó, và $y' - y$ là một bội dương của $r_i$. Các điểm $y + t r_i$ với $0 < t < t_i$ chỉ có $d - 1$ hàng chặt, nên $y' = y + t_i r_i$.

::: lemma lem:lpcx-recursion (Công thức truy hồi) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $d \ge 2$.

1. Nếu $d < n < 2d$, thì $\Delta(d, n) \le \Delta(d - 1, n - 1)$.
2. Nếu $d \le \lfloor n/2 \rfloor$, thì $\Delta(d, n) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2$.
:::

::: proof
Theo @prop:lpcx-simple, ta có thể lấy $P$ đơn, với một hệ không thừa gồm $m \le n$ hàng, nên các hàng ứng với các mặt tối đa. Cho $u$ và $w$ là các đỉnh.

(1) Mỗi đỉnh $u$ và $w$ nằm trong $d$ mặt tối đa, và $2d > n \ge m$. Vậy chúng có chung một mặt tối đa $F$, và $\delta(u, w) \le \delta(F) \le \Delta(d - 1, n - 1)$.

(2) Nếu $m \le \lfloor n/2 \rfloor$, thì $\delta(P) \le \Delta(d, \lfloor n/2 \rfloor)$. Cho $m > \lfloor n/2 \rfloor$. Với một đỉnh $x$, cho $R_k(x)$ là tập các mặt tối đa chứa một đỉnh $y$ với $\delta(x, y) \le k$ (@fig:lpcx-recursion). Mỗi mặt tối đa có một đỉnh, và mỗi đỉnh cách $x$ không quá $\delta(P)$, nên $R_k(x)$ chứa cả $m$ mặt tối đa khi $k$ lớn. Vì $\lvert R_0(x) \rvert = d \le \lfloor n/2 \rfloor$, có một số $k_x$ lớn nhất với $\lvert R_{k_x}(x) \rvert \le \lfloor n/2 \rfloor$.

Ta chứng minh $k_x \le \Delta(d, \lfloor n/2 \rfloor)$. Đặt $k = k_x$, $R = R_k(x)$, và $Q = \{ z : A_R z \le b_R \}$. Khi đó $Q \supseteq P$ có số chiều $d$, có nhiều nhất $\lfloor n/2 \rfloor$ mặt tối đa, và có đỉnh $x$. Cho $y$ là một đỉnh của $P$ với $\delta(x, y) \le k - 1$. Các hàng chặt của nó nằm trong $R$, nên $y$ là một đỉnh của $Q$ với cùng $d$ hàng chặt và cùng các $r_i$. Cho $t_i$ và $t_i^Q$ là các số ở trên ứng với $P$ và $Q$, nên $t_i \le t_i^Q$. Nếu $t_i = \infty$, tia nằm trong $P \subseteq Q$. Nếu $t_i < \infty$, hàng chặn $y + t r_i$ lại là chặt tại một đỉnh cách $x$ không quá $k$, nên nó nằm trong $R$, và $t_i^Q = t_i$. Vậy $y$ có cùng các đỉnh kề trong $G(P)$ và $G(Q)$. Bằng quy nạp theo $j \le k$, các đỉnh cách $x$ không quá $j$ là như nhau trong $G(P)$ và $G(Q)$. Bây giờ $R_{k + 1}(x) \ne R_k(x)$, nên có một đỉnh cách $x$ một khoảng $k + 1$ trong $G(P)$, và có một đỉnh $y$ cách $x$ đúng $k$. Trong $G(Q)$, đỉnh này cũng cách $x$ một khoảng $k$. Vậy $k \le \delta(Q) \le \Delta(d, \lfloor n/2 \rfloor)$.

Bây giờ mỗi tập $R_{k_u + 1}(u)$ và $R_{k_w + 1}(w)$ có ít nhất $\lfloor n/2 \rfloor + 1$ mặt tối đa, và $2(\lfloor n/2 \rfloor + 1) > n \ge m$. Vậy chúng có chung một mặt tối đa $F$. Mặt này chứa một đỉnh $u'$ với $\delta(u, u') \le k_u + 1$ và một đỉnh $w'$ với $\delta(w, w') \le k_w + 1$. Vậy
$$ \delta(u, w) \le (k_u + 1) + \delta(F) + (k_w + 1) \le \Delta(d - 1, n - 1) + 2 \Delta(d, \lfloor n/2 \rfloor) + 2 . $$
:::

::: figure fig:lpcx-recursion {fig=c17-lpcx-recursion width=0.6}
Một thập giác, nên $d = 2$, $n = 10$ và $\lfloor n/2 \rfloor = 5$. Tập $R_1(u)$ có $4$ cạnh và $R_2(u)$ có $6$ cạnh, nên $k_u = 1$. Các cạnh nét đậm là $R_2(u)$ và $R_2(w)$, hai tập này có chung hai cạnh nét đứt.
:::

Chứng minh cần giả thiết tập đa diện là đơn. Lấy hình chóp đáy vuông với đỉnh chóp $y = (0, 0, 1)$ và đáy $[-1, 1]^2 \times \{ 0 \}$. Bốn mặt tối đa gặp nhau tại $y$. Các mặt tối đa $x_3 \le 1 - x_1$ và $x_3 \le 1 + x_1$ đối diện nhau, và hai hàng này xác định một đường thẳng qua $y$, đường thẳng này rời khỏi hình chóp ngay lập tức. Vậy một tập gồm $d - 1$ hàng chặt không nhất thiết cho một cạnh, và mô tả các đỉnh kề trước @lem:lpcx-recursion không còn đúng tại $y$.

## Cận

Chứng minh là một phép quy nạp theo $d$, và với mỗi $d$ là quy nạp theo $n$. Số chiều $1$ và số chiều $2$ được xử lý trực tiếp. Với $d \ge 3$ và $n \ge 2d$, phần (2) của @lem:lpcx-recursion và cận quy nạp đưa khẳng định về một bất đẳng thức theo $d$ và $m = n - d$. Bất đẳng thức này đúng với $m \ge 10$ nếu $d = 3$ và với $m \ge 8$ nếu $d \ge 4$, và một chương trình kiểm tra $17$ trường hợp còn lại.

::: theorem thm:lpcx-diameter (Kalai, Kleitman và Todd) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Với $1 \le d \le n$, $\Delta(d, n) \le (n - d)^{\log_2 d}$, với quy ước $0^0 = 1$. Nói riêng $\Delta(2, n) = n - 2$ với $n \ge 2$.
:::

::: proof
Với $d = 1$, một tập đa diện có một đỉnh là một tia hoặc một đoạn thẳng, nên $\Delta(1, n) \le 1$. Với $n = d$, $\Delta(d, d) = 0$. Đặt $m = n - d \ge 1$.

Cho $d = 2$, và cho $u$ và $w$ là các đỉnh với $\delta = \delta(u, w) \ge 2$. Một hành trình ngắn nhất $u = v_0, \dots, v_\delta = w$ có các đỉnh đôi một khác nhau, và các cạnh $E_j = [v_{j - 1}, v_j]$ của nó là các mặt tối đa. Một mặt số chiều $1$ có nhiều nhất hai đỉnh, nên các $E_j$ đôi một khác nhau. Cho $F_0 \ne E_1$ là một mặt tối đa chứa $u$, và $F_{\delta + 1} \ne E_\delta$ là một mặt tối đa chứa $w$. Nếu $F_0 = E_j$ với $j \ge 2$, thì $u \in \{ v_{j - 1}, v_j \}$, điều này không thể xảy ra, và tương tự $F_{\delta + 1} \ne E_j$ với $j < \delta$. Nếu $F_0 = F_{\delta + 1}$, thì $u$ và $w$ nằm trên một cạnh và $\delta \le 1$. Vậy $F_0, E_1, \dots, E_\delta, F_{\delta + 1}$ là $\delta + 2$ mặt tối đa đôi một khác nhau, và $\delta \le n - 2$. Nếu $\delta = 1$, thì $n \ge 3$, vì mỗi đỉnh $u$ và $w$ nằm trong hai mặt tối đa, và hai mặt tối đa có chung nhiều nhất một điểm. Vậy luôn có $\delta \le n - 2$. Đa giác không bị chặn ở đầu mục cho thấy $\Delta(2, n) = n - 2$.

Cho $d \ge 3$. Nếu $n < 2d$, phần (1) của @lem:lpcx-recursion cho $\Delta(d, n) \le m^{\log_2(d - 1)} \le m^{\log_2 d}$. Cho $n \ge 2d$, nên $m \ge d$. Khi đó $\lfloor n/2 \rfloor - d \le (m - d)/2$, và $(x/2)^{\log_2 d} = x^{\log_2 d}/d$. Phần (2) và giả thiết quy nạp cho
$$ \Delta(d, n) \le \Delta(d - 1, n - 1) + \frac{2}{d} (m - d)^{\log_2 d} + 2 . $$ {#eq:lpcx-todd-step}
Với $d = 3$, dùng $\Delta(2, n - 1) = m$ và $(m - 3)^{\log_2 3} < m^{\log_2 3}$. Vế phải nhỏ hơn $m + 2 + \frac23 m^{\log_2 3}$, và số này không vượt quá $m^{\log_2 3}$ nếu $m + 2 \le \frac13 m^{\log_2 3}$. Điều này đúng với $m = 10$, vì $10^{\log_2 3} = 38.46 \ge 36$, và với $m \ge 10$ đạo hàm $\frac13 \log_2 3 \cdot m^{\log_2(3/2)}$ của vế phải lớn hơn $1$. Với $d \ge 4$, dùng $\Delta(d - 1, n - 1) \le m^{\log_2(d - 1)}$. Chia @eq:lpcx-todd-step cho $m^{\log_2 d}$, và dùng $m^{\log_2((d - 1)/d)} = (1 - \frac1d)^{\log_2 m}$ và $m^{\log_2 d} = d^{\log_2 m}$. Với $m \ge 8$, ta có $\log_2 m \ge 3$, nên thương không vượt quá
$$ \Bigl( 1 - \frac1d \Bigr)^3 + \frac2d + \frac{2}{d^3} = 1 - \frac1d + \frac{3}{d^2} + \frac{1}{d^3} , $$
và số này không vượt quá $1$ khi $d^2 \ge 3d + 1$, tức là với $d \ge 4$. Các trường hợp còn lại là $d = 3$ với $6 \le n \le 12$ và $4 \le d \le m \le 7$. Một đường kính là một số nguyên. Vậy ta có thể thay mỗi $\Delta$ ở vế phải của phần (2) bằng phần nguyên của cận của nó, và ta gọi vế phải mới là $\rho$. `TestTodd` tính $\rho$, và mỗi giá trị đều nhỏ hơn cận:

| $d$ | $n$ | $\rho$ | $(n - d)^{\log_2 d}$ |
| --- | --- | --- | --- |
| $3$ | $6, 7, 8, 9$ | $5, 6, 9, 10$ | $5.70, 9, 12.82, 17.11$ |
| $3$ | $10, 11, 12$ | $15, 16, 21$ | $21.85, 27, 32.54$ |
| $4$ | $8, 9, 10, 11$ | $11, 14, 21, 25$ | $16, 25, 36, 49$ |
| $5$ | $10, 11, 12$ | $27, 38, 53$ | $41.97, 64.09, 91.68$ |
| $6$ | $12, 13$ | $66, 93$ | $102.68, 152.95$ |
| $7$ | $14$ | $154$ | $235.77$ |
:::

::: example ex:lpcx-todd-table (Độ lớn của cận)
Với $m = 2^k$, cận là $m^{\log_2 d} = d^k$. Vậy cận là $m$ với $d = 2$ và là $m^2$ với $d = 4$:

| $d$ | $m = 2$ | $m = 4$ | $m = 8$ | $m = 16$ | $m = 32$ |
| --- | --- | --- | --- | --- | --- |
| $2$ | $2$ | $4$ | $8$ | $16$ | $32$ |
| $3$ | $3$ | $9$ | $27$ | $81$ | $243$ |
| $4$ | $4$ | $16$ | $64$ | $256$ | $1024$ |
| $8$ | $8$ | $64$ | $512$ | $4096$ | $32768$ |

Với $d = 8$ và $m = 32$, cận $32768$ lớn hơn rất nhiều so với $n - d = 32$. Khi $d$ tăng theo $n$, cận tăng nhanh hơn mọi đa thức theo $n$, nên nó là tựa đa thức chứ không phải là đa thức. Kalai và Kleitman chứng minh cận đầu tiên như vậy, $\Delta(d, n) \le n^{\log d + 2}$, bằng công thức truy hồi của @lem:lpcx-recursion [@kalaikleitman1992]. Dạng ở trên là của Todd [@todd2014].
:::

## Các đa diện lồi có đỉnh trong khối lập phương

Một đa diện lồi $0/1$ là một đa diện lồi có các đỉnh nằm trong $\{ 0, 1 \}^d$. Một tọa độ $j$ là hằng số trên $P$ nếu mọi đỉnh có cùng giá trị $x_j$.

::: proposition prop:lpcx-zero-one (Naddef) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $P$ là một đa diện lồi $0/1$.

1. $\delta(P) \le \dim P$.
2. Nếu $\dim P = d$ và $P$ có $n$ mặt tối đa, thì $\delta(P) \le n - d$.
:::

::: proof
(1) Quy nạp theo $\dim P$. Nếu $P$ có đúng một đỉnh, $\delta(P) = 0$. Cho $u \ne w$ là các đỉnh. Trước hết giả sử $u_j = w_j$ với một tọa độ $j$ không hằng. Vì $0 \le x_j \le 1$ trên $P$, tập $F = \{ x \in P : x_j = u_j \}$ là một mặt: nó làm cực tiểu $x_j$ hoặc $-x_j$. Nó là một đa diện lồi $0/1$, và $F \ne P$. Vậy $\operatorname{aff} P$ không nằm trong siêu phẳng $x_j = u_j$, và $\dim F < \dim P$. Theo giả thiết quy nạp, $\delta(u, w) \le \dim F \le \dim P - 1$. Trong trường hợp còn lại, $u$ và $w$ khác nhau ở mọi tọa độ không hằng. Cho $u'$ là một đỉnh kề của $u$ (@lem:lpcx-connected). Nó khác $u$ ở một tọa độ $j$ không hằng, nên $u'_j = w_j$. Nếu $u' = w$, thì $\delta(u, w) = 1$. Nếu không, trường hợp thứ nhất cho $\delta(u', w) \le \dim P - 1$, nên $\delta(u, w) \le \dim P$.

(2) Quy nạp theo $d$. Nếu $n \ge 2d$, thì $\delta(P) \le d \le n - d$ theo (1). Nếu $n < 2d$, thì hai đỉnh $u$ và $w$, mỗi đỉnh nằm trong ít nhất $d$ mặt tối đa, có chung một mặt tối đa $F$. Cho $\operatorname{aff} F = v + L$. Thu hẹp của các hàm tọa độ lên $L$ sinh ra đối ngẫu của $L$, nên có $d - 1$ hàm trong số đó lập thành một cơ sở của đối ngẫu này. Phép chiếu lên các tọa độ này biến $\operatorname{aff} F$ lên $\mathbb{R}^{d - 1}$ bằng một song ánh afin. Nó biến $F$ lên một đa diện lồi $0/1$ số chiều $d - 1$ có nhiều nhất $n - 1$ mặt tối đa và có cùng đồ thị. Theo giả thiết quy nạp, $\delta(u, w) \le (n - 1) - (d - 1) = n - d$.
:::

Phần (2) là của Naddef [@naddef1989], như bài tổng quan của Santos cho biết [@santos2013, Section 4.5].

::: check chk:lpcx-diameter
1. Hãy đưa ra một tập đa diện trong $\mathbb{R}^2$ có $5$ mặt tối đa và đường kính $3$.
2. Trong thập giác của @fig:lpcx-recursion, tìm $k_u$ nếu thay $\lfloor n/2 \rfloor$ bằng $7$.
3. Với đơn hình có các đỉnh $0, e_1, \dots, e_d$, hãy so sánh $\delta(P)$, $\dim P$ và $n - d$ với @prop:lpcx-zero-one.
:::
