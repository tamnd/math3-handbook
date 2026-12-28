---
title: "Cờ và phân tích Bruhat"
source: content/A15-finite-group-theory/08-projective-special-linear/05-pslq-flags.md
source_hash: "24c3fe8b"
translator: agent
reviewed_by: ""
---

Người ta thường tìm một $p$-nhóm con Sylow bằng một lập luận đếm. Trong $\mathrm{GL}_n(q)$, với $q$ là một lũy thừa của $p$, ta có thể nhìn thấy tất cả chúng. Hình học của các không gian con cho biết chúng nằm trong nhóm như thế nào.

## Cờ

::: definition def:pslq-flag (Cờ các không gian con và các nhóm U, T, B) {lean="none: Mathlib có cờ của các tập sắp thứ tự bộ phận, và liên kết chưa được tạo"}
Một **cờ các không gian con** của $V = \mathbb{F}_q^n$ là một dây chuyền $W_1 \subset W_2 \subset \cdots \subset W_k$ gồm các không gian con khác nhau, đều khác $0$ và $V$. Cờ là *đầy đủ* nếu $k = n - 1$. Khi đó $\dim W_i = i$. *Cờ chính tắc* gồm các không gian $V_i = \langle e_1, \dots, e_i \rangle$ với $1 \le i \le n - 1$. Ta cũng đặt $V_0 = 0$ và $V_n = V$.

Cho $B$ là nhóm các ma trận tam giác trên khả nghịch, và $T$ là nhóm các ma trận chéo khả nghịch. Cho $U$ là nhóm các ma trận tam giác trên có các số 1 trên đường chéo.
:::

Trong A2, một [[flag|cờ]] là một dây chuyền đầy đủ, kể cả $0$ và $V$, và nó được dùng để đưa một toán tử về dạng tam giác. Ở đây ta cần các dây chuyền có mọi độ dài, và ta cho các nhóm tác động lên chúng. Với $n = 3$, một cờ đầy đủ là một điểm cùng với một đường thẳng đi qua điểm ấy, xem @fig:pslq-flags.

::: theorem thm:pslq-flags (Cờ và các nhóm con Sylow) {lean="none: không có trong Mathlib"}
Cho $q$ là một lũy thừa của số nguyên tố $p$.

1. $\mathrm{SL}_n(q)$ bắc cầu trên các cờ đầy đủ. Nhóm con ổn định của cờ chính tắc trong $\mathrm{GL}_n(q)$ là $B = UT$, và $|B| = q^{n(n-1)/2}(q - 1)^n$.
2. $U$ là một $p$-nhóm con Sylow của $\mathrm{GL}_n(q)$ và của $\mathrm{SL}_n(q)$.
3. Mỗi $p$-nhóm con của $\mathrm{GL}_n(q)$ giữ cố định một cờ đầy đủ.
:::

::: proof
Với phần 1, cho $W_1 \subset \cdots \subset W_{n-1}$ là một cờ đầy đủ. Chọn $b_1 \in W_1$, rồi $b_2 \in W_2 \setminus W_1$, và cứ thế tiếp tục, với $b_n \in V \setminus W_{n-1}$. Đây là một cơ sở với $W_i = \langle b_1, \dots, b_i \rangle$. Chia $b_n$ cho định thức của ma trận có các cột này. Ma trận mới có định thức 1 và gửi $V_i$ tới $W_i$ với mọi $i$. Một ma trận $g$ giữ cố định cờ chính tắc khi và chỉ khi $ge_i \in V_i$ với mọi $i$, tức là khi nó là ma trận tam giác trên. Các phần tử của nó trên đường chéo khác 0, và việc chia các cột cho các phần tử này cho $B = UT$. Các phần tử phía trên đường chéo là tùy ý, và $n$ phần tử khác 0 trên đường chéo cũng vậy.

Với phần 2, $|U| = q^{n(n-1)/2}$, và theo @thm:pslq-orders, đây là lũy thừa lớn nhất của $p$ chia hết cả hai cấp.

Với phần 3, một $p$-nhóm con nằm trong một nhóm con liên hợp $gUg^{-1}$ theo @thm:syl-second. Nhóm này giữ cố định cờ gồm các không gian $gV_i$.
:::

Nhóm con ổn định của các cờ khác cũng có dạng đơn giản. Nhóm con ổn định của $V_i$ gồm các ma trận có một khối các số 0 cỡ $(n - i) \times i$ ở góc dưới bên trái. Đối với các nhóm ma trận nói chung, người ta gọi $B$ là một nhóm con Borel, và gọi các nhóm con ổn định của các cờ là các nhóm con parabolic.

