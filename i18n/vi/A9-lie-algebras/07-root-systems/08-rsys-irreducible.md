---
title: "Hệ nghiệm bất khả quy"
source: content/A9-lie-algebras/07-root-systems/08-rsys-irreducible.md
source_hash: "57d6b5e3"
translator: agent
reviewed_by: ""
---

Hình của $A_1 \times A_1$ gồm hai đường thẳng không biết gì về nhau. Ba hình còn lại không tách ra theo cách này.

## Các phần trực giao

::: definition def:rsys-irreducible (Hệ nghiệm bất khả quy)
Một hệ nghiệm $\Phi$ là một **hệ nghiệm bất khả quy** nếu nó không phải là hợp của hai tập con khác rỗng $\Phi_1$ và $\Phi_2$ với $(\alpha, \beta) = 0$ với mọi $\alpha \in \Phi_1$ và $\beta \in \Phi_2$. Nếu không thì nó khả quy.
:::

::: lean def:rsys-irreducible
:::

Hai tập con như vậy không có phần tử chung $\alpha$, vì $(\alpha, \alpha) \neq 0$. Cho $E_i$ là không gian sinh của $\Phi_i$. Khi đó $E = E_1 \oplus E_2$, và hai không gian trực giao với nhau. Ta có $\Phi \cap E_1 = \Phi_1$, vì một nghiệm trong $\Phi_2 \cap E_1$ sẽ trực giao với chính nó. Với $\alpha, \beta \in \Phi_1$ nghiệm $s_\alpha(\beta)$ thuộc $E_1$, nên nó thuộc $\Phi_1$. Vậy $\Phi_1$ là một hệ nghiệm trong $E_1$, và theo cùng một cách $\Phi_2$ là một hệ nghiệm trong $E_2$. Ta gọi $\Phi$ là hợp trực giao của $\Phi_1$ và $\Phi_2$. Cách nói này cũng dùng cho nhiều hơn hai phần.

Theo chiều ngược lại, cho $\Phi_1$ và $\Phi_2$ là các hệ nghiệm trong $E_1$ và $E_2$. Khi đó $\Phi_1 \cup \Phi_2$ là một hệ nghiệm trong tổng trực giao $E_1 \oplus E_2$. Một phép phản xạ theo một nghiệm của một phần giữ cố định phần kia, và các phép ghép cặp mới là $0$. Điều này giải thích tên $A_1 \times A_1$.

::: proposition prop:rsys-decomposition (Phân tích thành các phần bất khả quy) {lean="none: Mathlib has no decomposition of a root system into irreducible parts"}
Mọi hệ nghiệm $\Phi$ là hợp trực giao của các hệ nghiệm bất khả quy $\Phi_1, \dots, \Phi_m$. Các tập con này của $\Phi$ là duy nhất sai khác thứ tự của chúng.
:::

::: proof
Với $\alpha, \beta \in \Phi$ ta viết $\alpha \sim \beta$ nếu có một chuỗi các nghiệm $\alpha = \gamma_0, \gamma_1, \dots, \gamma_k = \beta$ với $k \geq 0$ và $(\gamma_{i-1}, \gamma_i) \neq 0$ với $1 \leq i \leq k$. Đây là một quan hệ tương đương. Cho $\Phi_1, \dots, \Phi_m$ là các lớp của nó.

*Tồn tại.* Các nghiệm trong các lớp khác nhau trực giao, vì nếu không thì chúng sẽ lập thành một chuỗi. Vậy $\Phi$ là hợp trực giao của các $\Phi_i$, và mỗi $\Phi_i$ là một hệ nghiệm trong không gian sinh của nó. Giả sử $\Phi_i = A \cup B$ với các tập con trực giao khác rỗng. Một chuỗi dẫn từ một nghiệm trong $A$ đến một nghiệm trong $B$. Mọi phần tử của nó nằm trong lớp $\Phi_i$, nên có hai phần tử kề nhau của chuỗi với phần tử thứ nhất thuộc $A$ và phần tử thứ hai thuộc $B$. Chúng trực giao, mâu thuẫn.

