---
title: "Đi hai lượt quanh một lỗ"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/01-pths-opening.md
source_hash: "888d808f"
translator: agent
reviewed_by: ""
---

Lấy mặt phẳng bỏ đi gốc tọa độ, và cố định một điểm $a$ trên đường tròn đơn vị. Một vòng tại $a$ đi một lượt quanh lỗ không thể co về $a$ bên trong không gian này. Một vòng đi hai lượt quanh lỗ cũng không thể co về $a$, và nó cũng khác vòng thứ nhất. Một vòng đi một lượt quanh lỗ rồi đi ngược trở lại thì co được về $a$. Trong một không gian, một đường là một ánh xạ liên tục từ một đoạn thẳng, và một phép biến dạng các đường giữ cố định hai đầu mút là một đồng luân. Các vòng tại $a$, xét sai khác đồng luân, tạo thành một nhóm, đó là [[fundamental-group]] của G5 (@def:fgrp-fundamental-group), và ở đây nó là $\mathbb{Z}$. Hãy lấy bút chì và vẽ hai đường từ $x$ tới $y$. Ta nên hiểu một đẳng thức giữa hai đường đó là gì?

Lý thuyết kiểu đồng luân đọc một kiểu như một không gian như thế. Một phần tử $p : x = y$ là một đường từ $x$ tới $y$. Với hai đường $p$ và $q$ từ $x$ tới $y$, một phần tử của kiểu $p = q$ là một phép biến dạng từ $p$ thành $q$. Ta gọi nó là một 2-đường. Cũng có các 3-đường giữa các 2-đường, và cứ thế tiếp tục, không có tầng cao nhất. Lý thuyết kiểu không biết gì về đoạn thẳng hay tính liên tục. Nó có các quy tắc của kiểu đồng nhất, còn hình ảnh về một không gian gợi cho ta biết các quy tắc đó có thể chứng minh được gì.

Nửa bên trái của @fig:pths-square vẽ vòng đi hai lượt quanh lỗ và vòng đứng yên. Trong một kiểu, vòng đứng yên là $\mathrm{refl}_a$. Vòng đi hai lượt là hợp thành của một vòng với chính nó, mà chương này viết là $\ell \bullet \ell$. Chương 8 chứng minh rằng đường tròn có một vòng $\ell$ với $\ell \bullet \ell \ne \mathrm{refl}$. Chương này chưa có kiểu nào như vậy. Nó đưa ra các phép toán và các luật mà mọi kiểu đều có.

Hãy vẽ một hình vuông gồm bốn đường và tô bóng phần bên trong. Nửa bên phải của @fig:pths-square vẽ một hình vuông. Bốn cạnh của nó là các đường $p : a = b$, $q : b = d$, $r : a = c$ và $s : c = d$. Có hai lối đi từ $a$ tới $d$ dọc theo các cạnh, và một phép lấp hình vuông là một 2-đường $\alpha$ từ lối thứ nhất tới lối thứ hai. Trong chương này, các hình vuông dạng đó xuất hiện như các hình vuông tự nhiên của đồng luân, như các đường nằm trên một đường trong một họ các đường, và như các bước của lập luận Eckmann-Hilton.

Trong lý thuyết kiểu, một chứng minh của $x = y$ là một phần tử của một kiểu, và hai chứng minh như thế có thể khác nhau. Vì vậy hợp thành của hai đường cần một định nghĩa, và các luật của nó cần chứng minh. Phần lớn các chứng minh này chỉ dùng quy nạp đường một lần: ta chứng minh phát biểu cho $\mathrm{refl}$, và quy tắc của kiểu đồng nhất cho phát biểu đó với mọi đường. Phần việc còn lại là chọn đúng phát biểu, và nhận ra đẳng thức nào đúng theo định nghĩa, đẳng thức nào đúng nhờ một đường.

Các mục đi theo thứ tự sau: phép nối đường và các luật của nó, tác động của các ánh xạ, phép vận chuyển, các đường giữa các cặp, không gian vòng, mã, và các grupoit hữu hạn làm ví dụ.

Không kết quả nào của chương này dùng tính ngoại diên của hàm hay tính đơn trị. Chương 4 thêm hai điều đó, còn Chương 3 nghiên cứu các tương đương, mà ở đây là các ánh xạ khả nghịch hai phía theo nghĩa của @def:idty-equivalence.

::: check chk:pths-opening

1. Trong mặt phẳng bỏ đi gốc tọa độ, những vòng nào tại $a$ sau đây co được về $a$: đi một lượt quanh lỗ, đi hai lượt quanh lỗ, đi một lượt quanh lỗ rồi đi ngược lại một lượt?
2. Trong hình vuông của @fig:pths-square, phép lấp $\alpha$ có kiểu gì?
3. Cho hai đường $p, q : x = y$. Kiểu $p = q$ có luôn có phần tử không?
:::
