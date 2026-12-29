---
title: "Các danh sách"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/06-gcmx-classification.md
source_hash: "62d0c427"
translator: agent
reviewed_by: ""
---

Các công cụ của @sec:gcmx-forms tìm ra mọi ma trận kiểu hữu hạn hoặc kiểu afin. Câu trả lời là hai danh sách sơ đồ. Danh sách hữu hạn là danh sách của A9. Danh sách afin có bảy họ vô hạn và bảy sơ đồ đơn lẻ, và mỗi sơ đồ afin là một sơ đồ hữu hạn thêm một đỉnh.

## Hai danh sách

Chúng ta gọi tên các sơ đồ như [@kac1990, Chapter 4]. Trong mọi sơ đồ dưới đây, đỉnh rỗng mang số $0$, và các đỉnh khác mang các số $1, \dots, \ell$, nên một sơ đồ afin $X_\ell^{(k)}$ có $\ell + 1$ đỉnh. Một cạnh có một nét là một cạnh đơn, và một cạnh có hai hoặc ba nét là một cạnh kép hoặc cạnh ba. Mũi tên của một cạnh kép hoặc cạnh ba chỉ đến nghiệm ngắn hơn, như trong @sec:gcmx-matrices.

*Danh sách hữu hạn* là danh sách các sơ đồ Dynkin của @thm:dynk-diagrams: $A_n$ với $n \ge 1$, $B_n$ với $n \ge 2$, $C_n$ với $n \ge 3$, $D_n$ với $n \ge 4$, và $E_6$, $E_7$, $E_8$, $F_4$, $G_2$. Vì ma trận của chúng ta là $A = C^T$, sơ đồ của nó có cùng các mũi tên như trong A9 (@sec:gcmx-matrices).

*Danh sách không xoắn* nằm trong @fig:gcmx-untwisted. Bằng lời:

- $A_1^{(1)}$ là $P_2$ của @eq:gcmx-four, và $A_\ell^{(1)}$ với $\ell \ge 2$ là một chu trình gồm $\ell + 1$ đỉnh với các cạnh đơn;
- $B_\ell^{(1)}$ với $\ell \ge 3$ là $B_\ell$ với đỉnh $0$ được nối với đỉnh $2$ bằng một cạnh đơn;
- $C_\ell^{(1)}$ với $\ell \ge 2$ là đường đi $0, 1, \dots, \ell$ với các cạnh kép ở hai đầu, cả hai mũi tên hướng vào trong;
- $D_\ell^{(1)}$ với $\ell \ge 4$ là $D_\ell$ với đỉnh $0$ được nối với đỉnh $2$;
- $E_6^{(1)}$, $E_7^{(1)}$ và $E_8^{(1)}$ là các cây với các cạnh đơn và một đỉnh bậc $3$, với các nhánh gồm $3, 3, 3$ đỉnh, gồm $2, 4, 4$ đỉnh và gồm $2, 3, 6$ đỉnh, mỗi nhánh tính cả đỉnh trung tâm;
- $F_4^{(1)}$ là đường đi $0 - 1 - 2 \Rightarrow 3 - 4$, và $G_2^{(1)}$ là đường đi $0 - 2 \Rrightarrow 1$.

::: figure fig:gcmx-untwisted {fig=a20-gcmx-untwisted width=0.98}
Các sơ đồ afin không xoắn. Đỉnh rỗng là $\alpha_0$, và số bên cạnh mỗi đỉnh là nhãn $a_i$ của nó. Các họ được vẽ với một giá trị của $\ell$, và một cạnh đứt nét thay cho một đường đi gồm các cạnh đơn có độ dài bất kỳ, kể cả độ dài $0$. Các thành viên nhỏ nhất của một họ không phải lúc nào cũng khớp với hình vẽ của họ đó, và danh sách trong văn bản cho biết chúng.
:::

*Danh sách xoắn* nằm trong @fig:gcmx-twisted:

