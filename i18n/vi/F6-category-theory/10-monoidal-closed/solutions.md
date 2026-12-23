---
title: Lời giải
source: content/F6-category-theory/10-monoidal-closed/solutions.md
source_hash: "9b5bbf76"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcc-opening
1. Cho $f \colon V \to W$ tuyến tính. Khi đó $f(\lambda(c \otimes v)) = f(c v) = c f(v) = \lambda((1_K \otimes f)(c \otimes v))$. Các tensor thuần sinh ra $K \otimes V$, nên $f \circ \lambda_V = \lambda_W \circ (1_K \otimes f)$.
2. Phép đổi chỗ cố định $e_1 \otimes e_1$ và $e_2 \otimes e_2$, và đổi chỗ $e_1 \otimes e_2$ với $e_2 \otimes e_1$. Ma trận của nó có các hàng $(1, 0, 0, 0)$, $(0, 0, 1, 0)$, $(0, 1, 0, 0)$ và $(0, 0, 0, 1)$.
3. Lấy $F(X) = X + 1$ và $G(X) = X \times \{0, 1\}$. Với $|X| = n$ hữu hạn, $|G(F(X))| = 2 n + 2$ và $|F(G(X))| = 2 n + 1$, nên hai hàm tử không đẳng cấu tại bất kỳ tập hữu hạn nào.
:::

::: answer chk:mcc-monoidal
1. $\alpha((a, b), c) = (a, (b, c))$, $\lambda(\ast, a) = a$ và $\rho(a, \ast) = a$. Trên $((a, \ast), b)$, vế trái của @eq:mcc-triangle cho $(a, (\ast, b))$ rồi $(a, b)$, còn vế phải cho $(a, b)$.
2. $A \otimes B = \begin{pmatrix} 1 B & 2 B \end{pmatrix}$, ma trận $2 \times 4$ với các hàng $(0, 1, 0, 2)$ và $(1, 0, 2, 0)$. Do đó nó là một cấu xạ từ $4 = 2 \cdot 2$ tới $2 = 1 \cdot 2$.
3. Cả ba đều là cấu xạ đồng nhất, $1_{a b c}$, $1_a$ và $1_a$, vì một phạm trù rời rạc không có cấu xạ nào khác.
:::

::: answer chk:mcc-coherence
1. Năm vật có $\frac{1}{5} \binom{8}{4} = 14$ cách đặt dấu ngoặc. Đường đi dài đi qua $((W X) Y) Z$, $(W (X Y)) Z$, $W ((X Y) Z)$ và $W (X (Y Z))$.
2. Vế trái gửi $(a \otimes c) \otimes b$ tới $a \otimes (c \otimes b)$ rồi tới $a \otimes c b$. Vế phải gửi nó tới $c a \otimes b$. Cả hai đều bằng $c (a \otimes b)$.
3. Cho $(F, \varphi, \varphi_0)$ và $(G, \psi, \psi_0)$ là lỏng, và đặt $\chi_{A, B} = G(\varphi_{A, B}) \circ \psi_{F(A), F(B)}$ và $\chi_0 = G(\varphi_0) \circ \psi_0$. Khi đó $\chi$ tự nhiên. Trong luật kết hợp cho $\chi$, ta chuyển $G(\varphi_{A, B}) \otimes 1$ qua $\psi$ nhờ tính tự nhiên của $\psi$, áp dụng $G$ vào luật cho $F$, rồi dùng luật cho $G$, và chuyển $\psi$ trở lại. Các luật đơn vị suy ra theo cùng cách.
:::

::: answer chk:mcc-braided
1. Vế trái gửi $((a, b), c)$ tới $(a, (b, c))$, $((b, c), a)$ và $(b, (c, a))$. Vế phải gửi nó tới $((b, a), c)$, $(b, (a, c))$ và $(b, (c, a))$.
2. $\sigma(u \otimes v) = v \otimes u$, $\sigma(v \otimes w) = - w \otimes v$, và vì $u \otimes w$ lẻ nên $\sigma(v \otimes (u \otimes w)) = - (u \otimes w) \otimes v$.
3. $\sigma_{1, A}(\ast, a) = (a, \ast)$, và $\rho_A^{-1}(\lambda_A(\ast, a)) = \rho_A^{-1}(a) = (a, \ast)$.
:::

