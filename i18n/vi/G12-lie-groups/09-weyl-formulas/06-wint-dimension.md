---
title: "Công thức số chiều Weyl"
source: content/G12-lie-groups/09-weyl-formulas/06-wint-dimension.md
source_hash: "3e6a3452"
translator: agent
reviewed_by: ""
---

Số chiều của $V(\lambda)$ là $\chi_\lambda(e)$. Nhưng tại $e$, thương của công thức đặc trưng là $\frac00$. Vậy ta đi đến $e$ dọc theo một đường cong gồm các phần tử chính quy.

::: corollary cor:wint-dimension (Công thức số chiều Weyl) {lean="none: chứng minh cần công thức đặc trưng Weyl, mà thư viện này chưa phát biểu"}
Cho $\lambda \in X^*(T)$ trội. Với mỗi tích vô hướng trên $i\mathfrak{t}^*$ mà $W$ giữ nguyên,
$$ d_{V(\lambda)} = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho, \alpha)}{(\rho, \alpha)} = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho)(\alpha^\vee)}{\rho(\alpha^\vee)} . $$ {#eq:wint-dimension}
:::

::: proof
Hai tích bằng nhau, vì $\mu(\alpha^\vee) = 2(\mu, \alpha)/(\alpha, \alpha)$ với mọi $\mu \in i\mathfrak{t}^*$. (Theo $s_\alpha\mu = \mu - \mu(\alpha^\vee)\alpha$ và vì $s_\alpha$ giữ nguyên tích vô hướng, cả hai vế cho cùng một phép phản xạ.) Với $\nu \in i\mathfrak{t}^*$, cho $H_\nu \in i\mathfrak{t}$ là phần tử với $\mu(H_\nu) = (\mu, \nu)$ với mọi $\mu$.

*Một tính đối xứng.* Với $s$ thực và $\nu, \nu' \in \rho + X^*(T)$
$$ A_\nu(isH_{\nu'}) = \sum_{w \in W} \det(w)\, e^{is(w\nu, \nu')} = \sum_{w \in W} \det(w)\, e^{is(w\nu', \nu)} = A_{\nu'}(isH_\nu) . $$ {#eq:wint-swap}
Với bước ở giữa, dùng $(w\nu, \nu') = (\nu, w^{-1}\nu')$, và viết $w$ thay cho $w^{-1}$.

*Giới hạn.* Ta đi đến $e$ dọc theo nhóm một tham số $s \mapsto \exp(isH_\rho)$. Theo @eq:wint-swap với $\nu = \lambda + \rho$ và $\nu' = \rho$, và theo @eq:wint-a-rho,
$$ A_{\lambda + \rho}(isH_\rho) = A_\rho(isH_{\lambda + \rho}) = \prod_{\alpha \in \Phi^+} \big( e^{is(\lambda + \rho, \alpha)/2} - e^{-is(\lambda + \rho, \alpha)/2} \big) = \prod_{\alpha \in \Phi^+} 2i\sin\frac{s(\lambda + \rho, \alpha)}{2} . $$
Với $\lambda = 0$, đây là $A_\rho(isH_\rho)$. Các số $(\rho, \alpha)$ dương, nên với $s > 0$ nhỏ, không nhân tử nào của $A_\rho(isH_\rho)$ bằng $0$. Do đó
$$ \chi_\lambda(\exp(isH_\rho)) = \prod_{\alpha \in \Phi^+} \frac{\sin(s(\lambda + \rho, \alpha)/2)}{\sin(s(\rho, \alpha)/2)} . $$ {#eq:wint-principal}
Khi $s \to 0$, vế trái dần tới $\chi_\lambda(e) = d_{V(\lambda)}$, và mỗi nhân tử dần tới $(\lambda + \rho, \alpha)/(\rho, \alpha)$.
:::

::: example ex:wint-dimensions (Bốn nhóm)
*$SU(3)$.* Các nghiệm dương là $\alpha_1$, $\alpha_2$ và $\alpha_1 + \alpha_2$, và đối nghiệm của nghiệm cuối cùng là $\alpha_1^\vee + \alpha_2^\vee$. Vậy
$$ \dim V(a, b) = \tfrac12(a + 1)(b + 1)(a + b + 2) . $$ {#eq:wint-su3-dimension}

| Số chiều | $1$ | $3$ | $6$ | $8$ | $10$ | $15$ | $21$ | $24$ | $27$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(a, b)$ | $(0,0)$ | $(1,0)$ | $(2,0)$ | $(1,1)$ | $(3,0)$ | $(2,1)$, $(4,0)$ | $(5,0)$ | $(3,1)$ | $(2,2)$ |

Cùng với $(a, b)$, cặp $(b, a)$ cũng cho số chiều trong bảng. Vậy có bốn biểu diễn có số chiều $15$.

*$U(n)$.* Với $\alpha = \theta_j - \theta_k$, ta có $\rho(\alpha^\vee) = k - j$, nên
$$ d_{V(\lambda)} = \prod_{j < k} \frac{\lambda_j - \lambda_k + k - j}{k - j} . $$ {#eq:wint-un-dimension}

*$Sp(2)$.* Các nghiệm dương là $\theta_1 \pm \theta_2$, $2\theta_1$ và $2\theta_2$. Vậy $\rho = 2\theta_1 + \theta_2$, và với $\lambda = \lambda_1\theta_1 + \lambda_2\theta_2$, trong đó $\lambda_1 \ge \lambda_2 \ge 0$, số chiều là $\frac16(\lambda_1 - \lambda_2 + 1)(\lambda_1 + \lambda_2 + 3)(\lambda_1 + 2)(\lambda_2 + 1)$. Các số chiều nhỏ nhất là $1$, $4$, $5$, $10$, $14$, $16$ và $20$.

*$G_2$.* Cho $G$ là một nhóm compact liên thông với hệ nghiệm $G_2$, và cho $\alpha_1$ là nghiệm ngắn của cơ sở nghiệm. Ở đây $\mathbb{Z}\Phi = P$, nên có một biểu diễn cho mỗi $(a, b) = a\omega_1 + b\omega_2$. Các số chiều bắt đầu với $1$, $7$, $14$, $27$, $64$, $77$ và $77$ (@fig:wint-g2).
:::

::: figure fig:wint-g2 {fig=g12-wint-g2 width=0.8}
Các trọng trội của $G_2$ với số chiều của các biểu diễn. Nón được tô đậm là buồng đóng. Nó có góc $30^\circ$. Các mũi tên là hai nghiệm của cơ sở nghiệm.
:::

## Hai chứng minh của một công thức

A9 có công thức đặc trưng (@thm:wchf-character-formula) và công thức số chiều (@thm:wchf-dimension) cho một đại số Lie phức nửa đơn.

Chứng minh trong A9 là đại số. Nó viết đặc trưng của $L(\lambda)$ thành một tổ hợp các đặc trưng của các môđun Verma, là các môđun vô hạn chiều. Phần tử Casimir và tính đối xứng dưới $W$ xác định các hệ số. Chứng minh đó không cần nhóm, không cần tích phân và không cần tôpô. Nó cũng dựng $L(\lambda)$ cho mỗi $\lambda \in P$ trội.

Chứng minh ở đây là giải tích trên một nhóm compact. Nó cần độ đo Haar và bậc của ánh xạ $q$, và nó cần định lý Peter-Weyl để có sự tồn tại của $V(\lambda)$. Đổi lại, bước chính chỉ là một dòng: một tổng bình phương các số nguyên bằng $1$. Kết quả bao gồm cả các nhóm có tâm với số chiều dương, như $U(n)$. Nó cũng nói những trọng nào thuộc về nhóm. Nhưng nó không dựng $V(\lambda)$.

Cả hai chứng minh dùng đồng nhất thức mẫu thức, và đồng nhất thức này biến tổng đan dấu $A_\rho$ thành một tích. Với $G$ nửa đơn, các kết quả trùng nhau, vì $V(\lambda)$ có đạo hàm $L(\lambda)$.

::: check chk:wint-dimension
1. Chứng minh rằng $d_{V(\rho)} = 2^N$ với $N = |\Phi^+|$, nếu $\rho \in X^*(T)$.
2. Tìm số chiều của $V(2, 1, 0)$ và $V(5, 4, 3)$ với $U(3)$.
3. Dùng @eq:wint-principal cho $SU(2)$. Bạn được công thức nào?
:::
