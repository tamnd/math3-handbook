---
title: "Các đa diện con thoi"
source: content/C17-convex-analysis/07-polyhedra-complexity/07-lpcx-spindles.md
source_hash: "7c207da3"
translator: agent
reviewed_by: ""
---

Hình vuông $[0, 1]^2$ có các đỉnh $0$ và $\mathbf{1} = (1, 1)$. Các cạnh $x_1 = 0$ và $x_2 = 0$ chứa $0$, và các cạnh $x_1 = 1$ và $x_2 = 1$ chứa $\mathbf{1}$. Vậy mỗi cạnh chứa đúng một trong hai đỉnh này, và khoảng cách giữa chúng là $2 = n - d$. Mục này chứng minh rằng một đa diện lồi có tính chất này và có khoảng cách lớn hơn $d$ cho một phản ví dụ của [[hirsch-conjecture|giả thuyết Hirsch]].

::: definition def:lpcx-spindle (Đa diện con thoi) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Một **đa diện con thoi** số chiều $d$ là một đa diện lồi $P \subseteq \mathbb{R}^d$ số chiều $d$ có hai đỉnh $u$ và $v$ sao cho mỗi mặt tối đa của $P$ chứa đúng một trong hai đỉnh đó. Các đỉnh $u$ và $v$ là các đỉnh mút, và độ dài của đa diện con thoi là $\delta(u, v)$.
:::

Định nghĩa này là của Santos [@santos2012, Definition 1.4]. Cho $A x \le b$ là một hệ không thừa mô tả $P$ với $n$ hàng, nên các hàng ứng với các mặt tối đa (@prop:lpcx-facets). Đặt $I_u = I(u)$ và $I_v = I(v)$. Hai tập này phân hoạch tập các hàng. Mỗi tập có hạng $d$, nên nó có ít nhất $d$ hàng, và $n \ge 2d$.

::: example ex:lpcx-spindles (Khối lập phương và đa diện chữ thập)
Khối lập phương $[0, 1]^d$ với các đỉnh mút $0$ và $\mathbf{1}$ là một đa diện con thoi: các mặt tối đa $x_j = 0$ chứa $0$, và các mặt tối đa $x_j = 1$ chứa $\mathbf{1}$. Độ dài của nó là $d$ theo @sec:lpcx-opening. Với $0$ và $e_1$, nó không phải là đa diện con thoi khi $d \ge 2$, vì mặt tối đa $x_2 = 0$ chứa cả hai đỉnh.

Đa diện chữ thập $\{ x : \sum_j \lvert x_j \rvert \le 1 \}$ có $2^d$ mặt tối đa $\sigma^{\mathsf T} x \le 1$ với $\sigma \in \{ \pm 1 \}^d$. Mặt tối đa của $\sigma$ chứa $e_d$ nếu $\sigma_d = 1$ và chứa $-e_d$ nếu $\sigma_d = -1$. Vậy nó là một đa diện con thoi với các đỉnh mút $\pm e_d$. Đoạn thẳng $[e_d, -e_d]$ đi qua điểm trong $0$, nên các đỉnh mút không kề nhau. Với $d \ge 2$, các hàng có $\sigma_1 = \sigma_d = 1$ có hạng $d - 1$, nên $e_1$ kề với $e_d$, và tương tự kề với $-e_d$. Vậy độ dài là $2$. Với $e_1$ và $e_2$, nó không phải là đa diện con thoi, vì mặt tối đa có $\sigma_1 = \sigma_2 = -1$ không chứa đỉnh nào trong hai đỉnh đó.

Một đơn hình số chiều $d \ge 2$ không phải là đa diện con thoi. Mỗi đỉnh nằm trong mọi mặt tối đa trừ một mặt, và có $d + 1 \ge 3$ mặt tối đa, nên hai đỉnh bất kỳ có chung một mặt tối đa.
:::

@fig:lpcx-spindle cho thấy đa diện con thoi $P$ số chiều $3$ của @ex:lpcx-step-example, với $9$ đỉnh, $7$ mặt tối đa và độ dài $3$. Gần $u$, nó trùng với nón của các mặt tối đa qua $u$, và gần $v$, nó trùng với nón của các mặt tối đa qua $v$.

::: figure fig:lpcx-spindle {fig=c17-lpcx-spindle width=0.55}
Một đa diện con thoi số chiều $3$ với đỉnh mút $u$ ở dưới và đỉnh mút $v$ ở trên. Bốn mặt tối đa đi qua $u$ và ba mặt tối đa đi qua $v$. Một hành trình ngắn nhất từ $u$ đến $v$ có ba cạnh.
:::

## Hai phép dựng

Cách dựng dùng hai phép trên một tập đa diện: phép cắt bởi một nửa không gian và hình nêm trên một mặt tối đa. Với một vectơ $c \ne 0$ và một số $\beta$, ta viết $h = \{ x : c^{\mathsf T} x \le \beta \}$, $H = \{ x : c^{\mathsf T} x = \beta \}$, còn $H^<$ và $H^>$ là hai phía mở, gồm các điểm có $c^{\mathsf T} x < \beta$ và $c^{\mathsf T} x > \beta$.

