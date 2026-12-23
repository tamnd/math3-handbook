---
title: "Đối chiều một"
source: content/G13-schemes/09-line-bundles-and-divisors/03-lbd-height-one.md
source_hash: "ee689821"
translator: agent
reviewed_by: ""
---

## Các phân thức không có cực điểm

Trong mặt phẳng, một hàm chính quy bên ngoài một điểm thì chính quy tại điểm ấy (@prop:aff-punctured). Một cực điểm của một hàm hữu tỉ hai biến lấp đầy cả một đường cong. Bây giờ ta chứng minh điều này cho mỗi vành Noether đóng nguyên. Mệnh đề nói về các iđêan nguyên tố có độ cao một, tức là các điểm tổng quát của các tập con đóng có đối chiều một.

::: lemma lem:lbd-associated (Các iđêan nguyên tố liên kết của một iđêan chính) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một miền nguyên Noether đóng nguyên và $a \in A$, $a \neq 0$. Mỗi iđêan nguyên tố liên kết $\mathfrak{p}$ của môđun $A/aA$ có độ cao $1$, và $A_{\mathfrak{p}}$ là một vành định giá rời rạc.
:::

::: proof
Theo phần 3 của @prop:pdec-ass-exact, iđêan tối đại $\mathfrak{m}$ của $B = A_{\mathfrak{p}}$ liên kết với $B/aB$. Vậy có $b \in B$ với $b \notin aB$ và $\mathfrak{m}b \subseteq aB$. Đặt $\beta = b/a$ trong trường các thương. Khi đó $\beta \notin B$ và $\beta\mathfrak{m} \subseteq B$.

Giả sử $\beta\mathfrak{m} \subseteq \mathfrak{m}$. Phép nhân với $\beta$ là một tự đồng cấu của $B$-môđun hữu hạn sinh $\mathfrak{m}$. Theo @lem:intx-determinant-trick, một đa thức monic của $\beta$ trên $B$ triệt tiêu $\mathfrak{m}$. Ta có $\mathfrak{m} \neq 0$, vì $a \neq 0$ và $aB \neq B$. Vậy $\beta$ là một nghiệm của đa thức ấy. Nhưng $B$ là đóng nguyên, nên $\beta \in B$, mâu thuẫn.

Do đó $\beta\mathfrak{m} = B$, và $\mathfrak{m} = \beta^{-1}B$ là iđêan chính. Theo @thm:kpit-principal, độ cao của $\mathfrak{p}$ nhiều nhất là $1$, và nó không phải là $0$. Vậy $B$ là một miền nguyên địa phương Noether có số chiều $1$ với iđêan tối đại là iđêan chính. Theo @thm:dede-dvr, nó là một vành định giá rời rạc.
:::

