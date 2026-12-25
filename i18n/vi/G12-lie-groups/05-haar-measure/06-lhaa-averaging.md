---
title: "Trung bình trên một nhóm compact"
source: content/G12-lie-groups/05-haar-measure/06-lhaa-averaging.md
source_hash: "d19c0875"
translator: agent
reviewed_by: ""
---

Một nhóm compact có một độ đo Haar với tổng khối lượng $1$, và nó bất biến từ cả hai phía. Vậy ta có thể lấy trung bình của một hàm trên nhóm. Với một nhóm hữu hạn, đó là một tổng hữu hạn chia cho số phần tử.

Cho $V$ là một không gian vectơ thực hoặc phức có số chiều hữu hạn, và cho $\rho \colon G \to GL(V)$ là một đồng cấu liên tục. Theo @thm:gexp-continuous-smooth, nó trơn. Ta gọi nó là một biểu diễn của $G$ trên $V$. Một không gian con $W$ là bất biến nếu $\rho(g)W \subseteq W$ với mọi $g \in G$. Tích phân của một hàm liên tục có giá trị trong $V$ được lấy theo từng tọa độ. Trong trường hợp phức, một tích vô hướng là Hermite.

::: theorem thm:lhaa-averaging (Tích vô hướng bất biến) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\rho$ là một biểu diễn của một nhóm Lie compact $G$ trên $V$. Khi đó có một [[inner-product|tích vô hướng]] trên $V$ với
$$ \langle \rho(g)v, \rho(g)w \rangle = \langle v, w \rangle \qquad \text{với mọi } g \in G , \; v, w \in V . $$
:::

