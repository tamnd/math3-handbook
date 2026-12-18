---
title: Phép ngập, phép dìm và phép nhúng
source: content/G4-manifolds/03-submersions-immersions/index.md
source_hash: "3714f542"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn có thể không phải là vi phôi theo nhiều cách. Đường cong ở @fig:sie-opening (a) có vận tốc không bao giờ triệt tiêu, nhưng nó đi qua một điểm hai lần. Đường thẳng ở hình (b) quấn quanh một mặt xuyến và không bao giờ khép lại, nên nó quay lại gần mỗi điểm của nó hết lần này đến lần khác. Các đường tròn ở hình (c) là các thớ của một ánh xạ từ mặt cầu $S^3$ vào mặt cầu $S^2$, và hai đường tròn bất kỳ trong số đó móc vào nhau. Cả ba ánh xạ đều có vi phân với hạng lớn nhất có thể, vậy mà chúng vẫn hành xử theo những cách khác nhau.

::: figure fig:sie-opening {fig=g4-sie-opening width=1.0}
(a) Hình số tám $\beta(t) = (\sin 2t, \sin t)$ với $-\pi < t < \pi$. Cả hai đầu của khoảng đều chạy vào điểm $\beta(0)$. (b) Đường thẳng $t \mapsto (t, \sqrt{2}\,t)$ trên mặt xuyến, vẽ trong hình vuông đơn vị với các cạnh đối diện được dán với nhau, với $0 \le t \le 10$. (c) Sáu thớ của ánh xạ Hopf $S^3 \to S^2$ sau một phép chiếu nổi từ $S^3$ vào $\mathbb{R}^3$, cùng với đường tròn đơn vị và trục thẳng đứng, là hai thớ nữa.
:::

Chương này phân loại các ánh xạ trơn theo hạng của vi phân của chúng. Một phép dìm có vi phân đơn ánh tại mỗi điểm, và một phép ngập có vi phân toàn ánh. Định lý hạng nói rằng một ánh xạ có hạng không đổi trông giống một phép chiếu tuyến tính trong các bản đồ thích hợp. Từ định lý này có hai cách tìm đa tạp con: làm ảnh của các phép nhúng, và làm tập mức của các giá trị chính quy. Cách thứ hai cho thấy các mặt cầu, các nhóm trực giao và các nhóm tuyến tính đặc biệt là đa tạp, mà không cần viết ra bản đồ nào. Chương kết thúc với các đa tạp con dìm, chẳng hạn đường thẳng ở hình (b), và vị trí của chúng giữa các ánh xạ trơn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính hạng của một ánh xạ trơn trong bản đồ, và tìm các điểm tới hạn của nó;
- phát biểu định lý hạng, và viết các dạng địa phương của phép dìm và phép ngập;
- quyết định một phép dìm đơn ánh có phải là phép nhúng hay không, nhờ tính riêng hoặc tính compact;
- chứng minh một tập con là đa tạp con nhúng, bằng bản đồ lát cắt, bằng đồ thị hoặc bằng tập mức chính quy;
- tính số chiều và các không gian tiếp xúc của $O(n)$, $SO(3)$, $SL(n, \mathbb{R})$ và $O(2, 1)$;
- dùng các lát cắt địa phương của phép ngập, và chứng minh rằng ánh xạ Hopf là một phép ngập có các thớ là đường tròn;
- phân biệt đa tạp con nhúng với đa tạp con dìm, và biết khi nào một ánh xạ vào một đa tạp con là trơn;
- tính hạng của một vi phân bằng các giá trị kỳ dị, và các thớ của ánh xạ Hopf, bằng một chương trình.

## Kiến thức cần có

Từ Chương 2, bạn cần ánh xạ trơn và vi phân (@def:tgt-smooth-map, @def:tgt-differential), quy tắc dây chuyền (@thm:tgt-chain-rule), ma trận của một vi phân trong bản đồ (@prop:tgt-jacobian) và định lý hàm ngược cho đa tạp (@thm:tgt-inverse-function). Từ Chương 1, bạn cần các mặt cầu, mặt xuyến và $SO(3)$ như những đa tạp (@thm:smf-sphere, @ex:smf-torus, @thm:smf-so3). Từ N2, bạn cần định lý hàm ngược (@thm:inverse-function), các [[regular-value|giá trị chính quy]] của ánh xạ giữa các tập mở (@def:regular-value) và không gian tiếp xúc của một tập mức (@prop:tangent-space-kernel). Từ G1, bạn cần [[top-embedding|phép nhúng]] (@def:tmap-embedding) và [[proper-map|ánh xạ riêng]] (@def:tcpt-proper). Từ A1, bạn cần [[rank-of-map|hạng]] của một ánh xạ tuyến tính (@def:rank-of-map).
