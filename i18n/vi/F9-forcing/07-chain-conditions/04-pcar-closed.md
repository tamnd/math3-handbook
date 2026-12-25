---
title: "Các poset đóng và các poset phân phối"
source: content/F9-forcing/07-chain-conditions/04-pcar-closed.md
source_hash: "5e2a6e79"
translator: agent
reviewed_by: ""
---

Các điều kiện xích bảo vệ các bản số từ một điểm nào đó trở lên. Bây giờ ta bảo vệ các bản số cho đến một điểm nào đó.

::: definition def:pcar-closed (Poset đóng)
Cho $\kappa$ là một bản số vô hạn. Một poset forcing $\mathbb{P}$ là **κ-đóng** nếu với mỗi số thứ tự $\beta < \kappa$ và mỗi dãy giảm $(p_\xi)_{\xi < \beta}$ trong $\mathbb{P}$, có một $q \in \mathbb{P}$ sao cho $q \le p_\xi$ với mọi $\xi < \beta$. (Dãy giảm nghĩa là $p_\eta \le p_\xi$ với $\xi < \eta$.) Một poset $\omega_1$-đóng còn được gọi là *$\sigma$-đóng*.
:::

Mỗi poset đều là $\omega$-đóng. Trong một poset $\sigma$-đóng, mỗi dãy giảm $p_0 \ge p_1 \ge \dots$ có một cận dưới. @fig:pcar-closed cho thấy cách xây dựng một dãy dài hơn: ở mỗi bước giới hạn, ta lấy một cận dưới.

::: lemma lem:pcar-fn-closed (Các hàm bộ phận)
Nếu $\kappa$ là một bản số chính quy vô hạn, thì $\operatorname{Fn}(I, J, \kappa)$ là $\kappa$-đóng.
:::

::: proof
Cho $(p_\xi)_{\xi < \beta}$ là một dãy giảm với $\beta < \kappa$, và đặt $q = \bigcup_{\xi < \beta} p_\xi$. Hai $p_\xi$ bất kỳ là các phần của cùng một hàm, nên $q$ là một hàm. Hàm này là hợp của ít hơn $\kappa$ tập có lực lượng nhỏ hơn $\kappa$. Vì $\kappa$ chính quy, ta có $|q| < \kappa$.
:::

::: figure fig:pcar-closed {fig=f9-pcar-closed width=0.92}
Một dãy giảm trong một poset $\sigma$-đóng, vẽ từ trái sang phải. Điều kiện $p_{n + 1}$ quyết định thêm một giá trị của hàm $\dot{f}$. Cận dưới $p_\omega$ quyết định mọi giá trị $\dot{f}(0), \dot{f}(1), \dots$ cùng một lúc, và dãy tiếp tục ở dưới cận dưới này.
:::

## Các hàm mới

Một poset phải thỏa mãn điều gì để không có hàm mới nào xuất hiện trên một số thứ tự nhỏ? Với một tên $\dot{f}$, các điều kiện quyết định $\dot{f}(\xi)$ tạo thành một tập mở trù mật $D_\xi$. Một điều kiện quyết định mọi giá trị là một phần tử của mỗi $D_\xi$. Vậy ta cần các phần tử chung của nhiều tập mở trù mật.

::: definition def:pcar-distributive (Poset phân phối)
Cho $\kappa$ là một bản số vô hạn. Một poset forcing $\mathbb{P}$ là **κ-phân phối** nếu với mỗi họ $(D_\xi)_{\xi < \beta}$ các tập mở trù mật với $\beta < \kappa$, giao $\bigcap_{\xi < \beta} D_\xi$ là trù mật.
:::

Giao này cũng là một tập mở. Không phải mọi cuốn sách đều đếm theo cùng một cách: một số cuốn dùng tên gọi này cho $\kappa$ tập, còn ta dùng nó cho ít hơn $\kappa$ tập.

::: proposition prop:pcar-distributive (Đóng, phân phối, không có hàm mới)
Cho $\kappa$ là một bản số vô hạn của $M$, và cho $\mathbb{P} \in M$ là một poset forcing.

