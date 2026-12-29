---
title: "Bài tập"
source: content/D13-posets-lattices-matroids/05-birkhoff-representation/exercises.md
source_hash: "36dc0ae3"
translator: agent
reviewed_by: ""
---

::: exercise exr:brk-chain-antichain {level=1}
1. Cho $P$ là một xích có $n$ phần tử. Chỉ ra rằng $J(P)$ là một xích có $n + 1$ phần tử.
2. Cho $P$ là một phản xích có $n$ phần tử. Chỉ ra rằng $J(P)$ là dàn Boole $B_n$.
3. Cho $L$ là một dàn phân phối hữu hạn. Dùng @thm:brk-birkhoff để chỉ ra rằng $L$ là một xích khi và chỉ khi $\operatorname{Irr}(L)$ là một xích, và $L$ đẳng cấu với một $B_n$ nào đó khi và chỉ khi $\operatorname{Irr}(L)$ là một phản xích.
:::

::: exercise exr:brk-72 {level=1}
Tìm các phần tử bất khả quy đối với hội của dàn ước $D_{72}$ và vẽ tập sắp thứ tự mà chúng lập thành. Đếm các tập dưới của tập sắp thứ tự đó, và so sánh số đếm với số ước của $72$. Tập dưới nào là $\varphi(12)$?
:::

::: exercise exr:brk-dual {level=1}
Đối ngẫu $P^*$ của một tập sắp thứ tự $P$ có cùng các phần tử, với $x \le y$ trong $P^*$ khi và chỉ khi $y \le x$ trong $P$. Chỉ ra rằng $D \mapsto P \setminus D$ là một phép đẳng cấu từ $J(P^*)$ tới đối ngẫu $J(P)^*$ của dàn $J(P)$. Suy ra rằng đối ngẫu của một dàn phân phối hữu hạn $L$ đẳng cấu với $J(\operatorname{Irr}(L)^*)$.
:::

::: exercise exr:brk-sum {level=1}
Cho $P$ và $Q$ là các tập sắp thứ tự hữu hạn trên hai tập rời nhau. Hợp rời $P + Q$ của chúng có các phần tử của cả hai, và $x \le y$ trong $P + Q$ khi $x \le y$ trong $P$ hoặc trong $Q$. Chỉ ra rằng $D \mapsto (D \cap P, D \cap Q)$ là một phép đẳng cấu từ $J(P + Q)$ tới tích $J(P) \times J(Q)$. Từ đó suy ra lại rằng $D_n$ đẳng cấu với một tích của các xích, mỗi xích ứng với một số nguyên tố chia hết $n$.
:::

::: exercise exr:brk-new-top {level=1}
Cho $L$ là tích của một xích có $2$ phần tử và một xích có $3$ phần tử, có thêm một phần tử mới nằm trên mọi phần tử khác. Tìm $\operatorname{Irr}(L)$ và tập sắp thứ tự $P$ sao cho $L \cong J(P)$. Kiểm tra rằng $J(P)$ có $7$ phần tử, và kết luận rằng $L$ là dàn phân phối.
:::

::: exercise exr:brk-zeta-boolean {level=1}
Chỉ ra rằng $Z(B_n, m) = m^n$ với $n \ge 0$ theo hai cách: bằng @prop:brk-zeta-order và đa thức thứ tự của một phản xích, và trực tiếp bằng một song ánh giữa các đa xích $X_1 \subseteq \dots \subseteq X_{m-1}$ trong $B_n$ và các ánh xạ từ $\{1, \dots, n\}$ tới $[m]$. Suy ra $\mu(\varnothing, \{1, \dots, n\}) = (-1)^n$ trong $B_n$.
:::

::: exercise exr:brk-count {level=2}
Theo @thm:brk-birkhoff, các dàn phân phối có $n$ phần tử, sai khác một phép đẳng cấu, tương ứng với các tập sắp thứ tự hữu hạn $P$ có $\lvert J(P) \rvert = n$, sai khác một phép đẳng cấu.

