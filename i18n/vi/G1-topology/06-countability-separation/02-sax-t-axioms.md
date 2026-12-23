---
title: Các tiên đề tách
source: content/G1-topology/06-countability-separation/02-sax-t-axioms.md
source_hash: "0b65047b"
translator: agent
reviewed_by: ""
---

Chương 5 định nghĩa không gian Hausdorff bằng việc tách hai điểm (@def:tcpt-hausdorff). Mục này thêm các dạng yếu hơn và mạnh hơn. Các tên cũ $T_0$ đến $T_4$ đến từ chữ tiếng Đức Trennung, nghĩa là sự tách.

::: definition def:sax-t0 (Không gian $T_0$)
Một không gian $X$ là một **không gian $T_0$** khi với hai điểm khác nhau bất kỳ của $X$, có một tập mở chứa một điểm mà không chứa điểm kia.
:::

::: lean def:sax-t0
:::

::: definition def:sax-t1 (Không gian $T_1$)
Một không gian $X$ là một **không gian $T_1$** khi với hai điểm khác nhau bất kỳ $x$ và $y$ của $X$, có một tập mở chứa $x$ mà không chứa $y$.
:::

::: lean def:sax-t1
:::

Trong một không gian $T_0$, một tập mở phân biệt được hai điểm, nhưng ta không chọn được nó chứa điểm nào. Trong một không gian $T_1$ thì ta chọn được. Các không gian Hausdorff là không gian $T_1$. Dạng tiếp theo của tiên đề là dạng ta dùng nhiều nhất.

::: proposition prop:sax-t1-closed (Điểm đóng)
Với một không gian $X$, các mệnh đề sau tương đương.

1. Không gian $X$ là một không gian $T_1$.
2. Mỗi tập $\{ x \}$ là đóng.
3. Mỗi tập con hữu hạn của $X$ là đóng.
:::

::: lean prop:sax-t1-closed
:::

Chứng minh là @exr:sax-t1-closed-proof. Các tiên đề mạnh hơn tách một điểm khỏi một tập đóng, hay tách hai tập đóng.

::: definition def:sax-regular (Không gian chính quy)
Một không gian $T_1$ $X$ là một **không gian chính quy** khi với mỗi tập đóng $F$ và mỗi điểm $x \notin F$ có các tập mở rời nhau $U \supseteq F$ và $V \ni x$.
:::

::: lean def:sax-regular
:::

::: definition def:sax-normal (Không gian chuẩn tắc)
Một không gian $T_1$ $X$ là một **không gian chuẩn tắc** khi với hai tập đóng rời nhau bất kỳ $F$ và $G$ có các tập mở rời nhau $U \supseteq F$ và $V \supseteq G$.
:::

::: lean def:sax-normal
:::

Theo @prop:sax-t1-closed, các điểm của một không gian $T_1$ là các tập đóng. Vì vậy mỗi không gian chuẩn tắc là chính quy, và mỗi không gian chính quy là một không gian Hausdorff. Một số sách gọi không gian chính quy là không gian $T_3$ và không gian chuẩn tắc là không gian $T_4$. Một số sách khác, và cả Mathlib, bỏ điều kiện $T_1$ khỏi chính quy và chuẩn tắc, và khi đó $T_3$ và $T_4$ có nghĩa là chính quy và chuẩn tắc có thêm $T_1$. Không có $T_1$ thì không gian thô sẽ là chuẩn tắc, nên ta giữ $T_1$ trong cả hai định nghĩa. @fig:sax-ladder vẽ các phép kéo theo giữa các tiên đề của chương này.

::: figure fig:sax-ladder {fig=g1-sax-ladder width=0.95}
Các phép kéo theo giữa các tiên đề. Trái: các tiên đề tách, từ chuẩn tắc xuống $T_0$. Phải: đếm được thứ hai ở trên ba tính chất đếm được còn lại, và compact ở trên Lindelöf. Các mũi tên nét đứt đúng dưới các điều kiện ghi trên chúng: một không gian Hausdorff compact và một không gian chính quy Lindelöf là chuẩn tắc.
:::

