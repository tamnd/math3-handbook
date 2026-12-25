---
title: "Phương trình eikonal"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/04-phj-eikonal.md
source_hash: "9b3b0dea"
translator: agent
reviewed_by: ""
---

Ta giải $|\nabla u| = 1$ trong mặt phẳng với $u = 0$ trên một đường cong trơn, và tìm điểm đầu tiên nơi nghiệm trơn kết thúc. Cho $\gamma \colon I \to \mathbb{R}^2$ là một đường cong lớp $C^2$ với $|\gamma'| = 1$ trên một khoảng mở $I$, đặt $J(x_1, x_2) = (-x_2, x_1)$, và cho $\nu(y) = J\gamma'(y)$ là pháp tuyến đơn vị ở phía bên trái của đường cong. Độ cong có dấu $\kappa$ của @eq:cur-signed-curvature được định nghĩa bởi $\gamma'' = \kappa \nu$. Nó dương ở nơi đường cong uốn về phía $\nu$. Vì $J^2 = -1$ nên ta có $\nu' = J\gamma'' = \kappa J\nu = -\kappa\gamma'$.

Ta lấy $F = \frac12 (|p|^2 - 1)$. Hệ đặc trưng @eq:phj-system là
$$ x' = p , \qquad z' = |p|^2 = 1 , \qquad p' = 0 . $$
Theo @eq:phj-admissible, độ dốc trên đường cong vuông góc với đường cong, và nó có độ dài $1$. Ta chọn $\nu$. Nghiệm là
$$ X(y, s) = \gamma(y) + s\nu(y) , \qquad Z = s , \qquad P = \nu(y) . $$ {#eq:phj-normals}
Vậy các đường đặc trưng là các pháp tuyến thẳng của đường cong, và giá trị $s$ là độ dài đo dọc theo pháp tuyến.

::: proposition prop:phj-eikonal (Khoảng cách tới một đường cong và tiêu điểm đầu tiên) {lean="none: Mathlib has no distance to a curve with the first focal point and no smoothness of the distance function"}
Cho $\gamma$, $\nu$ và $\kappa$ như trên.

1. Mỗi $y_0 \in I$ có một khoảng $V_0 \ni y_0$ và một tập mở $N \supseteq \gamma(V_0)$ sao cho có đúng một nghiệm $C^2$ $u$ của $|\nabla u| = 1$ trên $N$ với $u = 0$ trên $\gamma(V_0)$ và $\nabla u(\gamma(y_0)) = \nu(y_0)$. Nghiệm đó được cho bởi $u(\gamma(y) + s\nu(y)) = s$.
2. Cho $D \subseteq N$ là một hình tròn mở quanh $\gamma(y_0)$. Nếu $x$ đủ gần $\gamma(y_0)$ thì $|u(x)|$ là khoảng cách từ $x$ tới cung $\gamma(V_0) \cap D$.
3. Đạo hàm của $X$ khả nghịch tại $(y, s)$ khi và chỉ khi $s\kappa(y) \ne 1$. Khi $\kappa(y) > 0$, tính khả nghịch mất đi lần đầu dọc theo pháp tuyến tại $s = \frac{1}{\kappa(y)}$, tâm của đường tròn mật tiếp.
4. Nếu $y \in I$ và $\gamma(y)$ là một điểm của đường cong gần $x$ nhất thì $x = \gamma(y) + s\nu(y)$ với $|s| = |x - \gamma(y)|$ và $s\kappa(y) \le 1$.
:::

::: proof
Phần 1 là @thm:phj-local với $n = 2$, $g = 0$ và $p_0 = \nu(y_0)$. Ma trận @eq:phj-noncharacteristic có các cột trực chuẩn $\gamma'(y_0)$ và $\nu(y_0)$. Chứng minh của định lý cho công thức.

Phần 2. Với $x \in D$ và mỗi điểm $\gamma(\eta) \in D$ với $\eta \in V_0$, bất đẳng thức giá trị trung bình dọc đoạn thẳng cho $|u(x)| = |u(x) - u(\gamma(\eta))| \le |x - \gamma(\eta)|$. Nếu $x$ đủ gần $\gamma(y_0)$ thì $x = \gamma(y) + s\nu(y)$ với $y$ đủ gần $y_0$ để $\gamma(y) \in D$. Với điểm này, $|x - \gamma(y)| = |s| = |u(x)|$. Vậy $|u(x)|$ là cực tiểu.

Phần 3. Theo @eq:phj-normals, $X_y = \gamma' + s\nu' = (1 - s\kappa)\gamma'$ và $X_s = \nu$, nên $\det(X_y, X_s) = 1 - s\kappa(y)$. Tâm của đường tròn mật tiếp là $\gamma + \frac1\kappa \nu$ (@def:osculating-circle).

Phần 4. Hàm $f(\eta) = \frac12 |x - \gamma(\eta)|^2$ đạt cực tiểu tại $\eta = y$. Vậy $f'(y) = -(x - \gamma) \cdot \gamma' = 0$, điều này cho $x - \gamma(y) = s\nu(y)$. Ngoài ra $0 \le f''(y) = |\gamma'|^2 - (x - \gamma) \cdot \gamma'' = 1 - s\kappa(y)$.
:::

Điểm $\gamma(y) + \frac{1}{\kappa(y)}\nu(y)$ là [tiêu điểm]{.idx} của pháp tuyến tại $y$. Ánh sáng rời đường cong dọc theo các pháp tuyến của nó trở nên sáng rực ở đó. Các tiêu điểm tạo thành [đường tiêu]{.idx}, tức là đường cong của các tâm cong. Theo phần 4, pháp tuyến cho khoảng cách tới đường cong nhiều nhất là tới tiêu điểm của nó. Nó có thể dừng sớm hơn, khi một phần khác của đường cong ở gần hơn.

::: example ex:phj-parabola (Khoảng cách tới một parabol)
Cho đường cong là $\gamma(a) = (a, a^2)$ với pháp tuyến $\nu = \frac{(-2a, 1)}{\sqrt{1 + 4a^2}}$ hướng lên trên. Độ cong của nó là $\kappa = 2(1 + 4a^2)^{-3/2}$. Vậy tiêu điểm là
$$ \gamma + \frac1\kappa \nu = (a, a^2) + \frac{1 + 4a^2}{2} (-2a, 1) = \big( {-4a^3} , \; 3a^2 + \tfrac12 \big) . $$
Đường tiêu là $16(x_2 - \frac12)^3 = 27x_1^2$, với một điểm lùi tại $(0, \frac12)$. Khoảng cách tiêu ngắn nhất là $\frac12$, tại đỉnh, nơi độ cong $2$ là lớn nhất.

Bình phương khoảng cách từ điểm $(0, h)$ trên trục là cực tiểu của $a^2 + (a^2 - h)^2$ theo $a$, một hàm bậc hai của $a^2 \ge 0$. Khi $h > 0$, ta được
$$ d(0, h) = \begin{cases} h , & 0 < h \le \frac12 , \\ \sqrt{h - \frac14} , & h \ge \frac12 . \end{cases} $$
Khi $h > \frac12$ có hai điểm gần nhất, với $a = \pm\sqrt{h - 1/2}$. Vậy nghiệm trơn kết thúc tại điểm lùi, và một đường các điểm gãy bắt đầu từ đó (@prop:phj-distance), như trong @fig:phj-parabola.
:::

::: figure fig:phj-parabola {fig=n9-phj-parabola width=0.75}
Các pháp tuyến của parabol $x_2 = x_1^2$ ở phía trong của nó, mỗi pháp tuyến được vẽ tới tiêu điểm $(-4a^3, 3a^2 + \frac12)$ của nó, với $a = -1, -\frac{9}{10}, \dots, 1$. Đường tiêu có một điểm lùi tại $(0, \frac12)$, cách đỉnh một khoảng $\frac12$. Trên đường nét đứt phía trên điểm lùi, khoảng cách tới parabol có một điểm gãy.
:::

Elip ở đầu chương có độ cong lớn nhất bằng $2$ tại hai đầu của trục lớn. Vậy ở đó các điểm gãy bắt đầu tại thời điểm $\frac12$ (@exr:phj-ellipse).

## Hai tốc độ

Giả sử ánh sáng có tốc độ $c_1$ ở dưới đường thẳng $x_2 = 0$ và tốc độ $c_2$ ở trên nó. Một mặt sóng phẳng tới từ phía dưới theo hướng $(\sin \theta_1, \cos \theta_1)$, sao cho $u = \frac{1}{c_1}(x_1 \sin \theta_1 + x_2 \cos \theta_1)$ khi $x_2 \le 0$. Ta tìm một hàm $u$ liên tục và thuộc lớp $C^1$ trên mỗi nửa mặt phẳng đóng.

Hai phía có cùng giá trị trên đường thẳng, nên chúng có cùng đạo hàm $u_{x_1}$ ở đó. Nếu gradient ở phía trên là $\frac{1}{c_2}(\sin \theta_2, \cos \theta_2)$ thì
$$ \frac{\sin \theta_1}{c_1} = \frac{\sin \theta_2}{c_2} . $$ {#eq:phj-snell}
Đây là định luật khúc xạ Snell. Nghiệm ở phía trên đường thẳng là $u = \frac{1}{c_2}(x_1 \sin \theta_2 + x_2 \cos \theta_2)$. Mặt sóng có một điểm gãy tại đường thẳng, như @fig:phj-snell cho thấy.

::: figure fig:phj-snell {fig=n9-phj-snell width=0.75}
Một mặt sóng phẳng đi qua đường thẳng ngăn cách hai môi trường với các tốc độ $c_1 = 1$ ở dưới và $c_2 = \frac23$ ở trên. Ở đây $\sin \theta_1 = \frac35$ và $\sin \theta_2 = \frac25$, nên $\theta_1 = 36.9^\circ$ và $\theta_2 = 23.6^\circ$. Các đường mảnh là các mặt sóng cách nhau những bước thời gian $0.36$, và các mũi tên là các đường đặc trưng.
:::

::: check chk:phj-eikonal
1. Đường cong là đường tròn đơn vị, được đi theo chiều ngược kim đồng hồ. Các tiêu điểm của các pháp tuyến của nó nằm ở đâu?
2. Một mặt sóng đi từ tốc độ $1$ sang tốc độ $2$. Với những góc $\theta_1$ nào thì có một mặt sóng ở phía thứ hai?
:::
