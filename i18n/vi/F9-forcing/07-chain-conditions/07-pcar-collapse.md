---
title: "Làm sụp các bản số"
source: content/F9-forcing/07-chain-conditions/07-pcar-collapse.md
source_hash: "ed5c3bdd"
translator: agent
reviewed_by: ""
---

Cho đến nay, một bản số bị mất là một sự cố ngoài ý muốn. Bây giờ ta cố ý loại bỏ các bản số, và ta muốn biết chính xác đó là những bản số nào.

## Một bản số

::: definition def:pcar-collapse (Phép sụp λ xuống κ)
Cho $\kappa$ là một bản số chính quy vô hạn, và cho $\lambda > \kappa$ là một bản số. **Poset làm sụp bản số** ứng với $\lambda$ và $\kappa$ là $\operatorname{Fn}(\kappa, \lambda, \kappa)$: các điều kiện của nó là các hàm có ít hơn $\kappa$ phần tử từ một phần của $\kappa$ vào $\lambda$.
:::

::: proposition prop:pcar-collapse (Phép sụp loại bỏ những gì)
Cho $\kappa < \lambda$ là các bản số vô hạn của $M$, với $\kappa$ chính quy trong $M$. Cho $\rho$ là bản số $\lambda^{<\kappa}$, tính trong $M$. Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa, \lambda, \kappa)^M$ đối với $M$. Khi đó các bản số của $M[G]$ chính là các bản số $\mu$ của $M$ với $\mu \le \kappa$ hoặc $\mu > \rho$. Với mỗi bản số $\mu < \kappa$ của $M$, hai mô hình có cùng các tập con của $\mu$.
:::

::: proof
Poset này là $\kappa$-đóng theo @lem:pcar-fn-closed. Vậy @thm:pcar-closed cho ta câu cuối cùng, và cho thấy rằng các bản số không vượt quá $\kappa$ vẫn là bản số.

Ta đếm các điều kiện trong $M$. Vì $\kappa$ chính quy, miền xác định của một điều kiện là một tập con của một $\beta < \kappa$ nào đó. Vậy có không quá $\kappa \cdot (\lambda + 1)^{<\kappa} = \rho$ điều kiện. Theo @prop:pcar-small, poset có $\rho^+$-cc, và theo @thm:pcar-cc, mọi bản số lớn hơn $\rho$ vẫn là bản số.

Cho $\mu < \kappa$ là một bản số của $M$, và cho $s: \mu \to \lambda$ là một hàm thuộc $M$. Cho $p$ là một điều kiện. Miền xác định của $p$ bị chặn trong $\kappa$ bởi một $\gamma$ nào đó, nên $p \cup \{(\gamma + \xi, s(\xi)) : \xi < \mu\}$ là một điều kiện. Vậy theo tính generic, có một $\gamma < \kappa$ với $g(\gamma + \xi) = s(\xi)$ với mọi $\xi < \mu$, trong đó $g = \bigcup G$. Vậy trong $M[G]$, có thể ánh xạ số thứ tự $\kappa$ lên tập mọi hàm từ $\mu$ vào $\lambda$ thuộc $M$. Do đó số thứ tự $(\lambda^\mu)^M$ có lực lượng không vượt quá $\kappa$ trong $M[G]$. Số thứ tự $\rho$ là cận trên nhỏ nhất của các số thứ tự này với $\mu < \kappa$, nên lực lượng của nó không vượt quá $\kappa \cdot \kappa = \kappa$. Do đó không có số thứ tự $\alpha$ nào với $\kappa < \alpha \le \rho$ là một bản số của $M[G]$.
:::

