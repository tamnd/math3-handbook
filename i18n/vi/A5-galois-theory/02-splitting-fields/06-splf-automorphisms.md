---
title: Tự đẳng cấu của một mở rộng
source: content/A5-galois-theory/02-splitting-fields/06-splf-automorphisms.md
source_hash: "6909f572"
translator: agent
reviewed_by: ""
---

Phép liên hợp phức $a + bi \mapsto a - bi$ là một song ánh $\mathbb{C} \to \mathbb{C}$ tôn trọng phép cộng và phép nhân, và nó giữ cố định mọi số thực. Nó đổi chỗ hai nghiệm $\pm i$ của $x^2 + 1$. Mục này nghiên cứu các ánh xạ như vậy cho một mở rộng bất kỳ.

::: definition def:splf-automorphism (Tự đẳng cấu của một mở rộng)
Cho $L/K$ là một mở rộng. Một **tự đẳng cấu của mở rộng** $L/K$, hay một **K-tự đẳng cấu** của $L$, là một đẳng cấu trường $\sigma \colon L \to L$ với $\sigma(c) = c$ với mọi $c \in K$. Các K-tự đẳng cấu của $L$ tạo thành một nhóm với phép hợp thành, ký hiệu là $\operatorname{Aut}(L/K)$.
:::

::: lean def:splf-automorphism
:::

Ánh xạ đồng nhất là một K-tự đẳng cấu, hợp thành của hai K-tự đẳng cấu giữ cố định $K$, và nghịch đảo của một K-tự đẳng cấu cũng vậy. Vậy $\operatorname{Aut}(L/K)$ là một nhóm con của nhóm mọi [[automorphism|tự đẳng cấu]] của $L$. Một K-tự đẳng cấu cũng là một ánh xạ tuyến tính của $L$ như một không gian vectơ trên $K$, vì $\sigma(c\beta) = \sigma(c)\sigma(\beta) = c\,\sigma(\beta)$.

::: proposition prop:splf-roots-permuted (Tự đẳng cấu hoán vị các nghiệm)
Cho $\sigma \in \operatorname{Aut}(L/K)$ và $f \in K[x]$.

1. Nếu $\alpha \in L$ là một nghiệm của $f$, thì $\sigma(\alpha)$ cũng vậy. Vậy $\sigma$ hoán vị tập $R$ các nghiệm của $f$ trong $L$.
2. Nếu $L = K(\alpha_1, \dots, \alpha_n)$, thì $\sigma$ được xác định bởi các giá trị $\sigma(\alpha_1), \dots, \sigma(\alpha_n)$.
3. Nếu $L$ sinh trên $K$ bởi tập $R$, thì phép gửi $\sigma$ tới thu hẹp của nó trên $R$ là một đồng cấu nhóm đơn ánh từ $\operatorname{Aut}(L/K)$ tới nhóm các hoán vị của $R$.
:::

::: proof
1. Cho $f = \sum a_i x^i$. Vì $\sigma$ giữ cố định mỗi $a_i$, nên $f(\sigma(\alpha)) = \sum a_i\sigma(\alpha)^i = \sigma\bigl(\sum a_i\alpha^i\bigr) = \sigma(0) = 0$. Vậy $\sigma$ ánh xạ $R$ vào $R$. Nó là đơn ánh, và $R$ hữu hạn, nên nó hoán vị $R$.
2. Mọi phần tử của $L$ là một thương của các đa thức theo các $\alpha_i$ với hệ số trong $K$ (@prop:fext-adjoin-quotients). Ánh xạ $\sigma$ giữ cố định các hệ số và tôn trọng tổng, tích và thương, nên các giá trị $\sigma(\alpha_i)$ xác định ảnh của nó.
3. Phép thu hẹp tôn trọng phép hợp thành, nên nó là một đồng cấu. Nó là đơn ánh theo phần 2.
:::

::: lean prop:splf-roots-permuted
:::

Vậy với một trường phân rã của một đa thức bậc $n$, $\operatorname{Aut}(L/K)$ đẳng cấu với một nhóm con của $S_n$ (A3, @def:grp-symmetric-group). Theo định lý Lagrange (A3, @thm:cos-lagrange), cấp của nó chia hết $n!$. Định lý tiếp theo cho một cận chặt hơn.

