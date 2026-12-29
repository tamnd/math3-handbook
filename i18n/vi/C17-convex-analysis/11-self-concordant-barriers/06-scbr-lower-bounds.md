---
title: "Tham số có thể nhỏ đến đâu?"
source: content/C17-convex-analysis/11-self-concordant-barriers/06-scbr-lower-bounds.md
source_hash: "1f6340d5"
translator: agent
reviewed_by: ""
---

Khối lập phương $(0, 1)^n$ có hàm chắn $-\sum_i (\log x_i + \log(1 - x_i))$. Theo quy tắc tổng, đây là một $2n$-hàm chắn, và tham số của nó là $n$ (@exr:scbr-box). Khối lập phương có một hàm chắn với tham số không tăng theo $n$, như với nón Lorentz, hay không? Câu trả lời là không, và lý do mang tính địa phương: gần một đỉnh, khối lập phương trông giống góc tọa độ $\mathbb{R}^n_+$.

::: proposition prop:scbr-lower-bound (Các cận dưới cho tham số) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một $\nu$-hàm chắn trên $Q \ne \mathbb{R}^n$.

1. $\nu \ge 1$.
2. Cho $\bar x \in \partial Q$, cho $p_1, \dots, p_k \in \mathbb{R}^n$ và $\delta > 0$. Giả sử với mọi $t \in (0, \delta]^k$: (a) $\bar x + \sum_j t_j p_j \in Q$, và (b) $\bar x + \sum_{j \ne i} t_j p_j \notin Q$ với mọi $i$. Khi đó $\nu \ge k$.
:::

::: proof
Phần 1. Lấy $x \in Q$ và một hướng $h$ sao cho $x + Th \in \partial Q$ với một $T > 0$ nào đó và $x + th \in Q$ với $0 \le t < T$. Đặt $g(t) = \langle \phi'(x + th), h \rangle$. Tính nửa bị chặn (@prop:scbr-semiboundedness) tại $x + th$ theo hướng $x + Th$ cho $(T - t) g(t) \le \nu$. Vì $x + Th \notin Q$, @thm:scbr-dikin cho $\lVert (T - t) h \rVert_{x + th} \ge 1$, nên $g'(t) = \lVert h \rVert_{x + th}^2 \ge (T - t)^{-2}$. Do đó $g(t) \ge g(0) + \frac{1}{T - t} - \frac1T$, và
$$ \nu \ge (T - t) g(t) \ge (T - t) \Big( g(0) - \frac1T \Big) + 1 \to 1 \qquad (t \to T) . $$

Phần 2. Cố định $i$, cho $0 < \varepsilon < \delta/2$, $z = \bar x + \varepsilon \sum_j p_j$ và $S = \delta - \varepsilon$. Theo (a), $z + t p_i \in Q$ với $0 \le t \le S$. Theo (b), điểm $(z + tp_i) - (\varepsilon + t) p_i = \bar x + \varepsilon \sum_{j \ne i} p_j$ không thuộc $Q$ (@fig:scbr-corner). Vậy @thm:scbr-dikin cho $\lVert p_i \rVert_{z + tp_i}^2 \ge (\varepsilon + t)^{-2}$. Đặt $f(t) = \langle \phi'(z + tp_i), p_i \rangle$. Khi đó $f' \ge (\varepsilon + t)^{-2}$, và $(S - t) f(t) \le \nu$ theo tính nửa bị chặn theo hướng $z + S p_i$. Vậy
$$ \frac{\nu}{S - t} \ge f(t) \ge f(0) + \frac1\varepsilon - \frac{1}{\varepsilon + t} , \qquad\text{do đó}\qquad -\varepsilon f(0) \ge 1 - \frac{\varepsilon}{\varepsilon + t} - \frac{\varepsilon \nu}{S - t} . $$
Lấy $t = \sqrt\varepsilon$. Vế phải tiến tới $1$ khi $\varepsilon \to 0$. Vậy $\langle \phi'(z), -\varepsilon p_i \rangle \ge 1 - \eta(\varepsilon)$ với $\eta(\varepsilon) \to 0$, với mọi $i$. Ta có $\bar x - z = -\varepsilon \sum_i p_i$, và tính nửa bị chặn tại $z$ theo hướng $\bar x$ cho
$$ \nu \ge \langle \phi'(z), \bar x - z \rangle = \sum_{i=1}^k \langle \phi'(z), -\varepsilon p_i \rangle \ge k \big( 1 - \eta(\varepsilon) \big) . $$
Cho $\varepsilon \to 0$.
:::

::: figure fig:scbr-corner {fig=c17-scbr-corner width=0.6}
Chứng minh của phần 2 với $k = 2$ tại góc của một hình vuông. Từ $z = \bar x + \varepsilon (p_1 + p_2)$, đoạn thẳng theo hướng $p_1$ bắt đầu ở khoảng cách địa phương $\ge 1$ tính từ điểm bên ngoài $\bar x + \varepsilon p_2$. Độ dốc $-\varepsilon \langle \phi'(z), p_1 \rangle$ gần bằng $1$, và điều tương tự đúng với $p_2$.
:::

