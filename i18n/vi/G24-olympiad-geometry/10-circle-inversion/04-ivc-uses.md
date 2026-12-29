---
title: "Những ứng dụng đầu tiên"
source: content/G24-olympiad-geometry/10-circle-inversion/04-ivc-uses.md
source_hash: "1b3d8a39"
translator: agent
reviewed_by: ""
---

Một phép nghịch đảo có tâm tại một trong bốn điểm đưa bất đẳng thức Ptolemy về bất đẳng thức tam giác. Một phép nghịch đảo có tâm tại một điểm giới hạn trả lời câu hỏi mở đầu.

## Bất đẳng thức Ptolemy trong một dòng

::: proposition prop:ivc-ptolemy (Bất đẳng thức Ptolemy bằng phép nghịch đảo) {lean="none: G24 không viết Lean; Mathlib chứng minh bất đẳng thức theo cùng cách này dưới tên EuclideanGeometry.mul_dist_le_mul_dist_add_mul_dist trong Mathlib/Geometry/Euclidean/Inversion/Basic.lean"}
Với bốn điểm bất kỳ $A$, $B$, $C$, $D$ của mặt phẳng, không nhất thiết khác nhau, ta có $\lvert AC \rvert \lvert BD \rvert \le \lvert AB \rvert \lvert CD \rvert + \lvert BC \rvert \lvert DA \rvert$. Nếu $D$ khác $A$, $B$ và $C$, xét phép nghịch đảo có tâm $D$ và $k = 1$. Khi đó dấu bằng xảy ra khi và chỉ khi $B'$ nằm trên đoạn thẳng $A'C'$.
:::

::: proof
Nếu $D = A$ thì cả hai vế của bất đẳng thức là $\lvert AB \rvert \lvert CA \rvert$. Nếu $D = C$ thì cả hai vế là $\lvert BC \rvert \lvert CA \rvert$. Nếu $D = B$ thì vế trái bằng $0$. Bây giờ cho $D$ khác $A$, $B$ và $C$. Theo @eq:ivc-distance với $k = 1$, ta có $\lvert X'Y' \rvert = \lvert XY \rvert / (\lvert DX \rvert \lvert DY \rvert)$ với $X, Y \in \{A, B, C\}$. Theo @thm:iso-triangle-inequality và nhận xét sau định lý đó, $\lvert A'C' \rvert \le \lvert A'B' \rvert + \lvert B'C' \rvert$ với ba điểm bất kỳ, và dấu bằng xảy ra khi và chỉ khi $B'$ nằm trên đoạn thẳng $A'C'$. Vậy
$$ \frac{\lvert AC \rvert}{\lvert DA \rvert \lvert DC \rvert} \le \frac{\lvert AB \rvert}{\lvert DA \rvert \lvert DB \rvert} + \frac{\lvert BC \rvert}{\lvert DB \rvert \lvert DC \rvert} , $$
với cùng trường hợp xảy ra dấu bằng. Nhân hai vế với $\lvert DA \rvert \lvert DB \rvert \lvert DC \rvert > 0$, ta được $\lvert AC \rvert \lvert BD \rvert \le \lvert AB \rvert \lvert CD \rvert + \lvert BC \rvert \lvert DA \rvert$.
:::

@thm:lgt-ptolemy cho biết dấu bằng xảy ra với những thứ tự nào của bốn điểm.

## Chuỗi Steiner

Cho $\omega_1$ và $\omega_2$ có tâm $O_1$, $O_2$ và bán kính $r_1$, $r_2$. Ta nói rằng $\omega_2$ nằm *bên trong* $\omega_1$ khi $\lvert O_1 O_2 \rvert < r_1 - r_2$. Khi đó mỗi điểm $X$ nằm trên hoặc nằm bên trong $\omega_2$ có $\lvert O_1 X \rvert \le \lvert O_1 O_2 \rvert + r_2 < r_1$, nên $X$ nằm bên trong $\omega_1$.

