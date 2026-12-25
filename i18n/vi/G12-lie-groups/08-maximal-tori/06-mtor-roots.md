---
title: "Các nghiệm"
source: content/G12-lie-groups/08-maximal-tori/06-mtor-roots.md
source_hash: "40c3ef3a"
translator: agent
reviewed_by: ""
---

Một xuyến tối đại $T$ tác động trên đại số Lie của $G$ bởi $\operatorname{Ad}$. Các trọng của tác động này là các nghiệm. A9 tìm chúng bằng đại số, còn ở đây chúng đến từ nhóm.

::: definition def:mtor-roots (Nghiệm) {lean="none: định nghĩa dùng biểu diễn phụ hợp của một nhóm Lie, mà Mathlib không có"}
Cho $T$ là một xuyến tối đại của một nhóm Lie compact liên thông $G$. Với $\lambda \in X^*(T)$, cho $\mathfrak{g}_\lambda$ là không gian các $Z \in \mathfrak{g}_{\mathbb{C}}$ với $\operatorname{Ad}(t)Z = e^\lambda(t)Z$ với mọi $t \in T$. Một **nghiệm của nhóm Lie compact** $G$ đối với $T$ là một trọng $\alpha \ne 0$ với $\mathfrak{g}_\alpha \ne 0$. Tập các nghiệm là $\Phi$.
:::

