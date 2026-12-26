---
title: Vị nhóm và các môđun của nó
source: content/F14-monoidal-categories/04-hopf-algebras/02-hpfm-monoids.md
source_hash: "82d90232"
translator: agent
reviewed_by: ""
---

Một [[monoid-object|vật vị nhóm]] $(M, \mu, \eta)$ có phép nhân $\mu \colon M \otimes M \to M$ và đơn vị $\eta \colon I \to M$ (@def:mcc-monoid-object). Trong tập hợp, đó là một vị nhóm; trong nhóm abel, đó là một vành; còn trong không gian vectơ, đó là một đại số (@thm:mcc-monoid-objects). Vị nhóm tác động lên tập hợp, và vành tác động lên môđun. Định nghĩa chung là gì?

## Môđun

Trong cả chương, ta bỏ các ánh xạ $\alpha$, $\lambda$ và $\rho$ trong công thức, như @cor:mlch-diagrams cho phép. Vậy $\mu \circ (\mu \otimes 1) = \mu \circ (1 \otimes \mu)$ là luật kết hợp, và $\mu \circ (\eta \otimes 1) = 1 = \mu \circ (1 \otimes \eta)$ là các luật đơn vị. @fig:hpfm-monoid-axioms cho thấy các luật này bằng hình.

::: figure fig:hpfm-monoid-axioms {fig=f14-hpfm-monoid-axioms width=0.95}
Phía trên: luật kết hợp và các luật đơn vị của một vị nhóm. Một chấm ở chỗ hai sợi gặp nhau là $\mu$, và một vòng tròn nhỏ ở đầu một sợi là $\eta$. Phía dưới: các luật của một đối vị nhóm (@sec:hpfm-coalgebras) chính là các hình ấy lật ngược lại.
:::

