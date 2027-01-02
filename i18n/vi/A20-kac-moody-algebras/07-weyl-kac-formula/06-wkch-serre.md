---
title: "Các hệ thức Serre là đủ"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/06-wkch-serre.md
source_hash: "71e7e61a"
translator: agent
reviewed_by: ""
---

Với $A$ đối xứng hóa được, các hệ thức Serre sinh ra toàn bộ iđêan $\mathfrak{r}$: đây là **định lý Gabber-Kac**. Chứng minh đặt một phần của $\mathfrak{r}$ vào các môđun Verma, nơi toán tử Casimir kiểm soát các trọng.

## Bối cảnh

Cho $A$ là một ma trận Cartan suy rộng đối xứng hóa được, với một dạng bất biến chuẩn và một vectơ Weyl $\rho$. Viết $\tilde{\mathfrak{g}} = \tilde{\mathfrak{g}}(A)$, gọi $\mathfrak{r}$ là iđêan của nó trong @thm:kmal-big-algebra, và đặt $\mathfrak{r}_\pm = \mathfrak{r} \cap \tilde{\mathfrak{n}}_\pm$. Mỗi $\mathfrak{g}(A)$-môđun là một $\tilde{\mathfrak{g}}$-môđun qua ánh xạ thương, và $\mathfrak{r}$ tác động lên nó bằng $0$.

Các phần tử Serre là các phần tử $(\operatorname{ad} e_i)^{1 - a_{ij}} e_j$ và $(\operatorname{ad} f_i)^{1 - a_{ij}} f_j$ của $\tilde{\mathfrak{g}}$ với $i \neq j$. Gọi $\mathfrak{s}$ là iđêan của $\tilde{\mathfrak{g}}$ sinh bởi các phần tử đó. Theo @thm:kmal-serre, $\mathfrak{s} \subseteq \mathfrak{r}$. Trước hết là ba điều nhỏ.

1. *$\mathfrak{r}_+$ và $\mathfrak{r}_-$ là các iđêan của $\tilde{\mathfrak{g}}$.* Cho $x \in \mathfrak{r}_+$ có trọng $\alpha$. Khi đó $[e_j, x]$ và $[h, x]$ nằm trong $\mathfrak{r}_+$. Trọng $\alpha - \alpha_j$ của $[f_j, x]$ thuộc $Q_+ \setminus \{0\}$, hoặc bằng $0$, hoặc không phải là một trọng của $\tilde{\mathfrak{g}}$. Vậy $[f_j, x]$ nằm trong $\mathfrak{r}_+$, hoặc nằm trong $\mathfrak{r} \cap \mathfrak{h} = 0$, hoặc bằng $0$. Theo đồng nhất thức Jacobi, các $y$ thỏa $[y, \mathfrak{r}_+] \subseteq \mathfrak{r}_+$ tạo thành một đại số con. Đại số con này chứa các phần tử sinh, nên nó là $\tilde{\mathfrak{g}}$. Điều tương tự đúng với $\mathfrak{r}_-$.
2. *$\mathfrak{r}$ không có thành phần nào có trọng $\pm\alpha_i$.* Theo phần 4 của @thm:kmal-big-algebra, $\tilde{\mathfrak{g}}_{-\alpha_i} = \mathbb{C}f_i$. Nếu $f_i \in \mathfrak{r}$ thì $\alpha_i^\vee = [e_i, f_i] \in \mathfrak{r} \cap \mathfrak{h} = 0$, điều này sai. Với $e_i$, áp dụng $\tilde{\omega}$.
3. *$\mathfrak{s} = \mathfrak{s}_- \oplus \mathfrak{s}_+$ với $\mathfrak{s}_\pm = \mathfrak{s} \cap \tilde{\mathfrak{n}}_\pm$.* Iđêan $\mathfrak{s}$ ổn định dưới $\operatorname{ad}\mathfrak{h}$, nên nó là tổng các thành phần trọng của nó (@lem:kmal-weight-parts), và $\mathfrak{s} \cap \mathfrak{h} \subseteq \mathfrak{r} \cap \mathfrak{h} = 0$. Ngoài ra $\mathfrak{s}_- = \mathfrak{s} \cap \mathfrak{r}_-$ là một iđêan.

