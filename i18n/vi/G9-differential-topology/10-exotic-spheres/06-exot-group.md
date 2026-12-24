---
title: "Nhóm các mặt cầu đồng luân"
source: content/G9-differential-topology/10-exotic-spheres/06-exot-group.md
source_hash: "e28d380e"
translator: agent
reviewed_by: ""
---

Có bao nhiêu mặt cầu lạ? Một danh sách thì không có cấu trúc. Nhưng hai mặt cầu có một tổng liên thông, và tổng đó lại là một mặt cầu. Kervaire và Milnor nhận thấy rằng điều này biến tập mọi mặt cầu đồng luân có cùng một số chiều thành một nhóm [@kervairemilnor1963].

Tổng liên thông phụ thuộc vào các định hướng. Vì vậy từ đây mọi mặt cầu đồng luân đều có định hướng, và $-\Sigma$ là $\Sigma$ với định hướng kia. Một *h-cobordism có định hướng* từ $\Sigma$ đến $\Sigma'$ là một [[h-cobordism|h-cobordism]] có định hướng $W$ với $\partial W = \Sigma' - \Sigma$.

::: definition def:exot-theta (Nhóm $\Theta_n$) {lean="none: Mathlib không có quan hệ cobordism và không có tổng liên thông"}
Cho $n \geq 3$. Gọi $\Theta_n$ là tập mọi mặt cầu đồng luân có định hướng có số chiều $n$, xét sai khác một h-cobordism có định hướng. Cùng với tổng liên thông, nó là **nhóm các mặt cầu đồng luân** có số chiều $n$.
:::

::: theorem thm:exot-group (Kervaire và Milnor) {lean="none: Mathlib không có quan hệ cobordism và không có tổng liên thông"}
Cho $n \geq 3$.

1. Phép cộng $[\Sigma] + [\Sigma'] = [\Sigma \# \Sigma']$ được xác định tốt trên $\Theta_n$. Nó làm cho $\Theta_n$ thành một nhóm giao hoán với phần tử trung hòa $[S^n]$, và $-[\Sigma] = [-\Sigma]$.
2. Ta có $[\Sigma] = 0$ khi và chỉ khi $\Sigma$ là biên của một đa tạp compact đơn liên có đồng điều của một điểm.
3. Với $n \geq 5$, hai mặt cầu đồng luân có định hướng có cùng một lớp khi và chỉ khi có một vi phôi giữa chúng bảo toàn định hướng. Với $n \geq 5$, lớp $[\Sigma]$ là $0$ khi và chỉ khi $\Sigma$ vi phôi với $S^n$.
:::

Chứng minh chiếm phần lớn mục này. Các bước là: quan hệ, tổng của các cobordism, các luật, và phần tử nghịch đảo.

## Tổng của hai cobordism

*Tổng liên thông của các mặt cầu đồng luân là các mặt cầu đồng luân.* Cả hai mảnh của $\Sigma \# \Sigma'$ đều đơn liên theo @exr:hcob-minus-disc, và chúng gặp nhau trong $S^{n-1}$. Vậy $\Sigma \# \Sigma'$ đơn liên. Theo @prop:tubn-sum-homology, nó có đối đồng điều của $S^n$, và theo tính đối ngẫu, nó có đồng điều của $S^n$.

