---
title: Vì sao cần kiểu
source: content/F7-type-theory/02-simple-types/01-stlc-why.md
source_hash: "8542db5e"
translator: agent
reviewed_by: ""
---

Mục này nói điều gì hỏng trong phép tính không định kiểu khi nó được đọc như một logic, và một kiểu trên mỗi hạng thức ngăn điều đó thế nào. Nó kết thúc với bộ kiểm tra kiểu của F4, được đọc thành ba quy tắc.

## Tự áp dụng

Trong Chương 1 mọi hạng thức đều có thể được áp dụng cho mọi hạng thức. Một hạng thức có thể được áp dụng cho chính nó, như trong $\lambda x.x x$, và điều này cho hạng thức $\Omega = (\lambda x.x x)(\lambda x.x x)$, hạng thức rút gọn về chính nó trong một bước và vì thế không có dạng chuẩn tắc (@prop:ulc-omega). Nó cũng cho tổ hợp tử điểm bất động $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$, với $Y F =_\beta F(Y F)$ cho mọi hạng thức $F$. Mục Liên kết ở cuối Chương 1 đã dùng $Y$ để định nghĩa các hàm bằng đệ quy, và vì thế phép tính không định kiểu tính được mọi hàm tính được. Cái giá là một số hạng thức không có dạng chuẩn tắc, và không thuật toán nào quyết định đó là những hạng thức nào.

Với một logic, cái giá còn cao hơn. Church đã dựng hệ thống năm 1932 của ông trên phép tính λ [@church1932]: một công thức là một hạng thức, và phép chuyển đổi các hạng thức là một trong các quy tắc chứng minh. Với $Y$, mọi hạng thức $F$ có một điểm bất động $X = Y F$ với $X =_\beta F X$. Lấy $F$ là hạng thức cho phép phủ định. Khi đó $X$ là một công thức chuyển đổi được thành phủ định của chính nó, như câu “câu này sai”. Với các quy tắc thông thường cho phép phủ định, điều này cho một mâu thuẫn. Church đã hạn chế các quy tắc cho phép phủ định để thoát khỏi lập luận này, nhưng Kleene và Rosser đã suy ra một mâu thuẫn từ hệ của ông năm 1935 bằng một lập luận dài hơn [@kleenerosser1935]. Curry tìm ra một lập luận ngắn hơn năm 1942 không cần phép phủ định [@curry1942]. Với $F = \lambda x.(x \to A)$ cho một công thức $A$ bất kỳ, điểm bất động $X$ chuyển đổi được thành $X \to A$, và khi đó chỉ riêng các quy tắc của phép kéo theo đã cho một chứng minh của $A$. Trong mỗi lập luận này một hạng thức được áp dụng cho chính nó, qua $Y$.

## Cách chữa

Câu trả lời năm 1940 của Church là lý thuyết kiểu đơn giản của ông [@church1940]. Mỗi hạng thức nhận một kiểu, và một hạng thức $M$ kiểu $A \to B$ chỉ có thể được áp dụng cho một hạng thức $N$ kiểu $A$; khi đó $M N$ có kiểu $B$. Hạng thức $x x$ khi đó không được phép. Nếu $x$ có một kiểu $A$, thì $x$ thứ nhất phải có một kiểu dạng $A' \to B$ với $x$ thứ hai có kiểu $A'$, nên $A = A' \to B$ và $A' = A$, và khi đó $A = A \to B$. Một kiểu là một cây hữu hạn, và cây $A \to B$ có cây $A$ là một phần thực sự, nên chúng không bao giờ bằng nhau. Vậy $\lambda x.x x$, $\Omega$ và $Y$ không có kiểu, và các chứng minh của các nghịch lý ở trên không thể viết ra được.

Phép tính mất khả năng tính mọi hàm tính được, và đổi lại nó được một định lý: mọi phép rút gọn của một hạng thức có kiểu đều dừng. Đây là định lý chuẩn hóa mạnh của @sec:stlc-tait, và nó là lý do các phép tính có kiểu có thể dùng làm logic. Chương 3 đọc một hạng thức có kiểu như một chứng minh, và một phép rút gọn như việc loại bỏ một đường vòng khỏi chứng minh. Khi đó tính chuẩn hóa nói rằng mọi chứng minh đều có thể được đưa về một dạng trực tiếp, và một công thức sai không có chứng minh trực tiếp.

Curry, người làm việc với các tổ hợp tử, đã gán kiểu cho các tổ hợp tử của ông năm 1934 [@curry1934]. Các kiểu của ông được gán cho các hạng thức không định kiểu, và một hạng thức có thể có nhiều kiểu: hàm đồng nhất $\lambda x.x$ có kiểu $A \to A$ cho mọi kiểu $A$. Church viết kiểu của mỗi biến ràng buộc vào trong hạng thức, như trong $\lambda x{:}A.x$, và vì thế mỗi hạng thức của ông có nhiều nhất một kiểu. Hai phong cách là hai nửa của @sec:stlc-rules.

## Kiểm tra kiểu như các quy tắc

@alg:typ-type-check của F4 tìm kiểu của một hạng thức của Lean, viết bằng `fun (x : A) => b` và bằng phép áp dụng, trong một ngữ cảnh cho các kiểu của các biến tự do. Nó có ba trường hợp. Một biến lấy kiểu của nó từ ngữ cảnh. Hạng thức `fun (x : A) => b` có kiểu $A \to B$ nếu $b$ có kiểu $B$ khi $x : A$ được thêm vào ngữ cảnh. Một phép áp dụng $f\,u$ có kiểu $B$ nếu $f$ có kiểu $A \to B$ và $u$ có kiểu $A$. Mỗi trường hợp nói khi nào một phát biểu “hạng thức có kiểu này trong ngữ cảnh này” suy ra từ các phát biểu về các phần của hạng thức. Viết thành các quy tắc suy luận, với các phát biểu ở trên vạch và kết luận ở dưới vạch, ba trường hợp là một hệ suy diễn tự nhiên nhỏ, thuộc loại mà F2 dùng cho các công thức. Các phép suy dẫn của nó là các cây, như @fig:stlc-opening cho thấy, và các định lý của nó được chứng minh bằng quy nạp trên các cây này. @sec:stlc-rules viết ra các quy tắc.
