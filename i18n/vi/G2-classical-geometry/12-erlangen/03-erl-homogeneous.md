---
title: Không gian thuần nhất
source: content/G2-classical-geometry/12-erlangen/03-erl-homogeneous.md
source_hash: "73a31383"
translator: agent
reviewed_by: ""
---

Trong một hình học Klein, nhóm là đối tượng chính, và tập các điểm có thể được dựng lại từ nó. Một điểm được nhận biết qua nhóm con giữ cố định nó.

::: definition def:erl-homogeneous-space (Không gian thuần nhất)
Một **không gian thuần nhất** của một nhóm $G$ là một tập $X$ cùng với một tác động bắc cầu của $G$. Với một nhóm con $H$ của $G$, nhóm tác động lên tập $G / H$ các lớp kề trái của $H$ theo $g \cdot (g' H) = (g g') H$.
:::

Vậy một hình học Klein là một không gian thuần nhất cùng với một cái tên cho các hình của nó. Định lý tiếp theo nói rằng mỗi không gian thuần nhất là một tập các lớp kề.

::: theorem thm:erl-homogeneous (Một không gian thuần nhất là một tập các lớp kề)
Cho $G$ tác động bắc cầu lên $X$, cho $x$ thuộc $X$, và cho $H = G_x$ là nhóm con ổn định của nó (@def:act-stabilizer).

