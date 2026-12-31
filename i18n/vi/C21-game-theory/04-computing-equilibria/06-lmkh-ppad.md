---
title: "Điểm cuối của đường và lớp PPAD"
source: content/C21-game-theory/04-computing-equilibria/06-lmkh-ppad.md
source_hash: "2d74df66"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:lmkh-lemke-howson và phép đi qua các cửa của @prop:nfix-door-walk có cùng một dạng. Một đồ thị hữu hạn có các bậc nhiều nhất là $2$, một nút đã biết có bậc $1$, và mọi nút bậc $1$ khác là một câu trả lời. Đồ thị quá lớn để viết ra, nhưng các nút kề của một nút thì dễ tính. Mục này biến dạng đó thành một bài toán, và biến bài toán thành một lớp.

## Mô hình

Đầu vào của một bài toán tìm kiếm trong mục này là một cặp mạch Boole $\operatorname{succ}, \operatorname{pred} \colon \{ 0, 1 \}^n \to \{ 0, 1 \}^n$, dựng từ các cổng AND, OR và NOT. Cỡ của đầu vào là số cổng cộng $n$, và một thuật toán là nhanh nếu thời gian của nó bị chặn bởi một đa thức theo cỡ này. Một mạch có số cổng đa thức mô tả một đồ thị trên $2^n$ nút, nên một thuật toán nhanh không thể nhìn vào mọi nút. Một trò chơi hai ma trận không suy biến hợp với mô hình này. Một nút của $G_k$ là một cặp tập nhãn, tức là một xâu $2(m + n)$ bit. Một mạch có cỡ đa thức theo độ dài bit của $A$ và $B$ có thể làm các phép xoay của @sec:lmkh-algorithm trong số học hữu tỉ chính xác.

::: definition def:lmkh-end-of-line (END-OF-LINE) {lean="none: không dự định nối với Lean"}
Một thể hiện của **END-OF-LINE** là một cặp mạch $\operatorname{succ}, \operatorname{pred} \colon \{ 0, 1 \}^n \to \{ 0, 1 \}^n$ với $\operatorname{pred}(0^n) = 0^n \ne \operatorname{succ}(0^n)$. Một lời giải là một xâu $x$ với
$$ \operatorname{pred}(\operatorname{succ}(x)) \ne x \quad \text{or} \quad \operatorname{succ}(\operatorname{pred}(x)) \ne x \ne 0^n . $$
:::

Mạch $\operatorname{succ}$ cho nút kế tiếp của một nút, và $\operatorname{pred}$ cho nút đứng trước nó. Đồ thị của thể hiện có một cạnh từ $x$ đến $y$ khi $\operatorname{succ}(x) = y$ và $\operatorname{pred}(y) = x$, nên hai mạch phải khớp nhau trên một cạnh. Một lời giải loại thứ nhất là điểm cuối của một đường: một nút không có cạnh đi ra. Một lời giải loại thứ hai là một điểm đầu khác $0^n$. Ta viết [[end-of-line-problem]] cho bài toán này.

::: proposition prop:lmkh-end-of-line-total (END-OF-LINE có lời giải) {lean="none: bài tập Lean chứng minh sự kiện chính về các đơn ánh"}
Mọi thể hiện của END-OF-LINE có một lời giải loại thứ nhất. Phép đi $x_0 = 0^n$, $x_{t + 1} = \operatorname{succ}(x_t)$, dừng ở $t$ đầu tiên với $\operatorname{pred}(\operatorname{succ}(x_t)) \ne x_t$, tìm ra một lời giải như vậy sau ít hơn $2^n$ bước.
:::

::: proof
Mỗi nút có nhiều nhất một cạnh đi ra, đến $\operatorname{succ}(x)$. Mỗi nút $y$ có nhiều nhất một cạnh đi vào: nếu $x \to y$ và $x' \to y$, thì $x = \operatorname{pred}(y) = x'$. Không cạnh nào đi vào $0^n$: một cạnh $x \to 0^n$ cần $x = \operatorname{pred}(0^n) = 0^n$, và khi đó $\operatorname{succ}(0^n) = 0^n$, điều mà thể hiện loại trừ.

