---
title: Biểu đồ hình quạt tròn
source: content/S8-patterns-rules-and-data/09-which-graph/01-wgr-pie.md
source_hash: "d4dc25e9"
translator: agent
reviewed_by: ""
---

Một **biểu đồ hình quạt tròn** là một hình tròn được cắt thành các hình quạt, giống như một chiếc bánh được cắt thành các miếng. Cả hình tròn là cả nhóm, và mỗi hình quạt là một phần của nhóm. Phần càng lớn thì hình quạt càng lớn. @fig:wgr-pie cho thấy lại biểu đồ hình quạt tròn của lớp Mai, với phân số của mỗi hình quạt.

::: figure fig:wgr-pie {fig=s8-wgr-pie width=0.5}
Biểu đồ hình quạt tròn về cách 24 bạn đến trường. Phân số của lớp nằm trong mỗi hình quạt, và số bạn nằm bên ngoài.
:::

Các bạn đi bộ là 12 trong 24 bạn, tức là $\frac{12}{24} = \frac{1}{2}$ của lớp. Vậy hình quạt của các bạn ấy là một nửa hình tròn. Hình quạt xe buýt là $\frac{6}{24} = \frac{1}{4}$, một phần tư hình tròn. Hình quạt ô tô là $\frac{4}{24} = \frac{1}{6}$, và hình quạt xe đạp là $\frac{2}{24} = \frac{1}{12}$.

::: proposition prop:wgr-whole (Các hình quạt làm thành tổng thể)
Trong một biểu đồ hình quạt tròn, các phân số của tất cả các hình quạt có tổng bằng 1. Các góc của chúng có tổng bằng $360^\circ$, một vòng đầy đủ.
:::

::: proof (Vì sao lại như vậy)
Mỗi bạn nằm trong một hình quạt, và chỉ một mà thôi. Vậy số bạn của các hình quạt cộng lại bằng cả lớp. Mỗi phân số là số bạn của hình quạt chia cho cả lớp, nên tổng các phân số bằng cả lớp chia cho chính nó, tức là 1. Góc của một hình quạt bằng phân số của nó nhân với vòng đầy đủ $360^\circ$, nên tổng các góc bằng 1 vòng đầy đủ.
:::

Kiểm tra với lớp của Mai: $\frac{1}{2} + \frac{1}{4} + \frac{1}{6} + \frac{1}{12} = \frac{6}{12} + \frac{3}{12} + \frac{2}{12} + \frac{1}{12} = \frac{12}{12} = 1$.

::: example ex:wgr-read (Đọc một biểu đồ hình quạt tròn)
Trong một biểu đồ hình quạt tròn về môn thể thao yêu thích của 40 bạn, hình quạt của môn bơi là một phần tư hình tròn. Một phần tư của 40 là $40 \div 4 = 10$. Vậy 10 bạn chọn môn bơi. Để đọc một số từ biểu đồ hình quạt tròn, bạn phải biết tổng thể.
:::

::: pitfall pit:wgr-two-wholes (So sánh hai biểu đồ hình quạt tròn có tổng thể khác nhau)
Ở @fig:wgr-two-pies, hình quạt bóng đá của lớp Kim là một nửa hình tròn, còn hình quạt của cả trường chỉ là một phần tư. Ben nói: “Ở lớp Kim có nhiều bạn thích bóng đá hơn.” Nhưng một nửa của 30 là 15, còn một phần tư của 400 là 100. Một biểu đồ hình quạt tròn cho thấy các phần, chứ không cho thấy số lượng. Trước khi so sánh hai biểu đồ hình quạt tròn, hãy tìm các số.
:::

::: figure fig:wgr-two-pies {fig=s8-wgr-two-pies width=0.72}
Các bạn thích bóng đá nhất: (a) 15 trong 30 bạn ở lớp Kim, (b) 100 trong 400 bạn ở cả trường.
:::

::: check chk:wgr-pie
1. Trong một biểu đồ hình quạt tròn về 60 bạn, một hình quạt là một phần ba hình tròn. Đó là bao nhiêu bạn?
2. Một biểu đồ hình quạt tròn có ba hình quạt: $\frac{1}{2}$, $\frac{1}{3}$ và một hình quạt nữa. Hình quạt thứ ba là phân số nào?
3. Một biểu đồ hình quạt tròn có thể có các hình quạt $\frac{1}{2}$, $\frac{1}{4}$ và $\frac{1}{2}$ không? Hãy nói vì sao.
:::