::: definition def:ivc-steiner-chain (Chuỗi đường tròn) {lean="none: G24 không viết Lean; định nghĩa dùng hai kiểu tiếp xúc của prop:hmt-tangent-circles"}
Cho $\omega_2$ nằm bên trong $\omega_1$, và cho $n \ge 3$. Một *chuỗi* gồm $n$ đường tròn đối với $\omega_1$ và $\omega_2$ là một dãy $\gamma_1, \dots, \gamma_n$ các đường tròn đôi một khác nhau có hai tính chất sau. Mỗi $\gamma_i$ tiếp xúc trong với $\omega_1$ và tiếp xúc ngoài với $\omega_2$. Với $i < n$, hai đường tròn $\gamma_i$ và $\gamma_{i+1}$ tiếp xúc ngoài với nhau. Chuỗi này được gọi là *khép kín* nếu $\gamma_n$ và $\gamma_1$ cũng tiếp xúc ngoài với nhau.
:::

Cho hai đường tròn có tâm $P_1 \ne P_2$ và bán kính $\rho_1 \le \rho_2$, tiếp xúc với nhau. Chúng tiếp xúc ngoài khi $\lvert P_1 P_2 \rvert = \rho_1 + \rho_2$, và tiếp xúc trong khi $\lvert P_1 P_2 \rvert = \rho_2 - \rho_1$ (@prop:hmt-tangent-circles). Ngược lại, từ mỗi đẳng thức này suy ra hai đường tròn tiếp xúc với nhau. Thật vậy, theo trường hợp dấu bằng của bất đẳng thức tam giác, một điểm chung phải nằm trên đường thẳng $P_1 P_2$, và dùng một cái thước trên đường thẳng này, ta thấy chỉ có một điểm như thế.

Gọi $D_i$ là tập hợp các điểm nằm bên trong đường tròn có tâm $P_i$. Nếu $\lvert P_1 P_2 \rvert = \rho_1 + \rho_2$ thì không có điểm $X$ nào thuộc cả $D_1$ và $D_2$, vì $\lvert P_1 P_2 \rvert \le \lvert P_1 X \rvert + \lvert X P_2 \rvert$. Nếu $\lvert P_1 P_2 \rvert = \rho_2 - \rho_1$ thì $D_1 \subseteq D_2$, vì $\lvert P_2 X \rvert \le \lvert P_2 P_1 \rvert + \lvert P_1 X \rvert$. Vậy với hai đường tròn tiếp xúc nhau, chúng tiếp xúc ngoài khi và chỉ khi $D_1 \cap D_2$ là tập rỗng, và đường tròn thứ nhất tiếp xúc trong với đường tròn thứ hai khi và chỉ khi $D_1 \subseteq D_2$.

::: theorem thm:ivc-steiner (Định lý Steiner về chuỗi đường tròn) {lean="none: G24 không viết Lean; chứng minh dùng phép nghịch đảo có tâm tại một điểm giới hạn, rồi quay hình vành khuyên"}
Cho $\omega_2$ nằm bên trong $\omega_1$. Giả sử có một chuỗi khép kín gồm $n$ đường tròn đối với $\omega_1$ và $\omega_2$. Khi đó mọi chuỗi gồm $n$ đường tròn đối với hai đường tròn này đều khép kín. Mỗi đường tròn tiếp xúc trong với $\omega_1$ và tiếp xúc ngoài với $\omega_2$ là đường tròn thứ nhất của một chuỗi khép kín gồm $n$ đường tròn.
:::