::: example ex:pslq-point-stabilizer (Nhóm con ổn định của một điểm)
Trong $\mathrm{GL}_3(2)$, nhóm con ổn định của $V_1$ gồm các ma trận có cột thứ nhất là $e_1$. Hai phần tử còn lại của hàng 1 là tùy ý, và khối ở góc dưới bên phải là một phần tử bất kỳ của $\mathrm{GL}_2(2)$. Vậy có $4 \cdot 6 = 24$ ma trận. Chúng hoán vị bốn mặt phẳng không chứa $V_1$. Các mặt phẳng này là hạt nhân của bốn dạng tuyến tính $f$ với $f(e_1) = 1$, và bốn dạng này sinh ra không gian các dạng tuyến tính. Vậy tác động lên bốn mặt phẳng là trung thành, và nhóm con ổn định đẳng cấu với $S_4$. Nhóm con chuẩn tắc cấp 4 của nó gồm các ma trận có khối ở góc dưới bên phải bằng 1. Đây là nhóm $A_x$ của @eq:pslq-root-group với điểm $x = V_1$.
:::

::: figure fig:pslq-flags {fig=a15-pslq-flags width=0.72}
$21$ cờ đầy đủ của $\mathbb{F}_2^3$. Trên đường tròn ngoài, 7 điểm và 7 đường thẳng của mặt phẳng Fano nằm xen kẽ nhau, vẽ thành các chấm đặc và chấm rỗng. Mỗi cạnh nối một điểm với một đường thẳng đi qua điểm ấy, nên mỗi cạnh là một cờ. Cạnh được đánh dấu là cờ chính tắc.
:::

## Các ô

Hai cờ có thể có bao nhiêu vị trí tương đối? Nhóm tác động lên các cặp cờ đầy đủ, và ta có thể chuyển cờ thứ nhất tới cờ chính tắc. Vậy câu hỏi là về các quỹ đạo của $B$ trên các cờ $gV_1 \subset gV_2 \subset \cdots$, tức là về các [[double-coset|lớp kép]] $BgB$. Với $n = 2$, có hai lớp kép (@prop:mck-bruhat).

Với một hoán vị $w \in S_n$, ta cũng dùng $w$ để ký hiệu ma trận có $we_j = e_{w(j)}$. Các số 1 của nó ở các vị trí $(w(j), j)$. Cho $\ell(w)$ là số nghịch thế, tức là số cặp $i < j$ có $w(i) > w(j)$.

