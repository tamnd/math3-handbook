---
title: Sử dụng tính liên thông
source: content/N3-real-analysis/06-connectedness/06-mcon-uses.md
source_hash: "db357cbc"
translator: agent
reviewed_by: ""
---

Tính liên thông là một tính chất tôpô, nên nó có thể chỉ ra rằng hai không gian không đồng phôi. Áp dụng cho toàn không gian, nó phân biệt được ít không gian: $\mathbb{R}$, $\mathbb{R}^2$ và đường tròn đều liên thông. Áp dụng cho không gian bỏ đi một điểm, nó phân biệt được nhiều không gian hơn hẳn.

## Điểm cắt

::: definition def:mcon-cut-point (Điểm cắt)
Cho $X$ là một không gian mêtric liên thông. Một điểm $p \in X$ là một **điểm cắt** của $X$ khi $X \setminus \{ p \}$ không liên thông.
:::

::: lean def:mcon-cut-point
:::

::: proposition prop:mcon-cut-points (Các phép đồng phôi giữ các điểm cắt)
Cho $h \colon X \to Y$ là một phép đồng phôi và cho $p \in X$. Khi đó $X \setminus \{ p \}$ và $Y \setminus \{ h(p) \}$ đồng phôi, và chúng có cùng số thành phần liên thông. Nói riêng, nếu $X$ liên thông, thì $p$ là một điểm cắt của $X$ khi và chỉ khi $h(p)$ là một điểm cắt của $Y$.
:::

::: proof
Thu hẹp của $h$ lên $X \setminus \{ p \}$ là một song ánh liên tục lên $Y \setminus \{ h(p) \}$, và ánh xạ ngược của nó là thu hẹp của $h^{-1}$, cũng liên tục. Vậy hai không gian đồng phôi. Một phép đồng phôi $g$ biến mỗi thành phần liên thông $C$ lên một thành phần liên thông: $g(C)$ liên thông theo @thm:mcon-image, nên nó nằm trong một thành phần liên thông $D$, và $g^{-1}(D)$ là một tập liên thông chứa $C$, nên nó là $C$. Vậy $g$ cho một song ánh giữa các thành phần liên thông của hai không gian.
:::

::: lean prop:mcon-cut-points
:::

Số thành phần liên thông của $X \setminus \{ p \}$ là một tính chất của điểm $p$ mà phép đồng phôi giữ nguyên. Vậy hai không gian đồng phôi có, với mỗi $k$, cùng số điểm mà việc bỏ đi để lại $k$ thành phần liên thông.

::: example ex:mcon-line-plane (Đường thẳng và mặt phẳng)
Đường thẳng $\mathbb{R}$ và mặt phẳng $\mathbb{R}^2$ không đồng phôi. Mỗi điểm của $\mathbb{R}$ là một điểm cắt, vì $\mathbb{R} \setminus \{ p \}$ không phải là một khoảng. Mặt phẳng không có điểm cắt nào. Cho $x, y$ là các điểm của $\mathbb{R}^2 \setminus \{ p \}$. Nếu đoạn thẳng từ $x$ tới $y$ không đi qua $p$, nó nối chúng. Trong trường hợp còn lại, lấy một điểm $z$ nằm ngoài đường thẳng qua $x$ và $y$. Các đoạn thẳng từ $x$ tới $z$ và từ $z$ tới $y$ không đi qua $p$, và cùng nhau chúng nối $x$ với $y$. Vậy $\mathbb{R}^2 \setminus \{ p \}$ liên thông đường, và nó liên thông theo @thm:mcon-path-connected. Cùng lập luận đó dùng được trong $\mathbb{R}^n$ với mỗi $n \ge 2$.
:::

Lập luận này không phân biệt được $\mathbb{R}^2$ với $\mathbb{R}^3$, vì cả hai đều không có điểm cắt. Việc chúng không đồng phôi là một định lý của Brouwer, và chứng minh của nó cần các công cụ của tôpô đại số.

::: example ex:mcon-intervals-circle (Các khoảng và đường tròn)
1. Các khoảng $[0, 1]$, $[0, 1)$ và $(0, 1)$ đôi một không đồng phôi. Mỗi điểm của $(0, 1)$ là một điểm cắt. Khoảng $[0, 1)$ có một điểm không phải là điểm cắt, điểm $0$, và $[0, 1]$ có hai điểm như vậy, các điểm $0$ và $1$.
2. Đường tròn $S$ không có điểm cắt nào. Nếu $p = (\cos s, \sin s)$, thì $S \setminus \{ p \}$ là ảnh của khoảng $(s, s + 2\pi)$ qua ánh xạ $t \mapsto (\cos t, \sin t)$, nên nó liên thông. Mỗi khoảng có nhiều hơn một điểm đều có điểm cắt, nên $S$ không đồng phôi với khoảng nào. Đây là kết quả của @exr:mcont-circle-interval.
:::

