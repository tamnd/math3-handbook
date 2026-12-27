---
title: Vết và số chiều
source: content/F14-monoidal-categories/06-rigid-categories/06-rgpv-trace.md
source_hash: "1616fee3"
translator: agent
reviewed_by: ""
---

Vết của một ma trận là $\sum_i e^i(f(e_i))$. Đọc từ phải sang trái, công thức này nói: hãy tạo ra $\sum_i e_i \otimes e^i$, áp dụng $f$ vào nhân tử thứ nhất, rồi co lại. Sợi của $V$ trở thành một vòng khép kín mang hộp $f$. Nhưng sau $f$, vật $V$ đứng ở bên trái của $V^*$, trong khi $\operatorname{ev}$ cần nó ở bên phải. Làm sao khép kín được vòng này nếu không có phép đổi chỗ nào?

## Khép kín vòng

Vật đối ngẫu của $X^*$ có phép lấy giá trị $\operatorname{ev}_{X^*} \colon X^{**} \otimes X^* \to I$. Vậy ta cần một đường đi từ $X$ đến $X^{**}$. Trong một phạm trù mà mỗi vật có một vật đối ngẫu trái, $X \mapsto X^{**}$ là một hàm tử với $f \mapsto f^{**}$. Theo phần 3 của @prop:rgpv-mates, dùng hai lần, $X^{**} \otimes Y^{**}$ là một vật đối ngẫu trái của $(X \otimes Y)^*$, và ta đồng nhất nó với $(X \otimes Y)^{**}$.

