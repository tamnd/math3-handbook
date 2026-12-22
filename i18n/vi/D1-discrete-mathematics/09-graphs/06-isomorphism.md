---
title: Đẳng cấu
source: content/D1-discrete-mathematics/09-graphs/06-isomorphism.md
source_hash: "329a55d9"
translator: agent
reviewed_by: ""
---

Một đồ thị là một tập đỉnh và một tập các cặp đỉnh, và tên của các đỉnh chỉ là tên gọi. Mạng đường sá không đổi khi ta đánh số các thị trấn theo một thứ tự khác. Mục này cho biết khi nào hai đồ thị là một, chỉ khác nhau ở tên gọi, và cách chứng tỏ hai đồ thị không phải là một.

## Cùng một đồ thị, tên gọi khác

@fig:isomorphic-pair vẽ một đồ thị hai lần. Bên trái là $K_{3,3}$, với các nhãn lẻ ở một hàng và các nhãn chẵn ở hàng kia. Bên phải, sáu đỉnh đó nằm quanh một hình lục giác. Các cạnh là sáu cạnh của lục giác và ba đường chéo dài, và đó lại chính là chín cặp gồm một nhãn lẻ và một nhãn chẵn. Vậy hai hình vẽ có cùng tập đỉnh và cùng tập cạnh: chúng là một đồ thị.

::: figure fig:isomorphic-pair {fig=d1-isomorphic-pair width=0.85}
Hai cách vẽ $K_{3,3}$. Trái: hai phía $\{1, 3, 5\}$ và $\{2, 4, 6\}$ trên hai hàng. Phải: các đỉnh nằm quanh một hình lục giác, với sáu cạnh của lục giác và ba đường chéo dài $14$, $25$, $36$. Mỗi cạnh nối một nhãn lẻ với một nhãn chẵn.
:::

Bây giờ ta đổi tên các đỉnh của lục giác thành $a, b, c, d, e, f$ theo thứ tự. Đồ thị mới $H$ có các đỉnh khác, nên nó không bằng $K_{3,3}$, nhưng ánh xạ $1 \mapsto a$, $2 \mapsto b$, ..., $6 \mapsto f$ chuyển các cạnh của đồ thị này thành các cạnh của đồ thị kia. Đó là ý tưởng của định nghĩa sau.

::: definition def:graph-isomorphism (Đẳng cấu)
Cho $G$ và $H$ là các đồ thị. Một **đẳng cấu đồ thị** từ $G$ đến $H$ là một song ánh $f\colon V(G) \to V(H)$ sao cho với mọi đỉnh $u, v$ của $G$,
$$ uv \in E(G) \iff f(u) f(v) \in E(H) . $$
Khi có một đẳng cấu từ $G$ đến $H$, hai đồ thị đó là **đẳng cấu**, và ta viết $G \cong H$.
:::

::: lean def:graph-isomorphism
:::

Điều kiện này có hai chiều. Một cạnh biến thành một cạnh, và một cặp không là cạnh biến thành một cặp không là cạnh. Vì $f$ là một song ánh, $f$ cho một song ánh từ $E(G)$ đến $E(H)$, nên hai đồ thị đẳng cấu có cùng số cạnh.

::: proposition prop:graph-isomorphism-equivalence (Đẳng cấu là một quan hệ tương đương)
Với mọi đồ thị $G$, $H$, $K$: $G \cong G$; nếu $G \cong H$ thì $H \cong G$; và nếu $G \cong H$ và $H \cong K$ thì $G \cong K$.
:::

::: proof
Ánh xạ đồng nhất của $V(G)$ là một đẳng cấu từ $G$ đến $G$. Nếu $f$ là một đẳng cấu từ $G$ đến $H$, thì ánh xạ ngược $f^{-1}$ của nó là một song ánh, và với $x = f(u)$ và $y = f(v)$, điều kiện trở thành $f^{-1}(x) f^{-1}(y) \in E(G) \iff xy \in E(H)$. Vậy $f^{-1}$ là một đẳng cấu từ $H$ đến $G$. Nếu $f\colon G \to H$ và $g\colon H \to K$ là các đẳng cấu, thì $g \circ f$ là một song ánh và $uv \in E(G) \iff f(u)f(v) \in E(H) \iff g(f(u)) g(f(v)) \in E(K)$.
:::

