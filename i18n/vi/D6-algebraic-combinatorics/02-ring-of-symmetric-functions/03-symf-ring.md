---
title: "Không có điểm kết thúc"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/03-symf-ring.md
source_hash: "aa1fc33a"
translator: agent
reviewed_by: ""
---

Một đẳng thức như $(x_1 + x_2 + x_3)(x_1 x_2 + x_1 x_3 + x_2 x_3) = m_{21} + 3 x_1 x_2 x_3$ có một đẳng thức song sinh với mỗi số biến. Mục này đặt tất cả các đẳng thức đó vào một vành. Các phần tử của vành là các chuỗi theo vô hạn biến, có một cận cho bậc.

## Chuỗi có bậc bị chặn

Ta lấy các biến $x_1, x_2, x_3, \dots$, mỗi biến ứng với một số nguyên dương. Bây giờ một số mũ là một dãy $\alpha = (\alpha_1, \alpha_2, \dots)$ gồm các số nguyên $\alpha_i \ge 0$, chỉ có hữu hạn $\alpha_i \neq 0$. Số mũ này cho đơn thức $x^\alpha = \prod_{\alpha_i > 0} x_i^{\alpha_i}$ có bậc $\lvert \alpha \rvert = \sum_i \alpha_i$. Một chuỗi hình thức $f = \sum_\alpha c_\alpha x^\alpha$ là một cách chọn bất kỳ một số nguyên $c_\alpha$ cho mỗi số mũ. Các chuỗi của @def:formal-power-series trong D1 có một biến và có hệ số thực. Ở đây cũng vậy, một chuỗi chỉ là danh sách các hệ số của nó. Ta dùng các chuỗi trên một vành hệ số giao hoán bất kỳ theo cùng một cách. Một chuỗi có bậc bị chặn nếu có một số $d$ sao cho $c_\alpha = 0$ với mọi $\lvert \alpha \rvert > d$.

Chuỗi $x_1 + x_2 + x_3 + \cdots$ có bậc bị chặn, nhưng nó không là một đa thức: nó có vô hạn số hạng. Ta cộng các chuỗi theo từng hệ số. Tích của $f = \sum a_\alpha x^\alpha$ và $g = \sum b_\beta x^\beta$ là

