---
title: "Các cặp tập lệch"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/08-ldim-skew-pairs.md
source_hash: "dc22181c"
translator: agent
reviewed_by: ""
---

## Một điều kiện yếu hơn

Cho $A_1, \dots, A_m$ là các tập có kích thước $a$ và $B_1, \dots, B_m$ là các tập có kích thước $b$. D4 dùng một thứ tự ngẫu nhiên để chứng minh (@thm:fmm-set-pairs) rằng $m \le \binom{a+b}{a}$ nếu $A_i \cap B_j = \emptyset$ đúng khi và chỉ khi $i = j$. Chứng minh đó cần $A_i \cap B_j \ne \emptyset$ với mọi $i \ne j$. Trong nhiều ứng dụng, các cặp đến theo một thứ tự, và ta chỉ biết điều này với $i < j$. Cận có còn đúng không?

Ở đây thứ tự ngẫu nhiên không giúp được, nhưng đại số tuyến tính thì có. Định lý tiếp theo là **định lý cặp tập lệch**. Nó suy ra từ công trình của Lovász [@lovasz1977], và Frankl chứng minh nó dưới dạng này [@frankl1982].

::: theorem thm:ldim-skew-bollobas (Các cặp tập lệch)
Cho $a, b \ge 0$, và cho $A_1, \dots, A_m$ và $B_1, \dots, B_m$ là các tập hữu hạn với $\lvert A_i \rvert = a$ và $\lvert B_i \rvert = b$ với mọi $i$. Giả sử $A_i \cap B_i = \emptyset$ với mọi $i$, và $A_i \cap B_j \ne \emptyset$ với mọi $i < j$. Khi đó $m \le \binom{a+b}{a}$.
:::

Định lý không giả thiết gì về $A_i \cap B_j$ khi $i > j$. Cận này đạt được: hãy lấy mọi tập con $A_i$ có $a$ phần tử của $[a + b]$ và các phần bù $B_i$ của chúng.

Chứng minh gán cho mỗi phần tử $x$ một vectơ $w_x \in \mathbb{R}^{a+b}$, và xếp các vectơ của $A_i$ và của $B_j$ thành một ma trận vuông. Nếu $A_i$ và $B_j$ có một phần tử chung, thì hai hàng bằng nhau và định thức bằng 0. Nếu chúng rời nhau, ta muốn có một định thức khác 0. Vậy ta cần các vectơ sao cho $a + b$ vectơ bất kỳ trong số đó độc lập.

::: lemma lem:ldim-general-position (Các vectơ ở vị trí tổng quát)
Cho $r \ge 1$, và cho $t_1, \dots, t_N$ là các số thực khác nhau. Các vectơ $w_i = (1, t_i, t_i^2, \dots, t_i^{r-1}) \in \mathbb{R}^r$ có tính chất là $r$ vectơ bất kỳ trong số đó, với các chỉ số khác nhau, độc lập tuyến tính.
:::

::: proof
Hãy viết $r$ vectơ trong số đó thành các hàng của một ma trận vuông. Nếu các cột phụ thuộc, thì có các số $c_0, \dots, c_{r-1}$, không cùng bằng 0, với $c_0 + c_1 t + \dots + c_{r-1} t^{r-1} = 0$ tại $r$ giá trị khác nhau của $t$. Nhưng một đa thức khác không có bậc không quá $r - 1$ có không quá $r - 1$ nghiệm. Vậy các cột độc lập, ma trận có hạng $r$, và theo @thm:row-rank-column-rank các hàng cũng độc lập.
:::

::: proof {of=thm:ldim-skew-bollobas}
Nếu $a = 0$, thì mọi $A_i$ rỗng, và $A_i \cap B_j \ne \emptyset$ không bao giờ đúng. Vậy $m \le 1 = \binom{b}{0}$. Trường hợp $b = 0$ cũng như vậy. Bây giờ giả sử $a, b \ge 1$, và đặt $r = a + b$.

*Các ma trận.* Hãy gán cho các phần tử của hợp mọi tập các số thực khác nhau. Theo @lem:ldim-general-position, ta được một vectơ $w_x \in \mathbb{R}^r$ cho mỗi phần tử $x$, sao cho $r$ vectơ bất kỳ của các phần tử khác nhau độc lập. Cố định một thứ tự của các phần tử. Gọi $P_i$ là ma trận cỡ $a \times r$ có các hàng $w_x$ với $x \in A_i$, và $Q_j$ là ma trận cỡ $b \times r$ có các hàng $w_x$ với $x \in B_j$. Gọi $D_{ij}$ là định thức của ma trận cỡ $r \times r$ có $P_i$ ở trên $Q_j$.

Nếu $A_i \cap B_j \ne \emptyset$, thì hai hàng bằng nhau và $D_{ij} = 0$. Nếu $A_i \cap B_j = \emptyset$, thì các hàng ứng với $r$ phần tử khác nhau, nên chúng độc lập và $D_{ij} \ne 0$. Vậy $D_{ii} \ne 0$ với mọi $i$, và $D_{ij} = 0$ với $i < j$. Ma trận $D = (D_{ij})$ cỡ $m \times m$ là ma trận tam giác không có số 0 trên đường chéo. Theo @prop:triangular-det, định thức của nó khác 0, và hạng của nó là $m$.

