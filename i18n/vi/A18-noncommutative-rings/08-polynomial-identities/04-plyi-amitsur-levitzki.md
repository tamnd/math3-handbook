---
title: "Định lý Amitsur-Levitzki"
source: content/A18-noncommutative-rings/08-polynomial-identities/04-plyi-amitsur-levitzki.md
source_hash: "57d0e343"
translator: agent
reviewed_by: ""
---

Cầu thang cho thấy một đồng nhất thức của $M_n(k)$ có bậc ít nhất là $2n$. Đa thức chuẩn $s_{2n}$ đạt cận này. Chứng minh của chúng ta dùng đại số ngoài.

## Hai sự kiện về vết

Cho $R$ là một vành giao hoán. Đạo hàm hình thức của $g = \sum_i c_i x^i \in R[x]$ là $g' = \sum_i i c_i x^{i-1}$. Đạo hàm này cộng tính, và nó tuân theo quy tắc tích $(gh)' = g'h + gh'$. Cả hai vế đều song cộng tính theo $g$ và $h$, nên chỉ cần lấy $g = c x^i$ và $h = c' x^j$. Khi đó cả hai vế đều bằng $(i + j) cc' x^{i+j-1}$. Theo quy nạp trên số nhân tử,
$$ (g_1 g_2 \cdots g_n)' = \sum_{i=1}^{n} g_1 \cdots g_{i-1} \, g_i' \, g_{i+1} \cdots g_n . $$ {#eq:plyi-product-rule}

Với $b \in M_n(R)$, cho $\chi(x) = \det(xI - b) \in R[x]$ là đa thức đặc trưng của $b$. Ta dùng [[adjugate|ma trận phụ hợp]] của A1, @def:adjugate, trên vành giao hoán $R[x]$: phần tử $(i, i)$ của ma trận phụ hợp là định thức của ma trận nhận được khi bỏ hàng $i$ và cột $i$. Định thức được cho bởi @eq:det-formula của A1, trên mọi vành giao hoán.

::: lemma lem:plyi-trace-adjugate (Vết của ma trận phụ hợp) {lean="none: Mathlib has Matrix.adjugate and Matrix.charpoly, but this form is not there"}
Cho $R$ là một vành giao hoán và $b \in M_n(R)$. Khi đó $\operatorname{Tr} \operatorname{adj}(xI - b) = \chi'(x)$.
:::

::: proof
Đặt $M = xI - b$, nên $M_{pq} = x \delta_{pq} - b_{pq}$ và $M_{pq}' = \delta_{pq}$. Theo @eq:det-formula và @eq:plyi-product-rule,
$$ \chi' = \sum_{\sigma} \operatorname{sgn} \sigma \sum_{i=1}^{n} \delta_{i \sigma(i)} \prod_{p \neq i} M_{p \sigma(p)} = \sum_{i=1}^{n} \sum_{\sigma(i) = i} \operatorname{sgn} \sigma \prod_{p \neq i} M_{p \sigma(p)} . $$
Cố định $i$. Một hoán vị $\sigma$ với $\sigma(i) = i$ cũng chính là một hoán vị $\tau$ của tập $\{1, \dots, n\} \setminus \{i\}$. Ta khẳng định rằng $\sigma$ và $\tau$ có cùng số nghịch thế theo môđun $2$ (A1, @def:permutation-sign). Các nghịch thế của $\sigma$ không liên quan đến vị trí $i$ là các nghịch thế của $\tau$. Cho $a$ là số vị trí $p < i$ với $\sigma(p) > i$. Có $i - 1$ vị trí $p < i$, chúng mang $i - 1$ giá trị khác $i$, và $(i - 1) - a$ giá trị trong số đó nhỏ hơn $i$. Có $i - 1$ giá trị nhỏ hơn $i$, nên $a$ giá trị trong số đó đứng tại các vị trí $q > i$. Vậy có đúng $2a$ nghịch thế liên quan đến vị trí $i$, và $\operatorname{sgn} \sigma = \operatorname{sgn} \tau$. Do đó tổng bên trong là định thức của $M$ sau khi bỏ hàng $i$ và cột $i$, tức là phần tử $(i, i)$ của $\operatorname{adj} M$. Tổng theo $i$ là $\operatorname{Tr} \operatorname{adj} M$.
:::

Một $\mathbb{Q}$-đại số giao hoán là một vành giao hoán chứa $\mathbb{Q}$. Trong vành đó, ta có thể chia cho mọi số nguyên khác không.

::: lemma lem:plyi-nilpotent-trace (Các ma trận có vết bằng không) {lean="none: Mathlib has Matrix.aeval_self_charpoly but not this consequence"}
Cho $R$ là một $\mathbb{Q}$-đại số giao hoán và $b \in M_n(R)$ sao cho $\operatorname{Tr}(b^j) = 0$ với $1 \leq j \leq n$. Khi đó $b^n = 0$.
:::

::: proof
Viết $\chi(x) = \sum_{k=0}^{n} c_k x^k$ với $c_n = 1$. Chứng minh của A6, @thm:talg-cayley-hamilton, viết $\operatorname{adj}(xI - b) = \sum_{k=0}^{n-1} B_k x^k$ với $B_k \in M_n(R)$, và chỉ ra rằng
$$ B_{k-1} - b B_k = c_k I \qquad (0 \leq k \leq n) , $$ {#eq:plyi-adjugate-recursion}
với $B_{-1} = B_n = 0$. Ta khẳng định rằng
$$ B_{k-1} = \sum_{i=k}^{n} c_i b^{i-k} \qquad (1 \leq k \leq n) . $$
Với $k = n$, @eq:plyi-adjugate-recursion cho $B_{n-1} = c_n I = I$. Nếu khẳng định đúng với $k$, thì $B_{k-2} = b B_{k-1} + c_{k-1} I = \sum_{i=k-1}^{n} c_i b^{i-k+1}$, và đây là khẳng định với $k - 1$.

Theo @lem:plyi-trace-adjugate, $\sum_k \operatorname{Tr}(B_k) x^k = \chi'(x) = \sum_k k c_k x^{k-1}$. Vậy $\operatorname{Tr}(B_{k-1}) = k c_k$. Khẳng định trên và $\operatorname{Tr}(b^0) = n$ cho $\operatorname{Tr}(B_{k-1}) = n c_k + \sum_{i > k} c_i \operatorname{Tr}(b^{i-k})$. Do đó
$$ (n - k) \, c_k = - \sum_{i = k+1}^{n} c_i \operatorname{Tr}(b^{i-k}) \qquad (1 \leq k \leq n) . $$ {#eq:plyi-newton}
Ở đây $1 \leq i - k \leq n - 1$, nên vế phải bằng $0$. Với $1 \leq k \leq n - 1$, ta chia cho $n - k$ và được $c_k = 0$. Trường hợp $k = 0$ của @eq:plyi-adjugate-recursion là định lý Cayley-Hamilton: $\sum_k c_k b^k = 0$. Vậy $b^n + c_0 I = 0$. Vết của ma trận này là $\operatorname{Tr}(b^n) + n c_0 = n c_0$, nên $n c_0 = 0$ và $c_0 = 0$. Do đó $b^n = 0$.
:::

Các hệ thức @eq:plyi-newton là các hằng đẳng thức Newton giữa các hệ số của $\chi$ và vết của các lũy thừa của $b$. Ta chỉ cần chúng ở dạng này.

## Định lý

::: theorem thm:plyi-amitsur-levitzki (Amitsur và Levitzki) {lean="none: Mathlib has Matrix.aeval_self_charpoly but not this theorem"}
Cho $C$ là một vành giao hoán và $n \geq 1$. Khi đó $s_{2n}(a_1, \dots, a_{2n}) = 0$ với mọi $a_1, \dots, a_{2n} \in M_n(C)$.
:::

Ta gọi kết quả này là **định lý Amitsur-Levitzki**.

Kế hoạch chứng minh:

1. Chỉ cần xét các $\mathbb{Q}$-đại số giao hoán $C$, vì $s_{2n}$ tại các ma trận gồm các biến có các phần tử là những đa thức hệ số nguyên.
2. Với các phần tử sinh $e_1, \dots, e_{2n}$ của một đại số ngoài, ma trận $a = \sum_i a_i e_i$ có $a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \, e_1 \cdots e_{2n}$.
3. Các phần tử của $b = a^2$ giao hoán với nhau, và $\operatorname{Tr}(b^j) = 0$ với mọi $j \geq 1$.
4. Vậy $b^n = 0$ theo @lem:plyi-nilpotent-trace, và $a^{2n} = b^n = 0$.

::: proof
*Bước 1.* Cho $P = \mathbb{Z}[x_{tpq}]$ là vành đa thức trên $\mathbb{Z}$ theo $2n^3$ biến $x_{tpq}$ với $1 \leq t \leq 2n$ và $1 \leq p, q \leq n$. Cho $X_t = (x_{tpq})_{p,q} \in M_n(P)$. Các phần tử của $s_{2n}(X_1, \dots, X_{2n})$ là các đa thức $g_{pq} \in P$. Giả sử định lý đúng cho $\mathbb{Q}$-đại số giao hoán $\mathbb{Q}[x_{tpq}]$. Khi đó $g_{pq} = 0$ trong $\mathbb{Q}[x_{tpq}]$, nên $g_{pq} = 0$ trong $P$. Với $C$ bất kỳ và $a_1, \dots, a_{2n} \in M_n(C)$, phép thế $x_{tpq} \mapsto (a_t)_{pq}$ là một đồng cấu vành $P \to C$. Các phần tử của một tích ma trận là tổng các tích của các phần tử, nên đồng cấu này biến $g_{pq}$ thành phần tử $(p, q)$ của $s_{2n}(a_1, \dots, a_{2n})$. Vậy phần tử này bằng $0$. Từ đây trở đi, $C$ là một $\mathbb{Q}$-đại số giao hoán.

*Bước 2.* Cho $E = \Lambda(C^{2n})$ trên $C$, với các vectơ cơ sở chuẩn $e_1, \dots, e_{2n}$ của $C^{2n}$. Theo A6, @thm:talg-exterior-basis, các phần tử $e_S$ với $S \subseteq \{1, \dots, 2n\}$ tạo thành một cơ sở của $E$ trên $C$. Như trong @ex:plyi-exterior, không gian $E_0$ sinh bởi các $e_S$ với $\lvert S \rvert$ chẵn là một vành con giao hoán nằm trong tâm của $E$, và $E_0$ chứa $C = C e_\varnothing$. Không gian $E_1$ sinh bởi các $e_S$ với $\lvert S \rvert$ lẻ có $uv = -vu$ với $u, v \in E_1$, và $E_0 E_1 \subseteq E_1$, $E_1 E_1 \subseteq E_0$.

Cho $a \in M_n(E)$ là ma trận có các phần tử $a_{pq} = \sum_{i} (a_i)_{pq} e_i$. Ta viết $a = \sum_i a_i e_i$. Các phần tử của các $a_i$ nằm trong $C$, và $C$ nằm trong tâm của $E$. Vậy một tích các ma trận $a_{i_1} e_{i_1}, \dots, a_{i_r} e_{i_r}$ bằng $a_{i_1} \cdots a_{i_r} \, e_{i_1} \cdots e_{i_r}$. Do đó
$$ a^{2n} = \sum_{i_1, \dots, i_{2n}} a_{i_1} \cdots a_{i_{2n}} \, e_{i_1} \cdots e_{i_{2n}} . $$
Nếu hai trong các chỉ số bằng nhau, thì $e_{i_1} \cdots e_{i_{2n}} = 0$: các phép đổi chỗ đưa hai chữ cái bằng nhau lại cạnh nhau, và $e_i e_i = 0$. Trong trường hợp khác, $i_t = \sigma(t)$ với một hoán vị $\sigma$. Khi đó các phép đổi chỗ hai phần tử kề nhau sắp xếp từ này, và theo A1, @lem:sign-exchange, $e_{\sigma(1)} \cdots e_{\sigma(2n)} = \operatorname{sgn}(\sigma) \, e_1 \cdots e_{2n}$ (@fig:plyi-exterior). Vậy
$$ a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \; e_1 e_2 \cdots e_{2n} . $$ {#eq:plyi-rosset}
Vì $e_1 \cdots e_{2n}$ là một vectơ cơ sở của $E$ trên $C$, một phần tử $c \, e_1 \cdots e_{2n}$ với $c \in C$ bằng $0$ chỉ khi $c = 0$. Vậy chỉ cần chỉ ra rằng $a^{2n} = 0$.

*Bước 3.* Cho $b = a^2$. Các phần tử của $a$ nằm trong $E_1$, nên các phần tử của $b$ nằm trong $E_1 E_1 \subseteq E_0$. Vậy $b \in M_n(E_0)$, và $E_0$ là một $\mathbb{Q}$-đại số giao hoán. Với các ma trận $u, v$ có các phần tử trong $E_1$,
$$ \operatorname{Tr}(uv) = \sum_{p,q} u_{pq} v_{qp} = - \sum_{p,q} v_{qp} u_{pq} = - \operatorname{Tr}(vu) . $$
Cho $j \geq 1$. Ma trận $a^{2j-1} = b^{j-1} a$ có các phần tử trong $E_0 E_1 \subseteq E_1$. Vậy $\operatorname{Tr}(b^j) = \operatorname{Tr}(a \cdot a^{2j-1}) = - \operatorname{Tr}(a^{2j-1} \cdot a) = - \operatorname{Tr}(b^j)$. Do đó $2 \operatorname{Tr}(b^j) = 0$, và $\operatorname{Tr}(b^j) = 0$, vì ta có thể chia cho $2$.

*Bước 4.* Theo @lem:plyi-nilpotent-trace trên $R = E_0$, ta được $b^n = 0$. Vậy $a^{2n} = b^n = 0$, và @eq:plyi-rosset cho $s_{2n}(a_1, \dots, a_{2n}) = 0$.
:::

Ta đã chia cho $2$ trong Bước 3, và chia cho $n - k$ và cho $n$ trong @lem:plyi-nilpotent-trace. Chính Bước 1 làm cho định lý đúng trên mọi vành giao hoán, kể cả trong đặc số $2$.

::: figure fig:plyi-exterior {fig=a18-plyi-exterior width=0.8}
Một số hạng của $a^4$ với $n = 2$: từ $a_3 a_1 a_4 a_2 \, e_3 e_1 e_4 e_2$. Để sắp xếp $e_3 e_1 e_4 e_2$ thành $e_1 e_2 e_3 e_4$, cần ba lần đổi chỗ hai phần tử kề nhau, mỗi lần ứng với một chỗ cắt nhau của các đường. Vậy số hạng này là $-a_3 a_1 a_4 a_2 \, e_1 e_2 e_3 e_4$, với dấu của hoán vị $(3, 1, 4, 2)$ trong $s_4$.
:::

Cùng với @prop:plyi-staircase, giờ ta biết bậc nhỏ nhất của một đồng nhất thức của $M_n(k)$ trên một trường $k$. Bậc đó đúng bằng $2n$, và $s_{2n}$ có bậc này.

::: example ex:plyi-quaternions (Các quaternion thỏa $s_4$)
Các quaternion thực $\mathbb{H}$ có cơ sở $1, i, j, k$ với $i^2 = j^2 = -1$ và $k = ij = -ji$. Ánh xạ $\mathbb{R}$-tuyến tính
$$ \alpha + \beta i + \gamma j + \delta k \mapsto \begin{pmatrix} \alpha + \beta i & \gamma + \delta i \\ -\gamma + \delta i & \alpha - \beta i \end{pmatrix} \in M_2(\mathbb{C}) $$
là đơn ánh. Ánh xạ này biến $i$, $j$ và $k$ thành các ma trận $u = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$, $v = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $w = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$. Một phép tính cho $u^2 = v^2 = -I$ và $uv = w = -vu$. Các quy tắc này xác định mọi tích của các phần tử cơ sở, nên ánh xạ là một đồng cấu $\mathbb{R}$-đại số. Vậy $\mathbb{H}$ đẳng cấu với một đại số con của $M_2(\mathbb{C})$, và $\mathbb{H}$ thỏa $s_4$ theo @thm:plyi-amitsur-levitzki. Điều này tốt hơn $s_5$, đa thức mà @prop:plyi-standard cho từ $\dim \mathbb{H} = 4$.
:::

::: check chk:plyi-amitsur-levitzki

1. Với $n = 1$, @eq:plyi-rosset nói gì, và vì sao khi đó @thm:plyi-amitsur-levitzki là hiển nhiên?
2. Cho $b = E_{11} \in M_2(\mathbb{Q})$. Tìm $\chi$, và kiểm tra @eq:plyi-newton với $k = 1$ bằng tay.
3. Trên $\mathbb{F}_2$, cho $b = I \in M_2(\mathbb{F}_2)$. Chỉ ra rằng $\operatorname{Tr}(b) = \operatorname{Tr}(b^2) = 0$ nhưng $b^2 \neq 0$. Bước nào của @lem:plyi-nilpotent-trace không đúng?
:::
