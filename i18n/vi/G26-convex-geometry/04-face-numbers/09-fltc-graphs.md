---
title: "Đồ thị của đa diện lồi"
source: content/G26-convex-geometry/04-face-numbers/09-fltc-graphs.md
source_hash: "1ac3ff56"
translator: agent
reviewed_by: ""
---

## Đồ thị và các cạnh đi lên

Hình lập phương $[0, 1]^3$ có $8$ đỉnh và $12$ cạnh, và mỗi đỉnh nằm trên $3$ cạnh. Hình chóp đáy vuông có $5$ đỉnh và $8$ cạnh, và đỉnh chóp của nó nằm trên $4$ cạnh. Đồ thị, liên kết và đồ thị liên thông được hiểu như trong Mục 4.4. *Bậc* của một nút là số liên kết tại nút đó. Một *đường đi* là một danh sách các nút, trong đó mỗi hai nút kề nhau trong danh sách được nối bởi một liên kết.

::: definition def:fltc-graph (Đồ thị của đa diện lồi) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện lồi. **Đồ thị của đa diện** $P$ là đồ thị $G(P)$ có các nút là các đỉnh của $P$, trong đó một liên kết nối hai đỉnh nếu chúng là hai đầu của một cạnh của $P$.
:::

Với một tập $H$ các đỉnh, đồ thị con *cảm sinh* bởi $H$ có các nút thuộc $H$ và các liên kết của $G(P)$ giữa các nút đó. Đồ thị con đó là *$k$-chính quy* nếu mỗi nút của nó có bậc $k$. Nếu $P$ là đa diện đơn có số chiều $d$, thì theo @lem:fltc-simple-vertex, phần 3, $G(P)$ là $d$-chính quy. Với $d = 3$, chiều ngược lại cũng đúng, theo @exr:fltc-vertex-figure.

Cho $F$ là một mặt của $P$. Theo @lem:fltc-faces-of-face, các đỉnh và các cạnh của $F$ là các đỉnh và các cạnh của $P$. Ngược lại, cho $E$ là một cạnh của $P$ có cả hai đầu nằm trong $F$. Khi đó theo @prop:pltp-faces, phần 5, $E \cap F$ là một mặt của $P$, và nó là một tập lồi chứa cả hai đầu của đoạn thẳng $E$. Vậy $E \subseteq F$, và $E$ là một cạnh của $F$. Do đó đồ thị con cảm sinh bởi các đỉnh của $F$ là $G(F)$.

::: lemma lem:fltc-up-edge (Một cạnh đi lên) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $R \subseteq \mathbb{R}^n$ là một đa diện lồi khác rỗng và $\ell$ là một hàm tuyến tính.

1. Nếu $v$ là một đỉnh của $R$ với $\ell(v) < \max_R \ell$, thì $v$ là một đầu của một cạnh $[v, u]$ của $R$ với $\ell(u) > \ell(v)$.
2. Đồ thị $G(R)$ liên thông.
:::

::: proof
Theo @thm:pltp-main, $R = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ với một số hàng. Theo @prop:pltp-faces, phần 4, $R = \operatorname{conv} \operatorname{vert} R$, nên $\max_R \ell$ là giá trị lớn nhất của $\ell$ tại các đỉnh.

