---
title: "Số chiều và đặc trưng Euler"
source: content/F8-model-theory/13-o-minimality/07-omin-dimension.md
source_hash: "1c4f35ed"
translator: agent
reviewed_by: ""
---

Một song ánh định nghĩa được có thể biến một hình vuông thành một đoạn thẳng không? Nó có thể biến một khoảng mở thành một khoảng đóng không? Các song ánh theo nghĩa của lý thuyết tập hợp làm được cả hai việc. Mục này gắn với mỗi tập định nghĩa được hai con số mà mọi song ánh định nghĩa được, liên tục hay không, đều giữ nguyên. Cả hai số đều đọc ra được từ một phép phân tích thành các ô.

::: definition def:omin-dimension (Số chiều)
**Số chiều của một tập định nghĩa được** $X \subseteq M^n$, $X \neq \emptyset$, là số $d$ lớn nhất sao cho $X$ chứa một ô có số chiều $d$. Ta viết số này là $\dim X$. Với tập rỗng, ta đặt $\dim \emptyset = -\infty$.
:::

## Số chiều

Điểm mấu chốt là một hộp không thể đặt vừa vào một không gian có số chiều nhỏ hơn.

::: lemma lem:omin-injection (Các hộp và các đơn ánh)
Cho $d \geq 1$.

1. ($\mathrm{a}_d$) Không có đơn ánh định nghĩa được nào từ một hộp trong $M^d$ tới $M^{d-1}$.
2. ($\mathrm{b}_d$) Nếu $f$ là một đơn ánh định nghĩa được từ một hộp trong $M^d$ tới $M^d$, thì ảnh của nó chứa một hộp.
:::

::: proof
Hộp trong $M^1$ là vô hạn, còn $M^0$ có một điểm, nên ($\mathrm{a}_1$) đúng.

Phát biểu ($\mathrm{a}_d$) kéo theo ($\mathrm{b}_d$): cho $f \colon B \to M^d$ là một đơn ánh, và viết $f(B)$ thành hợp của các ô $D_1, \dots, D_r$. Theo @lem:omin-boxes, một trong các tập $f^{-1}(D_i)$ chứa một hộp $B_1$. Giả sử $D_i$ có số chiều $e < d$. Khi đó $p_{D_i} \circ f \colon B_1 \to M^e$ là đơn ánh. Thêm $d - 1 - e$ tọa độ hằng, ta được một đơn ánh $B_1 \to M^{d-1}$, trái với ($\mathrm{a}_d$). Vậy $D_i$ mở và chứa một hộp.

Phát biểu ($\mathrm{b}_d$) kéo theo ($\mathrm{a}_{d+1}$): giả sử $f \colon B \times J \to M^d$ là một đơn ánh, với một hộp $B \subseteq M^d$ và một khoảng $J$. Với $t \in J$, đặt $P_t = f(B \times \{t\})$. Các tập này rời nhau, và theo ($\mathrm{b}_d$), mỗi tập chứa một hộp. Gọi $P$ là hợp của chúng, và với $q \in P$, gọi $h(q)$ là phần tử $t$ thỏa mãn $q \in P_t$. Gọi $H$ là tập tất cả các $q \in P$ sao cho $h$ xác định và không đổi trên một hộp nào đó quanh $q$. Tập này định nghĩa được, và $h(H) = J$. Hàm $h$ là hằng địa phương trên $H$, nên nó là hằng trên mỗi thành phần liên thông định nghĩa được của $H$. Theo @cor:omin-components, có hữu hạn thành phần, nên $h(H)$ hữu hạn, mâu thuẫn.
:::

::: theorem thm:omin-dimension (Các quy tắc cho số chiều)
Cho $\mathfrak{M}$ là o-cực tiểu, và cho $X, Y \subseteq M^n$ và $Z \subseteq M^{m+n}$ là các tập định nghĩa được.

1. Nếu $X \subseteq Y$, thì $\dim X \leq \dim Y \leq n$. Ta có $\dim X = n$ khi và chỉ khi $X$ chứa một hộp.
2. Ta có $\dim (X \cup Y) = \max(\dim X, \dim Y)$. Nếu một phép phân tích tương thích với $X$, thì $\dim X$ là số chiều lớn nhất của các ô của nó trong $X$.
3. Nếu $f \colon X \to M^k$ định nghĩa được, thì $\dim f(X) \leq \dim X$. Nếu $f$ là đơn ánh, thì hai số này bằng nhau.
4. Với mỗi $d$, tập $Z(d) = \{x \in M^m : \dim Z_x = d\}$ là định nghĩa được. Nếu tập này khác rỗng, thì phần của $Z$ trên $Z(d)$ có số chiều $\dim Z(d) + d$.
:::

