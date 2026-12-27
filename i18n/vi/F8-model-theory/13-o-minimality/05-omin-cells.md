---
title: "Các ô"
source: content/F8-model-theory/13-o-minimality/05-omin-cells.md
source_hash: "706b92e7"
translator: agent
reviewed_by: ""
---

Các mảnh của đường tròn trong Mục 13.1 nằm trên các điểm và các khoảng của trục thứ nhất, và mỗi mảnh là một đồ thị hoặc nằm giữa hai đồ thị. Ta dựng những mảnh như vậy theo từng tọa độ một. Gọi $M^0$ là một tập có một điểm. Với một hàm $f \colon C \to M$, đặt $\Gamma(f) = \{(x, f(x)) : x \in C\}$ là đồ thị của hàm này.

::: definition def:omin-cell (Ô)
Tập $M^0$ là ô duy nhất trong $M^0$, và số chiều của ô này là $0$. Cho $C \subseteq M^n$ là một ô có số chiều $d$.

1. Nếu $f \colon C \to M$ định nghĩa được và liên tục, thì đồ thị $\Gamma(f) \subseteq M^{n+1}$ là một ô có số chiều $d$.
2. Cho $f$ là một hàm định nghĩa được, liên tục $C \to M$ hoặc hằng $-\infty$, và cho $g$ là một hàm như vậy hoặc hằng $\infty$. Nếu $f(x) < g(x)$ với mọi $x \in C$, thì *dải*
$$ (f, g)_C = \{(x, y) \in M^{n+1} : x \in C, \; f(x) < y < g(x)\} $$
là một ô có số chiều $d + 1$.

Một **ô trong một cấu trúc o-cực tiểu** (cell) là một tập thu được theo cách này.
:::

Các ô trong $M$ là các điểm và các khoảng. Một dải trên một ô mở là mở, vì $f$ và $g$ liên tục. Một đồ thị không chứa hộp nào, và hình chiếu của các tập mở là mở. Vậy bằng quy nạp, một ô trong $M^n$ là mở khi và chỉ khi số chiều của nó là $n$. @fig:omin-cells cho thấy các ô trong mặt phẳng.

::: figure fig:omin-cells {fig=f8-omin-cells width=0.72}
Các ô trong mặt phẳng: một điểm, một đoạn thẳng đứng không kể hai đầu mút, đồ thị của một hàm trên một khoảng, và một dải. Số chiều của chúng lần lượt là $0$, $1$, $1$ và $2$. Hình vẽ bỏ qua các dải kéo dài tới $\infty$ hoặc $-\infty$.
:::

::: definition def:omin-decomposition (Phân tích ô)
Phép phân tích duy nhất của $M^0$ là $\{M^0\}$. Để có một phép phân tích của $M^{n+1}$, lấy một phép phân tích của $M^n$. Với mỗi ô $C$ của phép phân tích này, lấy hữu hạn hàm định nghĩa được, liên tục $f_1 < \dots < f_k$ từ $C$ tới $M$, trong đó $k \geq 0$ phụ thuộc vào $C$. Các đồ thị $\Gamma(f_i)$ và các dải
$$ (-\infty, f_1)_C , \; (f_1, f_2)_C , \; \dots , \; (f_k, \infty)_C $$
với mọi $C$, gộp lại, tạo thành một phép **phân tích ô** của $M^{n+1}$. Với $k = 0$, ô duy nhất trên $C$ là $(-\infty, \infty)_C$. Một phép phân tích *tương thích* với một tập $A$ nếu $A$ là hợp của một số ô của nó.
:::

Trên mỗi ô $C$ có $2k + 1$ ô. Với đường tròn, các số $k$ là $0, 1, 2, 1, 0$, và vì thế có $1 + 3 + 5 + 3 + 1 = 13$ ô. Thứ tự của các tọa độ là quan trọng: một ô của $M^2$ không nhất thiết còn là một ô sau khi đổi chỗ hai tọa độ.

::: theorem thm:omin-cell-decomposition (Phân tích ô)
Cho $\mathfrak{M}$ là o-cực tiểu và $n \geq 0$.

