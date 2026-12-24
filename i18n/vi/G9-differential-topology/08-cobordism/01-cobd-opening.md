---
title: "Một chiếc quần"
source: content/G9-differential-topology/08-cobordism/01-cobd-opening.md
source_hash: "d4f47098"
translator: agent
reviewed_by: ""
---

Đường tròn $M$ và hai đường tròn của $M'$ trong @fig:cobd-opening là hai đa tạp khác nhau, và không có tương đương đồng luân nào giữa chúng. Nhưng mặt $W$ dẫn từ đa tạp này đến đa tạp kia. Ta gọi hai đa tạp đóng có cùng số chiều là *cobordant* nếu chúng cùng nhau tạo thành biên của một đa tạp compact. Quan hệ này quên đi bao nhiêu, và nó giữ lại điều gì?

## Những gì bị quên

Quan hệ này quên số thành phần liên thông, như chiếc quần cho thấy. Nó cũng quên nhóm cơ bản. Hãy cắt một mặt xuyến dọc theo một đường tròn không tách mặt xuyến, rồi lấp hai lỗ bằng hai đĩa. Kết quả là một mặt cầu. Nếu làm việc này một cách chậm rãi, mặt xuyến và mặt cầu là hai đầu của một 3-đa tạp compact. Để thấy điều đó, hãy lấy quả cầu có gắn một quai, có biên là mặt xuyến, rồi bỏ đi một quả cầu mở nhỏ ở bên trong.

Quan hệ này thậm chí còn quên cả việc đường tròn có mặt ở đó. Một đường tròn là biên của một đĩa. Vậy một đường tròn cobordant với đa tạp rỗng, tức là đa tạp không có điểm nào. Điều này cũng đúng cho mỗi mặt cầu, và cho mỗi đa tạp đóng là biên của một đa tạp compact.

## Những gì được giữ lại

Một điểm đơn lẻ không phải là biên của một 1-đa tạp compact, vì mỗi 1-đa tạp compact có một số chẵn điểm biên (@prop:pou-one-manifolds). Vậy một điểm không cobordant với tập rỗng. Đây là phép đếm modulo 2 của Chương 3. Khi mỗi điểm mang một dấu, phép đếm của Chương 4 được giữ lại như một số nguyên.

Ở số chiều 2, ví dụ đầu tiên là mặt phẳng xạ ảnh. Nó không phải là biên của một 3-đa tạp compact: [[euler-characteristic-of-manifold|đặc trưng Euler]] của một biên là số chẵn, như ta đã thấy sau @thm:hndl-duality, còn $\chi(\mathbb{R}P^2) = 1$. Ở số chiều 4, mặt phẳng $\mathbb{C}P^2$ cũng không phải là biên. Một đa tạp đóng có định hướng với số chiều $4k$ có một số thứ hai, đó là ký số của dạng giao của nó. Ta sẽ thấy số này bằng $0$ với mỗi biên.

Vậy quan hệ này là thô, nhưng nó không làm cho mọi đa tạp trở thành như nhau. Điều ta được lợi là có thể tính toán với nó, vì ở mỗi số chiều các lớp tạo thành một nhóm abel. Các nhóm này hữu hạn nếu ta bỏ qua định hướng, và người ta đã biết tất cả các nhóm đó.

## Hai cách dùng

Có hai lý do để nghiên cứu một quan hệ thô như thế. Lý do thứ nhất liên quan đến các bất biến. Với một số có tính cộng và không thay đổi dưới cobordism, chỉ cần tính số đó trên các phần tử sinh của nhóm. Hirzebruch đã chứng minh định lý về ký số của ông theo cách này, và Chương 10 cần định lý đó ở số chiều 8.

Lý do thứ hai là một cách chuyển đổi. Các lớp đồng luân của các ánh xạ vào một mặt cầu chính là các lớp cobordism của các đa tạp con có khung pháp (Mục 8.4). Thom đọc cách chuyển đổi này theo chiều ngược lại, và ông tính các nhóm cobordism từ các lớp đồng luân của các ánh xạ vào một không gian đặc biệt (Mục 8.5).

::: check chk:cobd-opening
1. Hãy mô tả một mặt compact có biên gồm hai đường tròn ở trên và hai đường tròn ở dưới. Mặt đó có thể có hai thành phần liên thông không? Nó có thể liên thông không?
2. Ba điểm và một điểm cobordant với nhau. Hãy vẽ một 1-đa tạp compact cho thấy điều đó. Nó có bao nhiêu thành phần liên thông?
3. Tại sao dải Möbius không phải là một cobordism giữa hai đường tròn? Nó là cobordism giữa những 1-đa tạp đóng nào?
:::
