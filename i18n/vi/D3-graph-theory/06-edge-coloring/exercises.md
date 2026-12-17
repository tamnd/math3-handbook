---
title: Bài tập
source: content/D3-graph-theory/06-edge-coloring/exercises.md
source_hash: "f5c1fd4c"
translator: agent
reviewed_by: ""
---

::: exercise exr:ecol-small {level=1 compute=true}
Tìm chỉ số sắc của chu trình $C_n$, của hình sao $K_{1,n}$, của $K_{2,3}$, của lăng trụ và của bánh xe $W_n$ với $n \ge 4$ đỉnh vành. Lăng trụ là đồ thị bậc ba gồm hai tam giác $abc$ và $a'b'c'$ cùng các cạnh $aa'$, $bb'$ và $cc'$. Kiểm tra các giá trị của bạn với $n$ nhỏ bằng `ChromaticIndex` trong `examples/D3/edgecolor`.
:::

::: exercise exr:ecol-line-k4 {level=1}
1. Chứng minh rằng $L(K_4)$ là khối bát diện $K_{2,2,2}$.
2. Cho $S$ là một tập cạnh của một đồ thị trong đó hai cạnh bất kỳ có chung một đầu. Chứng minh rằng mọi cạnh của $S$ cùng chứa một đỉnh, hoặc $S$ là tập cạnh của một tam giác.
3. Suy ra rằng $\omega(L(G)) = \Delta(G)$ với mọi đồ thị $G$ có $\Delta(G) \ge 3$.
:::

::: exercise exr:ecol-k33 {level=1 compute=true}
Cho $K_{3,3}$ có hai phía $\{a_1, a_2, a_3\}$ và $\{b_1, b_2, b_3\}$. Với một cách tô màu cạnh $c$ bằng các màu $1, 2, 3$, viết $c(a_i b_j)$ vào hàng $i$ và cột $j$ của một bảng $3 \times 3$. Chứng minh rằng điều này cho một song ánh giữa các cách tô màu cạnh đó và các hình vuông Latin cấp 3, và đếm chúng. Kiểm tra kết quả đếm bằng một chương trình ngắn dùng `Proper`.
:::

::: exercise exr:ecol-complete {level=2}
1. Chứng minh rằng $\chi'(K_n) = n - 1$ khi $n$ chẵn và $\chi'(K_n) = n$ khi $n$ lẻ. Dùng @thm:fctr-complete-one-factorization và @thm:ecol-overfull.
2. Chứng minh rằng $K_n - e$ thuộc lớp hai khi $n \ge 5$ lẻ. Điều gì xảy ra khi $n = 3$?
:::

::: exercise exr:ecol-cut-vertex {level=2}
Cho $G$ là một đồ thị $r$-chính quy với $r \ge 1$ có một đỉnh cắt $v$. Chứng minh rằng $G$ thuộc lớp hai. Xét một thành phần liên thông $C$ của $G - v$ chứa một đỉnh kề của $v$, và tính chẵn lẻ của $|C|$.
:::

::: exercise exr:ecol-petersen-line {level=2 compute=true}
Cho $P$ là đồ thị Petersen. Tìm số đỉnh và số cạnh của $L(P)$ và các bậc của nó. Dùng @exr:ecol-line-k4 để tìm $\omega(L(P))$, và tìm $\chi(L(P))$. Kiểm tra câu trả lời của bạn bằng `LineGraph` và `Colorable`.
:::

::: exercise exr:ecol-hamiltonian-tait {level=2}
Chứng minh rằng một đồ thị bậc ba có một chu trình Hamilton thì có một tô màu Tait. Chứng minh rằng lăng trụ của @exr:ecol-small và khối lập phương $Q_3$ có chu trình Hamilton.
:::

::: exercise exr:ecol-greedy-bad {level=2}
Thuật toán tô màu cạnh tham lam lấy các cạnh theo một thứ tự cho trước và tô mỗi cạnh bằng màu nhỏ nhất mà không cạnh nào đứng trước tại một trong hai đầu của nó có. Chứng minh rằng với mỗi $\Delta \ge 2$ có một cây với bậc lớn nhất $\Delta$ và một thứ tự các cạnh của nó mà theo đó thuật toán tham lam dùng $2\Delta - 1$ màu. Vậy cận của @prop:ecol-greedy-bound là tốt nhất có thể đối với thuật toán tham lam.
:::

::: exercise exr:ecol-shannon-sharp {level=2}
1. Chứng minh rằng tam giác Shannon với bậc lớn nhất $\Delta$ có $\chi' = \lfloor 3\Delta/2 \rfloor$, và khi $\Delta$ lẻ thì bội của nó là $\mu = (\Delta + 1)/2$.
2. Chứng minh rằng khi $\Delta$ lẻ, cận của @thm:ecol-vizing-multigraph lớn hơn giá trị thật của đa đồ thị này một đơn vị.
3. Chứng minh rằng @thm:ecol-vizing-multigraph cho @thm:ecol-shannon với mọi đa đồ thị có $\mu \le \Delta/2$.
:::

::: exercise exr:ecol-konig-hall {level=3}
Hãy đưa ra một chứng minh thứ ba cho @thm:ecol-konig. Cho $G$ là đồ thị hai phía với hai phía $X$ và $Y$ và với $\Delta = \Delta(G) \ge 1$.