::: lemma lem:lpcx-cut (Cắt bởi một nửa không gian) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $R = \{ x \in \mathbb{R}^D : A x \le b \}$, và giả sử mỗi mặt khác rỗng của $R$ nằm trong $H$ là một đỉnh.

1. Các đỉnh của $R \cap h$ là các đỉnh của $R$ nằm trong $h$ và các điểm $E \cap H$ với các cạnh $E$ của $R$ gặp cả $H^<$ lẫn $H^>$.
2. Các cạnh của $R \cap h$ có hai loại. Chúng là các tập $E \cap h$ với các cạnh $E$ của $R$ gặp $H^<$, và các tập $\Phi \cap H$ với các mặt $\Phi$ số chiều $2$ của $R$ gặp cả $H^<$ lẫn $H^>$.
:::

::: proof
Ta mô tả $R \cap h$ bằng các hàng của $A$ và hàng $(c, \beta)$. Cho $F$ là một mặt khác rỗng của $R \cap h$. Theo phần (2) của @prop:lpcx-faces, nó có một điểm $\bar x$ mà các hàng chặt tại đó đúng là các hàng chặt trên $F$. Cho $T$ là tập các hàng của $A$ chặt tại $\bar x$, và $G = F_T(R)$. Khi đó $\bar x \in G$, nên $I(G) = T$. Có ba trường hợp.

(a) Nếu $c^{\mathsf T} \bar x < \beta$, thì $F = G \cap h$, và $\dim F = D - \operatorname{rank} A_T = \dim G$. Ngoài ra $G$ gặp $H^<$ tại $\bar x$.

(b) Nếu $c^{\mathsf T} \bar x = \beta$ và $c$ nằm trong không gian hàng của $A_T$, thì $c^{\mathsf T} x$ là hằng số trên $G$, nên $G \subseteq H$. Theo giả thiết, $G$ là một đỉnh, và $F = G$.

(c) Nếu $c^{\mathsf T} \bar x = \beta$ và $c$ không nằm trong không gian hàng của $A_T$, thì $F = G \cap H$ và $\dim F = \dim G - 1$. Lấy $y$ với $A_T y = 0$ và $c^{\mathsf T} y > 0$. Các hàng ngoài $T$ là ngặt tại $\bar x$, nên $\bar x \pm s y \in G$ với $s > 0$ nhỏ. Vậy $G$ gặp cả $H^<$ lẫn $H^>$.

Cho $F$ là một đỉnh. Trong các trường hợp (a) và (b), nó là một đỉnh của $R$ nằm trong $h$. Trong trường hợp (c), nó là $E \cap H$ với một cạnh $E = G$ gặp cả $H^<$ lẫn $H^>$. Nếu $F$ là một cạnh, thì (b) không thể xảy ra. Trường hợp (a) cho $F = E \cap h$ với một cạnh $E = G$ gặp $H^<$, và (c) cho $F = \Phi \cap H$ với một mặt $\Phi = G$ số chiều $2$ gặp cả $H^<$ lẫn $H^>$.

Ngược lại, một đỉnh $w$ của $R$ nằm trong $h$ có các hàng chặt với hạng $D$, nên nó là một đỉnh của $R \cap h$. Cho $E$ là một cạnh của $R$ gặp cả $H^<$ lẫn $H^>$. Khi đó $c^{\mathsf T} x$ không phải là hằng số trên $E$, nên $E \cap H$ là một điểm $z$, và $c$ không nằm trong không gian hàng của $A_{I(E)}$. Tại $z$, các hàng của $I(E)$ và hàng $(c, \beta)$ là chặt, và hạng của chúng là $D$. Vậy $z$ là một đỉnh của $R \cap h$. Nếu $E$ gặp $H^<$, thì $E \cap h = \{ x \in R \cap h : A_{I(E)} x = b_{I(E)} \}$ là một mặt của $R \cap h$ theo phần (1) của @prop:lpcx-faces. Nó chứa một đoạn thẳng của $E$ nằm trong $H^<$, nên số chiều của nó là $1$. Cho $\Phi$ là một mặt số chiều $2$ có các điểm $p \in H^<$ và $q \in H^>$, và lấy $r \in \Phi$ nằm ngoài đường thẳng qua $p$ và $q$. Tập $\Phi \cap H = \{ x \in R \cap h : A_{I(\Phi)} x = b_{I(\Phi)}, \ c^{\mathsf T} x = \beta \}$ là một mặt của $R \cap h$. Siêu phẳng $H$ cắt mặt phẳng của tam giác $p q r$ theo một đường thẳng. Đường thẳng này đi qua một điểm nằm ngặt bên trong cạnh $[p, q]$ và khác đường thẳng $p q$, nên nó cắt tam giác theo một đoạn thẳng có độ dài dương. Vì $\Phi \not\subseteq H$, ta được $\dim (\Phi \cap H) = 1$.
:::