*Hạng nhỏ.* Theo @thm:det-formula, $D_{ij}$ là một tổng theo mọi hoán vị $\sigma$ của $[r]$. Ta nhóm các số hạng theo tập $I = \{ \sigma(1), \dots, \sigma(a) \}$ gồm các cột mà $a$ hàng đầu dùng. Với $I$ cố định, một hoán vị $\sigma$ gồm một song ánh từ $a$ hàng đầu đến $I$ và một song ánh từ $b$ hàng cuối đến $[r] \setminus I$. Dấu của nó là một dấu $\varepsilon_I$ chỉ phụ thuộc vào $I$, nhân với các dấu của hai song ánh, trong đó các cột được lấy theo thứ tự tăng. Vậy các số hạng ứng với tập $I$ có tổng bằng $\varepsilon_I$ nhân với tích của hai định thức nhỏ hơn:

$$ D_{ij} = \sum_{I} \varepsilon_I \, \det P_i[I] \, \det Q_j\bigl[ [r] \setminus I \bigr] . $$ {#eq:ldim-laplace}

Ở đây $I$ chạy qua các tập con $a$ phần tử của $[r]$, và $P_i[I]$ là ma trận vuông gồm các cột của $P_i$ có chỉ số thuộc $I$. Bây giờ ta định nghĩa hai vectơ có một tọa độ cho mỗi tập con $a$ phần tử $I$ của $[r]$: vectơ $u_i$ có các thành phần $\varepsilon_I \det P_i[I]$, và vectơ $z_j$ có các thành phần $\det Q_j[[r] \setminus I]$. Khi đó $D_{ij} = u_i \cdot z_j$. Vậy $D$ là tích của một ma trận cỡ $m \times \binom{r}{a}$ và một ma trận cỡ $\binom{r}{a} \times m$, và hạng của nó không quá $\binom{r}{a}$. Ta được $m \le \binom{a+b}{a}$.
:::

Công thức @eq:ldim-laplace là khai triển Laplace của một định thức theo $a$ hàng đầu. Với $a = 1$, đó là khai triển thông thường theo hàng thứ nhất. Dấu trong công thức là $\varepsilon_I = (-1)^{\sum_{i \in I} i - a(a+1)/2}$, nhưng chứng minh không cần điều này.

::: example ex:ldim-skew-small (Trường hợp $a = b = 1$)
Đặt $A_i = \{x_i\}$ và $B_i = \{y_i\}$. Điều kiện nói rằng $x_i \ne y_i$, và $x_i = y_j$ với $i < j$. Cận là 2, và $A_1 = \{1\}, B_1 = \{2\}, A_2 = \{2\}, B_2 = \{1\}$ đạt được cận này. Với ba cặp, ta sẽ cần $x_1 = y_2 = y_3$ và $x_2 = y_3$, nên $x_2 = y_2$, mâu thuẫn. Trong chứng minh, $w_x = (1, t_x)$ và $D_{ij} = t_{y_j} - t_{x_i}$. Đây là tích vô hướng của các vectơ $u_i = (1, -t_{x_i})$ và $z_j = (t_{y_j}, 1)$ trong mặt phẳng.
:::

::: pitfall pit:ldim-skew-sizes (Kích thước không đổi)
Định lý trong D4 có một dạng mạnh hơn với một tổng các số $1 / \binom{\lvert A_i \rvert + \lvert B_i \rvert}{\lvert A_i \rvert}$, cho các tập có kích thước bất kỳ (@eq:fmm-lym). Với các cặp lệch, tổng này có thể lớn hơn 1. Hãy lấy $A_1 = \{1\}$, $B_1 = \emptyset$, $A_2 = \emptyset$, $B_2 = \{1\}$. Hai cặp rời nhau thỏa mãn điều kiện, và $A_1 \cap B_2 \ne \emptyset$, nhưng tổng là $1 + 1 = 2$. Vậy ở đây các kích thước phải không đổi.
:::

## Đồ thị bão hòa yếu

Cho $r \ge 3$, và bắt đầu với một đồ thị $G$ trên $n$ đỉnh. Một bước được phép thêm một cạnh còn thiếu nếu cạnh này hoàn thành một bản sao của $K_r$, tức là đồ thị mới có một $K_r$ chứa cạnh này mà trước đó chưa có. Nếu một thứ tự nào đó của các bước được phép dẫn đến $K_n$, thì $G$ được gọi là *$K_r$-bão hòa yếu*. Một đồ thị có tính chất này là một **đồ thị bão hòa yếu**. Nó có thể có ít cạnh đến mức nào? Tên gọi và câu hỏi này là của Bollobás [@bollobas1968].

Với $r = 3$, một bước nối hai đỉnh có một đỉnh kề chung. Khi đó $G$ phải liên thông, và mỗi đồ thị liên thông đều được (@exr:ldim-weak-triangles). Vậy số cạnh nhỏ nhất là $n - 1$, và các cây đạt được số này.

::: corollary cor:ldim-weak-saturation (Bão hòa yếu)
Cho $n \ge r \ge 3$. Số cạnh nhỏ nhất của một đồ thị $K_r$-bão hòa yếu có $n$ đỉnh là $\binom{n}{2} - \binom{n-r+2}{2}$.
:::

::: proof
*Cận dưới.* Cho $G$ là một đồ thị $K_r$-bão hòa yếu với tập đỉnh $V$. Gọi $e_1, \dots, e_m$ là các cạnh còn thiếu theo thứ tự được thêm vào. Khi $e_i$ được thêm vào, nó hoàn thành một bản sao của $K_r$. Gọi $K^i \subseteq V$ là tập đỉnh của bản sao này, nên $\lvert K^i \rvert = r$ và $e_i \subseteq K^i$. Đặt

$$ A_i = e_i, \qquad B_i = V \setminus K^i . $$

Khi đó $\lvert A_i \rvert = 2$, $\lvert B_i \rvert = n - r$ và $A_i \cap B_i = \emptyset$. Với $j > i$, cạnh $e_j$ chưa có mặt khi $e_i$ được thêm vào. Vậy $e_j$ không phải là một cạnh của bản sao trên $K^i$, và $e_j \not\subseteq K^i$. Vậy $A_j \cap B_i \ne \emptyset$ với mọi $j > i$.

Đó là điều kiện của @thm:ldim-skew-bollobas cho các cặp theo thứ tự ngược lại $m, m - 1, \dots, 1$. Vậy $m \le \binom{2 + n - r}{2}$, và $G$ có ít nhất $\binom n2 - \binom{n-r+2}{2}$ cạnh.

*Một đồ thị có số cạnh này.* Hãy chọn một tập $C$ gồm $r - 2$ đỉnh, và cho $G$ có mọi cạnh với ít nhất một đầu mút trong $C$. Các cạnh còn thiếu là các cặp trong $V \setminus C$, và có $\binom{n-r+2}{2}$ cặp như vậy. Mỗi cạnh còn thiếu $xy$ hoàn thành ngay một $K_r$ trên $C \cup \{x, y\}$. Vậy $G$ là đồ thị $K_r$-bão hòa yếu.
:::

Đồ thị trong chứng minh này không phải là đồ thị duy nhất có số cạnh nhỏ nhất. @fig:ldim-weak-saturation cho thấy một đồ thị khác với $r = 4$ và $n = 6$.

::: figure fig:ldim-weak-saturation {fig=d7-ldim-weak-saturation width=1}
Một đồ thị $K_4$-bão hòa yếu nhỏ nhất trên 6 đỉnh, khác với đồ thị trong chứng minh. Bên trái: hai đỉnh $i$ và $j$ được nối nếu $\lvert i - j \rvert \le 2$. Có 9 cạnh và 6 cặp còn thiếu. Bên phải: các cạnh còn thiếu theo một thứ tự gồm các bước được phép, có một số cho mỗi bước. Chẳng hạn, bước 1 thêm $14$ và hoàn thành bản sao của $K_4$ trên $1, 2, 3, 4$.
:::

::: example ex:ldim-weak-k4 (Các bản sao của $K_4$)
Với $r = 4$, số cạnh nhỏ nhất là $\binom n2 - \binom{n-2}{2} = 2n - 3$. Với $n = 4, 5, 6, 7$, đó là $5, 7, 9, 11$. Với $n = 4$, đó là $K_4$ bỏ đi một cạnh. Trong @fig:ldim-weak-saturation, thứ tự là $14, 25, 36$, rồi $15, 26$, và rồi $16$. Bước $15$ dùng bản sao trên $1, 3, 4, 5$, có cạnh mới $14$. Số $2n - 3$ cũng là số thanh làm cho một khung có $n$ khớp trong mặt phẳng trở nên cứng. Đây không phải là sự trùng hợp: Kalai chứng minh hệ quả này bằng các khung cứng [@kalai1984].
:::

Bạn sẽ chứng minh cận dưới thế nào nếu không có định lý? Với $r = 3$, một đại lượng bất biến là đủ: số thành phần liên thông không đổi trong một bước. Với $r$ lớn hơn, chúng tôi không biết một đại lượng bất biến nào ngắn gọn như vậy. Các định thức theo dõi mọi bước cùng một lúc.

::: check chk:ldim-skew-pairs
1. Với $r = 5$ và $n = 8$ trong @cor:ldim-weak-saturation, ta được các giá trị nào của $a$ và $b$ và cận nào?
2. Trong chứng minh của @thm:ldim-skew-bollobas, ta dùng $A_i \cap B_i = \emptyset$ ở đâu?
3. Chu trình có 5 đỉnh có phải là $K_3$-bão hòa yếu không? Nó có phải là nhỏ nhất không?
:::
