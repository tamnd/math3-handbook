---
title: "Phép trượt"
source: content/G9-differential-topology/07-handle-decompositions/06-hndl-slides.md
source_hash: "d7a65442"
translator: agent
reviewed_by: ""
---

Một phép đẳng luân của ánh xạ dán không làm thay đổi đa tạp (@prop:hndl-isotopy). Mặt cầu dán của một quai cũng có thể đi qua phía trên một quai khác có cùng chỉ số và đi xuống ở phía bên kia. Đó là một phép trượt. Với các ma trận, phép trượt cộng một cột vào một cột khác.

## Một phép trượt làm gì

Ta dùng một phân tích đã xếp thứ tự có các $\lambda$-quai $h_1, \dots, h_c$, $\lambda \geq 1$, được gắn cùng một lúc vào biên trên của $W_{(\lambda-1)}$ bằng các ánh xạ $\varphi_1, \dots, \varphi_c$. Cố định $i$. Gọi $Y$ là $W_{(\lambda-1)}$ với mọi $\lambda$-quai trừ $h_i$, và gọi $N$ là biên trên của $Y$. Biên này chứa các mặt cầu đai $B_j$ với $j \neq i$. Cho $\varphi_i^r$, $0 \leq r \leq 1$, là một phép đẳng luân của các ánh xạ dán trong $N$, bắt đầu tại $\varphi_i$ và kết thúc tại một ánh xạ $\varphi_i'$ có ảnh không gặp các quai khác. *Vết đi* của mặt cầu dán là
$$ F \colon [0, 1] \times S^{\lambda-1} \to N , \qquad F(r, u) = \varphi_i^r(u, 0) . $$ {#eq:hndl-track}
Ở cả hai đầu, $F$ không gặp các mặt cầu đai. Vậy các số $m_j = I(F, B_j)$ được xác định, với định hướng tích của $[0, 1] \times S^{\lambda-1}$, và các đồng luân giữ cố định hai đầu không làm thay đổi các số này.

::: definition def:hndl-slide (Phép trượt quai) {lean="none: Mathlib không có phân tích quai"}
Giả sử vết đi cắt mặt cầu đai $B_j$ tại đúng một điểm, một cách hoành, và không cắt mặt cầu đai nào khác. Khi đó ta nói rằng quai $h_i'$ có ánh xạ dán $\varphi_i'$ nhận được từ $h_i$ bằng một **phép trượt quai** qua $h_j$. *Dấu* của phép trượt là $m_j = \pm 1$.
:::

@fig:hndl-slide cho thấy trường hợp $\lambda = 1$ trong số chiều $2$. Mặt cầu dán của $h_i$ là một cặp điểm, và một trong hai điểm này di chuyển.

::: figure fig:hndl-slide {fig=g9-hndl-slide width=1.0}
Một phép trượt trong một mặt. (a) Hai dải $h_i$ và $h_j$ trên một đĩa. (b) Một đầu của $h_i$ đi lên dọc theo mép của $h_j$. Đầu này cắt mặt cầu đai của $h_j$, là mặt cầu gồm hai điểm ở giữa hai mép của $h_j$. (c) Đầu này đi xuống bên cạnh chân kia của $h_j$.
:::

Trong trường hợp tổng quát, $\varphi_i'$ có dạng như sau. Ngay trước khi cắt, một đĩa nhỏ của mặt cầu $S_i$ nằm ở gần phần giữa của một thớ $D^\lambda \times w_0$ của $h_j$, ở một phía của thớ này. Sau khi cắt, ta đẩy đĩa này ra khỏi quai theo hướng xuyên tâm, như trong chứng minh của @thm:hndl-rearrangement. Khi đó đĩa này phủ mặt cầu $S^{\lambda-1} \times w_0$, trừ một đĩa nhỏ. Vậy $S_i'$ là $S_i$ được nối bằng một ống mảnh với một bản sao song song của $S_j$.

::: proposition prop:hndl-slide (Phép trượt là phép biến đổi cột) {lean="none: Mathlib không có phân tích quai"}
Trong tình huống trên, gọi $E_{ji}$ là ma trận có phần tử $1$ ở hàng $j$ và cột $i$, và có $0$ ở mọi chỗ khác. Đặt
$$ P = I + \sum_{j \neq i} m_j E_{ji} . $$ {#eq:hndl-slide-matrix}

1. Đa tạp $W_{(\lambda)}$ vi phôi với đa tạp $W_{(\lambda)}'$ có $h_i'$ thay cho $h_i$. Vi phôi này là ánh xạ đồng nhất trên $h_i \to h_i'$ và ở ngoài một lân cận của $N$. Các quai đứng sau được gắn vào $W_{(\lambda)}'$ bằng các ánh xạ tương ứng với các ánh xạ cũ, và kết quả là $W$.
2. Các ma trận của phân tích mới là
$$ D_\lambda' = D_\lambda P , \qquad D_{\lambda+1}' = P^{-1} D_{\lambda+1} , $$ {#eq:hndl-slide-action}
và các ma trận khác không thay đổi. Vậy cột $i$ của $D_\lambda$ trở thành cột $i$ cộng với $\sum_j m_j \cdot$ cột $j$, và với mỗi $j \neq i$, hàng $j$ của $D_{\lambda+1}$ trở thành hàng $j$ trừ đi $m_j \cdot$ hàng $i$.
3. Cho $\gamma$ là một cung nhúng trong $N$ bắt đầu trên $S_i$, kết thúc trên $B_j$, không gặp $S_i$ và các mặt cầu đai ở chỗ nào khác, và không tiếp xúc với $S_i$ và $B_j$ tại hai đầu của nó. Khi đó có một phép trượt của $h_i$ qua $h_j$ dọc theo $\gamma$. Khi $2 \leq \lambda \leq n - 2$, cả hai dấu đều có thể xảy ra, và có một cung như thế nếu $S_i$ và $B_j$ nằm trong cùng một thành phần của $N$.
:::

::: proof
*Phần 1.* Theo @thm:tubn-isotopy-extension, có một phép đẳng luân $\Psi_r$ của không gian bao quanh $N$ với $\varphi_i^r = \Psi_r \circ \varphi_i$. Lấy một vành cổ $\kappa$ của $N$ trong $Y$ và một hàm trơn $\chi$ bằng $1$ ở gần $0$ và bằng $0$ khi $s \geq \delta$, rồi đặt
$$ \alpha(\kappa(p, s)) = \kappa(\Psi_{\chi(s)}(p), s) \ \text{ trên } Y , \qquad \alpha = \mathrm{id} \colon h_i \to h_i' . $$
Theo @lem:hndl-side, đây là một vi phôi $\alpha \colon Y \cup h_i \to Y \cup h_i'$. Nếu $\psi$ là ánh xạ dán của một quai đứng sau thì ta gắn quai đó vào $W_{(\lambda)}'$ bằng $\alpha \circ \psi$.

*Phần 2, ma trận $D_\lambda$.* Vết đi là một đồng luân trong $Y$. Sau khi ta đẩy hai đầu của vết đi vào $W_{(\lambda-1)}$, nó xác định một lớp $[F]$ trong $H_\lambda(Y, W_{(\lambda-1)})$. Biên của lớp này là $[S_i'] - [S_i]$, vì $1$ là điểm cuối và $0$ là điểm đầu của $[0, 1]$. Nhóm này có cơ sở gồm các $e_j$ với $j \neq i$. Như trong chứng minh của @thm:hndl-boundary-operator, hệ số tại $e_j$ là bậc của $c_j \circ F$, trong đó $c_j$ co mọi điểm ở ngoài $h_j$ thành một điểm, và bậc này là $I(F, B_j) = m_j$. Vậy $[F] = \sum_j m_j e_j$, và trong $H_{\lambda-1}(W_{(\lambda-1)})$ ta có
$$ [S_i'] = [S_i] + \sum_{j \neq i} m_j [S_j] . $$ {#eq:hndl-slide-class}
Các ảnh của những lớp này trong $C_{\lambda-1}$ là các cột của $D_\lambda'$ và $D_\lambda$.

*Phần 2, ma trận $D_{\lambda+1}$.* Ta so sánh $\alpha$ với một ánh xạ không di chuyển $Y$. Cho $g \colon Y \cup h_i \to Y \cup h_i'$ là ánh xạ đồng nhất trên $Y$, còn trên $h_i$ đặt
$$ g(x, y) = (2x, y) \in h_i' \ \text{ khi } |x| \leq \tfrac12 , \qquad g(x, y) = \varphi_i^{2 - 2|x|}\bigl( \tfrac{x}{|x|}, y \bigr) \in N \ \text{ khi } |x| \geq \tfrac12 . $$ {#eq:hndl-slide-map}
Khi $|x| = \frac12$, hai công thức khớp với nhau, và khi $|x| = 1$ ta được $\varphi_i$. Các ánh xạ $g$ và $\alpha$ đồng luân với nhau. Với $a \in [0, 1]$, trên $Y$ ta dùng $\kappa(p, s) \mapsto \kappa(\Psi_{a\chi(s)}(p), s)$. Trên $h_i$, cho phần trong, với $|x| \leq \frac{1+a}{2}$, được biến vào $h_i'$ bằng một phép đổi bán kính, và cho phần còn lại được biến bởi $\varphi_i^{r}$ với $r$ giảm từ $1$ xuống $a$. Khi $a = 0$, đây là $g$, và khi $a = 1$, đây là $\alpha$.

Vậy $\alpha$ và $g$ cảm sinh cùng các ánh xạ trong đồng điều. Ánh xạ $g$ đưa $W_{(\lambda-1)}$ vào chính nó, đưa $e_j$ đến $e_j$ khi $j \neq i$, và đưa $e_i$ đến lớp của lõi mới cùng với vết đi được chạy ngược lại. Vậy $g_* e_i = e_i' - \sum_j m_j e_j$. Ma trận của $g_*$ trong hai cơ sở này là $P^{-1}$. Nếu $S_\beta$ là mặt cầu dán của một $(\lambda+1)$-quai thì mặt cầu dán mới là $\alpha(S_\beta)$. Lớp của mặt cầu mới trong $C_\lambda' = H_\lambda(W_{(\lambda)}', W_{(\lambda-1)})$ là ảnh của lớp cũ qua $g_*$. Đây là khẳng định cho $D_{\lambda+1}'$.

*Phần 3.* Chọn một ống của $\gamma$, tức là các tọa độ $(t, v, w) \in \mathbb{R} \times \mathbb{R}^{\lambda-1} \times \mathbb{R}^{n-\lambda-1}$ ở gần $\gamma$ với $|v|, |w| < 3$ và
$$ \gamma = \{ (t, 0, 0) : 0 \leq t \leq 1 \} , \qquad S_i = \{ t = 0, w = 0 \} , \qquad B_j = \{ t = 1, v = 0 \} . $$ {#eq:hndl-finger-chart}
Một ống như thế tồn tại: phân thớ pháp của cung là tầm thường, và tại hai đầu của cung ta có thể định trước khung sao cho $v$ thuộc về $S_i$ và $w$ thuộc về $B_j$. Cho $\chi \colon [0, \infty) \to [0, 1]$ là một hàm trơn với $\chi(0) = 1$, $\chi(a) < 1$ khi $a > 0$, và $\chi(a) = 0$ khi $a \geq 1$. Phép đẳng luân
$$ (0, v, 0) \mapsto (\tfrac32 r \chi(|v|^2), v, 0) , \qquad 0 \leq r \leq 1 , $$ {#eq:hndl-finger}
của $S_i$ chỉ gặp $B_j$ khi $v = 0$ và $r = \frac23$. Vận tốc tại đó là một bội dương của $\partial/\partial t$, và các hướng $v$ tiếp xúc với mặt cầu đang di chuyển, nên giao điểm này là hoành. Theo @thm:tubn-isotopy-extension, phép đẳng luân này mở rộng được cho $\varphi_i$. Ở cuối phép đẳng luân, mặt cầu không gặp các mặt cầu đai. Như trong chứng minh của @thm:hndl-rearrangement, ta làm cho ánh xạ dán mỏng đi và đẩy nó ra khỏi mọi quai $h_j$ mà không cắt một mặt cầu đai nào. Ta được $\varphi_i'$.

Dấu là $+1$ khi và chỉ khi $(\partial/\partial t, v)$ có định hướng của lõi của $h_j$ tại điểm cuối, trong đó $v$ là một khung dương đối với $S_i$ tại điểm đầu. Cho $2 \leq \lambda \leq n - 2$. Khi đó $v$ và $w$ đều có ít nhất một tọa độ. Nếu ta đổi dấu một hướng của $v$ và một hướng của $w$ tại điểm cuối của $\gamma$ thì khung vẫn nằm trong cùng một thành phần của $\mathrm{GL}_{n-2}(\mathbb{R})$. Vậy vẫn nối được khung này với khung tại điểm đầu, và khi đó phép trượt có dấu ngược lại. Trong $N$, các mặt cầu đai có đối chiều $\lambda \geq 2$, và $S_i$ có đối chiều $n - \lambda \geq 2$. Đa tạp $N$ có số chiều $n - 1 \geq 3$. Giả sử $S_i$ và $B_j$ nằm trong cùng một thành phần của $N$. Khi đó có một đường đi từ $S_i$ đến $B_j$ mà hai đầu là các cung nhúng ngắn không tiếp xúc với $S_i$ và $B_j$. Hãy giữ nguyên đường đi này ở gần hai đầu. Như @prop:trnv-discs và nhận xét sau chứng minh của nó nói, một đồng luân nhỏ biến đường đi này thành một cung nhúng $\gamma$ chỉ gặp $S_i$ và các mặt cầu đai tại hai đầu của cung.
:::

Điều kiện về $N$ được thỏa mãn nếu biên trên của $W_{(\lambda-1)}$ liên thông và $2 \leq \lambda \leq n - 2$. Thật vậy, khi gắn các quai, ta bỏ đi các ống của các mặt cầu có đối chiều ít nhất là $2$ và dán vào các phần liên thông $D^\lambda \times S^{n-\lambda-1}$. Khi $\lambda = 1$, dấu của một phép trượt phụ thuộc vào việc đầu nào trong hai đầu của $h_i$ di chuyển và đầu này chạy qua $h_j$ theo hướng nào.

::: pitfall pit:hndl-slide-row (Hàng nào thay đổi?)
Nếu $h_i$ trượt qua $h_j$ thì cột $i$ của $D_\lambda$ thay đổi, nhưng trong $D_{\lambda+1}$ thì hàng $j$ thay đổi chứ không phải hàng $i$. Các tấm chạy qua $h_i$ bây giờ chạy qua $h_i'$ và phải quay lại qua $h_j$. Số lần chúng chạy qua $h_i$ vẫn như cũ.
:::

::: example ex:hndl-slide-klein (Hai lần xoắn nửa vòng)
Lấy một đĩa với hai dải $h_1$, $h_2$ nằm cạnh nhau, cả hai đều bị xoắn nửa vòng, và một nắp. Mặt này là chai Klein, $\mathbb{R}P^2 \# \mathbb{R}P^2$. Như trong @ex:hndl-projective-plane, nắp chạy hai lần qua mỗi dải theo cùng một hướng, nên
$$ D_1 = \begin{pmatrix} 0 & 0 \end{pmatrix} , \qquad D_2 = \begin{pmatrix} 2 \\ 2 \end{pmatrix} . $$
Hãy trượt $h_1$ qua $h_2$ với dấu $+1$. Khi đó hàng $2$ trở thành hàng $2$ trừ đi hàng $1$, và $D_2' = \begin{pmatrix} 2 \\ 0 \end{pmatrix}$. Ta đọc được $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. Dải mới $h_1'$ chạy qua hai lần xoắn nửa vòng, một lần của chính nó và một lần của $h_2$, nên nó là một dải không xoắn.
:::

## Các ma trận của một phân tích

Các phép trượt làm thay đổi các ma trận bằng các phép biến đổi sơ cấp trên cột và trên hàng. Một cách đánh số mới và một định hướng mới của một lõi hoán vị các hàng và cột và đổi dấu chúng. Cho $2 \leq \lambda \leq n - 2$, và giả sử biên trên của $W_{(\lambda-1)}$ liên thông. Khi đó với các bước này, ta nhân được $D_\lambda$ từ bên phải với $P$ và nhân được $D_{\lambda+1}$ từ bên trái với $P^{-1}$, với mỗi $P \in \mathrm{GL}_c(\mathbb{Z})$, vì các ma trận nói trên sinh ra nhóm này. Vậy các bước của dạng chuẩn Smith là các chuyển động của các quai. @sec:hndl-computing ghi lại một danh sách các bước như thế.

Còn thiếu một phép toán trên ma trận. Khi $1 \leq \lambda \leq n - 2$, ta có thể thêm vào $D_{\lambda+1}$ một hàng và một cột, với phần tử $1$ ở chỗ giao nhau và $0$ ở mọi chỗ khác. Đây là một cặp quai khử lẫn nhau.

::: proposition prop:hndl-standard-pair (Cặp chuẩn) {lean="none: Mathlib không có hàm Morse"}
Cho $W$ là một $n$-đa tạp có biên compact, $q$ là một điểm của $\partial W$, $U$ là một lân cận của $q$ trong $W$, và $0 \leq \lambda \leq n - 1$. Khi đó $W$ vi phôi với $W \cup h \cup h'$, trong đó $h$ là một $\lambda$-quai và $h'$ là một $(\lambda+1)$-quai, cả hai được gắn ở bên trong $U$. Mặt cầu dán của $h'$ gặp mặt cầu đai của $h$ tại đúng một điểm, một cách hoành. Vi phôi này là ánh xạ đồng nhất ở ngoài $U$.
:::

::: proof
Dán thêm một vành cổ ngoài. Vậy ta xét $N \times \mathbb{R}$ với $N = \partial W$ và tọa độ $t$, và xét các tọa độ $z = (x, y) \in \mathbb{R}^\lambda \times \mathbb{R}^{n-1-\lambda}$ của $N$ ở gần $q$. Bằng một phép đổi tỉ lệ, ta có thể giả sử rằng các tọa độ này tồn tại với mọi $|z| \leq R$, trong đó $R$ là một số mà ta chọn ở dưới.

*Một hàm không có điểm tới hạn.* Cho $\rho$ là một hàm trơn của $|z|^2$ với $\rho = 1$ ở gần $|z| \leq R/2$ và $\rho = 0$ ở gần $|z| = R$. Đặt $F_0 = t + \rho \cdot (|y|^2 - |x|^2)$, và mở rộng hàm này bằng $t$. Vì $\partial F_0/\partial t = 1$, không có điểm tới hạn nào.

*Hai điểm tới hạn.* Cho $u \colon \mathbb{R} \to \mathbb{R}$ là một hàm trơn với $u(t) = t^3/3 - t$ khi $|t| \leq 2$, với $u' > 0$ khi $|t| > 1$, và $u(t) = t$ khi $|t| \geq 3$. Gọi $c$ là giá trị lớn nhất của $|u(t) - t|$. Cho $\chi$ là một hàm trơn của $\sigma = |z|^2$, bằng $1$ khi $\sigma$ nhỏ, bằng $0$ khi $\sigma \geq R^2/4$, và có $|\chi'| \leq 8/R^2$. Ta chọn $R$ với $8c/R^2 < 1$. Đặt
$$ F = F_0 + \chi(|z|^2) \cdot (u(t) - t) . $$ {#eq:hndl-pair-function}
Ở ngoài giá của $\chi$, ta có $\partial F/\partial t = 1$. Trên giá này $\rho = 1$, và với $b = \chi'(|z|^2) (u(t) - t)$, $|b| < 1$, ta có
$$ \frac{\partial F}{\partial x} = 2(b - 1) \, x , \qquad \frac{\partial F}{\partial y} = 2(b + 1) \, y . $$
Vậy một điểm tới hạn có $z = 0$, và tại đó $\partial F/\partial t = u'(t)$. Các điểm tới hạn là $p = (t, z) = (1, 0)$ và $p' = (-1, 0)$. Ở gần chúng, $F = u(t) - |x|^2 + |y|^2$. Tại $p$, hàm $u$ có một cực tiểu với giá trị $-\frac23$, nên $p$ có chỉ số $\lambda$. Tại $p'$, hàm $u$ có một cực đại với giá trị $\frac23$, nên $p'$ có chỉ số $\lambda + 1$.

*Các quai.* Hàm $F - t$ bị chặn. Chọn $L$ lớn đến mức mọi tập $\{ F = \pm L \}$ nằm trong miền mà ở đó $\chi(u - t) = 0$. Trong miền này, các tập đó là các đồ thị trên $N$. Vậy $W$ cùng với phần $\{ F \leq -L \}$ của vành cổ ngoài $\{ t \geq -2L \}$, và cả $W$ cùng với phần $\{ F \leq L \}$, đều vi phôi với $W$, bằng cách đẩy dọc theo $\partial/\partial t$. Phần nằm giữa hai mức có hai điểm tới hạn, và theo @thm:hndl-morse, đa tạp thứ hai nhận được từ đa tạp thứ nhất bằng một $\lambda$-quai $h$, rồi một $(\lambda+1)$-quai $h'$. Khi $|z| \geq R$, ta có $F = t$ và trường $\partial/\partial t$, nên ở đó cả hai đa tạp đều là $W$ với cùng một vành cổ tích. Khi ép vành cổ trở lại, ta được một vi phôi là ánh xạ đồng nhất ở ngoài $U$.

*Giao điểm.* Ta cần một trường kiểu gradient. Ở gần $z = 0$, lấy $\xi = (v(t), -x, y)$ với $v(t) u'(t) > 0$ khi $t \neq \pm 1$, và với $v$ tuyến tính ở gần $\pm 1$ trong tọa độ mà ở đó $u$ là $\pm$ một bình phương cộng với một hằng số. Ở chỗ khác, lấy gradient của $F$ trong các tọa độ này, và lấy $\partial/\partial t$ ở bên ngoài, với một phân hoạch đơn vị theo $t$ và $|z|^2$. Mọi hàm đều đối xứng dưới $\mathrm{O}(\lambda) \times \mathrm{O}(n - 1 - \lambda)$, nên $\xi$ tiếp xúc với $\{ x = 0 \}$ và với $\{ y = 0 \}$. Đĩa đi lên của $p$ bắt đầu theo các hướng $t$ và $y$, nên đĩa này nằm trong $\{ x = 0 \}$. Vì cùng lý do đó, đĩa đi xuống của $p'$ nằm trong $\{ y = 0 \}$. Các điểm chung của hai đĩa nằm trên trục $z = 0$. Trên trục này, $\xi$ đi xuống theo $t$ ở giữa $p$ và $p'$, đi lên khi $t > 1$ và đi lên khi $t < -1$. Vậy đĩa đi lên của $p$ chứa các điểm có $t > -1$ của trục, và đĩa đi xuống của $p'$ chứa các điểm có $t < 1$. Trên mức $F = 0$, chỉ có điểm $t = 0$ nằm trong cả hai đĩa. Ở gần điểm này, mức có các tọa độ $z$, mặt cầu đai là $\{ x = 0 \}$ và mặt cầu dán là $\{ y = 0 \}$. Vậy hai mặt cầu cắt nhau một cách hoành.
:::

Khi $\lambda = 0$, đây là @ex:hndl-ball-pair với một 1-quai đặc biệt. Ta có thể đưa cặp này vào bất cứ chỗ nào của một phân tích. Cho $1 \leq \lambda \leq n - 2$. Khi đó ta chọn được quả cầu nhỏ ở xa mọi ánh xạ dán có chỉ số không vượt quá $n - 1$. Vậy với các định hướng thích hợp của các lõi, $D_{\lambda+1}$ có thêm một hàng mới và một cột mới, với phần tử $1$ ở chỗ giao nhau và $0$ ở mọi chỗ khác. Các ma trận kề bên có thêm một cột hoặc một hàng gồm các số không. Ta cũng có thể bỏ một cặp như thế đi.

::: check chk:hndl-slides
1. Trong @fig:hndl-slide, cho $h_i$ là dải không xoắn và $h_j$ là dải bị xoắn nửa vòng. Khi đó $h_i'$ là dải loại nào?
2. Hãy chứng tỏ rằng $D_\lambda' D_{\lambda+1}'= 0$ suy ra từ @eq:hndl-slide-action.
3. Tại sao cả hai dấu đều có thể xảy ra khi $2 \leq \lambda \leq n - 2$?
4. Một đa tạp đóng nhận thêm một cặp chuẩn mới có các chỉ số $1$ và $2$. Các ma trận $D_1$, $D_2$ và $D_3$ thay đổi như thế nào?
:::
