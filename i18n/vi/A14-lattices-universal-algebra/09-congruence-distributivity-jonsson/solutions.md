---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/solutions.md
source_hash: "4519ab88"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:jns-opening

1. Cặp duy nhất của $\{0, a, c, 1\}$ không so sánh được là $a, c$, và $a \wedge c = 0$ và $a \vee c = 1$ nằm trong tập. Ánh xạ $0 \mapsto (0, 0)$, $a \mapsto (1, 0)$, $c \mapsto (0, 1)$, $1 \mapsto (1, 1)$ là một đẳng cấu thứ tự lên $\mathbf{2} \times \mathbf{2}$, nên nó là một đẳng cấu dàn.
2. Không. Cho $\mathcal{V}_1$ là các nhóm abel thỏa mãn $x + x \approx 0$, và $\mathcal{V}_2$ là các nhóm abel thỏa mãn $x + x + x \approx 0$. Tích $\mathbb{Z}/2 \times \mathbb{Z}/3$ nằm trong $\mathsf{V}(\mathcal{V}_1 \cup \mathcal{V}_2)$. Phần tử $(1, 1)$ của nó có cấp $6$, nên tích không nằm trong $\mathcal{V}_1$ và cũng không nằm trong $\mathcal{V}_2$.
:::

::: answer chk:jns-cd-varieties

1. $t_0 \approx x$, $t_3 \approx z$, $t_i(x, y, x) \approx x$ với $i = 0, 1, 2, 3$, và $t_0(x, x, y) \approx t_1(x, x, y)$, $t_1(x, y, y) \approx t_2(x, y, y)$, $t_2(x, x, y) \approx t_3(x, x, y)$.
2. Có. Một tập có hai phần tử chỉ có các quan hệ tương đương $\Delta$ và $\nabla$, nên $\operatorname{Con} A$ là một xích có nhiều nhất hai phần tử. Không: nhóm $\mathbb{Z}/2$ có hai phần tử, và $\mathsf{V}(\mathbb{Z}/2)$ chứa $\mathbb{Z}/2 \times \mathbb{Z}/2$, nhóm bốn phần tử Klein của @ex:jns-groups, có dàn tương đẳng là $M_3$.
:::

::: answer chk:jns-ultraproducts

1. $\mathcal{F} = \{I\}$ là một bộ lọc, vì $I \ne \varnothing$. Theo @prop:jns-filter-congruence và @lem:jns-theta-j (2), $\theta_{\mathcal{F}} = \theta_I = \Delta_P$. Vậy tích rút gọn là $P / \Delta_P \cong A_1 \times A_2$.
2. Siêu lọc gồm các tập chứa $2$ nằm trong $W$, vì mỗi tập như thế có giao khác rỗng với $\{1, 2\}$. Siêu lọc gồm các tập chứa $3$ chứa $\{3\}$, và tập này có giao rỗng với $\{1, 2\}$. Vậy siêu lọc đó không nằm trong $W$.
:::

::: answer chk:jns-jonsson-lemma

1. Khi đó $\psi = \nabla_B$, nên Bước 2 không đúng: $\psi$ không bất khả quy đối với giao. Trong Bước 3, tập $\varnothing$ khi đó nằm trong $W$, và lập luận cho $I \ne \varnothing$ không còn đúng. Với $I = \varnothing$ thì hoàn toàn không có siêu lọc nào trên $I$. Đây là một lý do để @def:alc-si loại trừ các đại số có một phần tử.
2. Các thành viên hữu hạn: trong @prop:jns-finite-ultraproduct, tại chỗ một số hữu hạn tập $S_b$ phủ $J$, và trong việc đếm $\mathsf{HS}(\{B\})$. Lớp $\mathcal{K}$ hữu hạn: trong @prop:jns-finite-ultraproduct, tại chỗ một số hữu hạn tập $J_k$ phủ $I$. Câu cuối của chứng minh cũng dùng điều này, vì nó ghép một số hữu hạn danh sách hữu hạn.
:::

::: answer chk:jns-lattice-varieties

1. Các dàn lập thành một đa tạp có tương đẳng phân phối. Vậy theo @prop:jns-finite-si và @ex:jns-n5, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(N_5)$ là $\mathbf{2}$ và $N_5$, sai khác một đẳng cấu. Dàn $M_3$ là đại số đơn theo @ex:jns-m3-simple, nên nó bất khả quy trực tiếp con. Nó có năm phần tử, và nó có ba nguyên tử, còn $N_5$ có hai. Vậy $M_3$ không đẳng cấu với dàn nào trong hai dàn đó, và $M_3 \notin \mathsf{V}(N_5)$.
2. Có: một xích là phân phối, nên $\mathbf{3} \in \mathsf{V}(\mathbf{2})$ theo @lem:jns-distributive-variety. Nó không bất khả quy trực tiếp con. Ánh xạ $0 \mapsto (0, 0)$, $1 \mapsto (1, 0)$, $2 \mapsto (1, 1)$ nhúng nó vào $\mathbf{2} \times \mathbf{2}$, và hai tọa độ của nó là toàn ánh lên $\mathbf{2}$. Các hạt nhân của chúng là $\{0\}\{1, 2\}$ và $\{0, 1\}\{2\}$, và giao của hai hạt nhân này là $\Delta$.
:::

::: answer chk:jns-arithmetical

1. $p(x, y, x) = 2x - y$, và trong $\mathbb{Z}$ với $x = 0$ và $y = 1$ giá trị này là $-1 \ne 0$. Vậy $\mathbb{Z} \not\models p(x, y, x) \approx x$.
2. Có. Ở đây $\gcd(4, 6) = 2$ và $1 \equiv 3 \pmod 2$, nên @eq:jns-crt-hyp đúng và @ex:jns-integers cho một nghiệm. Chẳng hạn $x = 9$.
:::

::: answer chk:jns-baker-pixley