::: answer chk:mcc-monoid-objects
1. Theo @thm:mcc-monoid-objects, đây là các vị nhóm $\{e, x\}$. Hoặc $x^2 = e$, cho $\mathbb{Z}/2$, hoặc $x^2 = x$, cho $\{1, 0\}$ với phép nhân. Do đó có hai vật vị nhóm, sai khác một đẳng cấu.
2. $K^{(M)}$ có cơ sở $e_1, e_x$ với $e_1 e_1 = e_1$, $e_1 e_x = e_x e_1 = e_x$ và $e_x e_x = e_1$. Đó là đại số nhóm của $\mathbb{Z}/2$, đẳng cấu với $K[t]/(t^2 - 1)$.
3. $T(\mu_X)$ cho $(2, \mu_X(2, (1, b))) = (2, (0, b))$, rồi $\mu_X$ cho $(2, b)$.
:::

::: answer chk:mcc-closed
1. $\varphi(h)(u)$ là dạng tuyến tính $v \mapsto u_1 v_1 + u_2 v_2$, tức là $u_1 e_1^\ast + u_2 e_2^\ast$ trong cơ sở đối ngẫu. Do đó ma trận của $\varphi(h)$ là ma trận đơn vị.
2. $\hat{f}(0) = (0, 1)$, $\hat{f}(1) = (1, 2)$ và $\hat{f}(2) = (2, 0)$.
3. $U \Rightarrow \varnothing$ là phần trong của $(-\infty, 0]$, tức là tập $(-\infty, 0)$. Hợp của nó với $U$ là $\mathbb{R} \setminus \{0\}$, nên luật $a \vee \neg a = 1$ không đúng.
:::

::: answer chk:mcc-lambda
1. Trong ngữ cảnh $y : B, x : A$, số hạng $\langle x, y \rangle$ là $\langle \pi_2, \pi_1 \rangle \colon [B] \times [A] \to [A] \times [B]$, và đáp án là chuyển vị của nó. Trong $\mathsf{Set}$, nó gửi $y$ tới ánh xạ $x \mapsto (x, y)$.
2. $[\operatorname{fst} \langle x, y \rangle] = \pi_1 \circ \langle \pi_1, \pi_2 \rangle = \pi_1 = [x]$.
3. Kiểu này cho $a \Rightarrow (b \Rightarrow a) = 1$ với cả bốn lựa chọn, vì $b \wedge a \le a$. Số hạng là cấu xạ duy nhất $1 \to 1$.
:::

## Bài tập

::: solution exr:mcc-set-sum
Các phần tử của $(A + B) + C$ là $(0, (0, a))$, $(0, (1, b))$ và $(1, c)$, và $\alpha$ gửi chúng tới $(0, a)$, $(1, (0, b))$ và $(1, (1, c))$. Các phép đơn vị là $\lambda(1, a) = a$ và $\rho(0, a) = a$. Đây là các ánh xạ đối tích của ví dụ thứ hai trong @sec:mcc-monoidal, nên đẳng thức ngũ giác đúng. Các phần tử của $(A + \varnothing) + B$ là $(0, (0, a))$ và $(1, b)$. Cả hai vế của @eq:mcc-triangle đều gửi chúng tới $(0, a)$ và $(1, b)$.
:::

::: solution exr:mcc-set-monoid
Phép lấy giá trị lớn nhất có tính kết hợp, và $\max(0, a) = \max(a, 0) = a$, nên ba phương trình đều đúng. Với phép lấy giá trị nhỏ nhất, $\min(0, 1) = 0 \ne 1$, nên luật đơn vị thứ nhất không đúng. Phép lấy giá trị nhỏ nhất có đơn vị là $2$.
:::

