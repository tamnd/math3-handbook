---
title: Biểu đồ dây và vì sao chúng đúng
source: content/F14-monoidal-categories/03-string-diagrams/index.md
source_hash: "d938fa30"
translator: agent
reviewed_by: ""
---

Hãy vẽ một cấu xạ $f \colon A \to A'$ thành một hộp có một sợi $A$ ở phía trên và một sợi $A'$ ở phía dưới. Đặt hộp thứ hai $g \colon B \to B'$ ở bên phải $f$. @fig:strd-interchange cho thấy ba hình của cặp này.

::: figure fig:strd-interchange {fig=f14-strd-interchange width=0.95}
Hai hộp cạnh nhau, đọc từ trên xuống dưới. Bên trái: $f$ đứng cao hơn, nên $f$ đi trước. Ở giữa: $g$ đi trước. Bên phải: hai hộp có cùng độ cao, và ta không thấy thứ tự nào. Cả ba hình đều biểu thị $f \otimes g$.
:::

Hình bên trái là công thức $(1_{A'} \otimes g) \circ (f \otimes 1_B)$, và hình ở giữa là $(f \otimes 1_{B'}) \circ (1_A \otimes g)$. Theo luật hoán đổi, cả hai đều bằng $f \otimes g$. Nhiều bước trong một tính toán dài chỉ đổi các dấu ngoặc, các vật đơn vị và thứ tự của các phần. Một hình không cho thấy những thứ này, nên các bước ấy biến mất.

Một hình vẽ có phải là một chứng minh không? Chương này trả lời bằng một định lý. Một hình được ghi lại thành một danh sách các tầng, và một bước trên những danh sách như thế ứng với luật hoán đổi. @sec:strd-value chứng minh rằng mỗi hình có đúng một giá trị, khi ta đã chọn các dấu ngoặc của nguồn và của đích, và rằng bước ấy tìm được mọi đẳng thức đúng một cách tổng quát. Sau đó, một chuỗi hình là một chứng minh, và phần còn lại của tập sách viết nhiều chứng minh theo cách này.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một hình thành một danh sách các tầng, và vẽ hình của một công thức;
- dựa vào các từ để quyết định hai tầng kề nhau có hoán đổi được không;
- chứng minh rằng các biểu đồ, xét sai khác bước hoán đổi, lập thành phạm trù monoidal ngặt tự do trên các hộp của chúng;
- tính giá trị của một hình trong một phạm trù monoidal không ngặt;
- chứng minh các đẳng thức bằng một chuỗi hình, chẳng hạn các luật đơn tử của một phép liên hợp.

## Kiến thức cần có

Bạn cần [[monoidal-category|phạm trù monoidal]] (@def:mcc-monoidal), [[monoidal-functor|hàm tử monoidal]] ngặt (@def:mcc-monoidal-functor) và [[monoid-object|vật vị nhóm]] (@def:mcc-monoid-object) từ F6. Từ Chương 1 bạn cần các vô hướng (@cor:mnct-scalars) và hai tác động của chúng (@prop:mnct-two-actions), và từ Chương 2 các từ có dấu ngoặc (@def:mlch-word) và [[coherence-theorem|định lý nhất quán]] (@thm:mlch-coherence). @sec:strd-functors dùng [[adjunction|phép liên hợp]] (@def:adj-adjunction) và [[monad|đơn tử]] (@def:mnd-monad).
