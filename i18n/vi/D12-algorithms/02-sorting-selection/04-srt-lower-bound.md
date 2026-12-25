---
title: "Cận dưới cho các thuật toán sắp xếp dựa trên so sánh"
source: content/D12-algorithms/02-sorting-selection/04-srt-lower-bound.md
source_hash: "c8e1926f"
translator: agent
reviewed_by: ""
---

Sắp xếp trộn và sắp xếp vun đống thực hiện $O(n \log n)$ phép so sánh trong trường hợp xấu nhất, và sắp xếp nhanh thực hiện $O(n \log n)$ phép so sánh theo kỳ vọng. D1 đã chứng minh rằng không thuật toán sắp xếp dựa trên so sánh nào làm tốt hơn trong trường hợp xấu nhất. Mục này chứng minh rằng cũng không thuật toán nào làm tốt hơn khi lấy trung bình, và nó chứng minh một cận chặt hơn cho việc đơn giản hơn là trộn.

## Nhắc lại trường hợp xấu nhất

Chạy một thuật toán sắp xếp dựa trên so sánh trên $n$ khóa phân biệt. Phép so sánh đầu tiên do thuật toán cố định, và mỗi phép so sánh về sau phụ thuộc vào các câu trả lời cho tới lúc đó. Vậy thuật toán là một [[decision-tree|cây quyết định]] (@def:asy-decision-tree): mỗi nút trong hỏi “$a_i \le a_j$?”, và mỗi lá cho thứ tự của đầu ra. Số phép so sánh trên một đầu vào là độ sâu của lá mà đầu vào đó tới.

Hai thứ tự của các khóa tới hai lá khác nhau. Thật vậy, thuật toán thực hiện cùng các bước trên hai đầu vào tới cùng một lá, nên nó sắp xếp lại chúng theo cùng một cách, và cùng một cách sắp xếp lại không thể sắp xếp hai thứ tự khác nhau. Vậy cây có ít nhất $n!$ lá mà các đầu vào tới được. Một cây nhị phân có chiều cao $h$ có nhiều nhất $2^h$ lá, và điều này cho @thm:comparison-lower-bound: một đầu vào nào đó cần ít nhất $\lceil \log_2 n! \rceil$ phép so sánh. Theo @prop:amz-log-factorial, $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$, trong đó $\log_2 e \approx 1.443$.

## Trường hợp trung bình

Số phép so sánh trung bình trên $n!$ thứ tự là độ sâu trung bình của $n!$ lá mà chúng tới. Một cây có ít lá có thể có một lá sâu và nhiều lá nông, nhưng một cây có nhiều lá không thể giữ mọi lá đều nông.

::: theorem thm:srt-average-lower-bound (Cận dưới trong trường hợp trung bình cho sắp xếp)
Cho $T$ là một cây nhị phân có $N \ge 1$ lá, và gọi $D(T)$ là tổng độ sâu của các lá của nó. Khi đó $D(T) \ge N \log_2 N$. Vậy mọi thuật toán sắp xếp dựa trên so sánh, trên một thứ tự ngẫu nhiên đều của $n$ khóa phân biệt, thực hiện trung bình ít nhất $\log_2 n!$ phép so sánh.
:::

::: proof
Ta chứng minh $D(T) \ge N \log_2 N$ bằng quy nạp mạnh theo số nút. Một cây có một nút có $N = 1$ và $D(T) = 0 = 1 \cdot \log_2 1$. Ngược lại, gốc có một hoặc hai cây con. Nếu nó có một cây con $T_1$ thì $T_1$ có cùng $N$ lá, mỗi lá cao hơn một mức, nên $D(T) = D(T_1) + N \ge N \log_2 N$. Nếu nó có hai cây con với $N_1$ và $N_2$ lá, trong đó $N_1 + N_2 = N$, thì mỗi lá trong $T$ sâu hơn một mức so với trong cây con của nó, nên
$$
D(T) = D(T_1) + D(T_2) + N \ge N_1 \log_2 N_1 + N_2 \log_2 N_2 + N .
$$
Hàm $f(x) = x \log_2 x$ lồi trên $x > 0$, vì $f''(x) = 1/(x \ln 2) > 0$. Vậy $f(N_1) + f(N_2) \ge 2 f(N/2) = N \log_2 N - N$, và $D(T) \ge N \log_2 N$.