1. Trung vị $m(x_1, x_2, x_3)$, đọc như một hạng thức theo $x_1, \dots, x_4$, là một hạng thức như thế, theo nhận xét sau @def:jns-nu-term. Một hạng thức đối xứng là hội của bốn giao $x_i \wedge x_j \wedge x_k$ với $i < j < k$. Với ba đối số $x$ và một đối số $y$, một giao là $x$ và các giao khác là $x \wedge y \le x$.
2. Không: nó biến $(0, 1)$ thành $(1, 0)$, và phần tử này không nằm trong tập. Các dàn có một hạng thức đa số, nên @thm:jns-baker-pixley áp dụng được với $d = 2$. Định lý nói rằng phép lấy phần bù không là một phép toán hạng thức của dàn $\mathbf{2}$.
:::

::: answer chk:jns-primal

1. Không. Dàn con $\{(0, 0), (0, 1), (1, 1)\}$ của $\mathbf{2}^2$ không là $\Delta$ và không là $\mathbf{2}^2$, và trung vị là một hạng thức đa số. Vậy @prop:jns-primal (2) áp dụng được. Phép lấy phần bù là một phép toán một ngôi không là phép toán hạng thức.
2. $(x \wedge y') \vee (x \wedge y \wedge z) \vee (x' \wedge y' \wedge z)$. Nếu $x = y$ thì giao thứ nhất là $0$ và hai giao còn lại cho $z$. Nếu $x = 1$ và $y = 0$ thì giao thứ nhất là $1$. Nếu $x = 0$ và $y = 1$ thì cả ba giao đều là $0$.
:::

::: answer chk:jns-next

1. Có. Một hạng thức Pixley làm cho đa tạp là số học, do đó có tương đẳng phân phối, và mỗi đa tạp có tương đẳng phân phối đều có tương đẳng môđula.
2. Các dàn có tương đẳng phân phối và không có tương đẳng giao hoán. Các nhóm abel có tương đẳng giao hoán và không có tương đẳng phân phối.
:::

## Bài tập

::: solution exr:jns-s4
Theo @prop:alc-correspondence, $\operatorname{Con}(A/\theta)$ đẳng cấu với khoảng gồm các tương đẳng chứa $\theta$. Khoảng này là một dàn con của $\operatorname{Con} A$, và một dàn con của một dàn phân phối là phân phối.

Theo @exr:alc-group-class, dàn tương đẳng của một nhóm đẳng cấu với dàn các nhóm con chuẩn tắc của nhóm đó. Một nhóm con chuẩn tắc của $S_4$ là một hợp của các lớp liên hợp có chứa $1$, và cấp của nó chia hết $24$. Các lớp là các lớp theo kiểu chu trình. Phần tử đơn vị lập thành một lớp có $1$ phần tử. Các chuyển vị lập thành một lớp có $6$ phần tử, và các tích của hai chuyển vị rời nhau lập thành một lớp có $3$ phần tử. Các $3$-chu trình lập thành một lớp có $8$ phần tử, và các $4$-chu trình lập thành một lớp có $6$ phần tử. Các tổng có chứa $1$ và chia hết $24$ là $1$, $1 + 3 = 4$, $1 + 3 + 8 = 12$ và $24$. Chúng cho $\{1\}$, $V$, $A_4$ và $S_4$, và đây là các nhóm con chuẩn tắc. Vậy các nhóm con chuẩn tắc lập thành một xích, và $\operatorname{Con} S_4$ là phân phối. Nhóm $V$ là nhóm bốn phần tử Klein, và $\operatorname{Con} V \cong M_3$ theo @ex:jns-groups.
:::

::: solution exr:jns-rings-not-cd
Iđêan $(x^2, xy, y^2)$ là tập các đa thức không có số hạng bậc $0$ hay bậc $1$. Vậy mỗi phần tử của $R$ là $a + b\bar{x} + c\bar{y}$ với đúng một bộ ba $a, b, c \in \mathbb{F}_2$, và $M = \{ b\bar{x} + c\bar{y} \}$. Tích của hai phần tử của $M$ bằng $0$.

Cho $S$ là một nhóm con cộng của $M$, cho $r = a + u$ với $a \in \mathbb{F}_2$ và $u \in M$, và cho $s \in S$. Khi đó $rs = as + us = as$, và giá trị này là $0$ hoặc $s$. Vậy $S$ là một iđêan. Nhóm cộng của $M$ là $\mathbb{F}_2^2$. Các nhóm con của nó là $0$, ba nhóm con $\{0, \bar{x}\}$, $\{0, \bar{y}\}$, $\{0, \bar{x} + \bar{y}\}$ có cấp $2$, và $M$. Hai nhóm con cấp $2$ khác nhau có giao là $0$, và tổng của chúng là $M$. Giao và hội của các iđêan là giao và tổng của chúng, nên năm iđêan này lập thành một dàn con đẳng cấu với $M_3$.

Theo @prop:alc-rings-ideals, $\theta \mapsto 0/\theta$ là một đẳng cấu thứ tự từ $\operatorname{Con} R$ lên dàn các iđêan. Vậy $\operatorname{Con} R$ có một dàn con đẳng cấu với $M_3$, và nó không phân phối.
:::

::: solution exr:jns-median-majority
Trước hết, $m'(x, x, y) = x \wedge (x \vee y) \wedge (x \vee y) = x$ theo luật hấp thu. Tương tự, $m'(x, y, x) = (x \vee y) \wedge x \wedge (y \vee x) = x$ và $m'(y, x, x) = (y \vee x) \wedge (y \vee x) \wedge x = x$.

Mỗi số hạng của hội $m$ nhỏ hơn hoặc bằng mỗi thừa số của giao $m'$. Chẳng hạn, $x \wedge y \le x \le x \vee z$, $x \wedge y \le y \le y \vee z$, và $x \wedge y \le x \vee y$. Hai số hạng còn lại được xử lý theo cùng cách. Vậy $m \le m'$.

Trong $M_3$ với các nguyên tử $u, v, w$: $m(u, v, w) = 0$ và $m'(u, v, w) = 1$. Trong $N_5$: $m(a, b, c) = a \vee 0 \vee 0 = a$ và $m'(a, b, c) = b \wedge 1 \wedge 1 = b$.

Theo @exr:mdi-median, mỗi dàn phân phối thỏa mãn $m \approx m'$. Ngược lại, cho $L$ thỏa mãn $m \approx m'$, và giả sử $L$ không phân phối. Theo @thm:mdi-birkhoff-criterion, $L$ có một dàn con $S$ đẳng cấu với $M_3$ hoặc với $N_5$. Các phép toán của $S$ là các phép toán của $L$, nên $m$ và $m'$ khác nhau tại các phần tử của $S$ đã tìm ở trên. Điều này mâu thuẫn với $m \approx m'$. Vậy $L$ là phân phối.
:::

::: solution exr:jns-principal-filter
$I \in \mathcal{F}$, và $\varnothing \notin \mathcal{F}$ vì $J_0 \ne \varnothing$. Một tập bao hàm một thành viên của bộ lọc, và giao của hai tập chứa $J_0$, đều chứa $J_0$. Vậy $\mathcal{F}$ là một bộ lọc.

Theo @prop:jns-filter-congruence, $\theta_{\mathcal{F}} = \bigcup_{J \supseteq J_0} \theta_J$. Mỗi $\theta_J$ như thế nằm trong $\theta_{J_0}$ theo @lem:jns-theta-j (3), và $\theta_{J_0}$ là một trong số chúng. Vậy $\theta_{\mathcal{F}} = \theta_{J_0}$. Theo @lem:jns-theta-j (1), đây là hạt nhân của ánh xạ hạn chế lên $\prod_{i \in J_0} A_i$, và @thm:alc-isomorphism (1) cho đẳng cấu. Ánh xạ hạn chế là toàn ánh theo tiên đề chọn, như trong @lem:jns-theta-j (1).

Cho $J_0 = \{i_0\}$, và cho $J \subseteq I$. Khi đó $i_0 \in J$ hoặc $i_0 \in I \setminus J$, nên $\mathcal{F}$ chứa $J$ hoặc $I \setminus J$. Vậy $\mathcal{F}$ là một siêu lọc, và siêu tích đẳng cấu với $A_{i_0}$. Với $A \in \mathcal{K}$, lấy $I = \{1\}$ và $A_1 = A$: khi đó $A \in \mathsf{P}_{\mathrm{u}}(\mathcal{K})$. Ở đây $I$ hữu hạn, nên chứng minh không cần tiên đề chọn.
:::

::: solution exr:jns-finitely-many-subvarieties
Cho $\mathcal{W}$ là một đa tạp con, và cho $\mathcal{C}$ là tập các $C_j$ nằm trong $\mathcal{W}$. Khi đó $\mathsf{V}(\mathcal{C}) \subseteq \mathcal{W}$. Ngược lại, cho $A \in \mathcal{W}$. Theo @thm:alc-birkhoff-subdirect, $A$ là một tích trực tiếp con của các đại số bất khả quy trực tiếp con $A / \varphi$. Mỗi đại số này nằm trong $\mathcal{W}$, vì $\mathcal{W}$ đóng đối với $\mathsf{H}$. Theo @prop:jns-finite-si, mỗi đại số này nằm trong $\mathsf{HS}(\mathcal{K})$, nên nó đẳng cấu với một $C_j$ nào đó, và $C_j$ này nằm trong $\mathcal{C}$. Vậy $A \in \mathsf{ISP}(\mathcal{C}) \subseteq \mathsf{V}(\mathcal{C})$. Một $A$ có một phần tử là tích của họ rỗng, nên nó nằm trong $\mathsf{V}(\mathcal{C})$ ngay cả khi $\mathcal{C} = \varnothing$.

Vậy $\mathcal{W} \mapsto \mathcal{C}$ là một đơn ánh từ tập các đa tạp con vào tập các tập con của $\{C_1, \dots, C_r\}$, và có nhiều nhất $2^r$ đa tạp con.

Với $\mathcal{K} = \{N_5\}$, @ex:jns-n5 cho $C_1 = \mathbf{2}$ và $C_2 = N_5$. Một đa tạp con chứa $N_5$ thì chứa dàn con $\mathbf{2}$ của nó. Vậy $\mathcal{C}$ là $\varnothing$, $\{\mathbf{2}\}$ hoặc $\{\mathbf{2}, N_5\}$. Các đa tạp con là đa tạp tầm thường, $\mathsf{V}(\mathbf{2})$ và $\mathsf{V}(N_5)$.
:::

::: solution exr:jns-bounded-size
1. Cho $C = \prod_{i \in I} A_i / \mathcal{U}$ với mọi $A_i \in \mathcal{K}$. Giả sử $[a_0], \dots, [a_N]$ là $N + 1$ phần tử khác nhau của $C$. Với $j < k$, $\lVert a_j = a_k \rVert \notin \mathcal{U}$, nên phần bù $\{ i : a_j(i) \ne a_k(i) \}$ của nó nằm trong $\mathcal{U}$. Giao $J$ của hữu hạn tập này nằm trong $\mathcal{U}$, nên $J \ne \varnothing$. Với $i \in J$, các phần tử $a_0(i), \dots, a_N(i)$ của $A_i$ đôi một khác nhau. Điều này mâu thuẫn với $|A_i| \le N$.
2. Một đại số con hoặc một ảnh đồng cấu của một đại số có nhiều nhất $N$ phần tử thì có nhiều nhất $N$ phần tử. Vậy mỗi thành viên của $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ có nhiều nhất $N$ phần tử, và @thm:jns-jonsson-lemma đặt mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{K})$ vào đó.
3. Mỗi đại số có $k \le N$ phần tử đẳng cấu với một đại số trên tập $\{1, \dots, k\}$. Trên tập này có hữu hạn phép toán với mỗi số ngôi, và ngôn ngữ có hữu hạn ký hiệu. Vậy có hữu hạn đại số như thế, và phần 2 cho khẳng định.
:::