*Duy nhất.* Cho $\Phi$ là hợp trực giao của các hệ nghiệm bất khả quy $\Psi_1, \dots, \Psi_p$. Hai phần tử kề nhau trong một chuỗi không trực giao, nên chúng nằm trong cùng một $\Psi_j$. Vậy cả chuỗi nằm trong một $\Psi_j$, và mỗi lớp $\Phi_i$ chứa trong một $\Psi_j$. Vậy mỗi $\Psi_j$ là một hợp của các lớp, vốn trực giao với nhau. Vì $\Psi_j$ bất khả quy, nó là một lớp duy nhất. Vậy $\{\Psi_1, \dots, \Psi_p\} = \{\Phi_1, \dots, \Phi_m\}$.
:::

## Cơ sở nghiệm quyết định

Để kiểm tra một hệ nghiệm lớn, chỉ cần nhìn vào $\ell$ vectơ.

::: proposition prop:rsys-irreducible-base (Tính bất khả quy từ một cơ sở nghiệm) {lean="none: Mathlib does not state irreducibility of a root system in terms of a base"}
Cho $\Delta$ là một cơ sở nghiệm của $\Phi$. Khi đó $\Phi$ khả quy khi và chỉ khi $\Delta$ là hợp của hai tập con khác rỗng trực giao với nhau.
:::

::: proof
Trước hết giả sử $\Phi$ là hợp trực giao của $\Phi_1$ và $\Phi_2$. Đặt $\Delta_i = \Delta \cap \Phi_i$. Các tập này trực giao và có hợp là $\Delta$. Nếu $\Delta_1$ rỗng, thì $\Delta \subseteq \Phi_2$, và một nghiệm trong $\Phi_1$ sẽ trực giao với cơ sở $\Delta$ của $E$. Vậy nó sẽ là $0$, điều không thể xảy ra. Vậy $\Delta_1$ khác rỗng, và theo cùng một cách $\Delta_2$ khác rỗng.