Các toán tử $\operatorname{Ad}(t)$ là unita với một tích vô hướng Hermite trên $\mathfrak{g}_{\mathbb{C}}$ (@thm:lhaa-averaging), và chúng giao hoán. Theo @thm:spec-commuting, có một cơ sở gồm các vectơ riêng chung. Với mỗi vectơ đó, trị riêng là một đồng cấu liên tục $T \to U(1)$, nên nó là một $e^\lambda$ nào đó. Không gian ứng với $\lambda = 0$ gồm các $Z$ với $[\mathfrak{t}, Z] = 0$. Phần thực và phần ảo của chúng giao hoán với $\mathfrak{t}$, và $\mathfrak{t}$ là abel tối đại. Vậy không gian này là $\mathfrak{t}_{\mathbb{C}}$, và
$$ \mathfrak{g}_{\mathbb{C}} = \mathfrak{t}_{\mathbb{C}} \oplus \bigoplus_{\alpha \in \Phi} \mathfrak{g}_\alpha , \qquad [H, Z] = \alpha(H)Z \;\; \text{với } H \in \mathfrak{t}_{\mathbb{C}} , \; Z \in \mathfrak{g}_\alpha . $$ {#eq:mtor-root-spaces}
Các nghiệm có giá trị thực trên $i\mathfrak{t}$. Cho $\sigma(X + iY) = X - iY$ với $X, Y \in \mathfrak{g}$. Ánh xạ $\operatorname{Ad}(t)$ giao hoán với $\sigma$, và $\overline{e^\alpha(t)} = e^{-\alpha}(t)$. Vậy $\sigma\mathfrak{g}_\alpha = \mathfrak{g}_{-\alpha}$, và cùng với $\alpha$ thì $-\alpha$ cũng là một nghiệm.

Một phần tử $t \in T$ thuộc tâm khi và chỉ khi $\operatorname{Ad}(t) = 1$ (@cor:gliea-center). Vì $Z(G) \subseteq T$ theo @cor:mtor-center, các nghiệm xác định tâm:
$$ Z(G) = \{ t \in T : e^\alpha(t) = 1 \text{ với mọi } \alpha \in \Phi \} . $$ {#eq:mtor-center-roots}

::: example ex:mtor-su3-roots (Các nhóm unita)
Cho $G = U(n)$, nên $\mathfrak{g}_{\mathbb{C}} = M(n, \mathbb{C})$ (@eq:gliea-skew-hermitian). Cho $E_{jk}$ là ma trận với một phần tử $1$ ở vị trí $(j, k)$ và các số không ở các chỗ khác. Với $t = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$ ta có $tE_{jk}t^{-1} = e^{i(\theta_j - \theta_k)}E_{jk}$. Vậy các nghiệm là các $\theta_j - \theta_k$ với $j \ne k$. Có $n(n - 1)$ nghiệm. Điều này cũng đúng với $SU(n)$, nơi $\mathfrak{g}_{\mathbb{C}}$ gồm các ma trận có vết $0$. Với $SU(3)$ có sáu nghiệm (@fig:mtor-roots), và $\dim SU(3) = 2 + 6$.
:::

::: figure fig:mtor-roots {fig=g12-mtor-roots width=1.0}
Các nghiệm của $SU(3)$, $Sp(2)$ và $SO(4)$. Mỗi cặp $\pm\alpha$ ứng với một nhóm con là một ảnh của $SU(2)$. Vậy có lần lượt ba, bốn và hai nhóm con như vậy. Hai cặp của $SO(4)$ trực giao với nhau, và các nhóm con của chúng giao hoán với nhau.
:::

## Các nghiệm của A9

A9 nghiên cứu các đại số Lie phức nửa đơn. Một nhóm compact có thể có tâm với số chiều dương, như $U(n)$. Vậy ta tách tâm ra. Theo @thm:lhaa-compact-algebra
$$ \mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s} , \qquad \mathfrak{s} = [\mathfrak{g}, \mathfrak{g}] , $$ {#eq:mtor-split}
trong đó $\mathfrak{z}$ là tâm của $\mathfrak{g}$, và dạng Killing của iđêan $\mathfrak{s}$ xác định âm.

::: proposition prop:mtor-roots-a9 (So sánh với các nghiệm của A9) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $G$ là một nhóm Lie compact liên thông với $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$ như trong @eq:mtor-split.

1. $G$ là một xuyến khi và chỉ khi $\mathfrak{s} = 0$, và khi và chỉ khi $\Phi$ rỗng.
2. Cho $\mathfrak{s} \ne 0$. Khi đó $\mathfrak{s}_{\mathbb{C}}$ là nửa đơn, $\mathfrak{t} = \mathfrak{z} \oplus \mathfrak{t}_{\mathfrak{s}}$ với $\mathfrak{t}_{\mathfrak{s}} = \mathfrak{t} \cap \mathfrak{s}$, và $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ là một [[toral-subalgebra|đại số con xuyến]] tối đại của $\mathfrak{s}_{\mathbb{C}}$. Mỗi nghiệm của $G$ bằng $0$ trên $\mathfrak{z}$. Phép hạn chế lên $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ là một song ánh từ $\Phi$ đến các nghiệm của $\mathfrak{s}_{\mathbb{C}}$ theo nghĩa của @def:rtsp-root, và các không gian nghiệm là như nhau.
3. Mỗi $\mathfrak{g}_\alpha$ có số chiều $1$, các nghiệm duy nhất trong $\Phi$ tỉ lệ với $\alpha$ là $\pm\alpha$, và $\dim G = \dim T + |\Phi|$.
:::

::: proof
*Phần 1.* Nếu $\mathfrak{s} = 0$ thì $\mathfrak{g}$ là abel, nên $G$ là abel theo @cor:gliea-center và là một xuyến. Nếu $G$ là một xuyến thì $T = G$ và $\Phi$ rỗng theo @eq:mtor-root-spaces. Nếu $\Phi$ rỗng thì $\mathfrak{g} = \mathfrak{t}$ là abel và $\mathfrak{s} = 0$.

*Phần 2.* Dạng Killing của $\mathfrak{s}_{\mathbb{C}}$ là mở rộng song tuyến tính phức của dạng Killing của $\mathfrak{s}$, nên nó không suy biến. Theo @thm:kill-cartan-semisimple, $\mathfrak{s}_{\mathbb{C}}$ là nửa đơn. Đại số con $\mathfrak{t} + \mathfrak{z}$ là abel, nên $\mathfrak{z} \subseteq \mathfrak{t}$. Nếu $H = Z + S \in \mathfrak{t}$ với $Z \in \mathfrak{z}$ và $S \in \mathfrak{s}$ thì $S = H - Z \in \mathfrak{t}$. Vậy $\mathfrak{t} = \mathfrak{z} \oplus \mathfrak{t}_{\mathfrak{s}}$.

Theo @eq:mtor-root-spaces, các phần tử của $\mathfrak{t}_{\mathfrak{s}}$ tác động trên $\mathfrak{s}_{\mathbb{C}}$ bởi các toán tử chéo hóa được, và chúng giao hoán. Vậy $(\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$ là đại số con xuyến (@prop:rtsp-commuting-toral). Một đại số con xuyến lớn hơn là abel (@prop:rtsp-toral-abelian), nên nó giao hoán với $\mathfrak{t}_{\mathfrak{s}}$, và cũng giao hoán với $\mathfrak{z}$. Theo @eq:mtor-root-spaces, nó nằm trong $\mathfrak{t}_{\mathbb{C}} \cap \mathfrak{s}_{\mathbb{C}} = (\mathfrak{t}_{\mathfrak{s}})_{\mathbb{C}}$. Vậy đại số này tối đại.

Cho $Z \in \mathfrak{g}_\alpha$ với $\alpha \in \Phi$. Vì $[\mathfrak{z}, Z] = 0$, nghiệm $\alpha$ bằng $0$ trên $\mathfrak{z}$. Vậy nó không bằng $0$ trên $\mathfrak{t}_{\mathfrak{s}}$, và các nghiệm khác nhau có các hạn chế khác nhau. Chọn $H \in \mathfrak{t}$ với $\alpha(H) \ne 0$. Khi đó $Z = \alpha(H)^{-1}[H, Z] \in \mathfrak{s}_{\mathbb{C}}$. Vậy phân tích @eq:mtor-root-spaces, hạn chế lên $\mathfrak{s}_{\mathbb{C}}$, là phân tích của @prop:rtsp-decomposition.

*Phần 3.* Đây là @thm:rtsp-dim-one và phép đếm các số chiều trong @eq:mtor-root-spaces.
:::

## Nhóm $SU(2)$ của một nghiệm

Cố định một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên, và cho $B$ là mở rộng song tuyến tính phức của nó lên $\mathfrak{g}_{\mathbb{C}}$. Vậy $B([X, Y], Z) = -B(Y, [X, Z])$. Trên $i\mathfrak{t}$, dạng $B$ xác định âm. Vậy ở đó ta dùng
$$ (H, H') = -B(H, H') , $$ {#eq:mtor-form}
đây là một tích vô hướng, và $W$ giữ nguyên nó. Với $\alpha \in \Phi$, cho $H_\alpha \in i\mathfrak{t}$ là phần tử với $(H_\alpha, H) = \alpha(H)$ với mọi $H \in i\mathfrak{t}$. [Đối nghiệm]{.idx} của $\alpha$ và phép phản xạ của $\alpha$ là
$$ \alpha^\vee = \frac{2H_\alpha}{(H_\alpha, H_\alpha)} , \qquad s_\alpha(H) = H - \alpha(H)\alpha^\vee . $$ {#eq:mtor-coroot}
Vậy $\alpha(\alpha^\vee) = 2$, và $s_\alpha$ là phép phản xạ trực giao qua siêu phẳng $\alpha = 0$.

::: theorem thm:mtor-su2-root (Đồng cấu $SU(2) \to G$ của một nghiệm) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $\alpha \in \Phi$.

1. Có một $E \in \mathfrak{g}_\alpha$ sao cho $F = -\sigma E$ thỏa mãn $[E, F] = \alpha^\vee$. Vậy $[\alpha^\vee, E] = 2E$ và $[\alpha^\vee, F] = -2F$.
2. Có một đồng cấu các nhóm Lie $\varphi_\alpha \colon SU(2) \to G$ mà đạo hàm của nó, mở rộng lên $\mathfrak{sl}(2, \mathbb{C})$, đưa các ma trận $H, E, F$ của @eq:lgp-sl2-brackets đến $\alpha^\vee, E, F$. Nó thỏa mãn
$$ \varphi_\alpha(d(t)) = \exp(it\alpha^\vee) . $$ {#eq:mtor-phi-torus}
   Vậy $\alpha^\vee \in X_*(T)$.
3. Với $J$ như trong @eq:mtor-j, phần tử $n_\alpha = \varphi_\alpha(J)$ nằm trong $N(T)$, và lớp của nó trong $W$ tác động trên $i\mathfrak{t}$ như $s_\alpha$.
4. Với $\beta \in \Phi$, số $\beta(\alpha^\vee)$ là một số nguyên, và $s_\alpha\beta = \beta - \beta(\alpha^\vee)\alpha$ là một nghiệm.
:::

::: proof
*Phần 1.* Cho $E = Y + iZ \ne 0$ nằm trong $\mathfrak{g}_\alpha$ với $Y, Z \in \mathfrak{g}$. Khi đó $\sigma E = Y - iZ \in \mathfrak{g}_{-\alpha}$, và $c = B(E, \sigma E) = \langle Y, Y \rangle + \langle Z, Z \rangle > 0$. Phần tử $D = [E, \sigma E]$ giao hoán với $\mathfrak{t}$, nên nó nằm trong $\mathfrak{t}_{\mathbb{C}}$. Ngoài ra $\sigma D = [\sigma E, E] = -D$, nên $D \in i\mathfrak{t}$. Với $H \in i\mathfrak{t}$
$$ B(H, [E, \sigma E]) = -B([E, H], \sigma E) = \alpha(H)B(E, \sigma E) = c\,\alpha(H) . $$
Vậy $(H, D) = -c\,\alpha(H)$, có nghĩa là $D = -cH_\alpha$. Với $F = -\sigma E$, ta được $[E, F] = cH_\alpha$ và $c > 0$. Nếu ta nhân $E$ với một số thực $r$ thì $c$ được nhân với $r^2$. Vậy ta có thể đạt được $c = 2/(H_\alpha, H_\alpha)$. Hai móc còn lại đúng vì $\pm\alpha(\alpha^\vee) = \pm2$.

*Phần 2.* Theo phần 1, có một đồng cấu $\psi \colon \mathfrak{sl}(2, \mathbb{C}) \to \mathfrak{g}_{\mathbb{C}}$ của các đại số Lie phức với các giá trị này. Một cơ sở của $\mathfrak{su}(2)$ là $iH$, $E - F$, $i(E + F)$, viết bằng các ma trận chuẩn. Các ảnh của chúng là
$$ i\alpha^\vee \in \mathfrak{t} , \qquad E + \sigma E = 2Y \in \mathfrak{g} , \qquad i(E - \sigma E) = -2Z \in \mathfrak{g} . $$
Vậy $\psi$ ánh xạ $\mathfrak{su}(2)$ vào $\mathfrak{g}$. Vì $SU(2) \cong S^3$ đơn liên, @thm:lcor-integrate cho $\varphi_\alpha$. Bây giờ $d(t) = \exp(itH)$ được đưa đến $\exp(it\alpha^\vee)$. Với $t = 2\pi$, đây là $\varphi_\alpha(I) = e$, nên $\alpha^\vee \in X_*(T)$.

*Phần 3.* Các lũy thừa của ma trận $J$ là $J^2 = -I$, $J^3 = -J$, nên $\exp(sJ) = \cos s\,I + \sin s\,J$ và $J = \exp(\frac\pi2J)$. Ngoài ra $J = E - F$. Do đó $n_\alpha = \exp\big( \frac\pi2(E - F) \big)$ trong $G$. Cho $H \in i\mathfrak{t}$ với $\alpha(H) = 0$. Khi đó $H$ giao hoán với $E$ và $F$, nên $\operatorname{Ad}(n_\alpha)H = H$. Trong $SU(2)$ ta có $J\operatorname{diag}(1, -1)J^{-1} = -\operatorname{diag}(1, -1)$, nên $\operatorname{Ad}(n_\alpha)\alpha^\vee = -\alpha^\vee$. Các $H$ này và $\alpha^\vee$ sinh ra $i\mathfrak{t}$, và $s_\alpha$ có cùng các giá trị trên chúng. Vậy $\operatorname{Ad}(n_\alpha) = s_\alpha$ trên $i\mathfrak{t}$. Nói riêng $\operatorname{Ad}(n_\alpha)\mathfrak{t} = \mathfrak{t}$ và $n_\alpha \in N(T)$.

*Phần 4.* Ta có $\beta \in X^*(T)$ và $\alpha^\vee \in X_*(T)$, nên $\beta(\alpha^\vee)$ là một số nguyên. Với $n \in N(T)$ có lớp $w$, ánh xạ $\operatorname{Ad}(n)$ đưa $\mathfrak{g}_\beta$ đến $\mathfrak{g}_{w\beta}$. Vậy $W$ hoán vị các nghiệm. Cuối cùng $(s_\alpha\beta)(H) = \beta(s_\alpha H) = \beta(H) - \alpha(H)\beta(\alpha^\vee)$.
:::

Đối nghiệm không phụ thuộc vào tích vô hướng: nó nằm trên đường thẳng $[\mathfrak{g}_\alpha, \mathfrak{g}_{-\alpha}]$, và $\alpha(\alpha^\vee) = 2$. Vậy nó là phần tử $h_\alpha$ của A9.

Có một cách thứ hai để thấy phần 4. Nhóm $SU(2)$ tác động trên $\mathfrak{g}_{\mathbb{C}}$ bởi $\operatorname{Ad} \circ \varphi_\alpha$, và $d(t)$ tác động trên $\mathfrak{g}_\beta$ bởi $e^{i\beta(\alpha^\vee)t}$. Vậy $\beta(\alpha^\vee)$ là một trọng của một $V_m$ nào đó (@thm:sutw-irreducible). Các trọng của $V_m$ là các số nguyên, và chúng nằm đối xứng qua $0$. Điều này cho các dây nghiệm của A9.

::: example ex:mtor-coroots (Hai phép kiểm tra thừa số)
*$U(n)$.* Với $\alpha = \theta_j - \theta_k$, lấy $E = E_{jk}$. Khi đó $\sigma E = -E_{kj}$, vì $\sigma Z = -Z^*$. Vậy $F = E_{kj}$ và $\alpha^\vee = E_{jj} - E_{kk}$. Ánh xạ $\varphi_\alpha$ đặt một ma trận của $SU(2)$ vào các hàng và các cột $j, k$. Nó là đơn ánh, và $n_\alpha$ đổi chỗ các phần tử thứ $j$ và thứ $k$ của các phần tử của $T$.

*$SO(3)$.* Cho $X_1, X_2, X_3$ là cơ sở của $\mathfrak{so}(3)$ với $[X_1, X_2] = X_3$ và các hệ thức có được bằng hoán vị vòng, nên $\exp(sX_3)$ là phép xoay góc $s$ quanh trục $z$. Khi đó $H_1 = -iX_3$ là một cơ sở của $X_*(T)$, vì $\exp(2\pi iH_1) = \exp(2\pi X_3) = e$. Phần tử $E = X_1 - iX_2$ thỏa mãn $[X_3, E] = X_2 + iX_1 = iE$, nên $[H_1, E] = E$. Do đó nghiệm $\alpha$ có $\alpha(H_1) = 1$, và $\alpha^\vee = 2H_1$. Vậy $\varphi_\alpha(d(t)) = \exp(2tX_3)$ là phép xoay góc $2t$. Ánh xạ $\varphi_\alpha$ là phủ kép của @thm:lgp-su2-so3, với hạt nhân $\{\pm I\}$. Đối nghiệm không phải là một cơ sở của $X_*(T)$, mà là hai lần một phần tử cơ sở.
:::

::: check chk:mtor-roots
1. Chứng minh rằng $\Phi$ sinh ra $i\mathfrak{t}^*$ khi và chỉ khi tâm của $G$ hữu hạn.
2. Các nhóm $SU(2)$ và $SO(3)$ có cùng đại số Lie. Với cả hai nhóm, so sánh nghiệm $\alpha$ với một phần tử cơ sở của $X^*(T)$.
3. Tìm $n_\alpha^2$ với $U(2)$ và với $SO(3)$.
:::
