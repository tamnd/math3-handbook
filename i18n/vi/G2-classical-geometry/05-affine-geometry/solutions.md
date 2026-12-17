---
title: Lời giải
source: content/G2-classical-geometry/05-affine-geometry/solutions.md
source_hash: "e1287c92"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:afg-spaces
1. $2P - Q$ là một điểm (tổng trọng số $1$), $P + Q - 2R = (P - R) + (Q - R)$ là một vectơ (tổng $0$), và $P + Q$ không phải cả hai (tổng $2$).
2. $(1 - 2 - 3, 2, 3) = (-4, 2, 3)$.
3. Trung điểm của $AB$.
:::

::: answer chk:afg-subspaces
1. Phương là mặt phẳng $x + y + z = 0$, và số chiều là $2$.
2. Không. Cả bốn điểm nằm trong mặt phẳng $x + y + z = 1$.
3. Không. Chúng không gặp nhau, vì $z = 0$ trên $\ell$ và $z = 1$ trên $m$, và các phương của chúng khác nhau. Hai đường thẳng chéo nhau, và $\ell \vee m = \mathbb{R}^3$ có số chiều $3$.
:::

::: answer chk:afg-maps
1. $f(x, y) = (x + 2y, \ y)$, một song ánh.
2. $(M, t)(N, s) = (2I, (1, 2))$ và $(N, s)(M, t) = (2I, (1, 1))$. Chúng không giao hoán.
3. $C - B = (C - A) - (B - A) = 2 (B - A)$, nên tỉ số là $2$.
:::

::: answer chk:afg-fundamental
1. Không. Đường thẳng $y = x$ được biến thành đường cong $x = y^3$.
2. Các ảnh $f(S_0) \subset \dots \subset f(S_k)$ là các không gian con afin, mỗi cái là một tập con thực sự của cái tiếp theo, nên số chiều tăng ở mỗi bước, bắt đầu từ $0$.
3. $(x, y) \mapsto (x^3, y^3)$ biến đường thẳng $y = mx$ thành $y = m^3 x$.
:::

::: answer chk:afg-ceva-menelaus
1. $\overline{AR}/\overline{RB} = 1/2$, nên $R = \tfrac23 A + \tfrac13 B$.
2. $\overline{AR}/\overline{RB} = -1/2$, nên $R = 2A - B$.
3. Không: các trọng số của $(1 : 1 : -2)$ có tổng $0$. $(1 : 1 : -1)$ là điểm $A + B - C$.
:::

::: answer chk:afg-convexity
1. Có, nó nằm phía trên đồ thị của $1/x$. Không, nó chứa $(1, 1)$ và $(-1, -1)$ nhưng không chứa $(0, 0)$.
2. $\{ (0, 0), (2, 2) \}$ và $\{ (2, 0), (0, 2) \}$, gặp nhau tại $(1, 1)$.
3. Có, theo @thm:afg-helly. Trong không gian thì không: hãy lấy các mặt của một tứ diện.
:::

::: answer chk:afg-compute
1. $2 \cdot 3 - 1 \cdot 1 = 5 > 0$, nên chúng quay ngược chiều kim đồng hồ.
2. $(2/5, 2/5, 1/5)$.
3. $(0, 0)$, $(2, 0)$, $(1, 1)$. Phép kiểm tra với $\le 0$ bỏ $(1, 0)$, điểm nằm trên một cạnh.
:::

## Bài tập

::: solution exr:afg-centroid-incentre
Trọng tâm là $(4/3, 1)$. Với $a = 5$, $b = 3$, $c = 4$, tâm đường tròn nội tiếp là $(3B + 4C)/12 = (1, 1)$, cách ba đường thẳng chứa cạnh một khoảng $1$.
:::

::: solution exr:afg-triangle-map
$f(x, y) = (-2x + 2, \ 2x + 2y - 2)$, và $f(0, 0) = (2, -2)$.
:::

::: solution exr:afg-span-three
Các hiệu với $P = (1, 0, 0)$ là $(-1, 1, 1)$ và $(1, 1, 0)$, chúng độc lập. Bao afin là mặt phẳng $x - y + 2z = 1$.
:::

::: solution exr:afg-medians
Trong tam giác đều, điểm $G = (1, \sqrt3 / 3)$ nằm trên ba đường trung tuyến do tính đối xứng, và đường trung tuyến từ $A$ kết thúc tại $M = (3/2, \sqrt3/2)$ với $M - G = \tfrac12 (G - A)$. Song ánh afin lên một tam giác khác biến các đường trung tuyến thành các đường trung tuyến và giữ nguyên tỉ số $2$ theo @prop:afg-ratio-kept.
:::

::: solution exr:afg-varignon-area
Hai lần diện tích của $ABCD$ là
$$ (B - A) \times (C - A) + (C - A) \times (D - A) = (C - A) \times (D - A) - (C - A) \times (B - A) = (C - A) \times (D - B) . $$
Theo @prop:afg-varignon, $L - K = \tfrac12 (C - A)$ và $N - K = \tfrac12 (D - B)$, nên hình bình hành có diện tích $\tfrac14 |(C - A) \times (D - B)|$, bằng một nửa diện tích của $ABCD$.
:::

