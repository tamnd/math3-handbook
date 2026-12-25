---
title: "Lời giải"
source: content/F9-forcing/07-chain-conditions/solutions.md
source_hash: "b488a02d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcar-opening
1. Điều kiện $\{(3, 1), (5, 0)\}$ cưỡng bức $\dot{g}(3) = 1$ và $\dot{g}(5) = 0$.
2. Lấy mọi hàm từ $\omega$ vào $2$. Mỗi hàm này là một hàm bộ phận đếm được từ $\omega_1$ vào $2$, và hai hàm khác nhau có giá trị khác nhau tại một $n$ nào đó.
3. Nếu $\alpha$ không phải là bản số trong $M$, thì $M$ có một hàm từ một $\beta < \alpha$ nào đó lên $\alpha$. Hàm này cũng thuộc $M[G]$.
:::

::: answer chk:pcar-chain-condition
1. Poset này có $\aleph_6$-cc theo @prop:pcar-small. Vậy $\omega$ và mọi bản số từ $\omega_6^M$ trở lên đều an toàn. Với $\omega_1^M, \dots, \omega_5^M$, lực lượng của poset không cho biết điều gì.
2. Chỉ ở phần 3, với $\kappa = \theta$. Nếu $\theta$ kỳ dị, thì nó là cận trên nhỏ nhất của các bản số nhỏ hơn, và chứng minh này không chỉ ra rằng các bản số ấy vẫn là bản số. Khi đó mọi bản số chính quy $\mu \ge \theta$ đều lớn hơn $\theta$, và chứng minh cho chúng không thay đổi. Thật ra $\theta$ cũng an toàn: theo @exr:pcar-least-theta, một poset như vậy có $\theta'$-cc với một bản số chính quy $\theta' < \theta$ nào đó.
3. Đó là $\omega$, $\omega_3^M$ và $\omega_4^M$. Poset này có lực lượng $\aleph_2$ trong $M$, nên nó có $\omega_3$-cc, và nó làm cho $\omega_2^M$ trở thành đếm được.
4. Poset này đếm được, nên nó có ccc, và các bản số trong hai mô hình là như nhau. Theo @prop:pcar-power-bound với $\kappa = \omega_3$, ta có $2^{\aleph_3} \le \aleph_0^{\aleph_3} = \aleph_4$ trong $M[G]$. Vậy $2^{\aleph_3} = \aleph_4$.
:::

::: answer chk:pcar-delta-system
1. Lõi là tập rỗng. Nếu mọi $A_\delta$ là cùng một tập $A$, thì $S'$ có một phần dừng nằm trên mọi phần tử của $A$, và tại đó $A_\delta \cap \delta = A = R$. Các phần trên là rỗng.
2. Tập $A_\delta \cap \delta$ có thể có $\mu$ phần tử. Nó phải bị chặn trong $\delta$, và muốn vậy thì độ đồng cuối của $\delta$ phải lớn hơn $\mu$. Một tập con vô hạn của một $\delta$ có độ đồng cuối $\omega$ có thể đồng cuối trong $\delta$.
3. Ở đây $2^{<\omega_3} = 2^{\aleph_2} = \aleph_3$. Vậy hệ quả cho $\omega_4$-cc, và cùng với nó là $\theta$-cc với mọi $\theta \ge \omega_4$.
4. Không. Với $\alpha < \beta < \gamma$, ta có $A_\alpha \cap A_\beta = \alpha$ và $A_\beta \cap A_\gamma = \beta$. Vậy ngay cả ba tập trong số này cũng không tạo thành một hệ Δ. Với $\kappa = \omega_1$ và $\theta = \omega_1$, bổ đề là sai.
:::

::: answer chk:pcar-closed
1. Bản số $\aleph_\omega$ là kỳ dị. Lấy các điều kiện $p_0 \subseteq p_1 \subseteq \dots$ với $|p_n| = \aleph_n$. Một cận dưới phải nhận $\bigcup_n p_n$ làm tập con. Tập này có $\aleph_\omega$ phần tử, nên không có cận dưới nào. Độ dài $\omega$ của dãy nhỏ hơn $\aleph_\omega$.
2. Không. Nếu poset không có nguyên tử dưới một điều kiện nào đó, thì bài tập sẽ cho một phản xích không đếm được ở dưới điều kiện này. Vậy các điều kiện $q$ có các mở rộng đôi một tương thích là trù mật. Khi đó mỗi bộ lọc generic thuộc $M$, như trong @exr:pcar-finite.
3. Giả thiết là $\lambda^{\aleph_2} = \lambda$. Theo @prop:cof-gch-powers, đẳng thức này đúng khi và chỉ khi $\operatorname{cf} \lambda > \omega_2$. Vậy $\aleph_3$, $\aleph_{\omega + 1}$ và $\aleph_{\omega_3}$ thỏa mãn nó. Với $\aleph_\omega$ và $\aleph_{\omega_1}$ thì nó sai.
4. Poset này thêm các tập con của $\omega_1$. Mỗi phần đầu đếm được của các tập con ấy thuộc $M$.
:::

::: answer chk:pcar-product
1. Bộ lọc generic duy nhất trên $\mathbb{Q}$ là $H = \{\mathbb{1}\}$, và $M[H] = M$. Định lý không nói điều gì mới: $G \times \{\mathbb{1}\}$ là generic khi và chỉ khi $G$ là generic.
2. Nếu $d \in M[c_0]$, thì $c_1(n) = d(n) - c_0(n)$ theo modulo $2$, nên $c_1 \in M[c_0]$. Nhưng $c_1$ là một số thực Cohen trên $M[c_0]$, nên nó không thuộc $M[c_0]$.
3. Có. Một dãy giảm các cặp cho hai dãy giảm. Các cận dưới $p$ và $q$ của hai dãy này cho cận dưới $(p, q)$.
4. Đổi chỗ hai giá trị $0$ và $1$ trong mỗi điều kiện. Đây là một tự đẳng cấu của $\operatorname{Fn}(\omega, 2)$ trong $M$, nên $c'$ là một số thực Cohen trên $M$. Nó thuộc $M[c]$, nên nó không phải là số thực Cohen trên $M[c]$.
:::

