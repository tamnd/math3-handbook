---
title: Tính các giá trị Grundy
source: content/D11-olympiad-combinatorics/12-games/06-cgt-computing.md
source_hash: "bc85d60f"
translator: agent
reviewed_by: ""
---

Định lý Sprague-Grundy biến một trò chơi thành một danh sách số. Để dùng nó, ta phải tìm ra các giá trị, và với phần lớn các trò chơi, chưa có công thức nào. Mục này cho thấy ba kết cục thường gặp. Các giá trị của một trò chơi trừ luôn lặp lại theo một chu kỳ. Các giá trị của Kayles lặp lại sau một đoạn đầu dài không đều. Các thế P của trò chơi Wythoff tuân theo một công thức với tỉ số vàng, dù bản thân các giá trị thì không.

## Trò chơi trừ có tính tuần hoàn

Trong Mục 1, các thế P của trò chơi trừ với $S = \{1, 3, 4\}$ lặp lại với chu kỳ 7. Các giá trị cũng lặp lại: chúng là $0, 1, 0, 1, 2, 3, 2$ rồi lại như vậy. Bổ đề tiếp theo chỉ ra rằng mọi $S$ hữu hạn đều cho các giá trị lặp lại từ một điểm nào đó trở đi.

::: lemma lem:cgt-subtraction-period (Trò chơi trừ có tính tuần hoàn)
Cho $S$ là một tập hữu hạn khác rỗng các số nguyên dương, và cho $m$ là phần tử lớn nhất của nó. Các giá trị Grundy của trò chơi trừ với $S$ cuối cùng tuần hoàn: có $n_0 \ge 0$ và $p \ge 1$ với $\mathcal{G}(n + p) = \mathcal{G}(n)$ với mọi $n \ge n_0$.
:::

::: proof
Một đống có nhiều nhất $|S|$ lựa chọn, nên mex trong @eq:cgt-grundy nhiều nhất là $|S|$. Do đó mọi giá trị đều nằm trong $\{0, 1, \dots, |S|\}$.

Với $n \ge 0$, cho cửa sổ $w_n$ là danh sách $(\mathcal{G}(n), \mathcal{G}(n + 1), \dots, \mathcal{G}(n + m - 1))$. Các lựa chọn của đống $n + m$ là các đống $n + m - s$ với $s \in S$, và chúng đều nằm trong cửa sổ $w_n$. Vậy $\mathcal{G}(n + m)$ là một hàm của $w_n$, cùng một hàm với mọi $n$. Kết quả là cửa sổ $w_{n + 1}$ là một hàm của $w_n$.

Có nhiều nhất $(|S| + 1)^m$ cửa sổ, nên theo nguyên lý chuồng bồ câu, $w_i = w_j$ với một $i < j$ nào đó. Cho $p = j - i$. Theo quy nạp theo $t$, $w_{i + t} = w_{j + t}$ với mọi $t \ge 0$, vì mỗi cửa sổ là cùng một hàm của cửa sổ trước nó. So sánh các phần tử đầu tiên cho $\mathcal{G}(n + p) = \mathcal{G}(n)$ với mọi $n \ge i$.
:::

Chứng minh cho một cận lớn cho chu kỳ, nhưng nó cũng cho một phép thử. Khi hai cửa sổ độ dài $m$ trùng nhau, các giá trị lặp lại từ đó trở đi. Với $S = \{1, 3, 4\}$, các cửa sổ $w_0$ và $w_7$ đều là $(0, 1, 0, 1)$, nên chu kỳ 7 đúng với mọi đống, và phép kiểm tra trong Mục 1 là đầy đủ. @exr:cgt-sub-25 và @exr:cgt-grundy-code dùng cùng phép thử đó, và @exr:cgt-two-moves tìm các thế P của mọi trò chơi có hai nước đi.

## Kayles

Trong Kayles, một hàng $n$ con ki đứng thẳng hàng. Một nước đi làm đổ một con ki, hoặc hai con ki đứng cạnh nhau. Người làm đổ con ki cuối cùng thắng. Một nước đi có thể tách hàng thành hai hàng ngắn hơn, nên một thế là một tổng các hàng, và định lý Sprague-Grundy áp dụng được.