1. ($\mathrm{I}_n$) Với các tập định nghĩa được $A_1, \dots, A_m \subseteq M^n$, có một phép phân tích của $M^n$ tương thích với mỗi $A_i$.
2. ($\mathrm{II}_n$) Với một hàm định nghĩa được $f \colon A \to M$, trong đó $A \subseteq M^n$, có một phép phân tích của $M^n$, tương thích với $A$, sao cho $f$ liên tục trên mỗi ô $C \subseteq A$.
:::

::: lemma lem:omin-finiteness (Tính hữu hạn)
($\mathrm{III}_n$) Cho $\mathfrak{M}$ là o-cực tiểu, và cho $A \subseteq M^{n+1}$ là một tập định nghĩa được sao cho $A_x$ hữu hạn với mỗi $x \in M^n$. Khi đó có $N$ sao cho $\lvert A_x \rvert \leq N$ với mọi $x \in M^n$.
:::

Ba phát biểu này được chứng minh bằng cùng một phép quy nạp theo $n$. Với $n = 0$, cả ba đều hiển nhiên đúng. Phát biểu $\mathrm{I}_1$ là định nghĩa của tính o-cực tiểu, và $\mathrm{II}_1$ là định lý đơn điệu. Với $n \geq 1$, ta chứng minh các điều sau, theo thứ tự này:

- phát biểu $\mathrm{III}_n$ suy ra từ $\mathrm{I}_n$, $\mathrm{II}_n$ và $\mathrm{III}_d$ với mọi $d < n$;
- phát biểu $\mathrm{I}_{n+1}$ suy ra từ $\mathrm{I}_n$, $\mathrm{II}_n$ và $\mathrm{III}_n$;
- phát biểu $\mathrm{II}_{n+1}$ suy ra từ $\mathrm{I}_{n+1}$ và $\mathrm{II}_d$ với mọi $d \leq n$.

Trước hết, ta tập hợp bốn bổ đề.

## Bốn bổ đề

::: lemma lem:omin-open-cell (Các ô và các ô mở)
Cho $C \subseteq M^n$ là một ô có số chiều $d$.

1. Có một phép chiếu $p_C \colon M^n \to M^d$ lên $d$ trong số các tọa độ sao cho $p_C$ là một phép đồng phôi từ $C$ lên một ô mở trong $M^d$.
2. Ô $C$ là liên thông định nghĩa được.
:::

::: proof
1. Bỏ mỗi tọa độ mà tại đó ta đã lấy một đồ thị. Cụ thể, cho $C$ là một ô trên $C'$. Nếu $C = \Gamma(f)$, đặt $p_C(x, y) = p_{C'}(x)$. Ánh xạ ngược trên $p_{C'}(C')$ liên tục vì $f$ liên tục. Nếu $C = (f, g)_{C'}$, đặt $p_C(x, y) = (p_{C'}(x), y)$. Ảnh là dải trên $p_{C'}(C')$ ứng với các hàm $f \circ p_{C'}^{-1}$ và $g \circ p_{C'}^{-1}$.

