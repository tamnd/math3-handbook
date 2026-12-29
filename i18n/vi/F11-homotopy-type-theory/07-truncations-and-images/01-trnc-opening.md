---
title: "Có một chiếc, nhưng là chiếc nào?"
source: content/F11-homotopy-type-theory/07-truncations-and-images/01-trnc-opening.md
source_hash: "c92853e5"
translator: agent
reviewed_by: ""
---

Một ngăn kéo đựng mấy chiếc tất. Một số câu hỏi về ngăn kéo có câu trả lời không phụ thuộc vào việc bạn lấy ra chiếc tất nào. “Ngăn kéo có rỗng không?” là một câu như thế. “Trong ngăn kéo có bao nhiêu màu?” là một câu khác. Những câu hỏi khác thì phụ thuộc vào chiếc tất: “Chiếc tất này có màu đỏ không?” có một câu trả lời với một chiếc tất đỏ và một câu trả lời khác với một chiếc tất xanh. Trước khi đọc tiếp, hãy liệt kê năm câu hỏi thuộc mỗi loại.

Lý thuyết kiểu cũng có sự phân chia đó. Cho $A$ là một kiểu, chẳng hạn kiểu của các chiếc tất. Một chứng minh của $A$ là một phần tử của $A$, nên nó nêu tên một chiếc tất. Nhiều khi ta muốn ít hơn: ta muốn nói rằng $A$ có một phần tử mà không nêu tên phần tử nào. Khi đó chứng minh không được mang theo sự lựa chọn. Để làm việc này, chương thêm một kiểu $\lVert A \rVert$, phép chặt cụt mệnh đề của $A$. Nó có một điểm cho mỗi phần tử của $A$, và hai điểm bất kỳ của nó bằng nhau. Vậy nó là một mệnh đề theo nghĩa của Chương 5, và nó chỉ nhớ rằng $A$ có phần tử hay không.

Một ánh xạ đi ra từ $\lVert A \rVert$ trả lời một câu hỏi về ngăn kéo. Nó phải cho cùng một câu trả lời với mọi chiếc tất, vì mọi điểm của $\lVert A \rVert$ đều bằng nhau. Vì lý do này, quy tắc của $\lVert A \rVert$ chỉ dựng các ánh xạ đi vào các mệnh đề. Một ánh xạ đi vào một kiểu khác đòi hỏi nhiều công sức hơn, và @sec:trnc-known cho biết khi nào có một ánh xạ như thế. “Có một chiếc tất không?” là một mệnh đề. “Chiếc tất nào?” thì không, và $\lVert A \rVert$ không trả lời câu hỏi đó.

Ý tưởng này dùng được ở mỗi bậc. Phép $0$-chặt cụt $\lVert A \rVert_0$ giữ các phần tử của $A$ nhưng biến $A$ thành một tập hợp. Giả sử trong $A$ có hai đường nối hai chiếc tất của một đôi. Trong $\lVert A \rVert_0$, hai chiếc tất vẫn bằng nhau, nhưng hai đường trở thành một. Trong ngăn kéo của @fig:trnc-drawer, các chiếc tất tạo thành ba đôi, mỗi màu một đôi. Khi đó $\lVert A \rVert_0$ có ba điểm, mỗi đôi một điểm, và $\lVert A \rVert$ có một điểm. Nói chung, phép $n$-chặt cụt $\lVert A \rVert_n$ giữ mọi đường tới độ cao $n$ và quên phần còn lại.

::: figure fig:trnc-drawer {fig=f11-trnc-drawer width=0.85}
Ba bậc chặt cụt của một kiểu. Ở giữa là một kiểu $A$ gồm sáu chiếc tất thành ba đôi. Hai chiếc tất của một đôi được nối bởi hai đường khác nhau. Ở bên trái, $\lVert A \rVert_0$ có một điểm cho mỗi đôi, và hai đường không còn nữa. Ở bên phải, $\lVert A \rVert_{-1}$ có một điểm. Mỗi mũi tên đưa một chiếc tất $a$ tới $\lvert a \rvert_0$ hoặc $\lvert a \rvert_{-1}$.
:::

Từ các phép chặt cụt suy ra ba điều, và chúng chiếm phần còn lại của chương.

1. Logic. “Có một $x$ với $P(x)$” có thể chỉ một cặp $(x, u)$, hoặc chỉ phép chặt cụt của kiểu các cặp như thế. Hai cách hiểu khác nhau, và từ @sec:trnc-propositional trở đi, mỗi lần ta đều nói rõ ta muốn chỉ cách nào.
2. Tính liên thông. Một kiểu là $n$-liên thông nếu phép $n$-chặt cụt của nó co rút được. Một ánh xạ là $n$-liên thông nếu các thớ của nó là như thế. Các ánh xạ này, cùng với các ánh xạ $n$-chặt cụt của Chương 5, phân tích mỗi ánh xạ theo đúng một cách.
3. Thương. Thương tập hợp của một kiểu theo một quan hệ là phép $0$-chặt cụt của một bộ đối cân bằng ở Chương 6. Các kiểu đường của nó chính là quan hệ đó, nếu quan hệ là một quan hệ tương đương có giá trị là các mệnh đề.

Thứ tự của chương như sau. @sec:trnc-propositional bàn về $\lVert A \rVert$ và logic, còn @sec:trnc-n bàn về $\lVert A \rVert_n$ tổng quát. @sec:trnc-paths tính các kiểu đường của $\lVert A \rVert_n$. @sec:trnc-connected định nghĩa các kiểu và các ánh xạ liên thông, và @sec:trnc-images dựng phép phân tích. @sec:trnc-quotients dựng các thương tập hợp. @sec:trnc-connectivity tính độ liên thông của các phép nối và các mặt cầu, và @sec:trnc-known phát biểu những gì đã biết ngoài phạm vi chương này.

::: check chk:trnc-opening

1. “Có bao nhiêu chiếc tất trong ngăn kéo?” có phải là một câu hỏi mà câu trả lời không phụ thuộc vào việc chọn chiếc tất nào không? Nó có phải là một câu hỏi về $\lVert A \rVert$ không?
2. Trong @fig:trnc-drawer, vì sao $\lVert A \rVert_0$ có ba điểm chứ không phải sáu?
3. Cho $A$ là ngăn kéo rỗng. $\lVert A \rVert_0$ và $\lVert A \rVert$ có bao nhiêu điểm?
:::
