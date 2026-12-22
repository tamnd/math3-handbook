---
title: Mặt cầu Riemann
source: content/N5-complex-analysis/01-holomorphic/04-hol-riemann-sphere.md
source_hash: "43a8b6d9"
translator: agent
reviewed_by: ""
---

Hàm $1/z$ không xác định tại $0$, và $|1/z|$ tăng không bị chặn khi $z \to 0$. Sẽ có ích nếu ta gán cho hành vi này một giá trị. Ta thêm một điểm $\infty$ vào mặt phẳng và biến kết quả thành một không gian mêtric compact, một mặt cầu.

## Mặt phẳng mở rộng

::: definition def:hol-extended-plane (Mặt phẳng mở rộng)
**Mặt phẳng phức mở rộng** là tập $\hat{\mathbb{C}} = \mathbb{C} \cup \{ \infty \}$, trong đó $\infty$ là một điểm mới.
:::

::: lean def:hol-extended-plane
:::

Ta dùng các quy tắc $z + \infty = \infty$ với $z \in \mathbb{C}$, $z \cdot \infty = \infty$ và $z / 0 = \infty$ với $z \neq 0$, và $z / \infty = 0$ với $z \in \mathbb{C}$. Các biểu thức $\infty + \infty$, $0 \cdot \infty$, $0/0$ và $\infty/\infty$ vẫn không xác định. Chỉ có một điểm $\infty$, không có một điểm $+\infty$ và một điểm $-\infty$: trong mặt phẳng, mọi hướng đều dẫn tới cùng một điểm ở vô cùng.

## Phép chiếu nổi

Cho $S = \{ X \in \mathbb{R}^3 : X_1^2 + X_2^2 + X_3^2 = 1 \}$ là mặt cầu đơn vị, và cho $N = (0, 0, 1)$ là cực bắc của nó. Ta đặt $\mathbb{C}$ vào $\mathbb{R}^3$ như mặt phẳng $X_3 = 0$, với $z = x + iy$ tại điểm $(x, y, 0)$. Đường thẳng qua $N$ và $(x, y, 0)$ cắt $S$ tại thêm một điểm nữa. @fig:hol-stereographic cho thấy điều này trong một mặt cắt qua $N$ và trục thực.

::: figure fig:hol-stereographic {fig=n5-hol-stereographic width=0.55}
Một mặt cắt của mặt cầu qua $N$ và trục thực. Đường thẳng từ $N$ qua điểm $2$ cắt mặt cầu tại $(0.8, 0.6)$, ở nửa trên; đường thẳng qua $\tfrac12$ cắt nó tại $(0.8, -0.6)$, ở nửa dưới. Các điểm nằm ngoài đường tròn đơn vị đi tới nửa trên của mặt cầu, các điểm nằm trong đi tới nửa dưới.
:::

