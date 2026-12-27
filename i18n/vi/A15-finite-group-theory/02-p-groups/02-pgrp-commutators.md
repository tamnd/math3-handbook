---
title: "Hoán tử"
source: content/A15-finite-group-theory/02-p-groups/02-pgrp-commutators.md
source_hash: "ae33f0c9"
translator: agent
reviewed_by: ""
---

Trong một nhóm, hai tích $xy$ và $yx$ có thể khác nhau. Hoán tử $[x, y] = xyx^{-1}y^{-1}$ là sự khác nhau đó, vì $xy = [x, y]\,yx$. Trong một $p$-nhóm, sự khác nhau này nhỏ theo một nghĩa chính xác: một hoán tử nằm thấp hơn một tầng so với hai phần tử tạo nên nó. Để dùng điều này, ta cần các quy tắc tính toán với hoán tử.

## Các quy tắc

::: lemma lem:pgrp-commutator-rules (Tích trong một hoán tử) {lean="none: một phép tính trong một nhóm bất kỳ"}
Với mọi phần tử $x, y, z$ của một nhóm, các đồng nhất thức sau đúng.
$$
[y, x] = [x, y]^{-1}, \qquad [xy, z] = x[y, z]x^{-1} \cdot [x, z], \qquad [x, yz] = [x, y] \cdot y[x, z]y^{-1} .
$$
:::

::: proof
Đồng nhất thức thứ nhất là rõ ràng. Với đồng nhất thức thứ hai, hãy viết vế phải ra:
$$
x\,(yzy^{-1}z^{-1})\,x^{-1} \cdot xzx^{-1}z^{-1} = xyzy^{-1}x^{-1}z^{-1} = [xy, z] .
$$
Đồng nhất thức thứ ba suy ra từ hai đồng nhất thức đầu, hoặc từ cùng một phép tính như trên.
:::

Vậy hoán tử gần như là một ánh xạ song tuyến tính. Chỉ có các phép liên hợp bởi $x$ và $y$ gây nhiễu, và chúng biến mất khi ta tính modulo một nhóm con nhỏ hơn. Đồng nhất thức tiếp theo giữ vai trò mà đồng nhất thức Jacobi giữ đối với các ma trận với $AB - BA$. Nó mang tên P. Hall và Witt.

::: lemma lem:pgrp-hall-witt (Đồng nhất thức Hall-Witt) {lean="none: một phép tính trong một nhóm bất kỳ, mà tactic group của Mathlib làm được"}
Với mọi phần tử $x, y, z$ của một nhóm
$$
x\,[y, [x^{-1}, z]]\,x^{-1} \cdot z\,[x, [z^{-1}, y]]\,z^{-1} \cdot y\,[z, [y^{-1}, x]]\,y^{-1} = 1 .
$$
:::

::: proof
Kế hoạch là viết mỗi nhân tử trong ba nhân tử thành một thương $uv^{-1}$, sao cho $v$ của một nhân tử là $u$ của nhân tử tiếp theo. Đặt $f(x, y, z) = xyx^{-1}zx$. Với $[x^{-1}, z] = x^{-1}zxz^{-1}$, nhân tử thứ nhất là
$$
x \cdot y\,(x^{-1}zxz^{-1})\,y^{-1}\,(zx^{-1}z^{-1}x) \cdot x^{-1} = (xyx^{-1}zx)\,(z^{-1}y^{-1}zx^{-1}z^{-1}) = f(x, y, z)\, f(z, x, y)^{-1} .
$$
Ở bước cuối, hãy lấy nghịch đảo của $f(z, x, y) = zxz^{-1}yz$. Ta được nhân tử thứ hai từ nhân tử thứ nhất khi thay $x, y, z$ bằng $z, x, y$. Vậy nó là $f(z, x, y)\,f(y, z, x)^{-1}$. Tương tự, nhân tử thứ ba là $f(y, z, x)\,f(x, y, z)^{-1}$. Tích của cả ba là 1.
:::

## Hoán tử của các nhóm con

Với các nhóm con $H$ và $K$, gọi $[H, K]$ là nhóm con được sinh bởi mọi $[h, k]$ với $h \in H$ và $k \in K$. Theo quy tắc thứ nhất, $[H, K] = [K, H]$. Nếu $H$ và $K$ chuẩn tắc trong $G$, thì $[H, K]$ cũng vậy, vì một liên hợp của $[h, k]$ là hoán tử của các liên hợp.

::: lemma lem:pgrp-three-subgroups (Bổ đề ba nhóm con) {lean="none: Mathlib có một phiên bản với các hoán tử tầm thường, và liên kết chưa được tạo"}
Cho $A, B, C$ là các nhóm con của $G$, và cho $N \trianglelefteq G$. Nếu hai trong ba nhóm $[A, [B, C]]$, $[B, [C, A]]$, $[C, [A, B]]$ nằm trong $N$, thì nhóm thứ ba cũng nằm trong $N$.
:::

