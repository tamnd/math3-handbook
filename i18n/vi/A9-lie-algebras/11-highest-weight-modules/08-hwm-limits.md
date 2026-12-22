---
title: "Bên ngoài số chiều hữu hạn"
source: content/A9-lie-algebras/11-highest-weight-modules/08-hwm-limits.md
source_hash: "a9e9049d"
translator: agent
reviewed_by: ""
---

Các môđun con của một môđun Verma của $\mathfrak{sl}_2$ lại là các môđun Verma. Với các đại số lớn hơn, các ánh xạ giữa các môđun Verma cũng đã được biết. Mục này chứng minh những điều đầu tiên và phát biểu hai định lý chính.

## Các ánh xạ giữa các môđun Verma

::: proposition prop:hwm-verma-injective (Các ánh xạ là đơn ánh) {lean="none: Mathlib has no Verma modules and no PBW theorem"}
Cho $\lambda, \mu \in H^*$. Mọi đồng cấu khác không $M(\mu) \to M(\lambda)$ là đơn ánh. Nếu có một đồng cấu như vậy, thì $\mu \leq \lambda$.
:::

::: proof
Cho $\varphi$ là một đồng cấu như vậy. Theo @prop:hwm-verma-free, $\varphi(v_\mu) = uv_\lambda$ với $u \in U(\mathfrak{n}^-)$. Vì $v_\mu$ sinh ra $M(\mu)$, $u \neq 0$. Mọi phần tử của $M(\mu)$ là $u'v_\mu$ với $u' \in U(\mathfrak{n}^-)$, và ảnh của nó là $u'uv_\lambda$. Nếu $u' \neq 0$, thì $u'u \neq 0$ theo @cor:pbw-domain, và ảnh khác $0$. Khẳng định thứ hai đúng vì $\mu$ là một trọng của $M(\lambda)$.
:::

