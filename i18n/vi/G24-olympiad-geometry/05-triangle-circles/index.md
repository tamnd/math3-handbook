---
title: "Các đường tròn của một tam giác"
source: content/G24-olympiad-geometry/05-triangle-circles/index.md
source_hash: "1cf5e564"
translator: agent
reviewed_by: ""
---

Hãy vẽ một tam giác $ABC$ có ba cạnh khác nhau và trực tâm $H$ của nó. Đánh dấu chín điểm: trung điểm của ba cạnh, chân của ba đường cao, và trung điểm của $AH$, $BH$, $CH$. Dùng compa, ta tìm được một đường tròn đi qua cả chín điểm. Bây giờ hãy vẽ đường tròn nội tiếp. Dường như nó tiếp xúc với đường tròn thứ nhất tại một điểm (@fig:tcc-opening). Vì sao chín điểm cùng nằm trên một đường tròn, và vì sao hai đường tròn tiếp xúc với nhau?

::: figure fig:tcc-opening {fig=g24-tcc-opening width=0.62}
Một tam giác cùng chín điểm của nó: trung điểm các cạnh (chấm đen), chân các đường cao (chấm màu) và trung điểm của $AH$, $BH$, $CH$ (vòng tròn nhỏ). Một đường tròn đi qua cả chín điểm. Đường tròn nội tiếp vẽ nét đứt dường như tiếp xúc với nó.
:::

S16 đã phát biểu kết quả thứ nhất và để phần chứng minh thành một bài tập. @sec:tcc-nine-point chứng minh nó bằng vectơ. Nhờ vậy chứng minh đúng cho mọi tam giác, dù là tam giác nhọn, vuông hay tù. Kết quả thứ hai là định lý Feuerbach. Chương này tập hợp các đường tròn và các độ dài cần cho một chứng minh của định lý đó. Chương 12 sẽ chứng minh nó.

## Mục tiêu

Sau chương này, bạn có thể:

1. chứng minh rằng chín điểm cùng nằm trên một đường tròn, và tìm tâm và bán kính của đường tròn đó từ $O$ và $H$;
2. tìm độ dài các đoạn tiếp tuyến, các bán kính và các tiếp điểm của đường tròn nội tiếp và ba đường tròn bàng tiếp từ $a$, $b$, $c$;
3. dùng tam giác tạo bởi các tâm đường tròn bàng tiếp, với $I$ là trực tâm của nó và đường tròn ngoại tiếp của $ABC$ là đường tròn chín điểm của nó;
4. chứng minh hệ thức Euler $\lvert OI \rvert^2 = R^2 - 2Rr$ và bất đẳng thức $R \ge 2r$;
5. tính các cạnh của một tam giác thùy túc, và chứng minh rằng ba chân đường vuông góc thẳng hàng khi và chỉ khi điểm đã cho nằm trên đường tròn ngoại tiếp;
6. giải các bài toán Olympic về đường tròn bàng tiếp và tam giác thùy túc, với mọi trường hợp của hình vẽ.

## Kiến thức cần có

Từ S16, bạn cần các tâm của một tam giác (@thm:ctr-incentre, @thm:ctr-euler-line). Bạn cũng cần các định lý về đường tròn và tiếp tuyến (@cor:cir-semicircle, @cor:cir-line-twice, @thm:cir-chord-perp, @thm:cir-tangent-radius, @thm:cir-equal-tangents, @lem:cir-inside). Năm công cụ khác của S16 là định lý Pythagore (@thm:pyt-similar), định lý đường trung bình (@thm:pgm-midpoint), công thức tính diện tích theo bán kính đường tròn nội tiếp (@prop:ara-inradius) và hai định lý về đường phân giác (@thm:iso-angle-bisector, @thm:smr-angle-bisector). Bạn cần vectơ từ S23 (@prop:midpoint-vector, @prop:dot-self, @cor:dot-perpendicular, @thm:dot-projection) và định lý sin với bán kính đường tròn ngoại tiếp từ S19 (@thm:law-sines-circle). Từ Chương 1, bạn cần góc định hướng (@prop:dan-laws, @prop:dan-signed, @lem:dan-orientation, @prop:dan-reflection, @thm:dan-concyclic, @prop:dan-tangent). Từ Chương 2, bạn cần các ảnh đối xứng của $H$ (@thm:cyq-reflect-orthocentre), điểm chính giữa của cung (@thm:cyq-arc-midpoint) và tam giác trực tâm (@def:cyq-orthic, @thm:cyq-orthic-incentre). Từ Chương 3, bạn cần phương tích của một điểm (@prop:rax-power). Từ Chương 4, bạn cần định lý Ceva (@thm:cev-ceva) và điểm Gergonne (@def:cev-gergonne).

::: note {for=teachers}
Chương này giống như một danh mục, và mỗi mục trong đó đều có chứng minh đầy đủ. Hãy nhấn mạnh chứng minh bằng vectơ của @prop:tcc-ah-om: nó không cần hình vẽ và bao gồm cả tam giác tù. Trong @sec:tcc-excircles, các đường tròn bàng tiếp được dựng từ độ dài các đoạn tiếp tuyến, nhờ đó học sinh thấy vì sao đường tròn bàng tiếp tiếp xúc với cạnh tại một điểm nằm giữa hai đỉnh. @sec:tcc-nine-point, @sec:tcc-excircles và @sec:tcc-excentral mỗi mục vừa một buổi học. @sec:tcc-euler-relation và @sec:tcc-simson vừa chung một buổi, còn @sec:tcc-olympiad cần hai buổi. Một hoạt động tốt là để học sinh tự tìm ra đường thẳng Simson bằng ê ke trước khi đọc chứng minh. Các số của tam giác có các cạnh 13, 14 và 15 (@exr:tcc-numbers) là một phép thử tốt cho mọi công thức. Coxeter và Greitzer [@coxeter1967] trình bày cùng những đường tròn này với góc thông thường.
:::
