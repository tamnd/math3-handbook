---
title: "Tính tự do tổng quát và các ánh xạ mở"
source: content/G13-schemes/11-flat-morphisms/04-flm-generic.md
source_hash: "3c8a7c94"
translator: agent
reviewed_by: ""
---

## Hầu hết đáy là tốt

Một họ có thể xấu tại những điểm đặc biệt. Định lý tiếp theo nói rằng các điểm xấu nằm trong một tập con đóng thực sự, nếu đáy là nguyên.

::: theorem thm:flm-generic-freeness (Tính tự do tổng quát) {lean="none: Mathlib không có định lý tự do tổng quát"}
Cho $A$ là một miền nguyên Noether, $B$ là một $A$-đại số kiểu hữu hạn và $M$ là một $B$-môđun hữu hạn sinh. Khi đó có một phần tử khác không $a \in A$ sao cho $M_a$ là một $A_a$-môđun tự do.
:::

Tính chất này được gọi là **tính tự do tổng quát**. Một cơ sở có thể vô hạn, và nó có thể rỗng: với $M_a = 0$, môđun là tự do hạng $0$. Với $A = k[t]$ và $M = B = k[t, y]/(ty)$, lấy $a = t$. Khi đó $M_t = k[t, 1/t]$ là tự do hạng $1$.

::: proof
Nếu $M_a$ tự do trên $A_a$ thì $M_{ab}$ tự do trên $A_{ab}$ với mỗi phần tử khác không $b$. Nhờ vậy, ta có thể chuyển sang một tập mở nhỏ hơn một số hữu hạn lần.

*Đưa về một miền nguyên.* Vành $B$ là Noether. Theo @prop:pdec-ass-finite, $M$ có một dây chuyền hữu hạn các môđun con với các thương $B/\mathfrak{q}_i$, trong đó các $\mathfrak{q}_i$ là các iđêan nguyên tố. Cho $a$ là tích của các phần tử thích hợp cho các môđun $B/\mathfrak{q}_i$. Một mở rộng của một môđun tự do bởi một môđun tự do thì chẻ ra, và tổng là tự do. Vậy $M_a$ là tự do. Do đó ta có thể giả sử rằng $M = B$ và $B$ là một miền nguyên.

*Quy nạp.* Nếu $A \to B$ không phải là đơn ánh thì một phần tử khác không $a$ bằng $0$ trong $B$, và $B_a = 0$. Cho $A \subseteq B$, gọi $K$ là trường các thương của $A$, và gọi $e$ là bậc siêu việt của trường các thương của $B$ trên $K$. Ta quy nạp theo $e$. Ta giả sử định lý đúng cho mọi miền nguyên Noether $A'$ và mọi miền nguyên $B' \supseteq A'$ kiểu hữu hạn trên $A'$ với bậc siêu việt nhỏ hơn.

Theo @lem:mph-generic-structure, ta có thể thay $A$ bằng một $A_a$ nào đó và $B$ bằng $B_a$ sao cho $B$ là một đại số hữu hạn trên một vành đa thức $P = A[t_1, \dots, t_n] \subseteq B$. Khi đó $n = e$. Chọn các phần tử $b_1, \dots, b_r \in B$ tạo thành một cơ sở của trường các thương của $B$ trên trường các thương của $P$. Điều này làm được vì mỗi phần tử của trường thứ nhất là thương của một phần tử của $B$ với một phần tử của $P \setminus 0$. Ánh xạ
$$ P^r \to B, \qquad (p_i) \mapsto \sum p_ib_i $$
là đơn ánh. Gọi $Q$ là đối hạt nhân của nó. Đó là một $P$-môđun hữu hạn sinh, và mỗi phần tử của nó bị triệt tiêu bởi một phần tử khác không của $P$. Vậy các thương $P/\mathfrak{p}_j$ của một dây chuyền cho $Q$ có $\mathfrak{p}_j \neq 0$.

Xét một $\mathfrak{p}_j$. Nếu $\mathfrak{p}_j \cap A \neq 0$ thì $(P/\mathfrak{p}_j)_a = 0$ với một phần tử khác không $a \in A$ nào đó. Nếu $\mathfrak{p}_j \cap A = 0$ thì các ảnh của $t_1, \dots, t_e$ trong $P/\mathfrak{p}_j$ thỏa mãn một đa thức khác không trên $K$. Vậy bậc siêu việt của $P/\mathfrak{p}_j$ trên $K$ nhỏ hơn $e$, và giả thiết quy nạp áp dụng được. Với $e = 0$ ta có $P = A$, và chỉ trường hợp thứ nhất xảy ra. Vậy có một phần tử khác không $a$ sao cho mọi $(P/\mathfrak{p}_j)_a$ đều tự do trên $A_a$, và khi đó $Q_a$ là tự do. Dãy $0 \to P_a^r \to B_a \to Q_a \to 0$ chẻ ra, và $P_a^r$ tự do trên $A_a$. Vậy $B_a$ là tự do.
:::

::: corollary cor:flm-generic-flat (Tính phẳng tổng quát) {lean="none: chứng minh cần định lý tự do tổng quát, mà Mathlib không có"}
Cho $S$ là một lược đồ Noether nguyên và $X \to S$ là một cấu xạ kiểu hữu hạn. Khi đó có một tập mở khác rỗng $V \subseteq S$ sao cho $X_V \to V$ là phẳng.
:::

