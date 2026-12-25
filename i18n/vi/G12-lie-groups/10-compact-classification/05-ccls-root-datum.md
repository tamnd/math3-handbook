---
title: "Dữ liệu nghiệm"
source: content/G12-lie-groups/10-compact-classification/05-ccls-root-datum.md
source_hash: "8820fc17"
translator: agent
reviewed_by: ""
---

Trong Mục 10.1, các đối nghiệm của $SO(4)$ và của $SO(3) \times SU(2)$ là cùng các vectơ, nhưng chúng có vị trí khác nhau trong dàn. Bây giờ ta gom các dàn, các nghiệm và các đối nghiệm vào một đối tượng. Đối tượng này được định nghĩa chỉ bằng các số nguyên và các tập hữu hạn.

::: definition def:ccls-root-datum (Dữ liệu nghiệm)
Cho $X$ và $X^\vee$ là các nhóm abel tự do có hạng hữu hạn. Cho $\langle\ , \ \rangle \colon X \times X^\vee \to \mathbb{Z}$ là một ánh xạ song tuyến tính làm cho mỗi nhóm trở thành đối ngẫu của nhóm kia. Cho $\Phi \subseteq X$ và $\Phi^\vee \subseteq X^\vee$ là các tập hữu hạn với một song ánh $\alpha \mapsto \alpha^\vee$. Khi đó $(X, \Phi, X^\vee, \Phi^\vee)$ là một dữ liệu nghiệm nếu với mọi $\alpha \in \Phi$:

1. ta có $\langle\alpha, \alpha^\vee\rangle = 2$;
2. ánh xạ $x \mapsto x - \langle x, \alpha^\vee\rangle\alpha$ đưa $\Phi$ đến $\Phi$, và ánh xạ $y \mapsto y - \langle\alpha, y\rangle\alpha^\vee$ đưa $\Phi^\vee$ đến $\Phi^\vee$;
3. các bội hữu tỉ duy nhất của $\alpha$ trong $\Phi$ là $\pm\alpha$.

Cho $T$ là một xuyến tối đại của một nhóm Lie compact liên thông $G$. **Dữ liệu nghiệm của nhóm compact** $G$ đối với $T$ là $(X^*(T), \Phi, X_*(T), \Phi^\vee)$, trong đó $\Phi^\vee$ là tập các đối nghiệm.
:::

::: lean def:ccls-root-datum
:::

Một đẳng cấu từ $(X, \Phi, X^\vee, \Phi^\vee)$ đến $(X_1, \Phi_1, X_1^\vee, \Phi_1^\vee)$ là một đẳng cấu nhóm $f \colon X^\vee \to X_1^\vee$ có tính chất sau. Cho $f_* \colon X \to X_1$ là ánh xạ với $\langle f_*\lambda, f(y)\rangle = \langle\lambda, y\rangle$. Khi đó $f_*\Phi = \Phi_1$, và $f(\alpha^\vee) = (f_*\alpha)^\vee$ với mọi $\alpha \in \Phi$.

::: proposition prop:ccls-datum-of-group (Dữ liệu nghiệm của một nhóm) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $G$ và $G_1$ là các nhóm Lie compact liên thông với các xuyến tối đại $T$ và $T_1$.

1. Bộ $(X^*(T), \Phi, X_*(T), \Phi^\vee)$ là một dữ liệu nghiệm.
2. Cho $\phi \colon G \to G_1$ là một đẳng cấu với $\phi(T) = T_1$. Khi đó đạo hàm của nó trên $i\mathfrak{t}$ cho một đẳng cấu giữa các dữ liệu nghiệm. Nói riêng, dữ liệu nghiệm không phụ thuộc vào $T$, sai khác một đẳng cấu.
:::

::: proof
*Phần 1.* Hai dàn đối ngẫu với nhau theo @eq:mtor-lattices. Các đối nghiệm là các đối đặc trưng, $\alpha(\alpha^\vee) = 2$, và các phép phản xạ của điều kiện 2 là các tác động của $s_\alpha \in W$ trên $i\mathfrak{t}^*$ và trên $i\mathfrak{t}$ (@thm:mtor-su2-root). Một phần tử của $W$ hoán vị các nghiệm, nên nó cũng hoán vị các đối nghiệm. Điều kiện 3 là @prop:mtor-roots-a9, và nó cho $\alpha^\vee \ne \beta^\vee$ với $\alpha \ne \beta$.