::: solution exr:jns-subvariety-lattice
1. $J \in \mathcal{U}_J$, và $\varnothing \notin \mathcal{U}_J$. Các tập con của $J$ chứa một thành viên của $\mathcal{U}_J$ thì nằm trong $\mathcal{U}$, và giao của hai thành viên cũng vậy. Với $K \subseteq J$, một trong hai tập $K$ và $I \setminus K$ nằm trong $\mathcal{U}$. Trong trường hợp thứ hai, $J \setminus K = J \cap (I \setminus K) \in \mathcal{U}_J$. Vậy $\mathcal{U}_J$ là một siêu lọc trên $J$. Xét ánh xạ $[a] \mapsto [a|_J]$. Với $a, b \in P$, $\lVert a = b \rVert \in \mathcal{U}$ khi và chỉ khi $\lVert a = b \rVert \cap J \in \mathcal{U}$, vì $J \in \mathcal{U}$. Vậy ánh xạ được định nghĩa đúng đắn và là đơn ánh. Nó giao hoán với các phép toán, vì các phép toán tác động theo từng tọa độ. Nó là toàn ánh: mở rộng $b \in \prod_{i \in J} A_i$ lên $I$ bằng các phần tử của các $A_i$ còn lại, theo tiên đề chọn. Bây giờ cho $J_1 = \{ i : A_i \in \mathcal{W}_1 \}$. Theo @prop:club-ultrafilter-char (3), $J_1$ hoặc $I \setminus J_1$ nằm trong $\mathcal{U}$. Lấy $J$ là tập đó. Khi đó mọi $A_i$ với $i \in J$ nằm trong cùng một $\mathcal{W}_k$, và $C \in \mathsf{HP}(\mathcal{W}_k) = \mathcal{W}_k$.
2. $\mathcal{W}_1 \vee \mathcal{W}_2 \subseteq \mathcal{V}$ có tương đẳng phân phối. Theo @thm:jns-jonsson-lemma, mỗi thành viên bất khả quy trực tiếp con nằm trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{W}_1 \cup \mathcal{W}_2)$. Theo phần 1, $\mathsf{P}_{\mathrm{u}}(\mathcal{W}_1 \cup \mathcal{W}_2) \subseteq \mathcal{W}_1 \cup \mathcal{W}_2$, và hợp này đóng đối với $\mathsf{H}$ và $\mathsf{S}$.
3. Khẳng định thứ nhất là lập luận của @exr:jns-finitely-many-subvarieties với @thm:alc-birkhoff-subdirect. Khẳng định thứ hai suy ra từ phần 2, và bao hàm $\supseteq$ đúng vì $\mathcal{W}_k \subseteq \mathcal{W}_1 \vee \mathcal{W}_2$. Khẳng định thứ ba là rõ, vì $\mathcal{W}_1 \cap \mathcal{W}_2$ là một đa tạp.
4. Giao của hai đa tạp con là $\mathcal{W}_1 \cap \mathcal{W}_2$, và hội của chúng là $\mathcal{W}_1 \vee \mathcal{W}_2$. Theo phần 3, $\operatorname{Si}$ là đơn ánh và biến hội thành hợp, giao (của đa tạp con) thành giao (của lớp). Vậy hai vế của @eq:mdi-d1, áp dụng cho ba đa tạp con, có cùng ảnh, vì hợp và giao của các lớp thỏa mãn @eq:mdi-d1. Chúng bằng nhau theo tính đơn ánh.