::: answer chk:pcar-knaster
1. Một poset đếm được không có tập con không đếm được nào, nên không có gì phải chỉ ra.
2. Đỉnh $t_1$ không nằm dưới và không bằng $u = t_0$, nên $i = 1$. Đỉnh $u_1$ nằm trên $t_0$, còn $t_0$ và $t_1$ là hai đỉnh không so sánh được của cùng một tầng. Vậy $t_1$ và $u_1$ không so sánh được, và hai cặp không tương thích ở vị trí thứ hai.
3. Có. Poset $\operatorname{Fn}(\omega, 2)$ đếm được, nên nó có tính chất Knaster, và $\mathbb{P}_T$ có ccc. Dùng phần 1 của @prop:pcar-knaster.
4. Có. Poset này có ccc, nên mọi bản số vẫn như cũ.
:::

::: answer chk:pcar-collapse
1. Ở đây $\kappa = \omega_2$, và $\operatorname{cf} \omega_{\omega_1} = \omega_1 < \omega_2$. Vậy $\rho = \omega_{\omega_1 + 1}$. Poset này loại bỏ mọi bản số từ $\omega_3$ đến $\omega_{\omega_1 + 1}$.
2. Poset $\operatorname{Fn}(\omega, \omega_4)^M$. Nó có lực lượng $\aleph_4$, nên mọi bản số từ $\omega_5^M$ trở lên đều còn lại, và $\omega_4^M$ trở thành đếm được.
3. Hàng $0$ là rỗng trong mỗi điều kiện, vì không có số thứ tự nào nhỏ hơn $0$. Trong hàng $1$, mục duy nhất có thể có là $0$.
4. Ta có $\omega_1^{M[G]} = \theta$, và $\omega_2^{M[G]}$ là bản số kế tiếp của $\theta$ trong $M$.
:::

::: answer chk:pcar-proper
1. Mỗi phần tử đếm được của $X$ là một tập con của $X$. Vậy $D \cap X = D$ với mỗi tập trù mật $D \in X$, và mỗi điều kiện là một điều kiện chủ.
2. Không. Theo @exr:pcar-closed-antichain, có một phản xích không đếm được dưới $p$. Ta có thể lấy một phản xích tối đại $A \in X$ của $\mathbb{P}$ có không đếm được phần tử dưới $p$. Cho $D$ là tập các điều kiện nằm dưới một phần tử của $A$. Tập này trù mật và thuộc $X$. Lấy $a \in A \setminus X$ với $a \le p$. Mỗi phần tử $d \in D \cap X$ nằm dưới một $a' \in A \cap X$ nào đó, và $a' \perp a$. Vậy $a$ không tương thích với phần tử nào của $D \cap X$.
3. Ở phần 1, để có một mô hình con $X$ với $\delta_X \in S$. Tập các $\delta_X$ nhận một tập club làm tập con, và một tập không bị chặn có thể không gặp một tập club.
4. Có. Tập $S$ là một tập club, nên khi thêm cận trên nhỏ nhất của hợp của một dãy giảm các điều kiện vào hợp ấy, ta được một cận dưới. Vậy $\mathbb{C}_S$ là $\sigma$-đóng, và nó thích đáng theo @thm:pcar-proper.
:::

::: answer chk:pcar-computing
1. Lựa chọn $\gamma = 1$. Nhóm của $R = \{0\}$ có $\{0, 1\}$, $\{0, 2\}$ và $\{0, 3\}$ với các phần trên $\{1\}$, $\{2\}$ và $\{3\}$. Tập $\{1, 2\}$ thuộc nhóm của $R = \emptyset$.
2. Cả ba tập tạo thành một hệ Δ với lõi $\{9\}$, và chương trình tìm bỏ sót hệ này. Với $\gamma = 0$, mọi tập nằm trong một nhóm và có chung điểm $9$. Với $\gamma \ge 1$, hai trong số các tập chỉ nằm trong cùng một nhóm nếu cả hai không có phần tử nào nhỏ hơn $\gamma$, và khi đó chúng lại có chung điểm $9$. Vậy chương trình tìm cho một hệ có một thành viên.
3. Ở đây $\operatorname{cf} \omega_{\omega + 1} = \omega_{\omega + 1}$, nên $\rho = \aleph_{\omega + 1}$. Tên của $\aleph_0$, $\aleph_1$ và $\aleph_2$ không thay đổi. Các bản số $\aleph_3$, $\aleph_4$, $\aleph_\omega$ và $\aleph_{\omega + 1}$ bị mất, và $\aleph_{\omega + 2}$ trở thành $\aleph_3$.
:::

## Bài tập

::: solution exr:pcar-finite
1. Phản xích lớn nhất có lực lượng $8$. Tám dãy có độ dài $3$ đôi một không tương thích. Trong một phản xích bất kỳ, hãy thay mỗi dãy bằng một mở rộng có độ dài $3$. Các thành viên khác nhau nhận các mở rộng khác nhau, nên có nhiều nhất là $8$ thành viên. Poset này hữu hạn, nên nó có $\theta$-cc với mọi $\theta$ vô hạn.
2. Giả sử một $p$ nào đó không có mở rộng như vậy. Khi đó $p$ có hai mở rộng không tương thích $r_0$ và $p_1$. Điều kiện $p_1$ có hai mở rộng không tương thích $r_1$ và $p_2$, và cứ thế tiếp tục. Với $m < n$, ta có $r_n \le p_{m + 1} \perp r_m$. Vậy $\{r_0, r_1, \dots\}$ là một phản xích vô hạn, và $\mathbb{Q}$ không có $\omega$-cc.
3. Tập các điều kiện $q$ của phần 2 thuộc $M$ và trù mật. Cho $q \in G$ là một trong các điều kiện ấy. Ta khẳng định rằng $G = \{s : s \text{ tương thích với } q\}$, và tập này thuộc $M$. Nếu $s \in G$, thì $s$ và $q$ có một mở rộng chung. Ngược lại, cho $r \le s$ và $r \le q$. Tập mọi $t$ với $t \le r$ hoặc $t \perp r$ là trù mật, nên $G$ có một $t$ như vậy. Lấy $t' \in G$ nằm dưới $t$ và $q$. Khi đó $t'$ và $r$ đều là mở rộng của $q$, nên chúng tương thích. Do đó $t \perp r$ là sai, và $t \le r \le s$. Vậy $s \in G$.
:::

