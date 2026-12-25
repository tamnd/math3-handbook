---
title: "Nhóm cơ bản và tâm"
source: content/G12-lie-groups/10-compact-classification/03-ccls-pi1-center.md
source_hash: "52376010"
translator: agent
reviewed_by: ""
---

Trong một nhóm compact, ta có thể co những vòng nào lại thành một điểm? Hãy xét $SO(3)$, ở đó các phép quay quanh một trục tạo thành một xuyến tối đại $T$. Một vòng xoay đầy đủ, xem như một đường đi gồm các phép quay từ $I$ đến $I$, là một vòng mà ta không thể co lại. Nhưng hai vòng xoay đầy đủ tạo thành một vòng mà ta có thể co lại. Lý do là vòng xoay kép là ảnh của một vòng trong $SU(2)$, và $SU(2)$ đơn liên. Vòng xoay kép ứng với một đối nghiệm. Bây giờ ta chứng minh rằng các đối nghiệm cho mọi hệ thức giữa các vòng trong $T$.

Với $H \in X_*(T)$, cho $\ell_H$ là vòng $\ell_H(s) = \exp(isH)$ với $0 \le s \le 2\pi$. Với một đối nghiệm, ta có $\ell_{\alpha^\vee}(s) = \varphi_\alpha(d(s))$ theo @eq:mtor-phi-torus. Đây là ảnh của một vòng trong $SU(2)$, nên nó co lại được thành một điểm trong $G$ (@fig:ccls-loop).

::: figure fig:ccls-loop {fig=g12-ccls-loop width=1.0}
Vì sao vòng của một đối nghiệm co lại được. Bên trái: đường đi từ $0$ đến $\alpha^\vee$ trong $i\mathfrak{t}$ cho một đường cong đóng trong $T$. Ở giữa: đường cong trong $T$ là ảnh của đường tròn lớn gồm các ma trận $d(s)$ trong mặt cầu $SU(2)$. Bên phải: trong mặt cầu, đường tròn co lại thành một điểm, qua các đường tròn đi qua $I$.
:::

## Dàn đối nghiệm của một nhóm đơn liên

