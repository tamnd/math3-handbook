---
title: "Lời giải"
source: content/N11-elliptic-equations/10-krylov-safonov/solutions.md
source_hash: "7bf7839d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eks-opening
1. Với mỗi $b > 0$. Với $b = 1$ ta được $\gamma = 1 - \frac12 = \frac12$ và $p < \frac{2}{3/2} = \frac43$.
2. Nguyên lý so sánh nói về các hàm thuộc lớp $C^2$ trong $U$, và phương trình phải đúng tại mọi điểm. Tại $0$, hàm $|x|^\gamma$ không khả vi. Trong $B_1 \setminus \{ 0 \}$ nguyên lý áp dụng được, nhưng ở đó biên có thêm điểm $0$, nơi $u = -1$.
3. Chỉ với $b = 0$. Với $b \ne 0$, các giới hạn của $A(x)$ dọc theo hai trục tọa độ không bằng nhau.
:::

::: answer chk:eks-abp
1. Với $|x|^2$, tập này rỗng: tại một điểm tiếp xúc, ma trận Hesse phải $\le 0$, nhưng nó bằng $2I$. Với $x_1$, tập này là $B_1$, vì chính đồ thị là một mặt phẳng.
2. Ở đầu chứng minh: tại những điểm mà $u > m \ge 0$, số hạng $cu$ không âm, và ta có thể bỏ nó đi.
3. Hàm $-u$ thỏa mãn $-A : D^2 (-u) + c(-u) \le -f \le f_-$. Vậy
$$ \min_{\bar U} u \ge - \max_{\partial U} u_- - C_n \, \frac{d}{a_0} \, \lVert f_- \rVert_{L^n(U)} . $$
4. Ta được $\max u \le C_n \, \frac{d}{a_0} \, |E|^{1/n}$.
:::

::: answer chk:eks-strong
1. Với mọi $p \ge 2$. Với $p = 1.5$, cận @eq:eks-uniform-sup không còn đúng, vì nguyên lý cực đại cần $u \in W^{2,2}$ bên trong $U$. Ước lượng @eq:eks-uniform-global vẫn đúng.
2. Áp dụng @prop:eks-abp-drift với $f = 0$ cho $u$ và cho $-u$, ta được $\max u \le \max_{\partial U} g_+$ và $\max (-u) \le \max_{\partial U} g_-$.
3. Với $u \in W^{2,p}(U)$ và một ma trận $A$ chỉ liên tục, $\operatorname{div}(A \nabla u)$ không nhất thiết là một hàm. Vậy toán tử này không đưa $X$ vào $L^p(U)$.
:::

::: answer chk:eks-measure
1. Giả sử $x_0 \le y$; trường hợp còn lại là đối xứng. Trên $[-2, y]$, đồ thị nằm phía trên đoạn thẳng từ $(-2, 0)$ đến $(y, u(y))$. Vậy $1 \ge u(x_0) \ge \frac{x_0 + 2}{y + 2} \, u(y)$ và $u(y) \le \frac{y + 2}{x_0 + 2} \le \frac{3.5}{0.5} = 7$.
2. Hàm $\varphi$ không bị chặn và không thuộc lớp $C^2$ tại $0$. Không có $M$, và $-A : D^2 \varphi \to -\infty$ tại $0$, mặc dù $w = \varphi - u$ có giá trị lớn nhất $\infty$ ở đó. Vì thế nguyên lý cực đại không áp dụng được cho $w$.
3. Có. Chứng minh cho $\frac12 \le C_* C_\varphi \, |\{ u < M \} \cap Q_1|^{1/p}$ với hằng số mới $C_*$. Vậy $\varepsilon_0$ và $\mu$ là các số dương khác, và chuẩn của $f_-$ là chuẩn của $L^p$. Điều quan trọng duy nhất là tích phân trong cận này lấy trên tập mà $w > 0$.
:::

::: answer chk:eks-covering
1. Các khoảng nhị phân với $|E \cap Q| > \frac12 |Q|$ là $[0, \frac14]$ và mọi khoảng nằm trong nó. Khoảng $[0, \frac12]$ có đúng một nửa. Các khoảng mẹ là $[0, \frac12]$ và các khoảng nhỏ hơn, nên $G = [0, \frac12]$. Ở đây $|E| = \frac12 |G|$.
2. Hàm $v$ sau khi đổi tỉ lệ là nghiệm của một phương trình với ma trận $A(y_0 + 2^{-i} y)$. Mỗi hình lập phương cho một ma trận khác.
3. Ta có $N = 0$, nên $|\{ u > t \} \cap Q_1| = 0$ với mọi $t > 0$. Vì $u$ liên tục, $u = 0$ trong $Q_1$.
:::

::: answer chk:eks-harnack
1. Ước lượng về sự giảm được dùng cho $v$, một bội của $\nu h - u$ sau một phép thay đổi tỉ lệ. Hàm này chỉ thỏa mãn giả thiết của @thm:eks-weak-harnack nếu ta cũng biết $-A : D^2 u \le f$.
2. Ta có $\theta = \max(\frac{8}{10}, \frac34) = 0.8$ và $\gamma = \log_2 1.25 = 0.322$.
3. Với mỗi $R$ ta có $\sup_{B_R} u \le C \inf_{B_R} u \le C u(0) = 0$.
:::

