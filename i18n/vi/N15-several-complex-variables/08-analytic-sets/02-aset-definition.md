---
title: "Tập giải tích và mầm"
source: content/N15-several-complex-variables/08-analytic-sets/02-aset-definition.md
source_hash: "f88427c1"
translator: agent
reviewed_by: ""
---

Một tập không điểm trong một tập mở $\Omega$ cần có các phương trình ở gần mỗi điểm của $\Omega$. Các phương trình này có thể thay đổi từ điểm này sang điểm khác.

::: definition def:aset-analytic (Tập giải tích) {lean="none: thư viện không có khái niệm tập con giải tích của không gian vectơ phức"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở. Một tập con $A \subseteq \Omega$ là một **tập giải tích phức** trong $\Omega$ nếu mỗi điểm $a \in \Omega$ có một lân cận mở $U \subseteq \Omega$ cùng với hữu hạn hàm $f_1, \dots, f_m \in \mathcal{O}(U)$ sao cho
$$ A \cap U = \{z \in U : f_1(z) = \dots = f_m(z) = 0\} . $$ {#eq:aset-local-equations}
:::

Từ nay ta nói *tập giải tích*. Các sách về lý thuyết tập hợp mô tả dùng cụm từ này cho một khái niệm khác, đó là các ảnh liên tục của các tập Borel.

Điểm $a$ chạy qua $\Omega$, chứ không chỉ chạy qua $A$. Vì thế $A$ đóng trong $\Omega$: với $a \notin A$, một trong các hàm $f_j$ khác $0$ tại $a$, và hàm này khác $0$ ở gần $a$. Tập $\{(z, 0) : |z| < 1\}$ là giải tích trong tập mở $|z| < 1$ của $\mathbb{C}^2$. Tập này không giải tích trong $\mathbb{C}^2$, vì nó không đóng trong $\mathbb{C}^2$. Các tập $\emptyset$ và $\Omega$ là giải tích, với các hàm tương ứng $1$ và $0$.

Với các hợp và giao hữu hạn, ta lấy tích của các phương trình và gộp các hệ phương trình: nếu $A \cap U$ được cho bởi các $f_i$ và $B \cap U$ bởi các $g_j$, thì tất cả các tích $f_ig_j$ cùng nhau cho $(A \cup B) \cap U$. Tập các không điểm chung của vô hạn hàm trong $\mathcal{O}(\Omega)$ cũng là một tập giải tích, theo @cor:wprp-families. Với giao vô hạn các tập giải tích, xem @exr:aset-intersection. Các ánh xạ song chỉnh hình biến tập giải tích thành tập giải tích.

## Mầm của tập và iđêan của mầm

Hai tập con của $\mathbb{C}^n$ có cùng *mầm* tại $x$ nếu chúng trùng nhau trong một lân cận của $x$. Ta viết $A_x$ cho mầm của $A$ tại $x$. Với các mầm, các từ hợp, giao và bao hàm đều có nghĩa. Trong chương này, một mầm $A_x$ luôn là mầm của một tập giải tích trong một lân cận nào đó của $x$. Mầm này rỗng nếu $x \notin A$. Ta đặt

$$ \mathcal{I}(A_x) = \{f \in \mathcal{O}_{n, x} : f = 0 \text{ trên } A \text{ ở gần } x\} . $$ {#eq:aset-ideal}

Đây là một iđêan. Nó là toàn bộ vành khi và chỉ khi $A_x$ rỗng. Theo chiều ngược lại, cho $I \subseteq \mathcal{O}_{n, x}$ là một iđêan. Theo @thm:wprp-noetherian, $I$ có hữu hạn phần tử sinh $f_1, \dots, f_m$. Gọi $\mathcal{V}(I)$ là mầm tại $x$ của tập $f_1 = \dots = f_m = 0$. Ở gần $x$, các phần tử sinh khác là tổ hợp của các phần tử sinh này, và ngược lại, nên chúng cho cùng một mầm. Mọi phần tử còn lại của $I$ đều bằng $0$ trên mầm này.

::: lemma lem:aset-dictionary (Mầm và iđêan) {lean="none: dựa trên thm:wprp-noetherian"}
Cho $A_x, B_x$ là các mầm của tập giải tích, và cho $I, J \subseteq \mathcal{O}_{n, x}$ là các iđêan.

1. Ta có $\mathcal{V}(\mathcal{I}(A_x)) = A_x$. Vậy $A_x \subseteq B_x$ đúng khi và chỉ khi $\mathcal{I}(B_x) \subseteq \mathcal{I}(A_x)$.
2. Ta có $\mathcal{I}(A_x \cup B_x) = \mathcal{I}(A_x) \cap \mathcal{I}(B_x)$.
3. Ta có $\mathcal{V}(I + J) = \mathcal{V}(I) \cap \mathcal{V}(J)$ và $\mathcal{V}(I \cap J) = \mathcal{V}(IJ) = \mathcal{V}(I) \cup \mathcal{V}(J)$.
4. Ta có $\sqrt{I} \subseteq \mathcal{I}(\mathcal{V}(I))$, và $\mathcal{V}(\sqrt{I}) = \mathcal{V}(I)$.
:::

::: proof
1. Theo định nghĩa, $A_x = \mathcal{V}(I)$ với một iđêan $I$ nào đó, và $I \subseteq \mathcal{I}(A_x)$. Vậy $\mathcal{V}(\mathcal{I}(A_x)) \subseteq \mathcal{V}(I) = A_x$. Bao hàm còn lại đúng vì hữu hạn phần tử sinh của $\mathcal{I}(A_x)$ bằng $0$ trên $A$ ở gần $x$. Nếu $\mathcal{I}(B_x) \subseteq \mathcal{I}(A_x)$, thì $A_x = \mathcal{V}(\mathcal{I}(A_x)) \subseteq \mathcal{V}(\mathcal{I}(B_x)) = B_x$. Chiều ngược lại đúng theo định nghĩa @eq:aset-ideal.
2. Một mầm hàm bằng $0$ trên một hợp khi và chỉ khi nó bằng $0$ trên cả hai phần.
3. Các phần tử sinh của $I$ và của $J$ cùng nhau sinh ra $I + J$. Điều này cho công thức thứ nhất. Từ $IJ \subseteq I \cap J \subseteq I$ ta được $\mathcal{V}(I) \cup \mathcal{V}(J) \subseteq \mathcal{V}(I \cap J) \subseteq \mathcal{V}(IJ)$. Các tích của các phần tử sinh sinh ra $IJ$, nên $\mathcal{V}(IJ) = \mathcal{V}(I) \cup \mathcal{V}(J)$.
4. Nếu $f^N \in I$, thì $f^N = 0$ trên $\mathcal{V}(I)$, nên $f = 0$ trên mầm này. Đây là bao hàm cần chứng minh, và nó cho $\mathcal{V}(I) \subseteq \mathcal{V}(\sqrt{I})$. Bao hàm còn lại suy ra từ $I \subseteq \sqrt{I}$.
:::

Trong phần 4, bao hàm thật ra là đẳng thức. Đó là định lý của @sec:aset-nullstellensatz, và định lý này cần toàn bộ công việc của @sec:aset-parametrization.

::: definition def:aset-irreducible (Mầm bất khả quy) {lean="none: dựa trên def:aset-analytic"}
Cho $A_x$ là một mầm khác rỗng của một tập giải tích. Mầm này là *khả quy* nếu $A_x = B_x \cup C_x$ với các mầm $B_x \ne A_x$ và $C_x \ne A_x$ của các tập giải tích. Nếu không khả quy, nó là một **mầm bất khả quy của tập giải tích**.
:::

::: proposition prop:aset-components (Các thành phần bất khả quy của một mầm) {lean="none: dựa trên thm:wprp-noetherian"}
Cho $A_x$ là một mầm khác rỗng của một tập giải tích.

1. Mầm $A_x$ bất khả quy khi và chỉ khi $\mathcal{I}(A_x)$ là một iđêan nguyên tố.
2. Ta có $A_x = A^1 \cup \dots \cup A^s$ với các mầm bất khả quy $A^i$, trong đó không mầm nào chứa một mầm khác. Các mầm $A^i$ là duy nhất, sai khác thứ tự.
:::

::: proof
1. Giả sử $\mathcal{I}(A_x)$ là nguyên tố và $A_x = B_x \cup C_x$ với $B_x, C_x \ne A_x$. Theo @lem:aset-dictionary, có $f \in \mathcal{I}(B_x)$ và $g \in \mathcal{I}(C_x)$ không thuộc $\mathcal{I}(A_x)$. Nhưng $fg$ bằng $0$ trên $A_x$, và ta gặp mâu thuẫn. Ngược lại, giả sử $A_x$ bất khả quy và $fg \in \mathcal{I}(A_x)$. Khi đó $A_x$ là hợp của $A_x \cap \mathcal{V}(f)$ và $A_x \cap \mathcal{V}(g)$. Vậy $A_x$ là một trong hai mầm này, và $f$ hoặc $g$ thuộc $\mathcal{I}(A_x)$. Mầm $A_x$ khác rỗng, nên $1 \notin \mathcal{I}(A_x)$.
2. *Sự tồn tại.* Giả sử $A_x$ không phải là một hợp hữu hạn các mầm bất khả quy. Khi đó $A_x$ khả quy, $A_x = B_x \cup C_x$, và một trong hai phần không phải là một hợp như vậy, đồng thời phần đó nhỏ hơn $A_x$. Ta lặp lại lập luận này và được một dãy vô hạn các mầm, mỗi mầm nhỏ hơn mầm đứng trước nó. Các iđêan của chúng tạo thành một dãy vô hạn các iđêan tăng thực sự, và @thm:wprp-noetherian loại trừ điều này. Trong một hợp hữu hạn, ta bỏ đi mỗi mầm là tập con của một mầm khác. *Tính duy nhất.* Cho $A_x = B^1 \cup \dots \cup B^r$ là một hợp thứ hai như vậy. Khi đó $A^i$ là hợp của các mầm $A^i \cap B^j$, nên $A^i \subseteq B^j$ với một $j$ nào đó. Tương tự, $B^j \subseteq A^l$ với một $l$ nào đó. Vậy $A^i \subseteq A^l$, do đó $l = i$ và $A^i = B^j$.
:::

Các mầm $A^i$ là các *thành phần bất khả quy* của $A_x$. Chúng phụ thuộc vào điểm $x$, như @fig:aset-germs cho thấy.

::: figure fig:aset-germs {fig=n15-aset-germs width=1.0 panels=2}
Các điểm thực của $(w^2 - z^3)(z - 1) = 0$ và ba đĩa nhỏ quanh ba điểm của tập này. Ba mầm tại ba điểm này đôi một khác nhau: một điểm lùi, một hình chữ thập và một mảnh của một đường cong trơn.
:::

::: example ex:aset-germs (Ba mầm của một tập)
Cho $A$ là tập $(w^2 - z^3)(z - 1) = 0$ trong $\mathbb{C}^2$. @fig:aset-germs vẽ các điểm thực của tập này.

*Tại $0$*, tập là đường cong có điểm lùi $w^2 = z^3$. Theo @eq:aset-cusp, một mầm $f$ thuộc $\mathcal{I}(A_0)$ khi và chỉ khi $f(t^2, t^3) = 0$. Vậy $\mathcal{I}(A_0)$ là hạt nhân của đồng cấu vành $\mathcal{O}_2 \to \mathcal{O}_1$, $f \mapsto f(t^2, t^3)$. Vành $\mathcal{O}_1$ không có ước của không, nên hạt nhân là một iđêan nguyên tố. Mầm này bất khả quy.

*Tại $(1, 1)$*, tập là hợp của đường thẳng $z = 1$ và đồ thị $w = z^{3/2}$, trong đó $z^{3/2}$ là nhánh có giá trị $1$ tại $1$. Mầm này có hai thành phần.

*Tại $(\frac14, \frac18)$*, tập là đồ thị $w = z^{3/2}$. Một mầm $f$ thuộc iđêan khi và chỉ khi $f(z, z^{3/2}) = 0$. Vậy iđêan này là nguyên tố, cũng vì nó là một hạt nhân. Mầm này bất khả quy.
:::

## Điểm chính quy

::: definition def:aset-regular (Điểm chính quy) {lean="none: dựa trên def:hsev-submanifold"}
Cho $A$ là một tập giải tích trong $\Omega$. Một điểm $x \in A$ là một **điểm chính quy của tập giải tích**, ở đây là của $A$, nếu $x$ có một lân cận mở $U \subseteq \Omega$ sao cho $A \cap U$ là một đa tạp con phức có số chiều $k$ với một $k \ge 0$ nào đó. Các điểm còn lại của $A$ là các điểm *kỳ dị*. Ta viết $\operatorname{Reg} A$ và $\operatorname{Sing} A$ cho hai tập này.
:::

Tập $\operatorname{Reg} A$ mở trong $A$. Trong @fig:aset-germs, các điểm kỳ dị là $0$ và hai điểm $(1, \pm 1)$.

Số $k$ chỉ phụ thuộc vào $A$ và $x$. Theo @prop:hsev-equations và @thm:hsev-inverse, có các tọa độ $\zeta_1, \dots, \zeta_n$ ở gần $x$, với giá trị $0$ tại $x$, sao cho ở gần $x$, $A$ là tập $\zeta_{k + 1} = \dots = \zeta_n = 0$. Một chuỗi lũy thừa bằng $0$ trên tập này khi và chỉ khi mỗi số hạng của nó chứa một trong các biến $\zeta_{k + 1}, \dots, \zeta_n$. Vậy

$$ \mathcal{I}(A_x) = (\zeta_{k + 1}, \dots, \zeta_n) , \qquad \mathcal{O}_{n, x}/\mathcal{I}(A_x) \cong \mathcal{O}_k . $$ {#eq:aset-regular-ideal}

Theo @cor:wprp-dimension, vành $\mathcal{O}_k$ có [[krull-dimension|chiều]] $k$. Điều này xác định $k$, và là một gợi ý cho định nghĩa số chiều tại các điểm kỳ dị. Công thức này cũng cho thấy mầm tại một điểm chính quy là bất khả quy: vành $\mathcal{O}_k$ không có ước của không.

Định lý đồng nhất có một dạng cho các tập giải tích. Ta dùng dạng này trong hầu hết các chứng minh dưới đây.

::: lemma lem:aset-identity (Định lý đồng nhất trên đa tạp con) {lean="none: dựa trên thm:hsev-identity"}
Cho $B$ là một tập giải tích trong $\Omega$, và cho $M \subseteq \Omega$ là một đa tạp con phức liên thông, không nhất thiết đóng trong $\Omega$. Nếu $B$ chứa một tập con mở khác rỗng của $M$, thì $M \subseteq B$.
:::

::: proof
Gọi $M_1$ là tập mọi điểm của $M$ có một lân cận trong $M$ là tập con của $B$. Tập này mở và khác rỗng. Cho $y \in M$ thuộc bao đóng của $M_1$. Ở gần $y$, tập $B$ được cho bởi các phương trình $f_1 = \dots = f_m = 0$. Cho $\varphi : G \to M$ là một tham số hóa chỉnh hình của một lân cận của $y$ trong $M$, với $G$ là một hình cầu nhỏ. Các hàm $f_j \circ \varphi$ bằng $0$ trên một tập con mở khác rỗng của $G$, nên theo @thm:hsev-identity, chúng bằng $0$ trên $G$. Do đó $y \in M_1$. Vậy $M_1$ đóng trong $M$, và $M_1 = M$ vì $M$ liên thông.
:::

Lấy $M = \Omega$ liên thông. Một tập giải tích trong một miền $\Omega$ mà chứa một hình cầu thì bằng toàn bộ $\Omega$.

::: check chk:aset-definition
1. Cho $A = \{(\frac1m, 0) : m = 1, 2, \dots\}$. Chỉ ra rằng $A$ giải tích trong $\{(z, w) : z \ne 0\}$. Tập $A \cup \{0\}$ có giải tích trong $\mathbb{C}^2$ không?
2. Tìm các thành phần bất khả quy của mầm tại $0$ của $w(z^2 - w^3) = 0$. Thành phần nào là một mầm chính quy?
:::
