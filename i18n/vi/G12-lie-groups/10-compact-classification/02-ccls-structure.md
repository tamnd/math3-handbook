---
title: "Cấu trúc của các nhóm compact liên thông"
source: content/G12-lie-groups/10-compact-classification/02-ccls-structure.md
source_hash: "5842ab82"
translator: agent
reviewed_by: ""
---

Nhóm $U(2)$ không phải là tích của một xuyến và $SU(2)$, nhưng gần như vậy. Mỗi ma trận unita là $zk$ với một vô hướng $z$ và $k \in SU(2)$, và chỉ các cặp $(z, k)$ và $(-z, -k)$ cho cùng một ma trận. Vậy $U(2) = (U(1) \times SU(2))/\{\pm(1, I)\}$. Mục này chứng minh rằng mỗi nhóm compact liên thông có một dạng như thế. Bước trung tâm là định lý của Weyl: nếu đại số Lie của một nhóm compact liên thông có tâm bằng $0$ thì nhóm phủ phổ dụng là compact.

## Hai bổ đề

::: lemma lem:ccls-pi1-generated (Các nhóm cơ bản hữu hạn sinh) {lean="none: Mathlib có nhóm cơ bản của một không gian, nhưng không có kết quả này cho các đa tạp compact"}
Cho $M$ là một đa tạp compact liên thông. Khi đó nhóm $\pi_1(M)$ là hữu hạn sinh.
:::

::: proof
Cho $p \colon \widetilde M \to M$ là phép phủ phổ dụng, và cho $\Gamma \cong \pi_1(M)$ là nhóm các phép biến đổi phủ của nó. Nhóm này hoán vị bắc cầu các điểm của mỗi thớ (@thm:covr-deck-group). Mỗi điểm của $\widetilde M$ có một lân cận mở với bao đóng compact. Các ảnh của các lân cận này là các tập mở phủ $M$, nên chỉ cần hữu hạn ảnh trong số đó là đủ. Cho $U$ là hợp của hữu hạn lân cận tương ứng. Khi đó $\overline U$ compact, $p(U) = M$, và các tập $\gamma U$ với $\gamma \in \Gamma$ phủ $\widetilde M$. Đặt $S = \{\gamma \in \Gamma : \gamma U \cap U \ne \varnothing\}$.

*Tập $S$ hữu hạn.* Giả sử có vô hạn phần tử $\gamma_n \in S$ khác nhau. Chọn $x_n \in U$ với $\gamma_nx_n \in U$. Sau khi chuyển sang một dãy con, ta có $x_n \to x$ và $\gamma_nx_n \to y$ trong $\overline U$. Vì $p(\gamma_nx_n) = p(x_n)$, ta được $p(x) = p(y)$, nên $y = \delta x$ với một $\delta \in \Gamma$. Cho $V$ là một lân cận mở của $x$ mà trên đó $p$ là đơn ánh. Với $n$ lớn, hai điểm $x_n$ và $\delta^{-1}\gamma_nx_n$ đều nằm trong $V$, và $p$ có cùng giá trị tại chúng. Vậy $\delta^{-1}\gamma_nx_n = x_n$. Một phép biến đổi phủ có điểm bất động là ánh xạ đồng nhất, nên $\gamma_n = \delta$ với mọi $n$ lớn. Đây là một mâu thuẫn.

