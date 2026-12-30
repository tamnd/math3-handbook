---
title: "Lời giải"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/solutions.md
source_hash: "4e386a05"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ivbf-opening
Vì $f = -\tfrac12 [h, f]$, tính bất biến cho $(f \mid f) = -\tfrac12 (h \mid [f, f]) = 0$. Vì $h = [e, f]$, nó cho $(h \mid f) = (e \mid [f, f]) = 0$. Trên cơ sở $e, h, f$, ánh xạ $\operatorname{ad} h$ có các trị riêng $2, 0, -2$, nên $\kappa(h, h) = 4 + 0 + 4 = 8$.
:::

::: answer chk:ivbf-cartan
1. Theo @eq:ivbf-cartan, $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_j a_{ij} = a_{ij}$, nên ma trận Gram là $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$.
2. Với $\alpha_2^\vee = K - \alpha_1^\vee$ và ma trận Gram của @ex:ivbf-cartan-affine, $(\alpha_2^\vee \mid \alpha_2^\vee) = (K \mid K) - 2(K \mid \alpha_1^\vee) + (\alpha_1^\vee \mid \alpha_1^\vee) = 0 - 0 + 2 = 2$ và $(\alpha_2^\vee \mid d) = (K \mid d) - (\alpha_1^\vee \mid d) = 1$.
:::

::: answer chk:ivbf-form
1. Vì $[e_2, [f_2, f_1]] = [\alpha_2^\vee, f_1] = -a_{21} f_1$, tính bất biến cho $([e_1, e_2] \mid [f_2, f_1]) = (e_1 \mid [e_2, [f_2, f_1]]) = -a_{21} (e_1 \mid f_1) = -a_{21}\varepsilon_1$. Số này bằng $-a_{12}\varepsilon_2$, vì $a_{12}/\varepsilon_1 = a_{21}/\varepsilon_2$.
2. Định nghĩa là $V_1$, lấy tổng theo $q$. Chứng minh rằng nó không phụ thuộc vào cách viết $y$ dùng $V_1 = V_3$.
:::

::: answer chk:ivbf-roots
1. Vì $[x, y] = 2K$, lấy $y' = \tfrac12 y$. Khi đó $(x \mid y') = 1$.
2. Ở đây $\nu^{-1}(\alpha_1 + \alpha_2) = \alpha_1^\vee + \alpha_2^\vee$ và $(\alpha_1 + \alpha_2 \mid \alpha_1 + \alpha_2) = 2 - 6 + 2 = -2$. Vậy $t = 2\nu^{-1}(\alpha)/(\alpha \mid \alpha) = -\alpha_1^\vee - \alpha_2^\vee$.
:::

::: answer chk:ivbf-affine
1. Ở đây $x = 1$, $y = -1$, $z = 1$, nên @eq:ivbf-light-cone cho $2 \cdot 1 + 2 \cdot (-1) \cdot 1 = 0$.
2. Theo @prop:ivbf-normalized, $(\alpha_1 \mid \Lambda_0) = 0$, vì chỉ số $1$ khác $0$. Ngoài ra $|\delta + \Lambda_0|^2 = (\delta \mid \delta) + 2(\delta \mid \Lambda_0) + (\Lambda_0 \mid \Lambda_0) = 0 + 2 + 0 = 2$.
:::

::: answer chk:ivbf-casimir
1. Nếu $\rho$ là một vectơ Weyl, thì $\rho + \delta$ với $\delta = \alpha_1 + \alpha_2$ cũng vậy, vì $\langle \delta, \alpha_i^\vee \rangle = 2 - 2 = 0$. Hai toán tử sai khác một lượng $2\nu^{-1}(\delta) = 2(\alpha_1^\vee + \alpha_2^\vee) = 2K$.
2. Vì $\alpha_1 - \alpha_2$ không nằm trong $Q_+$ và cũng không nằm trong $-Q_+$, nó không phải là một nghiệm và không bằng $0$. Vậy $[e_1, \mathfrak{g}_{-\alpha_2}] \subseteq \mathfrak{g}_{\alpha_1 - \alpha_2} = 0$.
:::

::: answer chk:ivbf-value
1. Ở đây $(\alpha_1 \mid \alpha_1) = 2$ và $\rho = \tfrac12 \alpha_1$, nên $(\Lambda \mid \Lambda + 2\rho) = \tfrac{k}{2}\big(\tfrac{k}{2} + 1\big) \cdot 2 = \tfrac12 k(k + 2)$.
2. Với $\langle \Lambda_0, \alpha_0^\vee \rangle = 1$, ta có $e_0 f_0^2 v = \alpha_0^\vee f_0 v + f_0 \alpha_0^\vee v = (1 - 2) f_0 v + f_0 v = 0$. Ngoài ra $e_1 f_0^2 v = 0$, vì $[e_1, f_0] = 0$. Với $(a, b) = (2, 0)$ ta có $m = 2$ và $m(m + 1) = 6 = 3a$.
:::

