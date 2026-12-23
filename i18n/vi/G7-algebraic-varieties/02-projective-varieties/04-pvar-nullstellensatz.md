---
title: "Nullstellensatz xạ ảnh"
source: content/G7-algebraic-varieties/02-projective-varieties/04-pvar-nullstellensatz.md
source_hash: "df2ebca9"
translator: agent
reviewed_by: ""
---

## Khi nào tập không điểm rỗng?

Trong không gian afin trên trường đóng đại số $k$, một hệ phương trình không có nghiệm chỉ khi iđêan chứa $1$. Trong $\mathbb{P}^1$ các dạng $x^2$ và $y^2$ không có không điểm chung, và $(x^2, y^2)$ không chứa $1$. Không điểm chung duy nhất của chúng trong không gian afin là gốc tọa độ, và nó không là điểm nào của $\mathbb{P}^1$. Định lý tiếp theo nói rằng đây là cách mới duy nhất để không có nghiệm.

::: theorem thm:pvar-nullstellensatz (Nullstellensatz xạ ảnh) {lean="none: Mathlib has the affine Nullstellensatz, but not the projective form with the irrelevant ideal and homogeneous ideals"}
Cho $J$ là một iđêan thuần nhất của $S = k[x_0, \dots, x_n]$, với $k$ đóng đại số.

1. $V(J) = \emptyset$ khi và chỉ khi $S_d \subseteq J$ với một $d \ge 0$ nào đó. Khi đó $S_e \subseteq J$ với mọi $e \ge d$.
2. Nếu $V(J) \ne \emptyset$ thì $I(V(J)) = \operatorname{rad}(J)$.
:::

::: proof
Nếu $J = S$ thì $V(J) = \emptyset$ và $S_0 \subseteq J$, nên cho $J \ne S$. Theo @prop:pvar-cone, $V_{\mathrm{aff}}(J) = C(V(J))$. Định lý không điểm mạnh (A7, @thm:nlst-strong) nói rằng iđêan của $V_{\mathrm{aff}}(J)$ trong $S$ là $\operatorname{rad}(J)$.

1. $V(J)$ rỗng khi và chỉ khi $V_{\mathrm{aff}}(J) = \{0\}$. Iđêan của điểm $0$ là $(x_0, \dots, x_n)$. Vậy nếu $V(J) = \emptyset$ thì $\operatorname{rad}(J) = (x_0, \dots, x_n)$, và có một $m \ge 1$ với $x_i^m \in J$ với mọi $i$. Cho $d = (n + 1)(m - 1) + 1$. Trong một đơn thức bậc $d$ một biến nào đó có số mũ ít nhất $m$, vì nếu không thì bậc nhiều nhất là $(n + 1)(m - 1)$. Vậy mọi đơn thức bậc $d$ nằm trong $J$, và $S_d \subseteq J$. Ngược lại cho $S_d \subseteq J$. Khi đó $x_i^d \in J$ với mọi $i$. Tại một không điểm chung mọi tọa độ bằng $0$, và đó không là điểm nào của $\mathbb{P}^n$. Nếu $S_d \subseteq J$ thì $J$ chứa mọi đơn thức bậc $d + 1$, vì mỗi đơn thức như vậy là một biến nhân với một đơn thức bậc $d$.
2. Cho $V(J) \ne \emptyset$. Theo @prop:pvar-cone, $I(V(J))$ là iđêan của đa tạp afin $C(V(J)) = V_{\mathrm{aff}}(J)$, tức là $\operatorname{rad}(J)$.
:::

Định lý này là **định lý không điểm xạ ảnh**, và ta cũng gọi nó là Nullstellensatz xạ ảnh. Iđêan $\mathfrak{m} = (x_0, \dots, x_n)$ có tập không điểm $\emptyset$, và không có đa tạp xạ ảnh $X$ nào có $I(X) = \mathfrak{m}$, vì $I(\emptyset) = S$. Vì lý do này một số sách gọi $\mathfrak{m}$ là *iđêan không thích hợp*.

::: corollary cor:pvar-dictionary (Đa tạp xạ ảnh và iđêan) {lean="none: Mathlib has the affine Nullstellensatz, but not the projective form with the irrelevant ideal, so the bijection with homogeneous radical ideals is not there"}
Các ánh xạ $X \mapsto I(X)$ và $J \mapsto V(J)$ là các song ánh ngược nhau giữa các đa tạp xạ ảnh trong $\mathbb{P}^n$ và các iđêan căn thuần nhất của $S$ khác $\mathfrak{m}$. Chúng đảo chiều các bao hàm, và các đa tạp bất khả quy tương ứng với các iđêan nguyên tố trong số này.
:::

