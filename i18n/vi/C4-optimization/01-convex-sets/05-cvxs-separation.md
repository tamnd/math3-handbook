---
title: Sự tách và siêu phẳng tựa
source: content/C4-optimization/01-convex-sets/05-cvxs-separation.md
source_hash: "b251a543"
translator: agent
reviewed_by: ""
---

Ở phần mở đầu của chương, đường thẳng $3x + 2y = 7$ có mọi khẩu phần ở một phía và mọi điểm rẻ hơn ở phía kia. Một đường thẳng, hay trong $\mathbb{R}^n$ một siêu phẳng, có hai tập ở hai phía của nó là công cụ chính của cuốn sách này. Phép chiếu của @sec:cvxs-projection tạo ra nó.

::: definition def:cvxs-separating-hyperplane (Siêu phẳng tách)
Cho $A, B \subseteq \mathbb{R}^n$. Siêu phẳng $H = \{ x : \langle a, x \rangle = \beta \}$, với $a \ne 0$, là một **siêu phẳng tách** của $A$ và $B$ khi
$$ \langle a, x \rangle \le \beta \ \text{ với mọi } x \in A \qquad \text{và} \qquad \langle a, x \rangle \ge \beta \ \text{ với mọi } x \in B . $$
Nó tách chúng một cách ngặt khi có $\varepsilon > 0$ với $\langle a, x \rangle \le \beta - \varepsilon$ trên $A$ và $\langle a, x \rangle \ge \beta + \varepsilon$ trên $B$.
:::

::: lean def:cvxs-separating-hyperplane
:::

Mỗi siêu phẳng là một tập mức $\{ f = \beta \}$ của một [[linear-functional|phiếm hàm tuyến tính]] khác không $f$ (@prop:dual-hyperplane), và trên $\mathbb{R}^n$, $f(x) = \langle a, x \rangle$. Vậy một siêu phẳng tách hai tập khi $f$ không quá $\beta$ trên một tập và ít nhất $\beta$ trên tập kia.

## Tách một điểm khỏi một tập lồi đóng

