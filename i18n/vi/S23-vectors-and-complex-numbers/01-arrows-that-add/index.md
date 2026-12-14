---
title: Những mũi tên cộng được với nhau
source: content/S23-vectors-and-complex-numbers/01-arrows-that-add/index.md
source_hash: "1355ca15"
translator: agent
reviewed_by: ""
---

Một chiếc thuyền rời điểm $P$ trên một bờ sông và chạy thẳng sang bờ bên kia với tốc độ 4 km/h. Dòng nước đẩy thuyền xuôi dòng với tốc độ 3 km/h. Trong một giờ, thuyền thực hiện cùng lúc hai dịch chuyển: 4 km theo hướng sang bờ bên kia và 3 km dọc theo dòng sông. @fig:river-opening vẽ hai dịch chuyển này thành hai mũi tên. Thuyền không cập bờ ở điểm đối diện $P$. Nó cập bờ ở $Q$, và đường đi của nó là mũi tên thứ ba, từ $P$ đến $Q$. Theo định lý Pythagoras, mũi tên này dài $\sqrt{4^2 + 3^2} = 5$ km, nên thuyền đi với tốc độ 5 km/h.

::: figure fig:river-opening {fig=s23-river-opening width=0.75}
Trong một giờ, thuyền đi 4 km sang bờ bên kia và dòng sông đẩy nó 3 km xuôi dòng. Hai dịch chuyển này gộp lại đưa thuyền từ $P$ đến $Q$: một mũi tên có độ dài 5.
:::

Như vậy, hai mũi tên có thể cộng lại thành một mũi tên thứ ba, và độ dài của tổng không bằng tổng các độ dài. Chương này làm cho ý tưởng đó trở nên chính xác. Chương này cũng trả lời một câu hỏi mà người lái thuyền gặp hằng ngày: phải hướng mũi thuyền theo hướng nào để thuyền cập bờ ngay đối diện $P$? Bạn sẽ tìm thấy câu trả lời ở @sec:combinations.

Một mũi tên như thế là một vectơ. Vectơ mô tả các dịch chuyển, các lực và các vận tốc, và chúng cộng với nhau theo một quy tắc mà ta có thể vẽ ra. Trong chương này ta chỉ làm việc với hình vẽ; sang Chương 2, chính các vectơ này sẽ có tọa độ.

## Mục tiêu

Học xong chương này, bạn có thể:

1. vẽ tổng của hai vectơ bằng quy tắc ba điểm và bằng quy tắc hình bình hành;
2. tính toán với tổng, hiệu và bội của các vectơ, và giải thích mỗi bước bằng một quy tắc;
3. dùng bội của một vectơ để xét xem ba điểm có thẳng hàng hay không;
4. biểu diễn một vectơ thành tổ hợp của hai vectơ không cùng phương;
5. chứng minh các tính chất của hình học phẳng bằng vectơ, chẳng hạn điểm chung của ba đường trung tuyến của một tam giác.

## Kiến thức cần có

Từ các tập trước, bạn cần biết phép tịnh tiến trong mặt phẳng, hình bình hành và các đường chéo của nó, tam giác đồng dạng và định lý Pythagoras. Chương này nhắc lại từng điều ở chỗ dùng đến nó.

::: note {for=teachers}
Chương này xây dựng vectơ như các dịch chuyển của mặt phẳng (phép tịnh tiến) trước khi có tọa độ, để một vectơ có hướng và độ dài nhưng không có vị trí. Lỗi thường gặp nhất ở giai đoạn này là coi vectơ như một điểm có vị trí cố định; @pit:vector-has-no-place và @exr:vector-or-point xử lý lỗi này, và Chương 2 quay lại với nó qua vectơ vị trí. Lỗi thường gặp thứ hai là cộng các độ dài thay vì cộng các mũi tên (@pit:sum-of-lengths). Các chứng minh dùng tính chất của hình bình hành và tam giác đồng dạng từ các tập hình học; với các trường hợp mà mọi điểm cùng nằm trên một đường thẳng, lớp học có thể chỉ thảo luận ngắn. Mục 1 và Mục 2 mỗi mục vừa một tiết học; Mục 4, với các đường trung tuyến của tam giác, là chỗ đầu tiên vectơ chứng minh một định lý hình học, và nên dành trọn một tiết cho mục này.
:::