- $A_2^{(2)}$ là $P_3$ của @eq:gcmx-four với mũi tên ở đỉnh $0$, nghĩa là $a_{01} = -4$;
- $A_{2\ell}^{(2)}$ với $\ell \ge 2$ là đường đi $0, 1, \dots, \ell$ với các cạnh kép ở hai đầu, cả hai mũi tên hướng về phía $0$;
- $A_{2\ell-1}^{(2)}$ với $\ell \ge 3$ là $B_\ell^{(1)}$ với mũi tên quay ngược lại, nên nó hướng về phía chỗ rẽ nhánh;
- $D_{\ell+1}^{(2)}$ với $\ell \ge 2$ là đường đi $0, 1, \dots, \ell$ với các cạnh kép ở hai đầu, cả hai mũi tên hướng ra ngoài;
- $E_6^{(2)}$ là đường đi $0 - 1 - 2 \Leftarrow 3 - 4$, và $D_4^{(3)}$ là đường đi $0 - 1 \Lleftarrow 2$.

::: figure fig:gcmx-twisted {fig=a20-gcmx-twisted width=0.98}
Các sơ đồ afin xoắn, với các nhãn $a_i$ và đỉnh rỗng $\alpha_0$ như trong @fig:gcmx-untwisted. Các cạnh đứt nét có cùng ý nghĩa, và một lần nữa danh sách trong văn bản cho biết các thành viên nhỏ nhất.
:::

Một **sơ đồ Dynkin afin** là một sơ đồ của các danh sách afin. Các cận của $n$ và $\ell$ giữ cho mỗi sơ đồ xuất hiện đúng một lần. Chẳng hạn, $B_2$ và $C_2$ là cùng một sơ đồ, nên danh sách có $B_2$ và bắt đầu $C_n$ từ $n = 3$. *Các danh sách afin* là danh sách không xoắn và danh sách xoắn gộp lại. Chúng ta tính $A_1^{(1)}$ và $A_2^{(2)}$ là thành viên của các họ $A_\ell^{(1)}$ và $A_{2\ell}^{(2)}$, dù sơ đồ của chúng trông khác.

::: theorem thm:gcmx-classification (Các danh sách) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng không phân tích được.

1. $A$ có kiểu hữu hạn khi và chỉ khi sơ đồ của nó nằm trong danh sách hữu hạn.
2. $A$ có kiểu afin khi và chỉ khi sơ đồ của nó nằm trong các danh sách afin.
3. Trong mọi trường hợp khác, $A$ có kiểu bất định.
:::

Chứng minh có bốn bước. Hai bước đầu chỉ ra rằng các danh sách chứa các ma trận có đúng kiểu. Bước thứ ba là một bổ đề thực hiện việc tìm kiếm. Bước thứ tư ghép chúng lại.

## Các sơ đồ của các danh sách có đúng kiểu

*Bước 1: các danh sách afin.* Cho $A$ thuộc các danh sách afin, và cho $\delta$ là vectơ các nhãn trong các hình. Khi đó $\delta > 0$. Phương trình $A\delta = 0$ nói rằng $2\delta_i = \sum_{j \ne i} |a_{ij}| \delta_j$ với mỗi $i$. Trong sơ đồ, $|a_{ij}|$ là số nét nếu mũi tên của cạnh chỉ đến $i$, và là $1$ nếu không. Vậy $A\delta = 0$ là *quy tắc điều hòa*:

$$ 2 \delta_i = \sum_{j \text{ nối với } i} m_{ij} \delta_j , \qquad m_{ij} = \begin{cases} \text{số nét,} & \text{nếu mũi tên chỉ đến } i, \\ 1, & \text{nếu không.} \end{cases} $$ {#eq:gcmx-harmonic}

Bạn kiểm tra quy tắc này tại mỗi đỉnh của các hình. Chẳng hạn, tại đỉnh $3$ của $F_4^{(1)}$ quy tắc là $2 \cdot 4 = 2 \cdot 3 + 2$, và tại đỉnh $2$ nó là $2 \cdot 3 = 2 + 4$. Trong một họ, các nhãn không đổi dọc theo một đường đi đứt nét, nên tại một đỉnh trong của đường đi đó quy tắc là $2c = c + c$. Các đỉnh gần hai đầu trông giống như trong mẫu đã vẽ. Với $\ell$ nhỏ nhất của một họ, hai đầu gặp nhau, và bạn kiểm tra quy tắc trực tiếp. Chẳng hạn, $C_2^{(1)}$ là $0 \Rightarrow 1 \Leftarrow 2$ với các nhãn $1, 2, 1$, và tại đỉnh $1$ quy tắc là $2 \cdot 2 = 2 \cdot 1 + 2 \cdot 1$. Vậy $A\delta = 0$. Sơ đồ liên thông, nên $A$ không phân tích được, và nó có kiểu afin theo phần 2 của @cor:gcmx-vector-test. `TestMarks` lặp lại phép kiểm tra này cho mọi sơ đồ của các danh sách có nhiều nhất $9$ đỉnh.

*Bước 2: danh sách hữu hạn.* Bỏ đỉnh $0$ khỏi một sơ đồ afin. Từ $X_\ell^{(1)}$ còn lại $X_\ell$ trong mỗi trường hợp của @fig:gcmx-untwisted: $A_1^{(1)}$ cho $A_1$, chu trình $A_\ell^{(1)}$ cho đường đi $A_\ell$, và $C_2^{(1)}$ cho $C_2 = B_2$. Vậy mỗi sơ đồ của danh sách hữu hạn là một sơ đồ con thực sự liên thông của một sơ đồ afin, và nó có kiểu hữu hạn theo @prop:gcmx-affine-submatrix.

## Việc tìm kiếm

::: lemma lem:gcmx-exclusion (Loại trừ) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ không phân tích được, và giả sử $A$ không chứa ma trận nào của các danh sách afin. Khi đó sơ đồ của $A$ nằm trong danh sách hữu hạn.
:::

::: proof
Nhớ lại từ @sec:gcmx-forms rằng $A$ chứa $B'$ nếu một số đỉnh của $A$ mang $B'$ với các phần tử có giá trị tuyệt đối bằng hoặc lớn hơn. Vậy “không có ma trận nào của các danh sách afin ở bên trong” loại trừ mỗi cấu hình dưới đây, và chúng ta nêu tên sơ đồ afin loại trừ nó. Cho $n$ là cỡ của $A$. Với $n = 1$, $A = (2)$ là $A_1$. Cho $n \ge 2$; sơ đồ liên thông.

(a) *Các cạnh.* Cho $a_{ij} \ne 0$ với $|a_{ij}| \ge |a_{ji}|$. Nếu $|a_{ji}| \ge 2$, cặp này chứa $A_1^{(1)} = P_2$. Nếu $|a_{ji}| = 1$ và $|a_{ij}| \ge 4$, nó chứa $A_2^{(2)}$. Vậy mỗi cạnh có một, hai hoặc ba nét.

(b) *Các chu trình.* Một chu trình gồm $k \ge 3$ đỉnh chứa $A_{k-1}^{(1)}$. Vậy sơ đồ là một cây.

(c) *Các đỉnh rẽ nhánh.* Một đỉnh có bốn đỉnh kề chứa $D_4^{(1)}$. Cho hai đỉnh $u \ne v$ mỗi đỉnh có ba đỉnh kề. Lấy đường đi từ $u$ đến $v$ trong cây, cùng với hai đỉnh kề của $u$ và hai đỉnh kề của $v$ nằm ngoài đường đi. Các đỉnh này chứa $D_m^{(1)}$, trong đó $m + 1$ là số đỉnh. Vậy nhiều nhất một đỉnh có bậc $3$, và không đỉnh nào có bậc lớn hơn.

(d) *Một cạnh ba.* Cho $i, j$ mang một cạnh ba với mũi tên ở $i$, và cho $n \ge 3$. Có một đỉnh thứ ba $k$ được nối với $i$ hoặc với $j$. Nếu $k$ được nối với $j$, thì $k - j \Rrightarrow i$ chứa $G_2^{(1)}$. Nếu $k$ được nối với $i$, thì mũi tên chỉ đến đỉnh ở giữa, và ba đỉnh chứa $D_4^{(3)}$. Vậy một cạnh ba chỉ xuất hiện khi $n = 2$, và khi đó $A$ là $G_2$.

(e) *Các cạnh kép.* Từ đây trở đi, không cạnh nào là cạnh ba. Giả sử có hai cạnh kép. Chọn hai cạnh kép mà trên đường đi giữa chúng không có cạnh kép nào. Đường đi này $p_0, p_1, \dots, p_m$, với $m \ge 2$, có các cạnh kép $p_0 p_1$ và $p_{m-1} p_m$ và các cạnh đơn ở giữa. Nếu cả hai mũi tên hướng vào trong, nó chứa $C_m^{(1)}$; nếu cả hai hướng ra ngoài, $D_{m+1}^{(2)}$; nếu chúng hướng về cùng một phía, $A_{2m}^{(2)}$. Vậy có nhiều nhất một cạnh kép.

Giả sử có một cạnh kép và một đỉnh $b$ bậc $3$. Lấy đường đi $b = p_0, \dots, p_m$ đến đầu xa $p_m$ của cạnh kép, với $m \ge 1$, và thêm hai đỉnh kề của $b$ nằm ngoài đường đi. Nếu mũi tên chỉ đến $p_m$, ra xa chỗ rẽ nhánh, các đỉnh này chứa $B_{m+2}^{(1)}$. Nếu nó chỉ đến $p_{m-1}$, chúng chứa $A_{2m+3}^{(2)}$. Vậy một sơ đồ có một cạnh kép là một đường đi.

(f) *Đường đi với một cạnh kép.* Cho cạnh kép có $s$ đỉnh ở một phía, tính cả đầu của nó, và $t$ đỉnh ở phía kia, với $s \ge t$. Nếu $s \ge 3$ và $t \ge 2$, năm đỉnh quanh cạnh kép tạo thành đường đi $q_1 - q_2 - q_3 = q_4 - q_5$, với $q_1, q_2, q_3$ ở phía của $s$. Nếu mũi tên chỉ đến $q_4$, chúng mang $F_4^{(1)}$. Nếu nó chỉ đến $q_3$, chúng mang $E_6^{(2)}$. Những gì còn lại: $t = 1$, cho $B_n$ nếu mũi tên chỉ đến đỉnh cuối và cho $C_n$ nếu không; hoặc $s = t = 2$, đó là $F_4$ với một trong hai cách đánh số của nó.

(g) *Các cạnh đơn.* Một đường đi là $A_n$. Nếu không, có một đỉnh bậc $3$, và cây là $T_{p,q,r}$, với các nhánh gồm $p \le q \le r$ đỉnh, mỗi nhánh tính cả đỉnh trung tâm. Nếu $p \ge 3$, nó chứa $T_{3,3,3} = E_6^{(1)}$. Cho $p = 2$. Nếu $q \ge 4$, nó chứa $T_{2,4,4} = E_7^{(1)}$. Nếu $q = 2$, nó là $D_{r+2}$. Nếu $q = 3$ và $r \ge 6$, nó chứa $T_{2,3,6} = E_8^{(1)}$. Những gì còn lại là $T_{2,3,3} = E_6$, $T_{2,3,4} = E_7$ và $T_{2,3,5} = E_8$.

Trong mỗi trường hợp còn lại, sơ đồ nằm trong danh sách hữu hạn.
:::

@fig:gcmx-exclusion cho thấy thứ tự của các bước. Bổ đề không bao giờ dùng kiểu của $A$. Nó là một phát biểu về các sơ đồ.

::: figure fig:gcmx-exclusion {fig=a20-gcmx-exclusion width=0.95}
Việc tìm kiếm của @lem:gcmx-exclusion. Các bước (a), (b) và (c) làm cho sơ đồ trở thành một cây với nhiều nhất một đỉnh rẽ nhánh. Sau đó cạnh có nhiều nét nhất quyết định trường hợp. Các dòng màu xám nêu tên các sơ đồ afin mà mỗi bước dùng.
:::

::: proof
Bây giờ chúng ta chứng minh @thm:gcmx-classification. *Bước 4.* Cho $A$ có kiểu hữu hạn. Nếu $A$ chứa một ma trận của các danh sách afin, phần 1 của @cor:gcmx-contains sẽ làm cho $A$ có kiểu afin hoặc kiểu bất định. Vậy $A$ không chứa ma trận nào như thế, và @lem:gcmx-exclusion đặt sơ đồ của nó vào danh sách hữu hạn. Ngược lại, Bước 2 chỉ ra rằng mỗi sơ đồ của danh sách hữu hạn có kiểu hữu hạn. Điều này chứng minh phần 1.

Cho $A$ có kiểu afin. Nếu $A$ không chứa ma trận nào của các danh sách afin, sơ đồ của nó sẽ nằm trong danh sách hữu hạn theo @lem:gcmx-exclusion, và $A$ sẽ có kiểu hữu hạn theo Bước 2. Điều này không thể xảy ra, vì ba kiểu loại trừ lẫn nhau (@thm:gcmx-trichotomy). Vậy $A$ chứa một $B'$ nào đó của các danh sách afin, và phần 1 của @cor:gcmx-contains nói rằng $A$ là $B'$ sau một phép đánh số lại. Ngược lại, Bước 1 chỉ ra rằng mỗi sơ đồ của các danh sách afin có kiểu afin. Điều này chứng minh phần 2. Phần 3 suy ra từ @thm:gcmx-trichotomy.
:::

Phần 1 cho danh sách của @thm:dynk-diagrams một lần thứ hai, lần này chỉ từ ma trận. A9 bắt đầu từ một hệ nghiệm và dùng tích vô hướng của nó. Chứng minh ở đây dùng các nghiệm Perron và các vectơ dương, và không dùng dạng nào.

Phép kiểm thử `TestClassification` kiểm tra định lý bằng một phép tìm kiếm vét cạn. Một ma trận liên thông kiểu hữu hạn hoặc kiểu afin vẫn giữ một ma trận con liên thông kiểu hữu hạn khi bỏ một lá của một cây khung. Vì vậy chương trình dựng mọi ứng viên bằng cách thêm từng đỉnh một, bắt đầu từ các ma trận kiểu hữu hạn, với mọi tích $a_{ij} a_{ji} \le 4$. Nó tìm được đúng các danh sách, với kiểu hữu hạn đến cỡ $8$ và với kiểu afin đến cỡ $9$. Chương trình dựng $X^{(1)}$ từ nghiệm cao nhất của $X$, theo @prop:gcmx-highest-root.

## Phép chuyển vị

Theo phần 2 của @thm:gcmx-trichotomy, $A^T$ có cùng kiểu với $A$. Theo @sec:gcmx-matrices, $A^T$ có sơ đồ của $A$ với mỗi mũi tên quay ngược lại. Vậy phép toán này biến danh sách hữu hạn thành chính nó, và biến các danh sách afin, gộp lại, thành chính chúng. Trong danh sách hữu hạn, nó đổi chỗ $B_n$ và $C_n$. Nó giữ nguyên $F_4$ và $G_2$ sau một phép đánh số lại: $F_4$ đọc từ đỉnh $4$ đến đỉnh $1$, và $G_2$ với hai đỉnh đổi chỗ cho nhau. Trong các danh sách afin, nó giữ nguyên các ma trận đối xứng $A_\ell^{(1)}$, $D_\ell^{(1)}$, $E_6^{(1)}$, $E_7^{(1)}$, $E_8^{(1)}$, và

$$ \bigl(B_\ell^{(1)}\bigr)^T \cong A_{2\ell-1}^{(2)}, \quad \bigl(C_\ell^{(1)}\bigr)^T \cong D_{\ell+1}^{(2)}, \quad \bigl(F_4^{(1)}\bigr)^T \cong E_6^{(2)}, \quad \bigl(G_2^{(1)}\bigr)^T \cong D_4^{(3)} , $$ {#eq:gcmx-transposes}

trong đó $\cong$ nghĩa là bằng nhau sau một phép đánh số lại. Sơ đồ $A_{2\ell}^{(2)}$ biến thành chính nó, đọc từ $\ell$ đến $0$. Vậy mỗi sơ đồ xoắn trừ $A_{2\ell}^{(2)}$ là chuyển vị của một sơ đồ không xoắn. Tên $X_N^{(r)}$ của một sơ đồ xoắn ghi lại một tự đẳng cấu cấp $r$ của đại số Lie đơn kiểu $X_N$, và tự đẳng cấu này dựng nên đại số Lie của sơ đồ [@kac1990, Chapter 8]. Chương về các đại số afin và các đại số vòng làm điều này cho $A_2^{(2)}$. `TestTransposes` kiểm tra @eq:gcmx-transposes với $\ell \le 8$.

::: check chk:gcmx-classification

1. Kiểm tra quy tắc điều hòa @eq:gcmx-harmonic tại mỗi đỉnh của $E_6^{(2)}$ và của $D_4^{(3)}$ trong @fig:gcmx-twisted.
2. Cây $T_{2,3,7}$ có các cạnh đơn. Nó chứa sơ đồ afin nào, và kiểu của nó là gì?
3. Đường đi $1 \Rightarrow 2 - 3 \Leftarrow 4$ có hai cạnh kép, cả hai mũi tên hướng vào trong. Bước nào của @lem:gcmx-exclusion loại trừ nó, và với sơ đồ afin nào?
:::
