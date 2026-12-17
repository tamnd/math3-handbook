---
title: Đa tạp ổn định và đa tạp không ổn định
source: content/N10-dynamical-systems/03-stable-manifolds/index.md
source_hash: "0f6973d5"
translator: agent
reviewed_by: ""
---

Ánh xạ Hénon $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ có một điểm yên ngựa tại $p_+ = (0.6314, 0.1894)$. Chương 2 đã chỉ ra rằng gần $p_+$, ánh xạ này liên hợp với đạo hàm của nó, nên các điểm dần tới $p_+$ tạo thành một đường cong đi qua nó. Hãy đi theo đường cong đó và đường cong các điểm dần tới $p_+$ theo chiều ngược thời gian, ra xa khỏi $p_+$, như trong @fig:stm-opening. Hai đường cong này trơn, chúng gấp nếp, và chúng cắt nhau. Mỗi giao điểm là một điểm có quỹ đạo dần tới $p_+$ cả theo chiều xuôi lẫn chiều ngược, và gần một điểm như vậy, động lực phức tạp như động lực của việc tung đồng xu.

::: figure fig:stm-opening {fig=n10-stm-opening panels=2 width=1.0}
Ánh xạ Hénon với $a = 1.4$, $b = 0.3$ và điểm yên ngựa $p_+$ của nó. (a) Đa tạp không ổn định của $p_+$ (màu nhấn), được tính bằng @alg:stm-unstable, với $400$ điểm của tập hút (màu xám); đa tạp nằm dọc theo tập hút. (b) Một mảnh của đa tạp ổn định của $p_+$ (nét đứt) và đa tạp không ổn định, gần $p_+$. Chúng cắt nhau một cách hoành, tại các điểm đồng luân.
:::

Chương này chứng minh rằng hai đường cong đó là các đa tạp, trong mọi số chiều, cho cả ánh xạ lẫn dòng. N4 đã chứng minh định lý đa tạp ổn định cho một điểm yên ngựa phẳng của một dòng, bằng một ánh xạ co trên các nghiệm bị chặn, và đã phát biểu trường hợp tổng quát. Ở đây ta chứng minh nó hai lần. Biến đổi đồ thị của Hadamard đẩy một đồ thị về phía trước và chỉ ra rằng các ảnh hội tụ; nó cho đa tạp không ổn định và một thuật toán để vẽ đa tạp đó. Phương pháp của Perron giải một phương trình tích phân cho các quỹ đạo ở gần điểm bất động; nó cho trực tiếp đa tạp ổn định của một dòng. Sau đó ta chỉ ra rằng các đa tạp trơn như chính ánh xạ, mở rộng định lý cho các quỹ đạo tuần hoàn, và nghiên cứu điều xảy ra khi một đa tạp ổn định và một đa tạp không ổn định gặp nhau. Hàm Melnikov phát hiện các cuộc gặp như vậy trong một hệ bị nhiễu. Mục cuối trình bày đa tạp tâm, đa tạp mang động lực theo các hướng không bị giãn cũng không bị co.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các tập ổn định và không ổn định của một điểm bất động của một ánh xạ đơn giản và kiểm tra rằng chúng bất biến;
- chứng minh định lý đa tạp không ổn định cho ánh xạ bằng các nón bất biến và biến đổi đồ thị, và định lý đa tạp ổn định cho dòng bằng phương pháp của Perron;
- chứng minh rằng các đa tạp địa phương là $C^1$ và tiếp xúc với các không gian riêng;
- tính một đa tạp không ổn định của một ánh xạ của mặt phẳng bằng một đoạn cơ bản, như trong @alg:stm-unstable;
- mô tả các đa tạp ổn định và không ổn định của một quỹ đạo tuần hoàn hyperbolic, và quyết định chúng là hình vành khăn hay dải Möbius;
- định nghĩa điểm đồng luân và điểm dị luân, và giải thích vì sao một điểm đồng luân hoành kéo theo vô hạn điểm như vậy;
- tính hàm Melnikov của một nhiễu tuần hoàn của một hệ Hamilton phẳng và dùng các không điểm của nó để dự đoán các điểm đồng luân hoành;
- tính một đa tạp tâm bằng chuỗi lũy thừa và dùng nó để quyết định tính ổn định của một điểm cân bằng không hyperbolic.

## Kiến thức cần có

Từ Chương 2 bạn cần điểm bất động hyperbolic (@def:hgr-hyperbolic-fixed-point), chuẩn thích nghi (@thm:hgr-adapted-norm), phép cắt (@prop:hgr-cutoff), ánh xạ thời gian một (@prop:hgr-time-one) và các nhân tử Floquet của một quỹ đạo tuần hoàn (@prop:hgr-cycle-multipliers). Từ N4 bạn cần tập ổn định và định lý đa tạp ổn định phẳng (@def:lzn-stable-set, @thm:lzn-stable-manifold, @prop:lzn-planar-saddle), bất đẳng thức Grönwall (@thm:dep-gronwall), sự phụ thuộc khả vi vào điều kiện ban đầu (@thm:dep-differentiable) và công thức Liouville (@thm:dep-liouville). Từ N3 bạn cần định lý ánh xạ co (@thm:cmap-banach), không gian Banach các hàm liên tục bị chặn (@thm:nsp-ck-banach) và định lý hàm ngược (@thm:bder-inverse-function).