1. Nếu $\mathbb{P}$ là $\kappa$-đóng trong $M$, thì nó là $\kappa$-phân phối trong $M$.
2. Cho $\mathbb{P}$ là $\kappa$-phân phối trong $M$, cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, cho $\beta < \kappa$ và $B \in M$. Khi đó mỗi hàm $f: \beta \to B$ thuộc $M[G]$ đều thuộc $M$.
3. Nếu $\mathbb{P}$ phân tách và kết luận của phần 2 đúng với mọi $G$, $\beta < \kappa$ và $B$, thì $\mathbb{P}$ là $\kappa$-phân phối trong $M$.
:::

::: proof
*Phần 1.* Ta làm việc trong $M$. Cho $(D_\xi)_{\xi < \beta}$ là các tập mở trù mật với $\beta < \kappa$, và cho $p \in \mathbb{P}$. Bằng đệ quy, dùng một hàm chọn, ta xây dựng một dãy giảm $(p_\xi)_{\xi \le \beta}$. Đặt $p_0 = p$, và cho $p_{\xi + 1} \le p_\xi$ là một phần tử của $D_\xi$. Nếu $\xi \le \beta$ là một số thứ tự giới hạn, thì dãy $(p_\eta)_{\eta < \xi}$ có độ dài $\xi < \kappa$, và ta cho $p_\xi$ là một cận dưới của dãy đó. Khi đó $p_\beta \le p_{\xi + 1} \in D_\xi$ với mỗi $\xi < \beta$. Vì $D_\xi$ mở, ta có $p_\beta \in D_\xi$. Vậy $p_\beta \le p$ thuộc giao.

*Phần 2.* Cho $\dot{f}$ là một tên của $f$, và cho $p \in G$ cưỡng bức rằng $\dot{f}$ là một hàm từ $\check{\beta}$ vào $\check{B}$. Với $\xi < \beta$, cho $D_\xi$ là tập các $q \in \mathbb{P}$ sao cho $q \perp p$, hoặc $q \le p$ và $q \Vdash \dot{f}(\check{\xi}) = \check{b}$ với một $b \in B$ nào đó. Theo @thm:fnam-definability, dãy $(D_\xi)_{\xi < \beta}$ thuộc $M$. Mỗi $D_\xi$ là mở. Tập này trù mật: cho $r \in \mathbb{P}$. Nếu $r \perp p$, thì $r \in D_\xi$. Nếu không, ta lấy một mở rộng chung của $r$ và $p$, và dùng @lem:fnam-decide để mở rộng nó thành một điều kiện quyết định giá trị.

Vậy $D = \bigcap_{\xi < \beta} D_\xi$ trù mật, và có một $q \in G \cap D$. Vì $q$ và $p$ đều thuộc $G$, chúng tương thích. Vậy $q$ quyết định mọi giá trị của $\dot{f}$. Với mỗi $\xi < \beta$, giá trị $f(\xi)$ là $b \in B$ duy nhất với $q \Vdash \dot{f}(\check{\xi}) = \check{b}$. Đây là một định nghĩa của $f$ trong $M$.

*Phần 3.* Cho $(D_\xi)_{\xi < \beta} \in M$ là các tập mở trù mật với $\beta < \kappa$, và cho $p \in \mathbb{P}$. Theo @lem:fpos-maximal-antichain, trong $M$ ta chọn một phản xích tối đại $A_\xi \subseteq D_\xi$ với mỗi $\xi$. Cho $G$ là một bộ lọc generic với $p \in G$. Với mỗi $\xi$, tập $G \cap A_\xi$ có đúng một phần tử $f(\xi)$. Hàm $f: \beta \to \mathbb{P}$ thuộc $M[G]$, nên nó thuộc $M$. Có một $r \in G$ với $r \le p$ cưỡng bức $\check{f}(\check{\xi}) \in \dot{G}$ với mọi $\xi < \beta$. Vậy mỗi mở rộng của $r$ tương thích với $f(\xi)$. Vì $\mathbb{P}$ phân tách, ta có $r \le f(\xi) \in D_\xi$. Do đó $r \in D_\xi$ với mỗi $\xi < \beta$, và $r \le p$.
:::

