---
title: "Một bài toán bên trong một bài toán khác"
source: content/C7-combinatorial-optimization/01-graph-problems/07-gopt-transform.md
source_hash: "94aba868"
translator: agent
reviewed_by: ""
---

## Chuyển đi, giải, chuyển về

Một thủ tục giải một bài toán, còn bạn có một bài toán khác. Thường bạn có thể chuyển thể hiện của mình sang bài toán kia, để cho thủ tục làm việc, rồi chuyển câu trả lời của nó về. D12 dùng các [[polynomial-time-reduction|phép quy dẫn]] để chứng minh rằng một bài toán là khó (@def:npc-reduction). Ở đây ta dùng chúng để giải bài toán, nên ta còn cần cả đường về cho các nghiệm.

## Cặp ghép có trọng số lớn nhất

Có hai câu hỏi về cặp ghép trông khác nhau. Câu thứ nhất hỏi một cặp ghép có tổng trọng số lớn nhất, và nó có thể để lại những đỉnh tự do. Câu thứ hai hỏi một cặp ghép hoàn hảo có chi phí nhỏ nhất.

Hãy bắt đầu với một tam giác $x, y, z$ có các trọng số $xy = 5$, $yz = 4$ và $xz = 3$. Một cặp ghép có nhiều nhất một cạnh, nên trọng số lớn nhất là 5. Không có cặp ghép hoàn hảo nào, vì ba là số lẻ. Làm sao một thủ tục cho cặp ghép hoàn hảo giúp được ở đây? Hãy lấy một bản sao thứ hai $x', y', z'$ của tam giác, và nối mỗi đỉnh với bản sao của nó. Đỉnh $z$ còn tự do bây giờ ghép được với $z'$, và $x'y'$ là bản sao của cạnh $xy$. Vậy sáu đỉnh có cặp ghép hoàn hảo $xy$, $x'y'$, $zz'$.

::: proposition prop:gopt-matching-transform (Trọng số lớn nhất và cặp ghép hoàn hảo) {lean="none: Mathlib không có cặp ghép có trọng số"}
1. Cho $G$ có $n$ đỉnh và $m$ cạnh với các trọng số $w(e)$. Cho $G_2$ gồm hai bản sao của $G$ và một cạnh $vv'$ từ mỗi đỉnh $v$ đến bản sao $v'$ của nó. Một cạnh $e$ của bản sao thứ nhất có chi phí $-w(e)$, và mọi cạnh khác có chi phí 0. Khi đó $G_2$ có $2n$ đỉnh, $2m + n$ cạnh và một cặp ghép hoàn hảo, và
$$
\begin{aligned} & \min \{ \text{chi phí của một cặp ghép hoàn hảo của } G_2 \} \\ & \qquad = - \max \{ w(M) : M \text{ là một cặp ghép của } G \} . \end{aligned}
$$
Các cạnh trong bản sao thứ nhất của một cặp ghép hoàn hảo tối ưu tạo thành một cặp ghép của $G$ có trọng số lớn nhất.
2. Cho $G$ có $n$ đỉnh và các cạnh với chi phí $c(e)$. Đặt $K = 1 + \sum_{e} \lvert c(e) \rvert$, và cho mỗi cạnh trọng số $K - c(e)$. Cho $M$ là một cặp ghép có trọng số lớn nhất. Nếu $M$ có $n / 2$ cạnh, thì nó là một cặp ghép hoàn hảo có chi phí nhỏ nhất. Nếu không, $G$ không có cặp ghép hoàn hảo.
:::

::: proof
*Phần 1.* Các cạnh $vv'$ là một cặp ghép hoàn hảo của $G_2$. Cho $M$ là một cặp ghép của $G$. Lấy $M$ trong bản sao thứ nhất, các cạnh tương ứng trong bản sao thứ hai, và cạnh $vv'$ với mỗi đỉnh $v$ mà $M$ để tự do. Đó là một cặp ghép hoàn hảo $N$ của $G_2$ với chi phí $-w(M)$. Vậy giá trị nhỏ nhất ở vế trái nhiều nhất bằng số ở vế phải.

Bây giờ cho $N$ là một cặp ghép hoàn hảo bất kỳ của $G_2$. Các cạnh của nó trong bản sao thứ nhất tạo thành một cặp ghép $M$ của $G$. Mọi cạnh khác của $N$ có chi phí bằng 0, nên chi phí của $N$ là $-w(M)$. Điều này cho bất đẳng thức còn lại. Nó cũng cho thấy một $N$ tối ưu cho một $M$ tối ưu.