::: solution exr:mcc-set-hom
Ánh xạ $g \mapsto g(\ast)$ là một song ánh $B^1 \to B$. Có đúng một ánh xạ $A \to 1$ và đúng một ánh xạ $\varnothing \to B$. Tập $B^A$ có $3^2 = 9$ phần tử, và $\operatorname{ev}(g, 1) = g(1) = 0$.
:::

::: solution exr:mcc-discrete
Trên cấu xạ, $1_m \otimes 1_n = 1_{m n}$, nên $\otimes$ là một hàm tử. Vì $(m n) p = m (n p)$ và $e m = m = m e$, phép kết hợp và các phép đơn vị có thể lấy là cấu xạ đồng nhất, và khi đó tiên đề ngũ giác và tiên đề tam giác đúng. Một phép bện cần một cấu xạ $m n \to n m$, cấu xạ này chỉ tồn tại khi $m n = n m$, và khi đó nó là cấu xạ đồng nhất. Do đó một phép bện tồn tại khi và chỉ khi $M$ giao hoán. Mọi thành phần của nó đều là cấu xạ đồng nhất, nên nó duy nhất, và các tiên đề lục giác đúng.
:::

::: solution exr:mcc-set-pentagon
Với các ánh xạ $f$, $g$ và $h$, cả $(f \times (g \times h)) \circ \alpha$ lẫn $\alpha \circ ((f \times g) \times h)$ đều gửi $((a, b), c)$ tới $(f(a), (g(b), h(c)))$. Cho $\beta$ tự nhiên. Tại ba tập một phần tử chỉ có một ánh xạ, nên $\beta_{1, 1, 1} = \alpha_{1, 1, 1}$. Với $a \in A$, $b \in B$ và $c \in C$, ta cũng ký hiệu bằng $a, b, c$ các ánh xạ từ $1$. Tính tự nhiên cho
$$ \beta_{A, B, C}((a, b), c) = (a \times (b \times c))(\beta_{1, 1, 1}((\ast, \ast), \ast)) = (a, (b, c)) . $$
Cả hai vế của @eq:mcc-pentagon đều là phép biến đổi tự nhiên từ $((- \times -) \times -) \times -$ tới $- \times (- \times (- \times -))$, và cùng lập luận đó cho thấy chỉ có một phép biến đổi như vậy.
:::

::: solution exr:mcc-matrix-algebra
Phép nhân ma trận là song tuyến tính, nên theo @thm:tp-universal nó cho một ánh xạ tuyến tính $\mu$, với $\mu(E_{ij} \otimes E_{kl}) = E_{il}$ khi $j = k$ và bằng $0$ trong trường hợp còn lại. Đơn vị là $\eta(c) = c (E_{11} + E_{22})$. Khi đó $\mu(\eta(1) \otimes E_{kl}) = E_{kk} E_{kl} = E_{kl} = \lambda(1 \otimes E_{kl})$, và luật đơn vị phải cũng vậy.
:::

