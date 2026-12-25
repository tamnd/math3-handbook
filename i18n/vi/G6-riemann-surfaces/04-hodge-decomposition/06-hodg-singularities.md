---
title: "Vi phân có các kỳ dị cho trước"
source: content/G6-riemann-surfaces/04-hodge-decomposition/06-hodg-singularities.md
source_hash: "90037765"
translator: agent
reviewed_by: ""
---

Phép chiếu của một dạng bướu cho ta nhiều hơn là các vi phân điều hòa. Ta bắt đầu với một dạng có cực điểm mong muốn tại một điểm và bị cắt bỏ ở xa điểm đó. Dạng này không điều hòa ở chỗ nó bị cắt. Một phép chiếu tìm ra phần hiệu chỉnh (@fig:hodg-bump).

::: figure fig:hodg-bump {fig=g6-hodg-bump width=0.95}
Cách dựng với $n = 1$ trên xuyến vuông, dọc theo một đường nằm ngang ở độ cao $0.12$ phía trên $p$. (a) Hàm $\operatorname{Re}(\chi / z)$, bằng $\operatorname{Re}(1/z)$ gần $p$ và bằng $0$ ở xa $p$. (b) Phần hiệu chỉnh $\operatorname{Re} u$, một hàm trơn. (c) Hiệu của chúng là điều hòa trên xuyến bỏ đi $p$.
:::

## Cực điểm không có thặng dư

::: theorem thm:hodg-singularities (Vi phân có các kỳ dị cho trước) {lean="none: chứng minh cần phân tích Hodge trên một mặt và bổ đề về thế vị lôgarit, mà Mathlib không có"}
Cho $X$ là một mặt Riemann, compact hoặc không.

1. Cho $p \in X$, cho $z$ là một bản đồ tại $p$ với $z(p) = 0$, và cho $n \ge 1$. Có một hàm trơn $v$ trên $X \setminus \{ p \}$ sao cho $\tau = dv$ là một vi phân điều hòa, $\tau - d(z^{-n})$ thác triển được thành một vi phân điều hòa gần $p$, và $\tau$ có chuẩn hữu hạn bên ngoài mỗi lân cận của $p$.
2. Với $\tau$ như trong phần 1, $\sigma = \frac{1}{2}(\tau + i \star \tau)$ là một vi phân phân hình trên $X$. Cực điểm duy nhất của nó là $p$, và gần $p$ nó bằng $d(z^{-n}) = - n \, dz / z^{n + 1}$ cộng với một vi phân chỉnh hình.
3. Với hai điểm $p \ne q$ của $X$, có một vi phân phân hình trên $X$ có cực điểm đơn tại $p$ và $q$, với thặng dư $1$ và $-1$, và không có cực điểm nào khác.
:::

