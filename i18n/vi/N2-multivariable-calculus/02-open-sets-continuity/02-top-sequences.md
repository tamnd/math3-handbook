---
title: Dãy trong $\mathbb{R}^n$
source: content/N2-multivariable-calculus/02-open-sets-continuity/02-top-sequences.md
source_hash: "57bc7323"
translator: agent
reviewed_by: ""
---

Một dãy $(\mathbf{x}_k)$ các điểm của $\mathbb{R}^n$ cho một điểm $\mathbf{x}_k$ với mỗi $k \ge 1$. Mỗi điểm có $n$ tọa độ, nên dãy là $n$ dãy số đặt cạnh nhau. Ta viết $\mathbf{x}_k = (x_{k,1}, \dots, x_{k,n})$. Định nghĩa giới hạn chép lại N1, với chuẩn thay cho giá trị tuyệt đối.

::: definition def:top-sequence-limit (Giới hạn của một dãy trong $\mathbb{R}^n$)
Một dãy $(\mathbf{x}_k)$ các điểm của $\mathbb{R}^n$ hội tụ tới $\mathbf{a} \in \mathbb{R}^n$, và ta viết $\mathbf{x}_k \to \mathbf{a}$, nếu với mỗi $\varepsilon > 0$ có một $N$ sao cho $\lVert \mathbf{x}_k - \mathbf{a} \rVert < \varepsilon$ với mọi $k \ge N$.
:::

::: lean def:top-sequence-limit
:::

Nói bằng lời, khoảng cách $\lVert \mathbf{x}_k - \mathbf{a} \rVert$ dần tới 0, và từ một lúc nào đó các điểm nằm trong mỗi hình cầu $B(\mathbf{a}, \varepsilon)$. Chứng minh của N1 (@thm:limit-unique) cho thấy giới hạn là duy nhất: hai giới hạn $\mathbf{a}$ và $\mathbf{b}$ cho $\lVert \mathbf{a} - \mathbf{b} \rVert \le \lVert \mathbf{a} - \mathbf{x}_k \rVert + \lVert \mathbf{x}_k - \mathbf{b} \rVert \to 0$. Theo @thm:norms-equivalent, chuẩn max hoặc chuẩn 1 cho cùng các dãy hội tụ và cùng các giới hạn.

::: proposition prop:coordinatewise-convergence (Hội tụ theo từng tọa độ)
Một dãy $(\mathbf{x}_k)$ trong $\mathbb{R}^n$ hội tụ tới $\mathbf{a}$ khi và chỉ khi $x_{k,i} \to a_i$ với mỗi tọa độ $i = 1, \dots, n$.
:::

::: proof
Với mỗi $i$, @eq:rn-coordinate-bound cho $|x_{k,i} - a_i| \le \lVert \mathbf{x}_k - \mathbf{a} \rVert$. Vậy nếu $\mathbf{x}_k \to \mathbf{a}$, mỗi tọa độ hội tụ, theo định lý kẹp (@thm:squeeze). Ngược lại, chuẩn Euclid không vượt quá chuẩn 1 (@eq:rn-norm-inequalities), nên
$$ \lVert \mathbf{x}_k - \mathbf{a} \rVert \le |x_{k,1} - a_1| + \dots + |x_{k,n} - a_n| . $$
Nếu mỗi tọa độ hội tụ, vế phải là tổng của $n$ dãy dần tới 0, nên nó dần tới 0, và $\mathbf{x}_k \to \mathbf{a}$ theo định lý kẹp.
:::

::: lean prop:coordinatewise-convergence
:::

::: example ex:top-sequence-limits (Giới hạn trong $\mathbb{R}^3$)
Dãy $\mathbf{x}_k = \big( 1/k, \ k/(k + 1), \ 2^{-k} \big)$ hội tụ tới $(0, 1, 0)$, vì ba tọa độ hội tụ tới 0, 1 và 0. Dãy $\mathbf{y}_k = \big( 1/k, (-1)^k \big)$ trong $\mathbb{R}^2$ phân kỳ: tọa độ thứ hai của nó không có giới hạn. Các điểm của nó nhảy qua lại giữa hai cụm, gần $(0, 1)$ và gần $(0, -1)$.
:::

Với @prop:coordinatewise-convergence các quy tắc của N1 về giới hạn được chuyển sang (@thm:limit-algebra). Nếu $\mathbf{x}_k \to \mathbf{a}$, $\mathbf{y}_k \to \mathbf{b}$ và $c_k \to c$ trong $\mathbb{R}$, thì $\mathbf{x}_k + \mathbf{y}_k \to \mathbf{a} + \mathbf{b}$, $c_k \mathbf{x}_k \to c\mathbf{a}$ và $\mathbf{x}_k \cdot \mathbf{y}_k \to \mathbf{a} \cdot \mathbf{b}$. Mỗi tọa độ của các dãy này là một tổng hoặc một tích của các dãy số hội tụ.