Jónsson chứng minh kết quả này [@jonsson1967, Corollary 4.2, p. 116].
:::

::: solution exr:jns-two-covers
Các dàn lập thành một đa tạp có tương đẳng phân phối. Theo @prop:jns-finite-si, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(\{M_3, N_5\})$ nằm trong $\mathsf{HS}(M_3) \cup \mathsf{HS}(N_5)$. Theo @ex:jns-n5, sai khác một đẳng cấu, chúng là $\mathbf{2}$, $M_3$ và $N_5$. Theo @exr:jns-finitely-many-subvarieties, một đa tạp con là $\mathsf{V}(\mathcal{C})$, trong đó $\mathcal{C}$ là tập các dàn trong ba dàn này mà đa tạp con đó chứa. Một đa tạp con chứa $M_3$ hoặc $N_5$ thì chứa $\mathbf{2}$. Vậy $\mathcal{C}$ là một trong các tập $\varnothing$, $\{\mathbf{2}\}$, $\{\mathbf{2}, M_3\}$, $\{\mathbf{2}, N_5\}$ và $\{\mathbf{2}, M_3, N_5\}$. Chúng cho năm đa tạp của bài tập. Các đa tạp này khác nhau. Thật vậy, theo @prop:jns-finite-si, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{C})$ nằm trong $\mathsf{HS}(\mathcal{C})$. Vậy, sai khác một đẳng cấu, chúng là các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(\mathcal{C})$, khác dàn có một phần tử. Theo @ex:jns-two và @ex:jns-n5, đó chính là các thành viên của $\mathcal{C}$. Vậy năm đa tạp có năm tập các thành viên bất khả quy trực tiếp con khác nhau. Dàn cần vẽ là $\mathbf{2} \times \mathbf{2}$ thêm một phần tử nhỏ nhất mới: đa tạp tầm thường, rồi $\mathsf{V}(\mathbf{2})$, rồi $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$, rồi hội của chúng.
:::