::: proof
*Phần 1* suy ra từ định nghĩa, vì các ô có số chiều $n$ chính là các ô mở, và mỗi ô mở chứa một hộp.

*Một khẳng định.* Cho $g \colon B \to X$ là một đơn ánh định nghĩa được từ một hộp $B \subseteq M^d$, và cho $X$ là một hợp hữu hạn của các ô. Khi đó một trong các ô này có số chiều $\geq d$. Thật vậy, theo @lem:omin-boxes, tập $g^{-1}(C)$ chứa một hộp với một ô $C$ nào đó trong các ô này. Đặt $e = \dim C$. Ánh xạ $p_C \circ g$ là một đơn ánh từ hộp này tới $M^e$. Nếu $e < d$, thì việc thêm các tọa độ hằng dẫn tới một mâu thuẫn với ($\mathrm{a}_d$).

*Phần 2.* Một ô $C$ có số chiều $d$ trong $X$ cho ta một ánh xạ như vậy ứng với $d$, đó là $p_C^{-1}$ trên một hộp trong $p_C(C)$. Vậy mỗi hợp hữu hạn của các ô mà bằng $X$ đều có một ô có số chiều $\dim X$. Với $X \cup Y$, lấy một phép phân tích tương thích với $X$ và $Y$.

*Phần 3.* Cho $f$ là một đơn ánh. Một ô $C \subseteq X$ có số chiều $d$ cho ta đơn ánh $f \circ p_C^{-1}$ từ một hộp trong $M^d$ tới $f(X)$, nên $\dim f(X) \geq d$, theo khẳng định trên. Áp dụng cho $f^{-1}$, ta được bất đẳng thức còn lại. Với các hàm $f$ khác, ta dùng phần 4. Đặt $Z = \{(f(x), x) : x \in X\}$. Ánh xạ $x \mapsto (f(x), x)$ là đơn ánh, nên $\dim Z = \dim X$. Tập $f(X)$ là hợp của các tập $Z(d)$ với $0 \leq d \leq n$. Theo phần 4, mỗi tập này có số chiều không vượt quá $\dim Z$.

*Phần 4.* Lấy một phép phân tích của $M^{m+n}$ tương thích với $Z$. Cho $C$ là một ô của phép phân tích này và $D$ là hình chiếu của $C$ xuống $M^m$; hình chiếu này là một ô. Bằng quy nạp theo $n$, định nghĩa của ô cho ta, với mọi $x \in D$,
$$ \dim C = \dim D + \dim C_x . \qquad (1) $$
Theo @cor:omin-uniform, các tập $C_x$ là các ô của một phép phân tích của $M^n$ tương thích với $Z_x$. Vậy theo phần 2, số $\dim Z_x$ là như nhau với mọi $x \in D$. Do đó $Z(d)$ là một hợp của các ô $D$, và theo (1) và phần 2, phần của $Z$ trên $D$ có số chiều $\dim D + d$. Lấy giá trị lớn nhất trên các ô $D$ trong $Z(d)$.
:::

Vậy không song ánh định nghĩa được nào biến một hình vuông thành một đoạn thẳng, vì các số chiều là $2$ và $1$. Chứng minh không dùng tính liên tục. Với một khoảng mở và một khoảng đóng, hai số chiều bằng nhau, và ta cần một con số tinh hơn.

## Đặc trưng Euler

::: theorem thm:omin-euler (Đặc trưng Euler)
Cho $\mathfrak{M}$ là o-cực tiểu, và cho $X \subseteq M^n$ là một tập định nghĩa được.

1. Cho $\mathcal{D}$ là một phép phân tích của $M^n$ tương thích với $X$. Số $E(X) = \sum_C (-1)^{\dim C}$, trong đó $C$ chạy trên các ô của $\mathcal{D}$ trong $X$, không phụ thuộc vào cách chọn $\mathcal{D}$.
2. Ta có $E(X \cup Y) = E(X) + E(Y) - E(X \cap Y)$ với các tập định nghĩa được $X, Y \subseteq M^n$.
3. Cho $A \subseteq M^m$ và $Z \subseteq A \times M^n$ là các tập định nghĩa được. Khi đó $E(Z_x)$ nhận hữu hạn giá trị, mỗi giá trị trên một tập định nghĩa được. Nếu $E(Z_x) = e$ với mọi $x \in A$, thì $E(Z) = e \cdot E(A)$. Nói riêng, $E(A \times X) = E(A) E(X)$.
4. Nếu có một song ánh định nghĩa được $X \to Y$ với $Y \subseteq M^k$, thì $E(X) = E(Y)$.
:::

Số $E(X)$ là **đặc trưng Euler của một tập định nghĩa được** $X$. Với tập rỗng, số này là $0$, và với một tập hữu hạn, đó là số điểm của tập.