$$ f g = \sum_\gamma \Big( \sum_{\alpha + \beta = \gamma} a_\alpha b_\beta \Big) x^\gamma . $$ {#eq:symf-product}

Tổng bên trong là hữu hạn: $\alpha + \beta = \gamma$ buộc $\alpha_i \le \gamma_i$ với mọi $i$, và chỉ có hữu hạn số mũ $\alpha$ thỏa mãn điều này. Nếu $f$ và $g$ có bậc không quá $d$ và $e$, thì $fg$ có bậc không quá $d + e$. Vậy các chuỗi có bậc bị chặn tạo thành một vành giao hoán. Ta gọi vành này là $P$, và $P_{\mathbb{Q}}$ là cùng vành đó với hệ số hữu tỉ.

Một hoán vị $\sigma$ của các số nguyên dương tác động lên $P$ theo quy tắc $\sigma \cdot x_i = x_{\sigma(i)}$, như trong @sec:symf-polynomials. Về hệ số, $\sigma \cdot f$ có hệ số $c_\alpha$ tại số mũ $\beta$ sao cho $\beta_{\sigma(i)} = \alpha_i$. Đây lại là một tự đẳng cấu vành, theo @eq:symf-product. Ta dùng nhóm $S_\infty$ của các hoán vị chỉ di chuyển hữu hạn số.

::: definition def:symf-ring (Vành các hàm đối xứng) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Một **hàm đối xứng** là một chuỗi $f \in P$ có bậc bị chặn và hệ số nguyên, sao cho $\sigma \cdot f = f$ với mọi $\sigma \in S_\infty$. Các hàm đối xứng tạo thành **vành các hàm đối xứng** $\Lambda$. Với $n \ge 0$, nhóm $\Lambda^n$ gồm các hàm đối xứng thuần nhất bậc $n$, cùng với $0$. Vành $\Lambda_{\mathbb{Q}}$ được định nghĩa theo cùng một cách với hệ số hữu tỉ.
:::

Chỉ số trên và chỉ số dưới có nghĩa khác nhau. $\Lambda^3$ là một nhóm gồm các chuỗi bậc $3$ theo vô hạn biến. $\Lambda_3$ là vành các đa thức đối xứng theo ba biến, với mọi bậc.

Một hàm đối xứng không phải là một hàm: nó là một chuỗi hình thức, và ta không bao giờ đặt các số vào mọi biến của nó. Tên gọi này đến từ truyền thống.

Điều kiện $\sigma \cdot f = f$ với mọi $\sigma \in S_\infty$ nói rằng $c_\alpha = c_\beta$ mỗi khi các thành phần khác 0 của $\alpha$ và của $\beta$ là cùng các số với cùng các bội. Thật vậy, một hoán vị giữ nguyên đa tập này. Ngược lại, nếu $\alpha$ và $\beta$ có cùng đa tập các thành phần khác 0, thì một hoán vị của tập hữu hạn các vị trí mà tại đó $\alpha$ hoặc $\beta$ khác 0 biến $\alpha$ thành $\beta$. Một hoán vị của mọi số nguyên dương cũng giữ nguyên đa tập này. Vậy tính bất biến dưới $S_\infty$ và tính bất biến dưới mọi hoán vị của các biến là cùng một điều kiện. Cả hai nói rằng: hệ số $c_\alpha$ chỉ phụ thuộc vào phân hoạch $\lambda$ mà ta được khi sắp xếp các thành phần khác 0 của $\alpha$.

::: definition def:symf-monomial (Hàm đối xứng đơn thức) {lean="none: Mathlib chỉ có msymm theo hữu hạn biến"}
Với một phân hoạch $\lambda$, **hàm đối xứng đơn thức** $m_\lambda$ là tổng của mọi đơn thức $x^\alpha$ có các thành phần khác 0, sau khi sắp xếp, tạo thành $\lambda$. Ta đặt $m_\emptyset = 1$.
:::

Vậy $m_1 = x_1 + x_2 + \cdots$, và $m_{21} = \sum x_i^2 x_j$ trên mọi cặp $i \neq j$, và $m_{11} = \sum_{i < j} x_i x_j$. Mỗi $m_\lambda$ có bậc bị chặn bởi $\lvert \lambda \rvert$ và thuộc $\Lambda$.

Hai chuỗi cho thấy định nghĩa loại trừ những gì. Tích $x_1 x_2 x_3 \cdots$ hoàn toàn không thuộc $P$: số mũ của nó sẽ có vô hạn thành phần khác 0. Tích $\prod_{i \ge 1} (1 + x_i)$ là một chuỗi hình thức, vì mỗi đơn thức không chứa bình phương xuất hiện một lần trong tích đó. Mọi hoán vị của các biến giữ nguyên tích này. Nhưng tích này là tổng của các $m_{1^k}$ trên mọi $k \ge 0$, nên bậc của nó không bị chặn, và nó không thuộc $\Lambda$.

::: proposition prop:symf-ring-basis (Phân bậc và cơ sở) {lean="none: Mathlib không có vành các hàm đối xứng"}
$\Lambda$ là một vành con của $P$, và nó là tổng trực tiếp của các nhóm $\Lambda^n$, với $\Lambda^d \Lambda^e \subseteq \Lambda^{d+e}$. Các hàm $m_\lambda$ với $\lambda \vdash n$ tạo thành một cơ sở của $\Lambda^n$, nên $\Lambda^n$ là tự do có hạng $p(n)$. Các $m_\lambda$ với mọi phân hoạch $\lambda$ tạo thành một cơ sở của $\Lambda$.
:::

::: proof
Mỗi $\sigma \in S_\infty$ là một tự đẳng cấu vành của $P$ giữ nguyên bậc, nên các chuỗi bất biến tạo thành một vành con, và các thành phần thuần nhất của một chuỗi bất biến là bất biến. Một chuỗi có bậc bị chặn chỉ có hữu hạn thành phần thuần nhất khác 0, nên $\Lambda$ là tổng trực tiếp của các $\Lambda^n$. Một hàm thuần nhất $f \in \Lambda^n$ có hệ số $c_\lambda$ tại mọi đơn thức của lớp của $\lambda$, và chỉ các phân hoạch của $n$ xuất hiện. Vậy $f = \sum_{\lambda \vdash n} c_\lambda m_\lambda$, một tổng hữu hạn, và các hệ số là duy nhất vì các lớp khác nhau không giao nhau.
:::

## Phép cắt cụt

Ta đặt $x_i = 0$ với mọi $i > n$. Trên một chuỗi $f = \sum c_\alpha x^\alpha$, phép này giữ lại các số hạng có $\alpha_i = 0$ với $i > n$. Vì $f$ có bậc bị chặn, chỉ còn lại hữu hạn số hạng, và ta được một đa thức $\pi_n(f) \in \mathbb{Z}[x_1, \dots, x_n]$. Ánh xạ $\pi_n$ là một đồng cấu vành. Trong @eq:symf-product, nếu $\gamma$ không có thành phần khác 0 nào sau vị trí $n$, thì $\alpha$ và $\beta$ cũng không có.

::: proposition prop:symf-truncation (Phép cắt cụt) {lean="none: Mathlib không có vành các hàm đối xứng"}
Cho $n \ge 1$. Phép cắt cụt $\pi_n$ là một toàn ánh từ $\Lambda$ lên $\Lambda_n$, và

$$ \pi_n(m_\lambda) = \begin{cases} m_\lambda(x_1, \dots, x_n) & \text{nếu } \ell(\lambda) \le n , \\ 0 & \text{nếu } \ell(\lambda) > n . \end{cases} $$

Trên $\Lambda^d$, ánh xạ $\pi_n$ là đơn ánh khi và chỉ khi $d \le n$.
:::

::: proof
Một hoán vị trong $S_n$ cũng là một hoán vị trong $S_\infty$ giữ cố định mọi $i > n$. Hoán vị này giao hoán với $\pi_n$. Vậy $\pi_n(f)$ là đối xứng với $f \in \Lambda$. Các đơn thức của $m_\lambda$ không chứa biến nào sau $x_n$ là các sắp xếp lại của $(\lambda_1, \dots, \lambda_n)$ nếu $\ell(\lambda) \le n$; nếu $\ell(\lambda) > n$, thì không có đơn thức nào như vậy. Điều này cho công thức. Ảnh chứa cơ sở của @prop:symf-monomial-basis, nên $\pi_n$ là toàn ánh.

Cho $f = \sum_{\lambda \vdash d} c_\lambda m_\lambda$. Khi đó $\pi_n(f) = \sum_{\ell(\lambda) \le n} c_\lambda m_\lambda(x_1, \dots, x_n)$, và đa thức này bằng $0$ khi và chỉ khi $c_\lambda = 0$ với mọi $\lambda$ sao cho $\ell(\lambda) \le n$. Nếu $d \le n$, thì mọi $\lambda \vdash d$ có $\ell(\lambda) \le d \le n$, nên $\pi_n(f) = 0$ buộc $f = 0$. Nếu $d > n$, thì phân hoạch $(1^d)$ có $d > n$ phần, nên $m_{1^d} \neq 0$ thuộc hạt nhân.
:::

@fig:symf-truncation cho thấy cơ sở của $\Lambda^3$ và các ảnh của nó.

::: figure fig:symf-truncation {fig=d6-symf-truncation width=0.8}
Cơ sở $m_3$, $m_{21}$, $m_{111}$ của $\Lambda^3$ và các ảnh của nó trong $\Lambda_3^3$, $\Lambda_2^3$ và $\Lambda_1^3$. Mũi tên thứ nhất đặt $x_4, x_5, \dots$ bằng $0$, và mỗi mũi tên sau đó đặt thêm một biến bằng $0$. Một phần tử cơ sở trở thành $0$ được thay bằng một số $0$ màu xám. Ánh xạ từ $\Lambda^3$ vào $\Lambda_n^3$ là đơn ánh chỉ khi $n \ge 3$.
:::

Các phép cắt cụt khớp với nhau: đặt $x_n = 0$ trong $\pi_n(f)$ cho $\pi_{n-1}(f)$. Vậy $\Lambda$ ghi nhớ mọi vành $\Lambda_n$ cùng một lúc. Trong thực hành, @prop:symf-truncation cho một phương pháp chứng minh. Để chứng minh một đẳng thức giữa các hàm đối xứng bậc $d$, ta chứng minh nó trong $d$ biến.

::: example ex:symf-product-two (Một tích trong hai biến) {lean="none: một ví dụ tính cụ thể"}
Ta tính $m_1^2$. Hàm này thuộc $\Lambda^2$, và $\pi_2$ là đơn ánh trên $\Lambda^2$. Trong hai biến, $(x_1 + x_2)^2 = (x_1^2 + x_2^2) + 2 x_1 x_2 = m_2 + 2 m_{11}$. Vậy $m_1^2 = m_2 + 2 m_{11}$ trong $\Lambda$. Trong một biến, cùng phép tính đó cho $x_1^2 = m_2(x_1)$ và làm mất số hạng $2 m_{11}$. Đó là lý do ta cần hai biến.

Với một tích bậc $3$, ta dùng ba biến. Trong ba biến, $m_1 m_{11}$ có đơn thức $x_1^2 x_2$ một lần (từ $x_1 \cdot x_1 x_2$) và đơn thức $x_1 x_2 x_3$ ba lần. Vậy $m_1 m_{11} = m_{21} + 3 m_{111}$. Đây là đẳng thức ở đầu mục.
:::

::: check chk:symf-ring
1. Những chuỗi nào sau đây thuộc $\Lambda$: $\sum_{i} x_i^2$, $\sum_{i} x_i^i$, $\sum_{i < j} (x_i + x_j)$?
2. Tính $m_1 m_2$ trong $\Lambda$. Phép tính này cần bao nhiêu biến?
3. Tìm một $f \in \Lambda^4$ khác 0 sao cho $\pi_3(f) = 0$, và cho biết vì sao không có $f \in \Lambda^3$ khác 0 nào có tính chất này.
:::
