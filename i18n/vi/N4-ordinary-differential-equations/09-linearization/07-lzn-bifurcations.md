---
title: "Rẽ nhánh của các điểm cân bằng"
source: content/N4-ordinary-differential-equations/09-linearization/07-lzn-bifurcations.md
source_hash: "ce141a23"
translator: agent
reviewed_by: ""
---

Chương 1 đã nghiên cứu các phương trình $x' = f(x, r)$ với một tham số $r$, và tìm các giá trị của $r$ mà tại đó đường pha thay đổi (@def:foe-bifurcation). Trong mặt phẳng cũng nảy sinh các câu hỏi như vậy, và tuyến tính hóa chỉ ra chỗ cần tìm. Mục này chứng tỏ rằng không có gì xảy ra ở gần một điểm cân bằng hyperbolic. Sau đó nó mô tả hai cách đơn giản nhất để một điểm cân bằng mất tính hyperbolic: một trị riêng đi qua $0$, hoặc một cặp trị riêng phức cắt trục ảo.

## Điểm cân bằng hyperbolic được duy trì

Cho $\mathbf{f}(\mathbf{x}, \mu)$ thuộc lớp $C^1$ theo $(\mathbf{x}, \mu)$, và cho $\mathbf{p}_0$ là một điểm cân bằng hyperbolic của $\mathbf{x}' = \mathbf{f}(\mathbf{x}, \mu_0)$. Khi đó $0$ không phải là trị riêng của $D_{\mathbf{x}} \mathbf{f}(\mathbf{p}_0, \mu_0)$, nên ma trận này khả nghịch. Theo @thm:implicit-function, có các lân cận của $\mu_0$ và $\mathbf{p}_0$ và một ánh xạ $C^1$ $\mu \mapsto \mathbf{p}(\mu)$ với $\mathbf{p}(\mu_0) = \mathbf{p}_0$, sao cho $\mathbf{p}(\mu)$ là điểm cân bằng duy nhất gần $\mathbf{p}_0$ với $\mu$ gần $\mu_0$. Các trị riêng của $D_{\mathbf{x}} \mathbf{f}(\mathbf{p}(\mu), \mu)$ là các nghiệm của một đa thức đặc trưng có các hệ số phụ thuộc liên tục vào $\mu$, nên chúng di chuyển liên tục. Với $\mu$ gần $\mu_0$ không trị riêng nào chạm tới trục ảo, và số trị riêng ở mỗi phía không đổi. Hai dòng tuyến tính hyperbolic có cùng số chiều của $E^s$ và $E^u$ là liên hợp tô pô [@teschl2012, Section 9.3]. Vậy theo @thm:lzn-hartman-grobman, chân dung pha gần $\mathbf{p}(\mu)$ không đổi loại khi $\mu$ thay đổi ở gần $\mu_0$.

Do đó một thay đổi trong chân dung pha địa phương tại một điểm cân bằng chỉ có thể xảy ra tại một giá trị tham số mà ở đó điểm cân bằng không hyperbolic. Trong mặt phẳng, điều này nghĩa là ma trận Jacobi có trị riêng $0$, hoặc một cặp $\pm i\omega$ với $\omega > 0$.

## Rẽ nhánh yên-nút

