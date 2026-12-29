---
title: "Dàn các phản xích cực đại"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/07-dlw-maximum.md
source_hash: "9859dc1a"
translator: agent
reviewed_by: ""
---

Các số từ 1 đến 10 có bốn phản xích với năm phần tử, chứ không phải một. Mục này chỉ ra rằng các phản xích cực đại của một tập sắp thứ tự hữu hạn không bao giờ là một bộ sưu tập rời rạc. Chúng lập thành một dàn, với phép hội và phép giao dễ tính. Mọi phép đối xứng của tập sắp thứ tự đều giữ nguyên phần tử lớn nhất của dàn, và điều này cho một chứng minh ngắn của định lý Sperner.

Cho $P$ là một tập sắp thứ tự hữu hạn. Với một tập con $S$, gọi $\operatorname{Max}(S)$ là tập các phần tử tối đại của $S$, và $\operatorname{Min}(S)$ là tập các phần tử tối tiểu của nó. Cả hai đều là phản xích: nếu $x < y$ trong $S$, thì $x$ không tối đại và $y$ không tối tiểu. Với hai phản xích $A$ và $B$, viết $A \preceq B$ khi mỗi phần tử của $A$ nhỏ hơn hoặc bằng một phần tử nào đó của $B$.

Quan hệ $\preceq$ là một thứ tự bộ phận trên các phản xích của $P$. Nó có tính phản xạ và bắc cầu, vì $\le$ có các tính chất ấy. Với tính phản đối xứng, cho $A \preceq B$ và $B \preceq A$, và cho $a \in A$. Khi đó $a \le b \le a'$ với $b \in B$ và $a' \in A$ nào đó. Vì $A$ là một phản xích, $a = a'$, nên $a = b \in B$. Vậy $A \subseteq B$, và theo cùng cách $B \subseteq A$.

Ta viết $\mathfrak{A}(P)$ cho tập các phản xích cực đại của $P$, với thứ tự $\preceq$. Định lý tiếp theo chỉ ra rằng nó là một dàn, và ta gọi nó là **dàn các phản xích cực đại** của $P$. Các chứng minh dùng một sự kiện về một phản xích cực đại $A$: mỗi phần tử $x$ của $P$ so sánh được với một phần tử nào đó của $A$. Nếu không, $A \cup \{x\}$ sẽ là một phản xích lớn hơn.

::: theorem thm:dlw-maximum-antichains (Các phản xích cực đại lập thành một dàn) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $A, B \in \mathfrak{A}(P)$. Khi đó $\operatorname{Max}(A \cup B)$ và $\operatorname{Min}(A \cup B)$ nằm trong $\mathfrak{A}(P)$. Trong thứ tự $\preceq$ trên $\mathfrak{A}(P)$, tập thứ nhất là hội $A \vee B$ và tập thứ hai là giao $A \wedge B$. Vậy $\mathfrak{A}(P)$ là một dàn.
:::

::: proof
Đặt $w = w(P)$, $U = \operatorname{Max}(A \cup B)$ và $D = \operatorname{Min}(A \cup B)$.

*Mỗi phần tử của $A \cup B$ nằm trong $U$ hoặc trong $D$.* Cho $x \in A$, và giả sử $x \notin U$ và $x \notin D$. Khi đó $x < y$ và $z < x$ với $y, z \in A \cup B$ nào đó. Cả $y$ lẫn $z$ đều không thuộc $A$, vì $A$ là một phản xích, nên cả hai thuộc $B$. Nhưng $z < y$, và $B$ là một phản xích. Đây là một mâu thuẫn. Điều tương tự đúng với $x \in B$.

*Mỗi phần tử của $A \cap B$ nằm trong cả $U$ và $D$.* Một phần tử $x \in A \cap B$ không so sánh được với bất kỳ phần tử nào khác của $A \cup B$. Một phần tử khác như vậy nằm trong $A$ hoặc trong $B$, còn $x$ nằm trong cả hai. Vậy $x$ vừa tối đại vừa tối tiểu trong $A \cup B$.