## Căn $\mathfrak{r}$ bên trong các môđun Verma

Với $\lambda \in \mathfrak{h}^*$, gọi $T_\lambda$ là môđun tensor của @thm:kmal-big-algebra, với từ $1_\lambda$ có bậc $0$. Cho $v_\lambda \in M(\lambda)$ như trong @prop:ihwm-verma.

::: lemma lem:wkch-radical-verma (Căn modulo bình phương của nó) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Không gian $N = \mathfrak{r}_- / [\mathfrak{r}_-, \mathfrak{r}_-]$ là một $\tilde{\mathfrak{g}}$-môđun với tác động cho bởi móc. Nó đẳng cấu với một môđun con của $\bigoplus_j M(-\alpha_j)$. Vậy $N$ là một $\mathfrak{g}(A)$-môđun hạn chế, và $\Omega$ tác động bằng $0$ trên $N$ và trên mỗi thương của $N$.
:::

::: proof
*Kế hoạch.* Ta ánh xạ $\mathfrak{r}_-$ vào $\bigoplus_j M(-\alpha_j)$ qua môđun tensor $T_0$. Ánh xạ này tôn trọng tác động, và hạt nhân của nó chứa $[\mathfrak{r}_-, \mathfrak{r}_-]$. Định lý Poincaré, Birkhoff và Witt chứng tỏ rằng hạt nhân không lớn hơn. Rồi ta tính $\Omega$.

*Các ánh xạ vào các môđun Verma.* Cho $q_\lambda \colon T_\lambda \to M(\lambda)$ gửi từ $v_{i_1} \otimes \cdots \otimes v_{i_k}$ đến $f_{i_1} \cdots f_{i_k} v_\lambda$. Ánh xạ này giao hoán với các $f_i$ và với $\mathfrak{h}$. Nếu nó giao hoán với $e_i$ trên $a$ thì
$$ q_\lambda\big(e_i(v_k \otimes a)\big) = f_k e_i\, q_\lambda(a) + \delta_{ik}\, \alpha_i^\vee q_\lambda(a) = e_i f_k\, q_\lambda(a) , $$
vì $[e_i, f_k] = \delta_{ik}\alpha_i^\vee$. Bước cơ sở là $q_\lambda(e_i 1_\lambda) = 0 = e_i v_\lambda$, nên quy nạp theo bậc cho $q_\lambda e_i = e_i q_\lambda$. Các phần tử của $\tilde{\mathfrak{g}}$ giao hoán với $q_\lambda$ tạo thành một đại số con, nên $q_\lambda$ là một đồng cấu $\tilde{\mathfrak{g}}$-môđun. Với $u \in U(\tilde{\mathfrak{n}}_-)$, điều này cho $q_\lambda(u 1_\lambda) = \pi(u) v_\lambda$, trong đó $\pi \colon U(\tilde{\mathfrak{n}}_-) \to U(\mathfrak{n}_-)$ đến từ ánh xạ thương.

*Các từ tận cùng bằng $v_j$.* Trong $T_0$ ta có $e_i v_j = v_j \otimes e_i 1_0 + \delta_{ij}\, \alpha_i^\vee 1_0 = 0$. Gọi $T_0^{(j)}$ là bao tuyến tính của các từ tận cùng bằng $v_j$. Bằng quy nạp theo bậc, $e_i$ biến $T_0^{(j)}$ vào chính nó, nên đó là một môđun con. Ánh xạ $\varphi_j \colon w \otimes v_j \mapsto w$ là một song ánh từ $T_0^{(j)}$ lên $T_{-\alpha_j}$. Nó giữ nguyên các trọng và giao hoán với các $f_i$. Các quy tắc cho $e_i$ ở hai bên trùng nhau, với các bước cơ sở $e_i v_j = 0$ và $e_i 1_{-\alpha_j} = 0$. Vậy $\varphi_j$ là một đẳng cấu $\tilde{\mathfrak{g}}$-môđun. Gọi $p$ là tổng của các ánh xạ $q_{-\alpha_j} \circ \varphi_j$, từ $\bigoplus_j T_0^{(j)}$ vào $\bigoplus_j M(-\alpha_j)$.

