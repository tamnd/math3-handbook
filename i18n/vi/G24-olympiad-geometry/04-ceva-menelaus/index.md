---
title: "Ceva và Menelaus"
source: content/G24-olympiad-geometry/04-ceva-menelaus/index.md
source_hash: "475af340"
translator: agent
reviewed_by: ""
---

Hãy vẽ một tam giác $ABC$, rồi qua mỗi đỉnh vẽ một đường thẳng. Thường thì ba đường thẳng đó tạo thành một tam giác nhỏ ở giữa. Nhưng ba đường trung tuyến lại cắt nhau tại một điểm, ba đường phân giác của các góc và ba đường cao cũng vậy. Các đường thẳng nối mỗi đỉnh với điểm mà đường tròn nội tiếp tiếp xúc với cạnh đối diện cũng cắt nhau tại một điểm (@fig:cev-opening). S16 chứng minh ba kết quả đầu bằng ba ý tưởng khác nhau. Có một tiêu chuẩn chung nào cho biết khi nào ba đường thẳng đi qua ba đỉnh cắt nhau tại một điểm không?

::: figure fig:cev-opening {fig=g24-cev-opening width=0.8}
Bốn bộ ba đường thẳng đi qua các đỉnh và cắt nhau tại một điểm. (a) Các đường trung tuyến. (b) Các đường phân giác của các góc. (c) Các đường cao. (d) Các đường thẳng nối các đỉnh với các tiếp điểm $X$, $Y$, $Z$ của đường tròn nội tiếp.
:::

Tiêu chuẩn đó là một con số. Một đường thẳng đi qua $A$ và không song song với $BC$ cắt đường thẳng $BC$ tại một điểm $D$, và tỉ số đại số $\overline{BD}/\overline{DC}$ của Chương 3 xác định $D$. Định lý Ceva nói rằng ba đường thẳng cắt nhau tại một điểm hoặc song song với nhau khi và chỉ khi tích của ba tỉ số bằng $1$. Định lý Menelaus nói rằng nếu ta lấy trên mỗi đường thẳng chứa cạnh một điểm thì ba điểm đó thẳng hàng khi và chỉ khi tích của ba tỉ số bằng $-1$.

## Mục tiêu

Sau chương này, bạn có thể:

1. tính diện tích đại số, và từ đó đọc ra tỉ số ứng với một đường cevian;
2. dùng định lý Ceva để kiểm tra ba đường cevian, kể cả khi chúng song song;
3. dùng định lý Menelaus để kiểm tra ba điểm nằm trên ba đường thẳng chứa cạnh;
4. dựa vào dấu của các tỉ số để nói có bao nhiêu điểm nằm bên trong các cạnh;
5. chứng minh lại rằng các đường trung tuyến, các đường phân giác và các đường cao đồng quy, và tìm điểm Gergonne;
6. dùng định lý Menelaus để chứng minh định lý về đường thẳng Newton và định lý Desargues;
7. dùng hai định lý này để giải một bài toán Olympic về các điểm nằm trên các đường thẳng.

## Kiến thức cần có

Từ Chương 3, bạn cần độ dài đại số (@def:rax-directed-length), các quy tắc của nó (@lem:rax-directed-rules) và tỉ số đại số (@prop:rax-signed-ratio). Từ Chương 1, bạn cần chiều của ba điểm (@def:dan-orientation, @lem:dan-orientation) và các công cụ tọa độ, trong đó có công thức diện tích (@prop:cop-triangle-area). Bạn cũng cần phương của một đường thẳng (@lem:dan-direction), chân của một đường cao (@lem:dan-foot) và các quy tắc của góc định hướng (@prop:dan-laws). @sec:cev-lines dùng tứ giác toàn phần của Chương 2 (@def:cyq-complete-quadrilateral). Từ S16, bạn cần các tâm của tam giác (@thm:ctr-centroid, @thm:ctr-incentre, @thm:ctr-orthocentre), định lý về đường phân giác (@thm:smr-angle-bisector), hai tiếp tuyến kẻ từ một điểm (@thm:cir-equal-tangents) và tam giác đồng dạng (@thm:smr-aa). Từ S23, bạn cần công thức tích vô hướng với côsin (@thm:dot-cosine).

::: note {for=teachers}
Cả chương chỉ có một phương pháp: thay câu “các đường thẳng cắt nhau tại một điểm” hoặc “các điểm thẳng hàng” bằng một tích của các tỉ số. Các chứng minh đều ngắn, và phần khó nằm ở vị trí các điểm và các trường hợp song song. Hãy yêu cầu học sinh nói dấu của mỗi tỉ số trước khi tính nó. @sec:cev-ratios và @sec:cev-ceva vừa chung một buổi học, @sec:cev-menelaus và @sec:cev-uses chung một buổi, còn @sec:cev-lines và @sec:cev-olympiad mỗi mục một buổi.
:::
