---
title: "Phân tích Jordan"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/03-jdgr-jordan.md
source_hash: "5691044b"
translator: agent
reviewed_by: ""
---

Bây giờ ta tách mỗi phần tử $g$ của một nhóm đại số $G$. Các phần đến từ các phần của phép tịnh tiến phải $\rho_g$ trên $k[G]$, nên chúng không phụ thuộc vào một phép nhúng $G$ vào $\mathrm{GL}_n$. Cùng phương pháp đó tách mỗi phần tử của đại số Lie $\mathfrak{g}$.

## Phép tịnh tiến trái và phép tịnh tiến phải

Với $h \in G$, phép tịnh tiến trái $\lambda_h$ và phép tịnh tiến phải $\rho_g$ của $k[G]$ giao hoán với nhau:

$$(\lambda_h\rho_gf)(x) = (\rho_gf)(h^{-1}x) = f(h^{-1}xg) = (\lambda_hf)(xg) = (\rho_g\lambda_hf)(x).$$

Đây là luật kết hợp $(h^{-1}x)g = h^{-1}(xg)$ trong $G$ (@fig:jdgr-translations). Cả hai ánh xạ là các tự đẳng cấu đại số của $k[G]$, với các nghịch đảo $\lambda_{h^{-1}}$ và $\rho_{g^{-1}}$. Các phép tịnh tiến phải chính là các tự đồng cấu đại số giao hoán với mọi phép tịnh tiến trái, như chứng minh dưới đây chỉ ra.

::: figure fig:jdgr-translations {fig=a11-jdgr-translations width=0.7}
Nhóm các ánh xạ $t \mapsto at + b$ với $a \neq 0$, được vẽ như mặt phẳng các cặp $(a, b)$, với $(a, b)(c, d) = (ac, ad + b)$. Phép nhân bên phải với $g$ và phép nhân bên trái với $h^{-1}$ giao hoán với nhau, nên cả hai đường đi từ $x$ đều kết thúc tại $h^{-1}xg$. Trên các hàm, điều này nói rằng $\lambda_h\rho_g = \rho_g\lambda_h$.
:::

## Định lý

::: theorem thm:jdgr-jordan (Phân tích Jordan trong nhóm đại số) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số và $g \in G$.

1. Có duy nhất các phần tử $g_s, g_u \in G$ sao cho $\rho(g_s) = \rho(g)_s$ và $\rho(g_u) = \rho(g)_u$ với mỗi môđun hữu tỉ $(V, \rho)$ của $G$. Chúng thỏa mãn $g = g_sg_u = g_ug_s$. Trên $k[G]$ ta có $(\rho_g)_s = \rho_{g_s}$ và $(\rho_g)_u = \rho_{g_u}$.
2. Cho $\varphi \colon G \to H$ là một đồng cấu nhóm đại số. Khi đó $\varphi(g_s) = \varphi(g)_s$ và $\varphi(g_u) = \varphi(g)_u$.
3. Cho $G \subseteq \mathrm{GL}_n$ là một nhóm con đóng. Khi đó $g_s$ và $g_u$ là các phần của ma trận $g$ trong @lem:tnag-jordan. Đặc biệt, hai ma trận này nằm trong $G$.
:::

*Kế hoạch chứng minh.*

- Phép tịnh tiến phải $\rho_g$ là một tự đẳng cấu hữu hạn địa phương của đại số $k[G]$, theo @thm:rphf-finiteness.
- Các phần của phép tịnh tiến này là các tự đẳng cấu đại số (@lem:jdgr-algebra-auto), và các phần này giao hoán với mọi phép tịnh tiến trái (@lem:jdgr-locally-finite).
- Một tự đồng cấu đại số của $k[G]$ giao hoán với mọi phép tịnh tiến trái là $\rho_h$ với một điểm $h$; điều này cho $g_s$ và $g_u$.
- Các hệ số ma trận của một môđun hữu tỉ đưa các phần của $\rho(g)$ đến các phần của $\rho_g$.

