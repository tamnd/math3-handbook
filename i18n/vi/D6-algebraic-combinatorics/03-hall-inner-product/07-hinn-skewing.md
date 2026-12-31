---
title: "Toán tử làm lệch"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/07-hinn-skewing.md
source_hash: "2b47251e"
translator: agent
reviewed_by: ""
---

Trong một không gian có tích trong, mỗi ánh xạ tuyến tính có một toán tử liên hợp. Ta áp dụng điều này cho phép nhân với một phần tử cố định $f \in \Lambda$. Từ nay trở đi, ta dùng sự kiện rằng tích trong Hall đối xứng, theo @cor:hinn-isometry.

::: definition def:hinn-skewing (Toán tử làm lệch) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $f \in \Lambda$. **Toán tử làm lệch** $f^\perp \colon \Lambda \to \Lambda$ là ánh xạ thỏa mãn

$$ \langle f^\perp g, \, w \rangle = \langle g, \, f w \rangle \qquad \text{với mọi } g, w \in \Lambda . $$

Với $f \in \Lambda_{\mathbb{Q}}$, ánh xạ $f^\perp \colon \Lambda_{\mathbb{Q}} \to \Lambda_{\mathbb{Q}}$ được định nghĩa bằng cùng quy tắc đó.
:::

Ta phải chỉ ra rằng có đúng một ánh xạ như vậy. Nếu $\langle u, w \rangle = 0$ với mọi $w$, thì $u = 0$: ghép $u = \sum_\lambda c_\lambda h_\lambda$ với $m_\mu$ để được $c_\mu = 0$. Vậy $f^\perp g$ là duy nhất. Để chứng minh sự tồn tại, đặt

$$ f^\perp g = \sum_{\lambda} \langle g, f m_\lambda \rangle \, h_\lambda . $$

Tổng này hữu hạn. Nếu $g$ có bậc nhiều nhất là $d$, thì $\langle g, f m_\lambda \rangle = 0$ khi $\lvert \lambda \rvert > d$, vì mọi số hạng của $f m_\lambda$ có bậc lớn hơn $d$. Các hệ số là số nguyên, vì dạng này nhận giá trị nguyên trên $\Lambda$. Theo định nghĩa của dạng, $\langle f^\perp g, m_\mu \rangle = \langle g, f m_\mu \rangle$ với mỗi $\mu$, và cả hai vế đều tuyến tính theo $w$, nên quy tắc đúng với mọi $w$. Cùng công thức đó cho thấy $f^\perp g$ tuyến tính theo $f$ và theo $g$.

Ở đây $f$ không nhất thiết thuần nhất. Nếu $f = f_0 + f_1 + \dots + f_e$ với $f_j \in \Lambda^j$, thì $f^\perp = f_0^\perp + \dots + f_e^\perp$. Nếu $f$ thuần nhất bậc $e$ và $g \in \Lambda^d$, thì $f^\perp g \in \Lambda^{d - e}$. Nếu $e > d$, thì $f^\perp g = 0$: mỗi $f w$ chỉ có các số hạng bậc ít nhất là $e > d$, nên $\langle g, f w \rangle = 0$ với mọi $w$. Chẳng hạn, $1^\perp$ là ánh xạ đồng nhất, và $h_\lambda^\perp$ gửi $\Lambda^d$ vào $\Lambda^{d - \lvert \lambda \rvert}$ khi $d \ge \lvert \lambda \rvert$.

::: proposition prop:hinn-skewing (Các quy tắc làm lệch) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $f, g \in \Lambda$ và $k \ge 1$.

1. $(f g)^\perp = f^\perp g^\perp = g^\perp f^\perp$.
2. Trên $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$, ta có $p_k^\perp = k \, \partial / \partial p_k$.
3. Cho $y$ là một biến. Khi đó $h_k^\perp g$ là hệ số của $y^k$ trong $g(x, y) = g(x_1, x_2, \dots, y)$.
4. $h_k^\perp (f g) = \sum_{i=0}^{k} (h_i^\perp f)(h_{k-i}^\perp g)$, và cùng quy tắc đó vẫn đúng nếu thay $h$ bằng $e$.
:::

::: proof
1. Với mọi $u$ và $w$, $\langle (fg)^\perp u, w \rangle = \langle u, f g w \rangle = \langle f^\perp u, g w \rangle = \langle g^\perp f^\perp u, w \rangle$. Vậy $(fg)^\perp = g^\perp f^\perp$. Vì $fg = gf$, ta cũng có $(fg)^\perp = f^\perp g^\perp$.

2. Theo @prop:symf-power-expansions, các $p_k$ độc lập đại số, nên đạo hàm $\partial / \partial p_k$ được định nghĩa trên $\mathbb{Q}[p_1, p_2, \dots]$. Cả hai vế đều tuyến tính. Vậy chỉ cần so sánh $\langle \cdot , p_\mu \rangle$ của hai vế tại mỗi $p_\lambda$. Ở vế trái, $\langle p_k^\perp p_\lambda, p_\mu \rangle = \langle p_\lambda, p_k p_\mu \rangle$. Giá trị này bằng $z_\lambda$ nếu $\lambda = \mu \cup (k)$, và bằng $0$ trong các trường hợp khác. Ở vế phải, $k \, \partial p_\lambda / \partial p_k = k \, m_k(\lambda) \, p_{\lambda \setminus k}$, trong đó $\lambda \setminus k$ là $\lambda$ sau khi bỏ đi một phần $k$. Tích trong của nó với $p_\mu$ bằng $k \, m_k(\lambda) \, z_\mu$ nếu $\mu = \lambda \setminus k$, và bằng $0$ trong các trường hợp khác. Nếu $\lambda = \mu \cup (k)$, thì $\lambda$ có nhiều hơn $\mu$ một phần $k$. Vậy $z_\lambda = z_\mu \cdot k \cdot m_k(\lambda)$, theo định nghĩa của $z_\lambda$, và hai vế trùng nhau.

