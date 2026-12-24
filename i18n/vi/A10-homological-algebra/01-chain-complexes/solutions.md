---
title: "Lời giải"
source: content/A10-homological-algebra/01-chain-complexes/solutions.md
source_hash: "37f35ad7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chcx-opening
1. $n = 0$ trong $\mathbb{F}_2$ nghĩa là $n$ chẵn. Vậy $H^0$ có cơ sở $1, x^2, x^4, \dots$ và $H^1$ có cơ sở $x\,dx, x^3\,dx, x^5\,dx, \dots$.
2. Hạt nhân là $\{0, 2, 4, 6\}$ và ảnh là $\{0, 4\}$. Thương là $\mathbb{Z}/2$.
:::

::: answer chk:chcx-complexes
1. $C_2$ có bậc $-2$, $C_1$ có bậc $-1$, và $C_0$ có bậc $0$.
2. Theo @prop:chcx-euler, $2 - 5 + 2 = -\dim H^1$. Vậy $\dim H^1 = 1$.
3. Điều thứ nhất là định nghĩa, cùng với dãy thứ hai của @eq:chcx-two-sequences. Điều thứ hai là đầu bên trái của @eq:chcx-four-term.
:::

::: answer chk:chcx-covers
1. Với mọi môđun $Y$ có một toàn ánh $F \to Y$ từ một môđun tự do, chẳng hạn với một phần tử cơ sở cho mỗi phần tử của $Y$. Hợp thành $p$ và $y$ với nó. Hợp thành $F \to Y \to X$ vẫn là toàn ánh.
2. Việc $f'$ là đơn cấu được dùng ở hai chỗ: $w$ là duy nhất, và $f'wu = f'av$ cho $wu = av$. Tính khớp tại $B$ cho $yu = fv$ sau một phủ, từ $gyu = 0$.
3. Cho $A_2 = A_3 = B_3 = \mathbb{Z}$, $B_1 = C_1 = C_2 = \mathbb{Z}$, $B_2 = \mathbb{Z}^2$ và $A_1 = C_3 = 0$. Cho $\alpha_2(a) = (a, 0)$, $\gamma_2(a, c) = c$, $v_1(c) = (0, c)$ và $v_2(a, c) = a + c$, và cho mọi ánh xạ khác giữa các bản sao của $\mathbb{Z}$ là ánh xạ đồng nhất. Biểu đồ giao hoán, và $v_2v_1 = 1$.
:::

::: answer chk:chcx-homotopy
1. Trên $v_1$: $(1 - g)(v_1) = v_1 - v_0 = d(e_{01}) = ds(v_1)$, và $sd(v_1) = 0$. Trên $f$: $(1 - g)(f) = f$, $s(f) = 0$, và $sd(f) = s(e_{12} - e_{02} + e_{01}) = f$.
2. Với $n = 1$, một cấu xạ là một cặp $(a, a)$, và $s = a$ là một đồng luân đến $0$. Vậy nhóm là $0$, và $C$ co rút được. Với $n = 0$, một cấu xạ là một cặp $(a, b)$ bất kỳ, và $ds + sd = 0$ với mọi $s$. Vậy nhóm là $\mathbb{Z}^2$.
3. Có. Theo @prop:chcx-homotopy-cohomology, cấu xạ đồng nhất của $H^i(C)$ là $0$, nên $H^i(C) = 0$.
:::

::: answer chk:chcx-quasi-isomorphisms
1. $H^i(g)$ và $H^i(g)H^i(f) = H^i(gf)$ là các đẳng cấu. Vậy $H^i(f) = H^i(g)^{-1}H^i(gf)$ cũng là đẳng cấu.
2. Có. Phức này co rút được, qua $s = 1$.
3. Không. $\operatorname{Hom}(\mathbb{Z}/2, P)$ là $0$, vì $\mathbb{Z}$ không có phần tử cấp $2$. Nhưng $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2$.
:::

