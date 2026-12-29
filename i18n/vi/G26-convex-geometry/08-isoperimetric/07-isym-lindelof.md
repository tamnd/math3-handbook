---
title: "Đa diện lồi có các pháp tuyến của mặt tối đa cho trước"
source: content/G26-convex-geometry/08-isoperimetric/07-isym-lindelof.md
source_hash: "564f1fb0"
translator: agent
reviewed_by: ""
---

Trong mọi vật thể lồi, hình cầu có diện tích mặt nhỏ nhất so với thể tích của nó. Một đa diện lồi không thể là một hình cầu, nên ta đặt một câu hỏi hẹp hơn. Cố định các pháp tuyến ngoài của các mặt tối đa. Trong các đa diện lồi có các pháp tuyến này, đa diện lồi nào có diện tích mặt nhỏ nhất so với thể tích của nó? Bảng trong @sec:isym-opening gợi ý câu trả lời: mỗi khối đa diện đều trong năm khối ở đó có một hình cầu nội tiếp, hình cầu này tiếp xúc với mọi mặt tối đa của khối, và $V = Sr/3$.

## Định lý Lindelöf

::: theorem thm:isym-lindelof (Định lý Lindelöf) {lean="none: Mathlib không có mặt tối đa của đa diện lồi và không có thể tích hỗn hợp"}
Cho $P \subseteq \mathbb{R}^n$ là một đa diện lồi có điểm trong, và cho $u_1, \dots, u_m$ là các pháp tuyến đơn vị ngoài của các mặt tối đa của nó. Đặt
$$ Q = \{ x \in \mathbb{R}^n : \langle x, u_i \rangle \le 1 \text{ với } i = 1, \dots, m \} . $$
Khi đó $Q$ là một đa diện lồi có điểm trong, các pháp tuyến của mặt tối đa của nó là $u_1, \dots, u_m$, và mỗi mặt tối đa $F(Q, u_i)$ tiếp xúc với $B$ tại $u_i$. Hơn nữa,
$$ S(P)^n \ge n^n \operatorname{vol}(Q) \operatorname{vol}(P)^{n-1} , $$ {#eq:isym-lindelof}
và dấu bằng xảy ra khi và chỉ khi $P = \lambda Q + x$ với một số $\lambda > 0$ và một vectơ $x$ nào đó.
:::

::: proof
Tập $Q$ chứa $B$, vì $\langle x, u_i \rangle \le |x|$. Tập này bị chặn. Thật vậy, nếu không thì có các điểm $x_k \in Q$ sao cho $|x_k| \to \infty$, và một điểm giới hạn $d$ của các vectơ đơn vị $x_k / |x_k|$ thỏa $\langle d, u_i \rangle \le \lim 1/|x_k| = 0$ với mọi $i$. Theo phần 1 của @thm:pltp-facets, $P$ là tập các điểm $x$ thỏa $\langle x, u_i \rangle \le h_P(u_i)$ với mọi $i$. Vậy nếu $x \in P$ thì $x + sd \in P$ với mọi $s \ge 0$, nên $P$ không bị chặn, và điều này sai. Giao của hữu hạn nửa không gian đóng, nếu bị chặn, là một đa diện lồi theo @thm:pltp-main.

Khi $j \ne i$, ta có $\langle u_i, u_j \rangle < 1$, vì $u_i$ và $u_j$ là hai vectơ đơn vị khác nhau. Vậy $u_i \in Q$, và $h_Q(u_i) = 1$. Gần $u_i$, các bất đẳng thức khác là ngặt, nên gần $u_i$ tập $Q$ trùng với nửa không gian $\langle x, u_i \rangle \le 1$. Do đó $F(Q, u_i)$ chứa một hình cầu tâm $u_i$ của siêu phẳng $\langle x, u_i \rangle = 1$. Vậy nó là một mặt tối đa, và nó tiếp xúc với $B$ tại $u_i$. Ngược lại, cho $F$ là một mặt tối đa bất kỳ của $Q$, với pháp tuyến ngoài $v$. Chọn một điểm $y$ của $F$ sao cho $F$ chứa một hình cầu $D$ tâm $y$ trong siêu phẳng của $F$. Vì $y \in \partial Q$, tại $y$ có một bất đẳng thức trở thành đẳng thức, chẳng hạn $\langle y, u_i \rangle = 1$. Khi đó $\langle x - y, u_i \rangle \le 0$ với mọi $x \in Q$. Áp dụng điều này cho $x \in D$, ta thấy $u_i$ phải trực giao với siêu phẳng của $F$. Áp dụng nó cho một điểm trong $x$ của $Q$, ta thấy $u_i = v$. Vậy các pháp tuyến của mặt tối đa của $Q$ là $u_1, \dots, u_m$, không hơn không kém.

Bây giờ @lem:mixv-first-variation, đẳng thức $h_Q(u_i) = 1$ và phần 1 của @prop:isym-surface-area cho
$$ n V(P[n-1], Q) = \sum_{i=1}^m h_Q(u_i) \, |F(P, u_i)|_{n-1} = \sum_{i=1}^m |F(P, u_i)|_{n-1} = S(P) . $$
Theo @thm:mixv-first với $K = P$ và $L = Q$, ta có $(S(P)/n)^n \ge \operatorname{vol}(P)^{n-1} \operatorname{vol}(Q)$, và dấu bằng xảy ra khi và chỉ khi $Q = \lambda P + x$, tức là $P = \lambda^{-1}(Q - x)$.
:::

Cận trong @eq:isym-lindelof chỉ phụ thuộc vào các pháp tuyến. Các đa diện lồi đạt cận này là các tập $c + \rho Q$. Đó là các đa diện lồi $\{x : \langle x - c, u_i \rangle \le \rho\}$, và mỗi mặt tối đa của một đa diện lồi như vậy tiếp xúc với hình cầu $c + \rho B$. Ngược lại, nếu một hình cầu $c + \rho B$ nằm trong $P$ và tiếp xúc với mọi mặt tối đa của $P$, thì $h_P(u_i) = \langle c, u_i \rangle + \rho$, và $P = c + \rho Q$ theo phần 1 của @thm:pltp-facets. Vậy xét các đa diện lồi có cùng các pháp tuyến của mặt tối đa và cùng thể tích với một đa diện lồi cho trước. Đa diện lồi cho trước có diện tích mặt nhỏ nhất trong số đó khi và chỉ khi nó chứa một hình cầu tiếp xúc với mọi mặt tối đa của nó. Khi $P = Q$, dấu bằng trong @eq:isym-lindelof cho $S(Q) = n \operatorname{vol}(Q)$. Khi $n = 3$, đây là công thức $V = Sr/3$ của @sec:isym-opening, trong đó $r = 1$.

L. Lindelöf đã chứng minh kết quả này cho các khối đa diện trong không gian. Ông chỉ ra rằng khối đa diện có thể tích lớn nhất, khi các hướng của các mặt và diện tích mặt đã cho trước, thì "nécessairement circonscrit à une sphère", tức là nó ngoại tiếp một mặt cầu [@lindelof1869, p. 153].

## Hình hộp và lăng trụ

::: example ex:isym-box (Hình hộp)
Một hình hộp trong $\mathbb{R}^n$ có các pháp tuyến của mặt tối đa là $\pm e_1, \dots, \pm e_n$. Ở đây $Q = [-1, 1]^n$ và $\operatorname{vol}(Q) = 2^n$. Vậy mọi hình hộp đều thỏa $S(P)^n \ge (2n)^n \operatorname{vol}(P)^{n-1}$, và chỉ các hình lập phương cho dấu bằng. Trong không gian, bất đẳng thức này là $S^3 \ge 216 V^2$. Với hình hộp có các cạnh $1$, $2$ và $3$, nó trở thành $22^3 = 10648 \ge 7776$.
:::

::: example ex:isym-prism (Lăng trụ có đáy tam giác)
Cho $P$ là lăng trụ đứng chiều cao $h$, có đáy là tam giác đều cạnh $a$. Các pháp tuyến của mặt tối đa của nó là $\pm e_3$ và ba vectơ đơn vị trong mặt phẳng $x_3 = 0$. Bán kính nội tiếp của tam giác là $\varrho = \frac{a}{2\sqrt3}$. Một hình cầu tiếp xúc với cả năm mặt tối đa khi và chỉ khi nó tiếp xúc với mặt trên và mặt dưới và bán kính của nó là $\varrho$, tức là khi $h = 2\varrho = \frac{a}{\sqrt3}$. Vậy trong các lăng trụ này có cùng một thể tích $V$ cho trước, lăng trụ tốt nhất có $h = \frac{a}{\sqrt3}$ và $V = \frac{\sqrt3}{4} a^2 h = \frac{a^3}{4}$. Chương trình của chúng tôi đã cực tiểu hóa $S$ theo $a$ và $h$ khi $V = 1$, và nó tìm được $a^3 = 4$ và $h / (2\varrho) = 1$ chính xác tới bảy chữ số. @fig:isym-prism cho thấy lăng trụ này.
:::

::: figure fig:isym-prism {fig=g26-isym-prism width=0.7}
Lăng trụ tốt nhất có đáy là tam giác đều, cùng với hình cầu nội tiếp của nó. Hình cầu tiếp xúc với mặt trên, mặt dưới và ba mặt bên, nên chiều cao bằng hai lần bán kính nội tiếp của tam giác.
:::

Lăng trụ tốt nhất không có diện tích mặt nhỏ nhất trong mọi đa diện lồi có năm mặt tối đa. Định lý chỉ so sánh các đa diện lồi có cùng năm pháp tuyến.

::: check chk:isym-lindelof

1. Tìm $Q$ và $\operatorname{vol}(Q)$ cho các pháp tuyến của mặt tối đa của một tứ diện đều trong không gian, và kiểm tra trường hợp dấu bằng xảy ra với tứ diện đều có cạnh $1$.
2. Tại sao trong @thm:isym-lindelof, $P$ phải có điểm trong?
3. Chứng minh rằng một tam giác trong mặt phẳng luôn đạt dấu bằng trong @eq:isym-lindelof.
:::
