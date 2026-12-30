---
title: "Tích trực tiếp con"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/08-alc-subdirect.md
source_hash: "0b7cb6c4"
translator: agent
reviewed_by: ""
---

Vành $\mathbb{Z}$ không phải là một tích hữu ích của các vành nhỏ hơn, nhưng nó nằm bên trong tích của các trường $\mathbb{Z}/p$. Các số dư của nó theo mọi số nguyên tố xác định mỗi số nguyên. Một phép nhúng như thế là một tích trực tiếp con.

::: definition def:alc-subdirect (Tích trực tiếp con) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Một đại số con $A$ của $\prod_{i \in I} A_i$ là một **tích trực tiếp con của các đại số** khi $\pi_i(A) = A_i$ với mỗi $i$. Ta viết $A \leq_{\mathrm{sd}} \prod_{i \in I} A_i$. Một phép nhúng $h \colon A \to \prod_{i \in I} A_i$ là *trực tiếp con* khi $h(A)$ là một tích trực tiếp con.
:::

::: lemma lem:alc-subdirect-congruences (Phép nhúng trực tiếp con và tương đẳng) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $A$ là một đại số.

1. Cho $\theta_i \in \operatorname{Con} A$ với $i \in I$, thỏa mãn $\bigcap_{i \in I} \theta_i = \Delta_A$. Khi đó $h(a) = (a/\theta_i)_{i \in I}$ là một phép nhúng trực tiếp con của $A$ vào $\prod_{i \in I} A/\theta_i$.
2. Cho $h \colon A \to \prod_{i \in I} A_i$ là một phép nhúng trực tiếp con, và đặt $\theta_i = \ker(\pi_i \circ h)$. Khi đó $\bigcap_{i \in I} \theta_i = \Delta_A$ và $A/\theta_i \cong A_i$.
:::

::: proof
(1) Theo @prop:alc-product-universal, $h$ là một đồng cấu có hạt nhân $\bigcap \theta_i = \Delta_A$, nên nó là một phép nhúng. Ngoài ra $\pi_i \circ h = \nu_{\theta_i}$ là toàn ánh. (2) Hạt nhân của $h$ là $\bigcap \theta_i$ theo @prop:alc-product-universal, và nó là $\Delta_A$ vì $h$ là đơn ánh. Mỗi $\pi_i \circ h$ là toàn ánh, nên @thm:alc-isomorphism (1) cho $A/\theta_i \cong A_i$.
:::

Với $I = \varnothing$, giao của họ rỗng các tương đẳng là $\nabla_A$. Vậy bổ đề nói rằng chỉ một đại số có một phần tử mới là tích trực tiếp con của họ rỗng các đại số.

::: example ex:alc-z-subdirect (Các số nguyên bên trong tích của các Z/p)
Với mỗi số nguyên tố $p$, cho $\theta_p$ là tương đẳng $a \equiv b \pmod p$ của vành $\mathbb{Z}$. Nếu $a \mathrel{\theta_p} b$ với mọi $p$, thì $a - b$ chia hết cho mọi số nguyên tố, nên $a = b$. Theo @lem:alc-subdirect-congruences, $n \mapsto (n \bmod p)_p$ là một phép nhúng trực tiếp con $\mathbb{Z} \leq_{\mathrm{sd}} \prod_p \mathbb{Z}/p$. Không một nhân tử $\mathbb{Z}/p$ riêng lẻ nào là một bản sao của $\mathbb{Z}$ (@fig:alc-subdirect).
:::

::: figure fig:alc-subdirect {fig=a14-alc-subdirect width=0.8}
Vành $\mathbb{Z}$ bên trong $\mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/5 \times \mathbb{Z}/7 \times \cdots$. Mỗi cột liệt kê các số dư theo một số nguyên tố. Các số nguyên $4$ và $9$ là các sợi đi qua các cột, và chúng khác nhau ở mọi cột trừ cột của $5$.
:::

