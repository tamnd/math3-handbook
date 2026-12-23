---
title: "Phép đẳng luân"
source: content/G9-differential-topology/05-tubular-neighbourhoods/03-tubn-isotopy.md
source_hash: "485df51b"
translator: agent
reviewed_by: ""
---

Một sợi dây khép kín nằm trong nước. Khi bạn di chuyển sợi dây, nó kéo theo phần nước ở gần nó, còn ở xa thì nước đứng yên. Mục này chứng minh rằng mỗi chuyển động trơn của một đa tạp con compact đều có thể được mở rộng theo cách này thành một chuyển động của cả đa tạp.

## Hai loại chuyển động

Cho $M$ là một đa tạp không có biên, và cho $S$ là một đa tạp có biên hoặc không có biên.

::: definition def:tubn-isotopy (Phép đẳng luân của các phép nhúng) {lean="none: Mathlib có phép nhúng trơn dưới tên IsSmoothEmbedding, nhưng không có phép đẳng luân giữa chúng"}
Một **phép đẳng luân của các phép nhúng** từ $S$ vào $M$ là một ánh xạ trơn $F \colon S \times J \to M$, trong đó $J$ là một khoảng mở với $[0, 1] \subseteq J$, sao cho $F_t = F(\cdot, t)$ là một phép nhúng trơn với mỗi $t \in J$. Khi đó $F_0$ và $F_1$ *đẳng luân với nhau*. Hai đa tạp con *đẳng luân với nhau* nếu chúng là ảnh của hai phép nhúng đẳng luân với nhau.
:::

Điều kiện này có hai phần. Mỗi ánh xạ $F_t$ là một phép nhúng, và $F$ trơn theo cả hai biến cùng một lúc.

Nếu một ánh xạ $F$ chỉ được cho với $t \in [0, 1]$ và trơn ở đó thì $F(x, h(t))$, với hàm bậc thang trơn $h$ của @lem:pou-step, là một phép đẳng luân trên $S \times \mathbb{R}$ có cùng hai đầu. Nó là hằng theo $t$ khi $t \leq 0$ và khi $t \geq 1$. Vậy hai phép đẳng luân, một từ $F_0$ đến $F_1$ và một từ $F_1$ đến $F_2$, ghép lại thành một phép đẳng luân từ $F_0$ đến $F_2$. Do đó quan hệ đẳng luân với nhau là một quan hệ tương đương.

::: definition def:tubn-ambient-isotopy (Phép đẳng luân của không gian bao quanh) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Một **phép đẳng luân của không gian bao quanh** $M$ là một ánh xạ trơn $\Phi \colon M \times \mathbb{R} \to M$ sao cho mỗi $\Phi_t$ là một vi phôi của $M$ và $\Phi_0$ là ánh xạ đồng nhất. Nó có *giá compact* nếu có một tập compact $K \subseteq M$ với $\Phi_t(y) = y$ với mọi $t$ và mọi $y \notin K$. Khi đó ta nói rằng giá của nó nằm trong $K$.
:::

Nếu $\Phi$ là một phép đẳng luân của không gian bao quanh và $S \subseteq M$ là một đa tạp con thì $\Phi_t|_S$ là một phép đẳng luân của các phép nhúng. Câu hỏi là mỗi phép đẳng luân có dạng này hay không. Có thể lấy hợp của các phép đẳng luân của không gian bao quanh: với $\Phi$ và $\Psi$, ánh xạ $\Psi_t \circ \Phi_t$ cũng là một phép như thế, và nó kết thúc tại $\Psi_1 \circ \Phi_1$.

## Các dòng phụ thuộc vào thời gian

Ta tìm các phép đẳng luân của không gian bao quanh dưới dạng dòng của các trường thay đổi theo thời gian. Để dùng về sau, ta cho phép đa tạp có biên.

