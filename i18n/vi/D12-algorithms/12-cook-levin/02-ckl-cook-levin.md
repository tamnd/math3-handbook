---
title: "Định lý Cook-Levin"
source: content/D12-algorithms/12-cook-levin/02-ckl-cook-levin.md
source_hash: "051264e5"
translator: agent
reviewed_by: ""
---

## Bảng cấu hình của một lần chạy

Cho $A$ là một bài toán trong NP, với một bộ kiểm chứng $V$ và một đa thức $p$ như trong @def:npc-verifier. Mục tiêu là một phép quy dẫn từ $A$ về CNF-SAT: với mỗi thể hiện $x$ của $A$, một công thức $\varphi_x$ thỏa được khi và chỉ khi có một chứng chỉ $y$ làm $V$ chấp nhận. Công thức mô tả cả một lần chạy của $V$, từng bước một. Các biến của nó cho biết mỗi ô của băng chứa ký hiệu nào ở mỗi bước. Các mệnh đề tuyển của nó nói rằng lần chạy bắt đầu trên $x$ và một chứng chỉ, tuân theo các quy tắc của $V$, và chấp nhận.

Theo Chương 11 (@exr:npc-one-tape), một bộ kiểm chứng có thể là một máy Turing một băng (@def:npc-turing-machine), và trong mục này nó là một máy như vậy. Băng của nó bắt đầu với $x$, một ký hiệu phân cách mới $\#$ và $y$, và $V$ dừng trong vòng $q(n)$ bước với một đa thức $q$, trong đó $n = |x|$ và $|y| \le p(n)$. Một cấu hình của $V$ được viết thành một hàng ký hiệu: mỗi ô chứa ký hiệu băng của nó, và ô dưới đầu đọc chứa cặp $(r, a)$ gồm trạng thái $r$ và ký hiệu $a$. Các hàng dùng bảng chữ cái $S = \Gamma \cup (Q \times \Gamma)$.

::: definition def:ckl-tableau (Bảng cấu hình)
Cho $M$ là một máy Turing một băng, $w$ là một đầu vào và $T \ge |w|$ là số bước. **Bảng cấu hình** của $M$ trên $w$ trong $T$ bước là bảng có các hàng $0, \dots, T$ và các ô $0, \dots, T$ trong mỗi hàng. Hàng $i$ là cấu hình của $M$ sau $i$ bước, hoặc là cấu hình cuối cùng nếu $M$ dừng sau ít hơn $i$ bước.
:::

::: lean def:ckl-tableau
:::

Trong $T$ bước đầu đọc di chuyển nhiều nhất $T$ ô từ ô 0, nên $T + 1$ ô chứa được cả lần chạy. Một máy đã dừng lặp lại hàng cuối của nó, và vì thế bảng cấu hình có đúng $T + 1$ hàng. Lần chạy chấp nhận trong vòng $T$ bước khi và chỉ khi hàng $T$ chứa trạng thái $q_{\mathrm{acc}}$. @fig:ckl-tableau cho thấy bảng cấu hình của một máy chấp nhận các xâu có một số lẻ chữ số một, trên đầu vào 10.

::: figure fig:ckl-tableau {fig=d12-ckl-tableau width=0.8}
Bảng cấu hình của một máy với các trạng thái even, odd và yes trên đầu vào 10, trong $T = 3$ bước. Mỗi hàng là một cấu hình, và ô dưới đầu đọc chứa trạng thái. Một cửa sổ được đánh dấu: ba ô phía trên một ô xác định ô đó.
:::

## Cửa sổ

Một bước chỉ thay đổi băng gần đầu đọc. Vì vậy mỗi ô của hàng $i + 1$ chỉ phụ thuộc vào ba ô phía trên nó trong hàng $i$.

::: definition def:ckl-window (Cửa sổ)
Với một ô $j$ của hàng $i + 1$, **cửa sổ** là các ô $j - 1$, $j$, $j + 1$ của hàng $i$, với nội dung $a$, $b$, $c$, cùng với ô $j$ của hàng $i + 1$. Một ô nằm ngoài $0, \dots, T$ bị bỏ đi. Cửa sổ là hợp lệ nếu ô $j$ của hàng $i + 1$ chứa $\nu(a, b, c)$, trong đó $\nu$ là quy tắc sau:

1. nếu $b = (r, s)$ với $r$ là một trạng thái dừng, thì $\nu = b$;
2. nếu $b = (r, s)$ và $\delta(r, s) = (r', s', D)$, thì $\nu = (r', s')$ khi đầu đọc không thể di chuyển, tại ô 0 với $D = \mathrm{L}$; ngược lại $\nu = s'$;
3. nếu $b$ là một ký hiệu băng, $\nu = (r', b)$ khi đầu đọc di chuyển vào ô $j$, nghĩa là $a = (r, s)$ với $\delta(r, s)$ di chuyển sang phải, hoặc $c = (r, s)$ với $\delta(r, s)$ di chuyển sang trái; ngược lại $\nu = b$.
:::

::: lean def:ckl-window
:::

::: lemma lem:ckl-windows (Các cửa sổ xác định hàng tiếp theo) {lean="none: chứng minh kiểm tra từng cửa sổ với bước của máy, và chứng minh này dài"}
Cho hàng $i$ là một cấu hình của $M$ với đầu đọc tại một ô $h \le T - 1$. Một hàng gồm $T + 1$ ký hiệu là cấu hình kế tiếp của hàng $i$ khi và chỉ khi mọi cửa sổ của nó với hàng $i$ đều hợp lệ.
:::

::: proof
Mỗi cửa sổ xác định ô dưới như một hàm của hàng phía trên, nên có nhiều nhất một hàng có mọi cửa sổ hợp lệ. Còn phải chỉ ra rằng cấu hình kế tiếp $R'$ của hàng $i$ có mọi cửa sổ hợp lệ. Một bước với đầu đọc tại $h$ viết một ký hiệu mới tại $h$, và di chuyển đầu đọc tới $h - 1$ hoặc $h + 1$, hoặc giữ nó tại $h = 0$. Các ô khác $h$ và vị trí mới của đầu đọc giữ nguyên ký hiệu của chúng. Lấy một ô $j$. Nếu $j = h$, trường hợp 1 hoặc 2 của quy tắc cho ô của $R'$. Nếu đầu đọc di chuyển từ $h$ vào $j$, thì $h = j - 1$ hoặc $h = j + 1$, nên $a$ hoặc $c$ chứa đầu đọc, và trường hợp 3 cho $(r', b)$. Hàng $i$ có một đầu đọc, nên hai phần của trường hợp 3 không cùng áp dụng. Trong mọi trường hợp khác $b$ là một ký hiệu băng, không ô láng giềng nào đưa đầu đọc vào $j$, và $\nu = b$ là ô của $R'$. Vì $h \le T - 1$, đầu đọc không bao giờ rời khỏi các ô $0, \dots, T$.
:::

@fig:ckl-windows cho thấy các cửa sổ hợp lệ và không hợp lệ cho một quy tắc. Quy tắc $\nu$ chỉ phụ thuộc vào $\delta$, nên nó là một bảng cố định gồm $|S|^3$ mục, và kích thước của nó không phụ thuộc vào $x$.

::: figure fig:ckl-windows {fig=d12-ckl-windows width=0.95}
Các cửa sổ cho quy tắc $\delta(\text{odd}, 0) = (\text{odd}, 0, \mathrm{R})$. Hai cửa sổ bên trái là hợp lệ: đầu đọc đi vào ô trống, và ô mà nó rời đi giữ số 0. Hai cửa sổ bên phải là không hợp lệ: đầu đọc bị mất, và một ký hiệu thay đổi mà không có đầu đọc ở gần.
:::

Trong gói Go, hàm `next` tính $\nu(a, b, c)$ từ các quy tắc của máy, với các ô thiếu được truyền vào là `nil`.

## Định lý

::: theorem thm:ckl-cook-levin (Cook-Levin) {lean="none: chứng minh cần bổ đề rằng các cửa sổ xác định hàng tiếp theo, mà thư viện này chưa phát biểu"}
CNF-SAT là NP-đầy đủ.
:::

::: proof
CNF-SAT thuộc NP theo @prop:ckl-sat-in-np. Cho $A \in \mathrm{NP}$ với $V$, $p$ và $q$ như trên, và cho $x$ là một thể hiện với $n = |x|$. Cho $T$ là số lớn hơn trong hai số $q(n)$ và $n + 1 + p(n)$, sao cho $T$ là một đa thức theo $n$. Với mỗi hàng $i$, ô $j$ và ký hiệu $s \in S$, công thức $\varphi_x$ có một biến $z_{i,j,s}$, có nghĩa là ô $j$ của hàng $i$ chứa $s$. Các mệnh đề tuyển của nó chia thành bốn nhóm.

1. Ô. Với mỗi $i$ và $j$, mệnh đề tuyển $\bigvee_{s} z_{i,j,s}$ và các mệnh đề tuyển $(\neg z_{i,j,s} \vee \neg z_{i,j,s'})$ với $s \ne s'$. Vậy mỗi ô chứa đúng một ký hiệu.
2. Bắt đầu. Các mệnh đề tuyển đơn cố định các ô $0, \dots, n$ thành cấu hình bắt đầu trên $x\#$, với cặp $(q_0, \cdot)$ ở ô 0. Mỗi ô trong $p(n)$ ô tự do sau $\#$ chứa $0$, $1$ hoặc $\sqcup$, và mệnh đề tuyển $(\neg z_{0,j,\sqcup} \vee z_{0,j+1,\sqcup})$ cấm một bit đứng sau một ký hiệu trống. Mọi ô khác chứa $\sqcup$.
3. Bước chuyển. Với mỗi $i < T$, mỗi ô $j$ và mỗi bộ ba $a, b, c$ có nhiều nhất một đầu đọc, mệnh đề tuyển $(\neg z_{i,j-1,a} \vee \neg z_{i,j,b} \vee \neg z_{i,j+1,c} \vee z_{i+1,j,\nu(a,b,c)})$, với các literal của các ô thiếu bị bỏ đi. Nó nói rằng cửa sổ tại ô $j$ của hàng $i + 1$ là hợp lệ.
4. Chấp nhận. Mệnh đề tuyển $\bigvee_{j,a} z_{T,j,(q_{\mathrm{acc}},a)}$.

Bảng chữ cái $S$ được cố định bởi $V$, nên $\varphi_x$ có $O(T^2)$ biến và $O(T^2)$ mệnh đề tuyển, mỗi mệnh đề tuyển có $O(1)$ literal hoặc, trong nhóm 1 và 4, $O(T)$ literal. Các vòng lặp trên $i$, $j$ và các ký hiệu viết ra nó trong thời gian đa thức theo $n$.

Giả sử $V$ chấp nhận $x\#y$ với một $y$ nào đó có $|y| \le p(n)$. Cho mỗi biến giá trị của nó trong bảng cấu hình của $V$ trên $x\#y$ trong $T$ bước. Nhóm 1 và 2 đúng với bảng này. Nhóm 3 đúng theo @lem:ckl-windows, vì đầu đọc ở tại một ô $\le i$ trong hàng $i$. Nhóm 4 đúng vì $V$ chấp nhận trong vòng $q(n) \le T$ bước. Vậy $\varphi_x$ thỏa được.

Ngược lại, cho một phép gán thỏa mãn $\varphi_x$. Theo nhóm 1, nó điền vào mỗi ô một ký hiệu. Theo nhóm 2, hàng 0 là cấu hình bắt đầu trên $x\#y$, trong đó $y$ là xâu các bit đứng trước ký hiệu trống đầu tiên của các ô tự do. Theo nhóm 3 và @lem:ckl-windows, hàng $i$ là cấu hình của $V$ sau $i$ bước, với $i = 1, \dots, T$, bằng quy nạp theo $i$. Theo nhóm 4, $V$ đã chấp nhận $x\#y$, nên $x \in A$. Do đó $x \in A$ khi và chỉ khi $\varphi_x$ thỏa được, và $A \le_p$ CNF-SAT.
:::

Kết quả này là **định lý Cook-Levin**. Chứng minh của nó không dùng gì về $A$ ngoài bộ kiểm chứng của nó. Đây là nguồn gốc sức mạnh của định lý: nó biến định nghĩa của NP thành một bài toán cụ thể. Chứng chỉ xuất hiện dưới dạng các ô tự do của hàng 0. Công thức nói rằng “có một cách điền các ô này dẫn tới chấp nhận”, và một phép gán thỏa mãn công thức điền chúng.

Hàm Go `NewTableau` viết ra $\varphi_x$ cho một máy, một đầu vào, số ô tự do và $T$. Nó nhận các chứng chỉ có một độ dài cố định, nên các ô tự do của nó chỉ chứa bit. Các phép kiểm thử dựng công thức cho hai máy và mọi đầu vào có độ dài nhiều nhất 3, và kiểm tra bằng `DPLL` rằng công thức thỏa được khi và chỉ khi máy chấp nhận trong vòng $T$ bước. Với máy chẵn lẻ trên đầu vào 1, công thức có 1,984 mệnh đề tuyển với $T = 2$, 7,516 với $T = 4$ và 29,548 với $T = 8$. Số này tăng khoảng bốn lần khi $T$ tăng gấp đôi, đúng như cận $O(T^2)$ nói. Phép dựng là đa thức, nhưng nó không phải là cách để quyết định một bài toán trong thực tế.

::: check chk:ckl-cook-levin
1. Bảng cấu hình của một bộ kiểm chứng với $q(n) = n^2$ có bao nhiêu hàng và ô với $n = 10$, nếu $p(n) = n$?
2. Vì sao các mệnh đề tuyển của nhóm 2 phải cấm một bit đứng sau một ký hiệu trống?
3. Mệnh đề tuyển nào của $\varphi_x$ sai khi $V$ từ chối mọi chứng chỉ?
:::
