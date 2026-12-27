---
title: Phép đối xứng của một hình
source: content/A3-groups/01-symmetries/01-grp-symmetries.md
source_hash: "09508416"
translator: agent
reviewed_by: ""
---

Một hình vuông trông vẫn như cũ sau một phần tư vòng quay, và vẫn như cũ sau một lần lật qua một đường chéo. Mục này đếm các bước như vậy cho một hình vuông, một tam giác và một bông tuyết. Sau đó nó đặt các bước của tam giác vào một bảng, và bảng cho thấy các quy tắc mà mục sau biến thành các tiên đề của một nhóm.

## Các bước giữ một hình tại chỗ

Cắt một hình vuông từ giấy và đặt nó vào một lỗ hình vuông cùng cỡ. Có bao nhiêu cách để nhấc nó lên và đặt lại sao cho nó lại lấp đầy lỗ? Bạn có thể xoay nó một góc $0$, $90$, $180$ hay $270$ độ. Bạn cũng có thể lật nó lại, và khi đó xuất hiện thêm bốn vị trí nữa. Để phân biệt các vị trí, hãy viết các số 1 đến 4 ở các đỉnh. Lỗ có bốn vị trí cố định, và một bước gửi đỉnh ở mỗi vị trí tới một vị trí khác.

::: definition def:grp-symmetry (Phép đối xứng của một hình)
Cho $F$ là một tập điểm trong mặt phẳng. Một **phép đối xứng** của $F$ là một song ánh $g$ từ mặt phẳng lên chính nó, giữ mọi khoảng cách, $|g(P) - g(Q)| = |P - Q|$ với mọi điểm $P$ và $Q$, và ánh xạ $F$ lên $F$.
:::

::: lean def:grp-symmetry
:::

Các song ánh của mặt phẳng là các hàm có hàm ngược theo nghĩa của F1 (@thm:bijective-iff-inverse). Một phép đối xứng di chuyển cả mặt phẳng, không chỉ riêng hình. Phép quay hình vuông một góc $90$ độ quanh tâm của nó là một phép đối xứng, và phép phản xạ qua một trong các đường chéo của nó cũng vậy. Một phép tịnh tiến mặt phẳng đẩy hình vuông ra khỏi chính nó, nên nó không phải là một phép đối xứng của hình vuông.

Hình ở đầu chương, @fig:grp-opening, vẽ tám phép đối xứng của hình vuông. Ta gọi phép quay một góc $90$ độ ngược chiều kim đồng hồ là $r$, và phép phản xạ qua đường chéo đi qua vị trí 1 là $s$. Hãy đọc các tên bên dưới các hình vuông như những chỉ dẫn: $rs$ có nghĩa là trước hết $s$, rồi đến $r$. Thứ tự này là thứ tự của hàm hợp $f \circ g$ trong F1 (@def:composition), ở đó $g$ tác động trước.

Vì sao có đúng tám? Một phép đối xứng giữ khoảng cách, nên nó cũng giữ các đoạn thẳng của mặt phẳng. Thật vậy, một điểm $M$ nằm trên đoạn thẳng từ $A$ đến $B$ khi và chỉ khi $|A - M| + |M - B| = |A - B|$, và phương trình này chỉ dùng khoảng cách. Một đỉnh của hình vuông là một điểm của hình vuông không nằm bên trong đoạn thẳng nào của hình vuông. Vậy một phép đối xứng ánh xạ đỉnh thành đỉnh. Hai đỉnh là kề nhau khi khoảng cách giữa chúng là độ dài cạnh, chứ không phải đường chéo, nên một phép đối xứng cũng ánh xạ hai đỉnh kề nhau thành hai đỉnh kề nhau.

Bây giờ hãy đếm. Đỉnh 1 có thể đến bất kỳ vị trí nào trong bốn vị trí. Khi đó đỉnh kề 2 của nó phải đến một trong hai vị trí kề với vị trí đó. Sau hai lựa chọn này, ảnh của đỉnh 3 cũng được xác định: nó là vị trí kề còn lại của ảnh của 2. @sec:grp-dihedral chỉ ra rằng ba đỉnh không thẳng hàng xác định toàn bộ phép đối xứng. Vậy có nhiều nhất $4 \cdot 2 = 8$ phép đối xứng, và @fig:grp-opening cho thấy tám phép trong số đó.

## Hợp thành hai phép đối xứng

Nếu $g$ và $h$ là các phép đối xứng của $F$ thì hợp $gh = g \circ h$ của chúng cũng vậy. Nó là một song ánh theo F1 (@cor:fun-comp-bijective), nó giữ khoảng cách vì $g$ và $h$ giữ khoảng cách, và nó ánh xạ $F$ lên $F$. Nghịch đảo $g^{-1}$ của một phép đối xứng cũng là một phép đối xứng. Ánh xạ đồng nhất $e$ của mặt phẳng là một phép đối xứng của mọi hình.

Hãy hợp thành hai phép đối xứng của một tam giác đều. Đánh số các vị trí của nó là 1, 2, 3 ngược chiều kim đồng hồ từ đỉnh trên cùng. Cho $r$ là phép quay một góc $120$ độ ngược chiều kim đồng hồ, và cho $s$ là phép phản xạ qua trục thẳng đứng đi qua vị trí 1. @fig:grp-compose-symmetries thực hiện $r$ rồi đến $s$. Kết quả giữ nguyên đỉnh ở vị trí 2 và đổi chỗ hai đỉnh còn lại. Vậy $sr$ là phép phản xạ qua trục đi qua vị trí 2.