::: answer chk:chcx-shift
1. Bậc xích $n$ là bậc $-n$, và $C[1]^{-n} = C^{-n+1} = C_{n-1}$.
2. $Z^0 = 0$, nên $\tau^{\le 0}$ là $0$. $B^0 = 0$, nên $\tau^{\ge 0}$ là toàn bộ phức.
3. Nó là $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \{0, 2\} \to 0 \to \cdots$. Ánh xạ cuối là toàn ánh, nên đối đồng điều ở bậc $n$ là $0$, giống như với toàn bộ phức.
:::

::: answer chk:chcx-hom-tensor
1. $f$ là một cấu xạ khi $df = 0$. Nó đồng luân với $0$ khi $f = dg$ với một $g$ bậc $-1$ nào đó, và khi đó $g$ là đồng luân.
2. Trên $C^1 \otimes C^0$ nó là $a \otimes b \mapsto -a \otimes 2b$, tức là phép nhân với $-2$. Trên $C^0 \otimes C^1$ nó là $a \otimes b \mapsto 2a \otimes b$, tức là phép nhân với $2$.
3. Viết $1$ cho phần tử sinh ở bậc $-1$. Khi đó $d(1 \otimes c) = (-1)^{-1}\, 1 \otimes dc = -(1 \otimes dc)$. Vi phân đi qua một phần tử bậc lẻ.
:::

::: answer chk:chcx-double
1. Ánh xạ dọc đi ra từ $C^{1,0}$, vì ở đó $p = 1$. Nó trở thành $-3$.
2. $C$ là $0$ với $q < 0$ và với $p$ nhỏ, nên có thể áp dụng @thm:chcx-acyclic-rows. Các số hạng là $\operatorname{Tot}(C)^n = C^{n,0} \oplus C^{n-1,1}$.
3. Phép nhúng $H \to C$ là một cấu xạ giữa các phức kép. Trên mỗi hàng nó là một tựa đẳng cấu, vì hàng của $C$ chỉ có đối đồng điều tại $p = 0$, và ở đó đối đồng điều là $H^{0,q}$. Vậy $\operatorname{Tot}(H) \to \operatorname{Tot}(C)$ là một tựa đẳng cấu theo @cor:chcx-rows-qis. $\operatorname{Tot}(H)$ là phức $H^{0,\bullet}$.
:::

## Bài tập

::: solution exr:chcx-small
$d(d(n)) = d(2n, 0) = 3 \cdot 0 = 0$. $d^0$ là đơn ánh, nên $H^0 = 0$. $Z^1 = \{(u, 0)\}$ và $B^1 = \{(2n, 0)\}$, nên $H^1 \cong \mathbb{Z}/2$. Ảnh của $d^1$ là $3\mathbb{Z}$, nên $H^2 = \mathbb{Z}/3$.
:::

::: solution exr:chcx-euler
Theo @prop:chcx-euler, $1 - \dim H^1 = 2 - 5 + 4 - 1 = 0$, nên $\dim H^1 = 1$. Hạng của $d^0$ là $2 - 1 = 1$. $H^3 = 0$ nói rằng $d^2$ là toàn ánh, nên hạng của nó là $1$. $H^2 = 0$ cho hạng $4 - 1 = 3$ cho $d^1$. Kiểm tra lại: $5 - 3 - 1 = 1$.
:::

::: solution exr:chcx-shift-write
Các số hạng của cả ba là $C^0, C^1, C^2$ theo thứ tự này. Trong $C[1]$ chúng có các bậc $-1, 0, 1$ và các ánh xạ là $-d^0, -d^1$. Trong $C[-1]$ chúng có các bậc $1, 2, 3$ và các ánh xạ là $-d^0, -d^1$. Trong $C[2]$ chúng có các bậc $-2, -1, 0$ và các ánh xạ là $d^0, d^1$.
:::

