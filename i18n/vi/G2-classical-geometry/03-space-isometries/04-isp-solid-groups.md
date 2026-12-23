---
title: Các nhóm của các khối
source: content/G2-classical-geometry/03-space-isometries/04-isp-solid-groups.md
source_hash: "b1179f43"
translator: agent
reviewed_by: ""
---

Một khối lập phương có thể được đặt lại vào hộp của nó theo $24$ cách. Trong mục này ta tìm các phép quay biến mỗi khối Platon thành chính nó, đếm chúng, và nhận diện các nhóm. Chúng là nhóm thay phiên $A_4$, nhóm đối xứng $S_4$ và nhóm thay phiên $A_5$ của A3.

Cho $P$ là một đa diện lồi. Nhóm đối xứng $\operatorname{Sym}(P)$ của nó là nhóm các phép đẳng cự $g$ với $g(P) = P$, như trong @def:grp-symmetry, và nhóm quay $\operatorname{Rot}(P)$ của nó là nhóm con gồm các phép đẳng cự thuận. Một phép đối xứng biến đỉnh thành đỉnh, vì các đỉnh là những điểm của $P$ không nằm giữa hai điểm khác của $P$. Vậy nó giữ cố định trọng tâm của các đỉnh. Với các mô hình của @thm:isp-five-solids trọng tâm này là $0$, nên mỗi phép đối xứng là một ma trận thuộc $O(3)$ và mỗi phép quay là một ma trận thuộc $SO(3)$.

::: lemma lem:isp-conjugate (Các phép quay liên hợp) {lean="none: thư viện này chưa phát biểu kết quả này"}
Nếu $g$ thuộc $SO(3)$ thì $g R_{\mathbf{u}, \theta} g^{-1} = R_{g\mathbf{u}, \theta}$.
:::

::: proof
Ánh xạ $g$ biến cơ sở $\mathbf{v}, \mathbf{w}, \mathbf{u}$ thành cơ sở trực chuẩn $g\mathbf{v}, g\mathbf{w}, g\mathbf{u}$, và $g\mathbf{v} \times g\mathbf{w} = g\mathbf{u}$ vì $\det g = 1$. Ma trận của $g R_{\mathbf{u}, \theta} g^{-1}$ trong cơ sở mới là ma trận của $R_{\mathbf{u}, \theta}$ trong cơ sở cũ.
:::

Vậy các phép quay liên hợp có cùng góc, và các liên hợp của một phép quay là các phép quay cùng góc quanh các ảnh của trục của nó.

## Đếm bằng các cạnh có hướng

Một cạnh có hướng của $P$ là một cạnh cùng với một lựa chọn đầu mút thứ nhất. Một đa diện có $E$ cạnh có $2E$ cạnh có hướng, và một phép quay của $P$ biến cạnh có hướng thành cạnh có hướng.

::: proposition prop:isp-order (Cấp của một nhóm quay) {lean="none: phát biểu dùng các cạnh của một đa diện lồi, mà thư viện này chưa định nghĩa"}
Cho $P$ là một đa diện lồi có $E$ cạnh và chứa $0$ ở bên trong. Nếu một nhóm $G$ các phép quay của $P$ đưa mỗi cạnh có hướng đến mọi cạnh có hướng khác, thì $G = \operatorname{Rot}(P)$ và $|G| = 2E$.
:::

::: proof
Cho $g$ thuộc $\operatorname{Rot}(P)$ giữ cố định cạnh có hướng từ $v$ đến $w$. Khi đó $g$ giữ cố định $v$ và $w$. Đường thẳng qua $v$ và $w$ không đi qua điểm trong $0$, nên $v$ và $w$ độc lập tuyến tính. Một phép quay $g \ne I$ chỉ giữ cố định các vectơ trên trục của nó, theo @thm:isp-euler, nên $g = I$. Do đó nhóm con ổn định của một cạnh có hướng trong $\operatorname{Rot}(P)$ là tầm thường, và theo @thm:act-orbit-stabilizer mỗi quỹ đạo có $|\operatorname{Rot}(P)|$ phần tử. Quỹ đạo dưới $G$ chứa cả $2E$ cạnh có hướng, nên $2E \le |G| \le |\operatorname{Rot}(P)| = 2E$.
:::

Một nhóm $G$ các phép quay của $P$ đưa mỗi cạnh có hướng đến mọi cạnh có hướng khác khi nó có hai tính chất. Thứ nhất, nó đưa mỗi đỉnh đến mọi đỉnh khác. Thứ hai, với một đỉnh $v$ có $q$ cạnh, nó chứa một phép quay quanh trục đi qua $v$ hoán vị vòng quanh $q$ cạnh tại $v$. Để đưa cạnh có hướng $(v, w)$ đến $(v', w')$, đưa $v$ đến $v'$, rồi quay quanh $v'$ cho đến khi ảnh của $w$ là $w'$.

