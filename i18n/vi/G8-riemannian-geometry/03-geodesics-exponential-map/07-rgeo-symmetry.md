---
title: "Đường trắc địa từ tính đối xứng"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/07-rgeo-symmetry.md
source_hash: "10d27fcc"
translator: agent
reviewed_by: ""
---

Phương trình đường trắc địa là phi tuyến, và hầu hết các mêtric không có công thức cho nghiệm của nó. Một phép đối xứng giúp theo hai cách: nó cho một đại lượng không đổi dọc theo mỗi đường trắc địa, hoặc nó cho chính các đường trắc địa.

::: proposition prop:rgeo-killing-clairaut (Các đại lượng bảo toàn)
Cho $X$ là một trường Killing trên $M$ và $\gamma$ là một đường trắc địa. Khi đó $\langle X, \gamma' \rangle$ không đổi dọc theo $\gamma$.
:::

::: proof
Theo @prop:lcc-killing, ánh xạ $v \mapsto \nabla_v X$ phản đối xứng. Vậy
$$ \frac{d}{dt} \langle X, \gamma' \rangle = \langle \nabla_{\gamma'} X, \gamma' \rangle + \langle X, D_t \gamma' \rangle = 0 + 0 . $$
:::

::: example ex:rgeo-revolution (Các mêtric tròn xoay)
Mêtric $dr^2 + f(r)^2 d\theta^2$ với $f > 0$ có trường Killing $\partial_\theta$. Vậy một đường trắc địa $(r(t), \theta(t))$ có hằng số
$$ c = f(r)^2 \, \theta' . $$ {#eq:rgeo-clairaut}
Cho tốc độ là $1$, và gọi $\psi$ là góc từ $\partial_r$ đến $\gamma'$. Khi đó $f \theta' = \sin \psi$, nên $c = f \sin \psi$. Đây là hệ thức Clairaut (@thm:geo-clairaut). Tốc độ cho
$$ r'^2 = 1 - \frac{c^2}{f(r)^2} . $$ {#eq:rgeo-turning}
Vậy đường trắc địa luôn ở nơi $f \ge |c|$. Giả sử $f(r) = |c| > 0$ tại một thời điểm nào đó. Khi đó $r' = 0$ ở đấy. Phương trình thứ nhất của @eq:rgeo-geodesic là $r'' = f f' \theta'^2$ theo @eq:lcc-warped-gamma. Nếu $f' \ne 0$, thì $r'' \ne 0$, nên $r$ có một cực trị địa phương ngặt, và đường trắc địa quay ngược lại. Nếu $f' = 0$, thì đường tròn $r = \text{const}$ là một đường trắc địa có cùng vận tốc, nên $\gamma$ là đường tròn này.
:::

Mặt xuyến tròn xoay với các bán kính $2$ và $1$ có $f(r) = 2 + \cos r$, với các giá trị từ $1$ đến $3$. Một đường trắc địa có tốc độ đơn vị xuất phát từ xích đạo ngoài, tạo góc $\psi$ với kinh tuyến, có $c = 3 \sin \psi$. Với $|c| < 1$, nó đi qua lỗ. Với $|c| = 1$, nó ngày càng gần xích đạo trong mà không bao giờ tới đó. Với $1 < |c| < 3$, nó luôn ở trong một dải quanh xích đạo ngoài, như @fig:rgeo-clairaut cho thấy. Với $|c| = 3$, nó là xích đạo ngoài.

::: figure fig:rgeo-clairaut {fig=g8-rgeo-clairaut width=1.0}
Các đường trắc địa có tốc độ đơn vị trên mặt xuyến tròn xoay với các bán kính $2$ và $1$. Chúng xuất phát từ một điểm của xích đạo ngoài, với $c = 0$, $0.8$, $1.5$ và $2.5$. (a) Các phần nhìn thấy được trên mặt xuyến. (b) Trong các tọa độ $\theta$ và $r$. Các đường với $c = 0$ và $c = 0.8$ đi vòng quanh ống. Hai đường còn lại quay ngược lại ở $r = \pm\frac{2\pi}{3}$ và $r = \pm\frac{\pi}{3}$, nơi $2 + \cos r = c$.
:::

## Nhóm Lie

Cho $G$ là một nhóm Lie với một mêtric song bất biến. Với $X$ trong đại số Lie $\mathfrak{g}$ của nó, gọi $\exp(tX)$ là nhóm con một tham số của G4 (@thm:lgp-exponential).

::: proposition prop:rgeo-lie-group (Đường trắc địa của một mêtric song bất biến)
Đường trắc địa với $\gamma(0) = g$ và $\gamma'(0) = dL_g X$ là $\gamma(t) = g \exp(tX)$, với mọi $t \in \mathbb{R}$. Vậy ánh xạ mũ Riemann tại $e$ là ánh xạ mũ của nhóm.
:::

::: proof
Đường cong $\gamma(t) = g \exp(tX)$ là một đường cong tích phân của trường bất biến trái $X^L$. Theo @prop:lcc-biinvariant, $\nabla_{X^L} X^L = \frac12 [X^L, X^L] = 0$. Vậy $D_t \gamma' = \nabla_{X^L} X^L = 0$ dọc theo $\gamma$.
:::

@exr:rgeo-one-parameter cho một chứng minh thứ hai. Chứng minh đó chỉ dùng việc các phép tịnh tiến trái và phải là các phép đẳng cự, và không dùng công thức nào cho $\nabla$. Với một mêtric chỉ bất biến trái, mệnh đề này nói chung sai (@exr:rgeo-euler).

::: example ex:rgeo-so3 (Các phép quay)
Nhóm $\mathrm{SO}(3)$ có mêtric song bất biến với $\langle A, B \rangle = \frac12 \operatorname{tr}(A^\top B)$ trên các ma trận phản đối xứng. Một ma trận phản đối xứng $A$ với $|A| = 1$ là ánh xạ $x \mapsto n \times x$ với một vectơ đơn vị $n$, và $\exp(tA)$ là phép quay quanh $n$ một góc $t$. Vậy đường trắc địa từ $g$ là $g \exp(tA)$: phép quay $g$ thực hiện sau một phép quay quanh một trục cố định với tốc độ góc không đổi $1$. Nó khép kín sau thời gian $2\pi$. Vậy mọi đường trắc địa của $\mathrm{SO}(3)$ đều đóng, và các đường có tốc độ đơn vị có chu kỳ $2\pi$.
:::

::: check chk:rgeo-symmetry
1. Từ các phép tịnh tiến và từ các phép quay, một đường trắc địa của $\mathbb{R}^n$ có những đại lượng bảo toàn nào?
2. Trên mặt xuyến với các bán kính $2$ và $1$, một đường trắc địa xuất phát từ xích đạo ngoài với $\psi = 30^\circ$. Nó quay ngược lại ở đâu?
3. Các đường trắc địa của một xuyến $\mathbb{R}^n/\mathbb{Z}^n$, xét như một nhóm Lie, là gì?
:::