::: theorem thm:pslq-bruhat (Phân tích Bruhat) {lean="none: không có trong Mathlib"}
Với mỗi $g \in \mathrm{GL}_n(q)$, có đúng một $w \in S_n$ với $g \in BwB$. Vậy
$$
\mathrm{GL}_n(q) = \bigsqcup_{w \in S_n} BwB , \qquad |BwB| = |B|\, q^{\ell(w)} .
$$ {#eq:pslq-bruhat}
:::

Đây là **phân tích Bruhat của $\mathrm{GL}_n(q)$**, và các tập $BwB$ được gọi là các ô của nó.

::: proof
*Kế hoạch chứng minh.* Các phép biến đổi hàng và cột bằng các phần tử của $U$ đưa $g$ về dạng $wt$ với $t \in T$. Vậy các tập $BwB$ phủ cả nhóm. Sau đó ta chứng minh rằng $BgB$ xác định số chiều của một số giao, và các số này xác định $w$. Cuối cùng ta tính các cỡ.

*Bước 1: các tập này phủ cả nhóm.* Ta được phép cộng một bội của một hàng vào một hàng phía trên nó, và cộng một bội của một cột vào một cột phía sau. Đây là các phép nhân với những phần tử của $U$, từ bên trái và từ bên phải. Trong cột 1, cho $w(1)$ là hàng thấp nhất có phần tử khác 0. Dùng phần tử này để khử các phần tử phía trên nó trong cột 1, và các phần tử khác trong hàng $w(1)$. Bây giờ tiếp tục với cột 2. Phần tử của cột này trong hàng $w(1)$ bằng 0. Cho $w(2) \ne w(1)$ là hàng thấp nhất có phần tử khác 0, rồi khử các phần tử phía trên nó và các phần tử bên phải nó. Việc này không làm thay đổi cột 1, vì hàng $w(2)$ có số 0 ở đó. Cứ thế tiếp tục. Cuối cùng, mỗi hàng và mỗi cột có đúng một phần tử khác 0, ở các vị trí $(w(j), j)$. Ma trận này là $wt$ với $t \in T$, nên $g \in UwtU \subseteq BwB$.

*Bước 2: chúng rời nhau.* Với $g \in \mathrm{GL}_n(q)$ và $0 \le i, j \le n$, đặt $r_{ij}(g) = \dim(V_i \cap gV_j)$. Nếu $b, b' \in B$, thì
$$
V_i \cap bgb'V_j = V_i \cap bgV_j = b(V_i \cap gV_j) ,
$$
nên $r_{ij}$ là hằng số trên $BgB$. Với $g = w$, không gian $wV_j$ có cơ sở $e_{w(1)}, \dots, e_{w(j)}$. Vậy $r_{ij}(w)$ là số các $k \le j$ có $w(k) \le i$. Do đó $r_{ij}(w) - r_{i,j-1}(w)$ bằng 1 nếu $w(j) \le i$, và bằng 0 trong trường hợp ngược lại. Vậy các số $r_{ij}$ xác định $w(j)$ với mỗi $j$. Nếu $w \ne w'$, thì $BwB$ và $Bw'B$ là hai lớp kép khác nhau, và các lớp kép khác nhau thì rời nhau.

*Bước 3: các cỡ.* Theo @prop:mck-double-coset-size, $|BwB| = |B|^2/|B \cap wBw^{-1}|$. Ta có $wE_{ij}w^{-1} = E_{w(i)w(j)}$. Vậy các phần tử của $wBw^{-1}$ là các ma trận khả nghịch chỉ có phần tử khác 0 ở các vị trí $(w(i), w(j))$ với $i \le j$. Một ma trận như thế nằm trong $B$ nếu các phần tử của nó ứng với $w(i) > w(j)$ bằng 0. Vậy ta có thể chọn $n$ phần tử khác 0 trên đường chéo, và một phần tử tùy ý cho mỗi cặp $i < j$ có $w(i) < w(j)$. Số cặp này là $n(n-1)/2 - \ell(w)$. Do đó $|B \cap wBw^{-1}| = |B|\,q^{-\ell(w)}$.
:::

::: corollary cor:pslq-flag-count (Số cờ đầy đủ) {lean="none: không có trong Mathlib"}
Số cờ đầy đủ của $\mathbb{F}_q^n$ là
$$
\prod_{i=1}^{n} \frac{q^i - 1}{q - 1} = \sum_{w \in S_n} q^{\ell(w)} .
$$ {#eq:pslq-flag-count}
:::

::: proof
Theo @thm:pslq-flags, số này là $|\mathrm{GL}_n(q)|/|B|$. Công thức của $|\mathrm{GL}_n(q)|$ trong @thm:pslq-orders cho vế trái. Tổng các cỡ trong @eq:pslq-bruhat, chia cho $|B|$, cho vế phải.
:::

Đẳng thức đúng với mỗi lũy thừa nguyên tố $q$, tức là với vô hạn số. Vậy nó là một đồng nhất thức giữa các đa thức theo $q$. Với $q = 1$, nó nói rằng $n! = |S_n|$. Đây là dấu hiệu đầu tiên cho thấy $\mathrm{GL}_n(q)$ là một nhóm họ hàng của $S_n$ có thêm tham số $q$.

::: example ex:pslq-six-cells (Sáu ô và 168 ma trận)
Với $q = 2$, ta có $T = 1$ và $B = U$, một nhóm cấp 8. Sáu hoán vị có $0, 1, 1, 2, 2, 3$ nghịch thế. Vậy các ô có $8, 16, 16, 32, 32, 64$ phần tử, và tổng là 168. Số cờ là $1 + 2 + 2 + 4 + 4 + 8 = 21 = 1 \cdot 3 \cdot 7$. @fig:pslq-bruhat cho thấy các ô. Với một ma trận, Bước 1 của chứng minh tìm ra ô của nó. Chẳng hạn
$$
g = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}
$$
có $w(1) = 2$. Cộng hàng 2 vào hàng 1, ta được hàng thứ nhất là $(0, 1, 1)$, rồi ta khử hàng 2. Trong cột 2, phần tử khác 0 thấp nhất nằm ở hàng 3, nên $w(2) = 3$ và $w(3) = 1$. Vậy $\ell(w) = 2$, và $g$ nằm trong một ô có 32 phần tử.
:::

::: figure fig:pslq-bruhat {fig=a15-pslq-bruhat width=0.95}
Sáu ô của $\mathrm{GL}_3(q)$. Mỗi phần tử của $BwB$ viết được theo đúng một cách thành tích của một phần tử có dạng trong hình và một phần tử của $B$. Các phần tử 1 là các số 1 của $w$. Dấu sao là một phần tử tùy ý của $\mathbb{F}_q$, và có $\ell(w)$ dấu sao.
:::

::: check chk:pslq-flags
1. $\mathbb{F}_3^3$ có bao nhiêu cờ đầy đủ? Nhóm con ổn định của cờ chính tắc trong $\mathrm{GL}_3(3)$ có bao nhiêu 3-nhóm con Sylow?
2. Ma trận có các hàng $(0, 1, 0)$, $(1, 1, 1)$, $(0, 0, 1)$ trên $\mathbb{F}_2$ nằm trong ô nào?
3. Với những $w$ nào thì ô $BwB$ là một nhóm con của $\mathrm{GL}_3(q)$?
:::