::: lean prop:graph-isomorphism-equivalence
:::

Vậy các đồ thị được chia thành các [lớp đẳng cấu]{.idx}. Khi ta nói “đồ thị Petersen” hay “chu trình $C_5$” như thể chỉ có một, ta muốn nói đến một lớp: đồ thị nào trong lớp đó cũng được. Các lớp này là các [đồ thị không nhãn]{.idx}, còn các đồ thị trên một tập $V$ cố định là các [đồ thị có nhãn]{.idx}.

::: example ex:graph-c5-self-complementary ($C_5$ đẳng cấu với đồ thị bù của nó)
Cho $G = C_5$ với các cạnh $12$, $23$, $34$, $45$, $51$. Đồ thị bù của nó có năm cặp còn lại, $13$, $35$, $52$, $24$, $41$, và chúng tạo thành chu trình $1, 3, 5, 2, 4$. Ánh xạ $f$ với $f(1) = 1$, $f(2) = 3$, $f(3) = 5$, $f(4) = 2$, $f(5) = 4$ biến $12 \mapsto 13$, $23 \mapsto 35$, $34 \mapsto 52$, $45 \mapsto 24$ và $51 \mapsto 41$. Đây là năm cạnh của $\overline{G}$. Song ánh này biến 5 cạnh thành 5 cạnh, nên nó cũng biến 5 cặp không là cạnh thành 5 cặp không là cạnh. Vậy $f$ là một đẳng cấu và $C_5 \cong \overline{C_5}$.
:::

## Bất biến

Để chứng tỏ hai đồ thị đẳng cấu, ta đưa ra một đẳng cấu và kiểm tra các cạnh. Để chứng tỏ chúng không đẳng cấu, ta không thể thử bằng tay cả $n!$ song ánh. Ta tìm một tính chất mà một đồ thị có còn đồ thị kia không có.

::: definition def:graph-invariant (Bất biến)
Một **bất biến đồ thị** là một tính chất hay một con số như nhau đối với hai đồ thị đẳng cấu bất kỳ.
:::

::: lean def:graph-invariant
:::

::: proposition prop:isomorphism-invariants (Một số bất biến)
Nếu $G \cong H$, thì $G$ và $H$ có cùng số đỉnh, cùng số cạnh, cùng dãy bậc và cùng số tam giác, và $\overline{G} \cong \overline{H}$.
:::

::: proof
Cho $f$ là một đẳng cấu từ $G$ đến $H$. Nó là một song ánh trên các đỉnh, và ta đã thấy nó cho một song ánh trên các cạnh. Với một đỉnh $v$, ánh xạ $f$ biến các đỉnh kề của $v$ thành các đỉnh kề của $f(v)$, và mỗi đỉnh kề của $f(v)$ đều có dạng $f(u)$ với $u$ là một đỉnh kề của $v$. Vậy $f$ biến $N(v)$ thành $N(f(v))$ và $\deg_H f(v) = \deg_G v$. Do đó danh sách bậc của $H$ là danh sách bậc của $G$ theo một thứ tự khác, và hai danh sách đã sắp xếp trùng nhau. Một tam giác $\{u, v, w\}$ của $G$ có cả ba cặp thuộc $E(G)$, nên $\{f(u), f(v), f(w)\}$ là một tam giác của $H$. Cũng lập luận đó với $f^{-1}$ biến các tam giác của $H$ trở lại, nên hai số tam giác bằng nhau. Cuối cùng, $f$ biến cặp không là cạnh thành cặp không là cạnh theo cả hai chiều, và đó chính là điều kiện của một đẳng cấu từ $\overline{G}$ đến $\overline{H}$.
:::

::: lean prop:isomorphism-invariants
:::

