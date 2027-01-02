---
title: "Các quy tắc Pieri"
source: content/D6-algebraic-combinatorics/04-schur-functions/06-schf-pieri.md
source_hash: "79440066"
translator: agent
reviewed_by: ""
---

**Các quy tắc Pieri** nhân một hàm Schur với $h_k$ hoặc với $e_k$. Trước hết ta xem câu trả lời trong một ví dụ. Lấy $\mu = (2, 1)$ và $k = 2$. Các phân hoạch $\lambda$ sao cho $\lambda/(2, 1)$ là một dải ngang gồm hai ô là $(4, 1)$, $(3, 2)$, $(3, 1, 1)$ và $(2, 2, 1)$. Đây là bốn phân hoạch $\lambda$ của ví dụ đã tính trong @sec:schf-alternants. @fig:schf-strips cho bốn dải này.

::: figure fig:schf-strips {fig=d6-schf-strips width=0.9}
Bốn dải ngang gồm hai ô trên hình dạng $(2, 1)$. Các ô trắng tạo thành $(2, 1)$, và hai ô tô đậm tạo thành dải. Các nhãn cho biết các hình dạng $(4, 1)$, $(3, 2)$, $(3, 1, 1)$ và $(2, 2, 1)$. Không có hai ô tô đậm nào nằm trong cùng một cột.
:::

::: theorem thm:schf-pieri (Các quy tắc Pieri) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $\mu$ là một phân hoạch và $k \ge 0$. Trong $\Lambda$,