::: solution exr:pcar-closed-antichain
Cho $p_\emptyset$ là một điều kiện bất kỳ. Khi đã có $p_s$, cho $p_{s0}$ và $p_{s1}$ là hai mở rộng không tương thích của $p_s$. Các mở rộng này tồn tại, vì $\mathbb{P}$ không có nguyên tử. Với $x \in 2^\omega$, dãy $(p_{x \restriction n})_{n \in \omega}$ là dãy giảm, nên nó có một cận dưới $p_x$.

Cho $x \ne y$, và cho $n$ là vị trí đầu tiên với $x(n) \ne y(n)$. Khi đó $p_x$ và $p_y$ nằm dưới hai mở rộng không tương thích của $p_{x \restriction n}$. Vậy $p_x \perp p_y$. Tập $\{p_x : x \in 2^\omega\}$ là một phản xích có lực lượng $2^{\aleph_0}$. Lực lượng này không đếm được, nên $\mathbb{P}$ không có ccc.
:::

::: solution exr:pcar-powers
Poset $\mathbb{P}$ có lực lượng $\aleph_3$ trong $M$, nó có $\omega_2$-cc, và mọi bản số được bảo toàn. Trong @ex:pcar-aleph-three, ta đã thấy $2^{\aleph_0} = \aleph_1$ và $2^{\aleph_1} = \aleph_3$.

- Với $\kappa = \omega_2$, poset có $\kappa^+$-cc, và $|\mathbb{P}|^{\aleph_2} = \aleph_3^{\aleph_2} = \aleph_3$ khi có GCH. Theo @prop:pcar-power-bound, $2^{\aleph_2} \le \aleph_3$. Vậy $2^{\aleph_2} = \aleph_3$.
- Với $\kappa = \omega_3$, ta được $\aleph_3^{\aleph_3} = \aleph_4$. Vậy $2^{\aleph_3} = \aleph_4$.
- Với $\kappa = \omega_4$, ta được $\aleph_3^{\aleph_4} = \aleph_5$. Vậy $2^{\aleph_4} = \aleph_5$.

Vậy $2^\mu = \mu^+$ với $\mu = \aleph_0, \aleph_2, \aleph_3, \aleph_4$, và đẳng thức này chỉ sai với $\mu = \aleph_1$.
:::

::: solution exr:pcar-countable-product
Tập $\mathbb{P} \times \mathbb{Q}$ đếm được trong $M$, nên mọi phản xích trong đó đều đếm được. Poset này không có nguyên tử: nếu $p_0 \perp p_1$ là các mở rộng của $p$, thì $(p_0, q)$ và $(p_1, q)$ là các mở rộng không tương thích của $(p, q)$.

Theo @thm:fpos-countable-atomless, có một phép nhúng trù mật từ $\omega^{<\omega}$ vào $\mathbb{P} \times \mathbb{Q}$. Poset $\operatorname{Fn}(\omega, 2)$ cũng đếm được và không có nguyên tử, nên cũng có một phép nhúng trù mật từ $\omega^{<\omega}$ vào poset ấy. Theo @prop:fnam-dense-embedding, cả ba poset có cùng các mở rộng generic. Theo @thm:pcar-product, $M[G][H] = M[G \times H]$. Đây là một mở rộng bằng một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$, nên nó là $M[c]$ với một số thực Cohen $c$.
:::

::: solution exr:pcar-theta-necessary
Cho $x, y, z$ khác nhau, và giả sử $A_x, A_y, A_z$ tạo thành một hệ Δ với lõi $R$. Với $x \ne y$, cho $k$ là vị trí đầu tiên với $x(k) \ne y(k)$. Khi đó $A_x \cap A_y = \{x \restriction n : n \le k\}$. Vậy lõi xác định $k$, và $k$ là như nhau với cả ba cặp. Khi đó $x(k)$, $y(k)$ và $z(k)$ là ba phần tử khác nhau của $\{0, 1\}$, mâu thuẫn.

Có ít nhất $\aleph_2$ tập $A_x$, và mỗi tập đều đếm được. Vậy kết luận của bổ đề sai với $\kappa = \omega_1$ và $\theta = \omega_2$. Giả thiết không được thỏa mãn là $|\omega_1|^{\aleph_0} < \aleph_2$.
:::

::: solution exr:pcar-suslin-branch
Giả sử $\dot{b}$ là một tên và $p$ cưỡng bức rằng $\dot{b}$ là một nhánh đồng cuối của $\check{T}$. Ta làm việc trong $M$.

*Hai đỉnh khác nhau.* Cho $q \le p$. Giả sử với mỗi $\alpha < \omega_1$, mọi mở rộng của $q$ quyết định đỉnh của $\dot{b}$ ở tầng $\alpha$ đều cho cùng một đỉnh $b_\alpha$. Với $\alpha < \beta$, có một mở rộng của $q$ quyết định cả hai đỉnh, nên $b_\alpha <_T b_\beta$. Khi đó $\{b_\alpha : \alpha < \omega_1\}$ là một nhánh đồng cuối trong $M$, mâu thuẫn. Vậy $q$ có hai mở rộng, mỗi mở rộng cưỡng bức một đỉnh thuộc $\dot{b}$, sao cho hai đỉnh này khác nhau và nằm ở cùng một tầng.

