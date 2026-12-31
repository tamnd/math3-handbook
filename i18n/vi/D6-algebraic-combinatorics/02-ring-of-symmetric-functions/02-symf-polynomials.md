---
title: "Đa thức đối xứng"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/02-symf-polynomials.md
source_hash: "481cfd1f"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với một số biến cố định $n \ge 1$. Mục này định nghĩa các đa thức đối xứng theo $x_1, \dots, x_n$ và tìm một cơ sở thứ nhất của chúng. Mọi hệ số là số nguyên.

## Tác động của nhóm đối xứng

Một đơn thức theo $x_1, \dots, x_n$ là $x^\alpha = x_1^{\alpha_1} x_2^{\alpha_2} \cdots x_n^{\alpha_n}$, trong đó số mũ $\alpha = (\alpha_1, \dots, \alpha_n)$ là một vectơ gồm các số nguyên $\alpha_i \ge 0$. Bậc của đơn thức là $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$. Một hoán vị $\sigma$ trong [[symmetric-group|nhóm đối xứng]] $S_n$ tác động lên [[polynomial-ring|vành đa thức]] $\mathbb{Z}[x_1, \dots, x_n]$ theo quy tắc $\sigma \cdot x_i = x_{\sigma(i)}$. Quy tắc này mở rộng theo đúng một cách thành một đồng cấu vành, và

$$ \sigma \cdot x^\alpha = x_{\sigma(1)}^{\alpha_1} \cdots x_{\sigma(n)}^{\alpha_n} . $$

Vậy $\sigma$ chuyển số mũ $\alpha_i$ từ vị trí $i$ đến vị trí $\sigma(i)$. Ví dụ, chuyển vị $(1\,2)$ biến $x_1^2 x_2 x_3^5$ thành $x_2^2 x_1 x_3^5$. Quy tắc này cho một tác động, vì $(\sigma \tau) \cdot x_i = x_{\sigma(\tau(i))} = \sigma \cdot (\tau \cdot x_i)$. Mỗi $\sigma$ tác động như một tự đẳng cấu vành có nghịch đảo là $\sigma^{-1}$, và nó giữ nguyên bậc của mỗi đơn thức.

::: definition def:symf-symmetric-polynomial (Đa thức đối xứng) {lean="none: Mathlib có MvPolynomial.IsSymmetric và symmetricSubalgebra; liên kết còn chờ người làm phần Lean"}
Một đa thức $f \in \mathbb{Z}[x_1, \dots, x_n]$ là đối xứng nếu $\sigma \cdot f = f$ với mọi $\sigma \in S_n$. Các đa thức đối xứng tạo thành tập $\Lambda_n$. Với $d \ge 0$, tập $\Lambda_n^d$ gồm các đa thức đối xứng thuần nhất bậc $d$, cùng với $0$.
:::

Vì mỗi $\sigma$ là một đồng cấu vành, tổng và tích của các đa thức đối xứng là đối xứng. Vậy $\Lambda_n$ là một vành con của $\mathbb{Z}[x_1, \dots, x_n]$, và nó chứa các số nguyên. Vì $\sigma$ giữ nguyên bậc, một đa thức là đối xứng khi và chỉ khi mỗi thành phần thuần nhất của nó là đối xứng. Vậy $\Lambda_n$ là tổng trực tiếp của các nhóm $\Lambda_n^d$, và $\Lambda_n^d \Lambda_n^e \subseteq \Lambda_n^{d+e}$.

Các đa thức $x_1 + x_2 + x_3$ và $x_1 x_2 x_3$ thuộc $\Lambda_3$. Đa thức $x_1^2 x_2$ không thuộc $\Lambda_3$: chuyển vị $(2\,3)$ biến nó thành $x_1^2 x_3$. Tích các hiệu $v = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$ cũng không đối xứng. Một chuyển vị đổi dấu của $v$, còn hoán vị vòng quanh $(1\,2\,3)$ giữ nguyên $v$. Nhưng $v^2$ là đối xứng. Lý thuyết Galois trong A5 gặp cùng các đa thức này, và chương này không cần gì từ lý thuyết đó.

## Hệ số và quỹ đạo

Ta viết $f = \sum_\alpha c_\alpha x^\alpha$. Khi đó $\sigma \cdot f$ có hệ số $c_\alpha$ tại đơn thức $\sigma \cdot x^\alpha$. Vậy $f$ là đối xứng khi và chỉ khi $c_\alpha = c_\beta$ với mọi cặp số mũ $\alpha$ và $\beta$ là sắp xếp lại của nhau. Nói cách khác, hệ số là hằng trên mỗi quỹ đạo của $S_n$ trên các đơn thức.

Mỗi quỹ đạo chứa đúng một đơn thức có số mũ không tăng: ta sắp xếp các thành phần của $\alpha$. Số mũ đã sắp xếp này là một [[integer-partition|phân hoạch]] $\lambda$ có nhiều nhất $n$ phần khác 0, được thêm các số 0 vào cuối cho đến độ dài $n$. Vậy các quỹ đạo của đơn thức tương ứng với các phân hoạch $\lambda$ sao cho $\ell(\lambda) \le n$.

