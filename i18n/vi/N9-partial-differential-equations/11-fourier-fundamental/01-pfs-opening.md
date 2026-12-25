---
title: "Từ tích đến phương trình"
source: content/N9-partial-differential-equations/11-fourier-fundamental/01-pfs-opening.md
source_hash: "6e22149b"
translator: agent
reviewed_by: ""
---

## Phép chia

Cho $P(z) = \sum_{|\alpha| \le m} a_\alpha z^\alpha$ là một đa thức theo $z \in \mathbb{C}^n$ với hệ số phức, và cho $P(\partial) = \sum_{|\alpha| \le m} a_\alpha \partial^\alpha$ là toán tử có các hệ số này. Một sóng $e^{2\pi i x \cdot \xi}$ là hàm riêng của mọi phép lấy đạo hàm, và $P(\partial) e^{2\pi i x \cdot \xi} = P(2\pi i \xi) \, e^{2\pi i x \cdot \xi}$. Theo @prop:tdis-rules, phép biến đổi đưa toán tử thành một tích:
$$ \widehat{P(\partial) u}(\xi) = P(2\pi i \xi) \, \hat u(\xi) \qquad \text{với } u \in \mathcal{S}'(\mathbb{R}^n) . $$ {#eq:pfs-symbol}
Ta gọi hàm $P(2\pi i \xi)$ là *ký hiệu* của $P(\partial)$. Vậy $P(\partial)u = f$ trở thành phép chia $\hat u = \hat f / P(2\pi i \xi)$. Có hai điều có thể hỏng.

Thứ nhất, ký hiệu có thể có không điểm thực. Với toán tử Laplace, ký hiệu là $-4\pi^2|\xi|^2$, có một không điểm. Với toán tử sóng $\partial_t^2 - \Delta$ và các biến đối ngẫu $(\xi, \tau)$, ký hiệu là $4\pi^2(|\xi|^2 - \tau^2)$, triệt tiêu trên một mặt nón. Gần một không điểm, nghịch đảo có thể không khả tích.

Thứ hai, nghiệm có thể tăng nhanh. Biến đổi của $u$ chỉ tồn tại khi $u$ ôn hòa. Phương trình $u' - u = 0$ trên đường thẳng có các nghiệm $ce^x$, và với $c \ne 0$, phép biến đổi không thấy chúng.

Với nhiệt và sóng, ta chỉ biến đổi theo $x$ và giải một phương trình vi phân thường theo $t$. Với toán tử tổng quát, ta rời khỏi các điểm thực trong @sec:pfs-malgrange.

## Nghiệm cơ bản và dấu của chúng

Một [[pde-fundamental-solution|nghiệm cơ bản]] của $P(\partial)$ là một $E \in \mathcal{D}'(\mathbb{R}^n)$ với $P(\partial)E = \delta$ (@def:lcvx-fundamental). Với $f \in C_c^\infty(\mathbb{R}^n)$, hàm $E * f$ trơn và là nghiệm của $P(\partial)(E * f) = f$ (@prop:lcvx-solve). Nếu $E$ ôn hòa thì $P(2\pi i \xi) \hat E = 1$.

Dấu phụ thuộc vào toán tử, và các cuốn sách dùng dấu khác nhau cho toán tử Laplace:

| Cuốn | Toán tử | Nghiệm cơ bản trong $\mathbb{R}^3$ | Trong $\mathbb{R}^2$ |
| --- | --- | --- | --- |
| N7 | $\Delta$ | $-\frac{1}{4\pi\lvert x\rvert}$ | $\frac{1}{2\pi} \log\lvert x\rvert$ |
| N8 và N9 | $-\Delta$ | $\Phi(x) = \frac{1}{4\pi\lvert x\rvert}$ | $\Phi(x) = -\frac{1}{2\pi} \log\lvert x\rvert$ |

Trong chương này, $\Phi$ luôn ứng với $-\Delta$, nên $-\Delta\Phi = \delta$. Với các phương trình tiến hóa, ta lấy các toán tử $\partial_t - \Delta$ và $\partial_t^2 - \Delta$, vì khi đó các nghiệm là dương.

