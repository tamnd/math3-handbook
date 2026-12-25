---
title: Định nghĩa và các ví dụ
source: content/F14-monoidal-categories/01-monoidal-categories/02-mnct-examples.md
source_hash: "24d80ae1"
translator: agent
reviewed_by: ""
---

Ta nhắc lại định nghĩa từ F6 và đi qua mười một ví dụ. Ba ví dụ trong số đó trở lại nhiều lần trong tập sách này: song môđun, biểu diễn và không gian phân bậc.

## Định nghĩa

Một phạm trù monoidal (@def:mcc-monoidal) là một phạm trù $\mathcal{C}$ với một hàm tử $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, một vật đơn vị $I$ và các đẳng cấu tự nhiên
$$ \alpha_{A, B, C} \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C) , \qquad \lambda_A \colon I \otimes A \to A , \qquad \rho_A \colon A \otimes I \to A . $$
Phép kết hợp $\alpha$ và các phép đơn vị $\lambda$ và $\rho$ thỏa mãn hai đẳng thức. Ngũ giác @eq:mcc-pentagon so sánh hai đường đi từ $((A \otimes B) \otimes C) \otimes D$ tới $A \otimes (B \otimes (C \otimes D))$. Tam giác @eq:mcc-triangle nói rằng
$$ (1_A \otimes \lambda_B) \circ \alpha_{A, I, B} = \rho_A \otimes 1_B . $$

