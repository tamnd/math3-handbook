---
title: "Cái gì đứng đối diện với H⁰"
source: content/G14-cohomology-of-schemes/05-serre-duality/01-sdua-opening.md
source_hash: "2dc12539"
translator: agent
reviewed_by: ""
---

## Hai hàng số

Cho $k$ là một trường, và cho $C \subset \mathbb{P}^2_k$ là lược đồ không điểm của một dạng $f$ bậc $4$. Gọi $S_m$ là không gian các dạng bậc $m$ theo ba biến, với $S_m = 0$ khi $m < 0$. Dãy $0 \to \mathcal{O}(m - 4) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ và @thm:cpsp-cohomology cho ta
$$ h^0(\mathcal{O}_C(m)) = \dim S_m - \dim S_{m-4} , \qquad h^1(\mathcal{O}_C(m)) = h^2(\mathcal{O}(m - 4)) - h^2(\mathcal{O}(m)) . $$
Ta cũng có $h^2(\mathcal{O}(m)) = \dim S_{-m-3}$. Vậy ta điền được một bảng.

| $m$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}_C(m))$ | $0$ | $0$ | $0$ | $1$ | $3$ | $6$ | $10$ | $14$ |
| $h^1(\mathcal{O}_C(m))$ | $14$ | $10$ | $6$ | $3$ | $1$ | $0$ | $0$ | $0$ |

Các công thức chứng minh tính đối xứng chỉ trong một dòng. Ta có $h^2(\mathcal{O}(m - 4)) = \dim S_{1-m}$ và $h^2(\mathcal{O}(m)) = \dim S_{-m-3}$, do đó
$$ h^1(\mathcal{O}_C(m)) = \dim S_{1-m} - \dim S_{(1-m)-4} = h^0(\mathcal{O}_C(1 - m)) . $$ {#eq:sdua-quartic}

Nếu $C$ trơn thì $\omega_C \cong \mathcal{O}_C(1)$ theo @cor:smo-hypersurface, và vế phải là $h^0(\omega_C \otimes \mathcal{O}_C(-m))$. Nhưng chứng minh không dùng tính trơn của $C$. Chứng minh này cũng đúng với $f = x_0^4$. Vậy trên mỗi đường cong phẳng có một bó đóng vai trò của $\omega_C$, và ở đây bó đó là $\mathcal{O}_C(1)$.

## Hai mặt phẳng gặp nhau tại một điểm

Có phải mọi lược đồ xạ ảnh đều có một bó như vậy không? Trong $\mathbb{P}^4_k$, gọi $Y_1$ là mặt phẳng $x_0 = x_1 = 0$ và $Y_2$ là mặt phẳng $x_2 = x_3 = 0$. Hai mặt phẳng này gặp nhau tại một điểm duy nhất $P = (0 : 0 : 0 : 0 : 1)$ (@fig:sdua-planes, bên trái). Đặt $X = Y_1 \cup Y_2$, với iđêan $(x_0, x_1) \cap (x_2, x_3) = (x_0x_2, x_0x_3, x_1x_2, x_1x_3)$. Ở gần $P$ ta chia cho $x_4$, và với hai iđêan $I$, $J$ của một vành $A$ thì dãy $0 \to A/(I \cap J) \to A/I \oplus A/J \to A/(I + J) \to 0$ là khớp. Ánh xạ thứ hai của dãy này biến $(a, b)$ thành $a - b$. Ở đây $I + J$ là iđêan tối đại của $P$. Vậy trên $X$ có một dãy khớp
$$ 0 \to \mathcal{O}_X \to \mathcal{O}_{Y_1} \oplus \mathcal{O}_{Y_2} \to k(P) \to 0 , $$ {#eq:sdua-planes}
trong đó $k(P)$ là bó có một thớ khác không duy nhất, là $k$ tại $P$. Phép xoắn với $\mathcal{O}(-q)$ không làm thay đổi $k(P)$.

::: figure fig:sdua-planes {fig=g14-sdua-planes width=0.95}
Bên trái: hai mặt phẳng trong $\mathbb{P}^4$ có một điểm chung. Bên phải: hai mặt phẳng trong $\mathbb{P}^3$ có một đường thẳng chung. Tính đối ngẫu ở mọi bậc không đúng với lược đồ bên trái và đúng với lược đồ bên phải.
:::

Cho $q \geq 1$. Với hai mặt phẳng ta có $h^0(\mathcal{O}_{Y_i}(-q)) = h^1(\mathcal{O}_{Y_i}(-q)) = 0$. Vì vậy dãy khớp dài của @eq:sdua-planes cho ta
$$ h^1(\mathcal{O}_X(-q)) = 1 , \qquad h^2(\mathcal{O}_X(-q)) = 2\binom{q - 1}{2} \qquad \text{với mọi } q \geq 1 . $$ {#eq:sdua-planes-numbers}
Số thứ nhất không phụ thuộc vào $q$. Đây là điều bất lợi cho tính đối ngẫu. Giả sử có một bó mạch lạc $\omega$ trên $X$ thỏa mãn $h^1(\mathcal{O}_X(-q)) = h^1(\omega(q))$ với mọi $q$, như đẳng thức $2 - 1 = 1$ đòi hỏi. Theo @thm:sfin-serre, vế phải bằng $0$ với mọi $q$ đủ lớn. Vế trái bằng $1$. Vậy không có bó $\omega$ nào như thế.

Với bậc cao nhất thì vẫn còn hy vọng. Số $h^2(\mathcal{O}_X(-q))$ là tổng của các số $h^0(\mathcal{O}_{Y_i}(q - 3))$ của hai mặt phẳng, và $\omega_{Y_i} = \mathcal{O}_{Y_i}(-3)$. Vậy bó $\omega_{Y_1} \oplus \omega_{Y_2}$ đứng đối diện với $\mathcal{O}_X$ ở các bậc $2$ và $0$.

## Câu hỏi

*Những lược đồ xạ ảnh nào có đối ngẫu, ở những bậc nào, và với bó nào?*

Câu trả lời gồm ba phần. Trong Mục 5.4 ta chứng minh rằng mọi lược đồ xạ ảnh $X$ trên $k$ có một bó $\omega^\circ_X$ cho ta đối ngẫu giữa bậc cao nhất và bậc $0$. Trong Mục 5.6 ta chứng minh rằng tính đối ngẫu đúng ở mọi bậc khi và chỉ khi $X$ là Cohen-Macaulay và mọi thành phần của nó có cùng số chiều. Điểm $P$ ở trên vi phạm điều kiện này, và Mục 5.5 cho biết vì sao. Mục 5.7 tính $\omega^\circ_X$.

::: check chk:sdua-opening

1. Viết bảng cho một đường bậc ba phẳng và $-2 \leq m \leq 2$. Số $m'$ nào đứng đối diện với $m$?
2. Cho $X \subset \mathbb{P}^3$ là hợp của hai mặt phẳng khác nhau. Tìm $h^1(\mathcal{O}_X(-q))$ với mọi $q \geq 1$.
3. Cho $X$ là hợp rời của một đường thẳng và một điểm. Tìm $h^0(\mathcal{O}_X(-q))$ với $q \geq 1$. Có thể có một bó mạch lạc $\omega$ trên $X$ thỏa mãn $h^0(\mathcal{O}_X(-q)) = h^1(\omega(q))$ với mọi $q$ không?
:::
