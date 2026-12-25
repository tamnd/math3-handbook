---
title: "Phép liên hợp phức"
source: content/N12-spectral-theory/02-self-adjointness/07-sadj-conjugation.md
source_hash: "a1ebcf48"
translator: agent
reviewed_by: ""
---

Tính các chỉ số khuyết có thể khó, nhưng nhiều khi ta chỉ muốn biết rằng một mở rộng tự liên hợp tồn tại. Von Neumann tìm ra một tính đối xứng bảo đảm $n_+ = n_-$. Hình mẫu là phép lấy liên hợp phức $u \mapsto \bar u$ trên $L^2$, giao hoán với mọi toán tử vi phân có hệ số thực.

::: definition def:sadj-conjugation (Phép liên hợp phức)
Một *phép liên hợp phức* trên $\mathcal{H}$ là một ánh xạ $C : \mathcal{H} \to \mathcal{H}$ tuyến tính liên hợp, $C(\lambda x + y) = \bar\lambda C x + C y$, với $C^2 = 1$ và $\langle C x, C y \rangle = \langle y, x \rangle$ với mọi $x, y \in \mathcal{H}$.
:::

Vậy $C$ là một song ánh bảo toàn chuẩn, và nó đưa một hệ trực chuẩn thành một hệ trực chuẩn, vì $\langle C e_j, C e_k \rangle = \langle e_k, e_j \rangle$. Trên $L^2(X, \mu)$, $C u = \bar u$ là một phép liên hợp phức, và $C u(x) = \overline{u(\phi(x))}$ cũng vậy với một ánh xạ bảo toàn độ đo $\phi$ có $\phi \circ \phi = \mathrm{id}$.

::: theorem thm:sadj-von-neumann-conjugation (Định lý von Neumann về phép liên hợp phức)
Cho $A$ đối xứng và $C$ là một phép liên hợp phức với $C D(A) \subset D(A)$ và $A C x = C A x$ với $x \in D(A)$. Khi đó $n_+ = n_-$, và $A$ có một mở rộng tự liên hợp.
:::

::: proof
Trước hết, $C$ giao hoán với $A^*$ theo cùng nghĩa đó. Cho $y \in D(A^*)$ và $x \in D(A)$. Dùng $\langle C u, C v \rangle = \langle v, u \rangle$ và $C^2 = 1$ hai lần,
$$ \langle C y, A x \rangle = \langle C A x, y \rangle = \langle A C x, y \rangle = \overline{\langle y, A C x \rangle} = \overline{\langle A^* y, C x \rangle} = \langle C x, A^* y \rangle = \langle C A^* y, x \rangle . $$
Vậy $C y \in D(A^*)$ và $A^* C y = C A^* y$. Nếu $A^* u = i u$, thì $A^* C u = C(i u) = -i C u$, nên $C$ đưa $K_+$ vào $K_-$, và theo cùng cách đưa $K_-$ vào $K_+$. Vì $C^2 = 1$, $C$ đưa $K_+$ lên $K_-$, và nó đưa một cơ sở trực chuẩn của $K_+$ thành một cơ sở trực chuẩn của $K_-$. Do đó $n_+ = n_-$. Bao đóng $\bar A$ có cùng các không gian con khuyết, nên nó có một mở rộng tự liên hợp theo @thm:sadj-extensions, và đây là một mở rộng của $A$.
:::

::: example ex:sadj-real-sturm-liouville (Các toán tử Sturm-Liouville thực)
Cho $I$ là một khoảng mở, $p > 0$ thuộc lớp $C^1$ và $q$ liên tục và thực trên $I$, và cho $\tau u = -(p u')' + q u$ trên $C_c^\infty(I)$ trong $L^2(I)$. Hai lần tích phân từng phần cho thấy nó đối xứng, và $\tau \bar u = \overline{\tau u}$ vì $p$ và $q$ là thực. Theo @thm:sadj-von-neumann-conjugation với $C u = \bar u$, mọi toán tử như vậy có các chỉ số khuyết bằng nhau và có một mở rộng tự liên hợp, dù nó xử sự thế nào ở hai đầu mút của $I$. Chẳng hạn, $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, \infty)$ có các chỉ số $(1, 1)$: các nghiệm của $-u'' = \pm i u$ bình phương khả tích tại $\infty$ là các bội của $e^{-\omega x}$ và của $e^{-\bar \omega x}$, với $\omega = \frac{1 - i}{\sqrt 2}$ và $\omega^2 = -i$.
:::

Động lượng không giao hoán với $u \mapsto \bar u$, vì nhân tử $-i$ đổi dấu. Trên $(0, 1)$, nó giao hoán với $C u(x) = \overline{u(1 - x)}$, vốn đưa $e^{-x}$ thành $e^{x - 1}$, từ $K_+$ lên $K_-$ (@ex:sadj-momentum-extensions). Trên $(0, \infty)$, các chỉ số $(1, 0)$ cho thấy không có phép liên hợp phức nào giao hoán với nó.

::: check chk:sadj-conjugation
1. Kiểm tra rằng $C u(x) = \overline{u(1 - x)}$ là một phép liên hợp phức trên $L^2(0, 1)$.
2. Phép nhân với $i$ có giao hoán với $C u = \bar u$ không?
:::
