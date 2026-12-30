---
title: "Các vật và các ánh xạ của topos hiện thực hóa"
source: content/F10-topos-theory/11-effective-topos/06-eftp-objects.md
source_hash: "f009bb45"
translator: agent
reviewed_by: ""
---

Một assembly cố định quan hệ bằng nhau giữa các phần tử của nó: hai phần tử hoặc bằng nhau hoặc không, và không có gì hơn. Topos có những vật mà bản thân quan hệ bằng nhau của chúng là một vị từ có các phần tử hiện thực hóa. Trong mục này $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường, và mọi vị từ đều nằm trong tripos của nó.

Ta chứng minh các dãy suy diễn trong tripos bằng lập luận theo logic trực giác với các quy tắc của @def:intl-deduction, trừ các quy tắc về dấu bằng. Theo @lem:eftp-deduction, cách làm này đúng đắn. Các ký hiệu quan hệ là các vị từ đang xét, và các giả thiết là các luật dưới đây. Chẳng hạn, từ $\phi(x, y) \vdash \psi(x)$ ta được $\exists y \, \phi(x, y) \vdash \psi(x)$, và từ $\phi(x) \vdash \psi(x, y)$ với một hạng thức $y$ ta được $\phi(x) \vdash \exists y \, \psi(x, y)$.

::: definition def:eftp-topos (Topos hiện thực hóa) {lean="none: chương này không có liên kết với Lean"}
Một *vật* $(X, \delta)$ là một tập $X$ với một vị từ $\delta$ trên $X \times X$ sao cho
$$ \delta(x, x') \vdash \delta(x', x) , \qquad \delta(x, x') \wedge \delta(x', x'') \vdash \delta(x, x'') . $$
Ta viết $E(x) = \delta(x, x)$. Một *quan hệ hàm* $F : (X, \delta) \to (Y, \varepsilon)$ là một vị từ $F$ trên $X \times Y$ thỏa mãn bốn luật sau:

1. *ngặt*: $F(x, y) \vdash E(x) \wedge E(y)$;
2. *ngoại diên*: $\delta(x, x') \wedge F(x', y') \wedge \varepsilon(y', y) \vdash F(x, y)$;
3. *đơn trị*: $F(x, y) \wedge F(x, y') \vdash \varepsilon(y, y')$;
4. *toàn phần*: $E(x) \vdash \exists y \, F(x, y)$.

Một ánh xạ là một lớp các quan hệ hàm theo $\dashv\vdash$. Hợp thành của $F$ và $G : (Y, \varepsilon) \to (Z, \zeta)$ là $(G F)(x, z) = \exists y \, (F(x, y) \wedge G(y, z))$, và ánh xạ đồng nhất của $(X, \delta)$ là $\delta$. Phạm trù này là **topos hiện thực hóa** (realizability topos) $\mathsf{RT}(\mathbb{A})$. **Topos hữu hiệu** (effective topos) là $\mathsf{Eff} = \mathsf{RT}(\mathcal{K}_1)$.
:::

