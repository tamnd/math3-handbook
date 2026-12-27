---
title: Những vật nào có đối ngẫu
source: content/F14-monoidal-categories/06-rigid-categories/03-rgpv-dualizable.md
source_hash: "9e2f33c7"
translator: agent
reviewed_by: ""
---

Việc uốn cong được các sợi là một điều kiện đặt lên một vật, không phải là một phép dựng dùng được cho mọi vật. Ta tìm các vật có đối ngẫu trong bốn phạm trù, rồi dùng đối ngẫu để tìm nghịch đảo của một phép biến đổi tự nhiên.

## Môđun

::: theorem thm:rgpv-dualizable-modules (Môđun có đối ngẫu)
Cho $R$ là một vành giao hoán. Một môđun $M$ có vật đối ngẫu trái trong $(\mathsf{Mod}_R, \otimes_R, R)$ khi và chỉ khi nó là hữu hạn sinh và xạ ảnh. Khi đó $M^* = \operatorname{Hom}_R(M, R)$ với $\operatorname{ev}(f \otimes m) = f(m)$.
:::

::: proof
*Một vật đối ngẫu cho một môđun xạ ảnh.* Cho $D$ là một vật đối ngẫu trái của $M$ với $\operatorname{ev}$ và $\operatorname{coev}$. Phần tử $\operatorname{coev}(1)$ là một tổng hữu hạn $\sum_{i=1}^n x_i \otimes d_i$ với $x_i \in M$ và $d_i \in D$. Gọi $\varphi_i \colon M \to R$ là ánh xạ tuyến tính $m \mapsto \operatorname{ev}(d_i \otimes m)$. Đẳng thức zigzag thứ nhất, áp dụng cho $m \in M$, là
$$ m = \sum_{i=1}^n \varphi_i(m) \, x_i . $$ {#eq:rgpv-dual-basis}
Vậy hợp thành $M \to R^n \to M$ của $m \mapsto (\varphi_i(m))_i$ và $(c_i)_i \mapsto \sum_i c_i x_i$ là ánh xạ đồng nhất. Ánh xạ thứ hai là toàn ánh nên $M$ là hữu hạn sinh, và $M$ là một hạng tử trực tiếp của $R^n$. Theo @thm:proj-equivalent, nó là xạ ảnh.

*Một môđun xạ ảnh có đối ngẫu.* Cho $M$ là hữu hạn sinh và xạ ảnh. Theo @thm:proj-equivalent, có các ánh xạ tuyến tính $M \to R^n \to M$ với hợp thành $1_M$. Gọi $\varphi_i \colon M \to R$ là các tọa độ của ánh xạ thứ nhất và $x_i \in M$ là ảnh của các vectơ cơ sở qua ánh xạ thứ hai. Khi đó @eq:rgpv-dual-basis đúng. Đặt $M^* = \operatorname{Hom}_R(M, R)$. Ánh xạ $(f, m) \mapsto f(m)$ là song tuyến tính, nên nó cho $\operatorname{ev} \colon M^* \otimes M \to R$. Đặt $\operatorname{coev}(1) = \sum_i x_i \otimes \varphi_i$. Zigzag thứ nhất là @eq:rgpv-dual-basis. Zigzag thứ hai đưa $f \in M^*$ đến $\sum_i f(x_i) \varphi_i$, và ta có
$$ \sum_i f(x_i) \varphi_i(m) = f \Bigl( \sum_i \varphi_i(m) x_i \Bigr) = f(m) $$
với mọi $m \in M$. Vậy nó là ánh xạ đồng nhất của $M^*$.
:::

Các cặp $(x_i, \varphi_i)$ thỏa @eq:rgpv-dual-basis là một *cơ sở đối ngẫu* của $M$, mặc dù các $x_i$ không nhất thiết là một cơ sở. Theo @prop:rgpv-dual-unique, $\sum_i x_i \otimes \varphi_i$ không phụ thuộc vào cách chọn.

::: example ex:rgpv-ideal (Một vật đối ngẫu mà không có cơ sở)
Cho $R = \mathbb{Z}[\sqrt{-5}]$ và $M = (2, 1 + \sqrt{-5})$. Iđêan này là xạ ảnh và không tự do (@thm:proj-ideal-not-free). Lấy $x_1 = 2$, $x_2 = 1 + \sqrt{-5}$ và
$$ \varphi_1(m) = -m , \qquad \varphi_2(m) = \tfrac{1}{2} (1 - \sqrt{-5}) \, m . $$
Vì $\varphi_2(x_1) = 1 - \sqrt{-5}$ và $\varphi_2(x_2) = \tfrac{6}{2} = 3$, ánh xạ $\varphi_2$ lấy giá trị trong $R$. Với $m \in M$, ta được $\varphi_1(m) x_1 + \varphi_2(m) x_2 = -2m + 3m = m$. Vậy $M$ có đối ngẫu, và $\sum_i \varphi_i(x_i) = -2 + 3 = 1$. Đây là con số mà ta chờ đợi ở một đường thẳng.
:::

Với một trường $K$, các vật có đối ngẫu của $\mathsf{Vect}_K$ là các không gian hữu hạn chiều. Điều này xác nhận phần cuối của mục mở đầu.

## Tập hợp và quan hệ

::: proposition prop:rgpv-sets-relations (Đối ngẫu của các tập hợp)
1. Trong $(\mathsf{Set}, \times)$, một tập hợp có vật đối ngẫu trái khi và chỉ khi nó có đúng một phần tử.
2. Trong $\mathsf{Rel}$, mỗi tập hợp $X$ là vật đối ngẫu trái của chính nó, với các quan hệ
$$ \operatorname{ev} = \{ ((x, x), \ast) : x \in X \} , \qquad \operatorname{coev} = \{ (\ast, (x, x)) : x \in X \} . $$
Đối tác của một quan hệ $S \subseteq X \times Y$ là quan hệ ngược $S^* = \{ (y, x) : (x, y) \in S \}$.
:::

::: proof
*Phần 1.* Giả sử $X$ có một vật đối ngẫu trái. Chỉ có một ánh xạ tới $I = \{\ast\}$, và $\operatorname{coev}(\ast) = (x_0, d_0)$ với một $x_0 \in X$ nào đó. Zigzag thứ nhất đưa mỗi $x \in X$ đến $x_0$, nên $X = \{x_0\}$. Ngược lại, một tập hợp có một phần tử thì đẳng cấu với $I$, và $I$ là vật đối ngẫu của chính nó.

*Phần 2.* Trong zigzag thứ nhất, $x$ có quan hệ với $(x', x', x)$ cho mỗi $x' \in X$. Quan hệ $\operatorname{ev}$ chấp nhận hai thành phần cuối khi và chỉ khi $x' = x$, và khi đó kết quả là $x$. Vậy hợp thành là quan hệ đồng nhất. Zigzag thứ hai cũng như vậy với thứ tự đảo ngược. Theo @eq:rgpv-mate, $y$ có quan hệ với $x$ qua $S^*$ nếu có $x' \in X$ và $y' \in Y$ sao cho
$$ y \mapsto (y, x', x') \mapsto (y, y', x') \mapsto x' , \qquad (x', y') \in S , \quad y = y' , \quad x' = x . $$
Điều này đúng khi và chỉ khi $(x, y) \in S$.
:::

::: example ex:rgpv-converse (Quan hệ ngược nhờ hai chỗ uốn)
Cho $X = \{2, 3\}$, $Y = \{4, 6\}$ và cho $S$ là quan hệ "là ước của", $S = \{(2, 4), (2, 6), (3, 6)\}$. Bắt đầu với $6 \in Y$ và đoán $x \in X$. Hộp $S$ đưa $x$ đến mỗi bội của nó trong $Y$, và $\operatorname{ev}$ giữ lại trường hợp mà bội này là $6$. Vậy $6$ có quan hệ với $2$ và với $3$, còn $4$ chỉ có quan hệ với $2$. Đối tác của "là ước của" là "là bội của".
:::

## Hàm tử

::: example ex:rgpv-endofunctors (Hàm tử đối ngẫu là hàm tử liên hợp)
Trong phạm trù các hàm tử $\mathcal{D} \to \mathcal{D}$ với $F \otimes G = F \circ G$, một vật đối ngẫu trái của $F$ là một hàm tử $F^*$ với $\operatorname{ev} \colon F^* F \Rightarrow 1$ và $\operatorname{coev} \colon 1 \Rightarrow F F^*$. Các đẳng thức zigzag là các đẳng thức tam giác của @thm:adj-unit-counit cho các hàm tử $F^*$ và $F$. Vậy một vật đối ngẫu trái của $F$ là một liên hợp trái của $F$, và một vật đối ngẫu phải của $F$ là một liên hợp phải.

Lấy hàm tử $F = A \times -$ trên $\mathsf{Set}$. Nó có liên hợp phải $\operatorname{Map}(A, -)$. Nếu $A$ không có đúng một phần tử thì $F(\{\ast\}) \cong A$ không phải là một tập hợp cuối, nên $F$ không bảo toàn các giới hạn và không có liên hợp trái (@thm:adj-preserves-limits). Trong phạm trù này, một vật có thể có một vật đối ngẫu phải mà không có vật đối ngẫu trái.
:::

## Các phép biến đổi là khả nghịch

Cho $F$ và $G$ là các hàm tử monoidal. Nói chung, một phép biến đổi tự nhiên $\theta \colon F \Rightarrow G$ không có nghịch đảo. Đối ngẫu tạo ra một nghịch đảo, vì một cấu xạ $F(X^*) \to G(X^*)$ có một đối tác đi ngược lại từ $G(X)$ về $F(X)$, như trong @fig:rgpv-transformation.

::: theorem thm:rgpv-transformation-iso (Đối ngẫu cho nghịch đảo của một phép biến đổi)
Cho $F, G \colon \mathcal{C} \to \mathcal{D}$ là các hàm tử monoidal mạnh và $\theta \colon F \Rightarrow G$ là một phép biến đổi tự nhiên monoidal. Nếu $X$ có một vật đối ngẫu trái trong $\mathcal{C}$ thì $\theta_X$ là một đẳng cấu với nghịch đảo
$$ \theta_X^{-1} = (1_{F(X)} \otimes \operatorname{ev}^G_X) \circ (1_{F(X)} \otimes \theta_{X^*} \otimes 1_{G(X)}) \circ (\operatorname{coev}^F_X \otimes 1_{G(X)}) , $$ {#eq:rgpv-inverse}
trong đó $\operatorname{ev}^G$ và $\operatorname{coev}^F$ là các cấu xạ của @eq:rgpv-functor-dual. Vậy $\theta$ là một đẳng cấu nếu mỗi vật của $\mathcal{C}$ có một vật đối ngẫu trái, và cũng là một đẳng cấu nếu mỗi vật có một vật đối ngẫu phải.
:::

::: figure fig:rgpv-transformation {fig=f14-rgpv-transformation width=0.95}
Nghịch đảo của $\theta_X$. Bên trái: hình của @eq:rgpv-inverse, một sợi từ $G(X)$ đến $F(X)$ với hộp $\theta_{X^*}$ ở giữa. Bên phải: cấu xạ này đứng sau $\theta_X$. Các hộp $\theta_{X^*}$ và $\theta_X$ nằm phía trên chỗ quay của $G$, và theo @eq:rgpv-theta-duals, chúng biến mất và để lại chỗ quay của $F$.
:::

::: proof
Trước hết ta chứng minh rằng $\theta$ tương thích với các chỗ quay:
$$ \operatorname{ev}^G_X \circ (\theta_{X^*} \otimes \theta_X) = \operatorname{ev}^F_X , \qquad (\theta_X \otimes \theta_{X^*}) \circ \operatorname{coev}^F_X = \operatorname{coev}^G_X . $$ {#eq:rgpv-theta-duals}
Gọi $\varphi$ và $\gamma$ là các ánh xạ cấu trúc của $F$ và $G$. Theo @eq:mnct-transformation, $\gamma_{X^*, X} \circ (\theta_{X^*} \otimes \theta_X) = \theta_{X^* \otimes X} \circ \varphi_{X^*, X}$. Theo tính tự nhiên, $G(\operatorname{ev}_X) \circ \theta_{X^* \otimes X} = \theta_I \circ F(\operatorname{ev}_X)$. Theo đẳng thức thứ hai của @eq:mnct-transformation, $\gamma_0^{-1} \circ \theta_I = \varphi_0^{-1}$. Ba đẳng thức này cùng nhau cho khẳng định thứ nhất. Khẳng định thứ hai suy ra tương tự từ hình vuông tự nhiên của $\operatorname{coev}_X$.

Gọi $\kappa$ là vế phải của @eq:rgpv-inverse. Trong $\kappa \circ \theta_X$, hộp $\theta_X$ dời xuống qua $\operatorname{coev}^F_X$ và đứng cạnh $\theta_{X^*}$. Theo khẳng định thứ nhất, ta có
$$ \kappa \circ \theta_X = (1 \otimes \operatorname{ev}^G_X (\theta_{X^*} \otimes \theta_X)) \circ (\operatorname{coev}^F_X \otimes 1) = (1 \otimes \operatorname{ev}^F_X) \circ (\operatorname{coev}^F_X \otimes 1) = 1_{F(X)} . $$
Trong $\theta_X \circ \kappa$, hộp $\theta_X$ dời lên trên sợi bên trái và đứng cạnh $\theta_{X^*}$. Theo khẳng định thứ hai, $\theta_X \circ \kappa = (1 \otimes \operatorname{ev}^G_X) \circ (\operatorname{coev}^G_X \otimes 1) = 1_{G(X)}$. Đối với các vật đối ngẫu phải, ta dùng ảnh gương.
:::

Vậy mỗi tự đồng cấu monoidal của một hàm tử monoidal mạnh trên một phạm trù cứng là một tự đẳng cấu, và các tự đẳng cấu này lập thành một nhóm. Bằng cách này, Chương 10 tìm lại được một nhóm hữu hạn.

::: example ex:rgpv-no-inverse (Khi không có đối ngẫu)
Thay nhóm $G$ trong @def:mnct-graded bằng vị nhóm $(\mathbb{N}, +)$. Cho $F$ là hàm tử tới $\mathsf{Vect}_K$ quên đi phân bậc, và cho $\theta_V \colon V \to V$ là phép chiếu lên $V_0$. Một tensor $v \otimes w$ có bậc 0 khi và chỉ khi $v$ và $w$ có bậc 0, nên $\theta_{V \otimes W} = \theta_V \otimes \theta_W$. Vậy $\theta$ là một phép biến đổi tự nhiên monoidal $F \Rightarrow F$, và $\theta_V = 0$ với một đường thẳng $V$ ở bậc 1. Đường thẳng này không có đối ngẫu: với mỗi $W$, không gian $V \otimes W$ không có phần bậc 0, nên mỗi cấu xạ $K \to V \otimes W$ đều bằng $0$, và đẳng thức thứ nhất của @eq:rgpv-zigzag không đúng.
:::

::: check chk:rgpv-dualizable
1. Những nhóm abel hữu hạn sinh nào có đối ngẫu trong $(\mathsf{Mod}_{\mathbb{Z}}, \otimes)$?
2. Trong $\mathsf{Rel}$, cho $S \colon X \to Y$ là một ánh xạ giữa các tập hợp. Khi nào đối tác $S^*$ của nó là một ánh xạ?
3. Chứng minh của @thm:rgpv-transformation-iso dùng ở chỗ nào việc $F$ là mạnh chứ không chỉ là lỏng?
:::
