---
title: "Phép tương đương"
source: content/F10-topos-theory/04-giraud/06-gira-equivalence.md
source_hash: "9000316c"
translator: agent
reviewed_by: ""
---

Mục 4.5 đã cho một hàm tử đầy đủ và trung thành $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$. Mục này dựng một liên hợp trái $L$ của $\Phi$ và chỉ ra rằng đơn vị và đối đơn vị là các đẳng cấu. Bối cảnh là bối cảnh của Mục 4.5: $\mathcal{E}$ là nhỏ địa phương và thỏa mãn (G1) đến (G5), và $\mathcal{G}$ là một tập sinh. Ta viết $\mathcal{C} = \mathcal{C}_{\mathcal{G}}$ và $J = J_{\mathcal{G}}$.

## Một bó được dán trong phạm trù

Cho $F$ là một bó trên $(\mathcal{C}, J)$. Ta dán một vật $L F$ của $\mathcal{E}$ từ một bản sao của $c$ cho mỗi phần tử $x \in F(c)$, như trong @ex:gira-graph-presentation. Cho
$$ A = \coprod_{(c, x)} c , $$
lấy trên các cặp với $c$ trong $\mathcal{G}$ và $x \in F(c)$, với các phép nhúng $\iota_x \colon c \to A$. Một *mối nối* là một bộ $t = (B, x, x', u, v)$ với $B \in \mathcal{G}$, $x \in F(c)$, $x' \in F(c')$, $u \colon B \to c$ và $v \colon B \to c'$, sao cho $x \cdot u = x' \cdot v$. Các cặp và các mối nối tạo thành các tập, vì $\mathcal{G}$ là một tập và $\mathcal{E}$ là nhỏ địa phương. Cho
$$ \rho \colon \coprod_t B \to A \times A $$
là ánh xạ bằng $(\iota_x u, \iota_{x'} v)$ trên hạng tử của $t$. Theo @lem:gira-image, $\rho = m e$ với $e$ là một toàn cấu hữu hiệu và $m = (r_1, r_2) \colon R \to A \times A$ là một đơn cấu.

::: lemma lem:gira-relation (Quan hệ của một bó) {lean="none: chương này không có liên kết với Lean"}
Cặp $r_1, r_2 \colon R \to A$ là một quan hệ tương đương nội tại.
:::

::: proof
Theo phần 2 của @lem:gira-image, một ánh xạ $w \colon T \to A \times A$ phân tích qua $m$ khi $w e' = m g$ với một toàn cấu hữu hiệu $e'$ và một ánh xạ $g$ nào đó. Ta dùng điều này ba lần, với $T$ và $e'$ dựng từ các mối nối.

*Tính phản xạ.* Với mỗi cặp $(c, x)$, mối nối $(c, x, x, 1_c, 1_c)$ cho $\rho \iota = (\iota_x, \iota_x)$ trên hạng tử của nó. Vậy đường chéo $A \to A \times A$ là $m d$, trong đó $d$, trên hạng tử của $(c, x)$, là $e$ hợp thành với phép nhúng của hạng tử này. Do đó $(w_0, w_0) = m d w_0$ với mỗi $w_0 \colon T \to A$.

*Tính đối xứng.* Cho $s \colon A \times A \to A \times A$ đổi chỗ hai thừa số, và cho $\tau$ ánh xạ hạng tử của $(B, x, x', u, v)$ lên hạng tử của $(B, x', x, v, u)$ bằng ánh xạ đồng nhất. Khi đó $s \rho = \rho \tau$, nên $s m e = m e \tau$. Vậy $s m$ phân tích qua $m$, và cùng với $(r_1 w, r_2 w)$ quan hệ cũng chứa $(r_2 w, r_1 w)$.

*Tính bắc cầu.* Cho $P = R \times_A R$ là tích thớ của $r_2$ và $r_1$, với các phép chiếu $p, p'$. Ta chỉ ra rằng $(r_1 p, r_2 p')$ phân tích qua $m$. Như trong chứng minh của @lem:gira-image, ánh xạ $e \times_A e$ đến $P$ là hợp thành của hai kéo lùi của $e$, nên nó là một toàn cấu theo (G4). Theo @lem:gira-sum-pullback, nguồn của nó là tổng của các vật $B \times_A B'$ trên các cặp mối nối $t = (B, x, x', u, v)$ và $t' = (B', y, y', u', v')$, kéo lùi theo $\iota_{x'} v$ và $\iota_y u'$.

Nếu $x'$ và $y$ là các cặp khác nhau, thì $B \times_A B'$ có một ánh xạ đến tích thớ của hai phép nhúng khác nhau, là vật đầu theo (G2). Vậy $B \times_A B'$ là vật đầu, vì $0$ là ngặt. Nếu $x' = y$ trong $F(c')$, thì $B \times_A B' = B \times_{c'} B'$, vì $\iota_{x'}$ là một đơn cấu. Với $D \in \mathcal{G}$ và các ánh xạ $k \colon D \to B$, $k' \colon D \to B'$ sao cho $v k = u' k'$, bộ $t'' = (D, x, y', u k, v' k')$ là một mối nối:
$$ x \cdot u k = x' \cdot v k = y \cdot u' k' = y' \cdot v' k' . $$
Trên $D$ ánh xạ $(r_1 p, r_2 p') (e \times_A e)$ là $(\iota_x u k, \iota_{y'} v' k')$, tức là $\rho$ trên hạng tử của $t''$. Phủ mỗi $B \times_A B'$ bằng các vật sinh trên nó, như ở Mục 4.4. Hợp thành $e''$ từ tổng của các $D$ này đến $P$ là một toàn cấu, nên nó là hữu hiệu theo (G4). Theo hai trường hợp trên, $(r_1 p, r_2 p') e'' = \rho g = m e g$ với ánh xạ $g$ gửi mỗi $D$ đến hạng tử của mối nối $t''$ của nó, hoặc là ánh xạ đi ra từ một $D$ là vật đầu. Vậy $(r_1 p, r_2 p')$ phân tích qua $m$.
:::

Theo (G3), $R$ có một bộ đối cân bằng $q \colon A \to L F$, và $R$ là cặp hạt nhân của $q$. Ta chọn $A$, $m$ và $q$ cho mỗi bó $F$. Phép chọn này chạy trên một lớp, và F6 cho phép điều đó sau @thm:adj-universal-arrows. Với $x \in F(c)$ cho
$$ \eta_F(x) = q \iota_x \colon c \to L F , $$
một phần tử của $\Phi(L F)(c)$.

::: proposition prop:gira-left-adjoint (Liên hợp trái) {lean="none: chương này không có liên kết với Lean"}
Các ánh xạ $\eta_F$ tạo thành một ánh xạ giữa các bó $F \to \Phi(L F)$. Nó là một mũi tên phổ dụng từ $F$ đến $\Phi$. Vậy $F \mapsto L F$ là một hàm tử, liên hợp trái với $\Phi$, với đơn vị $\eta$.
:::

::: proof
*Tính tự nhiên.* Cho $f \colon d \to c$ trong $\mathcal{C}$ và $x \in F(c)$. Bộ $(d, x \cdot f, x, 1_d, f)$ là một mối nối, nên $(\iota_{x \cdot f}, \iota_x f) = m g$ với một $g$ nào đó. Vì $q r_1 = q r_2$, ta được $q \iota_{x \cdot f} = q \iota_x f$, tức là $\eta(x \cdot f) = \eta(x) \cdot f$.

*Tính phổ dụng.* Cho $Y$ là một vật. Một ánh xạ $A \to Y$ là một họ các ánh xạ $h_x \colon c \to Y$. Nó đối cân bằng $r_1$ và $r_2$ khi và chỉ khi nó đối cân bằng hai thành phần của $\rho = m e$, vì $e$ là một toàn cấu. Trên hạng tử của một mối nối, điều này nói rằng $h_x u = h_{x'} v$. Vậy các ánh xạ $L F \to Y$ tương ứng với các họ sao cho $h_x u = h_{x'} v$ với mỗi mối nối.

Một ánh xạ giữa các bó $\tau \colon F \to \Phi(Y)$ cho một họ như vậy, $h_x = \tau(x)$. Thật vậy, $\tau(x) u = \tau(x \cdot u) = \tau(x' \cdot v) = \tau(x') v$. Ngược lại, một họ như vậy là tự nhiên, nhờ mối nối $(d, x \cdot f, x, 1_d, f)$. Vậy các ánh xạ $h \colon L F \to Y$ tương ứng với các ánh xạ $\tau \colon F \to \Phi(Y)$, qua $\tau(x) = h q \iota_x$, tức là $\tau = \Phi(h) \eta_F$. Đây là tính chất phổ dụng, và @thm:adj-universal-arrows cho hàm tử và phép liên hợp.
:::

## Đơn vị và đối đơn vị

::: lemma lem:gira-unit-iso (Đơn vị là một đẳng cấu) {lean="none: chương này không có liên kết với Lean"}
Với mỗi bó $F$ trên $(\mathcal{C}, J)$, ánh xạ $\eta_F \colon F \to \Phi(L F)$ là một đẳng cấu.
:::

::: proof
Một ánh xạ giữa các bó là song ánh tại mỗi giai đoạn thì là một đẳng cấu. Ta chỉ ra rằng tại mỗi $c$, $\eta_F$ là một song ánh.

*Tính đơn ánh.* Cho $x, x' \in F(c)$ sao cho $q \iota_x = q \iota_{x'}$. Vì $R$ là cặp hạt nhân của $q$, cặp $(\iota_x, \iota_{x'})$ là $m w$ với một $w \colon c \to R$ nào đó. Kéo lùi toàn cấu $e$ theo $w$. Theo (G4) và (G2) ta được một toàn cấu từ một tổng lên $c$, và ta phủ mỗi hạng tử bằng các vật sinh. Kết quả là một họ toàn cấu đồng thời gồm các mũi tên $g \colon D \to c$ của $\mathcal{C}$ sao cho $w g = e \kappa$, với $\kappa$ là một ánh xạ từ $D$ vào hạng tử của một mối nối $(B, y, y', u, v)$ nào đó. Viết $\kappa \colon D \to B$ cho ánh xạ này. Khi đó
$$ (\iota_x g, \iota_{x'} g) = m w g = \rho \kappa = (\iota_y u \kappa, \iota_{y'} v \kappa) . $$
Nếu $D$ là vật đầu, thì sàng rỗng trên $D$ là toàn cấu đồng thời, nên nó phủ $D$. Khi đó $F(D)$ có đúng một phần tử, là phần tử dán của họ rỗng, và $x \cdot g = x' \cdot g$. Nếu $D$ không là vật đầu, thì $\iota_x g = \iota_y u \kappa$ buộc $x = y$ và $g = u \kappa$, theo (G2) và vì $0$ là ngặt. Tương tự $x' = y'$ và $g = v \kappa$. Vậy $x \cdot g = y \cdot u \kappa = y' \cdot v \kappa = x' \cdot g$. Do đó $x$ và $x'$ trùng nhau trên một sàng phủ, và $x = x'$, vì $F$ là một bó.

*Tính toàn ánh.* Cho $z \colon c \to L F$ là một phần tử của $\Phi(L F)(c)$. Ánh xạ $q$ là một bộ đối cân bằng, nên là một toàn cấu. Kéo lùi nó theo $z$, rồi dùng (G4), (G2) và các vật sinh như trên. Ta được một họ toàn cấu đồng thời gồm các mũi tên $g \colon D \to c$ sao cho $z g = q \iota_{x'} k$ với một $x' \in F(c')$ và một $k \colon D \to c'$ nào đó. Theo tính tự nhiên, $q \iota_{x'} k = \eta(x' \cdot k)$. Vậy sàng $S$ gồm các $g$ sao cho $z g$ nằm trong ảnh của $\eta$ phủ $c$. Với $g \in S$, cho $w_g$ là phần tử sao cho $\eta(w_g) = z g$. Nó là duy nhất, vì $\eta$ là đơn ánh. Khi đó $\eta(w_g \cdot h) = z g h = \eta(w_{g h})$, nên $w_g \cdot h = w_{g h}$, và họ là tương thích. Cho $w \in F(c)$ là phần tử dán của họ. Khi đó $\eta(w) g = \eta(w \cdot g) = z g$ với mỗi $g \in S$. Bó $\Phi(L F)$ là tách, nên $\eta(w) = z$.
:::

::: lemma lem:gira-counit-iso (Đối đơn vị là một đẳng cấu) {lean="none: chương này không có liên kết với Lean"}
Với mỗi vật $Y$ của $\mathcal{E}$, đối đơn vị $\varepsilon_Y \colon L \Phi Y \to Y$ là một đẳng cấu.
:::

::: proof
Theo các đẳng thức tam giác (@thm:adj-unit-counit), $\Phi(\varepsilon_Y) \eta_{\Phi Y} = 1_{\Phi Y}$. Ánh xạ $\eta_{\Phi Y}$ là một đẳng cấu theo @lem:gira-unit-iso, nên $\Phi(\varepsilon_Y)$ là nghịch đảo của nó, và là một đẳng cấu. Hàm tử $\Phi$ là đầy đủ và trung thành theo @lem:gira-restricted-yoneda. Vậy nghịch đảo của $\Phi(\varepsilon_Y)$ là $\Phi(\delta)$ với một $\delta$ duy nhất, và $\delta$ là một nghịch đảo của $\varepsilon_Y$, vì $\Phi$ là trung thành.
:::

*Kết thúc chứng minh của @thm:gira-giraud.* Hàm tử $\Phi$ là đầy đủ và trung thành, và mỗi bó $F$ đẳng cấu với $\Phi(L F)$. Theo @thm:eqv-criterion, $\Phi$ là một phép tương đương. Vậy $\mathcal{E}$ là một topos Grothendieck. Nói riêng, $\mathcal{E}$ có mọi giới hạn nhỏ và mọi đối giới hạn nhỏ, vì $\mathsf{Sh}(\mathcal{C}, J)$ có chúng (@prop:shfs-limits-colimits).

## Mỗi điều kiện đã làm gì

Bảng liệt kê các bước của chứng minh và các điều kiện mà mỗi bước dùng. @fig:gira-axioms vẽ cùng các bước ấy theo thứ tự phụ thuộc của chúng vào nhau.

| Bước | Kết quả | Điều kiện |
| --- | --- | --- |
| site là nhỏ | @lem:gira-topology | tính nhỏ địa phương, (G5) |
| các sàng toàn cấu đồng thời tạo thành một tôpô | @lem:gira-topology | (G2), (G4), (G5) |
| các ảnh | @lem:gira-image | (G1), (G3), (G4) |
| quy tắc dán | @lem:gira-restricted-yoneda | (G1), (G2), (G4), (G5) |
| $\Phi$ nhận giá trị trong các bó và là đầy đủ và trung thành | @lem:gira-restricted-yoneda | (G5) và quy tắc dán |
| quan hệ của một bó | @lem:gira-relation | (G2), (G4), (G5) và các ảnh |
| liên hợp trái $L$ | @prop:gira-left-adjoint | (G3) |
| đơn vị là một đẳng cấu | @lem:gira-unit-iso | (G2), (G4), (G5) |
| đối đơn vị là một đẳng cấu | @lem:gira-counit-iso | đơn vị, và $\Phi$ đầy đủ và trung thành |

::: figure fig:gira-axioms {fig=f10-gira-axioms width=0.95}
Các bước của chứng minh định lý Giraud dưới dạng các hộp, với một mũi tên từ một bước đến mỗi bước dùng nó. Mỗi hộp liệt kê các điều kiện trong (G1) đến (G5) mà chính bước ấy dùng. Chương trình kiểm tra rằng các mũi tên không tạo thành chu trình nào và rằng mỗi điều kiện trong năm điều kiện được một bước nào đó dùng.
:::

Tiên đề chọn được dùng ở chỗ mục này chọn $A$, $m$ và $q$ cho mỗi bó. Tập sinh phải là một tập ở ba chỗ: site phải nhỏ, các tổng trên các cặp $(A, a)$ phải tồn tại, và các tổng trên các mối nối phải tồn tại.

## Một site tốt hơn

Site của chứng minh có thể được làm tốt hơn. Ta có thể đòi hỏi một site có các giới hạn hữu hạn và một tôpô dưới chính tắc.

::: corollary cor:gira-good-site (Một site có các giới hạn hữu hạn) {lean="none: chương này không có liên kết với Lean"}
Mỗi topos Grothendieck $\mathcal{E}$ tương đương với $\mathsf{Sh}(\mathcal{C}, J)$ với một site nhỏ $(\mathcal{C}, J)$ sao cho $\mathcal{C}$ có các giới hạn hữu hạn và $J$ là dưới chính tắc. Ta có thể lấy $\mathcal{C}$ là một phạm trù con đầy của $\mathcal{E}$ đóng với các giới hạn hữu hạn.
:::

::: proof
Theo phần “chỉ khi” của @thm:gira-giraud, $\mathcal{E}$ thỏa mãn (G1) đến (G5). Cho $\mathcal{G}$ là một tập sinh, và cho $\mathcal{G}_0 = \mathcal{G} \cup \{1\}$, với một vật cuối $1$. Khi đã có tập $\mathcal{G}_n$, chọn một tích thớ trong $\mathcal{E}$ cho mỗi cặp ánh xạ $a \to c \leftarrow b$ với $a, b, c \in \mathcal{G}_n$. Các cặp này tạo thành một tập, vì $\mathcal{E}$ là nhỏ địa phương. Cho $\mathcal{G}_{n+1}$ là $\mathcal{G}_n$ thêm các tích thớ này, và cho $\mathcal{G}'$ là hợp của mọi $\mathcal{G}_n$. Nó là một tập, và nó sinh, vì nó chứa $\mathcal{G}$.

Cho $\mathcal{C}$ là phạm trù con đầy trên $\mathcal{G}'$. Mỗi cặp ánh xạ $a \to c \leftarrow b$ trong $\mathcal{C}$ nằm trong một $\mathcal{G}_n$ nào đó, nên tích thớ đã chọn của nó nằm trong $\mathcal{G}_{n+1}$. Một tích thớ trong $\mathcal{E}$ của các vật của một phạm trù con đầy là một tích thớ trong phạm trù con ấy. Vậy $\mathcal{C}$ có một vật cuối và các tích thớ. Khi đó nó có các tích $a \times b = a \times_1 b$, và bộ cân bằng của $f, g \colon a \to b$ là tích thớ của $(f, g)$ và đường chéo $b \to b \times b$. Vậy $\mathcal{C}$ có các giới hạn hữu hạn (@thm:lim-products-equalizers), và chúng là các giới hạn trong $\mathcal{E}$. Theo @thm:gira-giraud, $\mathcal{E} \simeq \mathsf{Sh}(\mathcal{C}, J_{\mathcal{G}'})$, và $J_{\mathcal{G}'}$ là dưới chính tắc theo phần 4 của @lem:gira-restricted-yoneda.
:::

SGA 4 dựng cùng hợp đếm được này [@artingrothendieckverdier1972, Exposé IV, 1.2.3]. Site có các giới hạn hữu hạn là site mà Chương 7 dùng cho các cấu xạ hình học.

::: check chk:gira-equivalence
1. Với bó cuối $F = 1$ trên $(\mathcal{C}, J)$, vật $A$ là gì, và $L F$ phải là gì?
2. Trong bước tính đơn ánh của @lem:gira-unit-iso, chứng minh dùng ở đâu việc $F$ là một bó chứ không chỉ là một tiền bó?
3. Trong chứng minh của @cor:gira-good-site, vì sao cần hợp trên mọi $n$, mà không chỉ $\mathcal{G}_1$?
:::