::: solution exr:chcx-vector-square
$\operatorname{Tot}(C)$ là $k \to k^2 \to k$ ở các bậc $0, 1, 2$, với $1 \mapsto (\alpha, \beta)$ và $(u, v) \mapsto -\beta u + \alpha v$, trong đó $u$ thuộc $C^{1,0}$. Nếu $(\alpha, \beta) \neq (0, 0)$, ánh xạ thứ nhất có hạng $1$ và ánh xạ thứ hai là toàn ánh. Hạt nhân của ánh xạ thứ hai có số chiều $1$, nên nó là ảnh của ánh xạ thứ nhất, và phức là acyclic. Nếu $\alpha = \beta = 0$, mọi ánh xạ đều là $0$, đối đồng điều là $k$, $k^2$, $k$, và phức không phải là acyclic.
:::

::: solution exr:chcx-homotopy-cohomology
Cho $\iota\colon Z^i(A) \to A^i$ là phép nhúng. Khi đó $d\iota = 0$, nên $(f - g)\iota = ds\iota + sd\iota = d^{i-1}_B(s\iota)$. Cấu xạ này phân tích qua $B^i(B)$. Vậy cấu xạ $Z^i(A) \to Z^i(B) \to H^i(B)$ mà $f - g$ cảm sinh là $0$. Nó là $H^i(f) - H^i(g)$ sau toàn cấu $Z^i(A) \to H^i(A)$, nên $H^i(f) = H^i(g)$.
:::

::: solution exr:chcx-homotopy-equivalences
1. Các tương đương đồng luân là các đẳng cấu của $\mathsf{K}(\mathcal{A})$. Trong mọi phạm trù, nếu hai trong số $f$, $g$ và $gf$ là đẳng cấu, thì cấu xạ thứ ba cũng vậy. Chẳng hạn $f = g^{-1}(gf)$.
2. Cho $A = C = 0$, và cho $B$ là $\mathbb{Z}$ ở bậc $0$. Khi đó $gf = 1_0$, nhưng $B$ không đẳng cấu với $0$ trong $\mathsf{K}(\mathsf{Ab})$, vì $H^0(B) \neq 0$.
:::

::: solution exr:chcx-vector-spaces
Chọn phép phân tích của gợi ý. Khi đó $d$ là $0$ trên $B^i \oplus W^i$ và gửi $L^i$ đẳng cấu lên $B^{i+1}$. Cho $W$ là phức có các số hạng $W^i$ và các vi phân $0$. Phép nhúng $j\colon W \to C$ và phép chiếu $q\colon C \to W$ là các cấu xạ phức, và $qj = 1$. Cho $s$ trên $B^{i+1}$ là ánh xạ ngược của $d\colon L^i \to B^{i+1}$, và $0$ trên $W$ và $L$. Trên $L^i$ ta có $sd = 1$ và $ds = 0$, trên $B^i$ ta có $ds = 1$ và $sd = 0$, và trên $W^i$ cả hai đều là $0$. Vậy $1 - jq = ds + sd$. Và $W^i \cong Z^i/B^i = H^i(C)$.

Cho $f\colon C \to C'$ là một tựa đẳng cấu. Trong phạm trù đồng luân, nó đẳng cấu với một cấu xạ giữa các phức có mọi vi phân bằng $0$. Trên các phức như vậy, $H^i$ là số hạng bậc $i$, nên cấu xạ này là một đẳng cấu ở mỗi bậc. Vậy $f$ là một đẳng cấu trong phạm trù đồng luân.
:::

::: solution exr:chcx-bounded-projective
$Z^{i}(C) = 0$ với $i > n$, và $0$ là xạ ảnh. Giả sử $Z^{i+1}(C)$ là xạ ảnh. Vì $C$ là acyclic, $B^{i+1}(C) = Z^{i+1}(C)$, và dãy $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ là khớp. Nó chẻ ra, vì số hạng cuối của nó là xạ ảnh (@thm:proj-equivalent). Vậy $Z^i(C)$ là một hạng tử trực tiếp của môđun xạ ảnh $C^i$, và nó là xạ ảnh (@prop:proj-direct-sum). Các cách chẻ ra cho các phép co rút $C^i \to Z^i(C)$ với mọi $i$, nên $C$ co rút được theo @exr:chcx-split.
:::

