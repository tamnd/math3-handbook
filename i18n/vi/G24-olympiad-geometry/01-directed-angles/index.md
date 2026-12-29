---
title: "Kiến thức phổ thông và góc định hướng"
source: content/G24-olympiad-geometry/01-directed-angles/index.md
source_hash: "a7a0333d"
translator: agent
reviewed_by: ""
---

Hai đường tròn cắt nhau tại hai điểm $A$ và $B$. Một đường thẳng đi qua $A$ cắt lại đường tròn thứ nhất tại $C$ và cắt lại đường tròn thứ hai tại $D$. Một đường thẳng đi qua $B$ cắt lại đường tròn thứ nhất tại $E$ và cắt lại đường tròn thứ hai tại $F$. Giả sử $C \ne E$ và $D \ne F$. Khi đó hai đường thẳng $CE$ và $DF$ song song. @fig:dan-opening cho thấy hai hình vẽ của tính chất này.

::: figure fig:dan-opening {fig=g24-dan-opening width=0.85}
Một bài toán, hai hình vẽ. Trong (a), điểm $A$ nằm giữa $C$ và $D$; trong (b) thì không. Trong cả hai hình vẽ, $CE$ và $DF$ song song.
:::

Với hình (a), chứng minh ở phổ thông rất ngắn. Các điểm $A$, $C$, $E$, $B$ nằm theo thứ tự này trên đường tròn thứ nhất, nên hai góc đối của tứ giác $ACEB$ có tổng bằng $180^\circ$, và $\angle ACE = 180^\circ - \angle ABE$. Điểm $B$ nằm giữa $E$ và $F$, nên $180^\circ - \angle ABE = \angle ABF$. Tứ giác $ABFD$ là tứ giác nội tiếp, nên $\angle ABF = 180^\circ - \angle ADF$. Từ đó $\angle ACE + \angle CDF = 180^\circ$, và hai đường thẳng song song theo dấu hiệu về hai góc trong cùng phía.

Bây giờ hãy thử chứng minh đó với hình (b). Các điểm nằm trên đường tròn thứ nhất theo thứ tự $A$, $C$, $B$, $E$, nên $ACEB$ không phải là một tứ giác lồi, và $ABFD$ cũng vậy. Ở cả hai bước dùng đường tròn, bây giờ ta được hai góc bằng nhau, trong khi hình (a) cho hai góc bù nhau. Bước cuối thì cần hai góc so le trong thay cho hai góc trong cùng phía. Khi có thêm điểm, số hình vẽ tăng rất nhanh, và một chứng minh phải xét từng hình. Có một chứng minh nào dùng được cho mọi hình vẽ không?

Có. @sec:dan-lines đo góc giữa hai đường thẳng theo một cách mới: đó là một góc quay, tính sai khác một bội của $180^\circ$. @sec:dan-circle chứng minh định lý về đường tròn bằng ngôn ngữ này, một lần cho mọi trường hợp. Sau đó @sec:dan-one-proof chứng minh tính chất ở phần mở đầu trong ba dòng, cho mọi hình vẽ. Trước hết, @sec:dan-toolbox tập hợp những kiến thức từ chương trình phổ thông, vì chương nào của cuốn sách này cũng dùng đến chúng.

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm một kết quả của hình học phổ thông trong cuốn sách chứa nó, dẫn lại nó thật chính xác, và nói chân của một đường cao nằm ở đâu;
2. tính toán với góc định hướng của các đường thẳng: quy tắc cộng góc, đường thẳng vuông góc và song song, tổng trong một tam giác;
3. chuyển đổi giữa $\measuredangle ABC$ và góc thông thường $\angle ABC$ khi biết chiều của $A$, $B$, $C$;
4. chứng minh bốn điểm cùng nằm trên một đường tròn, và dùng tiếp tuyến và góc ở tâm, bằng góc định hướng và với mọi vị trí của các điểm;
5. chứng minh định lý Reim và giải các bài toán Olympic bằng định lý đó;
6. đi từ một hình vẽ chính xác đến một lời giải viết đầy đủ, trong đó nói rõ điều gì xảy ra khi các điểm trùng nhau.

## Kiến thức cần có

Bạn cần kiến thức của chương trình phổ thông. S12 trình bày về tam giác, còn S16 trình bày các tiên đề của mặt phẳng (@def:prf-axiom-plane, @def:prf-axiom-protractor) và các định lý về đường tròn (@thm:cir-inscribed). Bạn cũng cần góc nghiêng của đường thẳng từ S19 (@def:uci-inclination), hệ số góc từ S14 và tích vô hướng từ S23 (@thm:dot-cosine). @sec:dan-toolbox liệt kê các kết quả này cùng với nhãn của chúng.

::: note {for=teachers}
R. A. Johnson đưa ý tưởng này vào hình học sơ cấp năm 1917 [@johnson1917], vì ông muốn có những chứng minh không phụ thuộc vào hình vẽ. Chương 2 dùng nó ở mọi trang. Hãy dành hai buổi học cho @sec:dan-lines và @sec:dan-circle, và bắt đầu bằng bài toán mở đầu, trong cả hai hình vẽ, với góc thông thường. Hãy kiên trì yêu cầu hai thói quen: không bao giờ chia một đẳng thức giữa các góc định hướng cho 2 (@pit:dan-halving), và trong mỗi lời giải phải nói rõ những điểm nào có thể trùng nhau.
:::
