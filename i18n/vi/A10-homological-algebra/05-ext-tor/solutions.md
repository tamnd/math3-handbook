---
title: "Lời giải"
source: content/A10-homological-algebra/05-ext-tor/solutions.md
source_hash: "30571dd7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exto-opening
1. Trên $\mathbb{Z}/5$ phép nhân với $6$ là đồng nhất, nên hạt nhân của nó là $0$. Ta có $\operatorname{Hom}(\mathbb{Z}/5, \mathbb{Z}/6) = 0$, nên đối hạt nhân của nó cũng là $0$.
2. Trên $\mathbb{Z}/6$ phép nhân với $6$ là $0$, nên hạt nhân có $6$ phần tử. Cả $6$ phần tử của $\operatorname{Hom}(\mathbb{Z}/6, \mathbb{Z}/6)$ đều bị mất. Với $g = 1$ nhóm $E$ gồm các cặp $(y, a)$ với $y \equiv a$ modulo $6$, nên $E \cong \mathbb{Z}$.
:::

::: answer chk:exto-tor
1. Nó là ${}_{12}(\mathbb{Z}/8) \oplus {}_{12}\mathbb{Z} \cong \mathbb{Z}/4$.
2. Dùng @eq:exto-tor-long-first với $0 \to I \to R \to R/I \to 0$ và $N = R/J$. Nhóm này là hạt nhân của $I \otimes_R R/J = I/IJ \to R/J$, và đó là $(I \cap J)/IJ$.
3. $M$ ở bậc $0$ là một giải thức phẳng của $M$. Dùng @thm:exto-tor-balance.
:::

::: answer chk:exto-ext
1. Nhóm thứ nhất là $(\mathbb{Z}/18)/12(\mathbb{Z}/18) \cong \mathbb{Z}/6$. Nhóm thứ hai là $\mathbb{Z}/6 \oplus \mathbb{Z}/18$.
2. Các nhóm thứ nhất là $\mathbb{Z}/2$ với mọi $i \geq 0$, vì mọi ánh xạ của $\operatorname{Hom}(P, \mathbb{Z}/2)$ là $0$ với giải thức của @ex:exto-tor-z4. Với các nhóm thứ hai, $\operatorname{Hom}(P, \mathbb{Z}/4)$ là $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \cdots$, sai khác dấu. Vậy nhóm là $\mathbb{Z}/2$ với $i = 0$ và $0$ với $i > 0$.
3. Một nhóm chia được là nội xạ (@thm:injf-pid-divisible). Nó là giải thức nội xạ của chính nó.
:::

::: answer chk:exto-extensions
1. Có $\gcd(6, 4) = 2$ lớp. Với $k = 0$ nhóm là $\mathbb{Z}/6 \oplus \mathbb{Z}/4$. Với $k = 1$ ta có $\gcd(6, 4, 1) = 1$, nên nhóm là $\mathbb{Z}/24$.
2. Lớp $2$. Mở rộng này là tích thớ của lớp $\pm 1 \in \operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}) = \mathbb{Z}/6$ dọc theo $g$. Trên các giải thức, $g$ nâng lên thành $3$ ở bậc $0$ và thành $2$ ở bậc $1$, vì $3 \cdot 4 = 6 \cdot 2$. Vậy $g^\ast$ gửi $1$ đến $2$.
3. $\operatorname{Ext}^1(A, B) = 0$, nên mỗi mở rộng bởi $B$ chẻ ra, và $E \cong A \oplus B$.
:::

::: answer chk:exto-yoneda
1. Theo tính khớp $B \to X_1$ là một đẳng cấu lên hạt nhân của ánh xạ không, tức là $X_1$, và $X_0 \to A$ là một đẳng cấu. Đồng nhất của $A$ nâng lên được đến $X_0$, nên cấu xạ nối thứ nhất là $0$ trên nó, và $c(X) = 0$.
2. $\operatorname{Ext}_{\mathbb{Z}}^2(A, B) = 0$, nên có một lớp.
3. $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. Như trong @ex:exto-algebras, ánh xạ bổ sung $P_2 \to \mathbb{Z}/2$ là một phần của cấu xạ nâng, và nó không là một đối bờ, vì mọi vi phân của $\operatorname{Hom}(P, \mathbb{Z}/2)$ là $0$.
:::

