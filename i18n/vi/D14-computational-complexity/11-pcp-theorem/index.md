---
title: "Định lý PCP bằng khuếch đại khoảng cách"
source: content/D14-computational-complexity/11-pcp-theorem/index.md
source_hash: "ab0d9717"
translator: agent
reviewed_by: ""
---

Bạn phải phản biện một chứng minh có một triệu dòng, và bạn được đọc mười dòng trong số đó. Nếu một dòng sai, bạn sẽ không tìm ra dòng đó. Bây giờ tác giả phải viết lại chứng minh dưới một dạng mới do bạn chọn. Trong dạng này, một khẳng định sai gây ra lỗi ở một tỉ lệ cố định của tất cả các vị trí, dù tác giả viết gì đi nữa. Khi đó mười dòng là đủ để nghi ngờ, và vài trăm dòng là đủ để chắc chắn. @fig:pcpg-spread cho thấy hai chứng minh này.

::: figure fig:pcpg-spread {fig=d14-pcpg-spread width=1}
Hai chứng minh của một khẳng định sai, vẽ thành $400$ ô. Một ô đậm là một lỗi, và một vòng tròn đánh dấu một vị trí mà người đọc xem.
:::

Định lý PCP nói rằng mỗi chứng chỉ cho một tập trong $\mathrm{NP}$ đều viết được dưới một dạng như vậy, và một máy chạy trong thời gian đa thức tìm được các vị trí cần đọc. “PCP” là viết tắt của *probabilistically checkable proof*, nghĩa là chứng minh kiểm tra được bằng xác suất. Ta chứng minh định lý bằng phương pháp của I. Dinur [@dinur2007]. Một vòng của phương pháp này nhân đôi tỉ lệ lỗi và làm cho chứng minh dài gấp một hằng số lần. Chỉ cần số vòng cỡ lôgarit để đi từ một lỗi tới lỗi ở khắp nơi.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa một bộ kiểm chứng chỉ đọc một số chữ cái của chứng minh, với số chữ cái là hằng số, và chuyển bộ kiểm chứng này thành một khoảng cách cho các bài toán thỏa mãn ràng buộc;
- biến một bài toán thành một đồ thị ràng buộc, và làm cho đồ thị này trở thành chính quy và giãn nở với một mất mát bị chặn;
- khuếch đại khoảng cách bằng các hành trình trên đồ thị, và chứng minh cận bằng mômen bậc hai;
- kiểm tra bằng ba câu hỏi xem một hàm có tuyến tính hay không, và tính xác suất bác bỏ từ các hệ số Fourier;
- kiểm tra một hệ phương trình bậc hai bằng tám bit của một chứng minh có độ dài hàm mũ;
- đưa một bảng chữ cái lớn trở về một bảng chữ cái cố định, chứng minh định lý PCP, và suy ra một khoảng cách cho các công thức $3$-CNF.

## Kiến thức cần có

Bạn cần $\mathrm{NP}$ và các phép quy dẫn của lớp này từ D12 Thuật toán: @def:npc-class-np, @def:npc-complete, @thm:ckl-three-sat và @thm:ckl-colouring. Từ cuốn sách này bạn cần các đồ thị giãn nở (@sec:bppr-walks, @sec:bppr-expanders và @sec:bppr-gabber-galil) và các mạch Boole (@sec:ckts-classes). Từ đại số tuyến tính bạn cần các cơ sở trực chuẩn (@prop:orth-parseval), và từ xác suất bạn cần cận hợp và bất đẳng thức Chebyshev (@thm:union-bound, @thm:chebyshev-inequality).