*Một cây các điều kiện.* Ta xây dựng các điều kiện $p_s \le p$ với $s \in 2^{<\omega}$, các số thứ tự đếm được $\alpha_0 < \alpha_1 < \dots$ và các đỉnh $t_s$. Điều kiện $p_s$ cưỡng bức rằng $t_s$ là đỉnh của $\dot{b}$ ở tầng $\alpha_n$, trong đó $n$ là độ dài của $s$. Giả sử việc này đã xong với độ dài $n$. Mỗi điều kiện trong số $2^n$ điều kiện $p_s$ có hai mở rộng cưỡng bức các đỉnh khác nhau ở một tầng $\beta_s$ nào đó. Cho $\alpha_{n + 1}$ lớn hơn $\alpha_n$ và mọi $\beta_s$. Mở rộng tất cả các điều kiện này sao cho chúng quyết định đỉnh ở tầng $\alpha_{n + 1}$, và gọi chúng là $p_{s0}$ và $p_{s1}$. Khi đó $t_{s0} \ne t_{s1}$, vì hai đỉnh này nằm trên hai đỉnh khác nhau của tầng $\beta_s$.

*Quá nhiều đỉnh.* Đặt $\alpha = \sup_n \alpha_n < \omega_1$. Với $x \in 2^\omega$, cho $q_x$ là một cận dưới của các $p_{x \restriction n}$ sao cho $q_x$ cũng quyết định đỉnh $u_x$ của $\dot{b}$ ở tầng $\alpha$. Khi đó $u_x$ nằm trên mọi $t_{x \restriction n}$. Với $x \ne y$, ta được $u_x \ne u_y$. Vậy tầng $\alpha$ có ít nhất $2^{\aleph_0}$ đỉnh. Nhưng tầng này đếm được, mâu thuẫn.

Một cây Suslin không có xích không đếm được nào, nên nó không có nhánh đồng cuối nào trong $M$. Một nhánh không đếm được của một cây có các tầng đếm được là một nhánh đồng cuối.
:::

::: solution exr:pcar-sigma-stationary
Ta làm việc trong $M$. Cho $p$ cưỡng bức rằng $\dot{C}$ là một tập club trong $\check{\omega}_1$. Đặt $p_0 = p$ và $\gamma_0 = 0$. Khi đã có $p_\alpha$ và $\gamma_\alpha$, chọn $p_{\alpha + 1} \le p_\alpha$ và $\gamma_{\alpha + 1} > \gamma_\alpha$ với $p_{\alpha + 1} \Vdash \check{\gamma}_{\alpha + 1} \in \dot{C}$. Có thể chọn như vậy, vì $p_\alpha$ cưỡng bức rằng $\dot{C}$ không bị chặn. Với một số thứ tự giới hạn $\alpha < \omega_1$, cho $p_\alpha$ là một cận dưới của $(p_\xi)_{\xi < \alpha}$, và đặt $\gamma_\alpha = \sup_{\xi < \alpha} \gamma_\xi$. Điều kiện $p_\alpha$ cưỡng bức rằng $\gamma_\alpha$ là một giới hạn của các phần tử của $\dot{C}$. Vậy $p_\alpha \Vdash \check{\gamma}_\alpha \in \dot{C}$.

Tập $\{\gamma_\alpha : 0 < \alpha < \omega_1 \text{ là một số thứ tự giới hạn}\}$ là một tập club trong $M$. Vậy nó có một phần tử $\gamma_\alpha \in S$. Khi đó $p_\alpha \le p$ cưỡng bức $\dot{C} \cap \check{S} \ne \emptyset$. Dưới mỗi mở rộng của $p$ cũng có một điều kiện như vậy, theo cùng cách xây dựng. Vậy $S$ gặp mỗi tập club của $M[G]$. Theo @thm:pcar-closed, $\omega_1$ là như nhau trong hai mô hình.
:::

::: solution exr:pcar-chain-union
Giả sử $M[H]$ nhận mọi $M_n$ làm tập con, trong đó $H$ là generic trên $\mathbb{P} \in M$ đối với $M$. Cho $\mu$ là một bản số chính quy không đếm được của $M$ với $|\mathbb{P}| < \mu$. Khi đó $\mathbb{P}$ có $\mu$-cc trong $M$. Theo @thm:pcar-cc, số thứ tự $\mu$ là một bản số của $M[H]$, và nó không đếm được trong mô hình này.

Có một $n$ với $\delta_n \ge \mu$. Hợp của $G_n$ là một hàm từ $\omega$ lên $\delta_n$, và hàm này thuộc $M_{n + 1} \subseteq M[H]$. Vậy $\mu$ đếm được trong $M[H]$, mâu thuẫn.

Mỗi $M_n$ là một mô hình bắc cầu đếm được của ZFC có các số thứ tự của $M$. Vậy dãy này là một xích các mô hình của ZFC, và không có gì trong từng bước cho thấy rằng không thể đạt tới giới hạn.
:::

::: solution exr:pcar-no-amalgam
Cho $D_0, D_1, \dots$ là một danh sách mọi tập con mở trù mật của $\operatorname{Fn}(\omega, 2)$ trong $M$. Danh sách này tồn tại, vì $M$ đếm được. Ta định nghĩa $c$ và $d$ trên các tập hữu hạn ngày càng lớn. Đặt $k_0 = 0$. Giả sử $c$ và $d$ đã được định nghĩa ở dưới $k = k_n$.

- Mở rộng $c \restriction k$ thành một điều kiện trong $D_n$ có miền xác định là một số thứ tự $l \ge k$. Việc này định nghĩa $c$ ở dưới $l$. Đặt $d(i) = 0$ với $k \le i < l$, đặt $d(l) = 1$, và đặt $c(l) = z(n)$, trong đó $z$ được xem như một hàm vào $2$.
- Mở rộng $d \restriction (l + 1)$ thành một điều kiện trong $D_n$ có miền xác định là một số thứ tự $m \ge l + 1$. Việc này định nghĩa $d$ ở dưới $m$. Đặt $c(i) = 0$ với $l + 1 \le i < m$, đặt $c(m) = 1$ và $d(m) = 0$. Đặt $k_{n + 1} = m + 1$.