::: answer chk:exto-koszul
1. Trong các cơ sở $e_1, e_2, e_3$ và $e_{12}, e_{13}, e_{23}$ các ma trận là
$$ \begin{pmatrix} a & b & c \end{pmatrix}, \qquad \begin{pmatrix} -b & -c & 0 \\ a & 0 & -c \\ 0 & a & b \end{pmatrix}, \qquad \begin{pmatrix} c \\ -b \\ a \end{pmatrix} . $$
2. $H_0 = \mathbb{Z}/2$ và $H_1 = \{0, 2\} \cong \mathbb{Z}/2$. Vậy $2$ không chính quy trên $\mathbb{Z}/4$.
3. Viết $1 = \sum_i a_ix_i$. Mỗi $x_i$ tác động như $0$ trên đồng điều, nên $1$ tác động như $0$.
:::

::: answer chk:exto-global
1. Chúng là $2$, $0$ và $1$.
2. $k[x, y]/(x)$ có giải thức $S \xrightarrow{x} S$. Nó không là xạ ảnh, vì $x$ triệt tiêu nó và $S$ không có ước của không.
3. Một môđun trên $k[x]/(x^2)$ là một môđun trên $k[x]$, và ở đó nó có một giải thức tự do có độ dài $1$. Nhưng các số hạng $k[x]$ của giải thức này không là các môđun trên $k[x]/(x^2)$.
:::

::: answer chk:exto-hilbert
1. Nó là $0 \to S(-a) \xrightarrow{f} S$, với chuỗi $(1 - u^a)/(1 - u)^n$.
2. $\beta_{ii} = \binom{3}{i}$, nên là $1, 3, 3, 1$, và mọi số khác là $0$.
3. $\beta_{00} = 1$, $\beta_{12} = 3$ và $\beta_{23} = 2$.
:::

::: answer chk:exto-kunneth
1. $H_n(C \otimes \mathbb{Z}/2) = \mathbb{Z}/2$ với $n = 0, 1, 2$, trong đó nhóm cuối là $\operatorname{Tor}_1(\mathbb{Z}/2, \mathbb{Z}/2)$. Trong đối đồng điều $H^0 = \mathbb{Z}$, $H^1 = 0$ và $H^2 = \operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}) = \mathbb{Z}/2$. Mọi nhóm khác là $0$.
2. Nó là $0$, vì tích tensor và $\operatorname{Tor}_1$ của $\mathbb{Z}/3$ và $\mathbb{Z}/5$ là $0$.
3. Các môđun con của các môđun phẳng là phẳng, và các môđun con của các môđun xạ ảnh là xạ ảnh. Vậy $B$ và $Z$ là phẳng hoặc xạ ảnh, và chúng cho một giải thức của $H(C)$ có độ dài $1$.
:::

## Lời giải

::: solution exr:exto-table
Dùng @prop:exto-tor-z và @eq:exto-ext-cyclic. Với $(\mathbb{Z}/12, \mathbb{Z}/18)$ các nhóm $\operatorname{Tor}_0$, $\operatorname{Tor}_1$, $\operatorname{Ext}^0$ và $\operatorname{Ext}^1$ đều đẳng cấu với $\mathbb{Z}/6$. Với $(\mathbb{Z}/12, \mathbb{Z})$ ta có $\operatorname{Tor}_0 = \mathbb{Z}/12$, $\operatorname{Tor}_1 = 0$, $\operatorname{Ext}^0 = 0$ và $\operatorname{Ext}^1 = \mathbb{Z}/12$. Với $(\mathbb{Z}, \mathbb{Z}/12)$ ta có $\operatorname{Tor}_0 = \operatorname{Ext}^0 = \mathbb{Z}/12$. Mọi nhóm khác là $0$.
:::

::: solution exr:exto-sums
Cho $Q \to N$ là một giải thức xạ ảnh. Khi đó $M \otimes_R Q \cong \bigoplus_a (M_a \otimes_R Q)$ như các phức (@prop:tnsm-direct-sums). Các hạt nhân và các ảnh của một tổng trực tiếp các phức là các tổng trực tiếp, nên đồng điều giữ các tổng trực tiếp. Với $M = R$ phức là $Q$, với $\operatorname{Tor}_0 = N$ và $\operatorname{Tor}_i = 0$ với $i > 0$. Vậy với một môđun tự do có cơ sở $J$ ta được $\bigoplus_J N$ ở bậc $0$ và $0$ ở các bậc khác.
:::