::: lemma lem:ccls-simply-connected-lattice (Các đối đặc trưng của một nhóm đơn liên) {lean="none: phát biểu dùng các đối nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $\widetilde S$ là một nhóm Lie compact đơn liên với một xuyến tối đại $T$, và cho $\{\alpha_1, \dots, \alpha_\ell\}$ là một cơ sở nghiệm của $\Phi$. Khi đó $X_*(T) = \mathbb{Z}\Phi^\vee$, và $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ là một cơ sở của dàn này.
:::

::: proof
Cho $\mathfrak{s}$ là đại số Lie của $\widetilde S$. Nhóm này là nửa đơn theo @cor:ccls-semisimple. Vậy $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ là một cơ sở của $i\mathfrak{t}$. Mọi đối nghiệm nằm trong $X_*(T)$ theo @thm:mtor-su2-root. Cho $H \in X_*(T)$. Các [[fundamental-weight|trọng cơ bản]] $\omega_1, \dots, \omega_\ell$ thỏa mãn $\omega_i(\alpha_j^\vee) = \delta_{ij}$, nên $H = \sum_i \omega_i(H)\alpha_i^\vee$. Ta chứng minh rằng $\omega_i(H)$ là một số nguyên. Trọng $\omega_i$ là trội, nên có một môđun bất khả quy hữu hạn chiều của $\mathfrak{s}_{\mathbb{C}}$ với trọng cao nhất $\omega_i$ (@cor:hwm-finite-classification). Vì $\widetilde S$ đơn liên, môđun này là đạo hàm của một biểu diễn $\rho$ của $\widetilde S$ (@thm:lcor-integrate). Với một vectơ $v \ne 0$ có trọng $\omega_i$, ta được $v = \rho(e)v = \rho(\exp(2\pi iH))v = e^{2\pi i\omega_i(H)}v$. Vậy $\omega_i(H) \in \mathbb{Z}$.
:::

## Nhóm cơ bản

::: theorem thm:ccls-fundamental-group (Nhóm cơ bản từ các đối nghiệm) {lean="none: phát biểu dùng các đối nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $T$ là một xuyến tối đại của một nhóm Lie compact liên thông $G$. Ánh xạ $H \mapsto [\ell_H]$ là một đồng cấu toàn ánh từ $X_*(T)$ lên $\pi_1(G, e)$, và hạt nhân của nó là $\mathbb{Z}\Phi^\vee$. Vậy
$$ \pi_1(G) \cong X_*(T)/\mathbb{Z}\Phi^\vee . $$ {#eq:ccls-pi1}
:::

::: proof
Cho $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$, và cho $p \colon \widetilde S \to G$ như trong @thm:ccls-structure. Nhóm $\widehat G = \mathfrak{z} \times \widetilde S$ đơn liên, và $q(Z, k) = \exp(Z)p(k)$ là một đồng cấu đến $G$ có đạo hàm song ánh. Vậy $q$ là phép phủ phổ dụng của $G$, và ta có thể dùng đại số Lie $\mathfrak{g}$ cho $\widehat G$. Cho $\widehat{\exp}$ là ánh xạ mũ của $\widehat G$. Đặt $\mathfrak{t}_{\mathfrak{s}} = \mathfrak{t} \cap \mathfrak{s}$, và cho $T_S$ là xuyến tối đại của $\widetilde S$ có đại số Lie này.

*Phép nâng của $\ell_H$.* Đường đi $s \mapsto \widehat{\exp}(isH)$ là phép nâng của $\ell_H$ bắt đầu tại $e$. Theo @thm:lcor-universal-cover-group, ánh xạ đưa một lớp các vòng đến điểm cuối của phép nâng là một đẳng cấu từ $\pi_1(G, e)$ đến $\ker q$. Vậy ta phải nghiên cứu ánh xạ $H \mapsto \widehat{\exp}(2\pi iH)$ từ $X_*(T)$ đến $\ker q$. Nó là một đồng cấu, vì $\mathfrak{t}$ là abel.

*Hạt nhân.* Viết $H = H_1 + H_2$ với $H_1 \in i\mathfrak{z}$ và $H_2 \in i\mathfrak{t}_{\mathfrak{s}}$. Khi đó $\widehat{\exp}(2\pi iH)$ là cặp gồm $2\pi iH_1$ và $\exp(2\pi iH_2) \in \widetilde S$. Nó là phần tử đơn vị khi và chỉ khi $H_1 = 0$ và $H_2 \in X_*(T_S)$. Theo @lem:ccls-simply-connected-lattice, điều này có nghĩa là $H \in \mathbb{Z}\Phi^\vee$.

*Tính toàn ánh.* Mỗi phần tử của $\ker q$ nằm trong tâm của $\widehat G$. Tâm của $\widehat G$ là $\mathfrak{z} \times Z(\widetilde S)$, và $Z(\widetilde S) \subseteq T_S$ theo @cor:mtor-center. Vậy mỗi phần tử của $\ker q$ là $\widehat{\exp}(2\pi iH)$ với một $H \in i\mathfrak{t}$. Vì $q$ đưa nó đến $e$, ta có $\exp(2\pi iH) = e$ trong $G$, nên $H \in X_*(T)$.
:::

::: corollary cor:ccls-simply-connected (Các nhóm đơn liên) {lean="none: phát biểu dùng các đối nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Một nhóm Lie compact liên thông $G$ là đơn liên khi và chỉ khi $X_*(T) = \mathbb{Z}\Phi^\vee$, và cũng khi và chỉ khi $G$ nửa đơn và $X^*(T) = P$.
:::

::: proof
Phát biểu thứ nhất là @eq:ccls-pi1. Nếu $X_*(T) = \mathbb{Z}\Phi^\vee$ thì các đối nghiệm sinh ra không gian $i\mathfrak{t}$. Khi đó không có $H \ne 0$ nào trong $i\mathfrak{t}$ mà mọi nghiệm đều triệt tiêu tại đó, nên $\mathfrak{z} = 0$. Với một nhóm $G$ nửa đơn, dàn $P$ là đối ngẫu của $\mathbb{Z}\Phi^\vee$ theo @eq:ccls-weight-lattice, và $X^*(T)$ là đối ngẫu của $X_*(T)$. Vậy hai đẳng thức tương đương.
:::

::: example ex:ccls-classical-pi1 (Các nhóm cổ điển)
Ta dùng các tọa độ của @ex:mtor-classical-tori, nên $X_*(T) = \mathbb{Z}^n$ với $U(n)$, $SO(2n)$, $SO(2n + 1)$ và $Sp(n)$. Cho $\mathbf{e}_1, \dots, \mathbf{e}_n$ là cơ sở chính tắc. Nếu một nghiệm là $\alpha$ trong các tọa độ đối ngẫu thì $\alpha^\vee = 2\alpha/(\alpha, \alpha)$ với tích vô hướng thông thường, và $W$ bảo toàn tích này.

- Nhóm $U(n)$: các đối nghiệm là $\mathbf{e}_j - \mathbf{e}_k$. Chúng sinh ra dàn các vectơ nguyên có tổng bằng $0$. Vậy $\pi_1(U(n)) \cong \mathbb{Z}$, qua tổng các tọa độ.
- Nhóm $SU(n)$: ở đây $X_*(T)$ gồm các vectơ nguyên có tổng bằng $0$. Vậy $\pi_1(SU(n)) = 0$.
- Nhóm $SO(2n + 1)$: mỗi nghiệm $\pm\mathbf{e}_j \pm \mathbf{e}_k$ là đối nghiệm của chính nó, và $\pm\mathbf{e}_j$ có đối nghiệm $\pm2\mathbf{e}_j$. Chúng sinh ra dàn các vectơ nguyên có tổng chẵn. Vậy $\pi_1 \cong \mathbb{Z}/2$.
- Nhóm $SO(2n)$ với $n \ge 2$: các đối nghiệm $\pm\mathbf{e}_j \pm \mathbf{e}_k$ sinh ra cùng dàn đó, và $\pi_1 \cong \mathbb{Z}/2$. Với $n = 1$, không có đối nghiệm nào, và $\pi_1(SO(2)) \cong \mathbb{Z}$.
- Nhóm $Sp(n)$: nghiệm $\pm2\mathbf{e}_j$ có đối nghiệm $\pm\mathbf{e}_j$. Vậy $\mathbb{Z}\Phi^\vee = \mathbb{Z}^n$ và $\pi_1(Sp(n)) = 0$.

Đây là các nhóm của @thm:gsub-pi1-classical, mà ở đó ta tìm được chúng từ các mặt cầu và các dãy khớp.
:::

## Tâm

Đặt $P^\vee = \{H \in i\mathfrak{t} : \alpha(H) \in \mathbb{Z} \text{ với mọi } \alpha \in \Phi\}$. Nếu $G$ nửa đơn thì đây là dàn đối ngẫu của $\mathbb{Z}\Phi$.

::: theorem thm:ccls-center (Tâm từ các nghiệm) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $T$ là một xuyến tối đại của một nhóm Lie compact liên thông $G$.

1. Ta có $Z(G) \cong \operatorname{Hom}(X^*(T)/\mathbb{Z}\Phi, U(1))$, và $H \mapsto \exp(2\pi iH)$ cho một đẳng cấu $P^\vee/X_*(T) \cong Z(G)$.
2. Nếu $G$ nửa đơn thì $|Z(G)| \cdot |\pi_1(G)| = [P : \mathbb{Z}\Phi]$. Số này là định thức của ma trận Cartan.
3. Cho $\widetilde S$ compact và đơn liên, với các dàn $\mathbb{Z}\Phi \subseteq P$. Với mỗi dàn $L$ thỏa mãn $\mathbb{Z}\Phi \subseteq L \subseteq P$, có đúng một nhóm con $\Gamma$ của $Z(\widetilde S)$ sao cho xuyến tối đại của $\widetilde S/\Gamma$ có dàn đặc trưng $L$. Vậy các thương này tương ứng với các nhóm con của $P/\mathbb{Z}\Phi$.
:::

::: proof
*Phần 1.* Phát biểu thứ nhất là @lem:ccls-center-bound. Với $t = \exp(2\pi iH)$, ta có $e^\alpha(t) = e^{2\pi i\alpha(H)}$. Vậy $t$ nằm trong tâm khi và chỉ khi $H \in P^\vee$, và $t = e$ khi và chỉ khi $H \in X_*(T)$.

*Phần 2.* Với hai dàn $M \subseteq N$ có cùng hạng, có một cơ sở $n_1, \dots, n_r$ của $N$ và các số nguyên $d_j \ge 1$ sao cho $d_1n_1, \dots, d_rn_r$ là một cơ sở của $M$ (@prop:snf-stacked). Vậy $N/M$ và thương $M^*/N^*$ của các dàn đối ngẫu đều đẳng cấu với $\bigoplus_j \mathbb{Z}/d_j$. Với $M = \mathbb{Z}\Phi^\vee$ và $N = X_*(T)$, ta được $|\pi_1(G)| = [P : X^*(T)]$. Vì $|Z(G)| = [X^*(T) : \mathbb{Z}\Phi]$, tích của hai số này là $[P : \mathbb{Z}\Phi]$. Chỉ số này là định thức theo @prop:hwm-index.

*Phần 3.* Theo phần 1 và @lem:ccls-simply-connected-lattice, ta có $Z(\widetilde S) \cong P^\vee/\mathbb{Z}\Phi^\vee$. Vậy các nhóm con $\Gamma$ tương ứng với các dàn $L'$ thỏa mãn $\mathbb{Z}\Phi^\vee \subseteq L' \subseteq P^\vee$, và $L'$ là dàn đối đặc trưng của $\widetilde S/\Gamma$. Đối ngẫu $L$ của nó là dàn đặc trưng, và $L' \mapsto L$ là một song ánh đến các dàn nằm giữa $\mathbb{Z}\Phi$ và $P$.
:::

Dàn lớn nhất $L = P$ cho $\widetilde S$, và dàn nhỏ nhất $L = \mathbb{Z}\Phi$ cho $\widetilde S/Z(\widetilde S)$, một nhóm có tâm tầm thường. Các dàn khác nhau có thể cho các nhóm đẳng cấu, như @prop:ccls-four-groups cho thấy.

::: proposition prop:ccls-centers (Tâm của các nhóm đơn liên) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\Phi$ bất khả quy. Nhóm $P/\mathbb{Z}\Phi$ là nhóm cyclic cấp $n + 1$ với kiểu $A_n$, và có cấp $2$ với $B_n$ và $C_n$. Với $D_n$, nó là $\mathbb{Z}/4$ nếu $n$ lẻ, và là $\mathbb{Z}/2 \times \mathbb{Z}/2$ nếu $n$ chẵn. Nó có cấp $3$ với $E_6$ và cấp $2$ với $E_7$, và nó tầm thường với $E_8$, $F_4$ và $G_2$.
:::

::: proof
Các cấp là các định thức trong @prop:dynk-det. Một nhóm có cấp $1$, $2$ hoặc $3$ là nhóm cyclic. Với $A_n$, nhóm này đối ngẫu với tâm của $SU(n + 1)$, vốn là nhóm cyclic (@prop:mtor-classical). Cho kiểu là $D_n$ với $n \ge 4$. Dàn $\mathbb{Z}\Phi$ gồm các $m \in \mathbb{Z}^n$ có tổng chẵn. Một vectơ $\lambda$ nằm trong $P$ khi và chỉ khi mọi $\lambda_j \pm \lambda_k$ với $j \ne k$ là số nguyên. Vậy hoặc mọi $\lambda_j$ là số nguyên, hoặc tất cả chúng nằm trong $\tfrac{1}{2} + \mathbb{Z}$. Với $\mathbf{s} = \tfrac{1}{2}(1, \dots, 1)$, bốn lớp là các lớp của $0$, $\mathbf{e}_1$, $\mathbf{s}$ và $\mathbf{s} + \mathbf{e}_1$. Ở đây $2\mathbf{e}_1 \in \mathbb{Z}\Phi$. Vectơ $2\mathbf{s} = (1, \dots, 1)$ có tổng $n$, nên nó nằm trong $\mathbb{Z}\Phi$ khi và chỉ khi $n$ chẵn. Nếu $n$ lẻ thì lớp của $\mathbf{s}$ có cấp $4$. Nếu $n$ chẵn thì mọi lớp có cấp nhiều nhất là $2$.
:::

::: example ex:ccls-su4 (Ba nhóm của $\mathfrak{su}(4)$)
Ở đây $P/\mathbb{Z}\Phi$ là nhóm cyclic cấp $4$, nên nó có ba nhóm con. Chúng cho $SU(4)$ với $\pi_1 = 0$, $SU(4)/\{\pm I\}$ với $\pi_1 \cong \mathbb{Z}/2$, và $PSU(4) = SU(4)/Z(SU(4))$ với $\pi_1 \cong \mathbb{Z}/4$. Ba nhóm cơ bản khác nhau, nên ba nhóm này đôi một không đẳng cấu. Nhóm thứ hai là $SO(6)$: theo @thm:lcor-low-rank, nó có đại số $\mathfrak{su}(4)$, và nhóm cơ bản của nó có cấp $2$.
:::

::: check chk:ccls-pi1
1. Các đối nghiệm và $X_*(T)$ của $SO(3)$ là gì, trong tọa độ mà $X_*(T) = \mathbb{Z}$?
2. Vì sao vòng của một đối nghiệm trong $T$ có thể co lại được trong $G$, nhưng không co lại được trong $T$?
3. Nếu $G$ là một xuyến thì @thm:ccls-center nói gì về $Z(G)$?
:::
