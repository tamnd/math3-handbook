---
title: Song đại số
source: content/F14-monoidal-categories/04-hopf-algebras/04-hpfm-bialgebras.md
source_hash: "dab92ac1"
translator: agent
reviewed_by: ""
---

Đại số nhóm $K[G]$ vừa là một đại số vừa là một đối đại số. Hai cấu trúc khớp với nhau, vì $\Delta(gh) = gh \otimes gh = \Delta(g) \Delta(h)$. Nói chung, "khớp" nên có nghĩa là gì?

## Hai điều kiện là một

Cho $A$ là một đại số. Khi đó $A \otimes A$ là một đại số với $(a \otimes b)(a' \otimes b') = aa' \otimes bb'$ (@thm:tnsm-algebra). Cho $C$ là một đối đại số. Khi đó $C \otimes C$ là một đối đại số với
$$ \Delta(c \otimes d) = \sum (c_1 \otimes d_1) \otimes (c_2 \otimes d_2) , \qquad \varepsilon(c \otimes d) = \varepsilon(c) \varepsilon(d) , $$ {#eq:hpfm-tensor-coalgebra}
và các luật đúng trong mỗi nhân tử. Vậy ta có thể đòi hỏi phép đối nhân là một ánh xạ đại số, hoặc phép nhân là một ánh xạ đối đại số.

::: proposition prop:hpfm-bialgebra (Ánh xạ đại số và ánh xạ đối đại số)
Cho $H$ là một không gian vectơ, vừa là một đại số $(H, \mu, \eta)$ vừa là một đối đại số $(H, \Delta, \varepsilon)$. Khi đó $\Delta$ và $\varepsilon$ là các đồng cấu đại số khi và chỉ khi $\mu$ và $\eta$ là các cấu xạ đối đại số.
:::

::: proof
Ta viết rõ điều kiện thứ nhất. Ánh xạ $\Delta$ tương thích với tích và đơn vị, và $\varepsilon$ cũng vậy, khi và chỉ khi với mọi $x, y \in H$
$$ \sum (xy)_1 \otimes (xy)_2 = \sum x_1 y_1 \otimes x_2 y_2 , \qquad \Delta(1) = 1 \otimes 1 , $$ {#eq:hpfm-bialgebra-product}
$$ \varepsilon(xy) = \varepsilon(x) \varepsilon(y) , \qquad \varepsilon(1) = 1 . $$ {#eq:hpfm-bialgebra-counit}
Bây giờ ta viết rõ điều kiện thứ hai. Theo @eq:hpfm-tensor-coalgebra, ánh xạ $\mu \colon H \otimes H \to H$ tương thích với các phép đối nhân khi và chỉ khi đẳng thức thứ nhất của @eq:hpfm-bialgebra-product đúng, và nó tương thích với các đối đơn vị khi và chỉ khi đẳng thức thứ nhất của @eq:hpfm-bialgebra-counit đúng. Trường $K$ là một đối đại số với $\Delta(1) = 1 \otimes 1$ và $\varepsilon(1) = 1$. Vậy $\eta$ là một cấu xạ đối đại số khi và chỉ khi hai đẳng thức còn lại đúng. Cả hai điều kiện đều chính là bốn đẳng thức ấy.
:::

::: definition def:hpfm-bialgebra (Song đại số)
Một **song đại số** trên $K$ là một không gian vectơ có một cấu trúc đại số và một cấu trúc đối đại số thỏa mãn bốn đẳng thức trong @eq:hpfm-bialgebra-product và @eq:hpfm-bialgebra-counit. Một ánh xạ song đại số là một ánh xạ tuyến tính vừa là đồng cấu đại số vừa là cấu xạ đối đại số.
:::

Trong @fig:hpfm-bialgebra, tiên đề thứ nhất có một chỗ giao cắt, đó là phép đối xứng $\sigma$. Vậy các hình có nghĩa trong mỗi phạm trù monoidal đối xứng, và @sec:hpfm-hopf-monoids dùng điều này.

::: figure fig:hpfm-bialgebra {fig=f14-hpfm-bialgebra width=0.95}
Bốn tiên đề của một song đại số. Bên trái: nhân rồi tách cho cùng kết quả như tách cả hai nhân tử, đổi chỗ hai sợi ở giữa, rồi nhân hai lần. Bên phải: các đơn vị và các đối đơn vị đi qua $\Delta$ và $\mu$, và một đơn vị nối tiếp bởi một đối đơn vị là hình rỗng.
:::

::: example ex:hpfm-bialgebras (Bốn song đại số)
1. *Đại số vị nhóm.* Với một vị nhóm $M$, đại số $K[M]$ với $\Delta(m) = m \otimes m$ và $\varepsilon(m) = 1$ là một song đại số. Bốn đẳng thức đúng trên cơ sở $M$.
2. *Hàm.* Với một vị nhóm hữu hạn $M$, đại số $K^M$ của mọi hàm $f \colon M \to K$ là một song đại số với $\Delta(f)(m, n) = f(mn)$ và $\varepsilon(f) = f(1)$ (@exr:hpfm-functions). Ở đây ta xem $K^M \otimes K^M$ như không gian các hàm trên $M \times M$.
3. *Đại số tensor.* Một ánh xạ tuyến tính từ một không gian vectơ $V$ đến một đại số mở rộng được thành đúng một đồng cấu trên $T(V)$ (@thm:talg-universal). Vậy có các đồng cấu $\Delta \colon T(V) \to T(V) \otimes T(V)$ và $\varepsilon \colon T(V) \to K$ với
$$ \Delta(v) = v \otimes 1 + 1 \otimes v , \qquad \varepsilon(v) = 0 \qquad \text{với } v \in V . $$
Cả hai vế của mỗi luật trong @eq:hpfm-comonoid đều là đồng cấu, nên chỉ cần so sánh chúng trên $V$. Với luật đối kết hợp, cả hai vế đều cho $v \otimes 1 \otimes 1 + 1 \otimes v \otimes 1 + 1 \otimes 1 \otimes v$.
4. *Đa thức.* Chính các công thức ấy cũng làm cho đại số đối xứng $S(V)$ thành một song đại số, vì các phần tử $\Delta(v)$ giao hoán với nhau. Với $V = K$, đó là $K[x]$ với $\Delta(x) = x \otimes 1 + 1 \otimes x$.
:::

Trong $K[x] \otimes K[x] \cong K[x, y]$, phép đối nhân đưa $f(x)$ đến $f(x + y)$. Vì $x \otimes 1$ và $1 \otimes x$ giao hoán với nhau, định lý nhị thức cho
$$ \Delta(x^n) = \sum_{i = 0}^n \binom{n}{i} \, x^i \otimes x^{n - i} . $$ {#eq:hpfm-binomial-coproduct}
Trong đặc số 0, hãy chia cho $n!$. Các phần tử $d_n = x^n / n!$ thỏa mãn quy tắc của các lũy thừa chia trong @ex:hpfm-coalgebras.

::: example ex:hpfm-cube (Phép đối nhân của một lập phương)
Theo @eq:hpfm-binomial-coproduct, $\Delta(x^3) = x^3 \otimes 1 + 3 x^2 \otimes x + 3 x \otimes x^2 + 1 \otimes x^3$ trên $\mathbb{Q}$. Trên một trường có 3 phần tử, hai số hạng ở giữa bằng 0, và $\Delta(x^3) = x^3 \otimes 1 + 1 \otimes x^3$. Vậy ở đó $x^3$ thỏa mãn cùng quy tắc như $x$.
:::

## Phần tử nguyên thủy

Các phần tử $g$ của một nhóm và các phần tử $v$ của $V$ có hai kiểu đối nhân đơn giản nhất, $g \otimes g$ và $v \otimes 1 + 1 \otimes v$.

::: definition def:hpfm-primitive (Phần tử nguyên thủy)
Cho $C$ là một đối đại số với một phần tử kiểu nhóm 1 đã chọn, chẳng hạn một song đại số với đơn vị của nó. Một **phần tử nguyên thủy của đối đại số** $C$ là một phần tử $x$ với $\Delta(x) = x \otimes 1 + 1 \otimes x$. Tập các phần tử này được ký hiệu là $P(C)$.
:::

::: proposition prop:hpfm-primitive (Phần tử kiểu nhóm và phần tử nguyên thủy)
Cho $H$ là một song đại số.

1. Tập $G(H)$ chứa 1 và đóng với phép nhân, nên nó là một vị nhóm.
2. Tập $P(H)$ là một không gian con. Nếu $x, y \in P(H)$, thì $xy - yx \in P(H)$. Mỗi $x \in P(H)$ có $\varepsilon(x) = 0$.
:::

::: proof
1. Ta có $\Delta(1) = 1 \otimes 1$ và $\varepsilon(1) = 1$. Với $g, h \in G(H)$, ta được $\Delta(gh) = (g \otimes g)(h \otimes h) = gh \otimes gh$ và $\varepsilon(gh) = 1$.
2. Điều kiện tuyến tính theo $x$, nên $P(H)$ là một không gian con. Với $x$ và $y$ nguyên thủy,
$$ \Delta(xy) = (x \otimes 1 + 1 \otimes x)(y \otimes 1 + 1 \otimes y) = xy \otimes 1 + x \otimes y + y \otimes x + 1 \otimes xy . $$
Tổng của hai số hạng ở giữa đối xứng theo $x$ và $y$, nên chúng triệt tiêu trong $\Delta(xy) - \Delta(yx)$. Với khẳng định cuối, hãy áp dụng $\varepsilon \otimes 1$ cho $\Delta(x)$. Luật đối đơn vị cho $x = \varepsilon(x) 1 + x$.
:::

Phép toán $xy - yx$ là móc của một đại số Lie, và $P(H)$ là một đại số Lie. Với đa thức, $P(H)$ lớn đến đâu? Một đa thức $f \in K[x]$ là nguyên thủy khi và chỉ khi $f(x + y) = f(x) + f(y)$.

::: proposition prop:hpfm-primitive-polynomials (Các đa thức nguyên thủy)
Nếu $K$ có đặc số 0, thì $P(K[x])$ là đường thẳng $K x$. Nếu $K$ có đặc số $p > 0$, thì $P(K[x])$ có cơ sở $x, x^p, x^{p^2}, \dots$
:::

::: proof
Giả sử $f = \sum_n a_n x^n$ là đa thức nguyên thủy. Theo @eq:hpfm-binomial-coproduct, hệ số của $x^i \otimes x^{n - i}$ trong $\Delta(f)$ là $\binom{n}{i} a_n$. Trong $f \otimes 1 + 1 \otimes f$, hệ số ấy bằng 0 với $0 < i < n$. Với $1 \otimes 1$, hai hệ số là $a_0$ và $2 a_0$. Vậy $f$ nguyên thủy khi và chỉ khi
$$ a_0 = 0 \quad \text{và} \quad \binom{n}{i} a_n = 0 \text{ trong } K \text{ với } 0 < i < n . $$
Trong đặc số 0, điều này cho $a_n = 0$ với $n \ge 2$, còn $a_1$ là tùy ý.

Trong đặc số $p$, ta phải tìm các $n \ge 1$ mà $p$ chia hết $\binom{n}{i}$ với mọi $0 < i < n$. Với $n = p$ điều này đúng, vì $p$ là ước của $p! = \binom{p}{i} \, i! \, (p - i)!$ và không là ước của hai nhân tử cuối. Vậy $(x + y)^p = x^p + y^p$ trong $K[x, y]$, và lặp lại điều này ta được $(x + y)^{p^k} = x^{p^k} + y^{p^k}$. Vậy mọi $n = p^k$ đều được phép. Bây giờ cho $n = p^k m$ với $m > 1$ và $p \nmid m$. Khi đó $(x + 1)^n = (x^{p^k} + 1)^m$ có hệ số $m \neq 0$ tại $x^{p^k}$, và $0 < p^k < n$. Vậy $n$ không được phép.
:::

::: pitfall pit:hpfm-bialgebra (Không phải đại số nào cũng có một phép đối nhân khớp với nó)
Trong một song đại số, $\varepsilon$ là một đồng cấu đại số đến $K$. Đại số ma trận $M_n(K)$ với $n \ge 2$ không có đồng cấu nào như thế, nên nó không là song đại số với bất kỳ $\Delta$ nào (@exr:hpfm-matrices). Phép đối nhân trên ma trận trong @ex:hpfm-coalgebras không khớp với phép nhân.
:::

::: check chk:hpfm-bialgebras
1. Những tiên đề nào của song đại số nói rằng 1 có kiểu nhóm?
2. Tính $\Delta(xy)$ trong $K[x, y]$, trong đó $x$ và $y$ là nguyên thủy.
3. Tìm mọi phần tử kiểu nhóm đồng thời là phần tử nguyên thủy.
:::