::: proof
*Bước 1: $\rho_g$ hữu hạn địa phương.* Ánh xạ $\rho_g$ là một đồng cấu đại số, vì $(\rho_g(ff'))(x) = f(xg)f'(xg)$, và ánh xạ này song ánh với nghịch đảo $\rho_{g^{-1}}$. Cho $f \in k[G]$. Theo @thm:rphf-finiteness, $f$ nằm trong một không gian con hữu hạn chiều $W$ với $\Delta(W) \subseteq W \otimes k[G]$. Chọn một cơ sở $w_1, \dots, w_m$ của $W$. Với $w \in W$, viết $\Delta(w) = \sum_i w_i \otimes a_i$. Khi đó $(\rho_gw)(x) = w(xg) = \sum_i w_i(x)a_i(g)$, nên $\rho_gw = \sum_i a_i(g)w_i \in W$. Do đó $\sigma = \rho_g$ là một tự đẳng cấu đại số hữu hạn địa phương. Theo @lem:jdgr-algebra-auto, $\sigma_s$ và $\sigma_u$ là các tự đẳng cấu đại số của $k[G]$.

*Bước 2: các phần giao hoán với các phép tịnh tiến trái.* Cho $h \in G$. Ánh xạ $\psi = \lambda_h$ tuyến tính và $\psi\sigma = \sigma\psi$. Theo @lem:jdgr-locally-finite, các phần 2 và 4, với $\tau = \sigma$, ta được $\lambda_h\sigma_s = \sigma_s\lambda_h$ và $\lambda_h\sigma_u = \sigma_u\lambda_h$.

*Bước 3: một tự đẳng cấu như vậy là một phép tịnh tiến phải.* Cho $\alpha$ là một tự đồng cấu đại số của $k[G]$ giao hoán với mọi $\lambda_x$. Ánh xạ $f \mapsto (\alpha f)(e)$ là một đồng cấu đại số $k[G] \to k$. Theo @thm:avar-pullback cho các ánh xạ từ một điểm vào $G$, đồng cấu này là phép lấy giá trị tại đúng một điểm $h \in G$, nên $(\alpha f)(e) = f(h)$ với mọi $f$. Với $F \in k[G]$ và $x \in G$ ta có $(\lambda_{x^{-1}}F)(e) = F(x)$. Vậy

$$(\alpha f)(x) = (\lambda_{x^{-1}}\alpha f)(e) = (\alpha\lambda_{x^{-1}}f)(e) = (\lambda_{x^{-1}}f)(h) = f(xh) = (\rho_hf)(x).$$

Do đó $\alpha = \rho_h$. Điểm $h$ là duy nhất: nếu $\rho_h = \rho_{h'}$, thì $f(h) = f(h')$ với mọi $f$ (đặt $x = e$), và các hàm tách các điểm của đa tạp afin $G$, nên $h = h'$. Áp dụng điều này cho $\sigma_s$ và $\sigma_u$. Ta được duy nhất các điểm $g_s$ và $g_u$ với $\sigma_s = \rho_{g_s}$ và $\sigma_u = \rho_{g_u}$. Khi đó $\rho_g = \sigma_s\sigma_u = \rho_{g_s}\rho_{g_u} = \rho_{g_sg_u}$, nên $g = g_sg_u$, và theo cách tương tự $g = g_ug_s$.

*Bước 4: các môđun hữu tỉ.* Cho $(V, \rho)$ là một môđun hữu tỉ, cho $\alpha \in V^*$, và định nghĩa $\psi_\alpha \colon V \to k[G]$ bởi $\psi_\alpha(v)(x) = \alpha(\rho(x)v)$. Trong một cơ sở, $\psi_\alpha(v)$ là một tổ hợp tuyến tính của các hệ số ma trận $c_{ij}$, nên $\psi_\alpha(v)$ nằm trong $k[G]$. Với $v \in V$ và $x \in G$,

$$\psi_\alpha(\rho(g)v)(x) = \alpha(\rho(xg)v) = \psi_\alpha(v)(xg) = (\rho_g\psi_\alpha(v))(x),$$

nên $\psi_\alpha\rho(g) = \rho_g\psi_\alpha$. Không gian $V$ có số chiều hữu hạn, nên $\rho(g)$ hữu hạn địa phương, và các phần của $\rho(g)$ là các phần của @lem:tnag-jordan theo @lem:jdgr-locally-finite, phần 4. Theo phần 2 của cùng bổ đề đó, $\psi_\alpha\rho(g)_s = \rho_{g_s}\psi_\alpha$. Tại điểm $x = e$ điều này cho

$$\alpha(\rho(g)_sv) = \psi_\alpha(v)(g_s) = \alpha(\rho(g_s)v).$$

Đẳng thức này đúng với mọi $\alpha \in V^*$ và $v \in V$, nên $\rho(g)_s = \rho(g_s)$. Theo cách tương tự $\rho(g)_u = \rho(g_u)$. Điều này chứng minh sự tồn tại trong phần 1.

*Tính duy nhất.* Theo @prop:lnag-embedding có một môđun hữu tỉ $(V, r)$ với $r$ đơn ánh. Nếu $g'$ là một phần tử với $r(g') = r(g)_s$, thì $r(g') = r(g_s)$, nên $g' = g_s$. Điều tương tự đúng với $g_u$.

*Phần 2.* Cho $(V, r)$ là một môđun hữu tỉ của $H$ với $r$ đơn ánh. Khi đó $(V, r \circ \varphi)$ là một môđun hữu tỉ của $G$. Phần 1 cho $G$ cho $r(\varphi(g_s)) = (r(\varphi(g)))_s$, và phần 1 cho $H$ tại phần tử $\varphi(g)$ cho $r(\varphi(g)_s) = (r(\varphi(g)))_s$. Vì $r$ đơn ánh, $\varphi(g_s) = \varphi(g)_s$. Cùng lập luận đó dùng được cho các phần lũy đơn.

*Phần 3.* Phép nhúng $G \to \mathrm{GL}_n$ là một biểu diễn hữu tỉ trên $k^n$. Theo phần 1, giá trị $g_s$ của biểu diễn này tại $g_s$ là phần nửa đơn của ma trận $g$, và điều tương tự đúng với $g_u$.
:::

Phần 3 là dạng dùng trong thực hành: để tách một phần tử của một nhóm con đóng của $\mathrm{GL}_n$, hãy tách ma trận đó bằng các phương pháp của A2 và F14. Định lý nói rằng hai thừa số nằm trong nhóm con, và rằng một phép nhúng khác của $G$ cho cùng hai phần tử đó.

Milne chứng minh định lý theo một con đường khác [@milne2015a, Theorem 11.17]. Ông lấy một họ toán tử, mỗi toán tử ứng với một biểu diễn. Nếu họ này tương thích với các tích tenxơ và với các ánh xạ $G$-đẳng biến, và là ánh xạ đồng nhất trên biểu diễn tầm thường, thì họ này đến từ một phần tử của $G$ [@milne2015a, Theorem 11.2]. Bước 3 của ta là trường hợp riêng của biểu diễn chính quy $k[G]$.

::: definition def:jdgr-semisimple-unipotent (Phần tử nửa đơn và phần tử lũy đơn) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Tích $g = g_sg_u$ của @thm:jdgr-jordan là **phân tích Jordan trong nhóm đại số**, và $g_s$ và $g_u$ là *phần nửa đơn* và *phần lũy đơn* của $g$. Một phần tử $g \in G$ là một **phần tử nửa đơn** khi $g = g_s$, và là một **phần tử lũy đơn** khi $g = g_u$. Ta viết $G_s$ và $G_u$ cho tập các phần tử nửa đơn và tập các phần tử lũy đơn của $G$.
:::

Định lý cho ngay các tính chất đầu tiên.

- Một phần tử $g$ nửa đơn khi và chỉ khi $r(g)$ chéo hóa được với một biểu diễn hữu tỉ đơn ánh $r$ nào đó, và khi đó $\rho(g)$ chéo hóa được với mỗi biểu diễn hữu tỉ $\rho$. Điều tương tự đúng với các phần tử lũy đơn và các ma trận lũy đơn.
- Phần $g_s$ là nửa đơn: $r((g_s)_s) = r(g_s)_s = r(g_s)$, vì $r(g_s)$ chéo hóa được, và $r$ đơn ánh. Theo cách tương tự, $g_u$ lũy đơn.
- Chỉ $e$ vừa nửa đơn vừa lũy đơn: khi đó $g = g_sg_u = g^2$, nên $g = e$.
- Một đồng cấu đưa các phần tử nửa đơn đến các phần tử nửa đơn và các phần tử lũy đơn đến các phần tử lũy đơn. Với $x \in G$, phép liên hợp $\operatorname{Int} x$ là một tự đẳng cấu, nên $(xgx^{-1})_s = xg_sx^{-1}$. Do đó $G_s$ và $G_u$ là các hợp của các lớp liên hợp.
- Nếu $h \in G$ giao hoán với $g$, thì $h$ giao hoán với $g_s$ và $g_u$. Thật vậy, $r(h)$ giao hoán với $r(g)$, nên $r(h)$ giao hoán với $r(g)_s$, là một đa thức theo $r(g)$.

::: example ex:jdgr-gl2 (Một phần tử của $\mathrm{GL}_2$)
Cho $\operatorname{char} k \neq 2$ và cho $g$ là ma trận có các hàng $(3, 1)$ và $(-1, 1)$. Vết của ma trận này là $4$ và định thức là $4 \neq 0$, nên đa thức đặc trưng là $t^2 - 4t + 4 = (t - 2)^2$. Phần nửa đơn là ma trận vô hướng $g_s = 2 \cdot 1$, vì trị riêng duy nhất là $2$. Phần lũy đơn là $g_u = \frac{1}{2}g$, với các hàng $(\frac{3}{2}, \frac{1}{2})$ và $(-\frac{1}{2}, \frac{1}{2})$. Ma trận $g_u - 1$ có các hàng $(\frac{1}{2}, \frac{1}{2})$ và $(-\frac{1}{2}, -\frac{1}{2})$, và bình phương của ma trận này là $0$. Trong đặc số $2$ định thức là $4 = 0$, và $g$ không khả nghịch.
:::

::: example ex:jdgr-borel (Nhóm tam giác trên $B_2$)
Cho $g \in B_2$ có các hàng $(a, b)$ và $(0, d)$.

- Nếu $a \neq d$, thì $g$ có hai trị riêng khác nhau, nên $g$ chéo hóa được. Do đó $g_s = g$ và $g_u = 1$, kể cả khi $b \neq 0$. Phần nửa đơn không phải là phần đường chéo $\operatorname{diag}(a, d)$, trừ khi $b = 0$.
- Nếu $a = d$, thì $g_s = a \cdot 1$, và $g_u = a^{-1}g$ có các hàng $(1, b/a)$ và $(0, 1)$.

Vậy ánh xạ $g \mapsto g_s$ không phải là một cấu xạ trên $B_2$. Nếu ánh xạ này là cấu xạ, thì tập các $g$ với $g_s = g$ sẽ đóng. Tập này chứa tập mở trù mật $\{a \neq d\}$ của đa tạp bất khả quy $B_2$, nên tập này sẽ là cả $B_2$. Nhưng $1 + E_{12}$ có phần nửa đơn là $1$. Mục 3.5 chỉ ra rằng với các nhóm giao hoán, ánh xạ $g \mapsto g_s$ là một cấu xạ.
:::

## Đại số Lie

Cho $\mathfrak{g} = \operatorname{Lie}(G) = \operatorname{Der}_k(k[G], k_e)$. Với $X \in \mathfrak{g}$, cho $\widetilde{X} = (\mathrm{id} \otimes X) \circ \Delta$ là phép suy dẫn bất biến trái của $k[G]$ trong @thm:agsc-lie-algebra, phần 1; như vậy $X = e \circ \widetilde{X}$. Với $\mathrm{GL}_n$, ta đồng nhất $\operatorname{Lie}(\mathrm{GL}_n)$ với $\mathfrak{gl}_n$, sao cho một ma trận $X$ là phép suy dẫn với $X(x_{ij}) = X_{ij}$. Với một môđun hữu tỉ $(V, \rho)$, vi phân $d\rho$ ánh xạ $\mathfrak{g}$ vào $\mathfrak{gl}(V)$.

::: proposition prop:jdgr-lie (Phân tích Jordan trong đại số Lie) {lean="none: Mathlib has no Lie algebra of a group scheme"}
Cho $G$ là một nhóm đại số và $X \in \mathfrak{g}$.

1. Có duy nhất $X_s, X_n \in \mathfrak{g}$ sao cho $d\rho(X_s) = d\rho(X)_s$ và $d\rho(X_n) = d\rho(X)_n$ với mỗi môđun hữu tỉ $(V, \rho)$. Chúng thỏa mãn $X = X_s + X_n$ và $[X_s, X_n] = 0$. Trên $k[G]$ ta có $\widetilde{X}_s = \widetilde{X_s}$ và $\widetilde{X}_n = \widetilde{X_n}$.
2. Cho $\varphi \colon G \to H$ là một đồng cấu. Khi đó $d\varphi(X_s) = d\varphi(X)_s$ và $d\varphi(X_n) = d\varphi(X)_n$.
3. Cho $G \subseteq \mathrm{GL}_n$ đóng. Khi đó $X_s$ và $X_n$ là các phần của ma trận $X$ trong @thm:minp-jordan-chevalley. Đặc biệt, hai ma trận này nằm trong $\mathfrak{g}$.
:::

::: proof
*Các phần của $\widetilde{X}$.* Cho $W$ và $w_1, \dots, w_m$ như trong Bước 1 của chứng minh @thm:jdgr-jordan. Với $w \in W$ có $\Delta(w) = \sum_i w_i \otimes a_i$ ta được $\widetilde{X}w = \sum_i X(a_i)w_i \in W$. Vậy $\widetilde{X}$ là một phép suy dẫn hữu hạn địa phương, và theo @lem:jdgr-algebra-auto, phần 2, các phần $\widetilde{X}_s$ và $\widetilde{X}_n$ của nó là các phép suy dẫn.

*Các phần này bất biến trái.* Cho $A = k[G]$, $B = A \otimes A$ và $\tau = \mathrm{id} \otimes \widetilde{X}$. Với các không gian riêng suy rộng $A_\lambda$ của $\widetilde{X}$ ta có $B = \bigoplus_\lambda A \otimes A_\lambda$. Một phần tử $\sum_j a_j \otimes b_j$ của $B$ nằm trong không gian hữu hạn chiều bất biến dưới $\tau$ sinh bởi các $a_j \otimes w$, với $w$ trong một không gian hữu hạn chiều bất biến dưới $\widetilde{X}$ chứa mọi $b_j$. Vậy $\tau$ hữu hạn địa phương. Toán tử $\mathrm{id} \otimes \widetilde{X}_s$ bằng $\lambda$ trên $A \otimes A_\lambda$, nên toán tử này nửa đơn. Toán tử $\mathrm{id} \otimes \widetilde{X}_n$ lũy linh địa phương, vì $(\mathrm{id} \otimes \widetilde{X}_n)^m(a \otimes b) = a \otimes \widetilde{X}_n^mb$. Hai toán tử này giao hoán với nhau, và tổng của chúng là $\tau$. Theo @lem:jdgr-locally-finite, phần 1, chúng là các phần của $\tau$. Tính bất biến trái nói rằng $\Delta\widetilde{X} = \tau\Delta$. Phần 2 của cùng bổ đề đó, với $\psi = \Delta$, cho $\Delta\widetilde{X}_s = (\mathrm{id} \otimes \widetilde{X}_s)\Delta$. Vậy $\widetilde{X}_s$ bất biến trái, và $\widetilde{X}_n$ cũng vậy.

*Các phần tử $X_s$ và $X_n$.* Đặt $X_s = e \circ \widetilde{X}_s$ và $X_n = e \circ \widetilde{X}_n$. Theo @thm:agsc-lie-algebra, phần 1, các phần tử này nằm trong $\mathfrak{g}$, và $\widetilde{X_s} = \widetilde{X}_s$ và $\widetilde{X_n} = \widetilde{X}_n$. Khi đó $X = e \circ \widetilde{X} = X_s + X_n$. Theo @eq:agsc-bracket, $[X_s, X_n] = e \circ [\widetilde{X}_s, \widetilde{X}_n] = 0$, vì các phần của $\widetilde{X}$ giao hoán với nhau.

*Phần 2.* Cho $Y = d\varphi(X) = X \circ \varphi^*$, và cho $\widetilde{Y} = (\mathrm{id} \otimes Y) \circ \Delta_H$. Vì $\varphi$ là một đồng cấu, $(\varphi^* \otimes \varphi^*) \circ \Delta_H = \Delta_G \circ \varphi^*$. Vậy

$$\varphi^* \circ \widetilde{Y} = (\varphi^* \otimes X\varphi^*) \circ \Delta_H = (\mathrm{id} \otimes X) \circ (\varphi^* \otimes \varphi^*) \circ \Delta_H = \widetilde{X} \circ \varphi^*.$$

Theo @lem:jdgr-locally-finite, phần 2, với $\psi = \varphi^*$, ta được $\varphi^* \circ \widetilde{Y}_s = \widetilde{X}_s \circ \varphi^*$. Hợp thành với $e$, và dùng $e \circ \varphi^* = e$. Vế trái cho $e \circ \widetilde{Y}_s = Y_s$, và vế phải cho $X_s \circ \varphi^* = d\varphi(X_s)$. Vậy $d\varphi(X_s) = d\varphi(X)_s$, và điều tương tự đúng với các phần lũy linh.

*Nhóm $\mathrm{GL}_n$.* Cho $X \in \mathfrak{gl}_n$. Vì $\Delta(x_{ij}) = \sum_l x_{il} \otimes x_{lj}$, ta được $\widetilde{X}(x_{ij}) = \sum_l X_{lj}x_{il}$. Vậy không gian $W_i$ sinh bởi $x_{i1}, \dots, x_{in}$ bất biến dưới $\widetilde{X}$, và trong cơ sở này $\widetilde{X}|_{W_i}$ có ma trận $X$. Theo @lem:jdgr-locally-finite, phần 3, $\widetilde{X}_s|_{W_i}$ có ma trận $X_s$ của A2, nên $\widetilde{X}_s(x_{ij}) = \sum_l (X_s)_{lj}x_{il}$. Tại $e$ giá trị này là $(X_s)_{ij}$. Một phép suy dẫn vào $k_e$ được xác định bởi các giá trị của nó trên các $x_{ij}$, nên phần tử $e \circ \widetilde{X}_s$ của $\mathfrak{gl}_n$ là ma trận $X_s$. Vậy trong $\mathfrak{gl}_n$ các phần của chứng minh này là các phần của A2, và điều tương tự đúng với $\mathfrak{gl}(V)$.

*Phần 1 và phần 3.* Cho $(V, \rho)$ là một môđun hữu tỉ. Phần 2 cho $\rho \colon G \to \mathrm{GL}(V)$ và trường hợp của $\mathrm{GL}(V)$ cho $d\rho(X_s) = d\rho(X)_s$ theo nghĩa của A2. Để chứng minh tính duy nhất, cho $(V, r)$ là một môđun hữu tỉ với $r$ đơn ánh (@prop:lnag-embedding). Khi đó $r$ là một đẳng cấu lên nhóm con đóng $r(G)$, nên $dr$ đơn ánh theo @thm:lnag-lie-algebra, các phần 3 và 4. Nếu $dr(X') = dr(X)_s$, thì $dr(X') = dr(X_s)$, nên $X' = X_s$. Với phần 3, áp dụng phần 1 cho phép nhúng $G \to \mathrm{GL}_n$, có vi phân đơn ánh theo @thm:lnag-lie-algebra, phần 4.
:::

Chẳng hạn, trong $\mathfrak{sl}_2$ ma trận $X = E_{12}$ lũy linh, và ma trận $\operatorname{diag}(1, -1)$ nửa đơn. Trong $\mathfrak{b}_2$, đại số Lie của $B_2$, ma trận có các hàng $(a, b)$ và $(0, d)$ nửa đơn khi $a \neq d$, như trong @ex:jdgr-borel.

::: check chk:jdgr-jordan
1. Tìm phần nửa đơn và phần lũy đơn của ma trận có các hàng $(-1, 1)$ và $(0, -1)$, trong mỗi đặc số.
2. Chứng minh rằng $t \mapsto$ ma trận có các hàng $(t, t - 1)$ và $(0, 1)$ là một đồng cấu $\mathbb{G}_m \to \mathrm{GL}_2$. Kiểm tra trực tiếp rằng mỗi giá trị của đồng cấu này là nửa đơn, như @thm:jdgr-jordan dự đoán.
3. Cho $x, g \in G$. Chứng minh rằng $(xgx^{-1})_u = xg_ux^{-1}$.
:::