Mỗi $D_n$ chứa một phần hữu hạn của $c$ và một phần hữu hạn của $d$. Vậy cả hai đều là số thực Cohen trên $M$.

Giả sử một mô hình bắc cầu $N$ của ZFC chứa $c$ và $d$. Trong $N$, ta tìm lại được $z$. Nếu đã biết $k = k_n$, thì $l$ là vị trí đầu tiên từ $k$ trở đi với $d(l) = 1$, và $z(n) = c(l)$. Tiếp theo, $m$ là vị trí đầu tiên sau $l$ với $c(m) = 1$, và $k_{n + 1} = m + 1$. Vậy $z \in N$. Tập này mã hóa một thứ tự tốt của $\omega$, và theo @thm:absm-recursion, kiểu của thứ tự tốt này thuộc $N$. Kiểu này là số thứ tự nhỏ nhất không thuộc $M$. Vậy $N$ có nhiều số thứ tự hơn $M$. Nói riêng, $N$ không phải là một mở rộng generic của $M$.
:::

::: solution exr:pcar-cohen-knaster
1. Cho $\mathbb{P} = \bigcup_{n < \omega} C_n$ với các tập có tâm $C_n$, và cho $X \subseteq \mathbb{P}$ không đếm được. Có một $X \cap C_n$ không đếm được, và hai phần tử bất kỳ của tập này đều tương thích.
2. Poset $\operatorname{Fn}(\omega, 2)$ đếm được, và mỗi tập $\{p\}$ là có tâm.
3. Cho $(s_0, e_0), \dots, (s_{k - 1}, e_{k - 1})$ là một danh sách hữu hạn các cặp với $s_i \in 2^{<\omega}$ và $e_i \in 2$, sao cho các lân cận $N_{s_i}$ đôi một rời nhau. Cho $C$ là tập mọi điều kiện $p$ sao cho mỗi $x \in \operatorname{dom}(p)$ nằm trong một $N_{s_i}$ nào đó, và khi đó $p(x) = e_i$. Mọi điều kiện trong $C$ là các phần của cùng một hàm trên $\bigcup_i N_{s_i}$. Vậy hợp của hữu hạn điều kiện trong số đó là một điều kiện, và $C$ là có tâm.

   Cho $p$ là một điều kiện bất kỳ. Miền xác định của $p$ là một tập con hữu hạn của $2^\omega$, nên các điểm của nó có các lân cận $N_s$ đôi một rời nhau. Cùng với các giá trị của $p$, ta được một danh sách mà tập $C$ của nó chứa $p$. Chỉ có đếm được danh sách như vậy. Vậy $\operatorname{Fn}(2^\omega, 2)$ là hợp của đếm được tập có tâm.
:::

::: solution exr:pcar-collapse-cohen
Với $\alpha = \omega \cdot \xi + k$, cho $e(\alpha) \in \{0, 1\}$ là tính chẵn lẻ của $k$. Với một điều kiện $p$ của $\operatorname{Fn}(\omega, \omega_1)$, đặt $\bar{p} = e \circ p$. Đây là một điều kiện của $\operatorname{Fn}(\omega, 2)$.

Cho $D \in M$ trù mật trong $\operatorname{Fn}(\omega, 2)$, và cho $D'$ là tập các $p$ với $\bar{p} \in D$. Tập này thuộc $M$, và nó trù mật: với $p$ đã cho, lấy $d \in D$ với $d \supseteq \bar{p}$. Cho $p'$ mở rộng $p$ bằng cách đặt $p'(n) = d(n)$ với $n \in \operatorname{dom}(d) \setminus \operatorname{dom}(p)$. Vì $e(0) = 0$ và $e(1) = 1$, ta có $\bar{p}' = d$. Vậy $G$ có một phần tử $p$ với $\bar{p} \in D$, và $\bar{p}$ là một phần hữu hạn của $c$. Vậy $c$ là một số thực Cohen trên $M$.

Hai mô hình này khác nhau. Theo ccc, $\omega_1^M$ không đếm được trong $M[c]$, và nó đếm được trong $M[G]$.
:::

::: solution exr:pcar-levy-homogeneous
Cho $p$ và $q$ là các điều kiện. Với một hoán vị $\pi$ của $\kappa$, đặt
$$ i_\pi(p) = \{((\alpha, \pi(\xi)), \eta) : ((\alpha, \xi), \eta) \in p\} . $$
Các giá trị ở hàng $\alpha$ vẫn ở hàng $\alpha$, nên $i_\pi(p)$ là một điều kiện. Ánh xạ $i_\pi$ bảo toàn $\subseteq$ theo cả hai chiều và có ánh xạ ngược $i_{\pi^{-1}}$. Vậy nó là một tự đẳng cấu.

Cho $a$ là tập các tọa độ thứ hai trong $\operatorname{dom}(p)$, và $b$ là tập tương tự với $q$. Cả hai có lực lượng nhỏ hơn $\kappa$. Vậy có một hoán vị $\pi$ của $\kappa$ với $\pi[a] \cap b = \emptyset$: chọn $b' \subseteq \kappa \setminus (a \cup b)$ có lực lượng $|a|$, đổi chỗ $a$ và $b'$, và giữ nguyên mọi điểm khác. Khi đó $\operatorname{dom}(i_\pi(p))$ và $\operatorname{dom}(q)$ rời nhau. Vậy $i_\pi(p) \cup q$ là một điều kiện, và $i_\pi(p)$ và $q$ tương thích.
:::

::: solution exr:pcar-least-theta
Viết $s = s(\mathbb{P})$. Mỗi phản xích có lực lượng nhỏ hơn $s$, và với mỗi bản số $\mu < s$ có một phản xích có lực lượng $\mu$. Điều tương tự đúng với $s(p)$ và các điều kiện dưới $p$. Nếu $q \le p$, thì $s(q) \le s(p)$.

