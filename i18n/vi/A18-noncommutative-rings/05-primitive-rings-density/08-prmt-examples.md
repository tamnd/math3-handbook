---
title: "Thêm ví dụ"
source: content/A18-noncommutative-rings/05-primitive-rings-density/08-prmt-examples.md
source_hash: "fc8e4da5"
translator: agent
reviewed_by: ""
---

Các đại số Weyl, đại số tự do trên hai chữ cái, vành gồm mọi tự đồng cấu của một không gian có số chiều đếm được, và một vành dựng từ một phép dịch chuyển là các vành nguyên thủy trái.

## Đại số Weyl

::: example ex:prmt-weyl (Các đại số Weyl trong đặc số không)
Cho $k$ là một trường có đặc số $0$, và cho $A_n = A_n(k)$ tác động lên $V = k[x_1, \dots, x_n]$. Tác động này trung thành theo @prop:weya-operators. Môđun này là đơn. Cho $f \neq 0$, và gọi $d_1$ là bậc của $f$ theo $x_1$. Khi đó $\partial_1^{d_1} f$ là một đa thức khác không theo $x_2, \dots, x_n$, vì $d_1! \neq 0$. Lặp lại với $x_2, \dots, x_n$: một đơn thức nào đó theo các $\partial_i$ đưa $f$ tới một hằng số $c$ khác không. Sau đó, phép nhân với $g c^{-1}$ cho ta mọi $g \in V$.

Vành chia của $V$ là $k$. Cho $\varphi \in \operatorname{End}_{A_n}(V)$. Khi đó $\partial_i \varphi(1) = \varphi(\partial_i 1) = 0$ với mọi $i$, nên $\varphi(1)$ là một hằng số $c$. Mỗi $f \in V$ là tích của phần tử $f$ của $A_n$ với $1$, nên $\varphi(f) = f \varphi(1) = cf$.
:::

Vậy $A_n(k)$ là nguyên thủy trái với $D = k$, và $\dim_k V$ là vô hạn đếm được. Theo @thm:prmt-density, với các đa thức $f_1, \dots, f_m$ độc lập tuyến tính trên $k$ và các $g_1, \dots, g_m$ bất kỳ, có một $a \in A_n$ sao cho $a f_i = g_i$ với mọi $i$. Với $n = 1$ và $k = \mathbb{Q}$, điều này trả lời trọn vẹn câu hỏi của @sec:prmt-opening. Theo @eq:prmt-chain, $A_n(k)$ không Artin trái, phù hợp với @prop:weya-not-artinian.

## Đại số tự do trên hai chữ cái

