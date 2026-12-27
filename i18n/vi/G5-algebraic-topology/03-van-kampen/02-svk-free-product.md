---
title: "Tích tự do"
source: content/G5-algebraic-topology/03-van-kampen/02-svk-free-product.md
source_hash: "ee4af083"
translator: agent
reviewed_by: ""
---

Nhóm tự do $F(S)$ được dựng từ một bản sao của $\mathbb{Z}$ cho mỗi chữ cái của $S$, không có quan hệ nào giữa các bản sao. Tích tự do làm điều tương tự với các nhóm bất kỳ thay cho các bản sao của $\mathbb{Z}$. Mục này dựng nó bằng các từ rút gọn, như A3 đã dựng $F(S)$, chứng minh tính chất phổ dụng của nó, rồi thêm các quan hệ để được tích hỗn hợp.

## Từ rút gọn

Cho $(G_\alpha)_{\alpha \in A}$ là một họ các nhóm. Một *từ* là một dãy hữu hạn $(g_1, \dots, g_m)$, $m \ge 0$, trong đó mỗi chữ cái $g_i$ nằm trong một trong các nhóm, chẳng hạn $g_i \in G_{\alpha_i}$. Từ rỗng, với $m = 0$, được viết là $()$. Một *phép rút gọn sơ cấp* của một từ làm một trong hai việc. Nó xóa một chữ cái là phần tử đơn vị của nhóm chứa nó, hoặc nó thay hai chữ cái kề nhau $g_i, g_{i+1}$ của cùng một nhóm bằng một chữ cái $g_i g_{i+1}$. Một từ gọi là *rút gọn* khi không có phép rút gọn sơ cấp nào áp dụng được cho nó. Vậy $(g_1, \dots, g_m)$ là rút gọn khi và chỉ khi không có $g_i$ nào là phần tử đơn vị và các chữ cái kề nhau nằm trong các nhóm khác nhau.

::: definition def:svk-free-product (Tích tự do)
Cho $(G_\alpha)_{\alpha \in A}$ là một họ các nhóm, với các $G_\alpha$ được lấy rời nhau. **Tích tự do** $\mathop{\ast}_{\alpha} G_\alpha$ là tập các từ rút gọn, với phép nhân $u \cdot v = \operatorname{red}(u v)$, dạng rút gọn của từ nối $u v$. Với hai nhóm, ta viết $G \ast H$.
:::

::: lean def:svk-free-product
:::

Định nghĩa cần hai sự kiện: mỗi từ chỉ có một dạng rút gọn, để $\operatorname{red}$ có nghĩa, và phép nhân tuân theo các luật nhóm. Chứng minh giống chứng minh mà A3 đưa ra cho $F(S)$ (@thm:pres-reduced-unique), với các chữ cái $g \in G_\alpha$ thay cho các chữ cái $s^{\pm 1}$.

::: proposition prop:svk-reduced-words (Tích tự do là một nhóm)
Mỗi từ có đúng một dạng rút gọn. Tích tự do $\mathop{\ast}_{\alpha} G_\alpha$ là một nhóm, với phần tử đơn vị $()$ và với $(g_1, \dots, g_m)^{-1} = (g_m^{-1}, \dots, g_1^{-1})$. Với mỗi $\alpha$, ánh xạ $\iota_\alpha \colon G_\alpha \to \mathop{\ast}_{\beta} G_\beta$ với $\iota_\alpha(g) = (g)$ khi $g \neq 1$ và $\iota_\alpha(1) = ()$ là một đồng cấu đơn ánh.
:::

