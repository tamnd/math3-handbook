---
title: Mở rộng siêu việt thuần túy và định lý Lüroth
source: content/A5-galois-theory/11-algebraic-closure/06-aclo-luroth.md
source_hash: "6830a207"
translator: agent
reviewed_by: ""
---

Các mở rộng đơn giản nhất có bậc siêu việt $n$ là các trường hàm hữu tỉ $K(t_1, \dots, t_n)$. Mục này hỏi những trường con nào của $K(t)$ lại trông giống $K(t)$. Định lý Lüroth nói rằng tất cả đều như vậy, trừ chính $K$. Đường tròn cho ví dụ cổ điển.

## Mở rộng siêu việt thuần túy

::: definition def:aclo-pure (Mở rộng siêu việt thuần túy)
Một mở rộng $L/K$ là một **mở rộng siêu việt thuần túy** khi $L = K(B)$ với một tập $B$ độc lập đại số trên $K$.
:::

Khi đó $B$ là một cơ sở siêu việt, và $L$ đẳng cấu với trường các hàm hữu tỉ theo các biến $x_b$, $b \in B$. Theo @thm:aclo-degree-invariant, mọi mở rộng $L/K$ là một mở rộng đại số của một mở rộng siêu việt thuần túy, $K \subseteq K(B) \subseteq L$, như trong @fig:aclo-tower. Trường $K(B)$ phụ thuộc vào cách chọn $B$. Trong $\mathbb{Q}(x)$, cả $\mathbb{Q}(x)$ lẫn $\mathbb{Q}(x^2)$ đều siêu việt thuần túy trên $\mathbb{Q}$, và $\mathbb{Q}(x)$ đại số bậc 2 trên trường thứ hai.

Bậc của $K(t)$ trên trường con sinh bởi một hàm hữu tỉ rất dễ tính.

::: lemma lem:aclo-rational-degree (Bậc của một hàm hữu tỉ)
Cho $t$ siêu việt trên $K$, và cho $u = f(t)/g(t)$ với $f, g \in K[t]$ nguyên tố cùng nhau và $u \notin K$. Khi đó $u$ siêu việt trên $K$, và
$$ [K(t) : K(u)] = \max(\deg f, \deg g) . $$
Đa thức tối tiểu của $t$ trên $K(u)$ là $f(X) - u\,g(X)$, chia cho hệ số cao nhất của nó.
:::

::: proof
Đặt $m = \max(\deg f, \deg g)$ và $F(X) = f(X) - u\,g(X)$. Khi đó $F(t) = 0$. Hệ số của $X^m$ trong $F$ là $a - ub$, trong đó $a$ và $b$ là các hệ số của $X^m$ trong $f$ và $g$, không đồng thời bằng 0. Nó khác 0, vì $u \notin K$. Vậy $F$ có bậc $m \geq 1$, và $t$ đại số trên $K(u)$. Nếu $u$ đại số trên $K$ thì $t$ cũng vậy, theo @thm:fext-algebraic-tower. Vậy $u$ siêu việt, và $K[u]$ là một vành đa thức.

Còn phải chỉ ra rằng $F$ bất khả quy trên $K(u)$. Xem $F$ như một phần tử của $K[u][X] = K[X][u]$. Là một đa thức theo $u$ trên $K[X]$, nó bằng $f(X) - g(X)\,u$, có bậc 1, và các hệ số $f$ và $g$ của nó nguyên tố cùng nhau. Một phân tích trong $K[X][u]$ có một nhân tử bậc 0 theo $u$, là một đa thức $h(X)$ chia hết cả $f$ lẫn $g$. Vậy $h$ là một hằng số, và $F$ bất khả quy trong $K[u][X]$. Nó nguyên bản trên $K[u]$, vì một nhân tử chung của các hệ số của nó sẽ là một nhân tử bậc 0 theo $X$. Theo @prop:pring-irreducible-over-fraction-field, $F$ bất khả quy trong $K(u)[X]$.
:::

Vậy $[\mathbb{Q}(t) : \mathbb{Q}(t^2)] = 2$, với đa thức tối tiểu $X^2 - t^2$. Và $[\mathbb{Q}(t) : \mathbb{Q}(t + 1/t)] = 2$, vì $t + 1/t = (t^2 + 1)/t$, với đa thức tối tiểu $X^2 - (t + 1/t)X + 1$. Nói riêng, $K(u) = K(t)$ đúng khi $u = (at + b)/(ct + d)$ với $ad - bc \neq 0$.

## Định lý Lüroth

Kết quả tiếp theo là **định lý Lüroth**, được Lüroth chứng minh năm 1876 [@luroth1876]. Nó mô tả mọi trường nằm giữa $K$ và $K(t)$.

::: theorem thm:aclo-luroth (Định lý Lüroth)
Cho $t$ siêu việt trên $K$, và cho $M$ là một trường với $K \subsetneq M \subseteq K(t)$. Khi đó $M = K(u)$ với một $u \in M$ nào đó. Vậy $M$ siêu việt thuần túy có bậc siêu việt 1 trên $K$.
:::

