---
title: "Phép dựng của Thom"
source: content/G9-differential-topology/08-cobordism/05-cobd-thom.md
source_hash: "355fd8b0"
translator: agent
reviewed_by: ""
---

Một đa tạp con có khung pháp cho một ánh xạ vào một mặt cầu. Khi không có khung pháp thì vẫn còn một phân thớ pháp, và ta cần một không gian đích tiếp nhận được mọi không gian pháp, bất kể hướng của nó. Thom đã tìm ra không gian đích này. Nó biến việc phân loại mọi đa tạp đóng, sai khác một cobordism, thành một bài toán của lý thuyết đồng luân.

## Các không gian Thom

::: definition def:cobd-thom-space (Không gian Thom) {lean="none: Mathlib có compact hóa một điểm và các phân thớ vectơ, nhưng không có không gian Thom"}
Cho $E \to B$ là một phân thớ vectơ trên một không gian compact, với một độ dài $|v|$ trên các thớ. Gọi $D(E)$ và $S(E)$ là các phần có $|v| \leq 1$ và $|v| = 1$. **Không gian Thom** của $E$ là $\mathrm{Th}(E) = D(E)/S(E)$. Điểm nhận được từ $S(E)$ được viết là $\infty$. Khi hạng bằng $0$, tập $S(E)$ rỗng, và $\mathrm{Th}(E)$ là $B$ cùng với một điểm cô lập thêm vào là $\infty$.
:::

Ánh xạ $v \mapsto v/(1 - |v|^2)$ là một phép đồng phôi từ phân thớ đĩa mở lên $E$. Vậy $\mathrm{Th}(E)$ cũng là [[one-point-compactification|compact hóa một điểm]] $E \cup \{\infty\}$, và ta dùng nó dưới dạng này. Lát cắt không $B \subset E$ nằm trong $\mathrm{Th}(E)$. Ở ngoài $\infty$, không gian Thom của một phân thớ trơn là một đa tạp.

Nếu $B$ là một điểm thì $\mathrm{Th}(\mathbb{R}^k) = S^k$. Tổng quát hơn, $\mathrm{Th}(B \times \mathbb{R}^k)$ là $B \times S^k$ với $B \times \{\infty\}$ được co lại thành một điểm. Nếu $E$ là [[tautological-bundle|phân thớ tự nhiên]] $\gamma^1_n$ trên $\mathbb{R}P^n$ thì $D(E)$ là một ống của $\mathbb{R}P^n$ trong $\mathbb{R}P^{n+1}$. Phần bù của ống này là một quả cầu, nên $\mathrm{Th}(\gamma^1_n) = \mathbb{R}P^{n+1}$.