::: answer chk:ivbf-next
1. Theo @eq:ivbf-light-cone, $|\alpha_1|^2 = |\alpha_1 + \delta|^2 = 2 > 0$, và $|\delta|^2 = |2\delta|^2 = 0$.
2. Các cặp thỏa phương trình là $(0, 0)$, $(0, 1)$, $(2, 0)$, $(2, 5)$, $(4, 1)$ và $(4, 8)$: đẳng thức $m(m + 1) = 3a$ cho $m \in \{0, -1\}$ khi $a = 0$, $m \in \{2, -3\}$ khi $a = 2$, $m \in \{3, -4\}$ khi $a = 4$, và không cho giá trị nào khi $a = 1, 3$.
:::

## Bài tập

::: solution exr:ivbf-sl2
Ở đây $\varepsilon_1 = 1$, nên $(h \mid h) = \varepsilon_1 \langle \alpha_1, h \rangle = 2$, và $\kappa(h, h) = 8 = 4(h \mid h)$ theo @chk:ivbf-opening.
:::

::: solution exr:ivbf-twisted-lengths
Với $b_{ij} = a_{ij}/\varepsilon_i$: $(\alpha_1 \mid \alpha_1) = \tfrac12$, $(\alpha_1 \mid \alpha_2) = -1$, $(\alpha_2 \mid \alpha_2) = 2$. Trong @ex:ivbf-cartan-twisted, $\varepsilon = (1, \tfrac14)$ và $B = (2, -4; -4, 8)$. Nhân $\varepsilon$ với $4$ thì $B$ bị chia cho $4$.
:::

::: solution exr:ivbf-nu-k
Mọi nhãn và mọi đối nhãn đều bằng $1$, nên $\varepsilon_i = 1$ và $K = \alpha_0^\vee + \alpha_1^\vee$. Theo @eq:ivbf-cartan, $(K \mid h) = \langle \alpha_0 + \alpha_1, h \rangle = \langle \delta, h \rangle$ với mọi $h$. Trên $\alpha_0^\vee$, $\alpha_1^\vee$, $d$, các giá trị là $2 - 2 = 0$, $-2 + 2 = 0$ và $1$. Vậy $\nu(K) = \delta$.
:::

::: solution exr:ivbf-rho-choices
Theo @sec:ivbf-value, $2\Lambda_0 + \tfrac12 \alpha_1$ là một vectơ Weyl. Hai vectơ Weyl sai khác một $\lambda$ bằng không trên $\mathfrak{h}' = \mathbb{C}\alpha_0^\vee + \mathbb{C}\alpha_1^\vee$. Các $\lambda$ này lập thành một đường thẳng trong không gian $\mathfrak{h}^*$ có chiều $3$, và $\delta \ne 0$ nằm trên đường thẳng ấy.
:::

::: solution exr:ivbf-cycle
Ma trận này là một ma trận Cartan suy rộng có chu trình $1, 2, 3$. Vì $a_{12}a_{23}a_{31} = -1$ và $a_{21}a_{32}a_{13} = -2$, @prop:gcmx-cycles chỉ ra rằng $A$ không đối xứng hóa được. Theo @prop:ivbf-converse, $\mathfrak{g}(A)$ không có dạng bất biến không suy biến nào.
:::

::: solution exr:ivbf-radical-ideal
Viết tính bất biến dưới dạng $\varphi([x, y], z) = \varphi(x, [y, z])$. Nếu $\varphi(x, \mathfrak{g}) = 0$, thì $\varphi([z, x], y) = -\varphi([x, z], y) = -\varphi(x, [z, y]) = 0$. Nếu $\varphi(\mathfrak{g}, y) = 0$, thì $\varphi(w, [z, y]) = \varphi([w, z], y) = 0$.
:::

::: solution exr:ivbf-weights
Cho $x \in \mathfrak{g}_\alpha$, $y \in \mathfrak{g}_\beta$ và $h \in \mathfrak{h}$, trong đó $\mathfrak{g}_0 = \mathfrak{h}$. Khi đó $\langle \alpha, h \rangle \varphi(x, y) = -\varphi([x, h], y) = -\varphi(x, [h, y]) = -\langle \beta, h \rangle \varphi(x, y)$. Nếu $\alpha + \beta \ne 0$, chọn $h$ sao cho $\langle \alpha + \beta, h \rangle \ne 0$.
:::

