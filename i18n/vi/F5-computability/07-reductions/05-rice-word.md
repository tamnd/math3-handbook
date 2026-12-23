---
title: Từ, nhóm và viên gạch
source: content/F5-computability/07-reductions/05-rice-word.md
source_hash: "8c7d36b3"
translator: agent
reviewed_by: ""
---

Năm 1914, Axel Thue hỏi tìm một phương pháp quyết định khi nào hai từ có thể biến thành nhau bằng một danh sách phép thay thế cho trước. Câu hỏi này cũ hơn bài toán dừng, và nó đến từ đại số. Post và Markov trả lời nó năm 1947, cả hai đều dùng máy Turing.

::: definition def:rice-thue-system (Hệ Thue, bài toán từ)
Cho $\Sigma$ là một bảng chữ cái hữu hạn.

1. Một *hệ nửa Thue* là một tập hữu hạn các quy tắc $u \to v$, với $u$ và $v$ là các từ trên $\Sigma$. Một từ $x u y$ *viết lại* trong một bước thành $x v y$, và $x \Rightarrow^* y$ nghĩa là $y$ nhận được từ $x$ sau hữu hạn bước.
2. Một **hệ Thue** dùng các quy tắc của nó theo cả hai chiều. Hai từ là *tương đương*, $x \sim y$, nếu có một chuỗi các bước, mỗi bước theo một quy tắc hoặc theo một quy tắc bị đảo chiều, dẫn từ $x$ tới $y$.
3. **Bài toán từ cho nửa nhóm** hỏi, với một hệ Thue và hai từ $x$ và $y$, có $x \sim y$ hay không.
:::

::: lean def:rice-thue-system
:::

Quan hệ $\sim$ là một quan hệ tương đương, và $x \sim y$ kéo theo $z x z' \sim z y z'$. Vậy các lớp của những từ khác rỗng lập thành một nửa nhóm với phép ghép nối, nửa nhóm có các phần tử sinh $\Sigma$ và các hệ thức $u = v$. Mọi nửa nhóm có trình bày hữu hạn đều xuất hiện theo cách này, và $x \sim y$ nói rằng $x$ và $y$ là cùng một phần tử.

## Hệ của một máy

Cho $M$ là một máy Turing có một trạng thái $h$ không có hàng nào, với các trạng thái và ký hiệu băng là những chữ khác $[$ và $]$. Viết cấu hình $u\,q\,v$ thành từ $[u q v]$. Hệ $T_M$ có các quy tắc sau:

1. $q] \to q \sqcup]$ với mỗi trạng thái $q \neq h$, cho đầu đọc một ký hiệu trống để đọc ở đầu bên phải;
2. $q a \to b p$ với mỗi hàng $q, a \mapsto b, \mathrm{R}, p$;
3. $c q a \to p c b$ với mỗi hàng $q, a \mapsto b, \mathrm{L}, p$ và mỗi ký hiệu băng $c$, và $[q a \to [p \sqcup b$;
4. $h a \to h$ và $a h] \to h]$ với mỗi ký hiệu băng $a$, chúng xóa băng một khi đã vào $h$.

Mỗi quy tắc có đúng một trạng thái ở mỗi vế, nên mọi từ mà một chuỗi đạt tới từ $[q_0 w]$ đều có một trạng thái. Trên một từ như vậy, có nhiều nhất một quy tắc áp dụng được, tại một chỗ. Các quy tắc 1 đến 3 nhìn vào trạng thái $q \ne h$ và các chữ cạnh nó, và $M$ có nhiều nhất một hàng cho $q$ và chữ mà nó đọc. Ở trạng thái $h$, quy tắc $h a \to h$ cần một chữ sau $h$, và $a h] \to h]$ cần $h$ ở cuối. Vậy hệ nửa Thue $T_M$ là *tất định* trên các từ này: từ $[q_0 w]$ nó đi theo lần chạy của $M$, với các ký hiệu trống được thêm ở đầu bên phải. Nếu lần chạy đi vào $h$, nó xóa băng cho tới khi còn $[h]$. Hàm Go `ThueFromTM` dựng $T_M$, và `Derive` áp dụng các quy tắc của nó. Với hải ly bận rộn $\mathrm{BB}_2$, $T_M$ có $14$ quy tắc, và @fig:rice-thue cho thấy phép suy dẫn.

