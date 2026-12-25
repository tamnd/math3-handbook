---
title: "Làm tròn các mẫu"
source: content/C6-signal-processing/02-sampling/06-smpl-quantization.md
source_hash: "419790ea"
translator: agent
reviewed_by: ""
---

Máy tính lưu một mẫu bằng hữu hạn bit. Với $16$ bit có $2^{16} = 65536$ giá trị, và mỗi mẫu được làm tròn về một trong các giá trị đó. Mục này đo sai số, rồi thay đổi tính chất của nó.

## Đường bậc thang

::: definition def:smpl-quantizer (Bộ lượng tử hóa đều)
Cho $\Delta > 0$. **Bộ lượng tử hóa đều** với bước $\Delta$ là hàm $Q(x) = \Delta \lfloor \frac x\Delta + \frac12 \rfloor$, đưa $x$ đến bội gần nhất của $\Delta$. **Sai số lượng tử hóa** của $x$ là $Q(x) - x$. Một bộ lượng tử hóa $B$ bit có $2^B$ giá trị, nên nó phủ một dải có độ dài $2^B \Delta$.
:::

::: lean def:smpl-quantizer
:::

Theo định nghĩa của phần nguyên, $-\frac\Delta2 < Q(x) - x \le \frac\Delta2$. Một giá trị nằm chính giữa hai bội liền nhau được làm tròn lên. Ta luôn giả sử rằng đầu vào nằm trong dải của $2^B$ giá trị. @fig:smpl-quantizer cho thấy đường bậc thang và sai số.

::: figure fig:smpl-quantizer {fig=c6-smpl-quantizer width=0.9}
(a) Bộ lượng tử hóa đều. Đường mảnh là $y = x$. (b) Sai số $Q(x) - x$ của nó, một đường răng cưa giữa $-\frac\Delta2$ và $\frac\Delta2$.
:::

Khi đầu vào đi qua nhiều bước, sai số chạy dọc theo các răng cưa. Vì vậy người ta coi nó như một số ngẫu nhiên có phân phối đều trên một khoảng có độ dài $\Delta$. Đây là một mô hình chứ không phải một định lý. [[variance|Phương sai]] của số ngẫu nhiên đó là $\frac{\Delta^2}{12}$.