::: solution exr:mcc-cat-ccc
Đặt $\operatorname{ev}(F, a) = F(a)$ và $\operatorname{ev}(\theta, u) = \theta_{a'} \circ F(u) = F'(u) \circ \theta_a$ với $\theta \colon F \Rightarrow F'$ và $u \colon a \to a'$. Đây là hợp thành ngang của $\theta$ với $u$, trong đó $u$ được xem như một phép biến đổi tự nhiên giữa các hàm tử từ phạm trù một điểm. Do đó $\operatorname{ev}$ bảo toàn hợp thành theo @thm:fnt-interchange. Với $F \colon \mathcal{X} \times \mathcal{A} \to \mathcal{B}$, đặt $\hat{F}(x) = F(x, -)$, và với $v \colon x \to x'$, cho $\hat{F}(v)$ có các thành phần $F(v, 1_a)$. Khi đó $\operatorname{ev} \circ (\hat{F} \times 1) = F$, và phương trình này xác định $\hat{F}$ trên vật và trên cấu xạ.
:::

::: solution exr:mcc-sign-unique
Trên $V_i \otimes W_j$, ánh xạ $\sigma$ bằng $c^{i j}$ nhân với phép đổi chỗ, và $c \ne 0$, nên nó là một đẳng cấu. Nó tự nhiên vì các cấu xạ bảo toàn bậc. Trong tiên đề lục giác thứ nhất trên $(a \otimes b) \otimes c$ với các nhân tử thuần nhất, vế trái cho thừa số $c^{|a| \, |b \otimes c|}$ còn vế phải cho $c^{|a| |b|} c^{|a| |c|}$. Với ba vectơ lẻ, $|b \otimes c| = 0$, nên các thừa số là $1$ và $c^2$. Ngược lại, nếu $c^2 = 1$ thì $c^k$ chỉ phụ thuộc vào $k$ modulo $2$, nên cả hai tiên đề lục giác đều đúng. Do đó $c = 1$ cho phép đổi chỗ và $c = -1$ cho quy tắc dấu.
:::

::: solution exr:mcc-zero-initial
Theo @eq:mcc-closed, $\mathcal{C}(0 \times X, Y) \cong \mathcal{C}(0, Y^X)$ có một phần tử, nên $0 \times X$ là vật đầu. Cho $f \colon X \to 0$. Khi đó $\pi_1 \circ \langle 1_X, f \rangle = 1_X$. Vật $X \times 0 \cong 0 \times X$ là vật đầu, nên $\langle 1_X, f \rangle \circ \pi_1 = 1_{X \times 0}$. Do đó $X$ là vật đầu, và $f$ là một cấu xạ giữa hai vật đầu, tức là một đẳng cấu.
:::

::: solution exr:mcc-prove-vect-closed
Lấy các cơ sở $e_i$, $f_k$ và $g_l$. Cột của ma trận $H$ của $h$ tại $e_i \otimes f_k$ chứa các tọa độ của $h(e_i \otimes f_k)$, nên $H$ có cỡ $p \times m n$. Không gian $\operatorname{Hom}(V, W)$ có cơ sở gồm các ma trận đơn vị cơ sở $E_{lk}$, nên số chiều của nó là $p n$. Tọa độ của $\varphi(h)(e_i)$ tại $E_{lk}$ là tọa độ của $h(e_i \otimes f_k)$ tại $g_l$. Do đó ma trận của $\varphi(h)$ có cỡ $p n \times m$, và $\varphi$ chuyển mỗi phần tử trong $p m n$ phần tử của $H$ tới một vị trí. Nó là một song ánh. Tính tự nhiên là phép tính trong chứng minh của @thm:mcc-vect-closed.
:::

::: solution exr:mcc-prove-set-ccc
$\operatorname{ev}(\hat{f}(x), a) = \hat{f}(x)(a) = f(x, a)$, nên @eq:mcc-transpose đúng. Nếu $g \colon X \to B^A$ thỏa $\operatorname{ev} \circ (g \times 1_A) = f$, thì $g(x)(a) = f(x, a)$ với mọi $a$, nên $g(x) = \hat{f}(x)$ với mỗi $x$.
:::

::: solution exr:mcc-prove-presheaf
Hàm tử $y$ và phép hợp thành làm cho $G^F$ thành một tiền bó. Với $u \colon c' \to c$, tính tự nhiên của $\theta$ gửi $(1_c, s)$ tới $(u, F(u) s)$, nên $G(u)(\theta_c(1_c, s)) = \theta_{c'}(u, F(u) s) = \operatorname{ev}_{c'}(G^F(u)(\theta), F(u) s)$, và $\operatorname{ev}$ tự nhiên. Theo bổ đề Yoneda, $\widetilde{X(u) x} = \tilde{x} \circ y(u)$, điều này làm cho $\hat{h}$ tự nhiên, còn $\check{g}$ tự nhiên vì là một hợp thành. Khi đó $\check{\hat{h}}_c(x, s) = h_c(\tilde{x}_c(1_c), s) = h_c(x, s)$. Theo thứ tự ngược lại, tại $v \colon d \to c$,
$$ \hat{\check{g}}_c(x)_d(v, s) = g_d(X(v) x)_d(1_d, s) = g_c(x)_d(v, s) , $$
nhờ tính tự nhiên của $g$. Với phạm trù $0 \to 1$, tiền bó $y(1)$ là vật cuối và $y(0)(1) = \varnothing$. Do đó $G^F(1)$ là tập các phép biến đổi tự nhiên $F \Rightarrow G$, $G^F(0)$ là tập các ánh xạ $F(0) \to G(0)$, và phép thu hẹp gửi $\theta$ tới $\theta_0$.
:::

::: solution exr:mcc-prove-monads
Tích tensor của $\theta$ với chính nó là hợp thành ngang, với $(\theta \ast \theta)_X = T'(\theta_X) \circ \theta_{T(X)}$ (@def:fnt-horizontal). Do đó các điều kiện $\theta \circ \mu = \mu' \circ (\theta \otimes \theta)$ và $\theta \circ \eta = \eta'$ được đọc như đã phát biểu tại mỗi $X$. Với một đồng cấu $k \colon M \to N$, đặt $\theta_X(m, x) = (k(m), x)$. Cả hai vế của điều kiện thứ nhất đều gửi $(m, (n, x))$ tới $(k(m) k(n), x) = (k(m n), x)$, và $\theta_X(e, x) = (k(e), x) = (e', x)$.
:::