Cho $\mathrm{Gr} = \mathrm{Gr}(k, \mathbb{R}^N)$ là [[grassmannian|đa tạp Grassmann]] và $\gamma$ là phân thớ tự nhiên của nó. Một điểm của $\gamma$ là một cặp $(P, v)$ gồm một $k$-phẳng $P \subseteq \mathbb{R}^N$ và một vectơ $v \in P$. Ta viết
$$ T_{k,N} = \mathrm{Th}(\gamma) = \gamma \cup \{\infty\} . $$ {#eq:cobd-universal}

*Từ một đa tạp đến một ánh xạ.* Cho $M \subset \mathbb{R}^{n+k} \subset S^{n+k}$ là một $n$-đa tạp đóng và giả sử $N \geq n + k$. Tại mỗi $x \in M$, không gian pháp $\nu_x$ là một $k$-phẳng trong $\mathbb{R}^{n+k} \subseteq \mathbb{R}^N$. Cho $e$ là một ống của $M$, được co giãn sao cho nó là một vi phôi từ tập các vectơ có $|v| < 1$ lên một lân cận, và từ tập các vectơ có $|v| \leq 1$ lên một tập compact. Đặt
$$ c_M \colon S^{n+k} \to T_{k,N} , \qquad c_M(e(x, v)) = \Bigl( \nu_x , \ \frac{v}{1 - |v|^2} \Bigr) , \qquad c_M = \infty \ \text{ ở ngoài ống} . $$ {#eq:cobd-thom-map}
Ánh xạ này là **phép dựng Pontryagin-Thom** của $M$. Nó liên tục, và $M$ là nghịch ảnh của lát cắt không. Điểm đáy $\nu_x$ của giá trị cho biết $M$ có hướng như thế nào tại $x$, xem @fig:cobd-collapse. Nếu phân thớ pháp có một khung thì ta có thể dùng khung đó để biến $\nu_x$ thành $\mathbb{R}^k$. Ta lại được @eq:cobd-collapse-map, với không gian đích $S^k = \mathrm{Th}(\mathbb{R}^k)$.

::: figure fig:cobd-collapse {fig=g9-cobd-collapse width=0.95}
Phép dựng này với một đường tròn $M$ trong mặt cầu $S^2$. Ống của $M$ đi vào không gian Thom, mỗi đoạn thẳng pháp đi vào một đường thẳng $\nu_x$. Mọi điểm ở ngoài ống đi vào $\infty$. Ở bên phải, ta chỉ thấy các đường thẳng nằm trên ảnh của $M$, và điểm duy nhất $\infty$ được vẽ hai lần. Ta lấy lại được đa tạp như nghịch ảnh của lát cắt không $\mathrm{Gr}$.
:::

## Định lý

Ta gọi một ánh xạ $F \colon X \to T_{k,N}$ từ một đa tạp compact là *tốt* nếu nó trơn ở gần $F^{-1}(\mathrm{Gr})$, và ở đó $F$ và $\partial F$ hoành với lát cắt không $\mathrm{Gr}$. Khi đó $F^{-1}(\mathrm{Gr})$ là một đa tạp con compact $W$ có đối chiều $k$ với $\partial W = W \cap \partial X$. Điểm $\infty$ có một lân cận không phải là đa tạp. Bổ đề sau nói rằng điều này không gây trở ngại.

::: lemma lem:cobd-good (Các ánh xạ tốt) {lean="none: Mathlib không có không gian Thom và không có tính hoành"}
Cho $X$ là một đa tạp compact, $C \subseteq X$ là một tập đóng, và $F \colon X \to T_{k,N}$ là một ánh xạ liên tục và tốt trên một lân cận của $C$. Khi đó $F$ đồng luân với một ánh xạ tốt bằng một phép đồng luân là hằng ở gần $C$.
:::

::: proof
Cho $C'$ là một lân cận đóng của $C$ mà trên đó $F$ tốt. Vì $C'$ compact, có một số $r > 0$ sao cho $F$ trơn và hoành với $\mathrm{Gr}$ tại các điểm của $C'$ có $|F| < r$. Tập $X' = \{ |F| < r \}$ mở trong $X$, và $F$ biến tập này vào đa tạp $\gamma$. Theo @thm:trnv-whitney-approximation và @thm:trnv-extension, có một phép đồng luân $H_t \colon X' \to \gamma$, $0 \leq t \leq 1$, bắt đầu tại $F$, là hằng ở gần $C \cap X'$, ở gần $F$ đến mức tùy ý, và kết thúc tại một ánh xạ trơn hoành với $\mathrm{Gr}$. Hãy chọn nó đủ gần để $|H_t(x)| \geq r/8$ khi $r/4 \leq |F(x)| \leq r/2$. Cho $\mu \colon X \to [0, 1]$ là một hàm liên tục, với $\mu = 1$ khi $|F| \leq r/4$ và $\mu = 0$ khi $|F| \geq r/2$. Phép đồng luân $(x, s) \mapsto H_{s\mu(x)}(x)$ trên $X'$, được nối tiếp bằng $F(x)$ trên phần còn lại, là liên tục. Với $s = 1$, kết quả là $H_1$ khi $|F| \leq r/4$. Ở những nơi khác, nó có độ dài ít nhất là $r/8$, nên nó không nằm trên $\mathrm{Gr}$. Vậy nó tốt.
:::

::: theorem thm:cobd-thom (Định lý Thom) {lean="none: Mathlib không có nhóm cobordism và không có không gian Thom"}
Giả sử $n \geq 0$, $k \geq n + 2$ và $N \geq n + k + 1$. Với một ánh xạ liên tục $S^{n+k} \to T_{k,N}$, hãy chọn một ánh xạ tốt $f$ trong lớp đồng luân của nó. Lớp $[f^{-1}(\mathrm{Gr})] \in \mathfrak{N}_n$ không phụ thuộc vào cách chọn, và điều này cho một song ánh giữa tập các lớp đồng luân của các ánh xạ $S^{n+k} \to T_{k,N}$ và $\mathfrak{N}_n$.
:::

Chứng minh có ba bước như chứng minh của @thm:cobd-pontryagin. Các điều kiện đối với $k$ và $N$ là các phép đếm số chiều: $k \geq n + 2$ cho đủ chỗ để nhúng $W$, và $N \geq n + k + 1$ cho đủ chỗ cho các không gian pháp của $W$.

::: proof (Bước 1 và 2. Được xác định tốt và toàn ánh)
Cho $f_0$ và $f_1$ là hai ánh xạ tốt đồng luân với nhau. Lấy một phép đồng luân là hằng theo $t$ ở gần $t = 0$ và ở gần $t = 1$. Ở đó nó tốt. Theo @lem:cobd-good, ta có thể biến nó thành một ánh xạ tốt $F$ trên $[0, 1] \times S^{n+k}$ mà không thay đổi nó ở gần hai đầu. Khi đó $F^{-1}(\mathrm{Gr})$ là một đa tạp compact có biên $f_0^{-1}(\mathrm{Gr}) \sqcup f_1^{-1}(\mathrm{Gr})$, nên hai lớp bằng nhau.

Cho $M$ là một $n$-đa tạp đóng. Vì $n + k \geq 2n + 2$, theo @thm:msrd-whitney ta có thể nhúng $M$ vào $\mathbb{R}^{n+k}$. Ánh xạ $c_M$ tốt, và nó cho lớp $[M]$.
:::

::: lemma lem:cobd-same-normal (Thớ và ánh xạ pháp của nó xác định ánh xạ) {lean="none: Mathlib không có không gian Thom"}
Cho $f, g \colon X \to T_{k,N}$ là các ánh xạ tốt trên một đa tạp đóng với $f^{-1}(\mathrm{Gr}) = g^{-1}(\mathrm{Gr}) = M$. Giả sử $f = g$ trên $M$, và với mỗi $x \in M$, $df$ và $dg$ cảm sinh cùng một đẳng cấu từ không gian pháp $T_xX/T_xM$ lên mặt phẳng $P_x = f(x)$. Khi đó $f$ và $g$ đồng luân với nhau.
:::

::: proof
Với $s > 0$, cho $\theta_s \colon T_{k,N} \to T_{k,N}$ là phép nhân mọi vectơ với $s$, với $\theta_s(\infty) = \infty$. Gọi đẳng cấu chung là $\ell_x \colon \nu_x \to P_x$, và cho $e$ là một ống của $M$. Như trong @eq:cobd-blow-up, với $v \in \nu_x$ có $|v| \leq \varepsilon$, các điểm
$$ f_t(e(v)) = \theta_{1/t} \, f(e(tv)) \quad (0 < t \leq 1) , \qquad f_0(e(v)) = (P_x, \ell_x(v)) $$
phụ thuộc liên tục vào $t$ và $v$, và chúng nằm trên $\mathrm{Gr}$ chỉ khi $v = 0$. Như trong chứng minh của @lem:cobd-same-frame, ta dùng một phép đồng luân ở trong ống để đổi $f$ thành một ánh xạ $f'$ bằng $(P_x, \ell_x(v))$ khi $|v| \leq \varepsilon/2$, với $f'^{-1}(\mathrm{Gr}) = M$. Ta làm như vậy với $g$. Bây giờ $f' = g'$ khi $|v| \leq \varepsilon/2$.

Ở ngoài $\mathrm{Gr}$, mọi vectơ có thể được kéo dài ra đến $\infty$. Với $z \in T_{k,N} \setminus \mathrm{Gr}$, đặt $\kappa_r(z) = \theta_{1/(1-r)}(z)$ khi $0 \leq r < 1$ và $\kappa_1(z) = \infty$. Ánh xạ này liên tục theo $(r, z)$. Cho $\mu \colon X \to [0, 1]$ là một hàm liên tục, bằng $0$ ở gần $M$, và bằng $1$ ở ngoài ống $|v| < \varepsilon/2$. Các ánh xạ $x \mapsto \kappa_{r\mu(x)}(f'(x))$, $0 \leq r \leq 1$, với giá trị $f'(x)$ ở gần $M$, là một phép đồng luân bắt đầu tại $f'$. Với $r = 1$, kết quả là $\infty$ khi $\mu = 1$, và trên phần còn lại, nó chỉ phụ thuộc vào $f' = g'$. Vậy $f'$ và $g'$ đồng luân với cùng một ánh xạ.
:::

::: proof (Bước 3. Đơn ánh)
Cho $f_0$ và $f_1$ là các ánh xạ tốt, và cho $W$ là một cobordism từ $M_0 = f_0^{-1}(\mathrm{Gr})$ đến $M_1 = f_1^{-1}(\mathrm{Gr})$. Ta tìm một phép đồng luân từ $f_0$ đến $f_1$.

*Đặt $W$ vào vị trí.* Có một ánh xạ $W \to [0, 1] \times S^{n+k}$ là $(t, x)$ trên các vành cổ $[0, \varepsilon) \times M_0$ và $(1 - \varepsilon, 1] \times M_1$. Thật vậy, $M_0 \cup M_1$ không chứa một điểm nào đó của mặt cầu, và một ánh xạ vào $\mathbb{R}^{n+k}$ mở rộng được. Hàm vào $[0, 1]$ có thể nhận giá trị trong $(0, 1)$ ở ngoài $\partial W$. Số chiều là $n + k + 1 \geq 2(n + 1) + 1$. Chứng minh của @prop:trnv-discs dùng được cho một đa tạp compact có số chiều bất kỳ dưới điều kiện này. Vậy ta có thể chọn ánh xạ là một phép nhúng mà không thay đổi nó ở gần hai đầu. Như trong chứng minh của @lem:cobd-one-circle, ta áp dụng mệnh đề này cho $W$ bỏ đi hai vành cổ mỏng, phần này đi vào đa tạp $(0, 1) \times S^{n+k}$ không có biên.

*Đặt các không gian pháp của $W$ vào vị trí.* Cho $\nu$ là phân thớ pháp của $W$, với các thớ có số chiều $k$. Trên hai vành cổ, $df_0$ và $df_1$ cho các ánh xạ tuyến tính $\nu_x \to P_x \subset \mathbb{R}^N$, và chúng là đơn ánh. Với mọi $x \in W$, ta cần các ánh xạ tuyến tính $L_x \colon \nu_x \to \mathbb{R}^N$ là đơn ánh, phụ thuộc trơn vào $x$, và trùng với các ánh xạ đã cho ở gần hai đầu. Nhờ một phân hoạch đơn vị, ta được các ánh xạ $L_x$ có thể không phải là đơn ánh ở khoảng giữa. Cho $\iota_x \colon \nu_x \to \mathbb{R}^q$ là các đơn ánh tuyến tính, trơn theo $x$, và cho $\beta \colon W \to [0, 1]$ là một hàm trơn, bằng $0$ ở gần hai đầu và dương tại những nơi $L_x$ không phải là đơn ánh. Với một ma trận $A$ kích thước $N \times q$, hãy xét
$$ (x, u) \mapsto L_x(u) + \beta(x) A \iota_x(u) \in \mathbb{R}^N , \qquad |u| = 1 , \ \beta(x) > 0 . $$ {#eq:cobd-general-planes}
Đạo hàm theo $A$ là toàn ánh, vì $\iota_x(u) \neq 0$. Theo @thm:trnv-parametric, với hầu hết mọi $A$, ánh xạ này hoành với $0$. Các cặp $(x, u)$ tạo thành một đa tạp có số chiều $(n + 1) + (k - 1) = n + k < N$. Vậy ánh xạ này không có không điểm. Với một ma trận $A$ như thế, các ánh xạ $L_x + \beta(x) A \iota_x$ là đơn ánh với mọi $x$. Ta lại gọi chúng là $L_x$.

*Co lại.* Hãy thêm các tích ở hai đầu vào $W$, như trong Bước 3 của chứng minh của @thm:cobd-pontryagin, và cho $L_x$ là hằng theo $t$ ở đó. Kết quả $W^+ \subset \mathbb{R} \times S^{n+k}$ là một tập con đóng không có biên. Cho $e$ là một ống của $W^+$ có hai tính chất của @thm:tubn-tubular. Theo tính chất 2, nó biến $\{ |v| \leq 1 \}$ thành một tập đóng. Vậy ánh xạ $G$ trên $\mathbb{R} \times S^{n+k}$ với $G(e(x, v)) = \bigl( L_x(\nu_x), \ L_x(v)/(1 - |v|^2) \bigr)$ khi $|v| < 1$, và $G = \infty$ ở những nơi khác, là liên tục. Với $0 \leq t \leq 1$, nó là một phép đồng luân từ $G_0$ đến $G_1$. Theo tính chất 1, ánh xạ pháp của $G_0$ tại $x \in M_0$ là $L_x$. Vậy $f_0$ và $G_0$ có cùng nghịch ảnh $M_0$ của $\mathrm{Gr}$ với cùng ánh xạ pháp. Theo @lem:cobd-same-normal, $f_0 \simeq G_0$. Theo cùng cách đó, $f_1 \simeq G_1$, nên $f_0 \simeq f_1$.
:::

Song ánh này tôn trọng các tổng. Hai đa tạp trong các quả cầu rời nhau của $S^{n+k}$ cho tổng $[M] + [M']$, và trong G10, một hợp như vậy là tổng trong nhóm đồng luân $\pi_{n+k}(T_{k,N})$. Ở đó điểm gốc không có vai trò gì, vì $T_{k,N}$ đơn liên. Thật vậy, một vòng tốt, cũng như một điểm tốt, không gặp $\mathrm{Gr}$, vì $\mathrm{Gr}$ có đối chiều $k \geq 2$, và các ánh xạ $\kappa_r$ đưa nó đến $\infty$. Khi thay các $k$-phẳng bằng các $k$-phẳng có định hướng, cùng chứng minh này mô tả $\Omega_n$. Nếu không gian đích là $\mathrm{Th}(\mathbb{R}^k) = S^k$ thì ta trở lại định lý Pontryagin cho mặt cầu.

## Những gì Thom đã tìm ra

Theo định lý trên, $\mathfrak{N}_n$ và $\Omega_n$ là các nhóm đồng luân của các không gian tường minh. Các nhóm đồng luân khó tính, và với các mặt cầu, chưa ai biết hết các nhóm này. Với các không gian Thom ở đây, việc tính toán thành công, nhưng nó cần đối đồng điều của các đa tạp Grassmann cùng với các toán tử Steenrod. Ta phát biểu kết quả mà không chứng minh.

::: theorem thm:cobd-ring (Các vành cobordism: Thom, phát biểu không chứng minh) {lean="none: Mathlib không có vành cobordism"}
1. $\mathfrak{N}_*$ là một vành đa thức $\mathbb{F}_2[x_2, x_4, x_5, x_6, x_8, \dots]$ với một phần tử sinh $x_i \in \mathfrak{N}_i$ cho mỗi $i \geq 1$ không có dạng $2^j - 1$. Với $i$ chẵn, có thể lấy $x_i = [\mathbb{R}P^i]$.
2. Các nhóm $\Omega_n$ hữu hạn sinh, và hữu hạn nếu $4$ không chia hết $n$. Vành $\Omega_* \otimes \mathbb{Q}$ là vành đa thức trên $\mathbb{Q}$ theo các lớp của $\mathbb{C}P^2, \mathbb{C}P^4, \mathbb{C}P^6, \dots$
3. $\Omega_3 = 0$, và $\Omega_4 \cong \mathbb{Z}$ với phần tử sinh $[\mathbb{C}P^2]$.
:::

Cả ba phần có trong [@thom1954]. Đẳng thức $\Omega_3 = 0$ có trước đó và là của Rokhlin [@rohlin1951], còn [@milnorstasheff1974, Mục 17 và 18] có một chứng minh của phần 2. Vậy mỗi 3-đa tạp đóng là biên, theo nghĩa có định hướng nếu nó có định hướng. Với một 3-đa tạp liên thông có định hướng, 4-đa tạp này thậm chí có thể là một quả cầu có gắn các quai chỉ số $2$, theo @thm:hndl-lickorish-wallace. Số lẻ $n$ đầu tiên mà $\mathfrak{N}_n \neq 0$ là $5$. Dold đã đưa ra một đa tạp cho $x_i$ với mỗi $i$ lẻ trong danh sách [@dold1956].

::: example ex:cobd-dim-four (Số chiều 4)
Theo phần 1, $\mathfrak{N}_4$ có cơ sở gồm $x_4 = [\mathbb{R}P^4]$ và $x_2^2 = [\mathbb{R}P^2 \times \mathbb{R}P^2]$. Vậy nó có bốn phần tử. Theo phần 3, mỗi 4-đa tạp đóng có định hướng cobordant có định hướng với một hợp rời của các bản sao của $\mathbb{C}P^2$ hoặc của $-\mathbb{C}P^2$. Có bao nhiêu bản sao? Mục sau tìm ra số này: đó là ký số.
:::

::: check chk:cobd-thom
1. Không gian Thom của phân thớ đường thẳng tầm thường trên một đường tròn là gì, và của phân thớ Möbius là gì?
2. Trong @eq:cobd-thom-map, đa tạp là một mặt cầu $S^n \subset \mathbb{R}^{n+1} \subset \mathbb{R}^{n+k}$. Ánh xạ $c_M$ có đồng luân với một ánh xạ hằng không nếu $k \geq n + 2$?
3. Chứng minh của @thm:cobd-thom dùng $k \geq n + 2$ ở chỗ nào, và dùng $N \geq n + k + 1$ ở chỗ nào?
:::
