---
title: "Trò chơi có chiến lược liên tục"
source: content/C21-game-theory/01-strategic-games/07-sgam-continuous.md
source_hash: "8f39da33"
translator: agent
reviewed_by: ""
---

Trong nhiều mô hình kinh tế, một chiến lược là một số: một sản lượng, một giá hoặc một vị trí. @def:sgam-strategic-game cho phép các tập $S_i$ vô hạn, và @def:sgam-nash-equilibrium có nghĩa với các bộ chiến lược thuần: $s$ là một cân bằng nếu $u_i(s) \ge u_i(t, s_{-i})$ với mỗi $i$ và mỗi $t \in S_i$. Trong mục này, mọi cân bằng đều là cân bằng thuần.

## Cạnh tranh Cournot

Trong **cạnh tranh Cournot**, $n$ hãng sản xuất cùng một hàng hóa. Hãng $i$ chọn một sản lượng $q_i \ge 0$, tổng sản lượng là $Q = q_1 + \dots + q_n$, và giá thị trường là $P(Q) = \max(a - b Q, 0)$, với $a, b > 0$. Mỗi đơn vị hàng tốn chi phí sản xuất $c$, với $0 < c < a$. Lợi ích của hãng $i$ là lợi nhuận của hãng, $u_i(q) = q_i \bigl( P(Q) - c \bigr)$. Ta viết $Q_{-i} = Q - q_i$.

::: proposition prop:sgam-cournot (Cân bằng Cournot) {lean="none: không dự định nối với Lean"}
1. Phản ứng tốt nhất của hãng $i$ với $Q_{-i}$ là duy nhất: $\mathrm{BR}_i(Q_{-i}) = \max \bigl( (a - c - b Q_{-i})/(2b), 0 \bigr)$.
2. Trò chơi có đúng một cân bằng. Ở cân bằng đó, mỗi hãng sản xuất $q^* = (a - c)/((n + 1) b)$, và giá là $(a + n c)/(n + 1)$.
:::

::: proof
Phần 1. Đặt $D = a - c - b Q_{-i}$. Nếu $a - b Q \ge 0$ thì $P(Q) - c = D - b q_i$; nếu không thì $P(Q) - c = -c < 0$. Nếu $D \le 0$, mọi $q_i > 0$ cho lợi nhuận âm, nên $0$ là phản ứng tốt nhất duy nhất. Nếu $D > 0$, một $q_i$ với $a - b Q < 0$ cho lợi nhuận âm, và trên các $q_i$ còn lại, lợi nhuận $q_i (D - b q_i)$ là một parabol lõm, có cực đại duy nhất tại $q_i = D/(2b)$ với giá trị $D^2/(4b) > 0$. Tại điểm này $a - b Q = c + D/2 > 0$, nên điểm này hợp lệ.

Phần 2. Cho $q$ là một cân bằng. Nếu $q_i > 0$ thì theo phần 1, $2 b q_i = a - c - b Q_{-i}$, tức là $b q_i = a - c - b Q$. Nếu mọi $q_i$ đều dương, chúng đều bằng $(a - c - b Q)/b$, và $Q = n q_i$ cho $q_i = q^*$. Nếu có một $q_j = 0$ thì theo phần 1, $b Q_{-j} \ge a - c$, nên $b Q \ge a - c$. Một hãng có $q_i > 0$ sẽ có $b q_i = a - c - b Q \le 0$, điều này không thể xảy ra; vậy mọi $q_i = 0$, và khi đó $Q_{-j} = 0$ và $\mathrm{BR}_j(0) > 0$, mâu thuẫn. Ngược lại, $q_i = q^*$ với mọi $i$ thỏa phần 1, và giá là $a - b n q^* = (a + n c)/(n + 1)$.
:::

Với một hãng, tức là độc quyền, giá là $(a + c)/2$. Khi $n$ tăng, giá giảm dần về chi phí $c$, và tổng sản lượng tăng dần đến $(a - c)/b$, là mức mà ở đó giá bằng chi phí. @fig:sgam-cournot vẽ hai phản ứng tốt nhất với $a = 10$, $b = 1$ và $c = 1$. Chúng gặp nhau tại $q_1 = q_2 = 3$, với giá $4$ và lợi nhuận $9$ cho mỗi hãng. Nếu cả hai hãng thay vào đó sản xuất $\frac94$, mỗi hãng sẽ được $\frac94 \cdot \frac92 = \frac{81}{8} > 9$; nhưng phản ứng tốt nhất với $\frac94$ là $\frac{27}{8}$, nên thỏa thuận này không bền, như trong thế lưỡng nan của người tù.