*Phần 2.* Cho $M_1$ và $M_2$ là hai cặp ghép, trong đó $M_2$ có nhiều cạnh hơn $M_1$. Trọng số mới của một cặp ghép bằng $K$ nhân với số cạnh của nó, trừ đi chi phí của nó. Vậy trọng số của $M_2$ trừ đi trọng số của $M_1$ ít nhất bằng
$$
K - c(M_2) + c(M_1) = K - c(M_2 \setminus M_1) + c(M_1 \setminus M_2) \ge K - \sum_{e} \lvert c(e) \rvert = 1 .
$$
Do đó một cặp ghép có trọng số lớn nhất có số cạnh lớn nhất có thể. Nếu $G$ có một cặp ghép hoàn hảo, thì số này là $n/2$. Khi đó $M$ hoàn hảo, và trong các cặp ghép hoàn hảo, vốn đều có trọng số $K n / 2 - c$, nó có chi phí $c$ nhỏ nhất. Nếu $G$ không có cặp ghép hoàn hảo, thì $M$ có ít hơn $n/2$ cạnh.
:::

Trong cả hai phần, các trọng số và chi phí có thể âm, và $G$ có thể có cạnh song song. Kích thước của $K$ nhiều nhất bằng khoảng hai lần kích thước của đầu vào, nên phép chuyển thứ hai không tạo ra các số dài.

Với cách ghép cặp của bốn thị trấn trong @sec:gopt-instance, tổng các chi phí là 34, nên $K = 35$. Các trọng số là 30, 29, 30, 30, 31 và 26 cho AB, AC, AH, BC, BH và CH. Trọng số lớn nhất của hai cặp rời nhau là $29 + 31 = 30 + 30 = 60 = 2 \cdot 35 - 10$, và 10 là chi phí nhỏ nhất của @sec:gopt-instance. Chương 5 cho một thuật toán cho một trong hai bài toán, và như thế nó giải được cả hai.

## Hành trình qua mọi thị trấn

Một người lái xe sẽ hỏi câu hỏi về lộ trình theo cách khác: [[walk|hành trình]] ngắn nhất trên các con đường, bắt đầu và kết thúc ở cùng một thị trấn và ghé mọi thị trấn ít nhất một lần, là hành trình nào? Người lái xe được phép đi qua một thị trấn hai lần. Trong mạng đường ở bên trái của @fig:gopt-closure, điều này là bắt buộc. Thị trấn T chỉ có một con đường, nên trên các con đường không có lộ trình nào.

::: figure fig:gopt-closure {fig=c7-gopt-closure width=0.95}
Bên trái: năm thị trấn với năm con đường và độ dài của chúng. Các mũi tên chỉ hành trình khép kín P, Q, T, Q, R, S, P có độ dài 15, dùng con đường QT hai lần. Bên phải: bao đóng mêtric của mạng này. Mỗi cặp thị trấn có một cạnh mang độ dài của một đường đi ngắn nhất. Các cạnh đậm là lộ trình P, Q, T, R, S, cũng có độ dài 15.
:::

Cho $G$ là một đồ thị liên thông với các chi phí $c(e) \ge 0$. **Bao đóng mêtric của đồ thị** $G$ là [[complete-graph|đồ thị đầy đủ]] trên các đỉnh của $G$. Trong đó, cạnh $uv$ có chi phí $d(u, v)$, là chi phí nhỏ nhất của một đường đi từ $u$ đến $v$ trong $G$.

Các chi phí này thỏa mãn [[triangle-inequality|bất đẳng thức tam giác]] $d(u, w) \le d(u, v) + d(v, w)$, vì một đường đi từ $u$ đến $v$ và một đường đi từ $v$ đến $w$ cho một hành trình từ $u$ đến $w$. Nếu có những chi phí bằng 0, thì hai đỉnh khác nhau có thể có khoảng cách 0. Thuật toán Floyd-Warshall tính mọi khoảng cách với $O(n^3)$ bước.

::: proposition prop:gopt-metric-closure (Hành trình khép kín và lộ trình) {lean="none: Mathlib không có bao đóng mêtric của một đồ thị có trọng số"}
Cho $G$ là một đồ thị liên thông với $n \ge 3$ đỉnh và các chi phí $c(e) \ge 0$.