::: answer chk:eks-nonlinear
1. Hàm thứ nhất, với $a_0 = a_1 = 1$. Hàm thứ hai, với $a_0 = \frac12$ và $a_1 = \frac32$, vì $F_{ij}(N) = (1 + \frac12 \cos(\operatorname{tr} N)) \, \delta_{ij}$. Hàm thứ ba thì không: tại $N = 0$, mọi $F_{ij}$ đều bằng $0$ khi $n \ge 2$.
2. Giá trị là $5 \cdot 3 + 1 \cdot (-1) = 14$.
3. Theo @eq:eks-difference, $w = u - v$ thỏa mãn $A : D^2 w = 0$ trong $U$ với một ma trận $A$ đo được có các cận $a_0$ và $a_1$, và $w = 0$ trên $\partial U$. Theo @cor:eks-uniqueness, $w = 0$.
:::

::: answer chk:eks-computing
1. Ta có $a_{12} = -1$, nên các trọng số là $1$, $2$, $0$ và $1$.
2. Với mọi $\kappa \ge 1$: $a_{11} = a_{22} = \frac{\kappa + 1}{2}$ lớn hơn $a_{12} = \frac{\kappa - 1}{2}$.
3. Sai số bằng $0$, vì mọi đạo hàm cấp bốn đều bằng $0$.
4. Khi đó $E$ là hằng số $\beta(0) = \max u$, trong đó giá trị lớn nhất lấy trên mọi điểm đã cho. Số đếm được là $1$ nếu giá trị lớn nhất trên các điểm trong lớn hơn giá trị lớn nhất trên các điểm biên, và là $0$ nếu không.
:::

## Bài tập

::: solution exr:eks-four-dimensions
Ta có $\gamma = 1 - \frac36 = \frac12$ và $p < \frac{4}{3/2} = \frac83$. Nói chung, ngưỡng là $\frac{4(1 + b)}{4 + b}$. Nó lớn hơn $3$ khi và chỉ khi $4 + 4b > 12 + 3b$, tức là $b > 8$.
:::

::: solution exr:eks-cosine
Hàm $u$ chẵn, nên ta xét $y \ge 0$. Với $y > \frac\pi2$ ta có $u'' > 0$, và $y$ không phải là điểm tiếp xúc. Với $0 \le y \le \frac\pi2$, gọi $l$ là tiếp tuyến tại $y$. Trên $[-\frac\pi2, \frac\pi2]$ hàm $u$ lõm, nên $u \le l$. Trên $[\frac\pi2, 3]$ hàm $u$ lồi, nên $u - l$ đạt giá trị lớn nhất tại một đầu mút. Vậy ở phía bên phải, mọi thứ phụ thuộc vào đầu mút $3$. Điều kiện là
$$ q(y) = \cos y - (3 - y) \sin y - \cos 3 \ge 0 . $$
Ở phía bên trái, $l \ge u(y) \ge 0 \ge u$ đúng với $x \le -\frac\pi2$, vì $l$ giảm. Ta có $q'(y) = -(3 - y) \cos y < 0$ với $y < \frac\pi2$, $q(0) > 0$ và $q(\frac\pi2) < 0$. Vậy có đúng một không điểm $y_*$, và một máy tính bỏ túi cho $q(0.87) = 0.007$ và $q(0.875) = -0.00004$. Tập tiếp xúc là $[-y_*, y_*]$ với $y_* = 0.87$.

Các độ dốc $-\sin y$ tại các điểm tiếp xúc lấp đầy $[-0.77, 0.77]$. Ở đây $m = 0$, $M = 1$ và $d = 6$, nên @eq:eks-slopes chỉ bảo đảm $(-\frac16, \frac16)$.
:::

::: solution exr:eks-means
1. Các giá trị riêng $\lambda_i \ge 0$ của $M$ có tích $\det M$ và tổng $\operatorname{tr} M$. Vậy đây là bất đẳng thức giữa trung bình nhân và trung bình cộng. Hai vế bằng nhau khi và chỉ khi mọi $\lambda_i$ bằng nhau, tức là $M = \lambda I$.
2. Ma trận $A = (\det M)^{1/n} M^{-1}$ có $\det A = 1$ và $\operatorname{tr}(AM) = n (\det M)^{1/n}$. Với mỗi $M > 0$ có một $A$ cho đẳng thức trong @eq:eks-det-trace. Vậy với $M > 0$ ta có $n (\det M)^{1/n} = \min \{ \operatorname{tr}(AM) : A > 0, \ \det A = 1 \}$.
:::

::: solution exr:eks-classify
Các phương trình 1 và 4 tuyến tính theo các đạo hàm cấp hai. Chúng không phải là phương trình phi tuyến hoàn toàn.

Phương trình 2 là phi tuyến hoàn toàn. Vế trái là toán tử Bellman với các ma trận $I$ và $\operatorname{diag}(2, 1)$. Toán tử này không thuộc lớp $C^1$, nhưng bất đẳng thức cho các hiệu đúng với $a_0 = 1$ và $a_1 = 2$.

Phương trình 3 là $\det D^2 u = 1$. Nó là phi tuyến hoàn toàn, và nó eliptic với $u$ lồi. Không có cận đều: ma trận của các $F_{ij}$ tại $N = \operatorname{diag}(s, \frac1s)$ là $\operatorname{diag}(\frac1s, s)$.
:::