::: theorem thm:cvxs-separation (Tách một điểm khỏi một tập lồi đóng)
Cho $C \subseteq \mathbb{R}^n$ khác rỗng, đóng và lồi, và cho $y \notin C$. Đặt $x = P_C(y)$ và $a = y - x$. Khi đó $a \ne 0$ và
$$ \langle a, z \rangle \le \langle a, x \rangle < \langle a, y \rangle \qquad \text{với mọi } z \in C . $$ {#eq:cvxs-separation}
Vậy siêu phẳng $\langle a, z \rangle = \langle a, \frac12 (x + y) \rangle$ đi qua trung điểm của $x$ và $y$ tách $C$ và $\{ y \}$ một cách ngặt.
:::

::: proof
Vì $y \notin C$ và $x \in C$, $a \ne 0$. Tiêu chuẩn @eq:cvxs-obtuse nói rằng $\langle a, z - x \rangle \le 0$ với $z \in C$, đó là bất đẳng thức thứ nhất. Bất đẳng thức thứ hai là $\langle a, y - x \rangle = \lVert a \rVert^2 > 0$. Giá trị của $\langle a, \cdot \rangle$ tại trung điểm là $\langle a, x \rangle + \frac12 \lVert a \rVert^2$, nên $\varepsilon = \frac12 \lVert a \rVert^2$ thỏa mãn @def:cvxs-separating-hyperplane.
:::

::: lean thm:cvxs-separation
:::

@fig:cvxs-separation minh họa định lý cho một điểm nằm ngoài hình tròn đơn vị.

::: figure fig:cvxs-separation {fig=c4-cvxs-separation width=0.7}
Điểm $y = (2.4, 1.8)$ nằm ngoài hình tròn đơn vị $C$, và hình chiếu của nó là $P_C(y) = (0.8, 0.6)$. Đường thẳng $\langle a, z \rangle = 4$ với $a = y - P_C(y) = (1.6, 1.2)$ đi qua trung điểm của khoảng hở. Trên $C$, $\langle a, z \rangle \le 2$, và $\langle a, y \rangle = 6$, nên đường thẳng tách $y$ khỏi $C$ một cách ngặt.
:::

Định lý có một hệ quả đầu tiên cho việc mô tả các tập lồi đóng. Một tập lồi đóng được xác định bởi các điểm của nó, nhưng nó cũng được cắt ra bởi các nửa không gian chứa nó.

::: proposition prop:cvxs-intersection-halfspaces (Một tập lồi đóng là giao của các nửa không gian)
Một tập lồi đóng khác rỗng $C \subseteq \mathbb{R}^n$ là giao của mọi nửa không gian đóng chứa nó.
:::

::: proof
Mỗi nửa không gian như vậy chứa $C$, nên $C$ nằm trong giao. Nếu $y \notin C$, nửa không gian $\{ z : \langle a, z \rangle \le \langle a, x \rangle \}$ của @thm:cvxs-separation chứa $C$ và không chứa $y$, nên $y$ không thuộc giao.
:::

::: lean prop:cvxs-intersection-halfspaces
:::

Với $C = \mathbb{R}^n$ họ các nửa không gian là rỗng, và giao của nó là $\mathbb{R}^n$ theo quy ước thông thường. Với một nón lồi đóng, có thể lấy các nửa không gian đi qua 0, và điều này cho đối ngẫu của đối ngẫu. Trước hết ta mô tả phép chiếu lên một nón.

::: lemma lem:cvxs-cone-projection (Phép chiếu lên một nón lồi đóng)
Cho $K$ là một nón lồi đóng, $b \in \mathbb{R}^n$ và $x \in K$. Khi đó $x = P_K(b)$ khi và chỉ khi
$$ \langle b - x, x \rangle = 0 \qquad \text{và} \qquad \langle b - x, z \rangle \le 0 \ \text{ với mọi } z \in K . $$ {#eq:cvxs-cone-projection}
:::

::: proof
Nếu @eq:cvxs-cone-projection đúng, thì $\langle b - x, z - x \rangle = \langle b - x, z \rangle \le 0$ với $z \in K$, nên $x = P_K(b)$ theo @thm:cvxs-projection. Ngược lại cho $x = P_K(b)$. Các điểm $z = 0$ và $z = 2x$ thuộc $K$, và @eq:cvxs-obtuse cho $\langle b - x, -x \rangle \le 0$ và $\langle b - x, x \rangle \le 0$. Vậy $\langle b - x, x \rangle = 0$, và khi đó @eq:cvxs-obtuse thành $\langle b - x, z \rangle \le 0$.
:::

::: lean lem:cvxs-cone-projection
:::

::: proposition prop:cvxs-bidual-cone (Đối ngẫu của nón đối ngẫu)
Nếu $K \subseteq \mathbb{R}^n$ là một nón lồi đóng, thì $K^{**} = K$.
:::

::: proof
Nếu $x \in K$ và $y \in K^*$, thì $\langle x, y \rangle \ge 0$, nên $x \in K^{**}$. Ngược lại cho $b \notin K$, cho $x = P_K(b)$ và đặt $y = x - b \ne 0$. Theo @lem:cvxs-cone-projection, $\langle y, z \rangle \ge 0$ với mọi $z \in K$, nên $y \in K^*$, và
$$ \langle y, b \rangle = \langle y, x \rangle - \langle y, y \rangle = 0 - \lVert y \rVert^2 < 0 . $$
Vậy $b \notin K^{**}$.
:::

::: lean prop:cvxs-bidual-cone
:::

Chẳng hạn, đối ngẫu của đối ngẫu của nón sinh bởi $(1, 0)$ và $(1, 1)$ lại là chính nón đó. Tổng quát, $K^{**}$ là bao đóng của nón lồi nhỏ nhất chứa $K$.

## Tách hai tập lồi

Chứng minh của @thm:cvxs-separation dùng một điểm và một tập đóng. Hai tập lồi đóng không giao nhau có thể đến gần nhau tùy ý, như miền $\{ (x, y) : x > 0 , \ xy \ge 1 \}$ và trục $x$, và khi đó không siêu phẳng nào tách chúng một cách ngặt. Nếu một trong hai tập, $K$, là compact và tập kia là $D$, điều này không thể xảy ra: khi đó $K - D$ đóng, và @thm:cvxs-separation áp dụng cho $0 \notin K - D$ cho một sự tách ngặt [@rockafellar1970, Corollary 11.4.2].

## Siêu phẳng tựa

Siêu phẳng tách của @thm:cvxs-separation dịch về phía tập khi $y$ dịch về phía tập. Ở giới hạn nó chạm tập tại một điểm biên.

::: definition def:cvxs-supporting-hyperplane (Siêu phẳng tựa)
Cho $C \subseteq \mathbb{R}^n$ và $x_0 \in \mathbb{R}^n$. Siêu phẳng $\{ x : \langle a, x \rangle = \langle a, x_0 \rangle \}$, với $a \ne 0$, là một **siêu phẳng tựa** của $C$ tại $x_0$ khi $\langle a, z \rangle \le \langle a, x_0 \rangle$ với mọi $z \in C$.
:::

::: lean def:cvxs-supporting-hyperplane
:::

Vậy $C$ nằm trong một trong hai nửa không gian đóng của siêu phẳng, và siêu phẳng đi qua $x_0$. Thường thì $x_0$ là một điểm biên của $C$. @fig:cvxs-supporting cho thấy tại một góc có thể có nhiều siêu phẳng tựa, còn tại một điểm trơn của biên chỉ có một, là tiếp tuyến.

::: figure fig:cvxs-supporting {fig=c4-cvxs-supporting width=0.7}
Hình tròn bán kính $\frac32$ bị cắt bởi nửa mặt phẳng $x \le 1$. Tại góc $(1, \frac{\sqrt5}{2})$ có nhiều đường thẳng tựa, và ba trong số đó được vẽ. Tại điểm $(-\frac32, 0)$, nơi biên trơn, tiếp tuyến $x = -\frac32$ là đường thẳng tựa duy nhất.
:::

::: theorem thm:cvxs-supporting (Định lý siêu phẳng tựa)
Cho $C \subseteq \mathbb{R}^n$ lồi, và cho $x_0$ là một điểm không phải điểm trong của $C$. Khi đó $C$ có một siêu phẳng tựa tại $x_0$. Nói riêng, một tập lồi có một siêu phẳng tựa tại mỗi điểm biên của nó.
:::

::: proof
Trước hết cho $C$ không có điểm trong. Khi đó $\operatorname{aff} C \ne \mathbb{R}^n$, vì nếu không $C$ chứa $n + 1$ điểm độc lập afin, và các điểm với trọng số dương trong bao của chúng tạo thành một tập mở bên trong $C$, như ở cuối @sec:cvxs-hulls. Vậy $\operatorname{aff} C$ nằm trong một siêu phẳng $\{ x : \langle a, x \rangle = \gamma \}$. Nếu $\langle a, x_0 \rangle \ge \gamma$, vectơ $a$ thỏa mãn, và nếu không thì $-a$ thỏa mãn.

Bây giờ cho $C$ có một điểm trong $c$. Trước hết ta chứng minh $x_0$ không là điểm trong của $\overline{C}$. Nếu nó là điểm trong, thì $w = x_0 + \varepsilon (x_0 - c) \in \overline{C}$ với một $\varepsilon > 0$ nào đó, và
$$ x_0 = \frac{1}{1 + \varepsilon} \, w + \frac{\varepsilon}{1 + \varepsilon} \, c $$
là một điểm của đoạn thẳng từ $c$ đến $w$, khác $w$. Theo @lem:cvxs-segment nó sẽ là một điểm trong của $C$. Vậy có các điểm $y_k \notin \overline{C}$ với $y_k \to x_0$. Bao đóng là đóng và lồi, và @thm:cvxs-separation cho $a_k \ne 0$ với $\langle a_k, z \rangle < \langle a_k, y_k \rangle$ với mọi $z \in \overline{C}$. Co giãn để $\lVert a_k \rVert = 1$. Theo @thm:bolzano-weierstrass-rn một dãy con của các $a_k$ hội tụ đến một $a$ nào đó với $\lVert a \rVert = 1$. Ở giới hạn, $\langle a, z \rangle \le \langle a, x_0 \rangle$ với mọi $z \in C$.
:::

::: lean thm:cvxs-supporting
:::

Một siêu phẳng tựa có thể chạm tập dọc theo cả một mặt, như một mặt của hình lập phương. Từ định lý siêu phẳng tựa ta có sự tách của hai tập lồi rời nhau bất kỳ, không ngặt và không cần điều kiện đóng nào.

::: proposition prop:cvxs-disjoint-separation (Tách hai tập lồi rời nhau) {lean="none: phát biểu dùng phần trong tương đối, còn Mathlib chỉ tách khi một tập là mở hoặc có điểm trong"}
Cho $C_1, C_2 \subseteq \mathbb{R}^n$ khác rỗng, lồi và rời nhau. Khi đó có $a \ne 0$ với
$$ \langle a, x_1 \rangle \le \langle a, x_2 \rangle \qquad \text{với mọi } x_1 \in C_1 , \ x_2 \in C_2 . $$
Vậy, với $\beta = \sup_{x_1 \in C_1} \langle a, x_1 \rangle$, siêu phẳng $\langle a, x \rangle = \beta$ tách $C_1$ và $C_2$.
:::

::: proof
Tập $C = C_1 - C_2$ lồi và không chứa 0, nên 0 không là điểm trong của $C$. Theo @thm:cvxs-supporting có $a \ne 0$ với $\langle a, z \rangle \le 0$ với mọi $z \in C$, tức là $\langle a, x_1 - x_2 \rangle \le 0$. Cận trên đúng $\beta$ hữu hạn, vì nó không quá $\langle a, x_2 \rangle$ với mọi $x_2 \in C_2$.
:::

Các nửa mặt phẳng mở $\{ y < 0 \}$ và $\{ y > 0 \}$ của $\mathbb{R}^2$ rời nhau và lồi. Trục $x$ tách chúng, và không đường thẳng nào tách chúng một cách ngặt.

::: check chk:cvxs-separation
1. Tìm một đường thẳng tách điểm $(3, 0)$ khỏi hình tròn đơn vị một cách ngặt, theo @thm:cvxs-separation.
2. Tìm mọi đường thẳng tựa của hình vuông $[0, 1]^2$ tại góc $(1, 1)$ và tại điểm $(1, \frac12)$.
3. Các tập $\{ (x, y) : y \ge x^2 \}$ và $\{ (x, y) : y \le -1 \}$ rời nhau. Tìm một đường thẳng tách chúng.
:::
