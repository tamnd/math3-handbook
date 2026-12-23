---
title: "Lời giải"
source: content/G13-schemes/12-functor-of-points/solutions.md
source_hash: "e0b4ae93"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fop-opening
1. Các bình phương trong $\mathbb{F}_3$ là $0$ và $1$, nên $C(\mathbb{F}_3) = \{ (\pm 1, 0), (0, \pm 1) \}$. Ta có $(0, 1)^2 = (-1, 0)$ và $(0, 1)^3 = (0, -1)$. Vậy $(0, 1)$ sinh ra nhóm.
2. Các bình phương trong $\mathbb{F}_5$ là $0, 1, 4$. Chỉ có các tổng $1 + 0$ và $0 + 1$ bằng $1$. Vậy có $4$ phần tử.
3. Các phần tử là $(1, 0), (5, 0), (1, 4), (5, 4)$. Chúng là hạt nhân của đồng cấu $C(\mathbb{Z}/8) \to C(\mathbb{Z}/4)$, nên chúng tạo thành một nhóm con. Chẳng hạn $(1, 4)^2 = (1 - 16, 8) = (1, 0)$ và $(5, 0)(1, 4) = (5, 20) = (5, 4)$.
4. Đó là $(x, y) \mapsto (x, y) \cdot (x, y)$, phép này nhân đôi góc.
:::

::: answer chk:fop-yoneda
1. Một quy tắc như vậy là một ánh xạ tự nhiên từ hàm tử của $\mathbb{A}^1$ đến chính nó. Vậy nó được cho bởi một đa thức $f \in \mathbb{Z}[t]$, và nó gửi $a$ đến $f(a)$. Các ví dụ là $a \mapsto a^2$ và $a \mapsto 3a^5 - 1$. Quy tắc gửi $0$ đến $0$ và mọi phần tử khác đến $1$ không tương thích với $\mathbb{Z} \to \mathbb{Z}/2$, vì $2$ đi đến $0$.
2. Đây là các cặp khác $0$ modulo $2$ và khác $0$ modulo $3$. Vậy có $3 \cdot 8 = 24$ cặp.
3. Phương trình $ab = 0$ đúng modulo $6$ khi và chỉ khi nó đúng modulo $2$ và modulo $3$. Có $3 \cdot 5 = 15$ nghiệm. Hai trục chứa $11$ cặp. Bốn nghiệm còn lại là $(2, 3)$, $(4, 3)$, $(3, 2)$ và $(3, 4)$.
4. Ta dùng nó ở chỗ các cấu xạ trên các tập con mở afin của $X$ được dán lại thành một cấu xạ $X \to Y$.
:::

::: answer chk:fop-zariski
1. Cho $T$ là hợp rời của hai tập mở khác rỗng $T_1$ và $T_2$. Ánh xạ hằng $0$ trên $T_1$ và ánh xạ hằng $1$ trên $T_2$ trùng nhau trên phần giao rỗng. Nhưng không có ánh xạ hằng nào trên $T$ có thu hẹp là cả hai ánh xạ này.
2. Đó là tập mở $D(\xi)$ gồm các điểm mà tại đó giá trị của $\xi$ khác $0$. Kéo lùi của $\xi$ theo $g$ khả nghịch khi và chỉ khi $g$ có ảnh nằm trong $D(\xi)$.
3. Trong một trường, mỗi phần tử là $0$ hoặc khả nghịch. Nhưng $F''$ không phải là một hàm tử con mở. Với $T = \mathbb{A}^1$ và tọa độ $\xi = x$, kéo lùi $g^\ast x$ là $0$ khi và chỉ khi $g$ phân tích qua lược đồ con đóng $V(x)$, và đây không phải là một lược đồ con mở.
:::

