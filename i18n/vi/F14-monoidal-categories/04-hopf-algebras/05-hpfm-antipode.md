---
title: Ánh xạ đối cực
source: content/F14-monoidal-categories/04-hopf-algebras/05-hpfm-antipode.md
source_hash: "e524f0a7"
translator: agent
reviewed_by: ""
---

Một song đại số có đủ các bộ phận của một vị nhóm. Cái gì thay cho phép lấy nghịch đảo $g \mapsto g^{-1}$ của một nhóm? Trên $K[G]$, gọi $S$ là ánh xạ tuyến tính với $S(g) = g^{-1}$. Vế trái của $g^{-1} g = 1$ không tuyến tính theo $g$, vì $g$ xuất hiện hai lần. Nhưng $\Delta(g) = g \otimes g$ cung cấp hai bản sao ấy. Vậy ta có thể viết nó thành một đẳng thức của các ánh xạ tuyến tính: trước hết là $\Delta$, rồi $S \otimes 1$, rồi $\mu$.

## Định nghĩa

Với một song đại số $H$, không gian $\operatorname{Hom}(H, H)$ là một đại số với tích chập (@prop:hpfm-convolution). Đơn vị của nó là $\eta \circ \varepsilon$ chứ không phải ánh xạ đồng nhất $1_H$.

