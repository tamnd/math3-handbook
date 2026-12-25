---
title: "Tập mức và ống"
source: content/N20-geometric-measure-theory/03-area-coarea/07-arco-level-sets.md
source_hash: "eabf5267"
translator: agent
reviewed_by: ""
---

Với một hàm thực $u$, Jacobi là $|Du|$. Khi đó công thức đối diện tích là một mệnh đề về các *tập mức* $\{u = t\}$, và nó thường được dùng nhất ở dạng này.

::: proposition prop:arco-level-sets (Hầu hết mọi tập mức)
Cho $u \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz.

1. Với mọi tập đo được $A \subset \mathbb{R}^n$, ta có
$$ \int_A |Du| \, dx = \int_{-\infty}^\infty \mathcal{H}^{n-1} \big( A \cap \{u = t\} \big) \, dt . $$ {#eq:arco-level-sets}
2. Với hầu hết mọi $t$, tập $\{u = t\}$ có độ đo $\mathcal{H}^{n-1}$ hữu hạn trong mọi hình cầu. Nếu $\int |Du| < \infty$, thì $\mathcal{H}^{n-1}(\{u = t\}) < \infty$ với hầu hết mọi $t$.
3. Với hầu hết mọi $t$, điều sau đúng tại $\mathcal{H}^{n-1}$-hầu hết mọi điểm $x$ của $\{u = t\}$: $u$ khả vi tại $x$, và $Du(x) \ne 0$. Nếu các điểm $x_j \ne x$ của $\{u = t\}$ tiến tới $x$ và các hướng $\frac{x_j - x}{|x_j - x|}$ tiến tới $v$, thì $Du(x) \cdot v = 0$.
:::

::: proof
Phần 1 là @thm:arco-coarea với $k = 1$. Với phần 2, dùng định lý này cho hình cầu $A = B(0, j)$, $j \in \mathbb{N}$, mà ở đó $|Du| \le \operatorname{Lip}(u)$, hoặc cho $A = \mathbb{R}^n$. Với phần 3, gọi $Z$ là tập các điểm mà tại đó $u$ không khả vi hoặc $Du = 0$. Khi đó $\int_Z |Du| = 0$. Vậy $\mathcal{H}^{n-1}(Z \cap \{u = t\}) = 0$ với hầu hết mọi $t$. Tại các điểm khác, ta có $0 = u(x_j) - u(x) = Du(x) \cdot (x_j - x) + o(|x_j - x|)$. Chia cho $|x_j - x|$.
:::

Vậy vectơ đơn vị $\frac{Du}{|Du|}$ là một pháp tuyến của hầu hết mọi tập mức tại hầu hết mọi điểm. Từ “hầu hết” là cần thiết ở cả hai chỗ. Với hàm $u = d(\cdot, F)$ và một tập đóng $F$, tập mức $\{u = 0\}$ chính là $F$. Đó có thể là một tập đóng khác rỗng bất kỳ, với độ đo vô hạn và không có pháp tuyến.

## Hàm khoảng cách

Cho $F \subset \mathbb{R}^n$ đóng và khác rỗng, và gọi $d(x)$ là khoảng cách từ $x$ đến $F$. Tập $\{d \le r\}$ là *ống* bán kính $r$ quanh $F$.

::: proposition prop:arco-tubes (Thể tích của một ống)
Cho $F \subset \mathbb{R}^n$ đóng và khác rỗng, và đặt $d(x) = d(x, F)$.

1. Tại hầu hết mọi điểm của $\mathbb{R}^n \setminus F$, hàm $d$ khả vi, với $|Dd| = 1$. Với mọi hàm đo được $g \ge 0$, ta có
$$ \int_{\mathbb{R}^n \setminus F} g \, dx = \int_0^\infty \Big( \int_{\{d = t\}} g \, d\mathcal{H}^{n-1} \Big) dt . $$ {#eq:arco-tube-integral}
2. Cho $F$ compact và $V(r) = |\{ d \le r \}|$. Khi đó với mọi $r \ge 0$, ta có
$$ V(r) = |F| + \int_0^r \mathcal{H}^{n-1}(\{d = t\}) \, dt < \infty . $$ {#eq:arco-tube}
Vậy $V$ liên tục tuyệt đối trên mỗi đoạn $[0, R]$, và $V'(r) = \mathcal{H}^{n-1}(\{d = r\})$ với hầu hết mọi $r > 0$. Nói riêng, điều này đúng tại mỗi $r > 0$ mà ở đó $t \mapsto \mathcal{H}^{n-1}(\{d = t\})$ liên tục.
3. Với mọi $r > 0$, tập $\{d = r\}$ là biên của tập mở $\{d < r\}$.
:::

::: proof
Hàm $d$ có hằng số $1$. Nó khả vi hầu khắp nơi, và theo @ex:lipf-distance, gradient của nó tại một điểm như vậy $x \notin F$ là một vectơ đơn vị. Vậy @cor:arco-coarea-change cho hàm $g \, 1_{\mathbb{R}^n \setminus F}$ là phần 1. Với phần 2, lấy $g$ là hàm chỉ thị của $\{0 < d \le r\}$, một tập bị chặn. Sau đó dùng @thm:ldiff-ftc, và dùng định lý cơ bản thông thường tại các điểm liên tục.

Với phần 3, cho $d(x) = r > 0$. Khi đó $x$ không nằm trong tập mở $\{d < r\}$. Cho $p \in F$ là một điểm gần $x$ nhất. Các điểm $x + \tau (p - x)$ với $0 < \tau \le 1$ cách $p$ không quá $(1 - \tau) r$. Vậy $x$ là giới hạn của các điểm có $d < r$. Ngược lại, $d = r$ trên biên của $\{d < r\}$, vì $d$ liên tục.
:::

Tập $\{d = r\}$ không nhất thiết là biên của ống *đóng* $\{d \le r\}$. Với đường tròn đơn vị $F$ trong mặt phẳng, $\{d = 1\}$ gồm đường tròn bán kính $2$ và gốc tọa độ. Gốc tọa độ là một điểm trong của $\{d \le 1\}$. Trong ví dụ sau, các điểm như vậy tạo thành một đoạn thẳng.

::: example ex:arco-slot (Một khe bị lấp đầy)
Cho $F$ là hình chữ nhật $[0, 3] \times [0, 2]$ bỏ đi khe $(1, 2) \times (\frac12, 2]$ (@fig:arco-tubes). Diện tích của nó là $\frac92$. Gọi $P(r)$ là độ dài của $\{d = r\}$. Với $0 < r < \frac12$, đường mức gồm sáu phần tư đường tròn bán kính $r$ và tám đoạn thẳng. Với $r > \frac12$, khe đã đầy, và hai cung gặp nhau ở phía trên nó:
$$ P(r) = \begin{cases} 13 + (3\pi - 4) r , & 0 < r < \frac12 , \\ 9 + 2 \pi r + 2r \arcsin \frac{1}{2r} , & r > \frac12 . \end{cases} $$ {#eq:arco-slot}
Khi $r \to \frac12$, giới hạn là $11 + \frac{3\pi}{2}$ từ bên trái và $9 + \frac{3\pi}{2}$ từ bên phải. Tại $r = \frac12$, hai phía của khe gặp nhau trong đoạn thẳng từ $(\frac32, 1)$ đến $(\frac32, 2)$, có độ dài $1$. Đoạn này thuộc $\{d = \frac12\}$ và nằm trong ống đóng. Nhưng nó không nằm trong biên của ống đóng, trừ đầu mút trên của nó. Vậy $P(\frac12) = 10 + \frac{3\pi}{2}$. Hàm $V$ có hai đạo hàm một phía khác nhau tại $\frac12$, và không đạo hàm nào trong hai đạo hàm này bằng $P(\frac12)$.
:::

::: figure fig:arco-tubes {fig=n20-arco-tubes width=0.95}
(a) Miền $F$ của @ex:arco-slot và các đường mức $d = r$ của nó với $r = \frac14$, $\frac12$ và $1$. (b) Độ dài $P(r)$ của đường mức. Nó giảm đột ngột một lượng $2$ tại $r = \frac12$, khi khe đã đầy. Dấu chấm cho biết giá trị tại $r = \frac12$.
:::

Với một mặt compact lớp $C^\infty$ trong $\mathbb{R}^3$ và $r$ nhỏ, @exr:arco-weyl tính $V$.

## Trở lại tọa độ cực

Cho $F = \{0\}$. Khi đó $d(x) = |x|$, và $\{d = r\}$ là mặt cầu bán kính $r$. Phần 1 của @prop:arco-tubes là
$$ \int_{\mathbb{R}^n} g \, dx = \int_0^\infty \Big( \int_{\{|x| = r\}} g \, d\mathcal{H}^{n-1} \Big) dr = \int_0^\infty \Big( \int_{S^{n-1}} g(r \xi) \, d\mathcal{H}^{n-1}(\xi) \Big) r^{n-1} \, dr , $$ {#eq:arco-polar}
vì phép vị tự tỉ số $r$ nhân $\mathcal{H}^{n-1}$ với $r^{n-1}$ (@prop:haus-scaling). Cùng với phần 3 của @prop:arco-surfaces, đây là [[polar-integration-formula|công thức tọa độ cực]] của N6. Dạng thứ nhất không cần tham số hóa mặt cầu nào, và nó đúng với mọi tập đóng khác rỗng có độ đo $0$ thay cho $\{0\}$.

::: check chk:arco-level-sets
1. Cho $u(x) = |x|^2$ trên hình cầu đơn vị của $\mathbb{R}^3$. Tính cả hai vế của @eq:arco-level-sets.
2. Với một tập hữu hạn $F$ gồm $q$ điểm trong $\mathbb{R}^n$ và $r > 0$ nhỏ, $V(r)$ là gì?
3. Vì sao phần 2 của @prop:arco-tubes bắt đầu từ $|F|$ chứ không phải từ $0$?
:::
