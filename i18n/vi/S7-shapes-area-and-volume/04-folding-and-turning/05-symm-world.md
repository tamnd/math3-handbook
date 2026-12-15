---
title: Tính đối xứng quanh ta
source: content/S7-shapes-area-and-volume/04-folding-and-turning/05-symm-world.md
source_hash: "7b2dee35"
translator: agent
reviewed_by: ""
---

Tính đối xứng không chỉ có trong sách. Cây cối, loài vật, tuyết và những đồ vật do con người làm ra đầy ắp tính đối xứng. Trong bài này, bạn tìm cả hai kiểu đối xứng trong thế giới xung quanh, và bạn thấy chúng đi cùng nhau như thế nào.

## Lá cây, bông hoa và bông tuyết

Hãy nhìn @fig:symm-world. Một chiếc lá có một gân chạy dọc chính giữa. Gân lá nằm gần một trục đối xứng, nên chiếc lá là hình đối xứng. Chiếc lá không có đối xứng quay: nó mọc ra từ cuống theo một hướng.

::: figure fig:symm-world {fig=s7-symm-world width=1.0}
(a) Một chiếc lá có một trục đối xứng. (b) Một bông hoa năm cánh: 5 trục đối xứng và đối xứng quay bậc 5. (c) Một bông tuyết sáu nhánh: 6 trục đối xứng và đối xứng quay bậc 6.
:::

Nhiều bông hoa có các cánh hoa giống hệt nhau, xếp đều quanh nhụy. Bông hoa trong hình có 5 cánh. Nó có 5 trục đối xứng, mỗi trục đi qua một cánh. Nó cũng có đối xứng quay bậc 5, với góc quay nhỏ nhất là $72^\circ$. Một bông tuyết mọc ra sáu nhánh giống hệt nhau, và mỗi nhánh là hình đối xứng. Nó có 6 trục đối xứng và đối xứng quay bậc 6. Bông tuyết có nhiều dạng, nhưng gần như tất cả đều có sáu nhánh.

Lá cây và bông hoa thật không hoàn hảo. Một cánh hoa có thể dài hơn cánh khác một chút. Khi ta nói một bông hoa có 5 trục đối xứng, ta muốn nói rằng nó gần giống một hình có 5 trục.

## Hai trục tạo ra một phép quay

Bông hoa, bông tuyết và các đa giác đều có cả trục đối xứng lẫn đối xứng quay. Đó có phải là tình cờ không? Hãy nhìn một hình chữ nhật. Nó có hai trục đối xứng, vuông góc với nhau. Nó cũng có đối xứng quay với nửa vòng. Các chữ H và X cũng vậy: hai trục vuông góc với nhau, và một phép quay nửa vòng.

::: proposition prop:symm-two-lines (Hai trục tạo ra một phép quay nửa vòng)
Nếu một hình có hai trục đối xứng vuông góc với nhau, thì nó có đối xứng quay. Một phép quay nửa vòng quanh giao điểm của hai trục đặt hình lên chính nó.
:::

::: proof (Vì sao điều này đúng)
Đặt hình lên giấy kẻ ô vuông, với một trục đối xứng thẳng đứng và trục kia nằm ngang. Lấy một điểm bất kỳ của hình, chẳng hạn cách giao điểm 3 ô về bên phải và 2 ô lên trên. Gấp theo trục thẳng đứng: điểm đó đi tới chỗ 3 ô về bên trái và 2 ô lên trên. Nó vẫn là một điểm của hình. Bây giờ gấp theo trục nằm ngang: nó đi tới chỗ 3 ô về bên trái và 2 ô xuống dưới. Đây chính là chỗ mà phép quay nửa vòng quanh giao điểm đưa điểm ban đầu tới. Điều tương tự xảy ra với mọi điểm của hình. Cả hai nếp gấp đều đặt hình lên chính nó, nên phép quay nửa vòng cũng đặt hình lên chính nó.
:::

Điều ngược lại thì không đúng. Một hình có thể có phép quay nửa vòng mà không có trục đối xứng nào. Các chữ S, N và Z, hình bình hành và cái chong chóng là những ví dụ.

## Hoa văn do con người làm ra

Con người dùng tính đối xứng để làm ra những đồ vật trông cân đối. Bánh xe ô tô thường có 5 nan hoa, với đối xứng quay bậc 5. Một ô cửa sổ trong nhà thờ có thể có 8 hoặc 12 phần xếp quanh một tâm. Gạch lát nền, thảm và huy hiệu của các câu lạc bộ thể thao thường có trục đối xứng. Có những hoa văn chỉ có đối xứng quay, nên trông như đang xoay tròn. Nhiều biểu tượng có ba nhánh đuổi nhau là như vậy.

::: example ex:symm-design (Làm một hoa văn)
Kim muốn có một huy hiệu có đối xứng quay bậc 4 và không có trục đối xứng nào. Bạn ấy vẽ một hình cái móc gần tâm của một tờ giấy can. Bạn ấy xoay tờ giấy can một phần tư vòng quanh tâm và vẽ cái móc một lần nữa. Bạn ấy làm như vậy thêm hai lần. Bốn cái móc tạo thành huy hiệu của bạn ấy. Huy hiệu không có trục đối xứng nào, vì bản thân cái móc không đối xứng và các cái móc đều quay theo cùng một chiều.
:::

::: check chk:symm-world
1. Hãy nhìn một bánh xe ô tô hoặc bánh xe đạp. Nó có bao nhiêu nan hoa? Bậc đối xứng quay của nó là bao nhiêu?
2. Một bông hoa có 6 cánh giống hệt nhau. Nó có bao nhiêu trục đối xứng? Góc quay nhỏ nhất của nó là bao nhiêu?
3. Một hình có một trục đối xứng nằm ngang và một trục đối xứng thẳng đứng. Hãy vẽ một ví dụ. Phép quay nửa vòng nào đặt nó lên chính nó?
:::