*Các kích thước.* Vậy $U \cup D \supseteq A \cup B$ và $U \cap D \supseteq A \cap B$. Bao hàm thức thứ hai là cần thiết: một phần tử của $A \cap B$ được đếm trong cả $\lvert A \rvert$ và $\lvert B \rvert$, nên nó phải được đếm trong cả $\lvert U \rvert$ và $\lvert D \rvert$. Vậy
$$ \lvert U \rvert + \lvert D \rvert = \lvert U \cup D \rvert + \lvert U \cap D \rvert \ge \lvert A \cup B \rvert + \lvert A \cap B \rvert . $$
Vế phải là $\lvert A \rvert + \lvert B \rvert = 2w$. Cả $U$ và $D$ đều là phản xích, nên mỗi tập có nhiều nhất $w$ phần tử. Vậy $\lvert U \rvert = \lvert D \rvert = w$, và $U, D \in \mathfrak{A}(P)$.

*Phép hội.* Mỗi phần tử của $A \cup B$ nhỏ hơn hoặc bằng một phần tử tối đại của tập hữu hạn $A \cup B$. Vậy $A \preceq U$ và $B \preceq U$. Cho $C \in \mathfrak{A}(P)$ với $A \preceq C$ và $B \preceq C$. Mỗi phần tử của $U$ nằm trong $A$ hoặc trong $B$, nên nó nhỏ hơn hoặc bằng một phần tử nào đó của $C$. Vậy $U \preceq C$, và $U$ là cận trên nhỏ nhất.

*Phép giao.* Ta chỉ ra rằng $D \preceq A$. Cho $d \in D$. Nếu $d \in A$, thì $d \le d$. Nếu không, $d$ so sánh được với một $a \in A$ nào đó, vì $A$ là một phản xích cực đại. Ở đây không thể có $a < d$, vì $d$ là tối tiểu trong $A \cup B$. Vậy $d < a$. Theo cùng cách, $D \preceq B$. Bây giờ cho $C \in \mathfrak{A}(P)$ với $C \preceq A$ và $C \preceq B$, và cho $c \in C$. Vì $D$ là một phản xích cực đại, $c$ so sánh được với một $d \in D$ nào đó. Giả sử $d < c$. Xét $d \in A$; khi đó $c \le a$ với một $a \in A$ nào đó, nên $d < a$, và cả hai nằm trong phản xích $A$. Điều này không thể xảy ra, và trường hợp $d \in B$ cũng vậy. Vậy $c \le d$, và $C \preceq D$. Vậy $D$ là cận dưới lớn nhất.
:::

Phần chứng minh về phép giao dùng tính chất rằng mỗi phần tử của $P$ so sánh được với một phần tử nào đó của $A$, còn phần chứng minh về phép hội thì không. Thứ tự $\preceq$ đòi hỏi một phần tử nằm trên mỗi phần tử. Hội $U$ tìm được các phần tử như vậy ngay trong $A \cup B$, nhưng giao $D$ cần một phần tử của $A$ nằm trên mỗi phần tử của $D$, và chỉ tính chất này của $A$ mới cho một phần tử như thế.

Một tập sắp thứ tự hữu hạn có một phản xích cực đại, nên $\mathfrak{A}(P)$ là một dàn hữu hạn khác rỗng. Vậy nó có một phần tử lớn nhất, là hội của tất cả các phản xích cực đại, và một phần tử nhỏ nhất. Với tập sắp thứ tự rỗng, $\mathfrak{A}(P)$ có một phần tử duy nhất là $\emptyset$.