::: proof
Cho $W$ là tập các từ rút gọn. Cố định $\alpha$. Mỗi $w \in W$ có thể viết thành $(x, w')$, trong đó $x$ là chữ cái đầu tiên của $w$ nếu chữ cái ấy nằm trong $G_\alpha$, và $x = 1 \in G_\alpha$ trong trường hợp ngược lại, còn $w'$ là phần còn lại của $w$. Khi đó $w'$ không bắt đầu bằng một chữ cái của $G_\alpha$. Với $g \in G_\alpha$, định nghĩa $L_g \colon W \to W$ bởi $L_g(x, w') = (g x, w')$, trong đó chữ cái $g x$ bị bỏ đi nếu $g x = 1$. Kết quả là rút gọn, vì $w'$ rút gọn và không bắt đầu trong $G_\alpha$. Với $g, h \in G_\alpha$,
$$ L_g L_h (x, w') = L_g (h x, w') = (g h x, w') = L_{g h}(x, w') , $$
và $L_1 = \mathrm{id}$. Vậy mỗi $L_g$ là một song ánh, với nghịch đảo $L_{g^{-1}}$.

Với một từ $w = (g_1, \dots, g_m)$, đặt $L_w = L_{g_1} \circ \dots \circ L_{g_m}$. Một phép rút gọn sơ cấp của $w$ không làm thay đổi $L_w$, vì $L_1 = \mathrm{id}$ và $L_g L_h = L_{g h}$. Vậy $L_w = L_r$ với mỗi dạng rút gọn $r$ của $w$. Với một từ rút gọn $r = (g_1, \dots, g_m)$, ta có $L_r(()) = r$. Thật vậy, $L_{g_m}(()) = (g_m)$, và nếu $L_{g_{k+1}} \circ \dots \circ L_{g_m}(()) = (g_{k+1}, \dots, g_m)$ thì từ này bắt đầu trong một nhóm khác nhóm của $g_k$, nên $L_{g_k}$ đặt $g_k$ lên đầu. Do đó mỗi dạng rút gọn $r$ của $w$ bằng $L_w(())$, và chỉ có một dạng như vậy.

Với $u, v, w$ rút gọn, các từ $(u \cdot v) \cdot w$ và $u \cdot (v \cdot w)$ đều là dạng rút gọn của từ $u v w$, nên chúng bằng nhau. Từ rỗng là một phần tử đơn vị. Từ $(g_1, \dots, g_m, g_m^{-1}, \dots, g_1^{-1})$ rút gọn về $()$ từ giữa ra ngoài. Cuối cùng, $\iota_\alpha(g) \cdot \iota_\alpha(h) = \operatorname{red}((g, h)) = \iota_\alpha(g h)$, và $\iota_\alpha(g) = ()$ chỉ khi $g = 1$.
:::

::: lean prop:svk-reduced-words
:::

Ta đồng nhất $G_\alpha$ với ảnh của nó qua $\iota_\alpha$. Khi đó từ rút gọn $(g_1, \dots, g_m)$ là tích $g_1 g_2 \cdots g_m$. Vậy tích tự do được sinh bởi hợp của các $G_\alpha$. Mỗi phần tử khác $1$ được viết theo đúng một cách thành một tích $g_1 \cdots g_m$ với mỗi $g_i \neq 1$ và các thừa số kề nhau thuộc các nhóm khác nhau. Đây là *dạng chuẩn tắc* của phần tử ấy.

Với một tích tự do của các nhóm cyclic, dạng chuẩn tắc được tìm bằng một lần duyệt qua từ, như A3 làm với nhóm tự do (@alg:pres-reduce). Cho $s_j$ sinh một nhóm cyclic cấp $n_j$, với $n_j = 0$ khi nhóm vô hạn. Một *âm tiết* là một lũy thừa $s_j^e$ với $s_j^e \neq 1$, và ta lấy $0 < e < n_j$ khi $n_j > 0$.

::: algorithm alg:svk-reduce (Dạng chuẩn tắc trong một tích tự do của các nhóm cyclic)
1. đầu vào: một từ trên các chữ cái $s_j$ và $s_j^{-1}$, và các cấp $n_j$
2. bắt đầu với một ngăn xếp âm tiết rỗng
3. với mỗi chữ cái $s_j^{\pm 1}$: nếu âm tiết trên đỉnh là một lũy thừa $s_j^e$, thay $e$ bởi $e \pm 1$, rút gọn mod $n_j$ khi $n_j > 0$, và bỏ âm tiết ấy nếu số mũ mới bằng $0$ (mod $n_j$)
4. ngược lại, đẩy âm tiết $s_j^{\pm 1}$ vào, viết với $0 < e < n_j$ khi $n_j > 0$, và bỏ qua chữ cái nếu $n_j = 1$
5. trả về ngăn xếp, đọc từ đáy lên đỉnh
:::

Mỗi bước giữ nguyên phần tử được gọi tên bởi ngăn xếp nối với các chữ cái chưa đọc, và giữ ngăn xếp là một từ rút gọn. Cuối cùng, ngăn xếp là một từ rút gọn cho phần tử của đầu vào, nên theo @prop:svk-reduced-words nó là dạng chuẩn tắc. Khi mọi $n_j$ bằng $0$, nó là từ rút gọn của nhóm tự do. Hàm `NormalForm` trong `examples/G5/freegroup/freegroup.go` đi theo thuật toán này, và `Reduce` là trường hợp của nhóm tự do. Các phép thử kiểm tra phần 1 của @chk:svk-free-product và quan hệ $(s t s)^2 = 1$ trong $\mathbb{Z}/2 \ast \mathbb{Z}/2$.

::: theorem thm:svk-free-product-universal (Tính chất phổ dụng)
Cho $H$ là một nhóm, và cho $\varphi_\alpha \colon G_\alpha \to H$ là một đồng cấu với mỗi $\alpha$. Có đúng một đồng cấu $\varphi \colon \mathop{\ast}_{\alpha} G_\alpha \to H$ với $\varphi \circ \iota_\alpha = \varphi_\alpha$ với mỗi $\alpha$.
:::

::: lean thm:svk-free-product-universal
:::

Đồng cấu ấy buộc phải là $\varphi(g_1 \cdots g_m) = \varphi_{\alpha_1}(g_1) \cdots \varphi_{\alpha_m}(g_m)$, vì các $G_\alpha$ sinh ra nhóm. Chứng minh rằng công thức này cho một đồng cấu là @exr:svk-universal-proof. Vậy tích tự do là đối tích của các $G_\alpha$ trong phạm trù các nhóm, như F6 đã tìm ra bằng một phép trình bày.

Một phép trình bày của một tích tự do đến từ các phép trình bày của các thừa số. Cho $G_\alpha = \langle S_\alpha \mid R_\alpha \rangle$ với các tập $S_\alpha$ rời nhau. Khi đó
$$ \mathop{\ast}_{\alpha} G_\alpha \cong \Bigl\langle \bigsqcup_\alpha S_\alpha \Bigm| \bigsqcup_\alpha R_\alpha \Bigr\rangle . $$
Hai nhóm có cùng tính chất phổ dụng. Theo định lý von Dyck (@thm:pres-dyck), một đồng cấu từ vế phải vào $H$ là một họ các ánh xạ $S_\alpha \to H$ mà các mở rộng của chúng triệt tiêu $R_\alpha$, tức là một họ các đồng cấu $G_\alpha \to H$. Các đồng cấu giữa hai nhóm mà hai tính chất cho ta giữ cố định các phần tử sinh, nên các hợp thành của chúng là các ánh xạ đồng nhất.

## Ví dụ

::: example ex:svk-free-group (Nhóm tự do như tích tự do)
Phép trình bày ở trên cho $\mathbb{Z} \ast \mathbb{Z} = \langle a \mid \varnothing \rangle \ast \langle b \mid \varnothing \rangle \cong \langle a, b \mid \varnothing \rangle = F_2$. Tương tự, tích tự do của các bản sao của $\mathbb{Z}$ đánh chỉ số bởi một tập $J$ là nhóm tự do $F(J)$. Trong dạng chuẩn tắc của $F_2$, mỗi thừa số $g_i$ là một lũy thừa $a^k$ hoặc $b^k$ với $k \neq 0$, và các thừa số luân phiên nhau. Vậy $a^2 b^{-1} a^5$ là một dạng chuẩn tắc với ba thừa số.
:::

::: example ex:svk-infinite-dihedral (Hai nhóm cấp 2)
Cho $G = \mathbb{Z}/2 \ast \mathbb{Z}/2 = \langle s, t \mid s^2, t^2 \rangle$. Các từ rút gọn luân phiên $s$ và $t$: $1, s, t, s t, t s, s t s, t s t, \dots$, nên $G$ vô hạn dù nó được sinh bởi hai phần tử cấp $2$. Đặt $c = t s$. Khi đó $c^{-1} = s t$ và $s = c^{-1} t$, nên mỗi phần tử là $c^k$ hoặc $c^k t$ với một $k \in \mathbb{Z}$ nào đó.

Cho $\sigma$ và $\tau$ là các phép đối xứng $\sigma(x) = -x$ và $\tau(x) = 1 - x$ của đường thẳng $\mathbb{R}$. Cả hai đều có cấp $2$, nên tính chất phổ dụng cho một đồng cấu $\varphi$ từ $G$ vào nhóm các phép đẳng cự của $\mathbb{R}$ với $\varphi(s) = \sigma$ và $\varphi(t) = \tau$. Khi đó $\varphi(c) = \tau \sigma$ là phép tịnh tiến $x \mapsto x + 1$. Vậy $\varphi(c^k)$ là $x \mapsto x + k$ và $\varphi(c^k t)$ là $x \mapsto k + 1 - x$. Các ánh xạ này đôi một khác nhau, nên $\varphi$ là đơn ánh. Ảnh của nó là nhóm các ánh xạ $x \mapsto \pm x + k$ với $k \in \mathbb{Z}$, các phép đối xứng của các điểm nguyên trên đường thẳng. Đây là *nhóm nhị diện vô hạn* $D_\infty$. @exr:svk-dihedral-index-two tìm một nhóm con chỉ số $2$ trong nó.
:::

::: example ex:svk-modular (Nhóm modula, chỉ phát biểu)
Cho $\mathrm{PSL}(2, \mathbb{Z})$ là nhóm các ma trận nguyên $2 \times 2$ có định thức $1$, với mỗi ma trận $M$ được đồng nhất với $-M$. Các lớp của
$$ S = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad U = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix} $$
có các cấp $2$ và $3$, vì $S^2 = -I$ và $U^3 = -I$. Ta phát biểu không chứng minh rằng đồng cấu $\mathbb{Z}/2 \ast \mathbb{Z}/3 \to \mathrm{PSL}(2, \mathbb{Z})$ gửi các phần tử sinh đến các lớp của $S$ và $U$ là một đẳng cấu [@serre1980, Chapter I, Section 4].
:::

