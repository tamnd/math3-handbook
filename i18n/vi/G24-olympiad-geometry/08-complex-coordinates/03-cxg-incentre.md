---
title: "Tâm đường tròn nội tiếp"
source: content/G24-olympiad-geometry/08-complex-coordinates/03-cxg-incentre.md
source_hash: "33f19ea5"
translator: agent
reviewed_by: ""
---

Trực tâm của một tam giác trên đường tròn đơn vị là $a + b + c$. Tâm đường tròn nội tiếp khó tìm hơn. Một công thức cho tâm này phải phân biệt được nó với ba tâm đường tròn bàng tiếp, vì ba tâm này cũng nằm trên các đường phân giác của tam giác. Các điểm chính giữa của cung giúp ta phân biệt các tâm này, và một nửa của một acgumen ứng với một căn bậc hai. Vì vậy ta lấy căn bậc hai của $a$, $b$, $c$.

Cho $B \ne C$ là hai điểm của đường tròn đơn vị $\Gamma$, và cho $A$ là một điểm thứ ba của nó. Như trong @thm:cyq-arc-midpoint, gọi $L$ là điểm của $\Gamma$ nằm trên đường trung trực của $BC$ và khác phía với $A$ đối với $BC$. Điểm $L$ được gọi là *điểm chính giữa của cung $BC$ không chứa $A$*. Đường trung trực đi qua tâm, nên nó cắt $\Gamma$ tại $L$ và tại điểm xuyên tâm đối $-l$. Điểm thứ hai này là điểm chính giữa của cung $BC$ chứa $A$.

## Chọn đúng các căn bậc hai

::: lemma lem:cxg-square-roots (Chọn đúng các căn bậc hai) {lean="none: G24 không viết Lean"}
Cho $A$, $B$, $C$ là ba điểm khác nhau của đường tròn đơn vị. Có các số $u$, $v$, $w$ với $u^2 = a$, $v^2 = b$, $w^2 = c$ sao cho $-vw$, $-wu$, $-uv$ lần lượt là các điểm chính giữa của cung $BC$ không chứa $A$, cung $CA$ không chứa $B$ và cung $AB$ không chứa $C$. Có đúng hai bộ ba có tính chất này, đó là $(u, v, w)$ và $(-u, -v, -w)$.
:::

::: proof
*Một khẳng định.* Cho $\theta_1 < \theta_2 < \theta_3 < \theta_1 + 360^\circ$. Khi đó điểm chính giữa của cung từ $e^{i\theta_1}$ đến $e^{i\theta_2}$ không chứa $e^{i\theta_3}$ là $m = e^{i(\theta_1 + \theta_2)/2}$. Để thấy điều này, nhân mỗi điểm với $\overline{m}$. Đây là một phép quay quanh 0, nên nó biến đường tròn đơn vị thành chính nó, biến đường thẳng thành đường thẳng và đường trung trực thành đường trung trực, và giữ nguyên quan hệ cùng phía, khác phía đối với một đường thẳng. Đặt $\delta = \tfrac12(\theta_2 - \theta_1)$, nên $0^\circ < \delta < 180^\circ$. Hai đầu của cung trở thành $e^{-i\delta}$ và $e^{i\delta}$, và $m$ trở thành $1$. Dây cung nằm trên đường thẳng $x = \cos\delta$, và đường trung trực của nó là trục thực, cắt đường tròn tại $1$ và $-1$. Điểm thứ ba trở thành $e^{i\varphi}$ với $\varphi = \theta_3 - \tfrac12(\theta_1 + \theta_2)$, nên $\delta < \varphi < 360^\circ - \delta$ và $\cos\varphi < \cos\delta < 1$. Vậy $1$ và điểm thứ ba nằm khác phía đối với dây cung, và khẳng định được chứng minh.

*Cách chọn.* Nếu ta đổi chỗ hai trong ba cặp $(a, u)$, $(b, v)$, $(c, w)$ thì ba điều kiện chỉ đổi chỗ cho nhau. Vì vậy ta có thể đặt tên các điểm sao cho $a = e^{2i\alpha}$, $b = e^{2i\beta}$, $c = e^{2i\gamma}$ với $0^\circ \le \alpha < \beta < \gamma < 180^\circ$. Cách đặt tên này bao gồm cả hai chiều của tam giác $ABC$. Đặt
$$ u = e^{i\alpha}, \qquad v = -e^{i\beta}, \qquad w = e^{i\gamma} . $$
Khi đó $u^2 = a$, $v^2 = b$, $w^2 = c$. Ta áp dụng khẳng định trên ba lần:

- với $2\alpha < 2\beta < 2\gamma$: điểm chính giữa của cung $AB$ không chứa $C$ là $e^{i(\alpha + \beta)} = -uv$;
- với $2\beta < 2\gamma < 2\alpha + 360^\circ$: điểm chính giữa của cung $BC$ không chứa $A$ là $e^{i(\beta + \gamma)} = -vw$;
- với $2\gamma < 2\alpha + 360^\circ < 2\beta + 360^\circ$: điểm chính giữa của cung $CA$ không chứa $B$ là $e^{i(\gamma + \alpha + 180^\circ)} = -wu$.

