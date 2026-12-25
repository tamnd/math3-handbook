---
title: Bổ đề Burnside
source: content/D2-combinatorics/10-polya/02-pol-burnside.md
source_hash: "ead0b44b"
translator: agent
reviewed_by: ""
---

D1 đếm các vòng cổ bằng cách đếm các cặp (phép xoay, từ được giữ cố định), và Chương 7 làm điều tương tự cho phép dựng vòng. Phép đếm này áp dụng được cho mọi nhóm. Mục này chứng minh nó, và đếm các vòng cổ và vòng tay với số màu bất kỳ.

## Bổ đề

Với $g \in G$, gọi $\operatorname{fix}(g)$ là số các điểm $y \in Y$ với $g \cdot y = y$.

::: theorem thm:pol-burnside (Bổ đề Burnside)
Cho một nhóm hoán vị $G$ tác động lên một tập hữu hạn $Y$. Khi đó số các quỹ đạo là
$$ \frac{1}{\lvert G \rvert} \sum_{g \in G} \operatorname{fix}(g) . $$ {#eq:pol-burnside}
:::

::: proof
Đếm các cặp $(g, y)$ với $g \in G$, $y \in Y$ và $g \cdot y = y$. Với một $g$ cố định có $\operatorname{fix}(g)$ cặp như vậy, nên số các cặp là $\sum_g \operatorname{fix}(g)$. Với một $y$ cố định có $\lvert G_y \rvert$ cặp. Theo @thm:pol-orbit-stabilizer, $\lvert G_y \rvert = \lvert G \rvert / \lvert G \cdot y \rvert$. Lấy tổng trên các điểm $y$ của một quỹ đạo $O$: mỗi số hạng bằng $\lvert G \rvert / \lvert O \rvert$, và có $\lvert O \rvert$ số hạng, nên quỹ đạo cho $\lvert G \rvert$. Do đó số các cặp bằng $\lvert G \rvert$ nhân với số các quỹ đạo.
:::

::: lean thm:pol-burnside
:::

Nói theo lời của bổ đề, số các quỹ đạo là trung bình số điểm bất động của một phần tử của $G$. Với các vòng cổ của @fig:pol-necklace-orbits, phép xoay $e$ giữ cố định cả 16 từ, $\rho^2$ giữ cố định 4 từ $0000$, $0101$, $1010$ và $1111$, và $\rho$ và $\rho^3$ mỗi phép giữ cố định $0000$ và $1111$. Trung bình là $(16 + 2 + 4 + 2)/4 = 6$.

Với các cách tô màu, các điểm bất động dễ đếm.

::: lemma lem:pol-fixed-colourings (Các cách tô màu được một hoán vị giữ cố định)
Cho $g$ là một hoán vị của $X$ có $c(g)$ chu trình, và cho $K$ là một tập gồm $k$ màu. Một cách tô màu $f : X \to K$ thỏa mãn $g \cdot f = f$ khi và chỉ khi $f$ là hằng trên mỗi chu trình của $g$. Vậy có $k^{c(g)}$ cách tô màu được $g$ giữ cố định.
:::

::: proof
Theo @eq:pol-colouring-action, $g \cdot f = f$ nghĩa là $f \circ g^{-1} = f$, tương đương với $f \circ g = f$. Vậy $f(g(x)) = f(x)$ với mọi $x$, và $f$ nhận cùng một giá trị trên $x, g(x), g^2(x), \dots$, chu trình của $x$. Ngược lại, một cách tô màu hằng trên các chu trình thỏa mãn $f(g(x)) = f(x)$. Một cách tô màu hằng trên các chu trình là một cách chọn một màu cho mỗi chu trình trong $c(g)$ chu trình.
:::

::: lean lem:pol-fixed-colourings
:::

Vậy số các cách tô màu $X$ bằng $k$ màu sai khác $G$ là
$$ \frac{1}{\lvert G \rvert} \sum_{g \in G} k^{c(g)} . $$ {#eq:pol-colour-count}
Với hình lập phương, một phép quay $90$ độ quanh trục thẳng đứng có các chu trình $\{\text{mặt trên}\}$, $\{\text{mặt dưới}\}$ và 4 mặt bên, nên nó giữ cố định $2^3 = 8$ trong 64 cách tô bằng hai màu. @sec:pol-cycle-index tìm các chu trình của cả 24 phép quay, và trung bình là 10.

## Vòng cổ

::: definition def:pol-necklace (Vòng cổ)
Một **vòng cổ** gồm $n$ hạt với $k$ màu là một quỹ đạo của các cách tô màu các vị trí $\{0, 1, \dots, n - 1\}$ bằng $k$ màu dưới nhóm cyclic $C_n$.
:::

::: lean def:pol-necklace
:::

Một cách tô màu các vị trí là một từ độ dài $n$, nên một vòng cổ là một từ sai khác các phép xoay, như trong D1 và Chương 7. Phép xoay $\rho^r$ đưa $i$ đến $i + r$, nên chu trình của nó đi qua $i$ là tập $i + \{0, r, 2r, \dots\}$ theo modulo $n$. @fig:pol-fixed-points vẽ các chu trình này với $n = 6$.

::: figure fig:pol-fixed-points {fig=d2-pol-fixed-points width=1.0}
6 phép xoay các vị trí của một vòng cổ 6 hạt. Trong mỗi hình lục giác, các mũi tên nối $i$ với $i + r$, và mỗi chu trình của $\rho^r$ có màu riêng. Bên dưới mỗi hình lục giác là số chu trình $\gcd(r, 6)$ và số từ nhị phân $2^{\gcd(r, 6)}$ mà $\rho^r$ giữ cố định. Trung bình của $64, 2, 4, 8, 4, 2$ là $84/6 = 14$.
:::

::: theorem thm:pol-necklaces (Đếm các vòng cổ) {lean="none: needs the count `k^gcd(r,n)` of colourings fixed by a rotation, which needs the cycles of rotations of `ZMod n`"}
Số các vòng cổ gồm $n$ hạt với $k$ màu là
$$ N_k(n) = \frac{1}{n} \sum_{d \mid n} \varphi(d) \, k^{n/d} . $$ {#eq:pol-necklaces}
:::

::: proof
Cho $0 \le r < n$ và $g = \gcd(r, n)$, với $\gcd(0, n) = n$. Các bội của $r$ theo modulo $n$ là các bội của $g$, vì $g$ là một tổ hợp $a r + b n$ của $r$ và $n$. Vậy chu trình của $\rho^r$ đi qua $i$ là $i + \{0, g, 2g, \dots\}$, gồm $n/g$ vị trí, và $\rho^r$ có $g$ chu trình. Theo @lem:pol-fixed-colourings, nó giữ cố định $k^g$ từ.

Các $r$ với $\gcd(r, n) = n/d$ là $r = (n/d) j$ với $0 \le j < d$ và $\gcd(j, d) = 1$, và có $\varphi(d)$ số như vậy. Nhóm các số hạng của @eq:pol-burnside theo $d$.
:::

Với $n = 6$ và $k = 2$, công thức cho $(2^6 + 2^3 + 2 \cdot 2^2 + 2 \cdot 2)/6 = 14$, như trong @fig:pol-fixed-points và @eq:smb-necklaces. Các vòng cổ $n$ hạt liên hệ với các vòng cổ nguyên thủy của Chương 9. Mỗi vòng cổ là quỹ đạo của một từ $u^{n/d}$ với $u$ nguyên thủy độ dài $d \mid n$, theo @lem:mob-primitive. Vậy $N_k(n) = \sum_{d \mid n} M_k(d)$, với $M_k$ là số đếm của @eq:mob-lyndon.

Công thức có một hệ quả trong lý thuyết số.

::: corollary cor:pol-fermat (Định lý Fermat nhỏ)
Cho $p$ là một số nguyên tố và $k \ge 1$. Khi đó $N_k(p) = (k^p - k)/p + k$, và $p$ chia hết $k^p - k$.
:::

::: proof
Các ước của $p$ là $1$ và $p$, và $\varphi(p) = p - 1$. Vậy $p \, N_k(p) = k^p + (p - 1) k$, cho ta công thức. Vì $N_k(p)$ là một số nguyên, $p$ chia hết $k^p - k$.
:::

::: lean cor:pol-fermat
:::

Chứng minh cũng đếm các vòng cổ. $k$ từ hằng được mọi phép xoay giữ cố định. Với mỗi từ khác, cỡ quỹ đạo của nó chia hết $p$ theo @thm:pol-orbit-stabilizer, và nó khác 1. Vậy $k^p - k$ từ còn lại rơi vào các quỹ đạo gồm $p$ từ. Chứng minh [[fermat-little-theorem|định lý Fermat nhỏ]] bằng vòng cổ này được S. W. Golomb công bố năm 1956.

## Vòng tay

Một vòng cổ gồm các hạt xâu trên một sợi dây cũng có thể được lật lại. Vòng cổ bị lật đọc từ theo chiều ngược lại.

::: definition def:pol-bracelet (Vòng tay)
Một **vòng tay** gồm $n$ hạt với $k$ màu là một quỹ đạo của các cách tô màu các vị trí $\{0, 1, \dots, n - 1\}$ bằng $k$ màu dưới nhóm nhị diện $D_n$.
:::

::: lean def:pol-bracelet
:::

Mỗi vòng tay là một vòng cổ hoặc hợp của hai vòng cổ là ảnh gương của nhau. @fig:pol-bracelets cho thấy ví dụ nhị phân nhỏ nhất, có 6 hạt.

::: figure fig:pol-bracelets {fig=d2-pol-bracelets width=0.85}
Các từ $001011$ và $001101$ nằm trong hai vòng cổ khác nhau: không phép xoay nào đưa từ này thành từ kia. Một phép phản xạ làm được điều đó, nên chúng là một vòng tay. Đường tròn bên phải là ảnh gương của đường tròn bên trái qua đường nét đứt, và mỗi từ được đọc theo chiều kim đồng hồ từ hạt có dấu tô màu.
:::

::: theorem thm:pol-bracelets (Đếm các vòng tay) {lean="none: rests on necklaces and the reflections"}
Số các vòng tay gồm $n$ hạt với $k$ màu là
$$ \frac{1}{2} N_k(n) + \begin{cases} \tfrac{1}{2} k^{(n+1)/2} & n \text{ lẻ} , \\ \tfrac{1}{4} \bigl( k^{n/2} + k^{n/2 + 1} \bigr) & n \text{ chẵn} . \end{cases} $$ {#eq:pol-bracelets}
:::

::: proof
$n$ phép xoay của $D_n$ cho $n N_k(n)$ từ được giữ cố định trong tổng @eq:pol-burnside, theo chứng minh của @thm:pol-necklaces. Chia cho $\lvert D_n \rvert = 2n$, ta được $N_k(n)/2$.

Phép phản xạ $\tau_r$ đưa $i$ đến $r - i$, và $\tau_r^2 = e$. Vậy mỗi chu trình của $\tau_r$ có 1 hoặc 2 vị trí, và $i$ là một vị trí cố định khi $2i \equiv r \pmod{n}$. Với $n$ lẻ, đồng dư này có một nghiệm, nên $\tau_r$ có $1 + (n - 1)/2 = (n + 1)/2$ chu trình. Với $n$ chẵn, nó có 2 nghiệm khi $r$ chẵn và không có nghiệm khi $r$ lẻ. Vậy $n/2$ phép phản xạ có $2 + (n - 2)/2 = n/2 + 1$ chu trình, và $n/2$ phép còn lại có $n/2$ chu trình. Áp dụng @lem:pol-fixed-colourings và chia cho $2n$.
:::

Với $n = 6$ và $k = 2$ có $7 + (8 + 16)/4 = 13$ vòng tay. 14 vòng cổ mất đi một, là cặp của @fig:pol-bracelets. Với $n \le 5$ và hai màu, mỗi vòng cổ là ảnh gương của chính nó, và các vòng tay chính là các vòng cổ.

::: check chk:pol-burnside
1. Đếm các vòng cổ gồm 4 hạt với 3 màu.
2. Đếm các vòng tay gồm 5 hạt với 2 màu, và so sánh với các vòng cổ.
3. Một phép xoay vòng cổ 12 hạt đi 8 vị trí có bao nhiêu chu trình, và nó giữ cố định bao nhiêu từ với 2 màu?
:::
