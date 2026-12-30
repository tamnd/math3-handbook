---
title: "Nhóm Weyl"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/02-rirt-weyl.md
source_hash: "9e4f6c03"
translator: agent
reviewed_by: ""
---

Mỗi nghiệm đơn cho một phép phản xạ của $\mathfrak{h}^*$. Ba hàm mũ của $e_i$ và $f_i$ biến phép phản xạ này thành một tự đẳng cấu, nên các phép phản xạ hoán vị các nghiệm và giữ nguyên bội của chúng.

Trong chương này, $A$ là một ma trận Cartan suy rộng cỡ $n$, với một thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$, và $\mathfrak{g} = \mathfrak{g}(A)$. Ta viết $\langle \lambda, h \rangle$ cho giá trị của $\lambda \in \mathfrak{h}^*$ tại $h \in \mathfrak{h}$, nên $a_{ij} = \langle \alpha_j, \alpha_i^\vee \rangle$. Đặt $Q = \bigoplus_i \mathbb{Z}\alpha_i$ và $Q_+ = \sum_i \mathbb{Z}_{\ge 0}\alpha_i$. Với $\alpha = \sum_i k_i\alpha_i \in Q$, chiều cao là $\operatorname{ht}\alpha = \sum_i k_i$, và giá $\operatorname{supp}\alpha$ là tập các $i$ có $k_i \neq 0$. Ta viết $\alpha \ge \beta$ khi $\alpha - \beta \in Q_+$. Các nghiệm $\Delta = \Delta_+ \cup \Delta_-$ và các bội là các đối tượng của @def:kmal-kac-moody.

## Các phép phản xạ đơn

::: definition def:rirt-weyl-group (Nhóm Weyl của một đại số Kac-Moody) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Với mỗi $i$, *phép phản xạ đơn* $r_i$ của $\mathfrak{h}^*$ là $r_i(\lambda) = \lambda - \langle \lambda, \alpha_i^\vee \rangle \alpha_i$. Nhóm con $W$ của $GL(\mathfrak{h}^*)$ sinh bởi $r_1, \dots, r_n$ là **nhóm Weyl của đại số Kac-Moody** $\mathfrak{g}(A)$.
:::

Vì $\langle \alpha_i, \alpha_i^\vee \rangle = 2$, ta có $r_i(\alpha_i) = -\alpha_i$, và $r_i$ cố định mỗi $\lambda$ có $\langle \lambda, \alpha_i^\vee \rangle = 0$. Vậy $r_i^2 = 1$. Trên các nghiệm đơn, $r_i(\alpha_j) = \alpha_j - a_{ij}\alpha_i$. Các phần tử $a_{ij}$ là số nguyên, nên $W$ đưa $Q$ lên chính nó. Với ma trận $(2, -4; -1, 2)$ có các chỉ số $0$ và $1$, điều này cho $r_0(\alpha_1) = \alpha_1 + 4\alpha_0$ và $r_1(\alpha_0) = \alpha_0 + \alpha_1$. Vectơ $\delta = 2\alpha_0 + \alpha_1$ có $\langle \delta, \alpha_0^\vee \rangle = 4 - 4 = 0$ và $\langle \delta, \alpha_1^\vee \rangle = -2 + 2 = 0$, nên cả hai phép phản xạ cố định nó.

