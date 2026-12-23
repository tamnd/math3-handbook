---
title: Nguyên lý acgumen
source: content/N5-complex-analysis/07-argument-principle/02-argp-principle.md
source_hash: "8f28dc9e"
translator: agent
reviewed_by: ""
---

Các thặng dư của $f'/f$ là cấp của các không điểm và đối của cấp của các cực điểm. Định lý thặng dư cộng chúng lại. Kết quả đếm số không điểm trừ số cực điểm bên trong một đường cong đóng, và @eq:argp-substitution biến phép đếm này thành số vòng quấn của đường cong ảnh quanh $0$.

## Định lý

::: theorem thm:argp-argument-principle (Nguyên lý acgumen) {lean="none: rests on thm:res-residue-theorem"}
Cho $U$ mở, và cho $f$ phân hình trên $U$ và không đồng nhất bằng $0$ trên thành phần nào của $U$. Cho $\Gamma$ là một chu trình trong $U$ không đi qua không điểm nào và cực điểm nào của $f$, với $n(\Gamma, w) = 0$ với mọi $w \notin U$. Khi đó chỉ có hữu hạn không điểm và cực điểm $c$ của $f$ có $n(\Gamma, c) \ne 0$, và
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{f'(z)}{f(z)} \, dz = \sum_{a} n(\Gamma, a) \, m_a - \sum_{b} n(\Gamma, b) \, m_b , $$ {#eq:argp-principle}
trong đó $a$ chạy qua các không điểm của $f$, $b$ chạy qua các cực điểm của nó, và $m_a$ và $m_b$ là cấp của chúng.
:::

::: proof
Cho $K$ là hợp của vết $\Gamma^*$ và tập các điểm $w \notin \Gamma^*$ với $n(\Gamma, w) \ne 0$. Chỉ số là hằng số địa phương ngoài $\Gamma^*$ (@thm:cint-index-integer), nên phần bù của $K$ là mở và $K$ là đóng. Nó bị chặn, vì chỉ số bằng $0$ trên thành phần không bị chặn. Vậy $K$ compact, và $K \subseteq U$ theo giả thiết về $\Gamma$.

Cho $Z$ là tập các không điểm và các cực điểm của $f$. Nó không có điểm giới hạn trong $U$, nên phần của nó trong $K$ là hữu hạn: một phần vô hạn sẽ có một điểm giới hạn trong $K$ theo @thm:cpt-heine-borel. Tập $Z \setminus K$ đóng trong $U$, nên $U' = U \setminus (Z \setminus K)$ là mở. Chu trình $\Gamma$ nằm trong $U'$, và $n(\Gamma, w) = 0$ với mọi $w \notin U'$, vì một $w$ như vậy nằm ngoài $U$ hoặc ngoài $K$.

Trên $U'$ hàm $f'/f$ chỉnh hình trừ tại tập hữu hạn $S = Z \cap K$. Theo định lý thặng dư (@thm:res-residue-theorem),
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{f'}{f} \, dz = \sum_{c \in S} n(\Gamma, c) \operatorname{Res}(f'/f, c) . $$
Theo @prop:argp-log-derivative-residues thặng dư bằng $m_c$ tại một không điểm và $-m_c$ tại một cực điểm. Các điểm của $Z$ ngoài $K$ có chỉ số $0$, nên thêm chúng vào không thay đổi gì, và tổng chính là @eq:argp-principle.
:::

Ta gọi @thm:argp-argument-principle là **nguyên lý acgumen**. Trong hầu hết các ứng dụng, $\Gamma$ là một đường cong đóng $\gamma$ chạy một lần ngược chiều kim đồng hồ quanh một miền bị chặn $D$ với $\bar D \subseteq U$. Chỉ số bằng $1$ trên $D$ và bằng $0$ ngoài $\bar D$, nên
$$ \frac{1}{2\pi i} \oint_\gamma \frac{f'(z)}{f(z)} \, dz = Z_f - P_f , $$ {#eq:argp-inside}
trong đó $Z_f$ và $P_f$ là số không điểm và số cực điểm của $f$ trong $D$, mỗi điểm được đếm theo cấp của nó. Với một $f$ chỉnh hình, tích phân chỉ đếm các không điểm.

## Độ biến thiên của acgumen

Theo @eq:argp-substitution, tích phân của $f'/f$ dọc $\gamma$ bằng tích phân của $dw/w$ dọc đường cong ảnh $f \circ \gamma$. Tích phân này bằng $2\pi i$ nhân với chỉ số của $f \circ \gamma$ đối với $0$ (@def:cint-index). Vậy
$$ Z_f - P_f = n(f \circ \gamma, 0) = \frac{1}{2\pi} \Delta_\gamma \arg f . $$ {#eq:argp-winding}
Số không điểm trừ số cực điểm bên trong $\gamma$ là số lần $f(\gamma(t))$ quay quanh $0$ khi $t$ chạy qua khoảng tham số. Điều này giải thích cái tên. @fig:argp-count cho thấy một đa thức bậc ba có hai không điểm bên trong đường tròn đơn vị và một không điểm bên ngoài, cùng với ảnh của đường tròn.

::: figure fig:argp-count {fig=n5-argp-count width=1}
(a) Các không điểm $1/2$, $-2i/5$ và $9/5$ của $f(z) = (z - 1/2)(z + 2i/5)(z - 9/5)$; hai trong số đó nằm bên trong đường tròn đơn vị. (b) Ảnh của đường tròn đơn vị qua $f$, chạy ngược chiều kim đồng hồ. Nó cắt tia thực dương hai lần, mỗi lần từ dưới lên trên, nên nó quấn hai lần quanh $0$.
:::

Chỉ số có thể đọc từ hình vẽ như trong Chương 3. Lấy một tia từ $0$ mà đường cong ảnh cắt tại hữu hạn điểm, không bao giờ tiếp xúc. Đếm các lần cắt theo chiều ngược chiều kim đồng hồ là $+1$ và các lần còn lại là $-1$. Tổng là chỉ số. Trong @fig:argp-count cả hai lần cắt tia thực dương đều ngược chiều kim đồng hồ, và kết quả đếm là $2$.

Cùng lập luận áp dụng cho $f - w$ với một giá trị $w$ mà $f$ không nhận trên $\gamma^*$. Nếu $f$ chỉnh hình trên $U$, thì
$$ \frac{1}{2\pi i} \oint_\gamma \frac{f'(z)}{f(z) - w} \, dz = n(f \circ \gamma, w) $$ {#eq:argp-w-points}
là số nghiệm của $f(z) = w$ trong $D$, đếm theo cấp của chúng. Số này không đổi khi $w$ di chuyển trong một thành phần của phần bù của đường cong ảnh, theo @thm:cint-index-integer.

::: example ex:argp-opening-cubic (Một đa thức bậc ba trên một đường tròn lớn)
Cho $p(z) = z^3 - z + 1/2$ và $\gamma = C(0, 3/2)$, như ở đầu chương. Trên đường tròn, $|z^3| = 27/8$ và $|-z + 1/2| \le 2$. Vậy $p(z) = z^3 (1 + u(z))$ với $|u(z)| \le 16/27 < 1$. Acgumen của $z^3$ tăng thêm $6\pi$, và acgumen của $1 + u(z)$ quay về giá trị ban đầu của nó, vì $1 + u(z)$ nằm trong đĩa $D(1, 1)$, nơi một acgumen liên tục nằm trong $(-\pi/2, \pi/2)$. Vậy $\Delta_\gamma \arg p = 6\pi$, và $p$ có ba không điểm trong $D(0, 3/2)$.
:::

Lập luận của ví dụ này chính là chứng minh của định lý Rouché trong mục tiếp theo.

::: pitfall
Nguyên lý acgumen đếm các không điểm theo cấp của chúng. Hàm $z^2$ có một không điểm tại $0$, nhưng $\frac{1}{2\pi i} \oint_{C(0, 1)} \frac{2z}{z^2} \, dz = 2$. Nó cũng đòi hỏi $f$ không có không điểm và không có cực điểm trên đường cong: với $f(z) = z - 1$ trên $C(0, 1)$, tích phân không tồn tại.
:::

::: check chk:argp-principle
1. Tính $\frac{1}{2\pi i} \oint_{C(0, 4)} \frac{f'}{f} \, dz$ với $f(z) = \tan z$.
2. Cho $p$ là một đa thức bậc $n$. Chứng tỏ rằng $\frac{1}{2\pi i} \oint_{C(0, R)} \frac{p'}{p} \, dz = n$ với mọi $R$ đủ lớn.
3. Ảnh của $C(0, 1)$ qua $f(z) = z^5 + 1/10$ quấn quanh $0$ bao nhiêu lần?
:::
