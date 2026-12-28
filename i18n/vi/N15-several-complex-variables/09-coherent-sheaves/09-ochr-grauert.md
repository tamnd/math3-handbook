---
title: "Ánh xạ riêng"
source: content/N15-several-complex-variables/09-coherent-sheaves/09-ochr-grauert.md
source_hash: "b3a41845"
translator: agent
reviewed_by: ""
---

Đối với một ánh xạ hữu hạn, ảnh trực tiếp của một bó mạch lạc là mạch lạc. Đối với một ánh xạ riêng có các thớ với số chiều dương, điều này vẫn đúng, và nó còn đúng cho nhiều bó hơn. Cho $F : X \to Y$ là một ánh xạ chỉnh hình và $\mathcal{F}$ là một bó mạch lạc trên $X$. Với $q \ge 0$, gọi $R^qF_\ast\mathcal{F}$ là bó hóa trên $Y$ của tiền bó $V \mapsto H^q(F^{-1}(V), \mathcal{F})$, trong đó $H^q(F^{-1}(V), \mathcal{F})$ là [[sheaf-cohomology|đối đồng điều]] của $\mathcal{F}$ trên $F^{-1}(V)$ (@def:drvf-sheaf-cohomology). Với $q = 0$, đó là $F_\ast\mathcal{F}$.

::: theorem thm:ochr-grauert (Ảnh trực tiếp qua ánh xạ riêng) {lean="none: phát biểu không kèm chứng minh, Mathlib không có bó giải tích mạch lạc"}
Cho $F : X \to Y$ là một ánh xạ chỉnh hình riêng giữa các không gian phức, và cho $\mathcal{F}$ là một bó mạch lạc trên $X$. Khi đó mọi bó $R^qF_\ast\mathcal{F}$ với $q \ge 0$ đều mạch lạc trên $Y$.
:::

Đây là một định lý của Grauert [@grauert1960], được phát biểu không kèm chứng minh. Ta đã chứng minh một trường hợp: với $F$ hữu hạn và $q = 0$, đó là @thm:ochr-finite. Chứng minh tổng quát dùng các đánh giá cho các chuỗi lũy thừa và các giới hạn trong các không gian có số chiều vô hạn.

Cho $Y$ là một điểm. Khi đó $\mathcal{O}_Y = \mathbb{C}$, một bó mạch lạc là một không gian vectơ có số chiều hữu hạn, và $F$ là ánh xạ riêng khi và chỉ khi $X$ compact. Vậy định lý trên chứa một kết quả có trước đó.

::: theorem thm:ochr-cartan-serre (Số chiều hữu hạn) {lean="none: phát biểu không kèm chứng minh, một trường hợp của thm:ochr-grauert"}
Cho $X$ là một không gian phức compact, và cho $\mathcal{F}$ là một bó mạch lạc trên $X$. Khi đó $\dim_{\mathbb{C}} H^q(X, \mathcal{F}) < \infty$ với mọi $q \ge 0$.
:::

Đây là định lý của Cartan và Serre. Định lý này cũng được phát biểu không kèm chứng minh. Bạn có thể tìm thấy cả hai định lý trong cuốn sách của Demailly [@demailly2012, Chương IX]. Tính compact là cần thiết: $H^0(\mathbb{C}, \mathcal{O}) = \mathcal{O}(\mathbb{C})$ có số chiều vô hạn.

Không chứng minh nào trong tập này dùng hai định lý trên. Trong Chương 10, ta tính đối đồng điều của các bó mạch lạc trên các đa đĩa và trên các miền giả lồi. Ở đó, đối đồng điều này bằng $0$ với $q \ge 1$.

::: check chk:ochr-grauert
1. Hai định lý trên nói gì đối với một tập hữu hạn $X$ gồm các điểm đơn?
2. Phép chiếu $F : \mathbb{C} \times \mathbb{C} \to \mathbb{C}$, $F(y, x) = y$, không phải là ánh xạ riêng. Chỉ ra rằng $F_\ast\mathcal{O}$ không có kiểu hữu hạn.
:::
