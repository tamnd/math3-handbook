---
title: "Số chiều của thớ"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/05-vdim-fibres.md
source_hash: "ed66942a"
translator: agent
reviewed_by: ""
---

## Một ánh xạ ép bẹp một đường thẳng

::: example ex:vdim-crush (Ánh xạ từ (x, y) đến (x, xy))
Cho $\varphi : \mathbb{A}^2 \to \mathbb{A}^2$, $\varphi(x, y) = (x, xy)$ (@fig:vdim-fibres). Các thớ là gì?

- Nếu $a \ne 0$ thì thớ trên $(a, b)$ là một điểm duy nhất $(a, b/a)$.
- Trên $(0, 0)$ thớ là toàn bộ đường thẳng $x = 0$.
- Trên $(0, b)$ với $b \ne 0$ nó rỗng.

Vậy ảnh là $\{ a \ne 0 \} \cup \{ (0, 0) \}$. Nó trù mật. Nó không mở. Một tập mở chứa gốc tọa độ thì chứa mọi điểm của đường thẳng $a = 0$ trừ hữu hạn điểm, và do đó cũng chứa các điểm $(0, b)$ với $b \ne 0$. Vậy nó không mở cũng không đóng.
:::

::: figure fig:vdim-fibres {fig=g7-vdim-fibres width=0.95}
Ánh xạ $(x, y) \mapsto (u, v) = (x, xy)$. Các đường thẳng nằm ngang $y = c$ đi đến các đường thẳng đi qua gốc tọa độ có hệ số góc $c$. Đường thẳng đứng $x = 0$ đi đến gốc tọa độ. Phần còn lại của trục đứng ở bên phải không nằm trong ảnh.
:::

Phần lớn các thớ có số chiều $0 = 2 - 2$. Một số thớ đặc biệt lớn hơn. Không thớ khác rỗng nào nhỏ hơn, vì điều đó sẽ cần một số chiều âm. Các khẳng định này đúng trong trường hợp tổng quát.

::: theorem thm:vdim-fibres (Định lý về số chiều của thớ) {lean="none: Mathlib has no morphisms of quasi-projective varieties as maps with the Zariski topology, so the dimension of fibres has no statement there"}
Cho $\varphi : X \to Y$ là một cấu xạ trội của các đa tạp tựa xạ ảnh bất khả quy, với $r = \dim X$ và $s = \dim Y$. Khi đó $s \le r$.

1. Với mọi $q \in \varphi(X)$, mỗi thành phần của $\varphi^{-1}(q)$ có số chiều ít nhất là $r - s$.
2. Có một tập mở khác rỗng $V \subseteq Y$ với $V \subseteq \varphi(X)$ sao cho $\varphi^{-1}(q)$ có số chiều thuần $r - s$ với mọi $q \in V$.
:::

Ta gọi đó là **định lý về số chiều của thớ**. Phần 1 đếm các phương trình. Một điểm của một đa tạp có số chiều $s$ được cho bởi $s$ phương trình gần điểm này, và các kéo lùi của chúng là $s$ phương trình cho thớ. Trong phần 2, $X$ trở thành một tích với một không gian afin trên một tập mở, sai khác một cấu xạ hữu hạn.

::: proof
Đồng cấu $\varphi^* : k(Y) \to k(X)$ là đơn ánh (@thm:mrat-function-fields), nên $s \le r$ theo @thm:vdim-trdeg.

*Phần 1.* Thay $Y$ bằng một lân cận mở afin của $q$ và $X$ bằng nghịch ảnh của nó. Các số chiều không thay đổi. Theo chuẩn hóa Noether có một cấu xạ hữu hạn toàn ánh $(g_1, \dots, g_s) : Y \to \mathbb{A}^s$. Các không điểm chung trong $Y$ của các hàm $g_i - g_i(q)$ là hữu hạn điểm $q = q_1, q_2, \dots, q_t$. Vậy các không điểm chung trong $X$ của $s$ hàm $\varphi^*(g_i - g_i(q))$ lập thành hợp rời của các tập đóng $\varphi^{-1}(q_1), \dots, \varphi^{-1}(q_t)$. Do đó một thành phần của $\varphi^{-1}(q)$ là một thành phần của tập không điểm của $s$ hàm trên $X$. Theo @cor:vdim-many-equations số chiều của nó ít nhất là $r - s$.

