---
title: "Cùng hình dạng, khác kích thước: đồng dạng và tỉ lệ"
source: content/S12-geometry-and-transformations/06-similar-shapes/index.md
source_hash: "189c6947"
translator: agent
reviewed_by: ""
---

Mai đứng trên một bờ sông. Một cái cây $T$ mọc ở bờ bên kia, và Mai muốn biết con sông rộng bao nhiêu. Mai không thể sang bờ bên kia, và Mai không có sợi dây nào đủ dài. Mai có bốn cái cọc và một thước dây.

Mai cắm cọc $A$ trên bờ của mình, đối diện với cái cây. Mai đi 12 m dọc theo bờ và cắm cọc $B$ ở đó. Mai đi thêm 4 m nữa và cắm cọc $C$. Rồi Mai rẽ theo một góc vuông, đi ra xa con sông, và đi cho đến khi cọc $B$ che khuất cái cây. Ở đó Mai cắm cọc $D$, và đo được $CD = 5$ m. @fig:simf-opening cho thấy các cọc của Mai.

::: figure fig:simf-opening {fig=s12-simf-opening width=0.55}
Con sông nhìn từ trên xuống. Cọc $A$ đối diện với cái cây $T$. Các cọc $A$, $B$ và $C$ nằm trên bờ, và từ $D$ thì cọc $B$ che khuất cái cây. Câu hỏi là bề rộng $AT$.
:::

Hai tam giác $TAB$ và $DCB$ không có cùng kích thước. Tam giác nhỏ nằm trên bờ của Mai, và Mai đo được nó. Nhưng chúng có cùng hình dạng, và sự kiện này cho biết bề rộng của con sông. Trong chương này bạn học khi nào hai hình có cùng hình dạng, và bạn chứng minh một trường hợp để nhận biết điều đó. Với trường hợp này, Mai tìm ra bề rộng trong @sec:simf-two-angles.

Trong Chương 5, hai hình là như nhau khi các phép trượt, phép lật và phép quay đưa hình này chồng khít lên hình kia. Trong chương này ta thêm một phép biến đổi nữa, phép vị tự từ một điểm. Nó giữ nguyên hình dạng và thay đổi kích thước. Bạn đã gặp các bản vẽ tỉ lệ trong S9. Bây giờ bạn chứng minh vì sao chúng đúng.

::: note {for=teachers}
Chương này định nghĩa phép vị tự từ một tâm với hệ số phóng $k$, và gọi hai hình là đồng dạng khi một phép vị tự và một chuỗi các phép dời hình đưa hình này chồng khít lên hình kia. Chương lấy một sự kiện từ Chương 4: các phép biến đổi giữ nguyên độ dài và góc. Sự kiện phép vị tự biến mỗi đoạn thẳng thành một đoạn thẳng song song dài gấp $k$ lần được chứng minh trong @sec:simf-parallel-cut, bằng diện tích của các tam giác, như trong Quyển VI của Euclid. Từ đó chương chứng minh trường hợp g.g bằng trường hợp g.c.g của Chương 5, rồi đến các quy tắc $k^2$ cho diện tích và $k^3$ cho thể tích. Mục cuối chứng minh rằng mọi đường tròn có cùng một số $\pi$, như S7 đã hứa. Các lỗi thường gặp là ghép các cạnh sai thứ tự, cộng một số vào mỗi cạnh thay vì nhân, và nhân một diện tích với $k$ thay vì $k^2$. Kiselev [@kiselev2006] và Jacobs [@jacobs2003] trình bày các ý theo cùng thứ tự, và chương trình lớp chín của Nhật Bản [@kodaira1992b] có nhiều bài toán về chiều cao và khoảng cách.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- vị tự một hình từ một tâm với một hệ số phóng, trên giấy và trên lưới tọa độ, và tìm tâm và hệ số phóng của một phép vị tự;
- nói khi nào hai hình đồng dạng, và tìm các cạnh còn thiếu của hai tam giác đồng dạng từ thứ tự của các chữ cái;
- chứng minh rằng một đường thẳng song song với một cạnh của tam giác cắt hai cạnh kia theo cùng một tỉ số;
- chứng minh trường hợp g.g của hai tam giác đồng dạng, và dùng nó để tìm chiều cao từ bóng và bề rộng của các con sông;
- giải thích vì sao diện tích thay đổi theo $k^2$ và thể tích theo $k^3$, và chứng minh rằng mọi đường tròn có cùng một số $\pi$.

## Những gì bạn cần

Từ Chương 4, bạn cần các [[rigid-motion|phép dời hình]] và sự kiện rằng chúng giữ nguyên độ dài và góc (@prop:mov-basic). Từ Chương 5, bạn cần [[congruent-figures|hai hình bằng nhau]], [[asa-test|trường hợp bằng nhau góc cạnh góc]] (@thm:cng-asa) và các tính chất về cạnh của [[parallelogram|hình bình hành]] (@thm:cng-parallelogram). Từ Chương 1, bạn cần các [[corresponding-angles|góc đồng vị]] và [[vertically-opposite-angles|góc đối đỉnh]], và từ Chương 2 là [[angle-sum-of-triangle|tổng các góc của tam giác]]. Từ S9, Chương 10, bạn cần [[scale-factor|hệ số phóng]] (@def:scl-factor) và [[ratio|tỉ số]]. Từ S7, bạn cần [[area|diện tích]] của tam giác, bằng nửa tích của đáy và [[height-of-shape|chiều cao]] (@prop:cutm-triangle), và [[circumference|chu vi hình tròn]].
