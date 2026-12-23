---
title: "Số giao định hướng"
source: content/G9-differential-topology/04-oriented-intersection/03-oint-number.md
source_hash: "28b0d09c"
translator: agent
reviewed_by: ""
---

Bây giờ ta đếm các điểm cùng với dấu của chúng. Các chứng minh đi theo Chương 3, và @eq:oint-sum-zero thay cho số chẵn các điểm đầu mút.

## Định nghĩa

::: definition def:oint-intersection-number (Số giao định hướng) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ là một đa tạp compact có định hướng và $N$ là một đa tạp, cả hai đều không có biên. Cho $Z \subseteq N$ là một đa tạp con không có biên, là một tập con đóng của $N$ và có phân thớ pháp được định hướng, và cho $\dim X + \dim Z = \dim N$. Cho $f \colon X \to N$ là một ánh xạ liên tục. Chọn một ánh xạ trơn $g$ đồng luân với $f$ và hoành với $Z$. **Số giao định hướng** của $f$ và $Z$ là
$$ I(f, Z) = \sum_{x \in g^{-1}(Z)} \operatorname{sign}(x) \in \mathbb{Z} , $$ {#eq:oint-number}
trong đó $\operatorname{sign}(x)$ là định hướng nghịch ảnh của điểm $x$. Với một đa tạp con compact có định hướng $S \subseteq N$ thỏa mãn $\dim S + \dim Z = \dim N$ và phép bao hàm $i$ của nó, ta viết $S \cdot Z = I(i, Z)$.
:::

Một ánh xạ $g$ như vậy tồn tại, và $g^{-1}(Z)$ là một tập hữu hạn, vì các lý do nêu sau @def:mint-intersection-number. Nếu tập này rỗng thì tổng là $0$. Theo modulo $2$ các dấu biến mất, nên $I(f, Z) \equiv I_2(f, Z)$. Khi đảo ngược định hướng của $X$, số này đổi dấu, và khi đảo ngược định hướng của phân thớ pháp cũng vậy.

*Những gì phải được định hướng?* Định nghĩa cần định hướng của $X$ và của phân thớ pháp của $Z$, và không cần định hướng của $N$. Trong hầu hết các trường hợp, $N$ và $Z$ có định hướng. Khi đó phân thớ pháp có định hướng nêu trong @def:oint-preimage-orientation, và dấu là dấu trong @eq:oint-sign.

::: theorem thm:oint-homotopy (Số giao định hướng là một bất biến đồng luân) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$, $N$ và $Z$ như trong @def:oint-intersection-number.

1. Nếu $g_0, g_1 \colon X \to N$ là các ánh xạ trơn, đồng luân với nhau và hoành với $Z$ thì các tổng @eq:oint-number của $g_0$ và $g_1$ bằng nhau.
2. Vì vậy $I(f, Z)$ được xác định tốt, và các ánh xạ liên tục đồng luân với nhau có cùng số giao.
:::

::: proof
Chứng minh của @thm:mint-homotopy cho một ánh xạ trơn $H \colon [0, 1] \times X \to N$ với $H \pitchfork Z$, bằng $g_0$ trên $\{0\} \times X$ và bằng $g_1$ trên $\{1\} \times X$. Tập $W = H^{-1}(Z)$ là một đa tạp compact có số chiều $1$, và theo @def:oint-preimage-orientation nó có định hướng. Với định hướng biên, ta có $\partial([0, 1] \times X) = \{1\} \times X - \{0\} \times X$. Vậy theo @lem:oint-boundary-sign và @eq:oint-sum-zero
$$ 0 = \sum_{x \in (\partial H)^{-1}(Z)} \operatorname{sign}(x) = \sum_{x \in g_1^{-1}(Z)} \operatorname{sign}(x) - \sum_{x \in g_0^{-1}(Z)} \operatorname{sign}(x) . $$
Phần 2 suy ra như trong Chương 3: hai ánh xạ mà định nghĩa cho phép chọn ứng với $f$ thì đồng luân với nhau.
:::

@fig:oint-cancel cho thấy đường cong $W$. Một cung đi từ bên này sang bên kia nối hai điểm cùng dấu. Một cung quay về bên của nó nối hai điểm trái dấu. Vậy các điểm chỉ có thể khử lẫn nhau theo từng cặp $+1$, $-1$.

::: figure fig:oint-cancel {fig=g9-oint-cancel width=0.85}
Đường cong $W = H^{-1}(Z)$ trong $[0, 1] \times X$, trong đó $X$ là một cung của một đường tròn và $Z$ có đối chiều $1$. Hướng của $W$ được chọn sao cho vectơ pháp tuyến, hướng lên trên tại một điểm $+1$ và hướng xuống dưới tại một điểm $-1$, cùng với hướng của $W$ tạo thành một cơ sở dương. Các điểm $+1$ và $-1$ của cung phía dưới khử lẫn nhau.
:::

::: theorem thm:oint-boundary (Các ánh xạ mở rộng được) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $V$ là một đa tạp compact có định hướng với biên $X = \partial V$, và $X$ mang định hướng biên. Cho $N$ và $Z$ như trong @def:oint-intersection-number. Nếu $f \colon X \to N$ mở rộng được thành một ánh xạ liên tục $F \colon V \to N$ thì $I(f, Z) = 0$.
:::

::: proof
Như trong chứng minh của @thm:mint-boundary, $F$ đồng luân với một ánh xạ trơn $H \colon V \to N$ có $H \pitchfork Z$ và $\partial H \pitchfork Z$, và $\partial H$ đồng luân với $f$. Tập $H^{-1}(Z)$ là một đa tạp compact có định hướng, có số chiều $1$. Theo @lem:oint-boundary-sign và @eq:oint-sum-zero, dấu của các điểm của $(\partial H)^{-1}(Z)$ có tổng $0$.
:::

::: example ex:oint-torus (Các đường thẳng trên mặt xuyến)
Cho $f$ là một vòng thuộc lớp $(a, b)$ trên $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, và cho $Z_{(c, d)}$ là ảnh của đường thẳng đi qua $\mathbf{0}$ và $(c, d)$ với hướng đó, như trong @ex:mint-torus. Với $ad - bc \neq 0$, vòng thẳng có $|ad - bc|$ giao điểm với $Z_{(c, d)}$. Tại mỗi giao điểm, dấu là dấu của $\det \begin{pmatrix} a & c \\ b & d \end{pmatrix}$. Nếu $ad - bc = 0$, một tịnh tiến của vòng không gặp $Z_{(c, d)}$. Vậy
$$ I(f, Z_{(c, d)}) = ad - bc . $$ {#eq:oint-torus}
Vĩ tuyến bị uốn cong trong @fig:oint-opening (b) thuộc lớp $(1, 0)$, và kinh tuyến thuộc lớp $(0, 1)$. Số giao là $1$, đúng như ta đã đếm.
:::

## Hai ánh xạ và việc đổi chỗ hai thừa số

Ta thường muốn đổi chỗ hai đối tượng gặp nhau. Với các không gian con, quy tắc chỉ cần một dòng: $B \oplus A = (-1)^{ab} A \oplus B$. Với các lớp đồng luân của ánh xạ, ta chuyển sang đường chéo, như trong Chương 3. Đường chéo $\Delta \subset N \times N$ có định hướng của $N$ qua $z \mapsto (z, z)$.

::: proposition prop:oint-symmetry (Hai ánh xạ và việc đổi chỗ) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Cho $X$ và $Y$ là các đa tạp compact và $N$ là một đa tạp, tất cả đều có định hướng và không có biên, với $\dim X = p$, $\dim Y = q$ và $p + q = \dim N = n$. Với các ánh xạ liên tục $f \colon X \to N$ và $g \colon Y \to N$, đặt
$$ I(f, g) = (-1)^{q} \, I(f \times g, \Delta) . $$ {#eq:oint-two-maps}

1. Số này chỉ phụ thuộc vào các lớp đồng luân của $f$ và $g$. Nếu $f$ và $g$ trơn và $f \times g \pitchfork \Delta$ thì nó là tổng, lấy theo các cặp $(x, y)$ có $f(x) = g(y) = z$, của dấu của $df_x(T_xX) \oplus dg_y(T_yY)$ trong $T_zN$.
2. $I(g, f) = (-1)^{pq} I(f, g)$.
3. Nếu $g$ là phép bao hàm của một đa tạp con compact có định hướng $Z$ thì $I(f, g) = I(f, Z)$. Vậy $Z \cdot S = (-1)^{pq} S \cdot Z$ với các đa tạp con compact có định hướng, có số chiều $p$ và $q$.
4. Nếu $S$ là một đa tạp con compact có định hướng, có số chiều lẻ $p$, và $n = 2p$ thì $S \cdot S = 0$.
:::

::: proof
1. Khẳng định thứ nhất là @thm:oint-homotopy. Gọi $A$ và $B$ là các ma trận của $df_x$ và $dg_y$ trong các cơ sở dương. Theo @eq:oint-sign, dấu của $(x, y)$ trong $I(f \times g, \Delta)$ là dấu của định thức của ma trận có các cột $(A, \mathbf{0})$, $(\mathbf{0}, B)$ và $(I, I)$. Lấy $n$ hàng trên trừ đi $n$ hàng dưới:
$$ \det \begin{pmatrix} A & 0 & I \\ 0 & B & I \end{pmatrix} = \det \begin{pmatrix} A & -B & 0 \\ 0 & B & I \end{pmatrix} = \det \begin{pmatrix} A & -B \end{pmatrix} = (-1)^q \det \begin{pmatrix} A & B \end{pmatrix} . $$ {#eq:oint-diagonal-det}
Thừa số $(-1)^q$ trong định nghĩa khử dấu này.

2. Cho $\tau(u, v) = (v, u)$ trên $N \times N$ và $\sigma(x, y) = (y, x)$ trên $X \times Y$. Khi đó $\tau \circ (f \times g) = (g \times f) \circ \sigma$. Ánh xạ $\tau$ là ánh xạ đồng nhất trên $\Delta$, và nó nhân định hướng của $N \times N$ với $(-1)^{n^2} = (-1)^n$. Vậy nó nhân định hướng của phân thớ pháp của $\Delta$ với $(-1)^n$, và $I(\tau \circ (f \times g), \Delta) = (-1)^n I(f \times g, \Delta)$. Ánh xạ $\sigma$ nhân định hướng với $(-1)^{pq}$, nên $I((g \times f) \circ \sigma, \Delta) = (-1)^{pq} I(g \times f, \Delta)$. Kết hợp lại
$$ I(g, f) = (-1)^p I(g \times f, \Delta) = (-1)^{p + pq + n} I(f \times g, \Delta) = (-1)^{p + q + n + pq} I(f, g) , $$
và $p + q + n = 2n$ là số chẵn.

3. Biến dạng $f$ để nó hoành với $Z$. Theo chứng minh của @prop:mint-symmetry, $f \times g$ hoành với $\Delta$, và các điểm $(x, z)$ tương ứng với các điểm của $f^{-1}(Z)$. Theo phần 1 và @eq:oint-sign, các dấu cũng trùng nhau. Khẳng định thứ hai là phần 2 cho hai phép bao hàm.

4. Theo phần 2, số $S \cdot S = I(i, i)$ bằng $(-1)^{p^2} S \cdot S = - S \cdot S$.
:::

Số $S \cdot S$ là số tự giao của $S$. Để tính nó, hãy di chuyển một bản sao của $S$ cho đến khi bản sao này hoành với bản sao kia. Phần 4 cần mọi giả thiết của nó. Một đường cong đóng trong một mặt có định hướng có $C \cdot C = 0$. Lõi của một dải Möbius có số tự giao $1$ modulo $2$ theo @prop:mint-one-sided, và trong trường hợp đó số tự giao nguyên không được định nghĩa. Trong một đa tạp có số chiều $4$, số tự giao của một mặt có thể là một số nguyên bất kỳ.

::: example ex:oint-projective-plane (Đường thẳng và đường cônic trong mặt phẳng xạ ảnh phức)
Các không gian vectơ phức có một định hướng tự nhiên: với một cơ sở $v_1, \dots, v_m$ trên $\mathbb{C}$, cơ sở $v_1, iv_1, \dots, v_m, iv_m$ là dương. Một phép đổi cơ sở phức $A$ có định thức thực $|\det A|^2 > 0$, nên định hướng này không phụ thuộc vào cơ sở. Nếu $A \oplus B$ là một tổng của các không gian con phức thì các định hướng khớp với nhau. Vậy *nếu hai đa tạp con phức có số chiều bù nhau và hoành với nhau thì mọi giao điểm của chúng có dấu $+1$*.

Trong $\mathbb{C}P^2$, cho $L$ là đường thẳng $y = 0$ và $L'$ là đường thẳng $x = 0$, trong các tọa độ $[x, y, z]$. Chúng chỉ gặp nhau tại $[0, 0, 1]$, và chúng hoành với nhau ở đó. Nhóm $\mathrm{GL}(3, \mathbb{C})$ liên thông đường, nên phép bao hàm của $L$ đồng luân với một ánh xạ có ảnh là $L'$. Do đó $L \cdot L = L \cdot L' = 1$. Cho $C$ là đường cônic $xz = y^2$. Đây là một đường cong trơn: ở nơi $z \neq 0$ nó là đồ thị $x = y^2$ với $z = 1$, và ở nơi $x \neq 0$ nó là đồ thị $z = y^2$. Nó gặp $L$ tại $[1, 0, 0]$ và $[0, 0, 1]$. Các tiếp tuyến ở đó là các đường thẳng $z = 0$ và $x = 0$, khác với $L$. Vậy $C \cdot L = 2$.
:::

## Bậc là một số giao

Cho $X$ là một đa tạp compact có định hướng, không có biên, và cho $N$ là một đa tạp liên thông có định hướng, với $\dim X = \dim N = n$. Với $y \in N$ mang dấu $+1$, ta có số $I(f, \{y\})$. Nếu $f$ trơn và có $y$ là giá trị chính quy, số này là tổng các dấu của $\det df_x$ lấy theo các điểm $x$ có $f(x) = y$. Theo phần 3 của @prop:oint-symmetry, nó là $I(f, c_y)$ với $c_y$ là ánh xạ từ một điểm đến $y$. Một đường đi trong $N$ từ $y$ đến $y'$ là một đồng luân từ $c_y$ đến $c_{y'}$, nên số này không phụ thuộc vào $y$. Ta gọi nó là [[degree-of-smooth-map|bậc]] $\deg f$. Bổ đề sau nói rằng đây là bậc mà ta đã biết từ G4 và từ G5.

::: lemma lem:oint-degree-homology (Ba định nghĩa của bậc) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $M$ và $N$ là các đa tạp compact liên thông có định hướng, không có biên, có số chiều $n \geq 1$, và cho $f \colon M \to N$ là một ánh xạ liên tục.

1. Nếu $f$ trơn thì $\deg f$ là bậc trong @def:drc-degree, nên $\int_M f^* \omega = \deg f \int_N \omega$ với mọi $n$-dạng $\omega$ trên $N$.
2. Trong $H_n(N)$ ta có $f_*[M] = \deg f \cdot [N]$, với các lớp cơ bản của các định hướng.
:::

::: proof
1. Theo @thm:pou-sard, có một giá trị chính quy $y$. Theo @prop:drc-degree-count, bậc của G4 là tổng các dấu của $\det df_x$ trên $f^{-1}(y)$, và tổng này là $I(f, \{y\})$.

2. Cả hai vế chỉ phụ thuộc vào lớp đồng luân của $f$, nên ta có thể giả sử $f$ trơn, với một giá trị chính quy $y$ và $f^{-1}(y) = \{x_1, \dots, x_r\}$. Chọn các quả cầu mở rời nhau $B_i$ quanh các điểm $x_i$ sao cho $f$ là một vi phôi từ mỗi $B_i$ lên một tập mở. Như trong chứng minh của @lem:cell-local-sum cho các mặt cầu, $H_n(M, M \setminus f^{-1}(y))$ là tổng trực tiếp của các nhóm $H_n(M \mid x_i)$, và $[M]$ được biến thành tổng của các định hướng địa phương $\mu_{x_i}$, được xác định bởi các bản đồ dương. Trong các bản đồ, ở gần $x_i$, ánh xạ $f$ đồng luân với ánh xạ tuyến tính $df_{x_i}$ qua $f(t\mathbf{x})/t$, và trong suốt đồng luân này, $\mathbf{0}$ là không điểm duy nhất. Một đẳng cấu tuyến tính $A$ tác động lên $H_n(\mathbb{R}^n \mid \mathbf{0})$ bằng dấu của $\det A$: nhóm $GL_n(\mathbb{R})$ có hai thành phần liên thông đường, và một phép phản xạ tác động bằng $-1$ (@thm:cell-degree-properties). Vậy $f_*$ biến $\mu_{x_i}$ thành $\operatorname{sign}(\det df_{x_i}) \, \mu_y$. Do đó $f_*[M]$ được biến thành $\deg f \cdot \mu_y$ trong $H_n(N \mid y) \cong \mathbb{Z}$, và $[N]$ được biến thành $\mu_y$. Theo @thm:pdual-fundamental-class, nhóm $H_n(N)$ được sinh bởi $[N]$, nên khẳng định được chứng minh.
:::

Vậy $\deg(g \circ f) = \deg g \cdot \deg f$, và ánh xạ đồng nhất có bậc $1$. Nếu $N$ liên thông nhưng không định hướng được, ta vẫn có thể định hướng $T_yN$ tại một điểm và đếm. Khi đó kết quả là $0$. Lấy một vòng từ $y$ đến $y$ đảo ngược định hướng. Các vi phôi $\phi_t$ trong chứng minh của @lem:oint-move-points có thể mang $y$ và định hướng của $T_yN$ đi dọc theo vòng này. Các ánh xạ $f$ và $\phi_1 \circ f$ đồng luân với nhau, nên chúng cho cùng một kết quả đếm tại $y$. Nhưng các dấu của $\phi_1 \circ f$ ngược với các dấu của $f$, nên kết quả đếm cũng bằng số đối của chính nó. Với phép chiếu $S^2 \to \mathbb{R}P^2$, hai nghịch ảnh của một điểm là hai điểm xuyên tâm đối, và chúng trái dấu, vì ánh xạ xuyên tâm đối của $S^2$ có bậc $-1$.

## Bậc của một hướng

Trong phần còn lại của chương, ta cần bậc của hướng của một ánh xạ vào $\mathbb{R}^{n+1}$. Trường hợp $n = 0$ được phép. Mặt cầu $S^0 = \{1, -1\}$ không liên thông. Với một ánh xạ từ một tập hữu hạn các điểm có dấu vào $S^0$, ta định nghĩa bậc là tổng các dấu của những điểm được biến thành $1$.

::: lemma lem:oint-direction (Bậc trên biên) {lean="none: Mathlib không có bậc của ánh xạ giữa các đa tạp"}
Cho $W$ là một đa tạp compact có định hướng, có số chiều $n + 1 \geq 1$ và có biên. Cho $F \colon W \to \mathbb{R}^{n+1}$ là một ánh xạ liên tục, không có không điểm trên $\partial W$ và có hữu hạn không điểm $p_1, \dots, p_r$. Cho $B_1, \dots, B_r$ là các quả cầu đóng rời nhau trong các bản đồ, với $p_i$ nằm bên trong $B_i$ và $B_i$ nằm trong $W \setminus \partial W$. Đặt $u = F/|F|$.

1. $\deg \bigl( u|_{\partial W} \bigr) = \sum_i \deg \bigl( u|_{\partial B_i} \bigr)$, trong đó $\partial W$ và $\partial B_i$ mang định hướng biên.
2. Nếu $F$ trơn ở gần $p_i$ và $dF_{p_i}$ khả nghịch thì $\deg(u|_{\partial B_i})$ là dấu của $\det dF_{p_i}$ trong một cơ sở dương của $T_{p_i}W$.
:::

::: proof
1. Bỏ phần trong của các quả cầu ra khỏi $W$. Phần còn lại $W'$ là một đa tạp compact có định hướng, và biên có định hướng của nó là $\partial W - \partial B_1 - \dots - \partial B_r$. Ánh xạ $u$ xác định trên $W'$. Áp dụng @thm:oint-boundary cho $Z = \{y\}$ trong $S^n$, ta được số giao của $u|_{\partial W'}$ và $y$ là $0$. Với $n = 0$, lấy $y = 1$.

2. Theo phần 1 cho đa tạp $B_i$, ta có thể lấy một quả cầu tròn nhỏ quanh $p_i = \mathbf{0}$ trong một bản đồ dương. Đặt $A = dF_{\mathbf{0}}$, và cho $c > 0$ là giá trị nhỏ nhất của $|A\mathbf{v}|$ với $|\mathbf{v}| = 1$. Khi $\mathbf{x} \neq \mathbf{0}$ đủ nhỏ, ta có $|F(\mathbf{x}) - A\mathbf{x}| < c|\mathbf{x}|$, nên $(1 - t) F(\mathbf{x}) + tA\mathbf{x}$ khác $\mathbf{0}$ với mọi $t \in [0, 1]$. Vậy $u$ đồng luân với $A\mathbf{x}/|A\mathbf{x}|$ trên một mặt cầu nhỏ. Nhóm các ma trận có định thức dương liên thông đường. Vậy ta có thể thay $A$ bằng $I$ nếu $\det A > 0$, và bằng ma trận chéo $R$ có các phần tử chéo $-1, 1, \dots, 1$ nếu $\det A < 0$. Ánh xạ đồng nhất của $S^n$ có bậc $1$, và $R$ có bậc $-1$: trên điểm $\mathbf{e}_{n+1}$, hoặc điểm $1$ khi $n = 0$, có đúng một điểm, và điểm này có dấu $-1$.
:::

::: check chk:oint-number
1. Một ánh xạ $f \colon S^2 \to S^2$ có một giá trị chính quy với ba nghịch ảnh. Bậc của $f$ có thể là những số nào?
2. Hai mặt có định hướng $S$ và $T$ trong một đa tạp có định hướng, có số chiều $4$, hoành với nhau. Hai số $S \cdot T$ và $T \cdot S$ liên hệ với nhau thế nào? Còn với hai đường cong trong một mặt có định hướng?
3. Cho $W$ là một đĩa có hai lỗ, và cho $u \colon \partial W \to S^1$ có bậc $2$ trên đường tròn ngoài. Hai đường tròn trong cũng chạy ngược chiều kim đồng hồ, với các bậc $5$ và $d$. Với $d$ nào thì $u$ mở rộng được lên $W$?
:::
