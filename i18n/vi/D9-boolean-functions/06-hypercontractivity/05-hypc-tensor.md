---
title: "Từ một bit đến n bit"
source: content/D9-boolean-functions/06-hypercontractivity/05-hypc-tensor.md
source_hash: "10c8f5c7"
translator: agent
reviewed_by: ""
---

Trên hai bit, một tích $f(x_1, x_2) = f_1(x_1) f_2(x_2)$ là trường hợp dễ. Theo @prop:nstb-noise-operator, $T_\rho f = (T_\rho f_1)(T_\rho f_2)$, và chuẩn của một tích các hàm của các tọa độ khác nhau bằng tích các chuẩn. Vậy $\lVert T_\rho f \rVert_q = \lVert T_\rho f_1 \rVert_q \lVert T_\rho f_2 \rVert_q \le \lVert f_1 \rVert_p \lVert f_2 \rVert_p = \lVert f \rVert_p$ theo bất đẳng thức hai điểm. Phần lớn các hàm không phải là tích. Bước đi từ một bit đến $n$ bit cần một bất đẳng thức cho mọi hàm trên một tích, và đó là bất đẳng thức Minkowski cho một trung bình của các hàm.

Cho $\Omega_1$ và $\Omega_2$ là các tập hữu hạn có độ đo xác suất, và trang bị cho $\Omega_1 \times \Omega_2$ độ đo tích. Cho $T_1$ và $T_2$ là các toán tử tuyến tính trên các hàm thực trên $\Omega_1$ và trên $\Omega_2$. Với một hàm $F$ trên $\Omega_1 \times \Omega_2$, toán tử $T_1 \otimes T_2$ trước hết áp dụng $T_2$ cho $y \mapsto F(x, y)$ với mỗi $x$, rồi áp dụng $T_1$ cho kết quả, xem như một hàm của $x$, với mỗi $y$. Trên hình lập phương, $\Omega_1 = \{-1, 1\}^{n-1}$, $\Omega_2 = \{-1, 1\}$, và $T_1$, $T_2$ là các toán tử nhiễu. @fig:hypc-induction vẽ hai bước này.

::: figure fig:hypc-induction {fig=d9-hypc-induction width=0.8}
Một hàm trên $\Omega_1 \times \Omega_2$ viết thành một bảng, với $\Omega_1 = \{-1, 1\}^2$ theo chiều ngang và $\Omega_2 = \{-1, 1\}$ theo chiều dọc. Toán tử $T_2$ tác động trong mỗi cột, với $x$ cố định. Sau đó $T_1$ tác động trong mỗi hàng, với $y$ cố định. Chứng minh của @prop:hypc-tensor chặn các hàng bằng giả thiết về $T_1$ và chặn các cột bằng giả thiết về $T_2$, và bất đẳng thức Minkowski nối hai cận đó với nhau.
:::

::: proposition prop:hypc-tensor (Tích tensor của các toán tử siêu co) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $1 \le p \le q < \infty$. Giả sử $\lVert T_1 u \rVert_q \le \lVert u \rVert_p$ với mọi hàm thực $u$ trên $\Omega_1$, và $\lVert T_2 v \rVert_q \le \lVert v \rVert_p$ với mọi hàm thực $v$ trên $\Omega_2$. Khi đó $\lVert (T_1 \otimes T_2) F \rVert_q \le \lVert F \rVert_p$ với mọi hàm thực $F$ trên $\Omega_1 \times \Omega_2$.
:::

::: proof
Cho $G(x, \cdot) = T_2 F(x, \cdot)$ với mỗi $x \in \Omega_1$, khi đó $(T_1 \otimes T_2) F (\cdot, y) = T_1 G(\cdot, y)$. Viết $\mathbb{E}_x$ và $\mathbb{E}_y$ cho các trung bình trên $\Omega_1$ và trên $\Omega_2$. Giả thiết về $T_1$, với mỗi $y$ cố định, cho
$$ \lVert (T_1 \otimes T_2) F \rVert_q^q = \mathbb{E}_y \, \lVert T_1 G(\cdot, y) \rVert_q^q \le \mathbb{E}_y \Big( \mathbb{E}_x \lvert G(x, y) \rvert^p \Big)^{q/p} . $$
Đặt $r = q/p \ge 1$ và $H_x(y) = \lvert G(x, y) \rvert^p$. Vế phải là $\lVert \mathbb{E}_x H_x \rVert_r^r$, với chuẩn theo $y$. Trung bình $\mathbb{E}_x H_x$ là một tổng hữu hạn $\sum_x \mu_1(x) H_x$ với các trọng số $\mu_1(x) \ge 0$. Theo bất đẳng thức Minkowski (@thm:lsp-minkowski) cho mỗi tổng của hai hàm, bằng quy nạp theo số các số hạng, và theo $\lVert c H \rVert_r = c \lVert H \rVert_r$ với $c \ge 0$,
$$ \begin{aligned} \lVert \mathbb{E}_x H_x \rVert_r &\le \mathbb{E}_x \lVert H_x \rVert_r = \mathbb{E}_x \Big( \mathbb{E}_y \lvert G(x, y) \rvert^q \Big)^{p/q} \\ &= \mathbb{E}_x \lVert T_2 F(x, \cdot) \rVert_q^p \le \mathbb{E}_x \lVert F(x, \cdot) \rVert_p^p = \lVert F \rVert_p^p , \end{aligned} $$
trong đó bất đẳng thức cuối cùng là giả thiết về $T_2$ với mỗi $x$ cố định. Nâng hai đầu lên lũy thừa $r$: $\lVert (T_1 \otimes T_2) F \rVert_q^q \le \lVert F \rVert_p^{pr} = \lVert F \rVert_p^q$.
:::

