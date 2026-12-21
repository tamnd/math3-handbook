---
title: "Các hàm trên xích"
source: content/G5-algebraic-topology/09-cohomology/01-coh-examples.md
source_hash: "bdac137a"
translator: agent
reviewed_by: ""
---

Mục này giải bài toán ở phần mở đầu chương, và chuyển lời giải đó thành ngôn ngữ của đối xích và đối biên.

## Một bài toán trên đồ thị

Cho $\mathcal{K}$ là phức đơn hình với các đỉnh $0, 1, \ldots, 5$ và sáu tam giác
$$ \{0, 1, 3\}, \quad \{1, 3, 4\}, \quad \{1, 2, 4\}, \quad \{2, 4, 5\}, \quad \{0, 2, 5\}, \quad \{0, 3, 5\} , $$ {#eq:coh-annulus}
cùng mọi cạnh và đỉnh của chúng (@fig:coh-opening). Tam giác ngoài $0, 1, 2$ và tam giác trong $3, 4, 5$ không được tô kín, nên không gian $|\mathcal{K}|$ là một hình vành khăn. Ta định hướng mỗi cạnh từ đỉnh nhỏ hơn tới đỉnh lớn hơn, và viết $[u, v]$ cho cạnh với $u < v$.

Đặt một số $f([u, v])$ trên mỗi cạnh. Đi quanh một đường đóng gồm các cạnh, cộng $f$ của mỗi cạnh mà ta đi theo chiều mũi tên của nó, và trừ $f$ của mỗi cạnh mà ta đi ngược chiều mũi tên. Ta gọi kết quả là tổng của $f$ quanh đường đó. Trong @fig:coh-opening các giá trị là
$$ f([0,1]) = 2, \ f([1,2]) = -1, \ f([0,2]) = 2, \ f([3,4]) = 2, \ f([4,5]) = -3, \ f([3,5]) = 0 , $$
trên hai tam giác của biên, và trên sáu cạnh nằm giữa chúng
$$ f([0,3]) = 1, \ f([1,3]) = -1, \ f([1,4]) = 1, \ f([2,4]) = 2, \ f([2,5]) = -1, \ f([0,5]) = 1 . $$
Quanh tam giác $\{0, 1, 3\}$ tổng là $f([0,1]) + f([1,3]) - f([0,3]) = 2 - 1 - 1 = 0$, và năm tam giác còn lại cũng cho $0$.

Liệu $f$ có phải là một hiệu các giá trị tại các đỉnh không? Tức là, có một hàm $g$ trên các đỉnh với $f([u, v]) = g(v) - g(u)$ cho mỗi cạnh không? Một $f$ như vậy có tổng $0$ quanh mọi đường đóng, vì các giá trị của $g$ triệt tiêu theo từng cặp. Nhưng quanh tam giác trong,
$$ f([3,4]) + f([4,5]) - f([3,5]) = 2 - 3 - 0 = -1 \ne 0 . $$
Vậy không có $g$ nào như vậy. Lý do là cái lỗ: tam giác trong là một chu trình không bao biên của một xích tam giác nào.

## Đối xích và đối biên

Các xích đơn hình của $\mathcal{K}$ là các nhóm abel tự do $C_n$ trên các đơn hình $n$ chiều, với biên $\partial$ của Chương 6 (@def:shom-chain-complex). Một hàm $f$ trên các cạnh mở rộng tuyến tính thành một đồng cấu $f \colon C_1 \to \mathbb{Z}$. Tổng của $f$ quanh một đường đóng là $f(z)$, với chu trình $1$ chiều $z$ của đường đó. Điều kiện trên các tam giác nói rằng $f(\partial \sigma) = 0$ với mỗi tam giác $\sigma$.

Tổng quát, một *đối xích bậc $n$* của một phức xích $C$ với giá trị trong một nhóm abel $G$ là một đồng cấu $\varphi \colon C_n \to G$. Trên một phức có cơ sở gồm các đơn hình, nó chính là một hàm từ các đơn hình $n$ chiều vào $G$. *Đối biên* của $\varphi$ là đối xích bậc $(n + 1)$
$$ \delta \varphi = \varphi \circ \partial_{n+1} , \qquad (\delta \varphi)(\sigma) = \varphi(\partial \sigma) . $$ {#eq:coh-coboundary}
Với một đối xích bậc $0$ là $g$, tức một hàm trên các đỉnh, công thức này cho $(\delta g)([u, v]) = g(v) - g(u)$. Với một đối xích bậc $1$ là $f$ và một tam giác $[u, v, w]$ với $u < v < w$, nó cho
$$ (\delta f)([u, v, w]) = f([v, w]) - f([u, w]) + f([u, v]) , $$
tức tổng của $f$ quanh tam giác. @fig:coh-coboundary cho thấy cả hai bước trên một tam giác.

::: figure fig:coh-coboundary {fig=g5-coh-coboundary width=0.85}
Đối biên trên một tam giác. (a) Một hàm $g$ trên các đỉnh. (b) Đối biên $\delta g$ của nó trên các cạnh, bằng giá trị tại đầu mũi tên trừ giá trị tại gốc. (c) Giá trị của $\delta \delta g$ trên tam giác, tức tổng của $\delta g$ quanh nó, bằng $0$.
:::

Vì $\partial \partial = 0$, ta có $\delta \delta \varphi = \varphi \circ \partial \circ \partial = 0$. Một đối xích $\varphi$ với $\delta \varphi = 0$ là một *đối chu trình*, và một đối xích có dạng $\delta \psi$ là một *đối biên*. Trong ngôn ngữ này bài toán mở đầu được phát biểu như sau: $f$ là một đối chu trình bậc $1$ của $\mathcal{K}$, và nó không phải là một đối biên. Mục 9.4 định nghĩa thương, tức nhóm đối đồng điều.

Giá trị của một đối chu trình trên một chu trình chỉ phụ thuộc vào lớp của cả hai. Nếu $z = z' + \partial c$, thì $f(z) = f(z') + (\delta f)(c) = f(z')$. Nếu $f = f' + \delta g$, thì $f(z) = f'(z) + g(\partial z) = f'(z)$.

## Định luật điện áp Kirchhoff

Một mạng điện là một đồ thị với một độ sụt áp $v(e)$ trên mỗi cạnh $e$, đo theo chiều mũi tên của nó. Định luật điện áp Kirchhoff nói rằng tổng các độ sụt áp quanh mỗi đường đóng bằng $0$. Khi đó tổng $g(x)$ của các độ sụt áp dọc một đường từ một đỉnh cố định tới $x$ không phụ thuộc vào đường đi, nên $v = \delta g$ là đối biên của thế $g$.

Điều kiện đối chu trình $\delta v = 0$ yếu hơn: trên phức của @eq:coh-annulus nó chỉ là định luật cho các tam giác. Một điện áp thỏa mãn điều kiện đó vẫn có thể cho độ sụt áp $-1$ quanh cái lỗ.

::: check chk:coh-examples
1. Cho $g$ là hàm trên các đỉnh của $\mathcal{K}$ với $g(0) = 0$, $g(1) = 2$, $g(2) = g(3) = 1$, $g(4) = 3$ và $g(5) = 0$. Hãy tính $\delta g$ trên sáu cạnh của hai tam giác biên.
2. Cho $f$ là một đối chu trình bậc $1$ của một đồ thị không có tam giác. Điều kiện $\delta f = 0$ nói gì?
3. Hãy chứng tỏ rằng mọi đối chu trình bậc $1$ của biên một tứ diện, với bốn tam giác của nó, đều là một đối biên.
:::