::: solution exr:chcx-signs
Với $f$ bậc $n$, phần tử $df$ có bậc $n + 1$, nên
$$ d(df) = d_B(d_B f - (-1)^n f d_A) + (-1)^n (d_B f - (-1)^n f d_A) d_A = -(-1)^n d_B f d_A + (-1)^n d_B f d_A = 0 . $$
Với $a \in A^i$, phần tử $da$ có bậc $i + 1$, nên
$$ d(d(a \otimes b)) = (-1)^{i+1} da \otimes db + (-1)^i da \otimes db = 0 . $$
:::

::: solution exr:chcx-swap
Viết $\sigma$ cho ánh xạ này. Nó là một đẳng cấu ở mỗi bậc. Với $a \in A^i$ và $b \in B^j$,
$$ d\sigma(a \otimes b) = (-1)^{ij}\bigl(db \otimes a + (-1)^j b \otimes da\bigr), $$
$$ \sigma d(a \otimes b) = (-1)^{(i+1)j}\, b \otimes da + (-1)^{i + i(j+1)}\, db \otimes a . $$
Hai biểu thức bằng nhau, vì $(i + 1)j = ij + j$ và $i + i(j + 1) = ij + 2i$. Nếu không có dấu, nói chung ánh xạ này không phải là một cấu xạ. Cho $R = \mathbb{Z}$, và cho $A = B$ là $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ ở các bậc $0$ và $1$. Với các phần tử sinh $a$ của $A^1$ và $b$ của $B^0$, $d(b \otimes a) = db \otimes a$, nhưng ảnh của $d(a \otimes b) = -a \otimes db$ là $-db \otimes a$.
:::

::: solution exr:chcx-split
Cho $\iota^i\colon Z^i(C) \to C^i$ là phép nhúng. Giả sử $1 = ds + sd$. Khi đó $C$ là acyclic, như trong @chk:chcx-homotopy. Vì $d(ds) = 0$, ta có $d^{i-1}s^i = \iota^i r^i$ với một $r^i\colon C^i \to Z^i(C)$ nào đó. Khi đó $\iota^i r^i \iota^i = ds\iota^i = \iota^i$, nên $r^i\iota^i = 1$.

Ngược lại, cho $C$ là acyclic với các phép co rút $r^i$. Viết $d^i = \iota^{i+1}e^i$. Khi đó $e^i\colon C^i \to Z^{i+1}(C)$ là toàn cấu với hạt nhân $Z^i(C)$. Cấu xạ $1 - \iota^i r^i$ là $0$ trên $Z^i(C)$, nên nó là $t^{i+1}e^i$ với một $t^{i+1}\colon Z^{i+1}(C) \to C^i$ nào đó. Ta có $e^i t^{i+1} e^i = e^i - e^i\iota^i r^i = e^i$, nên $e^i t^{i+1} = 1$. Đặt $s^{i+1} = t^{i+1}r^{i+1}\colon C^{i+1} \to C^i$. Khi đó
$$ s^{i+1}d^i + d^{i-1}s^i = t^{i+1}r^{i+1}\iota^{i+1}e^i + \iota^i e^{i-1} t^i r^i = t^{i+1}e^i + \iota^i r^i = 1 . $$
:::

::: solution exr:chcx-dual-snake
Khẳng định đối ngẫu của @eq:chcx-snake-rule là: nếu $m\colon \operatorname{coker} a \to T$ là đơn cấu, và $y'\colon B' \to T$ và $w'\colon C \to T$ thỏa $y'f' = m\pi$ và $w'g = y'b$, thì $m\delta' = w'\kappa$. Theo khẳng định đối ngẫu của @prop:chcx-covers, có $m$, $y'$ và $w'$ như vậy. Cho $p$, $y$ và $w$ như trong phép dựng $\delta$, với $gy = \kappa p$ và $f'w = by$. Khi đó
$$ m\delta p = m\pi w = y'f'w = y'by = w'gy = w'\kappa p = m\delta' p . $$
Vì $m$ là đơn cấu và $p$ là toàn cấu, $\delta = \delta'$.
:::

