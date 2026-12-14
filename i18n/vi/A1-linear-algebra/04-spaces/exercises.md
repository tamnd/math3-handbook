---
title: Bài tập
source: content/A1-linear-algebra/04-spaces/exercises.md
source_hash: "9c75fa31"
translator: agent
reviewed_by: ""
---

::: exercise exr:which-subspaces {level=1}
Những tập nào dưới đây là không gian con? Với mỗi tập, hãy chứng minh nó qua được @thm:subspace-test, hoặc chỉ ra một điều kiện bị vi phạm kèm một ví dụ.

1. Các vectơ $(x, y, z)$ của $\mathbb{R}^3$ có $x = 2y$ và $z = 0$.
2. Các vectơ $(x, y)$ của $\mathbb{R}^2$ có $x^2 = y^2$.
3. Các vectơ $(x, y, z)$ của $\mathbb{R}^3$ có $x - y + 3z = 0$.
4. Các vectơ $(x, y)$ của $\mathbb{R}^2$ có $xy \ge 0$.
5. Các đa thức $p$ thuộc $\mathcal{P}_3$ có $p(2) = 0$ và $p(-2) = 0$.
:::

::: exercise exr:span-membership {level=1}
1. $(3, 1, 5)$ có thuộc bao tuyến tính của $(1, 0, 1)$ và $(1, 1, 2)$ trong $\mathbb{R}^3$ không? Còn $(1, 2, 3)$?
2. $2 + 3x - x^2$ có thuộc bao tuyến tính của $1 + x$, $x - x^2$ và $1 + x^2$ trong $\mathcal{P}_2$ không? Nếu có, hãy tìm các hệ số.
3. Chứng minh rằng $(1, 1)$ và $(1, -1)$ sinh ra $\mathbb{R}^2$.
:::

::: exercise exr:axioms-check {level=1}
1. Trên tập $\mathbb{R}^2$, giữ phép cộng thông thường và định nghĩa $c \odot (x, y) = (cx, cy)$ khi $c \ge 0$ và $c \odot (x, y) = (0, 0)$ khi $c < 0$. Những quy tắc nào trong tám quy tắc bị vi phạm?
2. Trên tập $V$ các số thực dương, định nghĩa tổng $x \oplus y = xy$ và bội $c \odot x = x^c$. Hãy tìm vectơ không và vectơ đối của $x$, rồi kiểm tra tám quy tắc. $V$ có phải là không gian vectơ không?
3. Trên tập $\mathbb{R}$, định nghĩa $x \oplus y = x + y + 1$ và $c \odot x = cx + c - 1$. Hãy tìm vectơ không, và xét xem $\mathbb{R}$ với các phép toán này có là không gian vectơ không.
:::

::: exercise exr:null-column-small {level=1}
Với mỗi ma trận, hãy tìm các nghiệm đặc biệt sinh ra $N(A)$, và một hay nhiều phương trình của $C(A)$.

1. $A = \begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$.
2. $A = \begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \end{bmatrix}$.
3. $A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \\ 1 & 3 \end{bmatrix}$.
:::

::: exercise exr:f2-arithmetic {level=1}
1. Trong $\mathbb{F}_2^4$, hãy tính $(1, 0, 1, 1) + (1, 1, 0, 1)$, và liệt kê bốn vectơ của $\operatorname{span}((1, 1, 0, 0), (0, 1, 1, 0))$.
2. Hãy viết bảng cộng và bảng nhân của $\mathbb{F}_3 = \{0, 1, 2\}$, tập các số dư khi chia cho 3. Tìm nghịch đảo của mỗi phần tử khác không, và kết luận rằng $\mathbb{F}_3$ là một trường.
3. $\mathbb{F}_3^2$ có bao nhiêu vectơ? Nó có bao nhiêu đường thẳng qua gốc tọa độ?
:::

::: exercise exr:sum-intersection-small {level=1}
Trong $\mathbb{R}^3$, cho $U = \operatorname{span}((1, 0, 0), (0, 1, 0))$ và $W = \operatorname{span}((0, 1, 1))$.

