---
title: Tiêu chuẩn dãy
source: content/N1-calculus/05-continuity/02-cont-sequential.md
source_hash: "f74402ce"
translator: agent
reviewed_by: ""
---

Trở lại hàm $H$ của @ex:cont-no-limit, với $H(x) = 0$ khi $x < 0$ và $H(x) = 1$ khi $x \ge 0$. Đi về 0 theo dãy $x_n = -1/n$: các giá trị $H(x_n)$ là $0, 0, 0, \dots$, có giới hạn 0. Đi về 0 theo dãy $y_n = 1/n$: các giá trị là $1, 1, 1, \dots$, có giới hạn 1. Hai đường đi đến cùng một điểm cho hai giới hạn khác nhau, và đó là một chứng minh ngắn rằng $H$ không có giới hạn tại 0.

Ý tưởng này đúng trong trường hợp tổng quát. Giới hạn của hàm số là một khẳng định về mọi điểm gần $a$ cùng một lúc. Giới hạn của dãy là một khẳng định về một đường đi đến $a$. Hàm có giới hạn $L$ đúng khi mọi đường đi đều cho $L$.

::: theorem thm:sequential-criterion (Tiêu chuẩn dãy)
Cho $f : D \to \mathbb{R}$, và cho $a$ như trong @def:function-limit. Khi đó $\lim_{x \to a} f(x) = L$ khi và chỉ khi $f(x_n) \to L$ với mọi dãy $(x_n)$ các điểm của $D$ mà $x_n \ne a$ với mọi $n$ và $x_n \to a$.
:::

::: proof
Trước hết giả sử $\lim_{x \to a} f(x) = L$, và cho $(x_n)$ là một dãy trong $D$ với $x_n \ne a$ và $x_n \to a$. Cho $\varepsilon > 0$. Giới hạn của $f$ cho một $\delta > 0$ sao cho $|f(x) - L| < \varepsilon$ khi $x \in D$ và $0 < |x - a| < \delta$. Vì $x_n \to a$ nên có một $N$ sao cho $|x_n - a| < \delta$ với $n \ge N$, và $x_n \ne a$ cho $0 < |x_n - a|$. Vậy $|f(x_n) - L| < \varepsilon$ với $n \ge N$, và $f(x_n) \to L$.

Với chiều ngược lại, ta chứng minh mệnh đề phản đảo. Giả sử $f(x)$ không dần tới $L$ khi $x \to a$. Khi đó định nghĩa không đúng với một $\varepsilon > 0$ nào đó: với $\varepsilon$ này, không có $\delta$ nào thỏa mãn. Nói riêng, $\delta = 1/n$ không thỏa mãn, với mỗi $n \ge 1$. Vậy có một điểm $x_n \in D$ với
$$ 0 < |x_n - a| < \frac1n \quad\text{và}\quad |f(x_n) - L| \ge \varepsilon . $$
Dãy $(x_n)$ nằm trong $D$, có $x_n \ne a$, và dần tới $a$ theo định lý kẹp (@thm:squeeze). Nhưng $f(x_n)$ luôn cách $L$ ít nhất $\varepsilon$, nên $f(x_n)$ không dần tới $L$.
:::

::: lean thm:sequential-criterion
:::

Nửa đầu của chứng minh là một phép kiểm tra trực tiếp. Nửa sau cần một $x_n$ cho mỗi $n$, và nó chọn một điểm từ mỗi tập trong vô hạn tập khác rỗng; đó là tiên đề chọn đếm được ở Chương 10 của F1. Định lý có hai ứng dụng, mỗi ứng dụng dùng một chiều.

::: corollary cor:cont-no-limit-test (Một cách kiểm tra giới hạn không tồn tại)
Nếu có hai dãy $(x_n)$ và $(y_n)$ trong $D$, với mọi số hạng khác $a$ và cả hai đều dần tới $a$, sao cho $f(x_n)$ và $f(y_n)$ hội tụ về hai giới hạn khác nhau, thì $\lim_{x \to a} f(x)$ không tồn tại. Kết luận cũng đúng nếu có một dãy như vậy mà $f(x_n)$ không hội tụ.
:::