::: theorem thm:lbd-intersection (Chính quy ở đối chiều một) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một miền nguyên Noether đóng nguyên với trường các thương $K$. Khi đó
$$ A = \bigcap_{\operatorname{ht}\mathfrak{p} = 1} A_{\mathfrak{p}} $$ {#eq:lbd-intersection}
trong $K$. Nếu $A$ là một trường thì không có iđêan nguyên tố nào có độ cao $1$, và giao rỗng là $K$.
:::

::: proof
Cho $b/a \in K$ với $a, b \in A$ và $a \neq 0$, và giả sử $b/a \notin A$. Khi đó môđun con của $A/aA$ sinh bởi $b$ khác $0$. Vậy nó có một iđêan nguyên tố liên kết $\mathfrak{p}$ (@prop:pdec-ass-nonempty), là linh hóa tử của lớp của một $cb$ nào đó. Theo @lem:lbd-associated, độ cao của $\mathfrak{p}$ là $1$. Nếu $b/a \in A_{\mathfrak{p}}$ thì $sb \in aA$ với một $s \notin \mathfrak{p}$ nào đó. Vậy $s$ triệt tiêu lớp của $cb$, mâu thuẫn. Do đó $b/a \notin A_{\mathfrak{p}}$.
:::

::: example ex:lbd-not-normal (Khi không có tính chuẩn tắc)
Cho $A = k[x^2, x^3, y, xy]$, vành các đa thức trong đó đơn thức $x$ có hệ số $0$. Vành này không đóng nguyên, vì $x = xy/y$ là một nghiệm của $T^2 - x^2$. Ta có $x = xy/y$ và $x = x^3/x^2$. Vậy $x \in A_{\mathfrak{p}}$ với mỗi iđêan nguyên tố $\mathfrak{p}$ không chứa đồng thời $y$ và $x^2$. Một iđêan nguyên tố chứa cả hai thì cũng chứa $xy$ và $x^3$. Vậy nó là iđêan tối đại của gốc tọa độ, có độ cao $2$. Do đó $x$ nằm trong giao @eq:lbd-intersection và không nằm trong $A$.
:::

## Điều tương tự trên các lược đồ

Cho $X$ là một lược đồ nguyên. Ta dùng trường hàm $K(X)$ của @prop:schm-function-field. Đó là vành địa phương tại điểm tổng quát, và các vành lát cắt cùng các vành địa phương là các vành con của nó. Ta nói rằng $f \in K(X)$ là *chính quy* tại $x$ nếu $f \in \mathcal{O}_{X, x}$. Với một điểm $x$, số $\dim\mathcal{O}_{X, x}$ là đối chiều của bao đóng của $x$ (@prop:mph-dimension-local). Ta gọi $x$ là một *điểm có đối chiều một* nếu số này là $1$.

::: corollary cor:lbd-codim-one (Hàm và lát cắt) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ Noether nguyên chuẩn tắc.

1. Nếu $f \in K(X)$ chính quy tại mọi điểm có đối chiều một thì $f \in \Gamma(X, \mathcal{O}_X)$. Nếu $f$ còn là phần tử khả nghịch trong các vành địa phương tại các điểm này thì $f \in \Gamma(X, \mathcal{O}_X)^\times$.
2. Cho $Z \subseteq X$ là tập đóng với $\operatorname{codim}(Z, X) \geq 2$, và $\mathcal{E}$ là tự do địa phương hạng hữu hạn trên $X$. Khi đó $\Gamma(X, \mathcal{E}) \to \Gamma(X \setminus Z, \mathcal{E})$ là song ánh.
3. Trong phần 2, phép thu hẹp $\operatorname{Pic}(X) \to \operatorname{Pic}(X \setminus Z)$ là đơn ánh.
:::

::: proof
1. Cho $U = \operatorname{Spec} A$ là một tập mở afin khác rỗng. Các điểm có đối chiều một trong $U$ là các iđêan nguyên tố có độ cao một của $A$. Vậy $f \in A$ theo @thm:lbd-intersection. Các phần tử này trùng nhau trong $K(X)$, nên chúng là một hàm toàn cục. Với khẳng định thứ hai, áp dụng khẳng định thứ nhất cho $f^{-1}$.
2. Nếu $\mathcal{E} = \mathcal{O}_X^r$ thì điều này suy ra từ phần 1, vì mọi điểm có đối chiều một đều nằm trong $X \setminus Z$. Trường hợp tổng quát suy ra trên một phủ của $X$ bởi các tập mở mà trên đó $\mathcal{E}$ là tự do. Các lát cắt trên các mảnh là duy nhất, nên chúng trùng nhau trên các phần giao.
3. Cho $\mathcal{L}$ là một bó khả nghịch trên $X$ và $s$ là một lát cắt của $\mathcal{L}$ trên $X \setminus Z$ sinh ra nó ở đó. Khi đó $s^{-1}$ sinh ra $\mathcal{L}^\vee$. Theo phần 2, cả hai đều mở rộng lên $X$. Tích của chúng là $1$ trên $X \setminus Z$, do đó cả trên $X$. Vậy $s$ sinh ra $\mathcal{L}$ trên $X$.
:::

Với mặt phẳng trên một trường và $Z$ là gốc tọa độ, phần 2 với $\mathcal{E} = \mathcal{O}$ cho lại kết quả @prop:aff-punctured một lần nữa. Bây giờ điều đó đúng với mỗi mặt nguyên chuẩn tắc trên một trường và mỗi điểm đóng trên mặt ấy.

::: check chk:lbd-height-one
1. Viết $\mathbb{Z}$ như giao @eq:lbd-intersection. Phần tử nào của $\mathbb{Q}$ nằm trong $\mathbb{Z}_{(p)}$ với mọi số nguyên tố $p \neq 5$ và không nằm trong $\mathbb{Z}$?
2. Tìm $\Gamma(U, \mathcal{O})$ với $U = \operatorname{Spec}\mathbb{Z}[x] \setminus \{(5, x)\}$.
3. Vì sao phần 2 của @cor:lbd-codim-one không nói gì về đường thẳng afin bỏ đi một điểm?
4. Cho $A$ như trong @ex:lbd-not-normal. Tìm một iđêan nguyên tố liên kết của $A/yA$ có độ cao $2$.
:::