::: proposition prop:isp-dual-group (Một khối và đối ngẫu của nó) {lean="none: phát biểu dùng đa diện đều, mà thư viện này chưa định nghĩa"}
Cho $P$ là một đa diện đều có tâm $0$ và đối ngẫu $P^*$. Một phép quay của $P$ là một phép quay của $P^*$. Nếu một nhóm $G$ các phép quay của $P$ đưa mỗi cạnh có hướng của $P$ đến mọi cạnh có hướng khác, thì $G$ cũng làm như vậy với $P^*$, và $\operatorname{Rot}(P) = \operatorname{Rot}(P^*)$.
:::

::: proof
Một phép quay $g$ của $P$ biến mặt thành mặt và giữ nguyên độ dài, nên nó biến tâm của một mặt thành tâm của mặt ảnh. Nó hoán vị các đỉnh của $P^*$, và do đó $g(P^*) = P^*$. Một cạnh của $P^*$ nối tâm của hai mặt của $P$ tại một cạnh $e$ của $P$. Nhìn $P$ từ bên ngoài dọc theo một cạnh có hướng $(v, w)$ của $P$, và gọi $f$ là mặt ở bên trái. Ánh xạ $(v, w) \mapsto$ (cạnh của $P^*$ cắt ngang $e$, có hướng đi từ tâm của $f$) là một song ánh từ các cạnh có hướng của $P$ đến các cạnh có hướng của $P^*$. Một phép quay giữ nguyên trái và phải, nên song ánh này giao hoán với $G$, và $G$ đưa mỗi cạnh có hướng của $P^*$ đến mọi cạnh có hướng khác. Bây giờ @prop:isp-order cho $\operatorname{Rot}(P) = G = \operatorname{Rot}(P^*)$.
:::

## Nhóm tứ diện

::: theorem thm:isp-tetrahedral (Các phép quay của khối tứ diện đều) {lean="none: phát biểu dùng nhóm quay của một đa diện, mà thư viện này chưa định nghĩa"}
Nhóm quay của khối tứ diện đều có $12$ phần tử, và nó đẳng cấu với $A_4$. Nó là **nhóm tứ diện** $\mathcal{T}$.
:::

::: proof
Đặt $v_1 = (1, 1, 1)$, $v_2 = (1, -1, -1)$, $v_3 = (-1, 1, -1)$, $v_4 = (-1, -1, 1)$. Ma trận vòng $C$ của @ex:isp-cyclic giữ cố định $v_1$ và biến $v_2 \mapsto v_3 \mapsto v_4 \mapsto v_2$, nên nó hoán vị vòng quanh ba cạnh tại $v_1$. Các phép quay nửa vòng $\operatorname{diag}(1, -1, -1)$, $\operatorname{diag}(-1, 1, -1)$ và $\operatorname{diag}(-1, -1, 1)$ biến $v_1$ thành $v_2$, $v_3$ và $v_4$, và chúng biến tập bốn đỉnh thành chính nó. Theo nhận xét sau @prop:isp-order, nhóm $\mathcal{T}$ sinh bởi các phép quay này đưa mỗi cạnh có hướng đến mọi cạnh có hướng khác, nên $|\mathcal{T}| = 2 \cdot 6 = 12$ và $\mathcal{T}$ là toàn bộ nhóm quay.

Nhóm $\mathcal{T}$ tác động lên bốn đỉnh. Một phép quay giữ cố định cả bốn đỉnh thì giữ cố định ba vectơ độc lập tuyến tính, nên nó là $I$. Vậy tác động này cho một đồng cấu đơn ánh $\mathcal{T} \to S_4$, và ảnh của nó là một nhóm con cấp $12$. Theo @lem:cls-s4-twelve ảnh đó là $A_4$.
:::

@fig:isp-tetrahedron-axes cho thấy các trục. $12$ phép quay là ánh xạ đồng nhất, các phép quay một góc $\pm 2\pi/3$ quanh bốn đường thẳng đi qua một đỉnh và tâm của mặt đối diện, và ba phép quay nửa vòng. Trục của các phép quay nửa vòng là các đường thẳng đi qua trung điểm của các cạnh đối diện. Tổng cộng là $1 + 8 + 3 = 12$. Trong $A_4$ chúng là phần tử đơn vị, tám $3$-chu trình và ba tích của hai chuyển vị rời nhau.

