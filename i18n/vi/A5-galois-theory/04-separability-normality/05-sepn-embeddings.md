---
title: Đếm các phép nhúng
source: content/A5-galois-theory/04-separability-normality/05-sepn-embeddings.md
source_hash: "00ad8ad0"
translator: agent
reviewed_by: ""
---

Một tự đẳng cấu của $L$ trên $K$ là một ánh xạ từ $L$ vào chính nó. Đếm các ánh xạ từ $L$ vào một trường lớn chứa mọi phần tử liên hợp thì dễ hơn, rồi sau đó hỏi những ánh xạ nào rơi vào $L$. Mục này thực hiện phép đếm đó và đọc ra tính tách được và tính chuẩn tắc từ nó.

Cho $L/K$ là một mở rộng và $M$ là một trường chứa $K$. Một phép K-nhúng của $L$ vào $M$ là một đồng cấu trường $\sigma \colon L \to M$ với $\sigma(c) = c$ với mọi $c \in K$. Nó là đơn ánh, như mọi đồng cấu trường (@prop:fext-hom-injective). Trong suốt mục này, $L/K$ là hữu hạn, và $M$ là một mở rộng của $K$ mà trên đó đa thức tối tiểu $m_\alpha$ trên $K$ của mọi $\alpha \in L$ phân rã. Một bao đóng chuẩn tắc của $L/K$ thỏa điều này, và với $K = \mathbb{Q}$ thì $\mathbb{C}$ cũng vậy.

@ex:splf-cbrt2-embeddings đã tìm được ba phép nhúng của $\mathbb{Q}(\sqrt[3]{2})$ vào $\mathbb{C}$, mỗi phép ứng với một nghiệm của $x^3 - 2$. @fig:sepn-embeddings vẽ chúng.

::: figure fig:sepn-embeddings {fig=a5-sepn-embeddings width=0.85}
Ba phép nhúng $\sigma_1, \sigma_2, \sigma_3$ của $\mathbb{Q}(\sqrt[3]{2})$ vào $\mathbb{C}$. Mỗi phép được xác định bởi ảnh của $\theta = \sqrt[3]{2}$, ảnh này phải là một nghiệm của $x^3 - 2$: $\theta$, $\omega\theta$ hoặc $\omega^2\theta$. Chỉ có $\sigma_1$ biến trường vào chính nó.
:::

## Phép đếm

::: theorem thm:sepn-embeddings (Đếm các phép nhúng)
Cho $L/K$ hữu hạn và cho $M$ như trên.

1. Số các phép K-nhúng của $L$ vào $M$ không quá $[L : K]$, và nó không phụ thuộc vào việc chọn $M$.
2. Số đó bằng $[L : K]$ đúng khi $L/K$ tách được.
:::

::: proof
Viết $L = K(\alpha_1, \dots, \alpha_n)$ và $E_i = K(\alpha_1, \dots, \alpha_i)$, nên $E_0 = K$ và $E_n = L$. Cho $d_i = [E_i : E_{i-1}]$ và cho $p_i$ là đa thức tối tiểu của $\alpha_i$ trên $E_{i-1}$, có bậc $d_i$. Cho $r_i$ là số nghiệm phân biệt của $p_i$ trong một trường phân rã.

Cố định một phép K-nhúng $\sigma \colon E_{i-1} \to M$. Đa thức $p_i$ chia hết $m_{\alpha_i}$ trong $E_{i-1}[x]$, nên $p_i^\sigma$ chia hết $m_{\alpha_i}^\sigma = m_{\alpha_i}$, vốn phân rã trên $M$. Vậy $p_i^\sigma$ phân rã trên $M$. Vì $\sigma$ là một đẳng cấu lên ảnh của nó, $p_i^\sigma$ có số nghiệm phân biệt bằng của $p_i$, tức là $r_i$. Theo @thm:splf-extension, $\sigma$ mở rộng thành $E_i \to M$ theo đúng $r_i$ cách.