1. Cho trước $p$. Trong số các $q \le p$, lấy một điều kiện có $s(q)$ nhỏ nhất. Khi đó mọi mở rộng của $q$ có cùng bản số ấy, nên $q$ là ổn định. Vì vậy phản xích $W$ là một phản xích tối đại của $\mathbb{P}$, và $|W| < s$.
2. *Trường hợp $s = \omega$.* Theo tính ổn định, $s(q) = \omega$ với mọi $q \le p$, nên mỗi $q \le p$ có hai mở rộng không tương thích. Như trong @exr:pcar-finite, ta được một phản xích vô hạn dưới $p$. Kết quả này mâu thuẫn với $s = \omega$.

   *Trường hợp $s$ kỳ dị.* Đặt $\lambda = \operatorname{cf} s < s$, và cho $(s_i)_{i < \lambda}$ là các bản số nhỏ hơn $s$ có cận trên nhỏ nhất $s$. Vì $\lambda < s(p)$, có một phản xích $\{q_i : i < \lambda\}$ dưới $p$. Theo tính ổn định, $s(q_i) = s > s_i$. Vậy có một phản xích $A_i$ có lực lượng $s_i$ dưới $q_i$. Với $i \ne j$, mỗi phần tử của $A_i$ không tương thích với mỗi phần tử của $A_j$. Vậy $\bigcup_i A_i$ là một phản xích có lực lượng $s$. Đây là một mâu thuẫn.
3. Cho $\nu$ là cận trên nhỏ nhất của các $s(p)$ với $p \in W$. Cho $A$ là một phản xích bất kỳ. Mỗi $a \in A$ tương thích với một $p \in W$ nào đó, và ta chọn một mở rộng chung $a'$ của $a$ và $p$ này. Với các $a$ khác nhau, các $a'$ không tương thích. Vậy số phần tử của $A$ ứng với $p$ nhỏ hơn $s(p)$, và $|A| \le |W| \cdot \nu$.

   *Trường hợp $s = \omega$.* Khi đó $W$ hữu hạn và mọi $s(p)$ hữu hạn. Vậy mọi phản xích có lực lượng không vượt quá $|W| \cdot \nu < \omega$, và kết quả này mâu thuẫn với $s = \omega$.

   *Trường hợp $s$ kỳ dị.* Nếu $\nu < s$, thì $|W| \cdot \nu < s$. Bản số $s$ là một bản số giới hạn, nên có một $\mu < s$ lớn hơn tích này, và không có phản xích nào có lực lượng $\mu$. Đây là một mâu thuẫn. Vậy $\nu = s$. Cho $\lambda$ và $(s_i)_{i < \lambda}$ như trong phần 2. Bằng đệ quy, chọn các $p_i \in W$ khác nhau với $s(p_i) > s_i$. Có thể chọn như vậy: có ít hơn $\lambda = \operatorname{cf} s$ bản số $s(p_j)$ với $j < i$, và tất cả đều nhỏ hơn $s$, nên chúng có một chặn trên nhỏ hơn $s$. Lấy một phản xích có lực lượng $s_i$ dưới mỗi $p_i$. Hợp của chúng là một phản xích có lực lượng $s$, mâu thuẫn.
:::

::: solution exr:pcar-shooting-complement
1. Cho $\delta = \delta_X \notin S$, và giả sử $q$ là một điều kiện chủ của $X$. Lấy $r \le q$ với $\max r > \delta$. Cho $\beta < \delta$. Tập $E_\beta = \{c : \max c > \beta\}$ trù mật và thuộc $X$. Vậy có một $d \in E_\beta \cap X$ tương thích với $r$. Một trong hai tập $d$ và $r$ là một phần đầu của tập kia. Vì $d \in X$, ta có $\max d \in X \cap \omega_1 = \delta$. Vậy $d$ là một phần đầu của $r$, và $\max d$ là một phần tử của $r$ với $\beta < \max d < \delta$. Điều này đúng với mỗi $\beta < \delta$. Vậy $\delta$ là một điểm giới hạn của tập đóng $r$, và $\delta \in r \subseteq S$. Đây là một mâu thuẫn.
2. Cho $S' \subseteq S$ là dừng trong $M$, và cho $p$ cưỡng bức rằng $\dot{C}'$ là một tập club. Lấy $E$ như trong phần 3 của chứng minh của @thm:pcar-proper, bây giờ với $\mathbb{C}_S$ và $\dot{C}'$. Vì $S'$ là dừng, có một $X \preccurlyeq H(\theta)$ đếm được với $S, \mathbb{C}_S, p, E \in X$ và $\delta_X \in S'$. Cho $D_0, D_1, \dots$ là một danh sách các tập trù mật thuộc $X$. Như trong chứng minh của @thm:pcar-club-shooting, có một dãy giảm $p = p_0 \ge p_1 \ge \dots$ trong $X$ với $p_{n + 1} \in D_n$, sao cho các phần tử lớn nhất của các $p_n$ hội tụ đến $\delta_X$. Hợp của dãy này cùng với $\delta_X \in S$ là một điều kiện $q$. Điều kiện này nằm dưới một phần tử của $D_n \cap X$ với mỗi $n$, nên nó là một điều kiện chủ. Phần cuối của chứng minh của @thm:pcar-proper cho thấy $q \Vdash \check{\delta}_X \in \dot{C}'$. Vậy $q$ cưỡng bức rằng $\dot{C}'$ gặp $S'$.
3. Nếu $S' \cap S$ là dừng trong $M$, thì theo phần 2 nó là dừng trong $M[G]$, và $S'$ cũng vậy. Nếu $S' \cap S$ không dừng trong $M$, thì có một tập club $E \in M$ không gặp $S' \cap S$. Trong $M[G]$, tập $E \cap C$ là một tập club, và $C \subseteq S$. Vậy $E \cap C$ không gặp $S'$, và $S'$ không dừng.
:::