::: solution exr:exto-koszul-two
Phức là $S \to S^2 \to S$ với $d(e_{12}) = xe_2 - ye_1$, $d(e_1) = x$ và $d(e_2) = y$. Vậy $d^2(e_{12}) = xy - yx = 0$.

Cho $M = S/(xy)$. Khi đó $H_0 = M/(x, y)M = k$. Một phần tử $m$ với $xm = ym = 0$ là $0$: nếu $xf$ và $yf$ nằm trong $(xy)$, thì $y \mid f$ và $x \mid f$. Vậy $H_2 = 0$. Theo @cor:exto-koszul-tor $H_1 = \operatorname{Tor}_1^S(k, M)$, và giải thức $S \xrightarrow{xy} S$ của $M$ cho $k$. Một chu trình là $ye_1$, vì $d(ye_1) = xy = 0$ trong $M$. Nó không là một bờ: các bờ là các phần tử $c(xe_2 - ye_1)$, và $c$ sẽ có hệ số tự do $-1$, điều này cho $cxe_2 \neq 0$. Phần tử $xe_2$ cũng là một chu trình, trong cùng một lớp.
:::

::: solution exr:exto-free-quotient
$\mathbb{Z}$ là xạ ảnh, nên $\operatorname{Ext}^1(\mathbb{Z}, B) = 0$ và mọi mở rộng chẻ ra. Các lớp mở rộng của $\mathbb{Z}/m$ bởi $B$ là các phần tử của $B/mB$. Vậy có $m$ lớp với $B = \mathbb{Z}$, một lớp với $B = \mathbb{Q}$ và $m$ lớp với $B = \mathbb{Z}/m$.
:::

::: solution exr:exto-filtered
Cho $P \to M$ là một giải thức phẳng, và cho $N$ là đối giới hạn lọc của các môđun $N_\lambda$. Tích tensor giữ các đối giới hạn, nên $P \otimes_R N$ là đối giới hạn lọc của các phức $P \otimes_R N_\lambda$. Theo @prop:lexh-filtered đồng điều giữ các đối giới hạn lọc. Vậy $\operatorname{Tor}_i^R(M, N)$ là đối giới hạn của các nhóm $\operatorname{Tor}_i^R(M, N_\lambda)$ theo @thm:exto-tor-balance. Nếu mọi $N_\lambda$ phẳng, $\operatorname{Tor}_1^R(M, N) = 0$ với mọi $M$, và $N$ phẳng theo @thm:exto-flat.
:::

::: solution exr:exto-four
Theo @ex:exto-cyclic nhóm ứng với $k$ là $\mathbb{Z}/g \oplus \mathbb{Z}/(mn/g)$ với $g = \gcd(m, n, k)$.

1. Có hai lớp. Với $k = 0$ ta được $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, và với $k = 1$ ta được $\mathbb{Z}/8$.
2. Có bốn lớp, với $\operatorname{Ext}^1 \cong \mathbb{Z}/4$. Với $k = 0$ nhóm là $\mathbb{Z}/4 \oplus \mathbb{Z}/4$, với $k = 1$ và $k = 3$ nhóm là $\mathbb{Z}/16$, và với $k = 2$ nhóm là $\mathbb{Z}/2 \oplus \mathbb{Z}/8$. Lớp $k = 2$ có cấp $2$, và nó là lớp duy nhất như vậy. Tổng của hai mở rộng với nhóm $\mathbb{Z}/16$ có $k = 2$ khi hai lớp bằng nhau và $k = 0$ khi chúng khác nhau. Vậy nhóm của nó là $\mathbb{Z}/2 \oplus \mathbb{Z}/8$ hoặc $\mathbb{Z}/4 \oplus \mathbb{Z}/4$.
:::

::: solution exr:exto-truncated
Giải thức của $k$ có $P_n = R$ với mọi $n \geq 0$, với $d_n = x$ khi $n$ lẻ và $d_n = x^2$ khi $n > 0$ chẵn. Mọi ánh xạ của $\operatorname{Hom}(P, k)$ là $0$, nên $\operatorname{Ext}_R^n(k, k) = k$ với mọi $n \geq 0$. Cho $\pi_n \in \operatorname{Ext}^n$ là lớp của ánh xạ bổ sung $P_n = R \to k$, và đặt $\xi = \pi_1$, $\eta = \pi_2$.