::: lemma lem:lpcx-wedge (Hình nêm trên một mặt tối đa) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $R = \{ x \in \mathbb{R}^D : A x \le b \}$, cho $f$ là một hàng, và đặt $s(x) = b_f - a_f^{\mathsf T} x$. Hình nêm của $R$ trên $f$ (@fig:lpcx-d-step) là $W = \{ (x, t) \in \mathbb{R}^{D + 1} : x \in R, \ \lvert t \rvert \le s(x) \}$, và $\pi(x, t) = x$.

1. Với mỗi mặt khác rỗng $F$ của $W$, tập $\pi(F)$ là một mặt của $R$.
2. Nếu $F$ chứa một điểm $(\bar x, \bar t)$ với $\lvert \bar t \rvert < s(\bar x)$, thì $F = \{ (x, t) : x \in \pi(F), \ \lvert t \rvert \le s(x) \}$ và $\dim F = \dim \pi(F) + 1$.
3. Các đỉnh của $W$ là các điểm $(x, s(x))$ và $(x, -s(x))$ với các đỉnh $x$ của $R$.
:::

::: proof
Các hàng $f^\pm = (a_f, \pm 1) \le b_f$ nói rằng $\pm t \le s(x)$. Cùng nhau chúng nói rằng $\lvert t \rvert \le s(x)$, và chúng kéo theo hàng $f$. Vậy $W$ là tập nghiệm của các hàng $(a_i, 0) \le b_i$ với $i \ne f$ và của $f^+$ và $f^-$. Cho $F$ là một mặt khác rỗng của $W$, và cho $T$ là tập các hàng $i \ne f$ chặt trên $F$. Theo phần (2) của @prop:lpcx-faces, $F$ là tập các $(x, t) \in W$ với $A_T x = b_T$, với $t = s(x)$ nếu $f^+$ chặt trên $F$, và với $t = -s(x)$ nếu $f^-$ chặt trên $F$.

(1) Nếu nhiều nhất một trong hai hàng $f^\pm$ chặt trên $F$, thì $\pi(F) = F_T(R)$, vì với $x \in F_T(R)$, một trong các điểm $(x, 0)$ và $(x, \pm s(x))$ nằm trong $F$. Nếu cả hai đều chặt, thì $t = 0$ và $s(x) = 0$ trên $F$, và $\pi(F) = F_{T \cup \{ f \}}(R)$.

(2) Cả $f^+$ lẫn $f^-$ đều không chặt trên $F$, nên $F$ là tập đã nêu, và các hàng chặt trên $F$ là các hàng của $T$. Một hàng $i \ne f$ chặt trên $\pi(F)$ thì chặt trên $F$, và hàng $f$ không chặt tại $\bar x$. Vậy các hàng chặt trên $\pi(F)$ là các hàng của $T$, và phần (3) của @prop:lpcx-faces cho $\dim F = D + 1 - \operatorname{rank} A_T = \dim \pi(F) + 1$.

(3) Nếu $\{ (x, t) \}$ là một mặt, thì $\{ x \}$ là một mặt của $R$ theo (1), và $\lvert t \rvert = s(x)$ theo (2). Ngược lại, cho $x$ là một đỉnh của $R$. Nếu $s(x) > 0$, các hàng chặt tại $(x, s(x))$ là $(a_i, 0)$ với $i \in I(x)$ và $f^+$, và hạng của chúng là $D + 1$. Nếu $s(x) = 0$, các hàng $(a_i, 0)$ với $i \in I(x) \setminus \{ f \}$, $f^+$ và $f^-$ là chặt. Không gian sinh bởi chúng chứa $(a_f, 0)$ và $(0, 1)$, nên hạng của chúng là $D + 1$. Điểm $(x, -s(x))$ được xét tương tự.
:::

## Một bước

Kế hoạch của chứng minh như sau. Một đa diện con thoi có $n > 2d$ mặt tối đa có một mặt tối đa $g$ qua $u$ mà khi bỏ nó đi, $u$ vẫn là một đỉnh, và có một mặt tối đa $f$ qua $v$. Trước hết ta nghiêng mặt tối đa $g$ một chút quanh $u$. Sau đó ta lấy hình nêm trên $f$ và nghiêng $g$ thêm một lần, theo hướng mới $t$, sao cho nó cắt cạnh phía trên $u$ tại trung điểm của cạnh đó. Trung điểm này là đỉnh mút mới, và nó cách $v$ xa hơn một cạnh.

::: lemma lem:lpcx-step (Một bước) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $P \subseteq \mathbb{R}^d$ là một đa diện con thoi số chiều $d$ có $n > 2d$ mặt tối đa và độ dài $l$. Khi đó có một đa diện con thoi số chiều $d + 1$ có $n + 1$ mặt tối đa và độ dài ít nhất $l + 1$.
:::