Nhóm $W$ cũng tác động trên $\mathfrak{h}$. Định nghĩa $wh$ bởi $\langle \lambda, wh \rangle = \langle w^{-1}\lambda, h \rangle$ với mọi $\lambda$. Khi đó
$$ \langle w\lambda, wh \rangle = \langle \lambda, h \rangle , \qquad r_i(h) = h - \langle \alpha_i, h \rangle \alpha_i^\vee . $$ {#eq:rirt-pairing}
Với công thức thứ hai, $\langle r_i\lambda, h \rangle = \langle \lambda, h \rangle - \langle \lambda, \alpha_i^\vee \rangle \langle \alpha_i, h \rangle = \langle \lambda, h - \langle \alpha_i, h \rangle \alpha_i^\vee \rangle$, và $r_i^{-1} = r_i$. Với $A_1^{(1)}$, các công thức @eq:rirt-a11-reflections là tác động trên $Q$, và chúng cho thấy $W$ vô hạn.

## Hàm mũ trong một biểu diễn

Cho $V$ là một không gian vectơ và $X$ là một [[locally-nilpotent-operator|toán tử lũy linh địa phương]] trên $V$. Với $v \in V$, tổng $\exp(X)v = \sum_{k \ge 0} X^kv/k!$ là hữu hạn, nên $\exp X$ là một ánh xạ tuyến tính. Các ánh xạ $X$ và $-X$ giao hoán, nên $\exp(X)\exp(-X)v = \sum_{a, b}X^a(-X)^bv/(a!\,b!) = v$, và $\exp X$ khả nghịch.

Cho $Y$ là một toán tử thỏa $(\operatorname{ad} X)^NY = 0$ với một $N$ nào đó, trong đó $\operatorname{ad}X(Y) = XY - YX$. Phép nhân bên trái và phép nhân bên phải với $X$ giao hoán, và hiệu của chúng là $\operatorname{ad}X$. Công thức nhị thức cho $X^a = (\operatorname{ad}X + \text{phép nhân bên phải})^a$ cho $X^aY = \sum_k \binom{a}{k}((\operatorname{ad}X)^kY)X^{a - k}$. Lấy tổng theo $a$, trên từng vectơ, ta được
$$ \exp(X)\, Y \exp(-X) = \sum_{k \ge 0} \frac{(\operatorname{ad}X)^kY}{k!} . $$ {#eq:rirt-conjugate}

::: lemma lem:rirt-integrable-invariant (Các trọng dưới một phép phản xạ đơn) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $\mathfrak{h}$ tác động trên một không gian vectơ $V$, và đặt $V_\lambda = \{v : hv = \langle \lambda, h \rangle v \text{ với mọi } h\}$. Cố định $i$, và cho $E$ và $F$ là các toán tử lũy linh địa phương trên $V$ thỏa
$$ EF - FE = \alpha_i^\vee, \qquad hE - Eh = \langle \alpha_i, h \rangle E, \qquad hF - Fh = -\langle \alpha_i, h \rangle F \qquad (h \in \mathfrak{h}) . $$
Khi đó $\sigma = \exp(F)\exp(-E)\exp(F)$ khả nghịch, và nó đưa $V_\lambda$ lên $V_{r_i\lambda}$ với mọi $\lambda$. Nếu có $E$ và $F$ như vậy với mọi $i$ và $V = \bigoplus_\lambda V_\lambda$, thì tập các trọng bất biến dưới $W$, và $V_{w\lambda}$ và $V_\lambda$ là các không gian vectơ đẳng cấu với mọi $w \in W$.
:::

Các không gian $V_\lambda$ có thể có chiều vô hạn. Vì vậy “các bội bằng nhau” nghĩa là có một song ánh tuyến tính $V_\lambda \to V_{w\lambda}$.

::: proof
Ánh xạ $\sigma$ là một tích của các ánh xạ khả nghịch, với $\sigma^{-1} = \exp(-F)\exp(E)\exp(-F)$. Ta chỉ ra $\sigma^{-1}h\sigma = r_i(h)$ với $h \in \mathfrak{h}$, như các toán tử trên $V$.

Viết $H$ cho tác động của $\alpha_i^\vee$. Khi đó $\operatorname{ad}F(H) = 2F$, $\operatorname{ad}E(H) = -2E$, $\operatorname{ad}E(F) = H$ và $(\operatorname{ad}E)^2F = -2E$, và các lũy thừa tiếp theo bằng không. Dùng @eq:rirt-conjugate ba lần, ta được
$$ \begin{aligned} \exp(-F)H\exp(F) &= H - 2F , \\ \exp(E)(H - 2F)\exp(-E) &= (H - 2E) - 2(F + H - E) = -H - 2F , \\ \exp(-F)(-H - 2F)\exp(F) &= -(H - 2F) - 2F = -H . \end{aligned} $$
Vậy $\sigma^{-1}H\sigma = -H = r_i(\alpha_i^\vee)$. Mỗi $h \in \mathfrak{h}$ có dạng $h' + \frac12\langle \alpha_i, h \rangle \alpha_i^\vee$ với $\langle \alpha_i, h' \rangle = 0$. Toán tử $h'$ giao hoán với $E$ và $F$, nên $\sigma^{-1}h'\sigma = h' = r_i(h')$. Do tính tuyến tính, $\sigma^{-1}h\sigma = r_i(h)$.

Cho $v \in V_\lambda$. Khi đó $h\sigma v = \sigma(\sigma^{-1}h\sigma)v = \langle \lambda, r_ih \rangle \sigma v = \langle r_i\lambda, h \rangle \sigma v$ theo @eq:rirt-pairing, nên $\sigma V_\lambda \subseteq V_{r_i\lambda}$. Thay $h$ bằng $r_ih$ trong $\sigma^{-1}h\sigma = r_ih$, ta được $\sigma h\sigma^{-1} = r_ih$, và cùng lập luận ấy cho $\sigma^{-1}V_{r_i\lambda} \subseteq V_\lambda$. Vậy $\sigma$ đưa $V_\lambda$ lên $V_{r_i\lambda}$. Với $w = r_{i_1}\cdots r_{i_s}$, ta hợp các song ánh ứng với $s$ chữ cái.
:::

## Các nghiệm

Lấy $V = \mathfrak{g}$ với tác động phụ hợp, $E = \operatorname{ad}e_i$ và $F = \operatorname{ad}f_i$. Khi đó $[\operatorname{ad}e_i, \operatorname{ad}f_i] = \operatorname{ad}[e_i, f_i] = \operatorname{ad}\alpha_i^\vee$, và $[\operatorname{ad}h, \operatorname{ad}e_i] = \operatorname{ad}[h, e_i] = \langle \alpha_i, h \rangle \operatorname{ad}e_i$. Theo @prop:kmal-locally-nilpotent, $\operatorname{ad}e_i$ và $\operatorname{ad}f_i$ lũy linh địa phương, nên ta áp dụng được bổ đề, với $V_\alpha = \mathfrak{g}_\alpha$ và $V_0 = \mathfrak{h}$. Đặt
$$ \sigma_i = \exp(\operatorname{ad}f_i)\exp(-\operatorname{ad}e_i)\exp(\operatorname{ad}f_i) . $$
Hàm mũ của một phép suy dẫn lũy linh địa phương $D$ là một tự đẳng cấu, theo công thức Leibniz $D^N[y, z] = \sum_p \binom{N}{p}[D^py, D^{N-p}z]$. Vậy $\sigma_i$ là một tự đẳng cấu của $\mathfrak{g}$. Nó đưa $\mathfrak{h} = \mathfrak{g}_0$ lên chính nó. Phép tính trong chứng minh trên, làm trong $\mathfrak{g}$ với $e_i, f_i, \alpha_i^\vee$ thay cho $E, F, H$, cho $\sigma_i^{-1}(\alpha_i^\vee) = -\alpha_i^\vee$, và $\sigma_i^{-1}(h') = h'$ khi $\langle \alpha_i, h' \rangle = 0$. Áp dụng $\sigma_i$, ta được $\sigma_i(\alpha_i^\vee) = -\alpha_i^\vee$ và $\sigma_i(h') = h'$. Vậy $\sigma_i$ tác động trên $\mathfrak{h}$ như $r_i$.

::: theorem thm:rirt-weyl-roots (Nhóm Weyl hoán vị các nghiệm) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $w \in W$. Khi đó có một tự đẳng cấu $\sigma$ của $\mathfrak{g}$ tác động trên $\mathfrak{h}$ như $w$ và đưa $\mathfrak{g}_\alpha$ lên $\mathfrak{g}_{w\alpha}$ với mỗi $\alpha$. Nói riêng, $w(\Delta) = \Delta$, và $\operatorname{mult} w\alpha = \operatorname{mult}\alpha$ với mọi nghiệm $\alpha$.
:::

::: proof
Viết $w = r_{i_1}\cdots r_{i_s}$ và đặt $\sigma = \sigma_{i_1}\cdots\sigma_{i_s}$. Mỗi $\sigma_i$ tác động trên $\mathfrak{h}$ như $r_i$, và theo bổ đề nó đưa $\mathfrak{g}_\alpha$ lên $\mathfrak{g}_{r_i\alpha}$. Lấy hợp thành của chúng.
:::

::: definition def:rirt-real-imaginary (Nghiệm thực và nghiệm ảo) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Một **nghiệm thực** là một phần tử của $\Delta^{\mathrm{re}} = W\Pi$, tập các $w(\alpha_i)$ với $w \in W$. Một **nghiệm ảo** là một nghiệm không phải là nghiệm thực. Ta viết $\Delta^{\mathrm{im}} = \Delta \setminus \Delta^{\mathrm{re}}$ và $\Delta^{\mathrm{re}}_\pm = \Delta^{\mathrm{re}} \cap \Delta_\pm$, $\Delta^{\mathrm{im}}_\pm = \Delta^{\mathrm{im}} \cap \Delta_\pm$.
:::

Theo định lý, các nghiệm thực là nghiệm. Vì $-w(\alpha_i) = wr_i(\alpha_i)$, ta có $\Delta^{\mathrm{re}} = -\Delta^{\mathrm{re}}$. Phép đối hợp Chevalley cho $\Delta = -\Delta$ (@def:kmal-kac-moody), nên $\Delta^{\mathrm{im}} = -\Delta^{\mathrm{im}}$. Cả hai tập đều bất biến dưới $W$. Với $A_1^{(1)}$, mục mở đầu đã chỉ ra $\Delta^{\mathrm{re}} = \{\pm\alpha_1 + n\delta\}$, và @cor:rirt-affine-imaginary sẽ chỉ ra rằng các $n\delta$ với $n \neq 0$ là nghiệm ảo.

## Một phép phản xạ và các nghiệm dương

::: lemma lem:rirt-simple-permutes (Một phép phản xạ đơn và các nghiệm dương) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Phép phản xạ $r_i$ gửi $\alpha_i$ đến $-\alpha_i$ và hoán vị $\Delta_+ \setminus \{\alpha_i\}$.
:::

::: proof
Cho $\alpha = \sum_j k_j\alpha_j \in \Delta_+$ với $\alpha \neq \alpha_i$. Bội dương duy nhất của $\alpha_i$ mà là một nghiệm là chính $\alpha_i$ (@def:kmal-kac-moody), nên $k_j > 0$ với một $j \neq i$ nào đó. Nghiệm $r_i\alpha = \alpha - \langle \alpha, \alpha_i^\vee \rangle \alpha_i$ có cùng hệ số $k_j$. Mọi nghiệm nằm trong $Q_+$ hoặc trong $-Q_+$, nên $r_i\alpha \in \Delta_+ \setminus \{\alpha_i\}$. Vì $r_i^2 = 1$, ánh xạ này là một song ánh.
:::

## Các dây nghiệm

::: proposition prop:rirt-string (Dây nghiệm) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $\beta \in \Delta$ và $\beta \neq \pm\alpha_i$. Các số nguyên $k$ có $\beta + k\alpha_i \in \Delta$ lập thành một đoạn $-p \le k \le q$ với $p, q \ge 0$ và $p - q = \langle \beta, \alpha_i^\vee \rangle$. Phép phản xạ $r_i$ gửi $\beta + k\alpha_i$ đến $\beta + (q - p - k)\alpha_i$, nên nó đảo ngược dây.
:::

::: proof
Vì $\beta \neq \pm\alpha_i$ và không bội nào khác của $\alpha_i$ là nghiệm, $\beta$ có một hệ số $k_j \neq 0$ với $j \neq i$. Mọi $\beta + k\alpha_i$ có cùng hệ số này. Vậy các nghiệm trong số đó cùng nằm trong $\Delta_+$ hoặc cùng nằm trong $\Delta_-$, và tập các $k$ của chúng bị chặn ở một phía. Theo @thm:rirt-weyl-roots, tập này bất biến dưới $k \mapsto -\langle \beta, \alpha_i^\vee \rangle - k$, là tác động của $r_i$, nên nó bị chặn ở cả hai phía.

Các phần tử $e_i, f_i, \alpha_i^\vee$ thỏa các hệ thức của cơ sở chuẩn của $\mathfrak{sl}_2$. Vậy $U = \bigoplus_k \mathfrak{g}_{\beta + k\alpha_i}$ là một môđun trên $\mathfrak{sl}_2$, và nó có chiều hữu hạn, vì mỗi $\mathfrak{g}_\gamma$ có chiều hữu hạn. Trên $\mathfrak{g}_{\beta + k\alpha_i}$, phần tử $\alpha_i^\vee$ tác động bằng phép nhân với $\langle \beta, \alpha_i^\vee \rangle + 2k$. Theo @prop:sltw-complete-reducibility và @thm:sltw-classification, $U$ là một tổng của các môđun đơn, và các trị riêng của $\alpha_i^\vee$ trên một môđun đơn là $m, m - 2, \dots, -m$. Một hợp của các tập như vậy, tất cả có cùng tính chẵn lẻ, là một tập $\{M, M - 2, \dots, -M\}$ không có chỗ trống. Vậy các $k$ lập thành một đoạn $-p \le k \le q$, và $p \ge 0$, $q \ge 0$ vì $k = 0$ có mặt. Hai đầu cho $\langle \beta, \alpha_i^\vee \rangle - 2p = -(\langle \beta, \alpha_i^\vee \rangle + 2q)$, nên $p - q = \langle \beta, \alpha_i^\vee \rangle$. Cuối cùng, $r_i(\beta + k\alpha_i) = \beta - (p - q + k)\alpha_i$.
:::

::: example ex:rirt-string (Một dây có năm nghiệm)
Lấy $(2, -4; -1, 2)$ với các chỉ số $0$ và $1$, và dây theo $\alpha_0$ qua $\beta = \alpha_1$. Ở đây $\alpha_1 - \alpha_0$ không nằm trong $Q_+$ và cũng không nằm trong $-Q_+$, nên $p = 0$, và $q = p - \langle \alpha_1, \alpha_0^\vee \rangle = -a_{01} = 4$. Dây là $\alpha_1, \alpha_1 + \alpha_0, \dots, \alpha_1 + 4\alpha_0$, và trên đó $\alpha_0^\vee$ tác động với các trị riêng $-4, -2, 0, 2, 4$. Phần tử ở giữa là $\alpha_1 + 2\alpha_0 = \delta$, được $r_0$ cố định, và $r_0$ đổi chỗ hai đầu cho nhau (@fig:rirt-string). Chương trình của Chương 2 cho chiều $1$ ở mỗi bậc trong năm bậc ấy, nên $U$ là môđun đơn có chiều $5$.
:::

::: figure fig:rirt-string {fig=a20-rirt-string width=0.85}
Dây $\alpha_1 + k\alpha_0$, $0 \le k \le 4$, của $(2, -4; -1, 2)$, vẽ tại các điểm $(k, 1)$ của mặt phẳng các phần tử $x\alpha_0 + y\alpha_1$. Dưới mỗi điểm là trị riêng của $\alpha_0^\vee$. Phép phản xạ $r_0$ đảo ngược dây, cố định $\delta$ ở giữa, và đổi chỗ $\alpha_1$ với $\alpha_1 + 4\alpha_0$.
:::

::: check chk:rirt-weyl
Với $(2, -4; -1, 2)$, tính $r_0r_1(\alpha_0)$, và tìm vị trí của nó trong dây của @ex:rirt-string.
:::
