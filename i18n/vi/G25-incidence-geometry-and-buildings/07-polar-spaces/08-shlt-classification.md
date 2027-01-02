---
title: "Có những không gian cực nào?"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/08-shlt-classification.md
source_hash: "0e216e78"
translator: agent
reviewed_by: ""
---

Chương 3 kết thúc bằng một câu trả lời đầy đủ cho các không gian xạ ảnh: mỗi không gian xạ ảnh có số chiều ít nhất $3$ là $\mathbf{P}(V)$ với một không gian vectơ $V$ trên một vành chia (@thm:vebl-veblen-young). Với các không gian cực, có một câu trả lời cùng loại khi hạng ít nhất là $3$, do Tits đưa ra. Sách này không chứng minh câu trả lời đó. Mục này phát biểu câu trả lời đó ở dạng mà Cameron đưa ra [@cameronpps, Sections 7.3 and 7.6], và nói những phần nào của câu trả lời đó đã được chương này chứng minh. Như trong Chương 5, một kết quả được đánh dấu là *chỉ phát biểu* đến từ một nguồn mà ta nêu tên và không được chứng minh ở đây. Mọi kết quả khác của chương có chứng minh trong sách này. Không chứng minh nào trong sách này dùng các kết quả chỉ phát biểu của mục này.

## Các không gian cực cổ điển

Cameron gọi một không gian cực là cổ điển nếu không gian cực đó đến từ một không gian vectơ với một dạng [@cameronpps, Section 6.4]. Có ba loại dạng: dạng song tuyến tính thay phiên, dạng Hermite và dạng toàn phương. Cameron gọi các không gian cực tương ứng là symplectic, unita và trực giao, theo tên của các nhóm của các dạng đó. Các điểm và các đường thẳng là các không gian con hoàn toàn kỳ dị có số chiều $1$ và $2$, như trong @thm:shlt-forms. Cameron cho phép các không gian vectơ trên vành chia. Khi đó các dạng là nửa song tuyến đối với một phản tự đẳng cấu $\sigma$ của vành chia, nghĩa là đối với một song ánh bảo toàn phép cộng và đảo ngược thứ tự của phép nhân [@cameronpps, Section 6.1]. Các trường hợp (a), (b) và (c) của @sec:shlt-forms là các không gian cực cổ điển trên các trường, và trên một trường hữu hạn, đó là sáu họ của @sec:shlt-counts.

Còn một loại dạng nữa. Cameron mô tả ngắn gọn một dạng giả toàn phương, và ông gọi mô tả đó là một "định nghĩa" trong dấu ngoặc kép [@cameronpps, Section 7.6]. Giả sử $D$ là một vành chia có đặc số $2$ với một phản tự đẳng cấu $\sigma$ thỏa $\sigma^2 = 1$. Gọi $K_0$ là tập các phần tử $x + \sigma(x)$. Một dạng giả toàn phương nhận giá trị trong nhóm $D / K_0$. Dạng đó là $g(v, v)$ modulo $K_0$ với một dạng $\sigma$-nửa song tuyến $g$, và không gian cực của dạng đó gồm các không gian con mà trên đó dạng này triệt tiêu modulo $K_0$. Nếu $D$ là một trường và $\sigma = 1$, thì $K_0 = 0$, và đây là một dạng toàn phương.

## Định lý của Tits

Cameron làm việc với hai hệ tiên đề. Các tiên đề của Tits nói về các không gian con có mọi số chiều, và Cameron gọi một hình học thỏa các tiên đề này là một không gian cực kiểu T. Các tiên đề của Buekenhout và Shult chỉ nói về các điểm và các đường thẳng, và Cameron phát biểu, và chứng minh một phần, rằng hai hệ tiên đề cho cùng các không gian [@cameronpps, Theorem 7.7]. Như @sec:shlt-axioms giải thích, một không gian cực theo tiên đề có hạng hữu hạn thỏa các tiên đề của Buekenhout và Shult. Vậy khẳng định sau áp dụng được cho không gian cực đó.

