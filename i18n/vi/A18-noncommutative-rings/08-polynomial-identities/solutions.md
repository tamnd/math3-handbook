---
title: "Lời giải"
source: content/A18-noncommutative-rings/08-polynomial-identities/solutions.md
source_hash: "f4fd01d5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plyi-opening
1. $ab = E_{12} E_{21} = E_{11}$ và $ba = E_{21} E_{12} = E_{22}$. Vậy $c = E_{11} - E_{22}$ và $c^2 = E_{11} + E_{22} = I$. Điều này khớp với $c^2 = -\det(c) \, I$ và $\det(c) = -1$.
2. Như trong phần 1, $c = E_{11} - E_{22}$ và $c^2 = E_{11} + E_{22}$, và ma trận này không bằng $I$ trong $M_3(\mathbb{Q})$. Khi đó $c^2 E_{13} = E_{13}$ và $E_{13} c^2 = 0$, nên $c^2 e - e c^2 = E_{13} \neq 0$.
3. Theo @eq:plyi-two-by-two với $\operatorname{Tr}(a) = 0$, ta có $a^2 = -\det(a) \, I$.
:::

::: answer chk:plyi-identities
1. Có: $x_1 x_2 + x_2 x_1 \neq 0$ trong $\mathbb{F}_2\langle X \rangle$, và giá trị của nó là $2ab = 0$. Không: giá trị của $x_1^2$ tại $1$ là $1 \neq 0$.
2. Với $y = x_3$, ta được $g = (x_1 + x_3)^2 x_2 - x_1^2 x_2 - x_3^2 x_2 = x_1 x_3 x_2 + x_3 x_1 x_2$. Vậy $g$ có hai từ $x_1 x_3 x_2$ và $x_3 x_1 x_2$, cả hai đều có hệ số $1$. Đa thức $g$ đã đa tuyến tính.
3. Cho $u = \alpha + \beta a$ và $v = \gamma + \delta a$ với các vô hướng $\alpha, \beta, \gamma, \delta$. Cả hai đều là đa thức theo $a$, nên $uv = vu$.
:::

::: answer chk:plyi-lower-bound
1. Cầu thang là $E_{11}, E_{12}, E_{22}, E_{23}, E_{33}$, và tích của nó là $E_{13}$. Theo @prop:plyi-staircase, phần 1, không thứ tự nào khác cho một tích khác không.
2. Nó nói rằng $M_3(k)$ không thỏa đồng nhất thức nào có bậc không lớn hơn $5$. Cùng với @thm:plyi-amitsur-levitzki, bậc nhỏ nhất là $6$.
3. $E_{12} E_{21} = E_{11}$ và $E_{11} E_{11} = E_{11}$, nhưng nhân tử thứ ba $E_{11}$ kết thúc tại $1$, còn nhân tử thứ tư $E_{22}$ bắt đầu tại $2$. Vậy phép thử thất bại ở nhân tử thứ tư, và tích bằng $0$.
:::

::: answer chk:plyi-amitsur-levitzki
1. Với $n = 1$, các ma trận là những phần tử của $C$, và @eq:plyi-rosset nói rằng $(a_1 e_1 + a_2 e_2)^2 = (a_1 a_2 - a_2 a_1) e_1 e_2$. Định lý nói rằng $C = M_1(C)$ thỏa $s_2$, và điều này đúng vì $C$ giao hoán.
2. $\chi(x) = \det \begin{pmatrix} x - 1 & 0 \\ 0 & x \end{pmatrix} = x^2 - x$, nên $c_2 = 1$, $c_1 = -1$ và $c_0 = 0$. Với $n = 2$ và $k = 1$, @eq:plyi-newton nói rằng $(2 - 1) c_1 = -c_2 \operatorname{Tr}(b)$, tức là $-1 = -1$.
3. $\operatorname{Tr}(I) = 2 = 0$ và $I^2 = I$, nên $\operatorname{Tr}(b) = \operatorname{Tr}(b^2) = 0$, nhưng $b^2 = I \neq 0$. Ở đây $\chi = (x - 1)^2 = x^2 + 1$, nên $c_1 = 0$ và $c_0 = 1$, và định lý Cayley-Hamilton cho $b^2 + I = 0$. Bước cuối cần $n c_0 = 0 \Rightarrow c_0 = 0$, tức là một phép chia cho $n = 2$, mà $2$ bằng $0$ trong $\mathbb{F}_2$.
:::