3. Cho $u \in \Lambda$. Theo @thm:hinn-coproduct, $\langle h_k^\perp g, u \rangle = \langle g, u h_k \rangle = \langle g(x, y), u(x) h_k(y) \rangle$, ở đây với vô hạn biến $y_j$. Theo @eq:hinn-m-coproduct, ta có thể viết $g(x, y) = \sum_\nu a_\nu(x) m_\nu(y)$, một tổng hữu hạn với $a_\nu \in \Lambda$. Khi đó $\langle g(x, y), u(x) h_k(y) \rangle = \sum_\nu \langle a_\nu, u \rangle \langle m_\nu, h_k \rangle = \langle a_{(k)}, u \rangle$. Điều này đúng với mọi $u$, nên $h_k^\perp g = a_{(k)}$. Bây giờ đặt $y_1 = y$ và $y_j = 0$ với $j \ge 2$. Khi đó $m_\nu(y)$ trở thành $y^j$ khi $\nu = (j)$, và trở thành $0$ khi $\ell(\nu) \ge 2$. Vậy $g(x, y) = \sum_{j \ge 0} a_{(j)}(x) \, y^j$ với một biến $y$.

4. Cho $u$ là $h$ hoặc $e$. Theo phần cuối của @sec:hinn-coproduct, $u_k(x, y) = \sum_i u_i(x) u_{k-i}(y)$. Cho $w \in \Lambda$, và viết $w(x, y) = \sum_j c_j(x) d_j(y)$. Ánh xạ $F \mapsto F(x, y)$ là một đồng cấu vành. Nhờ @thm:hinn-coproduct và tính đối xứng của cả hai dạng,
$$ \begin{aligned} \langle u_k^\perp (fg), w \rangle &= \langle u_k w, f g \rangle = \langle u_k(x, y) \, w(x, y), \, f(x) g(y) \rangle \\ &= \sum_{i, j} \langle u_i c_j, f \rangle \, \langle u_{k-i} d_j, g \rangle \\ &= \sum_{i, j} \langle c_j, u_i^\perp f \rangle \, \langle d_j, u_{k-i}^\perp g \rangle \\ &= \sum_i \langle w(x, y), \, (u_i^\perp f)(x) \, (u_{k-i}^\perp g)(y) \rangle = \sum_i \langle w, \, (u_i^\perp f)(u_{k-i}^\perp g) \rangle . \end{aligned} $$
Điều này đúng với mọi $w$, và quy tắc được suy ra.
:::

@fig:hinn-skewing cho thấy phần 3 với $g = m_{21}$. Các số hạng của $m_{21}(x, y)$ không chứa $y$ tạo thành $m_{21}(x)$. Các số hạng $y x_i^2$ tạo thành $y \, m_2(x)$, và các số hạng $y^2 x_i$ tạo thành $y^2 m_1(x)$.

::: figure fig:hinn-skewing {fig=d6-hinn-skewing width=0.8}
Các số hạng của $m_{21}(y, x_1, x_2, \dots)$, xếp theo lũy thừa của $y$. Hệ số của $y^k$ là $h_k^\perp m_{21}$: nó bằng $m_{21}$, $m_2$ và $m_1$ với $k = 0, 1, 2$.
:::

Với $k = 1$, phần 4 nói rằng $h_1^\perp = p_1^\perp = \partial / \partial p_1$ là một phép suy dẫn. Phần 2 cho thấy cùng điều đó: $p_k^\perp$ là một phép suy dẫn của $\mathbb{Q}[p_1, p_2, \dots]$ với mỗi $k$. Nói chung $h_k^\perp$ không phải là một phép suy dẫn, nhưng phần 4 là một quy tắc tích cùng loại.

::: example ex:hinn-skew-h4 (Toán tử $p_2^\perp$ tác động lên $h_4$) {lean="none: một ví dụ tính cụ thể"}
Theo @eq:symf-power-expansions, $h_4 = \frac{p_4}{4} + \frac{p_{31}}{3} + \frac{p_{22}}{8} + \frac{p_{211}}{4} + \frac{p_{1111}}{24}$. Chỉ có hai số hạng chứa $p_2$. Với $p_2^\perp = 2 \, \partial / \partial p_2$,

$$ p_2^\perp h_4 = 2 \Bigl( \frac{2 p_2}{8} + \frac{p_1^2}{4} \Bigr) = \frac{p_2 + p_{11}}{2} = h_2 . $$

Đây không phải là sự tình cờ. Với mọi $\mu$, $\langle p_k^\perp h_n, m_\mu \rangle = \langle h_n, p_k m_\mu \rangle$ là hệ số của $x_1^n$ trong $p_k m_\mu$. Hệ số này bằng $1$ nếu $\mu = (n - k)$ và bằng $0$ trong các trường hợp khác. Vậy $p_k^\perp h_n = h_{n-k}$ với $k \le n$.
:::

::: check chk:hinn-skewing
1. Tính $h_1^\perp m_{211}$ và $h_2^\perp m_{211}$ bằng phần 3.
2. Dùng phần 4 để tính $h_2^\perp (h_1^3)$. Sau đó kiểm tra kết quả bằng phần 2.
3. Dùng phần 1 và phần 2 để tính $p_{21}^\perp p_{321}$.
:::