::: solution exr:eks-nonuniqueness
1. Ta có $\gamma < 1$ vì $1 + b > 0$, và $\gamma > 0$ khi và chỉ khi $1 + b > n - 1$. Với $e = \frac{x}{|x|}$ ta được $A e = (1 + b) e$, và $A \xi = \xi$ với $\xi \perp e$.
2. Ta có $\nabla |x|^\gamma = \gamma |x|^{\gamma - 2} x$, và các đạo hàm cấp hai lập thành ma trận $\gamma |x|^{\gamma - 2} \big( I + (\gamma - 2) \, e \otimes e \big)$. Ma trận này có giá trị riêng $\gamma (\gamma - 1) |x|^{\gamma - 2}$ ứng với $e$ và $\gamma |x|^{\gamma - 2}$ ứng với $\xi \perp e$. Vết của tích với $A$ bằng $(1 + b)$ lần giá trị thứ nhất cộng với $n - 1$ lần giá trị thứ hai.
3. Giả sử $(2 - \gamma) p < n$. Khi đó cũng có $(1 - \gamma) p < n$, và áp dụng @prop:esb-powers với $a = -\gamma$, ta được $|x|^\gamma \in W^{1,p}(B_1)$ với gradient ở trên. Đặt $v = \gamma |x|^{\gamma - 2} x_i$. Bên ngoài $0$, hàm $v$ trơn, $|v| \le |x|^{\gamma - 1}$ và $|\nabla v| \le C |x|^{\gamma - 2}$, và hàm cuối cùng này thuộc $L^p(B_1)$. Với $\chi \in C_c^\infty(B_1)$, ta tích phân từng phần trong $B_1 \setminus B_r$. Số hạng biên không vượt quá $C r^{n-1} r^{\gamma - 1}$, và số này tiến tới $0$, vì $n - 2 + \gamma > 0$. Vậy các đạo hàm bên ngoài $0$ là các đạo hàm yếu của $v$ trong $B_1$. Ngược lại, một đạo hàm yếu cấp hai trùng với đạo hàm cổ điển bên ngoài $0$. Ma trận các đạo hàm cấp hai có chuẩn $\ge c \, |x|^{\gamma - 2}$ với $c = \gamma (1 - \gamma) > 0$, và hàm này không thuộc $L^p(B_1)$ khi $(2 - \gamma) p \ge n$.
:::

::: solution exr:eks-one-dimension
1. Giả sử $M = \max u - m > 0$ và $u(x_0) = m + M$. Gọi $(\alpha, \beta)$ là khoảng lớn nhất chứa $x_0$ mà trong đó $u > m$. Khi đó $u(\alpha) = u(\beta) = m$. Theo định lý giá trị trung bình, có $\xi_1 \in (\alpha, x_0)$ và $\xi_2 \in (x_0, \beta)$ với $u'(\xi_1) = \frac{M}{x_0 - \alpha}$ và $u'(\xi_2) = -\frac{M}{\beta - x_0}$. Vậy
$$ \frac{4M}{d} \le \frac{M}{x_0 - \alpha} + \frac{M}{\beta - x_0} = \int_{\xi_1}^{\xi_2} (-u'') \, dx \le \frac{1}{a_0} \int_{\{ u > m \}} f_+ \, dx . $$
Bất đẳng thức thứ nhất đúng vì $\frac1s + \frac1t \ge \frac{4}{s + t}$ và $\beta - \alpha \le d$. Trong bất đẳng thức cuối, ta đã dùng $-u'' \le \frac{f}{a} \le \frac{f_+}{a_0}$.
2. Lấy $a = a_0$. Lấy một hàm hình mái nhà có độ cao $1$ tại $\frac d2$ và các hệ số góc $\pm \frac2d$, rồi làm tròn đỉnh trong một khoảng có độ dài $\varepsilon$, sao cho $u'$ liên tục và tuyến tính từng khúc. Khi đó $\int (-a_0 u'') \, dx = \frac{4 a_0}{d}$ và $\max u \ge 1 - \frac{\varepsilon}{d}$. Cho $\varepsilon \to 0$, ta thấy không thể có hằng số nào nhỏ hơn.
3. Định lý cho $C_1 \frac{d}{a_0} = \frac{d}{2 a_0}$, gấp đôi hằng số này.
:::

::: solution exr:eks-small-volume
Từ phương trình ta được hầu khắp nơi
$$ -A : D^2 u + b \cdot \nabla u + c_+ u = Lu + c_- u \le c_- u_+ . $$
Trong toán tử ở vế trái, hệ số của $u$ là $c_+ \ge 0$. Áp dụng @prop:eks-abp-drift với $m = 0$, ta được
$$ \max_{\bar U} u_+ \le C d \, \lVert c_- u_+ \rVert_{L^n(U)} \le \Big( C d \, |U|^{1/n} \sup_U c_- \Big) \max_{\bar U} u_+ . $$
Số trong ngoặc nhỏ hơn $1$. Vậy $\max u_+ = 0$.
:::

