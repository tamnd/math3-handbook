---
title: "Một vết khi không có vết"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/01-ivbf-opening.md
source_hash: "a9c31426"
translator: agent
reviewed_by: ""
---

Trong A9, dạng Killing là một vết. Trong một đại số Kac-Moody có chiều vô hạn, vết ấy không có giá trị. Nhưng tính bất biến vẫn xác định một dạng, từng bậc một.

Một dạng song tuyến tính $(\cdot \mid \cdot)$ trên một đại số Lie $\mathfrak{g}$ là [[invariant-bilinear-form|bất biến]] khi $([x, y] \mid z) = (x \mid [y, z])$ với mọi $x, y, z$ (@def:kill-invariant). Lấy $\mathfrak{sl}_2$ với cơ sở $e, f, h = [e, f]$, khi đó $[h, e] = 2e$ và $[h, f] = -2f$. Giả sử $(\cdot \mid \cdot)$ đối xứng và bất biến, và $(e \mid f) = 1$. Khi đó
$$ (h \mid h) = ([e, f] \mid h) = (e \mid [f, h]) = 2(e \mid f) = 2, \qquad 2(e \mid e) = ([h, e] \mid e) = (h \mid [e, e]) = 0 . $$
Ngoài ra $(h \mid e) = ([e, f] \mid e) = (e \mid [f, e]) = -(e \mid h)$, nên $(h \mid e) = 0$. Theo cùng cách, $(f \mid f) = (h \mid f) = 0$. Vậy dạng ấy là $(x \mid y) = \operatorname{tr}(xy)$, và chỉ một giá trị $(e \mid f) = 1$ đã xác định nó. Dạng Killing là $4\operatorname{tr}(xy)$ (@prop:kill-sl-n).

Bây giờ cho $\mathfrak{g}(A)$ là một đại số Kac-Moody có chiều vô hạn, chẳng hạn với $A = (2, -2; -2, 2)$. Mỗi $\mathfrak{g}_\alpha$ có chiều hữu hạn, nên có vô hạn nghiệm. Các nghiệm $\alpha_i$ độc lập tuyến tính, nên có $h \in \mathfrak{h}$ sao cho $\langle \alpha_i, h \rangle = 1$ với mọi $i$. Khi đó $\operatorname{ad} h \operatorname{ad} h$ tác động trên $\mathfrak{g}_\alpha$ như phép nhân với số $\operatorname{ht}(\alpha)^2$. Vết của nó sẽ là tổng của các số $\operatorname{mult}(\alpha)\operatorname{ht}(\alpha)^2$ trên mọi nghiệm, một tổng của vô hạn số nguyên dương. Vậy dạng Killing không tồn tại.

Phép tính trong $\mathfrak{sl}_2$ chỉ ra một cách khác: cố định dạng trên $\mathfrak{h}$, rồi để tính bất biến cho phần còn lại. Với $\mathfrak{g}(A)$, cách này dùng được khi và chỉ khi $A$ đối xứng hóa được (@sec:ivbf-roots). Dạng ấy ghép cặp $\mathfrak{g}_\alpha$ với $\mathfrak{g}_{-\alpha}$, như @fig:ivbf-opening cho thấy.

::: check chk:ivbf-opening
Chỉ ra rằng $(f \mid f) = 0$ và $(h \mid f) = 0$ với dạng trên $\mathfrak{sl}_2$ ở trên, và tính dạng Killing $\kappa(h, h)$.
:::
