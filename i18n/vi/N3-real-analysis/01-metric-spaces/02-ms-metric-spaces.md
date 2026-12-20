---
title: Không gian mêtric
source: content/N3-real-analysis/01-metric-spaces/02-ms-metric-spaces.md
source_hash: "7db93c1d"
translator: agent
reviewed_by: ""
---

Định nghĩa lấy ba quy tắc của @sec:ms-distances và không đòi hỏi gì thêm. Tập có thể là một tập bất kỳ, và các điểm của nó có thể là các số, các điểm của một mặt cầu, các dãy, các hàm hay các từ.

::: definition def:ms-metric-space (Không gian mêtric)
Cho $X$ là một tập. Một **mêtric** trên $X$ là một hàm $d \colon X \times X \to \mathbb{R}$ có ba tính chất sau, với mọi $x$, $y$ và $z$ thuộc $X$:

1. (tính dương) $d(x, y) \ge 0$, và $d(x, y) = 0$ khi và chỉ khi $x = y$;
2. (tính đối xứng) $d(x, y) = d(y, x)$;
3. (bất đẳng thức tam giác) $d(x, z) \le d(x, y) + d(y, z)$.

Một **không gian mêtric** là một cặp $(X, d)$ gồm một tập $X$ và một mêtric $d$ trên $X$. Số $d(x, y)$ là khoảng cách giữa $x$ và $y$.
:::

::: lean def:ms-metric-space
:::

Một mêtric còn được gọi là một **hàm khoảng cách**. Khi mêtric đã rõ từ ngữ cảnh, ta viết $X$ cho không gian mêtric $(X, d)$. Một tập có thể mang nhiều mêtric, và khi đó ta phải gọi tên mêtric: mặt phẳng với $d_1$ và mặt phẳng với $d_2$ là hai không gian mêtric khác nhau trên cùng một tập.

Các ví dụ đầu tiên là các ví dụ của @sec:ms-distances. Đường thẳng $\mathbb{R}$ với $d(x, y) = |x - y|$ là một không gian mêtric, và khi ta nói về $\mathbb{R}$ như một không gian mêtric thì ta hiểu là mêtric này. Không gian $\mathbb{R}^n$ với $d_1$, với $d_2$ hay với $d_\infty$ là một không gian mêtric, theo @prop:ms-euclidean-triangle và lập luận trước nó. Khi ta nói về $\mathbb{R}^n$ như một không gian mêtric mà không gọi tên mêtric, ta hiểu là $d_2$.

::: example ex:ms-metric-from-injection (Một mêtric từ một hàm đơn ánh)
Cho $f \colon X \to \mathbb{R}$ là một hàm đơn ánh trên một tập $X$ (@def:injective), và đặt $d_f(x, y) = |f(x) - f(y)|$. Đây là một mêtric trên $X$. Tính đối xứng và bất đẳng thức tam giác đến từ đường thẳng. Tính dương cần tính đơn ánh: $d_f(x, y) = 0$ có nghĩa là $f(x) = f(y)$, và điều đó buộc $x = y$.

Ví dụ, $d(x, y) = |\arctan x - \arctan y|$ là một mêtric trên $\mathbb{R}$. Theo mêtric này, hai số thực bất kỳ có khoảng cách nhỏ hơn $\pi$, và các số $n$ và $n + 1$ càng lúc càng gần nhau khi $n$ tăng. Vậy một tập có thể có hai mêtric với hai khái niệm “xa” khác nhau. Không có tính đơn ánh thì quy tắc thứ nhất không còn đúng: $|x^2 - y^2|$ bằng 0 với $x = 1$ và $y = -1$.
:::

## Mêtric rời rạc

Trên mỗi tập có một mêtric bỏ qua mọi cấu trúc.

::: example ex:ms-discrete-metric (Mêtric rời rạc)
Cho $X$ là một tập bất kỳ, và đặt $d(x, y) = 0$ khi $x = y$ và $d(x, y) = 1$ khi $x \ne y$. Đây là **mêtric rời rạc** trên $X$. Tính dương và tính đối xứng đúng theo định nghĩa. Với bất đẳng thức tam giác, cho $x \ne z$, sao cho vế trái $d(x, z)$ bằng 1. Khi đó $y$ khác $x$ hoặc khác $z$, nên ít nhất một số hạng ở vế phải bằng 1.
:::

