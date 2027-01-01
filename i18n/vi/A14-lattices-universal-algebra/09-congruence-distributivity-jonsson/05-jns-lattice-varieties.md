---
title: "Các đa tạp dàn"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/05-jns-lattice-varieties.md
source_hash: "967da1f9"
translator: agent
reviewed_by: ""
---

Các dàn lập thành một đa tạp có tương đẳng phân phối, theo @prop:jns-majority-cd. Vậy @prop:jns-finite-si áp dụng được cho mỗi đa tạp $\mathsf{V}(L)$ sinh bởi một dàn hữu hạn $L$. Mục này dùng nó để chứng minh khẳng định của @sec:jns-opening. Khẳng định đó là: $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ là hai đa tạp duy nhất phủ $\mathsf{V}(\mathbf{2})$ trong số các đa tạp dàn. Một *đa tạp dàn* là một đa tạp của ngôn ngữ $(\vee, \wedge)$ mà mọi thành viên của nó đều là dàn.

::: lemma lem:jns-distributive-variety (Đa tạp các dàn phân phối) {lean="none: Mathlib has the class DistribLattice at commit fc4f59e577f, and this book found no statement in this form; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Lớp các dàn phân phối là đa tạp $\mathsf{V}(\mathbf{2})$.
:::

::: proof
Cho $\mathcal{D}$ là lớp các dàn phân phối. Nó là lớp các mô hình của các đồng nhất thức dàn và @eq:mdi-d1, nên nó là một đa tạp theo @lem:hsp-identities-preserved. Vì $\mathbf{2} \in \mathcal{D}$, ta được $\mathsf{V}(\mathbf{2}) \subseteq \mathcal{D}$.

Ngược lại, cho $L \in \mathcal{D}$, và đặt $S = \operatorname{PF}(L)$. Theo @thm:mdi-representation, $\sigma$ nhúng $L$ vào tập lũy thừa $\mathcal{P}(S)$, với phép hợp và phép giao là hội và giao. Ánh xạ biến $Y \subseteq S$ thành hàm đặc trưng của nó là một đẳng cấu dàn từ $\mathcal{P}(S)$ lên tích $\mathbf{2}^S$. Thật vậy, hàm đặc trưng của $Y \cup Y'$ là hội theo từng tọa độ, và hàm đặc trưng của $Y \cap Y'$ là giao theo từng tọa độ. Vậy $L \in \mathsf{ISP}(\mathbf{2}) \subseteq \mathsf{V}(\mathbf{2})$. Với $S = \varnothing$, tích là tích rỗng, và @def:hsp-operators cho phép điều đó.
:::

Luật môđula cũng là một đồng nhất thức. Xét
$$ (x \wedge z) \vee (y \wedge z) \approx ((x \wedge z) \vee y) \wedge z . $$ {#eq:jns-modular-identity}
Cho $L$ môđula, và cho $x, y, z \in L$. Áp dụng @def:mdi-modular cho $x \wedge z \le z$; điều này cho @eq:jns-modular-identity. Ngược lại, cho $L$ thỏa mãn @eq:jns-modular-identity, và cho $x \le z$. Khi đó $x \wedge z = x$, và đồng nhất thức trở thành luật môđula. Vậy các dàn môđula lập thành một đa tạp, cũng theo @lem:hsp-identities-preserved. Hình thoi $M_3$ môđula và $N_5$ không môđula (@fig:mdi-n5-m3). Do đó $\mathsf{V}(M_3)$ gồm các dàn môđula, và $N_5 \notin \mathsf{V}(M_3)$.

Để tìm các thành viên bất khả quy trực tiếp con của $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$, ta cần các tương đẳng của $M_3$ và $N_5$. Ta dùng các tên trong @ex:alc-n5-congruences: $N_5$ có $0 < a < b < 1$ và $c$, và các tương đẳng của nó là $\Delta$, $\alpha$, $\beta$, $\gamma$ và $\nabla$.

::: example ex:jns-m3-simple (Hình thoi là đại số đơn)
Cho $\theta \ne \Delta$ là một tương đẳng của $M_3$. Theo @prop:alc-lattice-classes, $\theta$ chứa một cặp $x < y$. Mỗi cặp như thế là $(0, 1)$, một cặp $(0, u)$, hoặc một cặp $(u, 1)$, với $u$ là một nguyên tử. Nếu $(u, 1) \in \theta$ và $v \ne u$ là một nguyên tử khác, thì lấy giao với $v$ cho $(0, v) \in \theta$. Vậy cho $(0, v) \in \theta$ với một nguyên tử $v$, và cho $u$ và $w$ là hai nguyên tử còn lại. Lấy hội với $u$ cho $(u, 1) \in \theta$. Lấy giao của cặp này với $w$ cho $(0, w) \in \theta$, và lấy hội của $(0, w)$ với $v$ cho $(v, 1) \in \theta$. Vậy $0 \mathrel{\theta} v \mathrel{\theta} 1$. Cuối cùng, với mỗi $x \in M_3$, lấy giao của cặp $(0, 1)$ với $x$ cho $(0 \wedge x, 1 \wedge x) = (0, x) \in \theta$. Vậy mọi phần tử của $M_3$ nằm trong lớp của $0$, và $\theta = \nabla$. Vậy $\operatorname{Con} M_3 = \{\Delta, \nabla\}$, như @exr:alc-m3 yêu cầu.
:::

::: example ex:jns-n5 (Các thành viên bất khả quy trực tiếp con của hai đa tạp)
Ta tìm các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(N_5)$ và của $\mathsf{HS}(M_3)$. Mỗi dàn con thực sự của $N_5$ hoặc của $M_3$ có nhiều nhất bốn phần tử. Vậy nó không có dàn con nào đẳng cấu với $M_3$ hoặc $N_5$, và nó phân phối theo @thm:mdi-birkhoff-criterion. Các ảnh đồng cấu của nó cũng phân phối, theo @lem:jns-distributive-variety. Theo @ex:jns-two, các ảnh bất khả quy trực tiếp con trong số đó đẳng cấu với $\mathbf{2}$.

Sai khác một đẳng cấu, các ảnh đồng cấu của chính $N_5$ là các đại số thương theo năm tương đẳng của nó. Đó là $N_5/\Delta \cong N_5$, rồi $N_5/\alpha \cong \mathbf{2} \times \mathbf{2}$, rồi $N_5/\beta \cong N_5/\gamma \cong \mathbf{2}$, và một dàn có một phần tử. Dàn $\mathbf{2} \times \mathbf{2}$ không bất khả quy trực tiếp con, vì hai phép chiếu của nó có các hạt nhân có giao là $\Delta$. Một đại số có một phần tử không bất khả quy trực tiếp con theo @def:alc-si. Cuối cùng, $N_5$ bất khả quy trực tiếp con với monolith $\alpha$.

Các ảnh đồng cấu của $M_3$ là $M_3$ và một dàn có một phần tử, theo @ex:jns-m3-simple. Một đại số đơn thì bất khả quy trực tiếp con. Ngoài ra $\mathbf{2}$ là một dàn con của cả hai dàn. Vậy, sai khác một đẳng cấu, các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(N_5)$ là $\mathbf{2}$ và $N_5$, và các thành viên bất khả quy trực tiếp con của $\mathsf{HS}(M_3)$ là $\mathbf{2}$ và $M_3$. @fig:jns-hs cho thấy trường hợp của $N_5$.
:::

::: figure fig:jns-hs {fig=a14-jns-hs width=0.9}
Sáu thành viên của $\mathsf{HS}(N_5)$, sai khác một đẳng cấu: các xích có từ một đến bốn phần tử, hình vuông $\mathbf{2} \times \mathbf{2}$, và $N_5$. Màu đánh dấu các thành viên bất khả quy trực tiếp con, là $\mathbf{2}$ và $N_5$.
:::

Theo @prop:jns-finite-si, mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(N_5)$ đẳng cấu với $\mathbf{2}$ hoặc với $N_5$. Mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(M_3)$ đẳng cấu với $\mathbf{2}$ hoặc với $M_3$.

::: proposition prop:jns-covers (Các đa tạp phủ đa tạp các dàn phân phối) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
1. Các đa tạp $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ khác nhau, và mỗi đa tạp phủ $\mathsf{V}(\mathbf{2})$ trong dàn các đa tạp dàn.
2. Mỗi đa tạp dàn chứa một dàn không phân phối thì chứa $\mathsf{V}(M_3)$ hoặc $\mathsf{V}(N_5)$.

Do đó $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ là hai đa tạp duy nhất phủ $\mathsf{V}(\mathbf{2})$ trong số các đa tạp dàn.
:::

::: proof
(1) Hai đa tạp khác nhau, vì $N_5 \notin \mathsf{V}(M_3)$. Thật vậy, $N_5$ bất khả quy trực tiếp con theo @ex:jns-n5, và nó không đẳng cấu với $\mathbf{2}$, cũng không đẳng cấu với $M_3$. Cả hai đa tạp đều chứa $\mathsf{V}(\mathbf{2})$, vì $\mathbf{2}$ là một dàn con của $M_3$ và của $N_5$. Không đa tạp nào bằng đa tạp đó, theo @lem:jns-distributive-variety, vì $M_3$ và $N_5$ không phân phối.

Cho $\mathcal{W}$ là một đa tạp với $\mathsf{V}(\mathbf{2}) \subseteq \mathcal{W} \subseteq \mathsf{V}(N_5)$. Nếu $N_5 \in \mathcal{W}$, thì $\mathcal{W} = \mathsf{V}(N_5)$. Giả sử $N_5 \notin \mathcal{W}$, và cho $L \in \mathcal{W}$. Theo @thm:alc-birkhoff-subdirect, $L$ đẳng cấu với một tích trực tiếp con của các đại số thương bất khả quy trực tiếp con của $L$. Các đại số thương này nằm trong $\mathcal{W} \subseteq \mathsf{V}(N_5)$. Không đại số thương nào đẳng cấu với $N_5$, vì một đa tạp chứa mỗi bản sao đẳng cấu của các thành viên của nó. Vậy chúng đẳng cấu với $\mathbf{2}$, và $L \in \mathsf{ISP}(\mathbf{2}) \subseteq \mathsf{V}(\mathbf{2})$. Do đó $\mathcal{W} = \mathsf{V}(\mathbf{2})$. Cùng lập luận đó, với $M_3$ thay cho $N_5$, đúng cho $\mathsf{V}(M_3)$.

(2) Cho $\mathcal{W}$ là một đa tạp dàn, và cho $L \in \mathcal{W}$ là một dàn không phân phối. Theo @thm:mdi-birkhoff-criterion, $L$ có một dàn con đẳng cấu với $M_3$ hoặc với $N_5$. Dàn con này nằm trong $\mathcal{W}$, nên $\mathcal{W}$ chứa $\mathsf{V}(M_3)$ hoặc $\mathsf{V}(N_5)$.

Với câu cuối, cho $\mathcal{W}$ phủ $\mathsf{V}(\mathbf{2})$. Khi đó $\mathcal{W}$ có một thành viên không phân phối, theo @lem:jns-distributive-variety. Theo (2), $\mathcal{W}$ chứa $\mathcal{W}' = \mathsf{V}(M_3)$ hoặc $\mathcal{W}' = \mathsf{V}(N_5)$. Khi đó $\mathsf{V}(\mathbf{2}) \subsetneq \mathcal{W}' \subseteq \mathcal{W}$ theo (1), nên $\mathcal{W} = \mathcal{W}'$, vì $\mathcal{W}$ phủ $\mathsf{V}(\mathbf{2})$.
:::

Vậy đáy của dàn các đa tạp dàn là hình vẽ của @fig:jns-opening. Chỉ có $\mathsf{V}(\mathbf{2})$ phủ đa tạp tầm thường, và chỉ có $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ phủ $\mathsf{V}(\mathbf{2})$. Không đa tạp nào trong hai đa tạp này chứa đa tạp kia. Thật vậy, $M_3$ là đại số đơn theo @ex:jns-m3-simple, nên nó bất khả quy trực tiếp con. Theo bổ đề Jónsson dưới dạng của @prop:jns-finite-si, các thành viên bất khả quy trực tiếp con của $\mathsf{V}(N_5)$ nằm trong $\mathsf{HS}(N_5)$. Theo @ex:jns-n5, chúng đẳng cấu với $\mathbf{2}$ hoặc với $N_5$, nên $M_3 \notin \mathsf{V}(N_5)$. Tương tự, $N_5 \notin \mathsf{V}(M_3)$. @exr:jns-two-covers tìm các đa tạp nằm giữa $\mathsf{V}(\mathbf{2})$ và $\mathsf{V}(\{M_3, N_5\})$, và @exr:jns-m4 xét dàn $M_4$ có bốn nguyên tử.

Chứng minh cho thấy có một đồng nhất thức đúng trong $N_5$ và không đúng trong $M_3$, nhưng nó không viết ra đồng nhất thức nào. @exr:jns-m3-n5-identity yêu cầu tìm một đồng nhất thức như thế. Bài báo năm 1967 của Jónsson cũng chứng minh rằng các đa tạp chứa trong một đa tạp có tương đẳng phân phối lập thành một dàn phân phối [@jonsson1967, Corollary 4.2, p. 116].

::: check chk:jns-lattice-varieties

1. Vì sao $M_3 \notin \mathsf{V}(N_5)$? Hãy dùng các thành viên bất khả quy trực tiếp con của $\mathsf{V}(N_5)$.
2. Xích $\mathbf{3}$ có nằm trong $\mathsf{V}(\mathbf{2})$ không? Nó có bất khả quy trực tiếp con không?
:::
