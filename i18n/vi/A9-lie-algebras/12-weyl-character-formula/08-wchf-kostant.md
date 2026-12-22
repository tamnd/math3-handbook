---
title: "Hàm phân hoạch Kostant"
source: content/A9-lie-algebras/12-weyl-character-formula/08-wchf-kostant.md
source_hash: "18326e81"
translator: agent
reviewed_by: ""
---

Công thức Freudenthal cần các bội của mọi trọng cao hơn. Công thức Kostant cho trực tiếp một bội, như một tổng đan dấu của các giá trị của hàm phân hoạch $p$ trong @def:hwm-partition-function.

## Công thức

::: proposition prop:wchf-kostant (Công thức bội Kostant) {lean="none: needs the Weyl character formula and the partition function; Mathlib does not have the formula"}
Cho $\lambda \in \Lambda^+$ và $\mu \in \Lambda$. Khi đó
$$ m_\lambda(\mu) = \sum_{w \in W} \varepsilon(w)\, p\bigl(w(\lambda + \rho) - (\mu + \rho)\bigr) . $$ {#eq:wchf-kostant}
:::

::: proof
Ta làm việc trong vành $\mathcal{E}$ của @sec:wchf-character-formula. Theo @thm:wchf-character-formula và @lem:wchf-verma-character ta có thể chia cho $D$, và @eq:wchf-partition cho
$$ \operatorname{ch} L(\lambda) = D^{-1}A_{\lambda + \rho} = \sum_{w \in W}\sum_{\gamma \in Q^+} \varepsilon(w)p(\gamma)\, e^{w(\lambda + \rho) - \rho - \gamma} . $$
Số mũ là $\mu$ khi và chỉ khi $\gamma = w(\lambda + \rho) - (\mu + \rho)$. Nếu vectơ này không thuộc $Q^+$, thì giá trị của $p$ tại nó là $0$. Vậy hệ số của $e^\mu$ là vế phải của @eq:wchf-kostant.
:::

Số hạng với $w = 1$ là $p(\lambda - \mu)$, bội của $\mu$ trong $M(\lambda)$. Các số hạng khác hiệu chỉnh nó. Theo ngôn ngữ môđun chúng thuộc về các môđun Verma khác trong @eq:wchf-verma-sum.

## Trường hợp $A_2$

Theo @eq:hwm-partition-a2, $p(a\alpha_1 + b\alpha_2) = \min(a, b) + 1$ với các số nguyên $a, b \geq 0$. Vậy $p(\alpha_1 + \alpha_2) = 2$ và $p(2\alpha_1 + 2\alpha_2) = 3$ (@fig:wchf-kostant).

::: figure fig:wchf-kostant {fig=a9-wchf-kostant width=0.95}
Các tổng những nghiệm dương của $A_2$ mà $p$ đếm. Bên trái, hai cách viết $\alpha_1 + \alpha_2$. Bên phải, ba cách viết $2\alpha_1 + 2\alpha_2$. Mỗi đường đi từ $0$ đến tổng. Thứ tự của các mũi tên không quan trọng, nên mỗi họ được vẽ theo một thứ tự.
:::

::: example ex:wchf-kostant-adjoint (Hai trọng của môđun phụ hợp)
Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $\lambda = (1, 1)$, nên $\lambda + \rho = 2\rho$ với $\rho = \alpha_1 + \alpha_2$. Sáu điểm $w(2\rho)$ là các nghiệm nhân đôi.

Với $\mu = 0$ ta cần $p(w(2\rho) - \rho)$. Với $w = 1$ nó là $p(\rho) = 2$. Các điểm tiếp theo là $2\alpha_1 - \rho = \alpha_1 - \alpha_2$ và $2\alpha_2 - \rho$, chúng không thuộc $Q^+$. Vậy chỉ một số hạng khác $0$, và $m_\lambda(0) = 2$.

Với $\mu = -\rho$ ta cần $p(w(2\rho))$. Với $w = 1$ đây là $p(2\alpha_1 + 2\alpha_2) = 3$. Hai phép phản xạ $s_1$, $s_2$ cho $2\alpha_2$ và $2\alpha_1$, với $p = 1$ và dấu $-$. Ba điểm còn lại là âm. Vậy $m_\lambda(-\rho) = 3 - 1 - 1 = 1$, đúng như phải có theo tính đối xứng dưới $W$.
:::

Ví dụ cho thấy cách dùng tốt công thức. Câu trả lời chỉ phụ thuộc vào quỹ đạo của $\mu$, và với một $\mu$ trội ít số hạng khác $0$.

## Một công thức truy hồi cho hàm phân hoạch

Lấy $\lambda = 0$ trong @eq:wchf-kostant, với $\mu = -\gamma$. Môđun $L(0)$ chỉ có trọng $0$. Vậy với $\gamma \in Q^+$ và $\gamma \neq 0$
$$ p(\gamma) = -\sum_{w \neq 1} \varepsilon(w)\, p\bigl(\gamma - (\rho - w\rho)\bigr) . $$ {#eq:wchf-partition-recursion}
Với $A_2$ năm vectơ $\rho - w\rho$ với $w \neq 1$ là $\alpha_1$, $\alpha_2$, $2\alpha_1 + \alpha_2$, $\alpha_1 + 2\alpha_2$ và $2\alpha_1 + 2\alpha_2$. Các dấu của năm số hạng trong @eq:wchf-partition-recursion là $+, +, -, -, +$. Với $\gamma = \alpha_1 + \alpha_2$ điều này cho $p(\gamma) = p(\alpha_2) + p(\alpha_1) = 2$.

Số số hạng trong công thức Kostant là $\lvert W\rvert$. Với $E_8$ số này là $696729600$, nên ở đó công thức Freudenthal là công cụ tốt hơn. Điểm mạnh của công thức Kostant là nó tường minh. @exr:wchf-kostant-source dùng nó để tìm mọi bội với $\mathfrak{sl}_3$.

::: check chk:wchf-kostant
1. Viết công thức Kostant với $\mathfrak{sl}_2$ và kiểm tra rằng $m_\lambda(\mu)$ là $1$ hoặc $0$.
2. Tìm $m_\lambda(0)$ với $\mathfrak{sl}_3$ và $\lambda = k\rho$ với một số nguyên $k \geq 0$.
:::