Vậy phép sụp $\lambda$ loại bỏ $\lambda$, mọi bản số nằm giữa $\kappa$ và $\lambda$, và cả các bản số lớn hơn cho đến $\lambda^{<\kappa}$. Nếu GCH đúng trong $M$, thì @prop:cof-gch-powers cho
$$ \lambda^{<\kappa} = \begin{cases} \lambda & \text{nếu } \operatorname{cf} \lambda \ge \kappa , \\ \lambda^+ & \text{nếu } \operatorname{cf} \lambda < \kappa . \end{cases} $$ {#eq:pcar-gch-collapse}

::: example ex:pcar-collapse-table (Ba phép sụp khi có GCH)
Giả sử GCH đúng trong $M$.

- Poset $\operatorname{Fn}(\omega_1, \omega_3, \omega_1)$: ở đây $\operatorname{cf} \omega_3 = \omega_3$, nên $\rho = \omega_3$. Các bản số $\omega_2^M$ và $\omega_3^M$ không còn là bản số, và $\omega_4^M$ là $\omega_2$ mới.
- Poset $\operatorname{Fn}(\omega, \omega_\omega)$: ở đây $\kappa = \omega$ và $\rho = \omega_\omega$. Mọi $\omega_n^M$ với $n \ge 1$ và $\omega_\omega^M$ trở thành đếm được. Bản số $\omega_1$ mới là $\omega_{\omega + 1}^M$.
- Poset $\operatorname{Fn}(\omega_1, \omega_\omega, \omega_1)$: ở đây $\operatorname{cf} \omega_\omega = \omega < \omega_1$, nên $\rho = \omega_{\omega + 1}$. Phép sụp này loại bỏ cả bản số *kế tiếp* của $\omega_\omega$, và $\omega_2$ mới là $\omega_{\omega + 2}^M$. Lý do là mỗi dãy đếm được trong $\omega_\omega$ xuất hiện dưới dạng một đoạn của $g$, và có $\aleph_{\omega + 1}$ dãy như vậy.
:::

## Mọi bản số nhỏ hơn θ

Ta có thể làm sụp mọi bản số nằm giữa $\kappa$ và một bản số $\theta$, và giữ lại $\theta$ hay không? Khi đó $\theta$ trở thành $\kappa^+$. Với $\theta = \lambda^+$ và $\lambda^{<\kappa} = \lambda$, poset $\operatorname{Fn}(\kappa, \lambda, \kappa)$ làm được việc này. Nếu $\theta$ là một bản số giới hạn, thì không có bản số lớn nhất nhỏ hơn $\theta$, và ta làm sụp mọi bản số đó cùng một lúc.

::: definition def:pcar-levy-collapse (Phép sụp Lévy)
Cho $\kappa$ là một bản số chính quy vô hạn, và cho $\theta > \kappa$ là một số thứ tự. **Phép sụp Lévy** $\operatorname{Col}(\kappa, {<}\theta)$ là tập mọi hàm $p$ với
$$ \operatorname{dom}(p) \subseteq \theta \times \kappa , \qquad |p| < \kappa , \qquad p(\alpha, \xi) < \alpha \text{ với mọi } (\alpha, \xi) \in \operatorname{dom}(p) . $$
Thứ tự là $p \le q \iff p \supseteq q$.
:::

Một điều kiện mô tả một bảng có một hàng cho mỗi $\alpha < \theta$ và có $\kappa$ cột. Các mục trong hàng $\alpha$ là các số thứ tự nhỏ hơn $\alpha$. Vậy hàm generic ánh xạ các vị trí của hàng $\alpha$ lên $\alpha$.

::: theorem thm:pcar-levy-collapse (Lévy)
Cho $\kappa$ là một bản số chính quy vô hạn của $M$, và cho $\theta > \kappa$ là một bản số không đạt tới được trong $M$. Đặt $\mathbb{P} = \operatorname{Col}(\kappa, {<}\theta)^M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Trong $M$, poset $\mathbb{P}$ là $\kappa$-đóng và có $\theta$-cc.
2. Các bản số của $M[G]$ chính là các bản số $\mu$ của $M$ với $\mu \le \kappa$ hoặc $\mu \ge \theta$. Vậy $\theta = \kappa^+$ đúng trong $M[G]$.
:::

::: proof
*Phần 1.* Ta làm việc trong $M$. Poset này là $\kappa$-đóng theo chứng minh của @lem:pcar-fn-closed: hợp của ít hơn $\kappa$ điều kiện của một dãy giảm là một điều kiện.

Để chứng minh $\theta$-cc, cho $(p_i)_{i < \theta}$ là một họ các điều kiện. Bản số $\theta$ chính quy và lớn hơn $\kappa$. Cho $\alpha < \theta$, và cho $\nu < \theta$ là một bản số vô hạn với $|\alpha|, \kappa \le \nu$. Khi đó $|\alpha|^{<\kappa} \le \nu^\nu = 2^\nu < \theta$, vì $\theta$ là một giới hạn mạnh (@def:cum-inaccessible). Vậy @thm:pcar-delta-system cho một tập $K \subseteq \theta$ có lực lượng $\theta$ sao cho các miền xác định của các $p_i$ với $i \in K$ tạo thành một hệ Δ với một lõi $R$. Ở đây $|R| < \kappa < \theta$. Vậy có một số thứ tự $\beta < \theta$ sao cho $\alpha < \beta$ với mọi $(\alpha, \xi) \in R$. Với mỗi $i \in K$, hàm $p_i \restriction R$ có các giá trị nhỏ hơn $\beta$. Có không quá $|\beta|^{|R|} < \theta$ hàm như vậy. Vậy có $i \ne j$ trong $K$ với $p_i \restriction R = p_j \restriction R$. Khi đó $p_i \cup p_j$ là một điều kiện, và $p_i$ và $p_j$ tương thích.

*Phần 2.* Theo phần 1, @thm:pcar-closed và @thm:pcar-cc, các bản số của $M$ không vượt quá $\kappa$ và từ $\theta$ trở lên là các bản số của $M[G]$. Cho $\kappa < \alpha < \theta$, và đặt $g = \bigcup G$. Với $\eta < \alpha$, cho $D_\eta$ là tập các điều kiện $p$ với $p(\alpha, \xi) = \eta$ tại một $\xi < \kappa$ nào đó. Tập này thuộc $M$, và nó trù mật, vì mỗi điều kiện có ít hơn $\kappa$ mục trong hàng $\alpha$. Vậy $\xi \mapsto g(\alpha, \xi)$ nhận mỗi giá trị $\eta < \alpha$. Do đó $|\alpha| \le \kappa$ trong $M[G]$, và $\alpha$ không là một bản số trong mô hình đó.
:::

@fig:pcar-levy-collapse cho thấy điều gì xảy ra với các bản số.

::: figure fig:pcar-levy-collapse {fig=f9-pcar-levy-collapse width=0.92}
Phép sụp Lévy với $\kappa = \omega_1$. Đường trên biểu diễn các bản số của $M$, đường dưới biểu diễn các bản số của $M[G]$. Mọi bản số nằm hẳn giữa $\omega_1$ và bản số không đạt tới được $\theta$ rơi xuống $\omega_1$: chúng trở thành các số thứ tự có lực lượng $\aleph_1$. Bản số $\theta$ là $\omega_2$ mới.
:::

Chứng minh dùng hai tính chất của $\theta$: bản số này chính quy, và $|\alpha|^{<\kappa} < \theta$ với mỗi $\alpha < \theta$. Ta không thể bỏ tính chất thứ hai. Nếu $\lambda < \theta \le \lambda^{<\kappa}$, thì các hàng của bảng làm sụp $\theta$, như trong @prop:pcar-collapse. Nếu ZFC phi mâu thuẫn, thì giả thiết rằng có một bản số không đạt tới được không thể chứng minh được trong ZFC (@prop:gchl-inaccessible-strength).

Một tập con mới của $\kappa$ đã xuất hiện ngay sau một phần nhỏ của phép sụp. Với $\kappa < \alpha < \theta$, đặt $G_\alpha = G \cap \operatorname{Col}(\kappa, {<}\alpha)$.

::: lemma lem:pcar-levy-parts (Các tập con của κ xuất hiện sớm)
Cho $\kappa$, $\theta$ và $G$ như trong @thm:pcar-levy-collapse, và cho $A \in M[G]$ là một tập con của $\kappa$. Khi đó có một $\alpha$ với $\kappa < \alpha < \theta$ và $A \in M[G_\alpha]$. Mô hình $M[G]$ là một mở rộng generic của $M[G_\alpha]$ bởi phần của poset gồm các hàng từ $\alpha$ trở lên.
:::

::: proof
Cho $\sigma = \bigcup_{\xi < \kappa} \{\check{\xi}\} \times C_\xi$ là một tên đẹp của $A$. Trong $M$, mỗi phản xích $C_\xi$ có lực lượng nhỏ hơn $\theta$, và $\theta$ chính quy. Vậy hợp của mọi $C_\xi$ có lực lượng nhỏ hơn $\theta$, và tập mọi hàng xuất hiện trong các điều kiện này cũng vậy. Tập các hàng này bị chặn bởi một $\alpha$ nào đó với $\kappa < \alpha < \theta$. Khi đó mọi $C_\xi$ là tập con của $\operatorname{Col}(\kappa, {<}\alpha)^M$, và $A = \{\xi : C_\xi \cap G_\alpha \ne \emptyset\} \in M[G_\alpha]$. Như trong @eq:pcar-split, poset là tích của phần gồm các hàng trước $\alpha$ và phần gồm các hàng từ $\alpha$ trở lên. Câu thứ hai là @thm:pcar-product.
:::

Phần trước $\alpha$ có lực lượng nhỏ hơn $\theta$ trong $M$. Vậy $\theta$ vẫn không đạt tới được trong $M[G_\alpha]$ (@prop:pcar-power-bound), và $2^\kappa < \theta$ trong mô hình đó. Do đó trong $M[G]$, tập $\mathcal{P}(\kappa)$ là hợp của $\theta = \kappa^+$ tập có lực lượng không vượt quá $\kappa$, và $2^\kappa = \kappa^+$. Mục 11.8 dùng bổ đề này với $\kappa = \omega$, khi các tập con của $\omega$ là các số thực.

## Các cây Kurepa

Một cây có chiều cao $\omega_1$ với các tầng đếm được có $\aleph_1$ đỉnh. Cây đó có thể có bao nhiêu nhánh đi qua mọi tầng?

::: definition def:pcar-kurepa (Cây Kurepa)
Một **cây Kurepa** là một cây có chiều cao $\omega_1$ với các tầng đếm được và với ít nhất $\aleph_2$ nhánh đồng cuối.
:::

Cây nhị phân đầy đủ có chiều cao $\omega_1$ có nhiều nhánh, nhưng tầng $\omega$ của nó có $2^{\aleph_0}$ đỉnh. Trong $\mathbf{L}$ có một cây Kurepa, theo định lý của Solovay trong @exr:gchl-kurepa. Phép sụp Lévy cho một mô hình không có cây Kurepa nào.

::: theorem thm:pcar-silver (Silver)
Cho $\theta$ là một bản số không đạt tới được trong $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Col}(\omega_1, {<}\theta)^M$ đối với $M$. Khi đó trong $M[G]$ không có cây Kurepa nào.
:::