## Tích hỗn hợp

Tích tự do không đặt quan hệ nào giữa các thừa số. Khi hai nhóm $G_1$ và $G_2$ cùng nhận một nhóm $H$, ta có thể đòi hỏi hai ảnh của mỗi phần tử của $H$ trở nên bằng nhau.

::: definition def:svk-amalgam (Tích hỗn hợp)
Cho $i_1 \colon H \to G_1$ và $i_2 \colon H \to G_2$ là các đồng cấu. Cho $N$ là bao đóng chuẩn tắc trong $G_1 \ast G_2$ của các phần tử $i_1(h)\, i_2(h)^{-1}$ với $h \in H$. **Tích tự do hỗn hợp** của $G_1$ và $G_2$ trên $H$ là
$$ G_1 \ast_H G_2 = (G_1 \ast G_2) / N . $$
:::

::: lean def:svk-amalgam
:::

Ký hiệu che đi các ánh xạ $i_1$ và $i_2$, nhưng nhóm này phụ thuộc vào chúng. Với $H = 1$, nhóm $N$ tầm thường và $G_1 \ast_H G_2 = G_1 \ast G_2$. Nhóm này có tính chất phổ dụng riêng. Cho $\varphi_1 \colon G_1 \to G$ và $\varphi_2 \colon G_2 \to G$ là các đồng cấu với $\varphi_1 i_1 = \varphi_2 i_2$. Theo @thm:svk-free-product-universal, chúng cho một đồng cấu $G_1 \ast G_2 \to G$, và đồng cấu này triệt tiêu mỗi $i_1(h) i_2(h)^{-1}$, nên triệt tiêu $N$. Theo @prop:hom-universal, nó chuyển qua thương, theo đúng một cách. Vậy $G_1 \ast_H G_2$ là đối tích thớ của $i_1$ và $i_2$ trong phạm trù các nhóm, theo nghĩa của F6.

