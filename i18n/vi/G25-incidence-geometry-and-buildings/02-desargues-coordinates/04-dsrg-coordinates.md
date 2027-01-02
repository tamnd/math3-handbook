---
title: "Một vành chia từ một mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/04-dsrg-coordinates.md
source_hash: "ea55aef7"
translator: agent
reviewed_by: ""
---

Mặt phẳng thực có tọa độ vì có người đã chọn các trục và một đơn vị. Nhưng các số đến từ đâu, nếu bạn chỉ có các điểm và các đường thẳng? Mục này tìm thấy chúng trong các phép tịnh tiến. Một phép tịnh tiến có thể được cộng với một phép tịnh tiến khác. Một số là thứ kéo giãn mọi phép tịnh tiến cùng một lúc và giữ nguyên các hướng của chúng.

Cho $l$ là một đường thẳng của một mặt phẳng $\Pi$. Ta xem $l$ là đường thẳng ở vô cực. Cho $T$ là nhóm mọi phép elation với trục $l$, cùng với phép đồng nhất. Đây là nhóm $E$ của @thm:plax-elation-group. Với một điểm $C$ của $l$, cho $T_C = \Gamma(C, l)$. Ta viết $T$ theo lối cộng: $\tau + \sigma$ là tích $\tau \sigma$, và $0$ là phép đồng nhất. @fig:dsrg-translation cho thấy một tổng của hai phép tịnh tiến.

::: lemma lem:dsrg-translations (Nhóm các phép tịnh tiến) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là $(C, l)$-bắc cầu với mỗi điểm $C$ của $l$.

1. Với hai điểm bất kỳ $P$ và $P'$ không nằm trên $l$, có đúng một $\tau \in T$ với $\tau(P) = P'$.
2. $T$ là nhóm abel. Mỗi $\tau \ne 0$ thuộc đúng một trong các nhóm con $T_C$.
3. Nếu $C \ne C'$, thì $T = T_C \oplus T_{C'}$.
:::

::: proof
*Phần 1.* Với $P = P'$, lấy $\tau = 0$. Nếu không, cho $C = PP' \cap l$. Mặt phẳng là $(C, l)$-bắc cầu, nên có một $\tau \in T_C$ với $\tau(P) = P'$. Cho $\sigma \in T$ cũng biến $P$ thành $P'$. Khi đó $\sigma^{-1} \tau$ cố định các điểm của $l$ và điểm $P$. Theo @thm:plax-axis-centre, một phép elation không có điểm bất động nào ngoài trục của nó. Vậy $\sigma^{-1} \tau = 1$.

*Phần 2.* Một phép elation có đúng một tâm, và đây là khẳng định thứ hai. Mỗi $T_C$ có một phần tử $\ne 0$, vì một đường thẳng $m \ne l$ qua $C$ có hai điểm ngoài $l$. Vậy có các phép elation với các tâm khác nhau, và theo @thm:plax-elation-group, $T$ là nhóm abel.