::: solution exr:pcar-sigma-size
*Các phản xích lớn.* Cho $r \in \mathbb{P}$. Các điều kiện dưới $r$ tạo thành một poset $\sigma$-đóng không có nguyên tử. Theo @exr:pcar-closed-antichain và CH, có một phản xích có lực lượng $\aleph_1$ dưới $r$.

*Phép nhúng.* Đặt $i(\emptyset) = \mathbb{1}$. Cho $\alpha < \omega_1$, cho $s: \alpha \to \omega_1$, và giả sử $i$ đã được định nghĩa trên mọi $s \restriction \beta \in \mathbb{T}$ với $\beta \le \alpha$, sao cho các hàm dài hơn có các giá trị mạnh hơn. Cho $L_s$ là tập các điều kiện nằm dưới mọi giá trị này. Tập này khác rỗng, vì $\mathbb{P}$ là $\sigma$-đóng. Nó là tập mở. Cho $D_s$ là tập các $q \in L_s$ với $q \le p_\alpha$ hoặc $q \perp p_\alpha$. Mỗi phần tử của $L_s$ có một mở rộng trong $D_s$, và $D_s$ là tập mở. Vậy có một phản xích có lực lượng $\aleph_1$ nằm trong $D_s$, và ta mở rộng nó thành một phản xích tối đại $A_s \subseteq D_s$ của $L_s$. Phản xích này có lực lượng $\aleph_1$, vì $|\mathbb{P}| = \aleph_1$. Cho $\xi \mapsto i(s \cup \{(\alpha, \xi)\})$ là một song ánh từ $\omega_1$ lên $A_s$. Như vậy $i$ được định nghĩa trên toàn bộ $\mathbb{T}$ bằng đệ quy.

