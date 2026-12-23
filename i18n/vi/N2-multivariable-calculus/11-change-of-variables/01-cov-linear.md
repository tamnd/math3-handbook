---
title: Phép đổi biến tuyến tính
source: content/N2-multivariable-calculus/11-change-of-variables/01-cov-linear.md
source_hash: "afa27af4"
translator: agent
reviewed_by: ""
---

A1 đã chứng tỏ rằng một ma trận vuông $A$ nhân thể tích với $|\det A|$ (@thm:det-volume). Ở đó, chứng minh là chính xác cho các hộp, còn với các tập khác nó đưa ra một lập luận với lưới các hình lập phương nhỏ, và để bước cuối cùng cho một tập sau. Với tích phân của Chương 10, ta có thể làm cho bước đó chính xác với mỗi tập đo được Jordan. Sau đó ta chuyển từ thể tích sang tích phân: một phép đổi biến tuyến tính nhân một tích phân với $|\det A|$.

## Ảnh của các tập mỏng

Câu hỏi đầu tiên là liệu $A(D)$ có thể tích hay không. Biên của nó phải có thể tích không. Bổ đề sau chứng tỏ rằng các ánh xạ không kéo giãn khoảng cách quá nhiều giữ cho các tập có thể tích không vẫn mỏng.

::: lemma lem:cov-lipschitz-content-zero (Ảnh của các tập có thể tích không) {lean="none: chứng minh cần phủ một tập có thể tích không bởi các hình lập phương nhỏ, và chứng minh này dài"}
1. Cho $Z \subseteq \mathbb{R}^n$ có thể tích không, và cho $\mathbf{g} \colon Z \to \mathbb{R}^n$ thỏa mãn $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ với mọi $\mathbf{x}, \mathbf{y}$ thuộc $Z$. Khi đó $\mathbf{g}(Z)$ có thể tích không.
2. Cho $U \subseteq \mathbb{R}^n$ là tập mở, cho $\mathbf{g} \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$, và cho $Z$ là một tập có thể tích không mà bao đóng của nó là một tập con compact của $U$. Khi đó $\mathbf{g}(Z)$ có thể tích không.
:::

Điều kiện trong phần 1 là một [[lipschitz-condition|điều kiện Lipschitz]] với hằng số $L$, như trong N1 (@def:lipschitz), bây giờ cho một ánh xạ giữa hai không gian cùng số chiều.

::: proof
1. Cho $\varepsilon > 0$, và phủ $Z$ bởi các hộp $B_1, \dots, B_k$ có tổng thể tích nhỏ hơn $\varepsilon$. Trước hết ta thay các hộp bằng các hình lập phương. Cho $s > 0$ nhỏ, và chia $\mathbb{R}^n$ thành một lưới các hình lập phương đóng cạnh $s$. Một hộp có các cạnh $h_1, \dots, h_n$ gặp nhiều nhất $(h_1/s + 2) \cdots (h_n/s + 2)$ hình lập phương của lưới, với tổng thể tích không quá $(h_1 + 2s) \cdots (h_n + 2s)$. Khi $s \to 0$, đại lượng này dần tới $h_1 \cdots h_n$. Vậy với $s$ đủ nhỏ, các hình lập phương của lưới gặp các hộp $B_j$ phủ $Z$ và có tổng thể tích nhỏ hơn $2\varepsilon$. Gọi $C_1, \dots, C_m$ là các hình lập phương này, sao cho $m s^n < 2\varepsilon$.

Hai điểm của cùng một hình lập phương $C_i$ cách nhau không quá $\sqrt{n} \, s$, độ dài đường chéo của nó. Cố định một điểm $\mathbf{z}_i$ của $Z \cap C_i$ khi tập này khác rỗng. Mỗi điểm của $\mathbf{g}(Z \cap C_i)$ cách $\mathbf{g}(\mathbf{z}_i)$ không quá $L \sqrt{n} \, s$, nên nó nằm trong hình lập phương có tâm $\mathbf{g}(\mathbf{z}_i)$ và cạnh $2L\sqrt{n} \, s$. $m$ hình lập phương này phủ $\mathbf{g}(Z)$, và tổng thể tích của chúng là
$$ m \, (2 L \sqrt{n})^n s^n < (2 L \sqrt{n})^n \cdot 2\varepsilon . $$
Hằng số $(2L\sqrt{n})^n$ không phụ thuộc vào $\varepsilon$, nên $\mathbf{g}(Z)$ có thể tích không.