::: definition def:rgpv-pivotal (Phạm trù pivotal)
Cho $\mathcal{C}$ là một phạm trù monoidal trong đó mỗi vật có một vật đối ngẫu trái. Một *cấu trúc pivotal* trên $\mathcal{C}$ là một đẳng cấu tự nhiên có các thành phần $a_X \colon X \to X^{**}$ sao cho
$$ a_{X \otimes Y} = a_X \otimes a_Y $$ {#eq:rgpv-pivotal}
với mọi vật $X$ và $Y$. Một **phạm trù pivotal** là một phạm trù như vậy cùng với một cấu trúc pivotal. Ta viết
$$ \widetilde{\operatorname{ev}}_X = \operatorname{ev}_{X^*} \circ (a_X \otimes 1_{X^*}) \colon X \otimes X^* \to I , \qquad \widetilde{\operatorname{coev}}_X = (1_{X^*} \otimes a_X^{-1}) \circ \operatorname{coev}_{X^*} \colon I \to X^* \otimes X . $$ {#eq:rgpv-other-turns}
:::

Đó là hai chỗ quay theo chiều ngược lại. Chúng làm cho $X^*$ trở thành một vật đối ngẫu phải của $X$, vì $X \cong X^{**}$ là một vật đối ngẫu trái của $X^*$. Vậy một phạm trù pivotal là phạm trù cứng.

::: definition def:rgpv-trace (Vết và số chiều)
Cho $f \colon X \to X$ là một cấu xạ của một phạm trù pivotal. **Vết phạm trù** phải và **vết phạm trù** trái của $f$ là các vô hướng
$$ \operatorname{tr}_r(f) = \widetilde{\operatorname{ev}}_X \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X , \qquad \operatorname{tr}_l(f) = \operatorname{ev}_X \circ (1_{X^*} \otimes f) \circ \widetilde{\operatorname{coev}}_X $$ {#eq:rgpv-trace}
trong $\operatorname{End}(I)$. **Số chiều phạm trù** phải và **số chiều phạm trù** trái của $X$ là $\dim_r X = \operatorname{tr}_r(1_X)$ và $\dim_l X = \operatorname{tr}_l(1_X)$.
:::

Chỉ số cho biết sợi quay về ở phía nào của $f$ (@fig:rgpv-traces). Các sách khác dùng những tên khác cho hai phía này.

::: figure fig:rgpv-traces {fig=f14-rgpv-traces width=0.8}
Hai vết của $f$. Bên trái: vết phải, trong đó sợi đi xuống xuyên qua $f$ và quay về ở bên phải dưới dạng $X^*$. Bên phải: vết trái, trong đó sợi quay về ở bên trái. Các chỗ quay được đánh dấu là $\widetilde{\operatorname{ev}}_X$ và $\widetilde{\operatorname{coev}}_X$, và chúng chứa cấu trúc pivotal.
:::

Trên một mặt phẳng, không có thao tác nào đưa sợi quay về từ phía bên phải của $f$ sang phía bên trái. Trên một mặt cầu, vòng có thể đi qua mặt sau.

::: definition def:rgpv-spherical (Phạm trù cầu)
Một **phạm trù cầu** là một phạm trù pivotal thỏa $\operatorname{tr}_l(f) = \operatorname{tr}_r(f)$ với mỗi tự đồng cấu $f$ của mỗi vật. Khi đó ta viết $\operatorname{tr} f$ và $\dim X$.
:::

## Trường hợp đối xứng

::: theorem thm:rgpv-symmetric-pivotal (Phạm trù đối xứng là phạm trù cầu)
Cho $\mathcal{C}$ là một phạm trù đóng compact. Với mỗi vật $X$, có đúng một cấu xạ $a_X \colon X \to X^{**}$ thỏa
$$ \operatorname{ev}_{X^*} \circ (a_X \otimes 1_{X^*}) = \operatorname{ev}_X \circ \sigma_{X, X^*} . $$ {#eq:rgpv-canonical}
Các cấu xạ này là một cấu trúc pivotal, và với nó $\mathcal{C}$ là một phạm trù cầu. Vết là
$$ \operatorname{tr} f = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ (f \otimes 1_{X^*}) \circ \operatorname{coev}_X . $$ {#eq:rgpv-symmetric-trace}
:::

::: proof
Kế hoạch như sau. Ta có được $a_X$ từ tính duy nhất của vật đối ngẫu. Sau đó ta kiểm tra tính tự nhiên và @eq:rgpv-pivotal sau khi hợp thành với một phép lấy giá trị; khi đó chúng trở thành các khẳng định về phép đối xứng.

*Sự tồn tại.* Theo @prop:rgpv-braided-duals, $X$ là một vật đối ngẫu trái của $X^*$, với $\operatorname{ev}_X \circ \sigma_{X, X^*}$ và $\sigma_{X, X^*} \circ \operatorname{coev}_X$. Vật $X^{**}$ cũng vậy. Theo @prop:rgpv-dual-unique, có đúng một $a_X$ thỏa @eq:rgpv-canonical. Nó là một đẳng cấu, và
$$ \widetilde{\operatorname{ev}}_X = \operatorname{ev}_X \circ \sigma_{X, X^*} , \qquad \widetilde{\operatorname{coev}}_X = \sigma_{X, X^*} \circ \operatorname{coev}_X . $$ {#eq:rgpv-symmetric-turns}

*Tính tự nhiên.* Cho $f \colon X \to Y$. Theo @eq:rgpv-slide cho $f^*$, rồi theo @eq:rgpv-canonical cho $X$ và tính tự nhiên của $\sigma$, ta có
$$ \begin{aligned} \operatorname{ev}_{Y^*} \circ (f^{**} a_X \otimes 1_{Y^*}) &= \operatorname{ev}_{X^*} \circ (a_X \otimes f^*) = \operatorname{ev}_X \circ \sigma_{X, X^*} \circ (1_X \otimes f^*) \\ &= \operatorname{ev}_X \circ (f^* \otimes 1_X) \circ \sigma_{X, Y^*} = \operatorname{ev}_Y \circ (1_{Y^*} \otimes f) \circ \sigma_{X, Y^*} \\ &= \operatorname{ev}_Y \circ \sigma_{Y, Y^*} \circ (f \otimes 1_{Y^*}) = \operatorname{ev}_{Y^*} \circ (a_Y f \otimes 1_{Y^*}) . \end{aligned} $$
Theo @thm:rgpv-dual-adjunction, $k \mapsto \operatorname{ev}_{Y^*} \circ (k \otimes 1_{Y^*})$ là đơn ánh. Vậy $f^{**} a_X = a_Y f$.

*Tích tensor.* Theo @eq:rgpv-dual-tensor cho $Y^* \otimes X^*$, phép lấy giá trị của $X^{**} \otimes Y^{**}$ là $\operatorname{ev}_{X^*} \circ (1 \otimes \operatorname{ev}_{Y^*} \otimes 1)$. Sau $a_X \otimes a_Y$ trên hai nhân tử đầu, nó là
$$ (\operatorname{ev}_X \sigma_{X, X^*}) \circ (1_X \otimes \operatorname{ev}_Y \sigma_{Y, Y^*} \otimes 1_{X^*}) \colon X \otimes Y \otimes Y^* \otimes X^* \to I . $$
Sau $a_{X \otimes Y}$, nó là $\operatorname{ev}_Y \circ (1 \otimes \operatorname{ev}_X \otimes 1) \circ \sigma_{X \otimes Y, Y^* \otimes X^*}$ theo @eq:rgpv-canonical. Theo tính tự nhiên, ta có thể làm mọi phép đối xứng trước. Khi đó cả hai cấu xạ đều là một hoán vị đưa bốn nhân tử về thứ tự $X^* \, X \, Y^* \, Y$, tiếp theo là $\operatorname{ev}_X \otimes \operatorname{ev}_Y$. Hai hoán vị này là một, nên hai cấu xạ bằng nhau theo @cor:brcr-symmetric-coherence. Như trước, $a_{X \otimes Y} = a_X \otimes a_Y$.

*Tính cầu.* Công thức @eq:rgpv-symmetric-trace là định nghĩa của $\operatorname{tr}_r(f)$ với @eq:rgpv-symmetric-turns. Theo tính tự nhiên của $\sigma$, nó bằng $\operatorname{ev}_X \circ (1_{X^*} \otimes f) \circ \sigma_{X, X^*} \circ \operatorname{coev}_X = \operatorname{tr}_l(f)$.
:::

::: example ex:rgpv-super-trace (Không gian và siêu không gian)
Đối với một không gian hữu hạn chiều với phép đổi chỗ, @eq:rgpv-symmetric-trace là $\sum_i e^i(f(e_i))$, tức là vết thông thường $\operatorname{Tr}(f)$ của @prop:tp-trace-contraction.

Cho $V = V_0 \oplus V_1$ là một siêu không gian vectơ với $\dim V_0 = p$ và $\dim V_1 = q$. Một cấu xạ $f \colon V \to V$ bảo toàn bậc, nên nó có một phần chẵn $f_0$ và một phần lẻ $f_1$. Phiếm hàm $e^i$ có bậc của $e_i$, và $\sigma(e_i \otimes e^i) = (-1)^{\lvert e_i \rvert} \, e^i \otimes e_i$. Vậy
$$ \operatorname{tr} f = \operatorname{Tr}(f_0) - \operatorname{Tr}(f_1) , \qquad \dim V = p - q . $$ {#eq:rgpv-super}
Với $p = q = 1$, $f_0 = 5$ và $f_1 = 3$, ta được $\operatorname{tr} f = 2$ và $\dim V = 0$, mặc dù $V \neq 0$.
:::

Số chiều là một vô hướng. Nó không đếm các vectơ. Trong đặc số $3$, không gian $K^3$ cũng có số chiều $0$.

## Các quy tắc cho vết

::: proposition prop:rgpv-trace-rules (Các quy tắc cho vết)
Cho $\mathcal{C}$ là một phạm trù pivotal.

1. Với $f \colon X \to Y$ và $g \colon Y \to X$, ta có $\operatorname{tr}_r(g f) = \operatorname{tr}_r(f g)$ và $\operatorname{tr}_l(g f) = \operatorname{tr}_l(f g)$.
2. Giả sử thêm rằng $\mathcal{C}$ là một phạm trù monoidal tuyến tính trên $K$ với $\operatorname{End}(I) = K$, hoặc $\mathcal{C}$ là phạm trù cầu. Với $f \colon X \to X$ và $g \colon Y \to Y$, ta có $\operatorname{tr}_r(f \otimes g) = \operatorname{tr}_r(f) \operatorname{tr}_r(g)$ và $\operatorname{tr}_l(f \otimes g) = \operatorname{tr}_l(f) \operatorname{tr}_l(g)$. Vậy $\dim(X \otimes Y) = \dim X \cdot \dim Y$ trong trường hợp phạm trù cầu.
:::

::: proof
*Phần 1.* Ta cho $g$ và $f$ trượt một lần quanh vòng. Theo @eq:rgpv-slide, $(f \otimes 1_{X^*}) \circ \operatorname{coev}_X = (1_Y \otimes f^*) \circ \operatorname{coev}_Y$. Theo tính tự nhiên của $a$ và @eq:rgpv-slide cho $g^*$, ta có
$$ \widetilde{\operatorname{ev}}_X \circ (g \otimes 1_{X^*}) = \operatorname{ev}_{X^*} \circ (g^{**} a_Y \otimes 1_{X^*}) = \operatorname{ev}_{Y^*} \circ (a_Y \otimes g^*) = \widetilde{\operatorname{ev}}_Y \circ (1_Y \otimes g^*) . $$ {#eq:rgpv-slide-back}
Vì $g^* f^* = (f g)^*$ nên ta được
$$ \operatorname{tr}_r(g f) = \widetilde{\operatorname{ev}}_Y \circ (1_Y \otimes g^* f^*) \circ \operatorname{coev}_Y = \widetilde{\operatorname{ev}}_Y \circ (f g \otimes 1_{Y^*}) \circ \operatorname{coev}_Y = \operatorname{tr}_r(f g) , $$
trong đó bước thứ hai là @eq:rgpv-slide cho $f g$. Đối với vết trái, cùng lập luận ấy dùng $\operatorname{ev}_X \circ (1_{X^*} \otimes g) = \operatorname{ev}_Y \circ (g^* \otimes 1_Y)$ và $(1_{X^*} \otimes f) \circ \widetilde{\operatorname{coev}}_X = (f^* \otimes 1_Y) \circ \widetilde{\operatorname{coev}}_Y$; đẳng thức thứ hai suy ra từ tính tự nhiên của $a$.

*Phần 2.* Theo @eq:rgpv-dual-tensor và @eq:rgpv-pivotal, các chỗ quay của $X \otimes Y$ lồng vào nhau, với $X$ ở ngoài:
$$ \operatorname{coev}_{X \otimes Y} = (1_X \otimes \operatorname{coev}_Y \otimes 1_{X^*}) \circ \operatorname{coev}_X , \qquad \widetilde{\operatorname{ev}}_{X \otimes Y} = \widetilde{\operatorname{ev}}_X \circ (1_X \otimes \widetilde{\operatorname{ev}}_Y \otimes 1_{X^*}) . $$
Vậy vòng của $g$ nằm bên trong vòng của $f$ (@fig:rgpv-trace-tensor). Với vô hướng $s = \operatorname{tr}_r(g)$, biểu thức này là
$$ \operatorname{tr}_r(f \otimes g) = \widetilde{\operatorname{ev}}_X \circ (f \otimes s \otimes 1_{X^*}) \circ \operatorname{coev}_X = \operatorname{tr}_r(f \otimes s) , $$
trong đó $f \otimes s$ là một cấu xạ $X \to X$. Nếu $\mathcal{C}$ là tuyến tính và $s = c \cdot 1_I$ với $c \in K$ thì $f \otimes s = c f$, và kết quả là $c \operatorname{tr}_r(f)$. Nếu $\mathcal{C}$ là phạm trù cầu thì $\operatorname{tr}_r(f \otimes s) = \operatorname{tr}_l(f \otimes s)$. Trong vết trái, $s$ đứng ở bên phải của cả vòng, nên giá trị này là $\operatorname{tr}_l(f) \, s = \operatorname{tr}_r(f) \, s$. Đối với $\operatorname{tr}_l(f \otimes g)$, vòng của $f$ là vòng ở trong, và ảnh gương của lập luận này áp dụng được.
:::

::: figure fig:rgpv-trace-tensor {fig=f14-rgpv-trace-tensor width=0.95}
Vết của $f \otimes g$. Bên trái: hai hộp trên hai vòng lồng nhau. Ở giữa: vòng ở trong co lại thành vô hướng $\operatorname{tr}(g)$, nằm giữa hai sợi $X$ và $X^*$. Bên phải: vô hướng này đứng cạnh vòng của $f$. Bước này cần nhiều hơn một cấu trúc pivotal.
:::

Theo @pit:strd-scalar, nói chung một vô hướng không đi xuyên qua được một sợi, nên một cấu trúc pivotal không đủ cho bước cuối.

## Đặc trưng dưới dạng số chiều

::: proposition prop:rgpv-pivotal-graded (Cấu trúc pivotal trên các không gian phân bậc)
Cho $G$ là một nhóm và cho $\mathcal{C}$ là phạm trù các vật hữu hạn chiều của $\mathsf{Vect}_K(G)$. Các cấu trúc pivotal trên $\mathcal{C}$ tương ứng một-một với các đồng cấu $d \colon G \to K^\times$. Với $d$ và một tự đồng cấu $f$ của $V$, có thu hẹp $f_g$ trên $V_g$, ta có
$$ \operatorname{tr}_r(f) = \sum_{g \in G} d(g) \operatorname{Tr}(f_g) , \qquad \operatorname{tr}_l(f) = \sum_{g \in G} d(g)^{-1} \operatorname{Tr}(f_g) . $$ {#eq:rgpv-graded-trace}
Vậy đường thẳng bậc $g$ có các số chiều $d(g)$ và $d(g)^{-1}$, và phạm trù này là phạm trù cầu khi và chỉ khi $d(g)^2 = 1$ với mọi $g \in G$.
:::

::: proof
Vật đối ngẫu $V^*$ là không gian đối ngẫu, trong đó một phiếm hàm bằng $0$ ngoài $V_g$ có bậc $g^{-1}$. Cho $\iota_V \colon V \to V^{**}$ là ánh xạ lấy giá trị $\iota_V(v)(f) = f(v)$. Nó bảo toàn bậc, nó là tự nhiên, và $\iota_{V \otimes W} = \iota_V \otimes \iota_W$. Vậy $\iota$ là một cấu trúc pivotal, và mỗi cấu trúc pivotal khác có dạng $a = \iota \circ \theta$ với một đẳng cấu tự nhiên $\theta \colon 1 \Rightarrow 1$ thỏa $\theta_{V \otimes W} = \theta_V \otimes \theta_W$.

Trên đường thẳng $K_g$, ánh xạ $\theta$ là phép nhân với một $d(g) \in K^\times$ nào đó. Mỗi $v \in V_g$ nằm trong ảnh của một cấu xạ $K_g \to V$, nên theo tính tự nhiên, $\theta_V$ là phép nhân với $d(g)$ trên $V_g$. Khi đó $\theta_{V \otimes W} = \theta_V \otimes \theta_W$ đúng khi và chỉ khi $d(gh) = d(g) d(h)$ với mọi $g, h \in G$. Ngược lại, mỗi đồng cấu $d$ cho một $\theta$ như vậy.

Cho $e_1, \dots, e_n$ là một cơ sở của $V$ gồm các phần tử của $V_{g_1}, \dots, V_{g_n}$. Theo @eq:rgpv-other-turns, $\widetilde{\operatorname{ev}}(e_i \otimes e^j)$ là $d(g_i)$ khi $i = j$ và là $0$ trong trường hợp còn lại, và $\widetilde{\operatorname{coev}}(1) = \sum_i d(g_i)^{-1} \, e^i \otimes e_i$. Từ đó ta được @eq:rgpv-graded-trace. Nếu $d(g)^2 = 1$ với mọi $g$ thì hai vết trùng nhau. Nếu chúng trùng nhau thì các đường thẳng cho $d(g) = d(g)^{-1}$.
:::

::: example ex:rgpv-not-spherical (Một phạm trù không phải là phạm trù cầu)
Cho $G = \mathbb{Z}/3$ và cho $\zeta \neq 1$ là một căn bậc ba của đơn vị trong $K$. Với $d(k) = \zeta^k$, đường thẳng bậc $1$ có $\dim_r = \zeta$ và $\dim_l = \zeta^2$. Trong $K = \mathbb{F}_7$, ta có thể lấy $\zeta = 2$. Khi đó hai số chiều là $2$ và $4$, và tích của chúng là $1$. Với $d = 1$, cùng phạm trù monoidal ấy là phạm trù cầu. Vậy tính cầu là một tính chất của cấu trúc pivotal.
:::

::: check chk:rgpv-trace
1. Hãy tính $\dim_r V$ và $\dim_l V$ với $V = K_0 \oplus K_1 \oplus K_2$ trong @ex:rgpv-not-spherical.
2. Đồng cấu $d$ nào trên $\mathbb{Z}/2$ cho số chiều $p - q$ của một siêu không gian vectơ?
3. Cho $X$ và $Y$ là các vật của một phạm trù pivotal với $X \cong Y$. Vì sao $\dim_r X = \dim_r Y$?
:::