Vậy với các poset phân tách, “$\kappa$-phân phối” và “không có hàm mới trên các số thứ tự nhỏ hơn $\kappa$” là như nhau. Nếu bỏ từ “phân tách”, khẳng định này có thể sai. Đặt $\mathbb{P} = \{q_0, q_1, q_2, \dots\}$ với $q_0 > q_1 > q_2 > \dots$. Poset này không thêm gì cả, nhưng các tập mở trù mật $D_n = \{q_m : m \ge n\}$ có giao rỗng.

::: theorem thm:pcar-closed (Các poset đóng bảo toàn các bản số không vượt quá κ)
Cho $\kappa$ là một bản số vô hạn của $M$, cho $\mathbb{P} \in M$ là $\kappa$-đóng trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Nếu $\beta < \kappa$ là một số thứ tự, $B \in M$, và $f \in M[G]$ là một hàm từ $\beta$ vào $B$, thì $f \in M$.
2. Với mỗi bản số $\mu < \kappa$ của $M$, hai mô hình $M$ và $M[G]$ có cùng các tập con của $\mu$.
3. Một số thứ tự $\mu \le \kappa$ là một bản số của $M[G]$ khi và chỉ khi nó là một bản số của $M$.
4. Nếu $\lambda \in M$ là một số thứ tự giới hạn với $\operatorname{cf}^M(\lambda) \le \kappa$, thì $\operatorname{cf}^{M[G]}(\lambda) = \operatorname{cf}^M(\lambda)$.

Tất cả các phần này đều đúng với mỗi poset là $\kappa$-phân phối trong $M$.
:::

::: proof
*Phần 1* là @prop:pcar-distributive. *Phần 2* suy ra từ phần 1, vì một tập con của $\mu$ được cho bởi một hàm từ $\mu$ đến $2$.

*Phần 3.* Cho $\mu \le \kappa$ là một bản số của $M$, và giả sử trong $M[G]$ có một hàm $f$ từ một $\beta < \mu$ nào đó lên $\mu$. Khi đó $f \in M$ theo phần 1, và $\mu$ không là một bản số của $M$. Đây là một mâu thuẫn. Chiều ngược lại là rõ ràng theo Mục 7.1.

*Phần 4.* Đặt $\beta = \operatorname{cf}^{M[G]}(\lambda)$. Khi đó $\beta \le \operatorname{cf}^M(\lambda) \le \kappa$. Nếu $\beta = \kappa$, thì cả hai độ đồng cuối đều là $\kappa$. Nếu $\beta < \kappa$, thì một hàm đồng cuối từ $\beta$ vào $\lambda$ thuộc $M[G]$ cũng thuộc $M$ theo phần 1. Vậy $\operatorname{cf}^M(\lambda) \le \beta$.
:::

Trường hợp $\kappa = \omega_1$ bao hàm phần 1 của @thm:cnch-force-ch.

## Các tập con mới của κ

Bây giờ ta kết hợp hai phương pháp. Cố định một bản số chính quy $\kappa$. Poset $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ thêm $\lambda$ tập con mới của $\kappa$. Poset này là $\kappa$-đóng, nên các bản số không vượt quá $\kappa$ được an toàn. Nó có $(2^{<\kappa})^+$-cc. Nếu $2^{<\kappa} = \kappa$, thì đây là $\kappa^+$-cc, và mọi bản số từ $\kappa^+$ trở lên cũng được an toàn. Hai phần gặp nhau, như ở hàng thứ nhất của @fig:pcar-spectrum.

