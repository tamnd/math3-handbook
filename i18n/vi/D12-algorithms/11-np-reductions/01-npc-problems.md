---
title: "Bài toán và mã hóa"
source: content/D12-algorithms/11-np-reductions/01-npc-problems.md
source_hash: "ac0a357b"
translator: agent
reviewed_by: ""
---

## Bài toán quyết định

Một thuật toán tìm đường đi ngắn nhất trả về một đường đi, và một thuật toán tìm luồng cực đại trả về một luồng. Để so sánh độ khó của các bài toán, đơn giản hơn là đặt các câu hỏi có câu trả lời có hoặc không. “Đồ thị $G$ có một clique gồm $k$ đỉnh không?” là một câu hỏi như vậy. Đầu vào của nó là cặp $(G, k)$, và câu trả lời phụ thuộc vào cặp này.

Một thuật toán nhìn đầu vào của nó như một xâu bit. Cho $\{0, 1\}^*$ là tập mọi xâu bit hữu hạn, với xâu rỗng $\varepsilon$. Với một xâu $x$, viết $|x|$ cho độ dài của nó.

::: definition def:npc-decision-problem (Bài toán quyết định)
Một **bài toán quyết định** là một tập $L \subseteq \{0, 1\}^*$. Một xâu $x$ là một thể hiện có của $L$ nếu $x \in L$, và là một thể hiện không trong trường hợp ngược lại. Một thuật toán quyết định $L$ nếu nó dừng trên mọi đầu vào $x$ và xuất ra 1 khi $x \in L$ và 0 khi $x \notin L$.
:::

::: lean def:npc-decision-problem
:::

Một tập xâu cũng được gọi là một ngôn ngữ. Các bài toán của chương này có tên viết hoa. Đây là bốn bài toán đầu tiên.

- CLIQUE: các cặp $(G, k)$ sao cho đồ thị $G$ có một clique gồm $k$ đỉnh.
- INDEPENDENT-SET: các cặp $(G, k)$ sao cho $G$ có một tập độc lập gồm $k$ đỉnh.
- HAM-CYCLE: các đồ thị có một chu trình Hamilton.
- SUBSET-SUM: các danh sách $(a_1, \dots, a_n, t)$ các số tự nhiên sao cho $\sum_{i \in S} a_i = t$ với một $S \subseteq \{1, \dots, n\}$ nào đó.

Mỗi bài toán hỏi liệu một đối tượng nào đó có tồn tại không: một clique, một chu trình, một tập con. Dạng quyết định mất đi ít. Một bài toán tối ưu hỏi $k$ lớn nhất sao cho $G$ có một clique gồm $k$ đỉnh. Một thuật toán cho bài toán quyết định trả lời nó với nhiều nhất $n$ câu hỏi, với $k = n, n - 1, \dots$, hoặc với khoảng $\log_2 n$ câu hỏi bằng tìm kiếm nhị phân. Trong @sec:npc-complete, chính clique cũng có được từ một vài câu hỏi.

## Mã hóa

Một đồ thị không phải là một xâu bit. Trước hết nó phải được viết thành một xâu.

::: definition def:npc-encoding (Mã hóa)
Một **mã hóa** của một tập $I$ các thể hiện là một ánh xạ một-một $e: I \to \{0, 1\}^*$. Kích thước của một thể hiện $i$ theo $e$ là $|e(i)|$. Bài toán của $I$ theo $e$ là tập các xâu $e(i)$ với các thể hiện có $i$.
:::

::: lean def:npc-encoding
:::

Một đồ thị với các đỉnh $0, \dots, n - 1$ có một vài mã hóa tự nhiên. Ma trận kề cho $n^2$ bit, viết hết hàng này tới hàng khác. Một danh sách cạnh viết $n$ rồi mỗi cạnh như một cặp số ở dạng nhị phân, với $O((m + 1) \log (n + 1))$ bit cho $m$ cạnh. Một xâu không là mã của thể hiện nào cũng phải nhận một câu trả lời. Theo quy ước, các xâu như vậy là thể hiện không, và một thuật toán phát hiện chúng bằng một phép kiểm tra hình thức.