Các đồng nhất $P_{n+2} \to P_n$ lập thành một cấu xạ $\tilde\eta\colon P \to P[2]$ trên $\eta$. Vậy $\pi_n\eta = \pi_{n+2}$, và $\eta^m = \pi_{2m}$ và $\xi\eta^m = \pi_{2m+1}$.

Một cấu xạ nâng $\tilde\xi\colon P \to P[1]$ của $\xi$ gồm các $s_n\colon P_{n+1} \to P_n$ với $s_0 = 1$ và $s_{n-1}d_{n+1} = -d_ns_n$, vì $P[1]$ có vi phân $-d$. Ta có thể lấy $s_n = 1$ với $n$ chẵn và $s_n = -x$ với $n$ lẻ: với $n$ lẻ cả hai vế là $x^2$, và với $n > 0$ chẵn cả hai vế là $-x^2$. Vậy $\xi\xi$ là lớp của $P_2 \xrightarrow{-x} P_1 \to k$, và nó là $0$. Còn $\eta\xi$ là lớp của $P_3 \xrightarrow{1} P_2 \to k$, và nó là $\pi_3 = \xi\eta$. Vậy đại số Ext có cơ sở $\eta^m, \xi\eta^m$ với $\xi^2 = 0$ và $\xi\eta = \eta\xi$. Đây là $k[\xi, \eta]/(\xi^2)$.
:::

::: solution exr:exto-order
$R$ không có ước của không, nên $x$ là đơn ánh trên $R$. Trên $R/(x) = k[y, z]$ hai phần tử còn lại tác động như $y$ và $z$, và chúng lập thành một dãy chính quy. Theo thứ tự kia, $z(1 - x) \cdot y = z \cdot y(1 - x)$ là $0$ trong $R/(y(1 - x))$, và $y$ khác $0$ ở đó. Vậy phần tử thứ hai không là đơn ánh, và dãy không chính quy.

Hai phức Koszul đẳng cấu với nhau, vì thứ tự của các nhân tử không quan trọng. Theo @thm:exto-koszul-regular đồng điều là $0$ ở các bậc dương. Ở bậc $0$ nó là $R/(x, y(1 - x), z(1 - x)) = R/(x, y, z) = k$.
:::

