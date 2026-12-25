---
title: Mở rộng chuẩn tắc
source: content/A5-galois-theory/04-separability-normality/04-sepn-normal.md
source_hash: "ef095cc5"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}(\sqrt[3]{2})$ nằm trong $\mathbb{R}$. Nó chứa một nghiệm của $x^3 - 2$ và thiếu hai nghiệm còn lại, vốn không phải là số thực. Một tự đẳng cấu phải biến $\sqrt[3]{2}$ thành một nghiệm của $x^3 - 2$ trong trường, nên nó chỉ có một lựa chọn, và $\operatorname{Aut}(\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q})$ là tầm thường (@ex:splf-cbrt2-trivial). Mở rộng chuẩn tắc là những mở rộng mà điều này không xảy ra.

::: definition def:sepn-normal (Mở rộng chuẩn tắc)
Một mở rộng đại số $L/K$ là một **mở rộng chuẩn tắc** khi mọi đa thức bất khả quy trong $K[x]$ có một nghiệm trong $L$ đều phân rã trên $L$.
:::

::: lean def:sepn-normal
:::

Nói cách khác, cùng với mỗi phần tử $\alpha \in L$, trường $L$ chứa mọi nghiệm của $m_\alpha$. @fig:sepn-normal đặt các căn bậc ba của 2 cạnh hai trường.

::: figure fig:sepn-normal {fig=a5-sepn-normal width=0.95}
Ba nghiệm $\theta = \sqrt[3]{2}$, $\omega\theta$ và $\omega^2\theta$ của $x^3 - 2$ trong mặt phẳng phức. Trái: $\mathbb{Q}(\sqrt[3]{2})$ nằm trên trục thực và chỉ chứa $\theta$, nên nó không chuẩn tắc trên $\mathbb{Q}$. Phải: $\mathbb{Q}(\sqrt[3]{2}, \omega)$ chứa cả ba nghiệm.
:::

## Chuẩn tắc nghĩa là trường phân rã

Phía bên phải của hình là một trường phân rã, và đó không phải là ngẫu nhiên.

::: theorem thm:sepn-normal-splitting (Mở rộng chuẩn tắc là trường phân rã)
Một mở rộng hữu hạn $L/K$ là chuẩn tắc đúng khi $L$ là một trường phân rã trên $K$ của một đa thức $f \in K[x]$ nào đó.
:::

::: proof
Giả sử $L/K$ chuẩn tắc. Một mở rộng hữu hạn được sinh bởi hữu hạn phần tử, $L = K(\alpha_1, \dots, \alpha_n)$ (@prop:fext-finite-generated). Cho $f = m_{\alpha_1}\cdots m_{\alpha_n}$. Mỗi $m_{\alpha_i}$ có nghiệm $\alpha_i$ trong $L$, nên nó phân rã trên $L$, và $f$ cũng vậy (@prop:splf-split-factors). Trường $L$ được sinh trên $K$ bởi các $\alpha_i$, nên nó được sinh bởi các nghiệm của $f$. Do đó $L$ là một trường phân rã của $f$.

Giả sử $L$ là một trường phân rã của $f$ trên $K$. Cho $g \in K[x]$ bất khả quy có một nghiệm $\beta \in L$. Cho $M$ là một trường phân rã của $g$ trên $L$, và cho $\beta' \in M$ là một nghiệm bất kỳ của $g$. Ta chứng minh rằng $\beta' \in L$.

Theo @thm:splf-extension, có một đẳng cấu $\tau \colon K(\beta) \to K(\beta')$ cố định $K$ và biến $\beta$ thành $\beta'$. Trường $L$ là một trường phân rã của $f$ trên $K(\beta)$, vì nó chứa $\beta$ và được sinh bởi các nghiệm của $f$. Tương tự, $L(\beta')$ là một trường phân rã của $f$ trên $K(\beta')$. Vì $\tau$ cố định các hệ số của $f$, @thm:splf-uniqueness mở rộng $\tau$ thành một đẳng cấu $L \to L(\beta')$. Vậy $[L : K(\beta)] = [L(\beta') : K(\beta')]$.

Cả $K(\beta)$ và $K(\beta')$ đều có bậc $\deg g$ trên $K$ (@thm:fext-degree-minpoly). Theo công thức tháp, $[L : K] = [L(\beta') : K]$. Vì $L \subseteq L(\beta')$, công thức tháp cho $[L(\beta') : L] = 1$, nên $\beta' \in L$. Mọi nghiệm của $g$ đều nằm trong $L$, và $g$ phân rã trên $L$.
:::

::: lean thm:sepn-normal-splitting
:::

::: example ex:sepn-normal-examples (Chuẩn tắc và không chuẩn tắc)
1. $\mathbb{Q}(\sqrt 2, \sqrt 3)$ là trường phân rã của $(x^2 - 2)(x^2 - 3)$, nên nó chuẩn tắc trên $\mathbb{Q}$.
2. $\mathbb{Q}(\sqrt[3]{2}, \omega)$ là trường phân rã của $x^3 - 2$, nên nó chuẩn tắc trên $\mathbb{Q}$.
3. $\mathbb{Q}(\sqrt[3]{2})$ không chuẩn tắc trên $\mathbb{Q}$: đa thức bất khả quy $x^3 - 2$ có nghiệm $\sqrt[3]{2}$ trong đó nhưng không phân rã trên đó.
4. Mọi mở rộng $L/K$ bậc 2 đều chuẩn tắc. Lấy $\alpha \in L$ không nằm trong $K$. Khi đó $L = K(\alpha)$, và $m_\alpha = x^2 + bx + c$. Nghiệm còn lại của nó là $-b - \alpha$, nằm trong $L$. Vậy $L$ là trường phân rã của $m_\alpha$.
5. Một trường hữu hạn $\mathbb{F}_{p^n}$ là trường phân rã của $x^{p^n} - x$ trên $\mathbb{F}_p$, như Chương 5 chỉ ra, nên nó chuẩn tắc trên $\mathbb{F}_p$.
:::

