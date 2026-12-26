---
title: "Tích của các poset"
source: content/F9-forcing/07-chain-conditions/05-pcar-product.md
source_hash: "690204ad"
translator: agent
reviewed_by: ""
---

Trong Chương 6, một poset thêm nhiều số thực cùng một lúc. Ta cũng có thể thêm chúng lần lượt từng số một: trước hết là một số thực generic $c_0$ trên $M$, sau đó là một số thực $c_1$ generic trên $M[c_0]$. Hai cách này có như nhau không? Và thứ tự có quan trọng không?

::: definition def:pcar-product (Tích của các poset)
Cho $\mathbb{P}$ và $\mathbb{Q}$ là các poset forcing. *Tích* $\mathbb{P} \times \mathbb{Q}$ của chúng là tập mọi cặp $(p, q)$ với $p \in \mathbb{P}$ và $q \in \mathbb{Q}$, với thứ tự
$$ (p, q) \le (p', q') \iff p \le p' \text{ và } q \le q' $$
và với phần tử lớn nhất $(\mathbb{1}, \mathbb{1})$. Cưỡng bức với một tích được gọi là **forcing tích**.
:::

Hai cặp $(p, q)$ và $(p', q')$ tương thích khi và chỉ khi $p$ và $p'$ tương thích, đồng thời $q$ và $q'$ tương thích. Nếu $G$ là một bộ lọc trên $\mathbb{P}$ và $H$ là một bộ lọc trên $\mathbb{Q}$, thì $G \times H$ là một bộ lọc trên $\mathbb{P} \times \mathbb{Q}$. Mỗi bộ lọc $K$ trên tích đều có dạng này. Đặt
$$ G = \{p : (p, \mathbb{1}) \in K\} , \qquad H = \{q : (\mathbb{1}, q) \in K\} . $$
Nếu $(p, q) \in K$, thì $(p, \mathbb{1})$ và $(\mathbb{1}, q)$ lớn hơn, nên $p \in G$ và $q \in H$. Ngược lại, cho $p \in G$ và $q \in H$. Khi đó $(p, \mathbb{1})$ và $(\mathbb{1}, q)$ có một mở rộng chung trong $K$. Mở rộng này nằm dưới $(p, q)$, nên $(p, q) \in K$.

::: theorem thm:pcar-product (Định lý về tích)
Cho $\mathbb{P}, \mathbb{Q} \in M$ là các poset forcing, và cho $G \subseteq \mathbb{P}$ và $H \subseteq \mathbb{Q}$.

1. Các khẳng định sau tương đương.
   - Tập $G \times H$ là generic trên $\mathbb{P} \times \mathbb{Q}$ đối với $M$.
   - Tập $G$ là generic trên $\mathbb{P}$ đối với $M$, và $H$ là generic trên $\mathbb{Q}$ đối với $M[G]$.
   - Tập $H$ là generic trên $\mathbb{Q}$ đối với $M$, và $G$ là generic trên $\mathbb{P}$ đối với $M[H]$.
2. Trong trường hợp này, $M[G \times H] = M[G][H] = M[H][G]$.
3. Trong trường hợp này, $M[G] \cap M[H] = M$.
:::

::: proof
Để đi từ tích đến $M[G]$, ta dùng một tên của một tập trù mật. Để đi ngược lại, ta lấy các tọa độ thứ hai của một tập trù mật. Phần 3 xem xét một tập mới có hạng nhỏ nhất.

*Phần 1, từ tích đến hai bước.* Cho $G \times H$ là generic đối với $M$. Khi đó $G$ và $H$ là các bộ lọc. Nếu $D \in M$ trù mật trong $\mathbb{P}$, thì $D \times \mathbb{Q}$ trù mật trong tích và thuộc $M$. Vậy $G \times H$ gặp tập này, và $G$ gặp $D$. Do đó $G$ là generic đối với $M$.

Cho $D \in M[G]$ trù mật trong $\mathbb{Q}$, và cho $\dot{D}$ là một tên của $D$. Có một $p_0 \in G$ cưỡng bức rằng $\dot{D}$ trù mật trong $\check{\mathbb{Q}}$. Trong $M$, đặt
$$ E = \{(p, q) : p \le p_0 \text{ và } p \Vdash \check{q} \in \dot{D}\} . $$
Ta khẳng định rằng $E$ trù mật dưới $(p_0, \mathbb{1})$. Cho $p_1 \le p_0$ và $q_1 \in \mathbb{Q}$. Khi đó $p_1$ cưỡng bức rằng có một phần tử của $\dot{D}$ nằm dưới $\check{q}_1$. Theo @lem:fnam-maximum và @lem:fnam-decide, có một $p_2 \le p_1$ và một $q_2 \le q_1$ trong $\mathbb{Q}$ với $p_2 \Vdash \check{q}_2 \in \dot{D}$. Vậy $(p_2, q_2) \in E$. Theo @prop:fpos-dense-below, có một cặp $(p, q) \in E$ với $p \in G$ và $q \in H$. Khi đó $q \in D$. Vậy $H$ gặp $D$.