*Chỉ có hai bộ ba.* Theo @thm:uni-nth-roots, $a$ có hai căn bậc hai $\pm u$, và tương tự với $b$ và $c$. Mỗi bộ ba có dạng $(\varepsilon_1 u, \varepsilon_2 v, \varepsilon_3 w)$ với các dấu $\varepsilon_j = \pm 1$. Các tích của nó là $-\varepsilon_2\varepsilon_3 vw$, $-\varepsilon_3\varepsilon_1 wu$, $-\varepsilon_1\varepsilon_2 uv$. Một điểm chính giữa $l$ khác $-l$, nên bộ ba có tính chất đã nêu khi và chỉ khi $\varepsilon_2\varepsilon_3 = \varepsilon_3\varepsilon_1 = \varepsilon_1\varepsilon_2 = 1$, tức là khi $\varepsilon_1 = \varepsilon_2 = \varepsilon_3$.
:::

Chứng minh này cho thấy một cách chọn sai dẫn đến điều gì. Nếu chỉ $u$ đổi dấu thì $-vw$ không đổi, nhưng $-wu$ và $-uv$ trở thành các điểm chính giữa của cung $CA$ chứa $B$ và của cung $AB$ chứa $C$. Trong tám bộ ba, có sáu bộ sai theo cách này.

## Công thức

::: theorem thm:cxg-incentre (Tâm đường tròn nội tiếp trên đường tròn đơn vị) {lean="none: G24 không viết Lean; Mathlib có tâm đường tròn nội tiếp trong Mathlib/Geometry/Euclidean/Incenter/Basic.lean, nhưng không có công thức này"}
Cho $ABC$ là một tam giác trên đường tròn đơn vị, và chọn $u$, $v$, $w$ như trong @lem:cxg-square-roots. Khi đó tâm đường tròn nội tiếp $I$ là điểm
$$ -(uv + vw + wu) . $$
:::

Ở đây chữ thường ứng với $I$ sẽ trùng với đơn vị ảo, nên ta viết chính tên điểm.

::: proof
Gọi $L$, $M$, $K$ lần lượt là các điểm chính giữa của cung $BC$ không chứa $A$, cung $CA$ không chứa $B$ và cung $AB$ không chứa $C$, nên $l = -vw$, $m = -wu$, $k = -uv$. Theo @thm:cyq-arc-midpoint, $L$ nằm trên đường phân giác của góc tại $A$, và $L \ne A$. Vậy đường phân giác này là đường thẳng $AL$. Ta kiểm tra điểm $j = -(uv + vw + wu)$ bằng @prop:cxg-chord (a) cho đường thẳng này. Ở đây $al = -u^2vw$ và $\overline{j} = -\bigl(\frac{1}{uv} + \frac{1}{vw} + \frac{1}{wu}\bigr) = -\frac{u + v + w}{uvw}$. Vậy
$$ j + al\,\overline{j} = -(uv + vw + wu) + u(u + v + w) = u^2 - vw = a + l . $$
Do đó $J$ nằm trên đường phân giác $AL$. Cũng phép tính này, khi hoán vị vòng quanh các chữ cái, cho thấy $J$ nằm trên các đường phân giác $BM$ và $CK$. Hai đường phân giác kẻ từ $A$ và $B$ là hai đường thẳng khác nhau, vì $B$ không nằm trên đường phân giác kẻ từ $A$. Chúng chỉ cắt nhau tại $I$, nên $J = I$.
:::

Công thức này còn có một cách hiểu thứ hai. Các điểm $K$, $L$, $M$ nằm trên đường tròn đơn vị, và $-(uv + vw + wu) = k + l + m$. Vậy theo @prop:cxg-orthocentre, tâm đường tròn nội tiếp là trực tâm của tam giác $KLM$ có các đỉnh là các điểm chính giữa của ba cung (@fig:cxg-arcs).

::: figure fig:cxg-arcs {fig=g24-cxg-arcs width=0.55}
Các điểm chính giữa $K$, $L$, $M$ của các cung $AB$, $BC$, $CA$ không chứa đỉnh thứ ba. Các đường phân giác $AL$, $BM$, $CK$ cắt nhau tại $I = -(uv + vw + wu)$, và chúng là các đường cao của tam giác $KLM$ vẽ bằng nét đứt.
:::

*Kiểm tra bằng số.* Lấy $a = 1$, $b = i$, $c = -1$. Góc tại $B$ vuông, vì $AC$ là một đường kính. Một nửa của các acgumen lần lượt là $0^\circ$, $45^\circ$, $90^\circ$, nên chứng minh trên cho ta $u = 1$, $v = -e^{i45^\circ}$, $w = i$. Khi đó $-uv = e^{i45^\circ}$ và $-vw = e^{i135^\circ}$ lần lượt là điểm chính giữa của cung $AB$ và của cung $BC$, còn $-wu = -i$ là điểm chính giữa của cung $CA$ ở phía dưới. Công thức cho điểm
$$ -(uv + vw + wu) = e^{i45^\circ}(1 + i) - i = \sqrt2\,i - i = (\sqrt2 - 1)\,i . $$
Do tính đối xứng, $I$ nằm trên trục ảo. Hai cạnh góc vuông bằng $\sqrt2$ và cạnh huyền bằng $2$, nên bán kính đường tròn nội tiếp là $\tfrac12(\sqrt2 + \sqrt2 - 2) = \sqrt2 - 1$, và hai kết quả khớp nhau.

::: check chk:cxg-incentre
1. Với $a = 1$, $b = i$, $c = -1$, lấy bộ ba sai $u = 1$, $v = e^{i45^\circ}$, $w = i$. Tính $-(uv + vw + wu)$. Đó là điểm nào của hình vẽ?
2. Trong tám bộ ba $(\pm u, \pm v, \pm w)$, có bao nhiêu bộ đúng? Vì sao các bộ đúng cho cùng một tâm đường tròn nội tiếp?
:::
