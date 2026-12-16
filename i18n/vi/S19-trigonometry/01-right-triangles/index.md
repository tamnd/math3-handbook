---
title: "Tam giác vuông đồng dạng: sin, côsin và tang"
source: content/S19-trigonometry/01-right-triangles/index.md
source_hash: "57cd6e09"
translator: agent
reviewed_by: ""
---

Một cái thang dài 5 m dựa vào tường, và nó tạo với mặt đất một góc $70^\circ$. Thang chạm tới độ cao bao nhiêu trên tường? Định lý Pythagore không trả lời được câu hỏi này. Định lý đó cần hai cạnh của tam giác vuông, còn ta chỉ biết một cạnh và một góc. Theo @fig:rtt-opening, bạn có thể vẽ tam giác theo tỉ lệ và đo chiều cao. Nhưng khi đó đáp số chỉ chính xác bằng hình vẽ.

::: figure fig:rtt-opening {fig=s19-rtt-opening width=0.7}
Một cái thang dài 5 m dựa vào tường, tạo với mặt đất một góc $70^\circ$. Cái thang, bức tường và mặt đất tạo thành một tam giác vuông. Chiều cao $h$ chưa biết.
:::

Mọi tam giác vuông có một góc $70^\circ$ đều có cùng hình dạng. Chỉ có kích thước của nó thay đổi. Vì vậy chiều cao của cái thang là một phần cố định của chiều dài thang, và phần đó thuộc về góc $70^\circ$. Trong chương này, ta đặt tên cho những tỉ số như vậy: sin, côsin và tang của một góc. Máy tính cầm tay biết chúng với mọi góc, và nhờ chúng ta có thể tìm tất cả các cạnh và các góc của một tam giác vuông từ hai yếu tố của nó.

::: note {for=teachers}
Mục 1 gọi tên các cạnh của một tam giác vuông khi nhìn từ một góc nhọn, và dùng trường hợp g.g của S16 để chứng minh rằng các tỉ số giữa các cạnh chỉ phụ thuộc vào góc. Mục 2 định nghĩa sin, côsin và tang của một góc nhọn, và chứng minh $\sin^2 A + \cos^2 A = 1$ từ định lý Pythagore. Mục 3 nêu mối liên hệ giữa các tỉ số của một góc và góc phụ với nó, và chứng minh rằng sin và tang tăng theo góc; vì vậy một góc nhọn được xác định bởi bất kỳ tỉ số nào của nó. Mục 4 giải tam giác vuông bằng máy tính cầm tay ở chế độ độ. Các định nghĩa ở đây chỉ dành cho góc nhọn. Chương 4 mở rộng chúng cho góc tù và Chương 5 cho mọi góc, và các định nghĩa sau này trùng với các định nghĩa ở đây.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. gọi tên cạnh huyền, cạnh đối và cạnh kề của một góc nhọn trong một tam giác vuông;
2. giải thích bằng tam giác đồng dạng vì sao các tỉ số giữa các cạnh chỉ phụ thuộc vào góc;
3. tìm sin, côsin và tang của một góc nhọn từ các cạnh, và tìm hai tỉ số còn lại từ một tỉ số;
4. dùng $\sin(90^\circ - A) = \cos A$ và so sánh các tỉ số của hai góc mà không cần máy tính;
5. giải một tam giác vuông từ một cạnh và một yếu tố nữa, bằng máy tính cầm tay ở chế độ độ.

## Trước khi bắt đầu

Từ S16, bạn cần trường hợp g.g cho tam giác đồng dạng (@thm:smr-aa), định nghĩa tam giác đồng dạng cùng tỉ số đồng dạng (@def:smr-similar), định lý Pythagore (@thm:pyt-similar) và tổng các góc của một tam giác (@thm:pll-angle-sum). Từ S12, bạn cần [[complementary-angles|góc phụ nhau]]. Bạn cần một máy tính cầm tay khoa học, và bạn phải biết cách đặt nó ở chế độ độ.