::: lemma lem:tubn-time-flow (Các trường có giá compact) {lean="none: Mathlib có dòng địa phương của các trường phụ thuộc thời gian trên không gian vectơ, nhưng không có phát biểu toàn cục cho đa tạp"}
Cho $X$ là một đa tạp có biên hoặc không có biên, và cho $K \subseteq X$ là một tập compact. Với mỗi $t \in \mathbb{R}$, cho $V_t$ là một trường vectơ trên $X$ bằng không ở ngoài $K$ và tiếp xúc với $\partial X$ tại các điểm của $\partial X$, và giả sử $V_t(x)$ trơn theo $(x, t)$. Khi đó có duy nhất một ánh xạ $\Phi \colon X \times \mathbb{R} \to X$ với
$$ \Phi_0(x) = x , \qquad \frac{\partial}{\partial t} \Phi_t(x) = V_t(\Phi_t(x)) . $$ {#eq:tubn-time-flow}
Ánh xạ này trơn, mỗi $\Phi_t$ là một vi phôi của $X$ biến $\partial X$ thành $\partial X$, và $\Phi_t(x) = x$ với $x \notin K$.
:::

::: proof
Trên $Y = X \times \mathbb{R}$ xét trường $(V_t(x), \partial/\partial t)$. Trường này không thay đổi theo thời gian và tiếp xúc với $\partial Y = \partial X \times \mathbb{R}$.

*Các đường cong địa phương.* Tại một điểm của $Y$ ở ngoài $\partial Y$ có các đường cong tích phân trong một thời gian ngắn, và chúng phụ thuộc trơn vào điểm xuất phát (@thm:vff-fundamental-flows). Tại một điểm của $\partial Y$, lấy một bản đồ vào một nửa không gian, và mở rộng trường thành một trường trơn trên một tập mở của $\mathbb{R}^{n + 1}$. Trường đã mở rộng tiếp xúc với biên của nửa không gian, nên nó có các đường cong tích phân nằm trong biên này. Các đường cong tích phân là duy nhất. Vậy một đường cong xuất phát trong nửa không gian mở không đi đến biên, và một đường cong xuất phát trên biên thì ở lại trên biên. Do đó các đường cong của trường đã mở rộng mà xuất phát trong nửa không gian thì ở lại trong đó trong một thời gian ngắn, và chúng trơn theo điểm xuất phát.

*Mọi thời điểm.* Cho $T > 0$. Như trong @lem:vff-uniform-time, với tập compact $K \times [-T, T]$ có một $\varepsilon > 0$ sao cho đường cong qua mỗi điểm của tập này tồn tại khi $|s| < \varepsilon$. Với $x \notin K$, đường cong qua $(x, t)$ là $(x, t + s)$ với mọi $s$. Vậy mỗi điểm của $X \times [-T, T]$ có một đường cong với $|s| < \varepsilon$. Thành phần thứ hai của một đường cong tối đại là thời gian. Nếu đường cong đó có một đầu hữu hạn, hãy chọn $T$ lớn hơn giá trị tuyệt đối của thời điểm tại đó. Một điểm của đường cong cách đầu này ít hơn $\varepsilon$ cho một đường cong dài hơn, mâu thuẫn. Vậy các đường cong tồn tại với mọi thời điểm, và dòng $\theta_s$ trên $Y$ trơn vì là hợp của các dòng trong thời gian ngắn.

Bây giờ $\theta_t(x, 0) = (\Phi_t(x), t)$ định nghĩa $\Phi$, và @eq:tubn-time-flow là phương trình của các đường cong tích phân. Ánh xạ ngược của $\Phi_t$ là thành phần thứ nhất của $x \mapsto \theta_{-t}(x, t)$, và thành phần này trơn. Các đường cong xuất phát trong $\partial Y$ ở lại trong $\partial Y$, với cả thời gian dương và thời gian âm.
:::

Mỗi phép đẳng luân của không gian bao quanh có giá compact đều sinh ra theo cách này, từ trường $V_t(y) = \frac{\partial}{\partial t}\Phi_t(x)$ với $x = \Phi_t^{-1}(y)$.

## Định lý mở rộng

Một phép đẳng luân $F$ của $S$ cho một vận tốc $\partial F/\partial t$ tại các điểm của đa tạp con đang chuyển động, và không cho gì ở những nơi khác. *Vết* của $F$ là ảnh của $\widehat{F}(x, t) = (F(x, t), t)$ trong $M \times J$. Trong vết, các đa tạp con ứng với những thời điểm khác nhau thì rời nhau, mặc dù trong $M$ chúng có thể gặp nhau. Vậy vận tốc là một hàm được xác định tốt trên vết. Ta mở rộng hàm này.

::: lemma lem:tubn-extend (Mở rộng hàm từ một phép dìm đơn ánh) {lean="none: Mathlib có các phân hoạch đơn vị mà chứng minh dùng, nhưng không có phát biểu nào ở dạng này"}
Cho $P$ là một đa tạp có biên hoặc không có biên, $Q$ là một đa tạp không có biên, $i \colon P \to Q$ là một phép dìm đơn ánh, và $C \subseteq P$ là một tập compact. Cho $g \colon P \to \mathbb{R}^K$ là một ánh xạ trơn. Khi đó có một ánh xạ trơn $G \colon Q \to \mathbb{R}^K$ có giá compact và thỏa mãn $G(i(p)) = g(p)$ với mọi $p \in C$.
:::

::: proof
Cho $p \in C$. Lấy một bản đồ quanh $p$, với các giá trị trong một nửa không gian nếu $p \in \partial P$. Trong bản đồ này, các ánh xạ $i$ và $g$ mở rộng trơn được ra một tập mở của $\mathbb{R}^m$, và ánh xạ $i$ đã mở rộng vẫn là một phép dìm ở gần $p$. Theo @cor:sie-local-forms, có một ánh xạ trơn $r$ từ một lân cận mở $Q'$ của $i(p)$ vào tập mở này với $r(i(p')) = p'$ với mọi $p'$ trong một lân cận $P_p$ của $p$ trong $P$. Đặt $G_p = g \circ r$ trên $Q'$. Vì $i$ đơn ánh, tập compact $i(C \setminus P_p)$ không chứa $i(p)$. Vậy $Q_p = Q' \setminus i(C \setminus P_p)$ là một lân cận mở của $i(p)$, và $G_p(i(p')) = g(p')$ với mọi $p' \in C$ có $i(p') \in Q_p$.