Với một $\lambda$ như vậy, đa thức đối xứng đơn thức $m_\lambda(x_1, \dots, x_n)$ là tổng của mọi đơn thức khác nhau $x^\alpha$ có số mũ $\alpha$ là một sắp xếp lại của $(\lambda_1, \dots, \lambda_n)$. Mỗi đơn thức của quỹ đạo xuất hiện một lần. Nếu $\ell(\lambda) > n$, ta đặt $m_\lambda(x_1, \dots, x_n) = 0$.

::: example ex:symf-orbit-21 (Một quỹ đạo gồm sáu đơn thức) {lean="none: một ví dụ tính cụ thể"}
Trong ba biến, quỹ đạo của $x_1^2 x_2$ có sáu đơn thức, mỗi đơn thức ứng với một cách đặt các số mũ $2$ và $1$ lên hai trong ba biến:

$$ m_{21}(x_1, x_2, x_3) = x_1^2 x_2 + x_1^2 x_3 + x_2^2 x_1 + x_2^2 x_3 + x_3^2 x_1 + x_3^2 x_2 . $$

@fig:symf-orbit vẽ các đơn thức này. Hai chuyển vị $(1\,2)$ và $(2\,3)$ nối chúng thành một hình lục giác. Trong bốn biến, quỹ đạo có mười hai đơn thức. Trong trường hợp tổng quát, $m_\lambda(x_1, \dots, x_n)$ có $n! / \big( (n - \ell(\lambda))! \prod_i m_i(\lambda)! \big)$ đơn thức, vì nhóm con ổn định của số mũ đã sắp xếp hoán vị các vị trí của các thành phần bằng nhau.
:::

::: figure fig:symf-orbit {fig=d6-symf-orbit width=0.6}
Sáu đơn thức của $m_{21}(x_1, x_2, x_3)$. Một đoạn thẳng nối hai đơn thức khi chuyển vị $(1\,2)$ hoặc $(2\,3)$ đổi chỗ hai đơn thức đó. Đơn thức được đánh dấu là $x_1^2 x_2$, đơn thức duy nhất có số mũ $(2, 1, 0)$ không tăng.
:::

::: proposition prop:symf-monomial-basis (Cơ sở đơn thức) {lean="none: Mathlib có msymm, nhưng không có phát biểu rằng các msymm tạo thành một cơ sở"}
Các đa thức $m_\lambda(x_1, \dots, x_n)$ với $\ell(\lambda) \le n$ tạo thành một cơ sở của $\Lambda_n$ như một nhóm abel tự do. Các đa thức có $\lvert \lambda \rvert = d$ tạo thành một cơ sở của $\Lambda_n^d$. Vậy $\Lambda_n^d$ là tự do có hạng bằng số phân hoạch của $d$ thành nhiều nhất $n$ phần.
:::

::: proof
Cho $f = \sum_\alpha c_\alpha x^\alpha$ là đối xứng. Với mỗi phân hoạch $\lambda$ sao cho $\ell(\lambda) \le n$, gọi $c_\lambda$ là hệ số của $x^\lambda = x_1^{\lambda_1} \cdots x_n^{\lambda_n}$. Theo tiêu chuẩn quỹ đạo, mọi đơn thức của quỹ đạo của $x^\lambda$ có hệ số $c_\lambda$ trong $f$. Các quỹ đạo phủ mọi đơn thức và không chồng lên nhau. Vậy

$$ f = \sum_{\ell(\lambda) \le n} c_\lambda \, m_\lambda(x_1, \dots, x_n) , $$

và tổng này hữu hạn, vì $f$ có hữu hạn đơn thức. Các hệ số trong một tổng như vậy là duy nhất: hệ số của $m_\lambda$ là hệ số của $x^\lambda$ trong tổng, vì các $\lambda$ khác nhau cho các quỹ đạo không giao nhau. Vậy các $m_\lambda$ tạo thành một cơ sở. Nếu $f$ thuần nhất bậc $d$, thì chỉ các phân hoạch của $d$ xuất hiện, và điều này cho cơ sở của $\Lambda_n^d$.
:::

Theo ngôn ngữ của Chương 1, hạng của $\Lambda_n^d$ là số phân hoạch của $d$ có biểu đồ với nhiều nhất $n$ hàng. Với $d \le n$, đây là số $p(d)$ của mọi phân hoạch của $d$.

::: check chk:symf-polynomials
1. Những đa thức nào sau đây thuộc $\Lambda_3$: $x_1 x_2 + x_2 x_3 + x_3 x_1$, $x_1^2 x_2 + x_2^2 x_3 + x_3^2 x_1$, $(x_1 + x_2)(x_2 + x_3)(x_3 + x_1)$?
2. Đa thức $m_{221}(x_1, x_2, x_3, x_4)$ có bao nhiêu đơn thức?
3. Hạng của $\Lambda_2^4$ là bao nhiêu? Liệt kê một cơ sở.
:::
