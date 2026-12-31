---
title: "Tích chéo"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/03-divr-crossed-product.md
source_hash: "c0ea0243"
translator: agent
reviewed_by: ""
---

Từ một trường $K$, một nhóm hữu hạn $G$ các tự đẳng cấu và một hàm $c$ trên các cặp phần tử của $G$, ta dựng một đại số. Đại số này là đại số đơn tâm trên trường cố định, và mỗi đại số như vậy mà có một trường con thích hợp đều xuất hiện theo cách này.

## Hệ nhân tử và phép nhân

Trong mục này, $K$ là một trường, $G$ là một nhóm hữu hạn các tự đẳng cấu của $K$ với $n = \lvert G \rvert$, và $F = K^G$. Vậy $[K : F] = n$ theo @thm:divr-artin.

::: definition def:divr-crossed-product (Hệ nhân tử và tích chéo) {lean="none: Mathlib has group cohomology but no crossed product algebra (K, G, c) of a field"}
Một *hệ nhân tử* cho $G$ là một hàm $c : G \times G \to K^\times$ với
$$ c(\sigma, \tau) \, c(\sigma\tau, \rho) = \sigma\bigl(c(\tau, \rho)\bigr) \, c(\sigma, \tau\rho) \qquad \text{với mọi } \sigma, \tau, \rho \in G . $$ {#eq:divr-cocycle}
*Tích chéo* $(K, G, c)$ là không gian vectơ trên $K$ có một cơ sở $u_\sigma$, mỗi $\sigma \in G$ cho một phần tử, với phép nhân
$$ (a \, u_\sigma)(b \, u_\tau) = a \, \sigma(b) \, c(\sigma, \tau) \, u_{\sigma\tau} \qquad (a, b \in K) , $$ {#eq:divr-crossed-rule}
được mở rộng cho các tổng nhờ luật phân phối.
:::

Đây là quy ước của A6, @eq:csa-cocycle: $G$ tác động lên $K$ từ bên trái, $u_\sigma a = \sigma(a) u_\sigma$, và $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$. @fig:divr-crossed cho thấy các tích của các phần tử cơ sở với một nhóm cấp $3$.

::: figure fig:divr-crossed {fig=a18-divr-crossed width=0.75}
Các tích $u_\sigma u_\tau = c(\sigma, \tau) \, u_{\sigma\tau}$ với $G = \{1, \sigma, \sigma^2\}$. Hàng cho nhân tử bên trái, và cột cho nhân tử bên phải. Để đưa $a \in K$ qua $u_\sigma$, hãy thay $a$ bằng $\sigma(a)$.
:::

::: lemma lem:divr-associative (Tính kết hợp) {lean="none: Mathlib has no crossed product algebras"}
Phép nhân @eq:divr-crossed-rule có tính kết hợp khi và chỉ khi $c$ thỏa @eq:divr-cocycle.
:::

::: proof
Phép nhân có tính cộng theo từng nhân tử, nên nó có tính kết hợp khi và chỉ khi nó có tính kết hợp trên các phần tử $a u_\sigma$, $b u_\tau$, $d u_\rho$. Dùng @eq:divr-crossed-rule hai lần, ta được
$$ \bigl( (a u_\sigma)(b u_\tau) \bigr)(d u_\rho) = a \, \sigma(b) \, c(\sigma, \tau) \, (\sigma\tau)(d) \, c(\sigma\tau, \rho) \, u_{\sigma\tau\rho} , $$
$$ (a u_\sigma) \bigl( (b u_\tau)(d u_\rho) \bigr) = a \, \sigma(b) \, (\sigma\tau)(d) \, \sigma\bigl(c(\tau, \rho)\bigr) \, c(\sigma, \tau\rho) \, u_{\sigma\tau\rho} , $$
vì $\sigma(b \, \tau(d) \, c(\tau, \rho)) = \sigma(b) \, (\sigma\tau)(d) \, \sigma(c(\tau, \rho))$. Nếu @eq:divr-cocycle đúng, thì hai vế phải bằng nhau. Ngược lại, nếu phép nhân có tính kết hợp, thì $a = b = d = 1$ cho @eq:divr-cocycle.
:::

## Phần tử đơn vị và trường nằm bên trong

Cho $c$ là một hệ nhân tử. Ta đặt $\sigma = \tau = 1$ trong @eq:divr-cocycle. Ta được $c(1, 1) \, c(1, \rho) = c(1, \rho) \, c(1, \rho)$, nên
$$ c(1, \rho) = c(1, 1) \qquad \text{với mọi } \rho . $$
Ta đặt $\tau = \rho = 1$. Ta được $c(\sigma, 1) \, c(\sigma, 1) = \sigma(c(1, 1)) \, c(\sigma, 1)$, nên
$$ c(\sigma, 1) = \sigma\bigl(c(1, 1)\bigr) \qquad \text{với mọi } \sigma . $$ {#eq:divr-c-one}
Cho $e = c(1, 1)^{-1} u_1$. Theo @eq:divr-crossed-rule và @eq:divr-c-one,
$$ e \, (b u_\tau) = c(1, 1)^{-1} \, b \, c(1, \tau) \, u_\tau = b u_\tau , \qquad (b u_\tau) \, e = b \, \tau\bigl(c(1, 1)\bigr)^{-1} c(\tau, 1) \, u_\tau = b u_\tau . $$
Vậy $e$ là phần tử đơn vị của $(K, G, c)$. Ánh xạ $a \mapsto a e$ là một đồng cấu vành đơn ánh từ $K$, vì $(a e)(b e) = a b e$. Ta viết $a$ thay cho $a e$, để $K \subseteq (K, G, c)$ và $u_1 = c(1, 1)$. Cách viết này phù hợp với cấu trúc $K$-không gian, vì $(a e)(b u_\tau) = a b u_\tau$. Ngoài ra, $u_\sigma (a e) = \sigma(a) \, \sigma(c(1, 1))^{-1} c(\sigma, 1) \, u_\sigma = \sigma(a) u_\sigma$ theo @eq:divr-c-one. Vậy trong $(K, G, c)$, ta có
$$ u_\sigma \, a = \sigma(a) \, u_\sigma \quad (a \in K) , \qquad u_\sigma u_\tau = c(\sigma, \tau) \, u_{\sigma\tau} . $$ {#eq:divr-crossed-rules}
Với $f \in F$, ta có $\sigma(f) = f$, nên $f$ giao hoán với mỗi $u_\sigma$ và với $K$. Do đó $(K, G, c)$ là một đại số trên $F$. Hệ nhân tử được gọi là *chuẩn hóa* khi $c(1, 1) = 1$. Khi đó $u_1 = 1$.

## Định lý chính

::: theorem thm:divr-crossed-product (Tích chéo là đại số đơn tâm) {lean="none: Mathlib has no crossed product algebras"}
Cho $c$ là một hệ nhân tử cho $G$, và cho $A = (K, G, c)$. Khi đó $A$ là một đại số đơn tâm trên $F$ có số chiều $n^2$, và $C_A(K) = K$.
:::

::: proof
Kế hoạch của chứng minh có bốn bước.

1. *Số chiều.* $A$ có số chiều $n$ trên $K$, và $[K : F] = n$ theo @thm:divr-artin. Theo công thức tháp (A2, @thm:fld-tower), $\dim_F A = n^2$.
2. *Tâm hóa tử của $K$.* Cho $x = \sum_\sigma x_\sigma u_\sigma$ giao hoán với mọi $a \in K$. Theo @eq:divr-crossed-rules, $x a = \sum_\sigma x_\sigma \sigma(a) u_\sigma$ và $a x = \sum_\sigma a x_\sigma u_\sigma$. Vậy $x_\sigma (\sigma(a) - a) = 0$ với mọi $a$ và mọi $\sigma$. Với $\sigma \neq 1$, có một $a$ nào đó với $\sigma(a) \neq a$, nên $x_\sigma = 0$. Do đó $x = x_1 u_1 \in K$. Vì $K$ giao hoán, $C_A(K) = K$.
3. *Tâm.* Mỗi $u_\sigma$ là một phần tử khả nghịch: $u_\sigma u_{\sigma^{-1}} = c(\sigma, \sigma^{-1}) u_1$ và $u_{\sigma^{-1}} u_\sigma = c(\sigma^{-1}, \sigma) u_1$ là các phần tử khác không của $K$, nên $u_\sigma$ có một nghịch đảo phải và một nghịch đảo trái, và hai nghịch đảo này bằng nhau. Cho $z$ là một phần tử tâm. Theo bước 2, $z \in K$. Khi đó $\sigma(z) u_\sigma = u_\sigma z = z u_\sigma$, nên $\sigma(z) = z$ với mọi $\sigma$, và $z \in F$. Ngược lại, $F$ nằm trong tâm. Vậy tâm của $A$ là $F$.
4. *Tính đơn.* Cho $I \neq 0$ là một iđêan hai phía của $A$. Ta lấy $x = \sum_\sigma x_\sigma u_\sigma$ trong $I$, $x \neq 0$, có ít hệ số khác không nhất, và lấy $\sigma_0$ với $x_{\sigma_0} \neq 0$. Với $a \in K$, phần tử
$$ y = \sigma_0(a) \, x - x \, a = \sum_\sigma x_\sigma \bigl( \sigma_0(a) - \sigma(a) \bigr) u_\sigma $$
nằm trong $I$. Hệ số của $y$ tại $\sigma_0$ bằng $0$, nên $y$ có ít hệ số khác không hơn $x$, và $y = 0$. Nếu $x_\sigma \neq 0$ với một $\sigma \neq \sigma_0$ nào đó, thì $\sigma(a) = \sigma_0(a)$ với mọi $a$, điều này sai. Vậy $x = x_{\sigma_0} u_{\sigma_0}$, một tích của hai phần tử khả nghịch theo bước 3. Do đó $1 \in I$ và $I = A$. Vì $A \neq 0$, nên $A$ là đại số đơn.
:::

Theo A6, @prop:csa-maximal-subfield, đẳng thức $C_A(K) = K$ nói rằng $K$ là một trường con tối đại bậc $n$ của $A$. Trường hợp $G = \{1\}$ là $A = K = F$, và $n = 1$.

## Chiều ngược lại

::: proposition prop:divr-crossed-converse (Đại số có một trường con tối đại) {lean="none: Mathlib has no crossed product algebras and no Skolem-Noether theorem"}
Cho $A$ là một đại số đơn tâm trên một trường $F$ với $\dim_F A = n^2$. Cho $K$ là một trường con của $A$ với $F \subseteq K$ và $[K : F] = n$, và cho $G$ là một nhóm gồm $n$ tự đẳng cấu của $K$ có trường cố định $F$. Khi đó có các phần tử khả nghịch $u_\sigma \in A$, $\sigma \in G$, với $u_1 = 1$ và $u_\sigma a u_\sigma^{-1} = \sigma(a)$ với mọi $a \in K$. Với mỗi cách chọn như vậy, $c(\sigma, \tau) = u_\sigma u_\tau u_{\sigma\tau}^{-1}$ là một hệ nhân tử có giá trị trong $K^\times$, và $A \cong (K, G, c)$.
:::

::: proof
Cho $\sigma \in G$. Phép nhúng $K \to A$ và ánh xạ $a \mapsto \sigma(a)$ từ $K$ vào $A$ là các đồng cấu $F$-đại số, vì $\sigma$ giữ cố định $F$. Trường $K$ là đại số đơn và hữu hạn chiều trên $F$. Theo định lý Skolem-Noether (A6, @thm:csa-skolem-noether), có một phần tử khả nghịch $u_\sigma$ với $\sigma(a) = u_\sigma a u_\sigma^{-1}$ với mọi $a \in K$, và ta có thể lấy $u_1 = 1$.

Cho $w = u_\sigma u_\tau u_{\sigma\tau}^{-1}$. Với $a \in K$, ta có $u_{\sigma\tau}^{-1} a u_{\sigma\tau} = (\sigma\tau)^{-1}(a)$, nên
$$ w a w^{-1} = u_\sigma u_\tau \, (\sigma\tau)^{-1}(a) \, u_\tau^{-1} u_\sigma^{-1} = u_\sigma \, \sigma^{-1}(a) \, u_\sigma^{-1} = a . $$
Vậy $w \in C_A(K)$. Vì $[K : F] = n$ và $A$ có bậc $n$, A6, @prop:csa-maximal-subfield cho $C_A(K) = K$. Vậy $c(\sigma, \tau) = w$ là một phần tử khả nghịch của $K$, và $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$.

Các $u_\sigma$ độc lập tuyến tính trên $K$, trong đó $K$ tác động bằng phép nhân bên trái. Thật vậy, nếu không, ta lấy một hệ thức $\sum_\sigma a_\sigma u_\sigma = 0$ có ít hệ số $a_\sigma$ khác không nhất, với $a_{\sigma_0} \neq 0$. Với $b \in K$,
$$ 0 = \Bigl(\sum_\sigma a_\sigma u_\sigma\Bigr) b - \sigma_0(b) \sum_\sigma a_\sigma u_\sigma = \sum_\sigma a_\sigma \bigl( \sigma(b) - \sigma_0(b) \bigr) u_\sigma , $$
và đây là một hệ thức ngắn hơn, nên mọi hệ số của nó đều bằng $0$. Như trong bước 4 ở trên, chỉ có $a_{\sigma_0}$ khác không, và $a_{\sigma_0} u_{\sigma_0} = 0$ là sai với một phần tử khả nghịch $u_{\sigma_0}$. Vậy các $u_\sigma$ sinh ra một $K$-không gian có số chiều $n \cdot n = \dim_F A$ trên $F$, và chúng tạo thành một cơ sở của $A$ trên $K$.

Trong cơ sở này, phép nhân của $A$ tuân theo đúng @eq:divr-crossed-rule. Chứng minh của @lem:divr-associative, làm bên trong $A$, chỉ ra rằng $c$ thỏa @eq:divr-cocycle. Vậy $c$ là một hệ nhân tử, và $\sum_\sigma a_\sigma u_\sigma \mapsto \sum_\sigma a_\sigma u_\sigma$ là một đẳng cấu từ $(K, G, c)$ lên $A$.
:::

Vậy các đại số đơn tâm có một trường con tối đại $K$ thuộc loại này chính là các tích chéo cho $K$ và $G$. Trong một đại số chia $D$ bậc $n$, mọi trường con $K$ với $[K : F] = n$ đều là trường con tối đại. Câu hỏi là liệu có một trường $K$ như vậy có một nhóm gồm $n$ tự đẳng cấu với trường cố định $F$ hay không. @sec:divr-next quay lại câu hỏi này.

::: check chk:divr-crossed-product

1. Cho $G = \{1, \sigma\}$ có cấp $2$ và $c(\sigma, \sigma) = b \in F^\times$, và mọi giá trị khác bằng $1$. Chỉ ra rằng $c$ thỏa @eq:divr-cocycle với $\sigma = \tau = \rho$.
2. Trong $(K, G, c)$, chỉ ra rằng $u_\sigma^{-1} = c(\sigma^{-1}, \sigma)^{-1} c(1, 1)^{-1} u_{\sigma^{-1}}$.
3. Vì sao điều kiện $\dim_F A = n^2$ là cần thiết trong @prop:divr-crossed-converse?
:::