Cho $k$ là một trường bất kỳ, và cho $V$ là một $k$-không gian với cơ sở $e_1, e_2, e_3, \dots$. Ta định nghĩa hai ánh xạ tuyến tính của $V$ trên cơ sở này:
$$ x e_1 = 0 , \qquad x e_i = e_{i-1} \ (i \geq 2) , \qquad y e_i = e_{i^2 + 1} \ (i \geq 1) . $$ {#eq:prmt-free-operators}
Theo tính chất phổ dụng của [[free-algebra|đại số tự do]] (A6, @def:talg-free-algebra, @thm:talg-universal), các ánh xạ này biến $V$ thành một môđun trái trên $k\langle x, y \rangle$. Một từ theo $x$ và $y$ tác động bắt đầu từ đầu bên phải, nên $xy$ áp dụng $y$ trước.

::: proposition prop:prmt-free-algebra (Đại số tự do là nguyên thủy trái) {lean="none: Mathlib has FreeAlgebra but no primitive rings"}
Với mọi trường $k$, môđun $V$ của @eq:prmt-free-operators là một $k\langle x, y \rangle$-môđun trái đơn trung thành. Vậy $k\langle x, y \rangle$ là nguyên thủy trái.
:::

Chúng tôi chưa tìm thấy hai toán tử này trong bất kỳ nguồn nào. Chứng minh có hai phần. Thứ nhất, các từ đưa mọi vectơ khác không tới một bội khác không của $e_1$, và đưa $e_1$ tới mọi $e_m$. Thứ hai, trên $e_i$ với $i$ lớn, mỗi từ tác động bằng một đa thức theo $i$, và các từ khác nhau cho các đa thức khác nhau.

::: proof
Tính đơn. Cho $U \neq 0$ là một môđun con và $v = \sum_{i \leq n} a_i e_i \in U$ với $a_n \neq 0$. Ta thấy từ $x^{n-1}$ triệt tiêu $e_i$ với $i < n$ và đưa $e_n$ tới $e_1$. Vậy $x^{n-1} v = a_n e_1$, và $e_1 \in U$. Đặt $t_0 = 1$ và $t_{j+1} = t_j^2 + 1$, khi đó $y^j e_1 = e_{t_j}$, và $t_0 < t_1 < t_2 < \dots$. Với $m \geq 1$, chọn $j$ với $t_j \geq m$. Khi đó $x^{t_j - m} y^j e_1 = e_m$. Vậy $U$ chứa mọi $e_m$, và $U = V$.

Tính trung thành. Cho $s(i) = i - 1$ và $q(i) = i^2 + 1$, xem là các đa thức trong $\mathbb{Z}[i]$. Với một từ $w = z_1 z_2 \cdots z_l$ gồm các chữ cái $z_j$, đặt $p_w = p_{z_1} \circ \dots \circ p_{z_l}$, trong đó $p_x = s$ và $p_y = q$, và $p_w(i) = i$ với từ rỗng. Cho $i > l$. Ánh xạ $q$ làm tăng chỉ số và $s$ giảm nó đi $1$, nên trước mỗi $x$, chỉ số ít nhất là $i - (l - 1) \geq 2$. Vậy không chữ $x$ nào gặp $e_1$, và $w e_i = e_{p_w(i)}$. Mỗi $p_w$ là một đa thức monic có bậc $2^b$, trong đó $b$ là số chữ cái $y$ trong $w$.

Ta khẳng định rằng các từ khác nhau $u \neq w$ có $p_u \neq p_w$. Giả sử điều này sai, và lấy một cặp với $p_u = p_w$ và có tổng độ dài nhỏ nhất. Không từ nào trong hai từ là rỗng: một từ $x^j$ với $j \geq 1$ cho $i - j$, và một từ có chứa $y$ cho bậc ít nhất là $2$. Nếu cả hai bắt đầu bằng $x$, chẳng hạn $u = x u'$ và $w = x w'$, thì $p_{u'} - 1 = p_{w'} - 1$. Nếu cả hai bắt đầu bằng $y$, thì $p_{u'}^2 + 1 = p_{w'}^2 + 1$, nên $(p_{u'} - p_{w'})(p_{u'} + p_{w'}) = 0$. Ở đây $p_{u'} + p_{w'} \neq 0$, vì cả hai đều monic, nên $p_{u'} = p_{w'}$. Trong cả hai trường hợp, $(u', w')$ là một cặp ngắn hơn, mâu thuẫn.

Vậy, sau khi đổi chỗ $u$ và $w$ nếu cần, cho $u = x u'$ và $w = y w'$, với $A = p_{u'}$ và $B = p_{w'}$. Khi đó $A - 1 = B^2 + 1$. Nếu $u'$ không có chữ cái $y$ nào, thì $A$ có bậc $1$, trong khi $B^2 + 2$ có bậc ít nhất là $2$. Nếu có, thì $u' = x^j y u''$ với $j \geq 0$, và $A = C^2 + 1 - j$ với $C = p_{u''}$. Khi đó $(C - B)(C + B) = j + 1$. Thừa số $C + B$ có bậc ít nhất là $1$, vì $C$ và $B$ là monic, và $C - B \neq 0$, vì $j + 1 \neq 0$. Vậy vế trái có bậc ít nhất là $1$, còn vế phải là một hằng số khác không, mâu thuẫn.

Bây giờ cho $f = \sum_w c_w w$ là một phần tử khác không, viết thành một tổng hữu hạn trên các từ khác nhau với $c_w \neq 0$, và gọi $L$ là độ dài lớn nhất của các từ này. Các đa thức $p_w$ đôi một khác nhau, nên các hiệu của từng cặp có hữu hạn nghiệm. Chọn $i > L$ không là nghiệm của hiệu nào trong số đó. Khi đó $f e_i = \sum_w c_w e_{p_w(i)}$ là một tổng trên các vectơ cơ sở khác nhau với các hệ số khác không, nên $f e_i \neq 0$.
:::

Các phép kiểm tra của `examples/A18/density` thử khẳng định này với $511$ từ có độ dài không quá $8$. Với các từ có độ dài không quá $6$, chỉ số $i = 8$ đã phân biệt được tất cả. Vành $k\langle x, y \rangle$ không phải là vành đơn, vì các từ có độ dài ít nhất là $1$ sinh ra một iđêan thực sự. Vậy nó là nguyên thủy trái và không phải là vành đơn.

## Tự đồng cấu của một không gian có số chiều đếm được

::: example ex:prmt-end-countable (Mọi tự đồng cấu của một không gian có số chiều đếm được)
Cho $V$ là một $k$-không gian với cơ sở $e_1, e_2, \dots$, và $R = \operatorname{End}_k(V)$. Với $v = \sum_{i \leq n} a_i e_i$ có $a_n \neq 0$ và $w \in V$ bất kỳ, ánh xạ $T$ với $T e_n = a_n^{-1} w$ và $T e_i = 0$ khi $i \neq n$ thỏa $Tv = w$ và có hạng không quá $1$. Vậy $V$ là một $R$-môđun đơn, và nó trung thành.

Cho $\varphi \in \operatorname{End}_R(V)$ và $v \neq 0$. Ánh xạ $T$ ở trên với $w = v$ thỏa $Tv = v$ và có ảnh $kv$, nên $\varphi(v) = \varphi(Tv) = T\varphi(v) \in kv$. Vậy $\varphi(v) = \lambda_v v$ với mỗi $v \neq 0$. Với $v, w$ độc lập, đẳng thức $\lambda_{v+w}(v + w) = \lambda_v v + \lambda_w w$ cho $\lambda_v = \lambda_w$, và với $w = cv$, tính tuyến tính cho $\lambda_w = \lambda_v$. Vậy $\varphi$ là phép nhân với một vô hướng, và $D = k$.

Các ánh xạ có hạng hữu hạn tạo thành một iđêan $F$ của $R$, vì $\operatorname{rank}(ST)$ và $\operatorname{rank}(TS)$ không quá $\operatorname{rank} T$. Iđêan này khác $0$, và nó khác $R$, vì ánh xạ đồng nhất có hạng vô hạn. Vậy $R$ là nguyên thủy trái và không phải là vành đơn. Theo @eq:prmt-chain, nó không Artin trái.
:::

## Phép dịch chuyển hai phía

::: example ex:prmt-shift (Đại số của phép dịch chuyển hai phía)
Cho $V$ là một $k$-không gian với cơ sở $(e_n)_{n \in \mathbb{Z}}$, và cho $S e_n = e_{n+1}$. Cho $F$ là iđêan các ánh xạ có hạng hữu hạn trong $\operatorname{End}_k(V)$, và cho
$$ R = F + k[S, S^{-1}] , $$
trong đó $k[S, S^{-1}]$ là không gian con sinh bởi các lũy thừa $S^j$, $j \in \mathbb{Z}$. Vì $F$ là một iđêan của $\operatorname{End}_k(V)$, tập $R$ là một vành con. Các ánh xạ hạng một của @ex:prmt-end-countable thuộc $F$, nên $V$ là một $R$-môđun đơn, nó trung thành, và lập luận ở đó cho $D = k$. Vậy $R$ là nguyên thủy trái.

Một phần tử khác không $g(S) = \sum_{j=a}^{b} c_j S^j$ với $c_a \neq 0$ đưa $e_n$ tới một vectơ có chỉ số thấp nhất là $n + a$. Các ảnh này độc lập, nên $g(S)$ có hạng vô hạn. Vậy $F \cap k[S, S^{-1}] = 0$, và
$$ R / F \cong k[S, S^{-1}] \cong k[t, t^{-1}] . $$
Vành thương này là một miền giao hoán và không phải là trường, vì $1 + t$ không khả nghịch. Theo @prop:prmt-basic, nó không nguyên thủy trái. Vậy một vành thương của một vành nguyên thủy trái theo một iđêan khác không thì không nhất thiết nguyên thủy trái.
:::

::: check chk:prmt-examples

1. Với các toán tử @eq:prmt-free-operators, tính $x^2 y e_2$, và tìm một từ đưa $e_1$ tới $e_4$.
2. Tìm $p_w$ với $w = yx$, và kiểm tra rằng $w e_3 = e_{p_w(3)}$.
3. Trong @ex:prmt-shift, chỉ ra rằng $S - 1 \notin F$, và tìm một iđêan $P \neq F$ của $R$ chứa $F$.
:::