::: figure fig:pcar-spectrum {fig=f9-pcar-spectrum width=0.95}
Các bản số vô hạn của $M$ trên một hàng. Tính đóng bảo vệ các bản số không vượt quá $\kappa$, và một điều kiện xích bảo vệ các bản số từ $\theta$ trở lên. Hàng trên: $\theta = \kappa^+$, và mọi bản số vẫn là bản số. Hàng dưới: $\theta = \kappa^{+3}$. Hai bản số nằm trong khoảng trống không được bảo vệ, và có những poset loại bỏ chúng.
:::

::: theorem thm:pcar-add-subsets (Thêm λ tập con của κ)
Cho $\kappa$ là một bản số chính quy vô hạn của $M$ với $2^{<\kappa} = \kappa$ trong $M$, và cho $\lambda \ge \kappa$ là một bản số của $M$. Đặt $\mathbb{P} = \operatorname{Fn}(\lambda \times \kappa, 2, \kappa)^M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Hai mô hình $M$ và $M[G]$ có cùng các bản số, và mỗi số thứ tự giới hạn của $M$ có cùng độ đồng cuối trong cả hai mô hình.
2. Nếu $\mu < \kappa$ là một bản số của $M$, thì $\mu$ có cùng các tập con trong $M$ và trong $M[G]$.
3. Bất đẳng thức $2^\kappa \ge \lambda$ đúng trong $M[G]$.
4. Nếu $\lambda^\kappa = \lambda$ trong $M$, thì $2^\kappa = \lambda$ đúng trong $M[G]$.
:::

::: proof
*Phần 1 và phần 2.* Ta dùng @lem:pcar-fn-closed và @cor:pcar-fn trong $M$. Poset này là $\kappa$-đóng, và nó có $\kappa^+$-cc, vì $(2^{<\kappa})^+ = \kappa^+$. Theo @thm:pcar-closed, các bản số không vượt quá $\kappa$ vẫn là các bản số, và các độ đồng cuối không vượt quá $\kappa$ cũng được giữ nguyên. Theo @thm:pcar-cc với $\theta = \kappa^+$, khẳng định tương tự đúng từ $\kappa^+$ trở lên. Trong $M$ không có bản số nào nằm giữa $\kappa$ và $\kappa^+$. Phần 2 là phần 2 của @thm:pcar-closed.

*Phần 3.* Hàm $g = \bigcup G$ đi từ $\lambda \times \kappa$ đến $2$. Với $\alpha < \lambda$, đặt $g_\alpha(\xi) = g(\alpha, \xi)$. Cho $\alpha \ne \beta$, và cho $D_{\alpha \beta}$ là tập các điều kiện $p$ có tính chất sau: có một $\xi < \kappa$ với $p(\alpha, \xi) \ne p(\beta, \xi)$, trong đó cả hai giá trị đều xác định. Tập này thuộc $M$. Tập này trù mật: ta có $|p| < \kappa$, nên có một $\xi < \kappa$ sao cho cả $(\alpha, \xi)$ lẫn $(\beta, \xi)$ đều không thuộc $\operatorname{dom}(p)$, và ta có thể thêm cả hai với các giá trị khác nhau. Vậy $g_\alpha \ne g_\beta$. Trong $M[G]$ có $\lambda$ hàm khác nhau từ $\kappa$ đến $2$.

*Phần 4.* Trong $M$, mỗi điều kiện là rỗng hoặc là tập giá trị của một hàm từ $\kappa$ vào $(\lambda \times \kappa) \times 2$. Vậy $|\mathbb{P}| \le \lambda^\kappa = \lambda$. Theo @prop:pcar-power-bound, ta có $2^\kappa \le |\lambda^\kappa| = \lambda$ trong $M[G]$, trong đó $\lambda^\kappa$ được tính trong $M$.
:::

Với $\kappa = \omega$, giả thiết $2^{<\omega} = \omega$ luôn đúng, và ta lại được @thm:cnch-not-ch và @thm:cnch-continuum.

