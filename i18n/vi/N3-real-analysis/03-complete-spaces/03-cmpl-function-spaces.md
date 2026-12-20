---
title: Các không gian hàm là đầy đủ
source: content/N3-real-analysis/03-complete-spaces/03-cmpl-function-spaces.md
source_hash: "9197e9ef"
translator: agent
reviewed_by: ""
---

Chứng minh cho $\mathbb{R}^m$ tìm giới hạn theo từng tọa độ một rồi dùng cực đại của hữu hạn chỉ số $N_k$. Với một hàm trên một tập vô hạn, hay một dãy có vô hạn số hạng, có vô hạn tọa độ, và cực đại của vô hạn chỉ số không nhất thiết tồn tại. Lập luận dưới đây tránh điều đó. Nó cố định $N$ trước, từ tính chất Cauchy, và cho chỉ số còn lại dần tới vô cùng trong một bất đẳng thức.

::: theorem thm:cmpl-bounded-functions (Không gian các hàm bị chặn là đầy đủ)
Với mỗi tập $X$, không gian $B(X)$ các hàm bị chặn $X \to \mathbb{R}$ với khoảng cách đều $d_\infty$ là đầy đủ.
:::

::: proof
Cho $(f_n)$ là một dãy Cauchy của $B(X)$. Với mỗi $x \in X$ ta có $|f_n(x) - f_m(x)| \le d_\infty(f_n, f_m)$, nên $(f_n(x))$ là một dãy Cauchy các số thực. Theo tiêu chuẩn Cauchy, nó có một giới hạn, mà ta gọi là $f(x)$. Điều này xác định một hàm $f \colon X \to \mathbb{R}$, và ta chứng minh rằng nó nằm trong $B(X)$ và $f_n \to f$.

Cho $\varepsilon > 0$, và chọn $N$ với $d_\infty(f_n, f_m) < \varepsilon$ với $m, n \ge N$. Cố định $n \ge N$ và $x \in X$. Với mỗi $m \ge N$,
$$ |f_n(x) - f_m(x)| < \varepsilon . $$
Cho $m \to \infty$. Vế trái dần tới $|f_n(x) - f(x)|$, nên $|f_n(x) - f(x)| \le \varepsilon$. Điều này đúng với mỗi $x$ với cùng một $N$. Lấy $n = N$ ta được $|f(x)| \le |f_N(x)| + \varepsilon$, nên $f$ bị chặn và nằm trong $B(X)$. Lấy cận trên đúng theo $x$ ta được $d_\infty(f_n, f) \le \varepsilon$ với mỗi $n \ge N$. Vậy $f_n \to f$ trong $B(X)$.
:::

::: lean thm:cmpl-bounded-functions
:::

Giới hạn $f$ trong chứng minh là giới hạn từng điểm của các $f_n$, và sự hội tụ là đều, như trong tiêu chuẩn Cauchy cho hội tụ đều của N1 (@prop:uniform-cauchy). @fig:cmpl-uniform-limit cho thấy dải có nửa bề rộng $\varepsilon$ quanh $f_N$ chứa mọi số hạng về sau và giới hạn.

::: figure fig:cmpl-uniform-limit {fig=n3-cmpl-uniform-limit width=0.8}
Các tổng riêng $f_n(x) = \sum_{k=1}^n \sin(kx)/k^2$ trên $[0, 2\pi]$ tạo thành một dãy Cauchy đối với khoảng cách đều. Dải có nửa bề rộng $\varepsilon = \tfrac13$ quanh $f_3$ được tô màu. Các tổng về sau $f_6$ và $f_{40}$ nằm trong dải đó, và giới hạn cũng vậy, vì $\sum_{k > 3} 1/k^2 < \tfrac13$.
:::

Hai không gian của Chương 1 là các trường hợp riêng. Không gian $\ell^\infty$ các dãy bị chặn là $B(\mathbb{N})$, nên nó đầy đủ. Không gian $C[a, b]$ các hàm liên tục với khoảng cách đều là một tập con của $B([a, b])$, vì một hàm liên tục trên $[a, b]$ thì bị chặn.

