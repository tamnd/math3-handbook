---
title: "Sự tồn tại và tính duy nhất: định lý Picard-Lindelöf"
source: content/N4-ordinary-differential-equations/03-existence-uniqueness/index.md
source_hash: "f521f36f"
translator: agent
reviewed_by: ""
---

Phương trình $y' = y^2$ trông vô hại. Vế phải của nó là một đa thức, xác định và trơn trên toàn mặt phẳng. Thế nhưng nghiệm của nó với $y(0) = 1$ là $1/(1 - t)$, và nghiệm này tiến ra vô cùng tại $t = 1$. Nghiệm với $y(0) = 2$ tiến ra vô cùng tại $t = \tfrac12$, và nghiệm với $y(0) = 4$ tại $t = \tfrac14$. @fig:exu-opening vẽ ba nghiệm này. Một phương trình trơn có thể có những nghiệm chỉ sống trong một thời gian hữu hạn, và thời gian đó phụ thuộc vào giá trị ban đầu.

::: figure fig:exu-opening {fig=n4-exu-opening width=0.75}
Các nghiệm $y = c/(1 - ct)$ của $y' = y^2$ với $y(0) = c$ cho $c = 1, 2, 4$, và các tiệm cận đứng $t = 1$, $\tfrac12$ và $\tfrac14$ của chúng (nét đứt). Mỗi nghiệm tồn tại trên $(-\infty, 1/c)$ và tiến ra vô cùng khi $t \to 1/c$. Về bên trái, cả ba đều dần về $0$.
:::

N1 và N3 đã chứng minh rằng một bài toán giá trị ban đầu có đúng một nghiệm trên một khoảng ngắn khi vế phải thỏa một điều kiện Lipschitz. Chương này hỏi nghiệm sống được bao lâu. Nó dán các nghiệm địa phương thành một nghiệm cực đại, và chứng minh rằng một nghiệm cực đại chỉ kết thúc bằng cách rời khỏi mọi tập compact: nó tiến ra vô cùng hoặc tới biên của miền. Nó chỉ ra điều gì xảy ra khi không có điều kiện Lipschitz, khi đó nghiệm vẫn tồn tại nhưng có thể không duy nhất, và nó chứng minh điều kiện Osgood, một điều kiện sắc hơn cho tính duy nhất.

Với một hệ không phụ thuộc vào thời gian, các nghiệm cực đại xác định một dòng: một họ các ánh xạ di chuyển mỗi điểm dọc theo nghiệm của nó. Dòng, các quỹ đạo và các tập bất biến của nó là ngôn ngữ của các Phần III và IV của tập sách này, về tính ổn định và về mặt phẳng. Chương kết thúc bằng hai công cụ cho quỹ đạo: một phép đổi tốc độ, giữ nguyên các quỹ đạo, và một tích phân đầu, một hàm không đổi trên các quỹ đạo.

## Mục tiêu

Sau chương này bạn có thể:

- viết một hệ $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ trên một tập mở thành một phương trình tích phân, và kiểm tra rằng vế phải của nó Lipschitz địa phương;
- phát biểu và chứng minh định lý Picard và Lindelöf cho các hệ, và chứng minh rằng hai nghiệm trùng nhau tại một thời điểm thì trùng nhau ở mọi nơi cả hai cùng tồn tại;
- chứng minh rằng mỗi bài toán giá trị ban đầu có đúng một nghiệm cực đại, trên một khoảng mở;
- chứng minh rằng một nghiệm cực đại rời khỏi mọi tập compact, và dùng điều này để chỉ ra sự bùng nổ hoặc sự tồn tại toàn cục;
- tìm nhiều nghiệm của một phương trình không Lipschitz, và chứng minh tính duy nhất dưới điều kiện Osgood;
- định nghĩa dòng của một hệ ôtônôm, chứng minh $\varphi_t \circ \varphi_s = \varphi_{t + s}$, và tính ánh xạ thời gian $t$ bằng một chương trình;
- đổi thời gian của một hệ mà không đổi các quỹ đạo của nó, và tìm các quỹ đạo như các tập mức của một tích phân đầu.

## Kiến thức cần có

Từ N1, Chương 17, bạn cần dạng tích phân của một bài toán giá trị ban đầu, điều kiện Lipschitz, định lý Picard và Lindelöf và bất đẳng thức Grönwall (@lem:ode-integral-equation, @def:lipschitz, @thm:picard-lindelof, @thm:gronwall). Từ N2, bạn cần quy tắc dây chuyền, bất đẳng thức giá trị trung bình trên một tập lồi và các đường dòng (@thm:chain-rule-rn, @cor:chain-convex-lipschitz, @def:flow-line). Từ N3, bạn cần các tập compact và các ánh xạ liên tục trên chúng (@thm:cpt-heine-borel, @thm:mcont-extreme-value, @cor:mcont-nearest-point), định lý Picard và Lindelöf bằng ánh xạ co (@thm:cmap-picard-lindelof, @thm:cmap-picard-local) và định lý Peano (@thm:asc-peano). Chương 1 đã cho các phương trình ôtônôm, các hàng rào và ví dụ xuyên suốt $y' = y^2 - t$. Chương 2 đã cho dòng $e^{tA}$ của một hệ tuyến tính.