1. Chỉ ra rằng $\lvert J(P) \rvert \ge \lvert P \rvert + 1$, nên chỉ có các tập sắp thứ tự có nhiều nhất $n - 1$ phần tử xuất hiện.
2. Tìm mọi tập sắp thứ tự có $\lvert J(P) \rvert = n$ với $n \le 6$, và chỉ ra rằng số dàn phân phối có $1, 2, \dots, 6$ phần tử lần lượt là $1, 1, 1, 2, 3, 5$.
3. Vẽ năm dàn phân phối có $6$ phần tử.
:::

::: exercise exr:brk-meet-irreducible {level=2}
Một phần tử của một dàn là *bất khả quy đối với giao* khi nó bị phủ bởi đúng một phần tử. Cho $P$ là một tập sắp thứ tự hữu hạn, và với $x \in P$, gọi ${\uparrow} x$ là tập các phần tử $y \ge x$.

1. Chỉ ra rằng các phần tử bất khả quy đối với giao của $J(P)$ là các tập $P \setminus {\uparrow} x$ với $x \in P$. Dùng @eq:brk-cover.
2. Chỉ ra rằng $x \mapsto P \setminus {\uparrow} x$ là một phép đẳng cấu từ $P$ tới tập sắp thứ tự gồm các phần tử bất khả quy đối với giao.
3. Suy ra rằng trong mọi dàn phân phối hữu hạn, các phần tử bất khả quy đối với hội và các phần tử bất khả quy đối với giao lập thành hai tập sắp thứ tự đẳng cấu, và số phần tử của hai loại bằng nhau.
:::

::: exercise exr:brk-zeta-chains {level=2}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n \ge 1$ phần tử.

1. Gọi $b_k$ là số xích có độ dài $k$ từ $\varnothing$ tới $P$ trong $J(P)$. Dùng @exr:lnx-strict-chains để chỉ ra rằng $b_k = c_k$, số ánh xạ bảo toàn thứ tự từ $P$ lên $[k]$.
2. Suy ra @thm:lnx-order-polynomial từ @prop:brk-zeta-values và @prop:brk-zeta-order.
3. Cho $Z$ là tập sắp thứ tự zigzag ở @ex:brk-zigzag. Tính $b_1, \dots, b_4$ cho $J(Z)$, và các giá trị $\Omega(Z, m)$ với $m = 0, \dots, 6$. Sau đó tính $\Omega(Z, -1)$ và $\Omega(Z, -2)$. Kiểm tra rằng $\Omega(Z, -1)$ là hàm Möbius $\mu(\varnothing, Z)$ của $J(Z)$, và $\Omega(Z, -2)$ là số ánh xạ $f \colon Z \to [2]$ sao cho $f(x) < f(y)$ mỗi khi $x < y$.
:::

::: exercise exr:brk-dedekind-compute {level=2 compute=true}
1. Dùng `Boolean` và `CountDownSets` của `examples/D13/downsets` để tính $D(n)$ với $n = 0, \dots, 5$.
2. Tìm $D(3) = 20$ bằng tay. Đếm các phản xích của $B_3$ theo số phần tử của chúng, và dùng song ánh của @sec:brk-dedekind giữa các phản xích và các tập dưới.
3. Chương trình chạy mất bao lâu với $n = 5$? Ước lượng thời gian tăng như thế nào theo $D(n)$, và giải thích vì sao phương pháp của chương trình không thể đạt tới $D(9)$.
:::

::: exercise exr:brk-plane {level=2}
Tập $\mathbb{Z}^2$ là một dàn với thứ tự $(a, b) \le (c, d)$ khi $a \le c$ và $b \le d$. Hội và giao của nó lấy giá trị lớn hơn và giá trị nhỏ hơn ở mỗi tọa độ.