Trường hợp $Q = \mathbb{R}^n$ bị loại trừ vì một lý do chính đáng. Một hàm chắn trên $\mathbb{R}^n$ có $\langle \phi'(x), y - x \rangle \le \nu$ với mọi $y \in \mathbb{R}^n$, nên $\phi'(x) = 0$ và $\phi$ là hằng. Tham số của nó bằng $0$.

::: example ex:scbr-optimal (Các hàm chắn có tham số tốt nhất)
1. Góc tọa độ: tại $\bar x = 0$ lấy $p_i = e_i$ và một $\delta$ bất kỳ. Một điểm $\sum_j t_j e_j$ với mọi $t_j > 0$ nằm trong góc tọa độ mở, còn một điểm với $t_i = 0$ thì không. Vậy $\nu \ge n$, và $-\sum_i \log x_i$ là tốt nhất.
2. Khối lập phương $(0, 1)^n$: cũng các vectơ đó tại đỉnh $0$ với $\delta = \frac12$. Vậy $\nu \ge n$. Hàm chắn $-\sum_i (\log x_i + \log(1 - x_i))$ có tham số $n$ (@exr:scbr-box), nên nó là tốt nhất.
3. $\mathbb{S}^n_+$: tại $0$ lấy $p_i = E_{ii}$. Một ma trận đường chéo xác định dương khi và chỉ khi mọi phần tử đường chéo đều dương. Vậy $\nu \ge n$, và $-\log \det$ là tốt nhất.
4. $\mathbb{L}^{n+1}$: tại $0$ lấy $p_1 = (e_1, 1)$ và $p_2 = (-e_1, 1)$. Khi đó $t_1 p_1 + t_2 p_2 = ((t_1 - t_2) e_1, t_1 + t_2)$, và $\lvert t_1 - t_2 \rvert < t_1 + t_2$ khi cả hai đều dương. Với $t_2 = 0$, điểm $(t_1 e_1, t_1)$ nằm trên biên. Vậy $\nu \ge 2$, và $-\log(t^2 - \lVert x \rVert^2)$ là tốt nhất trong mọi số chiều. Không có góc cấp $3$. Với ba vectơ, (a) và (b) buộc $\bar x + t_1 p_1 + t_2 p_2$ nằm trên $\partial \mathbb{L}^{n+1}$ với mọi $t_1, t_2 > 0$ nhỏ, và tương tự với các cặp khác. Nhưng mỗi đoạn thẳng trong $\partial \mathbb{L}^{n+1}$ nằm trên một tia xuất phát từ $0$. Vậy $\bar x$, $p_1$, $p_2$ và $p_3$ nằm trên đường thẳng chứa một tia như vậy. Đường thẳng này không cắt phần trong của nón, và (a) không thỏa mãn.
:::

::: example ex:scbr-smooth-boundary (Khi cận yếu)
Hình tròn mở $D = \{ \lVert x \rVert < 1 \}$ trong $\mathbb{R}^2$ không có góc cấp $2$. Cho $\lVert \bar x \rVert = 1$. Vì $\lVert \bar x + v \rVert^2 = 1 + 2 \langle \bar x, v \rangle + \lVert v \rVert^2$, điều kiện (b) với $t_1$ nhỏ buộc $\langle \bar x, p_1 \rangle \ge 0$, và tương tự $\langle \bar x, p_2 \rangle \ge 0$. Nhưng (a) tại $t_1 = t_2$ buộc $\langle \bar x, p_1 + p_2 \rangle < 0$. Vậy phần 2 không cho gì, phần 1 cho $\nu \ge 1$, và $-\log(1 - \lVert x \rVert^2)$ đạt cận đó (@exr:scbr-ball).

Khi thiếu điều kiện (b), phần 2 sai. Tại $\bar x = (1, 0)$, các vectơ $p_1 = (-1, 1)$ và $p_2 = (-1, -1)$ thỏa mãn (a) với $\delta$ nhỏ, nhưng $\nu = 1 < 2$. Ở đây (b) không thỏa mãn, vì $\bar x + t_1 p_1$ nằm trong $D$ với $0 < t_1 < 1$.
:::

Làm thế nào để tìm hàm chắn cho các tập phức tạp hơn? @prop:scbr-barrier-rules xử lý các phép giao và các nghịch ảnh qua ánh xạ afin. Nhiều tập trong thực hành là các bóng, tức là các ảnh $\{ x : (x, u) \in P \text{ với một } u \text{ nào đó} \}$ của một tập $P$ đã có hàm chắn. Các quy tắc của @sec:scbr-parameter không cho hàm chắn nào cho một ảnh. @sec:scbr-entropic cho một hàm chắn cho mọi tập lồi đóng có điểm trong và không chứa đường thẳng, với $\nu \le n + 1$. Đó là một tích phân, không phải một công thức.

::: check chk:scbr-lower-bounds
1. Tam giác $x_1, x_2 > 0$, $x_1 + x_2 < 1$ có góc cấp $k$ nào, và từ đó suy ra cận dưới nào cho $\nu$?
2. Hãy nêu một $1$-hàm chắn cho nửa mặt phẳng $x_1 > 0$ trong $\mathbb{R}^2$. Vì sao phần 2 không cho $\nu \ge 2$ ở đó?
3. Trong chứng minh của phần 2, vì sao ta cần $t = \sqrt\varepsilon$ chứ không phải $t = \varepsilon$?
:::