## Tháp các mở rộng chuẩn tắc

Cho $K \subseteq E \subseteq L$. Nếu $L/K$ chuẩn tắc, thì $L/E$ chuẩn tắc: $L$ là trường phân rã của cùng đa thức $f$ trên $E$. Nhưng $E/K$ không nhất thiết chuẩn tắc. Trong $\mathbb{Q} \subset \mathbb{Q}(\sqrt[3]{2}) \subset \mathbb{Q}(\sqrt[3]{2}, \omega)$, tầng trên cùng chuẩn tắc trên $\mathbb{Q}$ còn tầng giữa thì không.

Tính chuẩn tắc cũng không truyền lên theo tháp. @fig:sepn-not-transitive cho thấy một tháp trong đó mỗi bước có bậc 2, nên mỗi bước chuẩn tắc theo phần 4 của @ex:sepn-normal-examples, nhưng toàn bộ thì không.

::: example ex:sepn-not-transitive (Chuẩn tắc trên chuẩn tắc không phải là chuẩn tắc)
Cho $\alpha = \sqrt[4]{2}$, nghiệm thực dương, và xét $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\alpha)$. Vì $\alpha^2 = \sqrt 2$, mỗi bước có bậc không quá 2. Đa thức $x^4 - 2$ bất khả quy theo tiêu chuẩn Eisenstein tại 2, nên $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 4$ và mỗi bước có bậc đúng bằng 2. Cả hai bước đều chuẩn tắc. Nhưng $x^4 - 2$ có các nghiệm $\pm\alpha$ và $\pm i\alpha$, và $\mathbb{Q}(\alpha) \subset \mathbb{R}$ không chứa $i\alpha$. Vậy $\mathbb{Q}(\alpha)/\mathbb{Q}$ không chuẩn tắc.
:::

::: figure fig:sepn-not-transitive {fig=a5-sepn-not-transitive width=0.8}
Tháp $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$. Mỗi bước có bậc 2 và chuẩn tắc, nhưng mở rộng bậc 4 không chuẩn tắc. Ghép thêm $i$ cho $\mathbb{Q}(\sqrt[4]{2}, i)$, trường phân rã của $x^4 - 2$, có bậc 8 và chuẩn tắc trên $\mathbb{Q}$.
:::

## Bao đóng chuẩn tắc

Một mở rộng hữu hạn không chuẩn tắc nằm bên trong một mở rộng chuẩn tắc, và có một mở rộng như vậy nhỏ nhất.

::: definition def:sepn-normal-closure (Bao đóng chuẩn tắc)
Cho $L/K$ là một mở rộng hữu hạn. Một **bao đóng chuẩn tắc của một mở rộng** $L/K$ là một mở rộng $M$ của $L$ sao cho $M/K$ chuẩn tắc và không có trường $N$ nào với $L \subseteq N \subsetneq M$ chuẩn tắc trên $K$.
:::

::: lean def:sepn-normal-closure
:::

Để dựng một bao đóng như vậy, viết $L = K(\alpha_1, \dots, \alpha_n)$ và cho $M$ là một trường phân rã trên $L$ của $f = m_{\alpha_1}\cdots m_{\alpha_n}$, tích các đa thức tối tiểu trên $K$. Các $\alpha_i$ nằm trong số các nghiệm của $f$, nên $M$ được sinh trên $K$ bởi các nghiệm của $f$. Do đó $M$ là một trường phân rã của $f$ trên $K$, và chuẩn tắc theo @thm:sepn-normal-splitting. Nếu $L \subseteq N \subseteq M$ với $N/K$ chuẩn tắc, thì mỗi $m_{\alpha_i}$ có nghiệm $\alpha_i$ trong $N$, nên nó phân rã trên $N$. Khi đó $N$ chứa mọi nghiệm của $f$, và $N = M$.

Theo @thm:splf-uniqueness, hai bao đóng chuẩn tắc của $L/K$ đẳng cấu với nhau qua một đẳng cấu cố định $L$. Với $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$, bao đóng chuẩn tắc là $\mathbb{Q}(\sqrt[3]{2}, \omega)$, có bậc 6. Mathlib có bao đóng chuẩn tắc dưới tên `IntermediateField.normalClosure`, bên trong một mở rộng chuẩn tắc cho trước.

::: check chk:sepn-normal
1. $\mathbb{Q}(\sqrt[4]{2}, i)$ có chuẩn tắc trên $\mathbb{Q}(i)$ không? $\mathbb{Q}(i)$ có chuẩn tắc trên $\mathbb{Q}$ không?
2. $\mathbb{Q}(\omega)$ có chuẩn tắc trên $\mathbb{Q}$ không, với $\omega = e^{2\pi i/3}$?
3. Tìm bao đóng chuẩn tắc của $\mathbb{Q}(\sqrt 2 + \sqrt 3)/\mathbb{Q}$.
:::
