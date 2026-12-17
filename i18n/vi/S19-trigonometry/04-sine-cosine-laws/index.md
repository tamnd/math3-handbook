---
title: "Định lý sin và định lý côsin"
source: content/S19-trigonometry/04-sine-cosine-laws/index.md
source_hash: "38839c42"
translator: agent
reviewed_by: ""
---

Hai điểm $A$ và $B$ nằm trên bờ của một cái hồ (@fig:law-opening). Chúng cách nhau bao xa? Bạn không thể đo băng qua mặt nước. Nhưng bạn có thể đi tới một điểm $C$ trên đất liền, đo các khoảng cách $CA$ và $CB$, và đo góc tại $C$. Ba số này xác định tam giác $ABC$, theo trường hợp c.g.c của S16. Vậy chúng cũng xác định độ dài $AB$. Câu hỏi là làm sao tính được nó.

::: figure fig:law-opening {fig=s19-law-opening width=0.6}
Một cái hồ nằm giữa $A$ và $B$. Trên đất liền ta đo được $a = CB$, $b = CA$ và góc $C$, nhưng không đo được khoảng cách $AB$ băng qua mặt nước.
:::

Tam giác $ABC$ không có góc vuông, nên các phương pháp của Chương 1 và Chương 3 không dùng ngay được. Chương này đưa ra hai định lý đúng trong mọi tam giác. Định lý sin nối mỗi cạnh với sin của góc đối diện. Định lý côsin là định lý Pythagore cộng thêm một số hạng hiệu chỉnh. Cùng nhau, chúng giải được mọi tam giác mà các trường hợp bằng nhau của S16 xác định.

::: note {for=teachers}
Mục 1 mở rộng sin, côsin và tang cho các góc giữa $0^\circ$ và $180^\circ$, bằng một điểm trên cạnh thứ hai của góc. Chương 5 lại mở rộng chúng cho mọi góc, bằng đường tròn đơn vị, và hai định nghĩa trùng nhau. Mục 2 chứng minh công thức diện tích $\frac12 ab \sin C$ và định lý sin, với đường kính $2R$ của đường tròn ngoại tiếp. Mục 3 chứng minh định lý côsin bằng tọa độ. Mục 4 giải tam giác trong bốn trường hợp của các trường hợp bằng nhau, và xét trường hợp hai cạnh và một góc đối diện với một trong hai cạnh đó, trường hợp có thể cho hai tam giác. Hãy yêu cầu học sinh vẽ trường hợp này bằng compa trước khi tính.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm sin, côsin và tang của một góc tù, và dùng $\sin(180^\circ - \theta) = \sin \theta$ và $\cos(180^\circ - \theta) = -\cos \theta$;
2. tìm diện tích của một tam giác từ hai cạnh và góc xen giữa chúng;
3. phát biểu và chứng minh định lý sin và định lý côsin;
4. chọn đúng định lý để giải một tam giác từ ba yếu tố của nó;
5. xác định có bao nhiêu tam giác có hai cạnh cho trước và một góc cho trước đối diện với một trong hai cạnh đó.

## Trước khi bắt đầu

Từ Chương 1, bạn cần ba tỉ số (@def:rtt-trig) và hằng đẳng thức $\sin^2 A + \cos^2 A = 1$ (@prop:rtt-basic). Từ Chương 2, bạn cần giá trị chính xác của các góc đặc biệt (@prop:spa-values). Từ S16, bạn cần các trường hợp bằng nhau (@thm:cgr-sss, @thm:cgr-asa), diện tích tam giác (@thm:ara-triangle), công thức khoảng cách (@cor:pyt-distance), đường tròn ngoại tiếp (@def:ctr-circumcentre) và các định lý về góc trong đường tròn (@thm:cir-inscribed, @cor:cir-semicircle, @thm:cir-cyclic).