::: solution exr:jns-m4
Cho $\theta \ne \Delta$ là một tương đẳng của $M_4$. Như trong @ex:jns-m3-simple, $\theta$ chứa $(0, 1)$, hoặc một cặp $(0, u)$, hoặc một cặp $(u, 1)$ với $u$ là một nguyên tử. Một cặp $(u, 1)$ cho $(0, v) = (u \wedge v, 1 \wedge v)$ với một nguyên tử $v \ne u$. Cho $(0, v) \in \theta$. Với mỗi nguyên tử $w \ne v$, lấy hội với $w$ ta được $(w, 1) \in \theta$, và sau đó lấy giao với mỗi nguyên tử $w' \ne w$ ta được $(0, w') \in \theta$. Vì có bốn nguyên tử, mỗi nguyên tử là một $w'$ như thế với ít nhất một $w \ne v$. Vậy $0 \mathrel{\theta} w'$ với mỗi nguyên tử $w'$, và cũng có $w \mathrel{\theta} 1$ với mỗi nguyên tử $w$. Vậy $(0, 1) \in \theta$, và $\theta = \nabla$ vì các lớp là lồi (@prop:alc-lattice-classes).

Một dàn con $S$ của $M_4$ có hai nguyên tử thì chứa $0$ và $1$. Vậy $S$ là $\{0, 1\}$ cùng với hai, ba hoặc bốn nguyên tử: một bản sao của $\mathbf{2} \times \mathbf{2}$, của $M_3$ hoặc của $M_4$. Một dàn con có nhiều nhất một nguyên tử là một xích. Các ảnh của nó là các xích, và các xích là phân phối. Các ảnh của $\mathbf{2} \times \mathbf{2}$ là phân phối, còn $M_3$ và $M_4$ là đại số đơn. Theo @ex:jns-two, các dàn phân phối bất khả quy trực tiếp con là các bản sao của $\mathbf{2}$. Cùng với @prop:jns-finite-si, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(M_4)$ là $\mathbf{2}$, $M_3$ và $M_4$.

Một đa tạp con chứa $M_4$ thì chứa dàn con $M_3$ của nó, và một đa tạp con chứa $M_3$ thì chứa $\mathbf{2}$. Theo @exr:jns-finitely-many-subvarieties, các đa tạp con là $\mathsf{V}(\varnothing)$, $\mathsf{V}(\mathbf{2})$, $\mathsf{V}(M_3)$ và $\mathsf{V}(M_4)$. Chúng khác nhau, vì các tập các thành viên bất khả quy trực tiếp con của chúng khác nhau. Vậy chúng lập thành một xích có bốn phần tử.
:::

::: solution exr:jns-m3-n5-identity
Viết $s = x \wedge (y \vee z)$, $g = x \wedge (y \vee (x \wedge z))$ và $h = x \wedge (z \vee (x \wedge y))$. Từ $x \wedge z \le z$ ta có $g \le s$, và tương tự $h \le s$. Vậy $g \vee h \le s$ trong mỗi dàn.

Bây giờ cho hai trong các phần tử $x, y, z$ so sánh được. Ta chứng minh $s \le g \vee h$ trong mỗi trường hợp.

- $x \le y$: khi đó $g = x \ge s$. Trường hợp $x \le z$ tương tự, với $h$.
- $y \le x$: khi đó $x \wedge y = y$, nên $h = x \wedge (z \vee y) = s$. Trường hợp $z \le x$ tương tự, với $g$.
- $y \le z$: khi đó $x \wedge y \le z$, nên $h = x \wedge z$, và $s = x \wedge z$. Trường hợp $z \le y$ tương tự, với $g$.

Trong $N_5$, các cặp không so sánh được chỉ là $a, c$ và $b, c$, và $a < b$. Vậy $N_5$ không có ba phần tử đôi một không so sánh được, và đồng nhất thức đúng trong $N_5$. Theo @lem:hsp-identities-preserved, nó đúng trong $\mathsf{V}(N_5)$. Trong $M_3$, với các nguyên tử $u_1, u_2, u_3$ thay cho $x, y, z$, ta được $s = u_1$ và $g = h = 0$. Vậy đồng nhất thức không đúng trong $M_3$, và $M_3 \notin \mathsf{V}(N_5)$.
:::

::: solution exr:jns-compute
Gói `examples/A14/jonsson` làm việc này bằng Go. Nó dựng một dàn từ thứ tự của dàn, rồi tính các dàn con, các tương đẳng của chúng và các thương của chúng. Nó xếp các thương vào các lớp đẳng cấu, và kiểm tra tính bất khả quy trực tiếp con của mỗi thương qua monolith của thương đó. Trên $N_5$, nó tìm được sáu thành viên của $\mathsf{HS}(N_5)$, sai khác một đẳng cấu, trong đó $\mathbf{2}$ và $N_5$ là bất khả quy trực tiếp con, như trong @fig:jns-hs. Trên $M_3$, nó tìm được $\mathbf{2}$ và $M_3$, và trên $M_4$, nó tìm được $\mathbf{2}$, $M_3$ và $M_4$. Nó cũng kiểm tra đồng nhất thức của @exr:jns-m3-n5-identity tại cả $125$ bộ ba của $N_5$. Trong $M_3$, nó tìm được bộ ba các nguyên tử tại đó đồng nhất thức không đúng.
:::