Chứng minh dùng $q \ge p$ ở một chỗ: bất đẳng thức Minkowski cần số mũ $r = q/p$ ít nhất bằng $1$. Ở đó, nó nói rằng chuẩn của một trung bình không vượt quá trung bình của các chuẩn. Với $r < 1$, bất đẳng thức đổi chiều, và chứng minh không còn đúng.

::: theorem thm:hypc-main (Bất đẳng thức siêu co) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $f, g : \{-1, 1\}^n \to \mathbb{R}$.

1. Nếu $1 < p \le q < \infty$ và $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$ thì $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$.
2. Nếu $0 \le \rho \le 1$, $r, s > 0$ và $\rho^2 \le r s$, và $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$, thì $\mathbb{E}[f(x) g(y)] \le \lVert f \rVert_{1+r} \, \lVert g \rVert_{1+s}$.
:::

Đây là **bất đẳng thức siêu co**. Với $p = q$, nó nói rằng $T_\rho$ không làm tăng một chuẩn nào. Với $p < q$, miền của $\rho$ là chính xác, theo phần 2 của @thm:hypc-two-point với $n = 1$. Với $-1 \le \rho < 0$, phần 1 đúng khi $\lvert \rho \rvert \le \sqrt{(p - 1)/(q - 1)}$, vì $T_\rho f(x) = T_{\lvert \rho \rvert} f(-x)$ theo @prop:nstb-noise-operator và ánh xạ $x \mapsto -x$ giữ nguyên mọi chuẩn.

::: proof
1. Trên một bit và với $p < q$, đây là @thm:hypc-two-point. Trên một bit và với $p = q$, hàm $\varphi(t) = \lVert a + t b x \rVert_q$ lồi và chẵn. Vậy nó không giảm trên $[0, \infty)$, như trong Bước 1 của chứng minh đó, và $\lVert T_\rho f \rVert_q = \varphi(\rho) \le \varphi(1) = \lVert f \rVert_q$. Bây giờ dùng quy nạp theo $n$. Với $n = 0$, $T_\rho f = f$. Với $n \ge 1$, $T_\rho$ trên $n$ bit là $T_1 \otimes T_2$ với $T_1 = T_\rho$ trên $\{-1, 1\}^{n-1}$ và $T_2 = T_\rho$ trên bit cuối cùng. Cả hai toán tử đều tuyến tính. Trên một đặc trưng $\chi_S$, tích $T_1 \otimes T_2$ trước hết nhân với $\rho$ nếu $n \in S$, rồi nhân với $\rho^{\lvert S \setminus \{n\} \rvert}$, tổng cộng là nhân với $\rho^{\lvert S \rvert}$. Khẳng định cho $n - 1$ bit và cho một bit, cùng với @prop:hypc-tensor, cho khẳng định với $n$ bit.
2. Nếu $r s > 1$, hạ $r$ xuống $r_0 = 1/s$. Khi đó $\rho^2 \le 1 = r_0 s$, và $\lVert f \rVert_{1 + r_0} \le \lVert f \rVert_{1+r}$ theo @prop:lsp-inclusions. Vậy ta có thể giả sử $r s \le 1$. Đặt $p = 1 + r$ và $q = 1 + 1/s$, với số mũ liên hợp $q' = 1 + s$. Khi đó $p \le q$ và $(p - 1)/(q - 1) = r s \ge \rho^2$. Theo @prop:nstb-stability, $\mathbb{E}[f(x) g(y)] = \mathbb{E}[g \cdot T_\rho f]$, nên bất đẳng thức Hölder và phần 1 cho
$$ \mathbb{E}[f(x) g(y)] \le \lVert g \rVert_{q'} \, \lVert T_\rho f \rVert_q \le \lVert g \rVert_{1+s} \, \lVert f \rVert_{1+r} . $$
:::

Phần 2 đối xứng theo $f$ và $g$, và theo hai số mũ. Với $r = s = \rho$, nó có dạng $\mathbb{E}[f(x) g(y)] \le \lVert f \rVert_{1+\rho} \lVert g \rVert_{1+\rho}$. Với các hàm chỉ thị của các tập, điều này chặn xác suất để $x$ nằm trong một tập và bản sao có nhiễu của nó nằm trong một tập khác (@exr:hypc-two-sets).

::: example ex:hypc-three-norms (Ba chuẩn của một hàm)
Cho $f = \prod_{i=1}^3 (1 + x_i)$ trên $\{-1, 1\}^3$, tức là hàm $8 \cdot 1_{\{(1, 1, 1)\}}$. Khi đó $T_\rho f = \prod_i (1 + \rho x_i)$, và mỗi chuẩn là một tích của ba thừa số bằng nhau. Với $p = 2$, $q = 4$ và $\rho = 1/\sqrt{3}$, các thừa số là $\lVert 1 + x \rVert_2 = \sqrt{2} \approx 1.414$ và $\lVert 1 + x/\sqrt{3} \rVert_4 \approx 1.328$, từ @sec:hypc-two-point. Vậy $\lVert T_\rho f \rVert_4 \approx 2.343$ và $\lVert f \rVert_2 = 2^{3/2} \approx 2.828$.
:::

::: check chk:hypc-tensor

1. Chứng minh của @prop:hypc-tensor dùng $q \ge p$ ở đâu?
2. Trên hai bit, áp dụng toán tử nhiễu của bit cuối cùng rồi toán tử nhiễu của bit đầu tiên cho $\chi_{\{1, 2\}}$, và so sánh với $T_\rho \chi_{\{1, 2\}}$.
3. Trong phần 2 của @thm:hypc-main, lấy $f = g = 1$. Tại sao cả hai vế đều bằng $1$?
:::