::: proposition prop:svk-amalgam-presentation (Một phép trình bày của tích hỗn hợp) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $G_1 = \langle S_1 \mid R_1 \rangle$ và $G_2 = \langle S_2 \mid R_2 \rangle$ với $S_1 \cap S_2 = \varnothing$, và cho $H$ được sinh bởi một tập $T$. Với mỗi $t \in T$, cho $u_t$ là một từ trên $S_1$ biểu diễn $i_1(t)$, và $v_t$ là một từ trên $S_2$ biểu diễn $i_2(t)$. Khi đó
$$ G_1 \ast_H G_2 \cong \langle S_1 \sqcup S_2 \mid R_1 \sqcup R_2 \sqcup \{ u_t v_t^{-1} : t \in T \} \rangle . $$
:::

::: proof
Viết $d(h) = i_1(h)\, i_2(h)^{-1}$. Với $h, k \in H$,
$$ d(h k) = i_1(h)\, d(k)\, i_1(h)^{-1} \cdot d(h), \qquad d(h^{-1}) = i_1(h)^{-1}\, d(h)^{-1}\, i_1(h) . $$
Vậy mỗi nhóm con chuẩn tắc chứa $d(t)$ với $t \in T$ đều chứa $d(h)$ với mỗi $h \in H$, và $N$ là bao đóng chuẩn tắc của các phần tử $d(t)$, $t \in T$. Trong phép trình bày của $G_1 \ast G_2$ ở trên, $d(t)$ là lớp của từ $u_t v_t^{-1}$. Thương của $\langle S \mid R \rangle$ theo bao đóng chuẩn tắc của các lớp của một tập từ $Q$ là $\langle S \mid R \cup Q \rangle$, theo định lý đẳng cấu thứ ba áp dụng cho $F(S)$.
:::