::: solution exr:ivbf-killing-sln
Mọi nhãn và mọi đối nhãn của $A_{n-1}^{(1)}$ đều bằng $1$, nên $\varepsilon_i = 1$, và $(\alpha_i^\vee \mid \alpha_j^\vee) = a_{ij} = \operatorname{tr}(\alpha_i^\vee \alpha_j^\vee)$ với $1 \le i, j \le n - 1$. Ngoài ra $h^\vee = \sum_i a_i^\vee = n$. Trên các $E_{jk}$, ánh xạ $\operatorname{ad} \alpha_1^\vee$ có trị riêng $\pm 2$ khi $\{j, k\} = \{1, 2\}$, trị riêng $\pm 1$ trên $4(n - 2)$ phần tử $E_{jk}$, và trị riêng $0$ trên các phần tử còn lại. Vậy $\kappa(\alpha_1^\vee, \alpha_1^\vee) = 8 + 4(n - 2) = 4n = 2h^\vee \cdot 2$. Điều này khớp với $\kappa = 2n \operatorname{tr}(xy)$ của @ex:ivbf-sl.
:::

::: solution exr:ivbf-omega
Vì $\omega$ là một tự đẳng cấu, $\varphi(x, y) = (\omega(x) \mid \omega(y))$ là một dạng đối xứng và bất biến. Trên $\mathfrak{h}$, $\omega = -1$, nên ở đó $\varphi = (\cdot \mid \cdot)$. Theo tính duy nhất trong @thm:ivbf-form, $\varphi = (\cdot \mid \cdot)$.
:::

::: solution exr:ivbf-casimir-sl3
Theo @ex:ivbf-sl, dạng là $\operatorname{tr}(xy)$, và $(\alpha_i \mid \rho) = 1$. Môđun tầm thường có $\Lambda = 0$, nên $\Omega = 0$. Môđun phụ hợp sinh bởi $E_{13}$, có trọng $\theta = \alpha_1 + \alpha_2$, và $e_1$, $e_2$ triệt tiêu $E_{13}$. Theo @cor:ivbf-value, $\Omega = (\theta \mid \theta) + 2(\theta \mid \rho) = 2 + 4 = 6$. Theo @prop:ivbf-root-bracket, $e_\alpha e_{-\alpha} = e_{-\alpha} e_\alpha + \nu^{-1}(\alpha)$ với $e_{\pm\alpha}$ đối ngẫu, và một nửa tổng các nghiệm dương là vectơ Weyl (@prop:wchf-rho). Vậy $\Omega$ là phần tử Casimir của $\operatorname{tr}(xy)$. Dạng Killing là $6\operatorname{tr}(xy)$, nên phần tử Casimir của nó là $\Omega/6$, và phần tử này tác động trên môđun phụ hợp như phép nhân với $1$.
:::

::: solution exr:ivbf-casimir-bases
Phép ghép cặp đồng nhất $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\alpha$ với các ánh xạ tuyến tính của $\mathfrak{g}_\alpha$, qua phép gán $y \otimes x \mapsto (z \mapsto (z \mid y) x)$. Khi đó $\sum_s e_{-\alpha}^{(s)} \otimes e_\alpha^{(s)}$ ứng với ánh xạ đồng nhất với mọi cách chọn cơ sở, và $T_\alpha$ là ảnh của nó qua $a \otimes b \mapsto ab$. Cùng lập luận ấy trên $\mathfrak{h}$ cho kết quả với $\sum_k u_k u^k$.
:::

::: solution exr:ivbf-gram-compute
Chương trình cho
$$ P = \begin{pmatrix} 3024 & 1728 & 864 \\ 1728 & 2016 & 1728 \\ 864 & 1728 & 2016 \end{pmatrix} , $$
với các định thức con chính góc trên bên trái $3024$, $3110400$ và $895795200$. Tất cả đều dương, nên $P$ xác định dương.
:::

::: solution exr:ivbf-lean
Với $M = L$, tác động là móc, và điều kiện trở thành $\Phi([x, y], z) = -\Phi(y, [x, z])$. Từ @def:kill-invariant, $\Phi([x, y], z) = -\Phi([y, x], z) = -\Phi(y, [x, z])$. Ngược lại, điều kiện cho $(y, x, z)$ cho $\Phi([x, y], z) = -\Phi([y, x], z) = \Phi(x, [y, z])$. Một iđêan Lie là một `LieSubmodule R L L`, nên `LieAlgebra.InvariantForm.orthogonal` biến nó thành một `LieSubmodule R L L`, tức là lại là một iđêan. Chúng tôi chưa biên dịch phần này bằng Lean.
:::