::: figure fig:grp-compose-symmetries {fig=a3-grp-compose-symmetries width=0.95}
Một phép quay theo sau bởi một phép phản xạ là một phép phản xạ. Hàng trên: phép quay $r$ một góc $120$ độ, rồi phép phản xạ $s$ qua trục thẳng đứng cố định. Hàng dưới: phép phản xạ qua trục đi qua vị trí 2 cho cùng tam giác đó trong một bước, nên $sr$ là phép phản xạ đó. Nó bằng $r^2 s$.
:::

Thứ tự kia cho một phép đối xứng khác. Trước hết $s$ đổi chỗ vị trí 2 và 3; rồi $r$ quay. Đỉnh xuất phát ở 3 nằm ở vị trí 2 sau $s$, và $r$ đưa nó tới vị trí 3. Đỉnh 1 đến vị trí 2, và đỉnh 2 đến vị trí 1. Vậy $rs$ giữ cố định đỉnh 3 và là phép phản xạ qua trục đi qua vị trí 3. Do đó $rs \neq sr$: thứ tự của các bước là quan trọng.

::: example ex:grp-triangle-six (Sáu phép đối xứng của một tam giác)
Lập luận cho hình vuông cũng dùng được cho tam giác. Mỗi đỉnh kề với mọi đỉnh khác, nên đỉnh 1 có ba vị trí để đến, và khi đó đỉnh 2 có hai. Điều đó cho nhiều nhất $3 \cdot 2 = 6$ phép đối xứng. Có đủ sáu phép: các phép quay $e$, $r$, $r^2$ một góc $0$, $120$ và $240$ độ, và ba phép phản xạ $s$, $rs$, $r^2 s$, mỗi phép qua một trục đi qua một đỉnh.
:::

## Bảng của tam giác

Mọi tích của hai trong sáu phép đối xứng lại là một trong sáu phép đó. Một bảng liệt kê cả 36 tích cùng lúc. @fig:grp-triangle-table đặt tích $ab$ ở hàng của $a$ và cột của $b$, với $b$ thực hiện trước.

::: figure fig:grp-triangle-table {fig=a3-grp-triangle-table width=0.6}
Bảng của sáu phép đối xứng của một tam giác đều. Hàng $a$ và cột $b$ chứa $ab$, trước hết $b$ rồi đến $a$. Các phép quay có màu xanh lam và các phép phản xạ có màu cam. Mỗi hàng và mỗi cột chứa mỗi phép đối xứng đúng một lần, và bảng không đối xứng qua đường chéo của nó. Hàng $s$ và cột $r$ chứa $r^2 s$, và hàng $r$ và cột $s$ chứa $rs$.
:::

Bảng cho thấy bốn quy tắc, và mỗi quy tắc đúng cho các phép đối xứng của mọi hình.

1. Mỗi tích của hai phép đối xứng là một phép đối xứng.
2. Thứ tự thực hiện ba bước liên tiếp không phụ thuộc vào cách ta nhóm chúng: $(ab)c = a(bc)$. Cả hai vế đều là hợp của ba ánh xạ, và phép hợp các hàm có tính kết hợp (@prop:fun-comp-assoc).
3. Phép đồng nhất $e$ không thay đổi gì: hàng và cột của nó lặp lại các tiêu đề.
4. Mỗi phép đối xứng có một bước hoàn tác: mỗi hàng chứa $e$ đúng một lần, và cột của $e$ đó là nghịch đảo.

Bảng cũng cho thấy điều gì không phải là quy tắc. Tích $ab$ không nhất thiết bằng $ba$, như $rs$ và $sr$ đã cho thấy. Một phép quay theo sau bởi một phép quay là một phép quay, một phép phản xạ theo sau bởi một phép phản xạ là một phép quay, và một phép quay với một phép phản xạ cho một phép phản xạ. Đó là mẫu khối trong @fig:grp-triangle-table.

## Một bông tuyết

Một bông tuyết lớn lên với sáu nhánh bằng nhau. @fig:grp-snowflake vẽ một bông tuyết lý tưởng. Các phép đối xứng của nó là sáu phép quay một góc $0, 60, 120, 180, 240$ và $300$ độ, và sáu phép phản xạ qua các trục mà hình vẽ bằng nét đứt: ba trục dọc theo các nhánh và ba trục nằm giữa các nhánh. Như vậy là mười hai. Cách đếm như trước: đầu của một nhánh có thể đến sáu vị trí, và khi đó bông tuyết có thể nằm ngửa hay nằm úp.

::: figure fig:grp-snowflake {fig=a3-grp-snowflake width=0.45}
Một bông tuyết lý tưởng và sáu trục phản xạ của nó: ba trục dọc theo các nhánh (xanh lam) và ba trục nằm giữa các nhánh (cam). Phép quay một góc $60$ độ ánh xạ bông tuyết lên chính nó, nên sáu phép quay và sáu phép phản xạ của nó cho mười hai phép đối xứng.
:::

Hình vuông, tam giác và bông tuyết cho ba tập các bước với cùng bốn quy tắc. @sec:grp-dihedral xét mọi đa giác đều cùng lúc. Mục sau lấy bốn quy tắc làm định nghĩa của một nhóm.

::: check chk:grp-symmetries
1. Một hình chữ nhật không phải là hình vuông có bao nhiêu phép đối xứng? Hãy mô tả chúng.
2. Theo ký hiệu của @fig:grp-opening, $s r$ là phép đối xứng nào? Hãy dùng hình vẽ, và nhớ rằng $s$ tác động sau $r$.
3. Chữ Z, vẽ trong mặt phẳng, có phép đối xứng nào khác $e$ không?
:::
