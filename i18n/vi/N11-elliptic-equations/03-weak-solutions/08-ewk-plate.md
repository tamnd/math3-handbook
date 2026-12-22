---
title: "Một tấm bị ngàm"
source: content/N11-elliptic-equations/03-weak-solutions/08-ewk-plate.md
source_hash: "abd7ca0f"
translator: agent
reviewed_by: ""
---

## Một phương trình cấp bốn

Phương pháp này không phụ thuộc vào cấp của phương trình. Một tấm mỏng nằm ngang trên một miền $U \subset \mathbb{R}^2$ bị uốn dưới một tải trọng $f$. Với các độ võng nhỏ $u$, năng lượng toàn phần, sai khác một thừa số, là $\frac12 \int_U |\Delta u|^2 \, dx - \int_U fu \, dx$. Phương trình cho cực tiểu của nó là **phương trình song điều hòa**
$$ \Delta^2 u = \Delta(\Delta u) = f . $$ {#eq:ewk-biharmonic}
Nếu mép bị ngàm, tức là bị giữ chặt, thì $u = 0$ và $\frac{\partial u}{\partial \nu} = 0$ trên $\partial U$. Không gian cho các điều kiện này là $H_0^2(U)$, bao đóng của $C_c^\infty(U)$ trong $H^2(U)$.

Dạng song tuyến tính là $\int_U \Delta u \, \Delta v \, dx$. Nó có cưỡng bức không? Toán tử Laplace chỉ là một tổ hợp của các đạo hàm cấp hai. Nhưng với các hàm triệt tiêu ở mép, nó kiểm soát mọi đạo hàm cấp hai. Đặt $|D^2 u|^2 = \sum_{i,j} |\partial_{ij} u|^2$.

::: lemma lem:ewk-hessian (Các đạo hàm cấp hai và toán tử Laplace)
Với $u \in H_0^2(U)$, trong đó $U \subseteq \mathbb{R}^n$ là một tập mở bất kỳ, ta có $\int_U |D^2 u|^2 \, dx = \int_U |\Delta u|^2 \, dx$.
:::

::: proof
Với $u \in C_c^\infty(U)$, tích phân từng phần hai lần:
$$ \int_U \partial_{ij} u \, \partial_{ij} u \, dx = -\int_U \partial_i u \, \partial_{ijj} u \, dx = \int_U \partial_{ii} u \, \partial_{jj} u \, dx . $$
Lấy tổng theo $i$ và $j$. Cả hai vế liên tục trong $H^2(U)$, nên đẳng thức đúng với mọi $u \in H_0^2(U)$.
:::

::: proposition prop:ewk-plate (Tấm bị ngàm)
Cho $U \subset \mathbb{R}^n$ bị chặn và mở. Với mỗi $f \in L^2(U)$ có đúng một $u \in H_0^2(U)$ sao cho
$$ \int_U \Delta u \, \Delta v \, dx = \int_U f v \, dx \qquad \text{với mọi } v \in H_0^2(U) . $$ {#eq:ewk-plate}
Ta có $\lVert u \rVert_{H^2(U)} \le C \lVert f \rVert$, trong đó $C$ chỉ phụ thuộc vào $d$. Hàm $u$ là điểm cực tiểu duy nhất của $\frac12 \int_U |\Delta v|^2 \, dx - \int_U f v \, dx$ trên $H_0^2(U)$.
:::

::: proof
Cho $u \in H_0^2(U)$. Khi đó $u$ và mọi $\partial_i u$ thuộc $H_0^1(U)$. Theo @prop:psv-poincare, $\lVert \partial_i u \rVert \le \frac d\pi \lVert \nabla \partial_i u \rVert$, nên $\lVert \nabla u \rVert \le \frac d\pi \lVert D^2 u \rVert$ và $\lVert u \rVert \le \frac{d^2}{\pi^2} \lVert D^2 u \rVert$. Cùng với @lem:ewk-hessian
$$ \lVert u \rVert_{H^2(U)}^2 \le \Big( 1 + \frac{d^2}{\pi^2} + \frac{d^4}{\pi^4} \Big) \int_U |\Delta u|^2 \, dx . $$
Vậy dạng này cưỡng bức trên $H_0^2(U)$. Định lý Lax-Milgram cho $u$ và ước lượng. Dạng này đối xứng, nên khẳng định về cực tiểu suy ra như trong @prop:ewk-minimum.
:::

Nếu $U$ là một miền Lipschitz, thì $u$ và các đạo hàm cấp một của nó có vết $0$. Vậy cả hai điều kiện biên đều đúng theo nghĩa vết.

::: example ex:ewk-beam (Một dầm)
Khi số chiều là $1$, phương trình là $u'''' = f$, phương trình của một dầm. Với $f = 1$ trên $(0, 1)$ và hai đầu bị ngàm, $u = \frac{x^2 (1 - x)^2}{24}$. Độ võng lớn nhất là $u(\frac12) = \frac{1}{384}$.

Nếu dầm chỉ tựa lên các gối đỡ ở hai đầu, không gian là $H^2(0, 1) \cap H_0^1(0, 1)$. Khi đó $\int_0^1 u'' v'' \, dx = \int_0^1 v \, dx$ với mọi $v$ trong không gian này cho một điều kiện biên tự nhiên: $u'' = 0$ ở cả hai đầu, vì $v'$ tự do ở đó. Nghiệm là $u = \frac{x - 2x^3 + x^4}{24}$ với $u(\frac12) = \frac{5}{384}$. Ngàm hai đầu làm cho dầm cứng gấp năm lần (@fig:ewk-plate).
:::

::: figure fig:ewk-plate {fig=n11-ewk-plate width=0.95}
Một dải của một tấm dưới tải trọng $f = 1$, vẽ theo mặt cắt. Độ võng hướng xuống dưới và không vẽ đúng tỉ lệ. (a) Bị ngàm ở cả hai đầu: $u(\frac12) = \frac{1}{384}$. Các chấm đánh dấu những điểm mà tại đó $u'' = 0$. (b) Tựa ở cả hai đầu: $u(\frac12) = \frac{5}{384}$, và $u'' = 0$ ở hai đầu.
:::

Với một tấm được tựa ở mép hoặc có mép tự do, cách chọn năng lượng có vai trò quan trọng. Các tích phân của $|\Delta u|^2$ và của $|D^2 u|^2$ nói chung khác nhau trên $H^2(U) \cap H_0^1(U)$, và hai năng lượng này có các điều kiện tự nhiên khác nhau. Một hằng số của vật liệu, hệ số Poisson, quyết định cách chọn giữa chúng (@exr:ewk-poisson-ratio).

::: check chk:ewk-plate
1. Hãy tính $\int |D^2 u|^2$ và $\int |\Delta u|^2$ trên đĩa đơn vị với $u = x^2 - y^2$. Vì sao điều này không mâu thuẫn với @lem:ewk-hessian?
2. Những điểm có $u'' = 0$ trên dầm bị ngàm của @ex:ewk-beam nằm ở đâu?
3. Khi $n = 2$ và với một tấm bị ngàm, phiếm hàm $\ell(v) = v(x_0)$ có được phép ở vế phải không? Hãy dùng một phép nhúng của Chương 2.
:::
