---
title: "Khi không có ánh xạ mômen"
source: content/G16-symplectic-geometry/05-moment-maps/07-momt-obstruction.md
source_hash: "5654a0d6"
translator: agent
reviewed_by: ""
---

Hai điều có thể gây trở ngại. Các dạng $\omega(\xi_M, \cdot)$ có thể không khớp, và khi đó không có ánh xạ mômen. Hoặc có một ánh xạ mômen, nhưng không cách chọn các hằng số nào làm cho nó đẳng biến. Các phép tịnh tiến cho thấy cả hai.

## Không có ánh xạ mômen

::: example ex:momt-torus-translations (Các phép tịnh tiến của mặt xuyến)
Cho nhóm $T^2$ tác động lên $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ với $\omega = dx \wedge dy$ bởi các phép tịnh tiến. Tác động này là symplectic. Với $\xi = (a, b)$, trường là $a\,\partial_x + b\,\partial_y$, và $\omega(\xi_M, \cdot) = a\,dy - b\,dx$. Với $\xi \ne 0$ dạng này không khớp, vì tích phân của nó trên một trong hai đường tròn tọa độ khác $0$. Vậy không có ánh xạ mômen, ngay cả với một đường tròn trong $T^2$.
:::

Cũng có một lý do không cần đến tích phân. Trên một đa tạp đóng, mỗi hàm có một điểm cực đại, và ở đó trường Hamilton của nó là $0$. Vậy một tác động của đường tròn có ánh xạ mômen trên một đa tạp đóng có một điểm bất động, còn một phép tịnh tiến của mặt xuyến bởi một đường tròn thì không có điểm bất động nào. Có một điểm bất động có phải cũng là đủ không? Ta phát biểu hai kết quả mà không chứng minh. Một tác động của đường tròn trên một đa tạp Kähler đóng liên thông, giữ nguyên cấu trúc phức và dạng symplectic, có một ánh xạ mômen khi và chỉ khi nó có một điểm bất động [@frankel1959]. McDuff đã chứng tỏ rằng điều này vẫn đúng cho mọi đa tạp symplectic đóng liên thông có số chiều $4$, và bà đã đưa ra một phản ví dụ trong số chiều $6$ [@mcduff1988].

## Không có ánh xạ mômen đẳng biến