::: proof
*Hai đường tròn đồng tâm.* Cho $\omega_1$ và $\omega_2$ có cùng tâm $O$ và bán kính $R > r$. Một đường tròn $\gamma$ có tâm $P$ và bán kính $\rho$ tiếp xúc trong với $\omega_1$ và tiếp xúc ngoài với $\omega_2$ khi và chỉ khi $\lvert OP \rvert = R - \rho$ và $\lvert OP \rvert = r + \rho$. Vậy $\rho = (R - r)/2$, và $P$ nằm trên đường tròn có tâm $O$ và bán kính $d = (R + r)/2$. Gọi $\alpha$ là góc thỏa mãn $0^\circ < \alpha < 90^\circ$ và $\sin \alpha = \rho/d = (R - r)/(R + r)$.

Cho hai đường tròn như thế có tâm $P_1 \ne P_2$, và đặt $\theta = \angle P_1 O P_2$. Trung điểm $T$ của $P_1 P_2$ thỏa mãn $OT \perp P_1 P_2$ và $\angle P_1 O T = \theta/2$ theo @prop:iso-apex-line, nên $\lvert P_1 P_2 \rvert = 2d \sin(\theta/2)$ (@fig:ivc-steiner). Công thức này cũng đúng khi $\theta = 180^\circ$, và khoảng cách này tăng theo $\theta$. Vậy hai đường tròn tiếp xúc với nhau khi và chỉ khi $\theta = 2\alpha$, và khi đó chúng tiếp xúc ngoài. Chúng không thể tiếp xúc trong, vì bán kính của chúng bằng nhau.

Viết tâm của $\gamma_i$ dưới dạng $P_i = O + d\,\mathbf{e}(\theta_i)$, với $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)$, trong đó các góc được xét sai khác một bội của $360^\circ$. Nếu cần, ta lấy đối xứng cả hình qua trục $x$ để có $\theta_2 = \theta_1 + 2\alpha$. Giả sử $\theta_j = \theta_1 + 2(j - 1)\alpha$ với $j = i - 1$ và $j = i$, trong đó $2 \le i < n$. Khi đó $\theta_{i+1} = \theta_i \pm 2\alpha$, và nếu là dấu trừ thì $\gamma_{i+1} = \gamma_{i-1}$, điều này sai. Vậy $\theta_i = \theta_1 + 2(i - 1)\alpha$ với mọi $i$. Các đường tròn đôi một khác nhau khi và chỉ khi $2j\alpha$ không phải là bội của $360^\circ$ với mọi $j$ thỏa mãn $0 < j < n$. Chuỗi khép kín khi $\theta_1 = \theta_n \pm 2\alpha$. Nếu là dấu trừ thì $\gamma_{n-1} = \gamma_1$, điều này sai, nên chuỗi khép kín khi và chỉ khi $2n\alpha$ là một bội của $360^\circ$.

Cả hai điều kiện chỉ phụ thuộc vào $\alpha$ và $n$, không phụ thuộc vào $\theta_1$. Vậy nếu một chuỗi gồm $n$ đường tròn khép kín thì với mỗi $\theta_1$, dãy có $\theta_i = \theta_1 + 2(i - 1)\alpha$ là một chuỗi khép kín. Như vậy định lý được chứng minh trong trường hợp này.

*Trường hợp tổng quát.* Cho $O_1 \ne O_2$. Hai đường tròn không có điểm chung, theo nhận xét trước định nghĩa, nên ta áp dụng được @thm:ivc-concentric. Theo @prop:rax-limit-points (d), có một điểm giới hạn nằm bên trong $\omega_2$. Điểm này cũng nằm bên trong $\omega_1$, nên điểm giới hạn còn lại $L$ không nằm bên trong $\omega_1$. Theo @thm:ivc-concentric, $L$ không nằm trên $\omega_1$, nên $\lvert O_1 L \rvert > r_1$. Xét phép nghịch đảo có tâm $L$ và bán kính tùy ý. Khi đó $\omega_1'$ và $\omega_2'$ là hai đường tròn đồng tâm.

