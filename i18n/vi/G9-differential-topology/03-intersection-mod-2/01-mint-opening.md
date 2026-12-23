---
title: "Chẵn hay lẻ"
source: content/G9-differential-topology/03-intersection-mod-2/01-mint-opening.md
source_hash: "d8160f19"
translator: agent
reviewed_by: ""
---

Vì sao số giao điểm trong mặt phẳng là số chẵn? Mục này trả lời cho các đa giác, khi đó ta không cần lý thuyết nào. Sau đó mục này cho thấy điều gì không còn đúng trên mặt xuyến.

## Hai đa giác trong mặt phẳng

Cho $P$ và $Q$ là các đa giác đóng trong mặt phẳng. Giả sử không có đỉnh nào của đa giác này nằm trên đa giác kia. Chọn một điểm $\mathbf{o}$ không nằm trên đường thẳng nào đi qua hai điểm khác nhau trong số các đỉnh của $P$ và $Q$. Khi đó không có đỉnh nào của $Q$ nằm trên một đoạn thẳng từ $\mathbf{o}$ đến một đỉnh của $P$, và $\mathbf{o}$ không nằm trên $Q$.

Gọi $\mathbf{p}_1, \dots, \mathbf{p}_m$ là các đỉnh của $P$ theo thứ tự của chúng, và gọi $T_i$ là tam giác $\mathbf{o}\mathbf{p}_i\mathbf{p}_{i+1}$ với $\mathbf{p}_{m+1} = \mathbf{p}_1$. Hãy đi một vòng dọc theo $Q$. Mỗi lần cắt biên của $T_i$, bạn đi vào hoặc đi ra khỏi tam giác, và bạn kết thúc ở nơi đã bắt đầu. Vậy $Q$ cắt biên của mỗi $T_i$ một số chẵn lần. Bây giờ cộng các số này theo mọi $i$. Một giao điểm của $Q$ với một đoạn $\mathbf{o}\mathbf{p}_i$ được đếm hai lần, vì đoạn này là một cạnh của $T_{i-1}$ và của $T_i$. Một giao điểm với một cạnh của $P$ được đếm một lần. Vậy số giao điểm của $Q$ với $P$ là số chẵn.

Chứng minh này lấp đầy $P$ bằng các tam giác, và các tam giác có thể chồng lên nhau. Đây là ý tưởng của cả chương: một ánh xạ có thể được lấp đầy thì có số giao chẵn. @thm:mint-boundary phát biểu điều này cho các đa tạp.

## Mặt xuyến

Trên mặt xuyến $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, kinh tuyến $x = 0$ và vĩ tuyến $y = 0$ gặp nhau tại một điểm, và chúng hoành với nhau ở đó. Vậy vĩ tuyến không thể được lấp đầy bằng các tam giác, và một chứng minh như trên phải thất bại. Trong @fig:mint-opening (c), vĩ tuyến bị uốn cong, và nó có ba giao điểm với kinh tuyến. Hai giao điểm mới xuất hiện thành một cặp, khi đường cong chạm vào kinh tuyến rồi đi xuyên qua nó. Đây là điều xảy ra nói chung, và @thm:mint-homotopy chứng minh nó: một giao điểm chỉ có thể biến mất cùng với một giao điểm thứ hai.

Vậy tính chẵn lẻ thuộc về mặt và về cách các đường cong đi vòng quanh mặt đó, chứ không thuộc về hình vẽ. Mục sau định nghĩa tính chẵn lẻ này cho một đa tạp compact $X$ cùng với một ánh xạ vào $N$ và một đa tạp con $Z$ của $N$, nếu
$$ \dim X + \dim Z = \dim N . $$ {#eq:mint-dimensions}
Khi đó các giao hoành là các điểm. Hình ảnh hai đường cong trong một mặt che khuất các trường hợp khác thỏa mãn cùng phương trình đó. Một đường cong đóng gặp một mặt trong $\mathbb{R}^3$ tại các điểm. Trong một đa tạp có số chiều $4$, hai mặt gặp nhau tại các điểm, và không hình vẽ nào cho thấy được điều đó.

::: check chk:mint-opening
1. Một đường tròn và một tam giác trong mặt phẳng có năm giao điểm. Có gì sai ở đây?
2. Trong chứng minh cho các đa giác, ta dùng việc mặt phẳng không phải là mặt xuyến ở đâu?
3. Một đường cong đóng trên mặt xuyến cắt kinh tuyến $x = 0$ ba lần, luôn theo chiều tăng của $x$. Nó đi vòng quanh mặt xuyến bao nhiêu lần theo hướng $x$? Có thể đẩy nó ra khỏi kinh tuyến không?
:::