1. Cho $L$ là một dàn con hữu hạn khác rỗng của $\mathbb{Z}^2$. Chỉ ra rằng $L$ là dàn phân phối và $w(\operatorname{Irr}(L)) \le 2$. Dùng @thm:brk-dimension.
2. Chỉ ra rằng $B_3$ không đẳng cấu với một dàn con nào của $\mathbb{Z}^2$.
3. Ngược lại, cho $L$ là một dàn phân phối hữu hạn với $w(\operatorname{Irr}(L)) \le 2$. Chỉ ra rằng $L$ đẳng cấu với một dàn con của $\mathbb{Z}^2$.
:::

::: exercise exr:brk-interval {level=2}
Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $D \subseteq E$ là các tập dưới của $P$.

1. Chỉ ra rằng $F \mapsto F \setminus D$ là một phép đẳng cấu từ đoạn $[D, E]$ của $J(P)$ tới $J(E \setminus D)$, trong đó $E \setminus D$ mang thứ tự của $P$.
2. Suy ra rằng mỗi đoạn $[x, y]$ của một dàn phân phối hữu hạn $L$ là một dàn phân phối. Chỉ ra rằng độ dài của nó là số phần tử bất khả quy đối với hội mà $\le y$ và không $\le x$.
3. Chỉ ra rằng $[D, E]$ đẳng cấu với một dàn Boole khi và chỉ khi $E \setminus D$ là một phản xích.
4. Chỉ ra rằng biểu đồ Hasse của $J(P)$ có $\sum_{D} \lvert \operatorname{Min}(P \setminus D) \rvert$ cạnh, với tổng lấy trên mọi tập dưới $D$. Kiểm tra điều này cho $P = 2 + 1$ bằng @fig:brk-down-sets.
:::

::: exercise exr:brk-lean {level=2 lean=true}
Trong Lean, chứng minh rằng xích $0 < 1$ trên `Fin 2` có đúng ba tập dưới. Một tập dưới được viết là một tập hữu hạn `s` sao cho từ `y ∈ s` và `x ≤ y` suy ra `x ∈ s`.

```lean
import Mathlib

example : (Finset.univ.filter (fun s : Finset (Fin 2) =>
    ∀ x y : Fin 2, x ≤ y → y ∈ s → x ∈ s)).card = 3 := by
  sorry
```
:::

::: exercise exr:brk-preorders {level=3}
Một *tiền thứ tự* trên một tập $X$ là một quan hệ $\preccurlyeq$ có tính phản xạ và tính bắc cầu; nó không nhất thiết có tính phản đối xứng. Cho $n \ge 0$, và cho $\mathcal{F}$ là một họ các tập con của $\{1, \dots, n\}$ chứa $\varnothing$ và $\{1, \dots, n\}$, đóng với phép hợp và phép giao.

1. Định nghĩa $i \preccurlyeq j$ khi mỗi tập của $\mathcal{F}$ chứa $j$ cũng chứa $i$. Chỉ ra rằng đây là một tiền thứ tự.
2. Chỉ ra rằng $\mathcal{F}$ là họ các tập $S$ sao cho từ $j \in S$ và $i \preccurlyeq j$ suy ra $i \in S$. Với một tập $S$ có tính chất này, hãy viết $S$ thành một hợp của các giao của các tập thuộc $\mathcal{F}$.
3. Chỉ ra rằng ánh xạ từ các tiền thứ tự tới các họ là một song ánh giữa các tiền thứ tự trên $\{1, \dots, n\}$ và các họ này. Chương trình `examples/D13/downsets` tìm được lần lượt $1, 1, 4, 29, 355$ đối tượng mỗi loại với $n = 0, \dots, 4$. Kiểm tra các giá trị với $n \le 2$ bằng tay.
4. Giải thích phần 2 chứa @thm:brk-birkhoff cho các dàn tập hợp như thế nào, và các lớp gồm các phần tử $i$, $j$ với $i \preccurlyeq j$ và $j \preccurlyeq i$ có nghĩa là gì.
:::