1. Cho $W$ là một hành trình khép kín trong $G$ ghé mọi đỉnh. Thứ tự của các lần ghé đầu tiên là một lộ trình của bao đóng mêtric, và chi phí của nó nhiều nhất bằng chi phí của $W$.
2. Cho $C$ là một lộ trình của bao đóng mêtric. Thay mỗi cạnh $uv$ của $C$ bằng một đường đi từ $u$ đến $v$ trong $G$ có chi phí $d(u, v)$. Kết quả là một hành trình khép kín trong $G$ ghé mọi đỉnh, và nó có cùng chi phí với $C$.

Vậy chi phí nhỏ nhất của một hành trình khép kín qua mọi đỉnh của $G$ bằng chi phí nhỏ nhất của một lộ trình của bao đóng mêtric.
:::

::: proof
*Phần 1.* Cho $v_1, \dots, v_n$ là các đỉnh theo thứ tự của các lần ghé đầu tiên, trong đó $W$ bắt đầu và kết thúc ở $v_1$. Mỗi đỉnh có mặt đúng một lần trong danh sách này, nên $v_1, \dots, v_n, v_1$ là một lộ trình. Hãy cắt $W$ tại các lần ghé đầu tiên. Đoạn từ $v_i$ đến $v_{i+1}$ là một hành trình trong $G$, và đoạn cuối từ $v_n$ về $v_1$ cũng vậy. Vì các chi phí không âm, một hành trình từ $u$ đến $v$ có chi phí ít nhất $d(u, v)$. Các đoạn hợp lại là $W$. Hãy cộng $n$ bất đẳng thức.

*Phần 2.* Các đường đi nối tiếp được với nhau, vì mỗi đường bắt đầu ở nơi đường trước kết thúc. Hành trình đi qua mọi đỉnh, vì lộ trình đi qua mọi đỉnh. Chi phí của nó là tổng các khoảng cách, tức là chi phí của $C$.

Chỉ có hữu hạn lộ trình, nên chi phí nhỏ nhất $t$ của một lộ trình tồn tại. Theo phần 2, có một hành trình khép kín chi phí $t$ qua mọi đỉnh. Theo phần 1, không hành trình nào như vậy có chi phí nhỏ hơn.
:::

Trong mạng của @fig:gopt-closure, các lần ghé đầu tiên của hành trình P, Q, T, Q, R, S, P có thứ tự P, Q, T, R, S. Lộ trình dùng cặp TR với chi phí 3, thay cho đường đi T, Q, R. Với tám thị trấn, lộ trình ngắn nhất A, B, C, F, G, D, E, H chỉ dùng những cặp là con đường, nên ở đây người lái xe không phải ghé thị trấn nào hai lần.

Điều kiện $c \ge 0$ là cần thiết. Nếu một cạnh có chi phí âm, thì một hành trình có thể đi tới đi lui trên cạnh đó bao nhiêu lần tùy ý, và không có hành trình ngắn nhất. Nếu $G$ không liên thông, thì không có hành trình khép kín nào qua mọi đỉnh, và bao đóng sẽ có những khoảng cách vô hạn.

Một phương pháp cho lộ trình khi có bất đẳng thức tam giác nay trở thành một phương pháp cho hành trình khép kín trong mọi mạng liên thông, và Chương 12 dùng điều này. Nếu hành trình chỉ phải ghé một số thị trấn, thì hãy lấy bao đóng mêtric và chỉ giữ lại các thị trấn đó (@exr:gopt-some-towns).

::: pitfall pit:gopt-ratio-transform (Một phép chuyển có thể làm mất tỉ số)
Phần 2 của @prop:gopt-matching-transform giữ được các nghiệm tối ưu. Nó không giữ được tỉ số. Trong ví dụ với $K = 35$, các cặp AB và CH có trọng số 56, lớn hơn 0.93 lần trọng số lớn nhất 60. Chi phí của chúng là 14 so với 10. Hằng số lớn che đi sự chênh lệch của các chi phí. Với mỗi phép chuyển, hãy kiểm tra xem điều gì xảy ra với những nghiệm chỉ gần tốt nhất.
:::

::: check chk:gopt-transform
1. Với bản đồ có tám thị trấn và mười hai con đường, $G_2$ có bao nhiêu đỉnh và bao nhiêu cạnh?
2. Trong phần 2 của @prop:gopt-matching-transform, cho $G$ là một đường đi có ba cạnh với các chi phí 1, 10 và 1, nhưng đặt $K = 0$. Cặp ghép nào có trọng số lớn nhất?
3. Hãy tính khoảng cách giữa S và T và khoảng cách giữa Q và S trong mạng của @fig:gopt-closure.
:::