::: example ex:svk-amalgam-23 (Nhóm $\langle x, y \mid x^2 = y^3 \rangle$)
Cho $H = G_1 = G_2 = \mathbb{Z}$, với $i_1(n) = 2n$ và $i_2(n) = 3n$. Viết $G_1 = \langle x \mid \varnothing \rangle$ và $G_2 = \langle y \mid \varnothing \rangle$. Khi đó @prop:svk-amalgam-presentation cho
$$ \mathbb{Z} \ast_{\mathbb{Z}} \mathbb{Z} \cong \langle x, y \mid x^2 y^{-3} \rangle . $$
Trong nhóm này, $x^2 = y^3$ giao hoán với $x$ và với $y$, nên nó nằm trong tâm. Hãy thêm từ quan hệ $x^2$. Thương là $\langle x, y \mid x^2 y^{-3}, x^2 \rangle = \langle x, y \mid x^2, y^3 \rangle = \mathbb{Z}/2 \ast \mathbb{Z}/3$. Vậy nhóm này có toàn cấu lên $\mathbb{Z}/2 \ast \mathbb{Z}/3$, rồi lên nhóm đối xứng $S_3$ bởi $x \mapsto (1\,2)$ và $y \mapsto (1\,2\,3)$. Đặc biệt, nó không abel. Mục 3.6 gặp lại nhóm này với tư cách nhóm của nút ba lá.
:::

Tương tự, $\mathrm{SL}(2, \mathbb{Z}) \cong \mathbb{Z}/4 \ast_{\mathbb{Z}/2} \mathbb{Z}/6$, trong đó $\mathbb{Z}/2$ đi vào các nhóm con $\{ \pm I \}$ của các nhóm cyclic sinh bởi $S$ và bởi $U$, có các cấp $4$ và $6$ trong $\mathrm{SL}(2, \mathbb{Z})$. Ta phát biểu điều này mà không chứng minh [@serre1980, Chapter I, Section 4].

::: check chk:svk-free-product
1. Hãy viết dạng chuẩn tắc, trong $\mathbb{Z}/2 \ast \mathbb{Z}/3 = \langle x \rangle \ast \langle y \rangle$, của tích $(x y)(y x)(x y^2)$.
2. Trong $D_\infty$ của @ex:svk-infinite-dihedral, hãy tìm phép đẳng cự $\varphi(s t s)$, và kiểm tra rằng $(s t s)^2 = 1$.
3. Cho $i_1 \colon H \to G_1$ là một đẳng cấu. Hãy chứng minh rằng $G_1 \ast_H G_2 \cong G_2$.
:::
