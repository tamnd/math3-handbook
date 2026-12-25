---
title: Các nghiệm ở đâu?
source: content/A5-galois-theory/02-splitting-fields/01-splf-roots.md
source_hash: "4712656c"
translator: agent
reviewed_by: ""
---

Một đa thức trên một trường $K$ có thể không có nghiệm nào trong $K$. Chương 1 ghép thêm từng nghiệm một. Mục này đòi hỏi mọi nghiệm cùng một lúc, và bắt đầu với ba đa thức nhỏ.

1. Đa thức $x^2 + 1$ không có nghiệm trong $\mathbb{R}$, vì bình phương của một số thực không âm. Trong $\mathbb{C} = \mathbb{R}(i)$ nó phân tích thành $(x - i)(x + i)$.
2. Đa thức $x^2 - 2$ không có nghiệm trong $\mathbb{Q}$. Trong $\mathbb{Q}(\sqrt 2)$ nó phân tích thành $(x - \sqrt 2)(x + \sqrt 2)$.
3. Đa thức $x^2 + x + 1$ không có nghiệm trong $\mathbb{F}_2$, vì nó nhận giá trị 1 tại 0 và tại 1. Trong $\mathbb{F}_4 = \mathbb{F}_2(\alpha)$ với $\alpha^2 = \alpha + 1$, nó phân tích thành $(x - \alpha)(x - \alpha - 1)$. Thật vậy $\alpha + (\alpha + 1) = 1$ và $\alpha(\alpha + 1) = \alpha^2 + \alpha = 1$, và đó là các hệ số, vì $-1 = 1$ trong $\mathbb{F}_2$.

Trong mỗi trường hợp, một nghiệm là đủ. Khi trường đã chứa một nghiệm của một đa thức monic bậc hai, nghiệm kia bằng hệ số của $x$ đổi dấu, trừ đi nghiệm thứ nhất. Vậy trường chứa cả hai nghiệm.

::: definition def:splf-splits (Đa thức tách được hoàn toàn)
Cho $L/K$ là một mở rộng và $f \in K[x]$ là một đa thức bậc $n \geq 1$. Khi đó $f$ **tách được hoàn toàn** trên $L$ khi
$$ f = c\,(x - \alpha_1)(x - \alpha_2) \cdots (x - \alpha_n) $$
với $c \in K$ và $\alpha_1, \dots, \alpha_n \in L$. Một đa thức tách được hoàn toàn trên $L$ là một đa thức có tính chất đó trên $L$.
:::

::: lean def:splf-splits
:::

Các $\alpha_i$ không nhất thiết phân biệt, và $c$ là hệ số cao nhất của $f$. Nếu $f$ tách được hoàn toàn trên $L$, thì $\alpha_1, \dots, \alpha_n$ là mọi nghiệm của nó trong $L$, và trong mọi trường lớn hơn. Một nghiệm $\beta$ trong một trường lớn hơn cho $c\prod(\beta - \alpha_i) = 0$, nên $\beta$ là một trong các $\alpha_i$. Theo định lý về nghiệm và nhân tử (A4, @prop:pring-factor-theorem), $f$ tách được hoàn toàn trên $L$ đúng khi nó có $n$ nghiệm trong $L$ tính cả bội.

::: proposition prop:splf-split-factors (Tách hoàn toàn và các nhân tử)
Cho $L/K$ là một mở rộng và $f = gh$ với $g, h \in K[x]$ có bậc ít nhất 1. Khi đó $f$ tách được hoàn toàn trên $L$ đúng khi cả $g$ và $h$ đều tách được hoàn toàn trên $L$.
:::

::: proof
Nếu $g$ và $h$ tách được hoàn toàn, thì nhân các phân tích của chúng cho một phân tích của $f$. Ngược lại, giả sử $f$ tách được hoàn toàn như trong @def:splf-splits. Vành $L[x]$ là một miền iđêan chính, nên nó có phân tích duy nhất (A4, @thm:ufd-pid-ufd), và các nhân tử bất khả quy của $f$ trong $L[x]$ là các $x - \alpha_i$. Vậy mọi nhân tử của $f$ trong $L[x]$, và nói riêng $g$ và $h$, là một hằng số nhân với một tích của một số trong chúng.
:::