::: example ex:dlw-swap (Hai phản xích cực đại của các số từ 1 đến 10)
Một chương trình tìm được bốn phản xích cực đại của các số từ 1 đến 10:
$$ \{6, 7, 8, 9, 10\}, \quad \{5, 6, 7, 8, 9\}, \quad \{4, 6, 7, 9, 10\}, \quad \{4, 5, 6, 7, 9\} . $$
Lấy $A = \{5, 6, 7, 8, 9\}$ và $B = \{4, 6, 7, 9, 10\}$. Khi đó $A \cap B = \{6, 7, 9\}$ và $A \cup B = \{4, 5, \dots, 10\}$. Vì $4 < 8$ và $5 < 10$, các phần tử tối đại là $\{6, 7, 8, 9, 10\}$ và các phần tử tối tiểu là $\{4, 5, 6, 7, 9\}$. Phép đếm của chứng minh là $5 + 5 = 7 + 3$. Cả $A \preceq B$ lẫn $B \preceq A$ đều không đúng, vì $8$ không chia hết phần tử nào của $B$ và $10$ không chia hết phần tử nào của $A$. Vậy $\mathfrak{A}(P)$ là hình vuông của @fig:dlw-swap, với đỉnh trên cùng $\{6, \dots, 10\}$ và đỉnh dưới cùng $\{4, 5, 6, 7, 9\}$.
:::

::: figure fig:dlw-swap {fig=d13-dlw-swap width=0.8}
Bên trái: các số từ 1 đến 10 với các phản xích $A = \{5, 6, 7, 8, 9\}$ và $B = \{4, 6, 7, 9, 10\}$ được đánh dấu. Bên phải: bốn phản xích cực đại theo thứ tự $\preceq$. Hội của $A$ và $B$ ở trên cùng, và giao của chúng ở dưới cùng.
:::

::: example ex:dlw-three-three (Hai xích, mỗi xích có ba phần tử)
Cho $P$ là hợp rời của hai xích $a_1 < a_2 < a_3$ và $b_1 < b_2 < b_3$. Độ rộng là $2$, và các phản xích cực đại là chín tập $\{a_i, b_j\}$. Ta có $\{a_i, b_j\} \preceq \{a_k, b_l\}$ đúng khi $i \le k$ và $j \le l$. Vậy $\mathfrak{A}(P)$ là lưới của @fig:dlw-maximum, tức là tích của hai xích, mỗi xích có ba phần tử. Hội của $\{a_1, b_3\}$ và $\{a_3, b_1\}$ là $\{a_3, b_3\}$.
:::

::: figure fig:dlw-maximum {fig=d13-dlw-maximum width=0.6}
Chín phản xích cực đại $\{a_i, b_j\}$ của hai xích rời nhau, mỗi xích có ba phần tử, theo thứ tự $\preceq$. Chúng lập thành một lưới $3 \times 3$.
:::

::: pitfall pit:dlw-maximal-maximum (Tối đại không phải là cực đại)
Một phản xích là *tối đại* nếu không thể thêm phần tử nào vào nó, và là *cực đại* nếu nó có $w(P)$ phần tử. Một phản xích cực đại là tối đại, nhưng điều ngược lại không đúng. Trong các số từ 1 đến 10, tập $\{1\}$ là một phản xích tối đại, vì $1$ chia hết mỗi số, và tập $\{2, 3, 5, 7\}$ cũng vậy. Không tập nào trong hai tập này có năm phần tử, và dàn $\mathfrak{A}(P)$ không chứa chúng.
:::

Các dàn của những ví dụ này là dàn phân phối. Điều này đúng với mỗi tập sắp thứ tự hữu hạn, và Chương 5 chứng minh nó. Một chương trình xác nhận điều đó cho mọi tập sắp thứ tự có nhiều nhất 6 phần tử. Nhan đề một bài báo của R. Freese từ năm 1974 nói tới “Dilworth's lattice of maximal antichains” (dàn các phản xích tối đại của Dilworth) [@freese1974]. @pit:dlw-maximal-maximum cho thấy vì sao chương này phân biệt hai từ tối đại và cực đại.

Một *tự đẳng cấu* của $P$ là một song ánh $\varphi$ từ $P$ lên chính nó sao cho $x \le y$ đúng khi $\varphi(x) \le \varphi(y)$. Nó biến phản xích thành phản xích có cùng kích thước, và nó giữ thứ tự $\preceq$. Vậy nó biến $\mathfrak{A}(P)$ lên chính tập này và giữ thứ tự của tập này. Vậy nó biến phần tử lớn nhất của $\mathfrak{A}(P)$ thành chính phần tử ấy.

