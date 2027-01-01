---
title: "Hai bộ biến"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/06-hinn-coproduct.md
source_hash: "1f214afb"
translator: agent
reviewed_by: ""
---

Một hàm đối xứng không quan tâm đến tên các biến của nó. Vậy ta có thể đặt vào $f \in \Lambda$ cả các biến $x_1, x_2, \dots$ lẫn các biến $y_1, y_2, \dots$ cùng một lúc. Để làm việc này, ta đánh số hợp của hai bộ biến thành một dãy $w_1, w_2, \dots$ bằng một song ánh nào đó. Sau đó thế vào $f$. Kết quả $f(x, y)$ nằm trong $\mathbb{Z}[\![x, y]\!]$, và đoạn sau chỉ ra rằng nó không phụ thuộc vào song ánh đã chọn.

Viết $f = \sum_\lambda c_\lambda m_\lambda$. Một đơn thức $x^\alpha y^\beta$ là ảnh của một đơn thức $w^\gamma$, trong đó $\gamma$ liệt kê các thành phần của $\alpha$ và $\beta$ theo một thứ tự nào đó. Hệ số của $w^\gamma$ trong $f$ là $c_\lambda$, trong đó $\lambda$ là $\gamma$ sau khi sắp lại. Dạng đã sắp của $\gamma$ là phân hoạch $\alpha \cup \beta$ có các phần là các thành phần khác 0 của $\alpha$ và của $\beta$ gộp lại. Vậy hệ số của $x^\alpha y^\beta$ trong $f(x, y)$ là $c_{\alpha \cup \beta}$, với mọi cách đánh số. Một phép đổi tên các biến là một đẳng cấu vành, nên $f \mapsto f(x, y)$ là một đồng cấu vành.

Chẳng hạn, lấy $\lambda = (2, 1)$. Các đơn thức $x^\alpha y^\beta$ với $\alpha \cup \beta = (2, 1)$ chia thành bốn nhóm: cả hai số mũ đều ở $x$, cả hai đều ở $y$, số mũ $2$ ở $x$ và số mũ $1$ ở $y$, hoặc ngược lại. Vậy $m_{21}(x, y) = m_{21}(x) + m_2(x) m_1(y) + m_1(x) m_2(y) + m_{21}(y)$. Cùng lập luận đó trong trường hợp tổng quát cho

