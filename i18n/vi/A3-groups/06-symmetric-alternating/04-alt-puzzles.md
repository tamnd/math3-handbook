---
title: Trò chơi đố và tính chẵn lẻ
source: content/A3-groups/06-symmetric-alternating/04-alt-puzzles.md
source_hash: "0bb518de"
translator: agent
reviewed_by: ""
---

Hai trò chơi đố cho thấy dấu hoạt động thế nào. Trong mỗi trò, một tập các nước đi sinh ra một nhóm hoán vị, và câu hỏi những vị trí nào đạt được chính là câu hỏi những hoán vị nào nằm trong nhóm. Dấu cho một chứng minh nhanh rằng một số vị trí không thể đạt được.

## Trò chơi mười lăm ô

Trò chơi mười lăm ô có 15 quân đánh số trong một hộp 4 x 4, với một ô trống. Một nước đi trượt một quân nằm cạnh ô trống vào ô đó. @fig:alt-opening cho thấy hai bàn với ô trống ở góc dưới bên phải. Câu hỏi là các nước đi có thể đạt được những cách sắp xếp quân nào từ bàn theo thứ tự.

Xem ô trống như một quân thứ mười sáu, quân trống. Đánh số các ô từ 1 đến 16 theo từng hàng, và ghi lại một vị trí bằng hoán vị của 16 ô đưa mỗi quân từ ô gốc của nó tới ô hiện tại. Một nước đi đổi chỗ quân trống với một quân kề nó, nên nó là một chuyển vị của hai ô. Một đường đi gồm $m$ nước là một tích của $m$ chuyển vị và có dấu $(-1)^m$ (@prop:alt-sign-hom).

Bây giờ tô màu các ô như một bàn cờ vua, như ở khung bên trái của @fig:alt-fifteen-parity. Mỗi nước đi đưa quân trống tới một ô có màu kia. Nếu quân trống kết thúc ở ô gốc của nó, thì nó đã đổi màu một số chẵn lần, nên $m$ chẵn.

::: figure fig:alt-fifteen-parity {fig=a3-alt-fifteen-parity width=0.85}
Bên trái: các ô được tô màu như một bàn cờ vua, và một đường đi của quân trống trở về ô gốc sau 8 nước. Mỗi nước đi đổi màu của ô chứa quân trống. Bên phải: quân trống đi một vòng quanh một khối 2 x 2, với các nước lên, trái, xuống và phải. Các quân $a$, $b$, $c$ kết thúc thành $c$, $a$, $b$: vòng đi là một 3-chu trình của các quân.
:::

::: proposition prop:alt-fifteen-puzzle (Tính chẵn lẻ trong trò chơi mười lăm ô)
Cho một dãy nước đi đưa quân trống từ ô góc dưới bên phải trở về ô góc dưới bên phải. Khi đó hoán vị của 15 quân mà nó tạo ra là chẵn. Tổng quát hơn, dấu của hoán vị của 16 ô là $(-1)^d$, trong đó $d$ là số hàng cộng với số cột giữa ô đầu và ô cuối của quân trống.
:::

::: proof
Cho đường đi có $m$ nước. Hoán vị của 16 ô có dấu $(-1)^m$. Mỗi nước đi đổi màu của ô chứa quân trống, và hai ô có cùng màu khi và chỉ khi $d$ chẵn. Vậy $m$ và $d$ có cùng tính chẵn lẻ, và dấu là $(-1)^d$. Khi quân trống trở về ô gốc, $d = 0$. Hoán vị giữ cố định ô gốc của quân trống, nên nó là một hoán vị chẵn của 15 ô còn lại.
:::

Bàn bên phải của @fig:alt-opening có các quân theo thứ tự, trừ việc 14 và 15 bị đổi chỗ, và quân trống ở ô gốc. Hoán vị của nó là chuyển vị $(14\ 15)$, một hoán vị lẻ. Vậy không dãy nước đi nào đạt được nó. Vị trí này trở nên nổi tiếng vào khoảng năm 1880, và phần ghi chú của chương này kể lại câu chuyện đó.

Các nước đi có thể làm được gì? Khung bên phải của @fig:alt-fifteen-parity đưa quân trống đi một vòng quanh một khối 2 x 2, và ba quân của khối quay như một 3-chu trình. Để quay ba quân ở bất kỳ đâu trên bàn, hãy đưa quân trống theo một đường $w$ tới một khối, cho nó đi một vòng quanh khối, rồi đi ngược lại theo cùng đường đó. Nếu $c$ là vòng đi, kết quả là phần tử liên hợp $w^{-1} c\, w$ theo ký hiệu của phép hợp, và theo @eq:alt-relabel nó lại là một 3-chu trình. Mục sau chỉ ra rằng các 3-chu trình sinh ra các hoán vị chẵn. @exr:alt-fifteen-story yêu cầu bạn tạo ra mọi 3-chu trình của các quân theo cách này, và điều đó chứng minh rằng mọi cách sắp xếp chẵn đều đạt được. Chứng minh này là của Johnson và Story [@johnson1879], và @sec:alt-schreier-sims kiểm tra nó bằng máy tính.

## Khối Rubik

