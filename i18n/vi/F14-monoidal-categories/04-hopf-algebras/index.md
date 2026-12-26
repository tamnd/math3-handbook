---
title: Vị nhóm, môđun và đại số Hopf trong một phạm trù monoidal
source: content/F14-monoidal-categories/04-hopf-algebras/index.md
source_hash: "a945977c"
translator: agent
reviewed_by: ""
---

Có hai nhóm bốn phần tử, $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$. Các đại số nhóm của chúng trên $\mathbb{C}$ là cùng một đại số: cả hai đều là $\mathbb{C}^4$ với phép nhân theo từng tọa độ. Vậy đại số ấy đã đánh mất nhóm. Ta phải thêm gì để lấy lại nhóm?

::: figure fig:hpfm-two-groups {fig=f14-hpfm-two-groups width=0.95}
Hai nhóm nằm trong cùng một đại số $\mathbb{C}^4$. Mỗi phần tử của nhóm là một vectơ gồm bốn số, và phép nhân được làm theo từng tọa độ. Bên trái: các lũy thừa của $g = (1, i, -1, -i)$. Bên phải: các tích của $a = (1, -1, 1, -1)$ và $b = (1, 1, -1, -1)$. Mỗi bảng cho tích của hai phần tử.
:::

Câu trả lời là một ánh xạ đi theo chiều ngược lại. Phép nhân đưa hai phần tử về một phần tử. Một *phép đối nhân* đưa một phần tử thành một tổng các cặp, và với đại số nhóm thì đó là $g \mapsto g \otimes g$. @fig:hpfm-two-groups cho thấy một đại số, nhưng hai phép đối nhân trên đại số đó khác nhau, và mỗi phép đều ghi nhớ nhóm của nó.

Một đại số có một ánh xạ như thế, khớp với phép nhân của đại số, là một song đại số. Nếu nó còn có một ánh xạ thay cho phép lấy nghịch đảo thì nó là một đại số Hopf. Mọi tiên đề đều là đẳng thức giữa các biểu đồ dây. Vì vậy các định nghĩa có nghĩa trong mỗi phạm trù monoidal đối xứng, và trong phạm trù tập hợp chúng cho lại các nhóm. Ở gần cuối chương, ta dựng một đại số bốn chiều; nó là một đại số Hopf nhưng không đến từ nhóm nào.

## Mục tiêu

Sau chương này, bạn có thể:

- chuyển một định nghĩa viết bằng phần tử thành các biểu đồ dây, cho vị nhóm, môđun, đối vị nhóm và đại số Hopf;
- viết mỗi ánh xạ bảo toàn thứ tự thành tích tensor của các phép nhân lặp, và giải thích vì sao điều đó làm cho một vị nhóm trở thành vị nhóm phổ dụng;
- tính toán với ký hiệu Sweedler và với tích chập;
- chứng minh rằng ánh xạ đối cực là duy nhất và đảo thứ tự các tích, và xác định xem một song đại số có ánh xạ đối cực hay không;
- dựng các đại số Taft và tính toán với đại số Sweedler bốn chiều;
- tìm đối ngẫu của một đại số Hopf hữu hạn chiều, và chứng minh rằng một đại số là đại số Frobenius.

## Kiến thức cần có

Bạn cần [[monoidal-category|phạm trù monoidal]] (@def:mcc-monoidal), [[monoidal-functor|hàm tử monoidal]] lỏng và mạnh (@def:mcc-monoidal-functor), phép đối xứng (@def:mcc-braided) và [[monoid-object|vật vị nhóm]] (@def:mcc-monoid-object) từ F6. Từ tập sách này bạn cần các ví dụ của Chương 1, quy tắc cho phép bỏ $\alpha$, $\lambda$ và $\rho$ (@cor:mlch-diagrams), và các hình của @sec:strd-value. Từ A2 và A6 ta dùng [[tensor-product|tích tensor]] của các không gian vectơ cùng với cơ sở của nó (@thm:tp-basis, và @prop:mcc-free-strong cho cơ sở vô hạn), [[dual-space|không gian đối ngẫu]] (@thm:dual-basis), [[group-algebra|đại số nhóm]] (@def:lmod-group-algebra) và phép nhân trên $A \otimes B$ (@thm:tnsm-algebra).