Mêtric rời rạc có ích như một phép thử. Một mệnh đề về mọi không gian mêtric phải đúng với nó, và nó thường là chỗ đầu tiên mà một phỏng đoán vội vàng sai. Trong đó, hai điểm khác nhau bất kỳ có khoảng cách 1, nên không có dãy các điểm khác nhau nào có thể tiến gần tới một điểm.

## Không gian con

Một phần của một không gian mêtric tự nó là một không gian mêtric, với cùng các khoảng cách.

::: definition def:ms-subspace-metric (Không gian con)
Cho $(X, d)$ là một không gian mêtric và $Y \subseteq X$. Thu hẹp của $d$ lên $Y \times Y$ là một mêtric trên $Y$, gọi là **mêtric cảm sinh**. Tập $Y$ với mêtric này là một **không gian con mêtric** của $X$, hay gọi tắt là một không gian con.
:::

::: lean def:ms-subspace-metric
:::

Ba quy tắc đúng với các điểm của $Y$ vì chúng đúng với mọi điểm của $X$. Vậy các số hữu tỉ $\mathbb{Q}$, khoảng $[0, 1]$ và các số nguyên $\mathbb{Z}$ là các không gian con của $\mathbb{R}$. Đường tròn đơn vị $\{x \in \mathbb{R}^2 : x_1^2 + x_2^2 = 1\}$ là một không gian con của mặt phẳng. Mêtric cảm sinh của nó đo dây cung giữa hai điểm của đường tròn, chứ không đo cung tròn. Cung tròn cho một mêtric khác, như mặt cầu cho thấy ngay sau đây.

## Khoảng cách theo đường tròn lớn

Mặt cầu đơn vị $S^2$ là tập các điểm $u = (u_1, u_2, u_3)$ của $\mathbb{R}^3$ với $u_1^2 + u_2^2 + u_3^2 = 1$. Một con tàu hay một chiếc máy bay đi trên bề mặt Trái Đất không dùng dây cung xuyên qua lòng Trái Đất. Đường ngắn nhất của nó chạy dọc theo một đường tròn lớn, đường tròn cắt ra từ mặt cầu bởi một mặt phẳng đi qua tâm.