::: figure fig:isp-tetrahedron-axes {fig=g2-isp-tetrahedron-axes width=0.9}
Các trục của nhóm tứ diện. (a) Một trục đi qua một đỉnh và tâm của mặt đối diện, quanh nó các phép quay một góc $\pm 2\pi/3$ biến khối tứ diện đều thành chính nó. (b) Một trục đi qua trung điểm của hai cạnh đối diện, cho một phép quay nửa vòng. Khối tứ diện đều có bốn trục loại thứ nhất và ba trục loại thứ hai.
:::

## Nhóm bát diện

::: theorem thm:isp-octahedral (Các phép quay của khối lập phương) {lean="none: phát biểu dùng nhóm quay của một đa diện, mà thư viện này chưa định nghĩa"}
Nhóm quay của khối lập phương có $24$ phần tử, và nó đẳng cấu với $S_4$. Nó cũng là nhóm quay của khối bát diện đều. Nó là **nhóm bát diện** $\mathcal{O}$.
:::

::: proof
Các phép quay một góc $\pi/2$ quanh ba trục tọa độ biến khối lập phương $(\pm 1, \pm 1, \pm 1)$ thành chính nó và đưa mỗi đỉnh đến mọi đỉnh khác. Ma trận $C$ giữ cố định $(1, 1, 1)$ và hoán vị vòng quanh ba cạnh tại đó. Vậy theo @prop:isp-order nhóm quay có $2 \cdot 12 = 24$ phần tử, và theo @prop:isp-dual-group nó cũng là nhóm quay của khối bát diện đều.

Khối lập phương có bốn đường chéo, là các đường thẳng đi qua $0$ và $v_1$, $v_2$, $v_3$, $v_4$ của chứng minh trước. Một phép quay của khối lập phương hoán vị chúng, và điều này cho một đồng cấu $\mathcal{O} \to S_4$. Cho $g$ thuộc hạt nhân của nó. Khi đó $g v_i = \varepsilon_i v_i$ với các dấu $\varepsilon_i = \pm 1$. Vì $v_1 + v_2 + v_3 + v_4 = 0$ nên $v_4 = -(v_1 + v_2 + v_3)$. Áp dụng $g$:
$$-\varepsilon_4 (v_1 + v_2 + v_3) = \varepsilon_4 v_4 = g v_4 = -(\varepsilon_1 v_1 + \varepsilon_2 v_2 + \varepsilon_3 v_3).$$
Các vectơ $v_1, v_2, v_3$ độc lập tuyến tính, nên cả bốn dấu bằng nhau và $g = \pm I$. Vì $\det(-I) = -1$ nên $g = I$. Đồng cấu này là đơn ánh, và $|\mathcal{O}| = 24 = |S_4|$, nên nó là một đẳng cấu.
:::

$24$ phép quay là ánh xạ đồng nhất và $9$ phép quay một góc $\pi/2$, $\pi$ hoặc $3\pi/2$ quanh ba đường thẳng đi qua tâm của các mặt đối diện. Các phép còn lại là $8$ phép quay một góc $\pm 2\pi/3$ quanh bốn đường chéo, và $6$ phép quay nửa vòng quanh các đường thẳng đi qua trung điểm của các cạnh đối diện. @fig:isp-cube-diagonals cho thấy một phép quay một phần tư vòng di chuyển các đường chéo như thế nào. Trong $S_4$, phép quay một phần tư vòng là một $4$-chu trình.

::: figure fig:isp-cube-diagonals {fig=g2-isp-cube-diagonals width=0.9}
Bốn đường chéo của khối lập phương, đường chéo đi qua $v_i$ được đánh số $i$. (a) Khối lập phương. (b) Sau phép quay một phần tư vòng quanh trục thẳng đứng, các đường chéo được hoán vị theo $4$-chu trình $(1\,2\,4\,3)$.
:::

## Nhóm hai mươi mặt

Khối mười hai mặt đều của @thm:isp-five-solids chứa khối lập phương $(\pm 1, \pm 1, \pm 1)$, vì tám điểm này nằm trong số các đỉnh của nó. Mỗi cạnh của khối lập phương này là một đường chéo của một mặt ngũ giác. @fig:isp-icosahedron-cubes cho thấy năm khối lập phương mà ta tìm được theo cách này.

::: theorem thm:isp-icosahedral (Các phép quay của khối hai mươi mặt đều) {lean="none: phát biểu dùng nhóm quay của một đa diện, mà thư viện này chưa định nghĩa"}
Nhóm quay của khối hai mươi mặt đều có $60$ phần tử, và nó đẳng cấu với $A_5$. Nó cũng là nhóm quay của khối mười hai mặt đều. Nó là **nhóm hai mươi mặt** $\mathcal{I}$.
:::