::: figure fig:rice-thue {fig=f5-rice-thue width=1.0}
Phép suy dẫn $[H]$ từ $[A]$ trong hệ của hải ly bận rộn có hai trạng thái. Mỗi mũi tên là một quy tắc, được ghi tên ở bên trái: các quy tắc $A] \to A \sqcup]$ và $B] \to B \sqcup]$ thêm một ký hiệu trống, các hàng của máy thực hiện các bước, và các quy tắc của $H$ xóa băng. Các bước mà máy thực hiện chiếm $6$ trong $12$ bước.
:::

::: theorem thm:rice-word-semigroups (Post, Markov) {lean="none: chứng minh cần phép mã hóa các lần chạy của máy bằng quy tắc viết lại, và chứng minh này dài"}
Có một hệ Thue $T$ sao cho $K \le_m \{ \pi(x, y) : x \sim y \text{ in } T \}$, với các từ được mã hóa bằng số. Vậy bài toán từ cho nửa nhóm là không quyết định được, ngay cả với một nửa nhóm cố định có trình bày hữu hạn.
:::

::: proof
Cho $M_K$ là máy trong chứng minh của @thm:rice-pcp, nó đi vào trạng thái $h$ không có hàng nào trên đầu vào $1^e$ đúng khi $e \in K$. Đặt $T = T_{M_K}$. Ánh xạ $e \mapsto ([q_0 1^e], [h])$ là tính được, và ta chứng minh rằng $[q_0 1^e] \sim [h]$ đúng khi $M_K$ trên $1^e$ đi vào $h$.

Nếu lần chạy đi vào $h$, các quy tắc suy dẫn được $[h]$ từ $[q_0 1^e]$, như đã mô tả ở trên. Ngược lại, cho $x_0 = [q_0 1^e], x_1, \dots, x_n = [h]$ là một chuỗi ngắn nhất. Giả sử có một bước đi lùi, từ $x_i$ tới $x_{i + 1}$ theo một quy tắc bị đảo chiều, sao cho $x_{i + 1} \to x_i$; lấy $i$ cuối cùng như vậy. Không quy tắc nào áp dụng được cho $[h]$, nên $i + 1 < n$, và $x_{i + 1} \to x_{i + 2}$ là một bước đi tới. Vì $x_{i + 1}$ có một trạng thái, nhiều nhất một quy tắc áp dụng được cho nó, nên $x_i = x_{i + 2}$. Khi đó có thể bỏ $x_{i + 1}$ và $x_{i + 2}$ khỏi chuỗi, mâu thuẫn với cách chọn chuỗi. Vậy mọi bước đều đi tới, và chuỗi là phép suy dẫn tất định từ $[q_0 1^e]$. Nó đi theo lần chạy của $M_K$ cho tới khi $h$ xuất hiện, và $h$ quả thật xuất hiện, trong $[h]$.
:::

Chứng minh của Post cho thấy vì sao tính tất định quan trọng. Một chuỗi có thể đi tới đi lui, và chỉ tính tất định mới cho phép triệt tiêu từng bước đi lùi. Kiểm tra $[A] \sim [H]$ bằng một cuộc tìm kiếm trên các từ có tới $9$ chữ, với hàm Go `Equal`, lại tìm ra chuỗi của @fig:rice-thue.

Với nhóm, các hệ thức theo định nghĩa đúng theo cả hai chiều, và mỗi phần tử sinh có một phần tử nghịch đảo. Khi đó máy phải được mô phỏng bên trong một nhóm, việc này khó hơn nhiều.

