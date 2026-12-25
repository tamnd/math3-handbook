---
title: "Tóm tắt"
source: content/A9-lie-algebras/05-semisimple-weyl/summary.md
source_hash: "3c4b6799"
translator: agent
reviewed_by: ""
---

- Hai phần của một phép suy dẫn là các phép suy dẫn (@lem:ssla-derivation-parts). Vậy trong một $L$ nửa đơn trên $\mathbb{C}$ mọi $x$ là $x_s + x_n$ với $\operatorname{ad} x_s$ chéo hóa được, $\operatorname{ad} x_n$ lũy linh và $[x_s, x_n] = 0$ (@thm:ssla-abstract-jordan).
- Dạng vết $\beta_V$ của một môđun trung thành của một đại số nửa đơn trên $\mathbb{C}$ không suy biến (@prop:ssla-trace-nondegenerate). Vậy một cơ sở $x_i$ có một cơ sở đối ngẫu $y_i$.
- Phần tử Casimir $\sum_i x_iy_i$ giao hoán với $L$ (@prop:ssla-casimir-commutes). Với $V$ bất khả quy trung thành trên $\mathbb{C}$, $c_V = \dim L/\dim V$ (@prop:ssla-casimir-scalar).
- Với $\mathfrak{sl}_2$ và $\operatorname{tr}(xy)$ trên $\mathbb{C}^2$, $c = ef + \tfrac12h^2 + fe$ là $\tfrac12m(m + 2)$ trên $V(m)$. Với $\mathfrak{sl}_3$ và $\operatorname{tr}(xy)$ trên $\mathbb{C}^3$, nó là $\tfrac83$ trên $\mathbb{C}^3$ và $6$ trên môđun phụ hợp.
- Định lý Weyl: trên $\mathbb{C}$, mọi môđun con của một môđun hữu hạn chiều của một đại số nửa đơn có một phần bù (@thm:ssla-weyl). Trường hợp đối chiều $1$ dùng hạt nhân của phần tử Casimir (@lem:ssla-codim-one). Trường hợp tổng quát dùng $\operatorname{Hom}(V, W)$.
- Nếu $L \subseteq \mathfrak{gl}(V)$ nửa đơn trên $\mathbb{C}$, nó chứa các phần của các phần tử của nó (@prop:ssla-parts-in-l). Mọi biểu diễn giữ nguyên $x_s$ và $x_n$ (@thm:ssla-preserve-jordan).
- Trong mọi môđun hữu hạn chiều trên $\mathbb{C}$, phần tử $h$ của một bộ ba $e, h, f$ có các trị riêng nguyên (@cor:ssla-integer-eigenvalues).
- Mọi phép suy dẫn từ một $L$ nửa đơn đến một môđun hữu hạn chiều trên $\mathbb{C}$ là $x \mapsto xv$ với một vectơ $v$ (@prop:ssla-whitehead).
- Định lý Weyl không còn đúng cho các đại số không nửa đơn, trong đặc số $p$, và trong số chiều vô hạn (@ex:ssla-no-complement, @ex:ssla-char-p, @ex:ssla-infinite).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_s$ | phần nửa đơn của một phần tử $x$ của một đại số Lie nửa đơn | @sec:ssla-jordan |
| $x_n$ | phần lũy linh của một phần tử $x$ của một đại số Lie nửa đơn | @sec:ssla-jordan |
| $c_\beta$ | phần tử Casimir của một dạng bất biến, đối xứng và không suy biến $\beta$ trên một đại số Lie, tức tổng các $x_i y_i$ trên các cơ sở đối ngẫu | @sec:ssla-casimir |
| $c_V$ | phần tử Casimir của dạng vết của một môđun trung thành $V$ | @sec:ssla-casimir |