Bằng quy nạp theo $i$, số các phép K-nhúng của $E_i$ vào $M$ là $r_1r_2\cdots r_i$. Với $i = n$, số đếm là $r_1\cdots r_n \leq d_1\cdots d_n = [L : K]$, theo công thức tháp. Các số $r_i$ không liên quan đến $M$, và điều này chứng minh phần 1.

Nếu $L/K$ tách được, mỗi $\alpha_i$ tách được trên $K$, nên tách được trên $E_{i-1}$ theo @prop:sepn-tower. Khi đó $r_i = d_i$ với mọi $i$, và số đếm là $[L : K]$. Ngược lại, giả sử số đếm là $[L : K]$, và cho $\alpha \in L$. Số đếm không phụ thuộc vào các phần tử sinh, nên ta có thể lấy $\alpha_1 = \alpha$. Vì $r_i \leq d_i$ với mỗi $i$ và hai tích bằng nhau, $r_1 = d_1$. Vậy $m_\alpha$ có các nghiệm phân biệt, và $\alpha$ tách được.
:::

::: lean thm:sepn-embeddings
:::

::: definition def:sepn-separable-degree (Bậc tách được)
Cho $L/K$ hữu hạn. **Bậc tách được** $[L : K]_s$ là số các phép K-nhúng của $L$ vào một trường $M$ như trên.
:::

::: lean def:sepn-separable-degree
:::

Vậy $[L : K]_s \leq [L : K]$, với dấu bằng xảy ra đúng khi $L/K$ tách được. Với $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$, cả hai đều bằng 3. Với mở rộng $K(\beta)/K$ của @ex:sepn-xp-t, trong đó $K = \mathbb{F}_p(t)$ và $\beta^p = t$, nghiệm duy nhất của $x^p - t$ là $\beta$. Vậy $[K(\beta) : K]_s = 1$ trong khi $[K(\beta) : K] = p$. Mathlib đếm các phép nhúng dưới tên `Field.finSepDegree`.

## Tháp

Chứng minh đã đếm các mở rộng từng bước một, và cùng phép đếm đó áp dụng được cho mọi trường trung gian.

::: corollary cor:sepn-separable-tower (Bậc tách được có tính nhân)
Cho $K \subseteq E \subseteq L$ với $L/K$ hữu hạn.

1. $[L : K]_s = [L : E]_s\,[E : K]_s$.
2. $L/K$ tách được đúng khi $L/E$ và $E/K$ tách được.
3. Nếu $L = K(\alpha_1, \dots, \alpha_n)$ với mỗi $\alpha_i$ tách được trên $K$, thì $L/K$ tách được.
:::

::: proof
1. Chọn các phần tử sinh của $E$ trên $K$ trước, rồi đến các phần tử sinh của $L$ trên $E$. Trong chứng minh của @thm:sepn-embeddings, tích của các $r_i$ đầu là $[E : K]_s$ và tích của các số còn lại là $[L : E]_s$. Trường $M$ cũng dùng được cho $L/E$, vì $m_{\alpha, E}$ chia hết $m_{\alpha, K}$.

2. Một chiều là @prop:sepn-tower. Nếu $L/E$ và $E/K$ tách được, thì theo phần 1 và @thm:sepn-embeddings, $[L : K]_s = [L : E][E : K] = [L : K]$. Vậy $L/K$ tách được.

3. Trong chứng minh của @thm:sepn-embeddings với các phần tử sinh này, mỗi $\alpha_i$ tách được trên $E_{i-1}$ theo @prop:sepn-tower, nên $r_i = d_i$. Số đếm là $[L : K]$, và $L/K$ tách được.
:::

::: lean cor:sepn-separable-tower
:::

Phần 3 có nghĩa là ta chỉ cần kiểm tra các phần tử sinh. $\mathbb{Q}(\sqrt[3]{2}, \omega)$ tách được trên $\mathbb{Q}$ vì $\sqrt[3]{2}$ và $\omega$ tách được, và trong đặc số 0 điều này vốn đã rõ. Trường phân rã của một đa thức tách được là một mở rộng tách được, vì nó được sinh bởi các nghiệm của đa thức đó.