Hãy đọc $\delta(x, x')$ là tập các phần tử hiện thực hóa của “$x$ bằng $x'$” và $E(x)$ là tập các phần tử hiện thực hóa của “$x$ tồn tại”. Một phần tử với $E(x) = \varnothing$ thì không có mặt, và hai phần tử với $\delta(x, x') \ne \varnothing$ thì bằng nhau. Hãy đọc $F(x, y)$ là tập các phần tử hiện thực hóa của “$F$ gửi $x$ đến $y$”. @fig:eftp-object cho thấy các mẫu này trên các tập nhỏ.

::: figure fig:eftp-object {fig=f10-eftp-object width=0.9}
Những ô nào của $\delta$ và của $F$ khác rỗng, với một vật trên $\{x_1, x_2, x_3, x_4\}$ và quan hệ bằng nhau đường chéo trên $\{y_1, y_2\}$. Các phần tử $x_1$ và $x_2$ bằng nhau, $x_4$ không tồn tại, và $F$ gửi $x_1$ và $x_2$ đến $y_1$ và gửi $x_3$ đến $y_2$. Hình chỉ vẽ mẫu; các tập phần tử hiện thực hóa mới mang nội dung.
:::

::: lemma lem:eftp-category (Phạm trù các vật) {lean="none: chương này không có liên kết với Lean"}
1. $\mathsf{RT}(\mathbb{A})$ là một phạm trù: các hợp thành là quan hệ hàm, chúng tôn trọng $\dashv\vdash$, phép hợp thành có tính kết hợp, và $\delta$ là một đơn vị.
2. Nếu $F, G : X \to Y$ là các quan hệ hàm và $F \vdash G$, thì $F \dashv\vdash G$.
3. $F : X \to Y$ là một đẳng cấu khi và chỉ khi quan hệ ngược $F^{\circ}(y, x) = F(x, y)$ là một quan hệ hàm $Y \to X$.
:::

::: proof
*1.* Hợp thành là ngặt, nhờ tính ngặt của $F$ và $G$. Nó là ngoại diên: từ $\delta(x, x') \wedge F(x', y) \wedge G(y, z') \wedge \zeta(z', z)$, tính ngặt cho $\varepsilon(y, y)$, và tính ngoại diên cho $F(x, y) \wedge G(y, z)$. Nó là đơn trị: từ $F(x, y) \wedge G(y, z) \wedge F(x, y') \wedge G(y', z')$ ta được $\varepsilon(y, y')$, rồi $G(y, z')$ nhờ tính ngoại diên, rồi $\zeta(z, z')$. Nó là toàn phần: $E(x)$ cho một $y$ sao cho $F(x, y)$, rồi $E(y)$, rồi một $z$ sao cho $G(y, z)$. Phép hợp thành là đơn điệu theo $F$ và theo $G$, nên nó tôn trọng $\dashv\vdash$. Cả hai hợp thành của ba quan hệ đều $\dashv\vdash \exists y \, \exists z \, (F \wedge G \wedge H)$. Nhờ tính đối xứng và tính bắc cầu, $\delta$ là một quan hệ hàm $X \to X$. Cuối cùng $\exists x' \, (\delta(x, x') \wedge F(x', y)) \vdash F(x, y)$ nhờ tính ngoại diên và $\varepsilon(y, y)$. Ngược lại, $F(x, y)$ cho $E(x)$, và hạng thức $x' = x$ cho nhân chứng. Luật $\exists y' \, (F(x, y') \wedge \varepsilon(y', y)) \dashv\vdash F(x, y)$ suy ra theo cùng cách đó.

*2.* Từ $G(x, y)$ ta được $E(x)$, nên có một $y'$ sao cho $F(x, y')$. Khi đó có $G(x, y')$, và tính đơn trị của $G$ cho $\varepsilon(y', y)$. Tính ngoại diên của $F$ cho $F(x, y)$. Vậy $G \vdash F$.

*3.* Nếu $F^{\circ}$ là một quan hệ hàm, thì $F^{\circ} F (x, x') = \exists y \, (F(x, y) \wedge F(x', y))$. Từ $\delta(x, x')$ ta được $E(x)$, một $y$ sao cho $F(x, y)$, và $F(x', y)$ nhờ tính ngoại diên. Vậy $\delta \vdash F^{\circ} F$, và phần 2 cho $F^{\circ} F \dashv\vdash \delta$. Cũng như vậy, $F F^{\circ} \dashv\vdash \varepsilon$. Ngược lại, cho $G$ là một nghịch đảo của $F$. Từ $F(x, y)$ ta được $E(y)$ và một $x'$ sao cho $G(y, x')$. Khi đó $(G F)(x, x')$ đúng, nên có $\delta(x, x')$, và tính ngoại diên cho $G(y, x)$. Vậy $F^{\circ} \vdash G$. Cùng các bước đó với $F G \dashv\vdash \varepsilon$ cho $G \vdash F^{\circ}$. Vậy $F^{\circ} \dashv\vdash G$ là một quan hệ hàm.
:::

## Các vật con

Một vị từ $\phi$ trên $X$ là *ngặt* nếu $\phi(x) \vdash E(x)$ và là *ngoại diên* nếu $\phi(x) \wedge \delta(x, x') \vdash \phi(x')$. Với một $\phi$ như vậy, đặt $X_\phi = (X, \delta_\phi)$ với $\delta_\phi(x, x') = \phi(x) \wedge \delta(x, x')$. Đây là một vật, và $M_\phi = \delta_\phi$, đọc như một quan hệ $X_\phi \to X$, là một quan hệ hàm. Cho $m_\phi$ là ánh xạ của nó.

::: lemma lem:eftp-subobjects (Các vật con dưới dạng các vị từ) {lean="none: chương này không có liên kết với Lean"}
Cho $\phi, \psi$ là các vị từ ngặt và ngoại diên trên $(X, \delta)$.