Viết $K(n)$ cho giá trị của một hàng $n$ con ki. Một nước đi làm đổ $t$ con ki, với $t \in \{1, 2\}$, để lại một hàng $a$ con ki và một hàng $n - t - a$ con ki, trong đó $0 \le a \le n - t$. Vậy
$$ K(n) = \operatorname{mex} \{ K(a) \oplus K(n - t - a) : t \in \{1, 2\}, \ 0 \le a \le n - t \} . $$ {#eq:cgt-kayles}
Đây là quy tắc mà hàm Go Kayles đưa cho @alg:cgt-grundy. Các giá trị đầu tiên là
$$ 0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6, 4, 1, 2, 7, 1, 4, 3, 2, 1, 4, 6, 7 , $$
với $n = 0, 1, \dots, 23$. Mọi $K(n)$ với $n \ge 1$ đều dương, nên người đi trước thắng mọi hàng. Điều này cũng có một chứng minh ngắn bằng một chiến lược ghép cặp, @exr:cgt-kayles-first. Các giá trị cho biết nhiều hơn: chúng cho ta biết cách thắng một thế có nhiều hàng, và chúng chỉ ra những nước đi thắng mà chiến lược ghép cặp bỏ sót.

@fig:cgt-kayles cho thấy một hàng 11 con ki. Ở đây $K(11) = 6$. Nước đi đối xứng làm đổ con ki ở giữa và để lại hai hàng 5. Hình cho thấy một nước đi thắng khác: nó làm đổ các con ki 4 và 5 và để lại các hàng 3 và 6, với $K(3) \oplus K(6) = 3 \oplus 3 = 0$.

::: figure fig:cgt-kayles {fig=d11-cgt-kayles}
Trên: một hàng 11 con ki. Nước đi làm đổ các con ki 4 và 5, đứng cạnh nhau, và để lại các hàng 3 và 6 con ki. Dưới: các giá trị $K(n)$ với $n = 0$ đến $83$, viết thành các hàng 12, để $K(n)$ và $K(n + 12)$ đứng thẳng hàng trên dưới. Một ô được tô đậm khi giá trị của nó khác giá trị ở hàng cuối của cột đó. Có 14 ô được tô đậm, và ô cuối cùng trong số đó là $n = 70$.
:::

R. K. Guy và C. A. B. Smith tính các giá trị này năm 1956 [@guy1956]. Trong hình, các giá trị ổn định thành một chu kỳ 12, và họ chứng minh rằng điều này tiếp diễn mãi mãi: $K(n + 12) = K(n)$ với mọi $n \ge 71$. Một phép tính hữu hạn có thể chứng minh một khẳng định như vậy. Lý do là một hàng dài tách thành hai hàng, và ít nhất một trong hai vẫn dài. Vậy khi chu kỳ đúng trên một đoạn đủ dài, nó tiếp tục sang hàng tiếp theo. @exr:cgt-kayles-period phát biểu phép thử và yêu cầu chứng minh nó. Chương trình trong examples/D11/grundy tính các giá trị đến 2000 và kiểm tra chu kỳ trên khoảng đó.

Không phải mọi trò chơi loại này đều được biết là tuần hoàn. Với nhiều trò chơi cùng kiểu, người ta đã tính hàng triệu giá trị mà không tìm thấy chu kỳ, và chưa ai chứng minh được rằng các giá trị không tuần hoàn.

## Trò chơi Wythoff

Trong trò chơi Wythoff có hai đống. Một nước đi lấy một số dương bất kỳ viên sỏi từ một đống, hoặc cùng một số dương viên sỏi từ cả hai đống. Người lấy viên sỏi cuối cùng thắng. Ta viết một thế dưới dạng cặp $(a, b)$ và vẽ nó như một điểm của lưới. Một nước đi đi sang trái, đi xuống, hoặc đi chéo xuống về bên trái, như ở bên phải của @fig:cgt-wythoff.

Tính bằng tay, các thế P đầu tiên là $(0, 0)$, $(1, 2)$, $(3, 5)$, $(4, 7)$, $(6, 10)$ và $(8, 13)$, cùng các ảnh đối xứng của chúng. Trong mỗi cặp, hai phần tử khác nhau $k$, số thứ tự của cặp, và phần tử nhỏ hơn là số nhỏ nhất chưa được dùng trước đó. W. A. Wythoff tìm ra một công thức cho các cặp này năm 1907 [@wythoff1907]. Nó dùng [[golden-ratio|tỉ số vàng]] $\phi = (1 + \sqrt{5})/2$ của @def:golden-ratio, với $\phi^2 = \phi + 1$.

::: lemma lem:cgt-beatty (Hai dãy lấp đầy các số nguyên dương)
Cho $a_k = \lfloor k \phi \rfloor$ và $b_k = \lfloor k \phi^2 \rfloor$. Khi đó $b_k = a_k + k$, và mỗi số nguyên dương bằng đúng một trong các số $a_k$ và $b_k$ với $k \ge 1$.
:::

::: proof
Vì $\phi^2 = \phi + 1$ và $k$ là số nguyên, $\lfloor k \phi^2 \rfloor = \lfloor k \phi \rfloor + k$.

Với khẳng định thứ hai, ta đếm. Cho $N \ge 1$. Vì $\phi$ vô tỉ, $k \phi \ne N$ với $k \ge 1$, nên $\lfloor k \phi \rfloor < N$ đúng khi $k \phi < N$, tức là khi $k < N / \phi$. Có $\lfloor N / \phi \rfloor$ số $k \ge 1$ như vậy. Tương tự, có $\lfloor N / \phi^2 \rfloor$ số $b_k$ với $k \ge 1$ nhỏ hơn $N$. Ta có $1/\phi + 1/\phi^2 = (\phi + 1)/\phi^2 = 1$. Các số $N/\phi$ và $N/\phi^2$ vô tỉ và có tổng bằng $N$, nên phần lẻ của chúng có tổng bằng 1. Vậy số các số hạng nhỏ hơn $N$ là
$$ \lfloor N / \phi \rfloor + \lfloor N / \phi^2 \rfloor = N - 1 . $$
Điều này đúng với mọi $N \ge 1$. So sánh $N$ và $N + 1$ cho thấy đúng một số hạng, đếm cả lặp lại, bằng $N$.
:::

::: proposition prop:cgt-wythoff (Các thế P của trò chơi Wythoff)
Các thế P của trò chơi Wythoff là các cặp $(a_k, b_k)$ và $(b_k, a_k)$ với $k \ge 0$.
:::

::: proof
Cho $W$ là tập các cặp này. Ta kiểm tra hai điều kiện của Mục 1. Ta dùng ba sự kiện. Cặp số $k$ có hiệu $b_k - a_k = k$, nên các cặp khác nhau có hiệu khác nhau. Mỗi số nguyên dương xuất hiện trong đúng một cặp của $W$, không kể thứ tự, theo @lem:cgt-beatty. Và 0 chỉ xuất hiện trong $(0, 0)$.

*Không nước đi nào dẫn từ $W$ tới $W$.* Một nước đi từ $(a_k, b_k)$ lấy từ một đống thì giữ nguyên phần tử kia. Nếu phần tử được giữ nguyên dương, cặp duy nhất của $W$ có phần tử này ở vị trí này là chính $(a_k, b_k)$. Một nước đi lấy từ cả hai đống giữ nguyên hiệu $k$, và cặp duy nhất của $W$ có hiệu $b - a = k$ lại là $(a_k, b_k)$. Nếu $k = 0$ thì không có nước đi nào. Các cặp $(b_k, a_k)$ cũng vậy, với hai đống đổi chỗ cho nhau.

*Từ mỗi thế ngoài $W$, có một nước đi dẫn vào $W$.* Cho $(x, y) \notin W$. Vì $W$ đối xứng, ta có thể giả sử $x \le y$. Nếu $x = 0$, thì $y > 0$, và ta lấy hết $y$. Nếu không, $x$ bằng $a_k$ hoặc bằng $b_k$ với đúng một $k \ge 1$.

- Nếu $x = b_k$, giảm $y$ xuống $a_k$. Đây là một nước đi, vì $a_k < b_k \le y$, và nó đạt tới $(b_k, a_k)$.
- Nếu $x = a_k$ và $y > b_k$, giảm $y$ xuống $b_k$.
- Nếu $x = a_k$ và $y < b_k$, cho $d = y - x$. Khi đó $0 \le d < k$, nên $a_d < a_k$. Lấy $a_k - a_d$ từ cả hai đống. Nước đi này đạt tới $(a_d, a_d + d) = (a_d, b_d)$.

Trường hợp $x = a_k$ và $y = b_k$ không thể xảy ra, vì $(x, y) \notin W$.
:::

::: figure fig:cgt-wythoff {fig=d11-cgt-wythoff}
Trái: các thế P của trò chơi Wythoff với cả hai đống nhiều nhất 20. Chúng nằm gần hai đường nét đứt có hệ số góc $\phi$ và $1/\phi$ đi qua gốc tọa độ. Phải: thế $(6, 5)$ và ba hướng đi của nó. Các chấm rỗng là các thế P. Nước đi sang trái đạt tới $(3, 5)$ và thắng, nước đi chéo tới $(2, 1)$ cũng vậy.
:::

Mệnh đề cho các thế P nhưng không cho các giá trị khác. Một thế của trò chơi Wythoff không phải là một đống Nim, và các giá trị Grundy của lưới chưa có công thức nào được biết. @exr:cgt-wythoff-mex tính một góc của bảng.

::: check chk:cgt-computing
1. Trong trò chơi trừ với $S = \{1, 2, 3\}$, tìm giá trị của các đống từ 0 đến 8, và hai cửa sổ bằng nhau có độ dài 3.
2. Dùng các giá trị của Kayles để tìm một nước đi thắng trong một thế có hai hàng, gồm 4 và 7 con ki.
3. Tính $a_k$ và $b_k$ với $k = 6$ và $k = 7$, và kiểm tra rằng $b_k - a_k = k$.
4. Trong trò chơi Wythoff, tìm một nước đi thắng từ $(4, 6)$.
:::
