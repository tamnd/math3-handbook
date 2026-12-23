---
title: "Các độ cong chính"
source: content/G3-curves-and-surfaces/05-gauss-map/04-gmap-principal.md
source_hash: "3f8ad42a"
translator: agent
reviewed_by: ""
---

Độ cong pháp tuyến $II_{\mathbf{p}}(\mathbf{T})$ là một dạng toàn phương được tính trên đường tròn đơn vị của $T_{\mathbf{p}}S$. Định lý phổ của A1 mô tả hoàn toàn một hàm như thế: nó có một giá trị lớn nhất và một giá trị nhỏ nhất, theo hai phương trực giao, và ở giữa nó tuân theo một quy luật cố định.

## Độ cong chính và phương chính

Chọn một cơ sở trực chuẩn của $T_{\mathbf{p}}S$. Theo @thm:gmap-self-adjoint, ma trận của $W_{\mathbf{p}}$ trong cơ sở này là một ma trận [[symmetric-matrix|đối xứng]] cỡ $2 \times 2$. [[spectral-decomposition|Định lý phổ]] (@thm:spectral-real) cho một cơ sở trực chuẩn $\mathbf{e}_1$, $\mathbf{e}_2$ của $T_{\mathbf{p}}S$ gồm các [[eigenvector|vectơ riêng]] của $W_{\mathbf{p}}$, với các [[eigenvalue|trị riêng]] thực $k_1 \ge k_2$.

::: definition def:gmap-principal-curvatures (Độ cong chính và phương chính)
Các trị riêng $k_1 \ge k_2$ của toán tử hình dạng $W_{\mathbf{p}}$ là các **độ cong chính** của $S$ tại $\mathbf{p}$. Một vectơ riêng đơn vị của $W_{\mathbf{p}}$ là một **phương chính** của $S$ tại $\mathbf{p}$.
:::

::: lean def:gmap-principal-curvatures
:::

Các độ cong chính đổi dấu theo định hướng, và khi đó $k_1$ và $k_2$ đổi tên cho nhau. Khi $k_1 > k_2$ có hai phương chính sai khác dấu, $\pm\mathbf{e}_1$ và $\pm\mathbf{e}_2$, và chúng trực giao. Khi $k_1 = k_2$, mọi vectơ đơn vị của $T_{\mathbf{p}}S$ đều là phương chính.

Trên mặt cầu đơn vị với pháp tuyến hướng ra ngoài, $W = -\mathrm{id}$ theo @ex:gmap-forms, nên $k_1 = k_2 = -1$. Trên mặt trụ bán kính $r$ với pháp tuyến hướng ra ngoài, phương đường sinh $(0, 0, 1)$ có trị riêng $0$ và phương nằm ngang có $-1/r$, nên $k_1 = 0$ và $k_2 = -1/r$. Trên mặt yên ngựa $z = xy$ tại gốc tọa độ, $W$ có ma trận với các phần tử $0, 1, 1, 0$ trong cơ sở $(1, 0, 0)$, $(0, 1, 0)$. Vậy $k_1 = 1$ theo phương $(1, 1, 0)/\sqrt{2}$ và $k_2 = -1$ theo phương $(1, -1, 0)/\sqrt{2}$.

## Công thức Euler

