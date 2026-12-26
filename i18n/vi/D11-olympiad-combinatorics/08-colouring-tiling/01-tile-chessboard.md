---
title: "Cách tô màu bàn cờ vua"
source: content/D11-olympiad-combinatorics/08-colouring-tiling/01-tile-chessboard.md
source_hash: "ad56346b"
translator: agent
reviewed_by: ""
---

Một bảng trong chương này được vẽ trên giấy kẻ ô. Các ô vuông của giấy là các ô, và ô $(x, y)$ là hình vuông đơn vị có góc dưới bên trái tại điểm $(x, y)$, với $x$ và $y$ nguyên. Vậy $x$ đếm các cột từ trái sang và $y$ đếm các hàng từ dưới lên, cả hai bắt đầu từ 0. Bảng $m \times n$ có $m$ hàng và $n$ cột: đó là tập các ô $(x, y)$ với $0 \le x < n$ và $0 \le y < m$.

## Bảng và cách lát

::: definition def:tile-tiling (Cách lát)
Một bảng là một tập hữu hạn các ô. Một hình là một tập hữu hạn các ô, và một mảnh lát của một hình là một bản sao của nó được dời đến chỗ khác, và được xoay hoặc lật nếu bài toán cho phép. Một **cách lát** một bảng $B$ bằng một tập các hình là một tập các mảnh lát của các hình này là tập con của $B$, đôi một rời nhau, và cùng nhau phủ $B$.
:::

::: lean def:tile-tiling
:::

Vậy các mảnh lát của một cách lát tạo thành một [[partition|phân hoạch]] của bảng. Một quân domino là một hình gồm hai ô có chung một cạnh, và một cách lát bằng domino là một cách lát bằng các quân domino, theo cả hai hướng. Đồ thị lưới của một bảng $B$ có các ô của $B$ làm đỉnh và một cạnh giữa hai ô có chung một cạnh. Một cách lát $B$ bằng domino chính là một [[perfect-matching|cặp ghép hoàn hảo]] của đồ thị này. Mỗi quân domino là một cạnh của cặp ghép.

Tô ô $(x, y)$ màu tối khi $x + y$ chẵn và màu sáng khi $x + y$ lẻ. Đây là cách tô màu bàn cờ vua, và góc $(0, 0)$ có màu tối. Hai ô có chung một cạnh khác nhau 1 ở một tọa độ, nên chúng có màu khác nhau. Theo ngôn ngữ đồ thị, các màu chia đồ thị lưới thành hai phần, và đồ thị là [[bipartite-graph|hai phía]].

::: proposition prop:tile-balance (Domino cân bằng các màu)
Nếu một bảng lát được bằng domino, thì nó có số ô tối bằng số ô sáng.
:::

::: proof
Mỗi quân domino phủ hai ô có chung một cạnh, một tối và một sáng. Một cách lát bằng $t$ quân domino phủ $t$ ô tối và $t$ ô sáng, và đó là tất cả các ô của bảng.
:::

::: lean prop:tile-balance
:::

::: example ex:tile-mutilated (Bàn cờ bị cắt góc)
Bỏ các ô $(0, 0)$ và $(7, 7)$ khỏi bảng $8 \times 8$, như trong @fig:tile-opening. Cả hai có tổng tọa độ chẵn, nên cả hai đều tối. Bảng có 32 ô mỗi màu, nên còn lại 30 ô tối và 32 ô sáng. Theo @prop:tile-balance, không có cách lát bằng domino nào.
:::

Chứng minh này là mẫu của một **lập luận tô màu**. Tô màu các ô của bảng. Tìm một đại lượng mà mỗi mảnh lát đóng góp theo một cách cố định, ở đây là số ô tối trừ số ô sáng, bằng 0 với mỗi quân domino. Cộng trên các mảnh lát để tìm giá trị mà đại lượng phải có trên một bảng đã được lát. Nếu bảng có giá trị khác, nó không lát được. Đại lượng này là một bất biến theo nghĩa của Chương 2: đặt thêm một mảnh lát không làm thay đổi hiệu giữa phần đã được phủ và phần một cách lát cần đến.