1. Gọi $u_0$ là một đỉnh với $\ell(u_0) = \max_R \ell$. Khi đó $u_0 \ne v$. Vì $v$ là một đỉnh, nên $\{v\} = F(R, c)$ với một vectơ $c$ nào đó. Mỗi đỉnh $w$ khác thỏa mãn $\langle c, w \rangle < \langle c, v \rangle$. Chọn một số $\gamma < \langle c, v \rangle$ lớn hơn $\langle c, w \rangle$ với mọi đỉnh $w \ne v$. Tập $Q = \{ x \in R : \langle c, x \rangle = \gamma \}$ bị chặn, và nó được xác định bởi các hàng của $R$ và hai hàng $\pm \langle c, x \rangle \le \pm \gamma$. Vậy theo @thm:pltp-main, $Q$ là một đa diện lồi. Trên đoạn thẳng $[v, u_0]$, giá trị của $\langle c, x \rangle$ đi từ trên $\gamma$ xuống dưới $\gamma$. Vậy đoạn thẳng này cắt $Q$ tại một điểm $y = (1 - t) v + t u_0$ với $0 < t < 1$, và $\ell(y) = (1 - t) \ell(v) + t \ell(u_0) > \ell(v)$. Vì $Q = \operatorname{conv} \operatorname{vert} Q$, nên có một đỉnh $q$ của $Q$ với $\ell(q) \ge \ell(y) > \ell(v)$. Theo phép thử hạng của @prop:pltp-faces, phần 4, các hàng tích cực tại $q$ đối với $Q$ sinh ra $\mathbb{R}^n$. Đó là các hàng thuộc $I(q)$ và hai hàng chứa $c$, nên các vectơ $a_i$ với $i \in I(q)$ có hạng ít nhất $n - 1$. Mặt $E = R_{I(q)}$ có $I(E) \supseteq I(q)$, nên theo @prop:pltp-faces, phần 2, nó có số chiều nhiều nhất là $1$. Mặt này chứa $q$, và $q$ không phải là một đỉnh của $R$, vì $\langle c, w \rangle \ne \gamma$ tại mọi đỉnh $w$. Vậy $E$ là một cạnh. Theo @lem:fltc-faces-of-face, các đầu của $E$ là các đỉnh của $R$, và $q$ nằm ngặt giữa hai đầu đó. Hàm $\langle c, x \rangle$ là hàm afin trên $E$ và bằng $\gamma$ tại $q$, nên không thể có $\langle c, x \rangle < \gamma$ tại cả hai đầu. Do đó một đầu là $v$, và $E = [v, u]$. Viết $q = (1 - s) v + s u$ với $0 < s < 1$. Khi đó từ $\ell(q) > \ell(v)$ suy ra $\ell(u) > \ell(v)$.
2. Theo @lem:fltc-low-face với $F = R$, có một hàm tuyến tính $\ell$ nhận các giá trị khác nhau tại hai đỉnh bất kỳ. Khi đó có đúng một đỉnh $w^{*}$ với $\ell(w^{*}) = \max_R \ell$. Từ một đỉnh bất kỳ, ta đi theo các cạnh đi lên, theo phần 1, chừng nào còn đi được. Giá trị của $\ell$ tăng dần, nên không có đỉnh nào xuất hiện hai lần, và cuộc đi dừng tại $w^{*}$. Vậy mỗi đỉnh được nối với $w^{*}$ bởi một đường đi.
:::

## Định lý Balinski

Phần 2 của @lem:fltc-up-edge nói rằng đồ thị của một đa diện lồi là liên thông. Một khẳng định mạnh hơn cũng đúng: đồ thị vẫn liên thông sau khi ta bỏ đi một vài đỉnh cùng các liên kết của chúng. Trong hình lập phương, hãy bỏ đi $S = \{ (1, 0, 0), (0, 1, 0) \}$. Mặt phẳng $x_1 + x_2 + x_3 = 1$ chứa $S$ và đỉnh $v_0 = (0, 0, 1)$. Từ mỗi đỉnh còn lại nằm phía trên mặt phẳng này, các cạnh đi lên dẫn tới $(1, 1, 1)$, và từ $v_0$ có một cạnh đi xuống tới $(0, 0, 0)$. @fig:fltc-graph cho thấy các đường đi này. Phần còn lại của đồ thị liên thông, vì $v_0$ nối hai phần đó với nhau.

