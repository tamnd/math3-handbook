---
title: "Không gian vòng và phép treo"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/06-hhgp-loops.md
source_hash: "a87c870e"
translator: agent
reviewed_by: ""
---

Một ánh xạ từ hình vuông $I \times I$ gửi biên thành $x_0$ là một họ các vòng, mỗi $s$ cho một vòng $t \mapsto F(t, s)$. Vậy một phần tử của $\pi_2(X, x_0)$ là một vòng trong không gian các vòng của $X$. Mục này làm cho ý tưởng đó trở nên chính xác. Nó cho một không gian $\Omega X$ với $\pi_n(\Omega X) \cong \pi_{n+1}(X)$, và một không gian $\Sigma X$ làm cùng việc đó từ phía bên kia.

## Không gian vòng và phép treo rút gọn

::: definition def:hhgp-loop-space (Không gian vòng) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $X$ là một không gian với một điểm $x_0$. Ta gọi tập các đường $\gamma \colon I \to X$ với $\gamma(0) = \gamma(1) = x_0$, xem như một không gian con của $C(I, X)$ với tôpô compact-mở (@def:fsp-compact-open), là **không gian vòng** $\Omega X$. Điểm gốc của nó là vòng hằng $c$.
:::

::: definition def:hhgp-reduced-suspension (Phép treo rút gọn) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $X$ là một không gian với một điểm $x_0$. Ta gọi thương của $I \times X$ thu được bằng cách co tập $\partial I \times X \cup I \times \{ x_0 \}$ về một điểm, điểm gốc của $\Sigma X$, là **phép treo rút gọn** $\Sigma X$. Ta viết $t \wedge x$ cho ảnh của $(t, x)$. Một ánh xạ bảo toàn điểm gốc $f \colon X \to Y$ cho ánh xạ bảo toàn điểm gốc $\Sigma f(t \wedge x) = t \wedge f(x)$.
:::

Hatcher [@hatcher2002, Example 0.10] viết $X \times I$ thay cho $I \times X$. Phép đổi chỗ hai thừa số là một phép đồng phôi, nên hai thương đồng phôi với nhau. Ta đặt tọa độ mới lên đầu vì tổng trong @eq:hhgp-sum dùng tọa độ thứ nhất. @fig:hhgp-suspension vẽ tập bị co.

::: figure fig:hhgp-suspension {fig=g10-hhgp-suspension width=0.85}
(a) Hình trụ $I \times X$ với $X = S^1$. Hai đường tròn ở hai đầu và đoạn $I \times \{ x_0 \}$, được tô màu, là tập bị co. (b) Thương $\Sigma S^1$, một mặt cầu. Chấm là điểm gốc của nó, ảnh của tập bị co.
:::