Với khẳng định thứ hai, xóa khỏi cây quyết định mỗi lá mà không đầu vào nào tới, rồi xóa mỗi nút trong không có lá nào bên dưới. Độ sâu của các lá còn lại không đổi. Cây mới có đúng $N = n!$ lá, mỗi lá cho một thứ tự của các khóa. Số phép so sánh trung bình là $D(T)/N \ge \log_2 N = \log_2 n!$.
:::

::: lean thm:srt-average-lower-bound
:::

@fig:srt-decision-average cho thấy cây của sắp xếp chèn trên ba khóa. Sáu lá của nó có độ sâu trung bình $16/6 \approx 2.67$, và $\log_2 6 \approx 2.58$. Cận $N \log_2 N$ chỉ đạt được khi $N$ là một lũy thừa của 2 và mọi lá có cùng độ sâu.

::: figure fig:srt-decision-average {fig=d12-srt-decision-average width=0.85}
Cây quyết định của sắp xếp chèn trên ba khóa $a, b, c$, với độ sâu của mỗi lá ghi bên dưới lá đó. Hai thứ tự cần 2 phép so sánh và bốn thứ tự cần 3. Giá trị trung bình trên sáu thứ tự là $16/6$, lớn hơn cận $\log_2 6$ của @thm:srt-average-lower-bound.
:::

Vậy sắp xếp trộn, sắp xếp vun đống và sắp xếp nhanh đều chỉ kém cách tốt nhất một hằng số nhân khi lấy trung bình, và sắp xếp trộn gần với hằng số tốt nhất. Trong @fig:srt-opening, nó thực hiện khoảng $n \log_2 n - 1.26 n$ phép so sánh tại $n = 2000$, trong khi $\log_2 2000! \approx n \log_2 n - 1.44 n$. Với $n$ lớn, sắp xếp nhanh thực hiện khoảng $1.39$ lần mức tối ưu, như mục trước đã chỉ ra. Cận dưới đúng với mọi phương pháp quyết định bằng phép so sánh, nên không có chương trình khéo léo nào thoát được nó. Nhưng một phương pháp dùng các khóa như những con số không phải là một cây quyết định gồm các phép so sánh, và @sec:srt-linear sắp xếp nhanh hơn theo cách đó. D1 đã cảnh báo điều này trong @pit:asy-lower-bound-model.

## Số phép so sánh chính xác

Với $n$ nhỏ, có thể so sánh cận trong trường hợp xấu nhất $\lceil \log_2 n! \rceil$ với phương pháp tốt nhất. Các giá trị của nó với $n = 1, \dots, 12$ là
$$
0, 1, 3, 5, 7, 10, 13, 16, 19, 22, 26, 29 .
$$
Chèn nhị phân, tức là tìm vị trí của mỗi khóa mới bằng tìm kiếm nhị phân (@alg:binary-search), thực hiện $\sum_{k=2}^{n} \lceil \log_2 k \rceil$ phép so sánh trong trường hợp xấu nhất, bằng 8 với $n = 5$. [Chèn trộn]{.idx} (merge insertion) của Ford và Johnson [@ford1959] làm tốt hơn. Nó sắp xếp năm khóa với 7 phép so sánh, và nó đạt $\lceil \log_2 n! \rceil$ với mỗi $n \le 11$. Với $n = 12$, cận là 29, nhưng mọi phương pháp cần 30 phép so sánh trong trường hợp xấu nhất [@knuth1998, Section 5.3.1]. Vậy cận đếm không phải lúc nào cũng chính xác.

## Trộn