::: figure fig:fltc-graph {fig=g26-fltc-graph width=0.6}
Đồ thị của hình lập phương $[0, 1]^3$ sau khi bỏ đi hai đỉnh $(1, 0, 0)$ và $(0, 1, 0)$; hai đỉnh này được vẽ bằng dấu chéo. Tam giác được tô màu là phần của mặt phẳng $x_1 + x_2 + x_3 = 1$ nằm trong hình lập phương. Các mũi tên đậm đi lên tới $(1, 1, 1)$ từ các đỉnh thuộc mặt phẳng đó hoặc nằm phía trên nó, và một mũi tên đi xuống từ $(0, 0, 1)$ tới $(0, 0, 0)$.
:::

::: theorem thm:fltc-balinski (Định lý Balinski) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P \subseteq \mathbb{R}^d$ là một đa diện lồi có số chiều $d \ge 1$, và cho $S$ là một tập gồm nhiều nhất $d - 1$ đỉnh của $P$. Khi đó đồ thị còn lại sau khi ta bỏ khỏi $G(P)$ các đỉnh thuộc $S$ cùng các liên kết của chúng là liên thông.
:::

Đây là **định lý Balinski**. Nói chung, số $d - 1$ không thể thay bằng số lớn hơn: trong hình lập phương, $3$ đỉnh kề với $0$ tách $0$ khỏi $(1, 1, 1)$.

::: proof
Theo @prop:pltp-faces, phần 4, $P$ là bao lồi của các đỉnh của nó. Đa diện này có số chiều $d$, nên nó có ít nhất $d + 1$ đỉnh. Chọn một đỉnh $v_0 \notin S$. Có nhiều nhất $d - 1$ hiệu $s - v_0$ với $s \in S$, và chúng sinh ra một không gian con có số chiều nhiều nhất là $d - 1$. Vậy có một vectơ $g \ne 0$ trực giao với tất cả các hiệu đó. Đặt $\ell(x) = \langle g, x \rangle$ và $\alpha = \ell(v_0)$. Khi đó $\ell = \alpha$ trên $S \cup \{v_0\}$. Vì $\dim P = d$, nên hàm $\ell$ không là hằng số trên $P$. Đặt $\alpha_{+} = \max_P \ell$ và $\alpha_{-} = \min_P \ell$. Khi đó $\alpha_{-} \le \alpha \le \alpha_{+}$ và $\alpha_{-} < \alpha_{+}$. Đặt $F_{+} = F(P, g)$ và $F_{-} = F(P, -g)$.

Theo @lem:fltc-up-edge, phần 2, các đồ thị $G(F_{+})$ và $G(F_{-})$ liên thông, và như đã chứng minh sau @def:fltc-graph, chúng là các đồ thị con của $G(P)$. Nếu $\alpha < \alpha_{+}$, thì $F_{+}$ không có đỉnh nào thuộc $S$, vì $\ell = \alpha_{+}$ trên $F_{+}$. Tương tự, nếu $\alpha > \alpha_{-}$, thì $F_{-}$ không có đỉnh nào thuộc $S$.

Cho $w \notin S$ là một đỉnh với $\ell(w) \ge \alpha$. Theo @lem:fltc-up-edge, phần 1, từ $w$ ta có thể đi theo các cạnh đi lên cho tới khi gặp một đỉnh tại đó $\ell = \alpha_{+}$, tức là một đỉnh của $F_{+}$. Cuộc đi này dừng, vì $\ell$ tăng sau mỗi bước. Sau bước đầu tiên ta có $\ell > \alpha$, nên đường đi tránh được $S$. Tương tự, khi thay $\ell$ bởi $-\ell$, mỗi đỉnh $w \notin S$ với $\ell(w) \le \alpha$ được nối với một đỉnh của $F_{-}$ bởi một đường đi tránh $S$.

Nếu $\alpha_{-} < \alpha < \alpha_{+}$, thì mỗi đỉnh nằm ngoài $S$ được nối với $G(F_{+})$ hoặc với $G(F_{-})$, và $v_0$ được nối với cả hai. Nếu $\alpha = \alpha_{-}$, thì mỗi đỉnh nằm ngoài $S$ có $\ell \ge \alpha$, nên nó được nối với $G(F_{+})$. Nếu $\alpha = \alpha_{+}$, thì mỗi đỉnh nằm ngoài $S$ được nối với $G(F_{-})$. Trong mọi trường hợp, đồ thị còn lại đều liên thông.
:::