::: proof
*Chuẩn bị.* Lấy một hệ không thừa $A x \le b$ mô tả $P$ với $n$ hàng. Vì $n > 2d$, một trong hai tập $I_u$ và $I_v$ có ít nhất $d + 1$ hàng. Ta đặt tên các đỉnh mút sao cho $\lvert I_u \rvert \ge d + 1$, và ta tịnh tiến $P$ sao cho $u = 0$. Khi đó $b_i = 0$ với $i \in I_u$, và $b_i > 0$ với $i \in I_v$. Các hàng của $I_u$ phụ thuộc tuyến tính. Chọn $g \in I_u$ có hệ số khác không trong một hệ thức tuyến tính. Khi đó $K = I_u \setminus \{ g \}$ vẫn có hạng $d$. Chọn $f \in I_v$, và đặt $q = \sum_{i \in K} a_i$ và $C = \{ y : A_K y \le 0 \}$. Với $y \in C$ ta có $q^{\mathsf T} y \le 0$, và dấu bằng chỉ xảy ra khi $A_K y = 0$, tức là $y = 0$. Cho $\hat P$ là tập nghiệm của các hàng $i \ne g$. Khi đó $P \subseteq \hat P \subseteq C$, nên $\hat P$ không chứa đường thẳng nào. Theo @prop:lpcx-facets, có các điểm $x_i \in P$ với $I(x_i) = \{ i \}$, và có $w \in P$ với $A w < b$.

*Lần nghiêng thứ nhất.* Với $\varepsilon > 0$, đặt $c = a_g - \varepsilon q$, $h_1 = \{ x : c^{\mathsf T} x \le 0 \}$, $H_1 = \{ x : c^{\mathsf T} x = 0 \}$ và $P_1 = \hat P \cap h_1$. Với $x \in P_1$ ta có $x \in C$ và $a_g^{\mathsf T} x \le \varepsilon q^{\mathsf T} x \le 0$, nên $P_1 = P \cap h_1$. Trên $F_g$ ta có $c^{\mathsf T} x = -\varepsilon q^{\mathsf T} x \ge 0$. Các điểm $v$, $w$, $x_i$ với $i \ne g$ và các đỉnh của $P$ nằm ngoài $F_g$ thỏa mãn $a_g^{\mathsf T} x < 0$. Ta lấy $\varepsilon$ đủ nhỏ để $c^{\mathsf T} x < 0$ tại mọi điểm đó. Nếu một mặt khác rỗng $G$ của $P$ nằm trong $H_1$ với hai giá trị của $\varepsilon$, thì $q^{\mathsf T} x = 0$ trên $G$, nên $G = \{ u \}$. Chỉ có hữu hạn mặt, nên ta cũng có thể lấy $\varepsilon$ sao cho $\{ u \}$ là mặt khác rỗng duy nhất của $P$ nằm trong $H_1$.

(a) *$P_1$ là một đa diện con thoi số chiều $d$ với các đỉnh mút $u$ và $v$ và $n$ mặt tối đa.* Nó bị chặn, và $n$ hàng của nó, gồm các hàng $i \ne g$ và hàng $c^{\mathsf T} x \le 0$, là ngặt tại $w$. Điểm $x_i$ với $i \ne g$ chỉ có hàng $i$ là chặt. Vì $\lvert I(0) \rvert \ge 2$, $x_g \ne 0$, nên $c^{\mathsf T} x_g = -\varepsilon q^{\mathsf T} x_g > 0$. Vậy $[w, x_g]$ có một điểm $z_g$ với $c^{\mathsf T} z_g = 0$, và chỉ hàng $c$ là chặt tại $z_g$. Không hàng nào bằng không, vì các hàng $i \ne g$ là không thừa trong $P$ và $c^{\mathsf T} w < 0$. Theo phần (2) của @prop:lpcx-facets, $n$ hàng này là không thừa. Tại $u$, các hàng chặt là các hàng của $K$ và hàng $c$, với hạng $d$. Tại $v$, chúng là các hàng của $I_v$, vì $c^{\mathsf T} v < 0$. Vậy mỗi mặt tối đa chứa đúng một đỉnh mút.

(b) *$\delta_{P_1}(u, v) \ge l$.* @lem:lpcx-cut áp dụng được cho $P$ và $h_1$. Vậy các đỉnh của $P_1$ là các đỉnh của $P$ nằm trong $h_1$ và các giao điểm $z = E \cap H_1$ của các cạnh $E = [x, y]$ của $P$ với $c^{\mathsf T} x < 0 < c^{\mathsf T} y$. Đặt $\psi(z) = y$, và cho $\psi$ là ánh xạ đồng nhất trên các đỉnh của $P$ nằm trong $h_1$. Hai cạnh của $P$ gặp nhau nhiều nhất tại một đỉnh của $P$, nên $E$ là duy nhất. Một mặt của $P$ chứa $z$ thì chứa $E$, vì nó cắt $E$ theo một mặt của $E$ có một điểm nằm ngặt bên trong $E$. Ta chứng minh rằng $\psi$ biến hai đầu của mỗi cạnh của $P_1$ thành các đỉnh của $P$ bằng nhau hoặc kề nhau. Với một cạnh $E \cap h_1$, các ảnh là hai đầu của $E$. Cho $\Phi \cap H_1$ là một cạnh. Các đầu của nó nằm trong $H_1$, nên mỗi đầu là $u$ hoặc một giao điểm, và các ảnh của chúng là các đỉnh của $\Phi$ với $c^{\mathsf T} x \ge 0$. Theo cách chọn $\varepsilon$, các đỉnh này nằm trong $F_g$. Vì $\Phi$ gặp $\{ c^{\mathsf T} x < 0 \}$, $\Phi \not\subseteq F_g$, nên $\Phi \cap F_g$ là một mặt của $P$ có số chiều nhiều nhất là $1$. Vậy các ảnh bằng nhau hoặc kề nhau. Do đó một hành trình từ $u$ đến $v$ trong $G(P_1)$ cho một hành trình từ $u$ đến $v$ trong $G(P)$ với số cạnh không nhiều hơn.

