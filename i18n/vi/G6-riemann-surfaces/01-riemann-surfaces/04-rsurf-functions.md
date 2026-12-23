---
title: Hàm trên một mặt Riemann
source: content/G6-riemann-surfaces/01-riemann-surfaces/04-rsurf-functions.md
source_hash: "e798a091"
translator: agent
reviewed_by: ""
---

Một bản đồ biến một hàm trên một mảnh của mặt Riemann thành một hàm trên một tập mở của $\mathbb{C}$. Khi đó một tính chất được bảo toàn qua các ánh xạ chuyển chỉnh hình có thể đọc trong bất kỳ bản đồ nào. Mục này chuyển các hàm chỉnh hình và phân hình, định lý đồng nhất và nguyên lý cực đại sang mặt Riemann, và tìm mọi hàm phân hình trên $\mathbb{P}^1$ và trên một hình xuyến.

## Hàm chỉnh hình và hàm phân hình

::: definition def:rsurf-meromorphic (Hàm chỉnh hình và hàm phân hình)
Cho $X$ là một mặt Riemann và $W \subseteq X$ là một tập mở. Một hàm $f \colon W \to \mathbb{C}$ là *chỉnh hình* nếu $f \circ \varphi^{-1}$ chỉnh hình trên $\varphi(U \cap W)$ với mỗi bản đồ $\varphi \colon U \to V$ của $X$. Cho $P \subseteq X$ là một tập không có điểm giới hạn trong $X$. Một **hàm phân hình trên mặt Riemann** $X$ là một hàm chỉnh hình $f$ trên $X \setminus P$ sao cho $f \circ \varphi^{-1}$ có một cực điểm tại $\varphi(p)$ với mỗi $p \in P$ và mỗi bản đồ $\varphi$ tại $p$. Các điểm của $P$ là các cực điểm của $f$.
:::

::: lean def:rsurf-meromorphic
:::

Chỉ cần kiểm tra các bản đồ của một tập bản đồ. Nếu $\psi$ là một bản đồ khác thì $f \circ \psi^{-1} = (f \circ \varphi^{-1}) \circ (\varphi \circ \psi^{-1})$ gần mỗi điểm, và ánh xạ chuyển là chỉnh hình. Cũng vì lý do đó, một cực điểm trong một bản đồ là cực điểm trong mọi bản đồ. Một hàm $f$ là phân hình khi và chỉ khi mỗi điểm có một bản đồ trong đó $f$ là một [[meromorphic-function|hàm phân hình]] theo nghĩa của N5 (@def:laur-meromorphic). Cực điểm là một điểm mà tại đó $|f(x)| \to \infty$ khi $x \to p$, theo @thm:laur-pole-order.