*Phần 1, từ hai bước đến tích.* Cho $G$ là generic đối với $M$ và $H$ là generic đối với $M[G]$. Cho $D \in M$ trù mật trong $\mathbb{P} \times \mathbb{Q}$. Trong $M[G]$, đặt
$$ D^* = \{q \in \mathbb{Q} : (p, q) \in D \text{ với một } p \in G\} . $$
Tập này trù mật trong $\mathbb{Q}$. Thật vậy, cho $q_0 \in \mathbb{Q}$. Xét tập các $p \in \mathbb{P}$ sao cho có một $q \le q_0$ với $(p, q) \in D$. Tập này thuộc $M$, và trù mật trong $\mathbb{P}$. Vậy $G$ có một phần tử $p$ như vậy, và $q$ tương ứng thuộc $D^*$. Bây giờ $H$ gặp $D^*$ tại một $q$ nào đó. Có một $p \in G$ với $(p, q) \in D$. Vậy $G \times H$ gặp $D$.

Như vậy ta đã chứng minh rằng hai khẳng định đầu tiên tương đương. Ánh xạ $(p, q) \mapsto (q, p)$ là một đẳng cấu từ $\mathbb{P} \times \mathbb{Q}$ đến $\mathbb{Q} \times \mathbb{P}$ thuộc $M$. Vậy khẳng định thứ nhất và khẳng định thứ ba cũng tương đương.

*Phần 2.* Mô hình $M[G][H]$ nhận $M$ làm tập con và chứa $G \times H$, nên $M[G \times H] \subseteq M[G][H]$ theo @thm:fnam-extension. Mô hình $M[G \times H]$ nhận $M$ làm tập con và chứa $G$, nên nó nhận $M[G]$ làm tập con. Mô hình này cũng chứa $H$. Vậy $M[G][H] \subseteq M[G \times H]$. Với $M[H][G]$, chứng minh cũng như vậy.

*Phần 3.* Giả sử có một tập thuộc $M[G] \cap M[H]$ mà không thuộc $M$, và cho $x$ là một tập như vậy có hạng nhỏ nhất. Các phần tử của $x$ cũng thuộc cả hai mô hình, vì hai mô hình này bắc cầu, và chúng có hạng nhỏ hơn. Vậy $x \subseteq M$. Cho $A \in M$ là tập mọi tập thuộc $M$ có hạng nhỏ hơn hạng của $x$. Khi đó $x \subseteq A$. Lấy $\sigma \in M^{\mathbb{P}}$ và $\tau \in M^{\mathbb{Q}}$ với $x = \sigma_G = \tau_H$.

Các cặp $(p, \mathbb{1})$ và $(\mathbb{1}, q)$ biến các tên ứng với $\mathbb{P}$ và các tên ứng với $\mathbb{Q}$ thành các tên ứng với tích, với cùng các giá trị. Vậy theo @thm:fnam-truth, có một $p \in G$ và một $q \in H$ sao cho $\sigma_{G'} = \tau_{H'}$ với mỗi bộ lọc generic $G' \times H'$ đối với $M$ chứa $(p, q)$.

