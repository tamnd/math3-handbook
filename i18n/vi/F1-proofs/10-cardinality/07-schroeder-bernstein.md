---
title: Định lý Schröder-Bernstein
source: content/F1-proofs/10-cardinality/07-schroeder-bernstein.md
source_hash: "197541ed"
translator: agent
reviewed_by: ""
---

$[0, 1]$ có cùng lực lượng với $(0, 1)$ không? Đoạn đóng có thêm hai điểm, và không dễ tìm một song ánh (@exr:card-closed-open-interval yêu cầu tìm một song ánh như vậy). Nhưng các đơn ánh theo cả hai chiều thì dễ tìm: phép nhúng $(0, 1) \to [0, 1]$, và hàm $x \mapsto \frac{x}{2} + \frac14$ từ $[0, 1]$ vào $[\frac14, \frac34] \subseteq (0, 1)$. Với các tập hữu hạn, có đơn ánh theo cả hai chiều nghĩa là số phần tử bằng nhau. Định lý của mục này nói rằng điều đó cũng đúng cho mọi tập.

## Định lý

::: theorem thm:schroeder-bernstein (Định lý Schröder-Bernstein)
Cho $A$ và $B$ là các tập. Nếu có các hàm đơn ánh $f \colon A \to B$ và $g \colon B \to A$, thì $A \approx B$. Viết bằng ký hiệu: $A \preceq B$ và $B \preceq A$ kéo theo $A \approx B$.
:::

::: lean thm:schroeder-bernstein
:::

Ý tưởng của chứng minh là dùng $f$ trên một phần của $A$ và dùng ngược của $g$ trên phần còn lại. Ngược của $g$ chỉ xác định trên $g(B)$, nên các phần tử của $A \setminus g(B)$ phải dùng $f$. Nếu $x$ dùng $f$, thì phần tử $g(f(x))$ cũng phải dùng $f$: nếu không, nó sẽ đi tới $g^{-1}(g(f(x))) = f(x)$, cùng chỗ với $x$. Điều này buộc cả một chuỗi phần tử phải dùng $f$, và chứng minh gom các chuỗi đó lại.

::: proof
Định nghĩa các tập con $C_0, C_1, C_2, \dots$ của $A$ bằng đệ quy:
$$ C_0 = A \setminus g(B), \qquad C_{n + 1} = g(f(C_n)) , $$
và đặt $C = \bigcup_{n \in \mathbb{N}} C_n$. Định nghĩa $h \colon A \to B$ bởi
$$ h(x) = \begin{cases} f(x) & \text{nếu } x \in C, \\ g^{-1}(x) & \text{nếu } x \notin C. \end{cases} $$
Ở đây $g^{-1}(x)$ nghĩa là phần tử duy nhất $b \in B$ với $g(b) = x$. Phần tử đó tồn tại, vì $x \notin C$ cho $x \notin C_0$, nên $x \in g(B)$, và nó duy nhất vì $g$ là đơn ánh. Vậy $h$ là một hàm. Ta chứng minh $h$ là một song ánh.

Đơn ánh. Cho $x, y \in A$ với $h(x) = h(y)$. Nếu $x, y \in C$, thì $f(x) = f(y)$, nên $x = y$. Nếu $x, y \notin C$, thì $g^{-1}(x) = g^{-1}(y)$, và áp dụng $g$ cho $x = y$. Giả sử $x \in C$ và $y \notin C$. Khi đó $f(x) = g^{-1}(y)$, nên $y = g(f(x))$. Vì $x \in C_n$ với một $n$ nào đó, ta được $y \in g(f(C_n)) = C_{n + 1} \subseteq C$, mâu thuẫn. Trường hợp $x \notin C$, $y \in C$ cũng vậy.

Toàn ánh. Cho $b \in B$, và xét phần tử $g(b)$ của $A$. Nếu $g(b) \notin C$, thì $h(g(b)) = g^{-1}(g(b)) = b$. Nếu $g(b) \in C$, thì $g(b) \in C_n$ với một $n$ nào đó. Ở đây $n \neq 0$, vì $g(b) \in g(B)$ và $C_0 = A \setminus g(B)$. Vậy $g(b) \in C_n = g(f(C_{n - 1}))$, tức là $g(b) = g(f(x))$ với một $x \in C_{n - 1}$ nào đó. Vì $g$ là đơn ánh, $b = f(x)$, và vì $x \in C$, $h(x) = f(x) = b$.
:::

Chứng minh không thực hiện phép chọn nào: tập $C$ và hàm $h$ được cho bởi các quy tắc. Vậy định lý đúng mà không cần tiên đề chọn.

