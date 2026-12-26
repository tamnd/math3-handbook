---
title: Vị nhóm Hopf
source: content/F14-monoidal-categories/04-hopf-algebras/06-hpfm-hopf-monoids.md
source_hash: "99a46387"
translator: agent
reviewed_by: ""
---

Các tiên đề của một đại số Hopf là những hình vẽ. Chúng dùng $\otimes$, vật đơn vị và một chỗ giao cắt. Vậy ta có thể đọc chúng trong bất kỳ phạm trù monoidal đối xứng nào. Trong tập hợp, chúng nói gì?

## Định nghĩa

::: definition def:hpfm-hopf-monoid (Vị nhóm Hopf)
Cho $\mathcal{C}$ là một phạm trù monoidal đối xứng với phép đối xứng $\sigma$. Một **vị nhóm Hopf** trong $\mathcal{C}$ là một vật $H$ cùng với một cấu trúc vị nhóm $(\mu, \eta)$, một cấu trúc đối vị nhóm $(\Delta, \varepsilon)$ và một cấu xạ $S \colon H \to H$ sao cho
$$ \Delta \circ \mu = (\mu \otimes \mu) \circ (1 \otimes \sigma \otimes 1) \circ (\Delta \otimes \Delta) , \quad \Delta \circ \eta = \eta \otimes \eta , \quad \varepsilon \circ \mu = \varepsilon \otimes \varepsilon , \quad \varepsilon \circ \eta = 1_I , $$ {#eq:hpfm-bimonoid}
$$ \mu \circ (S \otimes 1) \circ \Delta = \eta \circ \varepsilon = \mu \circ (1 \otimes S) \circ \Delta . $$ {#eq:hpfm-hopf-monoid}
:::

Một vị nhóm Hopf trong các không gian vectơ là một đại số Hopf. Vị nhóm tích chập trong @prop:hpfm-convolution tồn tại trong mỗi phạm trù monoidal. Vậy chứng minh của @thm:hpfm-antipode, viết bằng hình, đúng cho mỗi vị nhóm Hopf.

::: proposition prop:hpfm-set-hopf (Vị nhóm Hopf trong tập hợp là nhóm)
Cho $\mathcal{C}$ là một phạm trù có các tích hữu hạn, với $\otimes = \times$ và $I = 1$. Một vị nhóm Hopf trong $\mathcal{C}$ cũng chính là một vật vị nhóm $H$ cùng với một cấu xạ $S \colon H \to H$ sao cho
$$ \mu \circ (S, 1_H) = \eta \circ \varepsilon = \mu \circ (1_H, S) \colon H \to H . $$
Với $\mathcal{C} = \mathsf{Set}$, đó là các nhóm.
:::

::: proof
Theo @prop:hpfm-set-comonoid, vật $H$ có một cấu trúc đối vị nhóm duy nhất, với ánh xạ chéo $\Delta$, và mỗi cấu xạ là một cấu xạ đối vị nhóm. Vật $H \times H$ cũng chỉ có một cấu trúc, nên $(1 \otimes \sigma \otimes 1) \circ (\Delta \otimes \Delta)$ là ánh xạ chéo của nó. Vậy $\mu$ và $\eta$ là các cấu xạ đối vị nhóm, và đó là bốn đẳng thức @eq:hpfm-bimonoid. Chúng đúng với mỗi vật vị nhóm. Vì $(S \times 1) \circ \Delta = (S, 1_H)$, tiên đề @eq:hpfm-hopf-monoid là đẳng thức đã nêu trong mệnh đề. Trong tập hợp, nó là $S(h) h = 1 = h S(h)$.
:::

Một vật vị nhóm có một $S$ như thế được gọi là một *vật nhóm*. Trong các không gian tôpô, các vật nhóm là các nhóm tôpô. Mệnh đề này giải thích bước đi từ nhóm đến đại số Hopf. Trong tập hợp, mỗi vật chỉ có một cách sao chép, nên không ai viết $\Delta$. Trong không gian vectơ không có phép sao chép như thế, và $\Delta$ trở thành một phần của dữ liệu.

Các tiên đề không thay đổi nếu ta lật ngược mọi hình. Vậy một vị nhóm Hopf trong $\mathcal{C}$ cũng là một vị nhóm Hopf trong $\mathcal{C}^{\mathrm{op}}$, với vai trò của $\mu, \eta$ và $\Delta, \varepsilon$ đổi cho nhau. @sec:hpfm-frobenius dùng điều này cho không gian đối ngẫu.

## Ánh xạ đối cực xem như một ánh xạ ngược

Để kiểm tra một vị nhóm hữu hạn có phải là nhóm hay không, bạn có thể nhìn vào bảng của nó: mỗi hàng phải là một hoán vị. Gom lại trong một ánh xạ, đó là $(x, y) \mapsto (x, xy)$. Với một nhóm, nó là một song ánh của $G \times G$, một phép trượt, và @fig:hpfm-shear vẽ nó cho $\mathbb{Z}/5$.

::: figure fig:hpfm-shear {fig=f14-hpfm-shear width=0.95}
Ánh xạ $(x, y) \mapsto (x, x + y)$ trên $\mathbb{Z}/5 \times \mathbb{Z}/5$. Cột $x$ được dời lên $x$ bước, và phần ra khỏi phía trên quay lại ở phía dưới. Các màu đánh dấu các hàng của hình vuông bên trái.
:::

::: theorem thm:hpfm-shear (Hopf nghĩa là phép trượt là song ánh)
Cho $H$ là một song đại số, và đặt
$$ \beta \colon H \otimes H \to H \otimes H , \qquad \beta(x \otimes y) = \sum x_1 \otimes x_2 y . $$ {#eq:hpfm-shear}
Khi đó $H$ là một đại số Hopf khi và chỉ khi $\beta$ là song ánh. Trong trường hợp này, $\beta^{-1}(x \otimes y) = \sum x_1 \otimes S(x_2) y$ và $S(x) = (\varepsilon \otimes 1)(\beta^{-1}(x \otimes 1))$.
:::

::: proof
*Từ $S$ đến $\beta^{-1}$.* Đặt $\gamma(x \otimes y) = \sum x_1 \otimes S(x_2) y$. Khi đó
$$ \beta(\gamma(x \otimes y)) = \sum x_1 \otimes x_2 S(x_3) y = \sum x_1 \otimes \varepsilon(x_2) y = x \otimes y , $$
và tương tự $\gamma(\beta(x \otimes y)) = \sum x_1 \otimes S(x_2) x_3 y = x \otimes y$. Vậy $\beta$ là song ánh.

*Từ $\beta^{-1}$ đến $S$.* Giả sử $\beta$ có ánh xạ ngược $\gamma$. Kế hoạch: hai tính chất của $\beta$ truyền sang $\gamma$, và chúng buộc $\gamma$ có dạng ở trên với một $S$ nào đó. Sau đó ta suy ra tiên đề từ dạng ấy.

Ánh xạ $\beta$ tương thích với phép nhân nhân tử thứ hai với $z$ ở bên phải: $\beta(x \otimes yz) = \beta(x \otimes y)(1 \otimes z)$. Nó cũng tương thích với $\Delta$ trên nhân tử thứ nhất. Theo luật đối kết hợp, cả hai vế của đẳng thức sau đưa $x \otimes y$ đến $\sum x_1 \otimes x_2 \otimes x_3 y$:
$$ (\Delta \otimes 1) \circ \beta = (1 \otimes \beta) \circ (\Delta \otimes 1) . $$
Lấy hợp thành của hai tính chất ấy với $\gamma$ ở cả hai phía. Ta được $\gamma(x \otimes yz) = \gamma(x \otimes y)(1 \otimes z)$ và
$$ (\Delta \otimes 1) \circ \gamma = (1 \otimes \gamma) \circ (\Delta \otimes 1) . $$ {#eq:hpfm-shear-colinear}
Đặt $S(x) = (\varepsilon \otimes 1)(\gamma(x \otimes 1))$. Áp dụng $1 \otimes \varepsilon \otimes 1$ cho @eq:hpfm-shear-colinear tại $x \otimes 1$. Vế trái trở thành $\gamma(x \otimes 1)$ theo luật đối đơn vị. Vế phải trở thành $\sum x_1 \otimes S(x_2)$. Cùng với tính chất thứ nhất,
$$ \gamma(x \otimes y) = \sum x_1 \otimes S(x_2) y . $$
Bây giờ $\beta(\gamma(x \otimes 1)) = x \otimes 1$ nói rằng $\sum x_1 \otimes x_2 S(x_3) = x \otimes 1$. Áp dụng $\varepsilon \otimes 1$ để được $\sum x_1 S(x_2) = \varepsilon(x) 1$. Tương tự, $\gamma(\beta(x \otimes 1)) = x \otimes 1$ cho $\sum S(x_1) x_2 = \varepsilon(x) 1$. Vậy $S$ là một ánh xạ đối cực.
:::

::: example ex:hpfm-shear (Hai phép đối nhân trên một đại số)
1. Cho $x$ là nguyên thủy trong $K[x]$. Trong $K[x] \otimes K[x] \cong K[x, y]$, ánh xạ $\beta$ đưa $f(x, y)$ đến $f(x + y, y)$. Đó là một phép đổi biến có ánh xạ ngược $f(x, y) \mapsto f(x - y, y)$. Vậy $\beta$ là song ánh.
2. Cho $x$ có kiểu nhóm trong $K[x]$. Khi đó $\beta(x^m \otimes x^n) = x^m \otimes x^{m + n}$. Phần tử $x \otimes 1$ không thuộc ảnh, và không có ánh xạ đối cực.
:::

Điều kiện của định lý không nhắc đến $S$. Vậy nó là một phép thử cho một song đại số mà ta chưa biết ánh xạ đối cực. Với một $H$ hữu hạn chiều, ánh xạ $\beta$ là một ma trận vuông, và phép thử là tính một định thức. Chứng minh chỉ dùng các tiên đề, nên nó đúng trong mỗi phạm trù monoidal đối xứng, với "đẳng cấu" thay cho "song ánh".

::: check chk:hpfm-hopf-monoids
1. Chứng minh của @prop:hpfm-set-hopf dùng giả thiết $\otimes$ là tích ở chỗ nào?
2. Với $H = K[G]$, hãy viết $\beta$ và $\beta^{-1}$ trên cơ sở.
3. Với vị nhóm $M = \{0, 1\}$ dưới phép nhân, hãy tìm hai vectơ cơ sở khác nhau của $K[M] \otimes K[M]$ có cùng ảnh qua $\beta$.
:::