Các tập $Q_p$ cùng với $Q \setminus i(C)$ phủ $Q$. Với một phân hoạch đơn vị $(\psi_p)$, $\psi$ phụ thuộc phủ này, đặt $G = \sum_p \psi_p G_p$. Tại một điểm $i(p')$ với $p' \in C$, mọi hàm $G_p$ có mặt đều có giá trị $g(p')$, và $\psi = 0$. Vậy $G(i(p')) = g(p')$. Hãy nhân $G$ với một hàm trơn có giá compact và bằng $1$ trên $i(C)$.
:::

::: theorem thm:tubn-isotopy-extension (Định lý mở rộng đẳng luân) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $M$ là một đa tạp không có biên, $S$ là một đa tạp compact có biên hoặc không có biên, có số chiều tùy ý không vượt quá $\dim M$, và $F \colon S \times J \to M$ là một phép đẳng luân của các phép nhúng.

1. Có một phép đẳng luân $\Phi$ của không gian bao quanh $M$ có giá compact sao cho $\Phi_t \circ F_0 = F_t$ với mọi $t \in [0, 1]$.
2. Nếu $U \subseteq M$ là tập mở và $F_t(S) \subseteq U$ với mọi $t \in [0, 1]$ thì có thể chọn $\Phi$ có giá nằm trong $U$.
3. Cho $A \subseteq M$ là tập đóng và $O \supseteq A$ là tập mở. Giả sử với mỗi $x \in S$, hoặc $F_t(x)$ là cùng một điểm với mọi $t \in J$, hoặc $F_t(x) \notin O$ với mọi $t \in J$. Khi đó có thể chọn $\Phi$ sao cho $\Phi_t(y) = y$ với mọi $t$ và mọi $y$ trong một lân cận của $A$.
:::

Đây là **định lý mở rộng đẳng luân**. @fig:tubn-isotopy cho thấy một đường cong đóng chuyển động, và trường mà ta dựng.

::: figure fig:tubn-isotopy {fig=g9-tubn-isotopy width=1.0}
Một phép đẳng luân của một đường tròn trong mặt phẳng. (a) Các vị trí $F_t(S)$ với năm giá trị của $t$. (b) Tại một thời điểm, đường cong có vận tốc $\partial F/\partial t$ dọc theo chính nó. (c) Trường $V_t$ mở rộng vận tốc này. Nó bằng không ở ngoài đường cong nét đứt, và dòng của nó kéo cả mặt phẳng đi theo.
:::

::: proof
*Phần 1.* Cho $M \subseteq \mathbb{R}^K$. Ánh xạ $\widehat{F}(x, t) = (F(x, t), t)$ từ $S \times J$ vào $M \times J$ là đơn ánh. Nó là một phép dìm: một vectơ $(u, a)$ trong hạt nhân của vi phân của nó có $a = 0$, khi đó $d(F_t)(u) = \mathbf{0}$, nên $u = \mathbf{0}$. Áp dụng @lem:tubn-extend cho $\widehat{F}$, tập compact $S \times [0, 1]$ và hàm $\partial F/\partial t$ với các giá trị trong $\mathbb{R}^K$. Ta được một ánh xạ trơn $G \colon M \times J \to \mathbb{R}^K$ có giá compact, và ta mở rộng nó bằng $\mathbf{0}$ ra $M \times \mathbb{R}$. Gọi $V_t(y)$ là hình chiếu vuông góc của $G(y, t)$ lên $T_yM$. Đây là một trường trơn, bằng không ở ngoài $K \times \mathbb{R}$ với một tập compact $K \subseteq M$, và
$$ V_t(F_t(x)) = \frac{\partial F}{\partial t}(x, t) \qquad \text{với } x \in S , \ 0 \leq t \leq 1 , $$ {#eq:tubn-track-field}
vì vận tốc này vốn đã là một vectơ tiếp xúc của $M$. Cho $\Phi$ là dòng của @lem:tubn-time-flow. Với $x \in S$, hai đường cong $\Phi_t(F_0(x))$ và $F_t(x)$ đều là nghiệm của @eq:tubn-time-flow khi $0 \leq t \leq 1$, với cùng một điểm xuất phát. Vậy chúng bằng nhau.

*Phần 2.* Tập các $t \in J$ với $F_t(S) \subseteq U$ là mở, vì $S$ compact. Vậy $F$ là một phép đẳng luân trong đa tạp $U$ sau khi ta thu nhỏ $J$. Phần 1 trong $U$ cho một phép đẳng luân của không gian bao quanh $U$ có giá compact, và ta mở rộng phép này bằng ánh xạ đồng nhất.

*Phần 3.* Chọn một hàm trơn $\chi \colon M \to [0, 1]$ bằng $0$ trong một lân cận của $A$ và bằng $1$ ở ngoài $O$. Trường $\chi V_t$ vẫn thỏa mãn @eq:tubn-track-field. Nếu $F_t(x) \notin O$ thì $\chi = 1$ tại đó, còn nếu $F_t(x)$ không chuyển động thì cả hai vế bằng $\mathbf{0}$. Dòng của $\chi V_t$ là hằng ở những nơi $\chi = 0$.
:::

Định lý bao gồm trường hợp $\dim S = \dim M$, chẳng hạn một quả cầu đóng chuyển động trong $M$. Có thể dùng phần 2 và phần 3 cùng một lúc. Nếu $M$ là phần trong của một đa tạp $X$ có biên thì $\Phi$ mở rộng ra $X$ bằng ánh xạ đồng nhất.

::: corollary cor:tubn-complements (Các phần bù) {lean="none: Mathlib không có phép đẳng luân giữa các phép nhúng trơn"}
Cho $S_0$ và $S_1$ là hai đa tạp con compact của $M$ đẳng luân với nhau, có biên hoặc không có biên. Khi đó có một vi phôi của $M$ có giá compact và biến $S_0$ thành $S_1$. Nói riêng, $M \setminus S_0$ và $M \setminus S_1$ vi phôi với nhau.
:::

Vậy một bất biến của phần bù, chẳng hạn [[fundamental-group|nhóm cơ bản]] của nó, có thể chứng minh rằng hai đa tạp con không đẳng luân với nhau.

::: example ex:tubn-two-knots (Đường tròn và nút ba lá)
Phần bù của một đường tròn phẳng trong $\mathbb{R}^3$ có nhóm cơ bản $\mathbb{Z}$ (@prop:svk-circle-complement). Phần bù của một nút ba lá có nhóm cơ bản $\langle x, y \mid x^2 = y^3 \rangle$ (@prop:svk-trefoil), và nhóm này không giao hoán (@ex:svk-amalgam-23). Vậy không có phép đẳng luân nào từ đường tròn đến nút ba lá. Cả hai đường cong đều là ảnh của $S^1$, và hai phép nhúng đồng luân với nhau, vì mỗi ánh xạ vào $\mathbb{R}^3$ đều đồng luân với một ánh xạ hằng.
:::

## Hai cách gian lận

Cả hai giả thiết đều cần thiết: $S$ compact, và $F$ trơn theo cả hai biến. Để dựng các ví dụ, ta cần một *nút dài*, tức là một phép nhúng trơn $k \colon \mathbb{R} \to \mathbb{R}^3$ với $k(u) = (u, 0, 0)$ khi $|u| \geq 1$ và $|k(u)| \leq 1$ khi $|u| \leq 1$, sao cho phần bù của nó có cùng nhóm cơ bản với phần bù của nút ba lá.

Có một ánh xạ $k$ như thế. Lấy một nút ba lá trong $\mathbb{R}^3$, và thay một cung ngắn quanh một điểm $p$ của nó bằng một đoạn của tiếp tuyến tại đó. Nếu cung đủ ngắn thì việc này thay đổi đường cong và đạo hàm của nó rất ít, và theo @thm:trnv-stability mọi đường cong trên đường đi thẳng từ đường cong cũ đến đường cong mới đều là phép nhúng. Vậy đường cong mới đẳng luân với nút ba lá, và phần bù của nó trong $S^3 = \mathbb{R}^3 \cup \{\infty\}$ có cùng nhóm cơ bản. Phép nghịch đảo $x \mapsto p + (x - p)/|x - p|^2$ là một vi phôi của $S^3$ đổi chỗ $p$ và $\infty$. Nó biến đường cong thành một đường cong đi qua $\infty$ và là một đường thẳng ở ngoài một quả cầu. Sau một phép đồng dạng và một phép đổi tham số, ta được $k$ trong $\mathbb{R}^3$, và
$$ \mathbb{R}^3 \setminus k(\mathbb{R}) = S^3 \setminus (k(\mathbb{R}) \cup \{\infty\}) . $$ {#eq:tubn-long-knot}

::: example ex:tubn-long-knot (Một nút chạy trốn)
Với $t > 0$ đặt $F_t(u) = k(u - \tfrac1t) + (\tfrac1t, 0, 0)$, và với $t \leq 0$ đặt $F_t(u) = (u, 0, 0)$. Khi $t > 0$, ảnh là nút dài, với phần bị thắt nút nằm quanh điểm $(\tfrac1t, 0, 0)$. Ở gần một điểm $(u_0, 0) \in \mathbb{R} \times \mathbb{R}$, phần bị thắt nút ở xa khi $t$ nhỏ: nếu $|u| \leq |u_0| + 1$ và $\tfrac1t > |u_0| + 2$ thì $F_t(u) = (u, 0, 0)$. Vậy $F$ trơn trên $\mathbb{R} \times \mathbb{R}$, và mỗi $F_t$ là một phép nhúng có ảnh đóng. Đây là một phép đẳng luân từ đường thẳng đến nút dài.

Phần bù của đường thẳng có nhóm cơ bản $\mathbb{Z}$, vì $\mathbb{R}^3$ bỏ đi trục $x$ là tích của một đường thẳng và một mặt phẳng bỏ đi một điểm. Nhóm cơ bản của phần bù của $k(\mathbb{R})$ không giao hoán. Vậy không có vi phôi nào của $\mathbb{R}^3$ biến ảnh này thành ảnh kia, và không có phép đẳng luân nào của không gian bao quanh đưa $F_0$ đến $F_1$. Định lý không áp dụng được, vì $S = \mathbb{R}$ không compact. Vận tốc của các điểm của vết tăng không bị chặn khi $t \to 0$.
:::

::: example ex:tubn-pulled-knot (Một nút được kéo chặt)
Bây giờ đặt $G_t(u) = t \, k(u/t)$ với $0 < t \leq 1$, và đặt $G_0(u) = (u, 0, 0)$. Phần bị thắt nút nằm trong quả cầu bán kính $t$ quanh $\mathbf{0}$, như trong @fig:tubn-shrink. Vì $|G_t(u) - (u, 0, 0)| \leq 2t$, ánh xạ $G$ liên tục trên $\mathbb{R} \times [0, 1]$. Mỗi $G_t$ là một phép nhúng trơn. Ở ngoài quả cầu đơn vị không có gì chuyển động, nên ta có thể thêm điểm $\infty$ và được một họ các phép nhúng của đường tròn vào $S^3$. Tại $t = 1$ đó là một nút ba lá, và tại $t = 0$ đó là một đường tròn lớn. Không có vi phôi nào của $S^3$ biến đường này thành đường kia, vì nhóm cơ bản của các phần bù khác nhau.

Vậy một họ liên tục các phép nhúng trơn của một đa tạp compact $S$ không nhất thiết là một phép đẳng luân. Điều kiện bị vi phạm ở đây là tính trơn của $G$ theo cả hai biến tại $(0, 0)$. Với mỗi $t > 0$, đạo hàm $\partial G_t/\partial u = k'(u/t)$ nhận mọi giá trị mà $k'$ có. Vậy nó không có giới hạn tại $(0, 0)$.
:::

::: figure fig:tubn-shrink {fig=g9-tubn-shrink width=1.0}
Một nút được kéo vào một điểm. Đường cong $G_t$ là một bản sao thu nhỏ của nút dài, với $t = 1$, $t = 1/2$, $t = 1/4$ và $t = 0$. Mỗi đường cong đều trơn, và đường thẳng ở cuối cũng trơn. Đường tròn có bán kính $t$.
:::

Trong số chiều $2$, hình vẽ che giấu điều này. Một đường cong trong mặt phẳng có đoạn uốn lượn được thu nhỏ theo cùng cách đó cuối cùng cũng trở thành một đường thẳng, nhưng ở đó hai đường cong đẳng luân với nhau nhờ một chuyển động khác.

::: check chk:tubn-isotopy
1. Cho $F_t(x) = x + t(y - x)$ di chuyển một điểm $x$ của $\mathbb{R}^n$ đến $y$. Phần 1 của @thm:tubn-isotopy-extension mở rộng trường nào ra $\mathbb{R}^n$, và mở rộng từ đâu?
2. Tại sao hai điểm $F_0(x)$ và $F_1(x')$ có thể bằng nhau với $x \neq x'$ mà không mâu thuẫn với tính duy nhất của vận tốc?
3. Hai đường tròn rời nhau trong $\mathbb{R}^3$ có số móc nối $1$. Một cặp khác có số móc nối $0$. Có phép đẳng luân nào của $S^1 \sqcup S^1$ từ cặp này đến cặp kia không?
4. Trong @ex:tubn-long-knot, vận tốc $\partial F/\partial t$ tại điểm ở giữa phần bị thắt nút là gì?
:::
