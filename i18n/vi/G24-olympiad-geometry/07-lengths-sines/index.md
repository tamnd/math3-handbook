---
title: "Tính độ dài bằng lượng giác"
source: content/G24-olympiad-geometry/07-lengths-sines/index.md
source_hash: "058bc56e"
translator: agent
reviewed_by: ""
---

Cho điểm $P$ nằm bên trong tam giác $ABC$ với $\angle PAB = 10^\circ$, $\angle PAC = 40^\circ$, $\angle PBA = 20^\circ$ và $\angle PCA = 30^\circ$ (@fig:lgt-opening). Hãy tìm $\angle PBC$. Tổng các góc của tam giác cho $\angle PBC + \angle PCB = 80^\circ$, và mọi cách biến đổi góc trong hình vẽ đều chỉ cho lại tổng này. Ta cần thêm một kết quả nữa, và kết quả đó phải đến từ độ dài.

::: figure fig:lgt-opening {fig=g24-lgt-opening width=0.6}
Điểm $P$ nằm bên trong tam giác $ABC$ cùng bốn góc đã cho. Hai góc $x = \angle PBC$ và $y = \angle PCB$ có tổng bằng $80^\circ$, và bài toán yêu cầu tìm $x$.
:::

Định lý sin đổi góc thành tỉ số của các độ dài. Trong chương này, tỉ số mà một đường thẳng đi qua một đỉnh chia cạnh đối diện được viết theo hai cạnh và hai sin. Nhờ đó, định lý Ceva của Chương 4 trở thành một đẳng thức giữa các sin, và bài toán mở đầu trở thành một phương trình với một góc chưa biết. Cũng những công cụ này cho ta điểm liên hợp đẳng giác và đường đối trung, độ dài của một đường cevian, và định lý Ptolemy về bốn điểm của một đường tròn.

## Mục tiêu

Sau chương này, bạn có thể:

1. viết tỉ số mà một đường cevian chia một cạnh qua hai cạnh và hai sin;
2. dùng định lý Ceva dạng sin, và chứng minh rằng góc tìm được từ định lý là góc duy nhất;
3. lấy đối xứng ba đường thẳng qua các đường phân giác của các góc, và tìm điểm liên hợp đẳng giác của một điểm;
4. tìm đường đối trung của một tam giác, tỉ số mà nó chia cạnh đối diện, và điểm của nó nằm trên cả hai tiếp tuyến;
5. tính độ dài của một đường cevian bằng định lý Stewart;
6. dùng định lý Ptolemy, cùng với bất đẳng thức và trường hợp dấu bằng, cho bốn điểm bất kỳ;
7. giải các bài toán Olympic về góc và độ dài bằng các công cụ này.

## Kiến thức cần có

Từ S19, bạn cần định lý sin (@thm:law-sines, @thm:law-sines-circle), công thức diện tích $\tfrac12 bc \sin A$ (@prop:law-area), công thức về hai góc bù nhau (@prop:law-supplement), các công thức cộng và công thức nhân đôi (@thm:afm-addition, @thm:dha-double). Từ S16, bạn cần định lý đường phân giác (@thm:smr-angle-bisector), định lý Apollonius (@thm:cop-apollonius), diện tích tam giác (@thm:ara-triangle) và các kết quả về đường tròn (@thm:ctr-circumcentre, @thm:cir-inscribed, @cor:cir-semicircle, @thm:cir-tangent-radius). Từ S23, bạn cần tích vô hướng. Từ Chương 1, bạn cần góc định hướng (@def:dan-directed-angle, @prop:dan-laws, @prop:dan-signed, @lem:dan-direction, @prop:dan-reflection, @prop:dan-tangent, @thm:dan-concyclic) và chân đường cao (@lem:dan-foot). Chương 2 cho mối liên hệ giữa đường cao và tâm đường tròn ngoại tiếp (@prop:cyq-circumradius-altitude), và Chương 3 cho độ dài đại số (@lem:rax-directed-rules, @prop:rax-signed-ratio). Từ Chương 4, bạn cần định lý Ceva (@thm:cev-ceva) và vị trí các chân của ba đường cevian đồng quy (@ex:cev-positions). Từ Chương 5, bạn cần các cạnh của tam giác thùy túc (@prop:tcc-pedal-sides) và đường thẳng Simson (@thm:tcc-simson).

::: note {for=teachers}
@sec:lgt-ratio và @sec:lgt-sine-ceva vừa chung một buổi học, @sec:lgt-isogonal một buổi, @sec:lgt-stewart và @sec:lgt-ptolemy chung một buổi, và @sec:lgt-olympiad một buổi. Hãy yêu cầu học sinh thử mỗi đẳng thức với tam giác có các cạnh $13$, $14$, $15$ trước khi chứng minh.
:::