::: example ex:pcar-aleph-three (Giá trị ℵ₃ cho lũy thừa của ℵ₁)
Giả sử GCH đúng trong $M$, và đặt $\mathbb{P} = \operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)^M$. Vậy $\kappa = \omega_1$ và $\lambda = \omega_3$. Ta kiểm tra các giả thiết trong $M$. Thứ nhất, $2^{<\omega_1} = 2^{\aleph_0} = \aleph_1$ theo CH. Thứ hai, $\aleph_3^{\aleph_1} = \aleph_3$ theo @prop:cof-gch-powers, vì $\aleph_1 < \operatorname{cf} \aleph_3$. Vậy:

- poset $\mathbb{P}$ đóng đối với các dãy đếm được, và nó có $\omega_2$-cc;
- hai mô hình $M$ và $M[G]$ có cùng các bản số và cùng các số thực, nên CH đúng trong $M[G]$;
- đẳng thức $2^{\aleph_1} = \aleph_3$ đúng trong $M[G]$.

Vậy $2^{\aleph_0} = \aleph_1$ không quyết định $2^{\aleph_1}$. Đây là trường hợp đầu tiên của định lý Easton trong Chương 8.
:::

::: example ex:pcar-lost (Cùng poset đó trên một mô hình khác)
Bây giờ cho $2^{\aleph_0} = \aleph_2$ trong $M$, và lấy cùng poset $\mathbb{P} = \operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)^M$. Poset này vẫn là $\sigma$-đóng. Vậy $\omega_1$ được bảo toàn, và không có số thực mới nào. Nhưng $2^{<\omega_1} = \aleph_2$, và ta chỉ có $\omega_3$-cc. Bản số $\aleph_2$ nằm trong khoảng trống.

Bản số này bị mất. Cho $x \in 2^\omega \cap M$. Một điều kiện $p$ là đếm được, nên có một số thứ tự giới hạn $\gamma < \omega_1$ sao cho $p$ không xác định tại bất kỳ $(0, \gamma + n)$ nào. Ta có thể mở rộng $p$ sao cho $p(0, \gamma + n) = x(n)$ với mọi $n$. Vậy trong $M[G]$, mỗi số thực $x$ như vậy xuất hiện trong hàng $g_0$ tại một số thứ tự giới hạn $\gamma$ nào đó, và $\gamma \mapsto (g_0(\gamma + n))_{n \in \omega}$ là một ánh xạ từ một tập con của $\omega_1$ lên $2^\omega \cap M$. Tập đích này có $\aleph_2$ phần tử trong $M$. Vậy $|\omega_2^M| = \aleph_1$ trong $M[G]$.

Theo $\omega_3$-cc, không có gì khác bị mất. Các bản số đầu tiên của $M[G]$ là $\omega$, $\omega_1^M$, $\omega_3^M$, $\omega_4^M$, và CH đúng trong $M[G]$. Vậy phần 1 của định lý không còn đúng. Chứng minh của phần 3 vẫn cho $\omega_3^M$ tập con khác nhau của $\omega_1$. Nhưng $\omega_3^M$ bây giờ chỉ là $\omega_2$, nên ta không biết gì hơn ngoài $2^{\aleph_1} \ge \aleph_2$. Nói chung, với $\kappa$ chính quy, poset $\operatorname{Fn}(\kappa, 2, \kappa)$ biến $2^{<\kappa}$ thành một số thứ tự có lực lượng $\kappa$.
:::

::: check chk:pcar-closed
1. Vì sao $\operatorname{Fn}(I, 2, \aleph_\omega)$ với $I$ vô hạn và $|I| \ge \aleph_\omega$ không là $\aleph_\omega$-đóng?
2. Một poset $\sigma$-đóng có ccc có đáng quan tâm không? Dùng @exr:pcar-closed-antichain.
3. Giả sử GCH đúng trong $M$. Trong số các bản số $\aleph_3$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega_1}$ và $\aleph_{\omega_3}$, những bản số $\lambda$ nào thỏa mãn giả thiết của phần 4 với $\kappa = \omega_2$?
4. Poset của @ex:pcar-aleph-three thêm những tập mới nào, nếu không có số thực mới?
:::