::: answer chk:plyi-kaplansky
1. $V = \mathbb{C}^3$ là một môđun đơn trung thành, với $D = \mathbb{C}$ và $m = 3$. Tâm là $F = \mathbb{C} I \cong \mathbb{C}$, và $r = 1$, nên $n = 3$ và $\dim_F A = 9$. Chiều trên $\mathbb{R}$ là $18$, không phải là một số chính phương; định lý đo chiều trên tâm. Đồng nhất thức $s_6$ bậc $d = 6$ cho $2n = 6 \leq d$.
2. $D$ là nguyên thủy trái với $m = 1$, nên chiều của $D$ trên tâm của nó là $r^2$, với $2r \leq 4$. Nếu $r = 1$, thì $D$ bằng tâm của nó và thỏa $s_2$. Vậy $r = 2$, và chiều bằng $4$, như với $\mathbb{H}$.
3. $V$ là một $\operatorname{End}_k(V)$-môđun đơn trung thành: với mỗi vectơ khác không $v$ và mỗi vectơ $w$, có một ánh xạ tuyến tính biến $v$ thành $w$. Vành chia của nó là $k$, và $\dim V_k$ vô hạn. Nếu $\operatorname{End}_k(V)$ có một đồng nhất thức, thì @lem:plyi-primitive-bound, phần 2, sẽ làm cho chiều này hữu hạn.
:::

::: answer chk:plyi-shirshov
1. Trong $abc$, ba khối phải là $a$, $b$, $c$, và thứ tự $bac$ lớn hơn $abc$. Vậy $abc$ không $3$-phân tách được. Trong $cba$, ta có $c > b > a$, và mọi thứ tự khác hoặc bắt đầu bằng một chữ cái nhỏ hơn, hoặc có $c$ đứng đầu rồi đến $a$. Vậy $cba$ là $3$-phân tách được.
2. $P(0) = 1$ và $P(n) = 2$ với $n \geq 1$: một từ con có độ dài $n \geq 1$ được xác định bởi chữ cái đầu của nó. Từ con $ba$ có độ dài $2$ không chứa $ab$, còn cả hai từ con $aba$ và $bab$ có độ dài $3$ đều chứa $ab$. Vậy $L(ab)$ nhỏ nhất là $3$.
3. Trong trường hợp có ít từ con, @lem:plyi-periodic với $n = m$ sẽ cho một chu kỳ $u$ với $\lvert u \rvert \leq m$. Với $m = d$, giả thiết không nói gì về các từ có độ dài $d$, nên $u(y)$ không nhất thiết đại số.
:::