::: solution exr:eks-approximation
1. Ta có $D^2 v = -2 \kappa I$ và $\operatorname{tr} A = n + b$. Vậy $\kappa = \frac{1}{2(n + b)}$.
2. Ma trận $A_k$ trơn, với các giá trị riêng nằm giữa $1$ và $1 + b$. Vậy $u_k$ tồn tại theo @thm:eks-solvability, chẳng hạn trong $W^{2,2n}(B_1)$. Hiệu $w = u_k - v$ thỏa mãn
$$ -A_k : D^2 w = 1 - \frac{\operatorname{tr} A_k}{n + b} = \frac{b \, (1 - \psi(k |x|))}{n + b} . $$
Vế phải nằm giữa $0$ và $1$, và bằng $0$ khi $|x| \ge \frac1k$. Áp dụng @thm:eks-abp cho $w$ và $-w$, với $d = 2$ và $a_0 = 1$, ta được
$$ \max |u_k - v| \le 2 \, C_n \, |B_{1/k}|^{1/n} = 2 \, C_n \, \omega_n^{1/n} \, \frac1k = \frac{2}{nk} . $$
3. Phép xấp xỉ chọn $t = 0$, ứng với hàm duy nhất trong số đó thuộc $W^{2,n}(B_1)$. Sai số trong phương trình có độ lớn cỡ $1$ trên một tập có độ đo nhỏ. Nó nhỏ trong $L^n$, và chuẩn này kiểm soát nghiệm với một hằng số chung cho mọi $k$. Với $|x|^\gamma$, sai số trong phương trình không nhỏ trong $L^n$, như @ex:eks-power-holder cho thấy.
:::

::: solution exr:eks-line
1. Ta có $|E| = \frac38 \le \frac12$. Tập $E$ chiếm $\frac12$ khoảng $[0, \frac12]$, chiếm $\frac14$ khoảng $[\frac12, 1]$, và chiếm $\frac12$ khoảng $[\frac12, \frac34]$. Không khoảng nào trong số này đầy hơn một nửa. Các khoảng đầy lớn nhất là $[0, \frac14]$ và $[\frac12, \frac58]$, với các khoảng mẹ $[0, \frac12]$ và $[\frac12, \frac34]$. Các khoảng nhị phân nhỏ hơn trong $E$ có khoảng mẹ nằm trong các tập này. Vậy $G = [0, \frac34]$, và $|E| = \frac38 = \frac12 |G|$. Ở đây có đẳng thức.
2. Lấy $E = G = [0, 1]$. Điều kiện về các khoảng mẹ đúng, vì $G$ là toàn bộ khoảng, nhưng $|E| = 1 > \frac12 |G|$.
:::

::: solution exr:eks-liouville
1. Cố định $x$ và $y$, và lấy $R > |x| + |y|$. Áp dụng @thm:eks-holder với $x_0 = 0$ và $f = 0$, ta được
$$ |u(x) - u(y)| \le C \, \Big( \frac{|x - y|}{R} \Big)^\gamma K \, (1 + 2R)^\beta \to 0 \qquad (R \to \infty) . $$
2. Đặt $m = \inf u$. Hàm $u - m$ là một nghiệm không âm. Theo @thm:eks-harnack
$$ \sup_{B_R} (u - m) \le C \inf_{B_R} (u - m) . $$
Vế phải tiến tới $0$ khi $R \to \infty$, còn vế trái tăng theo $R$. Vậy $u = m$.
:::

::: solution exr:eks-flat-boundary
1. Lấy $v \in W^{1,n}(B_2^+)$. Với $\chi \in C_c^\infty(B_2)$, đặt $\chi_\pm = \chi \pm \chi \circ S$ trong $B_2^+$. Ta cần hai điều.

   *Thác triển chẵn.* Với $\tilde v = v \circ S$ bên dưới mặt phẳng, ta có $\int_{B_2} \tilde v \, \partial_n \chi \, dx = \int_{B_2^+} v \, \partial_n \chi_- \, dx$. Vì $\chi_- = 0$ trên phần biên phẳng, ta có thể tích phân từng phần mà không có số hạng biên. Với $i < n$ ta có $\int_{B_2} \tilde v \, \partial_i \chi \, dx = \int_{B_2^+} v \, \partial_i \chi_+ \, dx$, và $\partial_i$ là đạo hàm theo phương tiếp tuyến, nên không có số hạng biên. Vậy $\tilde v \in W^{1,n}(B_2)$.

   *Thác triển lẻ.* Nếu $v$ có vết $0$ trên phần biên phẳng, lập luận tương tự dùng được cho $\tilde v = -v \circ S$ bên dưới mặt phẳng, vì các số hạng biên chứa $v$ nên bằng $0$.

   Hàm $u$ có vết $0$. Vậy $\tilde u \in W^{1,n}(B_2)$, trong đó $\partial_i \tilde u$ với $i < n$ là thác triển lẻ của $\partial_i u$, và $\partial_n \tilde u$ là thác triển chẵn của $\partial_n u$. Với $i < n$, hàm $\partial_i u$ cũng có vết $0$. Thật vậy, với $\chi \in C_c^\infty(B_2)$