::: solution exr:jns-pixley-from-two
1. Đặt $r_1 = p(x, m(x, y, z), z)$. Khi đó $r_1(x, y, y) = p(x, y, y) = x$, $r_1(x, y, x) = p(x, x, x) = x$ và $r_1(x, x, y) = p(x, x, y) = y$. Ở đây $p(x, x, x) \approx x$ suy ra từ $p(x, x, y) \approx y$. Đặt $r_2 = m(x, p(x, y, z), z)$. Khi đó $r_2(x, y, y) = m(x, x, y) = x$, $r_2(x, y, x) = m(x, p(x, y, x), x) = x$ và $r_2(x, x, y) = m(x, y, y) = y$. Burris và Sankappanavar dùng $r_1$ [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80].
2. Gọi hạng thức là $r$. Với $z = y$: $r = (x \wedge y) \vee (x \wedge y') \vee 0 = x$. Với $z = x$: $r = x \vee 0 \vee 0 = x$. Với $y = x$: $r = (x \wedge z) \vee 0 \vee (x' \wedge z) = z$. Đây là hạng thức của Burris và Sankappanavar [@burrissankappanavar1981, Chapter II, §12, Examples, p. 80].
:::

::: solution exr:jns-ring-crt
$a_1 - a_2 = -x = 2 - (x + 2) \in I_1 + I_2$, và $a_2 - a_3 = x \in I_2 + I_3$, và $a_1 - a_3 = 0$.

Giả sử $b - a_i \in I_i$ với mọi $i$. Khi đó $b \in (2) \cap (x)$, nên mọi hệ số của $b$ đều chẵn và hệ số tự do của nó là $0$. Phép chia cho đa thức đơn khởi $x + 2$ chứng tỏ rằng $g \in (x + 2)$ khi và chỉ khi $g(-2) = 0$. Vậy $b(-2) = -2$. Nhưng $b = \sum_{k \ge 1} 2 c_k x^k$, nên $b(-2)$ chia hết cho $4$. Đây là một mâu thuẫn.

Theo @prop:jns-crt, $\mathbb{Z}[x]$ không là số học. Các vành có tương đẳng giao hoán, nên $\operatorname{Con} \mathbb{Z}[x]$ không phân phối. Chứng minh của @prop:jns-crt chỉ ra các iđêan: $(x) \cap ((2) + (x + 2)) = (x) \cap (2, x) = (x)$. Nhưng $(x) \cap (2) = (2x)$ và $(x) \cap (x + 2) = (x^2 + 2x)$. Tổng của chúng là $(2x, x^2 + 2x) = (2x, x^2)$. Tổng này không chứa $x$, vì hệ số của $x$ trong mỗi phần tử của nó là chẵn.
:::

::: solution exr:jns-majority-nu
1. Với $n = 2$, @eq:jns-jonsson-identities cho $t_1(x, y, x) \approx x$. Với $i = 0$, nó cho $x \approx t_1(x, x, y)$. Với $i = 1$, nó cho $t_1(x, y, y) \approx t_2(x, y, y) = y$. Đổi chỗ $x$ và $y$ trong đồng nhất thức cuối: $t_1(y, x, x) \approx x$. Đây là ba đồng nhất thức của @eq:jns-majority, nên $t_1$ là một hạng thức đa số.
2. $t_0 = u_k = t(x, \dots, x) \approx x$ và $t_{2k} = u_0 = t(z, \dots, z) \approx z$. Với $z = x$, mỗi $u_j$ trở thành $t(x, \dots, x)$ và mỗi $v_j$ trở thành một hạng thức có một $y$ giữa các $x$. Vậy $t_i(x, y, x) \approx x$ theo @eq:jns-nu. Với các bước chẵn,
$$ t_{2i}(x, x, y) = t(\underbrace{x, \dots, x}_{k-i}, \underbrace{y, \dots, y}_{i}) = t_{2i+1}(x, x, y) , $$
vì $v_{k-1-i}$ có $x$ ở $k - 1 - i$ vị trí đầu tiên, và biến $y$ của nó ở vị trí $k - i$ trở thành $x$. Với các bước lẻ,
$$ t_{2i+1}(x, y, y) = t(\underbrace{x, \dots, x}_{k-1-i}, \underbrace{y, \dots, y}_{i+1}) = u_{k-1-i}(x, y, y) = t_{2i+2}(x, y, y) . $$
:::

::: solution exr:jns-nu-not-majority
1. Nếu cả bốn đối số đều bằng $a$ thì $f = a$, vì bốn số $1$ cho $1$ và bốn số $0$ cho $0$. Với ba đối số $1$ và một đối số $0$, ít nhất hai đối số bằng $1$, nên $f = 1$. Với ba đối số $0$ và một đối số $1$, nhiều nhất một đối số bằng $1$, nên $f = 0$. Vậy $f$ thỏa mãn @eq:jns-nu, và $\mathsf{V}(A)$ có tương đẳng phân phối theo @prop:jns-nu-cd.
2. Cho $r_1, \dots, r_4 \in R$. Mỗi $r_j$ có một tọa độ bằng $1$. Với mỗi $j$, chọn một tọa độ như thế. Ta thực hiện bốn lựa chọn trong ba tọa độ, nên có một tọa độ $i$ được chọn hai lần. Khi đó ít nhất hai trong các giá trị $r_1(i), \dots, r_4(i)$ bằng $1$, nên $f(r_1, \dots, r_4)$ có $1$ ở vị trí $i$, và nằm trong $R$.
3. Trong ba phần tử bất kỳ của $\{0, 1\}$ có hai phần tử bằng nhau, nên một phép toán đa số phải nhận giá trị chung đó ở mọi điểm. Vậy chỉ có đúng một phép toán đa số. Nó biến các cột $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$ của $R$ thành $(0, 0, 0) \notin R$. Một hạng thức đa số $m$ sẽ làm cho $m^A$ là phép toán này. Nhưng $m^{A^3}$ ánh xạ $R^3$ vào $R$, theo @prop:hsp-term-preserved (3) và (4). Vậy không có hạng thức đa số nào.
:::