1. Dùng định lý Hall (@thm:hall) để tìm một cặp ghép $M_X$ phủ mọi đỉnh bậc $\Delta$ trong $X$, và tương tự một cặp ghép $M_Y$ cho $Y$.
2. Mỗi thành phần liên thông của $M_X \cup M_Y$ là một đường đi hoặc một chu trình chẵn. Chọn các cạnh từ mỗi thành phần để được một cặp ghép phủ mọi đỉnh bậc $\Delta$.
3. Bỏ cặp ghép này đi và dùng quy nạp theo $\Delta$.
:::

::: exercise exr:ecol-rotation {level=3}
Chứng minh @lem:ecol-fan-rotation.
:::

::: exercise exr:ecol-parity-lemma {level=3}
Cho $G$ là một đồ thị bậc ba có một tô màu Tait, và cho $S$ là một tập đỉnh. Với mỗi màu, chứng minh rằng số cạnh màu đó có một đầu trong $S$ và một đầu ngoài $S$ có cùng tính chẵn lẻ với $|S|$. Suy ra rằng một đồ thị bậc ba có cầu không có tô màu Tait.
:::

::: exercise exr:ecol-petersen-parity {level=3}
Đánh số đồ thị Petersen như trong Chương 4: chu trình ngoài $u_0 u_1 u_2 u_3 u_4$, các cạnh trong $v_i v_{i+2}$ và các nan hoa $u_i v_i$, với chỉ số lấy modulo 5. Giả sử nó có một tô màu Tait.

1. Dùng @exr:ecol-parity-lemma với $S = \{u_0, \dots, u_4\}$ để chứng minh rằng có một màu nằm trên ba nan hoa và hai màu kia mỗi màu nằm trên một nan hoa.
2. Cho màu 1 nằm trên ba nan hoa, và cho $u_j v_j$ và $u_k v_k$ là hai nan hoa còn lại. Chứng minh rằng $u_j u_k$ và $v_j v_k$ đều là cạnh màu 1.
3. Suy ra một mâu thuẫn.
:::

::: exercise exr:ecol-petersen-vertex {level=3}
Cho $P$ là đồ thị Petersen và $v$ là một đỉnh.

1. Chứng minh rằng $P - v$ thuộc lớp hai. Dùng tính chẵn lẻ của số đỉnh mà một cặp ghép phủ.
2. Chứng minh rằng không đồ thị con $H$ nào của $P - v$ với $\Delta(H) = 3$ là quá đầy. Vậy @thm:ecol-overfull không giải thích được lớp của $P - v$.
:::

::: exercise exr:ecol-konig-paper {level=4}
Năm 1916, D. Kőnig chứng minh rằng các đồ thị hai phía chính quy có phân tích 1-nhân tử, và suy ra định lý tô màu cạnh của ông từ sự kiện này [@konig1916]. Bước của ông là một đồ thị chính quy chứa đồ thị đã cho, như trong @sec:ecol-konig, nhưng không có cạnh bội. Cho $G$ là một đồ thị hai phía với bậc lớn nhất $\Delta$ và bậc nhỏ nhất $\delta < \Delta$. Lấy một bản sao thứ hai $G'$ của $G$, với hai phía đổi chỗ cho nhau, và nối mỗi đỉnh $x$ có bậc nhỏ hơn $\Delta$ với bản sao $x'$ của nó. Chứng minh rằng kết quả là một đồ thị hai phía đơn với bậc nhỏ nhất $\delta + 1$ và chứa $G$. Suy ra rằng $G$ là một đồ thị con của một đồ thị hai phía đơn $\Delta$-chính quy.
:::

::: exercise exr:ecol-misra-paper {level=4}
J. Misra và D. Gries đưa ra @alg:ecol-misra-gries với thời gian chạy $O(mn)$ [@misra1992].

1. Cho quạt ngừng lớn lên ngay khi có một màu $d$ tự do tại đỉnh cuối của nó mà tự do tại $u$, hoặc là màu của một cạnh $uw$ với $w$ nằm trong quạt. Chứng minh rằng chứng minh của @thm:ecol-misra-gries vẫn đúng.
2. Giữ một bảng cho biết, với mỗi đỉnh $x$ và mỗi màu $\gamma$, đỉnh kề $y$ với $c(xy) = \gamma$, hoặc không có đỉnh nào. Giữ thêm một danh sách các màu tự do tại mỗi đỉnh. Chứng minh rằng khi đó một bước của thuật toán mất thời gian $O(n)$.
:::

::: exercise exr:ecol-shannon-paper {level=4}
Cận Shannon [@shannon1949] có một chứng minh ngắn khi $\Delta$ chẵn nhờ các 2-nhân tử.

1. Cho $G$ là một đa đồ thị không có khuyên với bậc lớn nhất $\Delta$ chẵn. Chứng minh rằng $G$ là một đồ thị con của một đa đồ thị $\Delta$-chính quy không có khuyên. Dùng hai bản sao của $G$.
2. Dùng @cor:fctr-two-factorable, mà chứng minh bằng chu trình Euler của nó đúng cho các đa đồ thị không có khuyên, để tô màu các cạnh của $G$ bằng $3\Delta/2$ màu.
3. Vì sao phương pháp này cho một cận yếu hơn khi $\Delta$ lẻ?
:::

::: exercise exr:ecol-holyer-paper {level=4}
Bài báo của Holyer [@holyer1981] cũng cho một kết quả về tô màu đỉnh.

1. Chứng minh rằng bài toán của @thm:ecol-holyer thuộc NP.
2. Chứng minh rằng đồ thị đường của một đồ thị bậc ba là 4-chính quy.
3. Suy ra từ @thm:ecol-holyer rằng bài toán quyết định một đồ thị 4-chính quy có một cách tô màu đỉnh bằng ba màu hay không là NP-đầy đủ.
:::
