---
title: "Bài tập"
source: content/C4-optimization/12-nonconvex/exercises.md
source_hash: "4cec2837"
translator: agent
reviewed_by: ""
---

::: exercise exr:ncvx-quartic-critical {level=1}
Tìm các điểm tới hạn của $f(x) = x^4 - 2x^2$ và loại của chúng, cùng với các giá trị của $f$ và $f''$ tại đó. Điểm nào trong số đó là điểm cực tiểu toàn cục? Sau đó làm tương tự với $g(x) = 3x^4 - 4x^3$, và chứng minh rằng $g$ có một điểm tới hạn với $g'' = 0$ mà không phải cực tiểu cũng không phải cực đại.
:::

::: exercise exr:ncvx-saddle-critical {level=1}
Cho $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ như trong @eq:ncvx-saddle.

1. Tìm các điểm tới hạn của $f$ và ma trận Hesse tại mỗi điểm. Chứng minh rằng $f \ge -\frac14$.
2. Tìm tập các điểm tại đó ma trận Hesse không nửa xác định dương.
3. So sánh $f$ tại trung điểm của hai điểm cực tiểu với $f$ tại các điểm cực tiểu, và kết luận rằng $f$ không lồi.
:::

::: exercise exr:ncvx-pl-not-convex {level=1}
Cho $f(x) = x^2 + 3 \sin^2 x$.

1. Tìm tập các $x$ với $f''(x) < 0$.
2. Chứng minh rằng $0$ là điểm cực tiểu duy nhất của $f$.
3. Chứng minh rằng dưới bất đẳng thức PL, mọi điểm tới hạn đều là điểm cực tiểu toàn cục. Suy ra $x^4 - 2x^2$ không thỏa mãn bất đẳng thức PL với bất kỳ $\mu > 0$ nào.
:::

::: exercise exr:ncvx-strongly-convex-pl {level=2}
Chứng minh @prop:ncvx-strongly-convex-pl từ @eq:cvxf-strong-lower: lấy cực tiểu của vế phải theo $y$. Sau đó cho $f$ là L-trơn, không là hằng, và thỏa mãn bất đẳng thức PL với hằng số $\mu$. Dùng @eq:cvxf-sufficient-decrease để chứng minh rằng $\mu \le L$. Nêu hai hàm thỏa mãn bất đẳng thức PL mà không lồi mạnh.
:::

::: exercise exr:ncvx-pl-example {level=2}
Hoàn thành chứng minh của @prop:ncvx-pl-example cho $f(x) = x^2 + 3 \sin^2 x$. Chứng minh rằng $f(x) \le 4x^2$, và rằng $\lvert f'(x) \rvert \ge \lvert x \rvert/2$ trên mỗi khoảng trong ba khoảng của kế hoạch chứng minh. Suy ra bất đẳng thức PL với $\mu = \frac{1}{32}$.
:::

::: exercise exr:ncvx-rayleigh-critical {level=2}
Cho $A$ là một ma trận đối xứng cỡ $n \times n$ và $R(x) = x^{\mathsf T} A x$ trên mặt cầu đơn vị.

1. Từ định nghĩa trong phần lý thuyết, chứng minh rằng $x$ là một điểm tới hạn của $R$ trên mặt cầu khi và chỉ khi $Ax = \lambda x$ với một số $\lambda$ nào đó, và khi đó $\lambda = R(x)$. So sánh với điều kiện của @thm:kkt-licq cho ràng buộc $x^{\mathsf T} x = 1$ tại một điểm cực tiểu.
2. Cho $A$ có các hàng $(2, 1)$ và $(1, 2)$. Đặt $x = (\cos \theta, \sin \theta)$, và viết $R$ thành một hàm của $\theta$. Tìm các điểm tới hạn của hàm này và loại của chúng, rồi so sánh với các vectơ riêng của $A$.
:::

::: exercise exr:ncvx-factorization {level=2}
Cho $f(u, v) = (uv - 1)^2$ trên $\mathbb{R}^2$.

