---
title: "Định lý Valiant"
source: content/D14-computational-complexity/07-counting-complexity/03-shrp-valiant.md
source_hash: "eadba6be"
translator: agent
reviewed_by: ""
---

Năm 1979, L. G. Valiant chứng minh rằng vĩnh thức khó như mỗi hàm trong $\mathrm{\#P}$ [@valiant1979]. Mục này chứng minh điều đó cho các phần tử nguyên, còn @sec:shrp-zero-one chứng minh cho các phần tử $0$ và $1$.

::: theorem thm:shrp-valiant (Valiant, các phần tử nguyên) {lean="none: Mathlib có vĩnh thức, nhưng chưa có phép quy dẫn trong thời gian đa thức"}
Cho $\varphi$ là một công thức có $n$ biến và $m \geq 1$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba literal, và gọi $s$ là số phép gán thỏa mãn $\varphi$. Trong thời gian đa thức, có thể tính một ma trận vuông $M_\varphi$ có không quá $19m + n$ hàng và có các phần tử trong $\{-1, 0, 1, 2, 3\}$ sao cho
$$ \operatorname{perm} M_\varphi = 4^{3m} \, s . $$ {#eq:shrp-valiant}
Vậy vĩnh thức của các ma trận nguyên là #P-khó.
:::

Trong định lý này, một mệnh đề tuyển được phép chứa một literal hai lần, hoặc chứa cả một biến lẫn phủ định của biến đó. Vậy $x \vee y \vee y$ có thể thay cho một mệnh đề tuyển có hai literal. Số $n$ đếm tất cả các biến, kể cả những biến không có mặt trong mệnh đề tuyển nào.

Theo @prop:shrp-covers, ta cần một đồ thị có hướng mà các phủ chu trình có tổng trọng số là $4^{3m} s$.

1. Đồ thị của một biến có đúng hai phủ chu trình, “đúng” và “sai”.
2. Đồ thị của một mệnh đề tuyển có ba cung đặc biệt, mỗi literal một cung. Đồ thị này có một phủ chu trình cho mỗi cách chọn các cung đặc biệt, trừ cách chọn cả ba.
3. Một chỗ nối gắn một cung đặc biệt của một mệnh đề tuyển với một cung của một biến. Trong tổng trọng số, chỉ những phủ dùng đúng một trong hai cung là được tính đến, và chỗ nối nhân trọng số của những phủ đó với $4$.
4. Vậy một phủ được tính đến là một phép gán, và các cung đặc biệt mà phủ đó dùng ứng với các literal sai. Không mệnh đề tuyển nào được có ba literal sai.

## Biến và mệnh đề tuyển

Giả sử literal $x$ có mặt ở $p$ vị trí trong $\varphi$ và $\neg x$ có mặt ở $q$ vị trí. Nếu một mệnh đề tuyển chứa $x$ hai lần, thì đó là hai vị trí. *Đồ thị của biến* $x$ có một đỉnh đáy và hai chu trình đi qua đỉnh này (@fig:shrp-variable). *Chu trình đúng*, tức là chu trình ứng với giá trị đúng, có $p$ cung, mỗi vị trí của $x$ một cung. *Chu trình sai*, tức là chu trình ứng với giá trị sai, có $q$ cung, mỗi vị trí của $\neg x$ một cung. Mọi đỉnh trừ đỉnh đáy đều có khuyên. Nếu $p = 0$, thì chu trình đúng là một khuyên tại đỉnh đáy không ứng với vị trí nào, và với $q = 0$ cũng vậy. Với $p = 1$, chu trình cũng là một khuyên tại đỉnh đáy, nhưng khuyên này ứng với vị trí đó.

::: figure fig:shrp-variable {fig=d14-shrp-variable width=1}
Đồ thị của một biến với $p = 3$ và $q = 2$, và hai phủ chu trình của đồ thị này. Đỉnh đáy không có khuyên.
:::

::: lemma lem:shrp-variable (Hai phủ) {lean="none: một đồ thị nhỏ; chứng minh dài một đoạn văn"}
Đồ thị của một biến có đúng hai phủ chu trình. Một phủ gồm chu trình đúng và các khuyên trên chu trình sai, phủ kia gồm chu trình sai và các khuyên trên chu trình đúng.
:::

::: proof
Phủ chứa một cung đi ra từ đỉnh đáy. Giả sử đó là cung đầu tiên của chu trình đúng. Trừ khi chu trình này chỉ có một cung, điểm cuối của cung đó không phải là đỉnh đáy, nên điểm cuối này không dùng khuyên của mình, và phủ chứa cung tiếp theo của chu trình. Cứ như vậy cho đến khi về tới đỉnh đáy. Bây giờ từ đỉnh đáy không thể tới được đỉnh nào trên chu trình sai. Vậy đỉnh đầu tiên trên chu trình sai dùng khuyên của mình, rồi đến đỉnh thứ hai, và cứ thế tiếp tục. Lập luận này vẫn đúng khi đổi vai trò của hai chu trình.
:::

*Đồ thị của mệnh đề tuyển* có các đỉnh $1, 2, 3$ và một tâm $4$. Các cung trong của đồ thị là $1 \to 2$ và $2 \to 1$, cùng với $i \to 4$ và $4 \to i$ với $i = 1, 2, 3$. Ngoài ra có ba cung ngoài: $e_1$ từ $1$ tới $2$, $e_2$ từ $2$ tới $3$, và $e_3$ từ $3$ tới $1$ (@fig:shrp-clause).

::: figure fig:shrp-clause {fig=d14-shrp-clause width=0.95}
Bên trái: đồ thị của một mệnh đề tuyển, với các cung trong màu đen và ba cung ngoài được tô màu. Bên phải: phủ chu trình duy nhất chứa $e_2$ và không chứa cung ngoài nào khác.
:::

::: lemma lem:shrp-clause (Mọi cách chọn trừ một) {lean="none: một bảng có tám hàng cho một đồ thị có bốn đỉnh"}
Với mỗi tập $F \subseteq \{e_1, e_2, e_3\}$ có $F \neq \{e_1, e_2, e_3\}$, có đúng một phủ chu trình của đồ thị của mệnh đề tuyển mà các cung ngoài của phủ là đúng các cung trong $F$. Không có phủ nào chứa cả ba cung ngoài.
:::

::: proof
Nếu một phủ chứa cả ba cung ngoài, thì ba cung này tạo thành một chu trình qua $1, 2, 3$. Khi đó tâm phải có một khuyên, nhưng tâm không có khuyên. Bảng cho bảy tập còn lại là @exr:shrp-clause-table. Ta trình bày một trường hợp, $F = \{e_2\}$. Cung $e_2$ đi từ $2$ tới đỉnh $3$. Cung trong duy nhất đi ra từ đỉnh $3$ dẫn tới $4$. Phủ phải rời đỉnh $1$ theo $1 \to 2$ hoặc $1 \to 4$. Nhưng đã có cung từ $3$ tới $4$, nên cung cần tìm là $1 \to 2$, và cung $4 \to 1$ khép kín chu trình.
:::

Ta lấy tất cả các đồ thị của các biến và tất cả các đồ thị của các mệnh đề tuyển gộp lại, và gọi đồ thị này là $G_0$. Mỗi vị trí trong $3m$ vị trí của $\varphi$ cho một cặp cung trong $G_0$: một cung ngoài $e$ của mệnh đề tuyển chứa vị trí đó, và một cung $f$ của biến ở vị trí đó. Không cung nào thuộc hai cặp.

::: lemma lem:shrp-good-covers (Phép gán là phủ) {lean="none: một song ánh giữa các phép gán và các phủ của một đồ thị dựng từ một công thức"}
Số phủ chu trình của $G_0$ chứa đúng một cung của mỗi cặp là $s$.
:::

::: proof
Cho $C$ là một phủ như vậy. Theo @lem:shrp-variable, $C$ chứa chu trình đúng hoặc chu trình sai của mỗi biến. Điều này xác định một phép gán. Cung $f$ của một vị trí thuộc $C$ khi và chỉ khi literal ở vị trí này đúng. Vậy $C$ chứa cung ngoài $e$ khi và chỉ khi literal đó sai. Theo @lem:shrp-clause, không mệnh đề tuyển nào có ba literal sai, nên phép gán thỏa mãn $\varphi$. Ngược lại, một phép gán thỏa mãn xác định phủ trên các đồ thị của các biến, và do đó xác định các cung ngoài được dùng. Trong mỗi mệnh đề tuyển, không phải cả ba cung ngoài đều được dùng, nên có đúng một cách bổ sung cho đủ phủ.
:::

## Chỗ nối

Bây giờ ta thay mỗi cặp bằng một đồ thị có bốn đỉnh $1, 2, 3, 4$ và các trọng số
$$ X = \begin{pmatrix} 0 & 1 & -1 & -1 \\ 1 & -1 & 1 & 1 \\ 0 & 1 & 1 & 2 \\ 0 & 1 & 3 & 0 \end{pmatrix} . $$ {#eq:shrp-junction}
Giả sử cặp này gồm $e$ từ $u$ tới $u'$ và $f$ từ $v$ tới $v'$. Bỏ cả hai cung. Thêm các cung $u \to 1$ và $4 \to u'$ thay cho $e$, và thêm $v \to 4$ và $1 \to v'$ thay cho $f$, tất cả đều có trọng số $1$ (@fig:shrp-junction). Vậy đường của $e$ vào chỗ nối tại $1$ và ra tại $4$, còn đường của $f$ đi theo chiều ngược lại.

::: figure fig:shrp-junction {fig=d14-shrp-junction width=0.95}
Một chỗ nối thay cho hai cung. Các cung của đường thứ nhất được tô màu, các cung của đường thứ hai vẽ bằng nét đứt. Các số là các trọng số trong $X$.
:::

Một phủ chu trình có thể dùng những cung nào ở bên ngoài? Gọi $I \subseteq \{1, 4\}$ là tập các đỉnh của chỗ nối mà phủ đi vào từ bên ngoài, và $O \subseteq \{1, 4\}$ là tập các đỉnh mà từ đó phủ đi ra ngoài. Các đỉnh trong $O$ đã có cung đi ra, và các đỉnh trong $I$ đã có cung đi vào. Vậy phần của phủ bên trong chỗ nối chọn một phần tử của $X$ trong mỗi hàng không thuộc $O$ và trong mỗi cột không thuộc $I$. Tổng trọng số của các cách chọn này là vĩnh thức của ma trận $X(O; I)$, tức là $X$ sau khi bỏ các hàng trong $O$ và các cột trong $I$. Nếu $|O| \neq |I|$, thì không có cách chọn nào như vậy. Còn lại sáu trường hợp:

| Phủ làm gì | $O$ | $I$ | $\operatorname{perm} X(O; I)$ |
| --- | --- | --- | --- |
| không dùng các cung bên ngoài | $\emptyset$ | $\emptyset$ | $0$ |
| dùng đường của $e$ | $\{4\}$ | $\{1\}$ | $4$ |
| dùng đường của $f$ | $\{1\}$ | $\{4\}$ | $4$ |
| đi từ $u$ tới $v'$ | $\{1\}$ | $\{1\}$ | $0$ |
| đi từ $v$ tới $u'$ | $\{4\}$ | $\{4\}$ | $0$ |
| dùng cả bốn cung bên ngoài | $\{1, 4\}$ | $\{1, 4\}$ | $0$ |

::: example ex:shrp-junction (Hai trong sáu điều kiện)
Với đường của $e$, bỏ hàng $4$ và cột $1$ rồi khai triển theo hàng thứ nhất:
$$ \operatorname{perm} \begin{pmatrix} 1 & -1 & -1 \\ -1 & 1 & 1 \\ 1 & 1 & 2 \end{pmatrix} = 1 \cdot (2 + 1) - 1 \cdot (-2 + 1) - 1 \cdot (-1 + 1) = 3 + 1 - 0 = 4 . $$
Nếu phủ dùng cả bốn cung bên ngoài, thì còn lại các hàng và các cột $2$ và $3$, và $\operatorname{perm} \begin{pmatrix} -1 & 1 \\ 1 & 1 \end{pmatrix} = -1 + 1 = 0$.
:::

::: pitfall pit:shrp-junction-weight (Vẫn có các phủ xấu)
Chỗ nối không cấm các trường hợp xấu. Một số phủ đi từ $u$ tới $v'$ có trọng số khác $0$. Chỉ có tổng của các trọng số này là $0$.
:::

## Tất cả các chỗ nối cùng nhau

::: proof {of=thm:shrp-valiant}
Gọi $G$ là đồ thị thu được từ $G_0$ sau cả $3m$ phép thay. Ta gọi một cung của $G$ là cung bên ngoài nếu cung đó không ở bên trong một chỗ nối nào. Phân loại các phủ chu trình của $G$ theo tập $E$ các cung bên ngoài của chúng. Cho $E$ là một tập sao cho mỗi đỉnh ở ngoài các chỗ nối là điểm đầu của đúng một cung trong $E$ và là điểm cuối của đúng một cung trong $E$. Trong chỗ nối thứ $j$, tập này xác định các tập $O_j$ và $I_j$. Các cách chọn bên trong những chỗ nối khác nhau không phụ thuộc vào nhau, và mọi cung bên ngoài đều có trọng số $1$. Vậy các phủ có tập $E$ có tổng trọng số là
$$ \prod_{j=1}^{3m} \operatorname{perm} X(O_j; I_j) , $$
trong đó một thừa số với $|O_j| \neq |I_j|$ là $0$. Theo bảng, tích này là $0$ nếu có ít nhất một chỗ nối không được dùng theo đường của $e$ hoặc theo đường của $f$. Trong trường hợp còn lại, tích này là $4^{3m}$.

Các tập $E$ thuộc loại thứ hai tương ứng một một với các phủ của $G_0$ chứa đúng một cung của mỗi cặp. Đặt $e$ thay cho $u \to 1$ và $4 \to u'$, và đặt $f$ thay cho $v \to 4$ và $1 \to v'$. Theo @lem:shrp-good-covers, có $s$ phủ như vậy. Vậy tổng trọng số của tất cả các phủ chu trình của $G$ là $4^{3m} s$. Theo @prop:shrp-covers, đây là vĩnh thức của ma trận $M_\varphi$ của $G$.

*Kích thước.* Có $4 \cdot 3m$ đỉnh trong các chỗ nối và $4m$ đỉnh trong các đồ thị của các mệnh đề tuyển. Đồ thị của một biến có $1 + \max(p - 1, 0) + \max(q - 1, 0) \leq 1 + p + q$ đỉnh. Tổng của $p + q$ theo tất cả các biến là $3m$, nên $G$ có không quá $12m + 4m + 3m + n = 19m + n$ đỉnh.

*Các phần tử.* Giữa hai đỉnh khác nhau ở ngoài các chỗ nối có nhiều nhất một cung, và ở ngoài một chỗ nối, phần tử $2$ chỉ xuất hiện với một biến không có mặt trong mệnh đề tuyển nào: đỉnh đáy của biến này có hai khuyên. Mọi phần tử khác đều là $0$, $1$ hoặc là phần tử của $X$.

*Tính khó.* Cho $f \in \mathrm{\#P}$. Theo @thm:shrp-sharp-sat, từ $x$ ta tính được một công thức $\varphi$ có $f(x)$ phép gán thỏa mãn và có $m \geq 1$ mệnh đề tuyển, mỗi mệnh đề tuyển có ba literal. Một câu hỏi về $\operatorname{perm} M_\varphi$ và một phép chia cho $4^{3m}$ cho ta $f(x)$.
:::

::: example ex:shrp-valiant-small (Một mệnh đề tuyển và hai mệnh đề tuyển)
Công thức $x_1 \vee x_2 \vee x_3$ có $m = 1$ và $s = 7$. Mỗi biến có $p = 1$ và $q = 0$, nên đồ thị của biến là một đỉnh. Ma trận có $12 + 4 + 3 = 19$ hàng, và vĩnh thức của ma trận là $4^3 \cdot 7 = 448$.

Công thức $(x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_3)$ sai với hai trong tám phép gán: mệnh đề tuyển thứ nhất sai với $0, 0, 0$ và mệnh đề tuyển thứ hai sai với $1, 1, 0$. Biến $x_3$ có $p = 2$, nên đồ thị của biến này có hai đỉnh. Ma trận có $24 + 8 + 4 = 36$ hàng, và vĩnh thức của ma trận là $4^6 \cdot 6 = 24\,576$.
:::

Nếu một công thức không thỏa được, thì ma trận của công thức đó có vĩnh thức là $0$. Vậy với các ma trận nguyên, ngay câu hỏi “có phải $\operatorname{perm} M = 0$ không?” đã khó như phần bù của $\mathrm{3SAT}$.

::: check chk:shrp-valiant
1. Cách dựng cho kết quả gì với công thức $x_1 \vee x_1 \vee x_1$ chỉ có một biến $x_1$? Tìm $p$, $q$, số hàng và vĩnh thức.
2. Vì sao không thể dùng định thức thay cho vĩnh thức trong chứng minh của @thm:shrp-valiant?
3. Tính $\operatorname{perm} X$ bằng cách khai triển theo cột thứ nhất.
:::