::: solution exr:jns-zp-primal
Theo @thm:rcrt-interpolation với $p$ điểm của $\mathbb{Z}/p$, có một đa thức $l_a$ sao cho $l_a(a) = 1$ và $l_a(b) = 0$ với $b \ne a$. Với $n = 1$, $f = \sum_a f(a) \, l_a$. Với $n \ge 2$, đặt $f_a(x_1, \dots, x_{n-1}) = f(x_1, \dots, x_{n-1}, a)$. Theo giả thiết quy nạp, mỗi $f_a$ là một hàm đa thức, và
$$ f(x_1, \dots, x_n) = \sum_{a \in \mathbb{Z}/p} l_a(x_n) \, f_a(x_1, \dots, x_{n-1}) . $$
Mỗi hệ số $c \in \mathbb{Z}/p$ là hạng thức $1 + \dots + 1$ hoặc $0$. Vậy mỗi hàm đa thức là một phép toán hạng thức, và $\mathbb{Z}/p$ là nguyên thủy.
:::

::: solution exr:jns-lattice-two-clone
1. Các phép chiếu là đơn điệu và thỏa mãn $f(a, \dots, a) = a$. Cả hai tính chất truyền từ $g$ và $h$ sang $g \wedge h$ và $g \vee h$, vì $\wedge$ và $\vee$ là đơn điệu và lũy đẳng. Quy nạp theo hạng thức cho khẳng định.
2. Cho $T = \{ a : f(a) = 1 \}$. Tập này chứa $(1, \dots, 1)$. Với $a \in T$, tập $\{ i : a(i) = 1 \}$ khác rỗng, vì $f(0, \dots, 0) = 0$. Đặt
$$ g = \bigvee_{a \in T} \ \bigwedge_{a(i) = 1} x_i . $$
Nếu $f(b) = 1$ thì số hạng của hội ứng với $a = b$ bằng $1$ tại $b$. Nếu $f(b) = 0$ và $a \in T$ thì $a \not\le b$, vì $f$ đơn điệu. Vậy có một $i$ với $a(i) = 1$ và $b(i) = 0$, và số hạng của hội ứng với $a$ bằng $0$ tại $b$. Vậy $g^{\mathbf{2}} = f$.
3. Theo phần 1 và phần 2, các phép toán hạng thức ba ngôi là các $f$ đơn điệu với $f(0, 0, 0) = 0$ và $f(1, 1, 1) = 1$. Tập các điểm cực tiểu có giá trị $1$, một phản xích của $\{0, 1\}^3$, xác định một $f$ đơn điệu. Số phản xích của các tập con của $\{1, 2, 3\}$ là $1 + 8 + 9 + 2 = 20$, theo cỡ $0$, $1$, $2$ và $3$. Bỏ phản xích rỗng, ứng với hằng $0$, và $\{\varnothing\}$, ứng với hằng $1$. Còn lại $18$.
4. Các giá trị thay đổi so với $a \wedge b$ nằm tại $(0, 2)$ và $(2, 0)$, từ $0$ thành $1$. Các điểm dưới $(0, 2)$ là $(0, 0)$ và $(0, 1)$, có giá trị $0$. Các điểm trên là $(1, 2)$ và $(2, 2)$, có giá trị $1$ và $2$. Điều tương tự đúng tại $(2, 0)$, nên $f$ đơn điệu. Không điểm nào của đường chéo thay đổi, nên $f(a, a) = a \wedge a = a$. Tập $S = \{(0, 0), (2, 1)\}$ là một dàn con của $\{0, 1, 2\}^2$, vì nó là một xích. Nhưng $f((0, 0), (2, 1)) = (f(0, 2), f(0, 1)) = (1, 0) \notin S$. Theo @prop:hsp-term-preserved (3) và (4), một phép toán hạng thức bảo toàn $S$, nên $f$ không là phép toán hạng thức.
:::

::: solution exr:jns-majority-count
1. Theo @exr:jns-lattice-two-clone (1), $f$ đơn điệu. Từ $x \wedge y \le x$, $x \wedge y \le y$ và luật đa số, ta được
   $$ x \wedge y = f(x \wedge y, x \wedge y, z) \le f(x, y, z) . $$
   Tương tự, $x \wedge z = f(x \wedge z, y, x \wedge z) \le f(x, y, z)$ và $y \wedge z = f(x, y \wedge z, y \wedge z) \le f(x, y, z)$. Vậy $m \le f$. Lập luận đối ngẫu, với $x \vee y$, $x \vee z$ và $y \vee z$, cho $f \le m'$.
2. Theo @exr:mdi-median, $m = m'$ trong một dàn phân phối, nên mỗi phép toán hạng thức đa số là $m$. Trung vị là một phép toán như thế, theo @prop:jns-majority-cd. Vậy có đúng một phép toán như thế.
3. Tại một điểm có hai đối số bằng nhau, mỗi phép toán đa số nhận giá trị được lặp lại. Bây giờ cho $a, b, c \in M_3$ đôi một khác nhau. Nếu $a = 0$ thì $m(0, b, c) = b \wedge c$ và $m'(0, b, c) = b \wedge c \wedge (b \vee c) = b \wedge c$. Nếu $a = 1$ thì $m(1, b, c) = b \vee c = m'(1, b, c)$. Theo tính đối xứng, điều tương tự đúng khi $b$ hoặc $c$ bằng $0$ hoặc $1$. Các điểm còn lại là $6$ thứ tự sắp xếp của các nguyên tử $u, v, w$, tại đó $m = 0$ và $m' = 1$. Vậy theo phần 1, mỗi phép toán hạng thức đa số $f$ trùng với $m$ ngoài sáu điểm này.

   Mỗi hoán vị $\sigma$ của các nguyên tử, với $\sigma(0) = 0$ và $\sigma(1) = 1$, là một tự đẳng cấu của $M_3$. Theo @prop:hsp-term-preserved (1), $f(\sigma a, \sigma b, \sigma c) = \sigma f(a, b, c)$. Mỗi thứ tự sắp xếp của các nguyên tử là $(\sigma u, \sigma v, \sigma w)$ với đúng một $\sigma$. Vậy giá trị $e = f(u, v, w)$ xác định $f$, và có nhiều nhất $5$ phép toán hạng thức đa số. Cả năm giá trị của $e$ đều xảy ra. Trung vị cho $e = 0$, và $m'$ cho $e = 1$. Các hạng thức $m \vee (x \wedge m')$, $m \vee (y \wedge m')$ và $m \vee (z \wedge m')$ cho $e = u$, $e = v$ và $e = w$. Chúng là các hạng thức đa số. Tại một điểm có giá trị lặp lại $s$, ta có $m = m' = s$. Vậy tại đó mỗi hạng thức này nhận giá trị $s \vee (t \wedge s) = s$, với $t$ là giá trị của biến của nó. Vậy $M_3$ có đúng $5$ phép toán hạng thức đa số.