1. Tìm mọi điểm tới hạn của $f$, và chứng minh rằng mọi điểm cực tiểu địa phương đều là điểm cực tiểu toàn cục.
2. Tìm ma trận Hesse tại một điểm của hypebol $uv = 1$. Vì sao nó suy biến?
3. Chứng minh rằng phương pháp hạ gradient với bước $t$ biến đường thẳng $u = -v$ vào chính nó. Với những bước nào thì phương pháp hội tụ về gốc tọa độ từ $(s, -s)$?
4. Chứng minh rằng $f(cu, v/c) = f(u, v)$ với $c \ne 0$. Điều này cho ma trận $G$ nào trong phần lý thuyết?
:::

::: exercise exr:ncvx-piyavskii-hand {level=2}
Chạy @alg:ncvx-piyavskii bằng tay trên $f(x) = \lvert x - 0.3 \rvert$ trên $[0, 1]$ với $\varepsilon = 10^{-4}$.

1. Với $L = 1$, chứng minh rằng điểm thứ ba là $0.3$ và rằng phương pháp dừng sau ba lần tính giá trị.
2. Với $L = 2$, tìm hai điểm tiếp theo, cùng với giá trị tốt nhất và giá trị nhỏ nhất của răng cưa sau bốn lần tính giá trị này. Khi hai khoảng có cùng giá trị nhỏ nhất, hãy chọn khoảng bên trái.
:::

::: exercise exr:ncvx-branch-bound-hand {level=2}
Giải bài toán quy hoạch nguyên
$$ \text{maximize} \quad 3x_1 + 2x_2 \quad \text{subject to} \quad 2x_1 + 2x_2 \le 9 , \quad 3x_1 + x_2 \le 9 , \quad x_1, x_2 \ge 0 \text{ integers} $$
bằng @alg:ncvx-branch-bound. Giải mỗi bài toán nới lỏng bằng tay từ các đỉnh của nó, duyệt cây theo chiều sâu với nút con $x_j \le \lfloor x_j \rfloor$ trước, và vẽ cây cùng với kết cục của mỗi nút. So sánh nghiệm tối ưu với nghiệm làm tròn của bài toán nới lỏng ở gốc.
:::

::: exercise exr:ncvx-gd-stationary-proof {level=3}
Chứng minh @thm:ncvx-gd-stationary. Sau đó chứng minh rằng các điểm lặp thỏa mãn $\sum_{j \ge 0} \lVert \nabla f(x_j) \rVert^2 < \infty$, nên $\nabla f(x_k) \to 0$ với mọi bước $t \in (0, 2/L)$.
:::

::: exercise exr:ncvx-pl-linear-proof {level=3}
Chứng minh @thm:ncvx-pl-linear, và chứng minh rằng có thể lấy $C = \sqrt{2(f(x_0) - f_{\inf})/L} / (1 - q)$.
:::

::: exercise exr:ncvx-rayleigh-landscape-proof {level=3}
Chứng minh @thm:ncvx-rayleigh-landscape. Chứng minh thêm rằng $\pm v_i$ là một điểm cực đại địa phương của $R$ trên mặt cầu chỉ khi $i = 1$, và là một điểm cực tiểu địa phương chỉ khi $i = n$.
:::

::: exercise exr:ncvx-piyavskii-count-proof {level=3}
Chứng minh @prop:ncvx-piyavskii-count. Với phần 2, hãy viết tường minh hàm bướu giữa hai điểm kề nhau, và chứng minh rằng nó là L-Lipschitz.
:::

::: exercise exr:ncvx-lojasiewicz {level=4 source=lojasiewicz1963}
S. Łojasiewicz đã chứng minh @eq:ncvx-lojasiewicz cho các hàm giải tích thực [@lojasiewicz1963]. Ba trường hợp một biến cho thấy số mũ đo điều gì.

