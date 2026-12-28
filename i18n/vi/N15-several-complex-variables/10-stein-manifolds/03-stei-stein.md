---
title: "Các đa tạp Stein"
source: content/N15-several-complex-variables/10-stein-manifolds/03-stei-stein.md
source_hash: "b1c1cce5"
translator: agent
reviewed_by: ""
---

Ta muốn gì ở các hàm trên một đa tạp? Các hàm này phải tách các điểm, cho tọa độ tại mỗi điểm, và cho ta thấy khi nào một dãy rời khỏi mọi tập compact. Đối với yêu cầu cuối, ta dùng bao của @def:dhol-hull. Với một tập con compact $K \ne \emptyset$ của một đa tạp phức $X$, đặt
$$ \hat K_X = \bigl\{x \in X : |f(x)| \le \max_K |f| \text{ với mọi } f \in \mathcal{O}(X)\bigr\} , $$ {#eq:stei-hull}
và $\hat\emptyset_X = \emptyset$. Như trong @prop:dhol-hull, bao đóng trong $X$, tập $K$ lớn hơn có bao lớn hơn, và một bao compact là bao của chính nó.

::: definition def:stei-stein (Đa tạp Stein) {lean="none: thư viện không có định nghĩa này"}
Một đa tạp phức $X$ có số chiều $n$ là một **đa tạp Stein** nếu nó có ba tính chất sau.

1. *Lồi chỉnh hình:* tập $\hat K_X$ compact với mỗi tập compact $K \subseteq X$.
2. *Các hàm tách các điểm:* với $x \ne y$ trong $X$, có $f \in \mathcal{O}(X)$ với $f(x) \ne f(y)$.
3. *Các hàm cho tọa độ:* với mỗi $x \in X$, có $f_1, \dots, f_n \in \mathcal{O}(X)$ sao cho $(f_1, \dots, f_n)$ là một bản đồ ở gần $x$.
:::

Theo @thm:hsev-inverse, tính chất thứ ba nói rằng các vi phân của $f_1, \dots, f_n$ tại $x$ độc lập tuyến tính. Một đa tạp Stein có thể có vô hạn thành phần. Với $n = 0$, đa tạp này là một tập rời rạc đếm được, và mỗi tập như vậy đều là đa tạp Stein: một hàm có các giá trị tiến đến $\infty$ cho thấy mọi bao đều hữu hạn.

::: proposition prop:stei-examples (Nguồn của các đa tạp Stein) {lean="none: dựa trên def:stei-stein"}
1. Một tập mở $\Omega \subseteq \mathbb{C}^n$ là một đa tạp Stein khi và chỉ khi $\Omega$ là một miền chỉnh hình.
2. Một đa tạp con đóng của một đa tạp Stein là một đa tạp Stein.
3. Tích của hai đa tạp Stein là một đa tạp Stein.
4. Một đa tạp Stein có số chiều $n \ge 1$ không có thành phần compact nào.
:::

::: proof
1. Các tọa độ của $\mathbb{C}^n$ cho ta các tính chất 2 và 3 với mỗi $\Omega$. Tính chất 1 tương đương với việc $\Omega$ là miền chỉnh hình, theo @thm:dhol-cartan-thullen.
2. Cho $Y \subseteq X$ đóng và có số chiều $k$, và cho $K \subseteq Y$ compact. Các hàm trên $X$ thu hẹp được về $Y$. Vậy $\hat K_Y \subseteq \hat K_X \cap Y$ là tập con của một tập compact, và $\hat K_Y$ đóng trong tập này. Các hàm thu hẹp tách các điểm của $Y$. Tại $x \in Y$, các vi phân của các hàm trên $X$ sinh ra đối ngẫu của không gian tiếp xúc của $X$. Vậy các hàm thu hẹp có các vi phân sinh ra đối ngẫu của không gian tiếp xúc của $Y$, và $k$ vi phân trong số đó độc lập tại điểm này.
3. Cho $K \subseteq X \times Y$ compact, với các hình chiếu $K_1$ và $K_2$. Các hàm chỉ phụ thuộc vào một trong hai biến cho thấy bao của $K$ là tập con của tích các bao của $K_1$ và $K_2$. Hai điểm khác nhau thì khác nhau ở một thành phần. Các bản đồ lập từ các hàm trên $X$ và trên $Y$ ghép lại thành một bản đồ của tích.
4. Trên một thành phần compact, mọi hàm đều là hằng theo @prop:stei-constant, và với $n \ge 1$ điều này mâu thuẫn với tính chất 2.
:::

Vậy mỗi đa tạp con đóng của $\mathbb{C}^N$ là một đa tạp Stein. Nói riêng, điều này đúng với mỗi *đa tạp đại số afin* trơn, tức là tập các không điểm chung của các đa thức khi tập đó là một đa tạp con. Đường cong $\{zw = 1\}$ là một ví dụ. Theo phần 4, không gian $\mathbb{P}^n$ với $n \ge 1$, các xuyến phức có số chiều dương và mặt Hopf không phải là đa tạp Stein. Đa tạp $\mathbb{C}^2 \setminus \{0\}$ không phải là đa tạp Stein, vì nó không phải là miền chỉnh hình.

::: example ex:stei-conic (Phần bù của một đường conic)
Đặt $q(z) = z_0^2 + z_1^2 + z_2^2$ và $X = \mathbb{P}^2 \setminus \{q = 0\}$. Đa tạp $\mathbb{P}^2$ không có hàm nào ngoài các hằng số. Trên $X$ có sáu hàm
$$ S_{jk}(z) = \frac{z_jz_k}{q(z)} , \qquad 0 \le j \le k \le 2 . $$ {#eq:stei-conic}
Các hàm này không đổi nếu ta nhân $z$ với một số. Ta kiểm tra ba tính chất. Với $j > k$, đặt $S_{jk} = S_{kj}$.

- *Các bao.* Cho $|S_{jj}| \le c$ trên $K$ với mọi $j$. Một điểm của $\hat K_X$ có một đại diện với $|z| = 1$, và tại đó $1 = \sum_j |z_j|^2 \le 3c|q(z)|$. Tập $\{|z| = 1, |q(z)| \ge 1/(3c)\}$ compact, nên ảnh của nó trong $X$ cũng compact. Ảnh này chứa $\hat K_X$.
- *Các điểm và các tọa độ.* Ta có $\sum_j S_{jj} = 1$. Vậy tại mỗi điểm có một $S_{jj}$ khác $0$, tức là $z_j \ne 0$. Ở gần điểm này, các thương $z_k/z_j = S_{jk}/S_{jj}$ với $k \ne j$ là một bản đồ. Các vi phân của chúng là tổ hợp của các vi phân của các hàm $S_{jk}$, nên trong các vi phân của các $S_{jk}$ có hai vi phân độc lập. Nếu mỗi $S_{jk}$ có cùng một giá trị tại hai điểm, thì các thương này cũng có cùng giá trị, và hai điểm trùng nhau.

Vậy $X$ là đa tạp Stein. Ánh xạ $S = (S_{jk})$ biến $X$ lên tập các ma trận đối xứng với $S^2 = S$ và có vết $1$. Thật vậy, một ma trận như vậy có hạng 1, nên nó là $vv^T$ với $v^Tv = 1$, và nó đến từ điểm $[v]$.
:::

## Phép vét cạn bằng các khối đa diện

Ta sẽ chứng minh các định lý trên $X$ bằng cách nhúng từng phần của $X$ vào các hộp. Gọi
$$ Q = \{\zeta \in \mathbb{C} : |\operatorname{Re}\zeta| \le 1, \ |\operatorname{Im}\zeta| \le 1\} $$ {#eq:stei-square}
là hình vuông đóng, $sQ$ là hình vuông này phóng theo tỉ lệ $s > 0$, và $sQ^\circ$ là phần trong của $sQ$.

::: proposition prop:stei-polyhedra (Phép vét cạn bằng các khối đa diện) {lean="none: dựa trên def:stei-stein"}
Cho $X$ là một đa tạp Stein. Trong $X$ có các tập mở $P_\nu$ và các tập compact $K_\nu$, $\nu \ge 1$, với
$$ P_\nu \subseteq K_\nu \subseteq P_{\nu + 1} , \qquad \bigcup_\nu P_\nu = X . $$
Với mỗi $\nu$, có một tập mở $U \supseteq K_\nu$ và một ánh xạ $F = (f_1, \dots, f_N) \in \mathcal{O}(X)^N$ có các tính chất sau.

1. Ta có $K_\nu = \{x \in U : F(x) \in Q^N\}$ và $P_\nu = \{x \in U : F(x) \in (Q^\circ)^N\}$.
2. Đặt $B = (\tfrac{3}{2}Q^\circ)^N$. Ánh xạ $F$ biến $P' = \{x \in U : F(x) \in B\}$ một cách song chỉnh hình lên một đa tạp con đóng của hộp mở $B$.
3. Mỗi lân cận của $K_\nu$ chứa tập $\{x \in U : F(x) \in (sQ^\circ)^N\}$ với một số $s > 1$ nào đó.
:::

Tập $K_\nu$ là một *khối đa diện*, được cho bởi các bất đẳng thức $|\operatorname{Re} f_j| \le 1$ và $|\operatorname{Im} f_j| \le 1$ trong $U$. Trong $X$, cùng các bất đẳng thức này có thể có nghiệm ở ngoài $U$. Bạn thấy một trường hợp như vậy trong @fig:stei-polyhedron.

::: figure fig:stei-polyhedron {fig=n15-stei-polyhedron width=1.0 panels=2}
Bên trái: đường thẳng thực trong $X = \mathbb{C}$ và đồ thị của $f_1(x) = x^2 - 2$. Điều kiện $|f_1| \le 1$ đúng trên hai khoảng, và $U$ chọn ra một trong hai khoảng đó, là $K$. Bên phải: ảnh của đường thẳng thực qua $F = (x^2 - 2, x/2)$ trong hộp. Hai khoảng trở thành hai cung, đi từ cạnh này đến cạnh kia.
:::

::: proof
*Bước 1. Phép vét cạn bằng các bao.* Trường hợp $X = \emptyset$ là hiển nhiên. Trong trường hợp còn lại, đa tạp trơn $X$ có các tập compact $L_1 \subseteq L_2 \subseteq \dots$ với hợp là $X$, trong đó mỗi $L_j$ là tập con của phần trong của $L_{j + 1}$ (@lem:pou-compact-exhaustion). Ta có thể lấy $L_1 \ne \emptyset$. Gọi $H_1$ là bao của $L_1$. Khi đã biết $H_\nu$, tập này compact và là tập con của phần trong của một $L_j$ nào đó với $j > \nu$. Gọi $H_{\nu + 1}$ là bao của $L_j$ này. Mọi $H_\nu$ đều compact và bằng bao của chúng, $H_\nu$ là tập con của phần trong $U_\nu$ của $H_{\nu + 1}$, và $\bigcup_\nu H_\nu = X$. Ta xây dựng $K_\nu$ và $P_\nu$ với $H_\nu \subseteq P_\nu \subseteq K_\nu \subseteq U_\nu$. Khi đó $K_\nu \subseteq H_{\nu + 1} \subseteq P_{\nu + 1}$, như ta muốn. Cố định $\nu$ và viết $H = H_\nu$, $U = U_\nu$.

*Bước 2. Các hàm lớn trên biên.* Cho $p$ thuộc biên $\partial U$. Khi đó $p \notin H = \hat H_X$, nên có một $f \in \mathcal{O}(X)$ với $f(p) = 1$ và $|f| < 1$ trên $H$. Với $m$ lớn, hàm $g = 2f^m$ có $g(p) = 2$ và $|g| < \frac12$ trên $H$. Ở gần $p$ ta có $\operatorname{Re} g > \frac32$. Tập $\partial U$ compact, nên có hữu hạn hàm $f_1, \dots, f_M \in \mathcal{O}(X)$ với $|f_j| < \frac12$ trên $H$, sao cho tại mỗi điểm của $\partial U$ có một $\operatorname{Re} f_j$ lớn hơn $\frac32$. Với $1 \le s \le \frac32$, đặt
$$ L^s = \{x \in U : f_j(x) \in sQ \text{ với } j = 1, \dots, M\} . $$
Cùng các điều kiện này trên tập compact $\bar U$ không có nghiệm trên $\partial U$. Vậy $L^s$ compact.

*Bước 3. Các hàm cho phép nhúng.* Đặt $L = L^{3/2}$. Mỗi $a \in L$ có một lân cận mở $W_a$ mà trên đó $n$ hàm của $\mathcal{O}(X)$ là một bản đồ. Hữu hạn tập $W_a$ phủ $L$. Xét các cặp $(x, y) \in L \times L$ không thuộc tập $W_a \times W_a$ nào của phủ hữu hạn này. Chúng tạo thành một tập compact, và $x \ne y$ với mỗi cặp đó. Vậy hữu hạn hàm tách được mọi cặp này. Lấy các hàm của hữu hạn bản đồ trên cùng với các hàm này, và nhân tất cả với một hằng số dương nhỏ, để giá trị tuyệt đối của chúng nhỏ hơn $\frac12$ trên $\bar U$. Gọi chúng là $f_{M + 1}, \dots, f_N$ và đặt $F = (f_1, \dots, f_N)$. Hai điểm của $L$ trong cùng một $W_a$ được tách bởi bản đồ, và mọi cặp điểm khác được tách bởi các hàm còn lại. Vậy $F$ là đơn ánh trên $L$, và vi phân của $F$ là đơn ánh tại mỗi điểm của $L$. Các hàm mới có giá trị trong $Q^\circ$ trên $U$, nên
$$ L^s = \{x \in U : F(x) \in (sQ)^N\} . $$ {#eq:stei-polyhedron}
Đặt $K_\nu = L^1$ và $P_\nu = \{x \in U : F(x) \in (Q^\circ)^N\}$. Khi đó $H \subseteq P_\nu \subseteq K_\nu \subseteq U$, và phần 1 đúng.

*Bước 4. Ảnh là đóng.* Ta có $P' \subseteq L$. Cho $C \subseteq B$ compact. Tập $\{x \in P' : F(x) \in C\} = \{x \in L : F(x) \in C\}$ đóng trong $L$, nên compact. Do đó $F : P' \to B$ là một [[proper-map|ánh xạ riêng]]. Vậy $F$ biến các tập đóng thành các tập đóng, $Y = F(P')$ đóng trong $B$, và $F : P' \to Y$ là một phép đồng phôi.

Cho $a \in P'$. Sau khi đổi thứ tự, các vi phân của $f_1, \dots, f_n$ độc lập tại $a$. Theo @thm:hsev-inverse, có một lân cận $W$ của $a$ mà trên đó $(f_1, \dots, f_n)$ là một bản đồ. Trong bản đồ này, $F$ là $\zeta \mapsto (\zeta, h(\zeta))$ với $h$ chỉnh hình. Vì $F(W)$ mở trong $Y$, ở gần $F(a)$ tập $Y$ là đồ thị của $h$. Đồ thị này là một đa tạp con, và $n$ tọa độ đầu là một bản đồ của nó. Vậy $Y$ là một đa tạp con đóng, và $F$ là song chỉnh hình lên $Y$.

*Bước 5. Các lân cận.* Cho $V$ là một lân cận mở của $K_\nu$. Các tập compact $L^s \setminus V$ giảm khi $s \to 1$, và giao của chúng là $L^1 \setminus V = \emptyset$. Vậy $L^s \subseteq V$ với một số $s > 1$ nào đó, và phần 3 suy ra từ @eq:stei-polyhedron.
:::

::: check chk:stei-stein
1. Tập $\mathbb{C} \times (\mathbb{C} \setminus \{0\})$ có phải là một đa tạp Stein không? Tập $\{(z, w) \in \mathbb{C}^2 : z \ne 0 \text{ hoặc } w \ne 0\}$ có phải là một đa tạp Stein không?
2. Trong @ex:stei-conic, tính $S$ tại các điểm $[1 : 0 : 0]$ và $[1 : 1 : 0]$, và kiểm tra $S^2 = S$.
3. Cho $X = \mathbb{C}$ và $F = (x^2 - 2, x/2)$ như trong @fig:stei-polyhedron. Hàm $F$ có phải là đơn ánh không? Hàm nào trong hai hàm thành phần tách hai khoảng?
:::