::: answer chk:plyi-nil
1. $(x_1 + x_2)^2 = x_1^2 + 2 x_1 x_2 + x_2^2 = 2 x_1 x_2$, và $(x_1 + x_2)^3 = 2 x_1^2 x_2 + 2 x_1 x_2^2 = 0$. Bình phương bằng $0$ khi và chỉ khi $k$ có đặc số $2$.
2. Nếu $A$ không có đơn vị, thì $x$ không nhất thiết là một tích $ax$. Chẳng hạn, trong đại số $kx$ với $x^2 = 0$, ta có $Ax = 0$. Chứng minh chỉ dùng $x$ làm đối số thứ nhất của $h$, và nó xét riêng trường hợp $\lambda = 0$. Chứng minh chỉ cần $\lambda$ là một iđêan trái nằm trong $L$.
3. Chỉ có $0$. Cho $L$ là một iđêan trái khác không, và cho $a \in L$ có một phần tử $\alpha = a_{il} \neq 0$. Khi đó $b = E_{li} a = \sum_j a_{ij} E_{lj}$ thuộc $L$. Vì $E_{lj} E_{lj'} = \delta_{jl} E_{lj'}$, ta được $b^2 = a_{il} \sum_{j'} a_{ij'} E_{lj'} = \alpha b$. Vậy $b^e = \alpha^{e-1} b \neq 0$ với mọi $e \geq 1$, và $L$ không nil. Điều này khớp với @prop:plyi-semiprime: $M_2(k)$ đơn, nên nó nửa nguyên tố, và nó thỏa $s_4$.
:::

::: answer chk:plyi-kurosh
1. Một tích của $r$ ma trận tam giác trên ngặt có phần tử $0$ tại $(i, j)$, trừ khi $j - i \geq r$. Vậy mọi tích của $n$ phần tử đều bằng $0$, và $N^n = 0$; nói riêng, $a^n = 0$ với mọi $a \in N$. Vậy $N$ thỏa $x_1 x_2 \cdots x_n$, có bậc $n$.
2. $\varphi(x_1^2) = (x_1 x_2 - x_2 x_1)^2 = x_1 x_2 x_1 x_2 - x_1 x_2 x_2 x_1 - x_2 x_1 x_1 x_2 + x_2 x_1 x_2 x_1$.
3. $N^1$ không thỏa đồng nhất thức nào. Nếu $N^1$ thỏa $f$, thì hạng tử tự do của $f$ sẽ bằng $0$, và đại số con $N$ sẽ thỏa $f$. Khi đó $N$ sẽ có chiều hữu hạn theo @prop:plyi-kurosh, phần 2. Vậy giả thiết của @thm:plyi-shirshov không thỏa.
:::

::: answer chk:plyi-next
1. Nếu $f, g \in \operatorname{Id}(A)$ và $\lambda \in k$, thì các giá trị của $f + g$ và $\lambda f$ là tổng và bội của $0$. Với mọi $p \in k\langle X \rangle$, giá trị của $pf$ là giá trị của $p$ nhân với giá trị của $f$, tức là bằng $0$; vậy $pf$ và $fp$ thuộc $\operatorname{Id}(A)$.
2. Trong đại số tự do, giá trị của $f \in P_n$ tại $x_1, \dots, x_n$ chính là $f$. Vậy $P_n \cap \operatorname{Id}(A) = 0$ và $c_n(A) = n!$. Trong một đại số giao hoán $A$, giá trị của $f = \sum_\sigma \alpha_\sigma x_{\sigma(1)} \cdots x_{\sigma(n)}$ là $(\sum_\sigma \alpha_\sigma) a_1 \cdots a_n$. Tại $a_1 = \dots = a_n = 1$, giá trị này là $\sum_\sigma \alpha_\sigma$. Vậy $f \in \operatorname{Id}(A)$ khi và chỉ khi $\sum_\sigma \alpha_\sigma = 0$. Đây là một không gian con có chiều $n! - 1$, và $c_n(A) = 1$.
3. Nếu $c_1(A) = 0$, thì $x_1 \in \operatorname{Id}(A)$, nên mọi $a \in A$ đều bằng $0$. Ngược lại, trên $A = 0$, mọi đa thức đều triệt tiêu, nên $P_n \subseteq \operatorname{Id}(A)$ và $c_n(A) = 0$.
:::

## Bài tập

::: solution exr:plyi-commutator-square
Vết của $ab$ và vết của $ba$ bằng nhau, nên $u$ có vết $0$, và $v$ và $u + v$ cũng vậy. Theo @chk:plyi-opening, phần 3, $u^2 = \alpha I$, $v^2 = \beta I$ và $(u + v)^2 = \gamma I$ với các $\alpha, \beta, \gamma \in C$ nào đó. Vì $(u + v)^2 = u^2 + uv + vu + v^2$, ta được $uv + vu = (\gamma - \alpha - \beta) I$.
:::

::: solution exr:plyi-s2
1. Giá trị của $s_2$ tại $(a, b)$ là $ab - ba$.
2. Giá trị tại $x_1 = x_2 = 1$ là $(1 + \alpha) 1 = 0$. Vì $A \neq 0$, ánh xạ $k \to A$ là đơn ánh, nên $\alpha = -1$. Khi đó $ab - ba = 0$ với mọi $a, b$.
:::

::: solution exr:plyi-triangular
Với $a, b \in T_2(C)$, các phần tử đường chéo của $ab - ba$ là $a_{11} b_{11} - b_{11} a_{11} = 0$ và $a_{22} b_{22} - b_{22} a_{22} = 0$. Vậy $ab - ba = t E_{12}$ với một $t \in C$ nào đó. Tích của hai ma trận như vậy là $t t' E_{12} E_{12} = 0$.

$M_2(C)$ không thỏa đa thức này. Với $u = E_{12} E_{21} - E_{21} E_{12} = E_{11} - E_{22}$, giá trị tại $(E_{12}, E_{21}, E_{12}, E_{21})$ là $u^2 = I \neq 0$.
:::

::: solution exr:plyi-standard-next
1. Nhóm các hạng tử của $s_{m+1}$ theo $i = \sigma(1)$. Một $\sigma$ như vậy là chữ cái $i$, theo sau là một thứ tự $\rho$ của $m$ chỉ số còn lại. Có $i - 1$ cặp $(1, t)$ với $\sigma(1) > \sigma(t)$, vì có đúng $i - 1$ chỉ số nhỏ hơn $i$. Các nghịch thế khác của $\sigma$ là các nghịch thế của $\rho$, theo thứ tự của các chỉ số còn lại. Vậy $\operatorname{sgn} \sigma = (-1)^{i-1} \operatorname{sgn} \rho$, và tổng các hạng tử với $\sigma(1) = i$ là $(-1)^{i-1} x_i \, s_m(x_1, \dots, \widehat{x_i}, \dots, x_{m+1})$.
2. Mỗi số hạng có giá trị $a_i \cdot 0 = 0$. Lập luận không dùng đơn vị $1$.
:::

::: solution exr:plyi-cube
Cho $Q(a, b, c)$ là tổng đan dấu trong gợi ý. Với $S \subseteq \{a, b, c\}$, lập phương của tổng các phần tử của $S$ là tổng của mọi từ có độ dài $3$ theo các chữ cái của $S$. Một từ có tập các chữ cái là $T$ xuất hiện trong các hạng tử ứng với những tập $S \supseteq T$, với các dấu $(-1)^{3 - \lvert S \rvert}$. Tổng của các dấu này là $(1 - 1)^{3 - \lvert T \rvert}$, và nó bằng $0$, trừ khi $T = \{a, b, c\}$. Vậy $Q(a, b, c) = g(a, b, c)$. Nếu $A$ thỏa $x_1^3$, thì mọi lập phương trong $Q$ đều bằng $0$, và $A$ thỏa $g$.

Ngược lại, $g(a, a, a) = 6 a^3$. Nếu $k$ có đặc số $0$ hoặc $p \geq 5$, thì $6$ khả nghịch trong $k$, nên $a^3 = 0$. Chỉ chiều này dùng đặc số. Trong đặc số $2$ hoặc $3$, chiều này sai: chính $k$ thỏa $g$, vì $g(a, b, c) = 6abc = 0$, nhưng $k$ không thỏa $x_1^3$.
:::

::: solution exr:plyi-square-zero
Theo @ex:plyi-linearize-square, $uv = -vu$ với mọi $u, v \in N$. Vậy $abc = a(bc) = -(bc)a = -bca$. Ngoài ra $abc = -(ba)c = -b(ac) = b(ca) = bca$. Do đó $2 bca = 0$, và $bca = 0$, vì $2$ khả nghịch. Vì $a, b, c$ tùy ý, mọi tích của ba phần tử đều bằng $0$.

Nếu $N$ có đơn vị $1$, thì $1 = 1^2 = 0$ và $N = 0$. Trong đặc số $2$, kết luận sai. Trên $\mathbb{F}_2$, cho $N$ là không gian sinh bởi các $e_S$ với $S \neq \varnothing$ trong đại số ngoài trên $e_1, e_2, e_3$. Nó giao hoán (@ex:plyi-exterior), và $e_S e_S = 0$ với $S \neq \varnothing$. Vậy $a^2 = \sum_S c_S^2 e_S e_S + 2(\dots) = 0$ với mọi $a \in N$, nhưng $e_1 e_2 e_3 \neq 0$.
:::

::: solution exr:plyi-same-multilinear
1. Các ma trận vô hướng $\kappa I$ với $\kappa \in K$ nằm trong tâm của $M_n(K)$, nên $f$ là $K$-tuyến tính theo mỗi đối số. Các ma trận đơn vị cơ sở $E_{ij}$ sinh ra $M_n(K)$ trên $K$. Vậy $f$ là một đồng nhất thức của $M_n(K)$ khi và chỉ khi các giá trị của $f$ tại mọi danh sách các ma trận đơn vị cơ sở đều bằng $0$. Điều tương tự đúng cho $M_n(k)$ trên $k$. Các giá trị tại những ma trận đơn vị cơ sở là cùng những ma trận trong cả hai vành, vì $M_n(k) \subseteq M_n(K)$.
2. $x_1^2 - x_1$, như trong @ex:plyi-lost-identity.
:::

::: solution exr:plyi-weyl-char-p
1. Theo @lem:weya-brackets, $[\partial, x^p] = p x^{p-1} = 0$ và $[\partial^p, x] = p \partial^{p-1} = 0$. Vậy $x$ và $\partial^p$ giao hoán với nhau. Đại số con $R$ được sinh (như một không gian) bởi các tích của $x$ và $\partial^p$, và các tích này giao hoán với nhau, nên $R$ giao hoán. Nó được sinh bởi các $x^a \partial^{pb}$.

2. Quy nạp theo $j$. Trường hợp $j = 0$ là hiển nhiên. Theo @lem:weya-brackets, $\partial x^{a'} = x^{a'} \partial + a' x^{a'-1}$ với mọi $a'$. Vậy nhân $x^a \partial^j + \sum c \, x^{a'} \partial^{j'}$ bên trái với $\partial$, ta được $x^a \partial^{j+1}$ cộng với các hạng tử có số mũ của $\partial$ không lớn hơn $j$.

Do đó $e_{j,a,b} = \partial^j x^a \partial^{pb}$ bằng $x^a \partial^{j + pb}$ cộng với các hạng tử $x^{a'} \partial^{c'}$ với $c' < j + pb$. Phép chia có dư làm cho $(j, a, b) \mapsto (a, j + pb)$ là một song ánh lên tập mọi cặp $(a, c)$ với $a, c \geq 0$. *Độc lập:* trong một hệ thức $\sum \lambda_{j,a,b} e_{j,a,b} = 0$ có một $\lambda \neq 0$, cho $c$ là giá trị lớn nhất của $j + pb$ với $\lambda_{j,a,b} \neq 0$. Các hạng tử chứa $\partial^c$ chỉ đến từ những $e_{j,a,b}$ với $j + pb = c$, và chúng là $\sum_a \lambda_{j,a,b} x^a \partial^c$. Theo @prop:weya-basis, tổng này khác $0$, mâu thuẫn. *Sinh:* quy nạp theo $c$, $x^a \partial^c$ bằng $e_{j,a,b}$ trừ đi một tổ hợp của các $x^{a'} \partial^{c'}$ với $c' < c$. Vậy các $e_{j,a,b}$ tạo thành một cơ sở. Vì $R$ được sinh bởi các $x^a \partial^{pb}$, ta được $A_1 = \bigoplus_{j=0}^{p-1} \partial^j R$, và $r \mapsto \partial^j r$ là đơn ánh. Vậy $A_1$ tự do trên $R$ với cơ sở $1, \partial, \dots, \partial^{p-1}$.

3. $L_u(vr) = uvr = L_u(v) r$. Ngoài ra $L_{uu'} = L_u L_{u'}$, $L_{u + u'} = L_u + L_{u'}$ và $L_1 = \mathrm{id}$, và $u \mapsto L_u$ là đơn ánh, vì $L_u(1) = u$. Với một $\varphi$ là $R$-tuyến tính, viết $\varphi(\partial^j) = \sum_i \partial^i r_{ij}$. Vì $R$ giao hoán, $\varphi \mapsto (r_{ij})$ là một đẳng cấu vành từ $\operatorname{End}_R(A_1)$ lên $M_p(R)$: với $\psi$ có ma trận $(r'_{lj})$, ta có $\varphi \psi (\partial^j) = \sum_l \varphi(\partial^l) r'_{lj} = \sum_i \partial^i \sum_l r_{il} r'_{lj}$.

4. $M_p(R)$ thỏa $s_{2p}$ theo @thm:plyi-amitsur-levitzki, nên vành con $A_1$ của nó cũng thỏa $s_{2p}$, theo @prop:plyi-standard, phần 4.
:::

::: solution exr:plyi-finite-module
Cho $A = Z a_1 + \dots + Z a_n$. Với $z \in Z$, phần tử $z$ giao hoán với mọi nhân tử, nên $s_{n+1}(\dots, z b, \dots) = z \, s_{n+1}(\dots, b, \dots)$. Cùng với tính cộng tính theo mỗi đối số, ta chỉ cần chỉ ra rằng $s_{n+1}(a_{j_1}, \dots, a_{j_{n+1}}) = 0$. Có hai trong $n + 1$ chỉ số bằng nhau, và phần 1 của @prop:plyi-standard cho $0$.
:::

::: solution exr:plyi-exterior-infinite
1. Như trong Bước 2 của chứng minh của @thm:plyi-amitsur-levitzki, $e_{\sigma(1)} \cdots e_{\sigma(m)} = \operatorname{sgn}(\sigma) \, e_1 \cdots e_m$. Vậy $s_m(e_1, \dots, e_m) = \sum_\sigma \operatorname{sgn}(\sigma)^2 e_1 \cdots e_m = m! \, e_1 \cdots e_m$.

Ta chỉ ra rằng $e_1 \cdots e_m \neq 0$. Cho $V_m$ là không gian sinh bởi $e_1, \dots, e_m$, và $\pi : V \to V_m$ là ánh xạ tuyến tính giữ cố định $e_1, \dots, e_m$ và biến các $e_i$ khác thành $0$. Theo A6, @thm:talg-universal, $\pi$ cho một đồng cấu $T(V) \to \Lambda(V_m)$. Đồng cấu này biến $v \otimes v$ thành $\pi(v) \wedge \pi(v) = 0$, nên nó phân tích qua $\Lambda(V)$ (A6, @def:talg-exterior-algebra). Nó biến $e_1 \cdots e_m$ thành $e_1 \wedge \dots \wedge e_m$, một vectơ cơ sở theo A6, @thm:talg-exterior-basis. Vậy $e_1 \cdots e_m \neq 0$, và $m! \neq 0$ trong đặc số $0$. Do đó $E$ không thỏa $s_m$, với mọi $m$.

2. $p! = 0$ trong $\mathbb{F}_p$, nên $s_p(e_1, \dots, e_p) = 0$; lập luận của phần 1 không còn dùng được. Với $p = 2$, $E$ giao hoán theo @ex:plyi-exterior, nên nó thỏa $s_2$.
:::

::: solution exr:plyi-group-algebra
1. Mỗi $g \in G$ bằng $g_i h$ với đúng một $i$ và một $h \in H$. Vậy cơ sở $G$ của $k[G]$ là hợp rời nhau của các tập $g_i H$, và $k[G] = \bigoplus_i g_i k[H]$. Ánh xạ $h \mapsto g_i h$ biến cơ sở $H$ của $k[H]$ lên cơ sở $g_i H$ của $g_i k[H]$, nên $r \mapsto g_i r$ là một song ánh $k[H] \to g_i k[H]$. Vậy $g_1, \dots, g_n$ là một cơ sở của $k[G]$ trên $k[H]$.
2. Như trong phần 3 và phần 4 của @exr:plyi-weyl-char-p, $u \mapsto L_u$ nhúng $k[G]$ vào $\operatorname{End}_{k[H]}(k[G]) \cong M_n(k[H])$. Vành $k[H]$ giao hoán, vì $H$ là abel. Vậy $M_n(k[H])$ thỏa $s_{2n}$ theo @thm:plyi-amitsur-levitzki, và $k[G]$ cũng vậy.
:::

::: solution exr:plyi-domain-ore
Cho $f$ là một đồng nhất thức của $R$. Giả sử $a, b \in R$ sinh ra một đại số tự do. Khi đó ảnh của $k\langle x, y \rangle \to R$ là một đại số con của $R$, đẳng cấu với $k\langle x, y \rangle$. Theo @prop:plyi-standard, phần 4, đại số con này thỏa $f$, trái với @prop:plyi-no-identity, phần 1. Vậy không có hai phần tử nào của $R$ sinh ra một đại số tự do, và @thm:oreq-jategaonkar nói rằng $R$ là một miền Ore trái và phải.
:::

::: solution exr:plyi-compute
1. Tâm $\mathbb{Q} I$ làm cho $f$ tuyến tính theo mỗi đối số, và bốn ma trận đơn vị cơ sở sinh ra $M_2(\mathbb{Q})$. Vậy $f$ triệt tiêu trên $M_2(\mathbb{Q})$ khi và chỉ khi $f$ triệt tiêu tại tất cả $4^m$ danh sách các ma trận đơn vị cơ sở. Tại một danh sách $(E_{i_1 j_1}, \dots, E_{i_m j_m})$, giá trị là $\sum_\sigma \alpha_\sigma E_{i_{\sigma(1)} j_{\sigma(1)}} \cdots E_{i_{\sigma(m)} j_{\sigma(m)}}$. Mỗi tích bằng $0$ hoặc là một ma trận đơn vị cơ sở. Bốn phần tử của giá trị này là các dạng tuyến tính theo các $\alpha_\sigma$, nên ta được $4 \cdot 4^m$ phương trình với $m!$ ẩn.
2. Với $m \leq 3$, nghiệm duy nhất là $0$. Điều này cũng suy ra từ @prop:plyi-staircase, phần 3, vì một nghiệm khác không là một đồng nhất thức có bậc nhỏ hơn $4$. Với $m = 4$, chương trình tìm thấy một không gian chiều $1$, và vectơ cơ sở của nó là một bội của $(\operatorname{sgn} \sigma)_\sigma$. Vậy không gian này được sinh bởi $s_4$, và $s_4$ là một nghiệm theo @ex:plyi-four-orders. `TestMultilinearM2` kiểm tra các kết quả này bằng số học hữu tỉ chính xác, và `TestMultilinearSmall` kiểm tra trường hợp $M_1(\mathbb{Q}) = \mathbb{Q}$.
:::

::: solution exr:plyi-standard-exact
Với $m \geq 2n$: $M_n(C)$ thỏa $s_{2n}$ theo @thm:plyi-amitsur-levitzki, rồi thỏa $s_{2n+1}, s_{2n+2}, \dots$ theo @exr:plyi-standard-next. Với $m < 2n$: hệ số của $x_1 \cdots x_m$ trong $s_m$ là $1$, và mọi hệ số đều là $\pm 1 \in C$. Vậy @prop:plyi-staircase, phần 2, cho $s_m(y_1, \dots, y_m) = E_{1, \lfloor m/2 \rfloor + 1} \neq 0$.
:::

::: solution exr:plyi-trails
1. Theo định nghĩa, $s_{2n}(a_1, \dots, a_{2n}) = \sum_\sigma \operatorname{sgn}(\sigma) \, a_{\sigma(1)} \cdots a_{\sigma(2n)}$. Một tích các ma trận đơn vị cơ sở $E_{i_{\sigma(1)} j_{\sigma(1)}} \cdots E_{i_{\sigma(2n)} j_{\sigma(2n)}}$ khác $0$ khi và chỉ khi mỗi mũi tên kết thúc tại nơi mũi tên kế tiếp bắt đầu. Khi đó $\sigma$ là một lối đi từ $u = i_{\sigma(1)}$ đến $v = j_{\sigma(2n)}$, và tích bằng $E_{uv}$. Gom các hạng tử theo $(u, v)$.
2. (b) suy ra (a): lấy $C = \mathbb{Z}$ và dùng phần 1. (a) suy ra (b): các vô hướng $cI$ nằm trong tâm, nên $s_{2n}$ là $C$-tuyến tính theo mỗi đối số, và các ma trận đơn vị cơ sở sinh ra $M_n(C)$. Vậy ta chỉ cần xét $2n$ ma trận đơn vị cơ sở. Nếu hai trong số chúng bằng nhau, thì giá trị bằng $0$ theo @prop:plyi-standard, phần 1. Nếu không, chúng tạo thành một danh sách $\Gamma$ các mũi tên khác nhau, và giá trị là ảnh của $\sum T_{uv}(\Gamma) E_{uv} = 0$ qua $M_n(\mathbb{Z}) \to M_n(C)$.
3. Đánh số các mũi tên $\gamma_1, \dots, \gamma_6$ theo thứ tự đã cho. Ngoài các vòng $(2, 2)$ và $(3, 3)$, mũi tên duy nhất đi vào $2$ là $(1, 2)$, và mũi tên duy nhất đi vào $3$ là $(2, 3)$. Vậy vòng $(2, 2)$ đứng ngay sau $(1, 2)$, trước $(2, 3)$; tương tự, $(3, 3)$ đứng ngay sau $(2, 3)$, trước $(3, 1)$. Một lối đi từ $1$ bắt đầu bằng $(1, 1)$ hoặc bằng $(1, 2)$. Vậy có hai lối đi: $\gamma_1 \gamma_2 \gamma_3 \gamma_4 \gamma_5 \gamma_6$, với $\sigma = \mathrm{id}$ và dấu $+1$, và $\gamma_2 \gamma_3 \gamma_4 \gamma_5 \gamma_6 \gamma_1$, với $5$ nghịch thế và dấu $-1$. Cả hai đều kết thúc tại $1$. Vậy $T_{11}(\Gamma) = 1 - 1 = 0$.
:::

::: solution exr:plyi-lean
```lean
example {R : Type*} [Ring R] :
    (∀ a b : R, a * b - b * a = 0) ↔ ∀ a b : R, a * b = b * a := by
  simp only [sub_eq_zero]
```

Bổ đề `sub_eq_zero` của Mathlib nói rằng `a - b = 0 ↔ a = b`. Chiến thuật `simp only` viết lại bằng bổ đề này bên dưới hai lượng từ. Khi đó hai vế của `↔` là cùng một mệnh đề, và `simp` đóng mục tiêu.
:::