::: solution exr:exto-product-ring
Một môđun trên $R \times R'$ là một tổng trực tiếp $M \oplus M'$ của một $R$-môđun và một $R'$-môđun, cho bởi các phần tử lũy đẳng $(1, 0)$ và $(0, 1)$. Các đồng cấu là các cặp đồng cấu. Vậy $M \oplus M'$ là xạ ảnh đúng khi $M$ và $M'$ là xạ ảnh, và các giải thức là các cặp giải thức. Do đó $\operatorname{pd}(M \oplus M') = \max(\operatorname{pd} M, \operatorname{pd} M')$. Lấy cận trên đúng trên mọi cặp.
:::

::: solution exr:exto-two-quadrics
1. Các đa thức $q_1$ và $q_3$ bất khả quy và không tỉ lệ với nhau, và $S$ có phân tích nhân tử duy nhất. Vậy $q_3f \in (q_1)$ cho $f \in (q_1)$, và $q_1, q_3$ là một dãy chính quy. Theo @thm:exto-koszul-regular giải thức là $0 \to S(-4) \to S(-2)^2 \to S$, và nó tối tiểu. Chuỗi là $(1 - 2u^2 + u^4)/(1 - u)^4 = (1 + u)^2/(1 - u)^2$.
2. Các hệ số của $(1 + u)^2/(1 - u)^2$ là $1$ với $j = 0$ và $(j + 1) + 2j + (j - 1) = 4j$ với $j \geq 1$. Hiệu so với $3j + 1$ là $j - 1$ với $j \geq 1$. Đường thẳng $y = z = 0$ nằm trong tập không điểm của $q_1$ và $q_3$, nhưng $q_2 = xw$ khác $0$ trên nó. Một đường thẳng có $j + 1$ đơn thức bậc $j$. Nó cắt đường bậc ba tại hai điểm $(1 : 0 : 0 : 0)$ và $(0 : 0 : 0 : 1)$, và $j - 1 = (j + 1) - 2$.
:::

::: solution exr:exto-yoneda-product
*Phần 1.* Tích là một hợp thành trong $\mathsf{K}$, và $\alpha \mapsto \tilde\alpha$ là một đẳng cấu nhóm. Vậy tích là cộng tính theo cả hai nhân tử. Cho $\gamma \in \operatorname{Ext}^r(C, D)$, và cho $\tilde\beta\colon Q \to U[q]$ nằm trên $\beta$ với một giải thức xạ ảnh $U \to C$. Khi đó $\tilde\beta[p]\tilde\alpha$ nằm trên $\beta\alpha$. Vậy cả $(\gamma\beta)\alpha$ và $\gamma(\beta\alpha)$ là lớp của $\gamma[p + q]\,\tilde\beta[p]\,\tilde\alpha$. Đồng nhất của $P$ nằm trên $1_A$, nên $\alpha 1_A = \alpha$. Phần tử $1_B$ là ánh xạ bổ sung $Q \to B$, và hợp thành của nó với $\tilde\alpha$ là $\alpha$. Vậy $1_B\alpha = \alpha$.

*Phần 2.* Cho $\varphi\colon P \to X$ và $\psi\colon Q \to Y$ là các cấu xạ nâng. Vậy $\varphi_p\colon P_p \to B$ và $\psi_q\colon Q_q \to C$, và theo @lem:exto-yoneda-class $c(X) = \varepsilon_p[\varphi_p]$ và $c(Y) = \varepsilon_q[\psi_q]$. Vì $\varphi_pd = 0$ và các $P_{p+j}$ là xạ ảnh, có các $t_j\colon P_{p+j} \to Q_j$ với $\varepsilon t_0 = \varphi_p$ và $dt_j = t_{j-1}d$.

Phức $Q[p]$ có vi phân $(-1)^pd$. Vậy các ánh xạ $(-1)^{pj}t_j$ lập thành một cấu xạ $P \to Q[p]$ trên $[\varphi_p]$. Do đó
$$ c(Y)c(X) = \varepsilon_p\varepsilon_q(-1)^{pq}[\psi_qt_q] . $$
Mặt khác, $\varphi_0, \dots, \varphi_{p-1}, \psi_0t_0, \dots, \psi_{q-1}t_{q-1}, \psi_qt_q$ là một cấu xạ nâng cho $Y \circ X$. Điều kiện mới duy nhất là ở chỗ nối: ánh xạ $Y_0 \to B \to X_{p-1}$ gửi $\psi_0t_0$ đến ảnh của $\varepsilon t_0 = \varphi_p$ trong $X_{p-1}$, và đó là $\varphi_{p-1}d$. Vậy $c(Y \circ X) = \varepsilon_{p+q}[\psi_qt_q]$. Hai kết quả trùng nhau, vì
$$ \frac{(p + q)(p + q + 1)}{2} = \frac{p(p + 1)}{2} + \frac{q(q + 1)}{2} + pq . $$
:::

::: solution exr:exto-multiplicity
Cho $K$ là hạt nhân của $x$ trên $M$. Nó hữu hạn sinh. Một môđun hữu hạn sinh có độ dài hữu hạn đúng khi mọi iđêan nguyên tố chứa linh hóa tử của nó là cực đại. Nếu một iđêan nguyên tố $\mathfrak{p}$ chứa linh hóa tử của $K$, thì $x \in \mathfrak{p}$ và $M_{\mathfrak{p}} \neq 0$. Theo bổ đề Nakayama $(M/xM)_{\mathfrak{p}} \neq 0$, nên $\mathfrak{p}$ là cực đại. Do đó $K$ có độ dài hữu hạn.

Cho $T_n$ là hạt nhân của $x^n$ trên $M$. Các $T_n$ tăng, nên $T_n = T$ với mọi $n$ đủ lớn. Phép nhân với $x^n$ cho một toàn ánh $M/xM \to x^nM/x^{n+1}M$. Một phần tử $m$ nằm trong hạt nhân của nó khi $x^nm = x^{n+1}m'$, tức là khi $m \in T_n + xM$. Vậy hạt nhân là $(T + xM)/xM \cong T/(T \cap xM)$. Nếu $xm \in T$, thì $m \in T_{n+1} = T$, nên $T \cap xM = xT$. Suy ra
$$ \ell(M/x^{n+1}M) - \ell(M/x^nM) = \ell(x^nM/x^{n+1}M) = \ell(M/xM) - \ell(T/xT) . $$
Mọi độ dài này là hữu hạn, theo quy nạp theo $n$. Môđun $T$ có độ dài hữu hạn: mỗi $T_{i+1}/T_i$ nhúng vào $K$ bởi $x^i$. Vậy hạt nhân $K$ và đối hạt nhân $T/xT$ của $x$ trên $T$ có cùng độ dài. Cuối cùng $H_0(x; M) = M/xM$ và $H_1(x; M) = K$.
:::

::: solution exr:exto-flat-sequences
1. Hạt nhân của $M \otimes_R N' \to M \otimes_R N$ là một thương của $\operatorname{Tor}_1^R(M, N'') = 0$ theo @eq:exto-tor-long. Trong cùng dãy đó $\operatorname{Tor}_2^R(M, N'') = 0 \to \operatorname{Tor}_1^R(M, N') \to \operatorname{Tor}_1^R(M, N) \to 0$. Vậy một trong hai nhóm là $0$ với mọi $M$ đúng khi nhóm kia cũng vậy.
2. Cho $Z^i$ là các đối chu trình. Vì $C$ là acyclic, $0 \to Z^i \to C^i \to Z^{i+1} \to 0$ là khớp. Với $i$ đủ lớn ta có $Z^i = 0$. Theo quy nạp lùi và phần 1, mọi $Z^i$ phẳng, và các dãy này vẫn khớp sau $M \otimes_R -$. Vậy $M \otimes_R C$ được ghép từ các dãy khớp ngắn, và nó là acyclic.
3. Cho $R = \mathbb{Z}/4$ và $C^i = R$ với mọi $i \in \mathbb{Z}$, với $d = 2$. Phức này là acyclic. Sau khi lấy tích tensor với $\mathbb{Z}/2$ mọi vi phân là $0$.
:::

