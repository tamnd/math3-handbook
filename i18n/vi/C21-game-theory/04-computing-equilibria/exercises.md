---
title: "Bài tập"
source: content/C21-game-theory/04-computing-equilibria/exercises.md
source_hash: "aaea2c35"
translator: agent
reviewed_by: ""
---

::: exercise exr:lmkh-two-by-two {level=1}
Cho $A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$. Liệt kê năm cặp giá có cùng cỡ, kiểm tra từng cặp như trong @alg:lmkh-support-enumeration, và tìm mọi cân bằng.
:::

::: exercise exr:lmkh-labels-two-by-two {level=1}
Cộng $1$ vào mọi phần tử của trò chơi của @exr:lmkh-two-by-two. Vẽ $P$ và $Q$, liệt kê các đỉnh của chúng cùng các nhãn, và tìm các cặp đủ nhãn. Rồi chạy @alg:lmkh-lemke-howson với $k = 1$.
:::

::: exercise exr:lmkh-degenerate {level=1}
Cho $A = \begin{pmatrix} 2 & 2 \\ 1 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$. Tìm mọi cân bằng. Chứng tỏ rằng có vô hạn cân bằng, rằng một số cân bằng có các giá với cỡ khác nhau, và cho biết điều kiện nào của @def:lmkh-nondegenerate không thỏa.
:::

::: exercise exr:lmkh-eol-eight {level=1}
Một thể hiện của END-OF-LINE với $n = 3$ có các mạch sau, cho bởi các bảng của chúng.

| $x$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{succ}(x)$ | 011 | 001 | 111 | 101 | 100 | 100 | 001 | 010 |
| $\operatorname{pred}(x)$ | 000 | 110 | 111 | 000 | 100 | 011 | 110 | 010 |

Vẽ đồ thị, tìm mọi lời giải, và chạy phép đi của @prop:lmkh-end-of-line-total.
:::

::: exercise exr:lmkh-support-three {level=2}
Hoàn thành phép liệt kê giá của @eq:lmkh-opening-game: với mỗi cặp trong $16$ cặp giá không mang cân bằng nào, nêu một phép kiểm tra của @alg:lmkh-support-enumeration không qua được.
:::

::: exercise exr:lmkh-by-hand {level=2}
Cho $A = \begin{pmatrix} 3 & 1 \\ 4 & 3 \\ 2 & 5 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 4 \\ 1 & 2 \\ 3 & 2 \end{pmatrix}$. Tìm các đỉnh của $P$ và $Q$ cùng các nhãn của chúng, và chạy @alg:lmkh-lemke-howson với mỗi $k = 1, \dots, 5$. Vì sao $Q$ không có đỉnh nào có nhãn $1$?
:::

::: exercise exr:lmkh-different-ends {level=2}
Cho $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ và $B = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$. Chứng tỏ rằng các nhãn bị bỏ $1$ và $3$ dẫn đến một cân bằng thuần và các nhãn $2$ và $4$ dẫn đến cân bằng thuần kia. Tìm cân bằng thứ ba và đường đi của $G_1$ kết thúc ở đó.
:::

::: exercise exr:lmkh-dominant {level=2}
Cho $(A, B)$ không suy biến, và cho hàng $1$ trội thực sự so với mọi hàng khác: $A_{1j} > A_{ij}$ với mọi $i \ne 1$ và mọi $j$. Chứng tỏ rằng trò chơi có đúng một cân bằng và cân bằng đó là thuần.
:::

::: exercise exr:lmkh-half-tight {level=2}
Cho $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Chứng tỏ rằng phương pháp của @prop:lmkh-half, xuất phát từ hàng nào cũng vậy, cho một cặp có độ hối tiếc lớn nhất đúng bằng $\frac12$, mặc dù trò chơi có một cân bằng chính xác.
:::

::: exercise exr:lmkh-late-support {level=2}
Cho $A = \begin{pmatrix} 2 & 1 & 3 \\ 3 & 2 & 1 \\ 1 & 3 & 2 \end{pmatrix}$ và $B = A^{\mathsf T}$. Coi như đã biết rằng trò chơi là không suy biến. Chứng tỏ rằng cân bằng duy nhất của nó là $x = y = \frac13 \mathbf 1$, nên @alg:lmkh-support-enumeration kiểm tra cả $19$ cặp trước khi tìm ra nó. Gợi ý: phép dịch $i \mapsto i + 1 \bmod 3$ của các hàng và các cột biến trò chơi thành chính nó.
:::