Cho $f$ phân hình gần $p$, và cho $z$ là một bản đồ có tâm tại $p$. Khi đó $f$ có một chuỗi Laurent $f = \sum_{n \ge m} c_n z^n$ gần $p$, với $c_m \neq 0$ trừ khi $f$ bằng $0$ gần $p$. Cấp của $f$ tại $p$ là
$$ \operatorname{ord}_p f = m , $$ {#eq:rsurf-order}
với $\operatorname{ord}_p 0 = \infty$. Nếu $m > 0$ thì $f$ có một không điểm cấp $m$ tại $p$ (@def:cif-order-of-zero). Nếu $m < 0$ thì nó có một cực điểm cấp $-m$ (@def:laur-order). Cấp không phụ thuộc vào bản đồ. Cho $w$ là một bản đồ thứ hai có tâm tại $p$, với $z = h(w)$ gần $p$. Khi đó $h(0) = 0$ và $h'(0) \neq 0$, nên $h(w) = w k(w)$ với $k(0) \neq 0$. Viết $f = z^m g(z)$ với $g(0) \neq 0$. Trong bản đồ $w$ ta có $f = w^m k(w)^m g(h(w))$, và hai nhân tử cuối không triệt tiêu tại $0$. Vậy cấp trong bản đồ $w$ cũng là $m$. Với hai hàm, $\operatorname{ord}_p (fg) = \operatorname{ord}_p f + \operatorname{ord}_p g$, vì các số hạng đầu nhân với nhau.

## Định lý đồng nhất và nguyên lý cực đại

::: proposition prop:rsurf-identity (Định lý đồng nhất)
Cho $X$ là một mặt Riemann, và cho $f$ và $g$ chỉnh hình trên $X$. Nếu $f = g$ trên một tập $E \subseteq X$ có một điểm giới hạn trong $X$, thì $f = g$ trên $X$.
:::

::: proof
Gọi $A$ là tập các điểm $x \in X$ sao cho $f = g$ trên một lân cận của $x$. Theo định nghĩa, tập này mở. Cho $a$ là một điểm giới hạn của $E$, và lấy một bản đồ $\varphi \colon U \to D$ tại $a$ lên một đĩa. Các hàm $f \circ \varphi^{-1}$ và $g \circ \varphi^{-1}$ trùng nhau trên $\varphi(E \cap U)$, tập này có điểm giới hạn $\varphi(a)$. Vậy theo @thm:cif-identity chúng trùng nhau trên $D$, và $a \in A$. Cho $x$ nằm trong bao đóng của $A$, và lấy một bản đồ $\psi \colon U' \to D'$ tại $x$ lên một đĩa. Tập $A \cap U'$ mở và khác rỗng, nên hai hàm trùng nhau trên một tập mở của $D'$, và chúng trùng nhau trên toàn $D'$ theo @thm:cif-identity. Vậy $x \in A$, và $A$ đóng. Vì $X$ liên thông và $A$ khác rỗng nên $A = X$.
:::

::: lean prop:rsurf-identity
:::

Vậy các không điểm của một hàm chỉnh hình khác $0$ không có điểm giới hạn trong $X$. Điều đó cũng đúng cho một hàm phân hình, khi áp dụng trên $X$ bỏ đi các cực điểm, một tập liên thông vì các cực điểm là cô lập. Vậy nếu $f$ phân hình và khác $0$ thì $1/f$ phân hình, với các cực điểm tại các không điểm của $f$. Các hàm phân hình trên $X$ lập thành một trường, chứa các hàm chỉnh hình.

::: theorem thm:rsurf-compact-constant (Hàm chỉnh hình trên một mặt compact)
Cho $X$ là một mặt Riemann compact. Mỗi hàm chỉnh hình trên $X$ đều là hằng.
:::

::: proof
Cho $f$ chỉnh hình trên $X$. Hàm liên tục $|f|$ đạt cực đại trên không gian compact $X$, tại một điểm $p$. Lấy một bản đồ $\varphi \colon U \to D$ tại $p$ lên một đĩa. Khi đó $|f \circ \varphi^{-1}|$ đạt cực đại tại $\varphi(p)$, nên theo [[maximum-modulus-principle|nguyên lý môđun cực đại]] (@thm:cif-maximum-modulus) hàm $f \circ \varphi^{-1}$ là hằng trên $D$. Vậy $f = f(p)$ trên tập mở $U$, và $f = f(p)$ trên $X$ theo @prop:rsurf-identity.
:::

::: lean thm:rsurf-compact-constant
:::

Một hàm phân hình trên một mặt compact $X$ chỉ có hữu hạn cực điểm, vì một tập không có điểm giới hạn trong một không gian compact là hữu hạn. Theo @thm:rsurf-compact-constant, một hàm phân hình không có cực điểm là hằng. Vậy hai hàm phân hình có cùng các cực điểm và cùng các phần chính trong những bản đồ nào đó thì sai khác nhau một hằng số. Câu hỏi liệu một mặt compact có hàm phân hình khác hằng nào hay không là một câu hỏi khó. Phần II trả lời câu hỏi đó.

## Mặt cầu và các hình xuyến

::: proposition prop:rsurf-sphere-functions (Hàm phân hình trên mặt cầu) {lean="none: Mathlib không xem mặt cầu Riemann là một đa tạp phức"}
Các hàm phân hình trên $\mathbb{P}^1$ là các hàm hữu tỉ. Nếu $f = p/q$ với các đa thức $p \ne 0$ và $q$ không có không điểm chung, thì
$$ \operatorname{ord}_\infty f = \deg q - \deg p , \qquad \sum_{x \in \mathbb{P}^1} \operatorname{ord}_x f = 0 . $$ {#eq:rsurf-sphere-orders}
:::

::: proof
Cho $f$ phân hình trên $\mathbb{P}^1$. Số cực điểm của nó hữu hạn, nên $f$ chỉnh hình trên $|z| > R$ với một $R$ nào đó. Trong bản đồ $w = 1/z$ tại $\infty$, hàm là $f(1/w)$, có một điểm kỳ dị bỏ được hoặc một cực điểm tại $0$. Vậy $f$ phân hình trên mặt phẳng mở rộng theo nghĩa của N5, và nó là hàm hữu tỉ theo @thm:laur-rational. Ngược lại, một hàm hữu tỉ phân hình trên $\mathbb{C}$, và $f(1/w)$ là một hàm hữu tỉ của $w$. Với $f = p/q$,
$$ f(1/w) = \frac{p(1/w)}{q(1/w)} = w^{\deg q - \deg p} \, \frac{w^{\deg p} p(1/w)}{w^{\deg q} q(1/w)} , $$
và thương cuối cùng có giá trị $a/b \ne 0$ tại $w = 0$, với $a$ và $b$ là các hệ số cao nhất của $p$ và của $q$. Điều này cho $\operatorname{ord}_\infty f$. Trong $\mathbb{C}$ các không điểm của $p$ có tổng các cấp bằng $\deg p$, và các cực điểm của $f$, tức các không điểm của $q$, có tổng các cấp bằng $\deg q$. Vậy tổng các cấp trong $\mathbb{C}$ là $\deg p - \deg q$, và tổng trên $\mathbb{P}^1$ là $0$.
:::

Ví dụ, $f(z) = z^2/(z - 1)$ có một không điểm kép tại $0$, một cực điểm đơn tại $1$ và một cực điểm đơn tại $\infty$. Tổng các cấp là $2 - 1 - 1 = 0$.

Trên một hình xuyến $X = \mathbb{C}/\Lambda$, ánh xạ thương $\pi$ là ánh xạ ngược của một bản đồ trên mỗi đĩa $D(a, \varepsilon)$ của @ex:rsurf-torus. Vậy $f \mapsto f \circ \pi$ biến các hàm phân hình trên $X$ thành các hàm phân hình $g$ trên $\mathbb{C}$ thỏa $g(z + \omega) = g(z)$ với mọi $\omega \in \Lambda$. Đó là các [[elliptic-function|hàm eliptic]] của @def:ell-elliptic-function. Ngược lại, một hàm eliptic $g$ cho hàm $f([z]) = g(z)$ trên $X$, mà trong mỗi bản đồ $\varphi_a$ chính là $g$. Ví dụ, hàm Weierstrass $\wp$ của N5 cho một hàm phân hình trên $X$ với một cực điểm duy nhất, cấp $2$, tại điểm $[0]$. Theo @thm:rsurf-compact-constant, một hàm eliptic chỉnh hình là hằng, đó là định lý thứ nhất của Liouville về hàm eliptic.

::: check chk:rsurf-functions
1. Tìm cấp của $f(z) = (z^2 + 1)/z$ tại mỗi điểm của $\mathbb{P}^1$, và kiểm tra @eq:rsurf-sphere-orders.
2. Cho $f$ chỉnh hình trên $\mathbb{C}/\Lambda$ bỏ đi một điểm $p$, với một cực điểm cấp $1$ tại $p$. Lấy tích phân của $f \circ \pi$ quanh một hình bình hành của $\Lambda$ có các cạnh không đi qua cực điểm, và chứng tỏ rằng không có hàm $f$ nào như vậy.
3. Chứng tỏ rằng một hàm chỉnh hình trên đĩa đơn vị không nhất thiết là hằng, và chỉ ra giả thiết nào của @thm:rsurf-compact-constant không thỏa.
:::