*Thứ tự và tính không tương thích.* Nếu $t \supseteq s$, thì $i(t) \le i(s)$. Nếu $t$ và $t'$ không tương thích, cho $\alpha$ là vị trí đầu tiên mà chúng khác nhau, và $s = t \restriction \alpha$. Khi đó $i(t)$ và $i(t')$ nằm dưới hai phần tử khác nhau của $A_s$. Vậy $i(t) \perp i(t')$.

*Tính trù mật.* Cho $r \in \mathbb{P}$, và cho $\alpha < \omega_1$ với $p_\alpha = r$. Ta xây dựng một hàm $t: \alpha + 1 \to \omega_1$ và một dãy giảm $(r_\beta)_{\beta \le \alpha}$ dưới $r$ với $r_\beta \le i(t \restriction (\beta + 1))$. Giả sử việc này đã xong ở dưới $\beta$. Cho $r'$ là một cận dưới của $r$ và mọi $r_\eta$ với $\eta < \beta$. Khi đó $r' \in L_{t \restriction \beta}$. Vì $A_{t \restriction \beta}$ là tối đại, $r'$ tương thích với một trong các phần tử của nó. Phần tử này cho $t(\beta)$, và $r_\beta$ là một mở rộng chung. Cuối cùng, $r_\alpha$ nằm dưới $i(t)$ và dưới $p_\alpha$. Theo cách chọn $D_{t \restriction \alpha}$, điều kiện $i(t)$ nằm dưới $p_\alpha$ hoặc không tương thích với nó. Vậy $i(t) \le p_\alpha = r$.

*Phần cuối.* Vậy $i$ là một phép nhúng trù mật. Poset $\operatorname{Fn}(\omega_1, 2, \omega_1)$ không có nguyên tử và $\sigma$-đóng, và lực lượng của nó là $\aleph_1^{\aleph_0} = 2^{\aleph_0} = \aleph_1$. Vậy cũng có một phép nhúng trù mật từ $\mathbb{T}$ vào poset này. Theo @thm:fpos-completion, ba bổ sung đầy đủ là đẳng cấu với nhau.

CH cho biết $\operatorname{Fn}(\omega_1, 2, \omega_1)$ có lực lượng $\aleph_1$ và các phản xích có lực lượng cần thiết. Thật ra CH suy ra được từ các giả thiết khác: $\mathbb{P}$ có một phản xích có lực lượng $2^{\aleph_0}$ và chỉ có $\aleph_1$ phần tử.
:::

::: solution exr:pcar-not-proper
1. Tập $T$ là dừng trong $\omega_2$, nên nó không bị chặn. Với $c$ đã cho, lấy một $s \in T$ với $s > \beta$ và $s > \max c$. Khi đó $c \cup \{s\}$ là một mở rộng của $c$ thuộc tập này.
2. Xây dựng một xích tăng liên tục $(N_\xi)_{\xi < \omega_2}$ các mô hình con sơ cấp của $H(\theta)$ có lực lượng $\aleph_1$, với $T, \mathbb{P} \in N_0$, $\omega_1 \subseteq N_0$ và $\xi \in N_{\xi + 1}$. Với $\alpha \in N_\xi \cap \omega_2$, có một hàm từ $\omega_1$ lên $\alpha + 1$ thuộc $N_\xi$. Vậy $\alpha \subseteq N_\xi$, và $\delta_\xi = N_\xi \cap \omega_2$ là một số thứ tự nhỏ hơn $\omega_2$. Tập mọi $\delta_\xi$ là một tập club trong $\omega_2$. Vậy có một $\delta_\xi$ thuộc $T'$, và ta lấy $N = N_\xi$ và $\delta = \delta_\xi$.

   Ta có $\operatorname{cf} \delta = \omega$. Vậy có một tập đếm được $a \subseteq \delta$ đồng cuối trong $\delta$. Theo @thm:lsk-downward, có một $X \preccurlyeq N$ đếm được với $T, \mathbb{P} \in X$ và $a \subseteq X$. Khi đó $\sup(X \cap \omega_2) = \delta$, và $X \preccurlyeq H(\theta)$.

   Giả sử $q$ là một điều kiện chủ của $X$. Lấy $r \le q$ với $\max r > \delta$. Với $\beta \in X \cap \omega_2$, tập của phần 1 thuộc $X$. Vậy nó có một phần tử $d \in X$ tương thích với $r$, và $\beta < \max d < \delta$. Vậy $d$ là một phần đầu của $r$, và $\max d \in r$. Điều này đúng với mọi $\beta$ trong một tập con đồng cuối của $\delta$. Vì $r$ đóng, $\delta \in r \subseteq T$. Nhưng $\delta \in T'$, và $T \cap T' = \emptyset$. Đây là một mâu thuẫn.
3. Đặt $E = \{(r, \beta, \gamma) : r \le p, \ \beta < \gamma < \omega_1, \ r \Vdash \check{\gamma} \in \dot{C}\}$. Như trong phần 2, có một $N \preccurlyeq H(\theta)$ có lực lượng $\aleph_1$ với $T, \mathbb{P}, p, E \in N$, $\omega_1 \subseteq N$ và $\delta = N \cap \omega_2 \in T$. Cho $(X_\xi)_{\xi < \omega_1}$ là một xích như trong bài tập với hợp là $N$, sao cho $X_0$ chứa $T, \mathbb{P}, p, E$ và nhận một tập con đồng cuối của $\delta$ làm tập con. Các số thứ tự $X_\xi \cap \omega_1$ tạo thành một dãy tăng liên tục, và cận trên nhỏ nhất của dãy này là $\omega_1$. Vậy $X_\xi \cap \omega_1 = \xi$ với mọi $\xi$ trong một tập club, và ta có thể lấy $\xi \in S$. Đặt $X = X_\xi$.

   Cho $D_0, D_1, \dots$ là một danh sách các tập trù mật của $\mathbb{P}$ thuộc $X$. Chọn $p = p_0 \ge p_1 \ge \dots$ trong $X$ với $p_{n + 1} \in D_n$. Các tập của phần 1 với $\beta \in X \cap \omega_2$ nằm trong danh sách này. Vậy các phần tử lớn nhất $\max p_n$ hội tụ đến $\sup(X \cap \omega_2) = \delta$. Đặt $q = \bigcup_n p_n \cup \{\delta\}$. Vì $\delta \in T$, đây là một tập con đóng đếm được của $T$ có phần tử lớn nhất $\delta$. Vậy $q$ là một điều kiện dưới $p$, và nó là một điều kiện chủ của $X$. Như trong phần 3 của chứng minh của @thm:pcar-proper, $q \Vdash \check{\xi} \in \dot{C}$. Vậy $q$ cưỡng bức rằng $\dot{C}$ gặp $S$.
4. Theo phần 2, poset này không thích đáng. Theo phần 3, nó bảo toàn các tập con dừng của $\omega_1$. Nó cũng bảo toàn $\omega_1$. Để thấy điều này, cho $p$ cưỡng bức rằng $\dot{f}$ là một hàm từ $\check{\omega}$ vào $\check{\omega}_1$. Làm như phần 3 với $E' = \{(r, n, \gamma) : r \le p, \ r \Vdash \dot{f}(\check{n}) = \check{\gamma}\}$. Điều kiện $q$ cưỡng bức rằng mọi giá trị của $\dot{f}$ thuộc $X \cap \omega_1$, nên $\dot{f}$ không phải là toàn ánh. Bài báo [@fengjech1998] nghiên cứu khi nào một poset thuộc loại này bảo toàn các tập dừng.
:::

::: solution exr:pcar-seven
Nếu lõi có hai phần tử, thì các phần tử còn lại của các thành viên là các điểm khác nhau trong năm điểm còn lại. Vậy có nhiều nhất là $5$ thành viên, và $\{0, 1, 2\}, \{0, 1, 3\}, \dots, \{0, 1, 6\}$ là một ví dụ. Nếu lõi có một phần tử, thì các thành viên dùng các cặp rời nhau từ sáu điểm còn lại. Vậy có nhiều nhất là $3$ thành viên, ví dụ $\{0, 1, 2\}, \{0, 3, 4\}, \{0, 5, 6\}$. Nếu lõi rỗng, thì các thành viên là các bộ ba rời nhau từ bảy điểm, nên có nhiều nhất là $2$ thành viên.

Hàm `WithRoot` của `examples/F9/chains` xác nhận ba số này, và `Largest` cho $5$. @alg:pcar-delta cũng tìm được năm thành viên: với $\gamma = 2$, nhóm của $R = \{0, 1\}$ có năm tập với các phần trên khác nhau.
:::

::: solution exr:pcar-lean
```lean
import Mathlib.SetTheory.Cardinal.Regular

open Ordinal

example (F : ℕ → Set Ordinal) (hF : ∀ n, (F n).Countable)
    (h : ∀ n, ∀ β ∈ F n, β < ω_ 1) :
    ∃ γ < ω_ 1, ∀ β ∈ ⋃ n, F n, β ≤ γ := by
  have hU : Countable (⋃ n, F n) := (Set.countable_iUnion hF).to_subtype
  have hlt : ∀ x : ⋃ n, F n, (x : Ordinal) < ω_ 1 := by
    rintro ⟨β, hβ⟩
    obtain ⟨n, hn⟩ := Set.mem_iUnion.1 hβ
    exact h n β hn
  refine ⟨⨆ x : ⋃ n, F n, (x : Ordinal), Ordinal.iSup_lt_omega_one hlt, ?_⟩
  intro β hβ
  exact Ordinal.le_iSup (fun x : ⋃ n, F n ↦ (x : Ordinal)) ⟨β, hβ⟩
```

Các tập $F_n$ là các tập đếm được của bài tập, và giả thiết `h` nói rằng chúng là tập con của $\omega_1$. Hợp của chúng đếm được theo `Set.countable_iUnion`. Chặn $\gamma$ là cận trên nhỏ nhất của các phần tử của hợp này. Bổ đề `Ordinal.iSup_lt_omega_one` nói rằng cận trên nhỏ nhất của đếm được số thứ tự đếm được là đếm được, nên $\gamma < \omega_1$. Bổ đề này là chỗ mà chứng minh dùng tính chính quy của $\omega_1$. Bổ đề `Ordinal.le_iSup` cho khẳng định cuối cùng.
:::