*Phần 2 với $X$ và $Y$ afin.* Đặt $e = r - s$. Vì $\varphi$ là trội, $\varphi^*$ là đơn ánh, và ta coi $A = k[Y]$ là một vành con của $B = k[X]$. Cho $K = k(Y)$, và cho $B_K \subseteq k(X)$ là vành các thương $b/a$ với $b \in B$ và $a \in A \setminus \{ 0 \}$. Nó là một $K$-đại số hữu hạn sinh với trường các thương $k(X)$, và $\operatorname{trdeg}_K k(X) = r - s = e$, vì các bậc siêu việt cộng lại trong các tháp (A5, @exr:aclo-tower-additive). Theo chuẩn hóa Noether trên trường $K$ (A7, @prop:nlst-finite-field-normalization) có $t_1, \dots, t_e \in B_K$, độc lập đại số trên $K$, sao cho $B_K$ hữu hạn trên $K[t_1, \dots, t_e]$. Ta nhân các $t_i$ với một mẫu chung trong $A$, và khi đó $t_i \in B$.

Cho $b_1, \dots, b_l$ sinh ra $k$-đại số $B$. Mỗi $b_j$ thỏa mãn một phương trình monic với các hệ số trong $K[t_1, \dots, t_e]$. Chỉ có hữu hạn phần tử của $K$ xuất hiện, nên chúng có một mẫu chung $f \in A$, $f \ne 0$. Bây giờ cho phép mẫu $f$ trong $A$ và trong $B$. Vành $B_f$ là một đại số hữu hạn trên vành đa thức $A_f[t_1, \dots, t_e]$, là một vành con của nó. Trong hình học đây là một cấu xạ hữu hạn
$$ \psi = (\varphi, t_1, \dots, t_e) : \ D(\varphi^*f) \longrightarrow D(f) \times \mathbb{A}^e , $$ {#eq:vdim-generic-fibre}
và nó trội và đóng, nên là toàn ánh. Do đó $D(f) \subseteq \varphi(X)$. Với $q \in D(f)$, ánh xạ $\psi$ hạn chế thành một cấu xạ hữu hạn toàn ánh $\varphi^{-1}(q) \to \{ q \} \times \mathbb{A}^e$. Vậy $\dim \varphi^{-1}(q) = e$ theo @prop:vdim-finite. Theo phần 1 không thành phần nào nhỏ hơn.

*Phần 2 trong trường hợp tổng quát.* Cho $Y' \subseteq Y$ là một tập mở afin khác rỗng, và phủ $\varphi^{-1}(Y')$ bằng các tập mở afin khác rỗng $X_1, \dots, X_l$. Mỗi $X_i$ trù mật trong $X$, nên $X_i \to Y'$ là trội, và có một tập $V_i \subseteq Y'$ như trên. Cho $V = V_1 \cap \dots \cap V_l$. Với $q \in V$ các tập $X_i \cap \varphi^{-1}(q)$ là một phủ mở của thớ, và mỗi tập trong số chúng có số chiều thuần $e$.
:::

Hãy theo dõi phần 2 với ánh xạ $(x, y) \mapsto (x, xy)$. Ở đây $A = k[u, v]$ và $B = k[x, y]$ với $u = x$ và $v = xy$, nên $e = 0$. Ta có $B_K = K$, vì $x = u$ và $y = v/u$. Mẫu chung là $f = u$, và trên $D(u)$ mỗi thớ là một điểm.

## Hình dạng của một ảnh

::: definition def:vdim-constructible (Tập xây dựng được)
Một tập con $C$ của một đa tạp tựa xạ ảnh $X$ là một **tập xây dựng được** nếu nó là một hợp hữu hạn của các tập $U \cap Z$ với $U$ mở và $Z$ đóng trong $X$.
:::