Đây là **bổ đề ba nhóm con**. Ba nhóm này nhận được từ nhau bằng cách đổi chỗ vòng quanh $A$, $B$ và $C$, nên chỉ cần xét một trường hợp.

::: proof
Giả sử hai nhóm đầu nằm trong $N$. Lấy $x \in B$, $y \in A$ và $z \in C$ trong @lem:pgrp-hall-witt. Thừa số thứ nhất là một liên hợp của một phần tử của $[A, [B, C]]$, và nhân tử thứ hai là một liên hợp của một phần tử của $[B, [C, A]]$. Cả hai nằm trong $N$. Vậy nhân tử thứ ba nằm trong $N$, và do đó $[z, [y^{-1}, x]] \in N$.

Điều này nói rằng lớp của $z$ trong $G/N$ giao hoán với lớp của $[y^{-1}, x]$. Các phần tử $[y^{-1}, x]$ với $y \in A$ và $x \in B$ sinh ra $[A, B]$. Vậy lớp của $z$ giao hoán với lớp của mọi phần tử của $[A, B]$, và $[C, [A, B]] \le N$.
:::

Bước cuối cùng là lý do vì sao bổ đề nói về các nhóm con. Đồng nhất thức chỉ cho các hoán tử với một phần tử sinh, và tâm hóa tử của một phần tử làm nốt phần còn lại.

Nhắc lại [[lower central series|dãy tâm dưới]] của A3: $\gamma_1(G) = G$ và $\gamma_{i+1}(G) = [G, \gamma_i(G)]$. Một nhóm là lũy linh có lớp $c$ nếu $\gamma_{c+1}(G) = 1$ và $\gamma_c(G) \ne 1$. Ta viết $\gamma_i$ khi đã rõ đang nói về nhóm nào.

::: theorem thm:pgrp-lower-central (Hoán tử trong dãy tâm dưới) {lean="none: không có trong Mathlib ở dạng này"}
Với mỗi nhóm $G$ và mọi $i, j \ge 1$, ta có $[\gamma_i(G), \gamma_j(G)] \le \gamma_{i+j}(G)$.
:::

::: proof
Ta quy nạp theo $i$, cho mọi $j$ cùng một lúc. Với $i = 1$, đây là định nghĩa của $\gamma_{j+1}$. Giả sử khẳng định đúng với $i$. Ta muốn chứng minh rằng $[\gamma_j, \gamma_{i+1}] = [\gamma_j, [G, \gamma_i]]$ nằm trong $N = \gamma_{i+j+1}$. Theo @lem:pgrp-three-subgroups, chỉ cần xét hai nhóm còn lại. Theo giả thiết quy nạp
$$
[G, [\gamma_i, \gamma_j]] \le [G, \gamma_{i+j}] = \gamma_{i+j+1}, \qquad [\gamma_i, [\gamma_j, G]] = [\gamma_i, \gamma_{j+1}] \le \gamma_{i+j+1} .
$$
:::

::: example ex:pgrp-derived-length (Dãy dẫn xuất ngắn hơn nhiều)
Đặt $G^{(0)} = G$ và $G^{(k+1)} = [G^{(k)}, G^{(k)}]$. Định lý cho $G^{(k)} \le \gamma_{2^k}$ bằng quy nạp: nếu điều này đúng với $k$, thì $G^{(k+1)} \le [\gamma_{2^k}, \gamma_{2^k}] \le \gamma_{2^{k+1}}$. Vậy một nhóm có lớp $c < 2^k$ có $G^{(k)} = 1$. Một nhóm mà nhóm con hoán tử không abel thì có lớp ít nhất là 4. Nhóm tam giác đơn vị $U_5(\mathbb{F}_2)$ cấp $2^{10}$ là một nhóm như thế. Theo @exr:pgrp-unitriangular, lớp của nó là 4.
:::

Ta cũng cần biết các bước của dãy có thể lớn đến đâu. Các quy tắc cho thấy hoán tử trở thành song tuyến tính trên các thương của dãy.

::: lemma lem:pgrp-lower-factors (Các phần tử sinh của các thương trong dãy tâm dưới) {lean="none: không có trong Mathlib"}
Ánh xạ $(x\gamma_2, y\gamma_{i+1}) \mapsto [x, y]\gamma_{i+2}$ xác định tốt trên $G/\gamma_2 \times \gamma_i/\gamma_{i+1}$ và cộng tính theo cả hai biến. Các giá trị của nó sinh ra $\gamma_{i+1}/\gamma_{i+2}$. Nói riêng, nếu $G$ được sinh bởi $x$ và $y$, thì $\gamma_2/\gamma_3$ được sinh bởi lớp của $[x, y]$.
:::