::: proof
Ta có thể lấy $S = \operatorname{Spec} A$. Phủ $X$ bằng hữu hạn tập mở afin $\operatorname{Spec} B_i$, và cho $a$ là tích của các phần tử $a_i \neq 0$ sao cho $(B_i)_{a_i}$ tự do trên $A_{a_i}$. Khi đó $V = D(a)$ thỏa mãn yêu cầu.
:::

Đáy cần phải rút gọn. Với $S = \operatorname{Spec} k[\varepsilon]$ trong đó $\varepsilon^2 = 0$ và với $X = \operatorname{Spec} k$, tập mở khác rỗng duy nhất là $S$, và $k$ không phẳng trên $k[\varepsilon]$. Thật vậy, lấy tích tensor của phép bao hàm $(\varepsilon) \to k[\varepsilon]$ với $k$ cho ánh xạ không $k \to k$.

## Các cấu xạ phẳng là mở

::: theorem thm:flm-open (Các cấu xạ phẳng là mở)
Cho $S$ là một lược đồ Noether địa phương và $f : X \to S$ là một cấu xạ phẳng kiểu hữu hạn địa phương. Khi đó $f(U)$ mở trong $S$ với mỗi tập mở $U \subseteq X$.
:::

::: proof
Tập $U$ là một hợp của các tập mở afin được ánh xạ vào các tập mở afin của $S$, và $f(U)$ là hợp của các ảnh. Thu hẹp của $f$ lên một tập mở là phẳng. Vậy ta có thể giả sử rằng $X = U = \operatorname{Spec} B$ và $S = \operatorname{Spec} A$, trong đó $A$ là Noether và $B$ có kiểu hữu hạn trên $A$.

Theo định lý Chevalley (@thm:mph-chevalley), $f(X)$ là xây dựng được. Vậy phần bù $Z = S \setminus f(X)$ của nó là xây dựng được. Ta khẳng định rằng $Z$ ổn định qua đặc biệt hóa. Cho $\mathfrak{p}_0 \in Z$ và $\mathfrak{p}_1 \supseteq \mathfrak{p}_0$. Giả sử $\mathfrak{p}_1$ là ảnh của một iđêan nguyên tố $\mathfrak{q}_1$ của $B$. Khi đó theo tính đi xuống (@thm:flt-going-down), có một $\mathfrak{q}_0 \subseteq \mathfrak{q}_1$ nằm trên $\mathfrak{p}_0$. Điều này mâu thuẫn với $\mathfrak{p}_0 \in Z$. Vậy $\mathfrak{p}_1 \in Z$. Một tập xây dựng được của một lược đồ Noether mà ổn định qua đặc biệt hóa thì đóng (@exr:mph-specialization). Vậy $f(X)$ là mở.
:::

::: lean thm:flm-open
:::

Giả thiết Noether được dùng hai lần: trong định lý Chevalley và trong bước cuối cùng. Với một đáy bất kỳ, chỉ cần $f$ phẳng và trình bày hữu hạn địa phương [@grothendieck1965, Théorème 2.4.6]. Ta không chứng minh điều này.

::: example ex:flm-open (Mở và không mở)
1. Cho $k = \mathbb{R}$ và cho $f$ là $(x, y) \mapsto xy$. Ở đây bạn có thể thấy định lý cả trong các điểm thực. Đĩa mở bán kính $r$ quanh gốc tọa độ có ảnh mở $\{ t : \lvert t \rvert < r^2/2 \}$ (@fig:flm-open).
2. Bản đồ $(x, u) \mapsto (x, xu)$ của phép nổ không phẳng. Ảnh của $\mathbb{A}^2_k$ gồm gốc tọa độ và các điểm ở ngoài đường thẳng $x = 0$. Nó chứa gốc tọa độ, nhưng không chứa lân cận mở nào của gốc tọa độ.
3. Cấu xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ là phẳng, và ảnh $\{(0)\}$ của nó không mở. Cấu xạ này không có kiểu hữu hạn.
:::

Các hình vẽ thực có thể đánh lừa. Cấu xạ $x \mapsto x^2$ của đường thẳng trên $\mathbb{R}$ là phẳng và mở, nhưng ảnh của các điểm thực là nửa đường thẳng $t \ge 0$. Các điểm với $t < 0$ là ảnh của các điểm có trường thặng dư $\mathbb{C}$.

::: figure fig:flm-open {fig=g13-flm-open width=0.95}
Bên trái: ánh xạ $(x, y) \mapsto xy$ biến một đĩa mở thành cả một khoảng mở. Bên phải: ánh xạ $(x, u) \mapsto (x, xu)$ biến hình vuông mở $\lvert x \rvert, \lvert u \rvert < 1$ thành hai tam giác mở cùng với đỉnh chung của chúng. Ảnh này không mở.
:::

::: check chk:flm-generic
1. Tìm một $a \neq 0$ cho $\mathbb{Z}$-môđun $\mathbb{Z}[x]/(6x^2 - 6x)$ như trong @thm:flm-generic-freeness. Hạng là bao nhiêu?
2. Cho $M = \mathbb{Q}$ trên $A = \mathbb{Z}$. Môđun $M_a$ có tự do với một $a \neq 0$ nào đó không? Giả thiết nào của định lý không được thỏa mãn?
3. Cho một cấu xạ phẳng kiểu hữu hạn địa phương và đồng thời đóng, với $S$ liên thông và Noether địa phương và với $X \neq \varnothing$. Chứng minh rằng nó là toàn ánh.
4. Cấu xạ $\operatorname{Spec}\mathbb{Z}[x]/(x^2 + 1) \to \operatorname{Spec}\mathbb{Z}$ có mở không?
:::