Chứng minh tìm $u$ trong số các hệ số của đa thức tối tiểu của $t$ trên $M$. Nó gồm năm bước.

::: proof
**Bước 1: $K(t)/M$ hữu hạn.** Lấy $v \in M \setminus K$. Theo @lem:aclo-rational-degree, $[K(t) : K(v)]$ hữu hạn, và $K(v) \subseteq M$. Vậy $n = [K(t) : M]$ hữu hạn. Cho
$$ P(X) = X^n + a_{n-1}X^{n-1} + \dots + a_0 \in M[X] $$
là đa thức tối tiểu của $t$ trên $M$.

**Bước 2: chọn $u$.** Có một $a_j$ không nằm trong $K$, vì nếu không thì $t$ sẽ đại số trên $K$. Đặt $u = a_j$, và viết $u = f(t)/g(t)$ với $f, g \in K[t]$ nguyên tố cùng nhau. Đặt $m = \max(\deg f, \deg g)$. Khi đó $K(u) \subseteq M$, nên theo @lem:aclo-rational-degree và công thức tháp, $m = [K(t) : K(u)] \geq [K(t) : M] = n$.

**Bước 3: khử mẫu.** Nhân $P$ với một đa thức $c(t) \in K[t]$ để $Q(t, X) = c(t)P(X)$ nằm trong $K[t][X]$ và nguyên bản trong đó. Hệ số của $X^n$ trong $Q$ là $c(t)$, và hệ số của $X^j$ là $c(t)f(t)/g(t)$, cả hai đều là đa thức theo $t$. Vì $f$ và $g$ nguyên tố cùng nhau, $g$ chia hết $c$. Vậy bậc của $Q$ theo $t$ ít nhất là $\deg c \geq \deg g$, và ít nhất là $\deg c - \deg g + \deg f \geq \deg f$. Tức là $\deg_t Q \geq m$.

**Bước 4: một đa thức hai biến.** Đặt
$$ G(t, X) = f(X)g(t) - f(t)g(X) = g(t)\big(f(X) - u\,g(X)\big) . $$
Đa thức $f(X) - u\,g(X) \in M[X]$ có nghiệm $t$, nên $P$ chia hết nó trong $M[X]$. Do đó $Q$ chia hết $G = g(t)\bigl(f(X) - u\,g(X)\bigr)$ trong $K(t)[X]$. Theo @lem:pring-divides-primitive trên vành $K[t]$, $G = QR$ với $R \in K[t][X]$. Bậc của $G$ theo $t$ không quá $m$, và $\deg_t Q \geq m$, nên $R$ không chứa $t$: $R \in K[X]$.

**Bước 5: so sánh bậc theo $X$.** Giả sử $R$ có một nghiệm $\alpha$ trong một bao đóng đại số $\overline{K}$. Khi đó $G(t, \alpha) = f(\alpha)g(t) - f(t)g(\alpha) = 0$. Nếu $g(\alpha) \neq 0$ thì $u = f(t)/g(t) = f(\alpha)/g(\alpha)$ là một hằng số, trái với $u \notin K$. Nếu $g(\alpha) = 0$ thì $f(\alpha) = 0$ nữa, trái với $\gcd(f, g) = 1$. Vậy $R$ là một hằng số khác không, và $G$ và $Q$ có cùng bậc theo $X$. Bậc của $G$ theo $X$ là $m$, theo phép tính trong chứng minh của @lem:aclo-rational-degree, và bậc của $Q$ theo $X$ là $n$. Vậy $m = n$, và $[K(t) : K(u)] = [K(t) : M]$. Vì $K(u) \subseteq M$, công thức tháp cho $M = K(u)$.
:::

::: example ex:aclo-luroth (Phần tử sinh của các trường con của Q(t))
1. $M = \mathbb{Q}(t^2, t^3)$ chứa $t = t^3/t^2$, nên $M = \mathbb{Q}(t)$.
2. $M = \mathbb{Q}(t^4, t^6)$ chứa $t^2 = t^6/t^4$, và $t^4$ và $t^6$ là các lũy thừa của $t^2$. Vậy $M = \mathbb{Q}(t^2)$, có chỉ số 2 trong $\mathbb{Q}(t)$.
3. $M = \mathbb{Q}(t + 1/t, t^2 + 1/t^2)$ bằng $\mathbb{Q}(t + 1/t)$, vì $t^2 + 1/t^2 = (t + 1/t)^2 - 2$. Chứng minh tìm ra phần tử sinh như một hệ số: đa thức tối tiểu của $t$ trên $M$ là $X^2 - (t + 1/t)X + 1$.
4. Trường $M$ các hàm hữu tỉ với $h(t) = h(-t)$ có $[\mathbb{Q}(t) : M] = 2$, vì $t \mapsto -t$ là một tự đẳng cấu cấp 2 với trường cố định $M$ (@thm:ftgt-artin). Đa thức tối tiểu của $t$ trên $M$ là $X^2 - t^2$, nên $M = \mathbb{Q}(t^2)$.
:::

