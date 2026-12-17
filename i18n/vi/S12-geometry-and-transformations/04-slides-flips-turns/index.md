---
title: Trượt, lật và quay
source: content/S12-geometry-and-transformations/04-slides-flips-turns/index.md
source_hash: "61e6ccec"
translator: agent
reviewed_by: ""
---

Một người thợ in làm đường viền cho một tấm vải bằng một con dấu. Con dấu in ra một lá cờ nhỏ. Sau mỗi lần in, người thợ dời con dấu đi và in lại, và đường viền của @fig:mov-opening dài dần ra. Người thợ có thể trượt con dấu dọc theo tấm vải, lật nó lại, hoặc xoay nó tròn trên tấm vải. Phép biến đổi nào tạo ra mỗi bản in mới từ bản in trước nó? Và vì sao mọi bản in đều có cùng các độ dài và cùng các góc như con dấu?

::: figure fig:mov-opening {fig=s12-mov-opening width=0.8}
Một đường viền được in bằng một con dấu. Mỗi bản in có được từ bản in trước nó bằng một lần dời con dấu. Bản in 3 chỉ về phía ngược lại, và bản in 4 treo lộn ngược.
:::

Bản in 2 trông giống bản in 1 ở một chỗ mới: con dấu đã trượt sang phải. Bản in 3 chỉ sang trái. Không phép trượt nào và không phép quay nào trên tấm vải làm được điều đó, vì người thợ đã phải lật con dấu lại. Bản in 4 treo lộn ngược, và nó có được từ bản in 3 bằng một phép quay nửa vòng. Trong chương này, bạn học cách mô tả chính xác những phép biến đổi này, bằng lời, bằng hình vẽ và bằng tọa độ. Sau đó bạn tìm xem mỗi phép biến đổi giữ lại những gì.

::: note {for=teachers}
Chương này biến các phép gấp và phép quay của S7, Chương 4 thành các phép biến đổi của cả mặt phẳng. Một phép biến đổi đưa mỗi điểm $P$ tới một điểm $P'$, và chương này xét ba loại: phép trượt, phép lật và phép quay. Chương này thừa nhận một sự kiện mà không chứng minh: các phép biến đổi này giữ nguyên độ dài và góc, như một tờ giấy can. Từ đó chương chứng minh rằng một phép biến đổi như vậy biến một đường thẳng thành một đường thẳng và biến các đường thẳng song song thành các đường thẳng song song, và rằng hai phép lật tạo thành một phép trượt hoặc một phép quay. Các quy tắc tọa độ nối các phép biến đổi với các ảnh đối xứng của S10, Chương 11. Có ba lỗi thường gặp. Lỗi thứ nhất là quay sai chiều, nên một phép quay một phần tư vòng cho $(y, -x)$ thay vì $(-y, x)$. Lỗi thứ hai là tìm ảnh qua một gương nghiêng bằng cách đi thẳng ngang qua, chứ không đi vuông góc với gương. Lỗi thứ ba là đọc phép trượt theo $(3, -2)$ thành đi xuống 3. Chương 5 định nghĩa các hình bằng nhau bằng những phép biến đổi này, và Chương 6 thêm phép phóng to từ một điểm.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm ảnh của một điểm và của một hình qua một phép trượt, một phép lật và một phép quay, trên giấy và bằng tọa độ;
- dùng các quy tắc $(x, y) \mapsto (x + a, y + b)$, $(x, y) \mapsto (x, -y)$, $(x, y) \mapsto (-x, y)$, $(x, y) \mapsto (y, x)$, $(x, y) \mapsto (-x, -y)$ và $(x, y) \mapsto (-y, x)$;
- tìm trục của một phép lật và tâm của một phép quay từ một điểm và ảnh của nó;
- giải thích vì sao một phép dời hình biến một đường thẳng thành một đường thẳng và biến các đường thẳng song song thành các đường thẳng song song;
- phân biệt một phép lật với một phép quay qua chiều quay, và thay hai phép lật bằng một phép trượt hoặc một phép quay.

## Những gì bạn cần

Bạn cần [[line-of-symmetry|trục đối xứng]] và [[turn-symmetry|đối xứng quay]] từ S7, Chương 4, nơi một phép gấp biến một điểm $A$ thành ảnh $A'$ của nó. Bạn cần [[degree|số đo độ]] của [[full-turn|một vòng]], chiều [[anticlockwise|ngược chiều kim đồng hồ]], và các đường thẳng [[perpendicular|vuông góc]] từ S7, Chương 1. Từ S10, Chương 11, bạn cần [[coordinate-plane|mặt phẳng tọa độ]], [[coordinates|tọa độ]] của một điểm, và các ảnh đối xứng của một điểm qua các trục. Từ Chương 3, bạn cần [[perpendicular-bisector|đường trung trực]] của một đoạn thẳng: đường thẳng đi qua [[midpoint|trung điểm]] của nó và vuông góc với nó.
