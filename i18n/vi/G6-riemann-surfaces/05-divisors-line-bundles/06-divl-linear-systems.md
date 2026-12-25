---
title: "Hệ tuyến tính và ánh xạ vào không gian xạ ảnh"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/06-divl-linear-systems.md
source_hash: "61cc1a3d"
translator: agent
reviewed_by: ""
---

Hai hàm $f$ và $1$ cho một ánh xạ $(f : 1)$ vào $\mathbb{P}^1$. Tương tự, một cơ sở của $L(D)$ cho một ánh xạ vào một không gian xạ ảnh. Mục này đọc ánh xạ đó từ các ước.

## Các ước trong một lớp

::: definition def:divl-linear-system (Hệ tuyến tính đầy đủ)
Cho $D$ là một ước trên mặt Riemann compact $X$. **Hệ tuyến tính đầy đủ** của $D$ là tập
$$ |D| = \{ E \in \operatorname{Div}(X) : E \geq 0 , \ E \sim D \} . $$ {#eq:divl-linear-system}
Một điểm $p \in X$ là một **điểm cơ sở của hệ tuyến tính** $|D|$ nếu $E \geq p$ với mọi $E \in |D|$. Ta nói hệ không có điểm cơ sở nếu nó khác rỗng và không có điểm cơ sở nào.
:::

::: lean def:divl-linear-system
:::

Nếu $f \in L(D)$ khác $0$ thì $\operatorname{div} f + D$ là ước hữu hiệu và tương đương với $D$, và mỗi phần tử của $|D|$ đều có dạng này. Theo @thm:divl-principal-degree, hai hàm cho cùng một ước khi và chỉ khi chúng sai khác nhau một thừa số hằng. Vậy
$$ (L(D) \setminus \{ 0 \})/(\mathbb{C} \setminus \{ 0 \}) \to |D| , \qquad f \mapsto \operatorname{div} f + D , $$ {#eq:divl-projective-system}
là một song ánh. Nó biến $|D|$ thành một không gian xạ ảnh có số chiều $l(D) - 1$, và $|D|$ rỗng nếu $l(D) = 0$. Một không gian con xạ ảnh của một $|D|$ nào đó là một **hệ tuyến tính các ước**. Ta chỉ dùng các hệ đầy đủ.

Ước $\operatorname{div} f + D$ lớn hơn hoặc bằng $p$ khi và chỉ khi $f \in L(D - p)$. Vậy $p$ là một điểm cơ sở của $|D|$ khi và chỉ khi $L(D - p) = L(D)$. Theo phần 3 của @thm:divl-dimension-bound, $|D|$ không có điểm cơ sở khi và chỉ khi
$$ l(D) \geq 1 \quad \text{và} \quad l(D - p) = l(D) - 1 \text{ với mỗi } p \in X . $$ {#eq:divl-base-point-free}
Chẳng hạn, trên $y^2 = x^5 - 1$ ta có $L(3 \infty) = L(2 \infty)$ theo @eq:divl-genus-two-dimensions, nên $\infty$ là một điểm cơ sở của $|3 \infty|$. Trên một xuyến, $|[0]|$ có một phần tử là điểm $[0]$, và đó là một điểm cơ sở. Với $n \geq 2$, hệ $|n [0]|$ không có điểm cơ sở, vì $l(n [0] - p) = n - 1$ theo @prop:divl-torus-spaces.

## Ánh xạ của một hệ tuyến tính

Không gian $\mathbb{P}^n$ là tập các đường thẳng qua $0$ trong $\mathbb{C}^{n + 1}$, với các tọa độ thuần nhất $(X_0 : \dots : X_n)$. Đó chính là $\mathbb{C}P^n$ của G5. Một ánh xạ $\varphi \colon X \to \mathbb{P}^n$ là chỉnh hình nếu gần mỗi điểm nó có dạng $(F_0 : \dots : F_n)$ với các hàm chỉnh hình $F_j$ không có không điểm chung. Nó là một phép dìm tại $p$ nếu, với một chỉ số $k$ có $F_k(p) \neq 0$, một trong các thương $F_j/F_k$ có đạo hàm khác không tại $p$ trong một bản đồ. Một ánh xạ chỉnh hình là đơn ánh và là phép dìm tại mọi điểm được gọi là một phép nhúng.

::: theorem thm:divl-linear-system-map (Ánh xạ của một hệ tuyến tính) {lean="none: Mathlib không có cấu trúc đa tạp phức trên không gian xạ ảnh"}
Cho $D$ là một ước trên mặt Riemann compact $X$ với $l(D) = n + 1 \geq 1$, và cho $f_0, \dots, f_n$ là một cơ sở của $L(D)$.

1. Có đúng một ánh xạ chỉnh hình $\varphi_D \colon X \to \mathbb{P}^n$ với $\varphi_D(p) = (f_0(p) : \dots : f_n(p))$ tại mỗi điểm $p$ không là cực điểm của một $f_j$ nào và không là không điểm chung của các $f_j$.
2. Một cơ sở khác của $L(D)$ cho ánh xạ $A \circ \varphi_D$, trong đó $A$ là một ánh xạ tuyến tính khả nghịch của $\mathbb{C}^{n + 1}$ tác động trên $\mathbb{P}^n$.
3. Ảnh $\varphi_D(X)$ không nằm trong siêu phẳng nào. Giả sử $|D|$ không có điểm cơ sở, cho $a \in \mathbb{C}^{n + 1}$ khác không, và cho $H$ là siêu phẳng $\sum_j a_j X_j = 0$. Khi đó $\varphi_D^{-1}(H)$ là tập các điểm của ước
$$ \operatorname{div} \Big( \sum_j a_j f_j \Big) + D \in |D| . $$ {#eq:divl-hyperplane-divisor}
:::

::: proof
1. Cho $p \in X$, cho $z$ là một bản đồ có tâm tại $p$, và cho $m$ là số nhỏ nhất trong các cấp $\operatorname{ord}_p f_j$. Các hàm $F_j = z^{-m} f_j$ chỉnh hình gần $p$, và ít nhất một trong số chúng khác $0$ tại $p$. Với $q \neq p$ gần $p$, các số $F_j(q)$ và $f_j(q)$ sai khác nhau thừa số chung $z(q)^{-m}$. Vậy $(F_0 : \dots : F_n)$ chỉnh hình gần $p$ và có các giá trị cần có. Hai ánh xạ như vậy trùng nhau ngoài một tập hữu hạn, nên theo tính liên tục chúng trùng nhau.
2. Một cơ sở khác có dạng $f_j' = \sum_k A_{jk} f_k$ với một ma trận khả nghịch $A$. Vậy hai vế trùng nhau ngoài một tập hữu hạn, và cả hai đều liên tục.
3. Đặt $f = \sum_j a_j f_j$, hàm này khác $0$ vì các $f_j$ độc lập. Nếu ảnh nằm trong $H$ thì $f$ sẽ triệt tiêu ngoài một tập hữu hạn. Bây giờ cho $|D|$ không có điểm cơ sở. Với $p \in X$, không có $f_j$ nào có cấp nhỏ hơn $- D(p)$ tại $p$, và có một $f_j$ có cấp đúng bằng $- D(p)$, vì nếu không thì $L(D) = L(D - p)$. Vậy $m = - D(p)$ trong bước 1. Điểm $\varphi_D(p)$ nằm trong $H$ khi và chỉ khi $z^{D(p)} f$ triệt tiêu tại $p$. Điều này nghĩa là $\operatorname{ord}_p f + D(p) > 0$.
:::

Nếu $p$ là một điểm cơ sở của $|D|$ thì $L(D - p) = L(D)$ và $\varphi_{D - p} = \varphi_D$. Vậy có thể bỏ các điểm cơ sở khỏi $D$ mà ánh xạ không thay đổi.

## Các ví dụ

::: example ex:divl-rational-normal-curve (Các đường cong hữu tỉ chuẩn tắc)
Trên $\mathbb{P}^1$, cơ sở $1, z, \dots, z^n$ của $L(n \infty)$ với $n \geq 1$ cho
$$ \varphi(z) = (1 : z : z^2 : \dots : z^n) , \qquad \varphi(\infty) = (0 : \dots : 0 : 1) , $$ {#eq:divl-rational-normal-curve}
vì gần $\infty$ ánh xạ có dạng $(w^n : \dots : w : 1)$ với $w = 1/z$. Thương của hai tọa độ đầu là $z$, và thương của hai tọa độ cuối tại $\infty$ là $w$. Vậy $\varphi$ là một phép nhúng. Ảnh là *đường cong hữu tỉ chuẩn tắc* bậc $n$: một siêu phẳng cắt nó tại $n$ không điểm của một đa thức bậc không quá $n$, trong đó các không điểm bị thiếu nằm tại $\infty$. Với $n = 2$, đó là đường cônic $X_0 X_2 = X_1^2$, và với $n = 3$, đó là *đường bậc ba xoắn* trong $\mathbb{P}^3$ (@fig:divl-twisted-cubic).
:::

::: figure fig:divl-twisted-cubic {fig=g6-divl-twisted-cubic width=0.62}
Các điểm thực $(t, t^2, t^3)$ của đường bậc ba xoắn với $-1 \leq t \leq 1$, cùng hình chiếu $(t, t^2)$ của chúng xuống mặt phẳng đáy, là một cung parabol. Mặt phẳng đi qua ba điểm được đánh dấu trên đường cong không cắt nó tại điểm nào khác.
:::

::: example ex:divl-genus-two-map (Giống 2)
Cho $X$ là mặt $y^2 = x^5 - 1$. Cơ sở $1, x$ của $L(2 \infty)$ cho $(1 : x)$, tức là hàm $1/x$ theo ký hiệu $(t : 1)$ của ta. Vậy, sai khác thứ tự các tọa độ, $\varphi_{2 \infty}$ là hàm $x \colon X \to \mathbb{P}^1$ bậc $2$. Nó không phải là đơn ánh, vì $x(P) = x(\sigma(P))$. Các ước trong $|2 \infty|$ là các thớ $P + \sigma(P)$. Vì $\infty$ là một điểm cơ sở của $|3 \infty|$, hệ $|3 \infty|$ cho cùng ánh xạ đó. Cơ sở $1, x, x^2$ của $L(4 \infty)$ cho một ánh xạ từ $X$ lên một đường cônic, cũng là hai đối một. Với $|5 \infty|$, hàm $y$ xuất hiện, và $(1 : x : x^2 : y)$ là một phép nhúng $X$ vào $\mathbb{P}^3$. Trên phần afin, $x$ và $y$ là các tọa độ, và một trong hai là một bản đồ. Tại $\infty$, ánh xạ có dạng $(1/y : x/y : x^2/y : 1)$, trong đó $x^2/y$ có cấp $-4 + 5 = 1$, nên nó là một phép dìm tại đó. Không có điểm nào khác đi tới $(0 : 0 : 0 : 1)$.
:::

## Xuyến như một đường bậc ba

::: proposition prop:divl-torus-cubic (Xuyến là một đường bậc ba phẳng trơn) {lean="none: thư viện này chưa phát biểu phép nhúng hình xuyến thành một đường cong bậc ba"}
Cho $X = \mathbb{C}/\Lambda$, và cho $g_2, g_3$ là các bất biến của $\Lambda$. Cơ sở $\wp, \wp', 1$ của $L(3 [0])$ cho ánh xạ
$$ \varphi(z) = (\wp(z) : \wp'(z) : 1) , \qquad \varphi(0) = (0 : 1 : 0) . $$ {#eq:divl-torus-cubic}
Đó là một phép nhúng $X$ vào $\mathbb{P}^2$. Ảnh của nó là đường cong phẳng xạ ảnh trơn
$$ E : \quad Y^2 Z = 4 X^3 - g_2 X Z^2 - g_3 Z^3 , $$ {#eq:divl-cubic}
và $\varphi \colon X \to E$ là song chỉnh hình.
:::

::: proof
*Ánh xạ.* Theo @prop:divl-torus-spaces, ba hàm này lập thành một cơ sở, và ngoài $[0]$ ánh xạ được cho bởi @eq:divl-torus-cubic. Gần $0$ ta có $\wp = z^{-2} + \cdots$ và $\wp' = - 2 z^{-3} + \cdots$. Vậy
$$ \varphi(z) = \Big( \frac{\wp}{\wp'} : 1 : \frac{1}{\wp'} \Big) , \qquad \frac{\wp}{\wp'} = - \frac{z}{2} + \cdots , \quad \frac{1}{\wp'} = - \frac{z^3}{2} + \cdots . $$ {#eq:divl-cubic-at-zero}
Điều này cho $\varphi(0) = (0 : 1 : 0)$.

*Đơn ánh, với ảnh $E$.* Các điểm của $E$ có $Z = 1$ là các điểm của đường cong afin $y^2 = 4x^3 - g_2 x - g_3$. Với $Z = 0$, phương trình cho $X = 0$, nên $(0 : 1 : 0)$ là điểm duy nhất còn lại của $E$. Theo @prop:ell-torus-curve, $\varphi$ là một song ánh từ $X$ lên $E$.

*Phép dìm.* Tại $[0]$, thương $\wp/\wp'$ có đạo hàm $- \frac{1}{2}$ theo @eq:divl-cubic-at-zero. Tại $z \notin \Lambda$, ta cần $\wp'(z) \neq 0$ hoặc $\wp''(z) \neq 0$. Theo @prop:ell-distinct-roots, các không điểm của $\wp'$, tức là các nửa chu kỳ, đều là không điểm đơn. Vậy tại đó $\wp'' \neq 0$.

*Tính trơn.* Đặt $F = Y^2 Z - 4 X^3 + g_2 X Z^2 + g_3 Z^3$. Tại $(0 : 1 : 0)$ ta có $F_Z = Y^2 = 1$. Tại một điểm có $Z = 1$ và $F_X = F_Y = 0$, ta sẽ có $y = 0$ và $12 x^2 = g_2$, nên $x$ sẽ là một nghiệm bội của $4x^3 - g_2 x - g_3$. Đa thức này có các nghiệm phân biệt theo @prop:ell-distinct-roots. Vậy $E$ trơn. Là ảnh của $X$, nó liên thông, nên nó là một mặt Riemann compact theo @thm:rsurf-projective-curve. Trên $E$, gần mỗi điểm có một thương các tọa độ là một bản đồ. Vậy $\varphi \colon X \to E$ chỉnh hình, và một ánh xạ chỉnh hình song ánh có ánh xạ ngược chỉnh hình theo @thm:rsurf-local-normal-form.
:::

Ở đây các siêu phẳng là các đường thẳng. Theo phần 3 của @thm:divl-linear-system-map, đường thẳng $\alpha X + \beta Y + \gamma Z = 0$ cắt $E$ tại ba điểm của một ước hữu hiệu $[a] + [b] + [c] \sim 3 [0]$, các điểm có thể lặp lại. Theo @prop:divl-torus-classes, điều này nghĩa là $a + b + c = 0$. Vậy ba điểm của $E$ nằm trên một đường thẳng khi và chỉ khi tổng của chúng trên xuyến bằng $0$ (@fig:divl-cubic). Đây là phép dựng bằng dây cung cho luật nhóm trong N5, giờ được đọc ra từ một hệ tuyến tính. Một đường thẳng qua $(0 : 1 : 0)$ khác $Z = 0$ là đường thẳng đứng, và đó là trường hợp $c = 0$, $b = -a$. Đường thẳng $Z = 0$ là trường hợp $a = b = c = 0$.

::: figure fig:divl-cubic {fig=g6-divl-cubic width=0.62}
Các điểm thực của đường bậc ba $y^2 = 4x^3 - 4x$ trong bản đồ $Z = 1$. Đường liền cắt nó tại ảnh của ba điểm $a$, $b$, $c$ của xuyến với $a + b + c = 0$. Đường thẳng đứng nét đứt cắt nó tại ảnh của $c$ và $-c$, và tại điểm $(0 : 1 : 0)$ ở vô cực, là ảnh của $0$.
:::

::: check chk:divl-linear-systems
1. Trên $\mathbb{P}^1$, hãy mô tả $|2 \infty|$ như một không gian xạ ảnh, và tìm ước của đa thức $z$ trong đó.
2. Trên một xuyến, cho $p \neq q$. Chứng minh rằng $|[p] - [q]|$ rỗng.
3. Tìm các điểm của xuyến mà tại đó tiếp tuyến của $E$ cắt $E$ tại chính điểm đó với bội $3$.
:::