::: proposition prop:smpl-quantization-snr (Sáu đêxiben cho mỗi bit)
Cho đầu vào là một sin có biên độ $2^{B-1} \Delta$, một nửa dải của một bộ lượng tử hóa $B$ bit. Giả sử sai số có trung bình bình phương như của một số ngẫu nhiên phân phối đều trên $(-\frac\Delta2, \frac\Delta2]$. Khi đó tỉ số giữa trung bình bình phương của sin và của sai số là $\frac32 \cdot 4^B$. Theo đêxiben, tỉ số này là
$$ 10 \log_{10}\Big( \frac32 \cdot 4^B \Big) = 6.02\, B + 1.76 , $$ {#eq:smpl-snr}
trong đó hai con số được làm tròn đến hai chữ số thập phân.
:::

::: proof
Trung bình bình phương của một sin có biên độ $A$ là $\frac{A^2}{2}$, ở đây là $\frac{4^{B-1} \Delta^2}{2} = \frac{4^B \Delta^2}{8}$. Trung bình bình phương của sai số là $\frac1\Delta \int_{-\Delta/2}^{\Delta/2} e^2 \, de = \frac{\Delta^2}{12}$. Thương của chúng là $\frac{12}{8} \cdot 4^B$. Cuối cùng, $10 \log_{10} 4 = 6.0206$ và $10 \log_{10} \frac32 = 1.7609$.
:::

::: lean prop:smpl-quantization-snr
:::

Tỉ số trong @eq:smpl-snr là tỉ số tín hiệu trên nhiễu. Thêm một bit thì bước giảm một nửa và tỉ số tăng $6.02$ dB. Với $16$ bit, tỉ số là $98.09$ dB. Với $8$ bit, nó là $49.93$ dB, còn chương trình của chúng tôi đo được $50.02$ dB.

::: example ex:smpl-quiet-tone (Một âm nhỏ)
Cho $\Delta = 1$, và cho đầu vào là $0.4 \sin(2\pi \nu t)$. Mọi giá trị sau khi làm tròn đều bằng $0$. Âm đã biến mất, và sai số chính là âm đó với dấu trừ, tức là chẳng ngẫu nhiên chút nào. Một âm to hơn, $0.75 \sin(2\pi \nu t)$, trở thành một danh sách gồm các giá trị $-1$, $0$ và $1$. Phổ của nó có những âm mới tại $3\nu$, $5\nu$ và tại nhiều tần số đã gập (@fig:smpl-dither). Âm mới mạnh nhất chỉ thấp hơn âm đã làm tròn khoảng $12$ dB.
:::

## Nhiễu có ích

Cách sửa thật bất ngờ: hãy cộng thêm nhiễu trước khi làm tròn.

::: definition def:smpl-dither (Nhiễu rung)
Cho $D$ là một số ngẫu nhiên có phân phối đều trên $[-\frac\Delta2, \frac\Delta2)$ và độc lập với đầu vào $X$. Bộ lượng tử hóa có trừ **nhiễu rung** (dither) cho đầu ra $Y = Q(X + D) - D$.
:::

::: lean def:smpl-dither
:::

Trong thực hành, $D$ đến từ một bộ sinh số ngẫu nhiên, và bên nhận chạy cùng bộ sinh đó với cùng hạt giống.

::: theorem thm:smpl-dither (Nhiễu rung làm cho sai số độc lập) {lean="none: the independence of the error and the input needs a computation with the law of a sum of independent variables and the uniform law modulo the step, which Mathlib does not give as a short proof"}
Cho $X$ là một biến ngẫu nhiên thực bất kỳ, và cho $D$ và $Y$ như trong @def:smpl-dither. Khi đó sai số $Y - X$ có phân phối đều trên $(-\frac\Delta2, \frac\Delta2]$ và độc lập với $X$.

Điều tương tự đúng cho một danh sách đầu vào có phân phối đồng thời bất kỳ, nếu mỗi đầu vào có nhiễu rung riêng, và các nhiễu rung độc lập với nhau và độc lập với cả danh sách. Khi đó các sai số có phân phối đều, độc lập với nhau và độc lập với cả danh sách.
:::

::: proof
Cho $\psi(u) = Q(u) - u$. Khi đó $Y - X = Q(X + D) - (X + D) = \psi(X + D)$. Hàm $\psi$ có chu kỳ $\Delta$, và $\psi(u) = -u$ khi $-\frac\Delta2 \le u < \frac\Delta2$.

Cố định một số $x$ và một hàm Borel bị chặn $h$. Khi $D$ chạy khắp khoảng của nó, $u = x + D$ chạy khắp một chu kỳ của $\psi$. Vậy trung bình của $h(\psi(x + D))$ là $c(h) = \frac1\Delta \int_{-\Delta/2}^{\Delta/2} h(-u) \, du$. Đây là trung bình của $h$ theo phân phối đều trên $(-\frac\Delta2, \frac\Delta2]$, và nó không chứa $x$.

Bây giờ cho $k$ là một hàm Borel bị chặn khác. Vì $X$ và $D$ độc lập, trước hết ta có thể lấy trung bình theo $D$ với $X = x$ cố định (@thm:fub-fubini). Ta được $\mathbb{E}[k(X)\, h(\psi(X + D))] = \mathbb{E}[k(X)]\, c(h)$. Khi $k$ và $h$ là các hàm chỉ thị, đẳng thức này nói rằng sai số có phân phối đều và [[independent-random-variables|độc lập]] với $X$.

Với một danh sách, cố định mọi đầu vào. Khi đó các sai số $\psi(x_j + D_j)$ là các hàm của những số độc lập khác nhau, nên trung bình của một tích $h_1 \cdots h_m$ các hàm của chúng là $c(h_1) \cdots c(h_m)$, dù các $x_j$ là gì. Phần còn lại giống như trên.
:::

Các sai số của mọi mẫu là [[white-noise|nhiễu trắng]] với phương sai $\frac{\Delta^2}{12}$ (@def:ltis-white-noise), và điều này không còn là một mô hình nữa.

::: figure fig:smpl-dither {fig=c6-smpl-dither width=0.95}
Phổ của $0.75 \sin(2\pi \nu t)$ sau khi làm tròn với bước $1$, cho $1000$ mẫu và $\nu = 0.051 F$. (a) Khi không có nhiễu rung, sai số là một tập các âm mới (các vạch đen). (b) Với nhiễu rung được trừ đi, sai số là một nền phẳng. Các mức được tính so với âm đầu vào. Trong (b), chúng là trung bình của $200$ lần chạy.
:::

::: example ex:smpl-dithered-tone (Trở lại âm nhỏ)
Lấy đầu vào $0.4 \sin(2\pi \nu t)$ của @ex:smpl-quiet-tone, lần này có nhiễu rung. Một giá trị đã làm tròn $Q(X + D)$ vẫn là $-1$, $0$ hoặc $1$, nhưng bây giờ $1$ xuất hiện nhiều hơn ở gần đỉnh sóng. Với đầu vào $0.4$, tổng $0.4 + D$ ít nhất bằng $\frac12$ khi $D \ge 0.1$, và điều này có xác suất $0.4$. Vậy trung bình của các giá trị đã làm tròn là $0.4$. Âm vẫn còn đó, dưới một lớp nhiễu.
:::

::: pitfall pit:smpl-no-subtract
Nếu không trừ nhiễu rung đi thì đầu ra là $Q(X + D)$, và @thm:smpl-dither không mô tả nó. Trung bình vẫn đúng, nhưng phương sai của $Q(X + D)$ phụ thuộc vào đầu vào (@exr:smpl-constant-input).
:::

::: check chk:smpl-quantization
1. Một bộ chuyển đổi có dải từ $-1$ đến $1$ vôn và có $12$ bit. Bước và sai số làm tròn lớn nhất là bao nhiêu?
2. Đầu vào luôn là $0.3\, \Delta$. Sai số khi không có nhiễu rung là gì, và phân phối của sai số khi có trừ nhiễu rung là gì?
:::
