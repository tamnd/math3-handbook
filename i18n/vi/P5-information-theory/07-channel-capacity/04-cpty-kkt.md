---
title: "Khi nào một phân phối đầu vào là tốt nhất?"
source: content/P5-information-theory/07-channel-capacity/04-cpty-kkt.md
source_hash: "aafcc7d7"
translator: agent
reviewed_by: ""
---

Giả sử có người đưa cho bạn một phân phối đầu vào và nói rằng đó là phân phối tốt nhất. Bạn không thể so sánh nó lần lượt với mọi phân phối khác. Mục này đưa ra một phép kiểm tra chỉ cần một con số cho mỗi chữ cái đầu vào.

Các số này là độ phân kỳ $D(W_x \,\Vert\, q)$ của các hàng so với phân phối đầu ra $q$. Theo @eq:cpty-mean, thông tin là trung bình của các số đó. Trước hết ta xem điều gì xảy ra nếu ta thay $q$ bằng một phân phối khác $r$.

::: lemma lem:cpty-compensation (Phân phối đầu ra sai) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh, $p$ là một phân phối trên $\mathcal{X}$ với phân phối đầu ra $q = pW$, và $r$ là một phân phối trên $\mathcal{Y}$. Khi đó
$$ \sum_{x} p(x) \, D(W_x \,\Vert\, r) = I(p, W) + D(q \,\Vert\, r) , $$ {#eq:cpty-compensation}
trong đó cả hai vế có thể là $\infty$.
:::

::: proof
Trước hết giả sử có một chữ cái $y$ với $r(y) = 0 < q(y)$. Khi đó $D(q \,\Vert\, r) = \infty$. Vì $q(y) = \sum_x p(x) W(y \mid x)$, nên có một $x$ nào đó với $p(x) > 0$ và $W(y \mid x) > 0$. Vậy $D(W_x \,\Vert\, r) = \infty$, và cả hai vế đều là $\infty$.

Bây giờ giả sử $r(y) > 0$ với mỗi $y$ có $q(y) > 0$. Nếu $p(x) > 0$ và $W(y \mid x) > 0$, thì $q(y) \ge p(x) W(y \mid x) > 0$, và do đó $r(y) > 0$. Với một cặp như vậy,
$$ \log \frac{W(y \mid x)}{r(y)} = \log \frac{W(y \mid x)}{q(y)} + \log \frac{q(y)}{r(y)} , $$
và mọi số đều hữu hạn. Nhân với $p(x) W(y \mid x)$ rồi lấy tổng theo mọi cặp như vậy. Các vế trái cho vế trái của @eq:cpty-compensation. Các số hạng thứ nhất ở vế phải cho $I(p, W)$ theo @eq:cpty-mean. Các số hạng cuối cho $\sum_{y : q(y) > 0} q(y) \log \frac{q(y)}{r(y)} = D(q \,\Vert\, r)$.
:::

Vế trái là chi phí trung bình, ngoài phần entropy của mỗi hàng, của một bên đọc cho rằng phân phối đầu ra là $r$. Niềm tin $q$ là niềm tin tốt nhất, và mỗi niềm tin khác tốn thêm $D(q \,\Vert\, r)$. Một trung bình không vượt quá số lớn nhất trong các số của nó, nên với mọi phân phối $p$ và $r$, bổ đề cho
$$ I(p, W) \le \max_{x} D(W_x \,\Vert\, r) , \qquad \text{và do đó} \qquad C \le \max_{x} D(W_x \,\Vert\, r) . $$ {#eq:cpty-upper}
Mỗi phân phối $p$ cho một cận dưới $I(p, W)$ của dung lượng, và mỗi phân phối $r$ cho một cận trên. Nếu hai số này bằng nhau, thì ta đã tìm được dung lượng. Định lý sau nói rằng hai số này bằng nhau đối với một phân phối tốt nhất và đầu ra của phân phối đó.

::: theorem thm:cpty-kkt (Phép kiểm tra cho một phân phối đầu vào tốt nhất) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh và $p$ là một phân phối trên $\mathcal{X}$ với phân phối đầu ra $q = pW$. Khi đó $p$ là một phân phối đầu vào tốt nhất khi và chỉ khi có một số $K$ sao cho
$$ D(W_x \,\Vert\, q) \le K \quad \text{với mỗi } x \in \mathcal{X} , \qquad D(W_x \,\Vert\, q) = K \quad \text{nếu } p(x) > 0 . $$ {#eq:cpty-kkt}
Trong trường hợp này $K = C$.
:::

::: proof
*Điều kiện là đủ.* Giả sử @eq:cpty-kkt đúng. Theo @eq:cpty-mean, $I(p, W)$ là một trung bình của các số bằng $K$, nên $C \ge I(p, W) = K$. Và @eq:cpty-upper với $r = q$ cho $C \le K$. Vậy $p$ là một phân phối tốt nhất và $K = C$.

*Điều kiện là cần.* Cho $p$ là một phân phối tốt nhất và cố định một chữ cái $x$. Với $0 < \lambda < 1$, ta chuyển một ít trọng số sang $x$:
$$ p_\lambda = (1 - \lambda) p + \lambda \delta_x , \qquad q_\lambda = p_\lambda W = (1 - \lambda) q + \lambda W_x . $$
Thông tin của $p_\lambda$ là một trung bình của các độ phân kỳ so với $q_\lambda$. Ta tách riêng phần của $\delta_x$ và dùng @lem:cpty-compensation cho $p$ và $r = q_\lambda$:
$$ I(p_\lambda, W) = (1 - \lambda) \sum_{x'} p(x') D(W_{x'} \,\Vert\, q_\lambda) + \lambda D(W_x \,\Vert\, q_\lambda) \ge (1 - \lambda) C + \lambda D(W_x \,\Vert\, q_\lambda) . $$
Vế trái không vượt quá $C$. Trừ đi $(1 - \lambda) C$ rồi chia cho $\lambda$, ta được
$$ D(W_x \,\Vert\, q_\lambda) \le C \qquad \text{với mỗi } \lambda \in (0, 1) . $$ {#eq:cpty-lambda}

Bây giờ cho $\lambda \to 0$. Độ phân kỳ là một tổng hữu hạn theo các chữ cái $y$ có $W(y \mid x) > 0$. Mỗi số hạng thỏa mãn
$$ W(y \mid x) \log \frac{W(y \mid x)}{q_\lambda(y)} \ge W(y \mid x) \log W(y \mid x) , $$ {#eq:cpty-term}
vì $q_\lambda(y) \le 1$. Vậy không số hạng nào có thể dần tới $-\infty$. Nếu một trong các chữ cái này có $q(y) = 0$, thì $q_\lambda(y) = \lambda W(y \mid x) \to 0$, và số hạng của chữ cái đó dần tới $\infty$. Điều này mâu thuẫn với @eq:cpty-lambda. Vậy $q(y) > 0$ với mỗi $y$ có $W(y \mid x) > 0$. Khi đó mọi số hạng đều hội tụ, vì $q_\lambda(y) \to q(y) > 0$, và ta được $D(W_x \,\Vert\, q) \le C$.

Kết luận này đúng với mỗi $x$. Trung bình của các số này theo $p$ là $I(p, W) = C$. Khi mọi số đều không vượt quá $C$, trung bình của chúng chỉ có thể bằng $C$ nếu mỗi số có trọng số dương đều bằng $C$. Vậy @eq:cpty-kkt đúng với $K = C$.
:::

Phép kiểm tra có một ý nghĩa. Số $D(W_x \,\Vert\, q)$ cho biết chữ cái $x$ làm bất ngờ đến mức nào một bên đọc chỉ biết phân phối đầu ra. Nếu một chữ cái có số này lớn hơn các chữ cái khác, thì bên gửi sẽ có lợi khi dùng chữ cái đó thường xuyên hơn. Tại phân phối tốt nhất, mọi chữ cái được dùng đều tốt như nhau, và mọi chữ cái không được dùng đều không tốt hơn.

Một phân phối tốt nhất đạt tới mọi đầu ra có thể đạt tới được, như chứng minh cho thấy. Nếu $W(y \mid x) > 0$ với một $x$ nào đó, thì $q(y) > 0$, mặc dù chính chữ cái $x$ có thể có $p(x) = 0$.

::: corollary cor:cpty-minimax (Dung lượng là một bán kính) {lean="none: chưa có trong Mathlib"}
Với mỗi kênh $W$,
$$ C = \min_{q} \max_{x} D(W_x \,\Vert\, q) , $$ {#eq:cpty-minimax}
trong đó $q$ chạy trên mọi phân phối trên $\mathcal{Y}$. Có đúng một phân phối $q^*$ đạt tới giá trị nhỏ nhất. Mỗi phân phối đầu vào tốt nhất đều có phân phối đầu ra $q^*$.
:::

::: proof
Cho $p$ là một phân phối tốt nhất và $q^* = pW$. Theo @thm:cpty-kkt, $\max_x D(W_x \,\Vert\, q^*) = C$. Cho $r$ là một phân phối bất kỳ trên $\mathcal{Y}$. Theo @lem:cpty-compensation,
$$ \max_x D(W_x \,\Vert\, r) \ge \sum_x p(x) D(W_x \,\Vert\, r) = C + D(q^* \,\Vert\, r) \ge C . $$ {#eq:cpty-radius-gap}
Vậy giá trị nhỏ nhất là $C$. Nếu $r$ đạt tới giá trị này, thì $D(q^* \,\Vert\, r) = 0$ và $r = q^*$ theo @thm:mutu-nonnegative. Nếu $p'$ là một phân phối tốt nhất khác, thì phân phối đầu ra của phân phối này cũng đạt tới giá trị nhỏ nhất, theo bước thứ nhất. Vậy phân phối đầu ra đó là $q^*$.
:::

Hãy xem độ phân kỳ như một loại khoảng cách. Khi đó $q^*$ là tâm của các hàng, và $C$ là bán kính: không hàng nào ở xa tâm hơn $C$. Các hàng có trọng số dương nằm ở khoảng cách $C$. Độ phân kỳ không đối xứng, nên đây là một hình ảnh, không phải hình học. Nhưng hình ảnh này cho biết vì sao phân phối đầu ra là duy nhất trong khi phân phối đầu vào không nhất thiết duy nhất.

::: example ex:cpty-three-rows (Ba hàng và tâm của chúng)
Cho kênh có các hàng $(0.7, 0.2, 0.1)$, $(0.1, 0.8, 0.1)$ và $(0.3, 0.3, 0.4)$. Thuật toán trong @sec:cpty-blahut tìm được phân phối đầu vào và phân phối đầu ra của nó
$$ p = (0.4240, 0.4701, 0.1059) , \qquad q = (0.3756, 0.4926, 0.1318) . $$
Khi lấy nhiều chữ số hơn, cả ba độ phân kỳ $D(W_x \,\Vert\, q)$ đều bắt đầu bằng 0.328844. Theo @eq:cpty-upper, số lớn nhất trong ba số này chặn trên dung lượng, và trung bình của ba số chặn dưới dung lượng. Vậy $C = 0.32884$, chính xác tới chữ số cuối cùng.

Bây giờ thay hàng thứ ba bằng $(0.4, 0.5, 0.1)$. Phân phối tốt nhất là $(0.4822, 0.5178, 0)$ với phân phối đầu ra $q = (0.3893, 0.5107, 0.1)$. Các độ phân kỳ là 0.32198, 0.32198 và 0.00037. Độ phân kỳ của chữ cái thứ ba nhỏ hơn rất nhiều so với hai chữ cái kia, nên phép kiểm tra cho phép trọng số của chữ cái này bằng 0. Không cách dùng nào của chữ cái này có thể giúp ích.
:::

@fig:cpty-radius vẽ cả hai kênh. Đường cong bắt đầu và kết thúc trên cạnh dưới của tam giác. Các điểm nằm giữa đường cong và cạnh này có độ phân kỳ so với $q^*$ nhỏ hơn $C$.

::: figure fig:cpty-radius {fig=p5-cpty-radius width=1.0 panels=2}
Các hàng của hai kênh trong @ex:cpty-three-rows, vẽ thành các điểm trong tam giác của mọi phân phối trên ba đầu ra. Vòng tròn nhỏ là tâm $q^*$. Đường cong gồm các phân phối $r$ với $D(r \,\Vert\, q^*) = C$. Bên trái: cả ba hàng nằm trên đường cong. Bên phải: hàng thứ ba nằm bên trong, và chữ cái đầu vào của hàng này có trọng số 0.
:::

::: check chk:cpty-kkt
1. Một kênh có các hàng $(1, 0)$, $(0, 1)$ và $(\frac12, \frac12)$. Dùng phép kiểm tra để chỉ ra rằng phân phối $(\frac12, \frac12, 0)$ là tốt nhất.
2. Với kênh Z có sai số $\frac12$, lấy $r = (\frac34, \frac14)$. Bạn được cận trên nào cho $C$? Cận này cách $I(p, W)$ của phân phối đều $p$ bao xa?
3. Một kênh có phân phối tốt nhất $(\frac12, \frac12, 0)$ và $C = 0.4$, và hàng thứ ba cũng có độ phân kỳ 0.4 so với $q^*$. Điều đó có nghĩa là có một phân phối tốt nhất thứ hai không?
:::