::: answer chk:fop-grassmannian
1. Nó có $\binom{5}{2} = 10$ bản đồ và có số chiều tương đối $6$. Điều này cũng đúng với $\operatorname{Gr}(3, 5)$.
2. Môđun thứ nhất là một điểm: các vectơ $(2, 3)$ và $(1, 1)$ là một cơ sở của $\mathbb{Z}^2$. Môđun thứ hai không phải là một điểm. Trong $\mathbb{Z}^2/\mathbb{Z}(4, 6)$, lớp của $(2, 3)$ khác $0$ và có cấp $2$, nên thương này không tự do.
3. Theo chứng minh, điểm với giá trị trong $\mathbb{Z}_{(2)}$ là $W_K \cap \mathbb{Z}_{(2)}^2$. Nó được sinh bởi $(2, 3)$, và modulo $2$ ta được đường thẳng sinh bởi $(0, 1)$.
4. Khi đó ánh xạ $g^\ast\mathcal{W} \to \mathcal{O}_{T'}^n$ không nhất thiết là đơn ánh. Vậy $g^\ast\mathcal{W}$ không phải là một môđun con, và không có hàm tử nào. Trong @pit:fop-submodule, kéo lùi của $2\mathbb{Z}$ lên $\mathbb{F}_2$ có hạng $1$, và ánh xạ của nó đến $\mathbb{F}_2$ là $0$.
:::

::: answer chk:fop-tangent
1. Điều kiện đối với $(v_1, v_2)$ tại điểm $(a, b)$ là $2bv_2 = 3a^2v_1$. Tại $(0, 0)$ điều kiện này luôn đúng, và không gian tiếp xúc là mặt phẳng. Tại $(1, 1)$ nó là $2v_2 = 3v_1$. Trong một trường, các số $2$ và $3$ không cùng bằng $0$, nên không gian tiếp xúc là một đường thẳng.
2. Đó là đường thẳng sinh bởi $e_1 + 2\varepsilon e_2 - \varepsilon e_3$.
3. Các phần tử $c\varepsilon$ với $c \in k$ đều có bình phương $0$, nên $T_0F$ có số chiều $1$. Tập $F(k)$ chỉ có một phần tử là $0$.
:::

::: answer chk:fop-groups
1. Đặt $d = x_{11}x_{22} - x_{12}x_{21}$. Đồng cấu là $x_{11} \mapsto x_{22}/d$, $x_{22} \mapsto x_{11}/d$, $x_{12} \mapsto -x_{12}/d$, $x_{21} \mapsto -x_{21}/d$.
2. Không. Ta có $(1 + s)(1 + t) = 1 + s + t + st$, và $st \ne 0$ trong $A$. Vậy ảnh của $s + t$ không phải là tích của các ảnh.
3. Thớ là $\operatorname{Spec}\mathbb{F}_p[x]/(x^6 - 1)$. Đạo hàm $6x^5$ không có nghiệm chung với $x^6 - 1$ khi $p \ge 5$, nên thớ là thu gọn. Với $p = 2$ và $p = 3$, đa thức là $(x^3 - 1)^2$ và $(x^2 - 1)^3$, và thớ không thu gọn.
4. Ta có $(1 + c\varepsilon)^n = 1 + nc\varepsilon$. Vậy $T_1\mu_n$ là $0$ nếu $n \ne 0$ trong $k$, và nó là $k$ nếu đặc số của $k$ là một ước của $n$.
:::

::: answer chk:fop-moduli
1. Đó là $Z = \operatorname{Spec} k[t, x]/(x^2 - t)$. Với $t = 0$, thớ là điểm kép $x^2 = 0$. Với $t = 1$, thớ được cho bởi $x^2 = 1$. Đó là hai điểm $\pm 1$, hoặc một điểm kép nếu $\operatorname{char} k = 2$.
2. Vành của nó là $k[t, t^{-1}]$, và đây không phải là một môđun hữu hạn sinh trên $k[t]$. Vậy $Z \to T$ không hữu hạn.
3. Có, $\operatorname{Spec} k$ là một $k$-lược đồ khác rỗng, và chứng minh dùng $T = \mathbb{P}^1_k$. Thương là $0$ với mọi $T$, và $\operatorname{Spec} k$ biểu diễn nó.
4. Cho $T = \mathbb{P}^1_k$. Bó $\mathcal{O}(1) \oplus \mathcal{O}$ và bó tự do hạng $2$ đẳng cấu trên $U_0$ và trên $U_1$. Chúng không đẳng cấu trên $T$, vì các lũy thừa ngoài bậc hai của chúng là $\mathcal{O}(1)$ và $\mathcal{O}$. Vậy hàm tử không phải là một bó Zariski, và không có lược đồ nào biểu diễn nó.
:::

::: answer chk:fop-computing
1. Với cột trụ $1$ có các ma trận $(1, a, b)$ với $a, b \in \{ 0, 1 \}$, với cột trụ $2$ có các ma trận $(0, 1, a)$, và với cột trụ $3$ có ma trận $(0, 0, 1)$. Vậy có $4 + 2 + 1 = 7$ ma trận.
2. Trên $\mathbb{F}_3$ có $4$ điểm, và mỗi điểm có $3$ phép nâng. Vậy có $12$ điểm.
3. Công thức cho $8^4 \cdot \frac{1}{2} \cdot \frac{3}{4} = 1536 = 16 \cdot 96$. Mỗi ma trận trên $\mathbb{Z}/4$ có $2^4 = 16$ phép nâng lên $\mathbb{Z}/8$, và một phép nâng của một ma trận khả nghịch thì khả nghịch.
:::

::: answer chk:fop-next
1. Đó là @prop:fop-sheaf, phần 1.
2. Đó là $A^n/W$, một môđun tự do địa phương hạng $n - r$.
3. Ánh xạ phải liên tục. Một tập compact vô hạn $T$ có một điểm $t$ không mở, và ở gần $t$ các giá trị phải gần với giá trị tại $t$. Vậy tôpô của $T$ nối các số của họ lại với nhau.
:::

::: solution exr:fop-integer-circle
Xét một nghiệm nguyên của $x^2 + y^2 = 1$. Khi đó $x^2 \le 1$ và $y^2 \le 1$, và đúng một trong hai bình phương là $1$. Các điểm là $(\pm 1, 0)$ và $(0, \pm 1)$. Điểm $(0, 1)$ có bình phương $(-1, 0)$ và lập phương $(0, -1)$. Vậy nhóm là cyclic cấp $4$.
:::

::: solution exr:fop-gl2-six
Theo định lý phần dư Trung Hoa, $\mathbb{Z}/6 = \mathbb{Z}/2 \times \mathbb{Z}/3$. Một ma trận trên một tích các vành là một cặp ma trận, và nó khả nghịch khi và chỉ khi cả hai đều khả nghịch. Vậy số phần tử là $6 \cdot 48 = 288$.
:::

::: solution exr:fop-mu4
1. Trên $\mathbb{F}_5$ ta có $x^4 - 1 = (x - 1)(x - 2)(x - 3)(x - 4)$. Có bốn điểm bậc $1$. Nhóm là $\mathbb{F}_5^\times$, cyclic cấp $4$.
2. Trên $\mathbb{F}_7$ ta có $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$, và $-1$ không phải là một bình phương modulo $7$. Có hai điểm bậc $1$ và một điểm bậc $2$. Nhóm là $\{ \pm 1 \}$.
3. Trên $\mathbb{F}_2$ ta có $x^4 - 1 = (x - 1)^4$. Có một điểm bậc $1$ với bội $4$. Nhóm $\mu_4(\mathbb{F}_2)$ là tầm thường.
:::

::: solution exr:fop-cross
Một điểm trên $0$ là $(a\varepsilon, b\varepsilon)$ với $a, b \in k$, và đẳng thức $a\varepsilon \cdot b\varepsilon = 0$ luôn đúng. Vậy không gian tiếp xúc là cả mặt phẳng, có số chiều $2$. Một điểm trên $(1, 0)$ là $(1 + a\varepsilon, b\varepsilon)$, và tích là $b\varepsilon$. Vậy $b = 0$, và không gian tiếp xúc là đường thẳng gồm các vectơ $(a, 0)$.
:::

::: solution exr:fop-idempotents
Một đồng cấu $\mathbb{Z}[x]/(x^2 - x) \to A$ được cho bởi ảnh $e$ của $x$, và điều kiện là $e^2 = e$. Vậy $E = \operatorname{Spec}\mathbb{Z}[x]/(x^2 - x)$ biểu diễn hàm tử này trên các vành, và $F(T) = E(T)$.

Theo định lý phần dư Trung Hoa, $\mathbb{Z}[x]/(x^2 - x) \cong \mathbb{Z} \times \mathbb{Z}$. Vậy $E$ là hợp rời của hai bản sao của $\operatorname{Spec}\mathbb{Z}$. Một cấu xạ $T \to E$ được cho bởi nghịch ảnh của bản sao $x = 1$, vì mỗi lược đồ có đúng một cấu xạ đến $\operatorname{Spec}\mathbb{Z}$. Do đó $F(T)$ là tập các tập con vừa mở vừa đóng của $T$.
:::

::: hint exr:fop-squares
Đặt $K = \mathbb{Q}(\sqrt{2})$ với phép liên hợp $\sigma$. Dùng cách mô tả $X(K)$ bằng các điểm cùng với các đồng cấu $\kappa(x) \to K$.
:::

::: solution exr:fop-squares
Đặt $K = \mathbb{Q}(\sqrt{2})$, và gọi $\sigma$ là tự đẳng cấu của nó với $\sigma(\sqrt{2}) = -\sqrt{2}$. Giả sử một lược đồ $X$ biểu diễn $F$. Theo @prop:schm-points, một phần tử của $X(K)$ là một cặp $(x, \tau)$ với $\tau : \kappa(x) \to K$. Nếu $\sigma$ cố định nó thì $\sigma\tau = \tau$. Vậy $\tau$ có giá trị trong trường cố định $\mathbb{Q}$, và phần tử này đến từ $X(\mathbb{Q})$. Do đó mỗi phần tử của $F(K)$ được $\sigma$ cố định đều đến từ $F(\mathbb{Q})$. Nhưng $2 = (\sqrt{2})^2$ nằm trong $F(K)$ và được $\sigma$ cố định, và $2$ không phải là một bình phương trong $\mathbb{Q}$. Vậy không có lược đồ nào biểu diễn $F$.
:::

::: solution exr:fop-circle-gm
Với một $R$-đại số $A$ và $(x, y) \in C(A)$, đặt $u = x + iy$. Vì $(x + iy)(x - iy) = x^2 + y^2 = 1$, phần tử này khả nghịch. Do $i^2 = -1$ ta có $(x + iy)(x' + iy') = (xx' - yy') + i(xy' + yx')$. Vậy $(x, y) \mapsto u$ là một đồng cấu $C(A) \to A^\times$. Nó tự nhiên theo $A$.

Ánh xạ ngược là
$$ u \mapsto \Bigl(\frac{u + u^{-1}}{2},\ \frac{u - u^{-1}}{2i}\Bigr) . $$
Điểm này nằm trên đường tròn, vì $\frac{1}{4}\bigl((u + u^{-1})^2 - (u - u^{-1})^2\bigr) = 1$. Hai ánh xạ là ngược của nhau: đẳng thức $x - iy = u^{-1}$ cho lại $x$ và $y$, và ngược lại $\frac{1}{2}(u + u^{-1}) + \frac{1}{2}(u - u^{-1}) = u$. Theo @thm:fop-rings, định lý đúng trên mọi vành $R$, các lược đồ này đẳng cấu, và đẳng cấu này tôn trọng các tích.

Với $R = \mathbb{F}_{13}$, lấy $i = 5$. Số điểm là $|\mathbb{F}_{13}^\times| = 12$.
:::

::: solution exr:fop-characters
Một cấu xạ $\mathbb{G}_m \to \mathbb{G}_m$ là một phần tử khả nghịch $f$ của $k[x, x^{-1}]$. Các phần tử khả nghịch là $cx^n$ với $c \in k^\times$ và $n \in \mathbb{Z}$. Trên các điểm, ánh xạ là $a \mapsto ca^n$. Nó là một đồng cấu khi và chỉ khi $cx^ny^n = cx^n \cdot cy^n$ trong $k[x^{\pm 1}, y^{\pm 1}]$, tức là khi $c = c^2$. Vậy $c = 1$, và các đồng cấu là các ánh xạ $a \mapsto a^n$ với $n \in \mathbb{Z}$. Chúng khác nhau với các $n$ khác nhau.
:::

::: solution exr:fop-count-subspaces
Ta đếm các danh sách $(v_1, \dots, v_r)$ gồm các vectơ độc lập trong $\mathbb{F}_q^n$. Vectơ $v_{i + 1}$ có thể là bất kỳ vectơ nào nằm ngoài không gian sinh bởi $v_1, \dots, v_i$, và không gian này có $q^i$ phần tử. Vậy có $\prod_{i = 0}^{r - 1}(q^n - q^i)$ danh sách. Theo cùng lập luận với $n = r$, mỗi không gian con có số chiều $r$ có $\prod_{i = 0}^{r - 1}(q^r - q^i)$ cơ sở. Thương là số các không gian con.

Với $r = 2$, $n = 4$, ta được $15 \cdot 14/(3 \cdot 2) = 35$ khi $q = 2$, và $80 \cdot 78/(8 \cdot 6) = 130$ khi $q = 3$.
:::

::: hint exr:fop-sequences
Đối ngẫu của một không gian vectơ có một cơ sở vô hạn $I$ là không gian của mọi hàm trên $I$. Nó có đếm được không?
:::

::: solution exr:fop-sequences
1. Cho $a_1, \dots, a_r$ sinh ra iđêan đơn vị của $A$, và cho $\xi_i \in F(A_{a_i})$ trùng nhau trên các vành $A_{a_ia_j}$. Với mỗi $m$, các số hạng thứ $m$ dán lại thành đúng một phần tử của $A$, vì $A \mapsto A$ là hàm tử của $\mathbb{A}^1$. Chỉ có hữu hạn phần tử trong số này khác $0$, vì có hữu hạn $\xi_i$, và mỗi phần tử này có hữu hạn số hạng khác $0$. Vậy $F$ là một bó Zariski.

   Các phần tử của $T_0F$ là các dãy $(c_1\varepsilon, c_2\varepsilon, \dots)$ với $c_m \in k$ và chỉ có hữu hạn $c_m \ne 0$. Phép cộng và phép nhân với các vô hướng tác động lên từng số hạng. Vậy $T_0F$ là một không gian vectơ trên $\mathbb{F}_2$ có một cơ sở vô hạn đếm được. Nó là một tập vô hạn đếm được.
2. Giả sử $X$ biểu diễn $F$, và gọi $x \in X(k)$ là điểm của dãy $0$. Các phép toán của một không gian tiếp xúc được xác định bởi hàm tử. Vậy $T_0F \cong \operatorname{Hom}_k(E, k)$ với $E = \mathfrak{m}/\mathfrak{m}^2$, theo @prop:fop-tangent. Nếu $E$ có số chiều hữu hạn thì đối ngẫu này là một tập hữu hạn. Nếu $E$ có một cơ sở vô hạn $I$ thì đối ngẫu là tập mọi hàm $I \to \mathbb{F}_2$, tức là tập mọi tập con của $I$. Tập này không đếm được. Trong cả hai trường hợp nó không phải là một tập vô hạn đếm được, mâu thuẫn.
:::

::: solution exr:fop-separated
1. Gọi $x$ là điểm ảnh. Hợp thành $k \to \kappa(x) \to k$ là đồng nhất, nên $\kappa(x) = k$. Ta kiểm tra cấu xạ này trên các tập mở afin $U = \operatorname{Spec} B$ của $X$. Nếu $x \in U$ thì cấu xạ được cho bởi một đồng cấu của các $k$-đại số $B \to k$. Nó là toàn ánh, nên $\operatorname{Spec} k \to U$ là một phép nhúng đóng. Nếu $x \notin U$ thì nghịch ảnh của $U$ là rỗng, và lược đồ rỗng là một lược đồ con đóng của $U$. Tính chất “là một phép nhúng đóng” có tính địa phương trên $X$, nên ta có điều cần chứng minh.
2. Cho $d : G \times_k G \to G$ là cấu xạ $(g, h) \mapsto gh^{-1}$ trên các điểm. Một cặp $(g, h) \in G(T) \times G(T)$ thỏa mãn $g = h$ khi và chỉ khi $d(g, h)$ là phần tử đơn vị của $G(T)$. Xét hình vuông gồm đường chéo $G \to G \times_k G$, cấu xạ $d$, cấu xạ cấu trúc $G \to \operatorname{Spec} k$ và $e : \operatorname{Spec} k \to G$. Theo điều vừa nêu, hình vuông này là một tích thớ. Theo phần 1, cấu xạ $e$ là một phép nhúng đóng. Một phép đổi cơ sở của một phép nhúng đóng là một phép nhúng đóng (@prop:fpr-immersions). Vậy đường chéo là một phép nhúng đóng, và $G$ tách.
:::

::: solution exr:fop-orthogonal
Một điểm trên $1$ là $1 + \varepsilon N$ với một ma trận $N$ trên $k$. Ta có
$$ (1 + \varepsilon N)^{\mathsf{T}}(1 + \varepsilon N) = 1 + \varepsilon(N + N^{\mathsf{T}}) . $$
Vậy không gian tiếp xúc là không gian các ma trận thỏa mãn $N^{\mathsf{T}} = -N$.

Nếu $\operatorname{char} k \ne 2$ thì đường chéo của $N$ là $0$, và các phần tử nằm phía trên đường chéo là tự do. Số chiều là $n(n - 1)/2$. Nếu $\operatorname{char} k = 2$ thì điều kiện là $N^{\mathsf{T}} = N$. Đường chéo cũng tự do, và số chiều là $n(n + 1)/2$.

Lược đồ $\operatorname{O}_1$ được cho bởi $x^2 = 1$, nên nó là $\mu_2$. Với $\operatorname{char} k \ne 2$, nó gồm hai điểm $\operatorname{Spec} k$, và nó trơn. Với $\operatorname{char} k = 2$, nó là $\operatorname{Spec} k[x]/((x - 1)^2)$. Lược đồ này không thu gọn, nên nó không trơn.
:::

::: hint exr:fop-alpha-mu
Với phần 2, hãy viết đồng cấu thành một đa thức $f$ bậc nhỏ hơn $p$ với $f(x + y) = f(x)f(y)$ modulo $x^p$ và $y^p$. So sánh các hạng tử tuyến tính theo $y$.
:::

::: solution exr:fop-alpha-mu
1. Trong đặc số $p$ ta có $x^p - 1 = (x - 1)^p$. Vậy $x \mapsto x - 1$ cho một đẳng cấu $\mathbb{F}_p[x]/(x^p) \to \mathbb{F}_p[x]/(x^p - 1)$.
2. Một cấu xạ $\alpha_p \to \mathbb{G}_m$ là một phần tử khả nghịch của $\mathbb{F}_p[x]/(x^p)$, được viết thành một đa thức $f = f_0 + f_1x + \dots + f_{p - 1}x^{p - 1}$. Nó là một đồng cấu khi và chỉ khi
$$ f(x + y) = f(x)f(y) \quad\text{trong } \mathbb{F}_p[x, y]/(x^p, y^p) . $$
   Phần tử đơn vị đi đến phần tử đơn vị, nên $f_0 = 1$. Ta so sánh các hệ số của $y$. Chúng là các đa thức theo $x$ có bậc nhỏ hơn $p$, và ta được $f'(x) = f_1f(x)$. Hệ số của $x^{p - 1}$ trong $f'$ là $0$, nên $f_1f_{p - 1} = 0$. Hệ số của $x^{m - 1}$ cho $mf_m = f_1f_{m - 1}$ với $1 \le m \le p - 1$, và do đó $m!f_m = f_1^m$. Với $m = p - 1$, ta được $f_1^p = 0$. Vậy $f_1 = 0$, mọi $f_m$ với $m \ge 1$ là $0$, và $f = 1$.

   Hợp thành của một đẳng cấu $\alpha_p \to \mu_p$ với phép bao hàm $\mu_p \to \mathbb{G}_m$ sẽ là một đồng cấu đơn ánh trên các điểm. Đồng cấu tầm thường không đơn ánh trên $\alpha_p(\mathbb{F}_p[\varepsilon])$, một nhóm có $p$ phần tử. Vậy không có đẳng cấu nào như thế.
:::

::: solution exr:fop-distinct-points
Cấu xạ $Z \to T$ phẳng và trình bày hữu hạn, vì một cách địa phương trên $T$ nó được cho bởi đại số tự do $A[x]/(f)$. Một cấu xạ là étale khi nó trơn với số chiều tương đối $0$ (@def:smo-etale). Vì $T$ là Noether địa phương, @thm:flm-smooth cho phép ta kiểm tra điều này trên các thớ. Thớ trên $t \in T$ là $\operatorname{Spec}\kappa[x]/(f_t)$ với $\kappa = \kappa(t)$ và $f_t$ là ảnh của $f$.

Theo tiêu chuẩn Jacobi cho một phương trình một biến, thớ này étale trên $\kappa$ khi và chỉ khi $f_t$ và đạo hàm $f_t'$ của nó sinh ra iđêan đơn vị của $\kappa[x]$. Điều này có nghĩa là $f_t$ không có nghiệm bội trong một bao đóng đại số của $\kappa$. Theo tính chất của biệt thức, điều này đúng khi và chỉ khi $\Delta(t) = \Delta(c_1(t), \dots, c_n(t)) \ne 0$ trong $\kappa$.

Vậy $Z \to T$ là étale khi và chỉ khi $\Delta(t) \ne 0$ với mọi $t \in T$. Điều này nói rằng ảnh của $T \to \mathbb{A}^n$ nằm trong $D(\Delta)$.
:::

::: solution exr:fop-frobenius
1. Hạt nhân là $K(A) = \{ a : a^p = 0 \}$ với $\mathbb{G}_a$ và $\{ a : a^p = 1 \}$ với $\mathbb{G}_m$. Vậy $K$ là $\alpha_p$ và $\mu_p$.

   Với $\mathbb{G}_a$, cấu xạ $\varphi$ ứng với đồng cấu $k[x] \to k[x]$ của các $k$-đại số với $x \mapsto x^p$. Nó là đơn ánh với ảnh $R = k[x^p]$, và $k[x]$ nguyên trên $R$. Vậy mỗi iđêan nguyên tố của $R$ là $\mathfrak{q} \cap R$ với một iđêan nguyên tố $\mathfrak{q}$ của $k[x]$. Với $g \in k[x]$ ta có $g^p \in R$, vì lũy thừa bậc $p$ của một tổng là tổng của các lũy thừa bậc $p$. Bây giờ $g \in \mathfrak{q}$ khi và chỉ khi $g^p \in \mathfrak{q} \cap R$. Vậy $\mathfrak{q} \cap R$ xác định $\mathfrak{q}$, và $\varphi$ là một song ánh trên các điểm. Không gian $\mathbb{G}_m$ là tập con mở $D(x)$, và nó là nghịch ảnh của chính nó. Vậy $\varphi$ cũng là một song ánh ở đó.
2. Các phần tử $\varepsilon \in \alpha_p(k[\varepsilon])$ và $1 + \varepsilon \in \mu_p(k[\varepsilon])$ không phải là phần tử đơn vị. Vậy $K$ không tầm thường. Trong một trường đóng đại số, mỗi phần tử $a$ có một căn bậc $p$, vì $x^p - a$ có một nghiệm, và căn của $a \ne 0$ khác $0$. Nhưng với $A = k[x, x^{-1}]$, phần tử khả nghịch $x$ không phải là một lũy thừa bậc $p$. Vậy $G(A) \to G(A)$ không phải là toàn ánh, trong cả hai trường hợp.
:::

::: hint exr:fop-hilbert-tangent
Với phần 1, dùng @thm:flt-ideal-criterion. Vành $k[\varepsilon]$ chỉ có ba iđêan. Với phần 2, hãy xem @prop:fop-tangent-grassmannian.
:::

::: solution exr:fop-hilbert-tangent
1. Các iđêan của $k[\varepsilon]$ là $0$, $(\varepsilon)$ và $(1)$. Theo @thm:flt-ideal-criterion, môđun $M$ phẳng khi và chỉ khi $(\varepsilon) \otimes M \to M$ là đơn ánh. Iđêan $(\varepsilon)$ đẳng cấu với $k[\varepsilon]/(\varepsilon)$, qua $\varepsilon \mapsto 1$. Vậy $(\varepsilon) \otimes M \cong M/\varepsilon M$, và ánh xạ trở thành $m + \varepsilon M \mapsto \varepsilon m$. Nó là đơn ánh khi và chỉ khi $\varepsilon m = 0$ kéo theo $m \in \varepsilon M$.
2. Với $\varphi \in \operatorname{Hom}_B(I, B/I)$, đặt
$$ J_\varphi = \{ a + \varepsilon b : a \in I,\ b + I = \varphi(a) \} . $$
   Nó đóng với phép cộng. Với $c + \varepsilon d \in B[\varepsilon]$ ta có $(c + \varepsilon d)(a + \varepsilon b) = ca + \varepsilon(cb + da)$, và $cb + da + I = c\varphi(a) = \varphi(ca)$. Vậy $J_\varphi$ là một iđêan, và ảnh của nó trong $B$ là $I$. Đặt $M = B[\varepsilon]/J_\varphi$, và cho $m$ là lớp của $c + \varepsilon d$ với $\varepsilon m = 0$. Khi đó $\varepsilon c \in J_\varphi$, nên $c + I = \varphi(0) = 0$ và $c \in I$. Chọn $b$ với $b + I = \varphi(c)$. Khi đó $c + \varepsilon b \in J_\varphi$, và $m$ là lớp của $\varepsilon(d - b)$. Theo phần 1, môđun $M$ phẳng.

   Ngược lại, cho $J$ là một biến dạng. Ta khẳng định rằng $\varepsilon c \in J$ khi và chỉ khi $c \in I$. Nếu $c \in I$ thì có $c + \varepsilon b \in J$, và $\varepsilon c = \varepsilon(c + \varepsilon b) \in J$. Nếu $\varepsilon c \in J$ thì theo phần 1, lớp của $c$ nằm trong $\varepsilon M$. Vậy $c - \varepsilon e \in J$ với một $e \in B$ nào đó, và $c \in I$. Với $a \in I$, chọn $a + \varepsilon b \in J$. Theo khẳng định trên, $b$ là duy nhất modulo $I$. Ta đặt $\varphi(a) = b + I$. Ánh xạ này là $B$-tuyến tính, vì $J$ là một iđêan, và $J = J_\varphi$. Hai cách dựng là ngược của nhau.
3. Đặt $B = k[x, y]$. Vành $B/I$ có cơ sở $1, x, y$. Với một biến dạng $J$, vành $B[\varepsilon]/J$ hữu hạn trên $k[\varepsilon]$, vì nó được sinh bởi các phép nâng của $1, x, y$. Vậy mỗi biến dạng là một điểm của hàm tử Hilbert của $\mathbb{A}^2_k$, và không gian tiếp xúc là $\operatorname{Hom}_B(I, B/I)$.

   Iđêan $I$ được sinh bởi $x^2, xy, y^2$, và mọi hệ thức giữa chúng suy ra từ $y \cdot x^2 = x \cdot xy$ và $y \cdot xy = x \cdot y^2$. Vậy một đồng cấu là một bộ ba $(a, b, c)$ trong $B/I$ với $ya = xb$ và $yb = xc$. Gọi $a_0, b_0, c_0$ là các hạng tử hằng. Các tích của $x$ và $y$ với $x$ và $y$ là $0$ trong $B/I$. Vậy các điều kiện là $a_0y = b_0x$ và $b_0y = c_0x$, tức là $a_0 = b_0 = c_0 = 0$. Các hạng tử tuyến tính là tự do, và có $3 \cdot 2 = 6$ hạng tử như vậy. Số chiều là $6$.
:::

::: solution exr:fop-count-mod-m
1. Mỗi hạng tử trực tiếp $W$ hạng $r$ của $(\mathbb{Z}/m)^n$ là tự do, vì $\mathbb{Z}/m$ là một tích hữu hạn các vành địa phương. Các hàng của một ma trận cỡ $r \times n$ là một cơ sở của một hạng tử trực tiếp khi và chỉ khi các định thức con cỡ $r$ của nó sinh ra iđêan đơn vị. Điều này có nghĩa là các hàng độc lập modulo mỗi ước nguyên tố $p$ của $m$. Mỗi $W$ có $|\operatorname{GL}_r(\mathbb{Z}/m)|$ cơ sở. Vậy ta đếm các ma trận mà các định thức con cùng với $m$ có ước chung lớn nhất bằng $1$, rồi chia cho số cơ sở. Hàm `Summands` trong `examples/G13/functors/` làm việc này. Với $\operatorname{Gr}(2, 4)$ và $m = 2, 3, 4$, nó tìm thấy $35, 130, 560$.
2. Với $m = \prod p^e$, số này là
$$ \prod_{p \mid m} p^{(e - 1)r(n - r)} \prod_{i = 0}^{r - 1}\frac{p^n - p^i}{p^r - p^i} . $$
   Các điểm trên một tích các vành là các danh sách điểm, và theo các bản đồ, một điểm trên $\mathbb{F}_p$ có $p^{(e - 1)r(n - r)}$ phép nâng lên $\mathbb{Z}/p^e$. Với $r = 1$, $n = 2$, số này là $\prod_{p \mid m}(p^e + p^{e - 1}) = m\prod_{p \mid m}(1 + 1/p)$. Với $m$ nguyên tố, nó là $m + 1$. Nếu $m = p^e$ với $e \ge 2$ thì nó là $m + p^{e - 1} > m + 1$. Nếu $m$ có hai ước nguyên tố khác nhau $p$ và $q$ thì nó lớn hơn $m + m/p > m + 1$. Vậy hai số bằng nhau khi và chỉ khi $m$ là số nguyên tố. Chương trình xác nhận công thức với $m \le 12$.
:::

::: solution exr:fop-lean
```lean
import Mathlib

open LaurentPolynomial

example (A : Type*) [CommRing A] (u : Aˣ) :
    ∃! f : ℤ[T;T⁻¹] →+* A, f (T 1) = u := by
  refine ⟨eval₂ (Int.castRingHom A) u, by simp, fun g hg => ?_⟩
  refine IsLocalization.ringHom_ext (Submonoid.powers (Polynomial.X : Polynomial ℤ)) ?_
  refine Polynomial.ringHom_ext' (RingHom.ext_int _ _) ?_
  simp [hg]
```

Trên giấy: vành $\mathbb{Z}[T, T^{-1}]$ là địa phương hóa của $\mathbb{Z}[T]$ tại các lũy thừa của $T$. Một đồng cấu từ $\mathbb{Z}[T]$ được cho bởi ảnh $u$ của $T$. Nó mở rộng được lên địa phương hóa khi và chỉ khi $u$ khả nghịch, và khi đó chỉ theo một cách. Vậy $\operatorname{Spec}\mathbb{Z}[T, T^{-1}] = \mathbb{G}_m$ biểu diễn $A \mapsto A^\times$. Chứng minh Lean dùng `LaurentPolynomial.eval₂` cho sự tồn tại và `IsLocalization.ringHom_ext` cho tính duy nhất.
:::
