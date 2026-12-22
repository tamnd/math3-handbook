---
title: Dãy nhào trộn
source: content/N10-dynamical-systems/07-logistic-family/07-logi-kneading.md
source_hash: "384ffd2e"
translator: agent
reviewed_by: ""
---

Các chu trình siêu ổn định của @sec:logi-feigenbaum, và các chu kỳ xuất hiện khi $\mu$ tăng, phụ thuộc vào thứ tự của các điểm dọc theo khoảng và hầu như không phụ thuộc vào gì khác. Mục này ghi lại thứ tự đó bằng các từ trên ba chữ cái. Ý tưởng này bắt nguồn từ Metropolis, Stein và Stein [@metropolis1973], những người phát hiện rằng các chu trình siêu ổn định của nhiều họ xuất hiện theo cùng một thứ tự. Milnor và Thurston xây dựng một lý thuyết dựa trên nó [@milnor1988].

## Ánh xạ đơn đỉnh và hành trình

::: definition def:logi-unimodal (Ánh xạ đơn đỉnh)
Một ánh xạ liên tục $f : [0, 1] \to [0, 1]$ là một **ánh xạ đơn đỉnh** nếu $f(0) = f(1) = 0$ và có một điểm $c \in (0, 1)$ sao cho $f$ tăng ngặt trên $[0, c]$ và giảm ngặt trên $[c, 1]$. Điểm $c$ là *điểm ngoặt* của nó.
:::

Với $0 < \mu \le 4$ ánh xạ logistic $f_\mu$ là đơn đỉnh với $c = \frac12$. Ánh xạ lều của @prop:orb-tent-logistic cũng vậy, và $\mu \sin(\pi x)$ với $0 < \mu \le 1$ cũng vậy. Một ánh xạ đơn đỉnh gấp khoảng một lần: nó kéo giãn $[0, c]$ và $[c, 1]$ phủ lên cùng một khoảng $[0, f(c)]$, khoảng thứ hai bị đảo ngược.