Với $u$ và $w$ thuộc $S^2$, đặt $u \cdot w = u_1 w_1 + u_2 w_2 + u_3 w_3$. Theo @lem:ms-cauchy-schwarz-sums, $|u \cdot w| \le 1$, nên ta có thể định nghĩa
$$ d(u, w) = \arccos (u \cdot w) \in [0, \pi] . $$ {#eq:ms-great-circle}
Số này là góc giữa các bán kính tới $u$ và tới $w$. Trên mặt cầu đơn vị, một cung của đường tròn lớn với góc $\theta$ có độ dài $\theta$. Vậy $d(u, w)$ là độ dài của cung ngắn hơn của đường tròn lớn đi qua $u$ và $w$ (@fig:ms-great-circle).

::: figure fig:ms-great-circle {fig=n3-ms-great-circle width=0.55}
Hai điểm $u$ và $w$ của mặt cầu đơn vị và đường tròn lớn đi qua chúng. Cung đậm có độ dài $d(u, w)$, góc giữa các bán kính $Ou$ và $Ow$. Dây cung nét đứt có độ dài Euclid $\lVert u - w \rVert$, ngắn hơn.
:::

::: proposition prop:ms-great-circle (Khoảng cách theo đường tròn lớn)
Hàm $d$ của @eq:ms-great-circle là một mêtric trên $S^2$.
:::

::: proof
Tính đối xứng đúng vì $u \cdot w = w \cdot u$. Với tính dương, $d(u, w) \ge 0$, và $d(u, w) = 0$ có nghĩa là $u \cdot w = 1$. Khi đó tổng các bình phương của các tọa độ của $u - w$ là $1 - 2\, u \cdot w + 1 = 0$, nên $u = w$.

Với bất đẳng thức tam giác, lấy $u$, $v$ và $w$ thuộc $S^2$, và đặt $a = d(u, v)$ và $b = d(v, w)$. Ta phải chỉ ra $d(u, w) \le a + b$. Nếu $a + b \ge \pi$, điều này đúng vì $d(u, w) \le \pi$. Nếu $a = 0$ thì $u = v$, và khẳng định trở thành $d(v, w) \le b$. Vậy cho $0 < a$ và $a + b < \pi$; khi đó $\sin a > 0$. Đặt
$$ p = \frac{u - (\cos a)\, v}{\sin a} . $$
Vì $u \cdot v = \cos a$ và $u \cdot u = v \cdot v = 1$, ta được $p \cdot v = 0$ và $p \cdot p = (1 - 2\cos^2 a + \cos^2 a)/\sin^2 a = 1$. Vậy $u = (\cos a)\, v + (\sin a)\, p$ với một vectơ đơn vị $p$ trực giao với $v$. Tương tự, $w = (\cos b)\, v + (\sin b)\, q$ với một vectơ đơn vị $q$ trực giao với $v$; khi $b = 0$ lấy $q = p$. Nhân ra,
$$ u \cdot w = \cos a \cos b + \sin a \sin b \, (p \cdot q) \ge \cos a \cos b - \sin a \sin b = \cos(a + b) , $$
vì $p \cdot q \ge -1$ theo @lem:ms-cauchy-schwarz-sums và $\sin a \sin b \ge 0$. Hàm arccôsin giảm trên $[-1, 1]$, và $a + b$ nằm trong $[0, \pi]$. Vậy $d(u, w) = \arccos(u \cdot w) \le a + b$.
:::

Chứng minh cho thấy khi nào đẳng thức xảy ra: khi $p \cdot q = -1$, tức là khi $v$ nằm trên cung ngắn hơn từ $u$ tới $w$. Đây là dạng tương tự của @fig:ms-triangle (b) trên mặt cầu. Khoảng cách theo đường tròn lớn và dây cung gần nhau, như @exr:ms-chord-arc cho thấy.

## Đường sá và mạng lưới

Một bản đồ đường sá cho một mêtric thuộc loại khác. Lấy một tập hữu hạn $X$ các thị trấn, nối với nhau bằng các con đường có độ dài dương sao cho từ mỗi thị trấn có thể đi tới mọi thị trấn khác. Gọi $d(x, y)$ là tổng độ dài nhỏ nhất của một lộ trình từ $x$ tới $y$, với $d(x, x) = 0$. Một lộ trình đi ngược lại là một lộ trình quay về, nên $d$ đối xứng, và một lộ trình giữa hai thị trấn khác nhau có độ dài dương. Một lộ trình ngắn nhất từ $x$ tới $y$ nối tiếp bởi một lộ trình ngắn nhất từ $y$ tới $z$ là một lộ trình từ $x$ tới $z$, và điều này cho bất đẳng thức tam giác. Khi mọi con đường có độ dài 1, đây là khoảng cách trong một đồ thị, mà D1 nghiên cứu.

Bất đẳng thức tam giác trong một không gian mêtric cũng cho một cận theo chiều ngược lại.

::: proposition prop:ms-reverse-triangle (Bất đẳng thức tam giác đảo)
Trong một không gian mêtric $(X, d)$, với mọi $x$, $y$ và $z$,
$$ |d(x, z) - d(y, z)| \le d(x, y) . $$
:::

::: proof
Bất đẳng thức tam giác cho $d(x, z) \le d(x, y) + d(y, z)$, nên $d(x, z) - d(y, z) \le d(x, y)$. Đổi chỗ $x$ và $y$ và dùng tính đối xứng ta được $d(y, z) - d(x, z) \le d(x, y)$. Hai bất đẳng thức này gộp lại chính là khẳng định.
:::

::: lean prop:ms-reverse-triangle
:::

Nói bằng lời: hai điểm gần nhau có khoảng cách gần như bằng nhau tới mỗi điểm thứ ba. Đây là dấu hiệu đầu tiên cho thấy hàm $x \mapsto d(x, z)$ liên tục, và @sec:ms-balls chứng minh điều tương tự cho khoảng cách tới một tập.

::: check chk:ms-metric-spaces
1. Quyết định xem $d(x, y) = (x - y)^2$ có phải là một mêtric trên $\mathbb{R}$ không. Thử bất đẳng thức tam giác với $x = 0$, $y = 1$ và $z = 2$.
2. Tính khoảng cách theo đường tròn lớn giữa cực bắc $(0, 0, 1)$ và điểm $(1, 0, 0)$ của xích đạo, và độ dài dây cung giữa chúng.
3. Cho $d$ là mêtric rời rạc trên một tập $X$ và cho $Y \subseteq X$. Mô tả mêtric cảm sinh trên $Y$.
:::
