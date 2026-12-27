---
title: "Các cấu trúc tương thích tồn tại"
source: content/G16-symplectic-geometry/09-holomorphic-curves/02-jhol-compatible.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@sec:slin-compatible đã nghiên cứu các cấu trúc phức trên một không gian vectơ symplectic. Các công thức ở đó là trơn, và bây giờ ta áp dụng chúng cùng lúc trong mọi không gian tiếp xúc của một đa tạp. Kết quả là mỗi đa tạp symplectic có một cấu trúc tương thích, và hai cấu trúc như vậy bất kỳ có thể được nối bằng một đường. Vậy một số được tính từ $J$ và không thay đổi dọc theo các đường thì thuộc về chính đa tạp symplectic. Số Chern thứ nhất của một mặt cầu là một số như vậy.

## Định nghĩa

::: definition def:jhol-almost-complex (Cấu trúc hầu phức) {lean="none: Mathlib has no almost complex structures on manifolds"}
Một **cấu trúc hầu phức** trên một đa tạp $M$ là một trường trơn $J$ các ánh xạ tuyến tính $J_x \colon T_xM \to T_xM$ với $J_x^2 = -1$ với mỗi $x \in M$. Cặp $(M, J)$ là một *đa tạp hầu phức*.

Cho $\omega$ là một dạng symplectic trên $M$. Cấu trúc $J$ *bị thuần hóa bởi* $\omega$ nếu mỗi $J_x$ bị thuần hóa bởi $\omega_x$, và nó *tương thích với* $\omega$ nếu mỗi $J_x$ tương thích với $\omega_x$ (@def:slin-compatible).
:::

Nếu $J$ bị thuần hóa thì $\omega(v, Jv)$ dương với mỗi vectơ tiếp xúc $v \ne 0$. Nếu $J$ tương thích thì $g_J(v, w) = \omega(v, Jw)$ là một [[riemannian-metric|mêtric Riemann]] trên $M$. Đối với mêtric này, $J$ là một phép quay một góc vuông: $g_J(Jv, Jw) = \omega(Jv, -w) = \omega(w, Jv) = g_J(v, w)$, và $g_J(v, Jv) = -\omega(v, v) = 0$.

Ví dụ chuẩn là $J_0$ trên $\mathbb{R}^{2n}$, tương thích với $\omega_0$. Trên một mặt định hướng với một mêtric Riemann, phép quay một góc vuông theo chiều dương là một cấu trúc hầu phức, và nó tương thích với dạng diện tích (@exr:jhol-surface).

Một ánh xạ $J_x$ làm cho $T_xM$ thành một không gian vectơ phức: $i$ tác động như $J_x$. Vậy số chiều của $M$ là chẵn. Một cơ sở phức $v_1, \dots, v_n$ cho cơ sở thực $v_1, Jv_1, \dots, v_n, Jv_n$. Hai cơ sở như vậy bất kỳ khác nhau một ma trận thực có định thức dương, vì nhóm các ma trận phức khả nghịch là liên thông. Vậy $J$ định hướng $M$.

## Sự tồn tại

Cho $\mathcal{J}(M, \omega)$ là tập mọi cấu trúc $J$ trên $M$ tương thích với $\omega$, và $\mathcal{J}_\tau(M, \omega)$ là tập các cấu trúc bị thuần hóa. Ta dùng tôpô $C^\infty$: $J_k \to J$ nếu trong mỗi bản đồ, mọi đạo hàm riêng của ma trận của $J_k$ hội tụ tới các đạo hàm riêng của ma trận của $J$, đều trên các tập compact.

::: theorem thm:jhol-compatible (Các cấu trúc tương thích tồn tại và tạo thành một tập co rút được) {lean="none: Mathlib has no symplectic manifolds and no almost complex structures"}
Cho $(M, \omega)$ là một đa tạp symplectic.

