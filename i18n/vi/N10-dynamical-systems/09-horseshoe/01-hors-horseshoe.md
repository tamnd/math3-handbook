---
title: Móng ngựa
source: content/N10-dynamical-systems/09-horseshoe/01-hors-horseshoe.md
source_hash: "8c28521c"
translator: agent
reviewed_by: ""
---

Mục này viết móng ngựa của @fig:hors-opening thành một công thức và tìm tập các điểm ở lại trong hình vuông với mọi thời gian. Câu trả lời là tích của hai tập Cantor, vì ánh xạ tác động riêng rẽ lên hai tọa độ: nó giãn tọa độ thứ nhất và co tọa độ thứ hai.

## Giãn, gập và đặt trở lại

@fig:hors-construction dựng ánh xạ trong ba bước. Hình vuông được giãn theo thừa số $3$ theo chiều ngang và co theo thừa số $3$ theo chiều dọc. Sau đó hình chữ nhật dài được uốn ở giữa, và hai đầu được đặt trở lại ngang qua hình vuông, đầu bên phải bị lộn ngược.

::: figure fig:hors-construction {fig=n10-hors-construction panels=3 width=1.0}
Móng ngựa trong ba bước. (a) Hình vuông $S$ với các dải $V_0$, $M$ và $V_1$. (b) Giãn theo thừa số $3$ theo chiều ngang và co theo thừa số $3$ theo chiều dọc, thành hình chữ nhật $[0, 3] \times [0, \frac13]$. (c) Uốn và đặt trở lại ngang qua $S$: $V_0$ đi lên $H_0$, $M$ lên chỗ uốn, và $V_1$ lên $H_1$, lộn ngược. Các góc $a = (0, 0)$ và $b = (1, 0)$ của $S$ được theo dõi qua các bước; $f(a) = a$ và $f(b) = (0, 1)$.
:::