1. Tìm $U + W$ và $U \cap W$. Tổng này có trực tiếp không?
2. Bây giờ cho $W' = \operatorname{span}((1, 1, 0), (0, 1, 1))$. Tìm $U + W'$ và $U \cap W'$.
:::

::: exercise exr:null-column-space {level=2}
Cho $A = \begin{bmatrix} 1 & 2 & 0 & 3 \\ 2 & 4 & 1 & 4 \\ 3 & 6 & 1 & 7 \end{bmatrix}$.

1. Tìm $\operatorname{rref}(A)$ và các nghiệm đặc biệt. Viết $N(A)$ dưới dạng một bao tuyến tính.
2. Viết $C(A)$ thành bao tuyến tính của hai cột của $A$, và tìm một phương trình $\alpha b_1 + \beta b_2 + \gamma b_3 = 0$ của nó.
3. Dùng @alg:column-space-test để xét xem $(1, 3, 4)$ và $(1, 3, 5)$ có thuộc $C(A)$ không. Với vectơ thuộc không gian cột, hãy cho một nghiệm của $A\mathbf{x} = \mathbf{b}$, rồi tìm mọi nghiệm.
:::

::: exercise exr:recurrence-subspace {level=2}
Gọi $W$ là tập các dãy $(a_0, a_1, a_2, \dots)$ có $a_{k+2} = a_{k+1} + 2a_k$ với mọi $k \ge 0$.

1. Chứng minh rằng $W$ là một không gian con của không gian các dãy số.
2. Tìm các số $r$ sao cho dãy $(1, r, r^2, r^3, \dots)$ thuộc $W$.
3. Viết dãy thuộc $W$ có $a_0 = 0$, $a_1 = 3$ thành tổ hợp của các dãy ở câu 2. Từ đó đưa ra công thức của $a_k$.
:::

::: exercise exr:matrix-subspaces {level=2}
Những tập ma trận cỡ $2 \times 2$ nào dưới đây là không gian con của $\mathbb{R}^{2 \times 2}$? Hãy giải thích từng câu trả lời, và với mỗi không gian con, hãy cho một danh sách ma trận sinh ra nó.

1. Các ma trận đối xứng.
2. Các ma trận có vết $a_{11} + a_{22} = 0$.
3. Các ma trận tam giác trên.
4. Các ma trận khả nghịch.
5. Các ma trận $A$ có $A^2 = 0$.
6. Các ma trận $A$ có $AB = BA$, với ma trận cố định $B = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:function-subspaces {level=2}
Những tập nào dưới đây là không gian con của $\mathcal{F}(\mathbb{R})$? Hãy giải thích từng câu trả lời.

1. Các hàm số $f$ có $f(0) = 0$.
2. Các hàm số $f$ có $f(0) = 1$.
3. Các hàm số $f$ có $f(x + 1) = f(x)$ với mọi $x$.
4. Các hàm số $f$ có $f(x) \ge 0$ với mọi $x$.
5. Các hàm số $f$ bằng 0 tại mọi điểm trừ hữu hạn điểm.
6. Các hàm số $f$ có $\lvert f(x) \rvert \le 1$ với mọi $x$.
:::

::: exercise exr:even-odd {level=2}
1. Tách $f(x) = x^3 + 2x^2 - x + 5$ và $g(x) = 1/(1 - x)$, với $x \neq 1$ và $x \neq -1$, thành một phần chẵn và một phần lẻ.
2. Trong $\mathcal{P}_n$, chứng minh rằng các đa thức chẵn được sinh bởi các lũy thừa chẵn của $x$, các đa thức lẻ được sinh bởi các lũy thừa lẻ, và $\mathcal{P}_n$ là tổng trực tiếp của hai không gian này.
3. Gọi $P$ là ma trận đảo ngược thứ tự các thành phần của một vectơ của $\mathbb{R}^n$, nên $P^2 = I$. Chứng minh rằng $\mathbb{R}^n$ là tổng trực tiếp của tập các vectơ có $P\mathbf{v} = \mathbf{v}$ và tập các vectơ có $P\mathbf{v} = -\mathbf{v}$. Hãy tách $(1, 2, 3, 4)$.
:::