::: proof
Cho $x, x' \in G$ và $y, y' \in \gamma_i$. Theo @lem:pgrp-commutator-rules, $[xx', y] = x[x', y]x^{-1}[x, y]$. Phần tử $[x', y]$ nằm trong $\gamma_{i+1}$, và một phép liên hợp chỉ thay đổi nó bởi một nhân tử trong $\gamma_{i+2}$. Vậy $[xx', y]$ và $[x, y][x', y]$ có cùng một lớp. Tương tự, $[x, yy']$ và $[x, y][x, y']$ có cùng một lớp. Nếu $x' \in \gamma_2$, thì $[x', y] \in [\gamma_2, \gamma_i] \le \gamma_{i+2}$ theo @thm:pgrp-lower-central. Nếu $y' \in \gamma_{i+1}$, thì $[x, y'] \in \gamma_{i+2}$. Vậy ánh xạ xác định tốt. Theo định nghĩa, các hoán tử $[x, y]$ sinh ra $\gamma_{i+1}$.

Nếu $x$ và $y$ sinh ra $G$, thì $\gamma_2/\gamma_3$ được sinh bởi các lớp của $[x, x] = 1$, $[y, y] = 1$, $[x, y]$ và $[y, x] = [x, y]^{-1}$.
:::

Kết luận này mạnh hơn vẻ ngoài của nó. Nhóm con hoán tử của một nhóm có hai phần tử sinh có thể cần nhiều phần tử sinh, nhưng thương đầu tiên $\gamma_2/\gamma_3$ của nó luôn là cyclic.

## Các nhóm có lớp hai

Nếu $G' \le Z(G)$, thì các phép liên hợp trong các quy tắc không làm thay đổi gì. Khi đó $[x, y]$ cộng tính theo cả hai biến, và các lũy thừa dễ tính.

::: proposition prop:pgrp-class-two (Lũy thừa trong lớp hai) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm với $G' \le Z(G)$. Với mọi $x, y \in G$ và mọi $n, m \ge 0$
$$
[x^m, y^n] = [x, y]^{mn}, \qquad (xy)^n = x^ny^n\,[y, x]^{n(n-1)/2} .
$$
:::

::: proof
Công thức thứ nhất suy ra từ @lem:pgrp-commutator-rules, vì mọi hoán tử đều nằm trong tâm. Công thức thứ hai là rõ ràng với $n = 0$. Đặt $c = [y, x]$, một phần tử nằm trong tâm. Khi đó $y^nx = [y^n, x]\,xy^n = c^n\,xy^n$. Nếu công thức đúng với $n$, thì
$$
(xy)^{n+1} = x^ny^n c^{n(n-1)/2}\,xy = x^n (y^nx)\,y\,c^{n(n-1)/2} = x^{n+1}y^{n+1}\,c^{n(n-1)/2 + n} ,
$$
và $n(n-1)/2 + n = (n+1)n/2$.
:::

Số mũ $n(n-1)/2$ tạo ra sự khác nhau giữa $p = 2$ và $p$ lẻ. Với $p$ lẻ, số $p(p-1)/2$ là một bội của $p$. Với $p = 2$, nó bằng 1.

::: example ex:pgrp-odd-and-two (Ánh xạ lũy thừa bậc p)
Cho $p$ lẻ và cho $P$ có lớp 2 với $[x, y]^p = 1$ với mọi $x, y$. Khi đó $(xy)^p = x^py^p$, nên $x \mapsto x^p$ là một đồng cấu. Điều này sai với $p = 2$. Trong $D_4$, hai phép phản xạ $\sigma$ và $\sigma'$ có $\sigma^2 = \sigma'^2 = 1$. Nếu trục của chúng cắt nhau theo góc 45 độ, thì tích của chúng là một phép quay góc 90 độ, và $(\sigma\sigma')^2 = [\sigma', \sigma]$ khác 1.
:::

Với lớp lớn hơn, có một công thức với nhiều hạng tử hơn. P. Hall đã chứng minh rằng
$$
(xy)^n = x^n y^n c_2^{\binom n2} c_3^{\binom n3} \cdots c_n^{\binom nn} \qquad \text{với } c_i \in \gamma_i(\langle x, y \rangle)
$$
[@hall1934]. Một $p$-nhóm được gọi là *chính quy* nếu với mọi $x, y$, phần tử $(xy)^p$ bằng $x^py^p$ nhân với một tích của các lũy thừa bậc $p$ của các phần tử thuộc nhóm con hoán tử của $\langle x, y \rangle$. Mỗi $p$-nhóm có lớp nhỏ hơn $p$ là chính quy, vì khi đó $p$ chia hết mọi hệ số nhị thức xuất hiện. Ta phát biểu cả hai sự kiện mà không chứng minh, và không dùng chúng ở đâu cả. Về hai sự kiện này, xem [@huppert1967, Chapter III].

::: check chk:pgrp-commutators
1. Viết $[xy, z]$ với $x = y$ thành tích của $[x, z]$ và một liên hợp. $[x^2, z]$ là gì nếu $[x, z]$ giao hoán với $x$?
2. Cho $H$ là một nhóm con của $G$ với $[H, G] \le Z(G)$. Chứng minh rằng $[G', H] = 1$.
3. Cho $x$ và $y$ là các phần tử của một nhóm có lớp 2 với $x^4 = y^4 = 1$ và $[x, y]^2 = 1$. Cấp lớn nhất có thể của $xy$ là bao nhiêu?
:::