::: definition def:hpfm-hopf-algebra (Đại số Hopf)
Một **đại số Hopf** là một song đại số $H$ trong đó $1_H$ có một nghịch đảo $S \colon H \to H$ đối với tích chập. Ánh xạ $S$ là **ánh xạ đối cực của đại số Hopf** $H$ (antipode). Vậy $S$ tuyến tính và với mọi $x \in H$
$$ \sum S(x_1) x_2 = \varepsilon(x) 1 = \sum x_1 S(x_2) . $$ {#eq:hpfm-antipode}
:::

Trong @fig:hpfm-antipode, sợi của $x$ tách ra, và hai phần của nó gặp lại nhau sau khi $S$ đã tác động lên một phần.

::: figure fig:hpfm-antipode {fig=f14-hpfm-antipode width=0.95}
Tiên đề của ánh xạ đối cực. Hãy tách, áp dụng $S$ cho một trong hai sợi, rồi nhân. Kết quả là đối đơn vị rồi đến đơn vị, nên sợi bị cắt đứt.
:::

Để kiểm tra một ánh xạ $S$, chỉ cần xét các phần tử sinh.

::: lemma lem:hpfm-generators (Kiểm tra trên các phần tử sinh)
Cho $H$ là một song đại số và $S \colon H \to H$ là một ánh xạ tuyến tính với $S(1) = 1$ và $S(xy) = S(y) S(x)$. Nếu @eq:hpfm-antipode đúng trên một tập sinh ra đại số $H$, thì nó đúng trên $H$.
:::

::: proof
Các phần tử $x$ thỏa mãn @eq:hpfm-antipode lập thành một không gian con chứa 1. Nếu $x$ và $y$ thuộc không gian con ấy, thì $xy$ cũng vậy, vì
$$ \sum S(x_1 y_1) x_2 y_2 = \sum S(y_1) S(x_1) x_2 y_2 = \varepsilon(x) \sum S(y_1) y_2 = \varepsilon(x) \varepsilon(y) 1 , $$
và đẳng thức thứ hai cũng thế. Vậy không gian con ấy là một đại số con, và nó chứa các phần tử sinh.
:::

::: example ex:hpfm-antipodes (Bốn ánh xạ đối cực)
1. *Đại số nhóm.* Trên $K[G]$, ánh xạ $S(g) = g^{-1}$ thỏa mãn @eq:hpfm-antipode trên cơ sở $G$.
2. *Hàm.* Với một nhóm hữu hạn $G$, song đại số $K^G$ trong @ex:hpfm-bialgebras có $S(f)(g) = f(g^{-1})$. Ánh xạ $f \mapsto \sum S(f_1) f_2$ đưa $f$ đến hàm $g \mapsto f(g^{-1} g) = f(1)$.
3. *Đa thức.* Trên $K[x]$ với $x$ nguyên thủy, đặt $S(f)(x) = f(-x)$. Với phần tử sinh, $S(x) \cdot 1 + S(1) \cdot x = -x + x = 0 = \varepsilon(x)$.
4. *Đa thức Laurent.* Đại số $K[x, x^{-1}]$ là $K[\mathbb{Z}]$ với $x$ là phần tử sinh của $\mathbb{Z}$. Vậy $\Delta(x) = x \otimes x$ và $S(x) = x^{-1}$, và ánh xạ đối cực đưa $3x^2 - x^{-1}$ đến $3x^{-2} - x$.
:::

## Các hệ quả của tiên đề

Trong một nhóm, $(gh)^{-1} = h^{-1} g^{-1}$ và $(g^{-1})^{-1} = g$. Luật thứ nhất đúng trong mỗi đại số Hopf. Luật thứ hai cần một điều kiện, và @sec:hpfm-taft cho thấy nó có thể sai.

::: theorem thm:hpfm-antipode (Các tính chất của ánh xạ đối cực)
Cho $H$ là một đại số Hopf với ánh xạ đối cực $S$.

1. $S$ là ánh xạ tuyến tính duy nhất thỏa mãn @eq:hpfm-antipode.
2. $S(xy) = S(y) S(x)$ và $S(1) = 1$.
3. $\Delta(S(x)) = \sum S(x_2) \otimes S(x_1)$ và $\varepsilon(S(x)) = \varepsilon(x)$.
4. Nếu $f \colon H \to H'$ là một ánh xạ song đại số giữa các đại số Hopf, thì $f \circ S = S' \circ f$.
5. Nếu $H$ giao hoán hoặc đối giao hoán, thì $S \circ S = 1_H$.
:::

::: proof
Cả năm phần đều dùng một tính chất của vị nhóm. Nếu $L * m = e$ và $m * R = e$ với $e$ là đơn vị, thì $L = L * (m * R) = (L * m) * R = R$. Vậy một nghịch đảo trái và một nghịch đảo phải của cùng một phần tử thì bằng nhau. Trong mỗi phần, ta chọn một vị nhóm tích chập và hai nghịch đảo trong đó.

*Phần 1.* Nghịch đảo của $1_H$ trong vị nhóm $\operatorname{Hom}(H, H)$ là duy nhất.

*Phần 2.* Không gian $H \otimes H$ là một đối đại số theo @eq:hpfm-tensor-coalgebra. Trong $\operatorname{Hom}(H \otimes H, H)$, đặt $L(x \otimes y) = S(xy)$ và $R(x \otimes y) = S(y) S(x)$. Cả hai đều là nghịch đảo của $\mu$, vì
$$ (L * \mu)(x \otimes y) = \sum S(x_1 y_1) x_2 y_2 = \sum S((xy)_1) (xy)_2 = \varepsilon(xy) 1 = \varepsilon(x) \varepsilon(y) 1 , $$
$$ (\mu * R)(x \otimes y) = \sum x_1 y_1 S(y_2) S(x_2) = \sum x_1 \varepsilon(y) S(x_2) = \varepsilon(x) \varepsilon(y) 1 . $$
Các vế phải là đơn vị của $\operatorname{Hom}(H \otimes H, H)$, nên $L = R$. Tiên đề tại $x = 1$ nói rằng $S(1) \cdot 1 = 1$.

*Phần 3.* Trong $\operatorname{Hom}(H, H \otimes H)$, đặt $L(x) = \Delta(S(x))$ và $R(x) = \sum S(x_2) \otimes S(x_1)$. Cả hai đều là nghịch đảo của $\Delta$. Vì $\Delta$ là một đồng cấu, $(L * \Delta)(x) = \Delta\bigl( \sum S(x_1) x_2 \bigr) = \varepsilon(x) \, 1 \otimes 1$. Trong tích còn lại có bốn nhân tử, và trước hết ta dùng tiên đề cho hai nhân tử ở giữa:
$$ (\Delta * R)(x) = \sum x_1 S(x_4) \otimes x_2 S(x_3) = \sum x_1 S(x_3) \otimes \varepsilon(x_2) 1 = \sum x_1 S(x_2) \otimes 1 = \varepsilon(x) \, 1 \otimes 1 . $$
Vậy $L = R$. Với đối đơn vị, hãy áp dụng $\varepsilon$ cho $\sum S(x_1) x_2 = \varepsilon(x) 1$. Vế trái là $\varepsilon\bigl( S\bigl( \sum x_1 \varepsilon(x_2) \bigr) \bigr) = \varepsilon(S(x))$.

*Phần 4.* Trong $\operatorname{Hom}(H, H')$, cả hai ánh xạ đều là nghịch đảo của $f$. Theo @prop:hpfm-convolution, $(f \circ S) * f = f \circ (S * 1_H)$ và $f * (S' \circ f) = (1_{H'} * S') \circ f$, và cả hai đều là đơn vị.

*Phần 5.* Giả sử $H$ giao hoán. Khi đó $S$ là một đồng cấu đại số theo phần 2. Vậy $S * (S \circ S) = S \circ (1_H * S)$ là đơn vị của $\operatorname{Hom}(H, H)$. Giả sử $H$ đối giao hoán. Khi đó $S$ là một cấu xạ đối đại số theo phần 3, và $S * (S \circ S) = (1_H * S) \circ S$ lại là đơn vị. Trong cả hai trường hợp, $S \circ S$ là một nghịch đảo phải của $S$. Ánh xạ $1_H$ là một nghịch đảo trái của $S$. Vậy $S \circ S = 1_H$.
:::

Phần 1 nói rằng một song đại số hoặc là đại số Hopf, hoặc không. Có ánh xạ đối cực là một tính chất chứ không phải một sự lựa chọn, giống như nghịch đảo trong một vị nhóm. Với đại số vị nhóm, hai tính chất ấy là một.

::: proposition prop:hpfm-monoid-algebra (Đại số vị nhóm nào là đại số Hopf)
Cho $M$ là một vị nhóm. Song đại số $K[M]$ là một đại số Hopf khi và chỉ khi $M$ là một nhóm.
:::

::: proof
Nếu $M$ là một nhóm, hãy dùng @ex:hpfm-antipodes. Ngược lại, cho $S$ là một ánh xạ đối cực và $m \in M$. Tiên đề tại $m$ là $S(m) m = 1 = m S(m)$. Theo phần 3 của @thm:hpfm-antipode, $\Delta(S(m)) = S(m) \otimes S(m)$ và $\varepsilon(S(m)) = 1$. Vậy $S(m)$ có kiểu nhóm, và theo @prop:hpfm-grouplike nó là một phần tử của $M$. Do đó $m$ có nghịch đảo trong $M$.
:::

Lập luận này cho nhiều hơn thế. Trong mỗi đại số Hopf, vị nhóm $G(H)$ là một nhóm, với $g^{-1} = S(g)$. Với một phần tử nguyên thủy $x$, tiên đề cho $S(x) + x = 0$. Vậy $S$ là phép lấy nghịch đảo trên các phần tử kiểu nhóm và là phép đổi dấu trên các phần tử nguyên thủy.

Với $M = \mathbb{N}$, đại số $K[M]$ là $K[x]$ với $\Delta(x) = x \otimes x$. Nó không có ánh xạ đối cực, vì $x$ không có nghịch đảo. Cũng đại số ấy, với $x$ nguyên thủy, thì có. Vậy việc chọn phép đối nhân là quan trọng.

::: check chk:hpfm-antipode
1. Trên đại số tensor $T(V)$, giá trị của $S$ tại tích $v w$ của hai vectơ là gì?
2. Phần nào của @thm:hpfm-antipode cho thấy đại số nhóm của một nhóm không giao hoán có $S \circ S = 1$?
3. Tính $\sum S(x_1) x_2 S(x_3)$ trong một đại số Hopf.
:::
