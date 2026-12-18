---
title: Phân tích nghịch lý
source: content/N6-measure/01-riemann-not-enough/06-riem-paradoxes.md
source_hash: "c4d3ba09"
translator: agent
reviewed_by: ""
---

Tập Vitali phá vỡ tính cộng tính đếm được. Trong không gian ba chiều, ngay cả tính cộng tính hữu hạn cũng bị phá vỡ: một quả cầu có thể được cắt thành hữu hạn mảnh rồi dời cứng các mảnh đó thành hai quả cầu cùng kích thước. Trước hết ta xem cơ chế này trên một cây các từ, nơi nó có thể vẽ ra được.

## Các từ trên hai chữ cái

Một từ rút gọn trên các chữ cái $a$, $b$, $a^{-1}$, $b^{-1}$ là một chuỗi hữu hạn trong đó không có chữ cái nào đứng cạnh nghịch đảo của nó, chẳng hạn $a b^{-1} a a$; từ rỗng là $e$. Ta nhân các từ bằng cách viết chúng nối tiếp nhau rồi giản ước, như $(a b) \cdot (b^{-1} a) = a a$. Điều này cho nhóm tự do $F$ trên $a$ và $b$. @fig:riem-free-group vẽ các từ thành một cây, mỗi từ được nối với các từ dài hơn nó một chữ cái.

::: figure fig:riem-free-group {fig=n6-riem-free-group width=0.95}
Các từ rút gọn có độ dài không quá $4$ vẽ thành một cây: từ $w$, cạnh tới $wa$ đi sang phải, tới $w a^{-1}$ sang trái, tới $wb$ lên trên và tới $w b^{-1}$ xuống dưới. Bên trái: các từ bắt đầu bằng $a$, $a^{-1}$, $b$ và $b^{-1}$ tạo thành bốn mảnh $W(a)$, $W(a^{-1})$, $W(b)$, $W(b^{-1})$ quanh từ rỗng $e$. Bên phải: nhân $W(a^{-1})$ bên trái với $a$ cho $a W(a^{-1})$, gồm mọi từ không bắt đầu bằng $a$; cùng với $W(a)$ nó là cả cây.
:::