## Các chữ cái của bảng chữ cái

Vẽ các chữ in hoa dưới dạng hợp của các đoạn thẳng và các cung trong mặt phẳng, như trong @fig:mcon-letters. Những chữ nào đồng phôi với nhau? Các điểm cắt trả lời được phần lớn các câu hỏi này.

::: example ex:mcon-letters (Các chữ T, O và X)
1. Trong chữ T, bỏ đi điểm nơi ba nhánh gặp nhau để lại ba thành phần liên thông. Bỏ đi bất kỳ điểm nào khác để lại nhiều nhất hai.
2. Trong chữ O, một đường tròn, bỏ đi bất kỳ điểm nào cũng để lại một thành phần liên thông.
3. Trong chữ X, bỏ đi điểm giao để lại bốn thành phần liên thông.

Vậy T có một điểm cấp ba và X có một điểm cấp bốn, còn O không có điểm cắt nào. Theo @prop:mcon-cut-points, không có hai chữ nào trong ba chữ này đồng phôi với nhau.
:::

::: figure fig:mcon-letters {fig=n3-mcon-letters width=0.7}
Các chữ T, O và X với một điểm bị bỏ đi, vẽ rỗng. Các màu đánh dấu các thành phần liên thông còn lại: ba cho T, một cho O và bốn cho X.
:::

@exr:mcon-letters phân loại cả bảng chữ cái theo cùng cách. Một số cặp cần nhiều hơn các điểm cắt. Các chữ I và S đồng phôi: mỗi chữ là ảnh của $[0, 1]$ qua một đơn ánh liên tục, đơn ánh này là một phép đồng phôi lên ảnh của nó theo @thm:mcont-compact-bijection. Vậy cả hai đều đồng phôi với $[0, 1]$.

## Điểm bất động và ánh xạ hằng

Tính liên thông cũng cho các kết quả về sự tồn tại, qua @cor:mcon-ivt.

::: example ex:mcon-fixed-point (Một điểm bất động trên một khoảng)
Cho $f \colon [0, 1] \to [0, 1]$ liên tục. Hàm $g(x) = f(x) - x$ liên tục, với $g(0) = f(0) \ge 0$ và $g(1) = f(1) - 1 \le 0$. Theo @cor:mcon-ivt có một $x$ với $g(x) = 0$, tức là $f(x) = x$. Đây là @prop:fixed-point-interval của N1.
:::

Một không gian $X$ có [tính chất điểm bất động]{.idx} khi mỗi ánh xạ liên tục $X \to X$ có một điểm bất động. Đây là một tính chất tôpô. Nếu $h \colon X \to Y$ là một phép đồng phôi và $f \colon Y \to Y$ liên tục, thì $h^{-1} \circ f \circ h$ có một điểm bất động $x$, và $h(x)$ là một điểm bất động của $f$. Đường tròn không có tính chất này, vì phép quay một góc $\pi$ di chuyển mọi điểm. Vậy đây là một chứng minh thứ hai rằng đường tròn và $[0, 1]$ không đồng phôi.

Ứng dụng cuối cùng kết hợp tính liên thông với tính hoàn toàn không liên thông.

::: proposition prop:mcon-constant (Ánh xạ liên tục vào các không gian hoàn toàn không liên thông)
Cho $X$ liên thông và cho $Y$ hoàn toàn không liên thông. Mỗi ánh xạ liên tục $f \colon X \to Y$ là hằng.
:::

::: proof
Ảnh $f(X)$ liên thông theo @thm:mcon-image. Một tập con liên thông của $Y$ nằm trong một thành phần liên thông, mà thành phần đó là một điểm. Vậy $f(X)$ có nhiều nhất một điểm.
:::

::: lean prop:mcon-constant
:::

Vậy một hàm liên tục $f \colon \mathbb{R} \to \mathbb{R}$ chỉ nhận các giá trị hữu tỉ là hằng, vì các giá trị của nó tạo thành một tập con liên thông của $\mathbb{Q}$. Điều tương tự đúng với các ánh xạ liên tục từ một khoảng vào tập Cantor hoặc vào $\mathbb{Q}_p$.

::: check chk:mcon-uses
1. Những điểm nào của chữ L là điểm cắt? Có bao nhiêu điểm của chữ E mà khi bỏ đi để lại ba thành phần liên thông?
2. Cho $L = ([0, 1) \times \{ 0 \}) \cup (\{ 0 \} \times [0, 1))$, một chữ L với các nhánh mở. $L$ có đồng phôi với $(0, 1)$ không? Nó có đồng phôi với $[0, 1)$ không?
3. $(0, 1)$ có tính chất điểm bất động không? $\mathbb{R}$ thì sao?
:::