::: proof
1. Cho $r > 0$ đủ nhỏ để đĩa đóng $|z| \le r$ nằm trong bản đồ. Lấy $\chi \in C^\infty_c(X)$ có giá nằm trong $|z| < r$ và $\chi = 1$ khi $|z| \le r/2$. Trên $X \setminus \{ p \}$, đặt
$$ \theta = d(\chi z^{-n}) , \qquad \eta = \theta - i \star \theta , $$ {#eq:hodg-bump-form}
với $\chi z^{-n} = 0$ ở ngoài đĩa. Khi $0 < |z| < r/2$, dạng $\theta = - n z^{-n-1} \, dz$ có kiểu $(1, 0)$, nên $\star \theta = - i \theta$ và $\eta = 0$. Vậy $\eta$, với giá trị $0$ tại $p$, thuộc $A^1_c(X)$. Theo @thm:hodg-decomposition,
$$ \eta = h + du + e^\star , \qquad u \text{ trơn trên } X, \quad e^\star \in E^\star \text{ trơn} . $$
Đặt $v = \chi z^{-n} - u$ và $\tau = dv = \theta - du$. Khi đó $d\tau = 0$. Vì $\theta = i \star \theta + h + du + e^\star$ nên cũng có $\tau = i \star \theta + h + e^\star$, và
$$ d \star \tau = - i \, d\theta + d \star h + d \star e^\star = 0 $$
theo @prop:hodg-smooth-parts. Vậy $\tau$ là điều hòa. Gần $p$, ta có $\tau - d(z^{-n}) = - du$, và ở đó $d \star du = d \star \eta = 0$ theo cùng mệnh đề đó, vì $\eta = 0$. Vậy $-du$ điều hòa gần $p$. Cuối cùng, $\tau$ chỉ khác $-du$, một dạng có chuẩn hữu hạn, trên đĩa $|z| < r$. Trên tập compact $\varepsilon \le |z| \le r$, nó trơn, nên chuẩn của nó bên ngoài $|z| < \varepsilon$ là hữu hạn.
2. Theo @prop:hodg-harmonic-split, $\sigma = \tau^{1, 0}$ là một vi phân chỉnh hình trên $X \setminus \{ p \}$. Gần $p$, nó là phần kiểu $(1, 0)$ của $d(z^{-n}) - du$, tức là $d(z^{-n})$ trừ đi vi phân chỉnh hình $(du)^{1, 0}$.
3. Trước hết, giả sử $p$ và $q$ nằm trong cùng một bản đồ, trong một đĩa $|z| < r'$ với $r' < r$ và $|z| \le r$ nằm trong bản đồ, với các giá trị $z(p) = a$ và $z(q) = b$. Khi $r' < |z| \le r$, hàm
$$ \ell(z) = \operatorname{Log} \Big( 1 - \frac{a}{z} \Big) - \operatorname{Log} \Big( 1 - \frac{b}{z} \Big) $$
là chỉnh hình, vì $|a/z| < 1$ và $|b/z| < 1$, và $d\ell = \frac{dz}{z - a} - \frac{dz}{z - b}$. Cho $\chi$ là một hàm trơn trên $X$, bằng $0$ ở ngoài $|z| < r$ và bằng $1$ khi $|z| \le r''$, với $r' < r'' < r$. Đặt $\theta = \frac{dz}{z - a} - \frac{dz}{z - b}$ khi $|z| \le r''$, $\theta = d(\chi \ell)$ khi $r' < |z| \le r$, và $\theta = 0$ ở những chỗ khác. Đây là một dạng đóng trơn ngoài $p$ và $q$, và $\eta = \theta - i \star \theta$ bằng $0$ khi $|z| \le r''$. Như trong phần 1, $\tau = \theta - du$ là một vi phân điều hòa trên $X \setminus \{ p, q \}$, và gần $p$ và $q$ nó bằng $\theta$ cộng với một vi phân điều hòa. Vậy $\tau^{1, 0}$ có các tính chất đã nêu.

Với $p$ và $q$ tổng quát, chọn các điểm đôi một khác nhau $p = p_0, p_1, \dots, p_k = q$ sao cho $p_{i-1}$ và $p_i$ nằm trong cùng một đĩa bản đồ. Các điểm như vậy tồn tại vì $X$ liên thông. Cho $\sigma_i$ là một vi phân như trên cho $p_{i-1}$ và $p_i$. Tại $p_i$ với $0 < i < k$, các cực điểm đơn của $\sigma_i$ và $\sigma_{i+1}$ có thặng dư $-1$ và $1$, nên chúng triệt tiêu nhau trong $\sigma_1 + \dots + \sigma_k$.
:::

Phần thực $\operatorname{Re} v$ trong phần 1 với $n = 1$ là một hàm điều hòa trên $X \setminus \{ p \}$ có dáng điệu giống $\operatorname{Re}(1/z)$ tại $p$. Nó được gọi là một *lưỡng cực*, theo tên thế vị của hai điện tích trái dấu nằm gần nhau. Hàm này tồn tại trên mọi mặt Riemann. Chương 9 dùng nó trên các mặt đơn liên, nơi $\operatorname{Re} v$ là phần thực của một hàm chỉnh hình ngoài $p$. @fig:hodg-opening cho thấy hàm này trên một mặt giống $2$.

::: definition def:hodg-second-kind (Vi phân loại hai)
Một **vi phân loại hai** trên một mặt Riemann là một vi phân phân hình có ít nhất một cực điểm và mọi thặng dư của nó đều bằng $0$.
:::

::: lean def:hodg-second-kind
:::

::: definition def:hodg-third-kind (Vi phân loại ba)
Một **vi phân loại ba** trên một mặt Riemann là một vi phân phân hình có ít nhất một thặng dư khác $0$.
:::

::: lean def:hodg-third-kind
:::

Các vi phân chỉnh hình là loại một (@exr:sdf-three-kinds). Với mỗi $p$ và $n \ge 1$, định lý cho ta một vi phân loại hai có phần chính $dz/z^{n+1}$ tại $p$, cụ thể là $- \sigma / n$. Trên một mặt compact, hai vi phân có cùng các cực điểm và cùng các phần chính sai khác nhau một phần tử của $\Omega(X)$. Vậy mỗi vi phân như vậy là duy nhất, sai khác $g$ tham số.

Theo @thm:sdf-residue-theorem, các thặng dư của một vi phân phân hình trên một mặt compact có tổng bằng $0$. Đây là điều kiện duy nhất. Thật vậy, cho các điểm phân biệt $p_1, \dots, p_k$ và các số $c_1, \dots, c_k$ với $c_1 + \dots + c_k = 0$, ta lấy một điểm $q$ không nằm trong số đó. Tổng theo $i$ của $c_i$ nhân với vi phân có thặng dư $1$ tại $p_i$ và $-1$ tại $q$ có các thặng dư $c_i$, và thặng dư của nó tại $q$ bằng $0$.

## Hai ví dụ

::: example ex:hodg-second-kind-torus (Lưỡng cực trên xuyến vuông)
Cho $\Lambda = \mathbb{Z} + i \mathbb{Z}$, $n = 1$ và $p = 0$. Chuỗi

$$ \zeta(z) = \frac{1}{z} + \sum_{\lambda \in \Lambda, \; \lambda \ne 0} \Big( \frac{1}{z - \lambda} + \frac{1}{\lambda} + \frac{z}{\lambda^2} \Big) $$

hội tụ đều trên các tập compact ngoài $\Lambda$ và thỏa $\zeta' = - \wp$. Vì $\wp$ tuần hoàn nên $\zeta(z + 1) - \zeta(z) = c_1$ và $\zeta(z + i) - \zeta(z) = c_2$ là các hằng số. Lấy tích phân $\zeta$ quanh hình vuông đơn vị tâm $0$. Cực điểm duy nhất bên trong là $0$, với thặng dư $1$, và các cặp cạnh đối diện cho $c_1 i - c_2 = 2 \pi i$. Dàn đối xứng dưới phép nhân với $i$, và đẳng thức $\zeta(iz) = - i \zeta(z)$ cho $c_2 = - i c_1$. Vậy $c_1 = \pi$ và $c_2 = - i \pi$. Do đó

$$ v(z) = \zeta(z) - \pi \bar z $$

bất biến dưới $z \mapsto z + 1$ và $z \mapsto z + i$. Nó là một hàm trên xuyến bỏ đi $0$, và $\tau = dv = - \wp(z) \, dz - \pi \, d\bar z$ là điều hòa. Gần $0$, dạng $\tau - d(1/z)$ là điều hòa. Phần chỉnh hình là $\sigma = - \wp \, dz$, một vi phân loại hai. Nó có các chu kỳ $c_1$ và $c_2$, và nó không có dạng $df$ với một hàm $f$ nào trên xuyến. @fig:hodg-second-kind cho thấy các đường mức của $\operatorname{Re} v$.
:::

::: figure fig:hodg-second-kind {fig=g6-hodg-second-kind width=0.55}
Các đường mức của hàm lưỡng cực $\operatorname{Re} v = \operatorname{Re} \zeta(z) - \pi x$ trên xuyến vuông, vẽ trên hình vuông đơn vị tâm $p$. Gần $p$, chúng gần với các đường tròn đi qua $p$ mà trên đó $\operatorname{Re}(1/z)$ là hằng. Trên các đường nét đứt, hàm bằng $0$.
:::

::: example ex:hodg-third-kind-sphere (Loại ba trên mặt cầu)
Trên $\mathbb{P}^1$, cho $\sigma = \frac{dz}{z - p} - \frac{dz}{z - q}$ với $p, q \in \mathbb{C}$. Trong bản đồ $w = 1/z$ tại $\infty$, đẳng thức $dz = - dw/w^2$ cho $\sigma = - \frac{(p - q) \, dw}{(1 - pw)(1 - qw)}$, nên $\infty$ không phải là cực điểm. Ở mức địa phương, $\sigma = d \log \frac{z - p}{z - q}$. Các đường cong mà trên đó $\operatorname{Im} \log \frac{z-p}{z-q}$ là hằng là các cung tròn từ $q$ đến $p$ trong @fig:hodg-third-kind. Dọc theo chúng, phần thực $\log |\frac{z-p}{z-q}|$ giảm từ $\infty$ tại $q$ xuống $- \infty$ tại $p$. Đây là hình ảnh của một dòng chảy dừng của chất lỏng từ một nguồn tại $q$ đến một hố tại $p$, với vận tốc bằng trừ gradient của phần thực.
:::

::: figure fig:hodg-third-kind {fig=g6-hodg-third-kind width=0.72}
Các đường dòng của vi phân loại ba $\frac{dz}{z - p} - \frac{dz}{z - q}$, từ $q$ đến $p$. Chúng là các cung tròn đi qua $p$ và $q$. Các đường nét đứt là các đường tròn mà trên đó $|z - p| / |z - q|$ là hằng. Chúng cắt các đường dòng theo góc vuông.
:::

::: check chk:hodg-singularities
1. Trong phần 1 của chứng minh, vì sao $\eta$ trơn tại $p$ mặc dù $\theta$ không trơn?
2. Hãy tìm phần chính tại $0$ của vi phân trong @thm:hodg-singularities với $n = 2$, và một bội hằng của nó có phần chính $dz/z^3$.
3. Hãy tìm một vi phân loại ba trên $\mathbb{P}^1$ có các thặng dư $1$, $1$ và $-2$ tại $0$, $1$ và $\infty$.
:::