1. Một ánh xạ $F : (W, \omega) \to X$ là một đơn cấu khi và chỉ khi $F(w, x) \wedge F(w', x) \vdash \omega(w, w')$.
2. Một ánh xạ $H : Z \to X$ phân tích qua $m_\phi$ khi và chỉ khi $H(z, x) \vdash \phi(x)$.
3. $m_\phi$ là một đơn cấu, và $m_\phi \le m_\psi$ khi và chỉ khi $\phi \vdash \psi$.
4. Mỗi đơn cấu $F : W \to X$ đều đẳng cấu trên $X$ với $m_\phi$, trong đó $\phi(x) = \exists w \, F(w, x)$.
5. Kéo lùi của $m_\phi$ theo $F : Z \to X$ là $m_{\phi'}$ với $\phi'(z) = \exists x \, (F(z, x) \wedge \phi(x))$.
:::

::: proof
*2.* Nếu $H = M_\phi G$, thì $H(z, x)$ cho một $x'$ sao cho $\phi(x') \wedge \delta(x', x)$, nên có $\phi(x)$. Ngược lại, nếu $H \vdash \phi$, thì $H$, đọc như một quan hệ $Z \to X_\phi$, là một quan hệ hàm, vì $E_{X_\phi}(x) = \phi(x) \wedge E(x)$. Hơn nữa $M_\phi H \dashv\vdash H$, nhờ tính ngoại diên và tính ngặt.

*1, điều kiện là đủ.* Giả sử $F G \dashv\vdash F G'$ với $G, G' : Z \to W$. Từ $G(z, w)$ ta được $E(w)$ và một $x$ sao cho $F(w, x)$. Khi đó $(F G')(z, x)$ cho $w'$ sao cho $G'(z, w') \wedge F(w', x)$. Điều kiện cho $\omega(w', w)$, và tính ngoại diên cho $G'(z, w)$. Vậy $G \vdash G'$, và $G \dashv\vdash G'$ theo @lem:eftp-category.

*3.* $M_\phi(x_1, x) \wedge M_\phi(x_2, x) \vdash \phi(x_1) \wedge \delta(x_1, x_2)$, nên theo phần 1, $m_\phi$ là một đơn cấu. Theo phần 2, $m_\phi \le m_\psi$ khi và chỉ khi $M_\phi \vdash \psi$, tức là khi và chỉ khi $\phi \vdash \psi$.

*1, điều kiện là cần.* Cho $F$ là một đơn cấu. Trên $W \times W$, lấy vật $K$ với $\kappa((w_1, w_2), (v_1, v_2)) = \omega(w_1, v_1) \wedge \omega(w_2, v_2) \wedge \exists x \, (F(w_1, x) \wedge F(w_2, x))$, và các quan hệ $P_i((w_1, w_2), v) = E_K(w_1, w_2) \wedge \omega(w_i, v)$ với $i = 1, 2$. Đây là các quan hệ hàm $K \to W$. Tính đơn trị và tính ngoại diên của $F$ cho $F P_1 \dashv\vdash F P_2$. Vậy $P_1 \dashv\vdash P_2$. Khi đó $P_1((w_1, w_2), w_1)$ cho $P_2((w_1, w_2), w_1)$, nên $E_K(w_1, w_2) \vdash \omega(w_2, w_1)$. Vì $F(w_1, x) \wedge F(w_2, x) \vdash E_K(w_1, w_2)$, điều kiện đúng.

*4.* Vị từ $\phi$ là ngặt và ngoại diên. Theo phần 2, $F$ phân tích thành $M_\phi F'$, trong đó $F'(w, x) = F(w, x)$ là một quan hệ $W \to X_\phi$. Quan hệ ngược của $F'$ là một quan hệ hàm: nó là đơn trị theo phần 1, và nó là toàn phần vì $\phi(x) \vdash \exists w \, F(w, x)$. Vậy $F'$ là một đẳng cấu theo @lem:eftp-category.

*5.* Các luật của $F$ làm cho $\phi'$ là ngặt và ngoại diên. Theo phần 3, ánh xạ $m_\phi$ là một đơn cấu. Vậy một hình vuông trên $m_\phi$ và $F$ là một hình vuông kéo lùi khi các ánh xạ vào $Z$ đi qua nó là những $H$ sao cho $F H$ phân tích qua $m_\phi$. Theo phần 2, $F H$ phân tích qua $m_\phi$ khi và chỉ khi $\exists z \, (H(t, z) \wedge F(z, x)) \vdash \phi(x)$. Từ điều này, $H(t, z)$ cho $E(z)$, một $x$ sao cho $F(z, x)$, và $\phi(x)$, nên $H \vdash \phi'$. Ngược lại, $H(t, z) \wedge F(z, x) \wedge F(z, x') \wedge \phi(x')$ cho $\delta(x', x)$ và $\phi(x)$. Vậy điều kiện là $H \vdash \phi'$, và đây là điều kiện để phân tích qua $m_{\phi'}$.
:::

Vậy các vật con của $X$ là các vị từ ngặt và ngoại diên sai khác $\dashv\vdash$, được sắp thứ tự bởi $\vdash$. Phần 5 là phép đổi chỉ số theo $F$.

::: proposition prop:eftp-finite-limits (Các giới hạn hữu hạn) {lean="none: chương này không có liên kết với Lean"}
1. $1 = (\{ \ast \}, \delta(\ast, \ast) = \mathbb{A})$ là vật cuối.
2. Tích của $(X, \delta)$ và $(Y, \varepsilon)$ là $X \times Y$ với $(\delta \wedge \varepsilon)((x, y), (x', y')) = \delta(x, x') \wedge \varepsilon(y, y')$. Các phép chiếu là $E(y) \wedge \delta(x, x')$ và $E(x) \wedge \varepsilon(y, y')$, và phép ghép cặp của $F, G$ là $F(z, x) \wedge G(z, y)$.
3. Bộ cân bằng của $F, G : X \to Y$ là $m_\phi$ với $\phi(x) = \exists y \, (F(x, y) \wedge G(x, y))$.

Vậy $\mathsf{RT}(\mathbb{A})$ có các giới hạn hữu hạn.
:::

::: proof
*1.* $E(x)$ là một quan hệ hàm $X \to 1$. Mỗi quan hệ hàm $G : X \to 1$ thỏa mãn $G(x, \ast) \dashv\vdash E(x)$, nhờ tính ngặt và tính toàn phần.

*2.* Ba quan hệ này là các quan hệ hàm, và hợp thành của phép ghép cặp với các phép chiếu là $\dashv\vdash F$ và $G$. Nếu $K : Z \to X \times Y$ có các hợp thành với các phép chiếu $\dashv\vdash F$ và $G$, thì $K(z, (x, y))$ cho cả hai hợp thành với nhân chứng $(x, y)$, nên $K \vdash F \wedge G$. Bây giờ @lem:eftp-category cho $K \dashv\vdash F \wedge G$.

*3.* Theo @lem:eftp-subobjects, chỉ cần chứng minh rằng với $H : Z \to X$ ta có $F H \dashv\vdash G H$ khi và chỉ khi $H \vdash \phi$. Nếu $F H \dashv\vdash G H$, thì $H(z, x)$ cho một $y$ sao cho $F(x, y)$, rồi $(G H)(z, y)$, và do đó một $x'$ sao cho $H(z, x') \wedge G(x', y)$. Khi đó có $\delta(x, x')$ và $G(x, y)$, nên có $\phi(x)$. Nếu $H \vdash \phi$, thì $H(z, x) \wedge F(x, y)$ cho $y'$ sao cho $F(x, y') \wedge G(x, y')$, nên có $\varepsilon(y, y')$ và $G(x, y)$. Vậy $F H \vdash G H$, và @lem:eftp-category cho $\dashv\vdash$.
:::

::: example ex:eftp-quotient-object (Thương còn thiếu)
Cho $R$ là assembly của @ex:eftp-no-quotient. Khi đó $(\mathbb{A}, \delta_R)$ với $\delta_R(a, b) = E_R(a, b)$ là một vật. Hai phần tử theo dõi dùng để chứng minh tính đối xứng và tính bắc cầu trong ví dụ đó hiện thực hóa hai luật này. Ở đây mỗi $\delta_R(a, b)$ đều khác rỗng, nên mọi phần tử đều bằng nhau, nhưng không có một chương trình nào tính được, với mọi $a, b$, một phần tử hiện thực hóa của $\delta_R(a, b)$ từ $a$ và $b$. Trong @sec:eftp-topos ta sẽ thấy rằng vật này không phải là một assembly.
:::

::: check chk:eftp-objects
Cho $(X, \delta)$ là một vật. Chỉ ra rằng $\delta(x, x') \vdash E(x) \wedge E(x')$. Sau đó chỉ ra rằng $E$ là ngặt và ngoại diên, nên $m_E$ là vật con lớn nhất của $X$.
:::