## Đồ thị của một đa diện đơn

Trong tiểu mục này, $P \subseteq \mathbb{R}^d$ là một đa diện đơn có số chiều $d \ge 1$. Một *định hướng* $O$ của $G(P)$ chọn một hướng $u \to v$ cho mỗi liên kết. Định hướng đó *không có chu trình* nếu không có đường đi có hướng nào quay về điểm xuất phát của nó. Với một đỉnh $v$, gọi $\operatorname{in}(v)$ là số liên kết hướng vào $v$. Một *đỉnh hút* của một tập $H$ các đỉnh là một đỉnh $v \in H$ sao cho mỗi liên kết giữa $v$ và một đỉnh khác của $H$ đều hướng vào $v$. Tập $H$ là *tập khởi đầu* nếu mỗi liên kết giữa một đỉnh $v \in H$ và một đỉnh $u \notin H$ đều có hướng $v \to u$. Đặt
$$ f^{O} = \sum_{v} 2^{\operatorname{in}(v)}, $$
và gọi $N$ là số các mặt khác rỗng của $P$.

Với hình lập phương, lấy hàm $\ell(x) = x_1 + 2 x_2 + 5 x_3$ của Mục 4.5, và cho mỗi cạnh hướng về đầu cao hơn của nó. Khi đó $\operatorname{in}(v)$ là số cạnh đi xuống tại $v$, nên từ $h = (1, 3, 3, 1)$ ta có $f^{O} = 1 + 3 \cdot 2 + 3 \cdot 4 + 1 \cdot 8 = 27$. Số này bằng $N = 8 + 12 + 6 + 1$. Chương trình của chúng tôi duyệt qua tất cả $2^{12}$ định hướng của hình lập phương. Các định hướng không có chu trình đều có $f^{O} \ge 27$, và có $728$ định hướng với $f^{O} = 27$. Với một định hướng riêng lẻ trong $728$ định hướng đó, các tập $H$ của phần 3 trong định lý sau chỉ cho một số mặt. Gộp cả $728$ định hướng lại, chúng cho đúng tập đỉnh của $27$ mặt khác rỗng.

::: theorem thm:fltc-kalai (Các mặt từ đồ thị) {lean="none: Mathlib không có các mặt của đa diện lồi"}
Cho $P$ là một đa diện đơn có số chiều $d \ge 1$.

1. Với mỗi định hướng không có chu trình $O$ của $G(P)$, ta có $f^{O} \ge N$, và dấu bằng xảy ra khi và chỉ khi mỗi mặt khác rỗng của $P$ có đúng một đỉnh hút. Một định hướng như vậy được gọi là định hướng *tốt*.
2. Có những định hướng tốt.
3. Cho $H$ là một tập khác rỗng các đỉnh và $k \ge 0$. Khi đó $H$ là tập đỉnh của một mặt có số chiều $k$ khi và chỉ khi đồ thị con cảm sinh bởi $H$ liên thông và $k$-chính quy, và $H$ là tập khởi đầu đối với một định hướng tốt nào đó.
:::

::: proof
Kế hoạch:

1. Đếm các cặp gồm một mặt và một đỉnh hút của mặt đó; cách đếm này cho phần 1.
2. Cho các cạnh hướng lên theo một hàm tổng quát đặt một mặt ở dưới cùng; cách này cho phần 2 và một nửa của phần 3.
3. Để chứng minh nửa còn lại, các cạnh trong $H$ tại một đỉnh hút $v$ của $H$ sinh ra một mặt $F$ tại $v$.
4. Tính tốt của định hướng đặt các đỉnh của $F$ vào $H$, và tính liên thông của đồ thị trên $H$ đặt $H$ vào $F$.