*Phần 2.* Ánh xạ $d\phi$ đưa hạt nhân của $H \mapsto \exp(2\pi iH)$ đến hạt nhân tương ứng của $T_1$, và đưa các không gian nghiệm đến các không gian nghiệm. Đối nghiệm $\alpha^\vee$ là phần tử của $[\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}]$ với $\alpha(\alpha^\vee) = 2$. Vậy $d\phi$ cũng đưa các đối nghiệm đến các đối nghiệm. Hai xuyến tối đại của $G$ liên hợp với nhau (@thm:mtor-conjugacy), và một phép liên hợp là một đẳng cấu.
:::

Ta cần một tính chất của các dữ liệu nghiệm trừu tượng.

::: lemma lem:ccls-datum-space (Các nghiệm trong một dữ liệu nghiệm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $(X, \Phi, X^\vee, \Phi^\vee)$ là một dữ liệu nghiệm với $\Phi \ne \emptyset$. Khi đó $\Phi$ là một hệ nghiệm trong không gian sinh thực $E$ của nó, và $\langle\beta, \alpha^\vee\rangle$ là các số nguyên của hệ này. Không gian $V = X^\vee \otimes \mathbb{R}$ là tổng trực tiếp của $V_0 = \{v : \langle\alpha, v\rangle = 0 \text{ với mọi } \alpha \in \Phi\}$ và của không gian $V_1$ sinh bởi $\Phi^\vee$.
:::

::: proof
Các phép phản xạ $s_\alpha$ đưa $E$ vào chính nó và hoán vị tập hữu hạn $\Phi$, mà tập này sinh ra $E$. Vậy chúng sinh ra một nhóm hữu hạn. Trung bình của một tích vô hướng trên nhóm này là một tích vô hướng trên $E$ mà mọi $s_\alpha$ bảo toàn. Vì $s_\alpha\alpha = -\alpha$ và $s_\alpha$ là ánh xạ đồng nhất trên một siêu phẳng, nó là phép phản xạ trực giao. Vậy $\langle\beta, \alpha^\vee\rangle = 2(\beta, \alpha)/(\alpha, \alpha)$, và $\Phi$ là một hệ nghiệm (@def:rsys-root-system).

Với một cơ sở nghiệm $\{\alpha_1, \dots, \alpha_\ell\}$, ma trận $(\langle\alpha_i, \alpha_j^\vee\rangle)$ có định thức $\ne 0$ (@prop:dynk-det). Vậy $\dim V_1 \ge \dim E$. Trên $E$, hàm $\langle\,\cdot\,, \alpha^\vee\rangle$ xác định $\alpha$, nên $\Phi^\vee$ cũng thỏa mãn điều kiện 3. Do đó ta có thể đổi vai trò của $\Phi$ và $\Phi^\vee$, và được $\dim V_1 = \dim E$. Vậy $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ là một cơ sở của $V_1$. Một phần tử của $V_0 \cap V_1$ bằng $0$, cũng nhờ định thức này. Và $\dim V_0 = \dim V - \dim E$.
:::

::: pitfall pit:ccls-coroots-needed (Các nghiệm không xác định các đối nghiệm)
Với một nhóm nửa đơn, dàn $X$ cùng với các nghiệm xác định dữ liệu nghiệm. Nói chung thì không như vậy. Nghiệm của $U(2)$ là $\alpha = (1, -1) \in \mathbb{Z}^2$, và nghiệm của $SO(3) \times U(1)$ là $(1, 0) \in \mathbb{Z}^2$. Trong cả hai trường hợp, $\alpha$ là một phần của một cơ sở của $X$, nên một đẳng cấu giữa các dàn đưa cặp $(X, \Phi)$ này đến cặp kia. Nhưng đối nghiệm của $U(2)$ là $(1, -1)$, và nó là một phần của một cơ sở của $X^\vee$. Đối nghiệm của $SO(3) \times U(1)$ là $(2, 0)$, và nó không là một phần của cơ sở nào.
:::

## Các nhóm cổ điển và tính đối ngẫu

Với các nhóm cổ điển, các dàn là $\mathbb{Z}^n$, trừ trường hợp $SU(n)$. Bảng sau suy ra từ @prop:mtor-classical và @ex:ccls-classical-pi1, với $j < k$.

| Nhóm | $X$ | Các nghiệm | $X^\vee$ | Các đối nghiệm |
|---|---|---|---|---|
| $U(n)$ | $\mathbb{Z}^n$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ | $\mathbb{Z}^n$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ |
| $SU(n)$ | $\mathbb{Z}^n/\mathbb{Z}(1, \dots, 1)$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ | $\{m \in \mathbb{Z}^n : \sum m_j = 0\}$ | $\pm(\mathbf{e}_j - \mathbf{e}_k)$ |
| $SO(2n + 1)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm\mathbf{e}_j$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm2\mathbf{e}_j$ |
| $Sp(n)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm2\mathbf{e}_j$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$, $\pm\mathbf{e}_j$ |
| $SO(2n)$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$ | $\mathbb{Z}^n$ | $\pm\mathbf{e}_j \pm \mathbf{e}_k$ |

Các dòng của $SO(2n + 1)$ và $Sp(n)$ chỉ khác nhau ở việc đổi chỗ hai nửa. Định nghĩa của dữ liệu nghiệm cho phép đổi chỗ như vậy trong trường hợp tổng quát.

::: definition def:ccls-dual-datum (Dữ liệu nghiệm đối ngẫu)
**Dữ liệu nghiệm đối ngẫu của nhóm compact** có dữ liệu nghiệm $(X, \Phi, X^\vee, \Phi^\vee)$ là $(X^\vee, \Phi^\vee, X, \Phi)$.
:::

::: lean def:ccls-dual-datum
:::

Vậy dữ liệu nghiệm của $Sp(n)$ là đối ngẫu của dữ liệu nghiệm của $SO(2n + 1)$. Mỗi dữ liệu nghiệm của $U(n)$ và $SO(2n)$ là đối ngẫu của chính nó. Trong @fig:ccls-dual có trường hợp $n = 2$.

::: figure fig:ccls-dual {fig=g12-ccls-dual width=1.0}
Các dữ liệu nghiệm trong mặt phẳng, với mọi điểm của dàn $\mathbb{Z}^2$. Bên trái: các nghiệm và các đối nghiệm của $SO(5)$. Bên phải: các nghiệm và các đối nghiệm của $Sp(2)$. Các nghiệm của nhóm này là các đối nghiệm của nhóm kia.
:::

::: proposition prop:ccls-dual-invariants (Tính đối ngẫu đổi chỗ tâm và nhóm cơ bản) {lean="none: chứng minh cần tâm và nhóm cơ bản tính từ các nghiệm, mà thư viện này chưa phát biểu"}
Cho $G$ và $G^\vee$ là các nhóm Lie compact liên thông có các dữ liệu nghiệm đối ngẫu với nhau. Khi đó $Z(G^\vee) \cong \operatorname{Hom}(\pi_1(G), U(1))$ và $Z(G) \cong \operatorname{Hom}(\pi_1(G^\vee), U(1))$. Vậy $G$ đơn liên khi và chỉ khi $G^\vee$ có tâm tầm thường.
:::

::: proof
Theo @thm:ccls-center, ta có $Z(G^\vee) \cong \operatorname{Hom}(X^\vee/\mathbb{Z}\Phi^\vee, U(1))$, và $X^\vee/\mathbb{Z}\Phi^\vee \cong \pi_1(G)$ theo @thm:ccls-fundamental-group. Phát biểu thứ hai là phát biểu thứ nhất cho $G^\vee$. Một nhóm abel hữu hạn sinh $A \ne 0$ có một đồng cấu không tầm thường đến $U(1)$, vì nó là một tổng của các nhóm cyclic.
:::

Chẳng hạn $Sp(n)$ đơn liên, và nhóm đối ngẫu $SO(2n + 1)$ của nó có tâm tầm thường. Nhóm $Sp(2) \cong \mathrm{Spin}(5)$ và nhóm đối ngẫu $SO(5)$ của nó có cùng đại số Lie. Với $n \ge 3$, hai nhóm đối ngẫu với nhau có các đại số Lie khác nhau.

::: check chk:ccls-root-datum
1. Viết dữ liệu nghiệm của $SU(2)$ và của $SO(3)$, với $X = X^\vee = \mathbb{Z}$. Chúng có đối ngẫu với nhau không?
2. Dữ liệu nghiệm của một xuyến có số chiều $r$ là gì?
3. Điều kiện nào của @def:ccls-root-datum loại trừ tập nghiệm $\{\pm1, \pm2\} \subset \mathbb{Z}$?
4. Nhóm compact nào có dữ liệu nghiệm đối ngẫu với dữ liệu nghiệm của $SO(3) \times SO(3)$?
:::