::: solution exr:mcc-prove-distributive
Ta dùng phép liên hợp, tính chất phổ dụng của $A + B$ và lại dùng phép liên hợp:
$$ \mathcal{C}((A + B) \times C, X) \cong \mathcal{C}(A + B, X^C) \cong \mathcal{C}(A, X^C) \times \mathcal{C}(B, X^C) \cong \mathcal{C}(A \times C, X) \times \mathcal{C}(B \times C, X) . $$
Tập cuối cùng là $\mathcal{C}((A \times C) + (B \times C), X)$. Theo @eq:adj-natural, chuyển vị của $\hat{h} \circ i_1$ là $h \circ (i_1 \times 1_C)$. Do đó hợp thành gửi $h$ tới $h \circ d$, trong đó $d$ là cấu xạ trong phát biểu. Một song ánh tự nhiên cho bởi phép hợp thành với $d$ làm cho $d$ là một đẳng cấu, theo đối ngẫu của @cor:yon-iso. Với $0$, $\mathcal{C}(0 \times C, X) \cong \mathcal{C}(0, X^C)$ có một phần tử.
:::

::: solution exr:mcc-coherence
Với một từ $W$ gồm $n$ biến, gọi $N(W)$ là tổng, trên các nhân tử $P \otimes Q$ của $W$, của số biến trong $P$. Một bước $(A \otimes B) \otimes C \to A \otimes (B \otimes C)$ làm giảm $N$ đi đúng số biến trong $A$. Từ đặt ngoặc về bên phải $R$ có giá trị nhỏ nhất $n - 1$, và nó là từ duy nhất có giá trị đó. Do đó mỗi đường đi gồm các bước đều kết thúc tại $R$ sau nhiều nhất $N(W) - n + 1$ bước.

Ta quy nạp theo $N(W)$. Giả sử hai đường đi bắt đầu bằng các bước $s_1 \colon W \to W_1$ và $s_2 \colon W \to W_2$. Nếu $s_1$ và $s_2$ tác động trên các nhân tử rời nhau, ta áp dụng lần lượt bước này sau bước kia; hai hình vuông giao hoán vì $\otimes$ là một hàm tử. Nếu một bước tác động bên trong một nhân tử mà bước kia di chuyển như một khối, tính tự nhiên của $\alpha$ cho hình vuông. Trường hợp còn lại, hai bước chồng lên nhau trên một nhân tử $((A \otimes B) \otimes C) \otimes D$, và tiên đề ngũ giác khép hai đường đi lại. Trong mọi trường hợp, có một từ $V$ với các đường đi từ $W_1$ và $W_2$ tới $V$ tạo thành một biểu đồ giao hoán. Theo giả thiết quy nạp, mọi đường đi từ $W_1$ tới $R$ đều trùng nhau, và mọi đường đi từ $W_2$ và từ $V$ cũng vậy. Do đó hai đường đi đã cho trùng nhau.