::: definition def:alc-si (Đại số bất khả quy trực tiếp con và đại số đơn) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Một đại số $A$ có nhiều hơn một phần tử là **bất khả quy trực tiếp con** khi với mỗi phép nhúng trực tiếp con $h \colon A \to \prod_{i \in I} A_i$, có ít nhất một $\pi_i \circ h$ là đẳng cấu. Một đại số $A$ có nhiều hơn một phần tử là một **đại số đơn** khi $\operatorname{Con} A = \{\Delta_A, \nabla_A\}$.
:::

Burris và Sankappanavar coi các đại số có một phần tử là bất khả quy trực tiếp con [@burrissankappanavar1981, Chapter II, proof of Theorem 8.6, p. 59]. Họ cũng coi chúng là đơn [@burrissankappanavar1981, Chapter II, Definition 8.8, p. 59]. Sách này không làm như vậy trong cả hai trường hợp. Theo @prop:alc-rings-ideals, một vành là đơn khi và chỉ khi $0 \ne 1$ và các iđêan duy nhất của nó là $\{0\}$ và $R$.

::: proposition prop:alc-si-monolith (Tương đẳng tối tiểu) {lean="none: the tie waits for Math3/A14/Ch06Congruences.lean"}
Một đại số $A$ có nhiều hơn một phần tử là bất khả quy trực tiếp con khi và chỉ khi $\operatorname{Con} A \setminus \{\Delta_A\}$ có một phần tử nhỏ nhất $\mu$, là **tương đẳng tối tiểu** của $A$. Khi đó $\mu = \operatorname{Cg}(a, b)$ với mỗi cặp $(a, b) \in \mu$ thỏa mãn $a \ne b$.
:::

::: proof
Cho $\mu$ tồn tại, và cho $h$ là một phép nhúng trực tiếp con với $\theta_i = \ker(\pi_i \circ h)$. Khi đó $\bigcap \theta_i = \Delta_A$ theo @lem:alc-subdirect-congruences. Nếu không có $\theta_i$ nào là $\Delta_A$, thì mỗi tương đẳng đó chứa $\mu$, và giao của chúng cũng vậy. Vậy có ít nhất một $\pi_i \circ h$ là đơn ánh. Nó là toàn ánh, nên nó là một đẳng cấu.

Bây giờ cho $\operatorname{Con} A \setminus \{\Delta_A\}$ không có phần tử nhỏ nhất. Tập này khác rỗng, vì $\nabla_A \ne \Delta_A$. Ta khẳng định rằng giao của nó là $\Delta_A$. Nếu không, giao đó chứa một cặp $(a, b)$ với $a \ne b$. Khi đó $\operatorname{Cg}(a, b) \ne \Delta_A$ nằm trong mỗi tương đẳng của tập, nên nó sẽ là phần tử nhỏ nhất. Áp dụng @lem:alc-subdirect-congruences (1) cho mọi $\theta \ne \Delta_A$. Trong phép nhúng nhận được, mỗi $\pi_\theta \circ h = \nu_\theta$ đều không phải là đơn ánh. Vậy $A$ không bất khả quy trực tiếp con.

Cuối cùng, cho $(a, b) \in \mu$ với $a \ne b$. Khi đó $\operatorname{Cg}(a, b) \subseteq \mu$, và $\operatorname{Cg}(a, b) \ne \Delta_A$ cho $\mu \subseteq \operatorname{Cg}(a, b)$.
:::

Một đại số đơn là bất khả quy trực tiếp con, với tương đẳng tối tiểu $\nabla_A$. Dàn $N_5$ là bất khả quy trực tiếp con với tương đẳng tối tiểu $\alpha$, theo @ex:alc-n5-congruences. Xích $\mathbf{3}$ thì không: giao của hai tương đẳng có hai lớp của nó là $\Delta$. Thật vậy, $0 \mapsto (0, 0)$, $1 \mapsto (1, 0)$, $2 \mapsto (1, 1)$ là một phép nhúng trực tiếp con của $\mathbf{3}$ vào $\mathbf{2} \times \mathbf{2}$. Vành $\mathbb{Z}$ cũng không bất khả quy trực tiếp con. Một tương đẳng tối tiểu sẽ nằm trong mỗi $\theta_p$ của @ex:alc-z-subdirect, và do đó nằm trong $\Delta$.