1. Tập $\mathcal{J}(M, \omega)$ khác rỗng, và nó co rút được.
2. Tập $\mathcal{J}_\tau(M, \omega)$ khác rỗng, và nó co rút được.
3. Cho $K \subseteq M$ là đóng, và cho $J'$ là một cấu trúc tương thích trên một lân cận mở của $K$. Khi đó có một $J \in \mathcal{J}(M, \omega)$ với $J = J'$ trên một lân cận nhỏ hơn của $K$. Tập mọi $J \in \mathcal{J}(M, \omega)$ với $J = J'$ trên $K$ co rút được. Điều tương tự đúng khi thay *tương thích* bằng *bị thuần hóa*.
:::

::: proof
*Phần 1.* Cho $g$ là một mêtric Riemann trên $M$. Tại mỗi điểm $x$, @prop:slin-polar-structure cho một cấu trúc tương thích $J_x = \Phi(g)_x$ trên $(T_xM, \omega_x)$. Ta khẳng định rằng $\Phi(g)$ trơn. Ở gần mỗi điểm $x_0$ có các trường vectơ trơn tạo thành một cơ sở symplectic tại mỗi điểm. Để thấy điều này, lấy các trường $X_1, \dots, X_{2n}$ có hệ số hằng trong một bản đồ và là một cơ sở symplectic tại $x_0$, theo thứ tự $e_1, f_1, e_2, \dots$. Đặt $e_1 = X_1$ và $f_1 = X_2/\omega(X_1, X_2)$ ở gần $x_0$. Thay mỗi $X$ khác bằng $X - \omega(X, f_1)e_1 + \omega(X, e_1)f_1$; điều này không làm thay đổi nó tại $x_0$. Sau đó tiếp tục theo cùng cách với các trường còn lại. Trong cơ sở này, $\omega$ là $\omega_0$ tại mỗi điểm, và $g$ là một hàm trơn của điểm với giá trị trong các tích trong trên $\mathbb{R}^{2n}$. Ma trận của $J_x$ là giá trị của một hàm trơn cố định tại $g_x$, theo chứng minh của chính mệnh đề đó. Vậy nó trơn theo $x$. Vì $M$ có một mêtric Riemann (@thm:tlie-metric-exists), $\mathcal{J}(M, \omega)$ khác rỗng.