Trên $\mathbb{C}$, định lý mở rộng được cho hai biến. Mọi trường nằm giữa $\mathbb{C}$ và $\mathbb{C}(s, t)$ có bậc siêu việt 2 và có $\mathbb{C}(s, t)$ hữu hạn trên nó lại là siêu việt thuần túy. Đây là định lý Castelnuovo, và nó khó hơn nhiều. Nó có thể sai trên các trường đặc số $p$. Với ba biến, nó sai ngay cả trên $\mathbb{C}$: có những trường nằm giữa $\mathbb{C}$ và $\mathbb{C}(s, t, r)$ có bậc siêu việt 3 nhưng không siêu việt thuần túy.

## Tham số hóa đường tròn

Một đường cong cho bởi một phương trình đa thức $h(x, y) = 0$ có một trường hàm, là trường các thương của $K[x, y]/(h)$ khi $h$ bất khả quy. Với đường tròn $x^2 + y^2 = 1$, đó là $K(x, y)$ với $x$ siêu việt và $y^2 = 1 - x^2$, có bậc siêu việt 1. Định lý Lüroth gợi ra câu hỏi trường đó có siêu việt thuần túy hay không. Với đường tròn thì có, và phần tử sinh đến từ hình học.

::: proposition prop:aclo-circle (Đường tròn là hữu tỉ)
Cho $K$ là một trường có đặc số khác 2, và cho $K(x, y)$ là trường hàm của đường tròn $x^2 + y^2 = 1$. Đặt $t = y/(1 + x)$. Khi đó $K(x, y) = K(t)$, $t$ siêu việt trên $K$, và
$$ x = \frac{1 - t^2}{1 + t^2} , \qquad y = \frac{2t}{1 + t^2} . $$
:::

::: proof
Phần tử $t$ nằm trong $K(x, y)$; lưu ý $1 + x \neq 0$, vì $x$ siêu việt. Từ $y = t(1 + x)$ và $y^2 = 1 - x^2 = (1 - x)(1 + x)$, ta được $t^2(1 + x)^2 = (1 - x)(1 + x)$, và chia cho $1 + x$ thì được $t^2(1 + x) = 1 - x$. Vậy $x(1 + t^2) = 1 - t^2$. Nếu $1 + t^2$ bằng 0 thì vế trái bằng 0 còn vế phải bằng $1 - t^2 = 2 \neq 0$. Vậy $1 + t^2 \neq 0$, và $x = (1 - t^2)/(1 + t^2)$, rồi $y = t(1 + x) = 2t/(1 + t^2)$. Vậy $x, y \in K(t)$, và $K(x, y) = K(t)$. Trường này có bậc siêu việt 1, nên $t$ siêu việt.
:::

@fig:aclo-circle cho thấy ba đường thẳng như vậy và các điểm hữu tỉ mà chúng cho.

::: figure fig:aclo-circle {fig=a5-aclo-circle width=0.8}
Đường thẳng đi qua $(-1, 0)$ với hệ số góc $t$ cắt đường tròn $x^2 + y^2 = 1$ tại thêm một điểm nữa, $((1 - t^2)/(1 + t^2), 2t/(1 + t^2))$. Các đường thẳng với $t = 1/2$, $2/3$ và $3/4$ cho các điểm hữu tỉ $(3/5, 4/5)$, $(5/13, 12/13)$ và $(7/25, 24/25)$.
:::

Về mặt hình học, $t$ là hệ số góc của đường thẳng đi qua $(-1, 0)$ và $(x, y)$, như trong @fig:aclo-circle. Một hệ số góc hữu tỉ cho một điểm hữu tỉ, và một điểm hữu tỉ khác $(-1, 0)$ cho một hệ số góc hữu tỉ. Khử mẫu, $t = q/p$ cho bộ ba Pythagore $(p^2 - q^2, 2pq, p^2 + q^2)$. Với $t = 2/3$, đó là $(5, 12, 13)$.

Mặt nón $x^2 + y^2 = z^2$ hữu tỉ theo cùng cách đó, với bậc siêu việt 2 (@exr:aclo-cone). Đường cong $y^2 = x^3 - x$ thì không: trường hàm của nó có bậc siêu việt 1 nhưng không siêu việt thuần túy. Những đường cong như vậy là các đường cong elliptic của T4.

::: check chk:aclo-luroth
1. Tính $[\mathbb{Q}(t) : \mathbb{Q}(u)]$ với $u = t^3/(t + 1)$ và với $u = (2t + 1)/(t - 3)$.
2. Tìm $u$ với $\mathbb{Q}(t^6, t^4 + t^2) = \mathbb{Q}(u)$.
3. Tìm điểm của đường tròn ứng với $t = 1/3$, và bộ ba Pythagore mà nó cho.
:::