1. Cho $p$ là một đa thức với $p(0) = p'(0) = 0$ và không đồng nhất bằng không, và cho $m \ge 2$ là cấp của không điểm của nó tại $0$. Chứng minh rằng @eq:ncvx-lojasiewicz đúng gần $0$ với $\theta = 1 - 1/m$.
2. Cho $f(x) = e^{-1/x^2}$ với $x \ne 0$ và $f(0) = 0$. Hàm này trơn nhưng không giải tích. Chứng minh rằng @eq:ncvx-lojasiewicz không đúng gần $0$ với bất kỳ $\theta \in [\frac12, 1)$ nào.
3. Chạy phương pháp hạ gradient với bước $t$ trên $f(x) = x^4$ từ $x_0 > 0$ với $8t x_0^2 \le 1$. Chứng minh rằng $x_0^{-2} + 8tk \le x_k^{-2} \le x_0^{-2} + 24tk$, nên $x_k$ có bậc $k^{-1/2}$. Điều này liên hệ thế nào với số mũ $\theta = \frac34$?
:::

::: exercise exr:ncvx-murty-kabadi {level=4 source=murty1987}
K. G. Murty và S. N. Kabadi đã chứng minh @thm:ncvx-local-min-hard bằng một phép quy dẫn từ bài toán tổng tập con [@murty1987].

1. Chứng minh rằng $D$ là đồng dương khi và chỉ khi giá trị nhỏ nhất của $x^{\mathsf T} D x$ trên đơn hình $\{ x \ge 0 : x_1 + \dots + x_n = 1 \}$ ít nhất là $0$.
2. Chứng minh rằng một ma trận đối xứng cỡ $2 \times 2$ với các phần tử $a$, $b$ và $c$ trong các hàng $(a, b)$ và $(b, c)$ là đồng dương khi và chỉ khi $a \ge 0$, $c \ge 0$ và $b \ge -\sqrt{ac}$.
3. Nếu $D$ có các phần tử nguyên và không đồng dương, chứng minh rằng có một $x \ge 0$ với các thành phần hữu tỉ và $x^{\mathsf T} D x < 0$. Vì sao điều này làm cho câu hỏi "$D$ có phải là không đồng dương không?" dễ kiểm tra một khi đã cho $x$? Murty và Kabadi chứng minh điều gì về việc quyết định xem một $x$ như vậy có tồn tại hay không?
:::

::: exercise exr:ncvx-random-starts-compute {level=2 compute=true}
Chạy phương pháp hạ gradient trên @eq:ncvx-saddle từ $1000$ điểm xuất phát ngẫu nhiên trong $[-2, 2]^2$, với hạt giống $12$, cho các bước $t = \frac14$ và $t = \frac12$. Đếm số điểm xuất phát kết thúc tại $(0, 1)$, tại $(0, -1)$, và ở phía bên kia của đường thẳng $y = 0$ so với điểm xuất phát của chúng. Tìm số trung bình và số lớn nhất các điểm lặp nằm trong khoảng cách $\frac12$ tới điểm yên ngựa. Giải thích các số đếm này bằng ánh xạ $\varphi$ của một bước theo $y$. Một bước $t > 1/L$ trên hình vuông có phá vỡ kết luận của @thm:ncvx-saddle-measure-zero ở đây không?
:::

::: exercise exr:ncvx-piyavskii-compute {level=2 compute=true}
Chạy thuật toán Piyavskii trên $f(x) = \cos(20 \pi x) + (x - 0.62)^2$ trên $[0, 1]$ với $\varepsilon = 10^{-4}$, đầu tiên với $L = 65$ và sau đó với $L = 130$. So sánh số lần tính giá trị của hai lần chạy với nhau và với cận của @prop:ncvx-piyavskii-count. Vì sao một $L$ lớn hơn tốn nhiều lần tính giá trị hơn, dù cả hai giá trị đều là hằng số Lipschitz hợp lệ?
:::

::: exercise exr:ncvx-lean-cubic {level=2 lean=true}
Hàm $x^3$ có một điểm tới hạn tại $0$ mà không phải là điểm cực tiểu địa phương. Hãy chứng minh điều này trong Lean: `simp` tính đạo hàm, và với phần thứ hai, lấy điểm $-\varepsilon/2$ trong quả cầu cho bởi `Metric.eventually_nhds_iff`.
```lean
import Mathlib
theorem ncvx_cube_critical :
    deriv (fun x : ℝ => x ^ 3) 0 = 0 ∧ ¬ IsLocalMin (fun x : ℝ => x ^ 3) 0 := by
  sorry
```
:::

::: lean exr:ncvx-lean-cubic
:::