Theo @lem:hwm-simple-step các ánh xạ như vậy tồn tại khi $\lambda(h_\alpha)$ là một số nguyên $\geq 0$ với một nghiệm đơn $\alpha$: ta được $M(\lambda - (m + 1)\alpha) \subseteq M(\lambda)$ với $m = \lambda(h_\alpha)$. Để thấy quy luật, đặt
$$ \rho = \tfrac12\sum_{\beta \in \Phi^+} \beta . $$ {#eq:hwm-rho}
Với $\mathfrak{sl}_2$ đây là $\rho = \tfrac12\alpha$, nên $\rho(h) = 1$. Với $\mathfrak{sl}_3$ nó là $\rho = \alpha_1 + \alpha_2$, và $\rho(h_{\alpha_1}) = \rho(h_{\alpha_2}) = 2 - 1 = 1$.

Trong trường hợp tổng quát $\rho(h_\alpha) = 1$ với mọi nghiệm đơn $\alpha$. Thật vậy, $s_\alpha$ hoán vị các nghiệm dương khác $\alpha$ (@lem:wgrp-simple-permutes), và nó đưa $\alpha$ đến $-\alpha$. Điều này cho $s_\alpha(\rho) = \rho - \alpha$, và $\rho(h_\alpha) = 1$. Vậy môđun con ở trên có trọng cao nhất
$$ \lambda - (\lambda + \rho)(h_\alpha)\,\alpha = s_\alpha(\lambda + \rho) - \rho . $$ {#eq:hwm-dot}
Vế phải có nghĩa với mọi nghiệm dương $\alpha$. Với $\mathfrak{sl}_2$ nó là phép phản xạ $\lambda \mapsto -\lambda - 2$.

## Hai định lý

Với $\lambda, \mu \in H^*$ và $\alpha \in \Phi^+$ ta nói rằng $\mu$ ở dưới $\lambda$ một bước nếu $(\lambda + \rho)(h_\alpha)$ là một số nguyên $\geq 1$ và $\mu = s_\alpha(\lambda + \rho) - \rho$. Ta viết $\mu \preceq \lambda$ nếu có một xích các bước như vậy từ $\lambda$ đến $\mu$, trong đó $\alpha$ có thể thay đổi theo từng bước. Xích này có thể rỗng.

Ta phát biểu hai định lý mà không chứng minh.

Định lý Verma [@verma1968] nói rằng nếu $\mu \preceq \lambda$, thì có một đồng cấu khác không $M(\mu) \to M(\lambda)$, và nó là duy nhất sai khác một thừa số. Theo @prop:hwm-verma-injective nó là đơn ánh. Vậy $M(\lambda)$ chứa đúng một môđun con đẳng cấu với $M(\mu)$.

Một định lý của Bernstein, Gelfand và Gelfand [@bernstein1971] cho chiều ngược lại. Nếu có một đồng cấu khác không $M(\mu) \to M(\lambda)$, thì $\mu \preceq \lambda$. Họ chứng minh nhiều hơn. Mọi môđun Verma có một xích hữu hạn các môđun con với các thương bất khả quy. Mỗi thương là một $L(\mu)$, và $L(\mu)$ xuất hiện đối với $M(\lambda)$ khi và chỉ khi $\mu \preceq \lambda$.

Cả hai định lý đúng với mọi $\mathfrak{g}$ nửa đơn trên $\mathbb{C}$ và mọi $\lambda, \mu \in H^*$. Các chứng minh có trong [@etingof2024, Lemma 15.9 and Theorems 15.11 and 20.13]. @exr:hwm-verma-maps chứng minh phần tồn tại của định lý Verma với $\mathfrak{sl}_3$.

::: example ex:hwm-six (Sáu môđun Verma trong $M(0)$ với $\mathfrak{sl}_3$)
Cho $\mathfrak{g} = \mathfrak{sl}_3$ và $\lambda = 0$, nên $\lambda + \rho = \rho = \alpha_1 + \alpha_2$. Các bước với ba phép phản xạ, lặp lại lâu nhất có thể, đi đến các trọng
$$ 0, \quad -\alpha_1, \quad -\alpha_2, \quad -2\alpha_1 - \alpha_2, \quad -\alpha_1 - 2\alpha_2, \quad -2\alpha_1 - 2\alpha_2 . $$
Sau khi dời đi $\rho$ chúng là sáu nghiệm, nên đây là sáu trọng khác nhau. Theo hai định lý trên $M(0)$ chứa đúng sáu môđun Verma với các trọng cao nhất này. Tại $-2\alpha_1 - 2\alpha_2$ không có $(\mu + \rho)(h_\alpha)$ nào dương, nên $M(-2\alpha_1 - 2\alpha_2)$ bất khả quy.
:::

## Phạm trù của các môđun này

Các môđun Verma và các thương của chúng nằm trong một phạm trù các môđun mà Bernstein, Gelfand và Gelfand đã đưa ra. Nó được gọi là phạm trù $\mathcal{O}$. Các vật của nó là các $\mathfrak{g}$-môđun $V$ có ba tính chất [@etingof2024, Definition 15.1].

- $V$ sinh bởi hữu hạn vectơ.
- $V$ là tổng trực tiếp của các không gian trọng của nó.
- Có hữu hạn $\lambda_1, \dots, \lambda_r \in H^*$ sao cho mọi trọng $\mu$ của $V$ thỏa mãn $\mu \leq \lambda_i$ với một $i$ nào đó.

Theo @thm:hwm-structure mọi môđun trọng cao nhất là một vật, với $r = 1$.

Mọi vật bất khả quy $V$ là một trong các $L(\lambda)$. Thật vậy, tính chất thứ ba chỉ để lại hữu hạn trọng ở trên một trọng cho trước, nên $V$ có một trọng tối đại $\lambda$. Một vectơ khác không của $V_\lambda$ là một vectơ trọng cao nhất sinh ra $V$.

## Các đại số vô hạn chiều

Cách dựng này cần một phân tích như @eq:hwm-triangular, một định lý PBW và một thứ tự trên các trọng. Nó không cần $\dim \mathfrak{g}$ hữu hạn. Các đại số Kac-Moody có một phân tích như vậy và có thể có vô hạn nghiệm dương. Chúng có các môđun Verma và các thương bất khả quy $L(\lambda)$ cùng loại [@kac1990, Chapter 9]. Tập A20 trình bày các đại số này.

::: check chk:hwm-limits
1. Cho $\mathfrak{g} = \mathfrak{sl}_2$. Với những $\lambda$ nào thì có một $\mu \neq \lambda$ với $\mu \preceq \lambda$? So sánh với @prop:hwm-sl2-verma.
2. Với $\mathfrak{sl}_3$ cho $\lambda(h_{\alpha_1}) = \lambda(h_{\alpha_2}) = -\tfrac12$. Với nghiệm dương nào bạn có thể đi một bước xuống dưới $\lambda$, và bạn đến trọng nào?
:::