*Tập $S$ sinh ra $\Gamma$.* Cho $\Gamma'$ là nhóm con mà $S$ sinh ra. Các tập mở $\bigcup_{\gamma \in \Gamma'}\gamma U$ và $\bigcup_{\gamma \notin \Gamma'}\gamma U$ phủ $\widetilde M$. Nếu chúng có một điểm chung thì $\gamma'u = \gamma u'$ với $\gamma' \in \Gamma'$, $\gamma \notin \Gamma'$ và $u, u' \in U$. Khi đó $\gamma'^{-1}\gamma \in S$, nên $\gamma \in \Gamma'$, và đây là một mâu thuẫn. Vậy hai tập rời nhau. Vì $\widetilde M$ liên thông và tập thứ nhất khác rỗng, tập thứ hai rỗng. Vậy $\Gamma' = \Gamma$.
:::

Với bổ đề thứ hai, cho $T$ là một xuyến tối đại của một nhóm compact liên thông $G$. Cho $\mathbb{Z}\Phi \subseteq X^*(T)$ là dàn mà các nghiệm sinh ra, và
$$ P = \{ \lambda \in i\mathfrak{t}^* : \lambda(\alpha^\vee) \in \mathbb{Z} \text{ với mọi } \alpha \in \Phi \} . $$ {#eq:ccls-weight-lattice}
Nếu $\mathfrak{g}$ có tâm bằng $0$ thì $\Phi$ là hệ nghiệm của $\mathfrak{g}_{\mathbb{C}}$ (@prop:mtor-roots-a9), và $P$ là dàn trọng của nó (@def:hwm-weight-lattice).

::: lemma lem:ccls-center-bound (Tâm và các dàn) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $G$ là một nhóm Lie compact liên thông với một xuyến tối đại $T$.

1. Tâm $Z(G)$ đẳng cấu với nhóm $\operatorname{Hom}(X^*(T)/\mathbb{Z}\Phi, U(1))$.
2. Ta có $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$. Nếu $\mathfrak{g}$ có tâm bằng $0$ thì $\mathbb{Z}\Phi$ có chỉ số hữu hạn trong $P$, và $|Z(G)|$ là chỉ số của $\mathbb{Z}\Phi$ trong $X^*(T)$. Vậy $|Z(G)| \le [P : \mathbb{Z}\Phi]$.
:::

::: proof
*Phần 1.* Một phần tử $t \in T$ cho đồng cấu $\lambda \mapsto e^\lambda(t)$ từ $X^*(T)$ đến $U(1)$. Với $T = U(1)^r$, ta có $X^*(T) \cong \mathbb{Z}^r$, và $t = (t_1, \dots, t_r)$ được đưa đến đồng cấu có các giá trị $t_1, \dots, t_r$ trên cơ sở. Vậy ta được một đẳng cấu từ $T$ đến $\operatorname{Hom}(X^*(T), U(1))$. Theo @eq:mtor-center-roots, $t$ nằm trong tâm khi và chỉ khi $e^\alpha(t) = 1$ với mọi $\alpha \in \Phi$. Điều này có nghĩa là đồng cấu của $t$ bằng $1$ trên $\mathbb{Z}\Phi$. Các đồng cấu như vậy là các đồng cấu của nhóm thương $X^*(T)/\mathbb{Z}\Phi$.

*Phần 2.* Các nghiệm là các phần tử của $X^*(T)$ theo định nghĩa. Theo @thm:mtor-su2-root, mỗi $\alpha^\vee$ nằm trong $X_*(T)$, và các phần tử của $X^*(T)$ có giá trị nguyên trên $X_*(T)$. Vậy $X^*(T) \subseteq P$. Nếu $\mathfrak{g}$ có tâm bằng $0$ thì chỉ số là hữu hạn theo @prop:hwm-index. Một nhóm abel hữu hạn $A$ là một tổng của các nhóm cyclic, nên $\operatorname{Hom}(A, U(1))$ có $|A|$ phần tử.
:::

## Định lý Weyl về các phép phủ hữu hạn

::: theorem thm:ccls-weyl-finite (Định lý Weyl về phép phủ phổ dụng) {lean="none: chứng minh cần nhóm phủ phổ dụng, mà Mathlib không có"}
Cho $G$ là một nhóm Lie compact liên thông mà đại số Lie của nó có tâm bằng $0$. Khi đó $\pi_1(G)$ và $Z(G)$ hữu hạn, và nhóm phủ phổ dụng $\widetilde G$ là compact.
:::

::: proof
Cận trong @lem:ccls-center-bound đúng với mỗi nhóm compact liên thông có đại số $\mathfrak{g}$. Nếu $\pi_1(G)$ vô hạn thì sẽ có các nhóm như vậy với tâm lớn tùy ý.

Cho $\Gamma \subseteq \widetilde G$ là hạt nhân của phép phủ $\widetilde G \to G$. Nó là một nhóm con rời rạc nằm trong tâm và đẳng cấu với $\pi_1(G)$ (@thm:lcor-universal-cover-group). Theo @lem:ccls-pi1-generated, nhóm abel $\Gamma$ là hữu hạn sinh. Vậy nó là một tổng hữu hạn các nhóm cyclic (@thm:snf-structure). Giả sử $\Gamma$ vô hạn. Khi đó một trong các nhóm cyclic là $\mathbb{Z}$, nên với mỗi $m \ge 1$ có một nhóm con $\Gamma_m \subseteq \Gamma$ có chỉ số $m$. Nhóm $G_m = \widetilde G/\Gamma_m$ là một nhóm Lie liên thông có đại số Lie $\mathfrak{g}$, và $G_m \to G$ là một phép phủ có $m$ lá. Một không gian có một ánh xạ phủ với hữu hạn lá đến một không gian compact thì compact. Vậy $G_m$ compact, và tâm của nó chứa $\Gamma/\Gamma_m$ gồm $m$ phần tử.

Cố định một đại số con abel tối đại $\mathfrak{t}$ của $\mathfrak{g}$. Theo @prop:mtor-maximal, nó là đại số Lie của một xuyến tối đại trong mỗi $G_m$. Các nghiệm, các đối nghiệm và $P$ chỉ phụ thuộc vào $\mathfrak{t} \subseteq \mathfrak{g}$, nên số $[P : \mathbb{Z}\Phi]$ như nhau với mọi $m$. Theo @lem:ccls-center-bound, ta được $m \le [P : \mathbb{Z}\Phi]$ với mọi $m$. Đây là một mâu thuẫn. Vậy $\Gamma$ hữu hạn, và $\widetilde G$ compact vì nó phủ $G$ với $|\Gamma|$ lá. Tâm của $G$ hữu hạn theo @lem:ccls-center-bound.
:::

Với $U(1)$, định lý sai: nhóm phủ phổ dụng của nó là $\mathbb{R}$. Vậy giả thiết tâm của đại số Lie bằng $0$ là cần thiết.

## Định lý cấu trúc

::: theorem thm:ccls-structure (Cấu trúc của các nhóm compact liên thông) {lean="none: chứng minh cần nhóm phủ phổ dụng, mà Mathlib không có"}
Cho $G$ là một nhóm Lie compact liên thông, với $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$ như trong @eq:mtor-split. Cho $A$ là thành phần đơn vị của $Z(G)$, và $\widetilde S$ là nhóm Lie đơn liên có đại số Lie $\mathfrak{s}$.

1. Nhóm $A$ là một xuyến có đại số Lie $\mathfrak{z}$, và $\widetilde S$ compact.
2. Cho $p \colon \widetilde S \to G$ là đồng cấu có đạo hàm là phép bao hàm $\mathfrak{s} \subseteq \mathfrak{g}$. Ánh xạ $m \colon A \times \widetilde S \to G$, $m(a, k) = a\,p(k)$, là một đồng cấu toàn ánh và là một ánh xạ phủ. Hạt nhân $\Gamma$ của nó hữu hạn và nằm trong tâm. Vậy
$$ G \cong (A \times \widetilde S)/\Gamma . $$ {#eq:ccls-structure}
3. Ảnh $p(\widetilde S)$ là nhóm con hoán tử $[G, G]$. Vậy $[G, G]$ là một nhóm con đóng liên thông có đại số Lie $\mathfrak{s}$, và $G = A \cdot [G, G]$.
:::

::: proof
*Phần 1.* Nhóm con $Z(G)$ đóng trong $G$ và có đại số Lie $\mathfrak{z}$ (@cor:gliea-center). Vậy $A$ là một nhóm Lie abel compact liên thông, tức là một xuyến. Dạng Killing của $\mathfrak{s}$ xác định âm. Theo @thm:lhaa-compact-algebra, có một nhóm Lie compact có đại số $\mathfrak{s}$, và ta lấy thành phần đơn vị của nó. Đại số Lie của nhóm này có tâm bằng $0$. Vậy nhóm phủ phổ dụng $\widetilde S$ của nó là compact theo @thm:ccls-weyl-finite.

*Phần 2.* Đồng cấu $p$ tồn tại theo @thm:lcor-integrate. Vì $A$ nằm trong tâm, $m$ là một đồng cấu. Đạo hàm của nó là ánh xạ $(Z, X) \mapsto Z + X$ từ $\mathfrak{z} \oplus \mathfrak{s}$ đến $\mathfrak{g}$, và ánh xạ này là song ánh. Theo @lem:lcor-covering-hom, $m$ là toàn ánh và là một ánh xạ phủ với hạt nhân rời rạc nằm trong tâm. Một nhóm con đóng rời rạc của nhóm compact $A \times \widetilde S$ là hữu hạn.

*Phần 3.* Đặt $K = p(\widetilde S)$. Nhóm con này compact, nên nó đóng, và đại số Lie của nó là $\mathfrak{s}$. Theo phần 2, ta có $G = AK$ với $A$ nằm trong tâm, nên $[G, G] = [K, K] \subseteq K$. Với bao hàm thức còn lại, ta chứng minh rằng $K$ được sinh bởi các hoán tử. Các ảnh $\varphi_\alpha(SU(2))$ với $\alpha \in \Phi$ (@thm:mtor-su2-root) nằm trong $K$. Các đại số Lie của chúng sinh ra không gian $\mathfrak{s}$, vì các phần tử $i\alpha^\vee$ sinh ra $\mathfrak{t}_{\mathfrak{s}}$ trên $\mathbb{R}$, và các không gian nghiệm cho phần còn lại. Cho $X_1, \dots, X_d$ là một cơ sở của $\mathfrak{s}$ lấy từ các đại số này. Ánh xạ $(t_1, \dots, t_d) \mapsto \exp(t_1X_1) \cdots \exp(t_dX_d)$ có đạo hàm song ánh tại $0$, nên ảnh của nó chứa một lân cận của $e$ trong $K$. Vì $K$ liên thông, các nhóm con $\varphi_\alpha(SU(2))$ sinh ra $K$. Mỗi phần tử của $SU(2)$ liên hợp với một $d(2t)$ nào đó. Với ma trận $J$ của @eq:mtor-j, ta có $Jd(t)^{-1}J^{-1} = d(t)$, nên $d(2t) = d(t)Jd(t)^{-1}J^{-1}$ là một hoán tử. Vậy $K \subseteq [G, G]$.
:::

::: corollary cor:ccls-semisimple (Các nhóm compact nửa đơn) {lean="none: chứng minh cần định lý Weyl về phép phủ phổ dụng, mà thư viện này chưa phát biểu"}
Với một nhóm Lie compact liên thông $G$, các điều sau tương đương: $\mathfrak{g}$ có tâm bằng $0$; $Z(G)$ hữu hạn; $\pi_1(G)$ hữu hạn; $G = [G, G]$. Một nhóm như vậy được gọi là nửa đơn.
:::

::: proof
Nếu $\mathfrak{z} = 0$ thì tâm và $\pi_1(G)$ hữu hạn theo @thm:ccls-weyl-finite, và $G = [G, G]$ theo @thm:ccls-structure. Bây giờ cho $\mathfrak{z} \ne 0$. Khi đó $Z(G)$ chứa xuyến $A \ne \{e\}$. Nhóm $[G, G]$ có số chiều nhỏ hơn $G$. Và $\mathfrak{z} \times \widetilde S$ là một nhóm đơn liên phủ $G$ và không compact. Vậy phép phủ có vô hạn lá, và $\pi_1(G)$ vô hạn.
:::

Với quy ước này, nhóm tầm thường là nửa đơn.

::: example ex:ccls-unitary-structure (Các nhóm unita)
Với $G = U(n)$, ta có $\mathfrak{z} = i\mathbb{R}I$ và $\mathfrak{s} = \mathfrak{su}(n)$. Vậy $A$ là nhóm các ma trận vô hướng, và $\widetilde S = SU(n)$. Hạt nhân của $m(z, k) = zk$ gồm các cặp $(\zeta^{-1}, \zeta I)$ với $\zeta^n = 1$. Vậy $U(n) \cong (U(1) \times SU(n))/(\mathbb{Z}/n)$. Với $n = 2$, ta thấy phép phủ trong các dàn của @fig:ccls-structure. Trong $i\mathfrak{t}$, ta viết $(x, y)$ thay cho $\operatorname{diag}(x, y)$. Các đối đặc trưng của $U(2)$ là các điểm của $\mathbb{Z}^2$. Các đối đặc trưng của $U(1) \times SU(2)$ là các tổ hợp nguyên của $(1, 1)$ và $(1, -1)$. Chúng tạo thành một dàn con có chỉ số $2$, và $2$ là cấp của hạt nhân.
:::

::: figure fig:ccls-structure {fig=g12-ccls-structure width=1.0}
Các đối đặc trưng trong mặt phẳng $i\mathfrak{t}$ của $U(2)$. Bên trái: nhóm phủ phổ dụng $\mathbb{R} \times SU(2)$ chỉ có các bội nguyên của đối nghiệm $(1, -1)$, tức là các điểm tô đặc. Ở giữa: $U(1) \times SU(2)$. Bên phải: $U(2)$, với mọi điểm của $\mathbb{Z}^2$. Càng nhiều điểm thì nhóm càng nhỏ.
:::

::: check chk:ccls-structure
1. Viết $SO(4)$ dưới dạng @eq:ccls-structure. Khi đó $A$, $\widetilde S$ và $\Gamma$ là gì?
2. Vì sao @lem:ccls-pi1-generated cần giả thiết $M$ compact? Hãy nêu một mặt liên thông có nhóm cơ bản không hữu hạn sinh.
3. Nhóm con $[G, G]$ là gì với $G = U(n)$?
:::
