---
title: "Đa tạp Grassmann và các ô Schubert"
source: content/G11-characteristic-classes/01-classifying-spaces/04-clsp-grassmannians.md
source_hash: "9a661d86"
translator: agent
reviewed_by: ""
---

Trong mục này $\mathbb{F}$ là $\mathbb{R}$ hoặc $\mathbb{C}$, và $d = 1$ hoặc $d = 2$ là số chiều của nó trên $\mathbb{R}$. Tích trên $\mathbb{F}^N$ là $\langle x, y \rangle = \sum_i x_i \bar{y}_i$, như trong Mục 1.2. Ta xem $\mathbb{F}^j$ là tập các vectơ của $\mathbb{F}^N$ có các tọa độ sau tọa độ thứ $j$ bằng $0$, và $e_1, \dots, e_N$ là cơ sở chính tắc.

## Các đa tạp Grassmann hữu hạn chiều

Một *khung* gồm $k$ vectơ trong $\mathbb{F}^N$ là một danh sách $x = (x_1, \dots, x_k)$ gồm các vectơ trực chuẩn. Các khung tạo thành *đa tạp Stiefel* $V_k(\mathbb{F}^N)$, một tập con đóng và bị chặn của $(\mathbb{F}^N)^k$, nên nó compact. Tập $\operatorname{Gr}_k(\mathbb{F}^N)$ gồm các không gian con $k$ chiều của $\mathbb{F}^N$ mang tôpô thương của ánh xạ $q \colon V_k(\mathbb{F}^N) \to \operatorname{Gr}_k(\mathbb{F}^N)$, $q(x) = \operatorname{span}(x_1, \dots, x_k)$. Khi $k = 1$, đây là $\mathbb{R}P^{N-1}$ hoặc $\mathbb{C}P^{N-1}$, với tôpô của G5. Với một khung $x$, ma trận
$$ P(x) = \sum_{i=1}^k x_i x_i^* , \qquad P(x) v = \sum_{i=1}^k \langle v, x_i \rangle x_i , $$
là phép chiếu trực giao lên $q(x)$. Ở đây $x_i$ là một cột và $x_i^*$ là chuyển vị liên hợp của nó.

*Phân thớ tự nhiên* là $\gamma_k(\mathbb{F}^N) = \{ (Q, v) \in \operatorname{Gr}_k(\mathbb{F}^N) \times \mathbb{F}^N : v \in Q \}$, với ánh xạ $(Q, v) \mapsto Q$, như trong @def:vbd-tautological. Thớ trên điểm $Q$ là bản thân phẳng $Q$ (từ đây, một *phẳng* là một không gian con $k$ chiều, tức là một điểm của đa tạp Grassmann).

Phép bao hàm $\mathbb{F}^N \subseteq \mathbb{F}^{N+1}$ cho các phép bao hàm $\operatorname{Gr}_k(\mathbb{F}^N) \subseteq \operatorname{Gr}_k(\mathbb{F}^{N+1})$. Gọi $\mathbb{F}^\infty$ là hợp của các $\mathbb{F}^N$, và gọi $\operatorname{Gr}_k(\mathbb{F}^\infty)$ là hợp của các $\operatorname{Gr}_k(\mathbb{F}^N)$, tức là tập các không gian con $k$ chiều của $\mathbb{F}^\infty$. Khi trường đã rõ, ta viết $\operatorname{Gr}_k$. Mỗi hợp mang tôpô cuối: một tập là đóng khi và chỉ khi nó cắt mỗi tầng theo một tập đóng (@def:tmap-final). Phân thớ $\gamma_k$ là hợp của các $\gamma_k(\mathbb{F}^N)$, cũng với tôpô cuối. Bổ đề sau so sánh các tích với các hợp này. Mục 1.5 và Mục 1.8 dùng lại nó.

::: lemma lem:clsp-union-products (Tích của các hợp) {lean="none: Mathlib có các đối giới hạn trong TopCat và LocallyCompactSpace, nhưng không có phát biểu này"}
Cho $X_1 \subseteq X_2 \subseteq \cdots$ và $Y_1 \subseteq Y_2 \subseteq \cdots$ là các không gian Hausdorff compact địa phương, mỗi không gian là một không gian con của không gian kế tiếp. Cho $X = \bigcup_n X_n$ và $Y = \bigcup_n Y_n$ mang tôpô cuối.

1. Nếu mỗi $X_n$ đóng trong $X_{n+1}$, thì mỗi $X_n$ là một không gian con đóng của $X$.
2. Tôpô tích trên $X \times Y$ là tôpô cuối của các không gian con $X_n \times Y_n$.

Dãy hằng $Y_n = Y$ cũng được cho phép.
:::

::: proof
*Phần 1.* Cho $C$ là một tập đóng trong $X_n$. Với $m \geq n$, tập $C$ đóng trong $X_m$, vì $X_n$ đóng trong $X_m$. Với $m < n$, tập $C \cap X_m$ đóng trong không gian con $X_m$ của $X_n$. Vậy $C$ đóng trong $X$. Phép bao hàm $X_n$ vào $X$ liên tục, nên $X_n$ mang tôpô con. Nó là tập đóng, theo cùng lập luận với $C = X_n$.

