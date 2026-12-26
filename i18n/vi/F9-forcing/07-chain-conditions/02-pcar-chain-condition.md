---
title: "Điều kiện θ-xích"
source: content/F9-forcing/07-chain-conditions/02-pcar-chain-condition.md
source_hash: "b1fc2e7c"
translator: agent
reviewed_by: ""
---

Chương 6 dùng các poset có mọi phản xích đếm được. Bây giờ ta thay “đếm được” bằng “có lực lượng nhỏ hơn $\theta$”.

::: definition def:pcar-cc (Điều kiện θ-xích)
Cho $\theta$ là một bản số vô hạn. Một poset forcing $\mathbb{P}$ thỏa mãn **điều kiện θ-xích**, hay *có $\theta$-cc*, nếu mỗi phản xích trong $\mathbb{P}$ có lực lượng nhỏ hơn $\theta$.
:::

Tính chất ccc của @def:cnch-ccc chính là $\omega_1$-cc. Nếu $\theta \le \theta'$, thì từ $\theta$-cc suy ra $\theta'$-cc. Một poset $\mathbb{P} \in M$ có $\theta$-cc *trong $M$* nếu $\theta$ là một bản số vô hạn của $M$ và định nghĩa trên đúng trong $M$: mỗi phản xích $A \in M$ của $\mathbb{P}$ thỏa mãn $|A| < \theta$ trong $M$. Tên gọi này đến từ các đại số Boole, trong đó ta có thể biến một phản xích thành một xích được sắp thứ tự tốt.

Trường hợp $\theta = \omega$ được cho phép. Trường hợp này nói rằng mọi phản xích đều hữu hạn. @exr:pcar-finite chỉ ra rằng một poset như vậy không có ích gì cho forcing.

::: proposition prop:pcar-small (Các poset nhỏ)
Nếu $|\mathbb{P}| < \theta$, thì $\mathbb{P}$ có $\theta$-cc. Vậy một poset vô hạn $\mathbb{P}$ có $|\mathbb{P}|^+$-cc.
:::

::: proof
Một phản xích là một tập con của $\mathbb{P}$.
:::

## Các xấp xỉ

Bổ đề tiếp theo bao hàm @lem:cnch-approximation, là trường hợp $\theta = \omega_1$.

::: lemma lem:pcar-approximation (Xấp xỉ bằng các tập nhỏ)
Cho $\theta$ là một bản số vô hạn của $M$, cho $\mathbb{P} \in M$ có $\theta$-cc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Cho $A, B \in M$, và cho $f \in M[G]$ là một hàm từ $A$ vào $B$. Khi đó có một hàm $F \in M$ với miền xác định $A$ sao cho với mỗi $a \in A$, ta có $f(a) \in F(a) \subseteq B$, và $|F(a)| < \theta$ trong $M$.
:::

::: proof
Cho $\dot{f}$ là một tên của $f$. Theo @thm:fnam-truth, có một $p \in G$ cưỡng bức rằng $\dot{f}$ là một hàm từ $\check{A}$ vào $\check{B}$. Với $a \in A$, đặt
$$ F(a) = \{b \in B : \text{có một } q \le p \text{ với } q \Vdash \dot{f}(\check{a}) = \check{b}\} . $$
Theo @thm:fnam-definability, hàm $F$ thuộc $M$. Đặt $b = f(a)$. Có một $r \in G$ cưỡng bức $\dot{f}(\check{a}) = \check{b}$, và hai điều kiện $p$ và $r$ có một mở rộng chung $q \in G$. Vậy $b \in F(a)$.

Ta đếm $F(a)$ trong $M$. Với mỗi $b \in F(a)$, chọn một điều kiện $q_b \le p$ với $q_b \Vdash \dot{f}(\check{a}) = \check{b}$. Nếu $b \ne b'$, thì $q_b \perp q_{b'}$ theo @lem:fnam-decide. Vậy $\{q_b : b \in F(a)\}$ là một phản xích, và $b \mapsto q_b$ là đơn ánh. Do đó $|F(a)| < \theta$ trong $M$.
:::

## Các độ đồng cuối và các bản số

Một bản số chính quy $\mu$ của $M$ vẫn chính quy nếu trong $M[G]$ không có hàm đồng cuối nào từ một số thứ tự nhỏ hơn vào $\mu$. Ta chứng minh khẳng định này cho mọi $\mu \ge \theta$. Phần còn lại suy ra từ đó.