::: definition def:hors-horseshoe (Ánh xạ móng ngựa)
Cho $S = [0, 1]^2$, và cắt nó thành các dải thẳng đứng $V_0 = [0, \frac13] \times [0, 1]$, $M = (\frac13, \frac23) \times [0, 1]$ và $V_1 = [\frac23, 1] \times [0, 1]$. **Ánh xạ móng ngựa** $f \colon S \to \mathbb{R}^2$ là
$$ f(x, y) = \begin{cases} \big( 3x, \ \frac13 y \big) & \text{on } V_0 , \\ \big( 1 + r \cos\theta, \ \frac12 + r \sin\theta \big) , \quad \theta = 3\pi (x - \frac12) , \ r = \frac12 - \frac13 y , & \text{on } M , \\ \big( 3 - 3x, \ 1 - \frac13 y \big) & \text{on } V_1 . \end{cases} $$ {#eq:hors-map}
Tập bất biến $\Lambda$ của nó là tập các điểm $p \in S$ sao cho có một dãy $(p_k)_{k \in \mathbb{Z}}$ các điểm của $S$ với $p_0 = p$ và $f(p_k) = p_{k+1}$ với mọi $k$.
:::

Ba công thức trùng nhau ở chỗ các dải gặp nhau. Tại $x = \frac13$ góc là $\theta = -\frac{\pi}{2}$, và công thức ở giữa cho $(1, \frac13 y)$, chính là công thức thứ nhất ở đó; tại $x = \frac23$ cả hai cho $(1, 1 - \frac13 y)$. Vậy $f$ liên tục, và nó là đơn ánh. Nó biến $V_0$ lên dải nằm ngang $H_0 = [0, 1] \times [0, \frac13]$ và $V_1$ lên $H_1 = [0, 1] \times [\frac23, 1]$. Dải giữa đi lên nửa hình vành khăn có tâm $(1, \frac12)$ và các bán kính $\frac16$ và $\frac12$. Trên $M$ góc nằm ngặt giữa $-\frac{\pi}{2}$ và $\frac{\pi}{2}$, nên ảnh nằm trong nửa mặt phẳng $x > 1$, ở ngoài $S$. Do đó
$$ f(S) \cap S = H_0 \cup H_1 , \qquad f^{-1}(x, y) = \begin{cases} \big( \frac13 x, \ 3y \big) & \text{on } H_0 , \\ \big( 1 - \frac13 x, \ 3 - 3y \big) & \text{on } H_1 . \end{cases} $$ {#eq:hors-inverse}
Trên $V_0$ đạo hàm là ma trận đường chéo với các phần tử $3$ và $\frac13$, và trên $V_1$ là ma trận với $-3$ và $-\frac13$. Cả hai có định thức $1$.

Ánh xạ không khả vi trên các đường thẳng $x = \frac13$ và $x = \frac23$, nơi chỗ uốn gặp các mảnh thẳng. Một chỗ uốn trơn giữ các công thức afin trên các dải rộng hơn $x \le \frac13 + \epsilon$ và $x \ge \frac23 - \epsilon$, với các phần thêm vào được $f$ gửi sang bên phải $x = 1$, sẽ xóa các góc. Khi đó $f$ mở rộng thành một vi phôi của mặt phẳng. Không điều gì dưới đây phụ thuộc vào chỗ uốn, vì các điểm quan trọng không bao giờ đi vào $M$.

Các điểm bất động được tìm theo từng dải. Trên $V_0$ các phương trình $3x = x$ và $\frac13 y = y$ cho $(0, 0)$. Trên $V_1$ các phương trình $3 - 3x = x$ và $1 - \frac13 y = y$ cho $(\frac34, \frac34)$. Chỗ uốn không có điểm bất động, vì ảnh của nó nằm ở ngoài $S$.

## Từng tọa độ một

Cho $T$ là ánh xạ lều có độ dốc $3$ trên $[0, \frac13] \cup [\frac23, 1]$:
$$ T(t) = 3t \quad (0 \le t \le \tfrac13) , \qquad T(t) = 3 - 3t \quad (\tfrac23 \le t \le 1) . $$ {#eq:hors-tent}
Theo @eq:hors-map, tọa độ thứ nhất của $f(x, y)$ là $T(x)$ với mọi điểm của $V_0 \cup V_1$, dù $y$ là gì. Theo @eq:hors-inverse, tọa độ thứ hai của $f^{-1}(x, y)$ là $T(y)$ với mọi điểm của $H_0 \cup H_1$. Vậy tương lai của một điểm được quyết định bởi tọa độ thứ nhất của nó, và quá khứ bởi tọa độ thứ hai.

Cho $K_n$ là tập các $t \in [0, 1]$ với $T^k(t) \in [0, \frac13] \cup [\frac23, 1]$ khi $0 \le k < n$. Khi đó $K_n = C_n$, bước thứ $n$ của tập Cantor của @def:cpt-cantor-set. Thật vậy $K_0 = [0, 1] = C_0$. Một điểm $t$ nằm trong $K_{n+1}$ khi $t \le \frac13$ và $3t \in K_n$, hoặc $t \ge \frac23$ và $3 - 3t \in K_n$, nên
$$ K_{n+1} = \tfrac13 K_n \cup \big( 1 - \tfrac13 K_n \big) . $$
Mỗi $C_n$ đối xứng qua $t \mapsto 1 - t$, bằng quy nạp từ @eq:cpt-cantor-step. Vậy $1 - \frac13 C_n = \frac23 + \frac13 (1 - C_n) = \frac23 + \frac13 C_n$, và bằng quy nạp $K_n = C_n$ với mọi $n$.

::: proposition prop:hors-product-cantor (Tập bất biến của móng ngựa)
Cho $C$ là tập Cantor.

1. Một điểm $p = (x, y)$ của $S$ có $f^k(p) \in S$ với mọi $k \ge 0$ đúng khi $x \in C$. Khi đó $f^k(p) \in V_0 \cup V_1$ với mọi $k \ge 0$.
2. Một điểm $p = (x, y)$ của $S$ có một quỹ đạo ngược trong $S$, tức các điểm $p_{-k} \in S$ với $p_0 = p$ và $f(p_{-k-1}) = p_{-k}$ với mọi $k \ge 0$, đúng khi $y \in C$.
3. $\Lambda = C \times C$. Nó compact, $f(\Lambda) = \Lambda$, và $\Lambda$ đồng phôi với $C$.
:::

::: proof
1. Vì $f(M)$ không cắt $S$, điểm $f^{k+1}(p)$ chỉ có thể nằm trong $S$ nếu $f^k(p)$ nằm trong $V_0 \cup V_1$. Khi quỹ đạo còn ở trong $V_0 \cup V_1$, tọa độ thứ nhất của $f^k(p)$ là $T^k(x)$. Vậy $f^k(p) \in S$ với $k \le n$ đúng khi $x \in K_n = C_n$, và quỹ đạo ở lại trong $S$ mãi mãi đúng khi $x \in \bigcap_n C_n = C$.
2. Một điểm của $S$ có một nghịch ảnh trong $S$ đúng khi nó nằm trong $f(S) \cap S = H_0 \cup H_1$, và khi đó nghịch ảnh là duy nhất, cho bởi @eq:hors-inverse, với tọa độ thứ hai $T(y)$. Điểm nằm trong $H_0 \cup H_1$ đúng khi $y \in [0, \frac13] \cup [\frac23, 1]$. Lập luận của phần 1, với $y$ và $f^{-1}$, cho khẳng định.
3. Theo phần 1 và 2, $\Lambda = C \times C$, là tập compact vì $C$ compact (@thm:cpt-cantor-set). Nếu $(p_k)$ là một dãy cho $p$ trong @def:hors-horseshoe, thì $(p_{k+1})$ là một dãy cho $f(p)$ và $(p_{k-1})$ là một dãy cho $p_{-1}$, với $f(p_{-1}) = p$. Vậy $f(\Lambda) = \Lambda$. Cuối cùng $C$ đồng phôi với $\Sigma_2$ theo @prop:symb-cantor, và $\Sigma_2 \times \Sigma_2$ đồng phôi với $\Sigma_2$ qua ánh xạ xen kẽ hai dãy, $(s, t) \mapsto s_0 t_0 s_1 t_1 \ldots$. Vậy $\Lambda$ đồng phôi với $C$.
:::

@fig:hors-cantor-product vẽ bước thứ tư $C_4 \times C_4$ cùng một vài quỹ đạo tuần hoàn. Các điểm bất động $(0, 0)$ và $(\frac34, \frac34)$ nằm trong $\Lambda$, vì $\frac34 = 0.2020\ldots$ trong cơ số $3$ chỉ có các chữ số $0$ và $2$ (@prop:cpt-cantor-digits). Mục tiếp theo tìm mọi điểm tuần hoàn từ mã của chúng.

::: figure fig:hors-cantor-product {fig=n10-hors-cantor-product panels=1 width=0.9}
Tập bất biến $\Lambda = C \times C$ của móng ngựa, vẽ bằng $256$ hình vuông của $C_4 \times C_4$, với $C_4$ trên cả hai trục. Được đánh dấu là các điểm bất động $(0, 0)$ và $(\frac34, \frac34)$, quỹ đạo $\{ (\frac{3}{10}, \frac{9}{10}), (\frac{9}{10}, \frac{3}{10}) \}$ có chu kỳ $2$, và hai quỹ đạo có chu kỳ $3$ qua $(\frac{3}{28}, \frac{27}{28})$ và $(\frac{3}{13}, \frac{9}{13})$, vẽ rỗng.
:::

Hầu hết các điểm của $S$ đều rời đi. Các điểm ở lại trong $n$ bước tới tạo thành $C_n \times [0, 1]$, có diện tích $(\frac23)^n$. Vậy tập các điểm có quỹ đạo thuận ở lại trong $S$ có diện tích $0$, và $\Lambda$ cũng vậy. Móng ngựa không hút gì cả. Nó là một tập kiểu yên ngựa, mà các quỹ đạo đi qua gần nó trong một thời gian dài rồi mới rời đi.

::: check chk:hors-horseshoe
1. Tính $f(\frac14, \frac12)$ và $f(\frac56, \frac13)$. Điểm $(\frac14, \frac12)$ có nghịch ảnh trong $S$ không?
2. Chứng minh rằng $\frac14 \in C$, bằng cách lặp $T$. Điểm nào trong các điểm $(\frac14, \frac14)$, $(\frac14, \frac12)$ và $(\frac12, \frac14)$ nằm trong $\Lambda$?
3. Diện tích của tập các điểm của $S$ ở lại trong $S$ trong hai bước tới và một bước lùi là bao nhiêu?
:::
