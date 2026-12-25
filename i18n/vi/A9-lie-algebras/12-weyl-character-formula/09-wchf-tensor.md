---
title: "Tích tensor"
source: content/A9-lie-algebras/12-weyl-character-formula/09-wchf-tensor.md
source_hash: "b1abebbc"
translator: agent
reviewed_by: ""
---

Theo định lý Weyl $L(\lambda) \otimes L(\mu)$ là một tổng trực tiếp của các môđun $L(\tau)$. Các $\tau$ nào xuất hiện, và bao nhiêu lần? Với $\mathfrak{sl}_2$ công thức Clebsch-Gordan @eq:sltw-clebsch-gordan trả lời câu hỏi này. Bây giờ ta xét trường hợp tổng quát bằng các đặc trưng.

## Đọc ra các hạng tử trực tiếp

Cho $V$ là một môđun hữu hạn chiều, và cho $n_\tau$ là số các hạng tử trực tiếp $L(\tau)$ trong một phân tích của $V$. Theo công thức đặc trưng
$$ A_\rho \cdot \operatorname{ch} V = \sum_{\tau \in \Lambda^+} n_\tau A_{\tau + \rho} . $$ {#eq:wchf-decompose}
Mỗi $A_{\tau + \rho}$ chứa đúng một trọng trội ngặt, $\tau + \rho$. Vậy $n_\tau$ là hệ số của $e^{\tau + \rho}$ trong $A_\rho \cdot \operatorname{ch} V$. Với một tích tensor ta có thể nói nhiều hơn.

::: lemma lem:wchf-tensor (Một đặc trưng nhân với một tổng đan dấu) {lean="none: needs the Weyl character formula and alternating sums, which Mathlib does not have"}
Cho $V$ là một môđun hữu hạn chiều và $\mu \in \Lambda^+$. Khi đó
$$ \operatorname{ch} V \cdot A_{\mu + \rho} = \sum_{\nu} (\dim V_\nu)\, A_{\mu + \rho + \nu} , $$
trong đó tổng lấy trên các trọng $\nu$ của $V$.
:::

::: proof
Với mỗi $w \in W$ ta có $\operatorname{ch} V = \sum_\nu (\dim V_\nu)e^{w\nu}$, vì $w$ cố định $\operatorname{ch} V$. Vậy vế trái là $\sum_w \varepsilon(w)\sum_\nu (\dim V_\nu)e^{w\nu}e^{w(\mu + \rho)}$. Đổi thứ tự hai tổng.
:::

Lấy $V = L(\lambda)$. Theo @thm:wchf-character-formula vế trái là $A_\rho \cdot \operatorname{ch}(L(\lambda) \otimes L(\mu))$. Vậy các hạng tử trực tiếp của tích tensor đến từ các điểm $\mu + \rho + \nu$, trong đó $\nu$ chạy qua các trọng của $L(\lambda)$ kể cả bội:

- Nếu điểm nằm trên một gương, tức là, $(\mu + \rho + \nu, \alpha) = 0$ với một nghiệm $\alpha$, thì $A_{\mu + \rho + \nu} = 0$, và nó không cho gì.
- Nếu không, có một $w \in W$ sao cho $w(\mu + \rho + \nu)$ là trội ngặt. Điểm này thêm $\varepsilon(w)$ vào số đếm của $L(w(\mu + \rho + \nu) - \rho)$.

Nếu mọi điểm $\mu + \nu$ là trội, thì không cần hiệu chỉnh, và các hạng tử trực tiếp là các $L(\mu + \nu)$.

::: example ex:wchf-clebsch-gordan (Công thức Clebsch-Gordan)
Với $\mathfrak{sl}_2$ cho $m \geq n \geq 0$. Các trọng của $V(n)$ là $\nu = n, n - 2, \dots, -n$. Mọi $m + \nu$ đều $\geq 0$. Vậy $V(n) \otimes V(m) \cong V(m + n) \oplus V(m + n - 2) \oplus \dots \oplus V(m - n)$. Đây là @thm:sltw-clebsch-gordan một lần nữa.
:::

## Các tích nhỏ của $\mathfrak{sl}_3$

::: proposition prop:wchf-tensor-sl3 (Hai tích tensor) {lean="none: a computation of characters of modules of sl3; needs the Weyl character formula, which Mathlib does not have"}
Với $\mathfrak{sl}_3$,
$$ \mathbb{C}^3 \otimes \mathbb{C}^3 \cong L(2, 0) \oplus L(0, 1), \qquad \mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong L(1, 1) \oplus L(0, 0) . $$
Các số chiều là $9 = 6 + 3$ và $9 = 8 + 1$.
:::

::: proof
Các trọng của $\mathbb{C}^3 = L(1, 0)$ là $(1, 0)$, $(-1, 1)$ và $(0, -1)$, mỗi trọng một lần. Ở đây $(\mathbb{C}^3)^* = L(0, 1)$ và $\rho = (1, 1)$.

Với $\mu = (1, 0)$ các điểm $\mu + \rho + \nu$ là $(3, 1)$, $(1, 2)$ và $(2, 0)$. Điểm cuối nằm trên một gương. Hai điểm đầu là trội ngặt, và trừ đi $\rho$ chúng là $(2, 0)$ và $(0, 1)$.

Với $\mu = (0, 1)$ các điểm là $(2, 2)$, $(0, 3)$ và $(1, 1)$. Điểm thứ hai nằm trên một gương. Các điểm khác cho $(1, 1)$ và $(0, 0)$.
:::

Phân tích thứ nhất là sự tách các tensor thành các tensor đối xứng và các tensor phản đối xứng, $\mathbb{C}^3 \otimes \mathbb{C}^3 \cong S^2\mathbb{C}^3 \oplus \Lambda^2\mathbb{C}^3$ (@fig:wchf-tensor-sl3). Phân tích thứ hai là sự tách các ma trận $3 \times 3$ thành các ma trận có vết $0$ và các bội của ma trận đơn vị.

::: figure fig:wchf-tensor-sl3 {fig=a9-wchf-tensor-sl3 width=0.98}
Bên trái là các trọng của $\mathbb{C}^3 \otimes \mathbb{C}^3$, với các bội $1$ và $2$. Chúng tách thành sáu trọng của lũy thừa đối xứng bậc hai $L(2, 0)$ và ba trọng của lũy thừa ngoài bậc hai $L(0, 1)$.
:::

::: example ex:wchf-tensor-adjoint (Một tích cần hiệu chỉnh)
Cho $\lambda = (1, 1)$ và $\mu = (1, 0)$. Các trọng của $L(1, 1)$ là sáu nghiệm $\pm(2, -1)$, $\pm(-1, 2)$, $\pm(1, 1)$ mỗi nghiệm một lần, và $0$ hai lần. Ta cộng chúng vào $\mu + \rho = (2, 1)$.

- Các nghiệm $(1, 1)$ và $(-1, 2)$ cho các điểm trội ngặt $(3, 2)$ và $(1, 3)$, tức là, $L(2, 1)$ và $L(0, 2)$.
- Các nghiệm $(2, -1)$, $(-2, 1)$ và $(-1, -1)$ cho $(4, 0)$, $(0, 2)$ và $(1, 0)$, các điểm này nằm trên các gương.
- Trọng $0$ cho $(2, 1)$ hai lần, tức là, $L(1, 0)$ hai lần.
- Nghiệm $(1, -2)$ cho $(3, -1)$. Phép phản xạ $s_2$ đưa nó đến $(2, 1)$. Vậy nó thêm $-1$ vào số đếm của $L(1, 0)$.

Vậy $L(1, 1) \otimes L(1, 0) \cong L(2, 1) \oplus L(0, 2) \oplus L(1, 0)$, và $8 \cdot 3 = 15 + 6 + 3$.
:::

Hàm `Decompose` của `examples/A9/characters` dùng @eq:wchf-decompose. Chẳng hạn, nó cho $L(1, 1) \otimes L(1, 1) \cong L(2, 2) \oplus L(3, 0) \oplus L(0, 3) \oplus 2L(1, 1) \oplus L(0, 0)$ với $\mathfrak{sl}_3$, trong đó $2L(1, 1)$ nghĩa là hai bản sao. Với $G_2$ nó cho $L(1, 0) \otimes L(1, 0) \cong L(2, 0) \oplus L(0, 1) \oplus L(1, 0) \oplus L(0, 0)$, với $49 = 27 + 14 + 7 + 1$.

::: check chk:wchf-tensor
1. Phân tích $L(2, 0) \otimes L(1, 0)$ với $\mathfrak{sl}_3$ bằng các trọng của $L(1, 0)$.
2. Cho $\lambda, \mu \in \Lambda^+$. $L(\lambda + \mu)$ xuất hiện bao nhiêu lần trong $L(\lambda) \otimes L(\mu)$?
:::