::: example ex:card-sb-shift (Chứng minh cho một phép dịch)
Cho $A = B = \mathbb{N}$ và $f(n) = g(n) = n + 1$. Cả hai đều là đơn ánh, và định lý cho một song ánh, dù hàm đồng nhất đã là một song ánh. Chứng minh dựng một song ánh khác. Ở đây $g(B) = \{1, 2, 3, \dots\}$, nên $C_0 = \{0\}$. Khi đó $C_1 = g(f(\{0\})) = \{2\}$, $C_2 = \{4\}$, và $C_n = \{2n\}$. Vậy $C$ là tập các số chẵn. Hàm $h$ là $f$ trên các số chẵn và $g^{-1}$ trên các số lẻ:
$$ h(x) = \begin{cases} x + 1 & \text{nếu } x \text{ chẵn}, \\ x - 1 & \text{nếu } x \text{ lẻ}. \end{cases} $$
Nó đổi chỗ 0 với 1, 2 với 3, 4 với 5, và cứ thế. @fig:schroeder-bernstein-chains vẽ hai đơn ánh và song ánh $h$.
:::

::: figure fig:schroeder-bernstein-chains {fig=f1-schroeder-bernstein-chains width=1.0}
Chứng minh cho $f(n) = g(n) = n + 1$ trên $\mathbb{N}$. (a) Các mũi tên của $f$ đi xuống từ $A$ tới $B$, và các mũi tên của $g$ đi lên từ $B$ tới $A$. Các phần tử của $C$ được tô màu bắt đầu ở $C_0 = \{0\}$, phần tử mà $g$ không chạm tới, và đi theo $g \circ f$. (b) Song ánh $h$: trên $C$ nó đi theo $f$, và ngoài $C$ nó đi ngược theo $g$.
:::

## Dùng định lý

Với định lý này, hai đơn ánh là đủ để chứng minh hai tập có cùng cỡ, và một đơn ánh thường dễ tìm hơn một song ánh.

::: example ex:card-closed-open (Đoạn đóng và khoảng mở)
Hai đơn ánh ở phần mở đầu, $(0, 1) \to [0, 1]$ và $[0, 1] \to (0, 1)$, cho $[0, 1] \approx (0, 1)$ theo @thm:schroeder-bernstein. Cùng với @ex:card-interval-line, $[0, 1] \approx \mathbb{R}$. Tương tự, mọi khoảng có nhiều hơn một điểm đều cùng lực lượng với $\mathbb{R}$.
:::

::: example ex:card-reals-power-set (Đường thẳng và các tập con của tập số tự nhiên)
Ta chỉ ra rằng $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$. Theo một chiều, @sec:diagonal-argument cho một đơn ánh từ $\{0, 1\}^{\mathbb{N}}$ vào $[0, 1)$, nên $\mathcal{P}(\mathbb{N}) \preceq \mathbb{R}$ theo @cor:card-power-nat-uncountable. Theo chiều kia, gửi mỗi số thực $x$ tới tập $\{q \in \mathbb{Q} \mid q < x\}$, một tập con của $\mathbb{Q}$. Nếu $x < y$, có một số hữu tỉ $q$ với $x < q < y$ (N1, Chương 1 chứng minh điều này), và $q$ nằm trong tập của $y$ nhưng không nằm trong tập của $x$. Vậy hàm này là đơn ánh, và $\mathbb{R} \preceq \mathcal{P}(\mathbb{Q})$. Cuối cùng $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$, vì $\mathbb{Q} \approx \mathbb{N}$ (@exr:card-equinumerous-power). Theo định lý, $\mathbb{R} \approx \mathcal{P}(\mathbb{N})$.
:::

::: example ex:card-pairs-sb (Các cặp không cần công thức ghép cặp)
Hàm $n \mapsto (n, 0)$ là một đơn ánh $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$, và $(m, n) \mapsto 2^m 3^n$ là một đơn ánh $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$, theo tính duy nhất của phép phân tích ra thừa số nguyên tố. Vậy $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ theo định lý, không cần công thức của @prop:card-pairing.
:::

::: pitfall pit:card-sb-two-directions
Định lý cần một đơn ánh theo mỗi chiều. Hai đơn ánh theo cùng một chiều không chứng minh được gì. Phép nhúng $\mathbb{N} \to \mathbb{R}$ và hàm $n \mapsto -n$ là hai đơn ánh từ $\mathbb{N}$ tới $\mathbb{R}$, nhưng $\mathbb{N} \not\approx \mathbb{R}$. Trước khi áp dụng định lý, hãy viết ra cả hai đơn ánh cùng với tập xác định và tập đích của chúng.
:::

::: pitfall pit:card-sb-inverse-domain
Trong chứng minh, $g^{-1}(x)$ không phải là ngược của một song ánh, vì $g$ không nhất thiết là toàn ánh. Nó chỉ xác định với $x \in g(B)$. Chứng minh phải kiểm tra rằng mỗi $x \notin C$ nằm trong $g(B)$ trước khi dùng $g^{-1}(x)$, và nó làm điều đó nhờ $C_0 \subseteq C$.
:::

::: check chk:card-sb
1. Trong @ex:card-sb-shift, tính $h(6)$ và $h(7)$.
2. Cho $A = B = \mathbb{N}$, $f(n) = 2n$ và $g(n) = 2n$. Tính $C_0$, $C_1$ và $C_2$.
3. Cho các đơn ánh theo cả hai chiều giữa $\mathbb{N}$ và $\mathbb{Z}$.
:::
