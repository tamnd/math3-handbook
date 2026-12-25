---
title: Bước hoán đổi
source: content/F14-monoidal-categories/03-string-diagrams/03-strd-interchange.md
source_hash: "f7a023ed"
translator: agent
reviewed_by: ""
---

Khi nào hai tầng kề nhau hoán đổi được? "Khi hai hộp không chạm nhau" là không chính xác nếu một hộp không có sợi nào, như ta đã thấy trong @eq:strd-three-orders. Vì thế ta nhìn vào các từ.

Cho $(u, f, y)$ và $(x, g, w)$ là hai tầng kề nhau. Từ ở giữa chúng là $u \, t(f) \, y = x \, s(g) \, w$. Nếu phần $s(g)$ nằm trong $y$, thì $g$ đứng ở bên phải $f$ và không dùng sợi nào mà $f$ tạo ra. Trong trường hợp này, $y = v \, s(g) \, w$ và $x = u \, t(f) \, v$ với một từ $v$.

::: definition def:strd-interchange (Bước hoán đổi)
Cho $f$ và $g$ là các hộp và cho $u, v, w \in S^*$. **Bước hoán đổi** thay hai tầng kề nhau
$$ \bigl( u, f, v \, s(g) \, w \bigr) , \ \bigl( u \, t(f) \, v, g, w \bigr) \qquad \text{bằng} \qquad \bigl( u \, s(f) \, v, g, w \bigr) , \ \bigl( u, f, v \, t(g) \, w \bigr) $$ {#eq:strd-move}
hoặc thay cặp thứ hai bằng cặp thứ nhất. Mọi tầng khác giữ nguyên. Hai biểu đồ $d, e \colon p \to q$ là *tương đương*, $d \sim e$, nếu một dãy hữu hạn các bước dẫn từ $d$ tới $e$.
:::

Cả hai cặp đều dẫn từ $u \, s(f) \, v \, s(g) \, w$ tới $u \, t(f) \, v \, t(g) \, w$, nên một bước lại cho một biểu đồ, với cùng nguồn, cùng đích và cùng số tầng. Trong cả hai cặp, $f$ đứng ở bên trái $g$, và trong cặp thứ nhất nó đứng cao hơn.

::: example ex:strd-cup (Một hộp không có sợi ở dưới)
Lấy $f \colon a \to ()$ và $g \colon () \to b$, và biểu đồ $a \to b$ với các tầng $((), f, ())$, $((), g, ())$. Từ ở giữa hai tầng là từ rỗng. Cặp này có dạng thứ nhất trong @eq:strd-move với $u = v = w = ()$. Bước này cho $(a, g, ())$, $((), f, b)$, với $g$ ở bên phải sợi $a$.

Cặp này cũng có dạng thứ hai, với $g$ là hộp bên trái và $f$ là hộp bên phải. Bước này cho $((), g, a)$, $(b, f, ())$, với $g$ ở bên trái $a$. Không có bước nào khác, nên lớp có ba biểu đồ. Chúng là ba công thức của @eq:strd-three-orders.
:::

## Hoán đổi hai biểu đồ

Cả những biểu đồ đứng cạnh nhau cũng hoán đổi được.

::: lemma lem:strd-exchange (Bổ đề hoán đổi)
Cho $d \colon p \to p'$ và $e \colon q \to q'$ là các biểu đồ. Khi đó
$$ (p' \cdot e) \circ (d \cdot q) \ \sim \ (d \cdot q') \circ (p \cdot e) . $$
:::

::: proof
Cho $d$ có các tầng $l_1, \dots, l_m$, với các từ $p = p_0, p_1, \dots, p_m = p'$ trên các đường biên của nó. Cho $e$ có các tầng $k_1, \dots, k_n$ với các từ $q = q_0, \dots, q_n = q'$.

*Mỗi biểu đồ một tầng.* Cho $m = n = 1$, với $l_1 = (u, f, v')$ và $k_1 = (v'', g, w)$. Vế trái có các tầng $(u, f, v' \, v'' \, s(g) \, w)$ và $(u \, t(f) \, v' \, v'', g, w)$. Đây là cặp thứ nhất của @eq:strd-move với $v = v' \, v''$, và cặp thứ hai là vế phải. Vậy một bước là đủ, kể cả khi một số từ là rỗng.

*Trường hợp tổng quát.* Đặt từ $p_i \, q_j$ ở điểm $(i, j)$ với $0 \le i \le m$ và $0 \le j \le n$, như trong @fig:strd-tensor. Tầng $l_i \cdot q_j$ dẫn từ $(i - 1, j)$ tới $(i, j)$, và tầng $p_i \cdot k_j$ dẫn từ $(i, j - 1)$ tới $(i, j)$. Vậy mỗi đường đi từ $(0, 0)$ tới $(m, n)$ theo các bước này là một biểu đồ $p \, q \to p' \, q'$. Theo trường hợp thứ nhất, hai đường đi vòng quanh một hình vuông nhỏ khác nhau một bước hoán đổi. Vế trái của khẳng định là đường đi có $m$ bước của $d$ trước, và vế phải là đường đi có $n$ bước của $e$ trước. Ta đi từ đường này tới đường kia bằng cách vượt qua từng hình vuông trong $mn$ hình vuông. Nếu $m = 0$ hoặc $n = 0$, thì hai vế là cùng một danh sách.
:::

::: figure fig:strd-tensor {fig=f14-strd-tensor width=0.95}
Bổ đề hoán đổi cho một biểu đồ $d$ có ba tầng và một biểu đồ $e$ có hai tầng. Mỗi điểm là một từ, và mỗi mũi tên là một tầng. Đường đi phía trên áp dụng $d$ trước, và đường đi phía dưới áp dụng $e$ trước. Mỗi hình vuông trong sáu hình vuông là một bước hoán đổi.
:::

## Phạm trù các biểu đồ

Các danh sách tầng không lập thành một phạm trù monoidal, vì $d$ và $e$ cạnh nhau cần một thứ tự. Khi xét sai khác bước hoán đổi thì chúng lập thành một phạm trù như thế.

Cho $\mathcal{D}(\Sigma)$ có các từ trên $S$ làm vật và các lớp biểu đồ theo $\sim$ làm cấu xạ. Với các biểu đồ $d \colon p \to p'$ và $e \colon q \to q'$, ta đặt
$$ p \otimes q = p \, q , \qquad d \otimes e = (p' \cdot e) \circ (d \cdot q) . $$ {#eq:strd-tensor}
Vậy các tầng của $d$ đi trước, rồi tới các tầng của $e$. Vật đơn vị là từ rỗng $()$. Ta cũng viết $f$ cho biểu đồ $s(f) \to t(f)$ có một tầng duy nhất $((), f, ())$.

Để nói tính chất phổ dụng, cho $\mathcal{C}$ là một phạm trù monoidal ngặt. Một *phép gán* $X$ của $\Sigma$ trong $\mathcal{C}$ gồm một vật $X_a$ cho mỗi chữ $a$ và một cấu xạ $X_f \colon s(f)(X) \to t(f)(X)$ cho mỗi hộp $f$. Ở đây $p(X) = X_{a_1} \otimes \dots \otimes X_{a_n}$ với một từ $p = a_1 \cdots a_n$, và $()(X) = I$.

::: theorem thm:strd-free (Các biểu đồ lập thành phạm trù monoidal ngặt tự do)
Cho $\Sigma$ là một bộ ký hiệu monoidal.

1. Với @eq:strd-tensor, $\mathcal{D}(\Sigma)$ là một phạm trù monoidal ngặt.
2. Cho $\mathcal{C}$ là một phạm trù monoidal ngặt và cho $X$ là một phép gán của $\Sigma$ trong $\mathcal{C}$. Khi đó có đúng một hàm tử monoidal ngặt $\mathcal{D}(\Sigma) \to \mathcal{C}$ gửi mỗi chữ $a$ tới $X_a$ và mỗi hộp $f$ tới $X_f$.
:::

::: proof
Ta kiểm tra rằng mọi phép toán tương thích với bước hoán đổi, rồi kiểm tra các tiên đề. Để có tính chất phổ dụng, ta cho mỗi tầng một giá trị và dùng luật hoán đổi của $\mathcal{C}$.

*Các phép toán được định nghĩa trên các lớp.* Một bước trong $d$ hoặc $e$ là một bước trong $e \circ d$. Phép toán $x \cdot (-) \cdot y$ gửi hai cặp của @eq:strd-move cho các từ $u, v, w$ tới hai cặp cho $x \, u, v, w \, y$. Vậy nó tương thích với $\sim$, và do đó $\otimes$ cũng thế.

*Phạm trù và hàm tử.* Hợp thành là nối các danh sách, nên nó kết hợp, và các danh sách $1_p$ là các cấu xạ đồng nhất. Tích $1_p \otimes 1_q$ không có tầng nào, nên nó là $1_{pq}$. Cho $d \colon p \to p'$, $d' \colon p' \to p''$, $e \colon q \to q'$ và $e' \colon q' \to q''$. Khi đó
$$ (d' \otimes e') \circ (d \otimes e) = (p'' \cdot e') \circ (d' \cdot q') \circ (p' \cdot e) \circ (d \cdot q) \sim (p'' \cdot e') \circ (p'' \cdot e) \circ (d' \cdot q) \circ (d \cdot q) , $$
theo @lem:strd-exchange cho $d'$ và $e$. Biểu đồ cuối cùng là $(p'' \cdot (e' \circ e)) \circ ((d' \circ d) \cdot q) = (d' \circ d) \otimes (e' \circ e)$. Vậy $\otimes$ là một hàm tử.

*Tính ngặt.* Trên các từ, $(p \, q) \, r = p \, (q \, r)$ và $() \, p = p = p \, ()$. Cho $h \colon r \to r'$ là biểu đồ thứ ba. Khi đó $(d \otimes e) \otimes h$ và $d \otimes (e \otimes h)$ đều là danh sách $(p' \, q' \cdot h) \circ (p' \cdot e \cdot r) \circ (d \cdot q \, r)$, và $1_{()} \otimes d = d = d \otimes 1_{()}$ khi xem chúng là các danh sách. Vậy các ánh xạ đồng nhất là những ánh xạ tự nhiên đóng vai trò của $\alpha$, $\lambda$ và $\rho$, và ngũ giác và tam giác giao hoán. Điều này chứng minh phần 1.

*Sự tồn tại.* Gửi một từ $p$ tới $p(X)$, một tầng $(u, f, v)$ tới cấu xạ $1_{u(X)} \otimes X_f \otimes 1_{v(X)}$, một biểu đồ tới hợp thành của các giá trị của các tầng của nó, và $1_p$ tới cấu xạ đồng nhất. Viết $1_u$ cho $1_{u(X)}$. Theo luật hoán đổi trong $\mathcal{C}$, cả hai cặp của @eq:strd-move có giá trị
$$ 1_u \otimes X_f \otimes 1_v \otimes X_g \otimes 1_w . $$ {#eq:strd-both}
Luật này đúng cho mọi vật, nên nó bao gồm trường hợp một nguồn hoặc một đích là $I$. Vậy các biểu đồ tương đương có cùng giá trị, và ta được một hàm tử $D \colon \mathcal{D}(\Sigma) \to \mathcal{C}$. Theo định nghĩa, $D(p \otimes q) = D(p) \otimes D(q)$. Vì $1_x \otimes (-) \otimes 1_y$ là một hàm tử, $D(x \cdot d \cdot y) = 1_x \otimes D(d) \otimes 1_y$. Vậy
$$ D(d \otimes e) = \bigl( 1_{p'} \otimes D(e) \bigr) \circ \bigl( D(d) \otimes 1_q \bigr) = D(d) \otimes D(e) , $$
và $D$ là monoidal ngặt.

*Tính duy nhất.* Một hàm tử monoidal ngặt $D$ có $D(()) = I$ và $D(p \otimes q) = D(p) \otimes D(q)$, nên các vật $X_a$ xác định nó trên các từ. Theo @eq:strd-tensor, tầng $(u, f, v)$ là cấu xạ $1_u \otimes f \otimes 1_v$ của $\mathcal{D}(\Sigma)$. Vậy giá trị của nó phải là $1_u \otimes X_f \otimes 1_v$. Mỗi biểu đồ là một hợp thành của các tầng, nên $D$ được xác định trên mọi cấu xạ.
:::

Ta viết $d(X)$ cho giá trị $D(d)$ của một biểu đồ, như trong ký hiệu $v(X)$ của Chương 2.

Định lý này là lý do của cách chọn bước hoán đổi. Nếu cho phép ít hoán đổi hơn, chẳng hạn bỏ những hoán đổi có từ ở giữa $v$ là rỗng, thì tích $\otimes$ không là hàm tử. Nếu cho phép nhiều hơn, thì một phép gán nào đó có hai giá trị cho một lớp.

::: check chk:strd-interchange
1. Lấy $f \colon a \to a$ và $g \colon b \to b$. Viết hai biểu đồ $a \, b \to a \, b$ trong đó mỗi hộp xuất hiện một lần, và nêu các từ $u, v, w$ của bước hoán đổi giữa chúng.
2. Các tầng $((), g, a)$ và $(b, f, ())$ của @ex:strd-cup có hoán đổi được theo hai cách không?
3. Các tầng của $(p' \cdot e) \circ (d \cdot q)$ gồm 4 tầng của $d$ và 5 tầng của $e$. Chứng minh của @lem:strd-exchange dùng bao nhiêu bước?
:::