Ta viết $1_A$ cho cấu xạ đồng nhất của $A$, và viết $1$ khi vật đã rõ. Ta thường viết $\mathcal{C}$ cho cả danh sách $(\mathcal{C}, \otimes, I, \alpha, \lambda, \rho)$. Việc $\otimes$ là một hàm tử có nghĩa là $1_A \otimes 1_B = 1_{A \otimes B}$ và
$$ (f' \circ f) \otimes (g' \circ g) = (f' \otimes g') \circ (f \otimes g) . $$ {#eq:mnct-interchange}
Đây là *luật hoán đổi*. Với cấu xạ đồng nhất ở hai chỗ, nó cho $f \otimes g = (f \otimes 1) \circ (1 \otimes g) = (1 \otimes g) \circ (f \otimes 1)$.

## Mười một ví dụ

Bảng sau có mười ví dụ đầu, với các ánh xạ trên những phần tử sinh ra không gian hoặc nhóm.

| Phạm trù | Tích | Vật đơn vị | $\alpha$ | $\lambda$ và $\rho$ |
| --- | --- | --- | --- | --- |
| tập hợp | $X \times Y$ | $\{\ast\}$ | $((x, y), z) \mapsto (x, (y, z))$ | $(\ast, x) \mapsto x$, $(x, \ast) \mapsto x$ |
| tập hợp | $X + Y$ | $\varnothing$ | dời các nhãn, xem @ex:mnct-union | bỏ nhãn |
| $K$-không gian | $V \otimes W$ | $K$ | $(u \otimes v) \otimes w \mapsto u \otimes (v \otimes w)$ | $c \otimes v \mapsto cv$, $v \otimes c \mapsto cv$ |
| $R$-môđun, $R$ giao hoán | $M \otimes_R N$ | $R$ | như trên | như trên |
| $(R, R)$-song môđun | $M \otimes_R N$ | $R$ | như trên | $r \otimes m \mapsto rm$, $m \otimes r \mapsto mr$ |
| hàm tử $\mathcal{C} \to \mathcal{C}$ | $F \circ G$ | $1_{\mathcal{C}}$ | đồng nhất | đồng nhất |
| biểu diễn của $G$ | $V \otimes W$ | $K$ | như với $K$-không gian | như với $K$-không gian |
| không gian $G$-phân bậc | $V \otimes W$ | $K$ ở bậc $1$ | như với $K$-không gian | như với $K$-không gian |
| ma trận | $m \cdot n$ | $1$ | đồng nhất | đồng nhất |
| quan hệ | $X \times Y$ | $\{\ast\}$ | đồ thị của $\alpha$ cho tập hợp | đồ thị của $\lambda$, $\rho$ cho tập hợp |

Ví dụ thứ mười một là một ví dụ nhỏ. Mỗi vị nhóm $M$ là một phạm trù monoidal có các vật là các phần tử của $M$, với tích của $M$, và các cấu xạ chỉ là các cấu xạ đồng nhất. Một phạm trù monoidal trong đó $\alpha$, $\lambda$ và $\rho$ là các cấu xạ đồng nhất được gọi là ngặt.

F6 kiểm tra các hàng về tập hợp, không gian, hàm tử và ma trận (@sec:mcc-monoidal). Ta xét các hàng còn lại.

::: example ex:mnct-union (Các phép đơn vị của hợp rời)
Cho $X + Y$ là tập các cặp $(0, x)$ với $x \in X$ và $(1, y)$ với $y \in Y$. Phép kết hợp $(X + Y) + Z \to X + (Y + Z)$ là
$$ (0, (0, x)) \mapsto (0, x) , \qquad (0, (1, y)) \mapsto (1, (0, y)) , \qquad (1, z) \mapsto (1, (1, z)) . $$
Vật đơn vị là tập rỗng. Tập $\varnothing + X$ chỉ có các phần tử $(1, x)$, và $\lambda_X(1, x) = x$. Tập $X + \varnothing$ có các phần tử $(0, x)$, và $\rho_X(0, x) = x$. Với tam giác, ta theo dõi các phần tử của $(X + \varnothing) + Y$. Qua $\alpha$ rồi $1_X + \lambda_Y$,
$$ (0, (0, x)) \mapsto (0, x) \mapsto (0, x) , \qquad (1, y) \mapsto (1, (1, y)) \mapsto (1, y) , $$
và $\rho_X + 1_Y$ có cùng các giá trị. Trong ngũ giác, cả hai đường đi gửi một phần tử của một trong bốn tập tới cùng phần tử đó với các nhãn của $X + (Y + (Z + T))$.
:::

*Song môđun.* Cho $R$ là một vành. Với các $(R, R)$-song môđun $M$ và $N$, nhóm $M \otimes_R N$ là một song môđun với $r(m \otimes n)s = rm \otimes ns$ (@prop:tnsm-bimodule). Để định nghĩa phép kết hợp, cố định $p \in P$. Ánh xạ $(m, n) \mapsto m \otimes (n \otimes p)$ cộng tính theo $m$ và theo $n$, và nó gửi $(mr, n)$ và $(m, rn)$ tới cùng một phần tử. Vậy nó cho một đồng cấu $M \otimes_R N \to M \otimes_R (N \otimes_R P)$ (@thm:tnsm-universal). Đồng cấu này cộng tính theo $p$, và nó đưa $(t r, p)$ và $(t, rp)$ tới cùng một phần tử khi $t = m \otimes n$, vì $nr \otimes p = n \otimes rp$. Cũng theo định lý đó, ta được $\alpha$ trên $(M \otimes_R N) \otimes_R P$. Nghịch đảo được dựng theo cùng cách. Ánh xạ $\alpha$ là một ánh xạ giữa các song môđun, vì $r$ chỉ tác động lên $m$ và $s$ chỉ tác động lên $p$. Nó tự nhiên: với các cấu xạ $f$, $g$ và $h$ trên $M$, $N$ và $P$, cả hai đường quanh hình vuông đều gửi $(m \otimes n) \otimes p$ tới $f(m) \otimes (g(n) \otimes h(p))$. Chỉ cần kiểm tra ngũ giác và tam giác trên các phần tử như $(m \otimes r) \otimes n$, và ở đó tam giác trở thành $m \otimes rn = mr \otimes n$. Với một vành giao hoán $R$, mỗi $R$-môđun là một song môđun với $mr = rm$, nên lập luận này cũng bao gồm hàng về $R$-môđun.

*Quan hệ.* Phạm trù $\mathsf{Rel}$ có các vật là các tập hợp, và một cấu xạ $X \to Y$ là một tập con $S \subseteq X \times Y$. Hợp thành của $S \subseteq X \times Y$ và $T \subseteq Y \times Z$ là tập các cặp $(x, z)$ sao cho có một $y$ nào đó thỏa mãn $(x, y) \in S$ và $(y, z) \in T$. Một ánh xạ là một quan hệ thông qua đồ thị của nó. Với $S \subseteq X \times Y$ và $S' \subseteq X' \times Y'$, đặt $S \otimes S'$ là tập các cặp $((x, x'), (y, y'))$ với $(x, y) \in S$ và $(x', y') \in S'$. Luật hoán đổi đúng, vì hai phần tử ở giữa $y$ và $y'$ cũng chính là một phần tử ở giữa $(y, y')$. Các đồ thị của $\alpha$, $\lambda$ và $\rho$ cho tập hợp là tự nhiên đối với mọi quan hệ, vì cả hai đường quanh một hình vuông so sánh cùng các thành phần. Ngũ giác và tam giác là các đẳng thức giữa các đồ thị của ánh xạ, và ở đó chúng đúng.

## Biểu diễn

Ta nhắc lại biểu diễn từ A8, nhưng cho phép nhóm vô hạn.

::: definition def:mnct-rep (Phạm trù các biểu diễn)
Cho $G$ là một nhóm và $K$ là một trường. Phạm trù $\operatorname{Rep}_K(G)$ có các vật là các biểu diễn hữu hạn chiều của $G$ trên $K$. Một cấu xạ $f \colon V \to W$ là một ánh xạ tuyến tính thỏa mãn $f(gv) = g f(v)$ với mọi $g \in G$ và $v \in V$. Tích $V \otimes W$ là tích tensor của các không gian với
$$ g(v \otimes w) = gv \otimes gw , $$
và vật đơn vị là $K$, trong đó $gc = c$ với mọi $g \in G$ và $c \in K$. Các ánh xạ $\alpha$, $\lambda$ và $\rho$ là các ánh xạ của không gian vectơ.
:::

Nếu $f$ và $f'$ là các cấu xạ, thì $f \otimes f'$ cũng vậy, vì $(f \otimes f')(gv \otimes gw) = g f(v) \otimes g f'(w)$. Các ánh xạ $\alpha$, $\lambda$ và $\rho$ phải giao hoán với $G$. Với $\alpha$, cả hai cách đều cho $gu \otimes (gv \otimes gw)$. Với $\lambda$, ta có $\lambda(gc \otimes gv) = c \cdot gv = g(cv)$. Ngũ giác và tam giác đúng vì chúng đúng cho các không gian vectơ. Lập luận này dùng được mỗi khi ta thêm cấu trúc cho các vật: nếu các ánh xạ tôn trọng cấu trúc, thì ta có ngay các đẳng thức mà không phải làm gì thêm.

## Không gian phân bậc

::: definition def:mnct-graded (Không gian vectơ phân bậc)
Cho $G$ là một nhóm với phần tử trung hòa $1$. Một không gian vectơ $G$-phân bậc là một không gian vectơ $V$ với các không gian con $V_a$, mỗi không gian con ứng với một $a \in G$, sao cho $V = \bigoplus_{a \in G} V_a$. Các phần tử của $V_a$ có bậc $a$. Một cấu xạ $f \colon V \to W$ là một ánh xạ tuyến tính thỏa mãn $f(V_a) \subseteq W_a$ với mọi $a$. Phạm trù này là $\mathsf{Vect}_K(G)$. Nó là monoidal với
$$ (V \otimes W)_c = \bigoplus_{ab = c} V_a \otimes W_b , $$
trong đó tổng lấy trên mọi cặp $(a, b)$ với $ab = c$, với vật đơn vị $K$ ở bậc $1$, và với các ánh xạ $\alpha$, $\lambda$ và $\rho$ của không gian vectơ.
:::

Với $u$, $v$ và $w$ có các bậc $a$, $b$ và $c$, các vectơ $(u \otimes v) \otimes w$ và $u \otimes (v \otimes w)$ có các bậc $(ab)c$ và $a(bc)$, và hai bậc này bằng nhau. Vậy $\alpha$ là một cấu xạ vì tích của $G$ có tính kết hợp.

Cho $K_a$ là trường $K$ ở bậc $a$, và bằng $0$ ở mọi bậc khác. Ánh xạ $c \otimes d \mapsto cd$ là một đẳng cấu $K_a \otimes K_b \to K_{ab}$. Vậy các vật $K_a$ nhân với nhau như các phần tử của nhóm. Mỗi không gian phân bậc là một tổng trực tiếp của các vật như thế.

::: example ex:mnct-basis (Phép kết hợp trên một vectơ có hai số hạng)
Cho $U$, $V$ và $W$ có các cơ sở $e_1, e_2$ và $f_1, f_2$ và $g_1, g_2$. Phép kết hợp gửi vectơ cơ sở $(e_i \otimes f_j) \otimes g_k$ tới $e_i \otimes (f_j \otimes g_k)$. Theo tính tuyến tính,
$$ (e_1 \otimes f_2 + 2 e_2 \otimes f_1) \otimes g_1 \mapsto e_1 \otimes (f_2 \otimes g_1) + 2 e_2 \otimes (f_1 \otimes g_1) . $$
Nhân tử thứ nhất ở vế trái không có dạng $u \otimes v$, nên ta viết vectơ thành một tổng trước khi dời các dấu ngoặc. Bây giờ cho $x$ là một vectơ của một không gian thứ tư. Đường ngắn của ngũ giác gửi $((e_1 \otimes f_2) \otimes g_1) \otimes x$ tới $(e_1 \otimes f_2) \otimes (g_1 \otimes x)$ rồi tới $e_1 \otimes (f_2 \otimes (g_1 \otimes x))$. Đường dài đi qua $(e_1 \otimes (f_2 \otimes g_1)) \otimes x$ và $e_1 \otimes ((f_2 \otimes g_1) \otimes x)$, và nó kết thúc ở cùng vectơ đó.
:::

@fig:mnct-examples đặt các ví dụ lên một bản đồ. Các hàm tử tôn trọng các tích theo nghĩa nào là câu hỏi của @sec:mnct-functors.

::: figure fig:mnct-examples {fig=f14-mnct-examples width=0.95}
Tám ví dụ và các hàm tử giữa chúng. Một mũi tên liền nét giữ tích sai khác một đẳng cấu. Mũi tên nét đứt chỉ có ánh xạ $(v, w) \mapsto v \otimes w$ từ $U(V) \times U(W)$ tới $U(V \otimes W)$. Hàm tử từ tập hợp tới không gian gửi một tập tới không gian có tập đó làm cơ sở, và hàm tử tới các quan hệ gửi một ánh xạ tới đồ thị của nó. Một song môđun $M$ cho hàm tử $M \otimes_R -$ từ các $R$-môđun trái tới chính chúng.
:::

## Phạm trù monoidal tuyến tính

Trong nhiều ví dụ, ta có thể cộng các cấu xạ và nhân chúng với các số của một trường.

::: definition def:mnct-linear (Phạm trù monoidal tuyến tính)
Cho $K$ là một trường. Một phạm trù là $K$-tuyến tính nếu mỗi tập $\operatorname{Hom}(A, B)$ là một không gian vectơ trên $K$ và phép hợp thành là song tuyến tính. Một **phạm trù monoidal tuyến tính** trên $K$ là một phạm trù monoidal $\mathcal{C}$ vừa là $K$-tuyến tính vừa có $\otimes$ song tuyến tính trên các cấu xạ:
$$ (cf + f') \otimes g = c (f \otimes g) + f' \otimes g , \qquad f \otimes (cg + g') = c (f \otimes g) + f \otimes g' $$
với mọi $c \in K$ và mọi cấu xạ $f, f' \colon A \to B$ và $g, g' \colon C \to D$.
:::

Các không gian vectơ, các biểu diễn, các không gian phân bậc và các ma trận là các phạm trù monoidal tuyến tính. Một phạm trù $K$-tuyến tính là tiền cộng tính (@def:abc-preadditive). Điều kiện đối với $\otimes$ là một điều kiện thứ hai: các không gian vectơ phức với tích $V \oplus W$ lập thành một phạm trù monoidal và $\mathbb{C}$-tuyến tính, nhưng $2f \oplus g \neq 2 (f \oplus g)$ với $g \neq 0$.

::: check chk:mnct-examples
1. Trong $\mathsf{Rel}$, vật đơn vị là $I = \{\ast\}$. Liệt kê các cấu xạ $I \to I$ và hợp thành chúng.
2. Cho $G = \mathbb{Z}/2$, và cho $V$ có số chiều $2$ ở bậc $0$ và số chiều $1$ ở bậc $1$. Tìm số chiều của hai phần của $V \otimes V$.
3. Cho $V$ là một biểu diễn của $G$ trong $\operatorname{Rep}_K(G)$ có số chiều $1$. Khi đó $gv = \chi(g) v$ với một đồng cấu $\chi \colon G \to K^\times$. Đồng cấu nào ứng với $V \otimes W$ nếu $W$ có số chiều $1$ và đồng cấu $\psi$?
:::
