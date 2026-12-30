---
title: "Phương pháp tỉ số các biến đều"
source: content/C13-monte-carlo-methods/02-generating-random-variables/05-rvgn-ratio-uniforms.md
source_hash: "fbb77861"
translator: agent
reviewed_by: ""
---

Phép loại bỏ cần một mật độ đề xuất $g$ gần với $f$. Năm 1977, Kinderman và Monahan tìm ra một cách để tránh việc chọn $g$ [@kinderman1977]. Lấy một điểm đều trong một miền của mặt phẳng và trả về tỉ số các tọa độ của nó. Với miền thích hợp, tỉ số này có mật độ $f$. Đây là **phương pháp tỉ số các biến đều**. Miền này chỉ cần biết $f$ sai khác một thừa số hằng.

::: theorem thm:rvgn-ratio-of-uniforms (Tỉ số các biến đều) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $h : \mathbb{R} \to [0, \infty)$ đo được với $0 < \int h < \infty$, và cho
$$ C_h = \big\{ (u, v) \in \mathbb{R}^2 : 0 < u \le \sqrt{h(v/u)} \big\} . $$

1. Diện tích của $C_h$ là $\lambda(C_h) = \frac12 \int h(x) \, dx$.
2. Nếu $(U, V)$ đều trên $C_h$, thì $V/U$ có mật độ $h / \int h$.
3. Nếu $h$ và $x^2 h(x)$ bị chặn, thì $C_h$ nằm trong hình chữ nhật $(0, a] \times [b_-, b_+]$ với
$$ a = \sup_x \sqrt{h(x)} , \qquad b_+ = \sup_{x \ge 0} x \sqrt{h(x)} , \qquad b_- = -\sup_{x \le 0} \lvert x \rvert \sqrt{h(x)} . $$
Các điểm đều của hình chữ nhật, được giữ lại khi chúng rơi vào $C_h$, cho một điểm đều của $C_h$ với xác suất $\lambda(C_h) / (a (b_+ - b_-))$ ở mỗi vòng.
:::

::: proof
Kế hoạch: ánh xạ $\phi(u, x) = (u, u x)$ biến miền $D$ nằm dưới đồ thị của $\sqrt h$ thành $C_h$. Định thức Jacobi của nó là $u$. Phép đổi biến cho diện tích của mỗi phần của $C_h$. Phần 3 chặn $u$ và $v$ trên $C_h$.

1. Ánh xạ $\phi$ là một song ánh $C^1$ từ nửa mặt phẳng mở $H = (0, \infty) \times \mathbb{R}$ lên chính nó, với ánh xạ ngược $C^1$ là $(u, v) \mapsto (u, v/u)$. Đạo hàm của nó có định thức $\det \begin{pmatrix} 1 & 0 \\ x & u \end{pmatrix} = u > 0$. Cho $D = \{ (u, x) \in H : u^2 \le h(x) \}$, là một tập đo được. Một điểm $(u, v)$ nằm trong $C_h$ khi và chỉ khi $(u, v/u) \in D$, nên $C_h = \phi(D)$. Theo phép đổi biến của N6 (@thm:cvar-change-of-variables, phần 1) và định lý Tonelli (@thm:fub-tonelli),
$$ \lambda(C_h) = \int_D u \, d\lambda(u, x) = \int_{\mathbb{R}} \int_0^{\sqrt{h(x)}} u \, du \, dx = \int_{\mathbb{R}} \frac{h(x)}{2} \, dx . $$
2. Cho $A \subseteq \mathbb{R}$ là một tập Borel. Biến cố $\{ V/U \in A \}$ là biến cố $\{ (U, V) \in \phi(D \cap ((0, \infty) \times A)) \}$. Cùng phép tính đó, với $D \cap ((0, \infty) \times A)$ thay cho $D$, cho
$$ \mathbb{P}(V/U \in A) = \frac{\frac12 \int_A h(x) \, dx}{\frac12 \int h(x) \, dx} . $$
3. Cho $(u, v) \in C_h$ và $x = v/u$. Khi đó $u \le \sqrt{h(x)} \le a$, và $v = u x$ cùng dấu với $x$, với $\lvert v \rvert \le \lvert x \rvert \sqrt{h(x)}$. Vậy $b_- \le v \le b_+$. Gọi $R$ là hình chữ nhật, $p = \lambda(C_h) / \lambda(R)$, và cho $B \subseteq C_h$ đo được. Điểm được giữ lại đầu tiên rơi vào $B$ với xác suất $\sum_{n \ge 1} (1 - p)^{n-1} \lambda(B) / \lambda(R) = \lambda(B) / \lambda(C_h)$.
:::

::: example ex:rvgn-normal-ratio (Phân phối chuẩn)
Lấy $h(x) = e^{-x^2/2}$. Khi đó $a = 1$, và $x e^{-x^2/4}$ đạt giá trị lớn nhất tại $x = \sqrt 2$, nên $b_\pm = \pm \sqrt{2/e} = \pm 0.8577638850$. Hình chữ nhật có diện tích $2 \sqrt{2/e} = 1.7155277699$, và theo phần 1, miền có diện tích $\frac12 \int h = 1 / (2 \varphi(0)) = 1.2533141373$. Vậy một vòng chấp nhận với xác suất
$$ \frac{1 / (2 \varphi(0))}{2 \sqrt{2/e}} = 0.7305705913 . $$
Phép kiểm tra $(u, v) \in C_h$ có dạng $u^2 \le e^{-v^2/(2u^2)}$, tức là $v^2 \le -4 u^2 \log u$. Chương trình của chúng tôi lấy $10^6$ mẫu từ hạt giống $51$ và cần $1.36923 \pm 0.00071$ vòng cho mỗi mẫu, nên tỉ lệ chấp nhận là $0.73034 \pm 0.00038$.
:::

Hàm NormalRatio của ratio.go cài đặt ví dụ này, và @fig:rvgn-ratio cho thấy miền của nó.

::: figure fig:rvgn-ratio {fig=c13-rvgn-ratio-region width=0.6}
Miền $C_h$ với $h(x) = e^{-x^2/2}$, giới hạn bởi các đường cong $v = \pm 2u \sqrt{-\log u}$, nằm trong hình chữ nhật $(0, 1] \times [-\sqrt{2/e}, \sqrt{2/e}]$. Miền chiếm tỉ lệ $0.7306$ của hình chữ nhật. Các tia từ gốc tọa độ là các đường thẳng $v/u = x$ với $x = \pm 1, \pm 2$: một điểm trên một tia như vậy trả về giá trị $x$.
:::

Phép kiểm tra cần một phép tính lôgarit ở mỗi vòng. Các hàm kẹp theo cách của @sec:rvgn-rejection có thể bỏ qua phép tính này ở phần lớn các vòng. @sec:rvgn-opening thấy rằng phương pháp thông thường chậm hơn ziggurat khoảng $1.8$ lần trên máy thử nghiệm của chúng tôi.

::: check chk:rvgn-ratio

1. Tại sao $h$ có thể là một bội dương bất kỳ của mật độ?
2. $a$, $b_+$ và $b_-$ bằng bao nhiêu với $h(x) = e^{-x}$ khi $x \ge 0$, và $h = 0$ khi $x < 0$?
3. Điểm nào của $C_h$ cho giá trị $V/U = 0$?
:::