::: proof
Nếu $\lim_{x \to a} f(x) = L$ thì @thm:sequential-criterion cho $f(x_n) \to L$ và $f(y_n) \to L$, mà giới hạn của dãy là duy nhất (@thm:limit-unique).
:::

::: lean cor:cont-no-limit-test
:::

::: example ex:cont-sequential-no-limit (Các hàm không có giới hạn)
1. Cho $g(x) = 1/x$ với $x \ne 0$. Dãy $x_n = 1/n$ dần tới 0, và $g(x_n) = n$ không hội tụ. Vậy $g$ không có giới hạn tại 0.
2. Hàm Dirichlet là $D(x) = 1$ với $x$ hữu tỉ và $D(x) = 0$ với $x$ vô tỉ. Cho $a$ là một số bất kỳ. Theo tính trù mật của các số hữu tỉ (@thm:reals-rationals-dense), có một số hữu tỉ $x_n$ với $a < x_n < a + 1/n$. Tương tự, có một số vô tỉ $y_n$ với $a < y_n < a + 1/n$: lấy một số hữu tỉ $q \ne 0$ với $a/\sqrt2 < q < (a + 1/n)/\sqrt2$, và đặt $y_n = q\sqrt2$; số này vô tỉ vì $\sqrt2$ vô tỉ. Khi đó $D(x_n) = 1$ và $D(y_n) = 0$ với mọi $n$, nên $D$ không có giới hạn tại điểm nào.
3. (Dùng $\sin$; Chương 16 định nghĩa hàm này.) Cho $s(x) = \sin(1/x)$ với $x \ne 0$. Theo dãy $x_n = 1/(2\pi n + \pi/2)$, các giá trị là $\sin(2\pi n + \pi/2) = 1$, còn theo dãy $y_n = 1/(2\pi n)$, chúng bằng $0$. Vậy $s$ không có giới hạn tại 0. @fig:cont-failures (c) vẽ đồ thị của hàm này.
:::

Chiều còn lại chuyển các định lý về dãy thành các định lý về hàm số. Mỗi kết quả về giới hạn của dãy ở Chương 2 cho một kết quả về giới hạn của hàm số, với cùng một chứng minh cho tất cả. Lấy một dãy $x_n \to a$, áp dụng kết quả về dãy cho $f(x_n)$, rồi dùng @thm:sequential-criterion. Mục sau làm điều này cho tổng, tích và thương.

::: remark rem:cont-sequential-variants (Các loại giới hạn khác)
Cùng chứng minh đó cho một tiêu chuẩn dãy cho các giới hạn khác của @sec:cont-function-limits. Với giới hạn bên phải, dùng các dãy có $x_n > a$. Với giới hạn tại vô cùng, dùng các dãy có $x_n \to \infty$; ở nửa sau của chứng minh, chọn $x_n > n$ thay cho $|x_n - a| < 1/n$. Với $\lim_{x \to a} f(x) = \infty$, kết luận trở thành $f(x_n) \to \infty$ (@def:tends-to-infinity).
:::

::: pitfall pit:cont-one-sequence
Một dãy không đủ để chứng minh một giới hạn. Theo dãy $x_n = 1/n$, hàm Dirichlet có $D(x_n) = 1$ với mọi $n$, nên $D(x_n) \to 1$, nhưng $D$ không có giới hạn tại 0. Tiêu chuẩn đòi hỏi mọi dãy dần tới $a$. Một máy tính tính $f$ tại $a + 10^{-k}$ với $k = 1, 2, 3, \dots$ chỉ thử một dãy, nên bảng số của nó là bằng chứng cho một giới hạn, nhưng không bao giờ là một chứng minh.
:::

::: check chk:cont-sequential
1. Dùng hai dãy để chỉ ra rằng $\lim_{x \to 0} \dfrac{|x|}{x}$ không tồn tại.
2. Hàm $f(x) = x^2$ có giới hạn 9 tại 3. @thm:sequential-criterion nói gì về $f(3 + (-1)^n/n)$?
3. Trong chứng minh chiều ngược lại, vì sao phải có $x_n \ne a$? Điều đó dùng phần nào của @def:function-limit?
:::
