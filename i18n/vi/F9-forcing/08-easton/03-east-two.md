---
title: "Hai bản số và thứ tự của chúng"
source: content/F9-forcing/08-easton/03-east-two.md
source_hash: "35e5bf6d"
translator: agent
reviewed_by: ""
---

Giả sử GCH đúng trong $M$. Ta muốn có một mở rộng với cùng các bản số, mà trong đó $2^{\aleph_0} = \aleph_3$ và $2^{\aleph_1} = \aleph_5$. Với mỗi giá trị trong hai giá trị này đều có một poset, nên ta cưỡng bức hai lần. Lần nào đi trước? Bắt đầu với bản số nhỏ hơn, tức là $\aleph_0$, có vẻ tự nhiên. Ta hãy thử.

## Số thực trước

*Bước 1.* Đặt $\mathbb{P}_0 = \operatorname{Fn}(\omega_3 \times \omega, 2)$, và cho $G_0$ là một bộ lọc generic trên $\mathbb{P}_0$ đối với $M$. Theo @thm:east-one với $\kappa = \aleph_0$ và $\lambda = \aleph_3$, mô hình $M[G_0]$ có các bản số của $M$ và thỏa mãn
$$ 2^{\aleph_0} = 2^{\aleph_1} = 2^{\aleph_2} = \aleph_3 , \qquad 2^{\aleph_3} = \aleph_4 , \qquad 2^{\aleph_4} = \aleph_5 . $$

*Bước 2.* Bây giờ ta muốn có $\aleph_5$ tập con của $\omega_1$. Trong $M[G_0]$, ta lấy poset $\operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)$. Các điều kiện của poset này là đếm được, và có $2^{\aleph_0} = \aleph_3$ dãy đếm được gồm các số 0 và 1. Đây là tình huống của @ex:pcar-lost. Hàng thứ nhất của hàm generic đi qua mọi dãy trong $2^\omega \cap M[G_0]$. Vậy hàng này liệt kê $\aleph_3$ số thực trong $\omega_1$ bước, và các bản số $\aleph_2$ và $\aleph_3$ bị mất.

Theo thứ tự kia thì mọi việc đều ổn. Mệnh đề sau nói chính xác điều gì xảy ra. Trong phát biểu và trong chứng minh của mệnh đề, $\omega_n$ luôn là số thứ tự $\omega_n^M$.

::: proposition prop:east-order (Thứ tự của hai bước)
Giả sử GCH đúng trong $M$, đặt $\mathbb{P}_0 = \operatorname{Fn}(\omega_3 \times \omega, 2)$, và đặt $\mathbb{P}_1 = \operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)^M$.

1. *Số thực trước.* Cho $G_0$ là một bộ lọc generic trên $\mathbb{P}_0$ đối với $M$, đặt $\mathbb{Q} = \operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)^{M[G_0]}$, và cho $K$ là một bộ lọc generic trên $\mathbb{Q}$ đối với $M[G_0]$. Khi đó các bản số của $M[G_0][K]$ là các bản số của $M$ trừ $\omega_2$ và $\omega_3$. Trong $M[G_0][K]$, số thứ tự $\omega_4$ là bản số không đếm được thứ hai, $\omega_5$ là bản số không đếm được thứ ba, và các đẳng thức $2^{\aleph_0} = \aleph_1$ và $2^{\aleph_1} = \aleph_3$ đúng.
2. *Các tập con của $\omega_1$ trước.* Cho $H$ là một bộ lọc generic trên $\mathbb{P}_1$ đối với $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}_0$ đối với $M[H]$. Khi đó $M$ và $M[H][G]$ có cùng các bản số và cùng các độ đồng cuối. Trong $M[H][G]$, ta có $2^{\aleph_0} = \aleph_3$ và $2^{\aleph_1} = 2^{\aleph_2} = 2^{\aleph_3} = 2^{\aleph_4} = \aleph_5$.
:::

::: proof
*Phần 1, các bản số.* Ta làm việc trên mô hình $M[G_0]$. Trong mô hình này, $\mathbb{Q}$ là $\omega_1$-đóng theo @lem:pcar-fn-closed. Vậy $\omega_1$ được bảo toàn, và không có số thực mới. Cho $g_0 : \omega_1 \to 2$ là hàng thứ nhất của $\bigcup K$. Cho $x \in 2^\omega \cap M[G_0]$. Mỗi điều kiện là đếm được, nên ta mở rộng được nó thành một điều kiện ghi $x$ vào hàng $0$ tại các vị trí $\gamma + n$ với một số thứ tự giới hạn $\gamma < \omega_1$ nào đó. Vậy mỗi $x$ như thế là dãy $(g_0(\gamma + n))_{n \in \omega}$ với một $\gamma$ nào đó. Từ đó, trong $M[G_0][K]$ có một ánh xạ từ một tập con của $\omega_1$ lên $2^\omega \cap M[G_0]$. Trong $M[G_0]$, tập này có lực lượng $\omega_3$. Vậy $\omega_2$ và $\omega_3$ có lực lượng $\aleph_1$ trong $M[G_0][K]$ và bị mất.