::: lean def:vdim-constructible
:::

Ảnh trong @ex:vdim-crush là xây dựng được: nó là hợp của tập mở $a \ne 0$ và tập đóng $\{ (0, 0) \}$. Kết quả tiếp theo nói rằng không ảnh nào có thể xấu hơn.

::: proposition prop:vdim-image (Các ảnh là xây dựng được) {lean="none: Mathlib has Chevalley's theorem for finitely presented morphisms of schemes, not for morphisms of quasi-projective varieties as sets of points"}
Cho $\varphi : X \to Y$ là một cấu xạ của các đa tạp tựa xạ ảnh. Nếu $C \subseteq X$ là xây dựng được thì $\varphi(C)$ là xây dựng được trong $Y$. Nếu $X$ và $Y$ bất khả quy và $\varphi$ là trội thì $\varphi(X)$ chứa một tập con mở khác rỗng của $Y$.
:::

::: proof
Khẳng định thứ hai là một phần của @thm:vdim-fibres. Với khẳng định thứ nhất, $C$ là một hợp hữu hạn của các đa tạp tựa xạ ảnh $U \cap Z$, và chúng có hữu hạn thành phần. Vậy chỉ cần chứng tỏ rằng $\varphi(X)$ là xây dựng được với $X$ bất khả quy. Ta dùng quy nạp theo số chiều của $Y' = \overline{\varphi(X)}$, cũng bất khả quy. Có một tập con mở khác rỗng $V$ của $Y'$ với $V \subseteq \varphi(X)$, và
$$ \varphi(X) = V \cup \varphi(\varphi^{-1}(Y' \setminus V)) . $$
Mỗi thành phần của tập đóng $\varphi^{-1}(Y' \setminus V)$ có ảnh trong $Y' \setminus V$, là tập có số chiều nhỏ hơn $\dim Y'$. Vậy hữu hạn ảnh này là xây dựng được theo quy nạp, và $V$ là xây dựng được trong $Y$.
:::

## Các thớ chỉ có thể nhảy lên

::: corollary cor:vdim-semicontinuous (Bước nhảy của số chiều của thớ) {lean="none: Mathlib has no theorem on the dimension of fibres of morphisms of varieties, so the semicontinuity of the fibre dimension has no statement there"}
Cho $\varphi : X \to Y$ là một cấu xạ của các đa tạp tựa xạ ảnh. Với $p \in X$ cho $e(p)$ là số chiều lớn nhất của một thành phần của thớ $\varphi^{-1}(\varphi(p))$ chứa $p$. Cho $m \ge 0$.

1. Tập $\{ p \in X : e(p) \ge m \}$ là đóng trong $X$.
2. Nếu $\varphi$ chuyển các tập đóng thành các tập đóng, chẳng hạn nếu $X$ là xạ ảnh (@cor:mrat-image), thì tập $\{ q \in Y : \dim \varphi^{-1}(q) \ge m \}$ là đóng trong $Y$.
:::

Chứng minh là @exr:vdim-semicontinuous. Với ánh xạ $(x, y) \mapsto (x, xy)$ ta có $e(p) = 1$ trên đường thẳng $x = 0$ và $e(p) = 0$ bên ngoài, nên có thể thấy phần 1 trong @fig:vdim-fibres. Phần 2 không đúng cho ánh xạ này với $m = 0$, vì ảnh của nó không đóng.

::: check chk:vdim-fibres
1. Cho $\varphi : \mathbb{A}^3 \to \mathbb{A}^2$, $\varphi(x, y, z) = (xy, z)$. Tìm số chiều của mọi thớ và các thành phần của chúng.
2. Một cấu xạ trội đi từ một mặt bất khả quy đến một đường cong bất khả quy. Nó có thể có một thớ là một tập hữu hạn không? Nó có thể có một thớ rỗng không?
3. Ảnh của $\mathbb{A}^2 \to \mathbb{A}^2$, $(x, y) \mapsto (x, xy)$, có là một đa tạp tựa xạ ảnh, tức là một tập con mở của một tập đóng, không?
:::