::: solution exr:chcx-two-totals
1. Các số hạng khác không lập thành một cầu thang đi từ $C^{0,1}$ lên trên và sang trái: $C^{-1,1}$, $C^{-1,2}$, $C^{-2,2}$, và cứ thế tiếp tục. Hàng $q$ là $C^{-q,q} \to C^{-q+1,q}$ với $q \geq 1$, và ánh xạ là ánh xạ đồng nhất của $k$. Vậy mọi hàng đều khớp.
2. Các phức toàn phần chỉ có các bậc $0$ và $1$. Viết $x_i$ cho thành phần trong $C^{-i,i}$ và $y_i$ cho thành phần trong $C^{-i,i+1}$. Khi đó $D$ là $y_0 = x_1$ và $y_i = x_{i+1} + (-1)^i x_i$ với $i \geq 1$. Với mọi dãy $y$, các phương trình này lần lượt xác định $x_1, x_2, \dots$. Vậy $D$ là song ánh trên các tích.
3. Trên các tổng, $D$ là đơn ánh, vì nó là hạn chế của ánh xạ trong phần 2. Nếu $y_i = 0$ với mọi $i > N$, thì $x_{i+1} = -(-1)^i x_i$ với $i > N$. Vậy có các dấu $\varepsilon_i$, không phụ thuộc vào $y$, sao cho $\varepsilon_i x_i$ là cùng một phần tử $\lambda(y)$ với mọi $i$ lớn. Ánh xạ $\lambda$ là tuyến tính, và nó khác $0$, vì $y = (1, 0, 0, \dots)$ cho $x_i = \pm 1$ với mọi $i$. Nghiệm $x$ chỉ có hữu hạn thành phần khác không đúng khi $\lambda(y) = 0$. Vậy ảnh của $D$ là $\ker \lambda$, và đối hạt nhân của $D$ là $k$. Trong chứng minh của @thm:chcx-acyclic-rows, cầu thang bắt đầu tại $C^{0,1}$ không bao giờ kết thúc, vì không có $p_0$.
:::

::: solution exr:chcx-keeps-qis
Cho $0 \to M' \to M \to M'' \to 0$ là khớp, và đọc nó như một phức $C$. Phức này là acyclic, nên $0 \to C$ là một tựa đẳng cấu. Vì $F(0) = 0$, cấu xạ $0 \to F(C)$ là một tựa đẳng cấu. Vậy $F(C)$ là acyclic, tức là $0 \to F(M') \to F(M) \to F(M'') \to 0$ khớp.
:::

