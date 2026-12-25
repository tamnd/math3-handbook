---
title: "Varifold"
source: content/N20-geometric-measure-theory/10-varifolds-allard/02-vrfd-varifolds.md
source_hash: "d9a85cef"
translator: agent
reviewed_by: ""
---

Gọi $\mathbf{G}(n, m)$ là tập các không gian con $m$ chiều của $\mathbb{R}^n$. Với $S \in \mathbf{G}(n, m)$, gọi $P_S$ là phép chiếu trực giao lên $S$. Ta đồng nhất $S$ với ma trận $P_S$. Các ma trận $P$ với $P^T = P$, $P^2 = P$ và vết $m$ tạo thành một tập ma trận đóng và bị chặn, nên $\mathbf{G}(n, m)$ là một không gian mêtric compact. Ta dùng chuẩn $|A| = \sqrt{\operatorname{tr}(A^T A)}$. Khi đó $|P_S|^2 = m$, và
$$ |P_S - P_T|^2 = 2m - 2 \operatorname{tr}(P_S P_T) = 2 \operatorname{tr}(P_S P_{T^\perp}) . $$ {#eq:vrfd-plane-distance}
Với hai đường thẳng trong mặt phẳng tạo góc $\beta$, đại lượng này là $2 \sin^2 \beta$.

::: definition def:vrfd-varifold (Varifold) {lean="none: Mathlib has no varifolds"}
Một **varifold** $m$ chiều trong $U$ là một độ đo Radon $V$ trên $U \times \mathbf{G}(n, m)$. *Độ đo trọng lượng* (weight) của nó là độ đo Radon $\lVert V \rVert$ trên $U$ với
$$ \lVert V \rVert(A) = V(A \times \mathbf{G}(n, m)) . $$ {#eq:vrfd-weight}
Một dãy $V_j$ hội tụ tới $V$ nếu $\int \psi \, dV_j \to \int \psi \, dV$ với mỗi $\psi \in C_c(U \times \mathbf{G}(n, m))$.
:::

Trọng lượng của một tập là *khối lượng* của nó. Giá của $\lVert V \rVert$ là tập đóng tương đối nhỏ nhất trong $U$ mang toàn bộ trọng lượng. Nhân tử $\mathbf{G}(n, m)$ là compact, nên $\lVert V_j \rVert \to \lVert V \rVert$ theo nghĩa yếu-sao khi $V_j \to V$: hãy lấy các hàm $\psi$ không phụ thuộc vào $S$.

Các mặt cho ta các varifold. Cho $M \subset U$ là $m$-khả trường, và cho $\theta \colon M \to (0, \infty)$ là đo được với $\int_{M \cap K} \theta \, d\mathcal{H}^m < \infty$ với mỗi tập compact $K \subset U$. Tập $M$ có mặt phẳng tiếp xúc tại hầu hết mọi điểm. Để thấy điều này, hãy cắt $M$ thành đếm được mảnh nằm trong các tập con compact của $U$ và có $\theta \ge \frac1i$ với một $i$ nào đó. Mỗi mảnh có độ đo hữu hạn, và @thm:rcfb-tangent áp dụng được cho nó; các mảnh có cùng mặt phẳng ở chỗ chúng chồng lên nhau theo @cor:rcfb-locality.

::: definition def:vrfd-rectifiable (Varifold khả trường và varifold nguyên) {lean="none: Mathlib has no varifolds"}
Cho $M$ và $\theta$ như trên. Độ đo $V = \mathbf{v}(M, \theta)$ với
$$ \int \psi \, dV = \int_M \psi(x, T_xM) \, \theta(x) \, d\mathcal{H}^m(x) \qquad \text{với } \psi \in C_c(U \times \mathbf{G}(n, m)) $$ {#eq:vrfd-rectifiable}
là một **varifold khả trường** với *số bội* $\theta$. Nó là một *varifold nguyên* nếu $\theta(x)$ là một số nguyên dương với $\mathcal{H}^m$-hầu hết mọi $x \in M$. Ta viết $\mathbf{v}(M)$ khi $\theta = 1$.
:::

Độ đo trọng lượng là $\lVert V \rVert = \theta \, \mathcal{H}^m \llcorner M$. Nó xác định varifold. Theo @thm:rcfb-tangent và các điểm Lebesgue của $\theta$, mật độ $\Theta^m(\lVert V \rVert, x)$ của @def:hcov-density là $\theta(x)$ tại hầu hết mọi $x \in M$. Vậy sai khác một tập có độ đo không, $M$ là tập các điểm có mật độ dương. Một varifold khả trường không chứa gì hơn một mặt có số bội. Một varifold tổng quát thì chứa nhiều hơn, và các giới hạn dẫn tới những varifold như vậy.

::: example ex:vrfd-zigzag (Giới hạn của các đường răng cưa)
Cho $Z_k \subset \mathbb{R}^2$ là đồ thị trên $[0, 1]$ của hàm răng cưa với các độ dốc $\pm 1$ và $k$ răng có chiều cao $\frac{1}{2k}$, như trong @fig:vrfd-zigzag. Cho $S_+$ và $S_-$ là các đường thẳng qua $0$ với các góc $45°$ và $-45°$. Các tập $Z_k$ tiến lại gần đoạn thẳng $I = [0, 1] \times \{0\}$. Mỗi tập có độ dài $\sqrt2$, một nửa theo hướng $S_+$ và một nửa theo hướng $S_-$. Với $\psi \in C_c(\mathbb{R}^2 \times \mathbf{G}(2, 1))$, ta được
$$ \int \psi \, d\mathbf{v}(Z_k) \to \int_I \sqrt2 \cdot \frac{\psi(x, S_+) + \psi(x, S_-)}{2} \, d\mathcal{H}^1(x) , $$ {#eq:vrfd-zigzag}
vì $\psi$ liên tục đều. Vậy giới hạn $V$ có độ đo trọng lượng $\sqrt2 \, \mathcal{H}^1 \llcorner I$, và tại mỗi điểm của $I$ nó có hai hướng $S_+$ và $S_-$ với phần bằng nhau. Số $\sqrt2$ và hai hướng đó còn nhớ các đường răng cưa. Giới hạn không khả trường, vì tại hầu hết mọi điểm một varifold khả trường chỉ có một hướng, là tiếp tuyến của tập của nó. Ở đây đó sẽ là hướng của $I$, mà hướng này có phần $0$.
:::

::: figure fig:vrfd-zigzag {fig=n20-vrfd-zigzag width=0.95}
Ba đường răng cưa với $2$, $4$ và $8$ răng và các độ dốc $\pm 1$, cùng giới hạn của chúng. Các tập tiến tới đoạn thẳng, nhưng mỗi đường răng cưa có độ dài $\sqrt2$. Ở giới hạn, mỗi điểm của đoạn thẳng mang cả hai hướng.
:::

Hãy so sánh điều này với các giới hạn khác. Hàm răng cưa hội tụ đều tới $0$, còn đạo hàm của nó chỉ có một giới hạn yếu. Theo nghĩa các tập có chu vi hữu hạn, các miền nằm dưới các đường răng cưa tiến tới miền nằm dưới $I$, và chu vi của giới hạn nhỏ hơn theo hệ số $\sqrt2$. Một varifold giữ toàn bộ khối lượng. Với $K \subset U$ compact và $W \Subset U$ mở, @prop:hcov-weak-limits cho
$$ \limsup_j \lVert V_j \rVert(K) \le \lVert V \rVert(K) , \qquad \liminf_j \lVert V_j \rVert(W) \ge \lVert V \rVert(W) , $$ {#eq:vrfd-weights-limit}
và có dấu bằng trong cả hai trường hợp nếu biên của tập có trọng lượng $0$ đối với $V$.

::: pitfall pit:vrfd-cancel (Các varifold không triệt tiêu nhau)
Lấy một hình tròn hai lần, với hai định hướng ngược nhau. Tổng của hai dòng là $0$. Tổng của hai varifold là hình tròn đó với số bội $2$. Điều này đúng với một màng có hai lớp. Đổi lại, một varifold không có toán tử biên. Ta tìm bờ của một varifold bằng biến phân bậc nhất của nó, trong mục sau.
:::

## Ảnh qua một vi phôi

Cho $\varphi \colon U \to U'$ là một vi phôi lớp $C^1$. Tại một điểm $x$, nó đưa mặt phẳng $S$ thành mặt phẳng $D\varphi(x) S$, và nó nhân thể tích $m$ chiều trong $S$ với
$$ J_S \varphi(x) = \sqrt{\det \big( D\varphi(x) \tau_i \cdot D\varphi(x) \tau_j \big)_{i, j \le m}} , $$ {#eq:vrfd-jacobian}
trong đó $\tau_1, \dots, \tau_m$ là một cơ sở trực chuẩn của $S$ (@def:arco-jacobian). *Ảnh* $\varphi_\# V$ là varifold trong $U'$ với
$$ \int \psi \, d(\varphi_\# V) = \int \psi \big( \varphi(x), D\varphi(x) S \big) \, J_S \varphi(x) \, dV(x, S) . $$ {#eq:vrfd-image}

::: proposition prop:vrfd-image (Ảnh của các mặt) {lean="none: Mathlib has no varifolds"}
Nếu $V = \mathbf{v}(M, \theta)$ là khả trường thì $\varphi_\# V = \mathbf{v}(\varphi(M), \theta \circ \varphi^{-1})$.
:::

::: proof
Cắt $M$ thành đếm được mảnh có độ đo hữu hạn trong các tập con compact của $U$. Trên mỗi mảnh $\varphi$ là Lipschitz, và nó mở rộng thành một ánh xạ Lipschitz trên $\mathbb{R}^n$ (@thm:lipf-kirszbraun). Vậy $\varphi(M)$ là $m$-khả trường, và ta có thể dùng công thức diện tích trên mỗi mảnh. Theo @thm:rcfb-c1, sai khác một tập có độ đo không, ta phủ được $M$ bằng đếm được đa tạp con $M_i$ lớp $C^1$. Theo @thm:rcfb-tangent, mặt phẳng tiếp xúc của $M$ là $T_xM_i$ tại hầu hết mọi $x \in M \cap M_i$. Đa tạp con $\varphi(M_i)$ có mặt phẳng tiếp xúc $D\varphi(x) T_xM_i$ tại $\varphi(x)$. Vậy mặt phẳng tiếp xúc của $\varphi(M)$ tại $\varphi(x)$ là $D\varphi(x) T_xM$ với hầu hết mọi $x \in M$. Với $S = T_xM$, số $J_S\varphi(x)$ là Jacobi $J^M\varphi(x)$ của @thm:rcfb-area. Vì $\varphi$ là đơn ánh, định lý này với $h(x) = \theta(x) \psi(\varphi(x), D\varphi(x)T_xM)$ chính là khẳng định; với một hàm $\psi$ có cả hai dấu, hãy dùng phần dương và phần âm của nó.
:::

Với một phép vị tự $\eta_{x,r}(y) = \frac{y - x}{r}$, các mặt phẳng không đổi và $J_S \eta_{x,r} = r^{-m}$. Các varifold $(\eta_{x,r})_\# V$ là các hình phóng to của $V$ tại điểm $x$.

::: check chk:vrfd-varifolds
1. Tìm $|P_S - P_T|$ cho hai đường thẳng vuông góc trong mặt phẳng. Với $m = 1$, có thể có giá trị lớn hơn không?
2. Cho các đường răng cưa có các độ dốc $\pm a$ thay cho $\pm 1$. Giới hạn có khối lượng bao nhiêu?
3. Varifold $V = \mathcal{H}^1 \llcorner I \otimes \delta_S$ có độ đo trọng lượng là đoạn thẳng $I$ của @ex:vrfd-zigzag và có hướng tại mỗi điểm là đường thẳng đứng $S$. Nó có phải là một varifold không? Nó có khả trường không?
:::