::: definition def:hpfm-module (Môđun trên một vật vị nhóm)
Cho $(M, \mu, \eta)$ là một vật vị nhóm của một phạm trù monoidal $\mathcal{C}$. Một **môđun trên một vật vị nhóm** $M$ (môđun trái) là một vật $X$ của $\mathcal{C}$ cùng với một cấu xạ $a \colon M \otimes X \to X$, gọi là *tác động*, sao cho
$$ a \circ (\mu \otimes 1_X) = a \circ (1_M \otimes a) , \qquad a \circ (\eta \otimes 1_X) = 1_X . $$ {#eq:hpfm-module}
Một cấu xạ môđun $f \colon (X, a) \to (Y, b)$ là một cấu xạ $f \colon X \to Y$ sao cho $f \circ a = b \circ (1_M \otimes f)$. Các môđun lập thành phạm trù $\mathsf{Mod}_M(\mathcal{C})$.
:::

Trong tập hợp, hai luật trở thành $(mn) x = m(nx)$ và $1x = x$, nên một môđun trên $M$ là một tập hợp với một tác động của $M$. Trong nhóm abel, một môđun trên một vành $R$ là một $R$-môđun trái, và trong không gian vectơ, một môđun trên $K[G]$ là một biểu diễn của $G$. Với mỗi vật $X$ có một môđun tự do $M \otimes X$.

::: proposition prop:hpfm-free-module (Môđun tự do)
Cho $M$ là một vật vị nhóm và $X$ là một vật của $\mathcal{C}$. Khi đó $(M \otimes X, \, \mu \otimes 1_X)$ là một môđun. Với mỗi môđun $(Y, b)$ và mỗi cấu xạ $f \colon X \to Y$ trong $\mathcal{C}$, có đúng một cấu xạ môđun $\hat{f} \colon M \otimes X \to Y$ sao cho $\hat{f} \circ (\eta \otimes 1_X) = f$, cụ thể là $\hat{f} = b \circ (1_M \otimes f)$.
:::

::: proof
Hai luật trong @eq:hpfm-module cho $\mu \otimes 1_X$ là luật kết hợp và luật đơn vị thứ nhất của $M$, với sợi $X$ ở bên phải. Cấu xạ $\hat{f} = b \circ (1 \otimes f)$ là một cấu xạ môđun, vì
$$ \hat{f} \circ (\mu \otimes 1_X) = b \circ (\mu \otimes 1_Y) \circ (1 \otimes 1 \otimes f) = b \circ (1 \otimes b) \circ (1 \otimes 1 \otimes f) = b \circ (1 \otimes \hat{f}) . $$
Bước thứ nhất là một phép hoán đổi, và bước thứ hai là luật của $(Y, b)$. Ta cũng có $\hat{f} \circ (\eta \otimes 1_X) = b \circ (\eta \otimes 1_Y) \circ f = f$.

Bây giờ cho $h$ là một cấu xạ môđun bất kỳ với $h \circ (\eta \otimes 1_X) = f$. Theo luật đơn vị thứ hai, $1_{M \otimes X} = (\mu \otimes 1_X) \circ (1 \otimes \eta \otimes 1_X)$. Do đó
$$ h = h \circ (\mu \otimes 1_X) \circ (1 \otimes \eta \otimes 1_X) = b \circ (1 \otimes h) \circ (1 \otimes \eta \otimes 1_X) = b \circ (1 \otimes f) . $$
:::

F6 có mệnh đề này ở một dạng khác. Hàm tử $T(X) = M \otimes X$ là một [[monad|đơn tử]], và @eq:hpfm-module nói rằng $(X, a)$ là một đại số của $T$ (@def:mnd-algebra). Khi đó mệnh đề trên chính là định lý về đại số tự do, @thm:mnd-eilenberg-moore.

## Hàm tử đưa vị nhóm đến vị nhóm

Phép dựng đại số nhóm chuyển các vị nhóm trong tập hợp thành các vị nhóm trong không gian vectơ. Mệnh đề tiếp theo bao quát mọi phép chuyển như thế.

::: proposition prop:hpfm-lax-monoid (Hàm tử lỏng bảo toàn vị nhóm và môđun)
Cho $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử monoidal lỏng, $(M, \mu, \eta)$ là một vật vị nhóm của $\mathcal{C}$ và $(X, a)$ là một môđun trên $M$.

1. $F(M)$ là một vật vị nhóm với phép nhân $F(\mu) \circ \varphi_{M, M}$ và đơn vị $F(\eta) \circ \varphi_0$.
2. $F(X)$ là một môđun trên $F(M)$ với tác động $F(a) \circ \varphi_{M, X}$.
3. Nếu $f$ là một cấu xạ của các vật vị nhóm hoặc của các môđun trên $M$, thì $F(f)$ cũng vậy.
:::

::: proof
Ta chứng minh các luật của phần 2. Các luật của phần 1 là trường hợp $X = M$, $a = \mu$, cùng với luật đơn vị thứ hai, vốn là ảnh gương của luật thứ nhất. Luật thứ nhất trong @eq:hpfm-module đúng vì
$$ \begin{aligned} F(a) \circ \varphi_{M, X} \circ (F(\mu) \varphi_{M, M} \otimes 1) &= F(a) \circ F(\mu \otimes 1_X) \circ \varphi_{M \otimes M, X} \circ (\varphi_{M, M} \otimes 1) \\ &= F(a) \circ F(1_M \otimes a) \circ \varphi_{M, M \otimes X} \circ (1 \otimes \varphi_{M, X}) \\ &= F(a) \circ \varphi_{M, X} \circ (1 \otimes F(a) \varphi_{M, X}) . \end{aligned} $$
Bước đầu và bước cuối dùng tính tự nhiên của $\varphi$. Bước giữa dùng luật của $X$ và tiên đề thứ nhất của hàm tử lỏng (@def:mcc-monoidal-functor). Với đơn vị,
$$ F(a) \circ \varphi_{M, X} \circ (F(\eta) \varphi_0 \otimes 1) = F(a \circ (\eta \otimes 1_X)) \circ \varphi_{I, X} \circ (\varphi_0 \otimes 1) = 1_{F(X)} , $$
do tính tự nhiên, luật đơn vị của $X$ và tiên đề đơn vị của $F$. Với phần 3, cho $f \colon (X, a) \to (Y, b)$ là một cấu xạ môđun. Khi đó $F(f) \circ F(a) \circ \varphi_{M, X} = F(b) \circ F(1 \otimes f) \circ \varphi_{M, X} = F(b) \circ \varphi_{M, Y} \circ (1 \otimes F(f))$. Với các vật vị nhóm, hãy thay $1 \otimes f$ bằng $f \otimes f$, và chú ý rằng $F(f) \circ F(\eta) \circ \varphi_0 = F(\eta') \circ \varphi_0$.
:::

::: example ex:hpfm-lax-monoid (Hai hàm tử)
1. Hàm tử không gian vectơ tự do $X \mapsto K^{(X)}$ là monoidal mạnh (@prop:mcc-free-strong). Nó đưa một vị nhóm $M$ đến đại số vị nhóm $K[M] = K^{(M)}$ với $e_m e_n = e_{mn}$, và đưa một tập hợp có tác động của $M$ đến một môđun trên $K[M]$. Ta viết $m$ cho vectơ cơ sở $e_m$.
2. Với một nhóm $G$, hàm tử $V \mapsto V^G$ từ $\operatorname{Rep}_K(G)$ đến các không gian vectơ là monoidal lỏng, vì $v \otimes w$ bất biến nếu $v$ và $w$ bất biến. Vậy nếu $G$ tác động lên một đại số hữu hạn chiều bằng các tự đẳng cấu, thì các phần tử bất biến lập thành một đại số.
:::

## Vị nhóm phổ dụng

Ta có thể dựng bao nhiêu cấu xạ $M^{\otimes 3} \to M^{\otimes 2}$ từ $\mu$ và $\eta$? Các luật nói rằng một số hình bằng nhau. Bây giờ ta tìm một phạm trù trong đó chỉ những hình ấy bằng nhau.

Cho $\mathsf{Ord}$ là phạm trù có các vật $n = 0, 1, 2, \dots$, trong đó $n$ là ký hiệu của tập sắp thứ tự $\{1, \dots, n\}$. Một cấu xạ $f \colon m \to n$ là một ánh xạ bảo toàn thứ tự: $i \le j$ kéo theo $f(i) \le f(j)$. Với $f \colon m \to n$ và $f' \colon m' \to n'$, gọi $f \oplus f' \colon m + m' \to n + n'$ là ánh xạ bằng $f$ trên $m$ phần tử đầu và bằng $f'$, dời đi $n$, trên các phần tử còn lại. Điều này làm cho $\mathsf{Ord}$ thành một phạm trù monoidal ngặt với vật đơn vị 0.

Với mỗi $n$ có đúng một ánh xạ $n \to 1$. Vậy vật 1 với $2 \to 1$ và $0 \to 1$ là một vật vị nhóm: mỗi luật so sánh hai ánh xạ đến 1. Một ánh xạ $f \colon m \to n$ được cho bởi các cỡ $k_1, \dots, k_n \ge 0$ của các tập $f^{-1}(1), \dots, f^{-1}(n)$, với $k_1 + \dots + k_n = m$, vì các tập ấy nằm nối tiếp nhau.

::: example ex:hpfm-four-maps (Bốn ánh xạ từ 3 đến 2)
Các cỡ là $(3, 0)$, $(2, 1)$, $(1, 2)$ và $(0, 3)$. Khi vẽ thành cây, mỗi giá trị $j$ là một gốc có $k_j$ lá:
$$ \mu_3 \otimes \eta , \qquad \mu \otimes 1 , \qquad 1 \otimes \mu , \qquad \eta \otimes \mu_3 , \qquad \text{trong đó } \mu_3 = \mu \circ (\mu \otimes 1) . $$
Trong một vị nhóm, chúng đưa $(x, y, z)$ đến $(xyz, 1)$, $(xy, z)$, $(x, yz)$ và $(1, xyz)$.
:::

Trong một vật vị nhóm $M$, đặt $\mu_0 = \eta$ và $\mu_{k + 1} = \mu \circ (\mu_k \otimes 1_M)$. Vậy $\mu_k \colon M^{\otimes k} \to M$ nhân $k$ nhân tử với nhau, với $\mu_1 = 1_M$ và $\mu_2 = \mu$.

::: lemma lem:hpfm-associativity (Tích của các tích)
Với $k_1, \dots, k_n \ge 0$ và $k = k_1 + \dots + k_n$, ta có $\mu_n \circ (\mu_{k_1} \otimes \dots \otimes \mu_{k_n}) = \mu_k$.
:::

::: proof
Trước hết xét $n = 2$. Ta chứng minh $\mu \circ (\mu_j \otimes \mu_k) = \mu_{j + k}$ bằng quy nạp theo $k$. Với $k = 0$, vế trái là $\mu \circ (1 \otimes \eta) \circ \mu_j = \mu_j$. Với bước quy nạp,
$$ \mu \circ (\mu_j \otimes \mu_{k + 1}) = \mu \circ (1 \otimes \mu) \circ (\mu_j \otimes \mu_k \otimes 1) = \mu \circ (\mu \otimes 1) \circ (\mu_j \otimes \mu_k \otimes 1) = \mu \circ (\mu_{j + k} \otimes 1) = \mu_{j + k + 1} . $$
Bây giờ ta quy nạp theo $n$. Với $n = 0$, cả hai vế đều là $\eta$. Với bước quy nạp, đặt $k' = k_1 + \dots + k_n$. Vì $\mu_{n + 1} = \mu \circ (\mu_n \otimes 1)$, vế trái cho $n + 1$ là $\mu \circ (\mu_{k'} \otimes \mu_{k_{n + 1}})$ theo giả thiết quy nạp, và nó bằng $\mu_{k' + k_{n + 1}}$ theo trường hợp $n = 2$.
:::

::: theorem thm:hpfm-universal-monoid (Vị nhóm phổ dụng)
Cho $(M, \mu, \eta)$ là một vật vị nhóm của một phạm trù monoidal ngặt $\mathcal{C}$. Có đúng một hàm tử monoidal ngặt $E \colon \mathsf{Ord} \to \mathcal{C}$ đưa vật 1 đến $M$, ánh xạ $2 \to 1$ đến $\mu$ và ánh xạ $0 \to 1$ đến $\eta$. Nếu $f \colon m \to n$ có các cỡ $k_1, \dots, k_n$, thì
$$ E(f) = \mu_{k_1} \otimes \mu_{k_2} \otimes \dots \otimes \mu_{k_n} . $$ {#eq:hpfm-universal}
:::

::: proof
*Tính duy nhất.* Cho $E$ là một hàm tử như thế. Cấu xạ $\mu_k$ của vật vị nhóm 1 trong $\mathsf{Ord}$ là một ánh xạ $k \to 1$, nên nó là ánh xạ duy nhất $k \to 1$. Một ánh xạ $f$ với các cỡ $k_1, \dots, k_n$ là tổng $\mu_{k_1} \oplus \dots \oplus \mu_{k_n}$ của các ánh xạ như thế. Một hàm tử monoidal ngặt bảo toàn $\otimes$ và phép hợp thành, nên nó đưa $\mu_k$ trong $\mathsf{Ord}$ đến $\mu_k$ trong $\mathcal{C}$, và từ đó suy ra @eq:hpfm-universal.

*Sự tồn tại.* Định nghĩa $E(n) = M^{\otimes n}$ và định nghĩa $E(f)$ bằng @eq:hpfm-universal. Ánh xạ đồng nhất của $n$ có các cỡ $1, \dots, 1$, nên $E(1_n) = 1$. Các cỡ của $f \oplus f'$ là các cỡ của $f$, tiếp theo là các cỡ của $f'$, nên $E(f \oplus f') = E(f) \otimes E(f')$. Các giá trị tại $2 \to 1$ và $0 \to 1$ là $\mu$ và $\eta$. Bây giờ cho $f \colon m \to n$ có các cỡ $k_1, \dots, k_n$ và cho $g \colon n \to p$ có các cỡ $l_1, \dots, l_p$. Tập $(g \circ f)^{-1}(1)$ là hợp của $f^{-1}(1), \dots, f^{-1}(l_1)$, nên cỡ của nó là $k_1 + \dots + k_{l_1}$. Nhân tử thứ nhất của $E(g) \circ E(f)$ là
$$ \mu_{l_1} \circ (\mu_{k_1} \otimes \dots \otimes \mu_{k_{l_1}}) = \mu_{k_1 + \dots + k_{l_1}} $$
theo @lem:hpfm-associativity. Các nhân tử khác cũng vậy, với các nhóm cỡ tiếp theo. Vậy $E(g) \circ E(f) = E(g \circ f)$.
:::

Nếu $\mathcal{C}$ không ngặt, hãy áp dụng định lý trong một phạm trù ngặt tương đương (@thm:mlch-strictification). Hàm tử đi ngược lại là monoidal mạnh (@thm:mnct-equivalence). Ta được một hàm tử monoidal mạnh $\mathsf{Ord} \to \mathcal{C}$.

Vậy một hình dựng từ $\mu$ và $\eta$ là ảnh của một ánh xạ trong $\mathsf{Ord}$, và ta đọc ánh xạ này bằng cách đi theo mỗi sợi từ trên xuống dưới. Hai hình bằng nhau trong mọi vị nhóm khi và chỉ khi chúng cho cùng một ánh xạ. Vậy có thể dựng đúng bốn cấu xạ $M^{\otimes 3} \to M^{\otimes 2}$ từ $\mu$ và $\eta$, đó là các cấu xạ trong @ex:hpfm-four-maps. Trong một vị nhóm đặc biệt, một số trong bốn cấu xạ ấy có thể bằng nhau.

Cũng có một dạng chuẩn. Mỗi $f \colon m \to n$ viết được theo đúng một cách thành một toàn ánh $m \to r$, tiếp theo là một đơn ánh $r \to n$, trong đó $r$ là số giá trị của $f$. Toàn ánh gồm các phép nhân và đơn ánh gồm các đơn vị, như trong @fig:hpfm-ordinals. Vậy mỗi hình của một vị nhóm có thể vẽ lại với mọi phép nhân ở trước và mọi đơn vị ở sau.

::: figure fig:hpfm-ordinals {fig=f14-hpfm-ordinals width=0.95}
Ánh xạ $f \colon 5 \to 4$ với các cỡ $(2, 0, 3, 0)$. Bên trái: ánh xạ vẽ bằng mũi tên. Ở giữa: cùng ánh xạ ấy, viết thành một toàn ánh $5 \to 2$, tiếp theo là một đơn ánh $2 \to 4$. Bên phải: biểu đồ dây. Mọi phép nhân đứng phía trên mọi đơn vị.
:::

::: check chk:hpfm-monoids
1. Một môđun trên vị nhóm một phần tử, trong tập hợp, là gì?
2. Ánh xạ $4 \to 2$ nào trong $\mathsf{Ord}$ ứng với hình $\mu \circ (\mu \otimes 1) \circ (1 \otimes \eta \otimes 1)$ đứng cạnh một phép nhân $\mu$?
3. $\mathsf{Ord}$ có bao nhiêu cấu xạ $n \to 1$ và bao nhiêu cấu xạ $1 \to n$?
:::