::: proof
Ma trận $C$ và ba phép quay nửa vòng $\operatorname{diag}(\pm 1, \pm 1, \pm 1)$ có hai dấu trừ biến khối hai mươi mặt đều và khối mười hai mặt đều thành chính chúng. Chúng đưa đỉnh $a = (0, 1, \varphi)$ của khối hai mươi mặt đều đến mỗi đỉnh trong mười hai đỉnh. Phép quay một góc $2\pi/5$ quanh $a$ là
$$R = \frac{1}{2} \begin{pmatrix} \varphi^{-1} & -\varphi & 1 \\ \varphi & 1 & \varphi^{-1} \\ -1 & \varphi^{-1} & \varphi \end{pmatrix},$$
như @prop:isp-trace-angle xác nhận: vết của nó là $(\varphi^{-1} + 1 + \varphi)/2 = \varphi = 1 + 2\cos(2\pi/5)$. Nó biến cả hai khối thành chính chúng, và nó hoán vị vòng quanh năm đỉnh kề với $a$. Theo @prop:isp-order nhóm quay $\mathcal{I}$ của khối hai mươi mặt đều có $2 \cdot 30 = 60$ phần tử, và theo @prop:isp-dual-group nó cũng là nhóm quay của khối mười hai mặt đều.

$60$ phần tử là ánh xạ đồng nhất, $24$ phép quay cấp $5$ quanh $6$ trục đi qua các đỉnh đối diện, và $20$ phép quay cấp $3$ quanh $10$ trục đi qua tâm của các mặt đối diện. $15$ phần tử còn lại là các phép quay nửa vòng quanh các trục đi qua trung điểm của các cạnh đối diện. Nhóm $\mathcal{I}$ đưa mỗi đỉnh, mỗi mặt và mỗi cạnh đến mọi đỉnh, mọi mặt và mọi cạnh khác. Vậy theo @lem:isp-conjugate các lớp liên hợp có cỡ $1$, $12$, $12$, $20$ và $15$. Các phép quay một góc $\pm 2\pi/5$ tạo thành một lớp, và các phép quay một góc $\pm 4\pi/5$ tạo thành lớp cỡ $12$ còn lại. Một nhóm con chuẩn tắc $N$ là hợp của các lớp và chứa $1$, và $|N|$ chia hết $60$. Không có tổng nào của $1$ với một số trong các số $12$, $12$, $15$, $20$ chia hết $60$, ngoại trừ $1$ và $60$. Vậy $\mathcal{I}$ là nhóm đơn.

Nhóm con ổn định của khối lập phương $(\pm 1, \pm 1, \pm 1)$ trong $\mathcal{I}$ chứa $\mathcal{T}$, sinh bởi $C$ và các phép quay nửa vòng. Nó là một nhóm con của nhóm quay $\mathcal{O}$ của khối lập phương. Nó không phải là toàn bộ $\mathcal{O}$, vì phép quay một phần tư vòng $(x, y, z) \mapsto (-y, x, z)$ đưa đỉnh $(0, \varphi, \varphi^{-1})$ của khối mười hai mặt đều đến $(-\varphi, 0, \varphi^{-1})$, không phải là một đỉnh. Vậy nhóm con ổn định là $\mathcal{T}$, có cấp $12$, và quỹ đạo của khối lập phương có $60 / 12 = 5$ khối lập phương. Tác động lên chúng cho một đồng cấu $\mathcal{I} \to S_5$. Hạt nhân của nó là một nhóm con chuẩn tắc, không phải toàn bộ $\mathcal{I}$, nên nó tầm thường vì $\mathcal{I}$ là nhóm đơn. Ảnh có cấp $60$ và chỉ số $2$ trong $S_5$, nên nó chuẩn tắc (@prop:hom-index-two), và theo @cor:alt-normal-sn nó là $A_5$.
:::

Chứng minh này cho một chứng minh thứ hai rằng $A_5$ là nhóm đơn, bên cạnh @thm:alt-a5-simple. Hình học tìm ra cỡ của các lớp, và cỡ của các lớp làm phần còn lại.

::: figure fig:isp-icosahedron-cubes {fig=g2-isp-icosahedron-cubes width=1}
Năm khối lập phương trong khối mười hai mặt đều. Mỗi ô vẽ khối mười hai mặt đều và một trong năm khối lập phương nội tiếp nó, có các cạnh là đường chéo của các mặt ngũ giác. Mỗi đỉnh của khối mười hai mặt đều nằm trên hai trong số các khối lập phương.
:::

::: check chk:isp-solid-groups
1. Có bao nhiêu phép quay biến một khối bát diện đều thành chính nó, và đó là nhóm nào?
2. Một phép quay của khối tứ diện đều giữ cố định một đỉnh và khác $I$. Cấp của nó là bao nhiêu?
3. Vì sao nhóm hai mươi mặt có đúng $15$ phép quay nửa vòng?
:::