::: solution exr:afg-area-ratio
Các vectơ cạnh $u$, $v$ của một tam giác được biến thành $Mu$, $Mv$, và $Mu \times Mv = \det M \, (u \times v)$. Vậy diện tích được nhân với $|\det M|$. Với các đường trung tuyến, hãy biến tam giác thành một tam giác đều, ở đó sáu tam giác nhỏ bằng nhau.
:::

::: solution exr:afg-agl-line
Có $p(p - 1)$ ánh xạ $x \mapsto ax + b$ với $a \ne 0$. Theo @prop:afg-semidirect, $|\mathrm{AGL}_2(\mathbb{F}_q)| = q^2 (q^2 - 1)(q^2 - q)$, bằng $24$ khi $q = 2$.
:::

::: solution exr:afg-helly-nonconvex
Lấy ba hình tròn rời nhau và ba hợp của từng hai hình tròn trong số đó. Với bốn tập liên thông, cho $p_1, p_2, p_3, p_4$ là các đỉnh của một hình vuông theo thứ tự, và cho $S_i$ là đường đi dọc theo hai cạnh của hình vuông không kết thúc tại $p_i$. Khi đó $S_1 \cap S_3 = \{ p_2, p_4 \}$ và $S_2 \cap S_4 = \{ p_1, p_3 \}$. Chứng minh cần $C_k$ lồi để kết luận $\operatorname{conv} \{ X_i : i \in I \} \subseteq C_k$.
:::

::: hint exr:afg-fundamental-rationals
Các Bước 1 đến 3 chỉ dùng các phép toán trường và $2 \ne 0$, nên chúng đúng trên $\mathbb{Q}$. Bước 3 cho một tự đẳng cấu $\varphi$ của $\mathbb{Q}$. Khi đó $\varphi(1) = 1$ và $q \varphi(p/q) = \varphi(p) = p$, nên $\varphi$ là ánh xạ đồng nhất.
:::

::: hint exr:afg-caratheodory
$k \ge n + 2$ điểm có một quan hệ phụ thuộc với một số $c_i > 0$. Cho $t$ là giá trị nhỏ nhất của $\lambda_i / c_i$ với $c_i > 0$. Các trọng số $\lambda_i - t c_i$ cho $X$, và một trong số chúng bằng $0$.
:::

::: hint exr:afg-helly-infinite
(1) Với các khoảng $[a_i, b_i]$ gặp nhau từng đôi một, mỗi $a_i \le$ mỗi $b_j$, nên $\max_i a_i$ nằm trong tất cả các khoảng. (2) Cố định $K$ trong họ. Các tập $K \cap C$ đóng trong tập compact $K$, và theo @thm:afg-helly mỗi số hữu hạn tập trong số chúng gặp nhau. (3) Không có số nào lớn hơn hoặc bằng $k$ với mọi $k$.
:::

::: hint exr:afg-f2-bijections
(1) Có $4! = 24$ song ánh và $24$ song ánh afin. (2) Ánh xạ giữ cố định cơ sở afin $(0, 1, 0)$, $(0, 0, 1)$, $(1, 1, 0)$, $(0, 1, 1)$ và không phải là ánh xạ đồng nhất. (3) Trên $\mathbb{F}_2$, mỗi tập chứa đường thẳng qua mỗi hai điểm của nó, và Bước 1 chia cho $2$. Bốn điểm của một mặt phẳng có tổng $0$. Ảnh của mặt phẳng $x = 0$ có tổng $(1, 0, 0)$.
:::

::: hint exr:afg-helly-discs
Nếu các hình tròn gặp nhau, điểm chung nằm bên trái nhất là điểm bên trái nhất của một hình tròn hoặc là một giao điểm của hai đường tròn. Kiểm tra các điểm này với mọi hình tròn, với một dung sai nhỏ.
:::

::: hint exr:afg-mobius-areas
(1) Viết $X_i = A + y_i (B - A) + z_i (C - A)$ và khai triển $(X_2 - X_1) \times (X_3 - X_1)$. (2) Các đường Ceva gặp nhau từng đôi một tại $(4 : 1 : 2)$, $(2 : 4 : 1)$ và $(1 : 2 : 4)$, và định thức là $49 = 7^3 / 7$.
:::

::: hint exr:afg-helly-sharp
Cho $v_0, \dots, v_n$ là một cơ sở afin của $\mathbb{R}^n$ và cho $F_i$ là bao lồi của mọi $v_j$ với $j \ne i$, tức là mặt đối diện với $v_i$. Mỗi $n$ mặt gặp nhau tại một đỉnh. Một điểm nằm trong mọi mặt có mọi tọa độ trọng tâm bằng $0$.
:::

::: hint exr:afg-radon-sharp
Một phân hoạch Radon cho một quan hệ phụ thuộc $\sum_i c_i X_i = 0$ với $\sum_i c_i = 0$. Với bốn điểm, không có ba điểm nào nằm trên một đường thẳng, các quan hệ phụ thuộc tạo thành một đường thẳng và không $c_i$ nào bằng $0$, nên các dấu xác định phân hoạch. Ba dấu cùng loại và một dấu loại kia cho (a), và hai dấu mỗi loại cho (b).
:::