::: theorem thm:splf-aut-bound (Cấp của nhóm tự đẳng cấu)
Cho $L$ là một trường phân rã của $f \in K[x]$ trên $K$. Khi đó $\lvert\operatorname{Aut}(L/K)\rvert \le [L : K]$, với dấu bằng khi các nghiệm của $f$ trong $L$ phân biệt.
:::

::: proof
Áp dụng @thm:splf-uniqueness với $K' = K$, $L' = L$ và $\sigma$ là ánh xạ đồng nhất. Các đẳng cấu $L \to L$ mở rộng ánh xạ đồng nhất của $K$ chính là các phần tử của $\operatorname{Aut}(L/K)$.
:::

::: lean thm:splf-aut-bound
:::

## Ba nhóm

::: example ex:splf-v4 (Bốn tự đẳng cấu của Q(√2, √3))
Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, trường phân rã của $(x^2 - 2)(x^2 - 3)$. Bốn nghiệm $\pm\sqrt 2, \pm\sqrt 3$ phân biệt và $[L : \mathbb{Q}] = 4$, nên $\lvert\operatorname{Aut}(L/\mathbb{Q})\rvert = 4$. Một $\mathbb{Q}$-tự đẳng cấu gửi $\sqrt 2$ tới một nghiệm của $x^2 - 2$ và $\sqrt 3$ tới một nghiệm của $x^2 - 3$. Vậy bốn tự đẳng cấu là bốn phép đổi dấu
$$ \sigma_{\epsilon, \eta} \colon \sqrt 2 \mapsto \epsilon\sqrt 2, \quad \sqrt 3 \mapsto \eta\sqrt 3, \qquad \epsilon, \eta \in \{1, -1\} , $$
được vẽ trong @fig:splf-v4. Trên cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$, ánh xạ $\sigma_{\epsilon, \eta}$ nhân các tọa độ với $1, \epsilon, \eta, \epsilon\eta$. Mỗi ánh xạ hợp với chính nó là ánh xạ đồng nhất. Vậy $\operatorname{Aut}(L/\mathbb{Q})$ là [[klein-four-group|nhóm bốn Klein]] $V_4$ (A3, @def:grp-klein-four).
:::

::: figure fig:splf-v4 {fig=a5-splf-v4 width=0.9}
Bốn tự đẳng cấu của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ trên $\mathbb{Q}$ trong một lưới 2 nhân 2, theo dấu của $\sqrt 2$ (các cột) và của $\sqrt 3$ (các hàng). Mỗi ô liệt kê ảnh của $\sqrt 2$, $\sqrt 3$ và $\sqrt 6$. Phần tử $\sqrt 6$ đổi dấu khi đúng một trong hai số $\sqrt 2$ và $\sqrt 3$ đổi dấu.
:::

::: example ex:splf-cbrt2-trivial (Một trường không có tự đẳng cấu nào ngoài ánh xạ đồng nhất)
Cho $L = \mathbb{Q}(\theta)$ với $\theta = \sqrt[3]{2}$. Một $\mathbb{Q}$-tự đẳng cấu gửi $\theta$ tới một căn bậc ba của 2 trong $L$. Trường $L$ nằm trong $\mathbb{R}$, và $\theta$ là căn bậc ba thực duy nhất của 2. Vậy $\sigma(\theta) = \theta$, và $\operatorname{Aut}(L/\mathbb{Q})$ là tầm thường, dù $[L : \mathbb{Q}] = 3$. Đẳng thức của @thm:splf-aut-bound không xảy ra ở đây, vì $L$ không phải là một trường phân rã.
:::

::: proposition prop:splf-cbrt2-s3 (Các tự đẳng cấu của Q(∛2, ω)) {lean="none: phát biểu là một phép tính trong trường phân rã của x^3 - 2 trên Q, mà Mathlib không thực hiện"}
Cho $L = \mathbb{Q}(\theta, \omega)$, trường phân rã của $x^3 - 2$. Phép thu hẹp lên ba nghiệm $\theta, \omega\theta, \omega^2\theta$ là một đẳng cấu từ $\operatorname{Aut}(L/\mathbb{Q})$ tới nhóm $S_3$ của mọi hoán vị của các nghiệm. Nhóm này sinh bởi
$$ \rho \colon \theta \mapsto \omega\theta, \ \omega \mapsto \omega \qquad\text{và}\qquad \kappa \colon \theta \mapsto \theta, \ \omega \mapsto \omega^2 , $$
trong đó $\rho$ có cấp 3 và $\kappa$ là phép liên hợp phức.
:::