*Hành trình* của một điểm $x$ là dãy $A(x) = A_0 A_1 A_2 \ldots$ với
$$ A_k = \begin{cases} L & \text{nếu } f^k(x) < c , \\ C & \text{nếu } f^k(x) = c , \\ R & \text{nếu } f^k(x) > c . \end{cases} $$ {#eq:logi-itinerary}
Nếu $f^k(x) = c$, hành trình dừng tại chữ $C$, vì quỹ đạo của $c$ có tên riêng của nó.

::: definition def:logi-kneading (Dãy nhào trộn)
**Dãy nhào trộn** $K(f)$ của một ánh xạ đơn đỉnh $f$ là hành trình $A(f(c))$ của giá trị tới hạn $f(c)$.
:::

Chẳng hạn, tại $\mu = s_1 = 1 + \sqrt5$ quỹ đạo của $\frac12$ là một chu trình $2$ điểm, $f(\frac12) > \frac12$ và $f^2(\frac12) = \frac12$, nên $K(f_{s_1}) = RC$. Tại $\mu = 4$ quỹ đạo của $\frac12$ là $\frac12, 1, 0, 0, \ldots$, nên $K(f_4) = RLLL\ldots$. Một tham số siêu ổn định chu kỳ $m$ có dãy nhào trộn gồm $m$ chữ cái kết thúc bằng $C$.

## Thứ tự của các hành trình

Nhánh $R$ đảo ngược thứ tự của các điểm, và các hành trình được sắp thứ tự sao cho tôn trọng điều này. Ta sắp thứ tự các chữ cái bởi $L < C < R$.

::: definition def:logi-parity-order (Thứ tự từ điển theo tính chẵn lẻ)
Cho $A \ne B$ là hai hành trình, và cho $k$ là chỉ số đầu tiên với $A_k \ne B_k$. Khi đó $A \prec B$ nếu hoặc phần chung $A_0 \ldots A_{k-1}$ chứa một số chẵn chữ $R$ và $A_k < B_k$, hoặc số chữ đó lẻ và $A_k > B_k$.
:::

Chẳng hạn, $RLR\ldots \prec RLL\ldots$: phần chung $RL$ có một chữ $R$, nên chữ thứ ba lớn hơn cho từ nhỏ hơn.

::: proposition prop:logi-itinerary-order (Hành trình là đơn điệu)
Cho $f$ đơn đỉnh và $x < y$. Khi đó $A(x) \preceq A(y)$.
:::

::: proof
Nếu $A(x) = A(y)$ thì không có gì để chứng minh. Nếu không, cho $k$ là chỉ số đầu tiên với $A_k(x) \ne A_k(y)$. Ta chứng tỏ bằng quy nạp theo $i \le k$ rằng $f^i$ đơn điệu ngặt trên $[x, y]$, tăng khi và chỉ khi $A_0 \ldots A_{i-1}$ có một số chẵn chữ $R$. Với $i = 0$ điều này đúng. Cho $i < k$. Vì $f^i$ đơn điệu ngặt, $f^i(x) \ne f^i(y)$, nên chữ chung $A_i$ không phải là $C$. Do đó $f^i(x)$ và $f^i(y)$ nằm cùng một phía của $c$, và khoảng giữa chúng, tức là $f^i([x, y])$, cũng vậy. Trên phía đó $f$ tăng ngặt với chữ $L$ và giảm ngặt với $R$, điều này cho khẳng định với $i + 1$.

Bây giờ cho phần chung có một số chẵn chữ $R$. Khi đó $f^k(x) < f^k(y)$, nên $A_k(x) \le A_k(y)$, và vì các chữ khác nhau, $A_k(x) < A_k(y)$. Điều này có nghĩa là $A(x) \prec A(y)$. Với một số lẻ, $f^k(x) > f^k(y)$ và $A_k(x) > A_k(y)$, điều này lại có nghĩa là $A(x) \prec A(y)$.
:::

Mọi điểm $y$ của khoảng thỏa mãn $f(y) \le f(c)$, nên $A(f(y)) \preceq K(f)$ theo mệnh đề. Hành trình $A(f^k(y))$ là $A(y)$ bỏ đi $k$ chữ đầu tiên. Vậy mọi hành trình, khi bỏ đi ít nhất một chữ, đều nhiều nhất là $K(f)$. Dãy nhào trộn là hành trình lớn nhất mà ánh xạ cho phép sau một bước, và nó ràng buộc mọi hành trình khác. Milnor và Thurston xây dựng trên điều này một lý thuyết, trong đó dãy nhào trộn xác định phần lớn tổ hợp của ánh xạ [@milnor1988].

## Nhào trộn trong họ logistic

@fig:logi-kneading cho thấy mười hai chữ đầu tiên của $K(f_\mu)$ với $2.9 \le \mu \le 4$. Một chữ chỉ có thể thay đổi tại nơi $f_\mu^k(\frac12) = \frac12$, tức là tại một tham số siêu ổn định, vì $f_\mu^k(\frac12)$ phụ thuộc liên tục vào $\mu$.

::: figure fig:logi-kneading {fig=n10-logi-kneading panels=1 width=1.0}
Dãy nhào trộn của $f_\mu$ với $2.9 \le \mu \le 4$. Hàng $k$, đếm từ trên xuống, cho thấy phía của $\frac12$ mà $f_\mu^k(\frac12)$ nằm trên đó: $R$ có màu nhấn, $L$ màu nhạt. Các tham số siêu ổn định $s_1$, $s_2$, $s_3$ của thác và tham số siêu ổn định chu kỳ ba được đánh dấu. Hàng đầu tiên là $R$ trên toàn bộ, vì $f_\mu(\frac12) = \frac{\mu}{4} > \frac12$ với $\mu > 2$.
:::

::: theorem thm:logi-monotone-kneading (Tính đơn điệu của nhào trộn)
Khi $\mu$ tăng từ $2$ tới $4$, dãy nhào trộn $K(f_\mu)$ không giảm theo thứ tự của @def:logi-parity-order. Tập các chu kỳ của $f_\mu$ chỉ tăng thêm theo $\mu$.
:::

Định lý là của Milnor và Thurston [@milnor1988]. Chứng minh của họ dùng giải tích phức, và ta không trình bày nó. Phát biểu này sai với một số họ đơn đỉnh khác, trong đó các chu trình có thể xuất hiện rồi lại biến mất.

Cùng với @thm:logi-sharkovskii, định lý sắp thứ tự lần xuất hiện đầu tiên của mỗi chu kỳ. Tập các chu kỳ của $f_\mu$ là một đuôi của thứ tự Sharkovskii, và đuôi đó lớn dần theo $\mu$. Vậy các chu kỳ $1, 2, 4, 8, \ldots$ xuất hiện trước, trong thác. Rồi đến các chu kỳ $2^a m$ với $a \ge 1$ và $m \ge 3$ lẻ, các lũy thừa $2^a$ lớn hơn trước, và sau cùng là các chu kỳ lẻ, từ lớn tới nhỏ. Chu kỳ $3$ xuất hiện sau cùng, tại $\mu = 1 + \sqrt8$.

Các từ siêu ổn định của thác tuân theo một quy tắc. Viết dãy nhào trộn tại $s_n$ là $W_n C$, vậy $W_1 = R$, $W_2 = RLR$ và $W_3 = RLRRRLR$. Khi đó
$$ W_{n+1} = W_n \, x \, W_n , $$ {#eq:logi-doubling-word}
trong đó chữ $x \in \{ L, R \}$ được chọn sao cho $W_n x$ chứa một số lẻ chữ $R$. Với $W_1 = R$ chữ đó là $x = L$, và với $W_2 = RLR$ nó là $x = R$. Từ tại $s_4$ là $RLRRRLRLRLRRRLRC$, và chương trình của @alg:logi-superstable xác nhận điều đó. Chu trình siêu ổn định chu kỳ $3$, tại $\mu = 3.8319$, có từ $RLC$. Cùng quy tắc đó, bắt đầu từ $W = RL$, cho $RLLRLC$, từ của chu trình siêu ổn định chu kỳ $6$ trong cửa sổ chu kỳ ba, tại $\mu = 3.8446$.

Dãy nhào trộn cũng dẫn ra ngoài $\mu = 4$. Với $\mu > 4$ ánh xạ đưa một khoảng ở giữa ra ngoài $[0, 1]$, các điểm ở lại tạo thành một tập Cantor, và mọi dãy gồm $L$ và $R$ là hành trình của đúng một điểm trong số đó. Chương 8 nghiên cứu các ánh xạ loại này qua phép dịch trên các dãy.

::: check chk:logi-kneading
1. Trong thứ tự của @def:logi-parity-order, từ nào lớn hơn, $RRL\ldots$ hay $RRR\ldots$? Và $RLLR\ldots$ hay $RLLL\ldots$?
2. Chứng tỏ rằng $K(f_\mu) = RRR\ldots$ với $2 < \mu \le 3$.
3. Dùng @eq:logi-doubling-word để tìm $W_4$ từ $W_3$.
:::