::: solution exr:ivbf-unique-derived
Nếu $a_{ij} \ne 0$, thì $a_{ij}/\varepsilon_i = a_{ji}/\varepsilon_j$ cố định tỉ số $\varepsilon_j/\varepsilon_i$. Sơ đồ liên thông, nên $D$ duy nhất sai khác một thừa số $c > 0$. Trên $\mathfrak{h}'$, giá trị $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_j a_{ij}$ không dùng đến $\mathfrak{h}''$. Cho $\varphi$ là dạng thứ hai trừ đi $c$ lần dạng thứ nhất, trên $\mathfrak{g}'(A)$. Dạng $\varphi$ bất biến, bằng $0$ trên $\mathfrak{h}'$ và trên mỗi cặp $(e_i, f_i)$, và $\varphi(\mathfrak{g}_\alpha, \mathfrak{g}_\beta) = 0$ với $\alpha + \beta \ne 0$ (@exr:ivbf-weights). Với $\alpha > 0$ có chiều cao lớn hơn $1$, $\mathfrak{g}_\alpha$ là bao tuyến tính của các móc $[e_i, x']$, và $\varphi([e_i, x'], y) = -\varphi(x', [e_i, y])$. Bằng quy nạp theo chiều cao, $\varphi = 0$.
:::

::: solution exr:ivbf-blocks
Cho $J_1$, $J_2$ là các tập chỉ số của hai khối. Nếu $j \in J_2$, thì $e_j$ giao hoán với mọi $e_i, f_i$ với $i \in J_1$, theo @thm:kmal-serre và $[e_j, f_i] = 0$, và điều tương tự đúng với $f_j$. Vậy mỗi nghiệm nằm trong một khối, và $e_j$, $f_j$ giao hoán với $\mathfrak{g}_\alpha$ với các nghiệm $\alpha$ của $J_1$. Với $\mathfrak{h} = \mathfrak{h}_1 \oplus \mathfrak{h}_2$ theo từng khối, hai phần trực giao với nhau, và $\alpha_j$ bằng không trên $\mathfrak{h}_1$. Lấy $\rho = \rho_1 + \rho_2$ với $\nu^{-1}(\rho_k) \in \mathfrak{h}_k$, và tách mỗi tổng của @eq:ivbf-casimir theo các khối: $\Omega = \Omega_1 + \Omega_2$. Khi đó $e_j$, $f_j$ giao hoán với $\Omega_1$, và trọng $0$ cho $[\mathfrak{h}, \Omega_1] = 0$. Với $i \in J_1$, $[e_i, \Omega_1] = [e_i, \Omega] - [e_i, \Omega_2] = 0$ theo @thm:ivbf-casimir, và điều tương tự đúng với $f_i$. Vậy $\Omega_1$, và cả $\Omega_2$, giao hoán với $\mathfrak{g}(A)$. Với $v \in V$, lấy $\Omega_{2, F}$ sao cho $\Omega_{2, F} v = \Omega_2 v$ và $\Omega_{2, F}\Omega_1 v = \Omega_2 \Omega_1 v$. Vì $\Omega_{2, F} \in U(\mathfrak{g})$, ta có $\Omega_1 \Omega_2 v = \Omega_2 \Omega_1 v$.
:::

::: solution exr:ivbf-dd
Ở đây $\mathfrak{g}(A) = \mathfrak{g}'(A) \oplus \mathbb{C}d$. Cho $\sigma$ là ánh xạ đồng nhất trên $\mathfrak{g}'(A)$, với $\sigma(d) = d + tK$. Vì $K$ thuộc tâm và $[d, \mathfrak{g}(A)] \subseteq \mathfrak{g}'(A)$, $\sigma$ là một tự đẳng cấu. Vậy $\varphi(x, y) = (\sigma x \mid \sigma y)$ là một dạng đối xứng và bất biến. Dạng ấy trùng với dạng chuẩn hóa trên $\mathfrak{g}'(A)$, và cả trên $d \times \mathfrak{g}'(A)$, vì $(K \mid \mathfrak{g}'(A)) = 0$. Cuối cùng $\varphi(d, d) = 2t(K \mid d) = 2ta_0$, nên $t = c/(2a_0)$ cho $(d \mid d) = c$, và $\sigma^{-1}$ đưa $\varphi$ về lại dạng chuẩn hóa.
:::