::: figure fig:sgam-cournot {fig=c21-sgam-cournot width=0.6}
Các phản ứng tốt nhất $q_1 = (9 - q_2)/2$ (màu mực) và $q_2 = (9 - q_1)/2$ (màu nhấn) của hai hãng Cournot với $a = 10$, $b = 1$ và $c = 1$. Chúng gặp nhau tại cân bằng $(3, 3)$.
:::

## Giá và vị trí

Trong cạnh tranh Bertrand, hai hãng có cùng chi phí đơn vị $c$ chọn các giá $p_1, p_2 \ge 0$, và cầu ở giá $p$ là $\max(a - p, 0)$, với $a > c$. Hãng có giá thấp hơn bán toàn bộ cầu, và khi hai giá bằng nhau thì hai hãng chia đều cầu. Bộ chiến lược $(c, c)$ là cân bằng duy nhất, với lợi nhuận $0$ cho mỗi hãng. Tại $(c, c)$, một hãng tăng giá thì không bán được gì, và một hãng hạ giá thì bán lỗ. Tại mọi bộ chiến lược khác, có một hãng được lợi nhờ đổi giá. Nếu giá thấp nhất nhỏ hơn $c$, một hãng có giá này bị lỗ và được lợi nhờ chuyển sang $c$. Nếu giá thấp nhất $p$ lớn hơn $c$ và nhỏ hơn $a$, một hãng không bán hết cầu ở giá $p$ được lợi nhờ đặt giá thấp hơn $p$ một chút. Nếu cả hai giá đều ít nhất là $a$, không ai bán được gì, và một giá nằm giữa $c$ và $a$ cho lợi nhuận. Nếu $p_1 = c < p_2$, hãng $1$ được $0$ và được lợi nhờ đặt một giá nằm giữa $c$ và $\min(p_2, a)$; trường hợp $p_2 = c < p_1$ cũng vậy. Vậy chỉ cần hai hãng là đủ để đẩy giá xuống bằng chi phí.

Trong mô hình Hotelling, hai ứng cử viên chọn các vị trí $x_1, x_2 \in [0, 1]$. Các cử tri phân bố đều trên $[0, 1]$, mỗi cử tri bầu cho ứng cử viên gần hơn, một cử tri cách đều hai người thì chia đôi phiếu của mình, và lợi ích của một ứng cử viên là tỉ lệ phiếu mà người đó nhận. Nếu $x_1 < x_2$, ứng cử viên $1$ nhận $(x_1 + x_2)/2$, và một lần dịch về phía $x_2$ làm tăng tỉ lệ này; vậy ở một cân bằng thì $x_1 = x_2 = x$, với các tỉ lệ $\frac12$. Nếu $x < \frac12$, một ứng cử viên dịch sang bên phải $x$ một chút sẽ nhận gần $1 - x > \frac12$, và trường hợp $x > \frac12$ cũng vậy. Tại $x = \frac12$, một ứng cử viên dịch đến $y \ne \frac12$ nhận $\frac12 - \frac12 \lvert y - \frac12 \rvert < \frac12$. Vậy $(\frac12, \frac12)$ là cân bằng duy nhất: cả hai ứng cử viên chọn vị trí của cử tri trung vị.

## Khi không có phản ứng tốt nhất

Khi các tập chiến lược là vô hạn, phản ứng tốt nhất không nhất thiết tồn tại. Cho một người chơi chọn $x \in [0, 1]$, với lợi ích $x$ khi $x < 1$ và lợi ích $0$ tại $x = 1$. Cận trên đúng $1$ không đạt được, nên người chơi không có phản ứng tốt nhất, và trò chơi không có cân bằng. Hai điều kiện loại bỏ vấn đề này. Nếu mỗi $S_i$ là một [[compact-set]] trong $\mathbb{R}^{d_i}$ và mỗi $u_i$ là một [[continuous-function]], thì theo @thm:extreme-value-rn, mỗi bộ chiến lược $s_{-i}$ của những người khác có một phản ứng tốt nhất. Nếu thêm nữa mỗi $S_i$ là lồi và mỗi $u_i$ là lõm theo $s_i$, hoặc chỉ tựa lõm, tức là $-u_i(\cdot, s_{-i})$ là một [[quasiconvex-function|hàm tựa lồi]], thì các phản ứng tốt nhất lập thành các tập lồi. Chương 3 chứng minh rằng các điều kiện này cho một cân bằng, nhờ một định lý [[fixed-point]] của Kakutani.

::: check chk:sgam-continuous
1. Tìm cân bằng Cournot khi $n = 3$, $a = 10$, $b = 1$ và $c = 1$, và tìm giá.
2. Trong cạnh tranh Bertrand với $c = 2$ và $a = 10$, tìm một cách đổi giá có lợi cho hãng $2$ tại bộ chiến lược $(5, 5)$.
3. Bộ $(\frac14, \frac34)$ có là một cân bằng của mô hình Hotelling không? Ứng cử viên nào được lợi nhờ đổi vị trí?
:::