::: solution exr:chcx-total-rank
1. Hạng của một tích tensor là tích của các hạng, nên nó là $2^d$. Cho $K_{(j)} = K_1 \otimes_R \cdots \otimes_R K_j$ và $R_j = R/(x_1, \dots, x_j)$. Ta chỉ ra bằng quy nạp rằng ánh xạ thương $K_{(j)} \to R_j[-j]$ là một tựa đẳng cấu. Với $j = 0$, đây là $R = R$. Các số hạng của $K_{j+1}$ là $R$, nên ánh xạ $K_{(j)} \otimes_R K_{j+1} \to R_j[-j] \otimes_R K_{j+1}$ là một tựa đẳng cấu trên các hàng. Theo @cor:chcx-rows-qis nó là một tựa đẳng cấu. Phức đích là $R_j \xrightarrow{\pm x_{j+1}} R_j$ ở các bậc $j$ và $j + 1$. Ánh xạ này là đơn ánh, vì $R_j$ là một vành đa thức theo $x_{j+1}, \dots, x_d$, và đối hạt nhân của nó là $R_{j+1}$. Với $j = d$, đối đồng điều là $R_d = k$ ở bậc $d$.
2. Phép nhân với $x_1$ trên không gian hữu hạn chiều $H^i(C)$ thỏa một phương trình đa thức, nên một phần tử khác không của $R$ triệt tiêu $H^i(C)$. Cho $Q$ là trường phân thức. Địa phương hóa là khớp (@prop:injf-localization-exact), nên $H^i(C \otimes_R Q) = H^i(C) \otimes_R Q = 0$ (@prop:chcx-exact-functors). Theo @prop:chcx-euler, tổng đan dấu các hạng của các $C^i$ là $0$, nên tổng của chúng là chẵn. Nó khác $0$, vì $H(C) \neq 0$.
3. Dự án này không có một câu trả lời duy nhất. Lấy một môđun khác không có độ dài hữu hạn và chiều xạ ảnh hữu hạn trên một vành địa phương có số chiều $d$. Bản tóm tắt của @walker2017 nói rằng tổng các số Betti của nó ít nhất là $2^d$ trong một số lớn các trường hợp. Bản tóm tắt của @iyengarwalker2018 nói rằng có những phức tự do hữu hạn mà hạng toàn phần, hoặc độ dài toàn phần của đồng điều, nhỏ hơn dự đoán của một số giả thuyết. Báo cáo của bạn phải nêu các vành, các đặc số và các giá trị của $d$ trong cả hai bài.
:::

::: solution exr:chcx-complexity
Đây là một phác thảo về những gì có thể chờ đợi.

1. Đối đồng điều là $\mathbb{Z}$ ở bậc $0$ và là một nhóm tự do hạng $\binom{n}{k+1}$ ở bậc $-k$, với $1 \leq k < n$. Hãy so sánh đầu ra với điều này. Các ma trận có $\binom{n+1}{j}$ hàng và chỉ $j + 1$ phần tử khác không trong một cột.
2. Hạng modulo $p$ không vượt quá hạng trên $\mathbb{Q}$, và bằng nhau đúng khi $p$ không chia hết phần tử khác không nào trên đường chéo của dạng chuẩn Smith. Vậy hạng lớn nhất mà bạn tìm được là một chặn dưới của hạng thật. Hạng trên $\mathbb{Q}$ trừ hạng modulo $p$ là số các phần tử khác không trên đường chéo mà $p$ chia hết. Nó không cho biết lũy thừa nào của $p$ chia hết chúng. Nó không nói gì về các số nguyên tố mà bạn chưa thử.
3. So sánh các phương pháp cho ma trận có ít phần tử khác không, và cách mà bài báo tìm các số nguyên tố có thể xuất hiện.
:::

::: solution exr:chcx-compute-derivative
Ma trận có phần tử $n$ ở vị trí của $x^{n-1}\,dx$ và $x^n$, với $1 \leq n \leq N$, và $0$ ở các vị trí khác. Hạng của nó modulo $p$ là số các $n \leq N$ mà $p$ không chia hết, tức là $N - \lfloor N/p \rfloor$. Vậy $\dim H^0 = N + 1 - (N - \lfloor N/p \rfloor) = \lfloor N/p \rfloor + 1$ và $\dim H^1 = \lfloor N/p \rfloor$. Hàm `Derivative` của gói dựng ma trận, và `RankMod` tìm hạng. Bài kiểm thử `TestDerivative` so sánh cả hai với $p = 2, 3, 5, 7$ và $N \leq 20$.
:::

::: solution exr:chcx-lean-homotopy
Mathlib có khẳng định này dưới dạng một bổ đề về `Homotopy`.

```lean
import Mathlib

open CategoryTheory

example {V : Type*} [Category V] [Abelian V] {A B : CochainComplex V ℤ}
    (f g : A ⟶ B) (h : Homotopy f g) (i : ℤ) :
    HomologicalComplex.homologyMap f i = HomologicalComplex.homologyMap g i :=
  h.homologyMap_eq i
```
:::