Mỗi bất biến chỉ có thể phân biệt các đồ thị. Hai đồ thị có thể trùng nhau ở mọi bất biến của @prop:isomorphism-invariants mà vẫn không đẳng cấu, nhưng khi chúng khác nhau ở một bất biến, chúng không đẳng cấu. @fig:non-isomorphic vẽ hai đồ thị có 6 đỉnh, 9 cạnh và dãy bậc $(3, 3, 3, 3, 3, 3)$. Lăng trụ có hai tam giác. Đồ thị $K_{3,3}$ không có tam giác nào, vì nó là đồ thị hai phía và một tam giác sẽ cần hai đỉnh của nó nằm cùng một phía. Vậy chúng không đẳng cấu.

::: figure fig:non-isomorphic {fig=d1-non-isomorphic width=0.85}
Hai đồ thị bậc ba trên sáu đỉnh. Trái: $K_{3,3}$, không có tam giác nào. Phải: lăng trụ, với hai tam giác được tô màu nối với nhau bởi ba cạnh. Hai dãy bậc trùng nhau, nhưng số tam giác thì không.
:::

Các chương sau bổ sung thêm bất biến, như số thành phần liên thông (Chương 10) và sắc số (Chương 13). Mỗi bất biến cho thêm một phép thử.

::: pitfall pit:graph-same-degrees (Dãy bậc bằng nhau là chưa đủ)
“Cả hai đồ thị có dãy bậc $(3, 3, 3, 3, 3, 3)$, nên chúng đẳng cấu” là sai, như @fig:non-isomorphic cho thấy. Các bất biến bằng nhau là một điều kiện cần. Để chứng minh hai đồ thị đẳng cấu, hãy đưa ra song ánh và kiểm tra mọi cạnh.
:::

## Có bao nhiêu đồ thị?

::: proposition prop:graph-count-labelled (Đồ thị có nhãn)
Số đồ thị trên một tập cố định gồm $n$ đỉnh là $2^{\binom{n}{2}}$.
:::

::: proof
Một đồ thị trên $V$ là một cách chọn tập cạnh, và tập cạnh là một tập con bất kỳ của $\binom{n}{2}$ cặp đỉnh của $V$. Một tập có $\binom{n}{2}$ phần tử có $2^{\binom{n}{2}}$ tập con.
:::

::: lean prop:graph-count-labelled
:::

Với $n = 3$, công thức cho 8 đồ thị có nhãn, nhưng chỉ có 4 đồ thị nếu không kể đến đẳng cấu, mỗi đồ thị ứng với một số cạnh. Một lớp đẳng cấu chứa nhiều nhất $n!$ đồ thị có nhãn trên $V$, mỗi đồ thị ứng với một song ánh từ $V$ lên chính nó, và thường là ít hơn. Vậy số đồ thị không nhãn trên $n$ đỉnh ít nhất là
$$ \frac{2^{\binom{n}{2}}}{n!} . $$ {#eq:graph-unlabelled-bound}
Với $n = 1, 2, 3, 4$, các số đó là $1, 2, 4, 11$, và @exr:graph-unlabelled-four vẽ 11 đồ thị đó. Cận này yếu khi $n$ nhỏ, nhưng khi $n$ lớn, hầu hết các lớp có đủ $n!$ phần tử, nên cận này cho đúng độ lớn của số đồ thị.

Chưa ai biết một thuật toán quyết định được trong thời gian đa thức theo $n$ hai đồ thị trên $n$ đỉnh có đẳng cấu hay không. Năm 2016, Babai chứng minh rằng thời gian $\exp\big((\log n)^c\big)$ với một hằng số $c$ là đủ [@babai2016].

::: check chk:graph-isomorphism
1. Đồ thị đường đi $P_4$ và đồ thị hình sao $K_{1,3}$ có đẳng cấu không? Hãy đưa ra một bất biến hoặc một đẳng cấu.
2. Có bao nhiêu đồ thị có nhãn trên $\{1, 2, 3, 4\}$ có đúng 2 cạnh? Chúng chia thành bao nhiêu lớp đẳng cấu?
3. Chứng minh rằng $\overline{P_4} \cong P_4$.
:::