::: example ex:pfs-oscillator (Toán tử có hai không điểm)
Cho $P(\partial) = \frac{d^2}{dx^2} + 1$ trên đường thẳng. Ký hiệu $1 - 4\pi^2\xi^2$ triệt tiêu tại $\xi = \pm\frac{1}{2\pi}$. Ở đây ta dùng một phương trình vi phân thường. Cho $H$ là hàm chỉ thị của $(0, \infty)$ và $E = H(x) \sin x$. Khi đó $E' = H(x) \cos x$ vì $\sin 0 = 0$, và $E'' = \delta - H(x) \sin x$ vì $\cos 0 = 1$. Vậy $E'' + E = \delta$.

Hàm $E$ là chuyển động của một vật dao động đứng yên cho đến khi nhận một cú đẩy đơn vị tại thời điểm $0$. Đây không phải là nghiệm cơ bản duy nhất. Ta có thể cộng thêm $a \cos x + b \sin x$, và hàm $\frac12 \sin|x| = E - \frac12 \sin x$ là hàm chẵn.
:::

## Một bổ đề về phép thử

Toán tử $P(-\partial) = \sum a_\alpha (-1)^{|\alpha|} \partial^\alpha$ là chuyển vị của $P(\partial)$: ta có $\langle P(\partial)u, \varphi \rangle = \langle u, P(-\partial)\varphi \rangle$. *Giá* của $u$ là phần bù của tập mở lớn nhất mà trên đó $u$ bằng $0$.

::: lemma lem:pfs-testing (Thử bằng một hàm tịnh tiến) {lean="none: Mathlib has distributions but no smoothness of a distribution tested against translates of a test function"}
Cho $F \in \mathcal{D}'(\mathbb{R}^n)$ và $\varphi \in C_c^\infty(\mathbb{R}^n)$, và đặt $\psi(y) = \langle F, \varphi(y + \cdot) \rangle$ với $y \in \mathbb{R}^n$.

1. Hàm $\psi$ trơn, và $P(-\partial)\psi(y) = \langle P(\partial)F, \varphi(y + \cdot) \rangle$. Nếu $P(\partial)F = \delta$ thì $P(-\partial)\psi = \varphi$.
2. Giá của $\psi$ nằm trong tập đóng $\{ a - b : a \in \operatorname{supp} \varphi, \ b \in \operatorname{supp} F \}$.
:::

::: proof
*Phần 1.* Cho $\check F$ là phân bố phản xạ, $\langle \check F, \chi \rangle = \langle F, \chi(-\cdot) \rangle$. Khi đó $\psi(y) = \langle \check F, \varphi(y - \cdot) \rangle = (\check F * \varphi)(y)$. Theo @prop:lcvx-solve, hàm này trơn, và ta có thể chuyển mỗi đạo hàm sang $\varphi$. Vậy $P(-\partial)\psi(y) = \langle F, (P(-\partial)\varphi)(y + \cdot) \rangle$, tức là $\langle P(\partial)F, \varphi(y + \cdot) \rangle$. Khi $P(\partial)F = \delta$, đây là $\varphi(y)$.

*Phần 2.* Giá của $\varphi(y + \cdot)$ là $\operatorname{supp} \varphi - y$. Nếu tập này không giao với $\operatorname{supp} F$ thì $\psi(y) = 0$. Nếu có giao thì $y = a - b$ với $a \in \operatorname{supp} \varphi$ và $b \in \operatorname{supp} F$. Tập các hiệu này đóng, vì $\operatorname{supp} \varphi$ compact. Thật vậy, từ $a_j - b_j \to y$ và $a_j \to a$ với một dãy con, ta suy ra $b_j \to a - y \in \operatorname{supp} F$.
:::

::: check chk:pfs-opening
1. Với những số thực $q$ nào thì ký hiệu của $-\Delta + q$ trên $\mathbb{R}^n$ không có không điểm thực?
2. Cho $E$ là nghiệm cơ bản của $\frac{d^2}{dx^2} + 1$ trong @ex:pfs-oscillator. Với $f = \mathbf{1}_{[0, \pi]}$, ta được hàm $u = E * f$ nào tại $x > \pi$?
3. Cho $E$ là một nghiệm cơ bản của $P(\partial)$. Hãy cho một nghiệm cơ bản của $3P(\partial)$, và một nghiệm cơ bản của $P(-\partial)$.
:::