Theo quy tắc dây chuyền, $\Phi$ liên tục trong tôpô $C^\infty$, và $J \mapsto g_J$ cũng vậy. Mệnh đề cũng nói rằng $\Phi(g_J) = J$. Cố định một mêtric $g_1$. Với các mêtric $g$ và $g_1$ và $0 \le t \le 1$, $(1 - t)g + tg_1$ là một mêtric. Vậy
$$ H(t, J) = \Phi\big( (1 - t)\,g_J + t\,g_1 \big) $$ {#eq:jhol-retraction}
là một ánh xạ liên tục $[0, 1] \times \mathcal{J}(M, \omega) \to \mathcal{J}(M, \omega)$ với $H(0, J) = J$ và $H(1, J) = \Phi(g_1)$. Ánh xạ này co rút tập về một điểm.

*Phần 2.* Theo phần 1 ta có thể cố định một $J_1$ tương thích. Theo @lem:slin-unitary-basis, mỗi $T_xM$ có một cơ sở biến $\omega_x$ thành $\omega_0$ và $J_1$ thành $J_0$. Vậy @thm:slin-cayley áp dụng được trong $T_xM$, với $J_1$ trong vai trò của $J_0$ và với chuẩn của $g_{J_1}$. Công thức
$$ W = (J + J_1)^{-1}(J - J_1) $$ {#eq:jhol-cayley}
là một song ánh từ các cấu trúc bị thuần hóa $J$ trên $M$ đến các trường trơn $W$ các ánh xạ tuyến tính với $\lVert W_x \rVert < 1$ và $W_xJ_1 = -J_1W_x$ tại mỗi $x$. Nó trơn theo cả hai chiều, vì ma trận nghịch đảo là một hàm trơn của ma trận. Các điều kiện đối với $W$ là lồi: nếu $W$ thỏa mãn chúng thì $(1 - t)W$ cũng vậy. Vậy tập các trường $W$ co rút về $W = 0$, tức là $\mathcal{J}_\tau(M, \omega)$ co rút về $J_1$.

*Phần 3.* Cho $J'$ được xác định trên tập mở $U \supseteq K$, và cho $W'$ là trường của nó theo @eq:jhol-cayley. Lấy một hàm trơn $\chi \colon M \to [0, 1]$ bằng $1$ ở gần $K$ và có giá trong $U$ (@thm:pou-partition-exists). Khi đó $W = \chi W'$, được mở rộng bằng $0$, là một trường trơn trên $M$ với hai tính chất đó. Cấu trúc $J$ của nó bị thuần hóa, và bằng $J'$ ở gần $K$. Theo @thm:slin-cayley, một cấu trúc tương thích đúng khi $W$ đối xứng đối với $g_{J_1}$, và $\chi W'$ đối xứng nếu $W'$ đối xứng.

Các trường $W$ với $W = W'$ trên $K$ tạo thành một tập lồi, kể cả khi ta đòi hỏi các trường đối xứng. Tập này khác rỗng, như ta đã thấy, và một tập lồi co rút về mỗi điểm của nó.
:::

@fig:jhol-structures cho thấy vì sao ta cần đi vòng qua các mêtric. Tập $\mathcal{J}(M, \omega)$ không lồi, nhưng nó là ảnh của một tập lồi qua một phép co rút. Trong phần 3, điều quan trọng là $J'$ được cho trên một lân cận của $K$ chứ không chỉ trên $K$. Đây là dạng mà Chương 10 dùng. Ở đó $K$ là ảnh của một hình cầu đóng, và $J'$ là ảnh của $J_0$.

::: figure fig:jhol-structures {fig=g16-jhol-structures width=0.8}
Ý tưởng của phần 1. Các mêtric tạo thành một tập lồi, màu xanh lam. Các mêtric $g_J$ của các cấu trúc tương thích tạo thành một tập con cong, màu cam. Đường thẳng từ $g_J$ đến $g_1$ rời khỏi tập con, và $\Phi$ đưa nó trở lại. Các mũi tên nét đứt cho thấy $\Phi$ tại ba thời điểm. Hình này chính xác với các mêtric $a \, dq^2 + b \, dp^2$ trên một mặt phẳng. Ở đó đường cong là $ab = 1$.
:::

Không phải mỗi đa tạp có số chiều chẵn đều có một cấu trúc hầu phức, kể cả khi nó định hướng được. Mặt cầu $S^4$ không có cấu trúc nào. Điều này *được phát biểu*: đó là một định lý của Ehresmann và Hopf [@cannasdasilva2001, Lecture 13]. Mặt cầu $S^6$ có một cấu trúc, mặc dù nó không có dạng symplectic nào (@cor:darb-no-sphere). Cấu trúc này đến từ tích có hướng của $\mathbb{R}^7$ (@exr:jhol-s6).

## Số Chern thứ nhất của một mặt cầu

Cho $u \colon S^2 \to M$ là một ánh xạ liên tục vào một đa tạp symplectic có số chiều $2n$. Một *khung symplectic* dọc theo $u$ trên một tập $D \subseteq S^2$ là một họ liên tục các ánh xạ tuyến tính $F(\zeta) \colon \mathbb{R}^{2n} \to T_{u(\zeta)}M$ với $\zeta \in D$ sao cho $F(\zeta)^*\omega = \omega_0$. Một khung trên toàn bộ mặt cầu không nhất thiết tồn tại. Ta đo trở ngại này bằng một vòng trong $\operatorname{Sp}(2n)$.

::: lemma lem:jhol-frames (Khung trên các hình lập phương) {lean="none: Mathlib has no symplectic manifolds"}
Cho $k \ge 1$, và cho $v \colon [0, 1]^k \to M$ là liên tục. Khi đó có một khung symplectic dọc theo $v$ trên $[0, 1]^k$.
:::

::: proof
Ở gần mỗi điểm của $M$ có một khung, theo các cơ sở symplectic trong chứng minh của @thm:jhol-compatible. Vậy ta có thể chia hình lập phương thành các hình lập phương nhỏ bằng nhau sao cho trên mỗi hình nhỏ có một khung. Sắp thứ tự các hình lập phương nhỏ theo chỉ số thứ nhất của chúng, rồi theo chỉ số thứ hai, và cứ thế. Ta thêm chúng vào lần lượt từng hình một. Hình lập phương nhỏ tiếp theo $Q$ gặp hợp của các hình trước nó theo một tập $A$, là hợp của những mặt của $Q$ mà tất cả đều chứa đỉnh thấp nhất của $Q$. Nếu $A$ rỗng thì không có gì phải làm. Nếu không, lấy các tọa độ trong đó $Q = [0, 1]^k$ và $A$ là tập nơi $x_j = 0$ với một $j$ nào đó trong một tập chỉ số $S$. Ánh xạ $r(x) = x - (\min_{j \in S} x_j)\sum_{j \in S} e_j$ là một ánh xạ liên tục $Q \to A$ với $r = \operatorname{id}$ trên $A$.

Cho $F$ là khung trên các hình lập phương trước đó và $G$ là một khung trên $Q$. Trên $A$ ta có $F = GP$ với một $P \colon A \to \operatorname{Sp}(2n)$ liên tục. Khi đó $G(\zeta)P(r(\zeta))$ là một khung trên $Q$ bằng $F$ trên $A$. Vậy $F$ mở rộng được lên $Q$.
:::

Viết $S^2 = \mathbb{C} \cup \{\infty\}$ với tọa độ $\zeta$, và cho $D_+ = \{|\zeta| \le 1\}$ và $D_- = \{|\zeta| \ge 1\} \cup \{\infty\}$. Cả hai đồng phôi với một hình vuông, nên có các khung $F_+$ trên $D_+$ và $F_-$ trên $D_-$.

::: definition def:jhol-chern-number (Số Chern thứ nhất của một mặt cầu) {lean="none: Mathlib has no Chern classes and no symplectic manifolds"}
*Số Chern thứ nhất* $c_1(u)$ là chỉ số Maslov (@def:slin-maslov-loop) của vòng
$$ P(\theta) = F_+(e^{i\theta})^{-1}F_-(e^{i\theta}) , \qquad 0 \le \theta \le 2\pi , $$ {#eq:jhol-clutching}
trong $\operatorname{Sp}(2n)$.
:::

::: proposition prop:jhol-chern-number (Số này được xác định tốt) {lean="none: Mathlib has no Chern classes and no symplectic manifolds"}
1. Số $c_1(u)$ không phụ thuộc vào các khung, và các ánh xạ đồng luân có cùng số này.
2. Cho $J$ tương thích với $\omega$. Cho $G_+$ và $G_-$ là các khung của các không gian vectơ phức, tức là các họ liên tục các ánh xạ tuyến tính với $GJ_0 = JG$. Khi đó $c_1(u)$ là bậc của vòng $\det_{\mathbb{C}}(G_+^{-1}G_-)$ trên đường tròn trong $\mathbb{C} \setminus \{0\}$.
:::

::: proof
*Phần 1.* Các khung khác là $F_\pm R_\pm$ với các ánh xạ liên tục $R_\pm \colon D_\pm \to \operatorname{Sp}(2n)$. Vòng mới là $R_+^{-1}PR_-$. Hạn chế của $R_\pm$ trên đường tròn mở rộng được lên một đĩa, nên nó đồng luân với một vòng hằng và có chỉ số $0$. Theo @eq:slin-index-product, vòng mới có chỉ số của $P$. Với một phép đồng luân $u_t$, ta áp dụng @lem:jhol-frames cho các hình lập phương $D_\pm \times [0, 1]$. Khi đó các vòng $P_t$ phụ thuộc liên tục vào $t$, và vì vậy chỉ số của chúng là hằng.

*Phần 2.* Quá trình Gram-Schmidt cho dạng Hermite của $J$ biến $G_\pm$ thành các khung unita $F_\pm = G_\pm T_\pm$, trong đó $T_\pm$ là một ma trận tam giác với các số dương trên đường chéo. Một khung unita là symplectic theo @eq:slin-hermitian. Vòng $P = T_+^{-1}G_+^{-1}G_-T_-$ nằm trong $U(n)$, nên chỉ số của nó là bậc của $\det_{\mathbb{C}}P$. Định thức này là một hàm dương nhân với $\det_{\mathbb{C}}(G_+^{-1}G_-)$, và một thừa số dương không làm thay đổi bậc.
:::

Vậy $c_1(u)$ chỉ phụ thuộc vào $\omega$ và lớp đồng luân của $u$, và ta có thể tính nó với một $J$ tương thích bất kỳ. Lý thuyết các lớp đặc trưng cho thấy nhiều hơn: có một lớp $c_1(M, \omega)$ trong $H^2(M; \mathbb{Z})$, và $c_1(u)$ là giá trị của nó trên lớp đồng điều của $u$. Điều này *được phát biểu* ở đây, và ta không dùng nó trong chứng minh nào.

::: example ex:jhol-chern-numbers (Hai giá trị)
*Chính mặt cầu.* Cho $M = S^2$ và $u = \operatorname{id}$. Lấy $\partial_\zeta$ làm khung phức trên $D_+$ và $\partial_\eta$ trên $D_-$, trong đó $\eta = 1/\zeta$. Vì $d\zeta/d\eta = -\zeta^2$, ta có $\partial_\eta = -\zeta^2\,\partial_\zeta$. Vậy $G_+^{-1}G_- = -\zeta^2$, một vòng có bậc $2$, và $c_1 = 2$.

*Một đường thẳng.* Cho $u(\zeta) = [\zeta : 1 : 0 : \dots : 0]$ trong $\mathbb{C}P^n$. Trên $D_+$, dùng bản đồ có tọa độ thứ hai bằng $1$ và các tọa độ $w_1 = \zeta$, $w_2, \dots, w_n$ của nó. Trên $D_-$, dùng bản đồ có tọa độ thứ nhất bằng $1$ và các tọa độ $v_1 = 1/w_1$ và $v_k = w_k/w_1$ với $k \ge 2$ của nó. Tại các điểm của đường thẳng
$$ \partial_{v_1} = -\zeta^2\,\partial_{w_1} , \qquad \partial_{v_k} = \zeta\,\partial_{w_k} \quad (k \ge 2) . $$
Định thức là $-\zeta^2\zeta^{n - 1} = -\zeta^{n + 1}$, nên một đường thẳng trong $\mathbb{C}P^n$ có $c_1 = n + 1$.
:::

Giá trị thứ nhất cũng đúng với $u(\zeta) = (\zeta, c)$ trong $S^2 \times T^{2n - 2}$, vì hình xuyến chỉ thêm vào các khung hằng: ở đó $c_1(u) = 2$.

::: check chk:jhol-compatible
1. Cho $J$ tương thích với $\omega$. Cấu trúc $-J$ tương thích với dạng nào?
2. Vì sao phần 3 của @thm:jhol-compatible không còn đúng nếu $J'$ chỉ là một trường liên tục trên các điểm của $K$?
3. Tìm $c_1$ của ánh xạ hằng và của $\zeta \mapsto \zeta^d$ từ $S^2$ đến $S^2$, với $d \ge 1$.
4. Một mặt cầu $u$ nằm trong $\mathbb{R}^{2n}$. Số $c_1(u)$ bằng bao nhiêu?
:::