Gọi $W(x)$ là tập các từ rút gọn bắt đầu bằng chữ cái $x$. Khi đó $F$ là hợp rời
$$ F = \{e\} \cup W(a) \cup W(a^{-1}) \cup W(b) \cup W(b^{-1}) . $$
Bây giờ nhân mảnh $W(a^{-1})$ bên trái với $a$. Một từ $a^{-1} w$ trở thành $w$, và $w$ là một từ rút gọn bất kỳ không bắt đầu bằng $a$, kể cả $e$. Vậy $a W(a^{-1})$ là tập mọi từ không bắt đầu bằng $a$, và
$$ F = W(a) \cup a W(a^{-1}) = W(b) \cup b W(b^{-1}) , $$ {#eq:riem-free-halves}
đẳng thức thứ hai có được theo cùng cách. Nhóm đã được nhân đôi bằng cách cắt nó thành bốn mảnh và dời hai trong số các mảnh đó.

## Các tập nghịch lý

Cùng một khuôn mẫu có thể xuất hiện trong bất kỳ tập nào mà một nhóm tác động lên. Cho $X$ là một tập và $G$ là một nhóm các song ánh của $X$, tức là một tập các song ánh chứa nghịch đảo của mỗi phần tử của nó và hợp thành của hai phần tử bất kỳ.

::: definition def:riem-paradoxical (Phân tích nghịch lý)
Một tập $E \subseteq X$ có một **phân tích nghịch lý** dưới $G$ nếu có các tập rời nhau $A_1, \dots, A_n, B_1, \dots, B_k \subseteq E$ và các ánh xạ $g_1, \dots, g_n, h_1, \dots, h_k \in G$ với
$$ E = g_1 A_1 \cup \dots \cup g_n A_n = h_1 B_1 \cup \dots \cup h_k B_k . $$
Khi đó tập $E$ được gọi là nghịch lý.
:::

Theo @eq:riem-free-halves, nhóm tự do $F$ là nghịch lý dưới các phép nhân bên trái với chính các phần tử của nó. Một tập nghịch lý không có kích thước hợp lý nào.

::: proposition prop:riem-paradox-no-measure (Tập nghịch lý không có kích thước)
Cho $m$ xác định trên mọi tập con của $X$ với giá trị trong $[0, \infty]$, cộng tính hữu hạn, và bất biến dưới $G$: $m(gA) = m(A)$ với mọi $g \in G$ và $A \subseteq X$. Nếu $E$ là nghịch lý dưới $G$, thì $m(E) = 0$ hoặc $m(E) = \infty$.
:::

::: proof
Tính cộng tính hữu hạn cho tính đơn điệu, như trong @prop:riem-wish-consequences, và $m(C \cup D) \le m(C) + m(D)$ với mọi $C$ và $D$, vì $C \cup D$ là hợp rời của $C$ và $D \setminus C$. Với các tập của @def:riem-paradoxical,
$$ m(E) \ge \sum_{i=1}^{n} m(A_i) + \sum_{j=1}^{k} m(B_j) = \sum_{i=1}^{n} m(g_i A_i) + \sum_{j=1}^{k} m(h_j B_j) \ge m(E) + m(E) . $$
Vậy $m(E) \ge 2 m(E)$, chỉ còn lại $0$ và $\infty$.
:::

## Định lý Banach và Tarski

Năm 1914 Hausdorff tìm ra hai phép quay của không gian hành xử như $a$ và $b$: không có từ rút gọn khác rỗng nào của chúng là phép quay đồng nhất [@hausdorff1914]. [[axiom-of-choice|Tiên đề chọn]] chọn một điểm từ mỗi quỹ đạo của các phép quay trên mặt cầu, mỗi quỹ đạo được cắt như cây đã được cắt, và Banach và Tarski chuyển kết quả sang quả cầu đặc [@banachtarski1924].

::: theorem thm:riem-banach-tarski (Banach-Tarski)
Quả cầu đơn vị đóng của $\mathbb{R}^3$ có một phân tích nghịch lý dưới nhóm các chuyển động cứng, gồm các phép quay và phép tịnh tiến của $\mathbb{R}^3$ và các hợp thành của chúng. Năm mảnh là đủ.
:::

[@tomkowiczwagon2016] cho một chứng minh đầy đủ. Cùng với @prop:riem-paradox-no-measure nó cho:

::: corollary cor:riem-no-volume-on-all-sets (Không có thể tích trên mọi tập con của không gian)
Không có hàm cộng tính hữu hạn nào trên mọi tập con của $\mathbb{R}^3$ bất biến dưới các chuyển động cứng mà gán cho quả cầu đơn vị một kích thước trong $(0, \infty)$.
:::

Trên đường thẳng và trên mặt phẳng những hàm như vậy tồn tại [@banach1923]. Sự khác biệt nằm ở các nhóm: các phép tịnh tiến của đường thẳng giao hoán với nhau còn $ab \ne ba$, nên chúng không chứa bản sao nào của $F$, trong khi các phép quay của không gian thì có, theo định lý Hausdorff.

Vậy trong $\mathbb{R}^3$ ngay cả tính cộng tính hữu hạn cũng không đứng vững trên mọi tập con, và từ Chương 2 trở đi ta chỉ làm việc với các tập đo được.

::: check chk:riem-paradoxes
1. Tính $(a b^{-1} a) \cdot (a^{-1} b a)$ và nghịch đảo của nó.
2. Liệt kê các từ của $b W(b^{-1})$ có độ dài không quá $1$, và giải thích vì sao $b W(b^{-1})$ và $W(b)$ rời nhau.
3. Trong @eq:riem-free-halves, tập nào trong năm tập $\{e\}$, $W(a)$, $W(a^{-1})$, $W(b)$, $W(b^{-1})$ không được dùng? Điều đó có ảnh hưởng gì tới @def:riem-paradoxical không?
:::