*Ánh xạ $D$.* Với $x \in \mathfrak{r}_-$, phần tử $x 1_0$ có bậc dương, nên nó nằm trong $\bigoplus_j T_0^{(j)}$. Đặt $D(x) = p(x 1_0)$. Với $y \in \tilde{\mathfrak{g}}$,
$$ D([y, x]) = y\, D(x) - p\big(x\, (y 1_0)\big) . $$
Nếu $y \in \mathfrak{h}$ hoặc $y \in \tilde{\mathfrak{n}}_+$ thì $y 1_0 = 0$, vì $\tilde{\mathfrak{n}}_+$ là đại số con sinh bởi các $e_i$. Nếu $y \in \tilde{\mathfrak{n}}_-$ thì $p(x\,(y 1_0)) = x\, p(y 1_0) = 0$, vì $x \in \mathfrak{r}$ tác động bằng $0$ trên $M(-\alpha_j)$. Vậy $D$ là một đồng cấu $\tilde{\mathfrak{g}}$-môđun. Với $x, x' \in \mathfrak{r}_-$, điều này cho $D([x, x']) = x\, D(x') = 0$.

*Hạt nhân.* Viết $F = \tilde{\mathfrak{n}}_-$ và $\mathfrak{a} = \mathfrak{r}_-$. Theo phần 4 của @thm:kmal-big-algebra và @thm:pbw-free-envelope, $U(F)$ là đại số kết hợp tự do trên $f_1, \dots, f_n$. Ánh xạ $u \mapsto u 1_0$ gửi một từ theo các $f_i$ đến cùng từ đó theo các $v_i$. Cho $x \in \mathfrak{a}$, và viết $x = \sum_j u_j f_j$ với $u_j \in U(F)$. Khi đó
$$ D(x) = \sum_j q_{-\alpha_j}\big(u_j 1_{-\alpha_j}\big) = \sum_j \pi(u_j)\, v_{-\alpha_j} . $$
Giả sử $D(x) = 0$. Vì $M(-\alpha_j)$ là tự do trên $U(\mathfrak{n}_-)$ (@prop:ihwm-verma), mỗi $\pi(u_j)$ bằng $0$. Bây giờ $F/\mathfrak{a} \cong \mathfrak{n}_-$, và theo tính chất phổ dụng, hạt nhân của $\pi$ là iđêan $U(F)\mathfrak{a}U(F)$. Iđêan này bằng $\mathfrak{a}U(F)$, vì $ya = ay + [y, a]$ với $[y, a] \in \mathfrak{a}$ khi $y \in F$ và $a \in \mathfrak{a}$. Vậy $x \in \mathfrak{a}U(F)F$.

Lấy một cơ sở của $\mathfrak{a}$ và bổ sung các phần tử $c_t$ để được một cơ sở của $F$, trong đó cơ sở của $\mathfrak{a}$ đứng trước theo thứ tự. Theo @thm:pbw-theorem, áp dụng cho $\mathfrak{a}$ và cho $F$, đại số con sinh bởi $\mathfrak{a}$ là $U(\mathfrak{a})$, với các đơn thức có thứ tự $a^S$ làm một cơ sở. Ngoài ra $U(F) = \bigoplus_K U(\mathfrak{a})\, c^K$, lấy trên các đơn thức có thứ tự $c^K$ theo các $c_t$. Gọi $U(\mathfrak{a})_+$ là bao tuyến tính của các đơn thức có bậc dương trong $U(\mathfrak{a})$. Bây giờ $U(F)F$ là hạt nhân của ánh xạ $U(F) \to \mathbb{C}$ triệt tiêu $F$, nên nó là bao tuyến tính của các đơn thức $a^S c^K$ có bậc dương. Phép nhân bên trái với $a \in \mathfrak{a}$ biến $U(\mathfrak{a})c^K$ vào chính nó. Vậy $\mathfrak{a}U(F)F$ nằm trong $(U(\mathfrak{a})_+)^2 \oplus \bigoplus_{K \neq 0} U(\mathfrak{a})c^K$, và $x \in (U(\mathfrak{a})_+)^2$, phần ứng với $K = 0$.

Ánh xạ $\mathfrak{a} \to \mathfrak{a}/[\mathfrak{a}, \mathfrak{a}]$ cho một đồng cấu đại số từ $U(\mathfrak{a})$ vào $U(\mathfrak{a}/[\mathfrak{a}, \mathfrak{a}])$. Đại số sau là đại số đa thức $S(\mathfrak{a}/[\mathfrak{a}, \mathfrak{a}])$ (@sec:pbw-opening). Đồng cấu này gửi $(U(\mathfrak{a})_+)^2$ vào bậc ít nhất $2$, và gửi $x$ đến lớp của nó ở bậc $1$. Vậy lớp này bằng $0$, và $x \in [\mathfrak{a}, \mathfrak{a}]$.

*Toán tử Casimir.* Vậy $D$ cho một ánh xạ đơn ánh từ $N$ vào $\bigoplus_j M(-\alpha_j)$, và $\mathfrak{r}$ tác động bằng $0$ trên $N$. Ảnh là một môđun hạn chế, vì mỗi $M(\lambda)$ là hạn chế (@lem:ivbf-generated). Theo @cor:ivbf-value và @eq:ivbf-coroot, $\Omega$ tác động trên $M(-\alpha_j)$ bằng
$$ (\alpha_j \mid \alpha_j) - 2(\rho \mid \alpha_j) = (\alpha_j \mid \alpha_j)\big(1 - \langle \rho, \alpha_j^\vee \rangle\big) = 0 . $$
Công thức @eq:ivbf-casimir định nghĩa $\Omega$ trên mọi môđun hạn chế, nên các đồng cấu môđun giao hoán với nó. Do đó $\Omega = 0$ trên $N$ và trên các thương của nó.
:::

## Các trọng thấp nhất của căn $\mathfrak{r}$

::: lemma lem:wkch-radical-weights (Các trọng thấp nhất của căn) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $\mathfrak{i} \subseteq \mathfrak{r}_-$ là một iđêan của $\tilde{\mathfrak{g}}$ với $\mathfrak{i} \neq \mathfrak{r}_-$. Cho $-\alpha$ là một trọng của $\mathfrak{r}_-/\mathfrak{i}$ có chiều cao nhỏ nhất. Khi đó $\alpha$ không phải là một nghiệm đơn, và $|\alpha|^2 = 2(\rho \mid \alpha)$.
:::

::: proof
Các iđêan của $\tilde{\mathfrak{g}}$ là tổng các thành phần trọng của chúng. Nếu $\beta + \gamma = \alpha$ với $\beta, \gamma \in Q_+ \setminus \{0\}$ thì $\operatorname{ht}\beta < \operatorname{ht}\alpha$, nên $(\mathfrak{r}_-)_{-\beta} \subseteq \mathfrak{i}$. Do đó $[\mathfrak{r}_-, \mathfrak{r}_-]_{-\alpha} \subseteq \mathfrak{i}$. Chọn $x \in (\mathfrak{r}_-)_{-\alpha}$ với $x \notin \mathfrak{i}$. Lớp $u$ của nó trong thương $\mathfrak{r}_-/(\mathfrak{i} + [\mathfrak{r}_-, \mathfrak{r}_-])$ của $N$ khác $0$.

Phần tử $[e_i, x]$ nằm trong $\mathfrak{r}_-$, với trọng $-\alpha + \alpha_i$. Nếu $\alpha - \alpha_i \in Q_+ \setminus \{0\}$ thì chiều cao của nó nhỏ hơn, nên $[e_i, x] \in \mathfrak{i}$. Nếu không thì $-\alpha + \alpha_i$ không phải là một trọng của $\tilde{\mathfrak{n}}_-$, và $[e_i, x] = 0$. Vậy $e_i u = 0$ với mọi $i$, và $u$ sinh ra một môđun như trong @eq:ivbf-top với $\Lambda = -\alpha$. Theo @cor:ivbf-value và @lem:wkch-radical-verma,
$$ 0 = \Omega u = (-\alpha \mid -\alpha + 2\rho)\, u = \big(|\alpha|^2 - 2(\rho \mid \alpha)\big)\, u . $$
Cuối cùng, $\alpha$ không phải là nghiệm đơn theo điều 2.
:::

Lấy $\mathfrak{i}$ là iđêan sinh bởi các thành phần $(\mathfrak{r}_-)_{-\alpha}$ với $|\alpha|^2 = 2(\rho \mid \alpha)$. Bổ đề chứng tỏ rằng $\mathfrak{i} = \mathfrak{r}_-$: nếu không thì trọng $-\alpha$ trong bổ đề sẽ thỏa $(\mathfrak{r}_-)_{-\alpha} \subseteq \mathfrak{i}$. Theo ngôn ngữ của @sec:wkch-linkage, các trọng thấp nhất của $\mathfrak{r}_-$ nằm trong $S(0)$, vì $|{-\alpha} + \rho|^2 = |\rho|^2$ nghĩa là $|\alpha|^2 = 2(\rho \mid \alpha)$.

Các phần tử Serre có các trọng như vậy. Cho $m = 1 - a_{ij}$ và $\alpha = m\alpha_i + \alpha_j$. Theo @eq:ivbf-coroot, $2(\alpha_i \mid \alpha_j) = a_{ij}(\alpha_i \mid \alpha_i)$, nên
$$ |\alpha|^2 = \big(m^2 + m a_{ij}\big)(\alpha_i \mid \alpha_i) + (\alpha_j \mid \alpha_j) = m(\alpha_i \mid \alpha_i) + (\alpha_j \mid \alpha_j) = 2(\rho \mid \alpha) . $$
Với $\mathfrak{sl}_3$ và $(\operatorname{ad} f_1)^2 f_2$, cả hai vế đều bằng $6$. @fig:wkch-radical vẽ căn $\mathfrak{r}$ với $a_{12} = a_{21} = -3$, cùng với đường cong $|\beta|^2 = 2(\rho \mid \beta)$.

::: figure fig:wkch-radical {fig=a20-wkch-radical width=0.6}
Các bậc $(a, b)$ của $\tilde{\mathfrak{n}}_-$ với $a_{12} = a_{21} = -3$ và $a, b \le 7$. Chấm rỗng: $\mathfrak{r}$ bằng $0$ tại đó. Chấm đặc: $\mathfrak{r}$ khác $0$; số chiều của nó bằng số chiều của đại số Lie tự do trừ $m(a, b)$. Đường cong là $a^2 + b^2 - 3ab = a + b$. Các chấm đặc thấp nhất là các bậc Serre $(4, 1)$ và $(1, 4)$, nằm trên đường cong.
:::

## Định lý

::: theorem thm:wkch-gabber-kac (Định lý Gabber-Kac) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng đối xứng hóa được. Khi đó các phần tử Serre sinh ra $\mathfrak{r}$ như một iđêan của $\tilde{\mathfrak{g}}(A)$. Vậy $\mathfrak{g}(A)$ là đại số Lie với các phần tử sinh $e_i$, $f_i$ và $\mathfrak{h}$, các hệ thức @eq:kmal-relations và các hệ thức Serre @eq:kmal-serre.
:::

::: proof
Ta chứng minh $\mathfrak{s} = \mathfrak{r}$. Theo điều 3, chỉ cần chứng minh $\mathfrak{s}_- = \mathfrak{r}_-$ và $\mathfrak{s}_+ = \mathfrak{r}_+$.

Giả sử $\mathfrak{s}_- \neq \mathfrak{r}_-$. Cho $-\alpha$ là một trọng của $\mathfrak{r}_-/\mathfrak{s}_-$ có chiều cao nhỏ nhất; khi đó $|\alpha|^2 = 2(\rho \mid \alpha)$ theo @lem:wkch-radical-weights. Trong $\mathfrak{g}^1 = \tilde{\mathfrak{g}}/\mathfrak{s}$, các hệ thức Serre đúng. Chứng minh của @prop:kmal-locally-nilpotent chỉ dùng các hệ thức này và @eq:kmal-relations, nên $\operatorname{ad} e_i$ và $\operatorname{ad} f_i$ lũy linh địa phương trên $\mathfrak{g}^1$.

Vì $\mathfrak{s} \cap \mathfrak{r}_- = \mathfrak{s}_-$, môđun $\mathfrak{r}_-/\mathfrak{s}_-$ là một môđun con của $\mathfrak{g}^1$. Nó là tổng các không gian trọng của nó, nên @lem:rirt-integrable-invariant áp dụng được cho nó, với $E = \operatorname{ad} e_i$ và $F = \operatorname{ad} f_i$, và tập các trọng của nó ổn định dưới $W$. Khi đó $r_i(-\alpha) = -\alpha + \langle \alpha, \alpha_i^\vee \rangle \alpha_i$ là một trọng, nên nó thuộc $-Q_+$, với chiều cao $\operatorname{ht}\alpha - \langle \alpha, \alpha_i^\vee \rangle$. Vì chiều cao của $\alpha$ là nhỏ nhất, $\langle \alpha, \alpha_i^\vee \rangle \le 0$ với mọi $i$.

Viết $\alpha = \sum_i k_i \alpha_i$ với mọi $k_i \ge 0$ và có một $i$ sao cho $k_i > 0$. Theo @eq:ivbf-coroot,
$$ |\alpha|^2 = \sum_i k_i\, \frac{(\alpha_i \mid \alpha_i)}{2}\, \langle \alpha, \alpha_i^\vee \rangle \le 0 , \qquad 2(\rho \mid \alpha) = \sum_i k_i\, (\alpha_i \mid \alpha_i) > 0 . $$
Điều này mâu thuẫn với $|\alpha|^2 = 2(\rho \mid \alpha)$. Vậy $\mathfrak{s}_- = \mathfrak{r}_-$.

Ánh xạ $\tilde{\omega}$ của Chương 2 gửi mỗi phần tử Serre đến $\pm$ một phần tử Serre, nên $\tilde{\omega}(\mathfrak{s}) = \mathfrak{s}$. Ngoài ra $\tilde{\omega}(\mathfrak{r}) = \mathfrak{r}$, và $\tilde{\omega}$ đổi chỗ $\tilde{\mathfrak{n}}_+$ và $\tilde{\mathfrak{n}}_-$. Do đó $\mathfrak{s}_+ = \tilde{\omega}(\mathfrak{s}_-) = \tilde{\omega}(\mathfrak{r}_-) = \mathfrak{r}_+$.
:::

Vậy với $A$ đối xứng hóa được, hai iđêan của @pit:kmal-serre-not-definition bằng nhau. Chứng minh cần dạng bất biến, thông qua $\Omega$.

## Định lý Serre

Trường hợp hữu hạn cho định lý mà A9 chỉ phát biểu, không chứng minh.

::: corollary cor:wkch-serre (Định lý Serre) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Cho $C$ là ma trận Cartan của một hệ nghiệm $\Phi$ (@def:dynk-cartan-matrix), và cho $A = C^T$. Khi đó đại số $L(C)$ của @def:dynk-serre-relations đẳng cấu với $\mathfrak{g}(A)$, qua $h_i \mapsto \alpha_i^\vee$. Điều này chứng minh @thm:dynk-serre.
:::

::: proof
Các phần tử của ma trận là $a_{ij} = c_{ji} = 2(\alpha_i, \alpha_j)/(\alpha_i, \alpha_i)$, nên $A$ là một ma trận Cartan suy rộng. Vậy $A = DB$, với $D$ là ma trận đường chéo có các phần tử $2/(\alpha_i, \alpha_i)$ và $B$ là ma trận xác định dương của các tích vô hướng. Do đó $A$ đối xứng hóa được và có kiểu hữu hạn (@thm:gcmx-form), và $\det A = \det D \det B \neq 0$. Do đó $\mathfrak{h}$ có cơ sở $\alpha_1^\vee, \dots, \alpha_n^\vee$. Qua $h_i \mapsto \alpha_i^\vee$, các hệ thức (S1) đến (S3) là @eq:kmal-relations, vì $[\alpha_i^\vee, e_j] = a_{ij} e_j = c_{ji} e_j$. Các hệ thức (S4) là các phần tử Serre. Vậy $L(C) = \tilde{\mathfrak{g}}(A)/\mathfrak{s} = \mathfrak{g}(A)$ theo @thm:wkch-gabber-kac.

Theo @cor:rirt-finite-dimensional, $\mathfrak{g}(A)$ có chiều hữu hạn và $\Delta$ hữu hạn. Cho $I \neq 0$ là một iđêan abel. Theo @sec:kmal-algebra, $I$ chứa một $h \in \mathfrak{h}$ nào đó với $h \neq 0$. Vì $\det A \neq 0$, các $\alpha_i$ tạo thành một cơ sở của $\mathfrak{h}^*$, nên có một $i$ sao cho $\langle \alpha_i, h \rangle \neq 0$. Khi đó $e_i = [h, e_i]/\langle \alpha_i, h \rangle$ và $f_i$ nằm trong $I$, và $[e_i, f_i] = \alpha_i^\vee \neq 0$. Vậy $I$ không abel, và $\mathfrak{g}(A)$ nửa đơn.

Không gian $\mathfrak{h}$ là một đại số con xuyến, vì mỗi $\operatorname{ad} h$ có ma trận chéo trong một cơ sở gồm các vectơ nghiệm. Một đại số con xuyến chứa $\mathfrak{h}$ là abel (@prop:rtsp-toral-abelian), nên nó nằm trong $\mathfrak{g}_0 = \mathfrak{h}$. Vậy $\mathfrak{h}$ là tối đại, và các nghiệm của nó tạo thành tập $\Delta$, một hệ nghiệm (@thm:rsys-from-lie). Mỗi nghiệm thuộc $Q_+$ hoặc thuộc $-Q_+$, và các $\alpha_i$ độc lập tuyến tính, nên $\Pi$ là một cơ sở. Đối nghiệm của $\alpha_i$ là phần tử của $[\mathfrak{g}_{\alpha_i}, \mathfrak{g}_{-\alpha_i}]$ tại đó $\alpha_i$ nhận giá trị $2$ (@def:rtsp-coroot), nên nó là $\alpha_i^\vee$. Do đó ma trận Cartan của $\Pi$ có các phần tử $\langle \alpha_i, \alpha_j^\vee \rangle = a_{ji} = c_{ij}$. Theo @thm:dynk-cartan-determines, $\Delta$ đẳng cấu với $\Phi$.
:::

Hệ quả này lấp một chỗ hổng của A9. Ở đó @thm:dynk-serre chỉ được phát biểu, không chứng minh, và định lý đẳng cấu (@thm:dynk-isomorphism) cùng với sự tồn tại của năm đại số ngoại lệ dựa trên nó. Lập luận này không luẩn quẩn. Từ A9, chứng minh lấy @prop:rtsp-toral-abelian, @thm:rsys-from-lie và @thm:dynk-cartan-determines, các kết quả đứng trước định lý Serre ở đó. Các kết quả của các chương trước dẫn đến @thm:wkch-gabber-kac không dùng định lý Serre, cũng không dùng định lý đẳng cấu.

Với $\mathfrak{sl}_3$, điều này nói rằng: sáu phần tử sinh, các hệ thức (S1) đến (S3), và bốn hệ thức $(\operatorname{ad} e_1)^2 e_2 = (\operatorname{ad} e_2)^2 e_1 = 0$ và $(\operatorname{ad} f_1)^2 f_2 = (\operatorname{ad} f_2)^2 f_1 = 0$ cho một đại số có chiều $8$. Không có (S4), đại số $\tilde{\mathfrak{g}}$ có chiều vô hạn.

::: check chk:wkch-serre

1. Với $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$, hãy tìm bậc của các phần tử Serre trong $\tilde{\mathfrak{n}}_-$, và kiểm tra $|\alpha|^2 = 2(\rho \mid \alpha)$ với chúng.
2. Với $\mathfrak{sl}_3$, hãy tìm các bậc có chiều cao $3$ tại đó $\mathfrak{r}_-$ khác $0$, và số chiều của $\mathfrak{r}_-$ tại các bậc đó.
:::