::: theorem thm:alc-birkhoff-subdirect (Định lý biểu diễn trực tiếp con của Birkhoff) {lean="none: Mathlib has no form of this theorem at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Mỗi đại số $A$ đẳng cấu với một tích trực tiếp con của các đại số bất khả quy trực tiếp con, mỗi đại số đó là một đại số thương của $A$.
:::

Chứng minh của **định lý biểu diễn trực tiếp con của Birkhoff** dùng, với mỗi cặp $a \ne b$, một tương đẳng $\theta_{a, b}$ tối đại trong các tương đẳng không chứa $(a, b)$.

::: proof
Nếu $A$ có một phần tử, thì nó là tích của họ rỗng, theo nhận xét sau @lem:alc-subdirect-congruences. Cho $A$ có nhiều hơn một phần tử.

Bước 1. Cố định $a \ne b$, và cho $S$ là tập các $\theta \in \operatorname{Con} A$ thỏa mãn $(a, b) \notin \theta$, sắp thứ tự theo quan hệ bao hàm. Tập này chứa $\Delta_A$. Cho $K$ là một xích khác rỗng trong $S$. Hữu hạn cặp bất kỳ của $\bigcup K$ nằm trong cùng một thành viên của $K$, nên $\bigcup K$ là một tương đẳng, như trong chứng minh của @thm:alc-con-algebraic (2). Nó không chứa $(a, b)$, nên nó là một cận trên của $K$ trong $S$. Xích rỗng có cận trên $\Delta_A$. Theo [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn), $S$ có một phần tử tối đại. Ta dùng [[axiom-of-choice|tiên đề chọn]] để chọn cùng một lúc một phần tử tối đại $\theta_{a, b}$ cho mọi cặp.

Bước 2. Mỗi $\theta_{a, b}$ không chứa $(a, b)$, nên giao của mọi $\theta_{a, b}$ là $\Delta_A$.

Bước 3. Cố định $\theta = \theta_{a, b}$, và đặt $\psi = \theta \vee \operatorname{Cg}(a, b)$. Cho $\varphi \in \operatorname{Con} A$ với $\theta \subsetneq \varphi$. Khi đó $\varphi \notin S$ theo tính tối đại, nên $(a, b) \in \varphi$ và $\psi \subseteq \varphi$. Ngoài ra $\psi \ne \theta$. Vậy $\psi$ là phần tử nhỏ nhất khác $\theta$ của khoảng các tương đẳng lớn hơn hoặc bằng $\theta$. Theo @prop:alc-correspondence, $\psi/\theta$ là phần tử nhỏ nhất khác $\Delta$ của $\operatorname{Con}(A/\theta)$. Ngoài ra $a/\theta \ne b/\theta$. Vậy $A/\theta$ là bất khả quy trực tiếp con, theo @prop:alc-si-monolith.

Bước 4. Theo Bước 2 và @lem:alc-subdirect-congruences (1), $a \mapsto (a/\theta_{a, b})$ là một phép nhúng trực tiếp con của $A$ vào tích của các $A/\theta_{a, b}$.
:::

::: remark rem:alc-cmi (Tương đẳng bất khả quy hoàn toàn đối với giao)
Một tương đẳng $\theta$ của $A$ là *bất khả quy hoàn toàn đối với giao* khi từ $\theta = \bigcap_{i \in I} \theta_i$ trong $\operatorname{Con} A$ suy ra $\theta = \theta_i$ với ít nhất một $i$. Vì $I$ có thể rỗng, $\nabla_A$ không bất khả quy hoàn toàn đối với giao. Khi đó $A/\theta$ là bất khả quy trực tiếp con khi và chỉ khi $\theta$ là bất khả quy hoàn toàn đối với giao [@burrissankappanavar1981, Chapter II, Section 8, Exercise 8, p. 60]. Cho $T$ là tập các $\varphi \in \operatorname{Con} A$ thỏa mãn $\theta \subsetneq \varphi$. Theo @prop:alc-correspondence và @prop:alc-si-monolith, $A/\theta$ là bất khả quy trực tiếp con khi và chỉ khi $\theta \ne \nabla_A$ và $T$ có một phần tử nhỏ nhất $\psi$. Khi đó, nếu $\theta = \bigcap \theta_i$ mà không có $\theta_i = \theta$ nào, thì mọi $\theta_i$ nằm trong $T$, nên $\psi \subseteq \theta$, và điều này sai. Ngược lại, cho $\theta$ là bất khả quy hoàn toàn đối với giao. Khi đó $\theta \ne \nabla_A$, và $\bigcap T \ne \theta$ vì $\theta \notin T$. Vậy $\bigcap T$ là phần tử nhỏ nhất của $T$. Theo Bước 3, mỗi $\theta_{a, b}$ là bất khả quy hoàn toàn đối với giao.
:::

Với một đại số hữu hạn, $\operatorname{Con} A$ hữu hạn, và chứng minh không cần bổ đề Zorn hay tiên đề chọn (@exr:alc-finite-sd).

::: example ex:alc-si-boolean (Các đại số Boole bất khả quy trực tiếp con)
Mỗi đại số có hai phần tử là đơn, vì tập của nó chỉ có hai quan hệ tương đương. Cho $B$ là một đại số Boole có nhiều hơn hai phần tử, và chọn $a \notin \{0, 1\}$. Cho $\kappa_a$ là hạt nhân của $x \mapsto x \wedge a$. Nó tương thích với $\wedge$, và nó tương thích với $\vee$ theo luật phân phối. Nó tương thích với ${}'$, vì
$$ x' \wedge a = (x' \wedge a) \vee (a' \wedge a) = (x' \vee a') \wedge a = (x \wedge a)' \wedge a . $$
Vậy $\kappa_a$ là một tương đẳng, và $\kappa_{a'}$ cũng vậy. Nếu $x \wedge a = y \wedge a$ và $x \wedge a' = y \wedge a'$, thì $x = (x \wedge a) \vee (x \wedge a') = y$. Vậy $\kappa_a \cap \kappa_{a'} = \Delta$. Ngoài ra $(0, a') \in \kappa_a$ và $(0, a) \in \kappa_{a'}$, với $a \ne 0$ và $a' \ne 0$. Một tương đẳng tối tiểu sẽ nằm trong cả hai. Vậy $B$ không bất khả quy trực tiếp con.

Nếu $|B| = 2$, thì $0 \ne 1$, vì $0 = 1$ cho $x = x \wedge 1 = x \wedge 0 = 0$ với mọi $x$. Vậy $B = \{0, 1\}$, và @def:bool-algebra cùng với @prop:bool-laws xác định các phép toán. Vậy các đại số Boole bất khả quy trực tiếp con là các bản sao của $\mathbf{2}$. Các luật của @def:bool-algebra khác với $0 \ne 1$ là các đồng nhất thức, và các đồng cấu bảo toàn giá trị của các hạng thức. Vậy mỗi đại số thương của một đại số Boole là một đại số Boole theo nghĩa của @sec:stn-recall. Theo @thm:alc-birkhoff-subdirect, mỗi đại số Boole nhúng được vào một lũy thừa $\mathbf{2}^I$. Chương 3 chứng minh một kết quả mạnh hơn bằng các không gian Stone (@thm:stn-stone-space).
:::

Cùng phương pháp đó tìm ra các dàn phân phối bất khả quy trực tiếp con (@exr:alc-si-distributive) và các nhóm abel hữu hạn bất khả quy trực tiếp con (@exr:alc-finite-si-abelian). Với một ví dụ vô hạn, cố định một số nguyên tố $p$ và cho $\mathbb{Z}(p^\infty)$ là nhóm các số phức $z$ thỏa mãn $z^{p^n} = 1$ với ít nhất một $n$. Nhóm này là bất khả quy trực tiếp con (@exr:alc-prufer). Burris và Sankappanavar cho các ví dụ này với các nhóm abel [@burrissankappanavar1981, Chapter II, Section 8, p. 58].

::: check chk:alc-subdirect

1. Nhóm $\mathbb{Z}/6$ có bất khả quy trực tiếp con không? Hãy tìm một phép nhúng trực tiếp con.
2. Hãy tìm tương đẳng tối tiểu của xích $\mathbf{2}$ và của nhóm $\mathbb{Z}/4$.
:::