Một lập luận tô màu chứng minh rằng một cách lát không tồn tại. Nó không thể chứng minh rằng một cách lát tồn tại. Bảng gồm sáu ô $(0, 1)$, $(1, 0)$, $(1, 1)$, $(2, 1)$, $(2, 2)$, $(3, 1)$ có ba ô tối và ba ô sáng, nhưng không có cách lát bằng domino nào. Ô $(1, 0)$ chỉ có một láng giềng, $(1, 1)$, nên một cách lát phải chứa quân domino trên hai ô này. Khi đó ô $(0, 1)$ không còn láng giềng trống nào. Khi điều kiện tô màu được thỏa, câu hỏi vẫn còn mở, và một phép xây dựng hay một lập luận khác phải quyết định nó.

## Định lý Gomory

Với bàn cờ vua bớt hai ô, cách tô màu cho toàn bộ câu trả lời. Nếu hai ô cùng màu, @prop:tile-balance ngăn cấm một cách lát. Nếu chúng khác màu, một cách lát luôn tồn tại. R. E. Gomory tìm ra một chứng minh bằng một đường đi khép kín, được R. Honsberger công bố năm 1973 [@honsberger1973].

::: theorem thm:tile-gomory (Gomory)
Bỏ một ô tối và một ô sáng khỏi bảng $8 \times 8$. 62 ô còn lại lát được bằng domino.
:::

::: proof
Đi qua bảng như ở bên trái của @fig:tile-gomory. Bắt đầu tại $(0, 0)$ và đi sang phải dọc hàng dưới cùng đến $(7, 0)$. Rồi đi qua lại qua các cột 1 đến 7: sang trái dọc hàng 1, sang phải dọc hàng 2, và cứ thế lên đến hàng 7, kết thúc tại $(1, 7)$. Rồi đi xuống cột 0 từ $(0, 7)$ đến $(0, 1)$, và bước trở lại $(0, 0)$. Đường đi khép kín $c_0, c_1, \dots, c_{63}$ này thăm mỗi ô trong 64 ô một lần, và hai ô kề nhau bất kỳ trên đường đi, kể cả $c_{63}$ và $c_0$, có chung một cạnh. Theo thuật ngữ của D1 Chương 10, nó là một [[hamiltonian-cycle|chu trình Hamilton]] của đồ thị lưới.

Các ô kề nhau trên đường đi có màu khác nhau, nên các màu xen kẽ dọc theo nó. Gọi các ô bị bỏ là $c_i$ và $c_j$ với $i < j$. Chúng khác màu, nên $j - i$ lẻ. Đường đi rơi thành hai mảnh: $c_{i+1}, \dots, c_{j-1}$, với $j - i - 1$ ô, và $c_{j+1}, \dots, c_{63}, c_0, \dots, c_{i-1}$, với $64 - (j - i) - 1$ ô. Cả hai số đều chẵn, và một mảnh có thể rỗng. Cắt mỗi mảnh thành các cặp liên tiếp, từ một đầu. Mỗi cặp có chung một cạnh, nên nó là một quân domino, và các quân domino lát bảng bớt $c_i$ và $c_j$, như ở bên phải của @fig:tile-gomory.
:::

::: figure fig:tile-gomory {fig=d11-tile-gomory}
Chứng minh của Gomory. Trái: một đường đi khép kín qua cả 64 ô. Các ô bị bỏ $(2, 1)$ và $(5, 5)$, khác màu, cắt nó thành một mảnh nét liền và một mảnh nét đứt, mỗi mảnh có một số chẵn ô. Phải: 31 quân domino cắt ra từ hai mảnh.
:::

Chứng minh dùng hai sự kiện về bảng: đồ thị lưới có một đường đi khép kín qua mọi ô, và các màu xen kẽ dọc theo mỗi đường đi. Sự kiện thứ nhất đúng với mỗi bảng $m \times n$ với $m$ chẵn và $n \ge 2$, nên định lý Gomory cũng đúng với các bảng này (@exr:tile-gomory-general). Với một bảng có số ô lẻ, không có đường đi khép kín nào qua mọi ô, vì các màu xen kẽ quanh nó.

::: check chk:tile-chessboard
1. Bảng $8 \times 8$ bớt các ô $(0, 0)$ và $(0, 7)$ có lát được bằng domino không? Còn bớt $(0, 0)$ và $(2, 6)$ thì sao?
2. Trong chứng minh của @thm:tile-gomory, liệt kê $c_0, \dots, c_9$, và tìm $i$ và $j$ cho các ô bị bỏ $(2, 1)$ và $(5, 5)$ của @fig:tile-gomory.
3. Vì sao chứng minh thất bại khi hai ô bị bỏ cùng màu?
:::
