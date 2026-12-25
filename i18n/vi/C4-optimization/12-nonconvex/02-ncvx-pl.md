---
title: "Bất đẳng thức Polyak-Łojasiewicz"
source: content/C4-optimization/12-nonconvex/02-ncvx-pl.md
source_hash: "76e070ee"
translator: agent
reviewed_by: ""
---

Tốc độ tuyến tính của Chương 6 chỉ dùng tính lồi mạnh qua một bất đẳng thức, @eq:cvxf-pl. Mục này lấy chính bất đẳng thức đó làm giả thiết. Nó đúng với một số hàm không lồi.

## Bất đẳng thức

::: definition def:ncvx-pl (Bất đẳng thức Polyak-Łojasiewicz)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi và bị chặn dưới, với $f_{\inf} = \inf f$, và cho $\mu > 0$. Hàm $f$ thỏa **bất đẳng thức Polyak-Łojasiewicz** với hằng số $\mu$ nếu
$$ \frac12 \lVert \nabla f(x) \rVert^2 \ge \mu \big( f(x) - f_{\inf} \big) \qquad \text{for all } x . $$ {#eq:ncvx-pl}
:::

::: lean def:ncvx-pl
:::

Ta cũng gọi nó là bất đẳng thức PL. Đặc biệt, mọi điểm tới hạn đều là điểm cực tiểu toàn cục: nếu $\nabla f(x) = 0$, thì $f(x) = f_{\inf}$. Các điểm cực tiểu không nhất thiết duy nhất, và $f$ không nhất thiết lồi.

::: proposition prop:ncvx-strongly-convex-pl (Các hàm lồi mạnh)
Một hàm khả vi lồi mạnh với hằng số $\mu$ (@def:cvxf-strongly-convex) thỏa bất đẳng thức PL với hằng số $\mu$.
:::

::: proof
Đây là @eq:cvxf-pl. Với $x$ cố định, vế phải của @eq:cvxf-strong-lower là một hàm bậc hai của $y$, nhỏ nhất tại $y = x - \nabla f(x)/\mu$, với giá trị $f(x) - \lVert \nabla f(x) \rVert^2/(2\mu)$. Vậy $f(y)$ không nhỏ hơn giá trị này với mọi $y$, và $f_{\inf}$ cũng vậy.
:::

::: lean prop:ncvx-strongly-convex-pl
:::

## Một hàm không lồi

::: proposition prop:ncvx-pl-example (Một hàm không lồi thỏa bất đẳng thức PL) {lean="none: cận PL cho hàm này cần một ước lượng cẩn thận các số hạng lượng giác, điều dài trong Lean"}
Hàm $f(x) = x^2 + 3 \sin^2 x$ trên $\mathbb{R}$ là L-trơn với $L = 8$ và không lồi. Nó thỏa bất đẳng thức PL với hằng số $\mu = \frac{1}{32}$.
:::

Ở đây $f'(x) = 2x + 3 \sin 2x$ và $f''(x) = 2 + 6 \cos 2x$. Vậy $-4 \le f'' \le 8$, do đó $\lvert f'' \rvert \le 8$ và $f'$ là 8-Lipschitz theo định lý giá trị trung bình, nên $L = 8$. Vì $f''(\pi/2) = -4$, hàm $f$ không lồi. Cận dưới đúng là $f(0) = 0$. Kế hoạch chứng minh bất đẳng thức PL gồm hai cận, và @exr:ncvx-pl-example yêu cầu các chi tiết.

1. Vì $\lvert \sin x \rvert \le \lvert x \rvert$, ta có $f(x) \le 4x^2$.
2. Đạo hàm thỏa $\lvert f'(x) \rvert \ge \lvert x \rvert/2$. Kiểm tra điều này trên ba khoảng: $\lvert x \rvert \le \pi/2$, nơi $\sin 2x$ cùng dấu với $x$; $\pi/2 \le \lvert x \rvert \le 2$, nơi $\lvert f'(x) \rvert \ge 3\pi - 4\lvert x \rvert$; và $\lvert x \rvert \ge 2$, nơi $\lvert f'(x) \rvert \ge 2 \lvert x \rvert - 3$.

Gộp lại, $\frac12 f'(x)^2 \ge x^2/8 \ge f(x)/32$.

Hằng số $\frac{1}{32}$ an toàn nhưng nhỏ. @fig:ncvx-pl vẽ tỉ số $f'(x)^2/(2f(x))$, mà giá trị nhỏ nhất của nó là hằng số tốt nhất. Giá trị đó xấp xỉ $0.1755$, tại $x = \pm 2.2017$, chính là giá trị mà @exr:gdes-pl-nonconvex đã tìm bằng tính toán số.

::: figure fig:ncvx-pl {fig=c4-ncvx-pl width=1}
Một hàm không lồi thỏa bất đẳng thức PL. (a) Đồ thị của $f(x) = x^2 + 3 \sin^2 x$ trên $[-4, 4]$. Hàm $f''(x) = 2 + 6 \cos 2x$ âm gần $\pm \pi/2$, nơi đồ thị cong xuống, nhưng $0$ là điểm tới hạn duy nhất. (b) Tỉ số $f'(x)^2/(2f(x))$ trên trục lôgarit. Nó dần tới $8$ tại $0$ và có giá trị nhỏ nhất $0.1755$ tại $x = \pm 2.2017$. Bất đẳng thức PL với hằng số $\mu$ đúng khi và chỉ khi tỉ số này luôn ở trên $\mu$. Đường nét đứt là hằng số $\frac{1}{32}$ của @prop:ncvx-pl-example.
:::

## Tốc độ tuyến tính

::: theorem thm:ncvx-pl-linear (Tốc độ tuyến tính dưới bất đẳng thức PL)
Cho $f$ là L-trơn và thỏa bất đẳng thức PL với hằng số $\mu$. Phương pháp hạ gradient với bước $t = 1/L$ thỏa
$$ f(x_k) - f_{\inf} \le \Big( 1 - \frac{\mu}{L} \Big)^k \big( f(x_0) - f_{\inf} \big) . $$ {#eq:ncvx-pl-linear}
Các điểm lặp hội tụ tới một điểm cực tiểu toàn cục $\bar x$ của $f$, và $\lVert x_k - \bar x \rVert \le C q^k$ với $q = \sqrt{1 - \mu/L}$ và một hằng số $C$.
:::

::: lean thm:ncvx-pl-linear
:::

Kế hoạch chứng minh như sau. @exr:ncvx-pl-linear-proof yêu cầu các chi tiết và hằng số $C$.

1. Theo @eq:cvxf-sufficient-decrease, $f(x_{k+1}) \le f(x_k) - \frac{1}{2L} \lVert \nabla f(x_k) \rVert^2$. Bất đẳng thức PL chặn số hạng cuối bởi $-\frac{\mu}{L} (f(x_k) - f_{\inf})$. Trừ $f_{\inf}$ để được thừa số $1 - \mu/L$ cho một bước.
2. Độ dài của một bước là $\lVert x_{k+1} - x_k \rVert = \lVert \nabla f(x_k) \rVert / L$. Theo cùng cận giảm đó, nó không vượt quá $\sqrt{2(f(x_k) - f_{\inf})/L}$, và theo phần 1 lượng này không vượt quá một hằng số nhân với $q^k$.
3. Các độ dài bị chặn bởi các số hạng của một chuỗi hình học hội tụ, nên $(x_k)$ là một dãy Cauchy. Giới hạn $\bar x$ của nó có $f(\bar x) = f_{\inf}$ theo tính liên tục, và phần đuôi của chuỗi chặn $\lVert x_k - \bar x \rVert$.

Bước 1 là chứng minh của @thm:gdes-strong-rate với @eq:cvxf-pl thay cho tính lồi mạnh, như Polyak đã nhận xét năm 1963 [@polyak1963]. Bước 3 là mới, vì các điểm cực tiểu có thể lập thành một tập, và giới hạn phụ thuộc vào điểm xuất phát.

## Bình phương tối thiểu không có hạng đầy đủ

Bất đẳng thức PL đúng cho bài toán bình phương tối thiểu với ma trận có hạng bất kỳ, trong khi tính lồi mạnh cần hạng cột đầy đủ (@prop:gdes-least-squares-constants).

::: proposition prop:ncvx-least-squares-pl (Bình phương tối thiểu thỏa bất đẳng thức PL) {lean="none: các hằng số cần giá trị kỳ dị của ma trận, mà Mathlib không liên hệ với tính trơn hay bất đẳng thức PL"}
Cho $A$ là một ma trận khác không cỡ $m \times n$ có hạng $r$ với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_r > 0$, cho $b \in \mathbb{R}^m$, và cho $f(x) = \frac12 \lVert Ax - b \rVert^2$. Khi đó $f$ là L-trơn với $L = \sigma_1^2$, và nó thỏa bất đẳng thức PL với hằng số $\mu = \sigma_r^2$. Phương pháp hạ gradient với bước $1/\sigma_1^2$ có tốc độ @eq:ncvx-pl-linear với $\mu/L = (\sigma_r/\sigma_1)^2$.
:::

::: proof
Giá trị của $L$ là @prop:gdes-least-squares-constants. Cho $x^*$ là một điểm cực tiểu, và cho $r^* = Ax^* - b$ là phần dư của nó, nên $A^{\mathsf T} r^* = 0$ theo hệ phương trình chuẩn. Với mọi $x$ đặt $u = A(x - x^*)$. Khi đó $Ax - b = u + r^*$ và $\langle u, r^* \rangle = \langle x - x^*, A^{\mathsf T} r^* \rangle = 0$, nên
$$ f(x) - f(x^*) = \frac12 \lVert u + r^* \rVert^2 - \frac12 \lVert r^* \rVert^2 = \frac12 \lVert u \rVert^2 , \qquad \nabla f(x) = A^{\mathsf T}(u + r^*) = A^{\mathsf T} u . $$
Viết [[svd|phân tích giá trị kỳ dị]] dưới dạng $A = \sum_{i \le r} \sigma_i u_i v_i^{\mathsf T}$. Vectơ $u$ nằm trong ảnh của $A$, được sinh bởi $u_1, \dots, u_r$, nên $u = \sum_{i \le r} c_i u_i$ và $A^{\mathsf T} u = \sum_{i \le r} \sigma_i c_i v_i$. Do đó $\lVert A^{\mathsf T} u \rVert^2 = \sum_i \sigma_i^2 c_i^2 \ge \sigma_r^2 \lVert u \rVert^2$, và
$$ \frac12 \lVert \nabla f(x) \rVert^2 \ge \frac{\sigma_r^2}{2} \lVert u \rVert^2 = \sigma_r^2 \big( f(x) - f(x^*) \big) . $$
Tốc độ suy ra từ @thm:ncvx-pl-linear.
:::

Khi $r < n$, các điểm cực tiểu lập thành một tập afin có số chiều $n - r$, và $f$ phẳng dọc theo tập đó, nên $f$ không lồi mạnh. Mỗi bước dịch chuyển $x$ một vectơ nằm trong ảnh của $A^{\mathsf T}$, nên giới hạn là điểm cực tiểu gần $x_0$ nhất. Xuất phát từ $x_0 = 0$, điểm đó là $A^+ b$, với [[pseudoinverse|giả nghịch đảo]] $A^+$, như @sec:gdes-least-squares đã tìm ra từ phân tích giá trị kỳ dị.

## Bất đẳng thức Łojasiewicz

Bất đẳng thức PL không đúng với $f(x) = x^4$: tỉ số $f'(x)^2/(2f(x)) = 8x^2$ dần tới $0$ tại điểm cực tiểu. Tuy vậy $f'(x) = 4x^3$ vẫn gắn với giá trị của hàm: $\lvert f(x) \rvert^{3/4} = \lvert x \rvert^3 = \frac14 \lvert f'(x) \rvert$. S. Łojasiewicz chứng minh năm 1963 rằng một liên hệ kiểu này đúng gần mọi điểm tới hạn $\bar x$ của một [[analytic-function|hàm giải tích]] thực [@lojasiewicz1963]. Tồn tại một số mũ $\theta \in [\frac12, 1)$, một hằng số $C > 0$ và một lân cận $U$ của $\bar x$ sao cho
$$ \lvert f(x) - f(\bar x) \rvert^{\theta} \le C \lVert \nabla f(x) \rVert \qquad \text{for all } x \in U . $$ {#eq:ncvx-lojasiewicz}
Bất đẳng thức PL là trường hợp $\theta = \frac12$ với $U = \mathbb{R}^n$. Với $x^4$ số mũ là $\theta = \frac34$.

K. Kurdyka mở rộng bất đẳng thức này năm 1998 cho các hàm định nghĩa được trong một cấu trúc o-minimal, trong đó có các hàm nửa đại số, tức các hàm có đồ thị được xác định bởi hữu hạn phương trình và bất phương trình đa thức [@kurdyka1998]. Dạng của ông thay lũy thừa bằng một hàm lõm $\psi$ với $\psi(0) = 0$ và $\psi' > 0$, và đòi hỏi $\lVert \nabla (\psi \circ (f - f(\bar x)))(x) \rVert \ge 1$ gần $\bar x$ tại những nơi $f(x) > f(\bar x)$. Đây là **bất đẳng thức Kurdyka-Łojasiewicz**, còn gọi là bất đẳng thức KL. Với $\psi(s) = C s^{1 - \theta}/(1 - \theta)$ nó chính là @eq:ncvx-lojasiewicz.

Bất đẳng thức này là công cụ thông thường để chứng minh rằng các điểm lặp hội tụ tới một điểm. Absil, Mahony và Andrews chứng minh năm 2005 rằng nếu $f$ là L-trơn và giải tích thực và các điểm lặp của phương pháp hạ gradient với bước $t \in (0, 2/L)$ có một điểm giới hạn, thì chúng hội tụ tới điểm đó [@absil2005]. Chứng minh chặn độ dài của đường đi bằng @eq:ncvx-lojasiewicz, như bước 2 ở trên đã làm. Hàm hình cái mũ của họ trong @sec:ncvx-stationary trơn nhưng không giải tích.

::: check chk:ncvx-pl
Cho $f(x) = \frac12 (x_1 + x_2 - 2)^2$ trên $\mathbb{R}^2$. Tìm các điểm cực tiểu của nó và chỉ ra rằng nó không lồi mạnh. Tìm $L$ và hằng số PL từ @prop:ncvx-least-squares-pl. Chạy một bước của phương pháp hạ gradient với $t = 1/L$ từ $x_0 = (3, 0)$. Nó đi tới đâu, và đó có phải là điểm gần $x_0$ nhất của đường thẳng gồm các điểm cực tiểu không?
:::