::: solution exr:exto-p-inverted
Cho $F$ là tự do với cơ sở $e_0, e_1, \dots$ và $F'$ là tự do với cơ sở $f_0, f_1, \dots$. Dãy
$$ 0 \to F' \to F \to \mathbb{Z}[1/p] \to 0, \qquad f_n \mapsto e_n - pe_{n+1}, \quad e_n \mapsto p^{-n} , $$
là khớp. Ánh xạ thứ nhất là đơn ánh, vì hệ số cuối cùng của ảnh là $-p$ lần hệ số cuối cùng của phần tử. Modulo ảnh của nó, mỗi phần tử của $F$ là một bội nguyên $ae_N$ của một phần tử cơ sở, và $ap^{-N} = 0$ chỉ với $a = 0$.

Vậy $\operatorname{Ext}^1(\mathbb{Z}[1/p], \mathbb{Z})$ là đối hạt nhân của ánh xạ $(a_n) \mapsto (a_n - pa_{n+1})$ trên nhóm mọi dãy số nguyên. Gửi một dãy $(c_n)$ đến $\sum_n p^nc_n \in \mathbb{Z}_p$ modulo $\mathbb{Z}$. Đây là một toàn ánh, vì mỗi số nguyên $p$-adic có một khai triển như vậy. Với $c_n = a_n - pa_{n+1}$ các tổng riêng là $a_0 - p^{N+1}a_{N+1}$, nên tổng là $a_0 \in \mathbb{Z}$. Ngược lại, cho $\sum_n p^nc_n = a_0$ là một số nguyên. Khi đó $a_0 - c_0 - pc_1 - \dots - p^nc_n$ là một số nguyên chia hết cho $p^{n+1}$ trong $\mathbb{Z}_p$, nên cũng chia hết trong $\mathbb{Z}$. Cho $a_{n+1}$ là thương. Khi đó $c_n = a_n - pa_{n+1}$ với mọi $n$. Vậy hạt nhân là ảnh, và đối hạt nhân là $\mathbb{Z}_p/\mathbb{Z}$.
:::