Theo nhận xét sau @lem:fltc-simple-vertex, mỗi tập gồm $k$ cạnh tại một đỉnh $v$ nằm trong đúng một mặt có số chiều $k$, và mỗi mặt $F \ni v$ có được theo cách này từ tập các cạnh của nó tại $v$. Theo phần 2 của bổ đề đó, $F = P_J$ với $|J| = d - \dim F$, và theo phần 4, mặt này chứa đúng $\dim F$ cạnh tại $v$. Như đã chứng minh sau @def:fltc-graph, các liên kết giữa $v$ và các đỉnh khác của $F$ là các cạnh của $F$ tại $v$.

1. Khi $O$ không có chu trình, mỗi tập khác rỗng $H$ có một đỉnh hút. Thật vậy, hãy xuất phát từ một đỉnh trong $H$, và đi theo các liên kết hướng ra từ đỉnh hiện tại và đi vào $H$. Không có đỉnh nào có thể xuất hiện hai lần, nên cuộc đi dừng, và nó dừng tại một đỉnh hút. Bây giờ cố định $v$. Theo các sự kiện trên, $v$ là một đỉnh hút của một mặt $F \ni v$ khi và chỉ khi mọi cạnh của $F$ tại $v$ đều hướng vào $v$. Vậy $v$ là đỉnh hút của đúng $2^{\operatorname{in}(v)}$ mặt, mỗi mặt ứng với một tập các liên kết hướng vào $v$. Do đó $f^{O}$ là tổng, lấy trên mọi mặt khác rỗng, của số đỉnh hút của mặt đó. Mỗi mặt có ít nhất $1$ đỉnh hút, và từ đó suy ra phần 1.
2. Cho $F$ là một mặt khác rỗng. Lấy $\ell$ từ @lem:fltc-low-face, và gọi $O_\ell$ là định hướng cho mỗi liên kết hướng về đầu có giá trị $\ell$ lớn hơn. Định hướng này không có chu trình, vì $\ell$ tăng dọc theo mỗi đường đi có hướng. Cho $F'$ là một mặt khác rỗng, và gọi $w'$ là đỉnh của $F'$ tại đó $\ell$ có giá trị lớn nhất. Theo @lem:fltc-up-edge, phần 1, áp dụng cho $F'$, mỗi đỉnh khác của $F'$ là đầu thấp hơn của một cạnh của $F'$, nên nó không phải là đỉnh hút của $F'$. Mỗi liên kết từ $w'$ tới một đỉnh khác của $F'$ đều hướng vào $w'$. Vậy $F'$ có đúng một đỉnh hút. Do đó $O_\ell$ là định hướng tốt. Một liên kết từ một đỉnh của $F$ tới một đỉnh nằm ngoài $F$ thì đi lên, nên $F$ là tập khởi đầu.
3. Cho $F$ là một mặt có số chiều $k$ với tập đỉnh $H$. Đồ thị con cảm sinh bởi $H$ là $G(F)$, và theo @lem:fltc-up-edge, phần 2, đồ thị này liên thông. Theo các sự kiện trên, nó là $k$-chính quy. Theo bước 2, $H$ là tập khởi đầu đối với định hướng tốt $O_\ell$.
4. Ngược lại, cho $H$ thỏa mãn các điều kiện với $k$ và một định hướng tốt $O$. Theo bước 1, $H$ có một đỉnh hút $v$. Có $k$ liên kết trong $H$ tại $v$, chúng đều hướng vào $v$, và chúng nằm trong một mặt $F$ có số chiều $k$. Các cạnh của $F$ tại $v$ là các liên kết này. Vậy $v$ là một đỉnh hút của $F$. Giả sử rằng một số đỉnh của $F$ nằm ngoài $H$. Trong số các đỉnh đó có một đỉnh hút $u$ của tập các đỉnh này. Một liên kết từ $u$ tới một đỉnh của $F$ thuộc $H$ thì hướng vào $u$, vì $H$ là tập khởi đầu. Vậy $u \ne v$ là đỉnh hút thứ hai của $F$, điều này không thể xảy ra với một định hướng tốt $O$. Do đó mỗi đỉnh của $F$ đều thuộc $H$. Mỗi đỉnh $w$ như vậy nằm trên $k$ cạnh của $F$, đó là các liên kết trong $H$, và $w$ có bậc $k$ trong $H$. Vậy không có liên kết nào trong $H$ đi ra khỏi tập đỉnh của $F$. Vì $H$ liên thông, nên $H$ là tập đỉnh của $F$.
:::