Bây giờ giả sử $\Delta = \Delta_1 \cup \Delta_2$ với các tập con trực giao khác rỗng, và cho $E_i$ là không gian sinh của $\Delta_i$. Ta khẳng định rằng mọi nghiệm nằm trong $E_1$ hoặc trong $E_2$. Chỉ cần chứng tỏ điều này cho các nghiệm dương $\beta$, và ta quy nạp theo $\operatorname{ht}(\beta)$. Với chiều cao $1$ nghiệm này là nghiệm đơn. Cho chiều cao lớn hơn. Theo @prop:rsys-add-simple, $\beta = \beta' + \alpha$ với $\beta' \in \Phi^+$ và $\alpha \in \Delta$. Theo giả thiết quy nạp $\beta'$ thuộc $E_1$ hoặc $E_2$, và ta có thể giả sử $\beta' \in E_1$. Nếu $\alpha \in \Delta_1$, thì $\beta \in E_1$. Nếu $\alpha \in \Delta_2$, thì $(\beta', \alpha) = 0$, và
$$ s_\alpha(\beta) = s_\alpha(\beta') + s_\alpha(\alpha) = \beta' - \alpha $$
là một nghiệm. Hệ số của nó tại $\alpha$ là $-1$, và nó có một hệ số dương tại một phần tử nào đó của $\Delta_1$. Điều này mâu thuẫn với (B2), nên trường hợp này không xảy ra. Khẳng định được chứng minh. Vậy $\Phi$ là hợp của $\Phi \cap E_1$ và $\Phi \cap E_2$. Các tập này trực giao, và chúng chứa $\Delta_1$ và $\Delta_2$, nên chúng khác rỗng.
:::

Vậy $A_2$, $B_2$ và $G_2$ bất khả quy, vì hai nghiệm đơn của chúng không trực giao.

## Các đại số đơn

Các phần của $\Phi$ có ý nghĩa gì đối với đại số Lie?

::: theorem thm:rsys-simple-irreducible (Đại số đơn và hệ nghiệm bất khả quy)
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ với một đại số con xuyến tối đại $H$ và hệ nghiệm $\Phi$. Khi đó $L$ là đơn khi và chỉ khi $\Phi$ bất khả quy.
:::

::: proof
Ta chứng tỏ rằng $L$ không đơn khi và chỉ khi $\Phi$ khả quy. Theo (R1) có các nghiệm, và $[L_\alpha, L_{-\alpha}] \neq 0$. Vậy $L$ không abel, và “không đơn” có nghĩa là có một iđêan khác $0$ và $L$.

*Một cách tách $\Phi$ cho một iđêan.* Cho $\Phi$ là hợp trực giao của $\Phi_1$ và $\Phi_2$, cả hai khác rỗng. Cho $H_1$ là không gian sinh của các phần tử $t_\alpha$ với $\alpha \in \Phi_1$ (@cor:rtsp-form-on-h), và đặt
$$ I = H_1 \oplus \bigoplus_{\alpha \in \Phi_1} L_\alpha . $$ {#eq:rsys-ideal}
Ta chứng tỏ rằng $I$ là một iđêan. Vì $L = H \oplus \bigoplus_{\beta \in \Phi} L_\beta$, chỉ cần lấy móc của $I$ với $H$ và với mỗi $L_\beta$. Ta có $[H, H_1] = 0$ và $[H, L_\alpha] \subseteq L_\alpha$. Với $\beta \in \Phi$, $\alpha \in \Phi_1$ và $x \in L_\beta$ ta có $[x, t_\alpha] = -\beta(t_\alpha)x = -(\beta, \alpha)x$. Phần tử này thuộc $I$ nếu $\beta \in \Phi_1$, và nó là $0$ nếu $\beta \in \Phi_2$. Còn lại các móc $[L_\beta, L_\alpha] \subseteq L_{\alpha + \beta}$.

- Nếu $\beta \in \Phi_2$, thì $(\alpha + \beta, \alpha) = (\alpha, \alpha) \neq 0$ và $(\alpha + \beta, \beta) = (\beta, \beta) \neq 0$. Vậy $\alpha + \beta$ khác $0$, và nó không trực giao với $\Phi_1$ cũng không trực giao với $\Phi_2$. Vậy nó không phải là một nghiệm, và móc là $0$.
- Nếu $\beta \in \Phi_1$ và $\alpha + \beta$ là một nghiệm, thì nó nằm trong không gian sinh của $\Phi_1$. Vậy nó thuộc $\Phi_1$, và móc thuộc $I$.
- Nếu $\beta = -\alpha$, thì móc nằm trong $\mathbb{C}t_\alpha \subseteq H_1$ theo @lem:rtsp-root-facts.
- Nếu $\beta \in \Phi_1$ và $\alpha + \beta$ không phải là một nghiệm và khác $0$, thì móc là $0$.

Vậy $I$ là một iđêan. Nó khác $0$, vì $\Phi_1$ khác rỗng. Nó khác $L$, vì nó không chứa $L_\beta$ nào với $\beta \in \Phi_2$. Vậy $L$ không đơn.

*Một iđêan cho một cách tách $\Phi$.* Cho $I$ là một iđêan của $L$ với $I \neq 0$ và $I \neq L$, và đặt $J = I^{\perp}$, không gian trực giao đối với dạng Killing. Theo @lem:kill-split, $J$ là một iđêan, $L = I \oplus J$ và $[I, J] = 0$. Vậy cũng có $J \neq 0$ và $J \neq L$. Cả hai iđêan được bảo toàn bởi $\operatorname{ad} h$ với $h \in H$. Theo phần 2 của @prop:rtsp-weight-decomposition, $I$ là tổng trực tiếp của $I \cap H$ và các không gian $I \cap L_\alpha$, và điều tương tự đúng cho $J$. Ta so sánh các phần có trọng $\alpha$ trong $L = I \oplus J$ và được $L_\alpha = (I \cap L_\alpha) \oplus (J \cap L_\alpha)$. Vì $\dim L_\alpha = 1$, đường thẳng $L_\alpha$ nằm trong $I$ hoặc trong $J$, và không nằm trong cả hai. Cho $\Phi_I$ và $\Phi_J$ là hai tập nghiệm tương ứng. Khi đó $\Phi$ là hợp rời của chúng.

*Hai tập này trực giao.* Cho $\alpha \in \Phi_I$ và $\beta \in \Phi_J$. Đối nghiệm $h_\alpha$ thuộc $[L_\alpha, L_{-\alpha}] \subseteq I$, vì $L_\alpha \subseteq I$ và $I$ là một iđêan. Vậy $[h_\alpha, L_\beta] \subseteq [I, J] = 0$. Nhưng $h_\alpha$ tác động lên $L_\beta$ như $\beta(h_\alpha) = \langle\beta, \alpha\rangle$. Vậy $(\beta, \alpha) = 0$.

*Hai tập này khác rỗng.* Giả sử $\Phi_I$ rỗng. Khi đó $I \subseteq H$, và mọi $L_\beta$ nằm trong $J$. Với $x \in I$ ta được $\beta(x)L_\beta = [x, L_\beta] \subseteq [I, J] = 0$ với mọi $\beta \in \Phi$. Các nghiệm sinh ra $H^*$, nên $x = 0$ và $I = 0$, mâu thuẫn. Theo cùng một cách $\Phi_J$ khác rỗng. Vậy $\Phi$ khả quy.
:::

::: lean thm:rsys-simple-irreducible
:::

Iđêan của @eq:rsys-ideal chứa $L_\alpha$ thì cũng chứa $L_{-\alpha}$ và $h_\alpha$, nên nó chứa cả đại số $S_\alpha \cong \mathfrak{sl}_2$ của @thm:rtsp-sl2-of-root. Tổng quát, các iđêan đơn của $L$ tương ứng với các phần bất khả quy của $\Phi$ (@exr:rsys-simple-irreducible).

::: example ex:rsys-so4-reducible ($\mathfrak{so}_4$ và $\mathfrak{sl}_3$)
Bốn nghiệm của $\mathfrak{so}_4$ lập thành $A_1 \times A_1$, một hệ khả quy. Hai phần của nó cho hai iđêan đẳng cấu với $\mathfrak{sl}_2$ của @ex:rtsp-so4. Ta đi theo chứng minh. Cho $\Phi_1 = \{\pm(\varepsilon_1 - \varepsilon_2)\}$ và $\Phi_2 = \{\pm(\varepsilon_1 + \varepsilon_2)\}$, và đặt $a_1 = E_{11} - E_{33}$ và $a_2 = E_{22} - E_{44}$. Theo @eq:rtsp-classical-coroots không gian $H_1$ được sinh bởi $a_1 - a_2$. Với các vectơ nghiệm của @prop:rtsp-classical-roots, @eq:rsys-ideal cho $\Phi_1$ và cho $\Phi_2$ các iđêan
$$ \begin{aligned} I &= \mathbb{C}(a_1 - a_2) \oplus \mathbb{C}(E_{12} - E_{43}) \oplus \mathbb{C}(E_{21} - E_{34}), \\ J &= \mathbb{C}(a_1 + a_2) \oplus \mathbb{C}(E_{14} - E_{23}) \oplus \mathbb{C}(E_{41} - E_{32}) . \end{aligned} $$
Các vectơ $\pm2\varepsilon_1$ và $\pm2\varepsilon_2$ không phải là nghiệm, nên các vectơ nghiệm của $I$ và $J$ giao hoán. Ngoài ra $\varepsilon_1 + \varepsilon_2$ là $0$ trên $a_1 - a_2$, và $\varepsilon_1 - \varepsilon_2$ là $0$ trên $a_1 + a_2$. Vậy $[I, J] = 0$. Dạng Killing là một bội của $\operatorname{tr}(xy)$, và giá trị này là $0$ với $x \in I$ và $y \in J$. Vì $L = I \oplus J$, ta được $J = I^{\perp}$. Từ $I$ này nửa sau của chứng minh cho lại $\Phi_I = \Phi_1$ và $\Phi_J = \Phi_2$.

Hệ nghiệm $A_2$ bất khả quy, nên $\mathfrak{sl}_3$ là đơn.
:::

::: pitfall pit:rsys-orthogonal-roots
Hai nghiệm trực giao không làm cho một hệ nghiệm khả quy. Trong $B_2$ nghiệm đơn $\alpha_1$ trực giao với $\alpha_1 + 2\alpha_2$. Chuỗi $\alpha_1$, $\alpha_2$, $\alpha_1 + 2\alpha_2$ nối chúng với nhau.
:::

::: check chk:rsys-irreducible
1. Một hệ nghiệm là hợp trực giao của $A_2$ và $B_2$. Tìm hạng, số nghiệm và số buồng của nó.
2. Có thể có một hệ nghiệm với $10$ nghiệm và hạng $2$ không? Có thể có một hệ với $10$ nghiệm và hạng $3$ không?
3. Cho $L$ nửa đơn với $\dim H = 1$. Chứng tỏ rằng $L$ là đơn.
:::