::: theorem thm:pcar-cc (Điều kiện θ-xích bảo toàn các bản số từ θ trở lên)
Cho $\theta$ là một bản số chính quy vô hạn của $M$, cho $\mathbb{P} \in M$ có $\theta$-cc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Nếu $\lambda \in M$ là một số thứ tự giới hạn với $\operatorname{cf}^M(\lambda) \ge \theta$, thì $\operatorname{cf}^{M[G]}(\lambda) = \operatorname{cf}^M(\lambda)$.
2. Mỗi bản số chính quy $\kappa \ge \theta$ của $M$ là một bản số chính quy của $M[G]$.
3. Một số thứ tự $\kappa \ge \theta$ là một bản số của $M[G]$ khi và chỉ khi nó là một bản số của $M$.
:::

::: proof
*Các bản số chính quy.* Cho $\mu \ge \theta$ là một bản số chính quy của $M$, cho $\alpha < \mu$, và cho $f \in M[G]$ là một hàm từ $\alpha$ vào $\mu$. Ta khẳng định rằng $f$ bị chặn trong $\mu$. Lấy $F$ từ @lem:pcar-approximation, và đặt
$$ U = \bigcup_{\xi < \alpha} F(\xi) \in M . $$
Trong $M$, mỗi tập $F(\xi)$ có lực lượng nhỏ hơn $\theta \le \mu$, nên $\sup F(\xi) < \mu$ vì $\mu$ chính quy (@lem:cof-bounded). Ánh xạ $\xi \mapsto \sup F(\xi)$ thuộc $M$, và nó đi từ $\alpha$ vào $\mu$. Theo tính chính quy của $\mu$, ánh xạ này cũng bị chặn. Vậy $U$ bị chặn trong $\mu$. Mọi giá trị của $f$ đều thuộc $U$.

*Phần 1.* Đặt $\mu = \operatorname{cf}^M(\lambda)$. Đây là một bản số chính quy của $M$ với $\mu \ge \theta$. Cho $c: \mu \to \lambda$ thuộc $M$ là một hàm tăng và đồng cuối. Khi đó $\operatorname{cf}^{M[G]}(\lambda) \le \mu$. Giả sử có một $h \in M[G]$ là hàm đồng cuối từ một số thứ tự $\beta < \mu$ vào $\lambda$. Với $\xi < \beta$, cho $f(\xi)$ là $\zeta < \mu$ nhỏ nhất với $c(\zeta) \ge h(\xi)$. Khi đó $f: \beta \to \mu$ thuộc $M[G]$, và theo khẳng định trên, nó có một chặn $\zeta^* < \mu$. Vậy $h(\xi) \le c(\zeta^*) < \lambda$ với mọi $\xi$. Kết quả này mâu thuẫn với cách chọn $h$.

*Phần 2.* Cho $\kappa \ge \theta$ chính quy trong $M$. Theo phần 1, $\operatorname{cf}^{M[G]}(\kappa) = \kappa$. Một số thứ tự vô hạn bằng độ đồng cuối của nó là một bản số chính quy.

*Phần 3.* Một bản số của $M[G]$ là một bản số của $M$, như Mục 7.1 đã nói. Cho $\kappa \ge \theta$ là một bản số của $M$. Nếu $\kappa$ chính quy trong $M$, ta dùng phần 2. Nếu $\kappa$ kỳ dị trong $M$, thì nó là một bản số giới hạn, và $\kappa > \theta$. Vậy $\kappa$ là cận trên nhỏ nhất của các bản số $\nu^+$ của $M$ với $\theta \le \nu < \kappa$. Các bản số này chính quy trong $M$ (@thm:cof-successor-regular), nên chúng là các bản số của $M[G]$. Cận trên nhỏ nhất của một tập các bản số là một bản số.
:::

Với $\theta = \omega_1$, đây là @thm:cnch-ccc-cardinals. Ở định lý đó, $\operatorname{cf}^M(\lambda) = \omega$ là trường hợp còn lại duy nhất, và trường hợp này không gây khó khăn gì. Nói chung, định lý vừa chứng minh không nói gì về các độ đồng cuối nhỏ hơn $\theta$.

::: pitfall
Tính chất $\theta$-cc không bảo vệ các bản số nhỏ hơn $\theta$. Poset $\operatorname{Fn}(\omega, \omega_1)$ có lực lượng $\aleph_1$, nên nó có $\omega_2$-cc, và nó làm cho $\omega_1$ trở thành đếm được. Định lý cũng không nói rằng có gì đó *xảy ra* dưới $\theta$: mỗi poset có ccc cũng có $\omega_2$-cc.
:::