Chứng minh nằm trong [@silver1971a]. Kế hoạch của chứng minh dùng các công cụ của chương này. Cho $T \in M[G]$ là một cây có chiều cao $\omega_1$ với các tầng đếm được. Ta có thể giả sử rằng tập các đỉnh của $T$ là $\omega_1$. Theo @lem:pcar-levy-parts, dùng cho một tập mã hóa thứ tự của $T$, cây này thuộc một $M[G_\alpha]$ nào đó. Phần còn lại của phép sụp là $\sigma$-đóng trong $M[G_\alpha]$, vì $M$ và $M[G_\alpha]$ có cùng các dãy đếm được gồm các phần tử của $M$. Một poset $\sigma$-đóng không thêm nhánh đồng cuối mới nào vào một cây như vậy. (@exr:pcar-suslin-branch chứng minh khẳng định này khi cây không có nhánh đồng cuối nào, và trường hợp tổng quát cũng tương tự.) Vậy mọi nhánh đồng cuối của $T$ trong $M[G]$ đều thuộc $M[G_\alpha]$. Trong mô hình $M[G_\alpha]$ có không quá $2^{\aleph_1} < \theta$ nhánh như vậy. Trong $M[G]$, số này không vượt quá $\aleph_1$.

Bản số không đạt tới được là cần thiết. Solovay chỉ ra rằng nếu không có cây Kurepa nào, thì $\omega_2$ là một bản số không đạt tới được trong $\mathbf{L}$ (xem [@jech2003]). Vậy “không có cây Kurepa nào” phi mâu thuẫn với ZFC khi và chỉ khi sự tồn tại của một bản số không đạt tới được phi mâu thuẫn với ZFC.

::: check chk:pcar-collapse
1. Giả sử GCH đúng trong $M$. Poset $\operatorname{Fn}(\omega_2, \omega_{\omega_1}, \omega_2)$ loại bỏ những bản số nào?
2. Poset nào làm cho $\omega_5^M$ trở thành bản số không đếm được đầu tiên của $M[G]$? Bạn có thể dùng một mô hình bất kỳ.
3. Hàng $0$ của $\operatorname{Col}(\kappa, {<}\theta)$ là gì? Hàng $1$ là gì?
4. Cho $\theta$ là một bản số không đạt tới được trong $M$, và cho $G$ là một bộ lọc generic trên $\operatorname{Col}(\omega, {<}\theta)^M$. Hai bản số $\omega_1$ và $\omega_2$ của $M[G]$ là gì?
:::
