---
title: "Một tích, một tổng"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/01-wkch-opening.md
source_hash: "bca51d37"
translator: agent
reviewed_by: ""
---

Môđun tầm thường của $\widehat{\mathfrak{sl}}_2$ có đặc trưng $1$. Nếu công thức Weyl đúng với nó thì một tích vô hạn của các nhân tử $1 - e^{-\alpha}$ là một tổng có ít số hạng.

Lấy $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ với các chỉ số $0, 1$, như trong @sec:ihwm-opening. Ta viết $(a, b)$ thay cho $a\alpha_0 + b\alpha_1$, và
$$ u = e^{-\alpha_0}, \qquad v = e^{-\alpha_1}, \qquad \text{nên } e^{-(a, b)} = u^a v^b . $$
Theo @ex:ihwm-kostant-affine, các nghiệm dương là $(n, n - 1)$, $(n - 1, n)$ và $(n, n)$ với $n \ge 1$, mỗi nghiệm có bội $1$.

## Khẳng định của Weyl

Với một đại số Lie đơn có chiều hữu hạn, @thm:wchf-character-formula với $\lambda = 0$ không nói điều gì mới: môđun là $\mathbb{C}$, và thương bằng $1$. Nội dung nằm ở mẫu thức. Nhân @eq:wchf-identity với $e^{-\rho}$. Mỗi nhân tử $e^{\alpha/2} - e^{-\alpha/2}$ trở thành $1 - e^{-\alpha}$, và ta được
$$ \prod_{\alpha > 0} (1 - e^{-\alpha}) = \sum_{w \in W} \varepsilon(w)\, e^{w\rho - \rho} . $$
Bây giờ ta chép lại điều này cho $\widehat{\mathfrak{sl}}_2$. Nhóm Weyl của nó là nhóm nhị diện vô hạn của @ex:rirt-dihedral, $\rho$ là một vectơ Weyl (@def:ivbf-weyl-vector), và $\varepsilon(w) = (-1)^{\ell(w)}$. Khẳng định là
$$ \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^{n-1} v^n)(1 - u^n v^n) = \sum_{w \in W} (-1)^{\ell(w)} e^{-(\rho - w\rho)} . $$ {#eq:wkch-opening}
Vế trái là một tích vô hạn, nhưng chỉ có hữu hạn nhân tử có bậc với chiều cao không quá $k$, nên mỗi hệ số là một phép tính hữu hạn.

## Vế tổng

Vì $\langle \rho, \alpha_i^\vee \rangle = 1$, ta có $r_i\rho = \rho - \alpha_i$. Ngoài ra $r_0\alpha_1 = \alpha_1 + 2\alpha_0$ và $r_1\alpha_0 = \alpha_0 + 2\alpha_1$. Vậy
$$ \rho - r_1 r_0 \rho = \alpha_1 + r_1\alpha_0 = (1, 3), \qquad \rho - r_0 r_1 r_0 \rho = \alpha_0 + r_0(1, 3) = (6, 3) . $$
Bảng liệt kê các phần tử có độ dài không quá $3$. Mỗi phần tử có một dấu $(-1)^{\ell(w)}$ và một bậc $\rho - w\rho$.

| $w$ | $1$ | $r_0$ | $r_1$ | $r_0 r_1$ | $r_1 r_0$ | $r_0 r_1 r_0$ | $r_1 r_0 r_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dấu | $+$ | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ |
| $\rho - w\rho$ | $(0, 0)$ | $(1, 0)$ | $(0, 1)$ | $(3, 1)$ | $(1, 3)$ | $(6, 3)$ | $(3, 6)$ |

Vậy đến chiều cao $4$, vế tổng là $1 - u - v + u^3 v + u v^3$. Các số hạng tiếp theo có chiều cao $9$ và $16$.

## Vế tích

Đến chiều cao $4$ có sáu nhân tử, ứng với các nghiệm $(1, 0)$, $(0, 1)$, $(1, 1)$, $(2, 1)$, $(1, 2)$ và $(2, 2)$. Ta bỏ mọi số hạng có chiều cao từ $5$ trở lên. Trước hết
$$ (1 - u)(1 - v)(1 - uv) = 1 - u - v + u^2 v + u v^2 - u^2 v^2 . $$
Nhân với $1 - u^2 v - u v^2$; tích $u^3 v^3$ của hai số hạng có chiều cao $6$. Các số hạng $\pm u^2 v$ và $\pm u v^2$ triệt tiêu nhau, và đa thức sau còn lại:
$$ 1 - u - v + u^3 v + u v^3 + u^2 v^2 . $$
Nhân tử cuối $1 - u^2 v^2$ loại bỏ $u^2 v^2$. Vậy hai vế trùng nhau đến chiều cao $4$: trong $15$ bậc, chỉ $5$ bậc còn lại.

Chương trình của ta nhân $18$ nhân tử có chiều cao không quá $12$. Tại mọi bậc trong $91$ bậc $(a, b)$ với $a + b \le 12$, hai vế của @eq:wkch-opening trùng nhau. Chỉ có $7$ hệ số khác $0$, đó là các hệ số của bảng. @fig:wkch-opening vẽ chúng.

## Chương này chứng minh gì

Đồng nhất thức @eq:wkch-opening đúng đến mọi chiều cao. Đó là trường hợp $\Lambda = 0$ của một công thức cho đặc trưng của mọi $L(\Lambda)$ khả tích, với mọi $A$ đối xứng hóa được (@thm:wkch-character-formula). Chương 8 đọc @eq:wkch-opening thành tích ba Jacobi.

::: check chk:wkch-opening

1. Tính $\rho - r_1 r_0 r_1 \rho$, và kiểm tra rằng nó nằm trên parabol của @fig:wkch-opening.
2. Chỉ ra rằng chỉ có hữu hạn nghiệm dương của $\widehat{\mathfrak{sl}}_2$ có chiều cao không quá $k$. Vì sao điều này làm cho vế trái của @eq:wkch-opening có nghĩa?
:::