::: theorem thm:shlt-tits (Tits, hạng ít nhất bốn) {lean="none: stated, not proved in this book"}
Một không gian cực kiểu T có hạng hữu hạn $n \ge 4$ hoặc là cổ điển, hoặc được xác định bởi một dạng giả toàn phương trên một không gian vectơ trên một vành chia có đặc số $2$.
:::

Kết quả này chỉ được phát biểu ở đây, không chứng minh. Khẳng định này là Định lý 7.13 của [@cameronpps], theo lời của Cameron. Cameron gọi kết quả này là một dạng yếu của sự phân loại của Veldkamp và Tits, và ông không đưa ra chứng minh. Ông viết rằng kết quả của Tits tốt hơn: mọi không gian cực có hạng $n \ge 3$ đều được phân loại. Với hạng $3$, có hai loại mà định lý không bao gồm [@cameronpps, Section 7.6].

1. Không gian các đường thẳng của @prop:shlt-line-space với một vành chia $D$ không giao hoán. @sec:shlt-klein chứng minh rằng không gian các đường thẳng là một không gian cực có hạng $3$. Với một trường, không gian này là mặt bậc hai Klein, một không gian cực cổ điển.
2. Một loại mà Tits dựng từ các nhóm đại số kiểu $E_6$. Cameron nói rằng đây là các không gian cực duy nhất có các mặt phẳng không phải là mặt phẳng Desargues. Các mặt phẳng này thỏa điều kiện Moufang, và tọa độ của các mặt phẳng này là các vành chia thay phiên tổng quát hóa các octonion. Chương 6 nghiên cứu các mặt phẳng như vậy.

Tits cũng chứng minh một kết quả tương tự định lý cơ bản của hình học xạ ảnh của Chương 4. Ta phát biểu kết quả đó với hạng ít nhất $3$.

::: theorem thm:shlt-tits-isomorphism (Các đẳng cấu của các không gian cực cổ điển) {lean="none: stated, not proved in this book"}
Mọi đẳng cấu giữa các không gian cực cổ điển có hạng ít nhất $3$, không thuộc kiểu symplectic hoặc trực giao trong đặc số $2$, được cảm sinh bởi một phép biến đổi nửa tuyến tính của các không gian vectơ nền.
:::

Đây là Định lý 7.14 của [@cameronpps], với hạng ít nhất $3$ thay cho hạng ít nhất $2$ của Cameron. Kết quả này chỉ được phát biểu ở đây, không chứng minh. Cameron không đưa ra chứng minh, và ta không mở các bài giảng của Tits. Vậy cách phát biểu với hạng ít nhất $3$ dựa trên khẳng định của Cameron và trên giới hạn mà đoạn tiếp theo giải thích. Ngoại lệ trong đặc số $2$ là cần thiết. @exr:shlt-perfect cho thấy rằng trên một trường hoàn hảo có đặc số $2$, một không gian cực symplectic và một không gian cực trực giao đẳng cấu với nhau, mặc dù các không gian vectơ của hai không gian cực đó có số chiều khác nhau.

Cameron phát biểu định lý với hạng ít nhất $2$, nhưng lưới của @ex:shlt-grid cho thấy rằng hạng $2$ cần thêm điều kiện. Lấy lưới trên $\mathbb{F}_5$, với sáu hàng và sáu cột. Lưới này là không gian cực của dạng toàn phương $x_1 y_1 + x_2 y_2$ trong đặc số $5$, nên ngoại lệ của định lý không loại trừ lưới này. Mỗi hoán vị của các hàng là một tự đẳng cấu của lưới. Giả sử $g$ đổi chỗ hai hàng và cố định bốn hàng còn lại và mọi cột. Giả sử một ánh xạ nửa tuyến tính cảm sinh $g$. Trường $\mathbb{F}_5$ không có tự đẳng cấu nào khác ánh xạ đồng nhất, nên ánh xạ đó là tuyến tính. Ánh xạ đó biến mỗi cột thành chính cột đó và cố định bốn điểm của cột đó. Một ánh xạ tuyến tính của một không gian có số chiều $2$ cố định ba điểm của đường thẳng xạ ảnh của không gian đó là một bội của ánh xạ đồng nhất. Vậy ánh xạ đó cố định mỗi điểm của cột. Nhưng $g$ đổi chỗ hai điểm của cột nằm trên hai hàng được đổi chỗ, và đây là một mâu thuẫn.