::: exercise exr:lmkh-random-games {level=2 compute=true}
Chạy chương trình với cả $20$ nhãn trên $1000$ trò chơi $10 \times 10$ ngẫu nhiên với các phần tử nguyên từ $1$ đến $10^9$. Báo cáo $20$ đường đi tìm được bao nhiêu cân bằng phân biệt trong mỗi trò chơi, và độ dài của các đường đi. So sánh các độ dài với cận của @thm:lmkh-savani-von-stengel.
:::

::: exercise exr:lmkh-lmm-constant {level=3}
Trong chứng minh của @thm:lmkh-lmm, chứng tỏ rằng mọi số nguyên $k > 2 \ln(4n) / \varepsilon^2$ đều đủ. Suy ra rằng với $n \ge 3$, hằng số $12$ có thể thay bằng $6$. Tính ba cận của $k$ với $n = 100$ và $\varepsilon = 0.1$.
:::

::: exercise exr:lmkh-sperner-eol {level=3}
Cho $n = 2$, và cho $\lambda$ là một phép gán nhãn Sperner của $V_k$, cho bởi một mạch, có đúng một cửa trên cạnh $v_2 = 0$, như $\mu$ có trong @alg:nfix-door-walk. Vẽ lưới với cạnh này ở dưới và điểm có nhãn $0$ của cửa của nó ở bên trái. Đi qua mỗi cửa sao cho điểm có nhãn $0$ của cửa nằm ở bên trái của bạn. Dựng một thể hiện của END-OF-LINE có các nút là các ô Kuhn và phần bên ngoài, với phần bên ngoài được mã hóa bằng xâu gồm toàn số 0, và chứng tỏ rằng mỗi lời giải của nó là một ô đủ nhãn. Suy ra rằng số ô đủ nhãn kết thúc một đường nhiều hơn số ô đủ nhãn bắt đầu một đường đúng một.
:::

::: exercise exr:lmkh-symmetric {level=3}
Cho $C > 0$ là một ma trận $n \times n$ sao cho trò chơi đối xứng $(C, C^{\mathsf T})$ là không suy biến. Cho $S = \{ z \ge 0 : C z \le \mathbf 1 \}$, và gán cho $z \in S$ nhãn $i$ nếu $z_i = 0$ hoặc $(C z)_i = 1$. Chứng tỏ rằng một điểm $z \ne 0$ của $S$ có đủ $n$ nhãn cho một cân bằng đối xứng $(\bar z, \bar z)$. Rồi chứng tỏ rằng đường đi của @thm:lmkh-lemke-howson chỉ trên các đỉnh của $S$, từ $0$ với một nhãn bị bỏ $k$, kết thúc tại một điểm như vậy [@savanivonstengel2006, Section 2].
:::

::: exercise exr:lmkh-index {level=4 source=veghvonstengel2015}
Viết mỗi bất đẳng thức của $P$ và $Q$ ở dạng $a^{\mathsf T} z \le b$, và xem pháp tuyến $a$ của nó là một vectơ của $\mathbb{R}^{m + n}$, với các số 0 ở các tọa độ của đa diện lồi kia. Dấu của một cặp đủ nhãn là dấu của định thức của $m + n$ pháp tuyến của nó, viết theo thứ tự của các nhãn của chúng. Chứng minh rằng hai đầu mút của mỗi đường đi của $G_k$ có dấu ngược nhau. Suy ra rằng số cân bằng có dấu ngược với dấu của $(0, 0)$ nhiều hơn số cân bằng còn lại đúng một.
:::

::: exercise exr:lmkh-lean-eol {level=2 lean=true}
Trên một kiểu hữu hạn, một đơn ánh là một toàn ánh (`Finite.injective_iff_surjective`). Chứng minh trong Lean rằng một ánh xạ $s$ từ một kiểu hữu hạn vào chính nó mà bỏ sót một điểm thì không phải là đơn ánh. Rồi giải thích vì sao điều này cho một chứng minh thứ hai rằng một thể hiện của END-OF-LINE có một lời giải loại thứ nhất.
:::

## Cùng trao đổi

1. Thuật toán Lemke-Howson nhanh trên các trò chơi ngẫu nhiên và chậm trên các trò chơi đặc biệt. Sự kiện nào trong hai sự kiện này nên định hướng cho một người dùng cần một cân bằng?
2. Nếu không phương pháp nhanh nào tìm được các cân bằng Nash, thì những người chơi thật có tìm được chúng không? Điều này nói gì về cân bằng Nash với vai trò một dự đoán?
3. Một $\varepsilon$-cân bằng để lại cho mỗi người chơi một khoản lợi nhiều nhất là $\varepsilon$. Khi nào một khoản lợi nhỏ như vậy đáng được bỏ qua?
