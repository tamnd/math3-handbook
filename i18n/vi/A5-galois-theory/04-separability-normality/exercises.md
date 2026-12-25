---
title: Bài tập
source: content/A5-galois-theory/04-separability-normality/exercises.md
source_hash: "8d526b3b"
translator: agent
reviewed_by: ""
---

::: exercise exr:sepn-multiple-roots {level=1}
Tìm các nghiệm bội của $f = x^4 - 2x^3 + 2x - 1$ trên $\mathbb{Q}$ bằng cách tính $\gcd(f, f')$. Sau đó phân tích $f$ thành nhân tử và cho bội của mỗi nghiệm.
:::

::: exercise exr:sepn-f3-cubic {level=1}
$x^3 + x + 1$ có tách được trên $\mathbb{F}_3$ không? Nó có bất khả quy không? Phân tích nó thành nhân tử trên $\mathbb{F}_3$.
:::

::: exercise exr:sepn-sqrt23-normal {level=1}
Chứng minh rằng $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ chuẩn tắc và tách được. Liệt kê các phép K-nhúng của nó vào $\mathbb{C}$, và kiểm tra @prop:sepn-aut-equality.
:::

::: exercise exr:sepn-derivatives {level=1}
Tính đạo hàm hình thức của $x^{10} + x^5 + 1$ trên $\mathbb{F}_5$, của $x^6 + x^3 + x$ trên $\mathbb{F}_3$, và của $x^4 + x^2$ trên $\mathbb{F}_2$. Đa thức nào trong ba đa thức này tách được?
:::

::: exercise exr:sepn-artin-schreier {level=2}
Cho $p$ là một số nguyên tố. Chứng minh rằng $f = x^p - x - 1$ tách được trên $\mathbb{F}_p$. Nếu $\alpha$ là một nghiệm, chứng minh rằng $\alpha + 1$ cũng là một nghiệm, và liệt kê mọi nghiệm theo $\alpha$.
:::

::: exercise exr:sepn-primitive-i-fourth-root {level=2}
Cho $\alpha = \sqrt[4]{2}$ và $L = \mathbb{Q}(\alpha, i)$. Chứng minh rằng $[L : \mathbb{Q}] = 8$ và $\alpha + i$ là một phần tử nguyên thủy của $L/\mathbb{Q}$. (Liệt kê tám giá trị $i^a\alpha \pm i$ và chứng minh rằng chúng phân biệt.)
:::

::: exercise exr:sepn-degree-two {level=2}
Chứng minh rằng mọi mở rộng bậc 2 đều chuẩn tắc. Trong đặc số khác 2, chứng minh rằng nó cũng tách được và có dạng $K(\sqrt d)$. Trong đặc số 2, cho một mở rộng bậc 2 không tách được.
:::

::: exercise exr:sepn-normal-closure-fourth-root {level=2}
Tìm bao đóng chuẩn tắc $M$ của $\mathbb{Q}(\sqrt[4]{2})/\mathbb{Q}$ bên trong $\mathbb{C}$ và bậc của nó trên $\mathbb{Q}$. $\mathbb{Q}(\sqrt[4]{2})$ có bao nhiêu phép K-nhúng vào $M$, và có bao nhiêu tự đẳng cấu?
:::

::: exercise exr:sepn-squarefree-compute {level=2 compute=true}
Dùng `SquareFree` và `SquareFreeFp` của gói `examples/A5/separable` để tìm phân tích không có nhân tử bình phương của $x^6 - 3x^5 + 6x^3 - 3x^2 - 3x + 2$ trên $\mathbb{Q}$ và của $x^9 + x^6 + 2x^3 + 2$ trên $\mathbb{F}_3$. Kiểm tra mỗi đáp số bằng cách nhân ra.
:::

::: exercise exr:sepn-lean-separable {level=2 lean=true}
Chứng minh trong Lean rằng $x^3 - 2$ tách được trên $\mathbb{Q}$. Bổ đề `Polynomial.separable_X_pow_sub_C` nói rằng $x^n - a$ tách được khi $n \neq 0$ và $a \neq 0$ trong trường, và `norm_num` chứng minh cả hai sự kiện này.

```lean
open Polynomial in
example : (X ^ 3 - C (2 : ℚ)).Separable := by
  sorry
```
:::

::: lean exr:sepn-lean-separable
:::

::: exercise exr:sepn-higher-multiplicity {level=3}
Cho $K$ có đặc số $p$ và cho $\alpha$ là một nghiệm bội $m$ của $f$. Chứng minh rằng $\alpha$ là một nghiệm của $f'$ với bội ít nhất $m - 1$, có dấu bằng khi $p \nmid m$, và với bội ít nhất $m$ khi $p \mid m$. Cho một ví dụ trong đó $\alpha$ là một nghiệm của $f'$ với bội lớn hơn $m$.
:::

::: exercise exr:sepn-normal-embeddings {level=3}
Cho $L/K$ hữu hạn và cho $M$ là một mở rộng chuẩn tắc của $K$ chứa $L$. Chứng minh rằng $L/K$ chuẩn tắc đúng khi mọi phép K-nhúng $\sigma \colon L \to M$ đều có $\sigma(L) = L$.
:::

::: exercise exr:sepn-bad-c {level=3}
Cho $\theta = \sqrt[3]{2}$. Tìm mọi $c \in \mathbb{C}$ mà với nó hai trong sáu số $\omega^a\theta + c\omega^b$, với $a \in \{0, 1, 2\}$ và $b \in \{1, 2\}$, trùng nhau. Chứng minh rằng không giá trị nào là số hữu tỉ ngoại trừ $c = 0$, nên $\theta + c\omega$ là một phần tử nguyên thủy của $\mathbb{Q}(\theta, \omega)$ với mọi $c \in \mathbb{Q}$ khác không.
:::

::: exercise exr:sepn-infinitely-many {level=3}
Trong @prop:sepn-no-primitive, chứng minh rằng các trường $K(s + ct)$ với $c \in K$ đôi một phân biệt. (Nếu $K(s + ct) = K(s + c't)$ với $c \neq c'$, chứng minh rằng $s$ và $t$ nằm trong trường đó, và so sánh các bậc.) Kết luận rằng $L/K$ có vô hạn trường trung gian.
:::

::: exercise exr:sepn-perfect-extension {level=3}
Cho $K$ hoàn chỉnh và $L/K$ đại số. Chứng minh rằng $L/K$ tách được. Nếu $L/K$ hữu hạn, chứng minh rằng $L$ cũng hoàn chỉnh.
:::

::: exercise exr:sepn-steinitz {level=4 source=steinitz1910}
Chứng minh định lý Steinitz: một mở rộng hữu hạn $L/K$ có một phần tử nguyên thủy đúng khi nó chỉ có hữu hạn trường trung gian. Với một chiều, dùng @exr:sepn-artin. Với chiều kia, xét riêng trường hợp $K$ hữu hạn, và với $K$ vô hạn, chứng minh rằng các trường $K(\alpha + c\beta)$, $c \in K$, không thể đôi một khác nhau.
:::

::: exercise exr:sepn-artin {level=4 source=artin1944}
Cho $L = K(\gamma)$ hữu hạn, và cho $E$ là một trường trung gian. Cho $g = m_{\gamma, E}$ và cho $E_0$ là trường sinh trên $K$ bởi các hệ số của $g$. Chứng minh rằng $E_0 = E$, bằng cách so sánh $[L : E_0]$ và $[L : E]$. Kết luận rằng $L/K$ có không nhiều trường trung gian hơn số ước monic của $m_{\gamma, K}$ trong $L[x]$. Đây là con đường của Artin dẫn tới định lý phần tử nguyên thủy.
:::
