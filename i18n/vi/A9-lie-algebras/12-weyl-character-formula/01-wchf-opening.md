---
title: "Đếm các trọng"
source: content/A9-lie-algebras/12-weyl-character-formula/01-wchf-opening.md
source_hash: "a20541cf"
translator: agent
reviewed_by: ""
---

Môđun bất khả quy $L(\lambda)$ có bao nhiêu vectơ độc lập tuyến tính? Với $\mathfrak{sl}_2$ câu trả lời là $m + 1$ cho trọng cao nhất $m$. Ta bắt đầu với $\mathfrak{sl}_3$.

## Một bảng các số chiều

Viết $L(a, b)$ cho $\mathfrak{sl}_3$-môđun bất khả quy có trọng cao nhất $a\omega_1 + b\omega_2$. Một số số chiều đã biết từ Chương 11. Môđun $L(a, 0)$ là [[symmetric-power|lũy thừa đối xứng]] $S^a\mathbb{C}^3$. Nó có các đơn thức bậc $a$ theo ba biến làm một cơ sở, nên số chiều của nó là $\tfrac12(a + 1)(a + 2)$. Môđun phụ hợp là $L(1, 1)$, có số chiều $8$, và @ex:hwm-27 đã tìm được $\dim L(2, 2) = 27$.

Các giá trị này khớp với một công thức mà ta chứng minh trong @sec:wchf-dimension:
$$ \dim L(a, b) = \tfrac12(a + 1)(b + 1)(a + b + 2) . $$ {#eq:wchf-sl3-dimension}

| | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
|---|---|---|---|---|
| $a = 0$ | $1$ | $3$ | $6$ | $10$ |
| $a = 1$ | $3$ | $8$ | $15$ | $24$ |
| $a = 2$ | $6$ | $15$ | $27$ | $42$ |
| $a = 3$ | $10$ | $24$ | $42$ | $64$ |

Ba thừa số $a + 1$, $b + 1$ và $a + b + 2$ thuộc về ba nghiệm dương $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$. Mỗi thừa số là giá trị của $\lambda + \rho$ trên một đối nghiệm, trong đó $\rho = \omega_1 + \omega_2$. Thừa số $\tfrac12$ làm cho giá trị tại $\lambda = 0$ bằng $1$.

## Vì sao việc đếm là khó

Tập các trọng của $L(\lambda)$ đã biết từ @prop:hwm-weight-set. Nó là hợp của các quỹ đạo của các trọng trội $\mu \leq \lambda$. Số chiều không phải là số các trọng này, vì một trọng có thể có bội lớn hơn $1$. Môđun $L(2, 2)$ có $19$ trọng và số chiều $27$. Ở đây các bội là $1$, $2$ và $3$ trên ba lớp vỏ.

Với các bội cho đến nay ta chỉ có một cận trên. Môđun Verma $M(\lambda)$ có một ánh xạ lên $L(\lambda)$, nên
$$ \dim L(\lambda)_\mu \leq p(\lambda - \mu) $$
theo @cor:hwm-verma-dims. Với $L(2, 2)$ và $\mu = 0$ cận là $p(2\alpha_1 + 2\alpha_2) = 3$, và nó đạt được. Với $\mu = -2\alpha_1 - 2\alpha_2$ cận là $5$, nhưng bội là $1$.

## Hai câu hỏi

1. Có một công thức tích như @eq:wchf-sl3-dimension cho mọi đại số Lie đơn không?
2. Có một công thức cho bội của mỗi trọng không?

Cả hai câu trả lời là có. Với $\mathfrak{sl}_2$ ta có thể thấy ý tưởng. Ta gom các trọng của $V(m)$ vào một tổng các lũy thừa của một biến $x$, một lũy thừa cho mỗi trọng. Đây là một tổng cấp số nhân:
$$ x^m + x^{m-2} + \dots + x^{-m} = \frac{x^{m+1} - x^{-(m+1)}}{x - x^{-1}} . $$ {#eq:wchf-sl2-quotient}
Vế trái có $m + 1$ số hạng, còn tử thức ở vế phải có hai số hạng. Hai số mũ $m + 1$ và $-(m + 1)$ được phép phản xạ của $\mathfrak{sl}_2$ đổi chỗ, và các dấu $+$ và $-$ là các định thức tương ứng. Nói chung tử thức có một số hạng cho mỗi phần tử của $W$. Vậy một môđun có số chiều $10^{10}$ trên một đại số có nhóm Weyl nhỏ có một tử thức ngắn.

Chứng minh dùng ba công cụ từ các chương trước: tính đối xứng dưới $W$, các đặc trưng của các môđun Verma, và giá trị của phần tử Casimir trên một môđun trọng cao nhất.

::: check chk:wchf-opening
1. Dùng @eq:wchf-sl3-dimension để tìm $\dim L(4, 0)$ và $\dim L(1, 4)$.
2. Các trọng của $L(1, 1)$ là sáu nghiệm và $0$. Tìm bội của $0$ từ số chiều $8$.
3. Đặt $m = 3$ trong @eq:wchf-sl2-quotient và kiểm tra nó bằng phép nhân.
:::
