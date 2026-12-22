---
title: "Số chiều"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/index.md
source_hash: "2e6c0c32"
translator: agent
reviewed_by: ""
---

Trong đại số tuyến tính mỗi phương trình mới bớt đi một chiều hoặc không bớt chiều nào. Hai phương trình tuyến tính trong không gian thường để lại một đường thẳng. Với các đa thức có bậc cao hơn ta chờ đợi điều tương tự. Nhưng hãy nhìn hai phương trình $xz = 0$ và $yz = 0$. Chúng độc lập, vậy mà cả một mặt phẳng vẫn thỏa mãn cả hai (@fig:vdim-opening). Vậy đếm số phương trình là không đủ. Số chiều của một tập nghiệm là gì, và nó có thể cách xa con số ta chờ đợi bao nhiêu?

::: figure fig:vdim-opening {fig=g7-vdim-opening width=0.62}
Các không điểm chung của $xz$ và $yz$ trong không gian: mặt phẳng $z = 0$ và đường thẳng $x = y = 0$. Hai phương trình đã cắt ra một phần có số chiều $2$ và một phần có số chiều $1$.
:::

Chương này gán cho mỗi đa tạp một số chiều. Định nghĩa không dùng tọa độ: nó đếm xem có bao nhiêu tập đóng bất khả quy nằm thực sự bên trong nhau. Định lý làm cho nó tính được nói rằng con số này là một bậc siêu việt, tức là số các hàm độc lập trên đa tạp. Vậy ta có thể tìm số chiều từ trường hàm.

Tiếp theo là hai cách nữa. Một cách đi qua các phương trình. Lấy một phương trình duy nhất không đúng trên toàn bộ một đa tạp bất khả quy. Khi đó mỗi thành phần của tập không điểm của nó có số chiều nhỏ hơn một đơn vị, hoặc hoàn toàn không có không điểm nào. Với $m$ phương trình mỗi thành phần mất nhiều nhất $m$ đơn vị. Cách kia đi qua các ánh xạ. Nếu một ánh xạ trải một đa tạp lên một đa tạp khác thì số chiều của nó bằng số chiều của đáy cộng số chiều của một thớ tổng quát. Với định lý này ta có thể tính số chiều của một tập ma trận mà không giải phương trình nào. Trong Chương 10 nó sẽ cho thấy mọi mặt bậc ba đều chứa một đường thẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm số chiều của một đa tạp từ các xích, từ trường hàm của nó, từ các phương trình của nó và từ một ánh xạ;
- quyết định một cấu xạ có hữu hạn hay không, và chiếu một đa tạp xạ ảnh lên một không gian xạ ảnh bằng một ánh xạ hữu hạn;
- ước lượng số chiều của một giao, và chứng tỏ rằng hai đa tạp xạ ảnh phải gặp nhau;
- dùng định lý về số chiều của thớ, và dùng nó để chứng minh rằng một đa tạp là bất khả quy;
- tìm số chiều của đa tạp các ma trận có hạng nhiều nhất là $r$;
- thay một đa tạp bằng một siêu mặt có cùng trường hàm;
- chứng tỏ rằng đường bậc ba xoắn được cắt ra bởi hai mặt, trong khi iđêan của nó cần ba phần tử sinh;
- đoán một số chiều từ số điểm trên các trường hữu hạn, và nói định lý nào ủng hộ phỏng đoán đó.

## Kiến thức cần có

Từ cuốn sách này bạn cần ba chương đầu.

- Chương 1: các đa tạp bất khả quy và các thành phần, vành tọa độ, tích.
- Chương 2: các đa tạp xạ ảnh, nón afin, Nullstellensatz xạ ảnh, đường bậc ba xoắn.
- Chương 3: các cấu xạ, ảnh đóng của một đa tạp xạ ảnh, trường hàm.

Từ A5 bạn cần [[transcendence-degree|bậc siêu việt]] (Chương 11), và [[separable-extension|mở rộng tách được]] với [[primitive-element-theorem|định lý phần tử nguyên thủy]] (Chương 4). Từ A7 bạn cần [[krull-dimension|chiều Krull]] (Chương 1), [[integral-element|phần tử nguyên]] và [[finite-algebra|đại số hữu hạn]] (Chương 5), [[noether-normalization|chuẩn hóa Noether]] (Chương 6) và [[krull-principal-ideal-theorem|định lý iđêan chính Krull]] (Chương 7).