4. Phần 3 đã chứng minh, trong mỗi dàn, rằng $m = m'$ tại các điểm có một đối số bằng $0$ hoặc $1$, hoặc có hai đối số bằng nhau. Trong $N_5$, các điểm còn lại là $6$ thứ tự sắp xếp của $a, b, c$. Tại đó $m = a$ và $m' = b$, như trong @exr:jns-median-majority. Theo phần 1, một phép toán hạng thức đa số trùng với $m$ ngoài sáu điểm này. Tại mỗi điểm đó, nó nhận một giá trị trong $\{a, b\}$. Vậy có nhiều nhất $2^6 = 64$ phép toán như thế.

   Cho $q = x \wedge m' \wedge (y \vee (x \wedge z))$ và $g = m \vee q$. Tại một điểm có giá trị lặp lại $s$, ta có $m = m' = s$ và $q \le m'$, nên $g = s$. Vậy $g$ là một hạng thức đa số. Tại sáu thứ tự sắp xếp, $q = x \wedge b \wedge (y \vee (x \wedge z))$. Nếu $x = c$ thì $q \le c \wedge b = 0$. Nếu $x = a$ thì $q \le a$. Tại $(b, a, c)$ ta được $q = b \wedge (a \vee 0) = a$. Tại $(b, c, a)$ ta được $q = b \wedge (c \vee a) = b$. Vậy $g$ nhận giá trị $b$ tại $(b, c, a)$ và giá trị $a$ tại năm thứ tự sắp xếp còn lại.

   Một hoán vị các biến của $g$ lại cho một hạng thức đa số, và nó dời điểm có giá trị $b$. Vậy với mỗi thứ tự sắp xếp $\tau$ có một hạng thức đa số $g_\tau$ nhận giá trị $b$ chỉ tại $\tau$. Với một tập $T$ các thứ tự sắp xếp, cho $g_T$ là hội của $m$ và của các $g_\tau$ với $\tau \in T$. Nó là một hạng thức đa số, nhận giá trị $b$ đúng trên $T$. Vậy cả $64$ lựa chọn đều xảy ra.

5. Một dàn có $n \ge 2$ phần tử có một phần tử nhỏ nhất, một phần tử lớn nhất, và $n - 2$ phần tử nằm giữa chúng. Sai khác một đẳng cấu, các tập sắp thứ tự có nhiều nhất ba phần tử là chín tập sau. Có tập rỗng, tập một điểm, xích và phản xích hai điểm, và năm tập có ba điểm. Trong năm tập này có xích và phản xích. Ba tập còn lại là một xích hai điểm cùng với một điểm nữa, một điểm nằm dưới hai điểm, và hai điểm nằm dưới một điểm. Thêm một phần tử nhỏ nhất và một phần tử lớn nhất vào mỗi tập, ta được một dàn. Vậy có $10$ dàn có nhiều nhất năm phần tử. Đó là các xích có từ $1$ đến $5$ phần tử, $\mathbf{2} \times \mathbf{2}$, $M_3$ và $N_5$. Hai dàn còn lại là $\mathbf{2} \times \mathbf{2}$ thêm một phần tử nhỏ nhất mới và $\mathbf{2} \times \mathbf{2}$ thêm một phần tử lớn nhất mới.

   Tám dàn kia không có dàn con nào đẳng cấu với $M_3$ hoặc với $N_5$, vì một dàn con như thế có năm phần tử. Vậy chúng là phân phối theo @thm:mdi-birkhoff-criterion, và theo phần 2 mỗi dàn có đúng một phép toán hạng thức đa số. Dàn $M_3$ có $5$, và $N_5$ có $64$. Phép thử `TestMajorityCount` trong `examples/A14/jonsson` tính các phép toán hạng thức ba ngôi của mười dàn, và nó tìm được đúng các số này.
:::

::: solution exr:jns-lean
Trong mỗi trường hợp, `le_antisymm` tách đẳng thức thành hai bất đẳng thức. Các bổ đề `sup_le`, `inf_le_left` và `inf_le_right` cho bất đẳng thức thứ nhất, và `le_sup_of_le_left`, `le_sup_of_le_right` và `le_inf` cho bất đẳng thức thứ hai.

```lean
import Mathlib.Order.Lattice

/-- The median term of lattices. -/
def median {α : Type*} [Lattice α] (x y z : α) : α := (x ⊓ y) ⊔ (y ⊓ z) ⊔ (z ⊓ x)

example {α : Type*} [Lattice α] (x y : α) : median x x y = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_left inf_le_left) inf_le_right
  · exact le_sup_of_le_left (le_sup_of_le_left (le_inf le_rfl le_rfl))

example {α : Type*} [Lattice α] (x y : α) : median x y x = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_left inf_le_right) inf_le_left
  · exact le_sup_of_le_right (le_inf le_rfl le_rfl)

example {α : Type*} [Lattice α] (x y : α) : median y x x = x := by
  unfold median
  apply le_antisymm
  · exact sup_le (sup_le inf_le_right inf_le_left) inf_le_left
  · exact le_sup_of_le_left (le_sup_of_le_right (le_inf le_rfl le_rfl))
```
:::