*Phần 3.* Theo phần 2, các nhóm $T_C$ và $T_{C'}$ chỉ có chung $0$. Cho $\tau \in T$. Lấy một điểm $O$ ngoài $l$, và cho $P = \tau(O)$. Các đường thẳng $OC$ và $PC'$ khác nhau, vì một đường thẳng chứa $C$ và $C'$ là $l$. Cho $Q$ là điểm chung của chúng. Điểm này không nằm trên $l$, vì nếu không thì nó là $C$ và là $C'$. Theo phần 1, có $\tau_1, \tau_2 \in T$ với $\tau_1(O) = Q$ và $\tau_2(Q) = P$. Phần tử thứ nhất là $0$ hoặc có tâm $OQ \cap l = C$, và phần tử thứ hai là $0$ hoặc có tâm $C'$. Bây giờ $\tau_2 + \tau_1$ biến $O$ thành $P$, nên nó là $\tau$.
:::

::: figure fig:dsrg-translation {fig=g25-dsrg-translation width=0.7}
Hai phép tịnh tiến $\tau \in T_C$ và $\sigma \in T_{C'}$, vẽ từ điểm $O$. Đường thẳng $l$ nằm ở vô cực, nên các đường thẳng qua $C$ song song với nhau, và các đường thẳng qua $C'$ cũng vậy. Cả hai thứ tự đều dẫn từ $O$ tới cùng một điểm, và $\tau + \sigma$ có một tâm thứ ba.
:::

Một tự đồng cấu của nhóm abel $T$ là một ánh xạ $\kappa$ với $\kappa(\tau + \sigma) = \kappa(\tau) + \kappa(\sigma)$. Theo @def:lmod-endomorphism-ring cho vành $\mathbb{Z}$, các tự đồng cấu tạo thành một vành với tích $\kappa \lambda = \kappa \circ \lambda$.

::: definition def:dsrg-kernel (Hạt nhân của các phép tịnh tiến) {lean="none: Mathlib has no translation groups of a plane; the tie waits for Math3/G25/Ch02DesarguesCoordinates.lean"}
Cho $\Pi$ là $(C, l)$-bắc cầu với mỗi điểm $C$ của $l$. **Hạt nhân của nhóm phép tịnh tiến** $T$ là tập $K$ gồm mọi tự đồng cấu $\kappa$ của $T$ sao cho $\kappa(T_C) \subseteq T_C$ với mỗi điểm $C$ của $l$.
:::

::: lemma lem:dsrg-kernel (Hạt nhân là một vành chia) {lean="none: this library has not stated it yet"}
$K$ là một vành chia.
:::

::: proof
Tổng, hiệu và tích của các phần tử của $K$ thuộc $K$, và ánh xạ đồng nhất cũng vậy. Vậy $K$ là một vành với $1 \ne 0$. Cho $\kappa \in K$ với $\kappa \ne 0$.

*$\kappa$ là đơn ánh.* Giả sử $\kappa(\tau) = 0$ với một $\tau \in T_C$ nào đó, $\tau \ne 0$. Cho $C' \ne C$ và $\sigma \in T_{C'}$ với $\sigma \ne 0$. Khi đó $\tau + \sigma$ khác $0$ và có một tâm $G$. Ta có $G \ne C'$, vì nếu không thì $\tau \in T_{C'}$. Bây giờ $\kappa(\sigma) = \kappa(\tau + \sigma)$ thuộc $T_{C'}$ và thuộc $T_G$, nên nó là $0$. Vậy $\kappa$ bằng $0$ trên $T_{C'}$ với mỗi $C' \ne C$. Đường thẳng $l$ có ít nhất ba điểm, nên có hai điểm $C'$ và $C''$ như vậy, và $T = T_{C'} \oplus T_{C''}$. Vậy $\kappa = 0$, và đây là một mâu thuẫn.

*$\kappa$ là toàn ánh.* Cho $\sigma \in T_C$ với $\sigma \ne 0$. Ta tìm $\tau \in T_C$ với $\kappa(\tau) = \sigma$. Lấy một điểm $C' \ne C$ của $l$ và $\rho \in T_{C'}$ với $\rho \ne 0$. Khi đó $\kappa(\rho)$ thuộc $T_{C'}$, và nó khác $0$. Vậy $\kappa(\rho) - \sigma$ khác $0$, và nó có một tâm $G \ne C$. Theo @lem:dsrg-translations, ta có thể viết $\rho = \gamma + \tau$ với $\gamma \in T_G$ và $\tau \in T_C$. Khi đó
$$ \kappa(\gamma) + \kappa(\tau) = \kappa(\rho) = (\kappa(\rho) - \sigma) + \sigma . $$ {#eq:dsrg-onto}
Ở cả hai vế, số hạng thứ nhất thuộc $T_G$ và số hạng thứ hai thuộc $T_C$. Tổng $T_G \oplus T_C$ là tổng trực tiếp, nên $\kappa(\tau) = \sigma$.

Vậy $\kappa$ là song ánh. Nghịch đảo của nó là một tự đồng cấu của $T$, và bước trước cho thấy nghịch đảo này biến $T_C$ vào $T_C$. Vậy $\kappa^{-1} \in K$.
:::

Bổ đề chỉ cần các phép elation. Với các phép vị tự xạ ảnh, ta tìm ra $K$ lớn đến đâu. Cho $O$ là một điểm ngoài $l$, và $\delta \in \Gamma(O, l)$. Với $\tau \in T_C$, phép cộng tuyến $\delta \tau \delta^{-1}$ có trục $\delta(l) = l$ và tâm $\delta(C) = C$, hoặc nó là $1$. Vậy $\tau \mapsto \delta \tau \delta^{-1}$ là một phần tử của $K$. Ta viết phần tử này là $\kappa_\delta$.

::: theorem thm:dsrg-coordinates (Tọa độ từ định lý Desargues) {lean="none: this library has not stated it yet"}
1. Cho $\Pi$ là $(C, l)$-bắc cầu với mỗi điểm $C$ của một đường thẳng $l$, và cũng là $(O, l)$-bắc cầu với một điểm $O$ không nằm trên $l$. Cho $K$ là hạt nhân của $T$ và $D = K^{\mathrm{op}}$. Khi đó $\Pi$ đẳng cấu với $\mathbf{P}^2(D)$, sao cho $l$ trở thành đường thẳng $z = 0$ và $O$ trở thành $[0 : 0 : 1]$.
2. Một mặt phẳng xạ ảnh là mặt phẳng Desargues khi và chỉ khi nó đẳng cấu với $\mathbf{P}^2(D)$ với một vành chia $D$.
3. Nếu $\mathbf{P}^2(D)$ và $\mathbf{P}^2(D')$ đẳng cấu, thì $D$ và $D'$ đẳng cấu.
:::

Phần 2 là **định lý tọa độ hóa** cho các mặt phẳng Desargues. Kế hoạch:

1. Các phép vị tự xạ ảnh với tâm $O$ cho thấy mỗi $T_C$ có số chiều $1$ trên $K$. Vậy $T$ có số chiều $2$.
2. Một điểm $\tau(O)$ ngoài $l$ trở thành vectơ $(\tau, 1)$, và một điểm $C$ của $l$ trở thành không gian con $T_C$.
3. Một đường thẳng qua $C$ trở thành không gian con sinh bởi $T_C$ và một vectơ $(\tau, 1)$.
4. Với mỗi đường thẳng, hạt nhân của $\mathbf{P}^2(D)$ là $D^{\mathrm{op}}$. Điều này cho lại $D$.

::: proof
*Phần 1, các số chiều.* $T$ là một không gian vectơ trái trên $K$ với $\kappa \cdot \tau = \kappa(\tau)$, và mỗi $T_C$ là một không gian con. Cho $\tau, \tau' \in T_C$ khác $0$. Các điểm $P = \tau(O)$ và $P' = \tau'(O)$ nằm trên đường thẳng $OC$. Chúng không phải là $O$, và chúng không nằm trên $l$. Vậy có một $\delta \in \Gamma(O, l)$ với $\delta(P) = P'$. Khi đó
$$ \delta \tau \delta^{-1} (O) = \delta \tau (O) = \delta(P) = P' = \tau'(O) . $$ {#eq:dsrg-conjugate}
Theo phần 1 của @lem:dsrg-translations, $\delta \tau \delta^{-1} = \tau'$. Vậy $\tau' = \kappa_\delta \tau$. Điều này cho thấy $T_C$ có số chiều $1$ trên $K$. Theo @lem:dsrg-translations, $T$ có số chiều $2$.

*Phần 1, các điểm.* Ta đọc $T$ như một không gian phải trên $D = K^{\mathrm{op}}$, trong đó $\tau \lambda = \lambda(\tau)$ với $\lambda \in K$. Cho $V = T \oplus D$, một không gian phải có số chiều $3$ trên $D$. Ta định nghĩa một ánh xạ $f$ từ các điểm của $\Pi$ tới các không gian con có số chiều $1$ của $V$. Với một điểm $\tau(O)$ ngoài $l$, cho $f(\tau(O))$ là không gian con sinh bởi $(\tau, 1)$. Với một điểm $C$ của $l$, cho $f(C) = T_C \oplus 0$. Ánh xạ $f$ là một song ánh. Một không gian con có số chiều $1$ không nằm trong $T \oplus 0$ chứa đúng một vectơ $(\tau, 1)$, và mỗi điểm ngoài $l$ là $\tau(O)$ với đúng một $\tau$. Một không gian con có số chiều $1$ của $T$ được sinh bởi một $\tau \ne 0$ nào đó. Không gian con này là $T_C$ với tâm $C$ của $\tau$, vì $T_C$ có số chiều $1$.

*Phần 1, các đường thẳng.* Đường thẳng $l$ được biến thành các điểm của $T \oplus 0$, và đây là một không gian con có số chiều $2$. Cho $k \ne l$ là một đường thẳng, cho $C = k \cap l$, và cho $\tau(O)$ là một điểm khác của $k$. Các điểm của $k$ ngoài $l$ là các điểm $\rho(\tau(O))$ với $\rho \in T_C$. Ảnh của chúng là các không gian con sinh bởi $(\tau + \rho, 1)$. Cùng với $T_C \oplus 0$, đây là mọi điểm của không gian con $U$ có số chiều $2$ sinh bởi $T_C \oplus 0$ và $(\tau, 1)$. Vậy $f$ biến $k$ lên một đường thẳng. Mỗi đường thẳng đến từ một $k$ nào đó. Thật vậy, cho $U \ne T \oplus 0$ là một không gian con có số chiều $2$. Nó cắt $T \oplus 0$ theo một không gian con có số chiều $1$, là một $T_C \oplus 0$ nào đó. Nó cũng chứa một vectơ $(\tau, 1)$. Vậy nó là ảnh của đường thẳng qua $C$ và $\tau(O)$. Vậy $f$ là một đẳng cấu từ $\Pi$ tới mặt phẳng của $V$. Một cơ sở của $T$ cùng với $(0, 1)$ là một cơ sở của $V$, và cơ sở này cho các tọa độ của phát biểu.

*Phần 2.* Theo @thm:dsrg-desargues, một mặt phẳng $\mathbf{P}^2(D)$ là mặt phẳng Desargues. Ngược lại, theo @cor:dsrg-all, một mặt phẳng Desargues là $(C, l)$-bắc cầu với mọi $C$ và $l$, nên phần 1 áp dụng được cho mỗi cách chọn $l$ và $O$.

*Phần 3.* Cho $l$ là đường thẳng $z = 0$ của $\mathbf{P}^2(D)$. Với $s, t \in D$, ánh xạ $[x : y : z] \mapsto [x + sz : y + tz : z]$ là một phép cộng tuyến, vì nó đến từ một song ánh tuyến tính của $D^3$. Nó cố định các điểm của $l$. Với $(s, t) \ne (0, 0)$, nó không có điểm bất động nào khác, nên nó là một phép elation. Nó biến $[0 : 0 : 1]$ thành $[s : t : 1]$. Theo phần 1 của @lem:dsrg-translations, đây là mọi phần tử của $T$, và $T = D^2$ như một nhóm. Tâm của $(s, t)$ là $[s : t : 0]$. Vậy các nhóm $T_C$ là các không gian con có số chiều $1$ của $D^2$.

Cho $\kappa$ thuộc hạt nhân. Nó biến $(s, 0)$ thành một $(f(s), 0)$ nào đó và biến $(0, t)$ thành một $(0, g(t))$ nào đó. Ảnh của $(s, s)$ nằm trong không gian con sinh bởi $(1, 1)$, nên $f = g$. Ảnh của $(1, t)$ là $(f(1), f(t))$, và nó nằm trong không gian con sinh bởi $(1, t)$. Vậy $f(t) = t f(1)$. Cho $c = f(1)$. Khi đó $\kappa$ là ánh xạ $\kappa_c \colon (s, t) \mapsto (sc, tc)$, và mỗi ánh xạ như vậy thuộc hạt nhân. Vì $\kappa_c \kappa_d = \kappa_{dc}$, hạt nhân đẳng cấu với $D^{\mathrm{op}}$.

Hạt nhân được xác định bởi mặt phẳng và đường thẳng $l$. Mỗi đường thẳng của $\mathbf{P}^2(D)$ có thể được biến thành $z = 0$ bởi một song ánh tuyến tính của $D^3$, nên mọi đường thẳng cho các hạt nhân đẳng cấu với nhau. Một đẳng cấu từ $\mathbf{P}^2(D)$ tới $\mathbf{P}^2(D')$ biến một đường thẳng thành một đường thẳng và biến hạt nhân này thành hạt nhân kia. Vậy $D^{\mathrm{op}} \cong D'^{\mathrm{op}}$, và $D \cong D'$.
:::

Trên $\mathbb{F}_3$, bốn nhóm con $T_C$ là bốn đường thẳng qua $0$ trong $\mathbb{F}_3^2$. Mỗi nhóm con có ba phần tử, như trong @ex:plax-elation-three. Ở đây $K = \mathbb{F}_3$, và $-1 \in K$ đến từ phép vị tự xạ ảnh cấp $2$.

::: remark rem:dsrg-homologies (Các phép vị tự xạ ảnh là các số)
Chứng minh của phần 1 cho thấy nhiều hơn. Cho $\kappa \in K$ với $\kappa \ne 0$, và cho $\tau \ne 0$ trong $T$. Có một $\delta \in \Gamma(O, l)$ với $\kappa_\delta \tau = \kappa(\tau)$. Khi đó $\kappa - \kappa_\delta$ là một phần tử của $K$ biến $\tau$ thành $0$, nên nó là $0$. Nếu $\kappa_\delta = 1$, thì $\delta \tau (O) = \tau \delta (O) = \tau (O)$ với mỗi $\tau \in T$, nên $\delta$ cố định mỗi điểm ngoài $l$, và $\delta = 1$. Vậy $\delta \mapsto \kappa_\delta$ là một đẳng cấu từ $\Gamma(O, l)$ tới nhóm $K^\times$ các phần tử khác không của $K$. Các số $\ne 0$ là các phép vị tự xạ ảnh với tâm $O$ và trục $l$. Nhóm này không biết cách cộng hai phép vị tự xạ ảnh. Tổng đến từ $T$.
:::

Giả thiết của phần 1 yếu hơn nhiều so với định lý Desargues đầy đủ. Giả thiết này chỉ nói về một trục, và chỉ riêng điều đó đã đủ để mọi hình khác khép kín. Nếu bạn bỏ các phép vị tự xạ ảnh, thì bổ đề về $K$ vẫn đúng, nhưng $T$ có thể có số chiều lớn hơn trên $K$. Những mặt phẳng như vậy tồn tại. Chương 6 dựng chúng với $K = \mathbb{F}_3$ và $81$ phép tịnh tiến.

::: check chk:dsrg-coordinates
1. Cho $\Pi = \mathbf{P}^2(\mathbb{F}_5)$ và cho $l$ là một đường thẳng bất kỳ. $T$, $T_C$ và $K$ có bao nhiêu phần tử?
2. Trong chứng minh của @lem:dsrg-kernel, vì sao $l$ phải có ba điểm?
3. Phần tử nào của $K$ là $\tau \mapsto \tau + \tau$? Khi nào phần tử này là $0$?
:::