$$ m_\lambda(x, y) = \sum_{\mu \cup \nu = \lambda} m_\mu(x) \, m_\nu(y) , $$ {#eq:hinn-m-coproduct}

lấy tổng theo các cặp phân hoạch $(\mu, \nu)$ mà các phần của chúng gộp lại là các phần của $\lambda$. Cặp $(\mu, \nu)$ với $\mu$ là $\alpha$ sau khi sắp lại và $\nu$ là $\beta$ sau khi sắp lại là cặp duy nhất chứa $x^\alpha y^\beta$. Đây là một tổng hữu hạn. Vậy với mọi $f \in \Lambda$, chuỗi $f(x, y)$ là một tổng hữu hạn $\sum_i a_i(x) b_i(y)$ với $a_i, b_i \in \Lambda$.

## Tích của hai dạng

Gọi $\Lambda \otimes \Lambda$ là tập các tổng hữu hạn $\sum_i a_i(x) b_i(y)$ với $a_i, b_i \in \Lambda$; đó là một vành con của $\mathbb{Z}[\![x, y]\!]$. Nó là bao tuyến tính của các tích $m_\mu(x) m_\nu(y)$. Các tích này độc lập tuyến tính theo @lem:hinn-independent, nên chúng tạo thành một $\mathbb{Z}$-cơ sở. Theo cùng cách, các tích $h_\rho(x) h_\sigma(y)$ tạo thành một $\mathbb{Z}$-cơ sở khác. Đây là bức tranh của A2, ở đó @thm:tp-basis xây dựng một cơ sở của một [[tensor-product|tích tensor]] từ các cơ sở của các nhân tử, và các đa thức theo hai bộ biến là mô hình của tích tensor của hai vành đa thức. Ở đây $a(x) b(y)$ đóng vai trò của $a \otimes b$. Với hệ số hữu tỉ, ta được $\Lambda_{\mathbb{Q}} \otimes \Lambda_{\mathbb{Q}}$ theo cùng cách.

Trên $\Lambda \otimes \Lambda$, ta định nghĩa một dạng song tuyến tính, cũng viết là $\langle \cdot , \cdot \rangle$, bằng các giá trị của nó trên hai cơ sở:

$$ \langle h_\rho(x) h_\sigma(y), \, m_\mu(x) m_\nu(y) \rangle = \langle h_\rho, m_\mu \rangle \, \langle h_\sigma, m_\nu \rangle . $$

Khai triển $a, c$ và $b, d$ theo các cơ sở này. Theo tính song tuyến tính, $\langle a(x) b(y), c(x) d(y) \rangle = \langle a, c \rangle \langle b, d \rangle$ với mọi $a, b, c, d \in \Lambda$. Nói bằng lời: ta ghép các phần theo $x$ với nhau và các phần theo $y$ với nhau, rồi nhân các kết quả. Đây là tích của hai dạng.

::: theorem thm:hinn-coproduct (Phép đối nhân liên hợp với phép nhân) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mọi $f, g, w \in \Lambda$,

$$ \langle f(x, y), \, g(x) w(y) \rangle = \langle f, \, g w \rangle . $$ {#eq:hinn-coproduct}

Điều tương tự đúng với $f, g, w \in \Lambda_{\mathbb{Q}}$.
:::

::: proof
Cả hai vế đều tuyến tính theo $f$, và cả hai đều song tuyến tính theo $(g, w)$. Vậy chỉ cần xét $f = h_\lambda$, $g = m_\mu$ và $w = m_\nu$. Đặt $r = \ell(\lambda)$.

Mỗi đơn thức bậc $j$ theo các biến $x$ và $y$ tách thành một đơn thức bậc $a$ theo $x$ và một đơn thức bậc $j - a$ theo $y$. Vậy $h_j(x, y) = \sum_{a=0}^{j} h_a(x) h_{j-a}(y)$. Lấy tích theo các phần của $\lambda$:

$$ h_\lambda(x, y) = \sum_{\alpha + \beta = \lambda} h_{\alpha_1}(x) \cdots h_{\alpha_r}(x) \, h_{\beta_1}(y) \cdots h_{\beta_r}(y) , $$

lấy tổng theo các cặp dãy $\alpha, \beta \in \mathbb{N}^r$ với $\alpha_i + \beta_i = \lambda_i$ với mọi $i$. Tích $h_{\alpha_1} \cdots h_{\alpha_r}$ là $h_\rho$ với $\rho$ là $\alpha$ sau khi sắp lại. Theo định nghĩa của dạng, số hạng ứng với $(\alpha, \beta)$ ghép với $m_\mu(x) m_\nu(y)$ cho $1$ nếu $\alpha$ sắp lại thành $\mu$ và $\beta$ sắp lại thành $\nu$, và cho $0$ trong các trường hợp khác. Vậy vế trái đếm các cặp $(\alpha, \beta)$ với $\alpha + \beta = \lambda$, $\alpha$ sau khi sắp lại bằng $\mu$, và $\beta$ sau khi sắp lại bằng $\nu$.

Vế phải $\langle h_\lambda, m_\mu m_\nu \rangle$ là hệ số của $x^\lambda$ trong $m_\mu m_\nu$. Một số hạng $x^\lambda$ của tích là một cặp đơn thức $x^\alpha$ của $m_\mu$ và $x^\beta$ của $m_\nu$ với $\alpha + \beta = \lambda$. Cả $\alpha$ lẫn $\beta$ đều bằng 0 sau vị trí $r$. Vậy vế phải đếm cùng các cặp đó.

Với $\Lambda_{\mathbb{Q}}$, cùng phép rút gọn đó vẫn dùng được, vì các $h_\lambda$ và các $m_\mu$ cũng là các cơ sở trên $\mathbb{Q}$.
:::

Vậy phép nhân và việc tách thành hai bộ biến liên hợp với nhau. Nếu $f(x, y) = \sum_i a_i(x) b_i(y)$, thì định lý trở thành

$$ \langle f, g w \rangle = \sum_i \langle a_i, g \rangle \, \langle b_i, w \rangle . $$

Có ba cách tách đáng nhớ. Mỗi đơn thức của $p_n(x, y)$ là một lũy thừa của một biến, nên $p_n(x, y) = p_n(x) + p_n(y)$. Từ chứng minh trên, $h_n(x, y) = \sum_{a + b = n} h_a(x) h_b(y)$. Theo cùng cách, một đơn thức không chứa bình phương nào theo $x$ và $y$ tách thành hai đơn thức không chứa bình phương nào, nên $e_n(x, y) = \sum_{a + b = n} e_a(x) e_b(y)$.

::: example ex:hinn-coproduct-check (Một phép kiểm tra ở bậc 2) {lean="none: một ví dụ tính cụ thể"}
Lấy $f = h_{11}$, $g = w = m_1$. Vì $m_1^2 = m_2 + 2 m_{11}$, vế phải là $\langle h_{11}, m_1^2 \rangle = 2$. Ở vế trái, $h_{11}(x, y) = (h_1(x) + h_1(y))^2 = h_{11}(x) + 2 h_1(x) h_1(y) + h_{11}(y)$. Chỉ có số hạng ở giữa ghép được với $m_1(x) m_1(y)$, và nó cho $2 \langle h_1, m_1 \rangle^2 = 2$.
:::

Nhân Cauchy của @sec:hinn-kernel khớp với bức tranh này. Đó là một chuỗi trong $\mathbb{Z}[\![x, y]\!]$ có dạng $\sum_\lambda u_\lambda(x) v_\lambda(y)$, một tổng vô hạn mà phần có song bậc $(n, n)$ của nó, với mỗi $n$, là một tổng hữu hạn trong $\Lambda \otimes \Lambda$. @thm:hinn-dual-bases nói rằng các phần có song bậc $(n, n)$ của nó là cùng một phần tử với mọi cặp cơ sở đối ngẫu.

::: check chk:hinn-coproduct
1. Viết $m_{211}(x, y)$ bằng @eq:hinn-m-coproduct. Có bao nhiêu số hạng?
2. Dùng $p_n(x, y) = p_n(x) + p_n(y)$ và @eq:hinn-coproduct để chỉ ra rằng $\langle p_n, g w \rangle = 0$ nếu $g$ và $w$ thuần nhất có bậc dương.
3. Tính $\langle h_{21}, m_1 m_2 \rangle$ theo hai cách: từ hệ số của $x^{(2,1)}$ trong $m_1 m_2$, và từ $h_{21}(x, y)$.
:::
