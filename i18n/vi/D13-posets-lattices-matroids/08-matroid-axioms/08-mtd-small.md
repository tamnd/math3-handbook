---
title: "Các matroid nhỏ và hình vẽ"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/08-mtd-small.md
source_hash: "3a907803"
translator: agent
reviewed_by: ""
---

Một matroid có hạng nhỏ thì vẽ được. Mục này vẽ các matroid hạng 3 bằng các điểm và các đường, và vẽ một matroid hạng 4 bằng các mặt phẳng của nó. Mục này giới thiệu các matroid đều, matroid Fano và matroid của Vámos, gom các từ của chương vào một bảng, và đếm các matroid có ít phần tử.

## Matroid đơn và hình vẽ của chúng

Phần tử khuyên và phần tử song song thêm rất ít vào cấu trúc: một phần tử khuyên nằm trong mọi phẳng, và các phần tử song song nằm trong cùng những phẳng. Vì vậy hình vẽ và danh sách các matroid thường bỏ chúng đi.

::: definition def:mtd-simple (Matroid đơn) {lean="none: Mathlib has no simple matroids at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Một matroid là một **matroid đơn** nếu nó không có phần tử khuyên và không có phần tử song song, tức là nếu mỗi tập có nhiều nhất hai phần tử đều độc lập.
:::

Trong một matroid đơn, các phẳng có hạng 0 và 1 là $\emptyset$ và các phần tử đơn lẻ. Một matroid đơn hạng 3 được vẽ như sau. Mỗi phần tử là một điểm. Mỗi phẳng hạng 2 có ít nhất ba phần tử là một đường đi qua các điểm của nó; các phẳng hạng 2 chỉ có hai điểm thì không được vẽ. Ba điểm phụ thuộc khi và chỉ khi chúng nằm trên một đường đã vẽ. Hai đường khác nhau của hình vẽ cắt nhau tại nhiều nhất một điểm, vì hai điểm chỉ nằm trong một phẳng hạng 2, đó là bao đóng của cặp điểm đó. Các đường không nhất thiết là đường thẳng. Với hạng 4, cùng ý tưởng đó dùng các mặt phẳng: bốn điểm phụ thuộc khi và chỉ khi chúng nằm trong một mặt phẳng đã vẽ.

Matroid của @sec:mtd-opening là matroid đơn hạng 3. Hình vẽ của nó là hai đường $abc$ và $cde$ cắt nhau tại điểm $c$. Mạch $abde$ không cần đường nào: bốn điểm trong hạng 3 luôn phụ thuộc. Matroid chu trình của $K_4$ được vẽ thành sáu điểm trên bốn đường, mỗi đường ứng với một tam giác, và mỗi điểm nằm trên hai đường.

## Matroid đều

::: definition def:mtd-uniform (Matroid đều) {lean="none: Mathlib has no uniform matroids at commit fc4f59e577f; see @exr:mtd-lean-uniform; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $0 \le k \le n$. **Matroid đều** $U_{k,n}$ là matroid trên $\{1, \dots, n\}$ mà các tập độc lập là các tập có nhiều nhất $k$ phần tử.
:::

Các luật dễ kiểm tra. Với (I3), nếu $\lvert I \rvert < \lvert J \rvert \le k$, thì mỗi $e \in J \setminus I$ cho $\lvert I \cup \{e\} \rvert \le k$. Các cơ sở là các tập có $k$ phần tử, các mạch là các tập có $k + 1$ phần tử, và $r(A) = \min(\lvert A \rvert, k)$. Matroid tự do là $U_{n,n}$, và matroid tầm thường là $U_{0,n}$. Với $k \ge 2$, matroid $U_{k,n}$ là matroid đơn. Hình vẽ của $U_{2,4}$ là bốn điểm trên một đường; hình vẽ của $U_{3,n}$ là $n$ điểm không có đường nào, không có ba điểm nào thẳng hàng.

Mỗi $U_{k,n}$ biểu diễn được trên $\mathbb{Q}$: các vectơ $(1, t, t^2, \dots, t^{k-1})$ với $t = 1, \dots, n$ có tính chất là $k$ vectơ bất kỳ trong số đó đều độc lập, theo định thức Vandermonde (@exr:vandermonde). Nhưng $U_{2,4}$ không biểu diễn được trên $\mathbb{F}_2$: bốn vectơ của một mặt phẳng trên $\mathbb{F}_2$, không có hai vectơ nào phụ thuộc, sẽ là bốn vectơ khác không đôi một khác nhau, mà mặt phẳng $\mathbb{F}_2^2$ chỉ có ba vectơ như vậy. Vậy trường có vai trò quan trọng.

## Matroid Fano và matroid không Fano

::: definition def:mtd-fano (Matroid Fano) {lean="none: Mathlib has no Fano matroid at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
**Matroid Fano** $F_7$ là matroid vectơ trên $\mathbb{F}_2$ của bảy vectơ khác không của $\mathbb{F}_2^3$, tức là các cột của
$$ \begin{pmatrix} 1 & 0 & 0 & 1 & 1 & 0 & 1 \\ 0 & 1 & 0 & 1 & 0 & 1 & 1 \\ 0 & 0 & 1 & 0 & 1 & 1 & 1 \end{pmatrix} . $$
*Matroid không Fano* $F_7^-$ là matroid vectơ của cùng bảy cột đó trên $\mathbb{Q}$.
:::

Trong $F_7$, ba vectơ khác không đôi một khác nhau $u$, $v$, $w$ phụ thuộc khi và chỉ khi $w = u + v$. Mỗi cặp $u$, $v$ cho một bộ ba như vậy, nên có $\binom{7}{2} / 3 = 7$ bộ ba phụ thuộc, đó là bảy đường của mặt phẳng Fano trong @fig:mtd-fano. Hai điểm bất kỳ nằm trên đúng một đường, và hai đường bất kỳ cắt nhau tại đúng một điểm. Trên $\mathbb{Q}$, sáu trong số các bộ ba này vẫn phụ thuộc; chẳng hạn $(1,1,0) = (1,0,0) + (0,1,0)$. Bộ ba thứ bảy $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ có định thức $-2$, bằng $0$ trên $\mathbb{F}_2$ nhưng khác $0$ trên $\mathbb{Q}$. Một định thức của các vectơ này bằng $0$ trên $\mathbb{Q}$ thì cũng bằng $0$ trên $\mathbb{F}_2$, nên không có bộ ba nào khác trở thành phụ thuộc. Vậy $F_7^-$ là matroid Fano bỏ đi một đường. Chương 10 chứng minh rằng $F_7$ biểu diễn được trên một trường khi và chỉ khi $1 + 1 = 0$ trong trường đó, và $F_7^-$ biểu diễn được khi và chỉ khi $1 + 1 \neq 0$.

::: figure fig:mtd-fano {fig=d13-mtd-fano width=0.8}
Bên trái: matroid Fano. Bảy điểm của nó là các vectơ khác không của $\mathbb{F}_2^3$, và bảy đường của nó là ba cạnh của tam giác, ba đường qua tâm, và đường tròn qua $110$, $101$ và $011$. Ba điểm phụ thuộc khi và chỉ khi chúng nằm trên một đường. Bên phải: matroid không Fano, gồm cùng bảy vectơ đó trên $\mathbb{Q}$. Đường tròn không còn nữa, vì $110$, $101$ và $011$ độc lập trên $\mathbb{Q}$.
:::

## Matroid của Vámos

Matroid tiếp theo có hạng 4 và được cho bởi các tập bốn điểm nằm trong một mặt phẳng. Trước hết ta chỉ ra rằng một danh sách ngắn các tập như vậy luôn cho một matroid.

::: lemma lem:mtd-sparse (Một matroid từ một vài tập phụ thuộc) {lean="none: planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $r \ge 1$, $E$ là một tập hữu hạn, và $\mathcal{H}$ là một họ các tập con của $E$ có $r$ phần tử, trong đó hai tập bất kỳ có nhiều nhất $r - 2$ phần tử chung. Gọi $\mathcal{I}$ là họ gồm các tập có ít hơn $r$ phần tử và các tập có $r$ phần tử không thuộc $\mathcal{H}$. Khi đó $(E, \mathcal{I})$ là một matroid. Các mạch của nó là các phần tử của $\mathcal{H}$ và các tập có $r + 1$ phần tử không chứa phần tử nào của $\mathcal{H}$.
:::

::: proof
Tập rỗng có $0 < r$ phần tử, nên (I1) đúng. Một tập con thực sự của một tập có nhiều nhất $r$ phần tử thì có ít hơn $r$ phần tử, nên (I2) đúng. Với (I3), cho $I, J \in \mathcal{I}$ với $\lvert I \rvert < \lvert J \rvert \le r$. Nếu $\lvert I \rvert \le r - 2$, thì mỗi $e \in J \setminus I$ cho một tập $I \cup \{e\}$ có ít hơn $r$ phần tử. Cho $\lvert I \rvert = r - 1$, khi đó $\lvert J \rvert = r$. Nếu $J \setminus I = \{e\}$ có một phần tử, thì $I \cup \{e\} = J \in \mathcal{I}$. Nếu $J \setminus I$ có ít nhất hai phần tử, lấy hai phần tử $e \neq f$ trong đó. Khi đó $I \cup \{e\}$ và $I \cup \{f\}$ có chung $r - 1$ phần tử của $I$, nên chúng không cùng thuộc $\mathcal{H}$, và một trong hai tập thuộc $\mathcal{I}$.

Các tập phụ thuộc là các phần tử của $\mathcal{H}$ và các tập có nhiều hơn $r$ phần tử. Một phần tử của $\mathcal{H}$ là một mạch, vì các tập con thực sự của nó có ít hơn $r$ phần tử. Một tập có $r + 1$ phần tử là một mạch khi và chỉ khi không có tập con $r$ phần tử nào của nó phụ thuộc, tức là khi nó không chứa phần tử nào của $\mathcal{H}$. Một tập lớn hơn thì chứa một tập có $r + 1$ phần tử, tập này phụ thuộc, nên tập lớn hơn đó không phải là một mạch.
:::

::: definition def:mtd-vamos (Matroid Vámos) {lean="none: Mathlib has no Vámos matroid at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Cho $E = \{a, a', b, b', c, c', d, d'\}$ và cho $\mathcal{H}$ gồm năm tập
$$ aa'bb', \quad aa'cc', \quad aa'dd', \quad bb'cc', \quad bb'dd' . $$ {#eq:mtd-vamos-planes}
**Matroid Vámos** $V_8$ là matroid trên $E$ cho bởi @lem:mtd-sparse với $r = 4$ và họ $\mathcal{H}$ này.
:::

Trong sáu tập là hợp của hai trong bốn cặp $aa'$, $bb'$, $cc'$, $dd'$, có năm tập thuộc $\mathcal{H}$, còn tập thứ sáu, $cc'dd'$, thì không. @fig:mtd-vamos cho thấy năm mặt phẳng và mặt phẳng bị thiếu.

::: proposition prop:mtd-vamos (Matroid Vámos) {lean="none: planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Matroid Vámos $V_8$ là một matroid đơn hạng 4 trên tám phần tử. Các tập phụ thuộc có bốn phần tử của nó chính là năm tập @eq:mtd-vamos-planes; đặc biệt, $cc'dd'$ là một cơ sở. Nó có $65$ cơ sở và $41$ mạch: $5$ mạch có bốn phần tử và $36$ mạch có năm phần tử.
:::

::: proof
Hai tập khác nhau của @eq:mtd-vamos-planes có chung nhiều nhất một trong các cặp, nên chúng có nhiều nhất $2 = r - 2$ phần tử chung. Vậy @lem:mtd-sparse áp dụng được, và $V_8$ là một matroid. Mỗi tập có nhiều nhất ba phần tử đều độc lập, nên $V_8$ là matroid đơn, và tập $cc'dd'$ có bốn phần tử là độc lập, nên hạng bằng 4. Các tập phụ thuộc có bốn phần tử là các phần tử của $\mathcal{H}$, và các cơ sở là $\binom{8}{4} - 5 = 70 - 5 = 65$ tập bốn phần tử còn lại. Theo bổ đề, các mạch là năm phần tử của $\mathcal{H}$ và các tập năm phần tử không chứa phần tử nào của $\mathcal{H}$. Một tập năm phần tử không thể chứa hai phần tử của $\mathcal{H}$, vì hợp của chúng có ít nhất sáu phần tử. Mỗi phần tử của $\mathcal{H}$ nằm trong $4$ tập năm phần tử. Vậy $5 \cdot 4 = 20$ trong số $\binom{8}{5} = 56$ tập năm phần tử chứa một phần tử của $\mathcal{H}$, và $56 - 20 = 36$ tập là mạch.
:::

Hãy hình dung tám điểm trong không gian, với năm tập @eq:mtd-vamos-planes nằm trong năm mặt phẳng. Khi đó hình học buộc $c, c', d, d'$ cũng nằm trong một mặt phẳng, nên không có họ vectơ nào cho $V_8$. Sau đây là lập luận trên một trường $\mathbb{K}$ bất kỳ. Giả sử một ánh xạ $\varphi$ vào một không gian vectơ trên $\mathbb{K}$ cho $V_8$. Bao tuyến tính của tám vectơ có số chiều 4, nên ta có thể coi nó là $\mathbb{K}^4$. Với $x \in \{a, b, c, d\}$, gọi $L_x$ là bao tuyến tính của $\varphi(x)$ và $\varphi(x')$, một không gian con có số chiều 2. Với mỗi tập $xx'yy'$ trong $\mathcal{H}$, tổng $L_x + L_y$ có số chiều 3, nên $L_x \cap L_y$ có số chiều 1 theo @thm:dimension-of-sum. Không gian con $L_c$ không nằm trong $L_a + L_b$, vì nếu không thì tập độc lập $aa'bc$ sẽ có hạng 3. Vậy $L_a + L_b + L_c = \mathbb{K}^4$, và $L_c \cap (L_a + L_b)$ có số chiều $2 + 3 - 4 = 1$. Đường thẳng này chứa các đường thẳng $L_c \cap L_a$ và $L_c \cap L_b$, nên cả ba bằng nhau, và đường thẳng đó nằm trong $L_a \cap L_b$. Giao $L_a \cap L_b$ cũng có số chiều 1, vì $aa'bb' \in \mathcal{H}$, nên nó bằng đường thẳng này. Vậy $L_c \supseteq L_a \cap L_b$, và tương tự $L_d \supseteq L_a \cap L_b$. Khi đó $L_c \cap L_d \neq 0$, nên $L_c + L_d$ có số chiều nhiều nhất là 3, và cơ sở $cc'dd'$ sẽ phụ thuộc. Vậy $V_8$ không biểu diễn được trên trường nào, và các luật của matroid nắm bắt nhiều hơn đại số tuyến tính. Chương 10 quay lại vấn đề này với bất đẳng thức Ingleton.

::: figure fig:mtd-vamos {fig=d13-mtd-vamos width=0.9}
Matroid của Vámos trên bốn cặp $aa'$, $bb'$, $cc'$, $dd'$. Năm ô đầu tô bóng năm tập phụ thuộc $aa'bb'$, $aa'cc'$, $aa'dd'$, $bb'cc'$ và $bb'dd'$, tức là các mặt phẳng của hình vẽ trong hạng 4. Ô cuối viền $cc'dd'$ bằng nét đứt: tập này không phải là một mặt phẳng, và nó là một cơ sở.
:::

## Một bảng tra từ

Bảng sau gom các từ của chương này cho ba nguồn chính của matroid: các vectơ $\varphi(e)$ trên một trường, các cạnh của một đa đồ thị $G$, và một họ $(A_1, \dots, A_m)$ với đồ thị hai phía $\Delta$ của nó.

| Khái niệm | Vectơ | Cạnh của $G$ | Hệ đại diện |
|---|---|---|---|
| tập độc lập | độc lập tuyến tính | rừng | hệ đại diện riêng phần |
| cơ sở | cơ sở của bao tuyến tính | cây khung trong mỗi thành phần | tập được một cặp ghép cực đại phủ |
| hạng $r(A)$ | số chiều của bao tuyến tính | $n - c(A)$ | số phần tử lớn nhất của $A$ mà một cặp ghép phủ |
| mạch | giá của một hệ thức tối tiểu | chu trình | tập tối tiểu mà không cặp ghép nào phủ |
| phần tử khuyên | vectơ không | khuyên | phần tử không thuộc bất kỳ $A_i$ nào |
| cặp song song | các bội khác không của nhau | các cạnh song song | hai phần tử cùng thuộc một $A_i$ và không thuộc tập nào khác |
| bao đóng | các vectơ trong bao tuyến tính | @exr:mtd-graph-closure | các phần tử không làm tăng hạng |
| phẳng | các phần tử trong một không gian con | một tập bằng bao đóng của chính nó | một tập bằng bao đóng của chính nó |

## Có bao nhiêu matroid?

Ta đếm các matroid sai khác một phép đẳng cấu. Trên $0$ phần tử có $1$ matroid, và trên $1$ phần tử có $2$ matroid: phần tử đó là phần tử khuyên hoặc không. Trên $2$ phần tử có $4$ matroid: $U_{0,2}$, $U_{1,2}$, $U_{2,2}$, và matroid có một phần tử khuyên cùng một phần tử không phải là phần tử khuyên. Trên $3$ phần tử có $8$ matroid. Hạng 0 và hạng 3 cho mỗi hạng một matroid, $U_{0,3}$ và $U_{3,3}$. Hạng 1 cho ba matroid: các phần tử không phải là phần tử khuyên tạo thành một lớp các phần tử song song, có 1, 2 hoặc 3 phần tử. Hạng 2 cho ba matroid: $U_{2,3}$; một cặp song song và thêm một phần tử; hai phần tử độc lập và một phần tử khuyên. Trên $4$ phần tử có $17$ matroid, lần lượt có $1, 4, 7, 4, 1$ matroid với các hạng $0, 1, 2, 3, 4$; @exr:mtd-small-count tìm chúng bằng máy tính. Mayhew và Royle đã liệt kê mọi matroid có nhiều nhất chín phần tử [@mayhewroyle2008]. Số matroid trên $0, 1, \dots, 9$ phần tử là
$$ 1, \ 2, \ 4, \ 8, \ 17, \ 38, \ 98, \ 306, \ 1724, \ 383172 . $$
Ta không chứng minh các giá trị với năm phần tử trở lên. Bước nhảy từ 1724 lên 383172 cho thấy các số này tăng nhanh đến mức nào.

## Tiếp theo là gì

Các phẳng của một matroid, sắp thứ tự theo quan hệ bao hàm, tạo thành một dàn, như @prop:mtd-flats và @prop:dml-closure-operator chỉ ra. Với $M(K_4)$, dàn này có $1, 6, 7, 1$ phần tử theo hạng, như trong @fig:mtd-flats, cũng chính là số phân hoạch của một tập bốn phần tử, đếm theo hiệu của bốn và số khối. Chương 9 giải thích điều này: các dàn các phẳng chính là các dàn hình học, và dàn các phẳng của $M(K_n)$ là dàn các phân hoạch của một tập $n$ phần tử.

::: check chk:mtd-small

1. Vẽ hình của matroid của @sec:mtd-opening sau khi bỏ $a$, và hình của $M(K_4)$.
2. Matroid $U_{2,3}$ có phải là matroid chu trình của một đồ thị không? Còn $U_{2,4}$ thì sao? (Với $U_{2,4}$, hãy xét các mạch có ba phần tử.)
3. Kiểm tra rằng $\{a, b, c, c'\}$ là một cơ sở của $V_8$, và $\{a, a', b, b', c\}$ không phải là một mạch.
:::
