---
title: '$\sin^2 x + \cos^2 x = 1$ và các hằng đẳng thức khác'
source: content/S19-trigonometry/08-identities/index.md
source_hash: "8be3b092"
translator: agent
reviewed_by: ""
---

Lấy một số thực $t$ bất kỳ, chẳng hạn $t = 2.4$. Máy tính cho $\sin 2.4 \approx 0.6755$ và $\cos 2.4 \approx -0.7374$. Các bình phương xấp xỉ $0.4563$ và $0.5437$, và tổng của chúng bằng 1. Hãy thử $t = 100$ hoặc $t = -7.3$, và tổng các bình phương lại bằng 1. @fig:idn-opening cho thấy lý do. Điểm $P(t) = (\cos t, \sin t)$ nằm trên đường tròn đơn vị, nên khoảng cách từ nó đến gốc tọa độ bằng 1.

::: figure fig:idn-opening {fig=s19-idn-opening width=0.45}
Điểm $P(t)$ trên đường tròn đơn vị và tam giác vuông có các cạnh góc vuông $|\cos t|$ và $|\sin t|$ và cạnh huyền 1.
:::

Ở Chương 1, ta đã chứng minh $\sin^2 A + \cos^2 A = 1$ cho các góc nhọn bằng định lý Pythagore. Trong chương này, ta chứng minh nó cho mọi số thực, và ta sử dụng nó. Từ một trong các giá trị $\sin t$, $\cos t$ và $\tan t$ cùng với góc phần tư, ta tìm hai giá trị còn lại. Ta tìm hiểu hằng đẳng thức là gì, cách chứng minh một hằng đẳng thức, và cách vài con số có thể cho thấy một phương trình không phải là hằng đẳng thức. Sau đó ta rút gọn biểu thức, tìm tập giá trị của $\sin^4 x + \cos^4 x$, và khử tham số khỏi một đường cong.

::: note {for=teachers}
Mục 1 chứng minh hằng đẳng thức Pythagore từ công thức khoảng cách và suy ra $1 + \tan^2 t = \frac{1}{\cos^2 t}$. Mục 2 tìm các giá trị còn lại từ một giá trị và góc phần tư. Mục 3 định nghĩa đẳng thức lượng giác cùng với tập xác định của nó, và đối chiếu một chứng minh với một phép kiểm tra giá trị. Mục 4 dùng các hằng đẳng thức để rút gọn, để tìm tập giá trị và để khử tham số. Lỗi thường gặp nhất là xuất phát từ chính đẳng thức cần chứng minh và đi đến một mệnh đề đúng. Hãy yêu cầu học sinh viết mỗi chứng minh thành một chuỗi các biểu thức bằng nhau đi từ vế này sang vế kia.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh $\sin^2 t + \cos^2 t = 1$ và $1 + \tan^2 t = \frac{1}{\cos^2 t}$ với mọi số thực $t$ mà tại đó chúng xác định;
2. tìm $\cos t$ và $\tan t$ từ $\sin t$ và góc phần tư của $t$, và làm tương tự với bất kỳ một trong ba giá trị;
3. giải thích đẳng thức lượng giác là gì, kể cả tập xác định của nó;
4. chứng minh một hằng đẳng thức bằng một chuỗi các biểu thức bằng nhau, và bác bỏ một phương trình bằng một giá trị;
5. rút gọn các biểu thức lượng giác và khử tham số $t$ khỏi $x = a\cos t$, $y = b\sin t$.

## Trước khi bắt đầu

Từ Chương 6, bạn cần sin, côsin và tang của một số thực (@def:rad-trig) và các quy tắc đối xứng của @prop:rad-symmetry. Từ Chương 5, bạn cần dấu của sin và côsin trong bốn góc phần tư. Từ Chương 7, bạn cần đồ thị của sin và côsin. Từ Chương 1, bạn cần quy ước $\sin^2 t = (\sin t)^2$. Từ S16, bạn cần công thức khoảng cách @eq:pyt-distance, và từ S11, ý nghĩa của một [[identity|hằng đẳng thức]] (@def:how-identity).