Cho $P'$ là một đa diện đơn thứ hai, và cho $\varphi$ là một đẳng cấu từ $G(P)$ lên $G(P')$. Khi đó $\varphi$ biến các định hướng không có chu trình thành các định hướng không có chu trình và giữ nguyên $f^{O}$. Theo phần 1 và phần 2, các định hướng tốt là các định hướng không có chu trình có $f^{O}$ nhỏ nhất, nên $\varphi$ biến các định hướng tốt thành các định hướng tốt. Theo phần 3, $\varphi$ biến các tập đỉnh của các mặt khác rỗng của $P$ thành các tập đỉnh của các mặt khác rỗng của $P'$. Một mặt là bao lồi của các đỉnh của nó (@prop:pltp-faces, phần 4), nên thứ tự bao hàm giữa các mặt trùng với thứ tự bao hàm giữa các tập đỉnh này. Do đó các dàn các mặt của $P$ và $P'$ đẳng cấu với nhau: đồ thị của một đa diện đơn xác định dàn các mặt của nó.

## Đường đi và giả thuyết Hirsch

*Khoảng cách* giữa hai đỉnh là số liên kết ít nhất trên một đường đi nối chúng, và *đường kính* của $G(P)$ là khoảng cách lớn nhất. Hình lập phương $[0, 1]^d$ có $2d$ mặt tối đa và đường kính $d$ (@exr:fltc-zero-one).

Năm 1957, trong bối cảnh của phương pháp đơn hình trong quy hoạch tuyến tính, Hirsch đã phát biểu rằng đồ thị của một đa diện lồi có số chiều $d$ với $n$ mặt tối đa có đường kính nhiều nhất là $n - d$ [@santos2012]. Hình lập phương cho thấy rằng nếu cận này đúng thì nó là cận tốt nhất có thể. Santos đã tìm được một đa diện lồi có số chiều $43$ với $86$ mặt tối đa mà đồ thị có đường kính ít nhất là $44$ [@santos2012, Corollary 1.7]. Vậy giả thuyết này sai. Cùng nguồn đó nêu một ví dụ nhỏ hơn của Matschke, Santos và Weibel, với số chiều $20$, $40$ mặt tối đa, $36442$ đỉnh và đường kính $21$ [@santos2012, Theorem 1.12]. Ở đây ta không chứng minh kết quả nào trong hai kết quả này. Với các đa diện lồi mà các đỉnh chỉ có tọa độ $0$ và $1$, đường kính nhiều nhất là $d$ (@exr:fltc-zero-one). Sổ tay ghi công kết quả này cho Naddef [@kalai2017, Theorem 19.3.10]. Người ta chưa biết đường kính có một cận trên là một đa thức theo $n$ và $d$ hay không [@kalai2017, Problem 19.3.7].

::: check chk:fltc-graphs

1. Theo Mục 4.5, hình lăng trụ ngũ giác có $h = (1, 4, 4, 1)$. Tìm $f^{O_\ell}$ và so sánh nó với số các mặt khác rỗng.
2. Tìm $3$ đỉnh của hình lập phương mà khi bỏ chúng đi thì đồ thị còn lại không liên thông.
3. Những tập con nào của tập đỉnh của hình lập phương cho một đồ thị con liên thông và $1$-chính quy?
:::