::: example ex:pcar-collapse-omega-one (Phép sụp ω₁)
Đặt $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)^M$. Trong $M$, một điều kiện là một tập con hữu hạn của $\omega \times \omega_1$, nên $|\mathbb{P}| = \aleph_1$ và $\mathbb{P}$ có $\omega_2$-cc. Theo @thm:pcar-cc, mọi bản số của $M$ từ $\omega_2^M$ trở lên là các bản số của $M[G]$. Theo Mục 7.1, số thứ tự $\omega_1^M$ đếm được trong $M[G]$. Không có số thứ tự nào nằm hẳn giữa $\omega_1^M$ và $\omega_2^M$ là một bản số của $M$. Vậy $\omega_2^M$ là bản số không đếm được đầu tiên của $M[G]$, và mọi thứ dịch đi một bước:

| bản số của $M[G]$ | $\omega$ | $\omega_1$ | $\omega_2$ | $\omega_3$ | $\omega_\omega$ | $\omega_{\omega + 1}$ |
| --- | --- | --- | --- | --- | --- | --- |
| cùng số thứ tự đó trong $M$ | $\omega$ | $\omega_2^M$ | $\omega_3^M$ | $\omega_4^M$ | $\omega_\omega^M$ | $\omega_{\omega + 1}^M$ |

Bốn bản số vô hạn đầu tiên của $M[G]$ là $\omega$, $\omega_2^M$, $\omega_3^M$ và $\omega_4^M$. Tại $\omega_\omega$, ta không còn thấy phép dịch này nữa, vì $1 + \omega = \omega$.
:::

## Đếm các tập con

Trong Chương 6, ta đếm các tên đẹp (@def:fnam-nice-name) để tìm giá trị của $2^{\aleph_0}$. Cách đếm này dùng được cho mỗi bản số vô hạn.

::: proposition prop:pcar-power-bound (Một chặn trên cho các lũy thừa)
Cho $\kappa$ là một bản số vô hạn của $M$, cho $\mathbb{P} \in M$ là vô hạn, và cho $\mathbb{P}$ có $\kappa^+$-cc trong $M$. Đặt $\nu = |\mathbb{P}|^\kappa$, tính trong $M$. Khi đó $2^\kappa \le |\nu|$ đúng trong $M[G]$.
:::

::: proof
Ta làm việc trong $M$. Một phản xích có không quá $\kappa$ phần tử. Vậy mỗi phản xích không rỗng là tập giá trị của một hàm từ $\kappa$ vào $\mathbb{P}$, và có không quá $\nu$ phản xích. Theo @eq:fnam-nice-name, một tên đẹp của một tập con của $\kappa$ được cho bởi một hàm từ $\kappa$ vào tập các phản xích. Có không quá $\nu^\kappa = |\mathbb{P}|^{\kappa \cdot \kappa} = \nu$ hàm như vậy. Cho $(\sigma_\xi)_{\xi < \nu}$ là một danh sách mọi tên này trong $M$.

Trong $M[G]$, ánh xạ $\xi \mapsto (\sigma_\xi)_G$ xác định trên $\nu$. Theo @prop:fnam-nice-names, mỗi tập con của $\kappa$ trong $M[G]$ là một trong các giá trị của ánh xạ này. Vậy $|\mathcal{P}(\kappa)| \le |\nu|$ trong $M[G]$.
:::

Thật ra, $\nu$ vẫn là một bản số của $M[G]$. Ta có $\nu \ge 2^\kappa > \kappa$, và @thm:pcar-cc bảo vệ các bản số từ $\kappa^+$ trở lên. Nhưng bản thân $\kappa$ thì không được bảo vệ. Nếu $\kappa$ không còn là một bản số trong $M[G]$, thì $2^\kappa$ ký hiệu lực lượng của $\mathcal{P}(\kappa)$.

::: check chk:pcar-chain-condition
1. Cho $|\mathbb{P}| = \aleph_5$ trong $M$. Những bản số nào của $M$ chắc chắn là các bản số của $M[G]$?
2. Chứng minh của @thm:pcar-cc dùng việc $\theta$ chính quy trong $M$ ở đâu?
3. Ba bản số vô hạn đầu tiên của $M[G]$ là gì nếu $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, \omega_2)^M$?
4. Cho $\mathbb{P} \in M$ là vô hạn và đếm được trong $M$, và cho $M$ thỏa mãn GCH. Tìm $2^{\aleph_3}$ trong $M[G]$.
:::
