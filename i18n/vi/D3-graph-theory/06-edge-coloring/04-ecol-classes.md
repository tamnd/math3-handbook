---
title: Lớp một và lớp hai
source: content/D3-graph-theory/06-edge-coloring/04-ecol-classes.md
source_hash: "6af33fe2"
translator: agent
reviewed_by: ""
---

Theo định lý Vizing, $\chi'(G)$ nhận một trong hai giá trị. Điều này chia các đồ thị đơn thành hai lớp.

::: definition def:ecol-class (Lớp một và lớp hai)
Một đồ thị đơn $G$ có ít nhất một cạnh thuộc **lớp một** nếu $\chi'(G) = \Delta(G)$, và thuộc **lớp hai** nếu $\chi'(G) = \Delta(G) + 1$.
:::

::: lean def:ecol-class
:::

Các đồ thị hai phía thuộc lớp một theo @thm:ecol-konig. Theo @prop:col-round-robin, $K_n$ thuộc lớp một khi $n$ chẵn và thuộc lớp hai khi $n$ lẻ. Các chu trình lẻ thuộc lớp hai. Một đồ thị $r$-chính quy thuộc lớp một khi và chỉ khi nó có một phân tích 1-nhân tử, vì khi đó mỗi lớp màu của một cách tô màu cạnh bằng $r$ màu là một cặp ghép hoàn hảo.

## Quá nhiều cạnh

Lý do đơn giản nhất để thuộc lớp hai là một phép đếm. Một cặp ghép trong một đồ thị có $n$ đỉnh có nhiều nhất $\lfloor n/2 \rfloor$ cạnh.

::: definition def:ecol-overfull (Đồ thị quá đầy)
Một đồ thị $G$ có $n$ đỉnh và $m$ cạnh là một **đồ thị quá đầy** nếu $m > \Delta(G) \lfloor n/2 \rfloor$.
:::

::: lean def:ecol-overfull
:::

Một đồ thị quá đầy có một số lẻ đỉnh, vì khi $n$ chẵn tổng các bậc cho $2m \le \Delta n$.

::: theorem thm:ecol-overfull (Đồ thị quá đầy thuộc lớp hai) {lean="none: needs the chromatic index and a count of color classes; the proof is long"}
Cho $G$ là một đồ thị đơn. Nếu $G$ có một đồ thị con quá đầy $H$ với $\Delta(H) = \Delta(G)$, thì $G$ thuộc lớp hai. Nói riêng, mọi đồ thị chính quy có một số lẻ đỉnh đều thuộc lớp hai.
:::

::: proof
Một cách tô màu cạnh của $G$ bằng $\Delta(G)$ màu thu hẹp thành một cách tô của $H$ bằng $\Delta(H)$ màu. Các lớp màu của nó là $\Delta(H)$ cặp ghép của $H$, mỗi cặp ghép có nhiều nhất $\lfloor n_H/2 \rfloor$ cạnh. Chúng không thể phủ nhiều hơn $\Delta(H) \lfloor n_H/2 \rfloor$ cạnh, ít hơn số cạnh của $H$. Với khẳng định thứ hai, một đồ thị $r$-chính quy có $n$ đỉnh, $n$ lẻ, có $rn/2 > r(n-1)/2$ cạnh, nên nó quá đầy.
:::

@fig:ecol-overfull cho hai đồ thị quá đầy. Đồ thị thứ hai không chính quy.

::: figure fig:ecol-overfull {fig=d3-ecol-overfull width=0.65}
Hai đồ thị quá đầy có năm đỉnh, nên các cặp ghép có nhiều nhất hai cạnh. $K_5$ có $\Delta = 4$ và 10 cạnh. $K_4$ với một cạnh được chia đôi có $\Delta = 3$ và 7 cạnh.
:::

Nhiều đồ thị lớp hai là quá đầy hoặc chứa một đồ thị con quá đầy có cùng bậc lớn nhất. Đồ thị Petersen không quá đầy: nó có $n = 10$, $\Delta = 3$ và $15 = 3 \cdot 5$ cạnh. Cần một lập luận khác.

## Đồ thị Petersen

Chương 3 đã hứa rằng đồ thị Petersen không có phân tích 1-nhân tử. Một đồ thị bậc ba thuộc lớp một khi và chỉ khi nó có một phân tích 1-nhân tử.