::: exercise exr:brk-box {level=3}
Cho $a, b \ge 1$, và cho $L(a, b)$ là dàn các phân hoạch trong hộp $a \times b$ của @sec:brk-three.

1. Chỉ ra rằng $\lambda \mapsto (b - \lambda_a, b - \lambda_{a-1}, \dots, b - \lambda_1)$ là một phép đẳng cấu từ $L(a, b)$ tới đối ngẫu của nó. Vẽ ánh xạ này trên các biểu đồ.
2. Chỉ ra rằng $L(a, b) \cong L(b, a)$. *Phân hoạch liên hợp* của $\lambda$ có biểu đồ là biểu đồ của $\lambda$ lấy đối xứng qua đường thẳng $i = j$.
3. Dùng @exr:brk-meet-irreducible để tìm các phần tử bất khả quy đối với giao của $L(a, b)$, và vẽ chúng cho $L(2, 3)$.
4. Chỉ ra rằng $L(2, b)$ có $C_b = \frac{1}{b + 1} \binom{2b}{b}$ xích tối đại. Dùng @prop:lnx-catalan.
:::

::: exercise exr:brk-antichains {level=3}
Bài tập này chỉ ra rằng mọi dàn phân phối hữu hạn là một dàn các phản xích cực đại. Cho $P$ là một tập sắp thứ tự hữu hạn có $n$ phần tử. Cho $Q$ là tập sắp thứ tự trên $2n$ phần tử $x^-$ và $x^+$ với $x \in P$, mà các quan hệ duy nhất là $u^- < v^+$ với $u \le v$ trong $P$.

1. Chỉ ra rằng $Q$ là một tập sắp thứ tự và $w(Q) = n$.
2. Chỉ ra rằng mỗi phản xích có $n$ phần tử của $Q$ chứa đúng một trong hai phần tử $x^-$ và $x^+$ với mỗi $x \in P$. Với một tập $S \subseteq P$, cho $A_S$ chứa $x^+$ với $x \in S$ và $x^-$ với $x \notin S$. Chỉ ra rằng $A_S$ là một phản xích khi và chỉ khi $S$ là một tập dưới của $P$.
3. Chỉ ra rằng $A_S \preceq A_T$ khi và chỉ khi $S \subseteq T$. Suy ra $\mathfrak{A}(Q) \cong J(P)$.
4. Dùng @thm:brk-birkhoff để kết luận rằng mọi dàn phân phối hữu hạn đều đẳng cấu với $\mathfrak{A}(Q)$ với một tập sắp thứ tự hữu hạn $Q$ nào đó. Tập $Q$ là gì khi dàn có một phần tử?
:::

::: exercise exr:brk-blair {level=4 source=blair1984}
Bài tập này chỉ ra rằng mọi dàn phân phối hữu hạn là dàn các cặp ghép ổn định của một bài toán nào đó. Tên một bài báo năm 1984 của C. Blair phát biểu kết quả này [@blair1984]. Cách dựng dưới đây là của chúng tôi, và chương trình `examples/D13/downsets` kiểm tra nó cho mọi tập sắp thứ tự có nhiều nhất $5$ phần tử.

Cho $P$ là một tập sắp thứ tự hữu hạn có $k \ge 1$ phần tử. Với mỗi $x \in P$, lấy hai người đề nghị $a_x$, $b_x$ và hai người nhận $c_x$, $d_x$. Các danh sách, người tốt nhất đứng đầu, như sau. “Những người còn lại” nghĩa là mọi người khác của phía bên kia. Khi một dòng nêu tên nhiều người cùng lúc, hãy xếp họ theo một thứ tự cố định bất kỳ:

- $a_x$: $c_x$, rồi các $c_y$ với $y < x$, rồi $d_x$, rồi những người còn lại;
- $b_x$: $d_x$, $c_x$, rồi những người còn lại;
- $c_x$: $b_x$, rồi các $a_z$ với $z > x$, rồi $a_x$, rồi những người còn lại;
- $d_x$: $a_x$, $b_x$, rồi những người còn lại.

1. Chỉ ra rằng $M_P = \{a_x c_x, b_x d_x : x \in P\}$ và $M_R = \{a_x d_x, b_x c_x : x \in P\}$ là ổn định. Chỉ ra rằng, theo thứ tự của những người đề nghị, $M_P$ là cặp ghép ổn định lớn nhất và $M_R$ là cặp ghép ổn định nhỏ nhất.
2. Cho $M$ là ổn định. Dùng phần 1 và nhận xét sau @prop:brk-stable để chỉ ra rằng $M(b_x) \in \{c_x, d_x\}$, $M(d_x) \in \{a_x, b_x\}$, và $M(a_x)$ là $c_x$, $d_x$ hoặc một $c_y$ nào đó với $y < x$.
3. Chỉ ra rằng với mỗi $x$, $M$ ghép $\{a_x, b_x\}$ với $\{c_x, d_x\}$. (Gợi ý: nếu $M(a_x) = c_y$ với $y < x$, hãy chỉ ra rằng $M(a_y) = c_{y'}$ với một $y' < y$ nào đó, và lặp lại.)
4. Ta nói $x$ ở trạng thái $1$ trong $M$ khi $M(a_x) = d_x$ và $M(b_x) = c_x$. Gọi $S$ là tập các $x$ ở trạng thái $1$. Tìm mọi cặp chặn của một cặp ghép có dạng như ở phần 3. Chỉ ra rằng $M$ ổn định khi và chỉ khi $S$ là một tập dưới của $P$.
5. Chỉ ra rằng $M \le M'$ theo thứ tự của những người đề nghị khi và chỉ khi $S' \subseteq S$. Suy ra rằng các cặp ghép ổn định lập thành một dàn đẳng cấu với $J(P)^*$.
6. Dùng @exr:brk-dual và @thm:brk-birkhoff để chỉ ra rằng mọi dàn phân phối hữu hạn $L$ là dàn các cặp ghép ổn định của một bài toán. Bạn cần bao nhiêu người đề nghị? Xét riêng trường hợp $\lvert L \rvert = 1$.
:::

## Cùng trao đổi

- Kể cho một người bạn nghe các ước của $360$ trở thành các tập dưới của ba xích như thế nào. Ước nào đi cùng tập dưới chứa $2$, $3$ và $5$?
- @thm:brk-birkhoff biến một dàn thành một tập sắp thứ tự nhỏ hơn. Với những câu hỏi nào về một dàn thì tập sắp thứ tự là nơi làm việc tốt hơn, và với những câu hỏi nào thì dàn tốt hơn? Dùng số chiều, số phần tử và các xích tối đại làm ví dụ.
- Các cặp ghép ổn định, các phản xích cực đại và các phân hoạch trong một hộp đến từ ba chủ đề khác nhau. Chúng có điểm chung nào khiến chúng là các dàn phân phối?
- *Dạy lại cho người khác.* Giải thích chứng minh của @thm:brk-birkhoff trên bảng đen với dàn ở @fig:brk-irreducible. Trước hết đánh dấu các phần tử bất khả quy đối với hội, sau đó viết $\varphi(x)$ cho mỗi phần tử, và để người nghe kiểm tra rằng $\varphi$ biến hội thành hợp.
- Dự án: Viết một chương trình liệt kê các dàn phân phối có nhiều nhất $12$ phần tử qua các tập sắp thứ tự của @exr:brk-count. Đếm chúng. Với nhiều nhất $7$ phần tử, so sánh các số đếm của bạn với các số đếm mọi dàn ở @exr:dml-count.
