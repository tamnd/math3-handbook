---
title: Ma trận
source: content/A1-linear-algebra/03-matrices/index.md
source_hash: "eece7514"
translator: agent
reviewed_by: ""
---

Một trò chơi máy tính vẽ một ngôi nhà trên màn hình. Người chơi xoay ngôi nhà, nghiêng nó và phóng to nó. Mỗi thao tác như vậy đưa mỗi điểm $(x, y)$ của hình vẽ tới một điểm mới, và chương trình phải tính hàng triệu điểm mới trong mỗi giây. Với các thao tác của chương này, các thành phần của điểm mới là tổng các bội của $x$ và $y$. Chẳng hạn, thao tác $(x, y) \mapsto (2x - y, x + y)$ trong @fig:matrices-opening vừa xoay vừa kéo giãn mặt phẳng. Bốn số mô tả trọn vẹn thao tác này, và ta viết chúng thành một bảng: một ma trận.

::: figure fig:matrices-opening {fig=a1-matrices-opening width=0.95}
Một ma trận tác động lên toàn bộ mặt phẳng. (a) Lưới, hình vuông đơn vị và các vectơ $\mathbf{e}_1$, $\mathbf{e}_2$. (b) Sau ánh xạ $(x, y) \mapsto (2x - y, x + y)$: các đường lưới vẫn thẳng, song song và cách đều nhau, còn hình vuông đơn vị biến thành hình bình hành dựng trên $(2, 1)$ và $(-1, 1)$. Hai cột của ma trận chính là hai vectơ này.
:::

Trong Chương 2, ma trận là một cách viết gọn một hệ phương trình. Trong chương này, ma trận là một đối tượng riêng, và nó tác động: nó nhận một vectơ và cho ra một vectơ. Từ đó nảy ra ba câu hỏi. Điều gì xảy ra khi ta thực hiện một thao tác rồi đến thao tác khác? Ta có thể hoàn tác một thao tác không? Ta có thể tách một thao tác khó thành những thao tác dễ không? Câu trả lời lần lượt là tích ma trận, ma trận nghịch đảo và phân tích $A = LU$, tức là phép khử viết dưới dạng một tích. Mục cuối cùng đếm các đường đi trong một mạng bằng các lũy thừa của một ma trận.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một ma trận như một ánh xạ của $\mathbb{R}^n$, tìm và vẽ ma trận của phép quay, phép đối xứng, phép trượt, phép kéo giãn hay phép chiếu của mặt phẳng;
- nhân ma trận theo bốn cách, và giải thích vì sao nói chung $AB$ và $BA$ khác nhau;
- xác định một ma trận vuông có khả nghịch hay không, và tìm nghịch đảo của nó bằng phép khử Gauss-Jordan;
- viết một phép biến đổi hàng dưới dạng một ma trận sơ cấp, và viết một ma trận khả nghịch thành tích các ma trận sơ cấp;
- dùng các quy tắc của phép chuyển vị, và nhân ma trận theo khối;
- phân tích một ma trận thành $A = LU$ hoặc $PA = LU$, và dùng các nhân tử để giải nhiều hệ chỉ với một lần khử;
- đếm số đường đi có độ dài cho trước trong một đồ thị bằng các lũy thừa của ma trận kề của nó.

## Kiến thức cần có

Bạn cần các [[vector|vectơ]] và [[linear-combination|tổ hợp tuyến tính]] của Chương 1, cùng với [[matrix-vector-product|tích ma trận với vectơ]], các [[row-operation|phép biến đổi hàng]] và [[reduced-echelon-form|dạng bậc thang rút gọn]] của Chương 2. Từ tập sách đi kèm về chứng minh, chương này dùng các [[function>|hàm số]], phép hợp và nghịch đảo của chúng, cùng phép chứng minh quy nạp.