::: proof
Ta biết $V(I(X)) = X$. Iđêan $I(X)$ là thuần nhất (@exr:pvar-ideal-homogeneous) và là iđêan căn, vì $f^m(a) = 0$ cho $f(a) = 0$. Nếu $I(X) = \mathfrak{m}$ thì $X = V(\mathfrak{m}) = \emptyset$ và $I(X) = S$, là một mâu thuẫn. Bây giờ cho $J \ne \mathfrak{m}$ là thuần nhất và là iđêan căn. Nếu $V(J) \ne \emptyset$ thì $I(V(J)) = J$ theo phần 2 của định lý. Nếu $V(J) = \emptyset$ thì $J$ chứa một lũy thừa của mỗi biến, nên $\mathfrak{m} \subseteq \operatorname{rad}(J) = J$. Vì $J \ne \mathfrak{m}$, ta được $J = S = I(\emptyset)$. Mệnh đề về các iđêan nguyên tố là một phần của @exr:pvar-irreducible-cone.
:::

Trường phải đóng đại số. Trên $\mathbb{R}$ dạng $x^2 + y^2 + z^2$ không có không điểm nào trong $\mathbb{P}^2(\mathbb{R})$, và các bội của nó không chứa mọi dạng của bất kỳ bậc nào. Trên $\mathbb{C}$ nó có nhiều không điểm, ví dụ $[1 : i : 0]$.

## Một đường thẳng và một siêu mặt

Đây là định lý cơ bản của đại số ở dạng xạ ảnh. Với các điểm ở vô cực nó không có ngoại lệ.

::: proposition prop:pvar-line-hypersurface (Đường thẳng gặp siêu mặt) {lean="none: Mathlib has no factorization of a binary form over an algebraically closed field into linear forms, nor the zeros of a form on a line of P^n"}
1. Một dạng khác không $F(s, t)$ bậc $d \ge 1$ theo hai biến trên $k$ là một tích của $d$ dạng tuyến tính. Vậy $F$ có ít nhất một và nhiều nhất $d$ không điểm trong $\mathbb{P}^1$, và có đúng $d$ không điểm khi ta đếm mỗi nhân tử tuyến tính.
2. Cho $F$ là một dạng bậc $d \ge 1$ trên $\mathbb{P}^n$, và cho $L$ là một đường thẳng trong $\mathbb{P}^n$. Khi đó $L \subseteq V(F)$, hoặc $L$ gặp $V(F)$ tại ít nhất một và nhiều nhất $d$ điểm.
:::

::: proof
1. Cho $t^e$ là lũy thừa cao nhất của $t$ là ước của $F$. Khi đó $F = t^eG$, trong đó $G$ có bậc $m = d - e$ và hệ số của $s^m$ trong $G$ là một $c \ne 0$ nào đó. Đa thức $G(s, 1)$ có bậc $m$, và nó phân tích thành $c(s - \beta_1) \cdots (s - \beta_m)$, vì $k$ đóng đại số. Theo @eq:pvar-scaling, $G(s, t) = t^mG(s/t, 1) = c(s - \beta_1t) \cdots (s - \beta_mt)$. Một dạng tuyến tính $\alpha s - \beta t \ne 0$ có một không điểm trong $\mathbb{P}^1$, là điểm $[\beta : \alpha]$.
2. Cho $L$ là đường thẳng đi qua $[a]$ và $[b]$, với các điểm $[sa + tb]$. Đa thức $F(sa + tb)$ là $0$ hoặc là một dạng bậc $d$ theo $s$ và $t$. Trong trường hợp thứ nhất $L \subseteq V(F)$. Trong trường hợp thứ hai hãy áp dụng phần 1.
:::

Một đường thẳng và một đường conic không chứa nó gặp nhau tại hai điểm, hoặc tại một điểm được đếm hai lần. Trong mặt phẳng afin thực chúng cũng có thể không gặp nhau, vì hai lý do. Các điểm có thể có các tọa độ ngoài $\mathbb{R}$, hoặc chúng có thể nằm ở vô cực. Đường thẳng $x = 1$ gặp parabol $y = x^2$ tại một điểm afin $(1, 1)$. Thay $x = z$ vào $x^2 = yz$ và ta được $z(z - y) = 0$: điểm thứ hai là $[0 : 1 : 0]$.

Chứng minh của phần thứ hai cũng cho một quy tắc mà ta hay dùng: một dạng bậc $d$ có nhiều hơn $d$ không điểm trên một đường thẳng thì triệt tiêu trên cả đường thẳng. Với quy tắc này trường không cần đóng đại số, vì một dạng khác không theo hai biến có bậc $d$ có nhiều nhất $d$ không điểm trên mọi trường. Để thấy điều này, hãy chuyển sang một trường đóng đại số chứa trường đó. Ở đó các điểm khác nhau vẫn khác nhau.

::: check chk:pvar-nullstellensatz
1. Tìm $d$ nhỏ nhất sao cho $(x^3, y^2)$ chứa mọi dạng bậc $d$ trong $k[x, y]$.
2. Iđêan của đa tạp xạ ảnh $V(x^2y, \, xy^2)$ trong $\mathbb{P}^1$ là gì?
3. Đường thẳng $y = 0$ và đường cong $y^2z = x^3 - xz^2$ của @fig:pvar-cone: chúng gặp nhau tại những điểm nào?
:::
