---
title: "Một dạng từ các vết"
source: content/A9-lie-algebras/04-killing-form/01-kill-opening.md
source_hash: "063af171"
translator: agent
reviewed_by: ""
---

## Dạng trên $\mathfrak{sl}_2$

Trong $\mathfrak{sl}_2$ trên một trường $k$ ta dùng cơ sở $e = E_{12}$, $h = E_{11} - E_{22}$, $f = E_{21}$ với $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Trong cơ sở này, theo thứ tự này, cột $j$ của $\operatorname{ad} x$ chứa móc của $x$ với vectơ cơ sở thứ $j$:
$$ \operatorname{ad} e = \begin{bmatrix} 0 & -2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}, \qquad \operatorname{ad} h = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & -2 \end{bmatrix}, \qquad \operatorname{ad} f = \begin{bmatrix} 0 & 0 & 0 \\ -1 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix} . $$
Đặt $\kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$. Vết là tuyến tính và $\operatorname{tr}(ab) = \operatorname{tr}(ba)$, nên $\kappa$ là một dạng song tuyến tính đối xứng. Ta tìm được
$$ \operatorname{ad} e \operatorname{ad} f = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \qquad (\operatorname{ad} h)^2 = \begin{bmatrix} 4 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 4 \end{bmatrix} . $$
Vậy $\kappa(e, f) = 4$ và $\kappa(h, h) = 8$. Các tích $(\operatorname{ad} e)^2$, $(\operatorname{ad} f)^2$, $\operatorname{ad} e \operatorname{ad} h$ và $\operatorname{ad} h \operatorname{ad} f$ có đường chéo bằng không, nên các giá trị khác bằng $0$. Ma trận của $\kappa$ là ma trận của @fig:kill-opening, với định thức $-4 \cdot 8 \cdot 4 = -128$.

Bản thân các ma trận $2 \times 2$ cho một dạng thứ hai, $\operatorname{tr}(xy)$. Nó có $\operatorname{tr}(ef) = 1$ và $\operatorname{tr}(h^2) = 2$, và các giá trị khác của nó trên cơ sở bằng $0$. Vậy $\kappa(x, y) = 4\operatorname{tr}(xy)$ trên toàn bộ $\mathfrak{sl}_2$.

## Cùng dạng ấy trên các đại số giải được

::: example ex:kill-b2 (Dạng trên $\mathfrak{b}_2$)
Cho $\mathfrak{b}_2$ có cơ sở $E_{11}$, $E_{22}$, $E_{12}$ trên một trường $k$. Với $x = x_{11}E_{11} + x_{22}E_{22} + x_{12}E_{12}$,
$$ [x, E_{11}] = -x_{12}E_{12}, \qquad [x, E_{22}] = x_{12}E_{12}, \qquad [x, E_{12}] = (x_{11} - x_{22})E_{12} . $$
Vậy ảnh của $\operatorname{ad} x$ nằm trên đường thẳng của $E_{12}$, và $\operatorname{ad} x \operatorname{ad} y$ nhân $E_{12}$ với $(x_{11} - x_{22})(y_{11} - y_{22})$. Số này là vết:
$$ \kappa(x, y) = (x_{11} - x_{22})(y_{11} - y_{22}) . $$
Ma trận của $\kappa$ có hạng $1$. Căn của nó (@def:form-nondegenerate) là mặt phẳng $x_{11} = x_{22}$, sinh bởi $I$ và $E_{12}$ (@fig:kill-b2).
:::

::: figure fig:kill-b2 {fig=a9-kill-b2 width=0.8}
Trái: ma trận của $\kappa$ trên $\mathfrak{b}_2$ trong cơ sở $E_{11}$, $E_{22}$, $E_{12}$, với bốn phần tử khác không. Phải: mặt phẳng của các tọa độ $x_{11}$ và $x_{22}$. Trên đường thẳng $x_{11} = x_{22}$, tức căn, $\kappa(x, x) = (x_{11} - x_{22})^2$ bằng $0$. Trên mỗi đường mảnh trong hai đường ở hai bên nó bằng $1$.
:::

Trong đại số Heisenberg $\mathfrak{n}_3$, với $x = E_{12}$, $y = E_{23}$, $z = E_{13}$ và một móc duy nhất $[x, y] = z$, mọi ánh xạ $\operatorname{ad} u$ đưa đại số ấy vào đường thẳng của $z$ và đưa $z$ đến $0$. Vậy $\operatorname{ad} u \operatorname{ad} v = 0$ với mọi $u$ và $v$, và $\kappa = 0$.

| Đại số trên $\mathbb{C}$ | số chiều | hạng của $\kappa$ | giải được | nửa đơn |
| --- | --- | --- | --- | --- |
| $\mathfrak{n}_3$ | $3$ | $0$ | có | không |
| $\mathfrak{b}_2$ | $3$ | $1$ | có | không |
| $\mathfrak{sl}_2$ | $3$ | $3$ | không | có |

Dạng này có hạng lớn nhất trên đại số nửa đơn. Điều này dẫn đến câu hỏi của chương: $\kappa$ có thấy được một đại số có nửa đơn hay không? Mục 4.5 trả lời là có trong đặc số $0$.

::: check chk:kill-opening
1. Kiểm tra rằng $(\operatorname{ad} e)^2$ có vết $0$ trên $\mathfrak{sl}_2$, và cho biết phần tử khác không duy nhất của nó.
2. Tìm $\kappa(x, x)$ với $x = e + f$ và với $x = e - f$ trong $\mathfrak{sl}_2$.
3. Đại số với cơ sở $x$, $y$ và móc $[x, y] = y$ có số chiều $2$. Tìm ma trận của $\kappa$.
:::
