---
title: "Các đầu của nhóm"
source: content/G17-geometric-group-theory/05-ends-of-groups/index.md
source_hash: "89ca006b"
translator: agent
reviewed_by: ""
---

Lấy một con đường dài vô hạn về cả hai hướng, và đóng một đoạn ở giữa. Còn lại hai phần vô hạn. Bây giờ lấy một mặt phẳng vô hạn và bỏ đi một hình tròn. Chỉ còn một phần, dù hình tròn lớn đến đâu. Trong một cây vô hạn rẽ nhánh tại mỗi đỉnh, số phần còn lại càng ngày càng nhiều khi hình tròn lớn dần (@fig:gend-opening).

::: figure fig:gend-opening {fig=g17-gend-opening width=1.0}
Các đồ thị Cayley của $\mathbb{Z}$, $\mathbb{Z}^2$ và $F_2$ khi bỏ đi hình cầu bán kính $1$. Các đỉnh bị bỏ được vẽ rỗng. Trong $\mathbb{Z}$ còn lại hai phần vô hạn, trong $\mathbb{Z}^2$ còn một, và trong $F_2$ còn mười hai.
:::

Số các phần vẫn còn vô hạn là số *đầu*. Nó như nhau với mọi tập phần tử sinh hữu hạn của một nhóm. Một nhóm hữu hạn sinh có $0$, $1$, $2$ hoặc vô số đầu, và không có khả năng nào khác. Nếu có ít nhất hai đầu, thì một vài cạnh cắt đồ thị Cayley thành hai phía vô hạn. Từ các lát cắt như vậy, ta dựng một cây mà nhóm tác động lên. Đây là định lý chính của chương.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các đầu của một đồ thị, và chứng minh rằng một tựa đẳng cự bảo toàn chúng;
- chứng minh rằng một nhóm có một đầu, nhờ các đường đi vòng quanh một tập hữu hạn;
- nhận ra các nhóm có hai đầu: đó là các nhóm chứa $\mathbb{Z}$ với chỉ số hữu hạn;
- tìm các lát cắt hẹp của một đồ thị Cayley, và đếm các cạnh tại bốn góc của hai lát cắt;
- dựng một cây từ một tập các lát cắt lồng nhau, và mô tả tác động của nhóm lên cây đó.

## Kiến thức cần có

Bạn cần đồ thị Cayley (@def:cos-cayley-graph), cây (@def:svk-graph), tích tự do (@def:svk-free-product), mêtric từ (@def:wmet-word-metric) và các ví dụ của @sec:wmet-gallery. Từ Chương 2 bạn cần tựa đẳng cự (@def:qiso-quasi-isometry) và bổ đề Švarc-Milnor (@thm:qiso-svarc-milnor). Mục 5.3 dùng tập Cantor (@def:cpt-cantor-set).

Trong chương này, một *đồ thị* là liên thông, có ít nhất một đỉnh và không có cạnh bội. Các cạnh của nó có độ dài $1$. Nó *hữu hạn địa phương* nếu mỗi đỉnh chỉ có hữu hạn cạnh. Ta gọi $V$ là tập các đỉnh, và $d$ là khoảng cách trên $V$. Một tập đỉnh là *liên thông* nếu hai điểm bất kỳ của nó được nối bởi một đường đi nằm trong tập đó. Với một tập phần tử sinh hữu hạn $S$ của một nhóm $G$, ta dùng đồ thị Cayley đơn của @sec:wmet-graph. Vậy một phần tử cấp $2$ trong $S$ cho một cạnh chứ không phải hai. Nhóm $G$ tác động lên đồ thị này từ bên trái, và tác động này trên các đỉnh là tự do.