::: exercise exr:negatives-from-axioms {level=2}
Chứng minh mỗi khẳng định sau từ tám quy tắc và các kết quả của @sec:axioms. Hãy ghi rõ mỗi quy tắc bạn dùng.

1. Nếu $c\mathbf{v} = \mathbf{0}$ thì $c = 0$ hoặc $\mathbf{v} = \mathbf{0}$.
2. $(-c)\mathbf{v} = -(c\mathbf{v}) = c(-\mathbf{v})$.
3. Nếu $\mathbf{u} + \mathbf{w} = \mathbf{v} + \mathbf{w}$ thì $\mathbf{u} = \mathbf{v}$.
4. Nếu $\mathbf{v} \neq \mathbf{0}$ và $c\mathbf{v} = d\mathbf{v}$ thì $c = d$.
:::

::: exercise exr:union-of-two {level=3 lean=true}
Cho $U$ và $W$ là các không gian con của một không gian vectơ $V$.

1. Chứng minh rằng $U \cup W$ là không gian con khi và chỉ khi $U \subseteq W$ hoặc $W \subseteq U$.
2. Suy ra $V$ không bao giờ là hợp của hai không gian con cùng khác $V$.
3. Chứng minh rằng $U + W$ là bao tuyến tính của $U \cup W$, theo nghĩa nó là không gian con nhỏ nhất chứa $U \cup W$.
:::

::: exercise exr:hamming-distance {level=3}
Khoảng cách giữa hai từ của $\mathbb{F}_2^n$ là số vị trí mà chúng khác nhau, và trọng số của một từ là số chữ số 1 của nó.

1. Chứng minh rằng khoảng cách giữa $\mathbf{u}$ và $\mathbf{v}$ bằng trọng số của $\mathbf{u} + \mathbf{v}$.
2. Chứng minh rằng mỗi từ khác không của mã Hamming có trọng số ít nhất bằng 3. Hãy dùng nhận xét: một từ có trọng số 1 hoặc 2 sẽ làm một cột của $H$ bằng không hoặc hai cột bằng nhau.
3. Suy ra hai từ mã khác nhau sai khác nhau ở ít nhất 3 vị trí, và một từ có một lỗi thì gần từ mã đã gửi hơn mọi từ mã khác.
4. Liệt kê 16 từ mã và đếm số từ mã ứng với mỗi trọng số.
:::

::: exercise exr:same-null-space {level=3}
Cho $A$ là ma trận cỡ $m \times n$.

1. Chứng minh rằng $N(EA) = N(A)$ với mọi ma trận khả nghịch $E$ cỡ $m \times m$. Suy ra $N(A) = N(\operatorname{rref}(A))$.
2. Chứng minh rằng $C(AB) \subseteq C(A)$ với mọi ma trận $B$ cỡ $n \times p$, và $N(B) \subseteq N(AB)$.
3. Chứng minh rằng $C(AB) = C(A)$ khi $B$ khả nghịch, và cho một ví dụ có $C(AB) \neq C(A)$.
4. Chứng minh rằng $N(A^{\mathsf T}A) = N(A)$. Hãy dùng đẳng thức $\mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = \lVert A\mathbf{x} \rVert^2$.
:::

::: exercise exr:subspaces-of-plane {level=3}
Cho $S$ là một không gian con của $\mathbb{R}^2$.

1. Giả sử $S \neq \{\mathbf{0}\}$, và lấy $\mathbf{v} \neq \mathbf{0}$ thuộc $S$. Chứng minh rằng $S$ chứa đường thẳng $\operatorname{span}(\mathbf{v})$.
2. Giả sử $S$ còn chứa một vectơ $\mathbf{w}$ không nằm trên đường thẳng đó. Chứng minh rằng $\mathbf{v}$ và $\mathbf{w}$ sinh ra $\mathbb{R}^2$, do đó $S = \mathbb{R}^2$. Bạn có thể dùng sự kiện: một ma trận cỡ $2 \times 2$ có hai cột không là bội của nhau thì khả nghịch.
3. Suy ra các không gian con của $\mathbb{R}^2$ là $\{\mathbf{0}\}$, các đường thẳng qua gốc tọa độ và $\mathbb{R}^2$.
:::