$$ s_\mu \, h_k = \sum_{\lambda} s_\lambda , \qquad s_\mu \, e_k = \sum_{\nu} s_\nu , $$ {#eq:schf-pieri}

trong đó $\lambda$ chạy qua các phân hoạch sao cho $\lambda/\mu$ là một dải ngang gồm $k$ ô. Trong tổng thứ hai, $\nu$ chạy qua các phân hoạch sao cho $\nu/\mu$ là một dải dọc gồm $k$ ô. Theo $n$ biến, điều này cũng đúng với mọi $n \ge 1$, khi các tổng chỉ lấy theo $\ell(\lambda) \le n$ và $\ell(\nu) \le n$.
:::

::: proof
Trước hết cho $n \ge 1$ và làm việc theo $x_1, \dots, x_n$. Nếu $\ell(\mu) > n$, thì $s_\mu = 0$ theo @lem:schf-first-column, và mọi $\lambda \supseteq \mu$ có $\ell(\lambda) > n$, nên cả hai vế đều bằng $0$. Nếu $\ell(\mu) \le n$, chia @eq:schf-alternant-pieri-h cho $a_\delta$ và dùng @thm:schf-bialternant. Ta được quy tắc theo $n$ biến. Quy tắc cho $e_k$ cũng vậy.

Giờ cho $d = \lvert \mu \rvert + k$ và $n \ge d$. Mọi $\lambda$ trong các tổng có $\ell(\lambda) \le \lvert \lambda \rvert = d \le n$, nên theo $n$ biến không có số hạng nào bị mất. Hai vế của mỗi quy tắc trong @eq:schf-pieri nằm trong $\Lambda^d$, và $\pi_n$ biến chúng thành hai vế của quy tắc theo $n$ biến. Theo @prop:symf-truncation, $\pi_n$ là đơn ánh trên $\Lambda^d$, nên hai vế bằng nhau trong $\Lambda$.
:::

Vậy $s_{21} h_2 = s_{41} + s_{32} + s_{311} + s_{221}$. Theo $n = 2$ biến, số hạng $s_{311}$ và số hạng $s_{221}$ biến mất, vì chúng có ba hàng.

Các quy tắc này lại chứa các công thức của @cor:schf-orthonormal. Bắt đầu từ $s_\varnothing = 1$ và lần lượt áp dụng quy tắc cho $h_{\mu_1}, \dots, h_{\mu_r}$. Các số hạng của $h_\mu$ là các xích dải ngang, nên $h_\mu = \sum_\lambda K_{\lambda\mu} s_\lambda$ theo @lem:ptab-strips. Với $e_k$, ta được các xích dải dọc. Phép chuyển vị biến một xích dải dọc kết thúc tại $\nu$ thành một xích dải ngang kết thúc tại $\nu'$. Vậy

$$ e_\mu = \sum_{\lambda \vdash \lvert \mu \rvert} K_{\lambda\mu} \, s_{\lambda'} . $$ {#eq:schf-e-in-s}

Định lý tiếp theo cũng cho **đẳng thức Cauchy đối ngẫu**.

::: theorem thm:schf-omega (Omega và đẳng thức Cauchy đối ngẫu) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mọi phân hoạch $\lambda$, $\omega(s_\lambda) = s_{\lambda'}$. Trong $\mathbb{Z}[\![x, y]\!]$,

$$ \sum_{\lambda} s_\lambda(x) \, s_{\lambda'}(y) = \prod_{i, j \ge 1} (1 + x_i y_j) . $$ {#eq:schf-dual-cauchy}
:::

::: proof
Cố định $d \ge 0$. Ánh xạ $\omega$ là một đồng cấu vành với $\omega(h_k) = e_k$ (@thm:symf-omega), nên $\omega(h_\mu) = e_\mu$. Áp dụng $\omega$ cho phần 3 của @cor:schf-orthonormal và so sánh với @eq:schf-e-in-s. Với mỗi $\mu \vdash d$, ta được

$$ \sum_{\lambda \vdash d} K_{\lambda\mu} \bigl( \omega(s_\lambda) - s_{\lambda'} \bigr) = 0 . $$

Theo @prop:schf-basis, ma trận $(K_{\lambda\mu})_{\lambda, \mu \vdash d}$ là tam giác với các số $1$ trên đường chéo đối với một thứ tự thích hợp của các phân hoạch, nên nó khả nghịch. Do đó $\omega(s_\lambda) = s_{\lambda'}$ với mỗi $\lambda \vdash d$.

Theo @eq:hinn-kernel-hm và @eq:schf-e-in-s,

$$ \prod_{i, j \ge 1} (1 + x_i y_j) = \sum_\mu e_\mu(x) \, m_\mu(y) = \sum_\lambda s_{\lambda'}(x) \sum_\mu K_{\lambda\mu} \, m_\mu(y) = \sum_\lambda s_{\lambda'}(x) \, s_\lambda(y) , $$

với @eq:schf-kostka ở bước cuối. Khi $\lambda$ chạy qua mọi phân hoạch, $\lambda'$ cũng vậy. Thay $\lambda$ bằng $\lambda'$, ta được @eq:schf-dual-cauchy. Mỗi hệ số là một tổng hữu hạn, như trong @thm:schf-cauchy.
:::

## Các hàm lệch qua toán tử liên hợp

Toán tử làm lệch $f^\perp$ của @def:hinn-skewing là toán tử liên hợp của phép nhân với $f$. Với $f = s_\mu$, nó cho các hàm Schur lệch.

::: theorem thm:schf-skew-adjoint (Hàm Schur lệch và toán tử làm lệch) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $\lambda$ và $\mu$ là hai phân hoạch. Với mọi $f \in \Lambda$,

$$ \langle s_{\lambda/\mu}, \, f \rangle = \langle s_\lambda, \, s_\mu f \rangle . $$ {#eq:schf-skew-adjoint}

Vậy $s_{\lambda/\mu} = s_\mu^\perp s_\lambda$, và $\omega(s_{\lambda/\mu}) = s_{\lambda'/\mu'}$. Cả hai khẳng định cũng đúng khi $\mu \not\subseteq \lambda$, và khi đó cả hai vế đều bằng $0$.
:::

::: proof
Cả hai vế của @eq:schf-skew-adjoint là $\mathbb{Z}$-tuyến tính theo $f$. Theo @cor:symf-complete-generators, các $h_\alpha$, với $\alpha$ chạy qua mọi phân hoạch, lập thành một $\mathbb{Z}$-cơ sở của $\Lambda$. Vậy chỉ cần lấy $f = h_\alpha$. Cho $\alpha = (\alpha_1, \dots, \alpha_r)$.

Vế trái. Dạng này đối xứng (@cor:hinn-isometry), nên $\langle g, h_\alpha \rangle$ là hệ số của $m_\alpha$ trong $g$, theo @def:hinn-hall-inner-product. Theo @prop:schf-symmetric, hệ số của $m_\alpha$ trong $s_{\lambda/\mu}$ là $K_{\lambda/\mu, \alpha}$, tức là số bảng Young có hình dạng $\lambda/\mu$ và trọng số $\alpha$. Nếu $\mu \not\subseteq \lambda$, vế trái bằng $0$.

Vế phải. Áp dụng @thm:schf-pieri $r$ lần. Khi đó $s_\mu h_{\alpha_1} \cdots h_{\alpha_r}$ là tổng của $s_\nu$ theo các xích $\mu = \nu^{(0)} \subseteq \dots \subseteq \nu^{(r)} = \nu$ sao cho $\nu^{(t)}/\nu^{(t-1)}$ là một dải ngang gồm $\alpha_t$ ô. Theo @cor:schf-orthonormal, $\langle s_\lambda, s_\mu h_\alpha \rangle$ là số các xích như vậy với $\nu = \lambda$. Nếu $\mu \not\subseteq \lambda$, không có xích nào như vậy. Nếu không, @lem:ptab-strips ghép các xích với các bảng Young có hình dạng $\lambda/\mu$ và trọng số $\alpha$. Vậy cả hai vế đều bằng $K_{\lambda/\mu, \alpha}$.

Theo @def:hinn-skewing và @eq:schf-skew-adjoint, $g = s_{\lambda/\mu} - s_\mu^\perp s_\lambda$ thỏa mãn $\langle g, f \rangle = 0$ với mọi $f \in \Lambda$. Lấy $f = g$. Dạng này xác định dương theo @cor:hinn-isometry, nên $g = 0$.

Với $\omega$, ta dùng các sự kiện: $\omega$ là một phép đẳng cự, một đồng cấu vành và là nghịch đảo của chính nó (@cor:hinn-isometry và @thm:symf-omega). Cùng với @thm:schf-omega, với mọi $f \in \Lambda$,

$$ \begin{aligned} \langle \omega(s_{\lambda/\mu}), f \rangle &= \langle s_{\lambda/\mu}, \omega f \rangle = \langle s_\lambda, s_\mu \, \omega f \rangle = \langle \omega s_\lambda, \, \omega(s_\mu) f \rangle \\ &= \langle s_{\lambda'}, s_{\mu'} f \rangle = \langle s_{\lambda'/\mu'}, f \rangle . \end{aligned} $$

Như trên, điều này cho $\omega(s_{\lambda/\mu}) = s_{\lambda'/\mu'}$. Chú ý rằng $\mu \subseteq \lambda$ khi và chỉ khi $\mu' \subseteq \lambda'$.
:::

Ví dụ, lấy $\lambda = (2, 1)$ và $\mu = (1)$. Hình dạng $\lambda/\mu$ có hai ô, một ô ở hàng $1$ và một ô ở hàng $2$, và chúng không chạm nhau. Một bảng Young đặt hai số bất kỳ vào hai ô này, nên $s_{21/1} = h_1^2 = s_2 + s_{11}$. Định lý cho cùng câu trả lời. Quy tắc Pieri nói rằng $s_1 s_2 = s_3 + s_{21}$ và $s_1 s_{11} = s_{21} + s_{111}$. Vậy $\langle s_{21}, s_1 s_\nu \rangle = 1$ với $\nu = (2)$ và với $\nu = (1, 1)$.

::: check chk:schf-pieri
1. Khai triển $s_{11} h_2$ và $s_{11} e_2$ bằng các quy tắc Pieri.
2. Những số hạng nào của $s_{21} h_2$ còn lại theo $n = 2$ biến?
3. Tính $s_{(3,1)/(1)}$ theo cơ sở Schur bằng @eq:schf-skew-adjoint.
:::