::: proof
*Phần 1.* Theo $\mathrm{I}_n$, hai phép phân tích có một phép làm mịn chung, tức là một phép phân tích tương thích với mọi ô của cả hai. Vậy chỉ cần so sánh $\mathcal{D}$ với một phép làm mịn $\mathcal{D}'$ của nó. Cho $C \in \mathcal{D}$. Ta chỉ ra bằng quy nạp theo $n$ rằng tổng của $(-1)^{\dim C'}$ trên mọi $C' \in \mathcal{D}'$ trong $C$ là $(-1)^{\dim C}$. Cho $C$ nằm trên ô $D$ trong $M^{n-1}$. Các ô của $\mathcal{D}'$ trong $C$ nằm trên các ô $D' \subseteq D$ của phép phân tích ở dưới $\mathcal{D}'$, và theo giả thiết quy nạp, $\sum_{D'} (-1)^{\dim D'} = (-1)^{\dim D}$.

Nếu $C$ là một đồ thị, thì trên mỗi $D'$ có đúng một ô trong $C$, là một đồ thị có số chiều bằng số chiều của $D'$. Vậy tổng ứng với $C$ là $(-1)^{\dim D} = (-1)^{\dim C}$. Nếu $C$ là một dải, thì trên $D'$ có $k$ đồ thị và $k + 1$ dải trong $C$, với một $k \geq 0$ nào đó. Tổng cộng, chúng cho ta $(k - (k + 1)) (-1)^{\dim D'}$. Vậy tổng ứng với $C$ là $-(-1)^{\dim D} = (-1)^{\dim C}$.

*Phần 2.* Lấy một phép phân tích tương thích với $X$ và $Y$, rồi đếm.

*Phần 3.* Lấy một phép phân tích của $M^{m+n}$ tương thích với $Z$ và $A \times M^n$. Cho $D$ là một ô của phép phân tích của $M^m$. Theo (1) và @cor:omin-uniform, với $x \in D$ ta có
$$ E(Z_x) = \sum_{C} (-1)^{\dim C_x} , \qquad \sum_{C} (-1)^{\dim C} = (-1)^{\dim D} E(Z_x) , $$
trong đó $C$ chạy trên các ô trong $Z$ nằm trên $D$. Vậy $E(Z_x)$ không đổi trên $D$. Nếu số này là $e$ với mọi $x \in A$, thì tổng trên mọi $D \subseteq A$ là $E(Z) = e \cdot E(A)$. Với $Z = A \times X$, mọi thớ đều là $X$.