Khi phép đi còn tiếp tục, $x_t \to x_{t + 1}$ là một cạnh. Giả sử có một nút lặp lại, và cho $t$ là chỉ số nhỏ nhất với $x_t = x_s$ với một $s < t$ nào đó. Khi đó $s \ne 0$, vì không cạnh nào đi vào $0^n$. Vậy $x_{s - 1} \to x_s$ và $x_{t - 1} \to x_t$ là các cạnh đi vào cùng một nút, và $x_{s - 1} = x_{t - 1}$, trái với cách chọn $t$. Vậy các nút của phép đi khác nhau từng đôi một, phép đi có ít hơn $2^n$ bước, và nó dừng tại một $x_t$ với $\operatorname{pred}(\operatorname{succ}(x_t)) \ne x_t$.
:::

Vậy END-OF-LINE là một bài toán tìm kiếm toàn phần: mọi thể hiện có một lời giải, và một lời giải dễ kiểm tra, bằng một lần tính $\operatorname{succ}$ và $\operatorname{pred}$. Các bài toán tìm kiếm có hai tính chất này tạo thành lớp TFNP, mà tập D14 nghiên cứu cùng với các lớp con của nó. Chứng minh cho một thuật toán, nhưng phép đi của nó có thể cần $2^n - 1$ bước. @fig:lmkh-end-of-line cho thấy một thể hiện nhỏ.

::: figure fig:lmkh-end-of-line {fig=c21-lmkh-end-of-line width=0.8}
Đồ thị của một thể hiện của END-OF-LINE với $n = 4$. Mỗi nút có nhiều nhất một cạnh đi vào và một cạnh đi ra. Phép đi từ nguồn $0000$ kết thúc tại một đích. Các đường đi khác có một điểm đầu và một điểm cuối, và mỗi điểm đầu và mỗi điểm cuối là một lời giải. Một vòng tròn đánh dấu mỗi lời giải. Các chu trình và các nút đơn lẻ không chứa lời giải nào.
:::

## Lớp PPAD

::: definition def:lmkh-ppad (PPAD) {lean="none: không dự định nối với Lean"}
Một bài toán tìm kiếm $R$ quy dẫn về một bài toán tìm kiếm $R'$ nếu có hai ánh xạ $f$ và $g$, tính được trong thời gian đa thức, với hai tính chất. Ánh xạ $f$ gửi mỗi thể hiện $I$ của $R$ đến một thể hiện $f(I)$ của $R'$, và $g(I, z)$ là một lời giải của $I$ với mỗi lời giải $z$ của $f(I)$. Lớp **PPAD** là tập các bài toán tìm kiếm quy dẫn về END-OF-LINE. Một bài toán là PPAD-đầy đủ nếu nó thuộc PPAD và END-OF-LINE quy dẫn về nó.
:::

Papadimitriou đã định nghĩa lớp này [@papadimitriou1994a], và tên của nó là viết tắt của "polynomial parity argument with direction", tức là lập luận chẵn lẻ đa thức có hướng [@veghvonstengel2015, Section 1]. Ta viết [[ppad]] cho lớp này. Từ "có hướng" là quan trọng. Trong đồ thị $G_k$ của @thm:lmkh-lemke-howson, một nút biết hai nút kề của nó nhưng không biết nút nào đến tiếp theo. Một phép đi nhớ nó đến từ đâu, nhưng các mạch $\operatorname{succ}$ và $\operatorname{pred}$ chỉ thấy một nút.