*Quan hệ này là một quan hệ tương đương.* Hình trụ $[0, 1] \times \Sigma$ cho thấy $\Sigma \sim \Sigma$. Nếu $W$ đi từ $\Sigma$ đến $\Sigma'$ thì $-W$ đi từ $\Sigma'$ đến $\Sigma$. Cho $W$ đi từ $\Sigma$ đến $\Sigma'$ và $W'$ đi từ $\Sigma'$ đến $\Sigma''$. Khi đó $W \cup_{\Sigma'} W'$ đơn liên theo định lý van Kampen. Theo phép cắt bỏ, $H_*(W \cup W', W) \cong H_*(W', \Sigma') = 0$, và $H_*(W, \Sigma) = 0$. Vậy $H_*(W \cup W', \Sigma) = 0$, và @prop:hcob-homology-form cho thấy hợp này là một h-cobordism.

::: lemma lem:exot-sum-cobordism (Một h-cobordism cộng với một mặt cầu) {lean="none: Mathlib không có quan hệ cobordism và không có tổng liên thông"}
Cho $n \geq 3$, cho $W$ là một h-cobordism có định hướng từ $\Sigma_0$ đến $\Sigma_1$, và cho $\Sigma'$ là một mặt cầu đồng luân có định hướng. Mọi mặt cầu ở đây đều có số chiều $n$. Khi đó có một h-cobordism có định hướng từ $\Sigma_0 \# \Sigma'$ đến $\Sigma_1 \# \Sigma'$.
:::

::: proof
*Kế hoạch.* Một tổng liên thông bỏ đi một đĩa và dán phần còn lại của $\Sigma'$ vào. Ta làm điều này cho mọi thời điểm $t \in [0, 1]$ cùng một lúc, dọc theo một cung xuyên qua $W$.

*Ống.* Đa tạp $W$ liên thông và có số chiều $n + 1 \geq 4$. Vậy có một cung nhúng trơn $c \colon [0, 1] \to W$ từ một điểm của $\Sigma_0$ đến một điểm của $\Sigma_1$. Cung này vuông góc với biên tại hai đầu, và ngoài hai đầu thì nó nằm ở phần trong. Thật vậy, ta có thể lấy một đường đi thẳng trong các vành cổ của cả hai đầu. Trong số chiều ít nhất là $3$, một đường đi ở vị trí tổng quát không có điểm kép. Phân thớ pháp của một cung là tầm thường. Vậy một ống quanh cung này là một phép nhúng
$$ A \colon D^n \times [0, 1] \to W , \qquad A(\mathbf{0}, t) = c(t) , \qquad A(D^n \times i) \subset \Sigma_i \ \text{ với } i = 0, 1 . $$ {#eq:exot-tube}
Hãy chọn $A$ sao cho hướng của $t$, rồi đến một khung dương của $D^n$, tạo thành một khung dương trong $W$. Vì $\partial W = \Sigma_1 - \Sigma_0$, khi đó cả $A(\cdot, 0)$ và $A(\cdot, 1)$ đều bảo toàn định hướng.

*Phép dán.* Cho $g \colon D^n \to \Sigma'$ là một phép nhúng đảo ngược định hướng. Gọi $V$ là hợp của $X = W \setminus c([0, 1])$ và $Y = (\Sigma' \setminus g(\mathbf{0})) \times [0, 1]$, được dán bằng
$$ A(\rho u, t) \sim \bigl( g((1 - \rho)u), \, t \bigr) , \qquad 0 < \rho < 1 , \ u \in S^{n-1} . $$ {#eq:exot-sum-gluing}
Hãy định hướng cả $Y$ bằng cách lấy hướng của $t$ trước, rồi đến định hướng của $\Sigma'$. Ta dán các tập mở bằng một vi phôi, nên không có góc nào. Vi phôi này bảo toàn định hướng, vì cả $g$ và $\rho \mapsto 1 - \rho$ đều đảo ngược định hướng. Không gian $V$ là hợp của hai phần compact, với $\rho \geq \frac12$ trong phần thứ nhất và $\rho \leq \frac12$ trong phần thứ hai, và chúng gặp nhau ở chỗ $\rho = \frac12$. Vậy $V$ là một không gian Hausdorff compact. Với $t = 0$ và $t = 1$, theo @cor:tubn-cut, ta thấy hai đầu là $V_0 = \Sigma_0 \# \Sigma'$ và $V_1 = \Sigma_1 \# \Sigma'$. Do đó $\partial V = V_1 - V_0$. @fig:exot-sum-tube cho thấy các mảnh.

*Đa tạp $V$ đơn liên.* Cung này có đối chiều $n \geq 3$. Vậy phần trong của $X$ đơn liên theo phần 2 của @prop:trnv-complement, và nhờ một vành cổ, $X$ cũng đơn liên. Theo @exr:hcob-minus-disc, $Y$ đơn liên. Tập $Z = X \cap Y$ là $S^{n-1} \times (0, 1) \times [0, 1]$, và tập này liên thông đường. Theo @thm:svk-van-kampen, $V$ đơn liên.

*Đồng điều.* Ta viết $X_0$, $Y_0$, $Z_0$ cho các phần của $X$, $Y$, $Z$ có $t = 0$, tức là các phần nằm trong $V_0$. Các phép bao hàm $Y_0 \to Y$ và $Z_0 \to Z$ là các tương đương đồng luân. Ta so sánh hai cặp dãy Mayer-Vietoris.

Thứ nhất, $W$ là hợp của $X$ và ống mở, với giao là $Z$. Tương tự, $\Sigma_0$ là hợp của $X_0$ và một đĩa mở, với giao là $Z_0$. Phép bao hàm cảm sinh các đẳng cấu với $\Sigma_0 \to W$, với đĩa và ống, và với $Z_0 \to Z$. Theo bổ đề năm, nó cảm sinh các đẳng cấu $H_*(X_0) \cong H_*(X)$.

Thứ hai, $V = X \cup Y$ và $V_0 = X_0 \cup Y_0$ với các giao $Z$ và $Z_0$. Bây giờ ta đã biết các đẳng cấu cho $X$, $Y$ và $Z$. Theo bổ đề năm, $H_*(V_0) \cong H_*(V)$. Vậy $H_*(V, V_0) = 0$, và $V$ là một h-cobordism theo @prop:hcob-homology-form.
:::

## Các luật và phần tử nghịch đảo

::: proof of="thm:exot-group"
*Tổng được xác định tốt.* Cho $\Sigma_0 \sim \Sigma_1$ và $\Sigma'_0 \sim \Sigma'_1$. Theo @lem:exot-sum-cobordism và phần 2 của @thm:tubn-connected-sum, ta có
$$ \Sigma_0 \# \Sigma'_0 \sim \Sigma_1 \# \Sigma'_0 \cong \Sigma'_0 \# \Sigma_1 \sim \Sigma'_1 \# \Sigma_1 \cong \Sigma_1 \# \Sigma'_1 . $$ {#eq:exot-sum-defined}
Ở đây một vi phôi $\alpha \colon \Sigma \to \Sigma'$ bảo toàn định hướng cho ta một h-cobordism: đó là hình trụ $[0, 1] \times \Sigma$, trong đó ta đồng nhất đầu $1 \times \Sigma$ với $\Sigma'$ bằng $\alpha$.

*Các luật.* Theo @thm:tubn-connected-sum, phép cộng có tính giao hoán và kết hợp, và $\Sigma \# S^n \cong \Sigma$.

*Phần 2.* Cho $\Sigma = \partial P$, trong đó $P$ compact, đơn liên và có đồng điều của một điểm. Hãy bỏ đi phần trong của một đĩa nhỏ $D$ nằm ở phần trong của $P$. Phần còn lại $V$ đơn liên theo @prop:trnv-complement, vì một điểm có đối chiều $n + 1 \geq 3$. Theo phép cắt bỏ, $H_*(V, \partial D) \cong H_*(P, D) = 0$. Ta định hướng $P$ sao cho $\partial V = \Sigma - \partial D$. Vậy $V$ là một h-cobordism từ $S^n$ đến $\Sigma$, và $[\Sigma] = 0$. Ngược lại, cho $V$ là một h-cobordism từ $S^n$ đến $\Sigma$. Khi đó $P = D^{n+1} \cup V$ đơn liên, và $H_*(P, D^{n+1}) \cong H_*(V, S^n) = 0$.

*Phần tử nghịch đảo.* Cho $f \colon D^n \to \Sigma$ là một phép nhúng bảo toàn định hướng, và đặt $\Sigma^\circ = \Sigma \setminus f(\operatorname{int} D^n)$. Gọi $P$ là tích $\Sigma^\circ \times [0, 1]$ với các góc được làm trơn, như trong @prop:tubn-corners. Biên của nó gồm hai bản sao của $\Sigma^\circ$ và dải $\partial\Sigma^\circ \times [0, 1]$ ở giữa chúng. Dải này là một vành cổ. Vậy theo @cor:tubn-cut, $\partial P$ là [[double-of-manifold|đa tạp nhân đôi]] của $\Sigma^\circ$. Một trong hai bản sao có định hướng ngược lại.

Đa tạp nhân đôi này cũng chính là $\Sigma \# (-\Sigma)$. Thật vậy, khi xem là một phép nhúng vào $-\Sigma$, ánh xạ $f$ đảo ngược định hướng. Vì thế ta có thể lấy $g = f$ trong @eq:tubn-connected-sum, và ánh xạ dán $g \circ f^{-1}$ là ánh xạ đồng nhất. Theo @exr:hcob-minus-disc, $\Sigma^\circ$ đơn liên và có đồng điều của một điểm, và $P$ cũng vậy. Theo phần 2, ta có $[\Sigma \# (-\Sigma)] = 0$.

*Phần 3.* Đây là phần 2 của @cor:hcob-diffeomorphic. Một vi phôi giữa $\Sigma$ và $S^n$ đảo ngược định hướng trở thành một vi phôi bảo toàn định hướng sau một phép phản xạ của $S^n$.
:::

::: figure fig:exot-sum-tube {fig=g9-exot-sum-tube width=1.0}
Chứng minh của @lem:exot-sum-cobordism, trong đó mặt cầu được vẽ với một chiều. (a) h-cobordism $W$ với cung $c$ và ống $A$. (b) Tích của $\Sigma'$ bỏ đi một đĩa với $[0, 1]$. (c) Kết quả $V$ đi từ $\Sigma_0 \# \Sigma'$ đến $\Sigma_1 \# \Sigma'$.
:::

*Số chiều 7.* Vì $\Omega_7 = 0$, như ta đã nói trong @sec:exot-invariant, số $\ell$ được xác định với mỗi mặt cầu đồng luân 7 chiều có định hướng. Theo @cor:hcob-diffeomorphic, hai mặt cầu như thế trong cùng một lớp thì vi phôi với nhau bằng một ánh xạ bảo toàn định hướng, nên chúng có cùng số $\ell$. Theo @thm:exot-milnor-invariant, $\ell$ là một đồng cấu $\Theta_7 \to \mathbb{Z}/7$. Các phần tử $[M_{h,j}]$ với $h + j = 1$ và $[\Sigma_E]$ nằm trong $\Theta_7$.

*Các số chiều nhỏ.* Với $n = 2$, mỗi mặt cầu đồng luân là $S^2$ theo @thm:hndl-surfaces. Với $n = 3$, mỗi mặt cầu đồng luân là $S^3$, theo định lý của Perelman [@perelman2002]. Vậy $\Theta_3 = 0$. Với $n = 4$, Kervaire và Milnor chứng minh $\Theta_4 = 0$ [@kervairemilnor1963]. Điều này nói rằng mỗi mặt cầu đồng luân 4 chiều h-cobordant với $S^4$. Nó không nói rằng mặt cầu đó vi phôi với $S^4$, vì định lý h-cobordism cần $\dim W \geq 6$.

## Các mặt cầu xoắn

Theo định lý của Smale, một mặt cầu đồng luân gồm hai đĩa. Vậy toàn bộ thông tin nằm trong ánh xạ dán.

::: definition def:exot-twisted-sphere (Mặt cầu xoắn) {lean="none: Mathlib không có phép dán các đa tạp có biên"}
Cho $\varphi$ là một vi phôi của $S^{n-1}$ bảo toàn định hướng, $n \geq 2$. Đa tạp đóng có định hướng
$$ \Sigma_\varphi = D^n \cup_\varphi (-D^n) $$ {#eq:exot-twisted}
là **mặt cầu xoắn** của $\varphi$. Một điểm $x$ của biên của đĩa thứ nhất được đồng nhất với điểm $\varphi(x)$ của đĩa thứ hai.
:::

Biên của $-D^n$ là $-S^{n-1}$. Vậy $\varphi$ đảo ngược các định hướng biên, và theo phần 4 của @prop:tubn-gluing, các định hướng của hai đĩa khớp với nhau.

::: proposition prop:exot-twisted (Các mặt cầu xoắn) {lean="none: Mathlib không có phép dán các đa tạp có biên"}
1. Đa tạp $\Sigma_\varphi$ đồng phôi với $S^n$.
2. Có một vi phôi $\Sigma_\varphi \to S^n$ bảo toàn định hướng khi và chỉ khi $\varphi$ mở rộng được thành một vi phôi của $D^n$.
3. Cho $n \geq 6$. Với mỗi mặt cầu đồng luân có định hướng $\Sigma$ có số chiều $n$, có một $\varphi$ và một vi phôi $\Sigma \cong \Sigma_\varphi$ bảo toàn định hướng.
:::

::: proof
*Phần 1.* Đây là @eq:hcob-cone.

*Phần 2.* Cho $\Phi$ là một vi phôi của $D^n$ mở rộng $\varphi$. Nó bảo toàn định hướng, vì $\varphi$ bảo toàn định hướng. Ánh xạ đồng nhất trên đĩa thứ nhất và $\Phi^{-1}$ trên đĩa thứ hai khớp với nhau, và phần 2 của @prop:tubn-isotopic-gluing cho một vi phôi từ $\Sigma_\varphi$ đến $\Sigma_{\mathrm{id}} = S^n$.

Ngược lại, cho $F \colon \Sigma_\varphi \to S^n = D^n \cup_{\mathrm{id}} (-D^n)$ là một vi phôi bảo toàn định hướng. Thu hẹp của $F$ lên đĩa thứ nhất và phép bao hàm của đĩa thứ nhất của $S^n$ là hai phép nhúng $D^n \to S^n$ bảo toàn định hướng. Theo @thm:tubn-disc, có một vi phôi của $S^n$ đưa phép nhúng này đến phép nhúng kia. Ta hợp thành $F$ với nó. Vậy ta có thể giả sử rằng $F$ là ánh xạ đồng nhất từ đĩa thứ nhất đến đĩa thứ nhất. Khi đó $F$ ánh xạ đĩa thứ hai đến đĩa thứ hai bằng một vi phôi $\beta$ của $D^n$. Cho $x \in S^{n-1}$ là một điểm của biên thứ nhất. Trong $\Sigma_\varphi$, nó là điểm $\varphi(x)$ của đĩa thứ hai, và trong $S^n$, nó là điểm $x$ của đĩa thứ hai. Vậy $\beta(\varphi(x)) = x$, và $\beta^{-1}$ mở rộng $\varphi$.

*Phần 3.* Cho $f \colon D^n \to \Sigma$ là một phép nhúng bảo toàn định hướng. Theo phần 1 của @thm:hcob-poincare, có một vi phôi $g$ từ $D^n$ lên $\Sigma \setminus f(\operatorname{int} D^n)$. Nếu $g$ bảo toàn định hướng, hãy hợp thành nó với một phép phản xạ của $D^n$. Khi đó $g$ đảo ngược định hướng. Đặt $\varphi = g^{-1} \circ f$ trên $S^{n-1}$. Theo @cor:tubn-cut, $\Sigma$ là hợp của hai đĩa với ánh xạ dán $\varphi$, và đĩa thứ hai có định hướng của $-D^n$.
:::

@fig:exot-twisted cho thấy hai mặt của phần 2. Với $n = 5$, phần 3 cũng đúng, vì mỗi mặt cầu đồng luân 5 chiều vi phôi với $S^5$, như ta đã nói trong @sec:hcob-spheres.

::: figure fig:exot-twisted {fig=g9-exot-twisted width=1.0}
Một mặt cầu xoắn. (a) Hai đĩa và một vi phôi $\varphi$ giữa các biên của chúng. (b) Nếu $\varphi$ mở rộng được thành một vi phôi $\Phi$ của đĩa thì $\Phi^{-1}$ gỡ chỗ xoắn khỏi đĩa thứ hai. (c) Các tia từ tâm luôn cho một ánh xạ mở rộng. Đó là một đồng phôi, nhưng nói chung nó không có đạo hàm tại tâm.
:::

::: corollary cor:exot-diffeomorphism-s6 (Một vi phôi của $S^6$) {lean="none: nó cần một mặt cầu lạ, và Mathlib không có mặt cầu lạ nào"}
Có một vi phôi của $S^6$ bảo toàn định hướng và không mở rộng được thành một vi phôi của $D^7$.
:::

::: proof
Theo phần 3 của @prop:exot-twisted, $M_{2,-1} \cong \Sigma_\varphi$ với một vi phôi $\varphi$ nào đó của $S^6$. Nếu $\varphi$ mở rộng được lên $D^7$ thì $M_{2,-1}$ sẽ vi phôi với $S^7$. Điều này mâu thuẫn với @thm:exot-seven-spheres.
:::

Theo phần 3 của @exr:hcob-linear-gluing, một $\varphi$ như thế cũng không đẳng luân với ánh xạ đồng nhất. Vậy các mặt cầu lạ có số chiều $n$ cho ta biết điều gì đó về các vi phôi của $S^{n-1}$. @exr:exot-mapping-class đi thêm một bước nữa.

::: check chk:exot-group
1. Cho $\Sigma$ là một mặt cầu đồng luân có định hướng có số chiều $7$ và có một vi phôi đến chính nó đảo ngược định hướng. Điều gì suy ra cho $[\Sigma] \in \Theta_7$?
2. Chứng minh của @lem:exot-sum-cobordism dùng $n \geq 3$ ở đâu?
3. Hãy chứng tỏ rằng $[M_{2,-1}] + [M_{4,-3}]$ có số $\ell = 0$. Có suy ra được rằng tổng này là $S^7$ không?
4. Cho $\varphi$ và $\psi$ là các vi phôi của $S^{n-1}$ bảo toàn định hướng, và giả sử $\psi$ mở rộng được lên $D^n$. Hãy chứng tỏ rằng $\Sigma_{\varphi\psi} \cong \Sigma_\varphi$.
:::