::: theorem thm:gmap-euler (Công thức Euler)
Cho $\mathbf{e}_1$, $\mathbf{e}_2$ là các phương chính trực chuẩn tại $\mathbf{p}$ với các độ cong chính $k_1$, $k_2$. Vectơ đơn vị $\mathbf{T} = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$ có độ cong pháp tuyến
$$ k_n(\theta) = II_{\mathbf{p}}(\mathbf{T}) = k_1 \cos^2\theta + k_2 \sin^2\theta . $$ {#eq:gmap-euler}
Nói riêng, $k_1$ là độ cong pháp tuyến lớn nhất và $k_2$ là độ cong pháp tuyến nhỏ nhất tại $\mathbf{p}$.
:::

::: proof
$W\mathbf{T} = k_1\cos\theta\,\mathbf{e}_1 + k_2\sin\theta\,\mathbf{e}_2$, nên $\langle W\mathbf{T}, \mathbf{T} \rangle = k_1\cos^2\theta + k_2\sin^2\theta$. Biểu thức này bằng $k_2 + (k_1 - k_2)\cos^2\theta$, nằm giữa $k_2$ và $k_1$ và đạt cả hai giá trị đó.
:::

::: lean thm:gmap-euler
:::

Khẳng định cuối cùng cũng là định lý [[rayleigh-quotient|Rayleigh]] (@thm:rayleigh) cho ánh xạ tự liên hợp $W_{\mathbf{p}}$. Với $\cos^2\theta = (1 + \cos 2\theta)/2$, công thức trở thành
$$ k_n(\theta) = \frac{k_1 + k_2}{2} + \frac{k_1 - k_2}{2} \cos 2\theta . $$
Vậy độ cong pháp tuyến là một sóng chu kỳ $\pi$ quanh giá trị trung bình $(k_1 + k_2)/2$, với biên độ $(k_1 - k_2)/2$. Hai phương trực giao $\theta$ và $\theta + \pi/2$ có tổng độ cong pháp tuyến bằng $k_1 + k_2$, và trung bình của $k_n$ trên mọi phương là $(k_1 + k_2)/2$. @fig:gmap-euler vẽ sóng này cho hai điểm.

::: figure fig:gmap-euler {fig=g3-gmap-euler width=1.0}
Độ cong pháp tuyến $k_n(\theta)$ với $0 \le \theta \le \pi$. (a) $k_1 = 2$, $k_2 = 0.5$: mọi phương đều uốn cong về cùng một phía. (b) $k_1 = 1$, $k_2 = -2$: độ cong pháp tuyến bằng không theo hai phương $\theta_0$ và $\pi - \theta_0$ với $\tan^2\theta_0 = -k_1/k_2$.
:::

Euler công bố công thức này năm 1767, trong tập kỷ yếu Berlin năm 1760, với các bán kính cong của các thiết diện pháp tuyến chứ không phải các độ cong của chúng. Ông phát biểu rằng các thiết diện có độ cong lớn nhất và nhỏ nhất luôn vuông góc với nhau, và rằng ba thiết diện xác định mọi thiết diện khác (@exr:gmap-euler1767).

## Điểm rốn

::: definition def:gmap-umbilical (Điểm rốn)
Một điểm $\mathbf{p}$ của $S$ là một **điểm rốn** khi $k_1 = k_2$. Khi đó $W_{\mathbf{p}} = k\,\mathrm{id}$ với $k = k_1 = k_2$, và mọi thiết diện pháp tuyến tại $\mathbf{p}$ có cùng độ cong $\lvert k \rvert$.
:::

::: lean def:gmap-umbilical
:::

Mọi điểm của một mặt phẳng là điểm rốn với $k = 0$, và mọi điểm của một mặt cầu bán kính $r$ là điểm rốn với $k = \pm 1/r$. Một mặt trụ không có điểm rốn nào. Một ellipsoid với ba trục khác nhau có đúng bốn điểm rốn (@exr:gmap-ellipsoid-umbilics), và @fig:gmap-lines-curvature trong mục tiếp theo cho thấy chúng. Các mảnh mở liên thông của mặt phẳng và mặt cầu là những mặt liên thông duy nhất không có điểm nào khác.

::: theorem thm:gmap-umbilical (Mặt gồm toàn điểm rốn)
Nếu mọi điểm của một mặt chính quy liên thông $S$ đều là điểm rốn, thì $S$ nằm trong một mặt phẳng hoặc trong một mặt cầu.
:::

Chứng minh là @exr:gmap-umbilical-proof. Trong một bản đồ, $\mathbf{N}_u = -k\,\mathbf{x}_u$ và $\mathbf{N}_v = -k\,\mathbf{x}_v$, và sự bằng nhau của các đạo hàm riêng hỗn hợp buộc $k$ phải là hằng số. Nếu $k = 0$, pháp tuyến không đổi và bản đồ nằm trong một mặt phẳng. Nếu $k \ne 0$, điểm $\mathbf{x} + \mathbf{N}/k$ không đổi, và bản đồ nằm trên một mặt cầu có tâm tại điểm đó. Tính liên thông chuyển kết luận từ một bản đồ sang toàn bộ $S$.

::: check chk:gmap-principal
1. Tại một điểm với $k_1 = 3$ và $k_2 = 1$, tìm độ cong pháp tuyến theo phương lập với $\mathbf{e}_1$ góc $60^\circ$, và các phương mà tại đó $k_n = 2$.
2. Chứng minh rằng một điểm mà tại đó các thiết diện pháp tuyến theo ba phương, không có hai phương nào trùng nhau hay ngược nhau, có cùng độ cong có dấu, là một điểm rốn.
:::