Cho $c_W \colon W \to R$ là cấu xạ chung đó. Với mỗi bước $s \colon W \to W'$, $c_{W'} \circ s = c_W$. Do đó một cấu xạ hình thức $W \to W'$, tức là một hợp thành của các bước và nghịch đảo của chúng, bằng $c_{W'}^{-1} \circ c_W$.
:::

::: solution exr:mcc-lambek-scott
Ta hợp thành $x : A \vdash t : B$ và $y : B \vdash s : C$ bằng phép thế, thành $s[t / y]$, với biến đóng vai trò cấu xạ đồng nhất. Phép thế có tính kết hợp, nên $\mathcal{T}$ là một phạm trù. Kiểu $1$ là vật cuối theo quy tắc rằng mỗi số hạng kiểu $1$ đều là $\langle\rangle$. Tích $A \times B$ có các phép chiếu $\operatorname{fst} x$ và $\operatorname{snd} x$, phép ghép cặp tồn tại theo các quy tắc cho $\operatorname{fst}$ và $\operatorname{snd}$, và nó duy nhất theo $\langle \operatorname{fst} p, \operatorname{snd} p \rangle = p$. Ánh xạ lấy giá trị là $z : (A \to B) \times A \vdash (\operatorname{fst} z) (\operatorname{snd} z) : B$. Chuyển vị của $z : X \times A \vdash t : B$ là $\lambda a. t[\langle x, a \rangle / z]$. Quy tắc $\beta$ cho @eq:mcc-transpose, và quy tắc $\eta$ cho tính duy nhất.

Phép diễn giải là một hàm tử theo quy tắc thế của @sec:mcc-lambda, và nó tôn trọng các phương trình theo @prop:mcc-beta-eta. Cho $\Phi \colon \mathcal{T} \to \mathcal{C}$ bảo toàn cấu trúc và trùng với $[-]$ trên các kiểu cơ sở. Khi đó hai bên trùng nhau trên mọi kiểu. Mỗi số hạng được dựng từ các biến bằng các cặp, các phép chiếu, các phép áp dụng và các phép trừu tượng hóa, mà @eq:mcc-interpretation viết bằng $\pi_i$, $\langle -, - \rangle$, $\operatorname{ev}$ và các chuyển vị. $\Phi$ bảo toàn tất cả những thứ này, nên $\Phi(t) = [t]$ bằng quy nạp theo $t$.
:::

::: solution exr:mcc-compute
Số học hữu tỉ là chính xác, nên các phép kiểm tra không có sai số làm tròn. `Assoc` cho các ma trận đơn vị trên mọi không gian phân bậc, như trong @fig:mcc-pentagon. Tích Kronecker có tính kết hợp, nên cả hai vế của tính tự nhiên đều bằng $a \otimes b \otimes c$. `Natural` trả về true với mọi lựa chọn ngẫu nhiên, như @sec:mcc-opening dự đoán. `Pentagon` trả về true theo @sec:mcc-monoidal, và `Hexagons` theo @prop:mcc-graded-symmetric. Với các tập có nhiều nhất $3$ phần tử, `AllMaps` liệt kê $|Z|^{|X| |Y|}$ ánh xạ, và `Curry` gửi chúng một đối một lên $(|Z|^{|Y|})^{|X|}$ ánh xạ $X \to Z^Y$. Với $|X| = |Y| = |Z| = 3$, cả hai số đều là $3^9 = 19683$.
:::

::: solution exr:mcc-lean
Song ánh của một phép liên hợp là `homEquiv`:

```lean
import Mathlib.CategoryTheory.Monoidal.Closed.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] [MonoidalClosed C] (A X Y : C) :
    (A ⊗ X ⟶ Y) ≃ (X ⟶ (ihom A).obj Y) :=
  (ihom.adjunction A).homEquiv X Y
```

Đối đơn vị của `ihom.adjunction A` là `ihom.ev A`, từ $A \otimes [A, Y]$ tới $Y$.
:::
