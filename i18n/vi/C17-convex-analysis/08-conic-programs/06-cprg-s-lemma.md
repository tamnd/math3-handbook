---
title: "S-bổ đề và các quy hoạch bền vững"
source: content/C17-convex-analysis/08-conic-programs/06-cprg-s-lemma.md
source_hash: "57259e01"
translator: agent
reviewed_by: ""
---

Trên $[-1, 1]$ hàm $f(x) = x + 2$ dương. Một chứng chỉ cho điều này là một số $\lambda \ge 0$ với $f(x) - \lambda (1 - x^2) \ge 0$ với mọi $x$ thực, vì khi đó $f \ge \lambda (1 - x^2) \ge 0$ trên $[-1, 1]$. Với $\lambda = 1$, hàm này là $x^2 + x + 1 = (x + \frac12)^2 + \frac34 > 0$. Mục này chứng minh rằng các chứng chỉ như vậy tồn tại với mọi cặp hàm [[quadratic-form|bậc hai]] có một điểm ngặt, dù chúng lồi hay không.

Một *hàm bậc hai* trên $\mathbb{R}^n$ là $f(x) = x^{\mathsf T} A x + 2 a^{\mathsf T} x + \alpha$ với $A \in \mathbb{S}^n$. Hàm này $\ge 0$ trên $\mathbb{R}^n$ khi và chỉ khi
$$ M_f = \begin{pmatrix} A & a \\ a^{\mathsf T} & \alpha \end{pmatrix} \succeq 0 . $$ {#eq:cprg-homogenize}
Thật vậy, $(x, 1)^{\mathsf T} M_f (x, 1) = f(x)$. Ngược lại, nếu $f \ge 0$, thì $(x, s)^{\mathsf T} M_f (x, s) = s^2 f(x/s) \ge 0$ với $s \ne 0$, và trường hợp $s = 0$ suy ra từ tính liên tục.

## Định lý Dines

::: theorem thm:cprg-dines (Dines) {lean="none: Mathlib không có ảnh đồng thời của các dạng toàn phương"}
Với $A, B \in \mathbb{S}^n$, tập $W = \{ (x^{\mathsf T} A x, x^{\mathsf T} B x) : x \in \mathbb{R}^n \}$ là một nón lồi.
:::

::: proof
Viết $q(x) = (x^{\mathsf T} A x, x^{\mathsf T} B x)$. Vì $q(t x) = t^2 q(x)$ và $q(0) = 0$, $W$ là một nón. Với $n = 1$, $W$ là tia của $(A, B)$, và tia này lồi.

Cho $n = 2$. Với $x = (\cos \theta, \sin \theta)$ ta có $\cos^2 \theta = \frac12 (1 + \cos 2 \theta)$, $\sin^2 \theta = \frac12 (1 - \cos 2 \theta)$ và $2 \cos \theta \sin \theta = \sin 2 \theta$. Vậy $q(\cos \theta, \sin \theta) = T(\cos 2 \theta, \sin 2 \theta)$ với một ánh xạ afin $T \colon \mathbb{R}^2 \to \mathbb{R}^2$. Do đó ảnh $E$ của đường tròn đơn vị là ảnh của một đường tròn qua $T$. Cho $C = T(\mathbb{B})$, ảnh của hình tròn đơn vị đóng; đây là một tập lồi compact. Nếu $T$ khả nghịch, thì $E$ là biên của $C$. Nếu không, thì $C$ là một đoạn thẳng hoặc một điểm, và $E = C$, vì $T$ biến đường tròn lên ảnh của hình tròn. Mọi $x \ne 0$ đều có dạng $r (\cos \theta, \sin \theta)$, nên $W = \{ t e : t \ge 0 , \ e \in E \}$.

Ta chứng minh $W = \{ t c : t \ge 0 , \ c \in C \}$, một tập lồi. Cho $c \in C$, $c \ne 0$, và cho $s \ge 1$ là số lớn nhất với $s c \in C$. Khi đó $s c$ là một điểm biên của $C$, nên $s c \in E$, và $c = s^{-1} (s c) \in W$.

Với $n$ bất kỳ, cho $w = q(x)$ và $w' = q(y)$. Cho $Y$ là một ma trận cỡ $n \times 2$ có các cột sinh ra một mặt phẳng chứa $x$ và $y$. Các dạng $z \mapsto q(Y z)$ trên $\mathbb{R}^2$ có các ma trận $Y^{\mathsf T} A Y$ và $Y^{\mathsf T} B Y$. Theo trường hợp $n = 2$, ảnh của chúng lồi, chứa $w$ và $w'$, và nằm trong $W$.
:::

Nón $W$ không nhất thiết đóng. Với $q(x) = (x_1^2, 2 x_1 x_2)$ trên $\mathbb{R}^2$, một điểm $(u, v)$ với $u > 0$ bằng $q(\sqrt u, v/(2 \sqrt u))$, còn $x_1 = 0$ chỉ cho $(0, 0)$. Vậy $W = \{ (u, v) : u > 0 \} \cup \{ (0, 0) \}$ (@fig:cprg-dines).

::: figure fig:cprg-dines (Ảnh của hai dạng toàn phương) {fig=c17-cprg-dines}
(a) Với $q(x) = (2 x_1^2 + x_2^2, \ 2 x_1 x_2 + \frac12 x_2^2)$, đường tròn đơn vị biến thành một elip $E$, và $W$ là nón trên elip này. (b) Với $q(x) = (x_1^2, 2 x_1 x_2)$, elip đi qua $0$, và $W$ là nửa mặt phẳng mở $u > 0$ cùng với $0$.
:::

Với ba dạng, ảnh không nhất thiết lồi (@exr:cprg-three-forms).

## S-bổ đề

**S-bổ đề** biến một phép kéo theo giữa hai bất đẳng thức bậc hai thành một chứng chỉ thuộc loại ở trên.

::: theorem thm:cprg-s-lemma (S-bổ đề) {lean="none: Mathlib không có ảnh đồng thời của các dạng toàn phương"}
Cho $f$ và $g$ là các hàm bậc hai trên $\mathbb{R}^n$, và cho $g(\bar x) > 0$ với một $\bar x$ nào đó. Khi đó $f(x) \ge 0$ với mọi $x$ thỏa mãn $g(x) \ge 0$ khi và chỉ khi có $\lambda \ge 0$ với $f(x) - \lambda g(x) \ge 0$ với mọi $x \in \mathbb{R}^n$.
:::

::: proof
Nếu $f - \lambda g \ge 0$ và $g(x) \ge 0$, thì $f(x) \ge \lambda g(x) \ge 0$. Ngược lại, giả sử phép kéo theo đúng. Cho $F(z) = z^{\mathsf T} M_f z$ và $G(z) = z^{\mathsf T} M_g z$ với $z = (x, s) \in \mathbb{R}^{n+1}$, với các ma trận của @eq:cprg-homogenize.

Trước hết, $G(z) \ge 0$ kéo theo $F(z) \ge 0$. Với $s \ne 0$, đây là phép kéo theo tại $x/s$, vì $G(z) = s^2 g(x/s)$ và $F(z) = s^2 f(x/s)$. Cho $s = 0$, tức là $z = (x, 0)$ và $G(z) \ge 0$. Đặt $z_t = z + t (\bar x, 1)$. Khi đó $G(z_t) = G(z) + 2 t b + t^2 g(\bar x)$ với một số $b$. Cho $t \to 0$ với $t \ne 0$ và $t b \ge 0$. Khi đó $G(z_t) > 0$ và thành phần cuối của $z_t$ là $t \ne 0$, nên $F(z_t) \ge 0$, và $F(z) = \lim F(z_t) \ge 0$.

Vậy nón lồi $W = \{ (F(z), G(z)) \}$ của @thm:cprg-dines không giao tập lồi $U = \{ (u, v) : u < 0 , \ v \ge 0 \}$. Theo @prop:cvxs-disjoint-separation, có $(\mu, \nu) \ne 0$ với $\mu u + \nu v \le \mu F(z) + \nu G(z)$ với mọi $(u, v) \in U$ và mọi $z$. Tại $z = 0$ vế phải bằng $0$. Vì $U$ là một nón, vế trái $\le 0$ trên $U$: $u = -1$, $v = 0$ cho $\mu \ge 0$, và $u \to 0$, $v = 1$ cho $\nu \le 0$. Cho $(u, v) \to 0$ trong $U$, ta được $\mu F + \nu G \ge 0$ trên $\mathbb{R}^{n+1}$. Nếu $\mu = 0$, thì $\nu < 0$ và $G \le 0$ ở mọi nơi, trái với $G(\bar x, 1) = g(\bar x) > 0$. Vậy $\mu > 0$. Đặt $\lambda = -\nu/\mu \ge 0$ và $s = 1$: khi đó $f - \lambda g \ge 0$.
:::

Với $f$ lồi và $g$ lõm, S-bổ đề suy ra từ @thm:frdl-lagrange với một ràng buộc duy nhất $-g(x) \le 0$. Điểm mấu chốt ở đây là không hàm nào cần phải lồi.

Sau đây là một cặp không lồi. Cho $f(x) = -x_1^2 + x_2^2 - 2 x_1 + 3$ và $g(x) = 1 - \lVert x \rVert^2$ trên $\mathbb{R}^2$, với $g(0) = 1 > 0$. Khi đó
$$ f(x) - 2 g(x) = x_1^2 + 3 x_2^2 - 2 x_1 + 1 = (x_1 - 1)^2 + 3 x_2^2 \ge 0 . $$
Vậy $f \ge 0$ trên hình tròn đơn vị, với $\lambda = 2$, và $f(1, 0) = 0$.

Với hai ràng buộc, S-bổ đề không còn đúng, kể cả khi có một điểm ngặt. Cho $g_1(x) = x_1^2 - x_2^2$, $g_2(x) = 2 x_1 x_2$ và $f(x) = 2 x_1 x_2 - 2 x_2^2 = 2 x_2 (x_1 - x_2)$. Tại $(2, 1)$ ta có $g_1 = 3$ và $g_2 = 4$. Nếu $g_1, g_2 \ge 0$, thì $\lvert x_2 \rvert \le \lvert x_1 \rvert$ và $x_1 x_2 \ge 0$. Vậy hoặc $x_1 \ge x_2 \ge 0$, hoặc $x_1 \le x_2 \le 0$, và trong cả hai trường hợp $f(x) \ge 0$. Nhưng $f - \lambda_1 g_1 - \lambda_2 g_2$ có ma trận $\begin{pmatrix} -\lambda_1 & 1 - \lambda_2 \\ 1 - \lambda_2 & \lambda_1 - 2 \end{pmatrix}$. Hai phần tử đường chéo của nó không thể cùng $\ge 0$, nên ma trận này không $\succeq 0$ với bất kỳ $\lambda_1, \lambda_2 \ge 0$ nào.

## Bài toán vùng tin cậy

Cho $f(x) = x^{\mathsf T} A x + 2 a^{\mathsf T} x + \alpha$ với $A \in \mathbb{S}^n$ bất kỳ, và xét
$$ p = \min_{\lVert x \rVert \le 1} f(x) , \quad d = \max \Big\{ \gamma : \lambda \ge 0 , \begin{pmatrix} A + \lambda I & a \\ a^{\mathsf T} & \alpha - \lambda - \gamma \end{pmatrix} \succeq 0 \Big\} . $$ {#eq:cprg-trust-region}
Đây là bài toán con của một [[trust-region-method|phương pháp vùng tin cậy]]. Theo @eq:cprg-homogenize, điều kiện ma trận nói rằng $f - \gamma - \lambda (1 - \lVert x \rVert^2) \ge 0$ trên $\mathbb{R}^n$. Khi đó $f(x) \ge \gamma$ trên hình cầu, nên $d \le p$. Giá trị nhỏ nhất $p$ đạt được, vì $f$ liên tục trên một tập compact. Áp dụng @thm:cprg-s-lemma cho $f - p$ và $g = 1 - \lVert x \rVert^2$, với $g(0) > 0$: có $\lambda \ge 0$ làm cho $(\lambda, p)$ chấp nhận được với $d$. Vậy $d = p$, và cả hai giá trị đều đạt được, mặc dù $f$ không nhất thiết lồi. Với cặp ở trên, $p = f(1, 0) = 0$ và $(\lambda, \gamma) = (2, 0)$ tối ưu với $d$, nên $p = d = 0$.

## Các quy hoạch tuyến tính bền vững

Trong một quy hoạch tuyến tính, có thể ta chỉ biết dữ liệu sai khác một lượng nào đó. Một **quy hoạch tuyến tính bền vững** đòi hỏi mỗi ràng buộc đúng với mọi dữ liệu trong một tập:
$$ \min \{ c^{\mathsf T} x : a_i^{\mathsf T} x \le \beta_i \text{ với mọi } a_i \in U_i , \ i = 1, \dots, m \} . $$
Sai số trong $\beta_i$ có thể chuyển vào $a_i$ nhờ biến phụ $x_{n+1} = -1$.

::: proposition prop:cprg-robust-lp (Ràng buộc bền vững với các ellipsoid) {lean="none: Mathlib không có các quy hoạch bền vững"}
Cho $\bar a \in \mathbb{R}^n$, cho $P$ là một ma trận thực cỡ $n \times k$ có hạng bất kỳ, và cho $U = \{ \bar a + P u : \lVert u \rVert \le 1 \}$. Khi đó $a^{\mathsf T} x \le \beta$ với mọi $a \in U$ khi và chỉ khi
$$ \bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le \beta , \quad \text{tức là} \quad (P^{\mathsf T} x, \beta - \bar a^{\mathsf T} x) \in \mathbb{L}^{k+1} . $$
Vậy một quy hoạch tuyến tính bền vững với các tập $U_i$ như vậy là một quy hoạch nón bậc hai.
:::

::: proof
$\max_{\lVert u \rVert \le 1} (\bar a + P u)^{\mathsf T} x = \bar a^{\mathsf T} x + \max_{\lVert u \rVert \le 1} u^{\mathsf T} P^{\mathsf T} x = \bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert$, theo bất đẳng thức Cauchy-Schwarz, với dấu bằng tại $u = P^{\mathsf T} x / \lVert P^{\mathsf T} x \rVert$ nếu $P^{\mathsf T} x \ne 0$.
:::

Tập $U$ là một ellipsoid có điểm trong khi $P$ có hạng $n$, và là một ellipsoid suy biến trong trường hợp còn lại (@fig:cprg-robust). Nếu $U$ không bị chặn, chẳng hạn $U = \{ \bar a + P u : u \in \mathbb{R}^k \}$, thì cận trên đúng bằng $+\infty$ trừ khi $P^{\mathsf T} x = 0$, và ràng buộc bền vững trở thành $P^{\mathsf T} x = 0$ và $\bar a^{\mathsf T} x \le \beta$.

::: figure fig:cprg-robust (Một ràng buộc bền vững) {fig=c17-cprg-robust}
(a) Các pháp vectơ $a$ lấp đầy elip $U$ quanh $\bar a = (1, 1)$ với $P = \operatorname{diag}(0.4, 0.2)$. (b) Các đường thẳng $a^{\mathsf T} x = 1$ với một vài $a$ trên biên của $U$, đường thẳng danh định $\bar a^{\mathsf T} x = 1$ vẽ nét đứt, và tập bền vững $\bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le 1$ được tô màu, với biên cong của nó.
:::

::: check chk:cprg-s-lemma
(a) Với cặp $f = -x_1^2 + x_2^2 - 2 x_1 + 3$, $g = 1 - \lVert x \rVert^2$, chứng minh rằng $\lambda = 1$ không phải là một chứng chỉ. (b) Tìm dạng bền vững của $a^{\mathsf T} x \le 2$ với mọi $a$ thỏa mãn $\lVert a - (1, 0) \rVert \le 1$. (c) Tính $W$ của @thm:cprg-dines với $A = I$ và $B = 0$ trong $\mathbb{R}^2$.
:::