*Phần 2.* Các phép bao hàm $X_n \times Y_n \to X \times Y$ liên tục, nên mỗi tập mở của tích cắt mỗi $X_n \times Y_n$ theo một tập mở. Để chứng minh chiều ngược lại, cho $W \subseteq X \times Y$ cắt mỗi $X_n \times Y_n$ theo một tập mở $W_n$, và cho $(x, y) \in W \cap (X_m \times Y_m)$. Trong một không gian Hausdorff compact địa phương $Z$, mỗi tập compact $K$ nằm trong một tập mở $O$ có một tập compact $K'$ với $K \subseteq \operatorname{int} K' \subseteq K' \subseteq O$. Thật vậy, $K$ và $Z^* \setminus O$ là hai tập đóng rời nhau trong không gian Hausdorff compact $Z^*$ của @thm:tcpt-one-point. Theo @thm:sax-compact-normal, chúng có các lân cận mở rời nhau $V$ và $V'$, và bao đóng $K'$ của $V$ trong $Z^*$ là compact và nằm trong $Z^* \setminus V' \subseteq O$. Vậy có các tập compact $K_m \subseteq X_m$ và $L_m \subseteq Y_m$ lần lượt là lân cận của $x$ và của $y$, với $K_m \times L_m \subseteq W_m$. Cho $n > m$, và giả sử đã dựng được $K_{n-1} \times L_{n-1} \subseteq W_{n-1}$. Vì $W_{n-1} \subseteq W_n$, tập compact $K_{n-1} \times L_{n-1}$ nằm trong tập mở $W_n$ của $X_n \times Y_n$. Mỗi điểm của nó có một tích các tập mở chứa điểm đó và nằm trong $W_n$. Với mỗi $a \in K_{n-1}$ cố định, hữu hạn tích như vậy phủ $\{ a \} \times L_{n-1}$. Giao $A_a$ của các thừa số thứ nhất của chúng và hợp $B_a$ của các thừa số thứ hai của chúng thỏa mãn $\{ a \} \times L_{n-1} \subseteq A_a \times B_a \subseteq W_n$. Hữu hạn tập $A_a$ phủ $K_{n-1}$. Hợp $A$ của chúng và giao $B$ của các tập $B_a$ tương ứng là các tập mở, với $K_{n-1} \subseteq A$, $L_{n-1} \subseteq B$ và $A \times B \subseteq W_n$. Lấy các tập compact $K_n$ và $L_n$ với $K_{n-1} \subseteq \operatorname{int}_{X_n} K_n \subseteq K_n \subseteq A$, và tương tự cho $L_n$. Gọi $A_\infty$ là hợp của các tập $\operatorname{int}_{X_n} K_n$, và $B_\infty$ là hợp của các tập $\operatorname{int}_{Y_n} L_n$. Với $j < n$ ta có $\operatorname{int}_{X_j} K_j \subseteq K_j \subseteq \operatorname{int}_{X_n} K_n$. Vậy $A_\infty \cap X_n$ là hợp của các tập mở $X_n \cap \operatorname{int}_{X_j} K_j$ của $X_n$ với $j \geq n$, và $A_\infty$ mở trong $X$. Tương tự, $B_\infty$ mở trong $Y$. Các tập $K_n \times L_n$ tăng theo $n$, nên $A_\infty \times B_\infty \subseteq \bigcup_n K_n \times L_n \subseteq W$, và $(x, y) \in A_\infty \times B_\infty$. Vậy $W$ là tập mở.
:::