(c) *Một đỉnh $z \ne u$ của $P_1$ nằm trong $H_1$.* Nó là một giao điểm $E \cap H_1$, nằm ngặt bên trong $E$. Các hàng của $P$ chặt tại $z$ là các hàng của $I(E)$, và chúng có hạng $d - 1$. Ngoài ra $g \notin I(E)$, vì $E \not\subseteq F_g$.

*Hình nêm và lần nghiêng thứ hai.* Các hàng của $\hat P$ là các hàng của $P_1$ trừ hàng $c$.

(p1) *$u$ là đỉnh duy nhất của $\hat P$ nằm trong $H_1$.* Một đỉnh $y$ của $\hat P$ nằm trong $H_1$ là một đỉnh của $P_1$. Nếu $y \ne u$, thì theo (c), các hàng chặt của nó trong $\hat P$ có hạng $d - 1$, điều này không thể xảy ra tại một đỉnh.

(p2) *$\{ u \}$ là mặt khác rỗng duy nhất của $\hat P$ nằm trong $H_1$.* Một mặt $G$ như vậy nằm trong $P_1$, nên nó bị chặn. Các đỉnh của nó là các đỉnh của $\hat P$ nằm trong $H_1$. Nếu $G$ có một điểm $x \ne u$, thì $u$ không làm cực đại $(x - u)^{\mathsf T} y$ trên $G$, và @lem:lpcx-connected sẽ cho một đỉnh thứ hai.

(p3) *$c^{\mathsf T} r > 0$ với mỗi $r \ne 0$ trong nón lùi xa của $\hat P$.* Nếu không, tia gồm các điểm $t r$ với $t \ge 0$ nằm trong $\hat P \cap h_1 = P_1$, mà $P_1$ bị chặn.

Cho $s(x) = b_f - a_f^{\mathsf T} x$, và nhớ rằng mọi hàng của $P_1$ là ngặt tại $w$. Ta chọn $\eta > 0$ có các tính chất sau.

(i) $\eta s(x) < \lvert c^{\mathsf T} x \rvert$ với mỗi đỉnh $x \ne u$ của $\hat P$. Điều này làm được nhờ (p1).

(ii) $\eta \lvert a_f^{\mathsf T} r \rvert < c^{\mathsf T} r$ với mỗi $r \ne 0$ trong nón lùi xa của $\hat P$. Điều này làm được nhờ (p3), vì $c^{\mathsf T} r$ có giá trị nhỏ nhất dương trên các vectơ đơn vị của nón.

(iii) $c^{\mathsf T} w + \eta s(w) < 0$.

Cho $\hat W$ là hình nêm của $\hat P$ trên $f$, cho $h_2 = \{ (x, t) : c^{\mathsf T} x + \eta t \le 0 \}$ với biên $H_2$, và đặt $W = \hat W \cap h_2$. $n + 1$ hàng của nó là $(a_i, 0) \le b_i$ với $i \notin \{ g, f \}$, các hàng $f^\pm$, và hàng $\tilde c = (c, \eta) \le 0$. Đặt $\tilde u = (u, 0)$ và $\tilde v = (v, 0)$.

(A) *$W$ là một đa diện con thoi số chiều $d + 1$ với các đỉnh mút $\tilde u$ và $\tilde v$ và $n + 1$ mặt tối đa.* Cho $(r, \tau)$ nằm trong nón lùi xa của $W$. Khi đó $r$ nằm trong nón lùi xa của $\hat P$, $\lvert \tau \rvert \le -a_f^{\mathsf T} r$, và $c^{\mathsf T} r \le -\eta \tau \le \eta \lvert a_f^{\mathsf T} r \rvert$. Theo (ii), $r = 0$, và khi đó $\tau = 0$. Vậy $W$ bị chặn. Mọi hàng là ngặt tại $(w, 0)$. Chỉ hàng $i$ là chặt tại $(x_i, 0)$ với $i \notin \{ g, f \}$, và chỉ hàng $\tilde c$ là chặt tại $(z_g, 0)$. Theo (iii), chỉ $f^+$ là chặt tại $(w, s(w))$, và chỉ $f^-$ là chặt tại $(w, -s(w))$. Không hàng nào bằng không, nên theo phần (2) của @prop:lpcx-facets, $n + 1$ hàng này là không thừa. Tại $\tilde u$, các hàng chặt là các hàng của $K$ và hàng $\tilde c$, vì $s(u) = b_f > 0$, và hạng của chúng là $d + 1$, vì $\eta \ne 0$. Tại $\tilde v$ ta có $s(v) = 0$ và $c^{\mathsf T} v < 0$, nên các hàng chặt là $f^+$, $f^-$ và các hàng của $I_v \setminus \{ f \}$. Không gian sinh bởi chúng chứa $(0, 1)$ và $(a_i, 0)$ với $i \in I_v$, nên hạng của chúng là $d + 1$. Vậy mỗi mặt tối đa chứa đúng một đỉnh mút.