Ta khẳng định rằng $p$ quyết định $\check{a} \in \sigma$ với mỗi $a \in A$. Nếu không, thì có $p_1, p_2 \le p$ với $p_1 \Vdash \check{a} \in \sigma$ và $p_2 \Vdash \check{a} \notin \sigma$. Lấy một $q' \le q$ quyết định $\check{a} \in \tau$. Nếu $q'$ cưỡng bức $\check{a} \in \tau$, cho $G' \times H'$ là một bộ lọc generic với $(p_2, q') \in G' \times H'$. Khi đó $a \in \tau_{H'}$ và $a \notin \sigma_{G'}$. Kết quả này mâu thuẫn với $\sigma_{G'} = \tau_{H'}$. Nếu $q'$ cưỡng bức $\check{a} \notin \tau$, ta dùng $(p_1, q')$ theo cùng cách đó.

Vậy $x = \{a \in A : p \Vdash \check{a} \in \sigma\}$. Theo @thm:fnam-definability, tập này thuộc $M$, và ta có một mâu thuẫn.
:::

@fig:pcar-product cho thấy các mô hình của định lý.

::: figure fig:pcar-product {fig=f9-pcar-product width=0.7}
Bốn mô hình. Mỗi mũi tên là một mở rộng generic, với bộ lọc ghi bên cạnh. Cả hai đường đi từ $M$ lên đỉnh cho cùng một mô hình, và hai mô hình ở giữa chỉ có chung các tập thuộc $M$.
:::

Trong bước thứ hai, cụm từ “đối với $M[G]$” là quan trọng. Nếu chỉ biết $H$ là generic đối với $M$ thì chưa đủ.

::: pitfall
Nếu $G$ là một bộ lọc generic trên một poset không có nguyên tử $\mathbb{P}$ đối với $M$, thì $G \times G$ không là generic trên $\mathbb{P} \times \mathbb{P}$. Tập $\{(p, q) : p \perp q\}$ trù mật trong $\mathbb{P} \times \mathbb{P}$, và $G$ là một bộ lọc, nên $G \times G$ không gặp tập này. Theo cách nhìn hai bước: $G$ thuộc $M[G]$, nên nó không là generic đối với $M[G]$ (@prop:fpos-not-in-model).
:::

Thậm chí có những bộ lọc generic $G$ và $H$ đối với $M$ sao cho không có mở rộng generic nào của $M$ chứa cả hai. @exr:pcar-no-amalgam xây dựng hai bộ lọc như vậy.

## Tách một poset gồm các hàm bộ phận

Cho $I = I_0 \cup I_1$ với $I_0, I_1$ rời nhau. Ánh xạ $p \mapsto (p \restriction I_0, p \restriction I_1)$ là một đẳng cấu
$$ \operatorname{Fn}(I, J, \kappa) \cong \operatorname{Fn}(I_0, J, \kappa) \times \operatorname{Fn}(I_1, J, \kappa) . $$ {#eq:pcar-split}

::: example ex:pcar-two-cohen (Hai số thực Cohen trong một số thực Cohen)
Cho $I = \omega$, cho $I_0$ là tập các số chẵn và $I_1$ là tập các số lẻ. Cho $c$ là một số thực Cohen trên $M$: $c = \bigcup G$ với một bộ lọc generic $G$ trên $\operatorname{Fn}(\omega, 2)$. Đặt $c_0(n) = c(2n)$ và $c_1(n) = c(2n + 1)$. Chẳng hạn, nếu $c$ bắt đầu bằng $0, 1, 1, 0, 1, 1, 0, 0$, thì $c_0$ bắt đầu bằng $0, 1, 1, 0$ và $c_1$ bắt đầu bằng $1, 0, 1, 0$.

Mỗi nửa của tích đẳng cấu với $\operatorname{Fn}(\omega, 2)$. Theo @thm:pcar-product, $c_0$ là một số thực Cohen trên $M$, và $c_1$ là một số thực Cohen trên $M[c_0]$. Khẳng định rằng $c_0$ là một số thực Cohen trên $M[c_1]$ cũng đúng. Cuối cùng, $M[c] = M[c_0][c_1]$ và $M[c_0] \cap M[c_1] = M$.

Bây giờ hãy đọc kết quả này từ phía ngược lại. Nếu bạn thêm một số thực Cohen, rồi thêm số thứ hai trên mô hình mới, thì một số thực Cohen đã làm việc của cả hai. Sau $M[c_0]$ luôn còn một số thực nữa sẽ đến: $M \subsetneq M[c_0] \subsetneq M[c]$.
:::

Tương tự, tại mỗi $\alpha < \omega_2$, poset $\operatorname{Fn}(\omega_2 \times \omega, 2)$ tách thành các hàng trước $\alpha$ và phần còn lại. Vậy $M[G]$ là một mở rộng của $M[G_\alpha]$, trong đó $G_\alpha$ biết $\alpha$ hàng đầu tiên, và hàng $g_\alpha$ là một số thực Cohen trên $M[G_\alpha]$. Chương 8 và Chương 11 dùng điều này nhiều lần. Một tập thuộc $M[G]$ thường đã thuộc mô hình của một phần nhỏ, và phần còn lại của poset là một poset cùng loại.

::: check chk:pcar-product
1. Cho $\mathbb{Q}$ chỉ có phần tử $\mathbb{1}$. Khi đó @thm:pcar-product nói gì?
2. Trong @ex:pcar-two-cohen, đặt $d(n) = c_0(n) + c_1(n)$ theo modulo $2$. Chỉ ra rằng $d \notin M[c_0]$.
3. Tích của hai poset $\kappa$-đóng có là $\kappa$-đóng không?
4. Cho $c$ là một số thực Cohen, và đặt $c'(n) = 1 - c(n)$. Hàm $c'$ có là một số thực Cohen trên $M$ không? Nó có là một số thực Cohen trên $M[c]$ không?
:::