2. Gọi $K$ là bao đóng của $Z$. Mỗi điểm của $K$ là tâm của một hình lập phương đóng nằm trong $U$, vì $U$ mở. Phần trong của các hình lập phương này phủ tập compact $K$, nên hữu hạn trong số chúng đã phủ được nó, chẳng hạn phần trong của $Q_1, \dots, Q_k$. Các đạo hàm riêng của $\mathbf{g}$ liên tục trên hình lập phương compact $Q_j$, nên chuẩn toán tử của $D\mathbf{g}$ (@def:operator-norm) bị chặn trên đó bởi một số $M_j$. Một hình lập phương là tập lồi, nên bất đẳng thức giá trị trung bình (@thm:mean-value-inequality) cho $\lVert \mathbf{g}(\mathbf{x}) - \mathbf{g}(\mathbf{y}) \rVert \le M_j \lVert \mathbf{x} - \mathbf{y} \rVert$ với $\mathbf{x}, \mathbf{y}$ thuộc $Q_j$. Theo phần 1, mỗi tập $\mathbf{g}(Z \cap Q_j)$ có thể tích không, và $\mathbf{g}(Z)$ là hợp của chúng.
:::

Một ánh xạ tuyến tính thỏa mãn điều kiện của phần 1 với $L = \lVert A \rVert$, chuẩn toán tử, vì $\lVert A\mathbf{x} - A\mathbf{y} \rVert \le \lVert A \rVert \lVert \mathbf{x} - \mathbf{y} \rVert$. Một ma trận khả nghịch là một song ánh liên tục của $\mathbb{R}^n$ có ánh xạ ngược liên tục, nên nó biến điểm trong thành điểm trong và điểm biên thành điểm biên: $\partial \big( A(D) \big) = A(\partial D)$. Do đó ảnh của một tập đo được Jordan qua một ma trận khả nghịch là đo được Jordan.

## Thể tích