Cho $\gamma$, có tâm $P$ và bán kính $\rho$, tiếp xúc trong với $\omega_1$. Khi đó $\lvert PL \rvert \ge \lvert O_1 L \rvert - \lvert O_1 P \rvert > r_1 - (r_1 - \rho) = \rho$, nên $L$ nằm bên ngoài $\gamma$. Tương tự, $L$ nằm bên ngoài $\omega_2$. Với một đường tròn $\kappa$ sao cho $L$ nằm bên ngoài $\kappa$, theo @thm:ivc-line-circle (d), ta có $\kappa' = h(\kappa)$, trong đó $h$ có tâm $L$ và một tỉ số $\lambda$. Vậy $\operatorname{pow}(L, \kappa') = \lambda^2 \operatorname{pow}(L, \kappa) > 0$. Kết hợp với @eq:ivc-power, ta thấy phép nghịch đảo biến tập hợp các điểm nằm bên trong $\kappa$ thành tập hợp các điểm nằm bên trong $\kappa'$.

Vậy phép nghịch đảo bảo toàn hai quan hệ ở trên giữa các tập hợp điểm nằm bên trong. Nó bảo toàn sự tiếp xúc tại các điểm khác $L$, theo @prop:ivc-tangent (a), nên nó bảo toàn từng kiểu tiếp xúc. Mỗi điểm của $\omega_2'$ nằm bên trong $\omega_1'$, nên $\omega_2'$ nằm bên trong $\omega_1'$. Ngoài ra $L$ nằm bên ngoài $\omega_1'$, nên mọi điều trên cũng đúng theo chiều ngược lại. Vậy $\gamma_1, \dots, \gamma_n$ là một chuỗi đối với $\omega_1$ và $\omega_2$ khi và chỉ khi $\gamma_1', \dots, \gamma_n'$ là một chuỗi đối với $\omega_1'$ và $\omega_2'$, và một chuỗi khép kín khi và chỉ khi chuỗi kia khép kín. Áp dụng trường hợp thứ nhất cho $\omega_1'$ và $\omega_2'$, ta được định lý.
:::

::: figure fig:ivc-steiner {fig=g24-ivc-steiner width=0.45}
Chuỗi trong @fig:ivc-opening sau phép nghịch đảo, với $R = 3$ và $r = 1$. Các tâm $P_1$ và $P_2$ của hai đường tròn cạnh nhau tạo thành góc $2\alpha$ tại $O$, và từ tam giác vuông $OTP_1$, ta có $\sin\alpha = \rho/d = 1/2$.
:::

Viết $2n\alpha = 360^\circ \cdot m$. Khi đó chuỗi đi $m$ vòng quanh $O$, và từ $\alpha < 90^\circ$ suy ra $n \ge 2m + 1$. Một chuỗi khép kín sau đúng một vòng khi và chỉ khi $\sin(180^\circ/n) = (R - r)/(R + r)$. Trong @fig:ivc-steiner, $\alpha = 30^\circ$ và $n = 6$. Điều này trả lời câu hỏi mở đầu: với mọi cách chọn đường tròn thứ nhất, chuỗi trong @fig:ivc-opening đều khép kín sau sáu đường tròn.

::: check chk:ivc-uses
1. Cho $D = (0, 0)$, $A = (1, 0)$, $B = (1, 1)$ và $C = (0, 1)$. Tính hai vế của bất đẳng thức Ptolemy, và tìm $A'$, $B'$, $C'$ qua phép nghịch đảo có tâm $D$ và $k = 1$.
2. Chứng minh của @prop:ivc-ptolemy dùng điều kiện $D$ khác $A$, $B$ và $C$ ở chỗ nào?
3. Hai đường tròn đồng tâm có bán kính $R = 3$ và $r = 1$. Tìm $\rho$, $d$ và $\alpha$ trong chứng minh của @thm:ivc-steiner.
4. Giả sử $\alpha = 72^\circ$. Một chuỗi khép kín có bao nhiêu đường tròn, và nó đi mấy vòng quanh $O$?
:::