::: lean prop:splf-split-factors
:::

## Các căn bậc ba của 2

Bây giờ lấy $f = x^3 - 2$ trên $\mathbb{Q}$ và $\theta = \sqrt[3]{2}$. Trong $\mathbb{Q}(\theta)$ đa thức có nghiệm $\theta$, và phép chia cho $x - \theta$ cho
$$ x^3 - 2 = (x - \theta)(x^2 + \theta x + \theta^2) . $$
Nhân tử bậc hai có biệt thức $\theta^2 - 4\theta^2 = -3\theta^2 < 0$, nên nó không có nghiệm thực. Trường $\mathbb{Q}(\theta)$ nằm trong $\mathbb{R}$, nên $x^3 - 2$ không tách được hoàn toàn trên $\mathbb{Q}(\theta)$. Hai nghiệm còn lại là $\omega\theta$ và $\omega^2\theta$, ở các đỉnh của tam giác trong @fig:splf-opening. Ở đây một nghiệm là không đủ.

Điều tương tự đúng với hai nghiệm còn lại. Ánh xạ $\mathbb{Q}[x]/(x^3 - 2) \to \mathbb{Q}(\omega\theta)$ gửi lớp của $x$ tới $\omega\theta$ là một đẳng cấu (@thm:fext-simple-structure). Hợp nó với nghịch đảo của cùng ánh xạ đó cho $\theta$. Kết quả là một đẳng cấu $\mathbb{Q}(\theta) \to \mathbb{Q}(\omega\theta)$ gửi $\theta$ tới $\omega\theta$. Nếu $x^3 - 2$ tách được hoàn toàn trên $\mathbb{Q}(\omega\theta)$, thì đẳng cấu theo chiều ngược lại sẽ làm nó tách được hoàn toàn trên $\mathbb{Q}(\theta)$. Vậy không trường nào có bậc 3 trên $\mathbb{Q}$ chứa cả ba nghiệm.

Một trường chứa cả ba nghiệm thì chứa $\theta$ và $\omega = \omega\theta/\theta$, nên nó chứa $\mathbb{Q}(\theta, \omega)$. Trường đó có bậc 6 trên $\mathbb{Q}$ (@ex:fext-cbrt2-omega). Vậy câu trả lời cho câu hỏi ở phần mở đầu là 6, gấp đôi bậc của một nghiệm.

::: pitfall pit:splf-one-root (Một nghiệm không cho mọi nghiệm)
Với một đa thức bậc hai, một nghiệm cho nghiệm kia. Với một đa thức bậc ba thì có thể không: $\mathbb{Q}(\sqrt[3]{2})$ chứa một nghiệm của $x^3 - 2$ và thiếu hai nghiệm. Với một số đa thức bậc ba, một nghiệm là đủ. @ex:splf-cubic-one-root chỉ ra rằng mỗi nghiệm của $x^3 - 3x + 1$ là một đa thức của một nghiệm bất kỳ khác.
:::

::: check chk:splf-roots
1. Đa thức $x^2 + 1$ có tách được hoàn toàn trên $\mathbb{F}_2$ không? Trên $\mathbb{F}_3$? Trên $\mathbb{F}_5$?
2. Phân tích $x^4 - 4$ trên $\mathbb{Q}$, trên $\mathbb{Q}(\sqrt 2)$ và trên $\mathbb{Q}(\sqrt 2, i)$. Đa thức tách được hoàn toàn trên trường nào trong các trường này?
3. Cho $f \in K[x]$ có bậc 2 với một nghiệm $\alpha \in L$. Viết nghiệm kia theo $\alpha$ và các hệ số của $f$.
:::