## Những gì chương này đã chứng minh

Chương này đã chứng minh các phần của lý thuyết không cần phân loại.

- Mỗi không gian cực của một dạng trong các trường hợp (a), (b) và (c) với $r \ge 2$ là một không gian cực theo tiên đề (@thm:shlt-forms).
- Trong mỗi không gian cực theo tiên đề, các không gian con kỳ dị là các không gian xạ ảnh (@thm:shlt-singular). Với hạng hữu hạn $n$, mọi không gian con kỳ dị tối đại có số chiều $n - 1$, và có hai không gian con kỳ dị tối đại rời nhau (@thm:shlt-maximal). Phần dư của một điểm là một không gian cực có hạng $n - 1$ (@prop:shlt-residue).
- Trên một trường hữu hạn, số điểm và số không gian con tối đại chỉ phụ thuộc vào $q$, $n$ và $e$ (@thm:shlt-counts).
- Mặt bậc hai hyperbolic có hai họ không gian con tối đại (@thm:shlt-two-families). Với $n = 3$, mặt bậc hai này là không gian các đường thẳng của $\mathbf{P}^3(F)$ (@thm:shlt-klein), và cùng cách dựng đó trên một vành chia cho một không gian cực có hạng $3$ (@prop:shlt-line-space).

Với hạng $n \ge 4$, @thm:shlt-tits, chỉ được phát biểu ở đây và không chứng minh, cho thấy rằng các tiên đề P1, P2 và P3 với hạng hữu hạn không cho gì mới ngoài các dạng và các dạng giả toàn phương. Một hệ quả có chứng minh ngắn ở đây. Giả sử $n \ge 4$. Mỗi mặt phẳng kỳ dị nằm trong một không gian con kỳ dị tối đại có số chiều $n - 1 \ge 3$, và không gian con này là một không gian xạ ảnh theo @thm:shlt-singular. Vậy theo @thm:vebl-desargues, hình Desargues khép kín trong mỗi mặt phẳng kỳ dị. Với hạng $3$, các mặt phẳng kỳ dị là tối đại, và lập luận này không dùng được. Ngoại lệ thứ hai với hạng $3$ cho thấy rằng lập luận này phải thất bại. Ngoại lệ thứ nhất cho thấy rằng các mặt phẳng có thể là các mặt phẳng trên một vành chia không giao hoán, mà không có dạng nào đứng sau các mặt phẳng đó.

## Hạng hai

Cameron viết rằng việc xác định các không gian cực có hạng $2$ là một nhiệm vụ vô vọng [@cameronpps, Section 7.6]. Theo @prop:shlt-rank-two, một không gian cực có hạng $2$ là một tứ giác suy rộng: mỗi điểm không nằm trên một đường thẳng cộng tuyến với đúng một điểm của đường thẳng đó. Cameron nói thêm rằng các tứ giác suy rộng thỏa điều kiện Moufang đã được xác định, bởi Fong và Seitz trong trường hợp hữu hạn và bởi Tits và Weiss trong trường hợp tổng quát. Tính đến ngày 2027-01-01, ta không mở nguồn nào đưa ra một danh sách mọi tứ giác suy rộng hữu hạn, và các lời của Cameron ở trên là hiện trạng hiểu biết mà sách này báo cáo. Chương 8 bắt đầu nghiên cứu các tứ giác suy rộng và các đa giác suy rộng khác.

::: check chk:shlt-classification
1. Họ nào trong sáu họ hữu hạn của @sec:shlt-counts là symplectic, họ nào là unita, và họ nào là trực giao?
2. Vì sao @thm:shlt-tits không áp dụng cho lưới của @sec:shlt-opening?
3. Trên một trường $D$ với $\sigma = 1$ và đặc số $2$, tập $K_0$ là gì?
:::
