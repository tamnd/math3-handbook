---
title: Phân hoạch đơn vị, định lý Sard và định lý nhúng Whitney
source: content/G4-manifolds/04-partitions-whitney/index.md
source_hash: "89bf3234"
translator: agent
reviewed_by: ""
---

Ba cung mở phủ đường tròn $S^1$. Trên mỗi cung ta có thể đặt một hàm trơn dương bên trong cung và bằng $0$ bên ngoài cung. Ta có thể sắp xếp để ba hàm này có tổng bằng $1$ tại mọi điểm, như ở @fig:pou-opening. Một họ như vậy là một phân hoạch đơn vị trơn. Nó cho phép ta dựng một đối tượng trên từng cung, trong một bản đồ, rồi cộng các mảnh lại thành một đối tượng trên cả đường tròn. Điều tương tự đúng trên mọi đa tạp trơn, với các bản đồ thay cho các cung.

::: figure fig:pou-opening {fig=g4-pou-opening width=1.0}
(a) Đường tròn $S^1$ được phủ bởi ba cung mở $U_1$, $U_2$ và $U_3$, vẽ ở ba bán kính. (b) Một phân hoạch đơn vị trơn $\psi_1, \psi_2, \psi_3$ phụ thuộc ba cung, vẽ theo góc $\theta \in [0, 2\pi]$. Ba đồ thị được xếp chồng lên nhau, nên đường cong trên cùng là $\psi_1 + \psi_2 + \psi_3 = 1$. Mỗi $\psi_k$ bằng $0$ bên ngoài cung của nó.
:::

Chương này dựng các hàm bướu và các phân hoạch đơn vị trơn, rồi dùng chúng để dán. Công cụ thứ hai là độ đo: định lý Sard nói rằng các giá trị tới hạn của một ánh xạ trơn tạo thành một tập có độ đo không. Với hai công cụ này, ta nhúng mỗi đa tạp compact có số chiều $n$ vào $\mathbb{R}^{2n+1}$, như Whitney đã làm. Điều này trả lời câu hỏi của Chương 1: rốt cuộc một đa tạp định nghĩa bằng bản đồ có phải là một tập con của một $\mathbb{R}^N$ nào đó hay không. Định lý Sard còn cho tính hoành và bậc modulo $2$ của một ánh xạ, và nhờ đó cho định lý điểm bất động Brouwer.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng các hàm bướu trơn trên $\mathbb{R}^n$ và trên một đa tạp, và giải thích vì sao không hàm giải tích nào làm được việc của chúng;
- chứng minh rằng mỗi đa tạp trơn có các phân hoạch đơn vị trơn, và dùng chúng để có các hàm cắt, các phép mở rộng và các hàm vét cạn;
- định nghĩa các tập có độ đo không trong một đa tạp, chứng minh rằng ảnh của một đa tạp có số chiều thấp hơn có độ đo không, và phát biểu và dùng định lý Sard;
- nhúng một $n$-đa tạp compact vào $\mathbb{R}^{2n+1}$ và dìm nó vào $\mathbb{R}^{2n}$, và nhúng $\mathbb{R}P^2$ vào $\mathbb{R}^4$;
- quyết định một ánh xạ có hoành với một đa tạp con hay không, và dùng nghịch ảnh của một đa tạp con qua một ánh xạ hoành;
- tính bậc modulo $2$ của một ánh xạ, và dùng nó để chứng minh định lý điểm bất động Brouwer;
- tính một phân hoạch đơn vị trên $S^1$ và bậc của một ánh xạ của $S^1$ bằng một chương trình.

## Kiến thức cần có

Từ Chương 1, bạn cần đa tạp trơn, đa tạp có biên và mặt cầu $S^n$ (@def:smf-smooth-manifold, @def:smf-manifold-with-boundary, @thm:smf-sphere). Từ Chương 2, bạn cần ánh xạ trơn, không gian tiếp xúc, vi phân và hàm bướu tại một điểm (@def:tgt-smooth-map, @def:tgt-tangent-space, @def:tgt-differential, @lem:tgt-bump), cùng định lý hàm ngược cho đa tạp (@thm:tgt-inverse-function). Từ Chương 3, bạn cần [[immersion|phép dìm]], [[smooth-embedding|phép nhúng trơn]], [[embedded-submanifold|đa tạp con nhúng]] và [[regular-value-smooth-map|giá trị chính quy]] (@def:sie-immersion, @def:sie-smooth-embedding, @def:sie-embedded-submanifold, @def:sie-regular-value), cùng định lý tập mức chính quy (@thm:sie-regular-level-set). Từ G1, bạn cần [[function-support|giá]] của một hàm (@def:ury-support), [[partition-of-unity|phân hoạch đơn vị]] (@def:ury-partition-of-unity, @thm:metz-partition), [[proper-map|ánh xạ riêng]] (@def:tcpt-proper) và [[homotopy|đồng luân]] (@def:fsp-homotopy). Từ N2 và N3, bạn cần [[measure-zero|độ đo không]] (@rem:mult-measure-zero, @def:leb-measure-zero), công thức Taylor (@thm:taylor-higher-order-rn) và bất đẳng thức giá trị trung bình (@thm:mean-value-inequality).
