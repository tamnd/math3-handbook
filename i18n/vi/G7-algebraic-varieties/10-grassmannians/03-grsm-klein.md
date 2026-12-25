---
title: "Mặt bậc hai Klein"
source: content/G7-algebraic-varieties/10-grassmannians/03-grsm-klein.md
source_hash: "c1b010d5"
translator: agent
reviewed_by: ""
---

Với các đường thẳng trong $\mathbb{P}^3$ có sáu tọa độ và một phương trình. Vậy hình học của các đường thẳng trong không gian là hình học của các điểm trên một mặt bậc hai trong $\mathbb{P}^5$.

## Khi nào hai đường thẳng cắt nhau?

Cho $L$ là đường thẳng đi qua $[u]$ và $[v]$, và cho $L'$ là đường thẳng đi qua $[u']$ và $[v']$. Chúng có một điểm chung đúng khi bốn vectơ trong $k^4$ phụ thuộc tuyến tính. Vậy ta khai triển định thức có các hàng $u, v, u', v'$ theo hai hàng đầu của nó. Với các tọa độ Plücker $p$ của $L$ và $p'$ của $L'$ ta được
$$ \det(u, v, u', v') = p_{01}p'_{23} - p_{02}p'_{13} + p_{03}p'_{12} + p_{12}p'_{03} - p_{13}p'_{02} + p_{23}p'_{01} . $$ {#eq:grsm-bilinear}
Ta viết $B(p, p')$ cho vế phải, với hai vectơ bất kỳ $p, p' \in k^6$. Gọi $Q(p) = p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12}$ là dạng của hệ thức Plücker. Hai dạng này liên hệ với nhau bởi
$$ B(p, p') = Q(p + p') - Q(p) - Q(p') , \qquad B(p, p) = 2Q(p) . $$ {#eq:grsm-polar}
Vậy $B$ là dạng song tuyến tính đối xứng ứng với $Q$. Nếu đặc số là $2$ thì $B(p, p) = 0$ với mọi $p$. Vì lý do này ta không chia cho $2$, và ta giữ $Q$ và $B$ tách riêng.

::: proposition prop:grsm-klein (Mặt bậc hai Klein) {lean="none: thư viện này chỉ có một bao hàm thức của phần 1, chưa có đẳng thức và các phần khác"}
1. Ta có $\mathrm{Gr}(2, 4) = V(Q) \subset \mathbb{P}^5$, và $V(Q)$ là một siêu mặt trơn có số chiều $4$, trong mọi đặc số.
2. Hai đường thẳng $L$ và $L'$ trong $\mathbb{P}^3$ với các tọa độ Plücker $p$ và $p'$ cắt nhau hoặc bằng nhau khi và chỉ khi $B(p, p') = 0$.
3. Với một điểm $a$ và một mặt phẳng $h$ của $\mathbb{P}^3$, gọi $\Pi_a$ là tập các đường thẳng đi qua $a$ và $\Pi_h$ là tập các đường thẳng trong $h$. Các tập này là những mặt phẳng trong $\mathbb{P}^5$ nằm trong $V(Q)$, và mọi mặt phẳng nằm trong $V(Q)$ là một trong số chúng.
:::

Siêu mặt $V(Q)$ là **mặt bậc hai Klein**. Chứng minh của phần 3 cũng cho thấy những đường thẳng nào của $\mathbb{P}^5$ nằm trong nó. Với một điểm $a$ trong một mặt phẳng $h$, *chùm* $(a, h)$ là tập $\Pi_a \cap \Pi_h$ các đường thẳng đi qua $a$ trong $h$. Trong @fig:grsm-klein có vẽ một chùm, và trong @fig:grsm-planes có vẽ hai loại mặt phẳng.

::: figure fig:grsm-klein {fig=g7-grsm-klein width=0.92}
Các điểm của mặt bậc hai Klein, được vẽ như một mặt ở bên trái, là các đường thẳng của không gian ở bên phải. Các điểm $p$ và $q$ nằm trên một đường thẳng bên trong mặt bậc hai, nên các đường thẳng $p$ và $q$ của không gian cắt nhau. Các điểm của đoạn thẳng nối chúng là các đường thẳng của một chùm. Các điểm $p$ và $r$ không được nối với nhau bên trong mặt bậc hai, và hai đường thẳng chéo nhau. Một hình thật của mặt bậc hai này sẽ có số chiều $4$; hình vẽ thay nó bằng một mặt.
:::

::: proof
1. Phương trình là @thm:grsm-embedding. Các đạo hàm riêng của $Q$ là sáu tọa độ, sai khác dấu và thứ tự, chẳng hạn $\partial Q/\partial p_{02} = -p_{13}$. Chúng không có không điểm chung trong $\mathbb{P}^5$. Vậy $Q$ là một dạng trơn, và $V(Q)$ là một đa tạp trơn có số chiều thuần $4$ (@prop:tspc-smooth-form).
2. Đây là @eq:grsm-bilinear: định thức bằng $0$ đúng khi hai mặt phẳng $\langle u, v \rangle$ và $\langle u', v' \rangle$ của $k^4$ có một vectơ chung khác $0$.
3. *Chúng là các mặt phẳng.* Cho $a = [w]$. Ánh xạ tuyến tính $k^4 \to \Lambda^2 k^4$, $x \mapsto w \wedge x$, có hạt nhân $\langle w \rangle$, nên ảnh của nó có số chiều $3$. Các điểm của ảnh là các đường thẳng đi qua $a$. Với $h = \mathbb{P}(H)$ mà $\dim H = 3$, không gian $\Lambda^2 H$ có số chiều $3$, và mọi vectơ của nó đều khả phân theo @thm:wedge-decomposable. Vậy các điểm của nó là các đường thẳng trong $h$.

   *Không có mặt phẳng nào khác.* Cho $E \subset V(Q)$ là một mặt phẳng, và cho $p, q$ là hai điểm khác nhau của $E$. Khi đó $Q$ bằng $0$ tại $p$, tại $q$ và tại $p + q$, nên $B(p, q) = 0$ theo @eq:grsm-polar. Do đó hai đường thẳng bất kỳ của họ $E$ cắt nhau. Cố định hai đường thẳng khác nhau $p$ và $q$ của $E$. Gọi $a$ là điểm chung của chúng và $h$ là mặt phẳng chứa cả hai, với $a = [w]$, $p = w \wedge x$ và $q = w \wedge y$. Các điểm $sp + tq = w \wedge (sx + ty)$ là các đường thẳng của chùm $(a, h)$. Vậy đường thẳng của $\mathbb{P}^5$ đi qua $p$ và $q$ là một chùm.

   Bây giờ cho $l \in E$ là một đường thẳng nằm ngoài chùm này. Nó cắt $p$ và $q$. Hoặc nó đi qua $a$, hoặc nó cắt $p$ và $q$ tại hai điểm khác nhau và nằm trong $h$. Trong trường hợp thứ nhất $p, q, l$ nằm trong mặt phẳng $\Pi_a$. Chúng sinh ra mặt phẳng $E$, nên $E = \Pi_a$. Trong trường hợp thứ hai $E = \Pi_h$ theo cùng cách.
:::

::: figure fig:grsm-planes {fig=g7-grsm-planes width=0.9}
Hai loại mặt phẳng trong mặt bậc hai Klein. Bên trái, các đường thẳng đi qua một điểm $a$. Bên phải, các đường thẳng trong một mặt phẳng $h$. Trong mỗi họ hai đường thẳng bất kỳ cắt nhau, và mỗi họ là một mặt phẳng xạ ảnh gồm các đường thẳng.
:::

Vậy mặt bậc hai Klein chứa hai họ mặt phẳng, một họ ứng với các điểm và một họ ứng với các mặt phẳng của $\mathbb{P}^3$. Hai mặt phẳng khác nhau của cùng một họ có đúng một điểm chung: qua hai điểm khác nhau $a \ne b$ có một đường thẳng, và hai mặt phẳng $h \ne h'$ cắt nhau theo một đường thẳng. Hai mặt phẳng $\Pi_a$ và $\Pi_h$ thuộc hai họ khác nhau là rời nhau nếu $a \notin h$. Nếu $a \in h$ thì giao của chúng là một chùm, một đường thẳng của $\mathbb{P}^5$.

## Các đường thẳng cắt một đường thẳng cho trước

::: example ex:grsm-four-equations (Trở lại bốn đường thẳng)
Ta diễn đạt lại @ex:grsm-golden. Các tọa độ của $\mathbb{P}^3$ là $x_0 = u_0$, $x_1 = u_1$, $x_2 = v_0$, $x_3 = v_1$. Cho ma trận $A$ có các hàng $(a, b)$ và $(c, d)$. Đường thẳng $L_4 : u = Av$ đi qua $[a : c : 1 : 0]$ và $[b : d : 0 : 1]$. Các tọa độ Plücker, theo thứ tự $p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}$, là
$$ L_1 : (0, 0, 0, 0, 0, 1) , \quad L_2 : (1, 0, 0, 0, 0, 0) , \quad L_3 : (1, 0, 1, -1, 0, 1) , \quad L_4 : (ad - bc, -b, a, -d, c, 1) . $$
Theo @prop:grsm-klein một đường thẳng $p$ cắt $L_1$ khi và chỉ khi $p_{01} = 0$, nó cắt $L_2$ khi và chỉ khi $p_{23} = 0$, và khi đó nó cắt $L_3$ khi và chỉ khi $p_{03} = p_{12}$. Vậy các đường cắt chung của ba đường thẳng đầu là các điểm của đường conic
$$ p_{01} = p_{23} = 0 , \qquad p_{03} = p_{12} , \qquad p_{02}p_{13} = p_{03}^2 . $$
Đường thẳng $T_{(s, t)}$ của @eq:grsm-transversal là điểm $p_{02} = s^2$, $p_{03} = p_{12} = st$, $p_{13} = t^2$ của đường conic này. Điều kiện cho $L_4$ trở thành
$$ -c\,s^2 + (a - d)\,st + b\,t^2 = 0 . $$
Đây là một dạng bậc $2$ theo $s$ và $t$. Với ma trận của tỉ số vàng nó là $-s^2 + st + t^2$, lại có các không điểm $s/t = \varphi$ và $s/t = 1 - \varphi$.
:::

Với một đường thẳng cố định $L$ có các tọa độ $p$, điều kiện $B(p, x) = 0$ là một phương trình tuyến tính theo $x$, và nó khác $0$. Vậy các đường thẳng cắt $L$ lập thành giao của mặt bậc hai Klein với một siêu phẳng của $\mathbb{P}^5$. Siêu phẳng này chứa chính điểm $p$. Các đạo hàm của $Q$ tại $p$ là các hệ số của dạng tuyến tính $B(p, x)$. Vậy siêu phẳng này là không gian tiếp xúc xạ ảnh của mặt bậc hai tại $p$ (@def:tspc-projective). Theo @exr:grsm-cone giao này có một điểm kỳ dị, đó là $p$.

::: check chk:grsm-klein
1. Các đường thẳng có tọa độ $(1, 0, 0, 0, 1, 0)$ và $(0, 0, 1, 0, 1, 0)$ có tồn tại không, theo thứ tự của @ex:grsm-four-equations? Chúng có cắt nhau không?
2. Ba đường thẳng trong $\mathbb{P}^3$ đôi một cắt nhau. Chứng tỏ rằng chúng đi qua một điểm hoặc nằm trong một mặt phẳng.
3. Có bao nhiêu mặt phẳng của mặt bậc hai Klein chứa một điểm cho trước của nó, và chúng có ý nghĩa gì đối với đường thẳng trong không gian?
:::