Bây giờ cho $B_n$ là [[boolean-lattice|dàn Boole]] gồm các tập con của $\{1, \dots, n\}$, sắp thứ tự theo quan hệ bao hàm. Với $0 \le k \le n$, tầng $k$ của nó là tập các tập con có $k$ phần tử. Một tầng là một phản xích, vì hai tập khác nhau có cùng số phần tử không chứa nhau.

::: corollary cor:dlw-sperner (Định lý Sperner) {lean="none: Mathlib has the bound as IsAntichain.sperner, but not the lattice of maximum antichains or its greatest element"}
Cho $n \ge 0$. Độ rộng của $B_n$ là $\binom{n}{\lfloor n/2 \rfloor}$, và phản xích cực đại lớn nhất của $B_n$ theo thứ tự $\preceq$ là tầng $\lceil n/2 \rceil$.
:::

::: proof
Gọi $T$ là phần tử lớn nhất của $\mathfrak{A}(B_n)$. Mỗi hoán vị $\pi$ của $\{1, \dots, n\}$ cho một tự đẳng cấu $S \mapsto \pi(S)$ của $B_n$, nên $\pi(T) = T$. Cho $S \in T$ có $k$ phần tử. Mỗi tập có $k$ phần tử là $\pi(S)$ với một $\pi$ nào đó, nên cả tầng $k$ nằm trong $T$. Vậy $T$ là hợp của các tầng trọn vẹn.

Hai tầng khác nhau không thể cùng nằm trong $T$. Nếu $k < l \le n$, thì một tập có $k$ phần tử nằm trong một tập nào đó có $l$ phần tử, và hai tập này so sánh được. Vậy $T$ là một tầng, và $\lvert T \rvert = \binom{n}{k}$ với một $k$ nào đó. Mỗi tầng là một phản xích, nên $\binom{n}{k} = w(B_n) \ge \binom{n}{j}$ với mỗi $j$. Theo @prop:bin-unimodal, các hệ số nhị thức $\binom{n}{j}$ lớn nhất là các hệ số với $j = \lfloor n/2 \rfloor$ và $j = \lceil n/2 \rceil$, nên $w(B_n) = \binom{n}{\lfloor n/2 \rfloor}$, và $k$ là một trong hai số này. Với $n = 0$, tầng duy nhất là $\{\emptyset\}$, và khẳng định đúng.

Với $n$ chẵn, hai số này bằng nhau. Cho $n$ lẻ. Mỗi tập có $\lfloor n/2 \rfloor$ phần tử nằm trong một tập có $\lceil n/2 \rceil$ phần tử, nên tầng $\lfloor n/2 \rfloor$ $\preceq$ tầng $\lceil n/2 \rceil$. Vì $T$ là phần tử lớn nhất, tầng $\lceil n/2 \rceil$ $\preceq T$. Nếu $T$ là tầng $\lfloor n/2 \rfloor$, thì mỗi tầng trong hai tầng ở giữa sẽ $\preceq$ tầng kia, và chúng sẽ bằng nhau, nhưng chúng rời nhau. Vậy $T$ là tầng $\lceil n/2 \rceil$.
:::

Đây là định lý Sperner năm 1928 [@sperner1928]. Sperner cũng chứng minh rằng các tầng ở giữa là những phản xích cực đại duy nhất. Với $n = 0, 1, \dots, 5$, một chương trình tìm được $1, 2, 1, 2, 1, 2$ phản xích cực đại, và kết quả này phù hợp với điều đó. D7 chứng minh cả hai phát biểu theo một cách khác, bằng các xích gồm các tập con.

::: check chk:dlw-maximum

1. Liệt kê các phản xích cực đại của các ước của $12$, và vẽ chúng theo thứ tự $\preceq$.
2. Tập $\{2, 3, 5, 7\}$ có phải là một phản xích cực đại của các số từ 1 đến 10 không? Nó có phải là một phản xích tối đại không?
3. Với $A = \{6, 7, 8, 9, 10\}$ và $B = \{4, 5, 6, 7, 9\}$ trong các số từ 1 đến 10, tính $\operatorname{Max}(A \cup B)$ và $\operatorname{Min}(A \cup B)$.
:::