Cho $\mu$ là một ánh xạ mômen của một tác động của $G$ lên một đa tạp liên thông $M$. Ta đo sai lệch bằng
$$ c(\xi, \zeta) = \{\mu_\xi, \mu_\zeta\} - \mu_{[\xi, \zeta]} , \qquad \xi, \zeta \in \mathfrak{g} . $$ {#eq:momt-cocycle}

::: lemma lem:momt-cocycle (Sai lệch là một hằng số) {lean="none: Mathlib has no moment maps"}
Hàm $c(\xi, \zeta)$ không đổi trên $M$. Dạng $c$ trên $\mathfrak{g}$ là song tuyến tính và phản đối xứng, và
$$ c([\xi, \zeta], \chi) + c([\zeta, \chi], \xi) + c([\chi, \xi], \zeta) = 0 . $$ {#eq:momt-cocycle-rule}
Nếu $G$ liên thông, thì tác động có một ánh xạ mômen đẳng biến khi và chỉ khi có một $\eta \in \mathfrak{g}^*$ với $c(\xi, \zeta) = \eta([\xi, \zeta])$ với mọi $\xi, \zeta$.
:::

::: proof
Trường Hamilton của $\{\mu_\xi, \mu_\zeta\}$ là $-[\xi_M, \zeta_M]$ (@prop:hflw-bracket-rules). Theo @lem:momt-fields, đây là $[\xi, \zeta]_M$, trường của $\mu_{[\xi, \zeta]}$. Vậy hiệu của hai hàm có vi phân $0$. Một hằng số không làm thay đổi một móc Poisson. Vậy $c([\xi, \zeta], \chi) = \{\{\mu_\xi, \mu_\zeta\}, \mu_\chi\} - \mu_{[[\xi, \zeta], \chi]}$, và tổng trên ba hoán vị vòng quanh là $0$ theo hai đồng nhất thức Jacobi. Ánh xạ mômen $\mu + \eta$ có sai lệch $c(\xi, \zeta) - \eta([\xi, \zeta])$. Theo @prop:momt-poisson-map, nó đẳng biến khi và chỉ khi sai lệch này là $0$ với mọi $\xi, \zeta$.
:::

Một dạng phản đối xứng $c$ trên $\mathfrak{g}$ với @eq:momt-cocycle-rule được gọi là một *đối chu trình* của đại số Lie.

::: proposition prop:momt-heisenberg (Các phép tịnh tiến của $\mathbb{R}^{2n}$) {lean="none: Mathlib has no moment maps"}
Nhóm $\mathbb{R}^{2n}$, $n \ge 1$, tác động lên $(\mathbb{R}^{2n}, \omega_0)$ bởi các phép tịnh tiến $z \mapsto z + a$. Tác động này có ánh xạ mômen $\mu_a(z) = \omega_0(a, z)$ với sai lệch $c = \omega_0$. Không ánh xạ mômen nào của tác động này là đẳng biến.
:::

::: proof
Trường của $a$ là trường hằng $a$, và $d\mu_a = \omega_0(a, \cdot)$. Vậy $\{\mu_a, \mu_b\} = \omega_0(a, b)$, và móc của đại số Lie $\mathbb{R}^{2n}$ là $0$. Vậy $c = \omega_0 \ne 0$, nhưng $\eta([a, b]) = 0$ với mỗi $\eta$. Theo @lem:momt-cocycle, không có ánh xạ mômen đẳng biến.
:::

Với $n = 1$ và các tọa độ $q, p$, sai lệch là hệ thức $\{q, p\} = 1$. Các phép tịnh tiến giao hoán, nhưng các hàm Hamilton của chúng thì không.

## Một nhóm lớn hơn

Các phép nâng $T_a$ của @ex:hflw-translations giữ lại sai lệch. Trên $\mathbb{R}^{2n} \times \mathbb{R}$, xét phép nhân
$$ (a, s)(b, t) = \bigl( a + b,\; s + t + \tfrac12\omega_0(a, b) \bigr) . $$ {#eq:momt-heisenberg-product}
Nó có tính kết hợp, phần tử đơn vị là $(0, 0)$, và nghịch đảo của $(a, s)$ là $(-a, -s)$. Nhóm Lie có số chiều $2n + 1$ này được gọi là *nhóm Heisenberg*, và ta viết $\mathcal{H}$ cho nó. Phép nâng $T_a$ là phép nhân bên trái với $(a, 0)$. Hoán tử của $(a, s)$ và $(b, t)$ là $(0, \omega_0(a, b))$. Vậy móc của đại số Lie $\mathbb{R}^{2n} \times \mathbb{R}$ là
$$ [(a, s), (b, t)] = \bigl( 0, \omega_0(a, b) \bigr) . $$ {#eq:momt-heisenberg-bracket}

@fig:momt-translations cho thấy hoán tử với $n = 1$. Các góc của đường đi trong nhóm là các tích riêng phần của $(a, 0)(b, 0)(-a, 0)(-b, 0)$. Trong mặt phẳng, đường đi dọc theo $a$, $b$, $-a$ và $-b$ là khép kín. Trong nhóm, nó kết thúc ở một độ cao khác, và độ chênh là diện tích của hình vuông.

::: figure fig:momt-translations {fig=g16-momt-translations width=0.95}
(a) Bốn phép tịnh tiến theo $a$, $b$, $-a$ và $-b$ đưa một điểm của mặt phẳng trở về điểm đầu của nó. (b) Cũng các bước đó trong nhóm Heisenberg, dưới dạng các phép nhân với $(a, 0)$, $(b, 0)$, $(-a, 0)$ và $(-b, 0)$ từ bên phải. Điểm cuối nằm ở phía trên điểm đầu, và độ cao là diện tích của hình vuông.
:::

::: example ex:momt-heisenberg-action (Một ánh xạ mômen đẳng biến)
Cho $\mathcal{H}$ tác động lên $\mathbb{R}^{2n}$ bởi $(a, s) \cdot z = z + a$. Các phần tử $(0, s)$ tác động như ánh xạ đồng nhất. Ánh xạ
$$ \mu_{(a, s)}(z) = \omega_0(a, z) + s $$ {#eq:momt-heisenberg-map}
là một ánh xạ mômen, vì hằng số $s$ có trường $0$. Bây giờ $\{\mu_{(a, s)}, \mu_{(b, t)}\} = \omega_0(a, b) = \mu_{[(a, s), (b, t)]}$. Vậy nó đẳng biến theo @prop:momt-poisson-map, vì $\mathcal{H}$ liên thông. Phần $(0, s)$ không dời điểm nào, nhưng thành phần tương ứng của ánh xạ mômen là hằng số $s$ chứ không phải $0$. Ánh xạ $\mu$ đơn ánh, và $\mathcal{H}$ tác động bắc cầu. Vậy $(\mathbb{R}^{2n}, \omega_0)$ là một quỹ đạo đối phụ hợp của $\mathcal{H}$, theo @thm:momt-homogeneous.
:::

Cũng bước này dùng được cho mỗi đối chu trình. Trên $\mathfrak{g} \times \mathbb{R}$, móc $[(\xi, s), (\zeta, t)] = ([\xi, \zeta], c(\xi, \zeta))$ thỏa mãn đồng nhất thức Jacobi theo @eq:momt-cocycle-rule, và $\mu_\xi + s$ tôn trọng các móc. Trong cơ học lượng tử, các toán tử vị trí và động lượng thỏa mãn cùng một hệ thức như $\mathcal{H}$, với một hằng số trong tâm.

::: check chk:momt-obstruction
1. Cho $\mathbb{R}$ tác động lên $T^2$ bởi $t \cdot (x, y) = (x + t, y)$. Có một ánh xạ mômen không, nếu ta thay mặt xuyến bằng mặt trụ $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$?
2. Nhóm con các phép tịnh tiến theo các vectơ của một không gian con Lagrange tác động lên $\mathbb{R}^{2n}$. Có một ánh xạ mômen đẳng biến không?
:::
