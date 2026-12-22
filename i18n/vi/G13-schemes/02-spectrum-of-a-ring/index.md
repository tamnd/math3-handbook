---
title: "Phổ của một vành"
source: content/G13-schemes/02-spectrum-of-a-ring/index.md
source_hash: "819ec849"
translator: agent
reviewed_by: ""
---

Đa thức $t^2(t - 1)$ là một hàm trên một đường thẳng. Nó bằng không tại $1$, bằng không hai lần tại $0$, và tại $2$ nó có giá trị $4$. Số $90 = 2 \cdot 3^2 \cdot 5$ cũng giống như vậy, nếu bạn coi các số nguyên tố là các điểm. Nó bằng không tại $2$ và tại $5$, bằng không hai lần tại $3$, và tại $7$ nó có giá trị $6$, tức là số dư của nó (@fig:aff-opening). Vậy số $90$ là một hàm trên không gian nào?

::: figure fig:aff-opening {fig=g13-aff-opening width=0.95}
Số $90$ như một hàm trên các số nguyên tố. Giá trị tại $p$ là lớp của $90$ modulo $p$, và cấp của không điểm tại $p$ là số mũ của $p$ trong $90$. Giữa các số nguyên tố không có điểm nào, nên đường cong chỉ là một nét vẽ. Nó cắt đường thẳng tại $2$ và $5$, và nó tiếp xúc với đường thẳng tại $3$.
:::

Không gian ấy là $\operatorname{Spec}\mathbb{Z}$, và cách dựng đó dùng được cho mỗi vành giao hoán $A$. Trong A7, phổ $\operatorname{Spec} A$ là một không gian tôpô. Bây giờ ta thêm vào các hàm của nó. Trên tập $D(f)$, nơi $f$ không có không điểm, các hàm là các phân thức $a/f^n$. Các phân thức này dán được với nhau. Nhờ vậy $\operatorname{Spec} A$ trở thành một không gian vành địa phương, và các không gian có dạng này là các lược đồ afin.

Khi đó không có gì bị mất. Ta tìm lại được vành dưới dạng vành các hàm trên không gian, và các ánh xạ giữa các lược đồ afin là các đồng cấu vành theo chiều ngược lại. Đây là từ điển của G7 giữa các đa tạp afin và các vành của chúng, nhưng bây giờ dành cho mọi vành giao hoán.

## Mục tiêu

Sau chương này, bạn có thể:

- liệt kê các điểm của $\operatorname{Spec}$ của $\mathbb{Z}$, $\mathbb{R}[x]$, $\mathbb{Z}[x]$ và $\mathbb{Z}/n$, cùng với các trường thặng dư của chúng;
- chứng minh rằng các phân thức trùng nhau trên các phần giao thì dán được, và tính phần tử được dán;
- mô tả mọi cấu xạ từ một không gian vành địa phương đến một lược đồ afin bằng các đồng cấu vành;
- phân biệt hai lược đồ con đóng có cùng các điểm, và tính một giao bằng tổng của hai iđêan;
- tìm thớ của một ánh xạ giữa các phổ, cùng với vành của nó;
- chứng tỏ rằng mặt phẳng bỏ đi gốc tọa độ không phải là một lược đồ afin.

## Kiến thức cần có

Bạn cần Chương 1 của cuốn sách này. Từ A7 bạn cần các Chương 1 và 2: phổ cùng với tôpô của nó, và [[ring-localization|địa phương hóa]]. Từ A6 bạn cần [[tensor-product-algebras|tích tensor]] của các đại số, và từ F6 bạn cần [[equivalence-of-categories|tương đương phạm trù]]. Trong @sec:g13-recall có danh sách các sự kiện này cùng với nhãn của chúng. @sec:aff-fibres dùng việc một đại số hữu hạn chiều trên một trường là một tích của các [[local-ring|vành địa phương]].
