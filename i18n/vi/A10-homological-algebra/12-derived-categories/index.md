---
title: "Phạm trù dẫn xuất"
source: content/A10-homological-algebra/12-derived-categories/index.md
source_hash: "8445cfa0"
translator: agent
reviewed_by: ""
---

Khó làm việc với một nhóm abel khi phép nhân với $2$ không là toàn ánh mà cũng không là đơn ánh. Vì vậy ta đã thay nó bằng các phức. Nhóm $\mathbb{Z}/2$ có một giải thức gồm các nhóm tự do, một giải thức khác có thêm một hạng tử, và một giải thức nội xạ (@fig:dcat-opening). Mỗi giải thức trả lời những câu hỏi mà bản thân nhóm không trả lời, và tất cả đều có cùng đối đồng điều. Trong phạm trù nào bốn phức này là cùng một vật?

::: figure fig:dcat-opening {fig=a10-dcat-opening width=0.95}
Nhóm $\mathbb{Z}/2$ và ba giải thức của nó, mỗi giải thức có ghi các bậc. Các mũi tên là các tựa đẳng cấu. Trong phạm trù các phức, không phức nào trong bốn phức đẳng cấu với phức bên cạnh, và chỉ hai phức ở bên trái là tương đương đồng luân.
:::

Phạm trù đồng luân chưa đủ lớn. Ở đó một tựa đẳng cấu không nhất thiết có nghịch đảo, vì có thể không có cấu xạ nào đi ngược lại. *Phạm trù dẫn xuất* thêm vào các nghịch đảo này. Các vật của nó là các phức, và một cấu xạ từ $X$ đến $Y$ là một cặp mũi tên $X \leftarrow W \to Y$, trong đó mũi tên thứ nhất là một tựa đẳng cấu. Chương 11 đã dựng bộ máy biến những cặp như vậy thành một phạm trù. Chương này áp dụng bộ máy đó cho các phức acyclic.

Trong phạm trù thu được, một vật và các giải thức của nó đẳng cấu với nhau. Các nhóm $\operatorname{Ext}^n(A, B)$ là các nhóm cấu xạ, tích của chúng là phép hợp thành, và một dãy khớp ngắn là một tam giác. Cái giá phải trả là một cấu xạ không còn là một ánh xạ, và đối đồng điều không nhìn thấy mọi cấu xạ. Một phần lớn của chương chỉ ra cách tính toán bất chấp điều này.

## Mục tiêu

Sau chương này, bạn có thể:

- nói một cấu xạ của phạm trù dẫn xuất là gì, và quyết định khi nào hai cấu xạ bằng nhau;
- tìm $\operatorname{Ext}^n(A, B)$ như một nhóm cấu xạ, và viết ra cấu xạ của một mở rộng cùng với dấu của nó;
- tính các cấu xạ bằng các phức gồm các vật nội xạ hoặc xạ ảnh, kể cả với các phức không bị chặn;
- quyết định trong các ví dụ xem một phức có là tổng của các vật đối đồng điều đã dịch chuyển của nó hay không;
- mô tả một tim của một phạm trù dẫn xuất, và nhận ra các phức hoàn hảo.

## Kiến thức cần có

Bạn cần các phức, các phép cắt cụt và phức Hom từ Chương 1, và nón từ Chương 2. Từ Chương 3 bạn cần giải thức của một phức, và từ Chương 5 bạn cần các nhóm $\operatorname{Ext}^n$ và các lớp của các mở rộng. Chương 11 được dùng trong mọi mục, trước hết là thương Verdier và các đối giới hạn đồng luân.