::: proof
Lấy một tích vô hướng bất kỳ $(\ ,\ )$ trên $V$ và đặt
$$ \langle v, w \rangle = \int_G \big( \rho(x)v, \rho(x)w \big) \, dx . $$ {#eq:lhaa-average}
Hàm dưới dấu tích phân liên tục trên tập compact $G$. Tích phân tuyến tính ở cùng các vị trí như $(\ ,\ )$, và với $v \ne 0$, hàm dưới dấu tích phân của $\langle v, v \rangle$ dương tại mọi điểm, nên $\langle v, v \rangle > 0$. Nếu ta thay $v, w$ bằng $\rho(g)v, \rho(g)w$ thì $\rho(x)$ trở thành $\rho(xg)$. Tích phân không đổi, vì $\mu_G$ bất biến phải.
:::

::: corollary cor:lhaa-complete-reducibility (Tính hoàn toàn khả quy) {lean="none: chứng minh cần tích vô hướng bất biến, mà thư viện này chưa phát biểu"}
Cho $\rho$ là một biểu diễn của một nhóm Lie compact trên $V$. Mỗi không gian con bất biến $W$ có một phần bù bất biến. Vậy $V$ là tổng trực tiếp của các không gian con bất biến bất khả quy, nghĩa là chúng khác $0$ và không chứa không gian con bất biến nào ngoài $0$ và chính chúng.
:::

::: proof
Cho $W^\perp$ là phần bù trực giao đối với một tích vô hướng bất biến. Nếu $w' \in W^\perp$ và $w \in W$ thì $\langle \rho(g)w', w \rangle = \langle w', \rho(g^{-1})w \rangle = 0$. Vậy $W^\perp$ bất biến. Khẳng định thứ hai suy ra bằng quy nạp theo $\dim V$.
:::

Với nhóm $\mathbb{R}$, không compact, điều này sai. Trong biểu diễn $t \mapsto \begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$, đường thẳng $\mathbb{R}\mathbf{e}_1$ bất biến, và nó không có phần bù bất biến.

::: proposition prop:lhaa-orthogonal (Các nhóm ma trận compact) {lean="none: chứng minh cần tích vô hướng bất biến, mà thư viện này chưa phát biểu"}
Cho $K$ là một nhóm con compact của $GL(n, \mathbb{R})$. Khi đó có một $A \in GL(n, \mathbb{R})$ với $AKA^{-1} \subseteq O(n)$. Một nhóm con compact của $GL(n, \mathbb{C})$ liên hợp với một nhóm con của $U(n)$.
:::

::: proof
$K$ đóng, nên nó là một nhóm Lie. Một tích vô hướng bất biến trên $\mathbb{R}^n$ có dạng $\langle v, w \rangle = v^{\mathsf{T}}Sw$ với $S$ đối xứng và xác định dương. Viết $S = A^{\mathsf{T}}A$ với $A$ khả nghịch. Khi đó $|Av|^2 = \langle v, v \rangle$, nên với $k \in K$ ta có $|AkA^{-1}v|^2 = \langle kA^{-1}v, kA^{-1}v \rangle = \langle A^{-1}v, A^{-1}v \rangle = |v|^2$. Vậy $AkA^{-1}$ trực giao. Trường hợp phức tương tự, với $A^*$.
:::

@fig:lhaa-average cho thấy phép lấy trung bình với một nhóm gồm ba phép quay. Ta vẽ một tích vô hướng bằng elip đơn vị $\langle v, v \rangle = 1$ của nó.

::: figure fig:lhaa-average {fig=g12-lhaa-average width=0.62}
Elip đơn vị của tích vô hướng $\frac14x_1y_1 + x_2y_2$ và các ảnh của nó qua các phép quay góc $120^\circ$ và $240^\circ$. Trung bình của ba tích vô hướng là $\frac58(x_1y_1 + x_2y_2)$. Đường cong đơn vị của nó là đường tròn bán kính $\sqrt{8/5} \approx 1.265$.
:::

Ta cũng có thể lấy trung bình các vectơ. Với $v \in V$, cho $Pv = \int_G \rho(x)v \, dx$. Khi đó $\rho(g)Pv = Pv$ theo tính bất biến trái, và $Pv = v$ nếu mọi $\rho(g)$ giữ cố định $v$. Vậy $P$ là một phép chiếu của $V$ lên không gian con $V^G$ gồm các vectơ mà $G$ giữ cố định. Vết của một phép chiếu là số chiều của ảnh của nó, nên
$$ \int_G \operatorname{tr}\rho(x) \, dx = \dim V^G . $$ {#eq:lhaa-trace}

::: example ex:lhaa-trace (Trung bình của bình phương của vết)
Cho $SO(3)$ tác động lên các ma trận thực $3 \times 3$ bởi $\rho(g)B = gBg^{-1}$. Trong cơ sở các đơn vị ma trận, vết của $\rho(g)$ là $\sum_{i,j} g_{ii}(g^{-1})_{jj} = (\operatorname{tr} g)^2$, vì $\operatorname{tr} g^{-1} = \operatorname{tr} g$. Một ma trận $B$ được giữ cố định đúng khi nó giao hoán với mọi phép quay. Khi đó nó giao hoán với các phép xoay góc $180^\circ$ quanh các trục, nên nó là ma trận đường chéo, và với các phép xoay góc $90^\circ$, nên nó là $cI$. Do đó trung bình của $(\operatorname{tr} g)^2$ là $1$.
:::

## Đại số Lie của một nhóm compact

Biểu diễn phụ hợp của một nhóm compact có một tích vô hướng bất biến.

::: definition def:lhaa-compact-algebra (Đại số Lie compact)
Một đại số Lie thực $\mathfrak{g}$ có số chiều hữu hạn là một **đại số Lie compact** nếu nó có một tích vô hướng với
$$ \langle [X, Y], Z \rangle = -\langle Y, [X, Z] \rangle \qquad \text{với mọi } X, Y, Z \in \mathfrak{g} . $$ {#eq:lhaa-invariant}
:::

::: lean def:lhaa-compact-algebra
:::

Một tích vô hướng như vậy được gọi là bất biến, như trong @def:kill-invariant. Điều kiện nói rằng mỗi $\operatorname{ad} X$ phản đối xứng.

::: theorem thm:lhaa-compact-algebra (Các đại số Lie compact) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $\mathfrak{g}$ là một đại số Lie thực có số chiều hữu hạn. Các điều sau tương đương:

1. $\mathfrak{g}$ là một đại số Lie compact.
2. $\mathfrak{g} = \mathfrak{z}(\mathfrak{g}) \oplus \mathfrak{s}$ với tâm $\mathfrak{z}(\mathfrak{g})$ và một [[lie-ideal|iđêan]] $\mathfrak{s}$ có dạng Killing xác định âm.
3. $\mathfrak{g}$ là đại số Lie của một nhóm Lie compact.

Trong trường hợp này, $\mathfrak{s} = [\mathfrak{g}, \mathfrak{g}]$.
:::

::: proof
*Từ 3 đến 1.* Lấy một tích vô hướng bất biến dưới $\operatorname{Ad}(G)$. Lấy đạo hàm của $\langle \operatorname{Ad}(\exp tX)Y, \operatorname{Ad}(\exp tX)Z \rangle = \langle Y, Z \rangle$ tại $t = 0$. Theo @eq:gliea-ad, đó là @eq:lhaa-invariant.

*Từ 1 đến 2.* Cho $\mathfrak{s}$ là phần bù trực giao của $\mathfrak{z}(\mathfrak{g})$. Nó là một iđêan: với $Y \in \mathfrak{s}$ và $Z$ trong tâm, $\langle [X, Y], Z \rangle = -\langle Y, [X, Z] \rangle = 0$. Cho $X \in \mathfrak{g}$, và cho $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $\mathfrak{g}$. Vì $\operatorname{ad} X$ phản đối xứng,
$$ \kappa(X, X) = \operatorname{tr}(\operatorname{ad} X)^2 = -\sum_i |[X, e_i]|^2 \le 0 , $$ {#eq:lhaa-killing-negative}
và số này là $0$ chỉ khi $X$ nằm trong tâm. Vậy $\kappa$ xác định âm trên $\mathfrak{s}$. Với $X \in \mathfrak{s}$, ánh xạ $\operatorname{ad} X$ bằng $0$ trên tâm và bảo toàn $\mathfrak{s}$. Vậy $\kappa$ trên $\mathfrak{s}$ là dạng Killing của $\mathfrak{s}$.

*Từ 2 đến 3.* Cho $k = \dim\mathfrak{z}(\mathfrak{g})$. Xuyến $T^k$ compact, với đại số Lie $\mathbb{R}^k$. Cho $\kappa$ là dạng Killing của $\mathfrak{s}$, và cho $K = \operatorname{Aut}(\mathfrak{s})$ là nhóm các tự đẳng cấu của đại số Lie $\mathfrak{s}$. Nó là một nhóm con đóng của $GL(\mathfrak{s})$. Theo @prop:kill-iso, nó nằm trong nhóm trực giao của tích vô hướng $-\kappa$, nên nó compact. Theo @eq:gsub-algebra, đại số Lie của nó gồm các ánh xạ tuyến tính $D$ của $\mathfrak{s}$ với $e^{tD} \in K$ với mọi $t$. Đạo hàm của $e^{tD}[Y, Z] = [e^{tD}Y, e^{tD}Z]$ tại $t = 0$ cho thấy rằng một $D$ như vậy là một [[lie-derivation|phép suy dẫn]]. Nếu $\mathfrak{s} \ne 0$ thì nó nửa đơn theo @thm:kill-cartan-semisimple. Vậy $D = \operatorname{ad} X$ với $X \in \mathfrak{s}$ theo @thm:kill-derivations-inner. Đảo lại, nếu $D$ là một phép suy dẫn thì $e^{-tD}[e^{tD}Y, e^{tD}Z]$ có đạo hàm $0$, nên nó là $[Y, Z]$ và $e^{tD} \in K$. Tâm của $\mathfrak{s}$ là $0$, nên đại số Lie của $K$ là $\operatorname{ad}\mathfrak{s} \cong \mathfrak{s}$. Do đó $T^k \times K$ là một nhóm compact với đại số Lie $\mathfrak{g}$.

*Khẳng định cuối.* $[\mathfrak{g}, \mathfrak{g}] = [\mathfrak{s}, \mathfrak{s}]$, và đây là $\mathfrak{s}$, vì $\mathfrak{s}$ là tổng của các iđêan đơn $L_i = [L_i, L_i]$ (@thm:kill-simple-ideals).
:::

Vậy $\mathfrak{u}(n)$ compact, với tâm $i\mathbb{R}I$ và $\mathfrak{s} = \mathfrak{su}(n)$. Đại số $\mathfrak{sl}(2, \mathbb{R})$ không compact, vì dạng Killing của nó có cả hai dấu.

::: pitfall pit:lhaa-compact-algebra
Một nhóm Lie có đại số Lie compact không nhất thiết compact. Nhóm $\mathbb{R}$ có cùng đại số với đường tròn.
:::

::: check chk:lhaa-averaging
1. Chứng minh của @thm:lhaa-averaging dùng ở đâu việc $G$ compact? Hãy nêu hai chỗ.
2. Tìm trung bình của $gBg^{-1}$ theo $g \in SO(3)$ với một ma trận thực $B$ cỡ $3 \times 3$.
3. Đại số Lie của nhóm các ánh xạ $ax + b$ có compact không?
:::