2. Ta dùng quy nạp theo $n$. Một đồ thị trên $C'$ đồng phôi với $C'$. Cho $C = (f, g)_{C'}$, và cho $U \subseteq C$ là một tập định nghĩa được, vừa mở vừa đóng trong $C$. Các thớ của $C$ là các khoảng, nên mỗi thớ là tập con của $U$ hoặc không gặp $U$ (@prop:omin-supremum). Do đó các hình chiếu của $U$ và của $C \setminus U$ xuống $C'$ rời nhau, và hợp của chúng là $C'$. Hai hình chiếu này mở trong $C'$: nếu $(x, y) \in C$, thì $f(x') < y < g(x')$ với mọi $x' \in C'$ gần $x$. Theo giả thiết quy nạp, một trong hai hình chiếu là rỗng.
:::

::: lemma lem:omin-boxes (Các hộp)

1. Cho $\mathcal{D}$ là một phép phân tích của $M^n$. Mỗi hộp $B \subseteq M^n$ chứa một hộp là tập con của một ô mở của $\mathcal{D}$.
2. Giả sử $\mathrm{I}_n$ đúng. Nếu một hộp là tập con của $A_1 \cup \dots \cup A_m$ với các tập định nghĩa được $A_i$, thì một trong các $A_i$ chứa một hộp.
:::

::: proof
1. Ta dùng quy nạp theo $n$. Cho $B = B' \times J$. Hộp $B'$ chứa một hộp $B''$ là tập con của một ô mở $C$ của phép phân tích của $M^{n-1}$. Gọi $f_1 < \dots < f_k$ là các hàm trên $C$. Lấy $x \in B''$ và một khoảng $(u, v) \subseteq J$ mà bao đóng của nó không chứa $f_i(x)$ nào. Do tính liên tục, không $f_i$ nào nhận giá trị trong $(u, v)$ trên một hộp nhỏ hơn nào đó quanh $x$. Tích của hộp này với $(u, v)$ là tập con của một dải.

2. Lấy một phép phân tích tương thích với mọi $A_i$. Theo phần 1, hộp đã cho chứa một hộp là tập con của một ô, và ô này là tập con của một $A_i$ nào đó.
:::

::: lemma lem:omin-joint (Tính liên tục đồng thời)
Cho $B \subseteq M^n$ là một hộp, $J$ là một khoảng và $f \colon B \times J \to M$. Giả sử $x \mapsto f(x, t)$ liên tục với mỗi $t \in J$, và $t \mapsto f(x, t)$ liên tục và là hằng hoặc đơn điệu ngặt với mỗi $x \in B$. Khi đó $f$ liên tục.
:::

::: proof
Cho $u < f(x_0, t_0) < v$. Có $t_1 < t_0 < t_2$ trong $J$ sao cho $f(x_0, t_1)$ và $f(x_0, t_2)$ thuộc $(u, v)$. Với mọi $x$ trong một hộp $V$ quanh $x_0$, các giá trị $f(x, t_1)$ và $f(x, t_2)$ thuộc $(u, v)$. Với $t_1 < t < t_2$, giá trị $f(x, t)$ nằm giữa hai giá trị này hoặc bằng một trong hai. Vậy $f$ đưa $V \times (t_1, t_2)$ vào $(u, v)$.
:::

Cho $A \subseteq M^{n+1}$ là một tập định nghĩa được có các thớ $A_x$ hữu hạn. Gọi một cặp $(x, r) \in M^n \times M_\infty$ là *chuẩn* nếu có một hộp $V$ quanh $x$ và một khoảng $J$ quanh $r$ sao cho $A \cap (V \times J)$ là rỗng hoặc là đồ thị của một hàm liên tục trên $V$. Với $r = \infty$, một khoảng quanh $r$ là một tập $(c, \infty) \cup \{\infty\}$, và với $r = -\infty$ cũng tương tự. Gọi $x \in M^n$ là *tốt* nếu $(x, r)$ là chuẩn với mọi $r \in M_\infty$. Tập các điểm tốt là định nghĩa được, vì có thể nói tất cả những điều này với các lượng từ chạy trên $M$. Nếu $(x, r)$ là chuẩn với khoảng $J$, thì $(x, r')$ là chuẩn với mỗi $r' \in J$.

::: lemma lem:omin-fiber-count (Một tham số)
Cho $I$ là một khoảng, và cho $A \subseteq I \times M$ là một tập định nghĩa được có các thớ hữu hạn.

1. Mọi $t \in I$, trừ hữu hạn điểm, đều tốt.
2. Nếu mọi $t \in I$ đều tốt, thì có $k \geq 0$ và các hàm định nghĩa được, liên tục $f_1 < \dots < f_k$ trên $I$ sao cho $A$ là hợp của các đồ thị của chúng.
:::

::: proof
1. Nếu không, thì có một khoảng không chứa $t$ tốt nào, và ta thay $I$ bằng khoảng này. Gọi $\beta(t)$ là phần tử nhỏ nhất $r \in M_\infty$ sao cho $(t, r)$ không chuẩn. Phần tử này tồn tại, vì tập các $r$ như vậy đóng trong $M_\infty$, định nghĩa được và khác rỗng. Gọi $\beta_-(t)$ là phần tử lớn nhất của $A_t$ ở dưới $\beta(t)$, và $\beta_+(t)$ là phần tử nhỏ nhất của $A_t$ ở trên $\beta(t)$, nếu có các phần tử như vậy. Theo @lem:omin-germs và @thm:omin-monotonicity, ta có thể thu nhỏ $I$ sao cho điều sau đây đúng. Mỗi hàm trong $\beta, \beta_-, \beta_+$ là một hàm liên tục $I \to M$, hoặc có một giá trị không đổi $\pm\infty$, hoặc không xác định tại điểm nào của $I$. Hơn nữa, $\beta(t) \in A_t$ với mọi $t \in I$ hoặc không với $t$ nào.

Cố định $t_0 \in I$. Chọn một khoảng $J$ quanh $\beta(t_0)$ sao cho $\beta_-(t_0)$ và $\beta_+(t_0)$ ở ngoài $J$ và không là đầu mút của $J$. Do tính liên tục, có một khoảng $V$ quanh $t_0$ sao cho với $t \in V$, ta có $\beta(t) \in J$, còn $\beta_-(t)$ và $\beta_+(t)$ không thuộc $J$. Vậy $A \cap (V \times J)$ là rỗng hoặc là đồ thị của $\beta$ trên $V$, và $(t_0, \beta(t_0))$ là chuẩn. Đây là một mâu thuẫn.

2. Cho $t_0 \in I$ và $A_{t_0} = \{r_1 < \dots < r_k\}$. Các cặp $(t_0, r_i)$ là chuẩn. Do tính liên tục, ta có thể lấy các khoảng rời nhau $J_i$ và cùng một khoảng $V$ quanh $t_0$ cho mọi $i$. Vậy trên $V$ có các hàm liên tục $h_1 < \dots < h_k$ có đồ thị là tập con của $A$ và thỏa mãn $h_i(t_0) = r_i$. Ta khẳng định rằng $\lvert A_t \rvert = k$ với mọi $t$ gần $t_0$.

Giả sử điều này sai, chẳng hạn ở bên phải. Theo @lem:omin-germs, ta có $\lvert A_t \rvert \geq k + 1$ trên một khoảng $(t_0, q)$ nào đó. Gọi $g_1(t) < \dots < g_{k+1}(t)$ là $k + 1$ phần tử đầu tiên của $A_t$. Theo @cor:omin-limits, mỗi $g_j(t)$ có một giới hạn $s_j \in M_\infty$ khi $t \to t_0$. Cặp $(t_0, s_j)$ là chuẩn, và mỗi $V' \times J'$ quanh cặp này chứa các điểm của $A$. Vậy ở gần cặp này, $A$ là đồ thị của một hàm liên tục $h$, và $g_j(t) = h(t)$ với $t$ gần $t_0$. Do đó $s_j = h(t_0) \in A_{t_0}$. Với $k = 0$, đây đã là một mâu thuẫn. Với $k \geq 1$, tập $A_{t_0}$ có $k$ phần tử, nên có hai giới hạn kề nhau bằng nhau, $s_j = s_{j+1}$. Khi đó $g_j(t) = h(t) = g_{j+1}(t)$ ở gần $t_0$, mâu thuẫn.

Vậy số $\lvert A_t \rvert$ không đổi ở gần mỗi điểm, và vì $I$ là liên thông định nghĩa được, số này là một hằng số $k$. Gọi $f_i(t)$ là phần tử thứ $i$ của $A_t$. Ở gần $t_0$, ta có $f_i = h_i$, nên $f_i$ liên tục.
:::

## Phép quy nạp

::: proof (Chứng minh của @lem:omin-finiteness cho $n$, từ $\mathrm{I}_n$, $\mathrm{II}_n$ và $\mathrm{III}_d$ với $d < n$)
Gọi $G \subseteq M^n$ là tập định nghĩa được gồm các điểm tốt.

*Bước 1: mỗi hộp $B \subseteq M^n$ chứa một hộp là tập con của $G$.* Viết $B = B' \times I$ với $B' \subseteq M^{n-1}$. Với $p \in B'$, đặt $A_p = \{(t, r) \in I \times M : (p, t, r) \in A\}$. Gọi $T$ là tập tất cả các $(p, t) \in B$ sao cho $t$ không tốt đối với $A_p$. Theo phần 1 của @lem:omin-fiber-count, mỗi thớ $T_p$ hữu hạn, nên $T$ không chứa hộp nào. Theo @lem:omin-boxes, tập $B \setminus T$ chứa một hộp, và ta thay $B$ bằng hộp này. Bây giờ, theo phần 2, số $\lvert A_{(p, t)} \rvert$ không phụ thuộc vào $t \in I$. Cố định một $t_0 \in I$. Theo $\mathrm{III}_{n-1}$, các số $\lvert A_{(p, t_0)} \rvert$ với $p \in B'$ có một cận chung.

Vậy $B$ là hợp của hữu hạn tập định nghĩa được mà trên mỗi tập ấy, $\lvert A_x \rvert$ không đổi. Theo @lem:omin-boxes, ta có thể thu nhỏ $B$ sao cho $\lvert A_x \rvert = k$ với mọi $x \in B$. Gọi $f_i(x)$ là phần tử thứ $i$ của $A_x$. Theo $\mathrm{II}_n$ và @lem:omin-boxes, có một hộp nhỏ hơn mà trên đó $f_1, \dots, f_k$ liên tục. Trên hộp này, $A$ là hợp của các đồ thị của $f_1 < \dots < f_k$, nên mọi điểm của hộp đều tốt.

*Bước 2: số $\lvert A_x \rvert$ không đổi trên mỗi ô mở $C \subseteq G$.* Cho $W \subseteq C$ là một hộp. Cho một tọa độ của $x$ thay đổi trong $W$, và cố định các tọa độ còn lại. Mọi điểm vẫn tốt đối với tập đã hạn chế. Vậy $\lvert A_x \rvert$ không thay đổi, theo phần 2 của @lem:omin-fiber-count. Ta đi được từ một điểm của $W$ đến một điểm khác bằng $n$ lần thay đổi như vậy. Do đó $\lvert A_x \rvert$ không đổi trên $W$. Với mỗi $k$, tập tất cả các $x \in C$ thỏa mãn $\lvert A_x \rvert = k$ là định nghĩa được, và tập này vừa mở vừa đóng trong $C$. Vì $C$ là liên thông định nghĩa được, một trong các tập này là $C$.

*Bước 3.* Lấy một phép phân tích của $M^n$ tương thích với $G$. Một ô mở $C$ của phép phân tích này chứa một hộp, nên theo Bước 1, ô này gặp $G$ và là tập con của $G$. Theo Bước 2, số phần tử của $A_x$ không đổi trên $C$. Nếu $C$ có số chiều $d < n$, ta dùng ánh xạ $p_C$. Tập tất cả các $(p_C(x), r)$ với $x \in C$ và $r \in A_x$ là một tập con định nghĩa được của $M^{d+1}$ có các thớ hữu hạn. Theo $\mathrm{III}_d$, có một cận. Hữu hạn ô thì có một cận chung.
:::

::: proof (Chứng minh của $\mathrm{I}_{n+1}$ từ $\mathrm{I}_n$, $\mathrm{II}_n$ và $\mathrm{III}_n$)
Cho $A_1, \dots, A_m \subseteq M^{n+1}$ là các tập định nghĩa được. Gọi $Y$ là tập tất cả các $(x, r)$ sao cho, với một $i$ nào đó, mỗi khoảng quanh $r$ gặp cả $(A_i)_x$ lẫn phần bù của tập này. Do tính o-cực tiểu, mỗi thớ $Y_x$ hữu hạn, nên $\lvert Y_x \rvert \leq N$ với một $N$ nào đó. Gọi $E_k$ là tập tất cả các $x$ thỏa mãn $\lvert Y_x \rvert = k$, và gọi $f_{k,1} < \dots < f_{k,k}$ là các hàm trên $E_k$ liệt kê $Y_x$. Các điểm của $Y_x$ cắt $M$ thành $k + 1$ khoảng. Mỗi khoảng này là tập con của $(A_i)_x$ hoặc không gặp tập ấy, vì khoảng là liên thông định nghĩa được.

Vậy với $x \in E_k$, có hữu hạn trường hợp: với mỗi $i$, những điểm nào trong các điểm $f_{k,j}(x)$ thuộc $(A_i)_x$, và những khoảng nào trong các khoảng này là tập con của $(A_i)_x$. Ta cắt $E_k$ thành các tập định nghĩa được theo các trường hợp này. Theo $\mathrm{II}_n$, với mỗi $f_{k,j}$, có một phép phân tích của $M^n$ mà trên các ô của nó, hàm này liên tục. Theo $\mathrm{I}_n$, có một phép phân tích chung của $M^n$ tương thích với mọi ô của các phép phân tích này và với mọi trường hợp. Trên mỗi ô $C$ của phép phân tích chung, lấy các hàm $f_{k,1}, \dots, f_{k,k}$ ứng với $C$. Các đồ thị và các dải trên mọi $C$ tạo thành một phép phân tích của $M^{n+1}$ tương thích với mỗi $A_i$.
:::

::: proof (Chứng minh của $\mathrm{II}_{n+1}$ từ $\mathrm{I}_{n+1}$ và $\mathrm{II}_d$ với $d \leq n$)
Cho $f \colon A \to M$ là một hàm định nghĩa được, trong đó $A \subseteq M^{n+1}$. Chỉ cần viết $A$ thành một hợp hữu hạn của các tập định nghĩa được mà trên mỗi tập ấy, $f$ liên tục, vì khi đó $\mathrm{I}_{n+1}$ cho ta một phép phân tích tương thích với các tập này. Ta có thể xét lần lượt từng ô của một phép phân tích tương thích với $A$. Trên một ô $C$ có số chiều $d \leq n$, ta dùng $\mathrm{II}_d$ cho hàm $f \circ p_C^{-1}$ trên ô mở $p_C(C) \subseteq M^d$. Vậy chỉ còn phải xét một ô mở $C \subseteq A$.

Gọi $A^*$ là tập định nghĩa được gồm các điểm của $C$ mà tại đó $f$ liên tục. Ta khẳng định rằng mỗi hộp $B \subseteq C$ gặp $A^*$. Viết $B = B' \times I$. Với $p \in B'$, mọi $t \in I$, trừ hữu hạn điểm, đều tốt đối với hàm $f(p, \cdot)$ theo nghĩa của chứng minh của @thm:omin-monotonicity. Vậy tập các $(p, t) \in B$ mà điều này không đúng không chứa hộp nào. Theo @lem:omin-boxes, ta có thể thu nhỏ $B$ sao cho với mỗi $p \in B'$, hàm $f(p, \cdot)$ liên tục trên $I$ và là hằng hoặc đơn điệu ngặt.

Gọi $S$ là tập tất cả các $(p, t) \in B$ sao cho $f(\cdot, t)$ không liên tục tại $p$. Theo $\mathrm{II}_n$ và @lem:omin-boxes, với $t$ cố định, mỗi hộp trong $B'$ chứa một hộp mà trên đó $f(\cdot, t)$ liên tục. Vậy $S$ không chứa hộp nào. Ta lại thu nhỏ $B$ và được $S \cap B = \emptyset$. Theo @lem:omin-joint, hàm $f$ liên tục trên $B$. Điều này chứng minh khẳng định.

Lấy một phép phân tích tương thích với $C$ và $A^*$. Mỗi ô mở của phép phân tích này trong $C$ chứa một hộp, nên ô ấy gặp $A^*$ và là tập con của $A^*$, và $f$ liên tục trên đó. Các ô khác có số chiều $\leq n$ và đã được xét ở trên.
:::

Phép quy nạp đã hoàn thành, và cùng với nó là @thm:omin-cell-decomposition và @lem:omin-finiteness.

::: check chk:omin-cells

1. Viết miền trong của tam giác có các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ thành một dải trên một khoảng.
2. Một phép phân tích của $M^2$ tương thích với một điểm $(a, b)$ cho trước có bao nhiêu ô, nếu số ô là ít nhất có thể?
3. Chứng minh của $\mathrm{I}_{n+1}$ dùng bổ đề về tính hữu hạn ở chỗ nào? Nếu không có bổ đề này, điều gì có thể hỏng?
:::
