---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/01-min-cut-contraction/08-mcut-known.md
source_hash: "cb4ffc14"
translator: agent
reviewed_by: ""
---

## Những đồng xu bỏ được, và những đồng xu ở lại

D4, Chương 11 bỏ các đồng xu khỏi một thuật toán khác về lát cắt. Một lát cắt ngẫu nhiên đều của một đồ thị có $m$ cạnh có $m/2$ cạnh theo kỳ vọng, và phương pháp kỳ vọng có điều kiện (@def:drnd-conditional-method) biến điều này thành một thuật toán tất định. Nó đặt các đỉnh từng đỉnh một, mỗi đỉnh vào phía giữ cho kỳ vọng có điều kiện ít nhất là $m/2$, và nó tìm được một lát cắt có ít nhất $m/2$ cạnh trong $O(n + m)$ bước (@thm:drnd-max-cut). Phương pháp này dùng được ở đó vì kỳ vọng có điều kiện dễ tính: khi biết phía của các đỉnh đầu tiên, mỗi cạnh có một đầu chưa được đặt bị cắt với xác suất $1/2$.

Cùng phương pháp đó thất bại trên @alg:mcut-contract vì một lý do đơn giản. Sau vài vòng, trạng thái của thuật toán là phân hoạch các đỉnh thành các nhóm. Để chọn tốt cạnh tiếp theo, ta cần xác suất để phần còn lại của lần chạy trả về một lát cắt nhỏ nhất, từ mỗi trạng thái mà vòng tiếp theo có thể đạt tới. Phép tính chính xác của @ex:mcut-bridge làm điều này bằng một bảng trên các phân hoạch đạt tới được, và số phân hoạch của $n$ đỉnh là số Bell $B_n$. Số này là 4140 với $n = 8$ và 115975 với $n = 10$, và nó tăng nhanh hơn $c^n$ với mỗi hằng số $c$. Vậy dạng trực tiếp này của phương pháp không cho một thuật toán nhanh. Các thuật toán tất định thuộc những loại khác cũng tìm được một lát cắt nhỏ nhất: $n - 1$ luồng của Mục 1.2 và các phương pháp được nêu tên trong phần ghi chú.

## Kiểm tra một câu trả lời

Một thuật toán Monte Carlo cho lát cắt nhỏ nhất trả về một lát cắt, nhưng không trả về chứng minh rằng lát cắt đó nhỏ nhất. Với một lát cắt có kích thước $k$, một chứng minh là danh sách $n - 1$ luồng có giá trị ít nhất là $k$, từ một đỉnh cố định $s$ tới mỗi đỉnh khác. Theo nửa dễ của @thm:flw-max-flow-min-cut, giá trị của một luồng từ $s$ tới $t$ nhiều nhất là kích thước của mỗi lát cắt tách $s$ khỏi $t$. Vậy mỗi lát cắt như vậy có ít nhất $k$ cạnh, và mỗi lát cắt đều tách $s$ khỏi một $t$ nào đó. Một danh sách như vậy dễ kiểm tra, nhưng để tìm nó ta phải tính $n - 1$ luồng của Mục 1.2. Vì vậy @prop:mcut-check-restart, vốn cần một phép kiểm tra nhanh chỉ dùng đầu vào và câu trả lời, không cho một thuật toán Las Vegas nhanh ở đây.

## Lát cắt nhỏ nhất trong thời gian gần tuyến tính

Sau đó Karger tìm lát cắt nhỏ nhất theo một cách khác, với các cây thay cho các phép co cạnh [@karger2000]. Định lý dưới đây chỉ được phát biểu, không có chứng minh. Trong định lý, $G$ là một đồ thị vô hướng có trọng số trên các cạnh, với $n$ đỉnh và $m$ cạnh, và một lát cắt là nhỏ nhất nếu tổng trọng số các cạnh của nó nhỏ nhất.

::: theorem thm:mcut-karger-near-linear (Karger, 2000) {lean="none: a cited result, stated without proof in the book"}
Có một thuật toán Monte Carlo tìm một lát cắt nhỏ nhất của $G$ với xác suất hằng trong $O(m \log^2 n + n \log^3 n)$ bước, và với xác suất cao, theo cách nói của bài báo, trong $O(m \log^3 n)$ bước.
:::

Thuật toán lấy mẫu các cạnh, như trong @exr:mcut-sampling, và xếp các cây khung vào trong mẫu. Một lát cắt nhỏ nhất có ít cạnh trong một số cây này, nhiều nhất hai cạnh trong một cây ngẫu nhiên của phép xếp, với xác suất hằng. Với một cây cho trước, một thuật toán thứ hai tìm lát cắt nhỏ nhất trong các lát cắt có nhiều nhất hai cạnh trong cây đó. Cùng bài báo đó cho một thuật toán đơn giản hơn tìm mọi lát cắt nhỏ nhất với xác suất cao trong $O(n^2 \log n)$ bước [@karger2000, Theorem 6.2]. Nó cũng làm mạnh thêm @prop:mcut-near-minimum: với mỗi hằng số $\alpha$, số lát cắt $\alpha$-nhỏ nhất là $O(n^{\lfloor 2\alpha \rfloor})$ [@karger2000, Lemma 3.2]. Giống như thuật toán co cạnh, các thuật toán này là các thuật toán Monte Carlo. Câu trả lời của chúng không kèm theo chứng chỉ nào cho thấy nó nhỏ nhất, và bài báo nói rõ điều đó.

## Trọng số

Nhiều mạng có trọng số trên các cạnh: một khả năng thông qua, hoặc số đường dây song song. Cho mỗi cạnh $e$ một trọng số $w(e) > 0$, và cho kích thước của một lát cắt là tổng trọng số các cạnh của nó. Phép co cạnh vẫn dùng được như trước nếu dòng 3 của @alg:mcut-contract chọn mỗi cạnh với xác suất $w(e)/W$, trong đó $W$ là tổng trọng số của các cạnh còn lại. Nếu các trọng số là số nguyên, điều này giống như có $w(e)$ cạnh song song, và @thm:mcut-karger đúng nguyên như vậy. @exr:mcut-weighted chứng minh nó cho mọi trọng số dương.

Chẳng hạn, cho một tam giác trên $a$, $b$, $c$ các trọng số $w(ab) = 10$ và $w(bc) = w(ca) = 1$. Các lát cắt của $\{a\}$ và $\{b\}$ nặng 11, và lát cắt của $\{c\}$ nặng 2, nên nó là lát cắt nhỏ nhất. Một phép co cạnh theo trọng số trả về nó khi và chỉ khi phép co đó chọn $ab$, với xác suất $10/12 = 5/6$. Một lựa chọn đều không để ý đến các trọng số chỉ cho $1/3$, tức là cận $2/(3 \cdot 2)$ của @thm:mcut-karger.

## Tiếp theo là gì

Thuật toán co cạnh thực hiện đi thực hiện lại một loại lựa chọn ngẫu nhiên: một cạnh được chọn đều, mỗi lần một cạnh. Chương sau nghiên cứu các lựa chọn ngẫu nhiên phân tán một tải. Các viên bi được bỏ vào các hộp, và câu hỏi là hộp đầy nhất đầy đến mức nào và hai lựa chọn cho mỗi viên bi giúp được bao nhiêu. Công cụ của chương đó là cận Chernoff cho các tổng của các đồng xu độc lập, và cận này cũng cho các bước của @exr:mcut-sampling.