::: corollary cor:cmpl-continuous-functions (Không gian $C[a, b]$ là đầy đủ)
Không gian $C[a, b]$ với khoảng cách đều $d_\infty$ là đầy đủ.
:::

::: proof
Một giới hạn trong $B([a, b])$ của các hàm liên tục là một giới hạn đều, nên nó liên tục theo @thm:uniform-limit-continuous. Vậy $C[a, b]$ là một tập đóng của $B([a, b])$ theo @thm:mtop-closed-sequential, và nó đầy đủ theo @thm:cmpl-closed-subspace.
:::

::: lean cor:cmpl-continuous-functions
:::

Cùng ý tưởng cố định $N$ và cho chỉ số còn lại dần tới vô cùng áp dụng được cho tổng các bình phương trong $\ell^2$, xét từng tổng riêng một.

::: proposition prop:cmpl-l2-complete (Không gian $\ell^2$ là đầy đủ)
Không gian $\ell^2$ các dãy bình phương khả tổng với mêtric $d_2$ là đầy đủ.
:::

::: proof
Cho $(x^{(n)})$ là một dãy Cauchy của $\ell^2$, và viết $x^{(n)}_k$ cho số hạng thứ $k$ của $x^{(n)}$. Vì $|x^{(n)}_k - x^{(m)}_k| \le d_2(x^{(n)}, x^{(m)})$, mỗi dãy $(x^{(n)}_k)_n$ là một dãy Cauchy các số thực, với một giới hạn $y_k$. Đặt $y = (y_k)$.

Cho $\varepsilon > 0$, và chọn $N$ với $d_2(x^{(n)}, x^{(m)}) < \varepsilon$ với $m, n \ge N$. Cố định $n \ge N$ và một số $K$. Với $m \ge N$,
$$ \sum_{k=1}^K \big( x^{(n)}_k - x^{(m)}_k \big)^2 \le d_2\big(x^{(n)}, x^{(m)}\big)^2 < \varepsilon^2 . $$
Cho $m \to \infty$ trong tổng hữu hạn này: $\sum_{k=1}^K (x^{(n)}_k - y_k)^2 \le \varepsilon^2$. Cận này đúng với mỗi $K$, nên chuỗi $\sum_k (x^{(n)}_k - y_k)^2$ hội tụ với tổng không quá $\varepsilon^2$. Vậy dãy $x^{(n)} - y$ nằm trong $\ell^2$. Vì $(a - b)^2 \le 2a^2 + 2b^2$ với $a$ và $b$ thực, hiệu của hai dãy thuộc $\ell^2$ nằm trong $\ell^2$. Vậy $y = x^{(n)} - (x^{(n)} - y)$ nằm trong $\ell^2$. Cuối cùng $d_2(x^{(n)}, y) \le \varepsilon$ với mỗi $n \ge N$, nên $x^{(n)} \to y$.
:::

::: lean prop:cmpl-l2-complete
:::

Cùng chứng minh đó với tổng các giá trị tuyệt đối cho thấy $\ell^1$ là đầy đủ (@exr:cmpl-l1-complete).

## Một không gian hàm không đầy đủ

Không gian $C[0, 1]$ mang một mêtric thứ hai từ Chương 1, khoảng cách $L^1$ $d_1(f, g) = \int_0^1 |f - g|$ của @prop:ms-l1-distance. Với mêtric này, không gian không đầy đủ. Lý do là một bước nhảy có thể được xấp xỉ về diện tích bởi các hàm liên tục.

::: proposition prop:cmpl-l1-incomplete (Khoảng cách $L^1$ không đầy đủ)
Không gian $C[0, 1]$ với khoảng cách $L^1$ $d_1$ không đầy đủ.
:::