Trộn hai danh sách đã sắp xếp, mỗi danh sách $n$ khóa, dễ hơn sắp xếp. Phép trộn của D1 (@lem:asy-merge) thực hiện nhiều nhất $2n - 1$ phép so sánh, vì mỗi phép so sánh đưa ra một khóa và khóa cuối không cần phép so sánh nào. Lập luận đếm cho một cận dưới yếu hơn ở đây. Đầu ra được xác định bởi tập các vị trí mà danh sách thứ nhất chiếm trong nó, nên có $\binom{2n}{n}$ đầu ra có thể. Vì $\binom{2n}{n} \le 4^n$, cây quyết định chỉ cần chiều cao $\log_2 \binom{2n}{n} \le 2n$. Cận $\log_2 \binom{2n}{n}$ bằng $2n - O(\log n)$, nhỏ hơn $2n - 1$ một chút. Một lập luận đối thủ lấp khoảng trống này. Thuật toán đặt câu hỏi, và một đối thủ trả lời chúng như đầu vào xấu nhất sẽ trả lời, mà không cố định đầu vào từ trước.

::: proposition prop:srt-merge-lower-bound (Trộn cần 2n − 1 phép so sánh) {lean="none: chứng minh là một lập luận đối thủ trên các phép so sánh của một thuật toán trộn, mà thư viện này chưa có mô hình cho các thuật toán như vậy"}
Mọi phương pháp so sánh trộn hai danh sách đã sắp xếp $a_1 < \dots < a_n$ và $b_1 < \dots < b_n$ gồm các khóa phân biệt đều thực hiện ít nhất $2n - 1$ phép so sánh trên một đầu vào nào đó.
:::

::: proof
Đối thủ trả lời mỗi câu hỏi như với đầu vào mà thứ tự sau khi trộn là
$$
a_1 < b_1 < a_2 < b_2 < \dots < a_n < b_n .
$$
Ta chứng minh rằng phương pháp phải hỏi về mỗi cặp trong $2n - 1$ cặp kề nhau của thứ tự này: $(a_k, b_k)$ với $1 \le k \le n$ và $(b_k, a_{k+1})$ với $1 \le k < n$. Giả sử nó không bao giờ so sánh một cặp kề nhau $u, v$ nào đó. Một trong hai phần tử thuộc danh sách thứ nhất và phần tử kia thuộc danh sách thứ hai. Đổi giá trị của $u$ và $v$ cho nhau. Không có khóa nào khác nằm giữa chúng, nên cả hai danh sách vẫn được sắp xếp. Mỗi phép so sánh $u$ hoặc $v$ với một khóa thứ ba $w$ có cùng câu trả lời như trước, vì $w$ nhỏ hơn cả hai hoặc lớn hơn cả hai. Vậy phương pháp hỏi cùng các câu hỏi trên đầu vào mới, nhận cùng các câu trả lời, và cho cùng đầu ra. Nhưng các đầu ra đúng của hai đầu vào khác nhau ở thứ tự của $u$ và $v$. Vậy phương pháp sai trên một trong hai đầu vào. Do đó nó so sánh cả $2n - 1$ cặp.
:::

Vậy phép trộn của D1 là tối ưu cho các danh sách có độ dài bằng nhau. Với các danh sách có độ dài khác nhau, như một khóa và $n$ khóa, tìm kiếm nhị phân với $\lceil \log_2 (n + 1) \rceil$ phép so sánh tốt hơn nhiều so với một phép trộn. Các phương pháp tốt nhất cho danh sách $m$ khóa và danh sách $n$ khóa nằm giữa hai trường hợp này [@knuth1998, Section 5.3.2].

::: check chk:srt-lower-bound
1. Tính $\lceil \log_2 6! \rceil$ và $\lceil \log_2 7! \rceil$.
2. Một cây nhị phân có 5 lá. Tổng nhỏ nhất có thể của độ sâu các lá là bao nhiêu? So sánh nó với $5 \log_2 5$.
3. Viết ra ba cặp kề nhau mà đối thủ buộc phải so sánh khi $n = 2$.
:::