::: solution exr:exto-whitehead
Cho $A' \subseteq A$. Theo @eq:exto-ext-long-first và @cor:exto-pid ánh xạ $\operatorname{Ext}^1(A, \mathbb{Z}) \to \operatorname{Ext}^1(A', \mathbb{Z})$ là toàn ánh. Vậy $\operatorname{Ext}^1(A', \mathbb{Z}) = 0$ với mọi nhóm con. Nếu $A$ có một phần tử cấp $n > 1$, thì $\operatorname{Ext}^1(\mathbb{Z}/n, \mathbb{Z}) = \mathbb{Z}/n$ sẽ là $0$. Vậy $A$ không xoắn, và các nhóm không xoắn hữu hạn sinh là tự do.

Với $A$ đếm được câu trả lời là có, theo một định lý của Stein. Shelah đã chỉ ra rằng các tiên đề thông thường của lý thuyết tập hợp không quyết định được câu hỏi với các nhóm có $\aleph_1$ phần tử [@shelah1974]. Với tiên đề $V = L$ của Gödel mọi nhóm như vậy là tự do. Với tiên đề Martin và phủ định của giả thuyết continuum có một nhóm không tự do.
:::

::: solution exr:exto-monomial
Giả sử $(x_1 \cdots x_d)^t \in (x_1^{t+1}, \dots, x_d^{t+1})$. Trong $M = R/(x_2^{t+1}, \dots, x_d^{t+1})$ ta có $x_1^t(x_2 \cdots x_d)^t = x_1^{t+1}m$ với $m \in M$ nào đó. Phần tử $x_1$ là chính quy trên $M$, vì $x_2^{t+1}, \dots, x_d^{t+1}, x_1$ là một dãy chính quy. Vậy $(x_2 \cdots x_d)^t \in x_1M$, nghĩa là $(x_2 \cdots x_d)^t \in (x_1, x_2^{t+1}, \dots, x_d^{t+1})$. Lặp lại điều này với $x_2$, và cứ thế tiếp tục. Sau $d$ bước $1 \in (x_1, \dots, x_d)$, một mâu thuẫn.

Một *môđun Cohen-Macaulay lớn* là một môđun $M$, không nhất thiết hữu hạn sinh, với $M \neq (x_1, \dots, x_d)M$ mà trên đó $x_1, \dots, x_d$ là một dãy chính quy. Lập luận dùng được với $M$ thay cho $R$ khi các lũy thừa cũng chính quy theo mọi thứ tự trên $M$, và ta có thể đạt được điều này bằng phép đầy đủ hóa. Vậy giả thuyết được suy ra từ sự tồn tại của các môđun như vậy. Hochster đã dựng chúng cho các vành chứa một trường. André đã chứng minh giả thuyết hạng tử trực tiếp, tương đương với giả thuyết đơn thức, cho mọi vành, và đã tìm được các đại số Cohen-Macaulay lớn trong đặc số hỗn hợp [@andre2018].
:::

::: solution exr:exto-cycles
Với $p = 2$ và $p = 3$ chương trình cho cùng các số $\beta_{ij}$. Ở đây $\beta_{00} = 1$, và bảng cho mọi số còn lại mà khác không.

| $n$ | $\beta_{ij}$ |
| --- | --- |
| 3 | $\beta_{12} = 3$, $\beta_{23} = 2$ |
| 4 | $\beta_{12} = 4$, $\beta_{23} = 4$, $\beta_{34} = 1$ |
| 5 | $\beta_{12} = 5$, $\beta_{23} = 5$, $\beta_{35} = 1$ |
| 6 | $\beta_{12} = 6$, $\beta_{23} = 6$, $\beta_{24} = 3$, $\beta_{35} = 6$, $\beta_{46} = 2$ |
| 7 | $\beta_{12} = 7$, $\beta_{23} = 7$, $\beta_{24} = 7$, $\beta_{35} = 14$, $\beta_{46} = 7$, $\beta_{57} = 1$ |
| 8 | $\beta_{12} = 8$, $\beta_{23} = 8$, $\beta_{24} = 12$, $\beta_{35} = 24$, $\beta_{46} = 12$, $\beta_{58} = 1$ |

Môđun cuối cùng là $S(-n)$ với $n = 4, 5, 7, 8$. Với $n = 3$ và $n = 6$ nó là $S(-n)^2$. Điều này gợi ý rằng các bội của $3$ là các ngoại lệ.
:::

::: solution exr:exto-lean
Nhóm `ZMod n` là cyclic, và Mathlib đếm hạt nhân của phép nhân với $m$ trên một nhóm cyclic hữu hạn. Phần còn lại là số phần tử của `ZMod n` và thứ tự của hai số trong gcd.

```lean
import Mathlib

theorem card_ker (m n : ℕ) [NeZero n] :
    Nat.card {x : ZMod n // m • x = 0} = Nat.gcd m n := by
  have h := IsAddCyclic.card_nsmulAddMonoidHom_ker (G := ZMod n) m
  rw [Nat.card_zmod] at h
  rw [Nat.gcd_comm, ← h]
  rfl
```
:::