Một dấu cho hướng. Xem một cặp $(u, v)$ là một đỉnh của tích $P \times Q \subseteq \mathbb{R}^{m + n}$. Nó nằm trên $m + n$ mặt tối đa, và một cặp đủ nhãn có một mặt tối đa cho mỗi nhãn. Dấu của nó là dấu của định thức của các vectơ pháp tuyến của các mặt tối đa này, viết theo thứ tự của các nhãn của chúng. Một phép xoay đổi dấu của một định thức như vậy, và từ đó @exr:lmkh-index chứng minh rằng hai đầu mút của mỗi đường đi của $G_k$ có dấu ngược nhau. Shapley đã định nghĩa chỉ số của một cân bằng bằng các định thức của các ma trận lợi ích trên các giá, và đã chứng tỏ rằng hai đầu mút của một đường đi có chỉ số ngược nhau. Végh và von Stengel dùng dấu của các pháp tuyến, như ở đây, và chứng minh cùng sự kiện đó [@veghvonstengel2015, Sections 1 and 3]. Với dấu, một mạch có thể tính $\operatorname{succ}$ và $\operatorname{pred}$ trên các nút của $G_1$ sao cho mỗi đường đi hướng từ đầu mút có dấu của $(0, 0)$ đến đầu mút có dấu kia. Cặp $(0, 0)$ được mã hóa là $0^n$, và các xâu không mã hóa nút nào được gán $\operatorname{succ}(x) = \operatorname{pred}(x) = x$. Khi đó mỗi lời giải là một cân bằng, nên bài toán tìm một cân bằng của một trò chơi hai ma trận không suy biến thuộc PPAD. Các dấu cũng làm mạnh thêm @prop:lmkh-odd: số cân bằng có dấu ngược với dấu của $(0, 0)$ nhiều hơn số cân bằng còn lại đúng một.

@exr:lmkh-sperner-eol làm điều tương tự cho các cửa của @lem:nfix-doors trong mặt phẳng, với các ô là các nút và phép đi qua các cửa của @alg:nfix-door-walk là đường đi từ $0^n$. Ở đó, thứ tự của các nhãn $0$ và $1$ trên một cửa cho hướng.

## Tính khó

Phép quy dẫn theo chiều ngược lại khó hơn nhiều, và nó là định lý chính về chủ đề này.

::: theorem thm:lmkh-ppad-complete (Daskalakis, Goldberg và Papadimitriou; Chen, Deng và Teng; chỉ phát biểu) {lean="none: chỉ phát biểu"}
1. Bài toán tìm một cân bằng Nash xấp xỉ của một trò chơi ba người chơi là PPAD-đầy đủ [@daskalakis2009].
2. Bài toán tìm một cân bằng Nash của một trò chơi hai ma trận là PPAD-đầy đủ [@chendengteng2009].
3. Trừ khi PPAD chứa trong P, lớp các bài toán giải được trong thời gian đa thức, không thuật toán nào tìm được một $\varepsilon$-cân bằng của một trò chơi hai ma trận $n \times n$ trong thời gian đa thức theo $n$ và $1/\varepsilon$ [@chendengteng2009].
:::

Ở phần 3, các lợi ích nằm trong $[0, 1]$, và @sec:lmkh-approximate định nghĩa các $\varepsilon$-cân bằng. Một thuật toán như vậy được gọi là một lược đồ xấp xỉ hoàn toàn đa thức.

Định lý không nói rằng các trò chơi hai ma trận cần thời gian mũ. Không ai biết PPAD có chứa trong P hay không. Định lý nói rằng một phương pháp nhanh cho các trò chơi hai ma trận sẽ cho một phương pháp nhanh cho mọi bài toán trong PPAD. Một ví dụ là bài toán tìm một ô đủ nhãn của một phép gán nhãn Sperner cho bởi một mạch. Chưa biết phương pháp nhanh nào cho bất kỳ bài toán PPAD-đầy đủ nào. Vậy định lý là bằng chứng mạnh rằng các đường đi dài của @sec:lmkh-long-paths không phải là một sự tình cờ của thuật toán Lemke-Howson. PPAD liên hệ thế nào với các bài toán NP-khó là một câu hỏi về TFNP, và D14 bàn về câu hỏi đó.

::: check chk:lmkh-ppad
1. Trong một thể hiện của END-OF-LINE, cho $\operatorname{succ}(x) = x$ và $\operatorname{pred}(x) = x$ với mọi $x \ne 0^n$. Các lời giải là gì?
2. Vì sao định nghĩa đòi hỏi $\operatorname{pred}(0^n) = 0^n$?
3. Ánh xạ nào của @def:lmkh-ppad biến một đầu mút của một đường đi Lemke-Howson trở lại thành một cân bằng?
:::