::: theorem thm:linear-change-volume (Đổi biến tuyến tính)
Cho $A$ là một ma trận khả nghịch cỡ $n \times n$ và cho $D \subseteq \mathbb{R}^n$ đo được Jordan. Khi đó $A(D)$ đo được Jordan, và
$$ v\big( A(D) \big) = |\det A| \, v(D) . $$ {#eq:cov-linear-volume}
Nếu $f$ bị chặn và liên tục trên $A(D)$, thì
$$ \int_{A(D)} f = |\det A| \int_D f \circ A . $$ {#eq:cov-linear-integral}
:::

::: lean thm:linear-change-volume
:::

@fig:cov-det-volume cho thấy hình ảnh trong mặt phẳng. Lưới các hình vuông đơn vị biến thành một lưới các hình bình hành bằng nhau, và mỗi hình bình hành có diện tích $|\det A|$. Một tập gồm nhiều hình vuông nhỏ biến thành một tập gồm cùng số hình bình hành nhỏ.

::: figure fig:cov-det-volume {fig=n2-det-volume width=0.85}
Ma trận $A = \begin{bmatrix} 2 & 1 \\ 0.5 & 1.5 \end{bmatrix}$ với $\det A = 2.5$. (a) Hình vuông đơn vị, được tô, và một lưới các hình vuông cạnh $\frac14$. (b) Ảnh của chúng. Hình vuông đơn vị biến thành hình bình hành dựng trên các cột $A\mathbf{e}_1 = (2, 0.5)$ và $A\mathbf{e}_2 = (1, 1.5)$, có diện tích 2.5, và mỗi hình vuông nhỏ biến thành một hình bình hành nhỏ có diện tích $2.5/16$.
:::

::: proof
Ta đã thấy $A(D)$ đo được Jordan. Chứng minh công thức thể tích gồm ba bước.

*Bước 1: một ma trận sơ cấp và một hộp.* Cho $E$ là một ma trận sơ cấp và $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ là một hộp. Nếu $E$ đổi chỗ hai tọa độ, $E(Q)$ là một hộp có cùng các cạnh theo một thứ tự khác. Nếu $E$ nhân tọa độ thứ $i$ với $c \ne 0$, $E(Q)$ là một hộp có cạnh thứ $i$ dài gấp $|c|$ lần. Trong cả hai trường hợp $v(E(Q)) = |\det E| \, v(Q)$. Cho $E$ là phép trượt cộng $c x_j$ vào tọa độ thứ $i$, với $j \ne i$, sao cho $\det E = 1$. Một điểm $\mathbf{y}$ thuộc $E(Q)$ khi các tọa độ khác tọa độ thứ $i$ của nó nằm trong các khoảng tương ứng và
$$ a_i + c \, y_j \le y_i \le b_i + c \, y_j . $$
Viết $\mathbf{y} = (\mathbf{y}', y_i)$, trong đó $\mathbf{y}'$ liệt kê các tọa độ còn lại, và gọi $Q'$ là hộp của các cạnh còn lại. Cố định $\mathbf{y}'$. Các giá trị $y_i$ sao cho $\mathbf{y}$ thuộc $E(Q)$ tạo thành một khoảng có độ dài $b_i - a_i$ khi $\mathbf{y}'$ thuộc $Q'$, và không có giá trị nào trong trường hợp ngược lại. Định lý Fubini (@thm:fubini-box) cho hàm bằng 1 trên $E(Q)$ và bằng 0 ở chỗ khác, hàm này khả tích trên một hộp lớn vì $E(Q)$ đo được Jordan, cho
$$ v\big( E(Q) \big) = \int_{Q'} (b_i - a_i) \, d\mathbf{y}' = v(Q) . $$
@fig:cov-shear cho thấy điều này khi $n = 2$: phép trượt dịch mỗi lát cắt ngang dọc theo chính nó và không làm thay đổi độ dài của lát cắt.

*Bước 2: một ma trận sơ cấp và một tập đo được Jordan.* Cho $Q$ là một hộp chứa $D$ và cho $P$ là một phân hoạch của $Q$. Gọi $S_1$ là hợp của các hộp con của $P$ nằm trong $D$, và $S_2$ là hợp của các hộp con gặp $D$. Khi đó $S_1 \subseteq D \subseteq S_2$, nên $E(S_1) \subseteq E(D) \subseteq E(S_2)$. Hai hộp con giao nhau trong một tập có thể tích không, và ảnh của chúng cũng vậy, theo @lem:cov-lipschitz-content-zero. Vậy @prop:volume-additive và bước 1 cho
$$ |\det E| \sum_{R \subseteq D} v(R) \le v\big( E(D) \big) \le |\det E| \sum_{R \cap D \ne \emptyset} v(R) . $$
Gọi $\mathbf{1}_D$ là hàm bằng 1 trên $D$ và bằng 0 trên $Q \setminus D$. Tổng ở vế trái là tổng dưới $L(\mathbf{1}_D, P)$, vì $m_R(\mathbf{1}_D) = 1$ khi và chỉ khi $R$ nằm trong $D$. Tổng ở vế phải là tổng trên $U(\mathbf{1}_D, P)$, vì $M_R(\mathbf{1}_D) = 1$ khi và chỉ khi $R$ gặp $D$. Hàm $\mathbf{1}_D$ khả tích với tích phân $v(D)$ (@prop:mult-continuous-region), nên theo @prop:mult-riemann-criterion có những phân hoạch mà với chúng cả hai tổng gần $v(D)$ bao nhiêu tùy ý. Do đó $v(E(D)) = |\det E| \, v(D)$.

*Bước 3: một ma trận khả nghịch bất kỳ.* Viết $A = E_1 E_2 \cdots E_k$ thành tích của các ma trận sơ cấp, như trong A1. Khi đó $A(D) = E_1(E_2(\cdots E_k(D)))$, mỗi bước biến một tập đo được Jordan thành một tập đo được Jordan, và mỗi bước nhân thể tích với $|\det E_j|$. Tích của các số này là $|\det A|$, vì định thức của một tích là tích các định thức.

Với tích phân, đặt $g = f \circ A$, hàm này bị chặn và liên tục trên $D$. Cho $Q$ và $P$ như trong bước 2, cho $g_D$ bằng $g$ trên $D$ và bằng 0 trên $Q \setminus D$, và cho $f_{A(D)}$ bằng $f$ trên $A(D)$ và bằng 0 ở chỗ khác. Các giá trị của $f_{A(D)}$ trên $A(R)$ là các giá trị của $g_D$ trên $R$, nên chúng nằm giữa $m_R(g_D)$ và $M_R(g_D)$. Các tập $A(R)$ đo được Jordan, chúng phủ $A(Q)$, và hai tập trong số đó giao nhau trong một tập có thể tích không. Hàm $f_{A(D)}$ khả tích trên mỗi $A(R)$, vì trên một hộp lớn, hàm bằng $f_{A(D)}$ trên $A(R)$ và bằng 0 ở chỗ khác liên tục trừ trên tập $\partial A(D) \cup \partial A(R)$ có thể tích không (@thm:mult-integrable-content-zero). Vậy theo @prop:volume-additive và công thức thể tích,
$$ |\det A| \, L(g_D, P) \le \sum_R \int_{A(R)} f_{A(D)} = \int_{A(D)} f \le |\det A| \, U(g_D, P) . $$
Ở đây ta cũng dùng sự kiện rằng tích phân của $f_{A(D)}$ trên $A(Q)$ là tích phân của $f$ trên $A(D)$, vì $f_{A(D)}$ bằng 0 bên ngoài $A(D)$. Hàm $g_D$ khả tích trên $Q$ theo @prop:mult-continuous-region, nên với $P$ thích hợp cả hai cận gần $|\det A| \int_Q g_D = |\det A| \int_D g$ bao nhiêu tùy ý.
:::

::: figure fig:cov-shear {fig=n2-shear width=0.85}
Một phép trượt giữ nguyên diện tích. (a) Một hình chữ nhật được cắt thành các lát ngang. (b) Ảnh của nó qua $(x, y) \mapsto (x + 0.8 y, \, y)$. Mỗi lát trượt dọc theo chính nó một đoạn $0.8 y$ và giữ nguyên độ dài, nên theo định lý Fubini hình bình hành và hình chữ nhật có cùng diện tích.
:::

Nếu $A$ không khả nghịch, thì $A(D)$ nằm trong một không gian con $W$ có số chiều nhỏ hơn. Một ma trận khả nghịch $B$ biến $W$ vào siêu phẳng $x_n = 0$, và một phần bị chặn của siêu phẳng này nằm trong một hộp mỏng, nên nó có thể tích không. Theo @lem:cov-lipschitz-content-zero áp dụng cho $B^{-1}$, tập $A(D)$ có thể tích không, và @eq:cov-linear-volume đúng với cả hai vế bằng 0.

## Ví dụ

::: example ex:cov-ellipse (Diện tích của một elip)
Cho $a, b > 0$. Elip $E = \{ (x, y) : x^2/a^2 + y^2/b^2 \le 1 \}$ là ảnh của hình tròn đơn vị $D$ qua ma trận $A = \begin{bmatrix} a & 0 \\ 0 & b \end{bmatrix}$: điểm $(u, v)$ biến thành $(au, bv)$, và $u^2 + v^2 \le 1$ khi và chỉ khi $(au)^2/a^2 + (bv)^2/b^2 \le 1$. Hình tròn đơn vị có diện tích $\pi$, nên theo @eq:cov-linear-volume elip có diện tích $ab\pi$. Cùng lập luận đó với một ma trận chéo cỡ $3 \times 3$ cho thể tích $\frac43 \pi abc$ của ellipsoid có các bán trục $a$, $b$ và $c$, một khi ta biết thể tích $\frac43 \pi$ của quả cầu đơn vị, được tính trong @sec:cov-spherical.
:::

Trong thực hành, ta thường biết các biến mới như những hàm của các biến cũ, $\mathbf{u} = B\mathbf{x}$. Khi đó $\mathbf{x} = A\mathbf{u}$ với $A = B^{-1}$, và $|\det A| = 1/|\det B|$.

::: example ex:cov-parallelogram (Một hình bình hành)
Cho $T$ là hình bình hành giới hạn bởi các đường thẳng $x + y = 0$, $x + y = 1$, $x - 2y = 0$ và $x - 2y = 3$. Ta tính $\iint_T (x + y)^2 \, dA$. Các biến mới $u = x + y$ và $v = x - 2y$ biến $T$ thành hình chữ nhật $R = [0, 1] \times [0, 3]$. Ở dạng ma trận, $\mathbf{u} = B\mathbf{x}$ với
$$ B = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix}, \qquad \det B = -3 , $$
nên $T = A(R)$ với $A = B^{-1}$ và $|\det A| = \frac13$. Hàm dưới dấu tích phân là $u^2$ theo các biến mới. Theo @eq:cov-linear-integral,
$$ \iint_T (x + y)^2 \, dA = \frac13 \iint_R u^2 \, du \, dv = \frac13 \cdot \frac13 \cdot 3 = \frac13 . $$
Theo các biến cũ, $T$ không thuộc loại nào trong hai loại của Chương 10 một cách đơn giản, và tích phân cần ba mảnh.
:::

::: pitfall pit:cov-inverse-factor
Thừa số trong @eq:cov-linear-integral thuộc về ánh xạ từ các biến mới sang các biến cũ, $\mathbf{x} = A\mathbf{u}$. Khi phép đổi biến được cho dưới dạng $\mathbf{u} = B\mathbf{x}$, thừa số là $1/|\det B|$, không phải $|\det B|$. Một phép kiểm tra: miền mới $R$ trong @ex:cov-parallelogram có diện tích 3, và $T$ có diện tích $v(T) = \frac13 \cdot 3 = 1$. Với thừa số sai, $v(T)$ sẽ bằng 9.
:::

::: check chk:cov-linear
1. Tìm diện tích của hình bình hành $\{ (x, y) : 0 \le x - y \le 2, \ 0 \le x + 3y \le 4 \}$.
2. Ma trận $A$ quay mặt phẳng một góc $\alpha$, và $D$ là một hình tròn có tâm tại gốc tọa độ. Chứng tỏ rằng $\iint_D f(A\mathbf{u}) \, d\mathbf{u} = \iint_D f \, dA$ với mọi $f$ liên tục trên $D$.
:::
