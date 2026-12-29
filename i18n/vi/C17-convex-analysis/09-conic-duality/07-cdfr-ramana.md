---
title: "Một quy hoạch đối ngẫu không bao giờ thất bại"
source: content/C17-convex-analysis/09-conic-duality/07-cdfr-ramana.md
source_hash: "b6ed7479"
translator: agent
reviewed_by: ""
---

Phép rút gọn mặt cần mặt tối thiểu, và để tìm mặt đó có thể cần tới $n$ bước, mỗi bước giải một bài toán. Với $\mathbb{S}^n_+$, các bước có thể viết thành các ràng buộc của một quy hoạch nửa xác định duy nhất. Lý do là $\mathbb{S}^n_+$ là nón đẹp: nón đối ngẫu của một mặt $\mathcal{F}$ là $\mathbb{S}^n_+ + \mathcal{F}^\perp$, và $\mathcal{F}^\perp$ mô tả được bằng một ràng buộc nửa xác định. Trong mục này $K = \mathbb{S}^n_+$, $A X = (\langle A_1, X \rangle, \dots, \langle A_m, X \rangle)$ và $A^* y = \sum_i y_i A_i$, và ta rút gọn phía (P).

::: lemma lem:cdfr-tangent (Không gian trực giao của một mặt) {lean="none: Mathlib có Matrix.PosSemidef nhưng không có các mặt của nón nửa xác định"}
Cho $U \succeq 0$ trong $\mathbb{S}^n$, và đặt $\mathcal{F} = \mathbb{S}^n_+ \cap U^\perp$, tức là mặt $\mathcal{F}_L$ với $L = \ker U$. Khi đó
$$ \mathcal{F}^\perp = \Big\{ W + W^{\mathsf T} : W \in \mathbb{R}^{n \times n} , \ \begin{bmatrix} U & W \\ W^{\mathsf T} & \beta I \end{bmatrix} \succeq 0 \text{ với một } \beta \in \mathbb{R} \Big\} . $$ {#eq:cdfr-tangent}
:::

::: proof
Cho $Q$ có các cột trực chuẩn sinh ra $L$. Theo chứng minh của @prop:cdfr-psd-nice, $\mathcal{F}^\perp = \{ Y : Q^{\mathsf T} Y Q = 0 \}$. Giả sử ma trận khối nửa xác định dương, và lấy $v \in L$, $w \in \mathbb{R}^n$ và $t \in \mathbb{R}$. Vectơ $(v, t w)$ cho $2 t \, v^{\mathsf T} W w + t^2 \beta \lVert w \rVert^2 \ge 0$ với mọi $t$, nên $v^{\mathsf T} W w = 0$. Vậy $W^{\mathsf T} Q = 0$, và $Q^{\mathsf T} (W + W^{\mathsf T}) Q = 0$.

Ngược lại, giả sử $Q^{\mathsf T} Y Q = 0$, và cho $P$ có các cột trực chuẩn sinh ra $L^\perp = \operatorname{range} U$. Nếu $P$ rỗng, thì $Y = 0$ và $W = 0$ thỏa mãn. Trong trường hợp còn lại, đặt $W = \frac12 P P^{\mathsf T} Y P P^{\mathsf T} + P P^{\mathsf T} Y Q Q^{\mathsf T}$. Vì $P P^{\mathsf T} + Q Q^{\mathsf T} = I$ và $Q^{\mathsf T} Y Q = 0$, ta được $W + W^{\mathsf T} = Y$. Ngoài ra $W = P M$ với một ma trận $M$ nào đó, và $U = P \Lambda P^{\mathsf T}$ với $\Lambda \succ 0$. Với $\beta > 0$, @eq:cprg-schur nói rằng ma trận khối nửa xác định dương khi và chỉ khi $P (\Lambda - M M^{\mathsf T} / \beta) P^{\mathsf T} \succeq 0$. Điều này đúng với $\beta$ đủ lớn.
:::

Bây giờ ta viết $n$ bước rút gọn mặt bằng các khối này. Đặt $S_0 = 0$ và $S_i = U_1 + \dots + U_i$. Quy hoạch đối ngẫu Ramana (D$_R$) cực đại hóa $\langle b, y \rangle$ theo $y \in \mathbb{R}^m$ và, với $i = 1, \dots, n + 1$, theo $U_i \in \mathbb{S}^n$, $W_i \in \mathbb{R}^{n \times n}$, $\beta_i \in \mathbb{R}$, và, với $i \le n$, theo $w_i \in \mathbb{R}^m$, với các ràng buộc
$$ \begin{aligned} & A^* w_i = U_i + W_i + W_i^{\mathsf T} , \quad \langle b, w_i \rangle = 0 \quad (i \le n) , \\ & C - A^* y = U_{n+1} + W_{n+1} + W_{n+1}^{\mathsf T} , \\ & U_i \succeq 0 , \quad \begin{bmatrix} S_{i-1} & W_i \\ W_i^{\mathsf T} & \beta_i I \end{bmatrix} \succeq 0 \quad (i \le n + 1) . \end{aligned} $$ {#eq:cdfr-ramana}
Gọi $d_R$ là giá trị của nó. Với $i = 1$, ràng buộc khối buộc $W_1 = 0$.

::: theorem thm:cdfr-ramana (Đối ngẫu Ramana) {lean="none: Mathlib có Matrix.PosSemidef nhưng không có các quy hoạch nửa xác định"}
Cho $C, A_1, \dots, A_m \in \mathbb{S}^n$ và $b \in \mathbb{R}^m$.

1. Nếu $X$ chấp nhận được cho (P) và các biến thỏa @eq:cdfr-ramana, thì $\langle C, X \rangle \ge \langle b, y \rangle$. Vậy $d_R \le p$.
2. Nếu $p$ hữu hạn, thì $d_R = p$, và (D$_R$) có nghiệm.
3. (D$_R$) là một quy hoạch nửa xác định với $O(n^3 + n m)$ biến thực, $n + 1$ ràng buộc cỡ $n$ và $n + 1$ ràng buộc cỡ $2 n$. Dữ liệu của nó là $C$, các $A_i$, $b$, các ma trận không và các ma trận đơn vị.
:::

::: proof
1. Ta chứng minh $S_i X = 0$ với $i = 0, \dots, n$ bằng quy nạp. Với $i = 0$, điều này hiển nhiên. Giả sử $S_{i-1} X = 0$. Khi đó $X$ nằm trong mặt $\mathbb{S}^n_+ \cap S_{i-1}^\perp$, và @lem:cdfr-tangent cho $\langle W_i + W_i^{\mathsf T}, X \rangle = 0$. Vậy $\langle U_i, X \rangle = \langle A^* w_i, X \rangle = \langle w_i, A X \rangle = \langle b, w_i \rangle = 0$. Theo phần 3 của @prop:cdfr-slackness, $U_i X = 0$, nên $S_i X = 0$. Vì $S_n X = 0$, @lem:cdfr-tangent cho $\langle W_{n+1} + W_{n+1}^{\mathsf T}, X \rangle = 0$, và
$$ \langle C, X \rangle - \langle b, y \rangle = \langle C - A^* y, X \rangle = \langle U_{n+1}, X \rangle \ge 0 . $$
2. Chạy phép rút gọn mặt cho (P), với các vectơ $y_1, \dots, y_k$, $z_i = A^* y_i$ và các mặt $F_i$, trong đó $k \le n$. Bằng quy nạp, ta chọn $U_i$, $W_i$, $\beta_i$ sao cho $F_i = \mathbb{S}^n_+ \cap S_i^\perp$. Với $i = 0$, điều này đúng. Giả sử $F_{i-1} = \mathbb{S}^n_+ \cap S_{i-1}^\perp$. Theo @prop:cdfr-psd-nice, $z_i \in F_{i-1}^* = \mathbb{S}^n_+ + F_{i-1}^\perp$, nên $z_i = U_i + H_i$ với $U_i \succeq 0$ và $H_i \in F_{i-1}^\perp$. Theo @lem:cdfr-tangent, $H_i = W_i + W_i^{\mathsf T}$ với một ràng buộc khối cho $S_{i-1}$ và một $\beta_i$ nào đó. Đặt $w_i = y_i$. Trên $F_{i-1}$, ta có $\langle z_i, X \rangle = \langle U_i, X \rangle$. Vậy $F_i$ là tập các $X \succeq 0$ với $S_{i-1} X = 0$ và $U_i X = 0$, tức là $\mathbb{S}^n_+ \cap S_i^\perp$, vì $\ker (S_{i-1} + U_i) = \ker S_{i-1} \cap \ker U_i$ với các ma trận nửa xác định dương. Với $k < i \le n$, đặt $w_i = 0$, $U_i = 0$, $W_i = 0$ và $\beta_i = 0$. Khi đó $F_{\min} = F_k = \mathbb{S}^n_+ \cap S_n^\perp$.

Theo @cor:cdfr-reduced-dual, có $y$ với $\langle b, y \rangle = p$ và $C - A^* y \in F_{\min}^* = \mathbb{S}^n_+ + F_{\min}^\perp$. Viết $C - A^* y = U_{n+1} + H$ với $U_{n+1} \succeq 0$ và $H \in F_{\min}^\perp$. Theo @lem:cdfr-tangent, $H = W_{n+1} + W_{n+1}^{\mathsf T}$ với một ràng buộc khối cho $S_n$. Vậy mọi ràng buộc đều được thỏa, và giá trị là $p$. Theo phần 1, đây là một nghiệm, và $d_R = p$.

3. Đếm: $y$ và các $w_i$ có $m (n + 1)$ phần tử, và mỗi $i$ thêm $U_i$, $W_i$ và $\beta_i$, tức là nhiều nhất $2 n^2 + 1$ phần tử.
:::

Nếu $p = -\infty$, phần 1 cho thấy (D$_R$) không có điểm chấp nhận được. Nếu (P) không có điểm chấp nhận được, định lý không nói gì. Trong (D$_R$), chỉ phía (P) được rút gọn. Để rút gọn (D), hãy áp dụng cùng cách dựng cho (D) được viết thành một quy hoạch dạng (P), như trong chứng minh của @thm:cdfr-conic-duality.

::: corollary cor:cdfr-infeasibility-certificate (Một chứng chỉ chính xác cho tính vô nghiệm) {lean="none: Mathlib không có các quy hoạch nửa xác định"}
Cho $A_1, \dots, A_m \in \mathbb{S}^n$ và $b \in \mathbb{R}^m$. Có một hệ nửa xác định với cỡ đa thức theo $n$ và $m$, có nghiệm khi và chỉ khi hệ $A X = b$, $X \succeq 0$ không có nghiệm. Dữ liệu của nó được dựng từ $A_1, \dots, A_m$, $b$ và các ma trận có phần tử $0$, $1$ và $-1$.
:::

::: proof
Xét
$$ p_H = \inf \{ -t : A X - t b = 0 , \ \operatorname{tr} X + t + s = 1 , \ X \succeq 0 , \ t \ge 0 , \ s \ge 0 \} . $$
Điểm $X = 0$, $t = 0$, $s = 1$ chấp nhận được, và $t \le 1$, nên $-1 \le p_H \le 0$. Nếu $X_0$ là một nghiệm của hệ, thì $(X_0, 1, 0) / (\operatorname{tr} X_0 + 1)$ chấp nhận được với $t > 0$. Nếu một điểm chấp nhận được có $t > 0$, thì $X / t$ là một nghiệm của hệ. Vậy hệ không có nghiệm khi và chỉ khi $p_H = 0$. Viết các biến thành ma trận chéo khối $\operatorname{diag}(X, t, s) \in \mathbb{S}^{n+2}_+$, với các ràng buộc tuyến tính nói rằng các phần tử khác bằng $0$. Theo @thm:cdfr-ramana cho quy hoạch này, $p_H$ là giá trị của quy hoạch đối ngẫu (D$_R$) của nó, và giá trị này đạt được. Vậy $p_H = 0$ khi và chỉ khi các ràng buộc @eq:cdfr-ramana của quy hoạch đối ngẫu này, cùng với $\langle b', y \rangle \ge 0$ cho hàm mục tiêu của nó, có nghiệm. Ở đây $b'$ là vế phải của quy hoạch xác định $p_H$.
:::

Với dữ liệu hữu tỉ, hệ chứng chỉ có dữ liệu hữu tỉ. Vậy câu hỏi "có phải không có nghiệm nào không?" có một chứng chỉ cùng loại với câu hỏi "có nghiệm không?". Đối ngẫu Ramana dựng được trong thời gian đa thức. Tarasov và Vyalyi nhận xét rằng do đó phần bù của bài toán quyết định tính chấp nhận được của hệ nửa xác định quy được về chính bài toán đó, nên bài toán này không phải là NP-đầy đủ, trừ khi NP = coNP [@tarasovvyalyi2008, Introduction]. Dạng @eq:cdfr-ramana là đối ngẫu mở rộng của Pataki [@pataki2013, Corollary 1], viết cho (P) ở dạng chuẩn. Pataki phát biểu nó cho một quy hoạch ở dạng bất đẳng thức, và ông chỉ ra rằng có thể chỉ cần ít khối hơn. Đối ngẫu ban đầu của Ramana [@ramana1997] hơi khác, và Pataki suy ra nó từ dạng này [@pataki2013, Section 5].

::: check chk:cdfr-ramana
1. Vì sao ràng buộc với $i = 1$ buộc $W_1 = 0$?
2. Với ví dụ mở đầu, hãy tìm các biến của (D$_R$) cho một nghiệm với $\langle b, y \rangle = 1$, dùng @ex:cdfr-opening-reduced.
3. Trong phần 3 của @thm:cdfr-ramana, vì sao các khối đơn vị $\beta_i I$ không làm cho cỡ phụ thuộc vào các số trong $C$?
:::