$$ \int_{B_2^+} \partial_i u \, \partial_n \chi \, dx = -\int_{B_2^+} u \, \partial_{in} \chi \, dx = \int_{B_2^+} \partial_n u \, \partial_i \chi \, dx = -\int_{B_2^+} \partial_{in} u \, \chi \, dx , $$
và theo @cor:esb-green, tích phân đầu và tích phân cuối sai khác nhau đúng bằng tích phân của $\partial_i u \, \chi$ trên phần biên phẳng. Vậy mọi đạo hàm cấp một của $\tilde u$ thuộc $W^{1,n}(B_2)$.
2. Bên dưới mặt phẳng, $D^2 \tilde u(x) = -S \, D^2 u(Sx) \, S$. Vậy $-\tilde A : D^2 \tilde u = \tilde f$ với $\tilde A(x) = S A(Sx) S$ và $\tilde f(x) = -f(Sx)$ khi $x_n < 0$. Ma trận $S$ trực giao, nên $\tilde A(x)$ có các giá trị riêng của $A(Sx)$.
3. Khẳng định của @thm:eks-holder đúng với $\tilde u$ trong $B_2$. Ta có $\sup_{B_2} |\tilde u| = \sup_{B_2^+} |u|$ và $\lVert \tilde f \rVert_{L^n(B_2)} \le 2 \lVert f \rVert_{L^n(B_2^+)}$.
4. Nói chung là không. Các phần tử $a_{in}$ với $i < n$ đổi dấu tại mặt phẳng. Chúng chỉ liên tục ở đó nếu chúng bằng $0$ trên mặt phẳng. Các ước lượng Schauder cần các hệ số liên tục Hölder, nên ở đó phép phản xạ chỉ dùng được với các ma trận đặc biệt như $I$. Trong chương này, một bước nhảy của các hệ số không gây hại gì.
:::

::: solution exr:eks-drift
1. Tại một điểm tiếp xúc $-D^2 u \ge 0$, nên $-A : D^2 u \ge 0$. Vì $cu \ge 0$ tại những điểm mà $u > m$, ta có $-A : D^2 u \le f_+ + |b| \, |\nabla u|$. Dùng $(s + t)^n \le 2^{n-1} (s^n + t^n)$, ta được
$$ (-A : D^2 u)^n \le 2^{n-1} \Big( \frac{f_+^n}{\mu^n} \, \mu^n + |b|^n \, |\nabla u|^n \Big) , $$
và ta thay $\mu^n$ và $|\nabla u|^n$ bằng tổng của chúng.
2. Gọi $E$ là tập các điểm này. Theo @eq:eks-slopes, @eq:eks-area, @eq:eks-det-trace và phần 1
$$ \int_{B_{M/d}} g(p) \, dp \le \int_E g(\nabla u) \, \Big( \frac{-A : D^2 u}{n a_0} \Big)^n dx \le \frac{2^{n-1}}{(n a_0)^n} \int_U \Big( \frac{f_+^n}{\mu^n} + |b|^n \Big) dx \le K . $$
Trong tọa độ cực, với $R = \frac Md$, vế trái bằng
$$ n \omega_n \int_0^R \frac{r^{n-1}}{r^n + \mu^n} \, dr = \omega_n \log \Big( 1 + \frac{R^n}{\mu^n} \Big) . $$
Từ đó ta tìm được cận cho $M$. Nếu $f_+ \ne 0$, ta lấy $\mu = \lVert f_+ \rVert_{L^n(U)}$. Nếu $f_+ = 0$, ta cho $\mu \to 0$.
3. Lấy $\delta$, $V$ và $u_\varepsilon$ từ chứng minh của @thm:eks-abp. Trên tập $E_\varepsilon$
$$ -A : D^2 u_\varepsilon + b \cdot \nabla u_\varepsilon \le f_+ + h_\varepsilon , \qquad h_\varepsilon = \sqrt n \, a_1 \, |D^2 u - D^2 u_\varepsilon| + |b| \, |\nabla u - \nabla u_\varepsilon| . $$
Phần 1 và phần 2 đúng với $u_\varepsilon$ trong $V$, với $f_+ + h_\varepsilon$ thay cho $f_+$. Vậy
$$ M - 3 \delta \le C d \, \big( \lVert f_+ \rVert_{L^n(U)} + \lVert h_\varepsilon \rVert_{L^n(V)} \big) , $$
với một hằng số $C$ chỉ phụ thuộc vào $n$, $a_0$ và $\lVert b \rVert_{L^n(U)}$. Vì $b$ bị chặn và $u_\varepsilon \to u$ trong $W^{2,n}(V)$, chuẩn cuối cùng tiến tới $0$. Ở bước này ta cần cận của $b$. Hằng số $C$ không chứa cận đó.
:::