## Tự đẳng cấu

Một tự đẳng cấu của $L$ trên $K$ là một phép K-nhúng của $L$ vào $M$ có ảnh là $L$. Vậy số các phép nhúng chặn trên cấp của nhóm.

::: proposition prop:sepn-aut-equality (Khi nào cận trên của số tự đẳng cấu đạt được)
Cho $L/K$ hữu hạn. Khi đó
$$ \lvert\operatorname{Aut}(L/K)\rvert \leq [L : K]_s \leq [L : K] , $$
và $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ đúng khi $L/K$ chuẩn tắc và tách được.
:::

::: proof
Lấy $M$ như trên với $L \subseteq M$, chẳng hạn một bao đóng chuẩn tắc của $L/K$. Mỗi phần tử của $\operatorname{Aut}(L/K)$, hợp với phép bao hàm $L \subseteq M$, là một phép K-nhúng vào $M$. Điều này cho các bất đẳng thức.

Giả sử $L/K$ chuẩn tắc và tách được, và cho $\sigma \colon L \to M$ là một phép K-nhúng. Với $\alpha \in L$, $\sigma(\alpha)$ là một nghiệm của $m_\alpha$, và mọi nghiệm này đều nằm trong $L$ vì $L/K$ chuẩn tắc. Vậy $\sigma(L) \subseteq L$. Cả hai đều có bậc $[L : K]$ trên $K$, nên $\sigma(L) = L$, và $\sigma$ là một tự đẳng cấu. Do đó $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]_s = [L : K]$.

Giả sử $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$. Khi đó $[L : K]_s = [L : K]$, nên $L/K$ tách được. Hơn nữa, mọi phép K-nhúng vào $M$ đều đến từ một tự đẳng cấu, nên nó biến $L$ lên $L$. Cho $\alpha \in L$ và cho $\beta \in M$ là một nghiệm của $m_\alpha$. Theo @thm:splf-extension, có một phép K-nhúng $K(\alpha) \to M$ với $\alpha \mapsto \beta$. Nó mở rộng được lên $L$, vì trong chứng minh của @thm:sepn-embeddings mỗi bước có $r_i \geq 1$ cách mở rộng. Ảnh của nó là $L$, nên $\beta \in L$. Do đó $m_\alpha$ phân rã trên $L$, và $L/K$ chuẩn tắc.
:::

::: lean prop:sepn-aut-equality
:::

Với một trường phân rã, mệnh đề này làm sắc nét @thm:splf-aut-bound: đẳng thức đúng với trường phân rã của mọi đa thức tách được, và không đúng với mở rộng nào không chuẩn tắc. Hai trường hợp này là hai trường hợp thất bại ở phần mở đầu. $\mathbb{Q}(\sqrt[3]{2})$ có ba phép nhúng và một tự đẳng cấu, vì nó tách được nhưng không chuẩn tắc. $K(\beta)$ trên $\mathbb{F}_p(t)$ là chuẩn tắc, vì nó là trường phân rã của $x^p - t$. Nó có một phép nhúng và một tự đẳng cấu, vì nó không tách được. Chương 6 gọi một mở rộng chuẩn tắc và tách được là một mở rộng Galois.

::: check chk:sepn-embeddings
1. Có bao nhiêu phép nhúng của $\mathbb{Q}(\sqrt[4]{2})$ vào $\mathbb{C}$? $\mathbb{Q}(\sqrt[4]{2})$ có bao nhiêu tự đẳng cấu?
2. $[L : K]_s$ bằng bao nhiêu với $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ và $K = \mathbb{Q}$?
3. Cho $K = \mathbb{F}_p(t)$ và $L = K(\beta)$ với $\beta^p = t$. $\operatorname{Aut}(L/K)$ có tầm thường không?
:::