(B) *$\delta_W(\tilde u, \tilde v) \ge l + 1$.* Theo phần (3) của @lem:lpcx-wedge, các đỉnh của $\hat W$ là các điểm $(x, \pm s(x))$ với các đỉnh $x$ của $\hat P$. Không điểm nào trong số đó nằm trong $H_2$: với $x \ne u$ là nhờ (i), và với $x = u$ là vì $\eta s(u) > 0$. $\hat W$ không chứa đường thẳng nào, nên mỗi mặt khác rỗng của $\hat W$ có một đỉnh, và không mặt nào như vậy nằm trong $H_2$. Vậy @lem:lpcx-cut áp dụng được cho $\hat W$ và $h_2$. Một $(r, \tau)$ khác không trong nón lùi xa của $\hat W$ có $r \ne 0$ và $c^{\mathsf T} r + \eta \tau \ge c^{\mathsf T} r - \eta \lvert a_f^{\mathsf T} r \rvert > 0$ theo (ii), và $c^{\mathsf T} r > 0$ theo (p3).

Cho $E$ là một cạnh của $\hat W$ gặp cả hai phía mở của $H_2$. Nó là một đoạn thẳng giữa hai đỉnh của $\hat W$ hoặc một tia xuất phát từ một đỉnh. Các hướng lùi xa hướng vào $\{ c^{\mathsf T} x + \eta t > 0 \}$, nên $E$ có một đỉnh $(x, t)$ nằm ở phía mở kia. Theo (i), $x = u$ hoặc $c^{\mathsf T} x < 0$. Tương tự, $E$ có một đỉnh $(x, t)$ với $x = u$ hoặc $c^{\mathsf T} x > 0$, hoặc có một hướng lùi xa $(r, \tau)$ với $c^{\mathsf T} r > 0$. Vậy mặt $\pi(E)$ của $\hat P$ gặp cả hai phía đóng của $H_1$, và số chiều của nó nhiều nhất là $1$. Nếu $\pi(E) \subseteq H_1$, thì $\pi(E) = \{ u \}$ theo (p2). Nếu không, $\pi(E)$ cắt $H_1$ tại đúng một điểm. Cho $T$ là tập các hàng chặt trên $\pi(E)$. Khi đó $\pi(E) \cap H_1 = \{ x \in P_1 : A_T x = b_T, \ c^{\mathsf T} x = 0 \}$ là một mặt của $P_1$ chỉ có một điểm, tức là một đỉnh của $P_1$.

Định nghĩa $\varphi$ trên các đỉnh của $W$ như sau. Một đỉnh $(x, t)$ của $\hat W$ nằm trong $h_2$ có $x = u$, hoặc có $c^{\mathsf T} x < 0$ theo (i), nên $x$ là một đỉnh của $P_1$, và $\varphi(x, t) = x$. Với một giao điểm $z = E \cap H_2$, $\varphi(z)$ là điểm duy nhất của $\pi(E) \cap H_1$. Như trong (b), $E$ là duy nhất, và nếu $z$ nằm trong một mặt $G$ của $\hat W$, thì $\varphi(z) \in \pi(G) \cap P_1$.

Các ảnh của hai đầu của một cạnh $E \cap h_2$ của $W$ nằm trong $\pi(E) \cap P_1$. Đây là một mặt của $P_1$ có số chiều nhiều nhất là $1$. Các đầu của một cạnh $\Phi \cap H_2$ là các giao điểm, nên các ảnh của chúng nằm trong $\pi(\Phi) \cap H_1$, và đây là một mặt của $P_1$. Nếu $\pi(\Phi) \subseteq H_1$, mặt đó là $\{ u \}$ theo (p2). Nếu không, số chiều của nó nhiều nhất là $\dim \pi(\Phi) - 1 \le 1$. Vậy $\varphi$ biến các đầu của mỗi cạnh của $W$ thành các đỉnh của $P_1$ bằng nhau hoặc kề nhau.

Điểm $\tilde v = (v, s(v))$ là một đỉnh của $\hat W$ nằm trong $h_2$, nên $\varphi(\tilde v) = v$. Mặt $E_u = \{ (x, t) \in \hat W : A_K x = 0 \} = \{ 0 \} \times [-b_f, b_f]$ là một cạnh của $\hat W$ gặp cả hai phía mở của $H_2$, và $\tilde u = E_u \cap H_2$. Vậy $\varphi(\tilde u) = u$. Mỗi mặt của $\hat W$ chứa $\tilde u$ thì chứa $E_u$. Vậy một cạnh của $W$ tại $\tilde u$ là $E_u \cap h_2$, mà đầu kia $(u, -b_f)$ có ảnh là $u$, hoặc là $\Phi \cap H_2$ với $\Phi \supseteq E_u$. Trong trường hợp thứ hai, $\Phi$ chứa $(u, 0)$ và $0 < s(u)$, nên theo phần (2) của @lem:lpcx-wedge, $\pi(\Phi)$ là một mặt số chiều $1$ của $\hat P$ đi qua $u$. Theo (p2), $\pi(\Phi) \cap H_1 = \{ u \}$, nên đầu kia có ảnh là $u$. Vậy mỗi đỉnh kề của $\tilde u$ có ảnh là $u$.