::: solution exr:eks-c1-proof
1. Đặt $\rho_0 = \frac{t - s}{4}$, sao cho $B_{2 \rho_0}(z) \subset B_{t'}$ với $z \in B_s$. Với $|h|$ nhỏ, hàm $w_h$ thuộc lớp $C^2$ trên $\bar B_{t'}$. Theo @eq:eks-difference, nó thỏa mãn $A_h : D^2 w_h = 0$ với các cận $a_0$ và $a_1$. Áp dụng @thm:eks-holder trong $B_{2 \rho_0}(z)$, ta được
$$ |w_h(z) - w_h(y)| \le C \, \Big( \frac{|z - y|}{\rho_0} \Big)^\gamma \sup_{B_{t'}} |w_h| \qquad \text{với } y \in B_{\rho_0}(z) . $$
Với $y, z \in B_s$ và $|y - z| \ge \rho_0$, điều này cũng đúng với $C = 2$. Cho $h \to 0$. Khi đó $w_h \to \nabla u \cdot e$ đều trên $\bar B_{t'}$, vì $u \in C^2(B_1)$. Với $y$ và $z$ đã cho, ta lấy $e$ là hướng của $\nabla u(z) - \nabla u(y)$.
2. Gọi $e$ là hướng của $\nabla u(y)$. Theo định lý giá trị trung bình, có một điểm $\xi$ trên đoạn thẳng từ $y$ đến $y + \rho e$ với $\nabla u(\xi) \cdot e = \frac1\rho (u(y + \rho e) - u(y)) \le \frac2\rho S$. Cả hai điểm $y$ và $\xi$ nằm trong $B_t$. Vậy $|\nabla u(y)| = \nabla u(y) \cdot e \le \nabla u(\xi) \cdot e + \rho^\gamma [\nabla u]_t$.
3. Kết hợp hai phần trên với $\rho = \eta (t - s)$ và $\eta \le \frac14$, ta được
$$ [\nabla u]_s \le C \eta^\gamma \, [\nabla u]_t + \frac{2C}{\eta} \, (t - s)^{-1-\gamma} \, S . $$
Chọn $\eta$ với $C \eta^\gamma \le \frac12$. Hàm $s \mapsto [\nabla u]_s$ bị chặn trên $[\frac12, \frac34]$, vì $\nabla u$ liên tục Lipschitz trên $\bar B_{3/4}$. Áp dụng @lem:esc-absorb với số mũ $1 + \gamma$, ta được $[\nabla u]_{1/2} \le C S$.
4. Lấy $y \in B_{1/2}$, và lấy $e$ như trong phần 2. Trên đoạn thẳng từ $0$ đến $\frac14 e$ có một điểm $\xi$ với $\nabla u(\xi) \cdot e = 4 \, (u(\frac14 e) - u(0)) \le 8S$. Vì $|y - \xi| < 1$, ta có $|\nabla u(y)| \le 8S + [\nabla u]_{1/2}$.
:::

::: solution exr:eks-plane
1. Ta có $\Delta w - \theta A : D^2 w = (I - \theta A) : D^2 w$, và theo bất đẳng thức Cauchy-Schwarz, giá trị tuyệt đối của biểu thức này không vượt quá $|I - \theta A| \, |D^2 w|$. Với các giá trị riêng $\lambda$ và $\kappa$ của $A$
$$ |I - \theta A|^2 = 2 - 2 \theta \operatorname{tr} A + \theta^2 |A|^2 = 2 - \frac{(\operatorname{tr} A)^2}{|A|^2} = \frac{(\lambda - \kappa)^2}{\lambda^2 + \kappa^2} = 1 - \frac{2}{\frac\lambda\kappa + \frac\kappa\lambda} . $$
Số này lớn nhất khi tỉ số lớn nhất, tức là khi tỉ số bằng $\frac{a_1}{a_0}$, và khi đó nó bằng $q^2$.
2. Áp dụng @eq:edq-convex cho hàm $w$ với $f = -\Delta w$, ta được
$$ \lVert D^2 w \rVert \le \lVert \Delta w \rVert \le \lVert \theta A : D^2 w \rVert + q \, \lVert D^2 w \rVert . $$
3. Đặt $X = H^2(U) \cap H_0^1(U)$. Theo cùng định lý đó và bất đẳng thức Poincaré, $\lVert D^2 w \rVert$ là một chuẩn trên $X$ tương đương với chuẩn của $H^2(U)$, nên $X$ đầy đủ với chuẩn này. Với $w \in X$, gọi $Tw = u \in X$ là nghiệm của $-\Delta u = \theta f + \theta A : D^2 w - \Delta w$. Vế phải thuộc $L^2(U)$, vì $\theta$ bị chặn. Với $w_1, w_2 \in X$
$$ \lVert D^2 (Tw_1 - Tw_2) \rVert \le \lVert (\theta A - I) : D^2 (w_1 - w_2) \rVert \le q \, \lVert D^2 (w_1 - w_2) \rVert . $$
Vậy $T$ là một ánh xạ co và có đúng một điểm bất động. Đẳng thức $Tu = u$ có nghĩa là $\theta f + \theta A : D^2 u = 0$, và $\theta > 0$.
4. Ở đây $\operatorname{tr} A = 3 + b$ và $|A|^2 = 2 + (1 + b)^2$. Điều kiện là $(3 + b)^2 > 2 \, \big( 2 + (1 + b)^2 \big)$, tức là $b^2 - 2b - 3 < 0$, hay $b < 3$. Hàm đó thuộc $W^{2,2}(B_1)$ nếu $2 < \frac{3(1 + b)}{3 + b}$, tức là $b > 3$. Vậy trong họ này điều kiện Cordes là chặt: với $b < 3$, nghiệm là duy nhất trong $H^2 \cap H_0^1$, còn với $b > 3$ thì không.
:::

::: solution exr:eks-hitting
1. Giả sử $w(x_0) < \frac1M$ với một $x_0 \in Q_3$ nào đó. Khi đó $x_0 \notin F$. Đặt $W = \varphi - M w$ trong tập mở $B \setminus F$, với $\varphi$ từ @lem:eks-barrier. Trên $\partial B$ ta có $W = \varphi \le 0$, và trên $F$ ta có $W = \varphi - M \le 0$. Nhưng $W(x_0) > 2 - 1 = 1$. Như trong chứng minh của @lem:eks-measure, từ @thm:eks-abp ta được
$$ 1 \le C_* C_\varphi \, |Q_1 \setminus F|^{1/n} . $$
Vậy $|Q_1 \setminus F| \ge (C_* C_\varphi)^{-n} \ge \mu$, và $|F| \le 1 - \mu$.
2. Phần 1 có một dạng tổng quát hơn. Giả sử $v \ge 0$ liên tục trên $Q_{4 \sqrt n}$, $F'$ là một tập đóng, $v \ge M$ trên $F'$, và $v$ thỏa mãn một phương trình $A' : D^2 v = 0$ bên ngoài $F'$, với các cận $a_0$ và $a_1$. Nếu $\min_{Q_3} v \le 1$ thì $|\{ v < M \} \cap Q_1| \ge \mu$. Chứng minh giống chứng minh của bổ đề, dùng cho $W = \varphi - v$ trong $B \setminus F'$: tại những điểm mà $W > 0$, ta có $v < \varphi \le M$.

   Hình lập phương $Q_{4 \sqrt n}$ nằm trong $\bar B_{2n}$. Lấy $\lambda \ge 1$ với $\lambda \min_{Q_3} w \le 1$. Ta chứng tỏ $|\{ \lambda w > M^k \} \cap Q_1| \le (1 - \mu)^k$ với mọi $k \ge 1$ mà $M^k \le \lambda$. Chứng minh của @eq:eks-induction dùng được mà không cần thay đổi: hàm $v(y) = M^{-(k-1)} \lambda w(y_0 + 2^{-i} y)$ bằng $M^{-(k-1)} \lambda \ge M$ tại những điểm tương ứng với các điểm của $F$. Nếu $M^k < \lambda$ thì $F$ là một phần của $\{ \lambda w > M^k \}$, và do đó $\eta \le (1 - \mu)^k$.

   Bất đẳng thức này chặn $k$, nên nó chặn $\lambda$. Nói riêng, $\min_{Q_3} w > 0$, vì nếu $w(x) = 0$ thì mọi $\lambda$ đều được phép. Nếu $\min_{Q_3} w = 1$ thì không có gì phải chứng minh. Nếu không, ta lấy $\lambda = (\min_{Q_3} w)^{-1}$ và số $k \ge 0$ lớn nhất với $M^k < \lambda$. Khi đó $\lambda \le M^{k+1}$ và $k \le \frac{\log \eta}{\log(1 - \mu)}$. Với $\varepsilon$ từ chứng minh của @thm:eks-weak-harnack
$$ \min_{Q_3} w \ge \frac{1}{M^{k+1}} \ge \frac{1}{M} \, \eta^{1/\varepsilon} = c . $$
3. Một trong hai tập $\{ u \ge \frac12 \}$ và $\{ u \le \frac12 \}$ có độ đo ít nhất là $\frac12$ trong $Q_1$. Trong trường hợp thứ nhất, dùng @eq:eks-decay với $R = 1$, $f = 0$ và mỗi $t < \frac12$, ta được $\frac12 \le C \, (N / t)^\varepsilon$ với $N = \min_{Q_3} u$. Cho $t \to \frac12$, ta được $u \ge c = \frac12 (2C)^{-1/\varepsilon}$ trên $Q_3$. Trong trường hợp thứ hai, ta dùng $1 - u$ và được $u \le 1 - c$ trên $Q_3$. Vậy trong cả hai trường hợp, dao độ trên $Q_3$ không vượt quá $1 - c$. Như vậy ta được một dạng của @eq:eks-osc mà không cần bất đẳng thức Harnack, và ta chỉ cần một cận dưới cho các tập có độ đo dương. Nói theo ngôn ngữ của các đường đi: từ mỗi điểm của $Q_3$, đường đi chạm vào một tập chiếm một nửa $Q_1$ với một xác suất không nhỏ.
:::

::: solution exr:eks-two-limits
1. Theo @thm:eks-abp, $|u_k| \le \max_{\partial U} |g| + C_n \frac{d}{a_0} \lVert f \rVert_{L^n(U)}$ với mọi $k$. Theo @thm:eks-holder, các hàm $u_k$ có một cận Hölder chung trên mỗi tập con compact. Từ định lý Arzelà-Ascoli và một dãy đường chéo, ta được khẳng định.
2. Ta có $-A_k : D^2 (u - u_k) = (A - A_k) : D^2 u$ hầu khắp nơi. Vế phải tiến tới $0$ hầu khắp nơi, và giá trị tuyệt đối của nó không vượt quá $2 \sqrt n \, a_1 |D^2 u| \in L^n(U)$. Theo định lý hội tụ bị chặn, nó tiến tới $0$ trong $L^n(U)$. Hàm $u - u_k$ liên tục trên $\bar U$ và bằng $0$ trên $\partial U$. Vậy từ @thm:eks-abp ta được
$$ \max_{\bar U} |u - u_k| \le C_n \, \frac{d}{a_0} \, \lVert (A - A_k) : D^2 u \rVert_{L^n(U)} \to 0 . $$
3. Với $A$ này và các dữ liệu này, không có nghiệm nào trong $W^{2,n}(U)$. Nếu có một nghiệm như thế thì cả hai giới hạn đều bằng nó. Vậy định lý về tính duy nhất không bị ảnh hưởng, nhưng trong $W^{2,n}(U)$ có thể không có nghiệm nào. Với $U$ lồi trong mặt phẳng, theo phần 3 của @exr:eks-plane, với mỗi $A$ phương trình $-A : D^2 v = f + A : D^2 g$ có một nghiệm $v \in W^{2,2}(U) \cap H_0^1(U)$, và ta đặt $u = v + g$. Theo phần 2, mọi giới hạn trùng nhau.
:::

::: solution exr:eks-compute
Các ma trận lấy từ hàm `Field`, và `Oscillation` tính hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất trong một đĩa:

```go file=examples/N11/nondivergence/nondivergence.go region=field
// Field returns a matrix for each point: the eigenvalues are lo and hi, and the
// direction of hi is random.
func Field(n int, lo, hi float64, seed int64) func(i, j int) Matrix {
    r := rand.New(rand.NewSource(seed))
    m := make([]Matrix, (n+1)*(n+1))
    for k := range m {
        s, c := math.Sincos(math.Pi * r.Float64())
        m[k] = Matrix{hi*c*c + lo*s*s, (hi - lo) * s * c, hi*s*s + lo*c*c}
    }
    return func(i, j int) Matrix { return m[i*(n+1)+j] }
}

// Oscillation returns the largest minus the smallest value of u at the points
// at distance at most r from the point (i0, j0), in units of the grid.
func Oscillation(u [][]float64, i0, j0, r int) float64 {
    low, high := math.Inf(1), math.Inf(-1)
    for i := i0 - r; i <= i0+r; i++ {
        for j := j0 - r; j <= j0+r; j++ {
            if (i-i0)*(i-i0)+(j-j0)*(j-j0) <= r*r {
                low, high = math.Min(low, u[i][j]), math.Max(high, u[i][j])
            }
        }
    }
    return high - low
}
```

Với dung sai $10^{-8}$ và bốn trường ngẫu nhiên, các dao độ trong bốn đĩa là

| Trường | $2h$ | $4h$ | $8h$ | $16h$ |
| --- | --- | --- | --- | --- |
| 1 | $0.0741$ | $0.1477$ | $0.2914$ | $0.5585$ |
| 2 | $0.0738$ | $0.1471$ | $0.2903$ | $0.5544$ |
| 3 | $0.0736$ | $0.1468$ | $0.2896$ | $0.5538$ |
| 4 | $0.0733$ | $0.1462$ | $0.2888$ | $0.5545$ |

Lôgarit cơ số $2$ của các tỉ số là khoảng $1.00$, $0.98$ và $0.94$, với trung bình $0.97$. Vậy ta đọc được một số mũ gần $1$, tốt hơn nhiều so với số $\gamma$ nhỏ của @thm:eks-holder. Có hai lý do. Trong mặt phẳng, nghiệm có các đạo hàm cấp một liên tục Hölder với mọi $A$ [@nirenberg1953b]. Ngoài ra, một trường ngẫu nhiên và độc lập tại từng điểm tự san bằng khi lấy trung bình: trên thang lớn, bước ngẫu nhiên với các trọng số này trông giống bước ngẫu nhiên với một ma trận hằng. Định lý nói về trường xấu nhất, và một trường ngẫu nhiên còn xa mới là trường xấu nhất.
:::

::: solution exr:eks-lean-means
Thay $(1, 0)$ và $(0, 1)$ vào dạng toàn phương, ta được $a, c \ge 0$. Với $(-b, a)$ và $(c, -b)$ ta được $a (ac - b^2) \ge 0$ và $c (ac - b^2) \ge 0$. Nếu $a + c > 0$, từ đó suy ra $ac - b^2 \ge 0$. Nếu $a = c = 0$, vectơ $(1, -b)$ cho $-2b^2 \ge 0$. Khẳng định thứ hai suy ra từ $(a + c)^2 - 4 (ac - b^2) = (a - c)^2 + 4b^2$.

```lean
import Mathlib

/-- A symmetric 2 x 2 matrix with a quadratic form that is nowhere negative has a determinant
`≥ 0`, and twice the square root of the determinant is at most the trace. -/
theorem det_trace_two (a b c : ℝ) (h : ∀ x y : ℝ, 0 ≤ a * x ^ 2 + 2 * b * x * y + c * y ^ 2) :
    0 ≤ a * c - b ^ 2 ∧ 2 * Real.sqrt (a * c - b ^ 2) ≤ a + c := by
  have ha : 0 ≤ a := by linarith [h 1 0]
  have hc : 0 ≤ c := by linarith [h 0 1]
  have h1 : 0 ≤ (a + c) * (a * c - b ^ 2) := by linarith [h (-b) a, h c (-b)]
  have hd : 0 ≤ a * c - b ^ 2 := by
    rcases (add_nonneg ha hc).eq_or_lt with h0 | h0
    · have ha0 : a = 0 := by linarith
      have hc0 : c = 0 := by linarith
      subst ha0
      subst hc0
      linarith [h 1 (-b)]
    · exact nonneg_of_mul_nonneg_right h1 h0
  refine ⟨hd, ?_⟩
  have h2 : Real.sqrt (a * c - b ^ 2) ≤ (a + c) / 2 :=
    Real.sqrt_le_iff.mpr ⟨by linarith, by linarith [sq_nonneg (a - c), sq_nonneg b]⟩
  linarith
```
:::
