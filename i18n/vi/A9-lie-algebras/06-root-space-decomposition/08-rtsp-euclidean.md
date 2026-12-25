---
title: "Không gian euclid của các nghiệm"
source: content/A9-lie-algebras/06-root-space-decomposition/08-rtsp-euclidean.md
source_hash: "e3c483a4"
translator: agent
reviewed_by: ""
---

Các nghiệm là các hàm tuyến tính trên một không gian phức. Trong các hình ta vẽ chúng như các vectơ trong một mặt phẳng thực, có độ dài và góc. Mục này giải thích vì sao các hình vẽ là đúng.

## Một dạng trên không gian đối ngẫu

Đẳng cấu $\lambda \mapsto t_\lambda$ của @cor:rtsp-form-on-h chuyển $\kappa$ từ $H$ sang $H^*$. Với $\lambda, \mu \in H^*$ ta đặt
$$ (\lambda, \mu) = \kappa(t_\lambda, t_\mu) = \lambda(t_\mu) = \mu(t_\lambda) . $$ {#eq:rtsp-form-dual}
Đây là một dạng song tuyến tính đối xứng không suy biến trên $H^*$. Với các nghiệm $\alpha, \beta$, @eq:rtsp-coroot cho
$$ \beta(h_\alpha) = \frac{2(\beta, \alpha)}{(\alpha, \alpha)} = \langle \beta, \alpha \rangle, $$ {#eq:rtsp-cartan-integer}
trong đó ký hiệu cuối là một tên ngắn cho số nguyên này. Nó tuyến tính theo $\beta$ và không tuyến tính theo $\alpha$. Theo @prop:rtsp-form-sum và $\dim L_\gamma = 1$, với mọi $\lambda, \mu \in H^*$,
$$ (\lambda, \mu) = \sum_{\gamma \in \Phi} \gamma(t_\lambda)\gamma(t_\mu) = \sum_{\gamma \in \Phi} (\gamma, \lambda)(\gamma, \mu) . $$ {#eq:rtsp-form-as-sum}

Trên $\mathbb{C}$ một dạng không có dấu: $(\lambda, \lambda)$ có thể là một số phức bất kỳ. Bước đưa các số thực vào là tính nguyên của @eq:rtsp-cartan-integer.

::: lemma lem:rtsp-rational (Các giá trị hữu tỉ) {lean="none: needs the rational form of the Killing form on the roots, which Mathlib does not state"}
Với $\alpha, \beta \in \Phi$ số $(\alpha, \beta)$ là hữu tỉ, và
$$ \frac{1}{(\alpha, \alpha)} = \frac14\sum_{\gamma \in \Phi} \langle \gamma, \alpha \rangle^2 > 0 . $$ {#eq:rtsp-length}
:::

::: proof
Vì $h_\alpha = 2t_\alpha/(\alpha, \alpha)$, ta có $\kappa(h_\alpha, h_\alpha) = 4/(\alpha, \alpha)$. Theo @prop:rtsp-form-sum, $\kappa(h_\alpha, h_\alpha) = \sum_\gamma \gamma(h_\alpha)^2$. Các số $\gamma(h_\alpha) = \langle\gamma, \alpha\rangle$ là các số nguyên, và với $\gamma = \pm\alpha$ chúng là $\pm2$. Vậy tổng là một số nguyên dương, và điều này chứng minh công thức. Vậy $(\alpha, \alpha)$ là hữu tỉ, và $(\beta, \alpha) = \tfrac12\langle\beta, \alpha\rangle(\alpha, \alpha)$ cũng là hữu tỉ.
:::

## Không gian sinh thực

::: theorem thm:rtsp-euclidean (Không gian euclid của các nghiệm) {lean="none: Mathlib gives a root system of the roots but not the Euclidean space over ℝ in the book form"}
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$ với một đại số con xuyến tối đại $H$ và tập các nghiệm $\Phi$. Cho $E \subseteq H^*$ là tập mọi tổ hợp của các nghiệm với hệ số thực.

1. $E$ là một không gian vectơ thực với $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$. Mọi nghiệm là một tổ hợp với hệ số hữu tỉ của các nghiệm trong một cơ sở của $H^*$ chọn từ $\Phi$.
2. Dạng $(\,\cdot\,, \cdot\,)$ có các giá trị thực trên $E$, và nó là một tích trong trên $E$.
3. Với $\alpha, \beta \in \Phi$, số $\langle\beta, \alpha\rangle = 2(\beta, \alpha)/(\alpha, \alpha)$ là một số nguyên, và $\beta - \langle\beta, \alpha\rangle\alpha \in \Phi$.
:::

::: proof
1. Theo @lem:rtsp-root-facts, $\Phi$ sinh ra $H^*$ trên $\mathbb{C}$. Vậy ta có thể chọn các nghiệm $\alpha_1, \dots, \alpha_n$ lập thành một cơ sở của $H^*$, trong đó $n = \dim_{\mathbb{C}} H$. Cho $\beta \in \Phi$. Khi đó $\beta = \sum_i c_i\alpha_i$ với $c_i \in \mathbb{C}$. Áp dụng cả hai vế vào $h_{\alpha_j}$:
$$ \sum_{i=1}^n \langle\alpha_i, \alpha_j\rangle c_i = \langle\beta, \alpha_j\rangle \qquad (j = 1, \dots, n) . $$ {#eq:rtsp-rational-system}
Đây là một hệ tuyến tính cho các $c_i$ với hệ số nguyên và vế phải nguyên. Các đối nghiệm $h_{\alpha_j}$ là các bội khác không của các $t_{\alpha_j}$, vốn lập thành một cơ sở của $H$. Vậy ma trận gồm các số $\alpha_i(h_{\alpha_j})$, ứng với hai cơ sở của $H^*$ và $H$, khả nghịch. Lời giải duy nhất của một hệ khả nghịch trên $\mathbb{Q}$ là hữu tỉ, nên $c_i \in \mathbb{Q}$.

Vậy $E$ là tập các tổ hợp của $\alpha_1, \dots, \alpha_n$ với hệ số thực. Các nghiệm này độc lập trên $\mathbb{C}$, nên chúng độc lập trên $\mathbb{R}$, và $\dim_{\mathbb{R}} E = n$.

2. Với các nghiệm, các giá trị của dạng là hữu tỉ (@lem:rtsp-rational), nên với các tổ hợp có hệ số thực chúng là số thực. Dạng này đối xứng và song tuyến tính. Cho $\lambda \in E$. Theo @eq:rtsp-form-as-sum, $(\lambda, \lambda) = \sum_{\gamma \in \Phi} (\gamma, \lambda)^2$, một tổng các bình phương của các số thực. Vậy $(\lambda, \lambda) \geq 0$. Nếu nó bằng $0$, thì $\gamma(t_\lambda) = (\gamma, \lambda) = 0$ với mọi $\gamma \in \Phi$. Các nghiệm sinh ra $H^*$, nên $t_\lambda = 0$ và $\lambda = 0$.

3. Đây là @cor:rtsp-reflection-closed cùng với @eq:rtsp-cartan-integer.
:::

Vậy $E$ là một không gian euclid, và các nghiệm có độ dài $\sqrt{(\alpha, \alpha)}$ và các góc $\theta$ với $\cos\theta = (\alpha, \beta)/\sqrt{(\alpha, \alpha)(\beta, \beta)}$. Ma trận của dạng trên $E$ trong cơ sở $\alpha_1, \dots, \alpha_n$ là một ma trận xác định dương (@def:positive-definite) với các phần tử hữu tỉ.

Ánh xạ $\beta \mapsto \beta - \langle\beta, \alpha\rangle\alpha$ làm gì trong không gian này? Nó giữ nguyên các vectơ trực giao với $\alpha$ và đưa $\alpha$ đến $-\alpha$. Vậy nó là phép phản xạ qua siêu phẳng trực giao với $\alpha$. Phần 3 nói rằng phép phản xạ này đưa tập các nghiệm đến chính nó, như với lục giác. Chương 7 nghiên cứu mọi tập hữu hạn các vectơ có tính chất này.

::: example ex:rtsp-hexagon (Lục giác của $\mathfrak{sl}_3$ là đều)
Trong $\mathfrak{sl}_n$ ta có $\kappa(x, y) = 2n\operatorname{tr}(xy)$ (@prop:kill-sl-n). Với $\alpha = \varepsilon_i - \varepsilon_j$ điều này cho $t_\alpha = \tfrac{1}{2n}(E_{ii} - E_{jj})$ và $(\alpha, \alpha) = \alpha(t_\alpha) = \tfrac1n$. Với $n = 3$, cho $\alpha = \varepsilon_1 - \varepsilon_2$ và $\beta = \varepsilon_2 - \varepsilon_3$. Khi đó
$$ (\alpha, \alpha) = (\beta, \beta) = \tfrac13, \qquad (\alpha, \beta) = \beta(t_\alpha) = \tfrac16 \cdot (-1) = -\tfrac16, \qquad \cos\theta = \frac{-1/6}{1/3} = -\tfrac12 . $$
Góc là $120$ độ. Với $\alpha + \beta$ bình phương của độ dài là $\tfrac13 + \tfrac13 - 2 \cdot \tfrac16 = \tfrac13$, và nó nằm chính giữa hai nghiệm kia. Vậy sáu nghiệm có độ dài bằng nhau, và hai nghiệm kề nhau tạo một góc $60$ độ. Đây là lục giác đều của @fig:rtsp-opening.

Ta kiểm tra @eq:rtsp-length. Các giá trị của các nghiệm tại $h_\alpha = \operatorname{diag}(1, -1, 0)$ là $\pm2, \pm1, \pm1$, và $\tfrac14 \cdot 12 = 3 = 1/(\alpha, \alpha)$.
:::

::: check chk:rtsp-euclidean
1. Tính $\langle\alpha, \beta\rangle$, $\langle\beta, \alpha\rangle$ và góc cho $\alpha = \varepsilon_1 - \varepsilon_2$ và $\beta = \varepsilon_1 - \varepsilon_3$ trong $\mathfrak{sl}_3$.
2. Cho $\Phi$ là tập các nghiệm của $\mathfrak{sl}_2$, và cho $\alpha$ là một trong số đó. Tìm $(\alpha, \alpha)$ từ @eq:rtsp-length.
3. Cho $\alpha, \beta \in \Phi$. Chứng tỏ rằng $\langle\alpha, \beta\rangle = 0$ khi và chỉ khi $\langle\beta, \alpha\rangle = 0$.
:::