Các không gian sau của Chương 1 đứng ở các bậc của chiếc thang:

- một không gian thô có hai điểm không phải là không gian $T_0$;
- không gian Sierpiński $\{ 0, 1 \}$ với các tập mở $\varnothing$, $\{ 1 \}$ và $\{ 0, 1 \}$ là một không gian $T_0$, nhưng không phải là không gian $T_1$, vì mỗi tập mở chứa $0$ cũng chứa $1$;
- một tập vô hạn với tôpô đối hữu hạn là một không gian $T_1$, vì các tập hữu hạn của nó là đóng, nhưng không phải là không gian Hausdorff;
- đường thẳng có hai gốc của @prop:spq-two-origins là một không gian $T_1$ nhưng không phải là không gian Hausdorff.

::: example ex:sax-k-line (Một không gian Hausdorff không chính quy)
Cho $K = \{ 1/n : n \ge 1 \}$. Trang bị cho $\mathbb{R}$ tôpô có các khoảng mở và các tập $(a, b) \setminus K$ làm một cơ sở. Tôpô này mịn hơn tôpô thông thường, nên không gian là một không gian Hausdorff. Tập $K$ là đóng, vì $\mathbb{R} \setminus K$ là hợp của $(-1, 2) \setminus K$ và hai tia mở. Cho $U \supseteq K$ và $V \ni 0$ là mở. Khi đó $V$ chứa một tập cơ sở $(-\varepsilon, \varepsilon) \setminus K$, và với $1/n < \varepsilon$, tập $U$ chứa một khoảng $(1/n - \delta, 1/n + \delta)$ nằm trong $(0, \varepsilon)$. Khoảng này chứa các điểm ở ngoài $K$, và chúng nằm trong $U \cap V$. Vậy không gian không chính quy.
:::

Tính chính quy có một dạng qua bao đóng mà ta thường dùng. Nó nói rằng mỗi lân cận của một điểm chứa một lân cận đóng. @fig:sax-regular minh họa điều này.

::: proposition prop:sax-regular-nbhd (Lân cận đóng)
Cho $X$ là một không gian $T_1$.

1. Không gian $X$ chính quy đúng khi với mỗi điểm $x$ và mỗi tập mở $U \ni x$ có một tập mở $V$ với $x \in V \subseteq \overline{V} \subseteq U$.
2. Không gian $X$ chuẩn tắc đúng khi với mỗi tập đóng $F$ và mỗi tập mở $U \supseteq F$ có một tập mở $V$ với $F \subseteq V \subseteq \overline{V} \subseteq U$.
:::

::: proof
Ta chứng minh phần 1; chứng minh phần 2 giống vậy, với $F$ thay cho $x$. Cho $X$ chính quy, và cho $x \in U$ với $U$ mở. Tập $X \setminus U$ đóng và không chứa $x$, nên có các tập mở rời nhau $W \supseteq X \setminus U$ và $V \ni x$. Khi đó $V \subseteq X \setminus W$, tập này đóng, nên $\overline{V} \subseteq X \setminus W \subseteq U$. Ngược lại, cho $F$ đóng với $x \notin F$. Áp dụng điều kiện cho $U = X \setminus F$. Khi đó $V$ và $X \setminus \overline{V}$ là hai tập mở rời nhau, với $x \in V$ và $F \subseteq X \setminus \overline{V}$.
:::

::: lean prop:sax-regular-nbhd
:::

::: figure fig:sax-regular {fig=g1-sax-regular width=0.8}
Trái: một điểm $x$ và một tập đóng $F$ nằm trong hai tập mở rời nhau $V$ và $W$. Phải: cùng không gian đó với $U = X \setminus F$. Bao đóng của $V$ không giao $W$, nên nó nằm trong $U$.
:::