Trong $M[G_0]$, ta có $2^{<\omega_1} = \aleph_3$. Theo @cor:pcar-fn, poset $\mathbb{Q}$ có điều kiện $\omega_4$-xích, và theo @thm:pcar-cc, mọi bản số từ $\omega_4$ trở lên được bảo toàn. Vậy chỉ có đúng $\omega_2$ và $\omega_3$ bị mất.

*Phần 1, các lũy thừa.* Các số thực của $M[G_0][K]$ là các số thực của $M[G_0]$, và tập các số thực này bây giờ có lực lượng $\aleph_1$. Vậy $2^{\aleph_0} = \aleph_1$. Các hàng của $\bigcup K$ là những tập con khác nhau của $\omega_1$, và có $|\omega_5|$ hàng. Bây giờ $\omega_5$ là bản số không đếm được thứ ba, nên $2^{\aleph_1} \ge \aleph_3$.

Để có chặn trên, ta tính trong $M[G_0]$. Công thức Hausdorff (@thm:cof-hausdorff) cho
$$ \aleph_5^{\aleph_0} = \aleph_5 \cdot \aleph_4 \cdot \aleph_3^{\aleph_0} = \aleph_5, \qquad \aleph_5^{\aleph_3} = \aleph_5 \cdot \aleph_4 \cdot \aleph_3^{\aleph_3} = \aleph_5 \cdot 2^{\aleph_3} = \aleph_5 , $$
vì $\aleph_3^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_3$. Vậy $|\mathbb{Q}| \le \aleph_5$. Ta dùng @prop:pcar-power-bound với bản số $\omega_3$ của $M[G_0]$. Trong mở rộng, $\mathcal{P}(\omega_3)$ có nhiều nhất $|\omega_5|$ phần tử. Trong mở rộng đó, $\omega_3$ có lực lượng $\aleph_1$, và $|\omega_5| = \aleph_3$. Vậy $2^{\aleph_1} \le \aleph_3$.

*Phần 2.* Theo @thm:east-one với $\kappa = \aleph_1$ và $\lambda = \aleph_5$, mô hình $M[H]$ có các bản số và các độ đồng cuối của $M$. Trong $M[H]$, CH đúng, và $2^{\aleph_n} = \aleph_5$ với $1 \le n \le 4$. Tập $\operatorname{Fn}(\omega_3 \times \omega, 2)$ trong $M$ và trong $M[H]$ là cùng một tập, vì các phần tử của tập này là hữu hạn. Poset này có ccc trong $M[H]$, cũng như trong mọi mô hình của ZFC. Vậy bước thứ hai cũng bảo toàn các bản số và các độ đồng cuối. Bước này cho $\aleph_3$ số thực khác nhau, do đó $2^{\aleph_0} \ge \aleph_3$.

Ta lại đếm các tên đẹp, lần này trong $M[H]$. Theo công thức Hausdorff, ta có
$$ \aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2 \cdot \aleph_1^{\aleph_0} = \aleph_3 \cdot 2^{\aleph_0} = \aleph_3, \qquad \aleph_3^{\aleph_n} \le (2^{\aleph_n})^{\aleph_n} = \aleph_5 \text{ với } 1 \le n \le 4 . $$
Theo @prop:pcar-power-bound, mô hình $M[H][G]$ thỏa mãn $2^{\aleph_0} \le \aleph_3$ và $2^{\aleph_n} \le \aleph_5$ với $1 \le n \le 4$. Theo chiều ngược lại, $\aleph_5$ tập con của $\omega_1$ trong $M[H]$ vẫn còn đó, nên $2^{\aleph_1} \ge \aleph_5$. Luật thứ tự cho các giá trị với $n = 2, 3, 4$. @fig:east-order so sánh hai thứ tự.
:::