Cho $\tilde u = z_0, z_1, \dots, z_k = \tilde v$ là một hành trình trong $G(W)$. Khi đó $\varphi(z_1) = u$ và $\varphi(z_k) = v$, và hai ảnh liên tiếp bằng nhau hoặc kề nhau. Vậy $l \le \delta_{P_1}(u, v) \le k - 1$, và $k \ge l + 1$.
:::

::: figure fig:lpcx-d-step {fig=c17-lpcx-d-step width=0.6}
Hình nêm trên cạnh trên cùng $f$ của một ngũ giác. Phía trên mỗi điểm $x$, nó có đoạn thẳng đứng $\lvert t \rvert \le s(x)$, và đoạn này co lại thành một điểm phía trên $f$. Mặt phẳng qua trung điểm $\tilde u$ của đoạn thẳng phía trên $u$ cắt hình nêm, và $W$ là phần nằm dưới mặt phẳng đó.
:::

Bước này cần $n > 2d$. Với $n = 2d$, mỗi tập $I_u$ và $I_v$ có đúng $d$ hàng, và khi bỏ một hàng của $I_u$, hạng còn lại là $d - 1$. Vậy không có hàng $g$ nào. Khối lập phương là một đa diện con thoi như vậy. Mỗi đa diện con thoi số chiều $2$ cũng vậy, vì mỗi đỉnh của một đa giác nằm trong đúng hai cạnh, và do đó $n = 4$.

## Định lý d bước mạnh

::: theorem thm:lpcx-d-step (Santos) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
Cho $P$ là một đa diện con thoi số chiều $d$ có $n$ mặt tối đa và độ dài $l$. Khi đó có một đa diện con thoi số chiều $n - d$ có $2n - 2d$ mặt tối đa và độ dài ít nhất $l + n - 2d$.
:::

::: proof
Ta có $n \ge 2d$. Sau $k$ bước của @lem:lpcx-step, ta có một đa diện con thoi số chiều $d + k$ có $n + k$ mặt tối đa và độ dài ít nhất $l + k$. Có thể làm thêm một bước nếu $n + k > 2(d + k)$, tức là $k < n - 2d$. Vậy ta có thể làm $k = n - 2d$ bước. Kết quả có số chiều $n - d$, có $2n - 2d$ mặt tối đa và có độ dài ít nhất $l + n - 2d$.
:::

Đây là Theorem 1.5 của Santos [@santos2012]. Định lý biến một đa diện con thoi có $n$ mặt tối đa thành một đa diện con thoi có số mặt tối đa gấp đôi số chiều.

::: corollary cor:lpcx-hirsch-fails (Giả thuyết Hirsch không còn đúng) {lean="none: Mathlib không có đồ thị của một tập đa diện"}
1. Nếu một đa diện con thoi số chiều $d$ có $n$ mặt tối đa có độ dài $l > d$, thì có một đa diện lồi số chiều $D = n - d$ có $N = 2n - 2d$ mặt tối đa và có hai đỉnh cách nhau một khoảng lớn hơn $N - D$.
2. Có một đa diện con thoi số chiều $5$ có $48$ mặt tối đa và độ dài $6$. Vậy có một đa diện lồi số chiều $43$ có $86$ mặt tối đa và đường kính ít nhất $44$.
:::

::: proof
(1) Theo @thm:lpcx-d-step, khoảng cách ít nhất là $l + n - 2d > n - d = N - D$.

(2) Santos liệt kê $48$ điểm $p \in \mathbb{R}^5$ có phần tử cuối là $\pm 1$ [@santos2012, Table 1]. Cho $S$ là tập các $y \in \mathbb{R}^5$ với $p^{\mathsf T} y \le 1$ với cả $48$ điểm. Tính chính xác trên các số nguyên, `TestSantos` cho thấy $S$ có $322$ đỉnh và không có tia nào, và mỗi hàng trong $48$ hàng xác định một mặt tối đa. Nó cũng cho thấy $\pm e_5$ là các đỉnh, mỗi mặt tối đa chứa đúng một trong hai đỉnh này, và $\delta(e_5, -e_5) = 6$. Vậy $S$ là một đa diện con thoi số chiều $5$ có $48$ mặt tối đa và độ dài $6$. Phần (1) với $d = 5$, $n = 48$ và $l = 6$ cho $D = 43$, $N = 86$ và một khoảng cách ít nhất $44$.
:::

Các số này khớp với Theorem 1.6 và Corollary 1.7 của Santos [@santos2012]. Santos cũng cho biết hai kết quả khác [@santos2012, Section 1]. Mọi đa diện con thoi số chiều $4$ có độ dài nhiều nhất là $4$, theo Santos, Stephen và Thomas. Matschke, Santos và Weibel tìm ra một phản ví dụ số chiều $20$ có $40$ mặt tối đa và đường kính $21$.

