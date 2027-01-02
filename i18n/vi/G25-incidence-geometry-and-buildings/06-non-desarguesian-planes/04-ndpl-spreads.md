---
title: "Khung trải"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/04-ndpl-spreads.md
source_hash: "cf3da3d0"
translator: agent
reviewed_by: ""
---

Mục 6.3 mô tả các mặt phẳng tịnh tiến bằng một phép nhân. Mục này cho một mô tả thứ hai, không dùng tọa độ: bằng một tập các không gian con của một không gian vectơ. Với các khung trải trên một trường, đây là Định lý 3.1 trong các bài giảng của Moorhouse [@moorhouse2007]. Mô tả này cho thấy ngay rằng một mặt phẳng tịnh tiến hữu hạn có cấp là một lũy thừa của số nguyên tố, và đây là công cụ của Mục 6.5.

Chương 3 đã định nghĩa các khung trải của một không gian vectơ (@def:vebl-spread), và Mục 3.7 đã nói rằng các khung trải cho các mặt phẳng. Ở đây ta giữ lời hứa đó. Ta cần nhiều hơn một chút so với một phân hoạch của tập các vectơ khác $0$, vì không gian có thể vô hạn.

::: theorem thm:ndpl-spread (Khung trải và mặt phẳng tịnh tiến) {lean="none: Mathlib has no spreads of a vector space; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
Giả sử $K$ là một vành chia và $V \ne 0$ là một không gian vectơ trái trên $K$. Giả sử $\Sigma$ là một tập gồm ít nhất ba không gian con của $V$ sao cho $V = S \oplus S'$ với hai thành phần khác nhau bất kỳ $S, S' \in \Sigma$, và mỗi vectơ của $V$ nằm trong một thành phần nào đó của $\Sigma$.

1. Các vectơ của $V$ làm các điểm và các lớp kề $v + S$ với $v \in V$ và $S \in \Sigma$ làm các đường thẳng tạo thành một mặt phẳng afin $A(\Sigma)$. Mặt phẳng mở rộng $\Pi(\Sigma)$ của mặt phẳng afin này là một mặt phẳng tịnh tiến đối với đường thẳng ở vô cực $l_\infty$ của nó. Các phép tịnh tiến là các ánh xạ $\tau_u \colon v \mapsto v + u$. Ánh xạ $u \mapsto \tau_u$ là một đẳng cấu từ $(V, +)$ lên nhóm phép tịnh tiến $T$, và ánh xạ này biến mỗi $S \in \Sigma$ lên một trong các nhóm $T_C$. Với mỗi $\lambda \in K$, ánh xạ $\tau_u \mapsto \tau_{\lambda u}$ thuộc hạt nhân của $T$.
2. Giả sử $\Pi$ là một mặt phẳng tịnh tiến đối với một đường thẳng $l$, với nhóm phép tịnh tiến $T$ và hạt nhân $K$ của nhóm này. Khi đó $T$ là một không gian vectơ trái trên $K$, các nhóm $T_C$ với các điểm $C$ của $l$ tạo thành một tập $\Sigma$ có các tính chất trên, và $\Pi$ đẳng cấu với $\Pi(\Sigma)$.
:::

Kế hoạch của chứng minh:

1. Mỗi vectơ khác $0$ nằm trong đúng một thành phần của $\Sigma$.
2. Điều này cho đường thẳng qua hai điểm, và tổng trực tiếp cho các đường thẳng song song.
3. Các ánh xạ $\tau_u$ cố định các lớp đường thẳng song song, và các ánh xạ với $u \in S$ cố định mỗi đường thẳng $v + S$.
4. Với phần 2, ánh xạ $\tau \mapsto \tau(O)$ biến các lớp kề của các nhóm $T_C$ lên các đường thẳng.

::: proof
*Phần 1, các thành phần.* Cho $S \ne S'$ là các thành phần của $\Sigma$. Tổng $S + S'$ là tổng trực tiếp, nên $S \cap S' = 0$. Vậy mỗi vectơ khác $0$ nằm trong đúng một thành phần của $\Sigma$. Không thành phần nào là $0$: nếu $S = 0$, thì với hai thành phần khác $S'$ và $S''$, từ $V = S \oplus S'$ và $V = S \oplus S''$, ta được $S' = V = S''$. Điều này sai, vì $S' \cap S'' = 0$ và $V \ne 0$.

*Phần 1, mặt phẳng afin.* Cho $u \ne v$ là các vectơ. Vectơ $v - u$ nằm trong đúng một thành phần $S$, và khi đó $u$ và $v$ cùng nằm trên đường thẳng $u + S$. Giả sử $u$ và $v$ nằm trên một đường thẳng $w + S'$. Khi đó lớp kề này là $u + S'$, và $v - u \in S'$, nên $S' = S$. Vậy hai điểm cùng nằm trên đúng một đường thẳng.

Hai đường thẳng $u + S$ và $w + S$ với cùng một thành phần $S$ thì bằng nhau hoặc rời nhau, vì chúng là các lớp kề của cùng một nhóm con. Hai đường thẳng $u + S$ và $w + S'$ với $S \ne S'$ thì cắt nhau. Thật vậy, $V = S \oplus S'$, nên $w - u = s - s'$ với $s \in S$ và $s' \in S'$, và khi đó $u + s = w + s'$ nằm trên cả hai đường thẳng. Vậy hai đường thẳng song song, tức là bằng nhau hoặc rời nhau, khi và chỉ khi chúng là các lớp kề của cùng một thành phần. Cho $u$ là một điểm không nằm trên đường thẳng $w + S$. Khi đó $u + S$ là một đường thẳng qua $u$ không cắt $w + S$, và đó là đường thẳng duy nhất như vậy.

Lấy hai thành phần $S \ne S'$ và các vectơ $s \in S$ và $s' \in S'$ khác $0$. Các điểm $0$, $s$ và $s'$ không cùng nằm trên một đường thẳng, vì đường thẳng qua $0$ và $s$ là $S$ và $s' \notin S$. Vậy $A(\Sigma)$ là một mặt phẳng afin. Theo @thm:rpp-affine-completion, mặt phẳng mở rộng $\Pi(\Sigma)$ của nó là một mặt phẳng xạ ảnh. Các điểm ở vô cực là các lớp đường thẳng song song, nên chúng tương ứng với các thành phần của $\Sigma$. Ta viết $C_S$ cho điểm ở vô cực của các đường thẳng $v + S$.

*Phần 1, các phép tịnh tiến.* Cho $u \in V$. Ánh xạ $\tau_u$ biến đường thẳng $v + S$ lên đường thẳng $v + u + S$, nằm trong cùng một lớp. Vậy ánh xạ này là một phép cộng tuyến của $A(\Sigma)$ biến mỗi lớp đường thẳng song song lên chính lớp đó, và phép cộng tuyến này mở rộng thành một phép cộng tuyến của $\Pi(\Sigma)$ cố định mỗi điểm của $l_\infty$.

Cho $S \in \Sigma$ và $u \in S$. Khi đó $v + u + S = v + S$, nên $\tau_u$ cố định mỗi đường thẳng qua $C_S$, và $\tau_u \in \Gamma(C_S, l_\infty)$. Cho $m \ne l_\infty$ là một đường thẳng qua $C_S$, và cho $P$, $P'$ là các điểm của $m$ ngoài $l_\infty$. Khi đó $m = P + S$ và $P' - P \in S$, nên $\tau_{P' - P}$ biến $P$ thành $P'$. Vậy $\Pi(\Sigma)$ là $(C_S, l_\infty)$-bắc cầu với mỗi thành phần $S$, và là một mặt phẳng tịnh tiến đối với $l_\infty$.

Mỗi $\tau_u$ là một phép tịnh tiến, và $\tau_u(0) = u$. Theo @lem:dsrg-translations, có đúng một phép tịnh tiến biến $0$ thành $u$, nên các phép tịnh tiến chính là các ánh xạ $\tau_u$. Ta có $\tau_u \tau_w = \tau_{u + w}$, và hợp thành này là tổng $\tau_u + \tau_w$ theo ký hiệu của Chương 2. Vậy $u \mapsto \tau_u$ là một đẳng cấu nhóm. Nếu $\tau_u \in T_{C_S}$, thì $\tau_u$ cố định đường thẳng $S$ qua $0$ và $C_S$, nên $u = \tau_u(0) \in S$. Cùng với đoạn trước, $u \mapsto \tau_u$ biến $S$ lên $T_{C_S}$.

Cho $\lambda \in K$. Ánh xạ $u \mapsto \lambda u$ là một tự đồng cấu của $(V, +)$, và ánh xạ này biến mỗi thành phần $S$ vào $S$, vì $S$ là một không gian con. Vậy $\tau_u \mapsto \tau_{\lambda u}$ là một tự đồng cấu của $T$ biến mỗi nhóm $T_C$ vào chính nó. Theo @def:dsrg-kernel, tự đồng cấu này thuộc hạt nhân.

*Phần 2, không gian vectơ.* Theo @lem:dsrg-kernel, hạt nhân $K$ là một vành chia, và theo @lem:dsrg-translations, nhóm $T$ là nhóm abel. Ta đặt $\kappa \tau = \kappa(\tau)$. Các luật của một không gian vectơ trái là các quy tắc cho các tự đồng cấu: $\kappa(\tau + \sigma) = \kappa(\tau) + \kappa(\sigma)$, $(\kappa + \lambda)(\tau) = \kappa(\tau) + \lambda(\tau)$, $(\kappa \lambda)(\tau) = \kappa(\lambda(\tau))$ và $1(\tau) = \tau$. Mỗi $T_C$ là một nhóm con với $\kappa(T_C) \subseteq T_C$, nên là một không gian con. Đường thẳng $l$ có ít nhất ba điểm. Theo @lem:dsrg-translations, $T = T_C \oplus T_{C'}$ với $C \ne C'$, và mỗi $\tau \ne 0$ nằm trong một $T_C$ nào đó. Ngoài ra, theo tính bắc cầu, $T_C \ne 0$, nên các nhóm $T_C$ khác nhau với các $C$ khác nhau. Vậy $\Sigma = \{ T_C : C \in l \}$ có các tính chất của khẳng định.

*Phần 2, đẳng cấu.* Cố định một điểm $O$ ngoài $l$, và đặt $f(\tau) = \tau(O)$. Theo @lem:dsrg-translations, $f$ là một song ánh từ $T$ lên tập các điểm ngoài $l$. Cho $\sigma \in T$ và $C \in l$, và cho $k$ là đường thẳng qua $\sigma(O)$ và $C$. Các phép tịnh tiến trong $T_C$ cố định $k$. Theo tính $(C, l)$-bắc cầu, các phép tịnh tiến này tác động bắc cầu trên các điểm của $k$ ngoài $l$, vì không điểm nào trong số đó là $C$. Vậy
$$ f(\sigma + T_C) = \{ \rho(\sigma(O)) : \rho \in T_C \} $$ {#eq:ndpl-coset}
là tập các điểm của $k$ ngoài $l$. Mỗi đường thẳng $k \ne l$ xuất hiện theo cách này: cho $C$ là điểm của nó trên $l$, và $\sigma(O)$ là một điểm khác của nó. Vậy $f$ biến các đường thẳng của $A(\Sigma)$ lên các đường thẳng $k \ne l$ của $\Pi$, thu hẹp về các điểm ngoài $l$. Theo phần 2 của @thm:rpp-affine-completion, các tập này tạo thành một mặt phẳng afin có mặt phẳng mở rộng đẳng cấu với $\Pi$. Vậy $f$ là một đẳng cấu của các mặt phẳng afin, và $f$ mở rộng thành một đẳng cấu từ $\Pi(\Sigma)$ lên $\Pi$.
:::

Trong chương này, ta gọi một tập $\Sigma$ như vậy là một khung trải của $V$ trên $K$. Nếu $V$ có số chiều hữu hạn $2d$ và các thành phần có số chiều $d$, thì đây cũng chính là một $d$-khung trải của @def:vebl-spread. Thật vậy, hai thành phần của một $d$-khung trải cắt nhau theo $0$, và tổng số chiều của chúng là $2d$, nên tổng của chúng là $V$. Vậy mỗi khung trải dạng này của Chương 3 cho một mặt phẳng tịnh tiến. Theo chiều ngược lại, nếu $V$ có số chiều hữu hạn, thì $V = S \oplus S''$ và $V = S' \oplus S''$ cho thấy mọi thành phần có cùng số chiều $d$, và $\dim V = 2d$.

Một tựa thể cho một khung trải. Giả sử $Q$ là một tựa thể và $V = Q \times Q$. Đặt $S_m = \{ (x, m \circ x) : x \in Q \}$ với $m \in Q$, và $S_\infty = \{ (0, y) : y \in Q \}$. Theo luật phân phối trái, mỗi $S_m$ là một nhóm con. Đường thẳng $[m, b]$ của $\Pi(Q)$ là lớp kề $(0, b) + S_m$, và đường thẳng $[c]$ là $(c, 0) + S_\infty$. Vậy phần afin của $\Pi(Q)$ là mặt phẳng gồm các lớp kề của các nhóm con này. Theo chứng minh của @thm:ndpl-quasifield, các phép tịnh tiến có tâm $(m)$ là các ánh xạ $\tau_{u, m \circ u}$, và các phép tịnh tiến có tâm $(\infty)$ là các ánh xạ $\tau_{0, v}$. Vậy đẳng cấu $(u, v) \mapsto \tau_{u, v}$ biến $S_m$ lên $T_{(m)}$ và biến $S_\infty$ lên $T_{(\infty)}$.

Chẳng hạn, lấy khung trải của @ex:vebl-f4-spread. Năm thành phần của khung trải này là các tập $\{0\} \cup \{1, 2, 3\}$, $\{0\} \cup \{4, 8, 12\}$, và tiếp tục như vậy, và tổng của hai vectơ là tổng các chữ số nhị phân không có nhớ. Mặt phẳng $A(\Sigma)$ có $16$ điểm và $20$ đường thẳng, mỗi đường thẳng có $4$ điểm. Đường thẳng qua $1$ và $6$ được tìm như sau. Tổng $1 + 6 = 7$ nằm trong thành phần $\{0, 7, 9, 14\}$, nên đường thẳng là $1 + \{0, 7, 9, 14\} = \{1, 6, 8, 15\}$. @fig:ndpl-spread cho thấy các thành phần và một lớp đường thẳng song song.

::: figure fig:ndpl-spread {fig=g25-ndpl-spread width=0.85}
Khung trải của $\mathbb{F}_2^4$ từ @ex:vebl-f4-spread. $16$ vectơ là các số từ $0$ đến $15$. Bên trái: năm thành phần, mỗi thành phần một màu, tất cả đều đi qua $0$. Bên phải: bốn lớp kề của thành phần $\{0, 7, 9, 14\}$, là bốn đường thẳng song song của mặt phẳng cấp $4$.
:::

## Cấp của một mặt phẳng tịnh tiến hữu hạn

::: corollary cor:ndpl-order (Cấp của một mặt phẳng tịnh tiến hữu hạn) {lean="none: this library has not stated it yet"}
Giả sử $\Pi$ là một mặt phẳng tịnh tiến hữu hạn đối với một đường thẳng $l$. Khi đó hạt nhân $K$ của nó là một trường hữu hạn có $q$ phần tử, trong đó $q$ là một lũy thừa của một số nguyên tố, và mỗi nhóm $T_C$ có cùng số chiều $d$ trên $K$. Cấp của $\Pi$ là $q^d$, và $T$ có $q^{2d}$ phần tử. Nói riêng, cấp của $\Pi$ là một lũy thừa của một số nguyên tố.
:::

::: proof
Theo @lem:dsrg-kernel, hạt nhân là một vành chia hữu hạn, nên theo @thm:csa-little-wedderburn, hạt nhân là một trường. Một trường hữu hạn có đặc số nguyên tố $p$, và là một không gian vectơ trên trường con nguyên tố $\mathbb{F}_p$ của nó, nên có $q = p^e$ phần tử với một $e \ge 1$ nào đó. Theo phần 2 của @thm:ndpl-spread, $\Pi$ đẳng cấu với $\Pi(\Sigma)$ với $\Sigma = \{ T_C : C \in l \}$. Không gian $T$ có số chiều hữu hạn, nên mọi $T_C$ có cùng số chiều $d$ và $T$ có số chiều $2d$, như ta đã thấy ở trên. Một đường thẳng của $A(\Sigma)$ là một lớp kề của một $T_C$ nào đó, nên có $q^d$ điểm. Vậy mặt phẳng afin có cấp $q^d$, và theo @thm:rpp-affine-completion, $\Pi$ cũng vậy.
:::

Vậy không mặt phẳng nào cấp $6$, $10$, $12$, $14$ hoặc $15$ là một mặt phẳng tịnh tiến. Với cấp $12$, đây là một thông tin thực sự. Người ta chưa biết có tồn tại một mặt phẳng cấp $12$ hay không (@sec:rpp-axioms), và ngày 1 tháng 1 năm 2027, ngày ta tìm kiếm, ta không tìm thấy báo cáo nào giải quyết câu hỏi này. Nhưng nếu một mặt phẳng như vậy tồn tại, thì không đường thẳng nào của nó là một đường thẳng tịnh tiến.

## Hạt nhân và hình Desargues

Hạt nhân có thể được tính từ một tựa thể. Giả sử $Q$ là một tựa thể và $\varphi$ là một phần tử của hạt nhân của $\Pi(Q)$. Theo đẳng cấu ở trên, ta có thể đọc $\varphi$ như một tự đồng cấu của $(Q \times Q, +)$ biến mỗi $S_m$ và $S_\infty$ vào chính nó. Tự đồng cấu này biến $S_0 = Q \times 0$ và $S_\infty = 0 \times Q$ vào chính chúng, nên $\varphi(x, y) = (f(x), g(y))$ với hai ánh xạ bảo toàn phép cộng $f$ và $g$. Tự đồng cấu này biến $S_1 = \{ (x, x) \}$ vào chính nó, nên $f = g$. Tự đồng cấu này biến $S_m$ vào chính nó, nên $f(m \circ x) = m \circ f(x)$ với mọi $m$ và $x$. Với $x = 1$, điều này cho $f(m) = m \circ k$, trong đó $k = f(1)$. Vậy $\varphi(x, y) = (x \circ k, y \circ k)$, trong đó $k$ thuộc tập $K(Q)$ gồm các phần tử $k \in Q$ sao cho với mọi $x$, $y$, $m \in Q$,
$$ (x + y) \circ k = x \circ k + y \circ k \quad \text{và} \quad (m \circ x) \circ k = m \circ (x \circ k) . $$ {#eq:ndpl-kernel-q}
Ngược lại, với mỗi $k \in K(Q)$, ánh xạ $(x, y) \mapsto (x \circ k, y \circ k)$ bảo toàn phép cộng và biến mỗi $S_m$ và $S_\infty$ vào chính nó. Vậy hạt nhân của $\Pi(Q)$ là tập các ánh xạ này, mỗi ánh xạ ứng với một $k \in K(Q)$.

Với một vành chia $D$, ta được $K(D) = D$, như trong phần 3 của @thm:dsrg-coordinates. Với gần trường của Mục 6.1, ta được $K(Q) = \mathbb{F}_3$. Với $k \in \mathbb{F}_3$, ta có $x \circ k = x k$ với mỗi $x$, vì $k^3 = k$, nên cả hai luật của @eq:ndpl-kernel-q đều đúng. Với $k \notin \mathbb{F}_3$, ta có $k^3 \ne k$. Lấy $x = 1$ và $y = 1 + i$, để $x + y = 2 + i$ không phải là bình phương. Khi đó $(x + y) \circ k = (2 + i) k^3$, nhưng $x \circ k + y \circ k = k + (1 + i) k^3$, và hai phần tử này khác nhau vì $k^3 \ne k$.

::: proposition prop:ndpl-kernel (Mặt phẳng tịnh tiến Desargues) {lean="none: this library has not stated it yet"}
Giả sử $\Pi$ là một mặt phẳng tịnh tiến đối với một đường thẳng $l$, với hạt nhân $K$. Khi đó $\Pi$ là mặt phẳng Desargues khi và chỉ khi mỗi nhóm $T_C$, với $C$ trên $l$, có số chiều $1$ trên $K$. Ngoài ra, giả sử $\Sigma$ là một khung trải của $V$ trên một vành chia $K_0$. Nếu các thành phần của $\Sigma$ có số chiều $1$ trên $K_0$, thì $\Pi(\Sigma)$ là mặt phẳng Desargues.
:::

::: proof
*Số chiều $1$ cho Desargues.* Giả sử mỗi $T_C$ có số chiều $1$ trên $K$. Cố định một điểm $O$ ngoài $l$. Với $\kappa \in K$, $\kappa \ne 0$, cho $h_\kappa$ biến điểm $\tau(O)$ thành $\kappa(\tau)(O)$, và cố định mỗi điểm của $l$. Theo @lem:dsrg-kernel, phần tử $\kappa$ là một song ánh của $T$, và $\kappa$ và $\kappa^{-1}$ biến $T_C$ vào $T_C$, nên $\kappa(T_C) = T_C$. Theo @eq:ndpl-coset, các điểm ngoài $l$ của đường thẳng qua $\sigma(O)$ và $C$ là các điểm $(\rho + \sigma)(O)$ với $\rho \in T_C$. Ảnh của các điểm này là các điểm $(\kappa(\rho) + \kappa(\sigma))(O)$, và đây là các điểm ngoài $l$ của đường thẳng qua $\kappa(\sigma)(O)$ và $C$. Vậy $h_\kappa$ là một phép cộng tuyến. Phép cộng tuyến này cố định $O$, và biến đường thẳng $OC$ lên chính nó, nên $h_\kappa \in \Gamma(O, l)$. Cho $\rho(O)$ và $\rho'(O)$ là hai điểm của $OC$ khác $O$ và $C$. Khi đó $\rho$ và $\rho'$ là các phần tử khác $0$ của $T_C$. Không gian này có số chiều $1$, nên $\rho' = \kappa(\rho)$ với một $\kappa \ne 0$ nào đó trong $K$, và $h_\kappa(\rho(O)) = \rho'(O)$. Vậy $\Pi$ là $(O, l)$-bắc cầu. Theo phần 1 của @thm:dsrg-coordinates, $\Pi$ đẳng cấu với một mặt phẳng $\mathbf{P}^2(D)$, và theo @thm:dsrg-desargues, $\Pi$ là mặt phẳng Desargues.

*Desargues cho số chiều $1$.* Giả sử $\Pi$ là mặt phẳng Desargues. Theo @cor:dsrg-all, $\Pi$ là $(O, l)$-bắc cầu với một điểm $O$ ngoài $l$. Cho $C \in l$, và cho $\rho, \rho' \in T_C$ khác $0$. Các điểm $\rho(O)$ và $\rho'(O)$ nằm trên đường thẳng $OC$, và không phải là $O$ và không phải là $C$. Vậy có một $\delta \in \Gamma(O, l)$ biến $\rho(O)$ thành $\rho'(O)$. Với $\sigma \in T$, đặt $\kappa(\sigma) = \delta \sigma \delta^{-1}$. Phép cộng tuyến này cố định mỗi điểm của $l$, vì $\delta$ và $\sigma$ cố định các điểm đó. Cho $\sigma \in T_{C'}$. Nếu $m$ là một đường thẳng qua $C'$, thì $\delta^{-1}(m)$ là một đường thẳng qua $\delta^{-1}(C') = C'$, nên $\sigma$ cố định đường thẳng đó, và $\kappa(\sigma)$ cố định $m$. Vậy $\kappa(\sigma) \in T_{C'}$. Ngoài ra $\kappa(\sigma \sigma') = \kappa(\sigma) \kappa(\sigma')$. Vậy $\kappa$ là một phần tử của hạt nhân. Bây giờ $\kappa(\rho)(O) = \delta \rho(O) = \rho'(O)$, vì $\delta^{-1}$ cố định $O$. Theo @lem:dsrg-translations, $\kappa(\rho) = \rho'$. Vậy $T_C = K \rho$ có số chiều $1$.

*Khẳng định cuối.* Theo phần 1 của @thm:ndpl-spread, mỗi $\lambda \in K_0$ cho một phần tử của hạt nhân $K$, và ta đồng nhất $T$ với $V$. Cho $S = K_0 s$ là một thành phần. Khi đó $K_0 s \subseteq K s \subseteq S$, nên $S = K s$ có số chiều $1$ trên $K$.
:::

Số chiều trên một vành chia nhỏ hơn không quyết định điều gì. Trong khung trải của @fig:ndpl-spread, các thành phần có số chiều $2$ trên $\mathbb{F}_2$. Nhưng các thành phần này là các đường thẳng qua $0$ của $\mathbb{F}_4^2$, nên hạt nhân chứa các ánh xạ $v \mapsto \omega v$, các thành phần có số chiều $1$ trên $\mathbb{F}_4$, và mặt phẳng cấp $4$ là mặt phẳng Desargues.

Với gần trường cấp $9$, toàn bộ hạt nhân là $\mathbb{F}_3$, và các thành phần $S_m$ có $9$ phần tử, nên có số chiều $2$ trên hạt nhân. Theo @prop:ndpl-kernel, mặt phẳng của Mục 6.1 không phải là mặt phẳng Desargues. Đây là chứng minh thứ ba cho sự kiện này.

::: check chk:ndpl-spreads
1. Trong mặt phẳng của @fig:ndpl-spread, tìm đường thẳng qua $2$ song song với đường thẳng $\{1, 6, 8, 15\}$. Đường thẳng nào đi qua $3$ và $12$?
2. Giả sử $V = S \oplus S'$ và $V = S \cup S'$. Chứng minh rằng $S = 0$ hoặc $S' = 0$. Vì sao @thm:ndpl-spread đòi hỏi ba thành phần?
3. Trong gần trường cấp chín, tìm $x$ và $y$ với $(x + y) \circ i \ne x \circ i + y \circ i$.
:::