*Phần 4, đưa về một phép đổi tọa độ.* Gọi $f \colon X \to Y$ là song ánh ấy. Gọi $G \subseteq M^{n+k}$ là tập tất cả các $(x, f(x))$ và $G' \subseteq M^{k+n}$ là tập tất cả các $(f(x), x)$. Các thớ của $G$ trên $X$ và của $G'$ trên $Y$ là các điểm, nên phần 3 cho ta $E(G) = E(X)$ và $E(G') = E(Y)$. Tập $G'$ thu được từ $G$ bằng một hoán vị các tọa độ. Vậy chỉ cần chỉ ra rằng $E(S)$ không thay đổi khi ta đổi chỗ hai tọa độ kề nhau $i$ và $i + 1$ của một tập định nghĩa được $S \subseteq M^l$.

*Phần 4, đưa về mặt phẳng.* Cắt không gian $M^{i-1}$ của các tọa độ đầu thành các tập mà trên mỗi tập ấy, $E(S_x)$ không đổi. Theo phần 2 và phần 3, số $E(S)$ được xác định bởi các tập này và các số $E(S_x)$. Vậy chỉ cần xét các tập $S_x$, và ta có thể giả sử $i = 1$. Bây giờ cắt mặt phẳng của hai tọa độ đầu thành các tập $A_e = \{w \in M^2 : E(S_w) = e\}$. Theo phần 2 và phần 3, ta có $E(S) = \sum_e e \cdot E(A_e)$. Đặt $\sigma(u, v) = (v, u)$. Sau khi đổi chỗ, tổng này là $\sum_e e \cdot E(\sigma(A_e))$. Vậy chỉ cần chỉ ra rằng $E(\sigma(A)) = E(A)$ với các tập định nghĩa được $A \subseteq M^2$, và theo phần 2, chỉ cần xét khi $A$ là các ô của một phép phân tích. Ta cũng có thể cắt các ô nhỏ hơn nữa.

*Phần 4, mặt phẳng.* Với một điểm, không có gì phải chứng minh. Tập $\{a\} \times J$ với một khoảng $J$ được biến thành đồ thị của một hàm hằng trên $J$. Cả hai tập có số $-1$. Cho $A$ là đồ thị của một hàm liên tục $f$ trên một khoảng $I$. Theo @thm:omin-monotonicity, ta có thể cắt $I$ thành các điểm và các khoảng sao cho trên mỗi khoảng, $f$ là hằng hoặc đơn điệu ngặt. Nếu $f$ là hằng, ta trở lại trường hợp vừa xét. Nếu $f$ đơn điệu ngặt, thì $f(I)$ là liên thông định nghĩa được, không có phần tử nhỏ nhất và không có phần tử lớn nhất, nên nó là một khoảng. Tập $\sigma(A)$ là đồ thị của hàm liên tục $f^{-1}$ trên khoảng ấy. Cả hai số đều là $-1$.

Cho $A = (f, g)_I$ là một dải. Khi đó $E(A) = 1$. Bằng cách cắt $I$ thêm nữa, ta có thể giả sử rằng mỗi hàm $f$ và $g$ có giá trị vô hạn, là hằng hoặc đơn điệu ngặt. Với $y \in M$, đặt $A^y = \{x \in I : f(x) < y < g(x)\}$; đây là thớ của $\sigma(A)$ trên $y$. Các tập $\{x \in I : f(x) < y\}$ và $\{x \in I : y < g(x)\}$ là mở, và nếu chứa hai điểm thì chúng chứa mọi điểm nằm giữa hai điểm ấy. Vậy $A^y$ cũng có các tính chất này, và $A^y$ là rỗng hoặc là một khoảng. Gọi $P$ là tập tất cả các $y$ thỏa mãn $A^y \neq \emptyset$. Tập này là hình chiếu của tập $A$ mở và liên thông định nghĩa được, nên nó là một khoảng. Theo phần 3, ta được $E(\sigma(A)) = (-1) \cdot E(P) = (-1)(-1) = 1$.
:::

::: example ex:omin-euler-numbers (Một vài con số)

1. Một khoảng mở có $E = -1$, một khoảng đóng $[a, b]$ có $1 - 1 + 1 = 1$, và một khoảng nửa mở có $0$. Vậy không có song ánh định nghĩa được nào giữa hai trong ba tập này. Cả đường thẳng có $-1$, và $E(M^n) = (-1)^n$.
2. Đường tròn đơn vị gồm hai điểm và hai cung, nên $E = 2 - 2 = 0$. Cùng với miền mở ở bên trong, hình tròn đóng có $E = 2 - 2 + 1 = 1$.
3. Đường cong $y^2 = x^3 - x$ có ba điểm $(-1, 0)$, $(0, 0)$ và $(1, 0)$, và bốn cung. Vậy $E = 3 - 4 = -1$.
4. Ánh xạ $x \mapsto x + 1$ là một đơn ánh từ $[0, \infty)$ vào chính nó. Phần không thuộc ảnh là $[0, 1)$, và $E([0, 1)) = 0$, đúng như phải thế.
:::

@fig:omin-euler cho thấy rằng một phép phân tích mịn hơn của hình tròn cho ta cùng một số.

::: figure fig:omin-euler {fig=f8-omin-euler width=0.85}
Hình tròn đơn vị đóng trong hai phép phân tích. Bên trái: $2$ điểm, $2$ cung và $1$ miền mở cho ta $2 - 2 + 1 = 1$. Bên phải, với một chỗ cắt nữa tại $x = 0$: $4$ điểm, $5$ ô có số chiều $1$ và $2$ miền mở cho ta $4 - 5 + 2 = 1$. Hình vẽ bỏ qua các ô ở ngoài hình tròn.
:::

::: pitfall
Trong tôpô, đặc trưng Euler của một khoảng mở thường được lấy là $1$, giống như của một điểm, vì có thể co khoảng ấy lại thành một điểm. Số $E$ là một số khác: nó cho giá trị $-1$ ở một khoảng mở. Số này có tính cộng, và các phép biến dạng liên tục không giữ nguyên nó.
:::

Chiều ngược lại cũng đúng theo nghĩa sau. Nếu cấu trúc là một mở rộng ngôn ngữ của một trường đóng thực, thì giữa hai tập định nghĩa được có số chiều $1$ và có cùng đặc trưng Euler, có một song ánh định nghĩa được (@exr:omin-same-numbers).

::: check chk:omin-dimension

1. Tính $\dim X$ và $E(X)$ với $X$ là tập tất cả các $(x, y) \in \mathbb{R}^2$ thỏa mãn $xy = 0$.
2. Số chiều và đặc trưng Euler có loại trừ một song ánh định nghĩa được giữa đường tròn và khoảng nửa mở $[0, 1)$ hay không? Có một song ánh như vậy không?
3. Chỉ ra rằng $E(X \setminus \{a\}) = E(X) - 1$ với mỗi $a \in X$, và tính $E$ của mặt phẳng bỏ đi hai điểm.
:::