::: example ex:lpcx-step-example (Một bước trong không gian ba chiều)
Đa diện con thoi của @fig:lpcx-spindle là
$$ P = \{ x \in \mathbb{R}^3 : \lvert x_1 \rvert \le x_3, \ \lvert x_2 \rvert \le x_3, \ 2 x_1 + x_3 \le 2, \ -x_1 \pm 2 x_2 + x_3 \le 2 \} , $$
với $u = 0$ và $v = (0, 0, 2)$. Bốn hàng qua $u$ là $a_1 = (1, 0, -1)$, $a_2 = (-1, 0, -1)$, $a_3 = (0, 1, -1)$ và $a_4 = (0, -1, -1)$, và $a_1 + a_2 - a_3 - a_4 = 0$. Ba hàng qua $v$ có $b_i = 2$. Lấy $g = 1$, nên $q = a_2 + a_3 + a_4 = (-1, 0, -3)$ và $c = a_1 - \varepsilon q = (1 + \varepsilon, 0, -1 + 3 \varepsilon)$. Lấy $f$ là hàng $2 x_1 + x_3 \le 2$. Chương trình đếm các hàng từ $0$, nên nó dùng $g = 0$ và $f = 4$. Với $\varepsilon = \eta = \frac{1}{100}$, hàng mới là $101 x_1 - 97 x_3 + t \le 0$, và các hàng khác là
$$ \lvert t \rvert \le 2 - 2 x_1 - x_3 , \quad -x_1 \le x_3 , \quad \lvert x_2 \rvert \le x_3 , \quad -x_1 \pm 2 x_2 + x_3 \le 2 . $$
`DStep` dựng hệ này:

```go file=examples/C17/polyhedra/spindle.go region=dstep
// DStep makes one step of the strong d-step construction of Section 7.7. The
// apex u is the origin, so the rows through u are those with b_i = 0. Row g
// passes through u, and the other rows through u still have rank d. Row f
// passes through the other apex. The step first tilts row g to
// a_g - eps q, where q is the sum of the other rows through u. Then it forms
// the wedge over f and adds eta t to the tilted row. Here eps = ep/eq and
// eta = hp/hq.
func DStep(s System, g, f int, ep, eq, hp, hq int64) System {
    d := s.Dim()
    q := make([]int64, d)
    for i, a := range s.A {
        if s.B[i] == 0 && i != g {
            for j := range q {
                q[j] += a[j]
            }
        }
    }
    tilted := make([]int64, d)
    for j := range tilted {
        tilted[j] = sub(mul(eq, s.A[g][j]), mul(ep, q[j]))
    }
    w := Wedge(s, f)
    row := make([]int64, d+1)
    for j := 0; j < d; j++ {
        row[j] = mul(hq, tilted[j])
    }
    row[d] = mul(hp, eq)
    w.A[g] = row
    return w
}

```

`TestDStep` cho thấy $P$ có $9$ đỉnh, $7$ mặt tối đa và độ dài $3$, và đa diện lồi mới là một đa diện con thoi số chiều $4$ có $16$ đỉnh, $8$ mặt tối đa và độ dài $4$.
:::

Phép nghiêng là cần thiết. Hình nêm của $P$ trên $f$ khi không nghiêng có $13$ đỉnh. Điểm $\tilde u$ không phải là một đỉnh của nó, nên ta lấy đỉnh $(u, b_f) = (0, 0, 0, 2)$ thay cho $\tilde u$. Mặt tối đa $f^+$ chứa cả $(u, b_f)$ lẫn $\tilde v$, nên hình nêm không phải là đa diện con thoi với các đỉnh mút này, và `TestDStep` tìm ra khoảng cách $3$ giữa chúng. Nói chung, một hình nêm thêm $1$ vào $d$ và vào $n$, và đường kính không nhỏ đi. Đây là bổ đề $d$ bước của Klee và Walkup [@kleewalkup1967; @santos2013, Lemma 4.7]. Chính phép nghiêng cho thêm một đơn vị độ dài.

Santos chứng minh @thm:lpcx-d-step trong bối cảnh cực [@santos2012, Section 2]. Ở đó một đa diện con thoi trở thành một prismatoid, tức là một đa diện lồi có các đỉnh nằm trong hai mặt tối đa song song, và các mặt tối đa trở thành các đỉnh. Hình nêm trên một mặt tối đa trở thành phép treo một điểm trên một đỉnh. Hai lần nghiêng hàng $g$ có vai trò tương tự việc ông đẩy và dời một đỉnh. Chứng minh ở trên chỉ làm việc với các bất đẳng thức và chỉ dùng @lem:lpcx-cut và @lem:lpcx-wedge.

::: check chk:lpcx-spindles
1. Một lục giác đều có là đa diện con thoi số chiều $2$ với một cặp đỉnh nào đó không?
2. Những cặp đỉnh nào của khối lập phương $[0, 1]^3$ làm cho nó thành một đa diện con thoi?
3. Trong @ex:lpcx-step-example, những hàng nào qua $u$ có thể đóng vai trò của $g$?
:::
