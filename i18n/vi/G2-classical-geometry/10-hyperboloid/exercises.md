---
title: Bài tập
source: content/G2-classical-geometry/10-hyperboloid/exercises.md
source_hash: "328c1fd8"
translator: agent
reviewed_by: ""
---

::: exercise exr:hyb-distance-example {level=1}
Nâng các điểm $(1, 0)$ và $(0, 1)$ của mặt phẳng lên $\mathbf{H}^2$, và tìm khoảng cách giữa chúng.
:::

::: exercise exr:hyb-vector-type {level=1}
Xếp $(1, 2, 2)$, $(2, 1, 3)$ và $(0, 3, 3)$ vào các loại kiểu thời gian, kiểu không gian và kiểu ánh sáng. Co giãn vectơ kiểu thời gian thành một điểm của $\mathbf{H}^2$.
:::

::: exercise exr:hyb-reflection-branch {level=1}
Cho $n = (\cosh s, 0, \sinh s)$. Chứng minh rằng $r_n$ biến $p(t)$ thành $p(2s - t)$.
:::

::: exercise exr:hyb-lightlike-product {level=2}
Cho $\ell$ và $\ell'$ là các vectơ kiểu ánh sáng có tọa độ cuối dương. Chứng minh rằng $\langle \ell, \ell' \rangle \le 0$, với dấu bằng xảy ra khi và chỉ khi $\ell' = a \ell$.
:::

::: exercise exr:hyb-transitive {level=2}
Tìm một ma trận của $\mathrm{O}^+(2,1)$ biến $e_3$ thành $(1, 1, \sqrt{3})$.
:::

::: exercise exr:hyb-translation-distance {level=2}
Cho $x = (0, \sinh y, \cosh y)$, một điểm cách trục của $B_t$ một khoảng $y$. Chứng minh rằng $\cosh d(x, B_t x) = 1 + \cosh^2 y \, (\cosh t - 1)$. Những điểm nào di chuyển ít nhất?
:::

::: exercise exr:hyb-pythagoras-compare {level=2}
Chứng minh rằng một tam giác vuông hyperbolic có $c^2 > a^2 + b^2$. Dùng hàm $f(u) = \ln \cosh \sqrt{u}$, và sự kiện $\tanh(s) / s$ giảm.
:::

::: exercise exr:hyb-equilateral {level=2}
Tìm cạnh của tam giác đều có ba góc bằng $\pi / 4$, và độ hụt của nó.
:::

::: exercise exr:hyb-two-reflections-type {level=2}
Cho $m = (1, 0, 0)$. Hãy nêu loại của $r_m r_n$, cùng góc hoặc khoảng cách của nó, với $n = (\cosh 1, 0, \sinh 1)$, $n = (0, 1, 0)$ và $n = (1, 1, 1)$.
:::

::: exercise exr:hyb-solve-sss {level=2 compute=true}
Giải tam giác có các cạnh $1$, $1.5$ và $2$. Tìm độ hụt của nó, so sánh với tam giác Euclid có cùng các cạnh, và kiểm tra định lý sin.
:::

::: exercise exr:hyb-classification-proof {level=3}
Chứng minh phần 2 và 3 của @thm:hyb-classification. Với một phép tịnh tiến, hãy chứng minh rằng $A$ biến mỗi đầu mút trong hai đầu mút của trục của nó thành một bội của chính đầu mút đó. Với một $A$ parabolic, trước hết hãy chứng minh rằng cả ba giá trị riêng đều bằng $1$.
:::

::: exercise exr:hyb-ultraparallel-distance {level=3}
Cho $|\langle m, n \rangle| > 1$. Chứng minh rằng đường thẳng $L_k$ với $k$ là một bội của $J(m \times n)$ vuông góc với $L_m$ và $L_n$, và các điểm của nó trên hai đường thẳng đó cách nhau một khoảng $\delta$ với $\cosh \delta = |\langle m, n \rangle|$.
:::

::: exercise exr:hyb-aaa {level=3}
Chứng minh rằng $\cosh c = (\cos \gamma + \cos \alpha \cos \beta) / (\sin \alpha \sin \beta)$. Suy ra rằng hai tam giác hyperbolic có cùng các góc thì bằng nhau.
:::

::: exercise exr:hyb-plane-separation {level=3}
Cho $L_n$ là một đường thẳng. Chứng minh rằng một đoạn thẳng có hai đầu mút không nằm trên $L_n$ cắt $L_n$ khi và chỉ khi $\langle x, n \rangle$ có dấu ngược nhau tại hai đầu mút của nó. Suy ra tiên đề B4 cho $\mathbf{H}^2$.
:::

::: exercise exr:hyb-lobachevsky-unit {level=4 source=lobachevsky1840}
Chứng minh rằng $\Pi$ là một song ánh giảm từ $(0, \infty)$ lên $(0, \pi / 2)$, và $\tan(\Pi(d_1 + d_2) / 2) = \tan(\Pi(d_1) / 2) \tan(\Pi(d_2) / 2)$. Lobachevsky viết $\tan(\Pi(x) / 2) = a^{-x}$. Tìm $a$ khi đơn vị độ dài bằng $k$ lần đơn vị của ta.
:::

::: exercise exr:hyb-circle-length {level=4 source=bolyai1832}
Độ dài của một đường cong $\gamma$ trong $\mathbf{H}^2$ là $\int \sqrt{\langle \gamma'(t), \gamma'(t) \rangle} \, dt$. Chứng minh rằng đường tròn bán kính $r$ tâm $e_3$ có độ dài $2 \pi \sinh r$. So sánh với $2 \pi r$.
:::

::: exercise exr:hyb-stereographic {level=4 source=reynolds1993}
Cho $\sigma(x) = (x_1, x_2) / (1 + x_3)$, phép chiếu $\mathbf{H}^2$ từ $(0, 0, -1)$ xuống mặt phẳng $x_3 = 0$. Chứng minh rằng $\sigma$ biến $\mathbf{H}^2$ lên hình tròn đơn vị mở, và biến mỗi đường thẳng thành một đường kính hoặc một cung của một đường tròn cắt đường tròn đơn vị theo góc vuông.
:::

## Cùng trao đổi

- Trong vật lý, một điểm của $\mathbf{H}^2$ là vận tốc của một người quan sát, và $B_t$ đổi người quan sát. Vì sao việc cộng các vận tốc gần tốc độ ánh sáng trông giống việc cộng các khoảng cách trong $\mathbf{H}^2$?
- Mỗi ánh xạ từ $\mathbf{H}^2$ vào hình tròn phẳng đều làm méo một thứ gì đó. Những ánh xạ nào trong chương này giữ các đường thẳng, và những ánh xạ nào giữ các góc? So sánh với các bản đồ của Trái Đất.