Kích thước của một số quan trọng hơn. Số $t$ chiếm $\lfloor \log_2 t \rfloor + 1$ bit ở dạng nhị phân, với $t \ge 1$, và $t$ ký hiệu ở dạng đơn phân, xâu $1^t$. Trong Chương 8, bảng cho bài toán tổng tập con mất $O(nt)$ bước (@def:dyp-pseudo-polynomial). Với một đầu vào ở dạng đơn phân, đây là đa thức theo kích thước, vì kích thước ít nhất là $n + t$. Với một đầu vào ở dạng nhị phân, kích thước khoảng $n \log_2 t$. Khi đó $t$ có thể là $2^{\sqrt N}$ với một đầu vào kích thước $N$, và bảng mất thời gian hàm mũ. Một số đếm bước phải nêu rõ mã hóa của đầu vào.

## Các mã hóa liên hệ đa thức

Hai mã hóa có thể thay thế nhau nếu mỗi mã có thể được chuyển nhanh sang mã kia.

::: definition def:npc-related (Các mã hóa liên hệ đa thức)
Hai mã hóa $e$ và $e'$ của $I$ là liên hệ đa thức nếu có các thuật toán tính $e'(i)$ từ $e(i)$ và $e(i)$ từ $e'(i)$ trong thời gian đa thức theo độ dài đầu vào của chúng.
:::

::: lean def:npc-related
:::

Ma trận kề và danh sách cạnh là liên hệ đa thức. Từ ma trận, một vòng lặp qua $n^2$ phần tử viết ra danh sách. Từ danh sách, một vòng lặp qua các cạnh điền ma trận, trong $O(n^2 + m \log n)$ bước. Dạng nhị phân và dạng đơn phân không liên hệ đa thức, vì mã đơn phân của $t$ có độ dài $t$, hàm mũ theo độ dài của mã nhị phân.

::: proposition prop:npc-encodings (Mã hóa không làm thay đổi thời gian đa thức) {lean="none: chứng minh hợp thành hai máy, mà Mathlib không có phép hợp thành các máy với nhiều ngăn xếp"}
Cho $e$ và $e'$ là các mã hóa liên hệ đa thức của $I$. Nếu một thuật toán quyết định bài toán theo $e'$ trong thời gian đa thức, thì một thuật toán quyết định nó theo $e$ trong thời gian đa thức.
:::

::: proof
Cho $C$ chuyển $e(i)$ thành $e'(i)$ trong nhiều nhất $p(|e(i)|)$ bước, và cho $A$ quyết định bài toán theo $e'$ trong nhiều nhất $q(|e'(i)|)$ bước, với các đa thức $p$ và $q$ có hệ số không âm. Chạy $C$ rồi chạy $A$ trên đầu ra của nó, và cho $n = |e(i)|$. Mỗi bước của $C$ viết nhiều nhất một từ gồm $O(\log n)$ bit, nên đầu ra của nó có nhiều nhất $r(n)$ bit với một đa thức $r$. Vậy thời gian nhiều nhất là $p(n) + q(r(n))$, một đa thức theo $n$. Câu trả lời đúng, vì $A$ trả lời cho $e'(i)$, mã của cùng thể hiện.
:::

Vậy lớp các bài toán có thuật toán thời gian đa thức không phụ thuộc vào mã hóa, miễn là các mã hóa liên hệ đa thức. Mọi mã hóa của chương này đều thuộc loại này, với các số ở dạng nhị phân. Phần còn lại của chương viết $G$ cho mã của một đồ thị $G$, và $(G, k)$ cho mã của một cặp.

::: check chk:npc-problems
1. Viết mã ma trận kề của đường đi có các đỉnh 0, 1, 2 và các cạnh 01 và 12.
2. Một đồ thị có $n$ đỉnh và $m$ cạnh. Với các giá trị nào của $m$ thì danh sách cạnh ngắn hơn ma trận?
3. Bảng cho bài toán tổng tập con có phải là một thuật toán đa thức với các đầu vào trong đó mọi $a_i$ và $t$ nhiều nhất là $n^2$ không?
:::