## Tập đóng và giới hạn

Tập đóng có một phép thử bằng dãy, và trong thực hành đó là phép thử được dùng nhiều nhất.

::: proposition prop:top-closed-sequences (Tập đóng chứa các giới hạn của nó)
Cho $A \subseteq \mathbb{R}^n$.

1. Một điểm $\mathbf{a}$ nằm trong bao đóng $\overline{A}$ khi và chỉ khi $\mathbf{a}$ là giới hạn của một dãy các điểm của $A$.
2. Tập $A$ là đóng khi và chỉ khi giới hạn của mỗi dãy hội tụ các điểm của $A$ nằm trong $A$.
:::

::: proof
1. Nếu $\mathbf{a} \in \overline{A}$, thì mỗi hình cầu $B(\mathbf{a}, 1/k)$ chứa một điểm $\mathbf{x}_k$ của $A$, và $\lVert \mathbf{x}_k - \mathbf{a} \rVert < 1/k$, nên $\mathbf{x}_k \to \mathbf{a}$. Ngược lại, nếu $\mathbf{x}_k \to \mathbf{a}$ với $\mathbf{x}_k \in A$, mỗi hình cầu $B(\mathbf{a}, r)$ chứa các điểm $\mathbf{x}_k$ với $k$ lớn, nên nó gặp $A$, và $\mathbf{a} \in \overline{A}$.
2. Theo phần 1, các giới hạn của các dãy hội tụ trong $A$ là các điểm của $\overline{A}$. Tất cả chúng nằm trong $A$ khi và chỉ khi $\overline{A} \subseteq A$, tức là khi $A = \overline{A}$. Theo @prop:top-interior-closure điều này có nghĩa là $A$ đóng.
:::

::: lean prop:top-closed-sequences
:::

Chẳng hạn, mặt cầu đơn vị $\{\mathbf{x} : \lVert \mathbf{x} \rVert = 1\}$ là đóng. Nếu $\lVert \mathbf{x}_k \rVert = 1$ và $\mathbf{x}_k \to \mathbf{a}$, thì $\lVert \mathbf{x}_k \rVert \to \lVert \mathbf{a} \rVert$ theo bất đẳng thức tam giác đảo (@exr:rn-reverse-triangle), nên $\lVert \mathbf{a} \rVert = 1$. Theo cùng cách mỗi tập $\{\mathbf{x} : \mathbf{a} \cdot \mathbf{x} = b\}$ là đóng, nên các siêu phẳng là đóng. Tập $\{(x, y) : 0 < x \le 1\}$ không đóng: các điểm $(1/k, 0)$ nằm trong nó, còn giới hạn $(0, 0)$ của chúng thì không.

## Dãy Cauchy

Một dãy $(\mathbf{x}_k)$ trong $\mathbb{R}^n$ là một [dãy Cauchy]{.idx} nếu với mỗi $\varepsilon > 0$ có một $N$ sao cho $\lVert \mathbf{x}_k - \mathbf{x}_l \rVert < \varepsilon$ với mọi $k, l \ge N$. Định nghĩa không nêu tên một giới hạn, và đó chính là công dụng của nó: ta có thể kiểm tra nó chỉ với các số hạng của dãy.

::: proposition prop:top-cauchy-complete (Dãy Cauchy hội tụ)
Mỗi dãy Cauchy trong $\mathbb{R}^n$ đều hội tụ.
:::

::: proof
Theo @eq:rn-coordinate-bound, $|x_{k,i} - x_{l,i}| \le \lVert \mathbf{x}_k - \mathbf{x}_l \rVert$, nên mỗi dãy tọa độ $(x_{k,i})_k$ là một dãy số Cauchy. Theo tiêu chuẩn Cauchy của N1 (@thm:cauchy-criterion) nó hội tụ tới một $a_i$ nào đó. Theo @prop:coordinatewise-convergence, $\mathbf{x}_k \to (a_1, \dots, a_n)$.
:::

::: lean prop:top-cauchy-complete
:::

Chương 8 dùng mệnh đề này để tìm ánh xạ ngược của một ánh xạ như giới hạn của một dãy các xấp xỉ, mà không cần biết trước giới hạn.

::: check chk:top-sequences
1. Tìm giới hạn của $\mathbf{x}_k = \big( (k + 1)/(2k), \ (1 - 1/k)^2 \big)$.
2. Dùng dãy để chứng minh rằng tập $\{(x, y) : x^2 + y^2 < 1\}$ không đóng.
:::