Hệ
$$ x' = r - x^2 , \qquad y' = -y $$ {#eq:lzn-saddle-node}
gồm phương trình yên-nút của @prop:foe-saddle-node và một $y$ độc lập tắt dần. Với $r < 0$ nó không có điểm cân bằng nào. Với $r > 0$ nó có hai điểm cân bằng $(\pm \sqrt r, 0)$, với các ma trận Jacobi
$$ \begin{pmatrix} -2\sqrt r & 0 \\ 0 & -1 \end{pmatrix} \quad \text{tại } (\sqrt r, 0) , \qquad \begin{pmatrix} 2\sqrt r & 0 \\ 0 & -1 \end{pmatrix} \quad \text{tại } (-\sqrt r, 0) . $$
Vậy $(\sqrt r, 0)$ là một điểm nút ổn định và $(-\sqrt r, 0)$ là một điểm yên ngựa. Khi $r$ giảm về $0$, chúng tiến lại gần nhau và nhập lại tại $r = 0$ thành một điểm cân bằng duy nhất $\mathbf{0}$, có ma trận Jacobi $\operatorname{diag}(0, -1)$ với trị riêng $0$. Với $r < 0$ cả hai đều đã biến mất. Đây là một rẽ nhánh yên-nút trong mặt phẳng: một điểm nút và một điểm yên ngựa ra đời cùng nhau, và tên gọi của trường hợp một chiều bây giờ mô tả hai điểm cân bằng. Điều tương tự xảy ra với nhiều hệ mà ở đó một trị riêng thực đi qua $0$.

## Rẽ nhánh Hopf

Khi một cặp trị riêng phức cắt trục ảo, điểm cân bằng vẫn tồn tại, theo định lý hàm ẩn, nhưng chuyển từ một điểm tiêu ổn định thành một điểm tiêu không ổn định. Một thứ khác phải xuất hiện: các nghiệm bây giờ rời điểm cân bằng vẫn bị các số hạng bậc ba giữ ở gần nó. Ví dụ mẫu là
$$ x' = \mu x - y - x(x^2 + y^2) , \qquad y' = x + \mu y - y(x^2 + y^2) . $$ {#eq:lzn-hopf-example}
Tại $\mathbf{0}$ ma trận Jacobi là $\begin{pmatrix} \mu & -1 \\ 1 & \mu \end{pmatrix}$, với các trị riêng $\mu \pm i$. Như trong chứng minh của @prop:lzn-center-fails, các tọa độ cực thỏa mãn
$$ r' = \mu r - r^3 , \qquad \theta' = 1 . $$
Với $\mu \le 0$, $r' < 0$ với mọi $r > 0$, và mọi nghiệm xoắn ốc vào $\mathbf{0}$; với $\mu = 0$ chúng làm vậy một cách chậm chạp, như trong @prop:lzn-center-fails với $\varepsilon = -1$. Với $\mu > 0$ phương trình $r' = r(\mu - r^2)$ có điểm cân bằng $r = \sqrt\mu$, và theo @thm:foe-phase-line mọi nghiệm với $r_0 > 0$ dần tới nó. Vậy đường tròn bán kính $\sqrt\mu$ là một quỹ đạo tuần hoàn với chu kỳ $2\pi$, và mọi nghiệm khác $\mathbf{0}$ xoắn ốc vào nó, từ bên trong và từ bên ngoài (@fig:lzn-hopf).

::: figure fig:lzn-hopf {fig=n4-lzn-hopf width=1.0}
Hệ @eq:lzn-hopf-example với $\mu = -0.2$, $0$ và $0.2$. Với $\mu = -0.2$ gốc tọa độ là một điểm tiêu ổn định, và nghiệm xoắn ốc vào nhanh. Với $\mu = 0$ tuyến tính hóa là một tâm, và nghiệm vẫn xoắn ốc vào, một cách chậm chạp. Với $\mu = 0.2$ gốc tọa độ là một điểm tiêu không ổn định, và các nghiệm từ bên trong và bên ngoài tiến tới quỹ đạo tuần hoàn bán kính $\sqrt{0.2}$ (màu nhấn).
:::

**Rẽ nhánh Hopf** là sự ra đời này của một quỹ đạo tuần hoàn từ một điểm cân bằng, khi một cặp trị riêng phức cắt trục ảo. Định lý nói rằng ví dụ trên là điển hình.

::: theorem thm:lzn-hopf (Định lý rẽ nhánh Hopf)
Cho $\mathbf{f}(\mathbf{x}, \mu)$ là một ánh xạ $C^\infty$ từ $\mathbb{R}^2 \times \mathbb{R}$ vào $\mathbb{R}^2$ với $\mathbf{f}(\mathbf{0}, \mu) = \mathbf{0}$ với mọi $\mu$. Giả sử $D_{\mathbf{x}} \mathbf{f}(\mathbf{0}, \mu)$ có các trị riêng $\alpha(\mu) \pm i\omega(\mu)$ với $\alpha(0) = 0$, $\omega(0) \ne 0$ và $\alpha'(0) > 0$. Sau một phép đổi tọa độ trơn ở gần $\mathbf{0}$, hệ có dạng cực
$$ r' = \alpha(\mu) r + a(\mu) r^3 + O(r^4) , \qquad \theta' = \omega(\mu) + O(r) , $$
với một $a(\mu)$ liên tục. Số $a = a(0)$ được xác định bởi các đạo hàm cấp $2$ và $3$ của $\mathbf{f}(\cdot, 0)$ tại $\mathbf{0}$. Giả sử $a \ne 0$. Nếu $a < 0$, thì với $\mu > 0$ nhỏ có đúng một quỹ đạo tuần hoàn gần $\mathbf{0}$; nó hút các nghiệm ở gần, và bán kính của nó là $\sqrt{\alpha'(0) \mu / |a|}$ tới bậc chính. Với $\mu \le 0$ nhỏ thì không có quỹ đạo nào như vậy. Nếu $a > 0$, điều tương tự đúng với $\mu < 0$ thay cho $\mu > 0$, và quỹ đạo tuần hoàn đẩy.
:::

Chứng minh đưa hệ về dạng cực bằng một dãy các phép đổi tọa độ đa thức rồi so sánh $r'$ với $\alpha r + a r^3$, như trong ví dụ. Chứng minh có trong [@marsden1976], cùng với bản dịch bài báo năm 1942 của Hopf. Với @eq:lzn-hopf-example, $\alpha(\mu) = \mu$, $\omega = 1$ và $a = -1$, và bán kính đúng bằng $\sqrt\mu$. Trường hợp $a < 0$ được gọi là trên tới hạn. Trong trường hợp dưới tới hạn $a > 0$, chẳng hạn $r' = \mu r + r^3$, một quỹ đạo tuần hoàn đẩy bán kính $\sqrt{-\mu}$ bao quanh điểm tiêu ổn định với $\mu < 0$. Nó co lại về điểm cân bằng khi $\mu \to 0$, và với $\mu > 0$ các nghiệm ở gần rời hẳn khỏi lân cận (@exr:lzn-hopf-polar). Các quỹ đạo tuần hoàn hút hoặc đẩy các quỹ đạo lân cận là chủ đề của Chương 12.

::: check chk:lzn-bifurcations
1. Với những $r$ nào thì $x' = r + x^2$, $y' = -y$ có điểm cân bằng, và thuộc loại nào?
2. Với @eq:lzn-hopf-example với $\mu = 0.25$, bán kính và chu kỳ của quỹ đạo tuần hoàn là bao nhiêu?
3. Vì sao không quỹ đạo tuần hoàn nào có thể xuất hiện gần một điểm tiêu ổn định có các trị riêng luôn nằm ngoài trục ảo khi $\mu$ thay đổi?
:::