::: figure fig:east-order {fig=f9-east-order width=0.95}
Hai thứ tự. Bên trái: các số thực đi trước, và sau đó poset của mô hình mới làm mất $\aleph_2$ và $\aleph_3$. Các bản số $\aleph_4$ và $\aleph_5$ của $M$ nhận các chỉ số mới. Bên phải: các tập con của $\omega_1$ đi trước, và mọi bản số vẫn là bản số.
:::

::: example ex:east-powers (Các lũy thừa khác trong mô hình tốt)
Trong $N = M[H][G]$, ta có $2^{\aleph_0} = \aleph_3$ và $2^{\aleph_1} = \aleph_5$. Chỉ riêng hai giá trị này đã xác định nhiều lũy thừa khác. Ta tính trong $N$.

- Ta có $\aleph_2^{\aleph_0} = \aleph_3$. Hai chặn là $2^{\aleph_0} \le \aleph_2^{\aleph_0} \le \aleph_3^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$.
- Ta có $\aleph_4^{\aleph_1} = \aleph_5$. Cũng như trên, $2^{\aleph_1} \le \aleph_4^{\aleph_1} \le (2^{\aleph_1})^{\aleph_1} = 2^{\aleph_1}$.
- Ta có $\aleph_4^{\aleph_0} = \aleph_4$. Ở đây $\aleph_4 > 2^{\aleph_0}$, và các chặn trong mục thứ nhất của danh sách này không áp dụng được. Công thức Hausdorff cho $\aleph_4^{\aleph_0} = \aleph_4 \cdot \aleph_3^{\aleph_0} = \aleph_4 \cdot \aleph_3$.
:::

## Poset của mô hình cũ

Theo thứ tự đúng, cả hai poset đều đến từ $M$, vì $\mathbb{P}_0$ là cùng một tập trong cả hai mô hình. Vậy @thm:pcar-product áp dụng được. Bộ lọc $G \times H$ là generic trên $\mathbb{P}_0 \times \mathbb{P}_1$ đối với $M$, và
$$ M[H][G] = M[G \times H] = M[G][H] . $$
Do đó ta cũng có thể cưỡng bức với $\mathbb{P}_0$ trước, rồi sau đó với $\mathbb{P}_1$. Cách này cho mô hình tốt. Vậy bản thân thứ tự của các bước không gây hại. Tác hại trong phần 1 đến từ cách chọn poset thứ hai. Poset $\mathbb{Q}$ chứa những điều kiện có các số thực mới của $M[G_0]$, còn $\mathbb{P}_1$ chỉ chứa những điều kiện có các số thực của $M$.

Nhưng bây giờ $\mathbb{P}_1$ là một poset lạ đối với mô hình $M[G]$. Trong $M$, poset này là $\omega_1$-đóng. Trong $M[G]$ thì không. Cho $c \in 2^\omega$ là một số thực thuộc $M[G]$ nhưng không thuộc $M$, và cho $p_n$ là điều kiện thỏa mãn $p_n(0, k) = c(k)$ với $k < n$. Mỗi $p_n$ là một hàm hữu hạn, nên thuộc $\mathbb{P}_1$. Dãy $(p_n)_{n \in \omega}$ là dãy giảm. Một cận dưới $q \in \mathbb{P}_1$ của dãy sẽ là một hàm trong $M$, và từ đó suy ra $c \in M$. Vậy dãy này không có cận dưới.

Theo @thm:pcar-closed, poset $\mathbb{P}_1$ không thêm số thực nào vào $M$. Poset này có thêm số thực vào $M[G]$ không? Ta không thể dùng @thm:pcar-closed cho $M[G]$. Phần 2 của mệnh đề đếm được nhiều nhất $\aleph_3$ số thực trong $M[G \times H]$, và kết quả này cũng không trả lời câu hỏi: một số thực mới vẫn có thể là một trong các số thực đó. Câu trả lời là không, và lý do của câu trả lời không liên quan gì đến riêng hai poset này.

::: check chk:east-two
1. Theo thứ tự sai, cho poset thứ hai là $\operatorname{Fn}(\omega_5 \times \omega_2, 2, \omega_2)$ của $M[G_0]$. Những bản số nào bị mất?
2. Tìm $2^{\aleph_2}$ trong mô hình xấu của phần 1, trong đó $\aleph_2$ là bản số $\omega_4^M$.
3. Ta muốn có $2^{\aleph_0} = \aleph_2$, $2^{\aleph_1} = \aleph_4$ và $2^{\aleph_2} = \aleph_4$. Bạn cần những bước nào, và theo thứ tự nào?
4. Tính $\aleph_7^{\aleph_1}$ trong $N$.
:::
