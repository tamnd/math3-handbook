---
title: Tóm tắt
source: content/F14-monoidal-categories/03-string-diagrams/summary.md
source_hash: "8b66f310"
translator: agent
reviewed_by: ""
---

- Một bộ ký hiệu monoidal có các chữ và các hộp, và mỗi hộp có một từ nguồn và một từ đích (@def:strd-signature). Một biểu đồ dây là một dãy hữu hạn các tầng $(u, f, v)$ khớp với nhau (@def:strd-diagram).
- Bước hoán đổi đổi chỗ hai tầng kề nhau khi một hộp đứng ở bên phải hộp kia, và các từ quyết định điều này (@def:strd-interchange). Nó bao gồm cả các hộp có nguồn hoặc đích rỗng.
- Các biểu đồ, xét sai khác bước hoán đổi, là phạm trù monoidal ngặt tự do trên bộ ký hiệu (@thm:strd-free).
- Trong mỗi phạm trù monoidal, một biểu đồ có đúng một giá trị cho mỗi cách chọn dấu ngoặc ở nguồn và ở đích (@thm:strd-value).
- Các đẳng thức giữa các hình là đúng trong mỗi phạm trù monoidal (@cor:strd-sound), và bước hoán đổi tìm được mọi đẳng thức đúng trong tất cả các phạm trù ấy (@cor:strd-complete).
- Giá trị của một đồ thị phẳng tiến không thay đổi dưới một phép biến dạng (@thm:strd-joyal-street, chỉ phát biểu, không chứng minh).
- Các hộp và các đẳng thức trình bày một phạm trù monoidal ngặt (@prop:strd-presentation). Một vô hướng đi qua được mọi hộp, nhưng không phải sợi nào nó cũng đi qua được.
- Lớp của một biểu đồ là hữu hạn, nên sự bằng nhau là quyết định được (@prop:strd-decidable). Với $a \to ()$ ở trên $() \to b$, lớp có 3 biểu đồ.
- Với các hàm tử, các miền là các phạm trù. Một phép liên hợp là một cặp sợi uốn cong kéo thẳng được (@prop:strd-adjunction), và các luật đơn tử của nó là một bước hoán đổi và hai zigzag.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma$ | một bộ ký hiệu monoidal với các chữ $S$ và các hộp $B$ | @sec:strd-diagrams |
| $s(f)$, $t(f)$ | nguồn và đích của một hộp $f$ | @sec:strd-diagrams |
| $(u, f, v)$ | tầng có hộp $f$, từ $u$ ở bên trái nó và $v$ ở bên phải nó | @sec:strd-diagrams |
| $x \cdot d \cdot y$ | biểu đồ $d$ với các sợi của $x$ ở bên trái và của $y$ ở bên phải | @sec:strd-diagrams |
| $d \sim e$ | $d$ và $e$ khác nhau hữu hạn bước hoán đổi | @sec:strd-interchange |
| $\mathcal{D}(\Sigma)$ | phạm trù monoidal ngặt tự do trên $\Sigma$ | @sec:strd-interchange |
| $X_a$, $X_f$ | vật của $a$ và cấu xạ của $f$ trong một phép gán $X$ | @sec:strd-interchange |
| $d(X)$ | giá trị của biểu đồ $d$ cho một phép gán $X$ | @sec:strd-value |
| $d_{v, w}(X)$ | giá trị của $d$ đi từ $v$ tới $w$, là hai từ có dấu ngoặc | @sec:strd-value |
| $\sim_R$ | quan hệ giữa các biểu đồ chỉ khác nhau bởi các bước hoán đổi và các đẳng thức trong $R$ | @sec:strd-calculus |
| $\mathcal{D}(\Sigma \mid R)$ | phạm trù monoidal ngặt của các biểu đồ với các đẳng thức $R$ | @sec:strd-calculus |