::: theorem thm:rice-word-groups (Novikov, Boone; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Có một nhóm với hữu hạn phần tử sinh và hữu hạn hệ thức mà bài toán từ của nó không quyết định được.
:::

Novikov công bố một chứng minh năm 1955, và Boone một chứng minh khác năm 1959.

## Viên gạch

Một **viên gạch Wang** là một hình vuông đơn vị có một màu trên mỗi cạnh. Cho một tập hữu hạn các viên gạch, một *cách lát* một miền đặt một bản sao của một viên gạch lên mỗi hình vuông đơn vị, không xoay nó. Hai viên gạch có chung một cạnh phải cho cạnh đó cùng một màu. Năm 1961, Hao Wang hỏi liệu có một phương pháp quyết định một tập viên gạch có lát được cả mặt phẳng hay không.

Các viên gạch của @fig:rice-wang thực hiện phép cộng nhị phân có nhớ. Viên gạch có màu nam $b$ và màu đông $c$ có màu bắc $b \oplus c$, tổng modulo $2$, và màu tây $b \wedge c$, số nhớ. Nếu hàng dưới cùng hiện $0000$ và mọi cạnh phải mang số nhớ $1$, thì các cạnh bắc của hàng $r$, đếm từ $0$ ở dưới cùng, ghép thành $r + 1$ ở dạng nhị phân, nên cách lát này đếm. Hàm Go `Tiling` tìm kiếm bằng quay lui và kiểm tra rằng cách lát $8$ hàng này là cách lát duy nhất với đường biên này.

::: figure fig:rice-wang {fig=f5-rice-wang width=1.0}
Bên trái, bốn viên gạch đếm, với các màu $0$ và $1$ trên các cạnh. Bên phải, cách lát duy nhất gồm $8$ hàng, mỗi hàng $4$ viên gạch, với cạnh đáy $0000$ và số nhớ $1$ ở bên phải. Mỗi hàng cộng $1$ vào số ở hàng dưới nó, và các hàng đọc được $1$ đến $8$ từ dưới lên.
:::

::: algorithm alg:rice-wang (Lát một hình chữ nhật)
1. đầu vào: một tập viên gạch, một hình chữ nhật gồm $m$ hàng và $n$ cột, và các màu trên cạnh đáy và cạnh phải của nó, nếu chúng được cố định
2. điền các ô lần lượt từng ô, từng hàng từ dưới lên, từ phải sang trái
3. với mỗi ô, thử từng viên gạch khớp với ô bên dưới và ô bên phải, hoặc với đường biên; điền ô tiếp theo, rồi hoàn tác và thử viên gạch tiếp theo
4. trả về các cách lát tìm được
:::

Một cách lát mặt phẳng cho một cách lát mọi hình vuông. Ngược lại, giả sử mọi hình vuông cạnh $2n + 1$ đều có một cách lát. Khi đó mặt phẳng có một cách lát: các cách lát của những hình vuông quanh gốc tọa độ lập thành một cây vô hạn với hữu hạn nhánh tại mỗi nút, và bổ đề König cho một đường đi vô hạn. Vậy một tập viên gạch không lát được mặt phẳng thì thất bại trên một hình vuông nào đó, và một cuộc tìm kiếm trên các hình vuông sẽ tìm ra nó. Các tập không lát được mặt phẳng là liệt kê được.

::: theorem thm:rice-tiling (Berger; chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Không có thuật toán nào quyết định, với mỗi tập hữu hạn các viên gạch Wang, nó có lát được mặt phẳng hay không.
:::

Wang đã chỉ ra rằng bài toán sẽ quyết định được nếu mọi tập lát được mặt phẳng cũng lát được nó một cách tuần hoàn. Năm 1966, Berger chứng minh định lý bằng một phép quy dẫn từ bài toán dừng, và qua đó tìm ra một tập viên gạch lát được mặt phẳng nhưng không lát tuần hoàn được.

::: check chk:rice-word
1. Trong hệ Thue với các quy tắc $ab \to \varepsilon$ và $ba \to \varepsilon$, trong đó $\varepsilon$ là từ rỗng, có $abba \sim aabb$ không? Các lớp lập thành nhóm nào?
2. Quy tắc nào của $T_M$ cho hải ly bận rộn đưa $[1 B 1 1 1]$ tới $[1 1 H 1 1]$?
3. Các viên gạch đếm có thể lát một hình chữ nhật $8$ hàng với cạnh đáy $0000$ và số nhớ $0$ trên mọi cạnh phải không? Có bao nhiêu cách lát như vậy?
:::
