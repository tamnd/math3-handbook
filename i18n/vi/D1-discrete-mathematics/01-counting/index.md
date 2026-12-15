---
title: Các nguyên lý đếm
source: content/D1-discrete-mathematics/01-counting/index.md
source_hash: "c01f49a4"
translator: agent
reviewed_by: ""
---

Bạn có ba chiếc áo và hai chiếc quần. Bạn phối được bao nhiêu bộ đồ? Hãy vẽ các lựa chọn thành một cây, như @fig:product-tree. Bước thứ nhất chọn áo, nên có ba nhánh đi ra từ gốc. Bước thứ hai chọn quần, nên từ mỗi chiếc áo có hai nhánh đi ra. Mỗi bộ đồ là một đường đi từ gốc tới một lá, và các lá chia thành ba nhóm, mỗi nhóm hai lá. Vậy có $3 \cdot 2 = 6$ bộ đồ, và bạn biết điều đó mà không cần liệt kê chúng.

::: figure fig:product-tree {fig=d1-product-tree width=0.8}
Cây các lựa chọn cho một bộ đồ: ba chiếc áo, rồi hai chiếc quần. Mỗi đường đi từ gốc tới một lá là một bộ đồ. Chiếc áo nào cũng có cùng số nhánh, nên sáu lá chia thành ba nhóm bằng nhau.
:::

Chương này biến hình ảnh đó thành những quy tắc mà bạn có thể tin cậy. Việc đếm bắt đầu từ một song ánh: nói một tập có 12 phần tử nghĩa là ghép các phần tử của nó với các số từ 1 đến 12. Từ ý tưởng duy nhất này ta có quy tắc cộng cho các tập không có phần tử chung, và quy tắc nhân cho các lựa chọn được thực hiện lần lượt. Với hai quy tắc đó, bạn đếm các hàm, các tập con và các từ, những đối tượng mà phần còn lại của tập sách sẽ đếm đi đếm lại. Hai mục cuối đưa ra hai phương pháp chứng minh mà bạn sẽ dùng trong mọi chương của phần này. Phương pháp thứ nhất là một song ánh chuyển việc đếm từ một tập khó sang một tập dễ. Phương pháp thứ hai là đếm bằng hai cách: đếm một tập theo hai cách rồi cho hai kết quả bằng nhau. Phép đếm bắt tay ở cuối chương là định lý đầu tiên về đồ thị, đến trước cả Chương 9.

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm một tập bằng một song ánh với $\{1, \dots, n\}$, và tránh lỗi lệch một khi đếm các số liên tiếp;
- chia một phép đếm thành các trường hợp và cộng các trường hợp lại bằng quy tắc cộng;
- đếm các dãy lựa chọn bằng quy tắc nhân, và kiểm tra rằng số lựa chọn ở mỗi bước không phụ thuộc vào các lựa chọn trước đó;
- đếm các hàm giữa hai tập hữu hạn, các tập con của một tập và các từ trên một bảng chữ cái, và liệt kê chúng bằng một chương trình;
- chứng minh hai tập có cùng số phần tử bằng một song ánh, và chứng minh một đẳng thức bằng cách đếm một tập theo hai cách;
- dùng phép đếm bắt tay để quyết định xem một buổi gặp mặt, một mạng lưới hay một khối đa diện với các số đếm cho trước có thể tồn tại hay không.

## Kiến thức cần có

Bạn cần các kiến thức về tập hợp ở F1 Chương 4: hợp, các tập [[disjoint]], [[cartesian-product|tích Descartes]] và [[power-set|tập lũy thừa]]. Từ F1 Chương 5, bạn cần các [[function|hàm]], nhất là các hàm [[bijective]] cùng hàm ngược của chúng, và các [[sequence|dãy]] xem như hàm trên $\{1, \dots, n\}$. Từ F1 Chương 6, bạn cần các [[relation|quan hệ]] xem như tập con của $A \times B$. Bạn cũng cần chứng minh quy nạp theo $n$, được trình bày đầy đủ ở F1 Chương 7. Chương này không dùng đến giải tích.