## Không gian hữu hạn

Trên một tập hữu hạn, các tiên đề của mục này dễ kiểm tra. Nhắc lại từ Chương 1 rằng mỗi điểm $x$ của một không gian hữu hạn có một tập mở nhỏ nhất $U_x$. Theo @prop:sax-t1-closed, một không gian $T_1$ hữu hạn là rời rạc, vì mọi tập con của nó đều hữu hạn. Vậy trên $n$ điểm có đúng một tôpô là không gian $T_1$, và chính tôpô đó là chính quy và chuẩn tắc. Các điều kiện của @def:sax-regular và @def:sax-normal khi bỏ $T_1$ thì thú vị hơn. Mỗi tập mở chứa $x$ chứa $U_x$, và mỗi tập mở chứa một tập $C$ chứa hợp $H(C)$ của các tập $U_y$ với $y \in C$. Vậy một điểm $x$ và một tập đóng $C$ nằm trong hai tập mở rời nhau đúng khi $U_x$ không giao $H(C)$.

::: algorithm alg:sax-classify (Kiểm tra việc tách điểm và tập đóng)
1. cho một không gian hữu hạn qua các tập $U_x$ của nó
2. với mỗi tập đóng $C$, tức là mỗi tập có phần bù là mở
3. | tính $H(C)$, hợp của các tập $U_y$ với $y \in C$
4. | với mỗi $x \notin C$: nếu $U_x$ giao $H(C)$ thì trả về sai
5. trả về đúng
:::

Gói Go của @sec:tsp-bases lưu các tập dưới dạng bit, nên $H(C)$ là một phép hoặc theo bit. Vòng lặp là:

```go file=examples/G1/finitetop/finitetop.go region=classify
for c := uint32(0); c <= s.Full(); c++ {
    if !s.IsOpen(s.Complement(c)) {
        continue
    }
    h := s.Hull(c)
    for x := 0; x < s.N; x++ {
        if c>>x&1 == 0 && s.U[x]&h != 0 {
            return false
        }
    }
}
```

Phép kiểm tra cho hai tập đóng cũng vậy, với $H(C) \cap H(D) = \varnothing$ cho các tập đóng rời nhau $C$ và $D$. @fig:sax-finite cho các số đếm mà chương trình tìm được khi $n \le 5$. Các tôpô $T_0$ trên $n$ điểm chính là các thứ tự bộ phận trên $n$ điểm, với $x \le y$ khi $x \in U_y$, và số lượng của chúng là $1, 3, 19, 219, 4231$. Số các tôpô tách điểm khỏi tập đóng là $1, 2, 5, 15, 52$. Đây là số các phân hoạch của một tập $n$ điểm, và @exr:sax-classify-compute yêu cầu bạn giải thích vì sao.

::: figure fig:sax-finite {fig=g1-sax-finite width=0.95}
Các tôpô trên $n$ điểm với $n = 1$ đến $5$, theo thang lôgarit. Với mỗi $n$, các cột đếm mọi tôpô, các tôpô tách các tập đóng rời nhau, các tôpô $T_0$, các tôpô tách điểm khỏi tập đóng, và các tôpô $T_1$. Số đếm cuối cùng luôn là $1$.
:::

::: check chk:sax-t-axioms
1. Những tiên đề tách nào của mục này đúng trong $\mathbb{R}$ với tôpô đối hữu hạn, và những tiên đề nào đúng trong $\mathbb{R}$ với tôpô đối đếm được?
2. Cho $X = \{ a, b, c \}$ với các tập mở $\varnothing$, $\{ a \}$, $\{ b, c \}$ và $X$. Các điểm và các tập đóng có nằm trong các tập mở rời nhau không? $X$ có chính quy không?
3. Chứng minh rằng trong một không gian Hausdorff, mỗi tập $\{ x \}$ là giao của các lân cận đóng của $x$.
:::