::: definition def:hol-stereographic (Phép chiếu nổi)
**Phép chiếu nổi** là ánh xạ $P \colon \hat{\mathbb{C}} \to S$ với $P(\infty) = N$ và
$$ P(z) = \frac{1}{|z|^2 + 1} \big( 2x, \; 2y, \; |z|^2 - 1 \big) \qquad \text{với } z = x + iy \in \mathbb{C} . $$ {#eq:hol-stereographic}
:::

::: lean def:hol-stereographic
:::

Công thức đến từ đường thẳng $N + t((x, y, 0) - N) = (tx, ty, 1 - t)$, đường thẳng này nằm trên $S$ khi $t^2|z|^2 + (1 - t)^2 = 1$, tức là khi $t = 0$ và khi $t = 2/(|z|^2 + 1)$. Ánh xạ $P$ là một song ánh từ $\hat{\mathbb{C}}$ lên $S$. Ánh xạ ngược của nó gửi $N$ tới $\infty$ và gửi một điểm $X \neq N$ của $S$ tới
$$ P^{-1}(X) = \frac{X_1 + i X_2}{1 - X_3} . $$ {#eq:hol-stereographic-inverse}
Đường tròn đơn vị đứng yên, đĩa $\mathbb{D}$ đi tới nửa dưới của $S$, và $0$ đi tới cực nam.

::: definition def:hol-riemann-sphere (Mặt cầu Riemann)
**Mặt cầu Riemann** là mặt phẳng mở rộng $\hat{\mathbb{C}}$ với khoảng cách $\chi(z, w) = |P(z) - P(w)|$, khoảng cách Euclid giữa các ảnh trên $S$. Khoảng cách $\chi$ là **khoảng cách dây cung**.
:::

::: lean def:hol-riemann-sphere
:::

Khoảng cách dây cung là một mêtric, vì $P$ là đơn ánh và khoảng cách Euclid là một mêtric. Một phép tính với @eq:hol-stereographic cho
$$ \chi(z, w) = \frac{2 |z - w|}{\sqrt{1 + |z|^2} \sqrt{1 + |w|^2}}, \qquad \chi(z, \infty) = \frac{2}{\sqrt{1 + |z|^2}} . $$ {#eq:hol-chordal}
Vậy $\chi(z, w) \le 2|z - w|$, và trên mỗi tập bị chặn của $\mathbb{C}$, khoảng cách dây cung và khoảng cách $|z - w|$ có cùng các dãy hội tụ. Một dãy $z_n$ của $\mathbb{C}$ dần tới $\infty$ theo khoảng cách dây cung khi và chỉ khi $|z_n| \to \infty$.

::: proposition prop:hol-sphere-compact (Mặt cầu Riemann là compact)
Không gian mêtric $(\hat{\mathbb{C}}, \chi)$ là compact.
:::

::: proof
Theo định nghĩa, $P$ là một [[isometry|phép đẳng cự]] từ $(\hat{\mathbb{C}}, \chi)$ lên $S$ với khoảng cách Euclid. Mặt cầu $S$ đóng và bị chặn trong $\mathbb{R}^3$, nên theo định lý Heine-Borel (@thm:cpt-heine-borel) nó compact. Tính compact được bảo toàn qua các phép đẳng cự.
:::

::: lean prop:hol-sphere-compact
:::

Vậy mỗi dãy số phức có một dãy con hội tụ trong $\hat{\mathbb{C}}$, tới một số phức hoặc tới $\infty$. Một giới hạn $f(z) \to L$ khi $z \to \infty$ nghĩa là $f(1/w) \to L$ khi $w \to 0$, và $f(z) \to \infty$ nghĩa là $|f(z)| \to \infty$.

## Đường tròn biến thành đường tròn

Một đường tròn trên $S$ là tập giao của $S$ với một mặt phẳng cách tâm $0$ một khoảng nhỏ hơn $1$. Ta coi các đường thẳng trong $\mathbb{C}$ là các đường tròn đi qua $\infty$, nên một đường thẳng $L$ đại diện cho $L \cup \{\infty\}$. @fig:hol-sphere-circles cho thấy một đường thẳng và một đường tròn của mặt phẳng cùng ảnh của chúng trên $S$.

::: figure fig:hol-sphere-circles {fig=n5-hol-sphere-circles width=0.6}
Mặt cầu $S$ phía trên mặt phẳng $X_3 = 0$. Đường thẳng $x = \tfrac12$ biến thành một đường tròn trên $S$ đi qua $N$; nó nằm trên mặt phẳng $X_1 + X_3/2 = \tfrac12$. Đường tròn $|z - \tfrac32| = \tfrac12$ biến thành một đường tròn không đi qua $N$. Các phần nằm phía sau mặt cầu được vẽ nét đứt.
:::

::: theorem thm:hol-stereographic-circles (Đường tròn và đường thẳng biến thành đường tròn)
Phép chiếu nổi biến mỗi đường tròn của $\mathbb{C}$ thành một đường tròn trên $S$ không đi qua $N$, và biến mỗi đường thẳng của $\mathbb{C}$, cùng với $\infty$, thành một đường tròn trên $S$ đi qua $N$. Mỗi đường tròn trên $S$ đều có được theo một trong hai cách này.
:::

::: proof
Cho $\Pi$ là mặt phẳng $a_1 X_1 + a_2 X_2 + a_3 X_3 = a_0$ với $(a_1, a_2, a_3) \neq 0$. Với $z = x + iy \in \mathbb{C}$, thay @eq:hol-stereographic vào phương trình của $\Pi$ và nhân với $|z|^2 + 1$. Khi đó $P(z) \in \Pi$ khi và chỉ khi
$$ (a_3 - a_0)(x^2 + y^2) + 2a_1 x + 2a_2 y - (a_3 + a_0) = 0 . $$ {#eq:hol-circle-equation}
Nếu $a_3 \neq a_0$, tức là $N \notin \Pi$, đây là phương trình của một đường tròn, một điểm hoặc tập rỗng. Nếu $a_3 = a_0$, tức là $N \in \Pi$, đây là phương trình của một đường thẳng, vì khi đó $(a_1, a_2) \neq 0$ (nếu không thì $\Pi$ sẽ là $X_3 = 1$, mặt phẳng này chỉ cắt $S$ tại $N$). Vậy ảnh qua $P^{-1}$ của đường tròn $\Pi \cap S$ là một đường tròn hoặc một đường thẳng của $\mathbb{C}$; nó không phải một điểm hay tập rỗng, vì $P^{-1}$ là một song ánh và $\Pi \cap S$ là vô hạn.

Ngược lại, một đường tròn $|z - c|^2 = \rho^2$ với $c = c_1 + ic_2$ và $\rho > 0$ có phương trình $x^2 + y^2 - 2c_1 x - 2c_2 y + |c|^2 - \rho^2 = 0$. Đó là @eq:hol-circle-equation với $a_1 = -c_1$, $a_2 = -c_2$, và $a_3, a_0$ thỏa $a_3 - a_0 = 1$ và $a_3 + a_0 = \rho^2 - |c|^2$. Một đường thẳng $2a_1 x + 2a_2 y = 2a_0$ là @eq:hol-circle-equation với $a_3 = a_0$. Trong cả hai trường hợp, $P$ biến đường cong vào $\Pi \cap S$, và theo phần thứ nhất, $P^{-1}(\Pi \cap S)$ là một đường tròn hoặc đường thẳng có cùng phương trình, nên ảnh là toàn bộ $\Pi \cap S$.
:::

::: lean thm:hol-stereographic-circles
:::

Chương 9 dùng @thm:hol-stereographic-circles để xem đường tròn và đường thẳng như một họ duy nhất. Trên mặt cầu, phép nghịch đảo $z \mapsto 1/z$ là phép quay một góc $\pi$ quanh trục thực (@exr:hol-inversion-sphere).

::: check chk:hol-riemann-sphere
1. Tính $P(i)$, $P(1 + i)$ và $P^{-1}(0, -\tfrac35, \tfrac45)$.
2. Tính $\chi(0, \infty)$, $\chi(1, -1)$ và $\chi(1, i)$.
3. Tập nào của $\mathbb{C}$ đi tới xích đạo của $S$, và tập nào đi tới đường tròn $X_1 = 0$?
:::
