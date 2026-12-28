---
title: "Tứ giác nội tiếp và biến đổi góc"
source: content/G24-olympiad-geometry/02-angle-chasing/index.md
source_hash: "e6ca0466"
translator: agent
reviewed_by: ""
---

Hãy vẽ một tam giác $ABC$ và ba đường cao $AD$, $BE$, $CF$ của nó, với các chân đường cao $D$, $E$, $F$ nằm trên các đường thẳng $BC$, $CA$, $AB$. Các đường cao cắt nhau tại trực tâm $H$. Bây giờ ta có bảy điểm: $A$, $B$, $C$, $D$, $E$, $F$ và $H$. Chúng cho $35$ bộ bốn điểm. Những bộ nào trong số đó gồm bốn điểm cùng nằm trên một đường tròn?

::: figure fig:cyq-opening {fig=g24-cyq-opening width=0.62}
Một tam giác nhọn với các đường cao $AD$, $BE$, $CF$ và trực tâm $H$. Các đường tròn nét liền có đường kính $BC$, $CA$, $AB$, còn các đường tròn nét đứt có đường kính $AH$, $BH$, $CH$. Mỗi đường tròn nét liền và đường tròn nét đứt cùng màu với nó đi qua cùng hai chân đường cao.
:::

@fig:cyq-opening cho thấy sáu bộ như thế. Đường tròn đường kính $BC$ đi qua $E$ và $F$, vì các góc $\angle BEC$ và $\angle BFC$ là góc vuông. Đường tròn đường kính $AH$ đi qua $E$ và $F$ cũng vì lý do đó. Còn bốn đường tròn nữa thuộc loại này.

Chương này nói về công việc sau khi đã tìm được các đường tròn. Ta nối các góc bằng nhau từ đường tròn này sang đường tròn kia cho đến khi gặp góc mà ta cần. Việc đó gọi là biến đổi góc. Với các góc định hướng của Chương 1, một chuỗi biến đổi góc là một chứng minh duy nhất cho mọi hình vẽ. Các mục từ @sec:cyq-altitudes đến @sec:cyq-method xây dựng các công cụ và thói quen của việc biến đổi góc, còn @sec:cyq-olympiad giải một bài toán khó hơn của kỳ thi Olympic Toán học Quốc tế.

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm sáu đường tròn của các đường cao, và dùng các điểm đối xứng với trực tâm qua các cạnh;
2. chứng minh rằng trực tâm là tâm đường tròn nội tiếp của tam giác tạo bởi ba chân đường cao khi tam giác nhọn, và nói điều gì xảy ra khi tam giác tù;
3. nhận ra hai đường thẳng đối song, và dùng chúng với đường thẳng nối một đỉnh với tâm đường tròn ngoại tiếp;
4. dùng điểm chính giữa của một cung làm tâm của đường tròn đi qua hai đỉnh và tâm đường tròn nội tiếp;
5. chứng minh định lý Miquel cho tam giác và cho bốn đường thẳng, và tìm điểm Miquel của một hình;
6. lập kế hoạch cho một chuỗi biến đổi góc từ điều đã cho đến điều cần tìm, tìm điểm thứ tư của một đường tròn, và đưa thêm một điểm mới khi cách biến đổi trực tiếp bị tắc;
7. viết một lời giải đầy đủ cho một bài toán olympic, với mọi vị trí và mọi trường hợp có các điểm trùng nhau.

## Kiến thức cần có

Bạn cần toàn bộ Chương 1, trước hết là góc định hướng (@def:dan-directed-angle) và các quy tắc của nó (@prop:dan-laws). Bạn cần tiêu chuẩn để bốn điểm cùng nằm trên một đường tròn (@thm:dan-concyclic), tính chất của tiếp tuyến (@prop:dan-tangent) và định lý Reim (@thm:dan-reim). Từ S16, bạn cần các định lý về đường tròn ở Chương 8, trong đó có góc nội tiếp chắn nửa đường tròn (@cor:cir-semicircle). Các tâm của tam giác lấy từ Chương 9 của S16: tâm đường tròn ngoại tiếp, tâm đường tròn nội tiếp và trực tâm (@thm:ctr-circumcentre, @thm:ctr-incentre, @thm:ctr-orthocentre). Một số bài toán dùng tam giác đồng dạng (@thm:smr-aa, @thm:smr-sas) và định lý sin (@thm:law-sines-circle).

::: note {for=teachers}
Mỗi chứng minh ở đây là một chuỗi biến đổi góc đúng cho mọi hình vẽ, còn các tính chất về vị trí được xét riêng. Hãy cho học sinh thấy rằng cần cả hai phần. @sec:cyq-altitudes và @sec:cyq-antiparallel vừa cho hai buổi học, @sec:cyq-arc-midpoint và @sec:cyq-miquel mỗi mục một buổi, @sec:cyq-method và @sec:cyq-olympiad hai buổi. Hãy để học sinh thử mỗi bài toán olympic trong hai mươi phút trước khi đọc lời giải.
:::