::: exercise exr:finite-union {level=4 source=roman2008}
Bài tập này mở rộng @exr:union-of-two cho nhiều không gian con hơn.

1. Cho $U_1, \dots, U_k$ là các không gian con của một không gian vectơ thực $V$, mỗi không gian đều khác $V$. Chứng minh rằng $V \neq U_1 \cup \dots \cup U_k$. Một cách làm: chọn $\mathbf{u}$ nằm ngoài $U_1$, và bằng quy nạp chọn một vectơ $\mathbf{w}$ nằm ngoài $U_2 \cup \dots \cup U_k$; xét các vectơ $\mathbf{w} + t\mathbf{u}$ với $k + 1$ số $t$ khác nhau, và chỉ ra rằng có hai vectơ trong số đó cùng nằm trong một $U_i$.
2. Chứng minh trên đã dùng tính chất nào của $\mathbb{R}$? Chứng minh rằng $\mathbb{F}_2^2$ là hợp của ba đường thẳng qua gốc tọa độ của nó.
3. Cho $F$ là một trường có $q$ phần tử. Chứng minh rằng $F^2$ có đúng $q + 1$ đường thẳng qua gốc tọa độ, và nó là hợp của các đường thẳng đó.

Roman xét hợp của các không gian con trên các trường có kích thước bất kỳ [@roman2008, Chapter 1].
:::

::: exercise exr:fibonacci-space {level=4 compute=true source=hefferon2020}
Gọi $W$ là không gian con gồm các dãy có $a_{k+2} = a_{k+1} + a_k$.

1. Chứng minh rằng một dãy thuộc $W$ được xác định bởi $a_0$ và $a_1$, và ánh xạ $\mathbf{a} \mapsto (a_0, a_1)$ là một tương ứng một-một giữa $W$ và $\mathbb{R}^2$ bảo toàn tổng và bội.
2. Tìm hai số $r$ sao cho $(1, r, r^2, \dots)$ thuộc $W$, và viết dãy Fibonacci thành tổ hợp của hai dãy đó. Ta được công thức Binet $F_k = (\varphi^k - \psi^k)/\sqrt5$ với $\varphi = (1 + \sqrt5)/2$ và $\psi = (1 - \sqrt5)/2$.
3. Viết một chương trình tính $F_k$ theo quy tắc truy hồi bằng số học số nguyên, và theo công thức Binet bằng `float64`. Tìm $k$ đầu tiên mà giá trị làm tròn của công thức khác $F_k$, và giải thích vì sao.
4. Dùng công thức, chứng minh rằng $F_{k+1}/F_k$ dần tới $\varphi$.

Hefferon giải các hệ thức truy hồi tuyến tính bằng không gian vectơ trong một chủ đề của cuốn sách [@hefferon2020, Topic: Linear Recurrences].
:::

## Cùng trao đổi

- Cùng một người bạn thảo luận vì sao tám quy tắc của không gian vectơ không nói gì về độ dài, góc hay tích của hai vectơ. Những kết quả nào của Chương 1 vẫn còn đúng trong một không gian hàm, và những kết quả nào cần thêm cấu trúc?
- Giải thích cho một người bạn vì sao một không gian con phải đi qua gốc tọa độ. Hãy dùng một đường thẳng trong mặt phẳng không qua gốc tọa độ và chỉ ra điều kiện nào của phép thử bị vi phạm đầu tiên.
- Thảo luận vì sao mã Hamming cần đúng 3 bit kiểm tra cho 4 bit dữ liệu. Điều gì thay đổi khi có 4 bit kiểm tra, với 15 vị trí?
- Dạy cho ai đó phép thử không gian con với ba tập trong mặt phẳng: một đường thẳng qua gốc tọa độ, một đường tròn và hai trục tọa độ. Để họ tự tìm điều kiện bị vi phạm của mỗi tập.
- Một dự án nhỏ: gửi một thông điệp ngắn qua một “đường truyền có nhiễu” do một người bạn tạo ra, người này có thể đổi một bit trong mỗi khối 7 bit. Mã hóa mỗi chữ cái thành hai khối của mã Hamming, giải mã bằng hội chứng, rồi so sánh thông điệp nhận được với bản gốc.