::: proposition prop:clsp-tautological (Các phân thớ tự nhiên) {lean="none: Mathlib có Bundle.Trivialization, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}

1. Không gian $\operatorname{Gr}_k(\mathbb{F}^N)$ là compact và Hausdorff. Ánh xạ $q(x) \mapsto P(x)$ là một phép đồng phôi lên một tập đóng gồm các ma trận.
2. Phân thớ $\gamma_k(\mathbb{F}^N)$ là một phân thớ vectơ hạng $k$ trên $\operatorname{Gr}_k(\mathbb{F}^N)$.
3. Mỗi $\operatorname{Gr}_k(\mathbb{F}^N)$ là một không gian con đóng của $\operatorname{Gr}_k(\mathbb{F}^\infty)$. Không gian toàn phần của $\gamma_k$ là một không gian con đóng của $\operatorname{Gr}_k(\mathbb{F}^\infty) \times \mathbb{F}^\infty$, và $\gamma_k$ là một phân thớ vectơ hạng $k$ trên $\operatorname{Gr}_k(\mathbb{F}^\infty)$.
:::

::: proof
*Phần 1.* Không gian $\operatorname{Gr}_k(\mathbb{F}^N)$ là ảnh của không gian compact $V_k(\mathbb{F}^N)$, nên nó compact. Ma trận $P(x)$ chỉ phụ thuộc vào phẳng $q(x)$, và phẳng này là ảnh của $P(x)$. Vậy ánh xạ $q(x) \mapsto P(x)$ được định nghĩa tốt và là đơn ánh, và nó liên tục theo @thm:spq-quotient-universal. Hai phẳng khác nhau có hai phép chiếu khác nhau, và nghịch ảnh của hai lân cận rời nhau của hai ma trận này là hai tập mở rời nhau. Vậy $\operatorname{Gr}_k(\mathbb{F}^N)$ là Hausdorff, và @thm:tcpt-homeomorphism cho phần còn lại. Từ đây ta đồng nhất một phẳng $Q$ với phép chiếu của nó, một ma trận phụ thuộc liên tục vào $Q$.

*Phần 2.* Cố định một phẳng $Q_0$, với phép chiếu $\pi_0$. Với một phẳng $Q$, đặt
$$ L_Q = Q \pi_0 + (I - Q)(I - \pi_0) . $$
Ma trận này phụ thuộc liên tục vào $Q$, và $L_{Q_0} = I$. Đặt $U = \{ Q : \det L_Q \neq 0 \}$, một tập mở chứa $Q_0$. Ma trận $L_Q$ biến $Q_0$ vào $Q$ và biến $Q_0^\perp$ vào $Q^\perp$. Với $Q \in U$, nó là đơn ánh, nên nó biến $Q_0$ lên $Q$, vì hai số chiều bằng nhau. Ánh xạ $h(Q, w) = (Q, L_Q w)$ từ $U \times Q_0$ vào phần của $\gamma_k(\mathbb{F}^N)$ nằm trên $U$ là liên tục và song ánh, và tuyến tính trên mỗi thớ. Nghịch đảo $(Q, v) \mapsto (Q, L_Q^{-1} v)$ của nó liên tục, vì nghịch đảo của một ma trận phụ thuộc liên tục vào ma trận đó. Một cơ sở của $Q_0$ biến $h$ thành một tầm thường hóa địa phương.

*Phần 3.* Phép bao hàm $\operatorname{Gr}_k(\mathbb{F}^N) \to \operatorname{Gr}_k(\mathbb{F}^{N+1})$ là liên tục và đơn ánh. Miền xác định của nó compact và đích của nó Hausdorff, nên nó là một phép đồng phôi lên một tập đóng. Phần 1 của @lem:clsp-union-products cho khẳng định thứ nhất. Tập $\gamma_k$ cắt $\operatorname{Gr}_k(\mathbb{F}^N) \times \mathbb{F}^N$ theo $\gamma_k(\mathbb{F}^N)$, là tập đóng gồm các điểm có $Q v = v$. Theo phần 2 của bổ đề, $\gamma_k$ đóng trong tích. Khi đó một tập $C \subseteq \gamma_k$ cắt mỗi $\gamma_k(\mathbb{F}^N)$ theo một tập đóng thì đóng trong tích, nên tôpô cuối của $\gamma_k$ là tôpô con.

Để chứng minh tính tầm thường địa phương, cố định $Q_0 \in \operatorname{Gr}_k(\mathbb{F}^{N_0})$. Với $N \geq N_0$, gọi $U_N$ là tập $U$ của phần 2 trong $\operatorname{Gr}_k(\mathbb{F}^N)$. Nếu $Q \subseteq \mathbb{F}^N$, thì ma trận $L_Q$ trong $\mathbb{F}^{N+1}$ là ma trận $L_Q$ trong $\mathbb{F}^N$ thêm một số $1$ trên đường chéo. Vậy $U_N = U_{N+1} \cap \operatorname{Gr}_k(\mathbb{F}^N)$, và hợp $U$ của các $U_N$ là tập mở. Một tập $W \subseteq U$ cắt mỗi $U_N$ theo một tập mở của $U_N$ thì mở trong $\operatorname{Gr}_k(\mathbb{F}^\infty)$, nên $U$ mang tôpô cuối của các $U_N$. Mỗi $U_N$ là tập mở trong một không gian Hausdorff compact, nên nó là không gian Hausdorff compact địa phương. Theo phần 2 của @lem:clsp-union-products, $U \times Q_0$ mang tôpô cuối của các tập $U_N \times Q_0$. Các ánh xạ $h$ của phần 2 với mọi $N$ tạo thành một ánh xạ $h \colon U \times Q_0 \to \gamma_k$. Ánh xạ này liên tục trên mỗi $U_N \times Q_0$, nên nó liên tục. Phần của $\gamma_k$ nằm trên $U$ là tập mở, nên tương tự nó mang tôpô cuối của các phần của nó nằm trên các tập $U_N$. Nghịch đảo của $h$ liên tục trên mỗi phần này, nên nó cũng liên tục.
:::

## Các ô Schubert

Với một phẳng $P \in \operatorname{Gr}_k(\mathbb{F}^N)$, số chiều của $P \cap \mathbb{F}^j$ đi từ $0$ tại $j = 0$ đến $k$ tại $j = N$. Ở mỗi bước, nó tăng nhiều nhất $1$, vì $P \cap \mathbb{F}^{j-1}$ là hạt nhân của tọa độ thứ $j$ trên $P \cap \mathbb{F}^j$.

::: definition def:clsp-schubert-symbol (Ký hiệu Schubert) {lean="none: Mathlib có Nat.Partition, nhưng không có ký hiệu Schubert"}
**Ký hiệu Schubert** của một phẳng $P \in \operatorname{Gr}_k(\mathbb{F}^N)$ là danh sách $\sigma = (\sigma_1, \dots, \sigma_k)$ với
$$ \sigma_i = \min \{ j : \dim (P \cap \mathbb{F}^j) \geq i \} , \qquad 1 \leq \sigma_1 < \sigma_2 < \cdots < \sigma_k \leq N . $$
Với mỗi danh sách $\sigma$ như vậy, *ô Schubert* $e(\sigma)$ là tập các phẳng có ký hiệu $\sigma$, và $n(\sigma) = d \sum_i (\sigma_i - i)$. Ta viết $\tau \leq \sigma$ nếu $\tau_i \leq \sigma_i$ với mọi $i$.
:::

Ký hiệu này không phụ thuộc vào $N$: một phẳng trong $\mathbb{F}^N$ có cùng ký hiệu trong $\mathbb{F}^{N+1}$. Mỗi phẳng có đúng một ký hiệu, nên các ô $e(\sigma)$ rời nhau và phủ đa tạp Grassmann.

::: lemma lem:clsp-rotation (Phép quay từ một vectơ đơn vị đến một vectơ đơn vị khác) {lean="none: Mathlib có Matrix.unitaryGroup, nhưng không có ánh xạ này"}
Cho $u, v \in \mathbb{F}^N$ là các vectơ đơn vị với $\langle u, v \rangle$ thực và $\langle u, v \rangle \neq -1$. Định nghĩa
$$ R(u, v) x = x - \frac{\langle x, u + v \rangle}{1 + \langle u, v \rangle} (u + v) + 2 \langle x, u \rangle v . $$
Khi đó $R(u, v)$ tuyến tính, giữ nguyên tích, biến $u$ thành $v$, và giữ cố định mỗi vectơ trực giao với $u$ và $v$. Nó phụ thuộc liên tục vào $(u, v)$, và $R(u, u) = I$.
:::

::: proof
Đặt $c = \langle u, v \rangle$. Ánh xạ này tuyến tính theo $x$, và liên tục theo $(u, v, x)$ tại những nơi $1 + c \neq 0$. Một vectơ $x$ trực giao với $u$ và $v$ được giữ cố định. Vì $\langle u, u + v \rangle = 1 + c$, ta được $R u = u - (u + v) + 2 v = v$. Nếu $u = v$, thì $R x = x - \langle x, u \rangle 2u + 2 \langle x, u \rangle u = x$. Nếu hai vectơ $u$ và $v$ phụ thuộc tuyến tính, thì $v = \lambda u$, và khi đó $c = \bar{\lambda}$ là số thực, nên $\lambda = \pm 1$, và $\lambda = 1$ vì $c \neq -1$. Vậy ta xét $u$ và $v$ độc lập tuyến tính. Ta có $\langle v, u + v \rangle = 1 + c$, nên $R v = 2 c v - u$. Khi đó $\langle R u, R u \rangle = 1$, $\langle R u, R v \rangle = 2c - c = c$ và $\langle R v, R v \rangle = 4 c^2 - 4 c^2 + 1 = 1$, với $c$ thực. Vậy $R$ giữ nguyên tích trên $\operatorname{span}(u, v)$. Nó biến bao tuyến tính này vào chính nó và giữ cố định phần bù trực giao của bao tuyến tính đó, nên nó giữ nguyên tích trên $\mathbb{F}^N$.
:::

Vậy $R(u, v)$ là trực giao hoặc unita, và nghịch đảo của nó là toán tử liên hợp của nó. Bây giờ gọi $H_m$ là nửa mặt cầu đóng gồm các vectơ đơn vị $x \in \mathbb{F}^m$ với $x_m$ thực và $x_m \geq 0$. Ánh xạ $x \mapsto (x_1, \dots, x_{m-1})$ là một phép đồng phôi từ $H_m$ lên hình cầu đơn vị đóng của $\mathbb{F}^{m-1} = \mathbb{R}^{d(m-1)}$, với nghịch đảo $y \mapsto (y, \sqrt{1 - |y|^2})$. Phần trong của hình cầu ứng với các điểm có $x_m > 0$. Với một ký hiệu $\sigma$, đặt
$$ E(\sigma) = \{ x \in V_k(\mathbb{F}^N) : x_i \in H_{\sigma_i} \text{ với } i = 1, \dots, k \} , $$
tập các *khung bậc thang*, và gọi $E^\circ(\sigma)$ là tập con của nó gồm các khung có mỗi tọa độ $(x_i)_{\sigma_i}$ dương.

::: theorem thm:clsp-schubert (Các ô Schubert) {lean="none: Mathlib có Topology.CWComplex, nhưng không có đa tạp Grassmann và không có ô Schubert"}

1. Với mỗi ký hiệu $\sigma$, có một phép đồng phôi từ hình cầu đóng $D^{n(\sigma)}$ lên $E(\sigma)$ biến hình cầu mở lên $E^\circ(\sigma)$. Ánh xạ $q$ biến $E^\circ(\sigma)$ song ánh lên $e(\sigma)$, và biến $E(\sigma) \setminus E^\circ(\sigma)$ vào hợp của các ô $e(\tau)$ với $\tau \leq \sigma$ và $\tau \neq \sigma$.
2. Với các ánh xạ đặc trưng này, $\operatorname{Gr}_k(\mathbb{F}^N)$ là một phức CW hữu hạn có các ô $e(\sigma)$, với số chiều $n(\sigma)$. Số chiều của nó là $d k (N - k)$. Nó là một phức con của $\operatorname{Gr}_k(\mathbb{F}^{N+1})$.
3. Không gian $\operatorname{Gr}_k(\mathbb{F}^\infty)$ là một phức CW có các ô $e(\sigma)$ với mọi ký hiệu, và tôpô của nó là tôpô cuối của các tầng. Mỗi tập con compact của nó nằm trong một $\operatorname{Gr}_k(\mathbb{F}^N)$ nào đó. Nó là paracompact và Hausdorff.
:::

::: proof
*Kế hoạch.* Phần 1 chứng minh bằng quy nạp theo $k$: phép quay $R$ đưa $x_1$ đến $e_{\sigma_1}$, và phần còn lại của khung trở thành một khung bậc thang trong $\mathbb{F}^{N-1}$. Phần 2 dán các ô theo từng số chiều một, bằng @lem:cw-recognize. Phần 3 so sánh các khung $n$ chiều với các tầng.

*Một tích các hình cầu.* Cho $a, b \geq 0$. Với $p = (y, z) \in \mathbb{R}^a \times \mathbb{R}^b$, đặt $\mu(p) = \max(|y|, |z|)$, nên $|p| / \sqrt{2} \leq \mu(p) \leq |p|$. Ánh xạ $h(p) = (\mu(p) / |p|) p$, với $h(0) = 0$, là một song ánh từ $D^a \times D^b$ lên $D^{a + b}$, với nghịch đảo $p \mapsto (|p| / \mu(p)) p$. Cả hai ánh xạ liên tục ở ngoài $0$, và liên tục tại $0$ vì $|h(p)| \leq |p|$ và $|h^{-1}(p)| \leq \sqrt{2} |p|$. Tập $\{ \mu < 1 \}$, tức là tích của các hình cầu mở, đi lên hình cầu mở.

*Phần 1, hình cầu.* Khi $k = 1$, ta có $E(\sigma) = H_{\sigma_1}$, và $n(\sigma) = d (\sigma_1 - 1)$. Cho $k \geq 2$, đặt $s = \sigma_1$, và đặt $\sigma' = (\sigma_2 - 1, \dots, \sigma_k - 1)$, một ký hiệu cho các phẳng $(k-1)$ chiều trong $\mathbb{F}^{N-1}$. Với $x \in E(\sigma)$, số $\langle x_1, e_s \rangle = (x_1)_s$ là số thực không âm, nên $\rho = R(x_1, e_s)$ được định nghĩa. Hai vectơ $x_1$ và $e_s$ nằm trong $\mathbb{F}^s$. Vậy $\rho$ biến $\mathbb{F}^j$ vào chính nó với $j \geq s$, và nó không thay đổi các tọa độ sau tọa độ thứ $s$. Với $i \geq 2$, đặt $y_i = \rho x_i$. Các vectơ này trực chuẩn và trực giao với $\rho x_1 = e_s$, nên tọa độ thứ $s$ của chúng bằng $0$. Ngoài ra $y_i \in \mathbb{F}^{\sigma_i}$, và $(y_i)_{\sigma_i} = (x_i)_{\sigma_i}$, vì $\sigma_i > s$. Xóa tọa độ thứ $s$ của $y_i$, và gọi kết quả là $z_i \in \mathbb{F}^{N-1}$. Khi đó $z = (z_2, \dots, z_k) \in E(\sigma')$, với $(z_i)_{\sigma_i - 1} = (x_i)_{\sigma_i}$. Ánh xạ $\Theta(x) = (x_1, z)$ từ $E(\sigma)$ vào $H_s \times E(\sigma')$ là liên tục. Nghịch đảo của nó đặt lại một số $0$ vào vị trí $s$ trong mỗi $z_i$ và áp dụng $R(x_1, e_s)^{-1}$, một ma trận liên tục theo $x_1$. Cùng các tính chất đó của $R$ cho thấy kết quả nằm trong $E(\sigma)$. Vậy $\Theta$ là một phép đồng phôi, và nó biến $E^\circ(\sigma)$ lên tích của phần trong của $H_s$ với $E^\circ(\sigma')$. Vì $n(\sigma) = d (s - 1) + n(\sigma')$, phép quy nạp theo $k$ và tích các hình cầu cho phép đồng phôi cần tìm.

*Phần 1, ô.* Cho $x \in E^\circ(\sigma)$ và $P = q(x)$. Cho một vectơ $w = \sum_j a_j x_j$, và cho $j$ là chỉ số lớn nhất với $a_j \neq 0$. Khi đó $w_{\sigma_j} = a_j (x_j)_{\sigma_j} \neq 0$, vì $x_l \in \mathbb{F}^{\sigma_l}$ và $\sigma_l < \sigma_j$ với $l < j$. Vậy $P \cap \mathbb{F}^{\sigma_i - 1}$ nằm trong $\operatorname{span}(x_1, \dots, x_{i-1})$, còn $P \cap \mathbb{F}^{\sigma_i}$ chứa $x_1, \dots, x_i$. Vậy $P$ có ký hiệu $\sigma$. Ngược lại, cho $P \in e(\sigma)$. Khi đó $P \cap \mathbb{F}^{\sigma_i - 1}$ có số chiều $i - 1$ trong không gian $P \cap \mathbb{F}^{\sigma_i}$ có số chiều $i$. Các vectơ đơn vị của $P \cap \mathbb{F}^{\sigma_i}$ trực giao với $P \cap \mathbb{F}^{\sigma_i - 1}$ là các bội $\lambda x_i$ của một vectơ trong số đó, với $|\lambda| = 1$. Tọa độ thứ $\sigma_i$ của chúng khác $0$, vì nếu không thì chúng nằm trong $P \cap \mathbb{F}^{\sigma_i - 1}$. Vậy có đúng một vectơ trong số đó, là $x_i$, có tọa độ này dương. Với $j < i$, vectơ $x_j$ nằm trong $P \cap \mathbb{F}^{\sigma_i - 1}$, nên $x_1, \dots, x_k$ trực chuẩn. Chúng tạo thành một khung trong $E^\circ(\sigma)$ với $q(x) = P$. Mỗi khung trong $E^\circ(\sigma)$ nằm trên $P$ đều có dạng này, vì $x_1, \dots, x_{i-1}$ sinh ra $P \cap \mathbb{F}^{\sigma_i - 1}$ theo lập luận thứ nhất. Vậy $q$ là một song ánh từ $E^\circ(\sigma)$ lên $e(\sigma)$.

*Phần 1, biên.* Cho $x \in E(\sigma)$ với $(x_i)_{\sigma_i} = 0$ tại một chỉ số $i$ nào đó, và gọi $\tau$ là ký hiệu của $q(x)$. Với mỗi $j$, các vectơ $x_1, \dots, x_j$ nằm trong $\mathbb{F}^{\sigma_j}$, nên $\tau_j \leq \sigma_j$. Với $j = i$, chúng nằm trong $\mathbb{F}^{\sigma_i - 1}$, nên $\tau_i < \sigma_i$.

*Phần 2.* Gọi $Z^n$ là hợp của các ô $e(\sigma)$ với $n(\sigma) \leq n$. Theo phần 1, nó là hợp của hữu hạn tập compact $q(E(\sigma))$ với $n(\sigma) \leq n$, nên nó đóng. Gọi $\Phi_\sigma \colon D^{n(\sigma)} \to Z^n$ là ánh xạ nhận được khi áp dụng phép đồng phôi của phần 1 rồi áp dụng $q$. Định nghĩa $g$ trên $Z^{n-1} \sqcup \bigsqcup_{n(\sigma) = n} D^n$ bằng phép bao hàm và các ánh xạ $\Phi_\sigma$. Ánh xạ này liên tục và toàn ánh lên $Z^n$. Nó đơn ánh trên các hình cầu mở, với các ảnh rời nhau và rời $Z^{n-1}$. Nó biến các mặt cầu biên vào $Z^{n-1}$. Vậy $g(x) = g(y)$ khi và chỉ khi $x$ và $y$ được dán với nhau bởi các ánh xạ dán $\Phi_\sigma$ trên $S^{n-1}$. Theo @lem:cw-recognize, $Z^n$ nhận được từ $Z^{n-1}$ bằng cách dán các ô $n$ chiều. Nói riêng, $q$ biến $E^\circ(\sigma)$ đồng phôi lên $e(\sigma)$, theo @lem:cw-attach. Ký hiệu lớn nhất là $(N - k + 1, \dots, N)$, với $n(\sigma) = d k (N - k)$. Một ký hiệu cho $\mathbb{F}^N$ cũng là một ký hiệu cho $\mathbb{F}^{N+1}$, với cùng tập $E(\sigma)$, nên $\operatorname{Gr}_k(\mathbb{F}^N)$ là một phức con.

*Phần 3.* Một ô $e(\sigma)$ có số chiều nhiều nhất $n$ thỏa mãn $\sigma_k - k \leq \sum_i (\sigma_i - i) \leq n$, nên nó nằm trong $\operatorname{Gr}_k(\mathbb{F}^{k+n})$. Vậy khung $n$ chiều của hợp là khung $n$ chiều của phức hữu hạn $\operatorname{Gr}_k(\mathbb{F}^{k+n})$, một không gian con đóng của hợp theo @prop:clsp-tautological. Ngược lại, $\operatorname{Gr}_k(\mathbb{F}^N)$ nằm trong khung $m$ chiều với $m = d k (N - k)$, như một tập đóng. Vậy một tập cắt mỗi khung theo một tập đóng khi và chỉ khi nó cắt mỗi tầng theo một tập đóng. Điều này cho các điều kiện 1 đến 3 của @def:cw-complex. Theo @thm:cw-compact-finite, một tập compact chỉ gặp hữu hạn ô, nên nó nằm trong $\operatorname{Gr}_k(\mathbb{F}^N)$, với $N$ là số $\sigma_k$ lớn nhất của các ô này. Khẳng định cuối là @prop:clsp-cw-paracompact.
:::

Phép rút gọn hàng trên khung bậc thang cho một mô tả trực tiếp của ô mở. Mỗi phẳng $P \in e(\sigma)$ có đúng một cơ sở $w_1, \dots, w_k$ với $w_i \in \mathbb{F}^{\sigma_i}$, $(w_i)_{\sigma_i} = 1$ và $(w_i)_{\sigma_j} = 0$ khi $j \neq i$. Các tọa độ tự do của các hàng $w_i$ là các phần tử $(w_i)_l$ với $l < \sigma_i$ và $l \neq \sigma_j$ với mọi $j$, và có $\sum_i (\sigma_i - i)$ tọa độ như vậy. Đây là dạng bậc thang rút gọn của một ma trận hạng $k$, và gói Go `examples/G11/schubert` tính nó.

::: example ex:clsp-gr24 (Các ô của các phẳng trong không gian bốn chiều)
Đa tạp $\operatorname{Gr}_2(\mathbb{R}^4)$ có $\binom{4}{2} = 6$ ký hiệu. Theo thứ tự của chương này, chúng là
$$ (1, 2), \ (1, 3), \ (2, 3), \ (1, 4), \ (2, 4), \ (3, 4) , $$
với các số chiều $0, 1, 2, 2, 3, 4$. @fig:clsp-cells vẽ chúng. Ô $(1, 2)$ là điểm $\mathbb{R}^2$, và $(3, 4)$ là ô mở gồm các phẳng $P$ với $P \cap \mathbb{R}^2 = 0$. Một phẳng trong ô $(2, 4)$ cắt $\mathbb{R}^1$ theo $0$, cắt $\mathbb{R}^2$ theo một đường thẳng, và cắt $\mathbb{R}^3$ cũng chỉ theo đường thẳng này. Cơ sở bậc thang rút gọn của nó là cặp hàng của
$$ \begin{pmatrix} s & 1 & 0 & 0 \\ t & 0 & w & 1 \end{pmatrix} , \qquad (s, t, w) \in \mathbb{R}^3 , $$
nên các điểm của ô tương ứng với các điểm của $\mathbb{R}^3$. Quá trình Gram-Schmidt biến hai hàng này thành khung bậc thang của ô. Biên của $E(2, 4)$ đi vào các ô của các ký hiệu nằm dưới $(2, 4)$, đó là $(1, 2)$, $(1, 3)$, $(2, 3)$ và $(1, 4)$.
:::

::: figure fig:clsp-cells {fig=g11-clsp-cells width=0.97}
Sáu ô Schubert của $\operatorname{Gr}_2(\mathbb{R}^4)$, theo thứ tự $(1, 2)$, $(1, 3)$, $(2, 3)$, $(1, 4)$, $(2, 4)$, $(3, 4)$ từ trái sang phải. Mỗi ô cho thấy mẫu của ma trận bậc thang rút gọn của nó, với số $1$ tại các vị trí $\sigma_i$ và một dấu sao tại mỗi phần tử tự do, và số chiều của nó ở bên dưới. Một đoạn thẳng nối $\tau$ với $\sigma$ khi $\tau \leq \sigma$ và hai số chiều hơn kém nhau $1$, nên biên của mỗi ô nằm trong các ô ở dưới nó.
:::

::: corollary cor:clsp-cell-count (Đếm các ô) {lean="none: Mathlib có Nat.Partition, nhưng không có ô Schubert"}
Cho $r \geq 0$. Số ô có số chiều $d r$ trong $\operatorname{Gr}_k(\mathbb{F}^N)$ bằng số phân hoạch của $r$ thành nhiều nhất $k$ số hạng, mỗi số hạng nhiều nhất $N - k$. Trong $\operatorname{Gr}_k(\mathbb{F}^\infty)$, số đó bằng số phân hoạch của $r$ thành nhiều nhất $k$ số hạng. Không có ô nào ở các số chiều khác, và $\operatorname{Gr}_k(\mathbb{F}^N)$ có tất cả $\binom{N}{k}$ ô.
:::

::: proof
Cho ký hiệu $\sigma$ ứng với danh sách $\lambda = (\sigma_k - k, \sigma_{k-1} - (k-1), \dots, \sigma_1 - 1)$. Vì $\sigma_{i+1} \geq \sigma_i + 1$, danh sách này không tăng. Các phần tử của nó nằm giữa $0$ và $N - k$, và tổng của chúng là $r = n(\sigma) / d$. Các phần tử khác $0$ tạo thành một phân hoạch của $r$ thành nhiều nhất $k$ số hạng, mỗi số hạng nhiều nhất $N - k$. Ngược lại, một phân hoạch như vậy, được thêm các số $0$ cho đủ $k$ phần tử, cho lại $\sigma_i = \lambda_{k+1-i} + i$. Một ký hiệu là một tập con có $k$ phần tử của $\{ 1, \dots, N \}$, nên có $\binom{N}{k}$ ký hiệu. Trong hợp, $N$ không có cận.
:::

Với $\operatorname{Gr}_2(\mathbb{R}^4)$, theo thứ tự của các ký hiệu, các phân hoạch là $\emptyset$, $1$, $1 + 1$, $2$, $2 + 1$ và $2 + 2$. Các số hạng của chúng là số dấu sao trong các hàng của các ma trận của @fig:clsp-cells. Khi $k = 1$, có một ô ở mỗi số chiều $d r$, như trong @prop:cw-projective.

## Các phẳng có định hướng

*Đa tạp Grassmann có định hướng* $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ là tập các phẳng trong $\operatorname{Gr}_k(\mathbb{R}^N)$ cùng với một định hướng. Nó mang tôpô thương của ánh xạ $\tilde{q}$ biến một khung thành bao tuyến tính của nó với định hướng của khung đó. Gọi $\rho$ là ánh xạ quên định hướng, và với một khung $x$, gọi $x'$ là khung $(-x_1, x_2, \dots, x_k)$, có định hướng kia.

Không gian $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ là compact, và $\rho$ là một phủ hai lá. Thật vậy, cho $s$ là một ánh xạ liên tục từ một tập mở $U \subseteq \operatorname{Gr}_k(\mathbb{R}^N)$ vào tập các khung với $q s = \mathrm{id}$. Một tầm thường hóa địa phương của $\gamma_k$ và quá trình Gram-Schmidt cho các ánh xạ như vậy gần mỗi điểm. Ánh xạ $U \times \{ \pm 1 \} \to \rho^{-1}(U)$ biến $(Q, 1)$ thành $\tilde{q} s(Q)$ và biến $(Q, -1)$ thành $\tilde{q} s(Q)'$ là liên tục và song ánh. Nghịch đảo của nó biến $\tilde{q}(x)$ thành $q(x)$ cùng với dấu của $\det ( \langle x_i, s_j(q(x)) \rangle )$. Nghịch đảo này liên tục, vì hợp thành của nó với $\tilde{q}$ liên tục trên tập mở $\tilde{q}^{-1} \rho^{-1}(U)$. Hai điểm có ảnh khác nhau qua $\rho$ có các lân cận rời nhau lấy từ $\operatorname{Gr}_k(\mathbb{R}^N)$, và hai điểm khác nhau trên cùng một phẳng (hai định hướng của nó) thì nằm trên hai lá khác nhau. Vậy không gian này là Hausdorff.

Các ánh xạ $\tilde{q}$ và $x \mapsto \tilde{q}(x')$ trên $E(\sigma)$ cho hai ô nằm trên mỗi ô Schubert. Các ô mở của chúng rời nhau, cùng nhau chúng tạo thành $\rho^{-1}(e(\sigma))$, và biên của chúng đi vào nghịch ảnh qua $\rho$ của các ô nhỏ hơn. Vậy chứng minh của @thm:clsp-schubert làm cho $\widetilde{\operatorname{Gr}}_k(\mathbb{R}^N)$ thành một phức CW hữu hạn có $2 \binom{N}{k}$ ô, và làm cho hợp $\widetilde{\operatorname{Gr}}_k$ theo mọi $N$ thành một phức CW. Phân thớ $\tilde{\gamma}_k = \rho^* \gamma_k$ có thớ $P$ trên một phẳng có định hướng $P$, với định hướng của $P$. Khung $s$ trên một lá và khung $s'$ trên lá kia cho các tầm thường hóa địa phương bảo toàn định hướng. Vậy $\tilde{\gamma}_k$ là một phân thớ có định hướng. Khi $k = 1$, không gian $\widetilde{\operatorname{Gr}}_1(\mathbb{R}^N)$ là mặt cầu $S^{N-1}$, phủ hai lá của $\mathbb{R}P^{N-1}$.

::: check chk:clsp-grassmannians

1. Tìm ký hiệu Schubert của phẳng trong $\mathbb{R}^4$ sinh bởi $(1, 1, 0, 0)$ và $(0, 0, 1, 1)$, và tìm cơ sở bậc thang rút gọn của nó.
2. Vì sao chứng minh của @thm:clsp-schubert cần $\langle x_1, e_s \rangle \neq -1$, và vì sao điều này đúng trên $E(\sigma)$?
3. Đa tạp $\operatorname{Gr}_2(\mathbb{C}^\infty)$ có bao nhiêu ô có số chiều $4$, và những ký hiệu nào cho các ô đó?
:::
