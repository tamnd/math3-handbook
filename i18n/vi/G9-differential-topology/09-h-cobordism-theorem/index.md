---
title: "Định lý h-cobordism"
source: content/G9-differential-topology/09-h-cobordism-theorem/index.md
source_hash: "0707c64f"
translator: agent
reviewed_by: ""
---

Ai đó đưa cho bạn một đa tạp $W$ nằm giữa hai đa tạp $V$ và $V'$, dưới dạng một danh sách dài các quai. Nó trông phức tạp, nhưng có thể mọi quai đều thừa, như trong @fig:hcob-opening. Bạn có thể tìm ra bằng một phép tính với các số nguyên xem $W$ có chỉ là một hình trụ $V \times [0, 1]$ hay không?

::: figure fig:hcob-opening {fig=g9-hcob-opening width=1.0}
Hai hình vẽ của cùng một cobordism. (a) Đi từ $V$ lên $V'$ với nhiều quai chạy qua nhau. (b) Hình trụ $V \times [0, 1]$. Nếu số chiều ít nhất là $6$ và mọi nhóm cơ bản đều tầm thường thì đồng điều quyết định xem có thể biến (a) thành (b) hay không.
:::

Định lý h-cobordism của Smale trả lời câu hỏi này cho các đa tạp đơn liên có số chiều ít nhất là $6$. Phép tính cần làm là phép tính đồng điều tương đối. Chứng minh bỏ các quai đi, mỗi lần hai quai. Ở giữa chứng minh là một phép di chuyển có lịch sử lâu dài, thủ thuật của Whitney: nó biến số giao điểm đếm theo đại số thành số giao điểm đếm theo hình học. Một hệ quả là giả thuyết Poincaré cho mọi số chiều trừ $3$ và $4$.

Khi đọc lần đầu, hãy đọc phát biểu (@sec:hcob-statement), hai định lý khử cùng với các ví dụ của chúng, chứng minh trong @sec:hcob-matrix và các hệ quả trong @sec:hcob-spheres. Trong chứng minh của @thm:hcob-first-cancellation bạn có thể bỏ qua các Bước 2, 4 và 5, và trong @sec:hcob-whitney bạn có thể bỏ qua chứng minh của @lem:hcob-frame. @sec:hcob-limits là một bản tường thuật không có chứng minh. Chương 10 cần định lý này và các kết quả về các mặt cầu đồng luân.

## Mục tiêu

Sau chương này bạn có thể:

- nói được h-cobordism là gì, và kiểm tra nó bằng đồng điều với các đa tạp đơn liên;
- phát biểu định lý h-cobordism, và nói được mỗi giả thiết được dùng ở đâu;
- khử hai quai có các mặt cầu gặp nhau tại một điểm;
- tìm một đĩa Whitney cho hai giao điểm có dấu ngược nhau, và giải thích tại sao số chiều $4$ quá nhỏ;
- đổi một 1-quai lấy một 3-quai;
- đưa một ma trận nguyên có định thức $\pm 1$ về ma trận đơn vị bằng các phép trượt, bằng tay và bằng một chương trình;
- nhận ra các đĩa và các mặt cầu có số chiều từ $6$ trở lên bằng đồng điều của chúng;
- kể ra các ví dụ cho thấy điều gì không còn đúng với các nhóm cơ bản khác và trong số chiều $5$.

## Kiến thức cần có

Từ Chương 7 bạn cần các phân tích quai cùng với thứ tự của chúng (@thm:hndl-rearrangement), các ma trận của phức xích quai (@thm:hndl-boundary-operator), phân tích đối ngẫu (@prop:hndl-dual, @thm:hndl-duality), các phép trượt (@prop:hndl-slide) và cặp chuẩn (@prop:hndl-standard-pair). Từ Chương 5 bạn cần định lý mở rộng đẳng luân (@thm:tubn-isotopy-extension), định lý đĩa (@thm:tubn-disc) và phép dán (@prop:tubn-isotopic-gluing). Từ Chương 4 bạn cần số giao (@def:oint-intersection-number). Từ Chương 2 bạn cần vị trí tổng quát của các đĩa (@prop:trnv-discs) và phần bù của các đa tạp con (@prop:trnv-complement). Từ G5 bạn cần nhóm cơ bản cùng với định lý van Kampen (@thm:svk-van-kampen), và đồng điều tương đối cùng với định lý cắt bỏ (@prop:exc-pair-sequence, @thm:exc-excision). Các Mục 9.1 và 9.2 dùng từ cobordism của Chương 8 (@def:cobd-cobordism).