Khối Rubik có sáu mặt, mỗi mặt được cắt thành 3 x 3 ô vuông. Một nước đi quay một mặt một phần tư vòng. Tâm của các mặt không di chuyển, nên các nước đi hoán vị $6 \cdot 8 = 48$ ô vuông màu còn lại, gọi là các ô màu. Ta đánh số chúng như ở @fig:alt-rubik-net, theo cách đánh số của hệ thống GAP [@gap-rubik]. Phép quay một phần tư vòng của mặt trên là
$$ U = (1\ 3\ 8\ 6)(2\ 5\ 7\ 4)(9\ 33\ 25\ 17)(10\ 34\ 26\ 18)(11\ 35\ 27\ 19) . $$
Hai chu trình đầu quay mặt trên. Ba chu trình cuối di chuyển hàng trên cùng của bốn mặt bên: trái sang sau, sau sang phải, phải sang trước và trước sang trái. Năm phép xoay mặt còn lại có cùng hình dạng. Nhóm $G$ của khối Rubik là nhóm con của $S_{48}$ sinh bởi sáu phép xoay mặt.

::: figure fig:alt-rubik-net {fig=a3-alt-rubik-net width=0.85}
Hình khai triển của khối Rubik, với cách đánh số 48 ô màu di chuyển được. Các mặt được đánh số theo từng hàng: mặt trên từ 1 đến 8, mặt trái từ 9 đến 16, mặt trước từ 17 đến 24, mặt phải từ 25 đến 32, mặt sau từ 33 đến 40 và mặt dưới từ 41 đến 48. Tâm các mặt không di chuyển.
:::

Phép xoay mặt $U$ là một tích của năm 4-chu trình, nên nó là một hoán vị lẻ của các ô màu. Vậy riêng dấu của $S_{48}$ không hạn chế được $G$. Một cách đếm tinh hơn làm việc với các khối nhỏ. Một khối góc mang ba ô màu và một khối cạnh mang hai ô màu, và một nước đi đưa khối góc tới khối góc và khối cạnh tới khối cạnh. Vậy $G$ tác động lên 8 khối góc và lên 12 khối cạnh. Viết $\operatorname{sgn}_c g$ và $\operatorname{sgn}_e g$ cho dấu của hai hoán vị này. Cả hai đều là đồng cấu trên $G$, vì là hợp của các đồng cấu.

::: proposition prop:alt-rubik-parity (Tính chẵn lẻ của góc và cạnh)
Với mọi $g \in G$, $\operatorname{sgn}_c g = \operatorname{sgn}_e g$. Vậy không có vị trí nào của khối Rubik có hai khối góc bị đổi chỗ và mọi khối khác ở đúng chỗ của nó.
:::

::: proof
Ánh xạ $g \mapsto \operatorname{sgn}_c g \operatorname{sgn}_e g$ là một đồng cấu từ $G$ vào $\{1, -1\}$. Một phép quay một phần tư vòng của một mặt di chuyển bốn khối góc của mặt đó theo một 4-chu trình và bốn khối cạnh theo một 4-chu trình, nên cả hai dấu đều là $-1$ và tích bằng $1$. Sáu phép xoay sinh ra $G$, nên đồng cấu này bằng $1$ trên toàn bộ $G$. Vị trí trong phát biểu sẽ có $\operatorname{sgn}_c g = -1$ và $\operatorname{sgn}_e g = 1$.
:::

Hai bất biến nữa liên quan đến việc các khối tự xoay tại chỗ. Gán cho mỗi khối góc một độ xoắn $0$, $1$ hoặc $2$ phần ba vòng, đo so với vị trí gốc của nó, và cho mỗi khối cạnh một độ lật $0$ hoặc $1$. Từ sáu phần tử sinh, ta có thể kiểm tra rằng mọi nước đi giữ tổng các độ xoắn chia hết cho 3 và tổng các độ lật là số chẵn. Ta phát biểu hai sự kiện này mà không chứng minh. Chúng cho thấy rằng một khối góc duy nhất bị xoay tại chỗ, chẳng hạn 3-chu trình $(1\ 9\ 35)$ của các ô màu của một góc, và một khối cạnh duy nhất bị lật, chẳng hạn $(2\ 34)$, là không thể đạt được.

Vị trí của các khối cho $8! \cdot 12!$ cách sắp xếp, và các độ xoắn và độ lật cho thêm $3^8 \cdot 2^{12}$. Ba bất biến chia số này cho $2 \cdot 3 \cdot 2 = 12$, nên
$$ |G| \leq \frac{8! \cdot 3^8 \cdot 12! \cdot 2^{12}}{12} = 43\,252\,003\,274\,489\,856\,000 . $$
Thực ra đẳng thức xảy ra: mọi vị trí mà ba bất biến cho phép đều đạt được. Ta không chứng minh điều này bằng tay. @sec:alt-schreier-sims tính $|G|$ từ sáu phần tử sinh và tìm ra đúng số này.

::: check chk:alt-puzzles
1. Trong trò chơi mười lăm ô, quân trống đi từ ô góc dưới bên phải tới ô góc trên bên trái. Hoán vị của 16 ô là chẵn hay lẻ?
2. Hoán vị các ô màu của một phép quay một phần tư vòng có năm 4-chu trình. Một phép quay nửa vòng của một mặt là chẵn hay lẻ khi xem như hoán vị của 48 ô màu?
3. Một vị trí của khối Rubik có thể có đúng ba khối góc di chuyển theo một 3-chu trình, mọi khối khác ở vị trí gốc và không có độ xoắn nào không?
:::
