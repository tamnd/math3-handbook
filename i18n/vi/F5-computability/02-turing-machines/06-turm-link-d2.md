---
title: "Liên kết: ôtômat hữu hạn"
source: content/F5-computability/02-turing-machines/06-turm-link-d2.md
source_hash: "009213f3"
translator: agent
reviewed_by: ""
---

## Ôtômat như máy Turing {#sec:turm-automata-link link=D2}

Mục này nối chương với các [[finite-automaton|ôtômat hữu hạn]] của D2 (@def:tfm-automaton), và phần còn lại của tập sách không phụ thuộc vào nó. Một ôtômat đọc một từ từng chữ cái một, từ trái sang phải, và không giữ gì ngoài trạng thái của nó. Một máy Turing làm được điều tương tự: nó đọc chữ cái dưới đầu đọc, dịch sang phải, và không bao giờ nhìn lại. Vậy một ôtômat là một máy Turing có đầu đọc chỉ dịch sang phải, và đầu đọc có thể quay lại là cái mà máy thêm vào.

::: proposition prop:turm-automaton (Ôtômat là các máy Turing dịch sang phải) {lean="none: thư viện này chưa có mối liên hệ giữa ôtômat của Mathlib và các máy của chương này"}
1. Cho $A$ là một ôtômat hữu hạn trên $\Sigma$ với các trạng thái $S$, trạng thái bắt đầu $s_0$ và các phép chuyển $\delta_A$. Máy Turing $M_A$ với các trạng thái $S$, trạng thái bắt đầu $s_0$ và các hàng $s, a \mapsto a, \mathrm{R}, \delta_A(s, a)$ với $s \in S$ và $a \in \Sigma$ có lần chạy như sau. Trên mọi từ $w$, nó dừng sau $|w|$ bước, trong trạng thái mà $A$ kết thúc trên $w$.
2. Cho $M$ là một máy Turing dịch đầu đọc sang phải ở mọi bước, và cho $H$ là một tập các trạng thái của nó. Các từ $w \in \Sigma^*$ mà trên đó $M$ dừng trong một trạng thái của $H$ tạo thành một [[regular-language|ngôn ngữ chính quy]].
:::

::: proof
1. Đánh số các chữ cái của $w$ là $a_1 \cdots a_n$, như D2 làm, sao cho $a_i$ ở trên ô $i - 1$. Bằng quy nạp theo $i$, sau $i \le |w|$ bước, đầu đọc của $M_A$ ở trên ô $i$, băng vẫn chứa $w$, và trạng thái là trạng thái $s_i$ mà $A$ ở sau khi đọc $a_1 \cdots a_i$. Sau $|w|$ bước, đầu đọc ở trên một ký hiệu trống, và $M_A$ không có hàng nào cho ký hiệu trống, nên nó dừng trong $s_{|w|}$.
2. Gọi $Q$ là tập các trạng thái của $M$. Đầu đọc đọc mỗi ô của đầu vào một lần, lần đầu tiên nó tới đó. Vậy lần chạy cho tới lúc đầu đọc rời khỏi đầu vào được xác định bởi các chữ cái, từng chữ cái một. Dựng một ôtômat với các trạng thái $Q$ và một bản sao $[q]$ của mỗi trạng thái, có nghĩa là “$M$ đã dừng trong $q$”. Từ $q$, trên chữ cái $a$, nó đi tới $p$ nếu $\delta(q, a) = (b, \mathrm{R}, p)$, và tới $[q]$ nếu $\delta(q, a)$ không xác định; từ $[q]$ nó ở lại $[q]$. Khi đầu vào hết trong trạng thái $q$, đầu đọc ở trên một ký hiệu trống mà bên phải nó chỉ có các ký hiệu trống, nên phần còn lại của lần chạy không phụ thuộc vào $w$. Nó dừng trong vòng $|Q|$ bước trong một trạng thái $g(q)$, hoặc nó lặp lại một trạng thái và không bao giờ dừng. Các trạng thái chấp nhận là các $[q]$ với $q \in H$ và các $q$ mà $g(q)$ xác định và nằm trong $H$.
:::

Vậy với trạng thái dừng làm câu trả lời, các máy chỉ dịch sang phải chấp nhận đúng các ngôn ngữ chính quy. Một máy viết câu trả lời của nó lên băng cũng dễ dựng như vậy. Đổi các hàng của $M_A$ để xóa mỗi chữ cái. Trên ký hiệu trống, thêm một hàng viết $1$ trong một trạng thái chấp nhận và $0$ trong các trạng thái khác, và một hàng dịch ngược lại lên ô đó. Máy mới quyết định ngôn ngữ của $A$ trong $|w| + 2$ bước. Vậy mọi ngôn ngữ chính quy đều quyết định được. @fig:turm-automaton chạy $M_A$ cho một ôtômat có hai trạng thái.

::: figure fig:turm-automaton {fig=f5-turm-automaton width=1.0}
Bên trái, ôtômat với các trạng thái $e$ và $o$ chấp nhận các từ trên $\{ 0, 1 \}$ có một số chẵn chữ số $1$. Bên phải, lần chạy trên $1001$ của máy Turing $M_A$ dựng từ nó. Băng không bao giờ thay đổi và đầu đọc không bao giờ quay lại, và lần chạy dừng trong $e$ sau $4$ bước, nên từ được chấp nhận.
:::

Chiều ngược lại không đúng. Các xâu đối xứng trên $\{ 0, 1 \}$ là quyết định được theo @prop:turm-palindromes, và chúng không chính quy. Giả sử một ôtômat với $m$ trạng thái chấp nhận chúng. Trong $m + 1$ từ $0^i$ với $i = 0, \dots, m$, có hai từ $0^i$ và $0^j$ với $i < j$ đưa nó tới cùng một trạng thái, theo nguyên lý chuồng bồ câu. Từ trạng thái đó nó đọc $1\,0^i$, nên nó kết thúc trong cùng một trạng thái trên $0^i\,1\,0^i$ và trên $0^j\,1\,0^i$. Nó chấp nhận cả hai hoặc không chấp nhận từ nào. Nhưng từ thứ nhất là một xâu đối xứng còn từ thứ hai thì không.

Chứng minh cho thấy ôtômat thiếu gì. Nó phải nhớ nửa đầu của từ để so sánh với nửa sau, và $m$ trạng thái chỉ giữ được $m$ điều nhớ khác nhau. Pal cũng có ít trạng thái, nhưng nó không cần nhớ từ: từ ở lại trên băng, và Pal đi ngược lại để đọc nó lần nữa. Một máy có thể dịch theo cả hai chiều nhưng không thể viết vẫn chỉ chấp nhận các ngôn ngữ chính quy, như Rabin và Scott, và độc lập với họ là Shepherdson, chứng minh năm 1959 [@rabinscott1959; @shepherdson1959]. Cái nó có thêm là việc dùng băng làm bộ nhớ, và điều đó cần cả đầu đọc biết quay lại lẫn đầu đọc biết viết.