::: proof
Các nghiệm phân biệt và $[L : \mathbb{Q}] = 6$, nên $\operatorname{Aut}(L/\mathbb{Q})$ có cấp 6 theo @thm:splf-aut-bound. Theo @prop:splf-roots-permuted nó nhúng vào $S_3$, nhóm cũng có cấp 6. Vậy phép nhúng là toàn ánh. Một tự đẳng cấu gửi $\theta$ tới một trong 3 nghiệm của $x^3 - 2$ và $\omega$ tới một trong 2 nghiệm của $x^2 + x + 1$, và hai giá trị này xác định nó. Điều đó cho nhiều nhất $3 \cdot 2 = 6$ lựa chọn, và có 6 tự đẳng cấu, nên mọi lựa chọn đều xảy ra. Nói riêng, $\rho$ tồn tại, và nó gửi $\theta \mapsto \omega\theta \mapsto \omega^2\theta \mapsto \theta$, một 3-chu trình. Phép liên hợp phức ánh xạ $L$ vào chính nó, vì nó hoán vị các nghiệm của $x^3 - 2$, các nghiệm sinh ra $L$. Nó giữ cố định $\theta$ và đổi chỗ $\omega\theta$ và $\omega^2\theta$, một chuyển vị. Một 3-chu trình và một chuyển vị sinh ra $S_3$.
:::

Các nghiệm của $x^3 - 2$ là các đỉnh của một tam giác đều, và sáu tự đẳng cấu tác động lên chúng như sáu phép đối xứng của tam giác (@fig:splf-s3-triangle). Tự đẳng cấu $\rho$ là phép quay một phần ba vòng, và $\kappa$ là phép phản xạ qua trục thực. Điều này khớp với đẳng cấu $D_3 \cong S_3$ của A3, @ex:grp-d3-s3.

::: figure fig:splf-s3-triangle {fig=a5-splf-s3-triangle width=0.95}
Sáu tự đẳng cấu của $\mathbb{Q}(\sqrt[3]{2}, \omega)$ như các phép đối xứng của tam giác các nghiệm của $x^3 - 2$. Hàng trên: ánh xạ đồng nhất, $\rho$ và $\rho^2$, các phép quay 0, 120 và 240 độ. Hàng dưới: $\kappa$, $\rho\kappa$ và $\rho^2\kappa$, các phép phản xạ. Trong mỗi khung, một mũi tên đi từ mỗi nghiệm tới ảnh của nó.
:::

Nhóm tự đẳng cấu của $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$ trong @ex:splf-x4-plus-1 cũng có cấp 4. Các phần tử của nó gửi $\zeta_8$ tới $\zeta_8^k$ với $k = 1, 3, 5, 7$. Vì $k^2 \equiv 1 \pmod 8$ với $k$ lẻ, mỗi phần tử có cấp nhiều nhất là 2, và nhóm lại là $V_4$. Nó hoán vị bốn nghiệm, nhưng nó còn rất xa mới là toàn bộ $S_4$: theo phần 2 của @prop:splf-roots-permuted, ảnh của $\zeta_8$ xác định tự đẳng cấu.

::: pitfall pit:splf-aut-not-all-perms (Không phải mọi hoán vị của các nghiệm đều là tự đẳng cấu)
Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, phép đổi chỗ $\sqrt 2 \leftrightarrow \sqrt 3$ giữ cố định $-\sqrt 2$ và $-\sqrt 3$ là một hoán vị của bốn nghiệm, nhưng không tự đẳng cấu nào thực hiện nó. Một tự đẳng cấu gửi một nghiệm của $x^2 - 2$ tới một nghiệm của $x^2 - 2$. Nhóm $V_4$ có 4 phần tử, còn bốn nghiệm có $4! = 24$ hoán vị.
:::

::: check chk:splf-automorphisms
1. Liệt kê các phần tử của $\operatorname{Aut}(\mathbb{Q}(i)/\mathbb{Q})$.
2. Trong $\mathbb{Q}(\sqrt[3]{2}, \omega)$, tính $\rho^2(\sqrt[3]{4})$ và $\kappa\rho(\omega\sqrt[3]{2})$.
3. Ánh xạ $a + b\sqrt 2 \mapsto a + 2b\sqrt 2$ có phải là một tự đẳng cấu của $\mathbb{Q}(\sqrt 2)$ không?
:::