::: proof
Với $n \ge 2$, cho $f_n$ là hàm dốc bằng $0$ trên $[0, \tfrac12]$, tăng tuyến tính từ $0$ đến $1$ trên $[\tfrac12, \tfrac12 + \tfrac1n]$ và bằng $1$ trên $[\tfrac12 + \tfrac1n, 1]$, như trong @fig:cmpl-tent-l1. Với $m > n$, đồ thị của $f_n$ và $f_m$ chỉ khác nhau phía trên $[\tfrac12, \tfrac12 + \tfrac1n]$, và miền nằm giữa chúng là một tam giác có chiều cao $1$ và đáy $\tfrac1n - \tfrac1m$. Vậy
$$ d_1(f_n, f_m) = \tfrac12 \big( \tfrac1n - \tfrac1m \big) < \tfrac{1}{2n} , $$
và $(f_n)$ là một dãy Cauchy.

Giả sử $f_n \to f$ với một hàm liên tục $f$ nào đó. Ta dùng sự kiện sau hai lần: nếu $g \ge 0$ liên tục trên một khoảng $[c, e]$ và $\int_c^e g = 0$, thì $g = 0$ trên đó. Thật vậy, nếu $g(t) > 0$ tại một điểm nào đó, thì $g > g(t)/2$ trên một khoảng nhỏ quanh $t$, và tích phân là dương. Mỗi $f_n$ bằng $0$ trên $[0, \tfrac12]$, nên $\int_0^{1/2} |f| \le d_1(f_n, f) \to 0$, và $f = 0$ trên $[0, \tfrac12]$. Với mỗi $\delta > 0$ và mỗi $n > 1/\delta$, hàm $f_n$ bằng $1$ trên $[\tfrac12 + \delta, 1]$. Vậy $\int_{1/2 + \delta}^1 |1 - f| \le d_1(f_n, f) \to 0$, và $f = 1$ trên $[\tfrac12 + \delta, 1]$. Điều này đúng với mỗi $\delta > 0$, nên $f = 1$ trên $(\tfrac12, 1]$. Khi đó $f(\tfrac12) = 0$ trong khi $f(x) = 1$ với $x > \tfrac12$, và $f$ không liên tục tại $\tfrac12$. Mâu thuẫn này cho thấy $(f_n)$ không có giới hạn trong $C[0, 1]$.
:::

::: figure fig:cmpl-tent-l1 {fig=n3-cmpl-tent-l1 width=0.5}
Các hàm dốc $f_2$, $f_4$ và $f_{16}$ của @prop:cmpl-l1-incomplete. Chúng bằng $0$ cho tới $x = \tfrac12$ rồi tăng lên $1$, ngày càng nhanh. Diện tích giữa hai hàm bất kỳ trong chúng là một tam giác mảnh, nên chúng tạo thành một dãy Cauchy đối với khoảng cách $L^1$. Về diện tích, chúng dồn về hàm bậc thang vẽ nét đứt, là hàm không liên tục.
:::

Cũng các hàm dốc đó không phải là một dãy Cauchy đối với khoảng cách đều, vì $d_\infty(f_n, f_{2n}) = \tfrac12$ với mỗi $n$. Vậy hai mêtric trên $C[0, 1]$ khác nhau về các dãy Cauchy của chúng, giống như mêtric arctan và mêtric thông thường trên $\mathbb{R}$. Hàm bậc thang nằm ngoài $C[0, 1]$, và nhiều giới hạn khác của các dãy Cauchy đối với $d_1$ cũng vậy. Chương 13 dựng một không gian các hàm khả tích trong đó các dãy này có giới hạn, một dạng đầu tiên của không gian $L^1$.

::: check chk:cmpl-function-spaces
1. Cho $x^{(n)} = (1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$. $(x^{(n)})$ có phải là một dãy Cauchy của $\ell^2$ không? Tìm giới hạn của nó.
2. Cho $f_n(x) = x^n$ trên $[0, 1]$. Tính $d_1(f_n, 0)$ và $d_\infty(f_n, 0)$. $(f_n)$ có phải là một dãy Cauchy đối với $d_1$ không? Đối với $d_\infty$ thì sao?
3. Cho $X$ là một tập có một điểm. Không gian $B(X)$ là gì?
:::