Ví dụ đầu tiên là mặt cầu. Theo @lem:htpy-quotient-product, với hai thừa số theo thứ tự ngược lại, ánh xạ $I \times I^n \to I \times (I^n / \partial I^n)$ là một ánh xạ thương. Nối tiếp nó bởi ánh xạ thương lên $\Sigma(I^n / \partial I^n)$. Ánh xạ hợp là một ánh xạ thương, và nó co đúng tập $\partial I \times I^n \cup I \times \partial I^n = \partial I^{n+1}$ về một điểm. Ánh xạ $\varphi_{n+1}$ cũng làm như vậy theo @lem:hhgp-cube-sphere. Vậy theo @thm:spq-quotient-universal, áp dụng theo cả hai chiều, có một phép đồng phôi
$$ h_n \colon \Sigma S^n \to S^{n+1} , \qquad h_n \bigl( t \wedge \varphi_n(s) \bigr) = \varphi_{n+1}(t, s) . $$ {#eq:hhgp-sphere-suspension}

## Ánh xạ từ một phép treo và ánh xạ vào không gian vòng

::: theorem thm:hhgp-suspension-loop (Phép treo và không gian vòng) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $X$ và $Y$ là các không gian với các điểm gốc $x_0$ và $y_0$. Với một ánh xạ bảo toàn điểm gốc $f \colon \Sigma X \to Y$, đặt $f^\sharp(x)(t) = f(t \wedge x)$. Quy tắc $[f] \mapsto [f^\sharp]$ là một song ánh
$$ [\Sigma X, Y]_* \to [X, \Omega Y]_* . $$
:::

Chứng minh có ba bước. Bước 1 chỉ ra rằng $f^\sharp$ là một ánh xạ bảo toàn điểm gốc vào $\Omega Y$. Bước 2 dựng quy tắc ngược trên các ánh xạ. Bước 3 làm điều tương tự cho các đồng luân, để cả hai quy tắc chuyển xuống các lớp. Mỗi bước dùng luật mũ (@thm:fsp-exponential-law) với thừa số $I$, là một không gian Hausdorff compact địa phương.

::: proof
*Bước 1.* Cho $q \colon I \times X \to \Sigma X$ là ánh xạ thương và $g(x, t) = f(q(t, x))$. Khi đó $g \colon X \times I \to Y$ liên tục, nên $x \mapsto g(x, \cdot)$ là một ánh xạ liên tục $X \to C(I, Y)$ theo phần 1 của @thm:fsp-exponential-law. Ánh xạ này là $f^\sharp$. Với $t \in \partial I$, điểm $t \wedge x$ là điểm gốc, nên $f^\sharp(x) \in \Omega Y$. Ngoài ra $f^\sharp(x_0) = c$. Một ánh xạ vào một không gian con liên tục khi nó liên tục vào toàn bộ không gian, nên $f^\sharp \colon X \to \Omega Y$ là một ánh xạ bảo toàn điểm gốc.

*Bước 2.* Cho $k \colon X \to \Omega Y$ là một ánh xạ bảo toàn điểm gốc. Ánh xạ $X \to C(I, Y)$ cho bởi $k$ liên tục, nên $\check{k}(x, t) = k(x)(t)$ liên tục trên $X \times I$ theo phần 2 của @thm:fsp-exponential-law. Nó nhận giá trị $y_0$ khi $t \in \partial I$, vì $k(x)$ là một vòng, và khi $x = x_0$, vì $k(x_0) = c$. Vậy $(t, x) \mapsto \check{k}(x, t)$ là hằng trên tập bị co, và nó cho một ánh xạ $k^\flat \colon \Sigma X \to Y$ với $k^\flat(t \wedge x) = k(x)(t)$ theo @thm:spq-quotient-universal. Ánh xạ $k^\flat$ bảo toàn điểm gốc. Từ các công thức, $(f^\sharp)^\flat = f$ và $(k^\flat)^\sharp = k$.

*Bước 3.* Cho $F \colon \Sigma X \times I \to Y$ là một đồng luân bảo toàn điểm gốc từ $f$ đến $f'$. Ánh xạ $(x, u, t) \mapsto F(t \wedge x, u)$ liên tục trên $(X \times I) \times I$. Như trong bước 1, $K(x, u) = F(\,\cdot \wedge x, u)$ là một ánh xạ liên tục $X \times I \to \Omega Y$. Nó là một đồng luân bảo toàn điểm gốc từ $f^\sharp$ đến $f'^\sharp$. Ngược lại, cho $K \colon X \times I \to \Omega Y$ là một đồng luân bảo toàn điểm gốc từ $k$ đến $k'$. Khi đó $(t, x, u) \mapsto K(x, u)(t)$ liên tục trên $(I \times X) \times I$ theo phần 2 của @thm:fsp-exponential-law. Ánh xạ $q \times \mathrm{id} \colon (I \times X) \times I \to \Sigma X \times I$ là một ánh xạ thương theo @lem:htpy-quotient-product, và ánh xạ ở trên là hằng trên mỗi thớ của nó. Vậy nó cho một đồng luân bảo toàn điểm gốc $\Sigma X \times I \to Y$ từ $k^\flat$ đến $k'^\flat$. Do đó cả hai quy tắc tôn trọng đồng luân bảo toàn điểm gốc, và chúng cho các song ánh ngược nhau giữa các tập lớp.
:::

Song ánh này là tự nhiên. Với các ánh xạ bảo toàn điểm gốc $a \colon X' \to X$ và $b \colon Y \to Y'$, ta có $(b \circ f \circ \Sigma a)^\sharp = \Omega b \circ f^\sharp \circ a$, trong đó $\Omega b(\gamma) = b \circ \gamma$. Ánh xạ $\Omega b$ liên tục theo phần 1 của @thm:fsp-exponential-law, áp dụng cho $(\gamma, t) \mapsto b(\gamma(t))$, là ánh xạ liên tục theo @thm:fsp-evaluation.

## Các nhóm đồng luân của không gian vòng

Cùng lập luận đó, với các hình lập phương thay cho $X$, dịch chuyển các nhóm đồng luân. Ta viết các điểm của $I^{n+1} = I \times I^n$ dưới dạng $(t, s)$.

::: corollary cor:hhgp-loop-shift (Không gian vòng dịch chuyển các nhóm đồng luân) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $n \ge 0$. Quy tắc gửi một ánh xạ $G \colon (I^n, \partial I^n) \to (\Omega X, c)$ thành ánh xạ $F(t, s) = G(s)(t)$ cho một song ánh $\pi_n(\Omega X, c) \to \pi_{n+1}(X, x_0)$. Với $n \ge 1$, nó là một đẳng cấu nhóm.
:::

::: proof
Với $n = 0$, ta đọc $I^0$ là một điểm với biên rỗng. Khi đó một ánh xạ $G$ là một điểm của $\Omega X$, và một đồng luân giữa các ánh xạ như vậy là một đường trong $\Omega X$.

Theo phần 1 và phần 2 của @thm:fsp-exponential-law, $G \mapsto F$ là một song ánh từ tập các ánh xạ $I^n \to \Omega X$ lên tập các ánh xạ $F \colon I \times I^n \to X$ với $F(t, s) = x_0$ với $t \in \partial I$. Trong song ánh này, $G(s) = c$ khi và chỉ khi $F(t, s) = x_0$ với mọi $t$. Vậy $G$ gửi $\partial I^n$ thành $c$ khi và chỉ khi $F$ gửi $\partial I^{n+1}$ thành $x_0$. Cùng lập luận đó với $I^n \times I$ thay cho $I^n$ cho tương ứng các đồng luân giữa các ánh xạ $(I^n, \partial I^n) \to (\Omega X, c)$ với các đồng luân giữa các ánh xạ $(I^{n+1}, \partial I^{n+1}) \to (X, x_0)$. Vậy quy tắc này là một song ánh giữa các lớp. Với $n = 0$, nó cho tương ứng các thành phần liên thông đường của $\Omega X$ với các lớp của các vòng.

Cho $n \ge 1$. Tổng $G + G'$ của @eq:hhgp-sum dùng tọa độ $s_1$. Ánh xạ tương ứng với $G + G'$ là $F$ trên $s_1 \le \frac12$ và $F'$ trên $s_1 \ge \frac12$, với $s_1$ được nhân đôi. Đây là tổng $F +_2 F'$ theo tọa độ thứ hai $s_1$ của $I^{n+1}$. Vì $n + 1 \ge 2$, phần 2 của @prop:hhgp-abelian cho $[F +_2 F'] = [F] + [F']$. Vậy song ánh này là một đồng cấu.
:::

Hai tổng dùng các tọa độ khác nhau: tổng trong $\pi_n(\Omega X)$ dùng $s_1$, còn tổng trong $\pi_{n+1}(X)$ dùng $t$. Chính phần 2 của @prop:hhgp-abelian làm cho chúng trùng nhau. Với $n = 0$, tập $\pi_0(\Omega X)$ nhận một luật nhóm từ $\pi_1(X)$, và luật này là tích các vòng.

## Ánh xạ treo

Ánh xạ $\kappa_X \colon X \to \Omega \Sigma X$, $\kappa_X(x)(t) = t \wedge x$, là ánh xạ $f^\sharp$ của @thm:hhgp-suspension-loop với $f = \mathrm{id}$, nên nó là một ánh xạ bảo toàn điểm gốc.

::: definition def:hhgp-suspension-map (Đồng cấu treo) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $i \ge 0$. Ta gọi ánh xạ $E \colon \pi_i(X, x_0) \to \pi_{i+1}(\Sigma X)$ gửi lớp của $f \colon (I^i, \partial I^i) \to (X, x_0)$ thành lớp của $(t, s) \mapsto t \wedge f(s)$ là **đồng cấu treo**. Với $i = 0$, nó là một ánh xạ giữa các tập có điểm gốc, và với $i \ge 1$, nó là một đồng cấu, như đoạn tiếp theo chỉ ra.
:::

Ánh xạ $(\kappa_X)_*$ gửi $[f]$ thành lớp của $s \mapsto (t \mapsto t \wedge f(s))$, và @cor:hhgp-loop-shift gửi lớp đó thành $E[f]$. Vậy $E$ là hợp của $(\kappa_X)_*$ và song ánh của @cor:hhgp-loop-shift. Với $i \ge 1$, cả hai đều là đồng cấu (@prop:hhgp-induced), nên $E$ là một đồng cấu. Cách dựng này cũng chỉ ra rằng $E$ được định nghĩa tốt. Theo ngôn ngữ mặt cầu, $E[f] = [\Sigma f]$ sau phép đồng nhất của @eq:hhgp-sphere-suspension. Với ánh xạ đồng nhất của $S^n$, @eq:hhgp-sphere-suspension cho
$$ (h_n)_* \, E \iota_n = \iota_{n+1} . $$

## Phép treo rút gọn và phép treo không rút gọn

Phép treo $S X$ của G5 là thương của $X \times [-1, 1]$ thu được bằng cách co $X \times \{ 1 \}$ về một điểm và $X \times \{ -1 \}$ về một điểm khác. Quy tắc $[x, u] \mapsto \frac{u + 1}{2} \wedge x$ cho một ánh xạ bảo toàn điểm gốc $p \colon S X \to \Sigma X$, theo @thm:spq-quotient-universal. Nó co đoạn $\{ x_0 \} \times [-1, 1]$ về một điểm.

::: proposition prop:hhgp-reduced-unreduced (Phép treo rút gọn và phép treo không rút gọn) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $X$ là một phức CW và cho $x_0$ là một ô $0$ chiều. Khi đó ánh xạ $p \colon S X \to \Sigma X$ là một tương đương đồng luân.
:::

::: proof
Đoạn $[-1, 1]$ là một phức CW với các ô $0$ chiều $\pm 1$ và một ô $1$ chiều. Vì nó compact, $X \times [-1, 1]$ là một phức CW với các tích của các ô làm các ô [@hatcher2002, Theorem A.6]. Các tập $X \times \{ 1 \}$, $X \times \{ -1 \}$ và $\{ x_0 \} \times [-1, 1]$ là các phức con. Thương của một phức CW theo một phức con là một phức CW, như G5 chỉ ra sau @prop:cw-quotient-contractible. Co $X \times \{ 1 \}$, rồi co ảnh của $X \times \{ -1 \}$. Vậy $S X$ là một phức CW, và ảnh $A$ của $\{ x_0 \} \times [-1, 1]$ là một phức con gồm hai ô $0$ chiều và một ô $1$ chiều nằm giữa chúng. Ánh xạ đặc trưng $[-1, 1] \to A$ của ô đó là một ánh xạ thương song ánh, nên $A$ đồng phôi với $[-1, 1]$ và co rút được. Theo @prop:cw-quotient-contractible, ánh xạ thương $S X \to S X / A$ là một tương đương đồng luân.

Các ánh xạ $X \times [-1, 1] \to S X \to S X / A$ và $X \times [-1, 1] \to I \times X \to \Sigma X$, với $(x, u) \mapsto (\frac{u + 1}{2}, x)$ là ánh xạ thứ hai, là hợp của các ánh xạ thương. Vậy cả hai đều là ánh xạ thương. Cả hai đều co tập $X \times \{ \pm 1 \} \cup \{ x_0 \} \times [-1, 1]$ về một điểm, và cả hai đều đơn ánh trên phần còn lại. Theo @thm:spq-quotient-universal theo cả hai chiều, $p$ cảm sinh một phép đồng phôi $S X / A \to \Sigma X$. Vậy $p$ là hợp của một tương đương đồng luân và một phép đồng phôi.
:::

Với một phức CW $X$ có một ô $0$ chiều làm điểm gốc, bây giờ @prop:exc-suspension cho $\tilde{H}_{k+1}(\Sigma X) \cong \tilde{H}_k(X)$ với mỗi $k$.

::: check chk:hhgp-loops
1. Viết phần tử của $\pi_1(\Omega X)$ tương ứng với $[F] \in \pi_2(X)$.
2. Tại sao @cor:hhgp-loop-shift cần phần 2 của @prop:hhgp-abelian, và tại sao điều này không gây khó khăn với $n = 0$?
3. Cho $X = \{ x_0, x_1 \}$ là không gian gồm hai điểm. $\Sigma X$ và $S X$ là gì?
:::