1. Ánh xạ $\varphi : G / H \to X$, $\varphi(g H) = g \cdot x$, là một song ánh, và $\varphi(g' \cdot g H) = g' \cdot \varphi(g H)$ với mọi $g$ và $g'$.
2. Với mỗi $g$ thuộc $G$, nhóm con ổn định của $g \cdot x$ là $g H g^{-1}$.
3. Với mỗi nhóm con $K$ của $G$, tác động của $G$ lên $G / K$ là bắc cầu, và nhóm con ổn định của lớp kề $K$ là $K$.
:::

::: proof
1. Theo @thm:act-orbit-stabilizer, $\varphi$ xác định tốt và là một song ánh lên quỹ đạo của $x$, mà quỹ đạo này là $X$ vì tác động là bắc cầu. Hơn nữa $\varphi(g' g H) = (g' g) \cdot x = g' \cdot (g \cdot x)$.
2. Một phần tử $k$ giữ cố định $g \cdot x$ khi và chỉ khi $g^{-1} k g$ giữ cố định $x$, tức là khi $k$ thuộc $g H g^{-1}$.
3. Lớp kề $g K$ là $g \cdot K$, nên quỹ đạo của $K$ là toàn bộ $G / K$. Hơn nữa $g K = K$ khi và chỉ khi $g$ thuộc $K$.
:::

Theo phần 2, các nhóm con ổn định của mọi điểm liên hợp với nhau, nên một nhóm con $H$ mô tả tất cả chúng. Phần 3 nói rằng mỗi cặp gồm một nhóm và một nhóm con cho một không gian thuần nhất. Với ba mặt phẳng metric của tập này, ta lấy điểm gốc $o$: gốc tọa độ của $\mathbb{R}^2$, và điểm $e_3 = (0, 0, 1)$ của $S^2$ và của $\mathbf{H}^2$.

::: example ex:erl-three-quotients (Ba mặt phẳng dưới dạng thương)
1. Theo @prop:ipl-semidirect, nhóm con ổn định của $0$ trong $\mathrm{E}(2)$ là $\mathrm{O}(2)$, nên $\mathrm{E}^2 = \mathrm{E}(2) / \mathrm{O}(2)$.
2. Một ma trận $A$ của $\mathrm{O}(3)$ với $A e_3 = e_3$ giữ mặt phẳng $e_3^{\perp}$, nên nó là $\operatorname{diag}(Q, 1)$ với $Q$ thuộc $\mathrm{O}(2)$. Cùng với @thm:sph-isometries, $S^2 = \mathrm{O}(3) / \mathrm{O}(2)$.
3. Theo @lem:hyb-transitive, $\mathbf{H}^2 = \mathrm{O}^+(2,1) / \mathrm{O}(2)$, với cùng các ma trận khối $\operatorname{diag}(Q, 1)$.
:::

Ba nhóm con ổn định là cùng một nhóm $\mathrm{O}(2)$, tác động theo cùng một cách lên các hướng tại điểm gốc. Ở gần điểm gốc của mình, một người quan sát không thể phân biệt ba mặt phẳng qua các chuyển động giữ cố định điểm đó. Sự khác nhau nằm ở các chuyển động di chuyển nó: các phép tịnh tiến của mặt phẳng giao hoán với nhau, nhưng các phép quay của mặt cầu quanh hai trục thì không. @fig:erl-homogeneous vẽ nhóm con ổn định khi nó tác động.

::: figure fig:erl-homogeneous {fig=g2-erl-homogeneous width=1.0}
Nhóm con ổn định $\mathrm{O}(2)$ của điểm gốc $o$ trong $\mathrm{E}^2$, trên $S^2$ và trong $\mathbf{H}^2$ (vẽ trong mô hình Klein). Nó di chuyển một điểm $y$ dọc theo đường tròn gồm các điểm cách $o$ một khoảng $d(o, y) = 0.8$, và nó không giữ cố định điểm nào khác ngoài $o$.
:::

## Bất biến của cặp điểm và của bốn điểm

Một hình học metric có khoảng cách của nó là một bất biến của các cặp điểm. Kết quả tiếp theo nói rằng khoảng cách là tất cả những gì hai điểm biết về nhau. Trong mặt phẳng xạ ảnh, các cặp điểm không có bất biến nào cả, và bất biến đầu tiên xuất hiện với bốn điểm trên một đường thẳng.

::: proposition prop:erl-invariants-pairs (Bất biến của cặp điểm và của bốn điểm)
1. Trong mỗi hình học $\mathrm{E}^2$, $S^2$ và $\mathbf{H}^2$, hai cặp điểm $(x, y)$ và $(x', y')$ bằng nhau khi và chỉ khi $d(x, y) = d(x', y')$.
2. Trong $\mathbb{RP}^2$ với $\mathrm{PGL}_3(\mathbb{R})$, hai cặp bất kỳ gồm các điểm phân biệt đều bằng nhau. Hai danh sách $(A, B, C, D)$ và $(A', B', C', D')$, mỗi danh sách gồm bốn điểm phân biệt nằm trên một đường thẳng, bằng nhau khi và chỉ khi $(A, B; C, D) = (A', B'; C', D')$.
:::

::: proof
1. Các phép đẳng cự giữ khoảng cách, nên các cặp bằng nhau có cùng khoảng cách. Ngược lại, cho $d(x, y) = d(x', y') = r$. Nhờ tính bắc cầu, đưa $x$ và $x'$ về điểm gốc $o$, và vẫn gọi ảnh của $y$ và $y'$ là $y$ và $y'$. Các điểm cách $o$ một khoảng $r$ tạo thành đường tròn $|u| = r$ trong $\mathrm{E}^2$, đường tròn $x_3 = \cos r$ trên $S^2$, và đường tròn $x_3 = \cosh r$ trên $\mathbf{H}^2$. Trong mỗi trường hợp, nhóm con ổn định $\operatorname{diag}(Q, 1)$ quay hai tọa độ đầu, nên nó tác động bắc cầu lên đường tròn này và biến $y$ thành $y'$.
2. Một cặp điểm phân biệt $P$, $Q$ mở rộng được thành một mục tiêu xạ ảnh $P, Q, R, S$ (@def:pmap-frame), và $P', Q'$ cũng vậy. Theo @thm:pmap-frame, có một ánh xạ xạ ảnh gửi mục tiêu thứ nhất tới mục tiêu thứ hai. Với bốn điểm trên một đường thẳng, một ánh xạ xạ ảnh giữ tỉ số kép (@thm:pmap-cross-ratio-invariant). Ngược lại, cho các tỉ số kép bằng nhau. Chọn các vectơ với $A = [a]$, $B = [b]$, $C = [a + b]$, điều này làm được vì $C$ nằm trên $AB$ và khác $A$ và $B$, và chọn $a'$, $b'$ theo cùng cách cho danh sách thứ hai. Chọn $e$ nằm ngoài bao tuyến tính của $a$ và $b$, và $e'$ nằm ngoài bao tuyến tính của $a'$ và $b'$. Ánh xạ tuyến tính với $a \mapsto a'$, $b \mapsto b'$, $e \mapsto e'$ cho một ánh xạ xạ ảnh $f$ với $f(A) = A'$, $f(B) = B'$ và $f(C) = C'$. Khi đó $(A', B'; C', f(D)) = (A, B; C, D) = (A', B'; C', D')$. Theo @lem:pmap-cross-ratio-coordinates, tỉ số kép $(c - a)(d - b) / ((c - b)(d - a))$ là một phân thức dạng $(\alpha d + \beta) / (\gamma d + \delta)$ theo $d$, và phân thức này nhận mỗi giá trị nhiều nhất một lần. Vậy $f(D) = D'$.
:::

Như vậy tỉ số kép đóng trong hình học xạ ảnh vai trò mà khoảng cách đóng trong hình học metric. Mục tiếp theo biến nhận xét này thành một cách dựng: một khoảng cách làm từ một tỉ số kép.

::: check chk:erl-homogeneous
1. Nhóm con ổn định của điểm $(1, 2)$ trong $\mathrm{E}(2)$ là gì? Hãy viết nó dưới dạng $g\,\mathrm{O}(2)\,g^{-1}$.
2. Trong $\mathrm{E}^2$, hai tam giác có các độ dài cạnh bằng nhau thì có bằng nhau không? Một cặp điểm có khoảng cách $5$ có bằng một cặp có khoảng cách $3$ không?
3. Vì sao phần 2 của @prop:erl-invariants-pairs cần $C \ne A$ và $C \ne B$?
:::