::: theorem thm:ecol-petersen-class-two (Đồ thị Petersen thuộc lớp hai) {lean="none: D1 has the Petersen graph, but a check of all edge colorings with three colors by decide is too slow"}
Đồ thị Petersen $P$ có $\chi'(P) = 4$.
:::

::: proof
Giả sử $P$ có một cách tô màu cạnh bằng ba màu. Mỗi lớp màu là một cặp ghép. Mỗi đỉnh có bậc 3 và gặp cả ba màu, nên mỗi lớp là một cặp ghép hoàn hảo. Hợp của hai lớp là một đồ thị con bao trùm 2-chính quy mà các chu trình của nó luân phiên giữa hai màu, nên các chu trình này chẵn.

Bây giờ lấy một đồ thị con bao trùm 2-chính quy bất kỳ $Q$ của $P$. Nó là hợp của các chu trình rời nhau với tổng cộng 10 đỉnh. Đồ thị Petersen không có chu trình độ dài 3 hay 4, vì chu vi vòng của nó là 5 (@exr:vcol-petersen-girth). Nó không có chu trình độ dài 10, vì nó không Hamilton (@thm:ham-petersen). Một chu trình độ dài 6 trở lên sẽ để lại nhiều nhất 4 đỉnh cho các chu trình khác, quá ít. Vậy $Q$ gồm hai chu trình độ dài 5, là các chu trình lẻ. Điều này mâu thuẫn với đoạn thứ nhất.
:::

@exr:ecol-petersen-parity cho một chứng minh thứ hai bằng một phép đếm chẵn lẻ. Phép tìm kiếm trong `examples/D3/edgecolor` xác nhận kết quả: `ChromaticIndex` thử mọi cách tô màu 15 cạnh bằng ba màu và không tìm được cách nào.

## Snark

Một đồ thị bậc ba có cầu không có phân tích 1-nhân tử (@prop:fctr-bridge-no-matching), nên nó thuộc lớp hai vì một lý do tầm thường. Các đồ thị bậc ba lớp hai không có cầu thì hiếm và có một tên riêng.

::: definition def:ecol-snark (Snark)
Một **snark** là một đồ thị bậc ba không có cầu và thuộc lớp hai.
:::

::: lean def:ecol-snark
:::

Đồ thị Petersen là snark nhỏ nhất. Một số tác giả còn đòi chu vi vòng ít nhất là 5 và độ liên thông cao hơn, để loại các snark được dựng từ các snark nhỏ hơn theo những cách hiển nhiên. J. Petersen tìm ra đồ thị của ông năm 1898 cho mục đích này [@petersen1898]. Nó cho thấy một đồ thị bậc ba không có cầu không nhất thiết có ba cặp ghép hoàn hảo rời nhau, dù nó có một cặp ghép hoàn hảo theo định lý của ông (@thm:match-petersen). Trong nhiều thập kỷ người ta chỉ biết rất ít snark. R. Isaacs dựng các họ vô hạn năm 1975 [@isaacs1975], và M. Gardner đặt tên cho chúng năm 1976 theo sinh vật khó tìm trong một bài thơ của Lewis Carroll.

Theo @sec:ecol-tait, định lý bốn màu nói rằng không snark nào là phẳng. Snark cũng khó nhận ra.

::: theorem thm:ecol-holyer (Holyer) {lean="none: NP-completeness needs a model of computation and reductions, which Mathlib does not have"}
Bài toán quyết định một đồ thị bậc ba có một cách tô màu cạnh bằng ba màu hay không là NP-đầy đủ.
:::

I. Holyer chứng minh điều này năm 1981 bằng một phép quy dẫn từ bài toán thỏa được [@holyer1981]. Vậy không có thuật toán nào đã biết quyết định lớp của một đồ thị trong thời gian đa thức, và không có thuật toán như vậy trừ khi $P = NP$. Định lý Vizing cho một cách tô màu chỉ hơn cách tốt nhất một màu, và thuật toán Misra-Gries tìm ra nó nhanh chóng. Màu cuối cùng mới là màu khó.

::: check chk:ecol-classes
1. Bánh xe $W_5$, với năm đỉnh vành và một đỉnh tâm, thuộc lớp một hay lớp hai? Còn $W_4$ thì sao?
2. Chứng minh rằng $K_{2n+1}$ bỏ đi $n - 1$ cạnh bất kỳ là quá đầy.
3. $K_4$ có quá đầy không? $K_4$ thuộc lớp nào, và $K_4$ với một cạnh được chia đôi thuộc lớp nào?
:::
