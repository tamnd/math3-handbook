---
title: "Toán tử hình dạng"
source: content/G3-curves-and-surfaces/05-gauss-map/02-gmap-shape-operator.md
source_hash: "3461d197"
translator: agent
reviewed_by: ""
---

Vi phân của ánh xạ Gauss là một ánh xạ tuyến tính từ mỗi mặt phẳng tiếp xúc vào chính nó. Sau khi đổi dấu, nó trở thành đối tượng chính của chương này. Dấu được chọn sao cho một mặt uốn cong về phía pháp tuyến của nó nhận các số dương.

## Toán tử hình dạng là tự liên hợp

::: definition def:gmap-shape-operator (Toán tử hình dạng)
Cho $S$ là một mặt chính quy được định hướng với ánh xạ Gauss $\mathbf{N}$, và cho $\mathbf{p} \in S$. **Toán tử hình dạng** của $S$ tại $\mathbf{p}$ là ánh xạ tuyến tính
$$ W_{\mathbf{p}} = -d\mathbf{N}_{\mathbf{p}} \colon T_{\mathbf{p}}S \to T_{\mathbf{p}}S . $$
Nó còn được gọi là [ánh xạ Weingarten]{.idx}. Trong một bản đồ, $W(\mathbf{x}_u) = -\mathbf{N}_u$ và $W(\mathbf{x}_v) = -\mathbf{N}_v$.
:::

::: lean def:gmap-shape-operator
:::

Khi ta đổi định hướng, $\mathbf{N}$ và $W_{\mathbf{p}}$ đổi dấu. Mặt phẳng tiếp xúc mang tích trong của $\mathbb{R}^3$, tức dạng cơ bản thứ nhất của Chương 4. Đối với tích trong này, toán tử hình dạng là [[self-adjoint-operator|tự liên hợp]] (@def:cip-self-adjoint).

::: theorem thm:gmap-self-adjoint (Toán tử hình dạng là tự liên hợp)
Với mọi $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$,
$$ \langle W_{\mathbf{p}}(\mathbf{w}_1), \mathbf{w}_2 \rangle = \langle \mathbf{w}_1, W_{\mathbf{p}}(\mathbf{w}_2) \rangle . $$
:::

::: proof
Lấy một bản đồ $\mathbf{x}$ với $\mathbf{x}(u_0, v_0) = \mathbf{p}$. Cả hai vế đều song tuyến tính theo $(\mathbf{w}_1, \mathbf{w}_2)$, và $\mathbf{x}_u$, $\mathbf{x}_v$ là một cơ sở của $T_{\mathbf{p}}S$. Vậy chỉ cần chứng minh $\langle W(\mathbf{x}_u), \mathbf{x}_v \rangle = \langle \mathbf{x}_u, W(\mathbf{x}_v) \rangle$, tức là $\langle \mathbf{N}_u, \mathbf{x}_v \rangle = \langle \mathbf{x}_u, \mathbf{N}_v \rangle$. Pháp tuyến trực giao với mặt phẳng tiếp xúc, nên $\langle \mathbf{N}, \mathbf{x}_u \rangle = 0$ và $\langle \mathbf{N}, \mathbf{x}_v \rangle = 0$ trên toàn miền. Lấy đạo hàm đẳng thức thứ nhất theo $v$ và đẳng thức thứ hai theo $u$ ta được
$$ \langle \mathbf{N}_v, \mathbf{x}_u \rangle + \langle \mathbf{N}, \mathbf{x}_{uv} \rangle = 0 , \qquad \langle \mathbf{N}_u, \mathbf{x}_v \rangle + \langle \mathbf{N}, \mathbf{x}_{vu} \rangle = 0 . $$
Bản đồ là trơn, nên $\mathbf{x}_{uv} = \mathbf{x}_{vu}$ theo @thm:schwarz. Trừ hai đẳng thức cho nhau.
:::

::: lean thm:gmap-self-adjoint
:::

## Dạng cơ bản thứ hai

Một ánh xạ tự liên hợp $W$ của một không gian tích trong cho [[quadratic-form|dạng toàn phương]] $\mathbf{w} \mapsto \langle W\mathbf{w}, \mathbf{w} \rangle$ (@def:quadratic-form), và dạng này xác định ánh xạ.

::: definition def:gmap-second-form (Dạng cơ bản thứ hai)
**Dạng cơ bản thứ hai** của $S$ tại $\mathbf{p}$ là dạng toàn phương trên $T_{\mathbf{p}}S$
$$ II_{\mathbf{p}}(\mathbf{w}) = \langle W_{\mathbf{p}}(\mathbf{w}), \mathbf{w} \rangle = -\langle d\mathbf{N}_{\mathbf{p}}(\mathbf{w}), \mathbf{w} \rangle . $$
:::

::: lean def:gmap-second-form
:::

Giống như $W_{\mathbf{p}}$, dạng $II_{\mathbf{p}}$ đổi dấu theo định hướng. Dạng cơ bản thứ nhất $I_{\mathbf{p}}$ đo các vectơ tiếp xúc, còn $II_{\mathbf{p}}$ đo cách pháp tuyến quay dọc theo chúng. Trong một bản đồ, dạng thứ hai có ba hệ số, giống như dạng thứ nhất.

::: lemma lem:gmap-second-form-coefficients (Các hệ số của dạng thứ hai)
Trong một bản đồ $\mathbf{x}$ với pháp tuyến bản đồ $\mathbf{N}$, đặt
$$ e = \langle \mathbf{N}, \mathbf{x}_{uu} \rangle , \qquad f = \langle \mathbf{N}, \mathbf{x}_{uv} \rangle , \qquad g = \langle \mathbf{N}, \mathbf{x}_{vv} \rangle . $$ {#eq:gmap-efg}
Khi đó $e = -\langle \mathbf{N}_u, \mathbf{x}_u \rangle$, $f = -\langle \mathbf{N}_u, \mathbf{x}_v \rangle = -\langle \mathbf{N}_v, \mathbf{x}_u \rangle$, $g = -\langle \mathbf{N}_v, \mathbf{x}_v \rangle$, và
$$ II_{\mathbf{p}}(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = e\,a^2 + 2f\,ab + g\,b^2 = \begin{pmatrix} a & b \end{pmatrix} B \begin{pmatrix} a \\ b \end{pmatrix} , \qquad B = \begin{pmatrix} e & f \\ f & g \end{pmatrix} . $$ {#eq:gmap-matrix}
:::

::: proof
Đạo hàm của $\langle \mathbf{N}, \mathbf{x}_u \rangle = 0$ theo $u$ là $\langle \mathbf{N}_u, \mathbf{x}_u \rangle + \langle \mathbf{N}, \mathbf{x}_{uu} \rangle = 0$, và điều này cho $e$. Các công thức cho $f$ là các đẳng thức trong chứng minh của @thm:gmap-self-adjoint, và đạo hàm của $\langle \mathbf{N}, \mathbf{x}_v \rangle = 0$ theo $v$ cho $g$. Cuối cùng,
$$ II(a\,\mathbf{x}_u + b\,\mathbf{x}_v) = -\langle a\,\mathbf{N}_u + b\,\mathbf{N}_v, \ a\,\mathbf{x}_u + b\,\mathbf{x}_v \rangle = e\,a^2 + 2f\,ab + g\,b^2 . $$
:::

::: lean lem:gmap-second-form-coefficients
:::

Gauss viết dạng thứ hai bằng các chữ $D$, $D'$, $D''$, và nhiều sách viết $L$, $M$, $N$. Chúng ta theo do Carmo với $e$, $f$, $g$ [@docarmo2016]. Ma trận $M$ của @eq:ffm-matrix và ma trận $B$ đều đối xứng, nhưng chỉ $M$ là xác định dương.

## Dạng thứ hai như một độ cao

Dạng cơ bản thứ hai có một ý nghĩa trực tiếp: nó đo mặt nhô lên cao bao nhiêu so với mặt phẳng tiếp xúc của nó.

::: proposition prop:gmap-height (Dạng thứ hai là ma trận Hesse của độ cao)
Chọn tọa độ sao cho $\mathbf{p} = \mathbf{0}$, $T_{\mathbf{p}}S$ là mặt phẳng $xy$ và $\mathbf{N}(\mathbf{p}) = (0, 0, 1)$. Gần $\mathbf{p}$, mặt là một đồ thị $z = h(x, y)$ với $h(0, 0) = 0$ và $\nabla h(0, 0) = \mathbf{0}$, và với $\mathbf{w} = (a, b, 0) \in T_{\mathbf{p}}S$,
$$ II_{\mathbf{p}}(\mathbf{w}) = \begin{pmatrix} a & b \end{pmatrix} \operatorname{Hess} h(0, 0) \begin{pmatrix} a \\ b \end{pmatrix} , \qquad h(a, b) = \tfrac{1}{2}\, II_{\mathbf{p}}(\mathbf{w}) + o(a^2 + b^2) . $$ {#eq:gmap-height}
:::

::: proof
Theo @prop:rsf-local-graph, một lân cận của $\mathbf{p}$ là một đồ thị trên mặt phẳng tiếp xúc, nên nó là một đồ thị $z = h(x, y)$ với $h(0, 0) = 0$. Mặt phẳng $z = 0$ tiếp xúc tại $\mathbf{0}$, nên $\nabla h(0, 0) = \mathbf{0}$. Bản đồ $\mathbf{x}(x, y) = (x, y, h(x, y))$ có $\mathbf{x}_x \times \mathbf{x}_y = (-h_x, -h_y, 1)$, bằng $(0, 0, 1)$ tại gốc tọa độ. Vậy pháp tuyến bản đồ phù hợp với định hướng đã cho tại $\mathbf{p}$. Vì $\mathbf{x}_{xx} = (0, 0, h_{xx})$, $\mathbf{x}_{xy} = (0, 0, h_{xy})$ và $\mathbf{x}_{yy} = (0, 0, h_{yy})$, @eq:gmap-efg cho $e = h_{xx}$, $f = h_{xy}$, $g = h_{yy}$ tại gốc tọa độ. Vậy $B$ là [[hessian-matrix|ma trận Hesse]] của $h$ tại $(0, 0)$ (@def:hessian), và tại đó $\mathbf{x}_x$, $\mathbf{x}_y$ là $(1, 0, 0)$, $(0, 1, 0)$. Khẳng định thứ hai là công thức Taylor cấp hai (@thm:taylor-second-order-rn), vì $h$ và gradient của nó triệt tiêu tại gốc tọa độ.
:::

Vậy đến cấp hai, mặt là đồ thị của $\frac{1}{2} II_{\mathbf{p}}$ trên mặt phẳng tiếp xúc của nó. Khi $II_{\mathbf{p}}(\mathbf{w}) > 0$, mặt nhô lên về phía $\mathbf{N}$ theo phương $\mathbf{w}$, và khi $II_{\mathbf{p}}(\mathbf{w}) < 0$, nó hạ xuống, ra xa $\mathbf{N}$.

::: example ex:gmap-forms (Mặt phẳng, mặt cầu, mặt trụ và mặt yên ngựa)
1. Trên một mặt phẳng, $\mathbf{N}$ không đổi, nên $W = 0$ và $II = 0$.
2. Trên mặt cầu bán kính $r$ với pháp tuyến hướng ra ngoài, $d\mathbf{N} = \frac{1}{r}\,\mathrm{id}$, nên $W = -\frac{1}{r}\,\mathrm{id}$ và $II(\mathbf{w}) = -\lVert \mathbf{w} \rVert^2/r$. Với pháp tuyến hướng vào trong, $II(\mathbf{w}) = \lVert \mathbf{w} \rVert^2/r$. Trong bản đồ @eq:rsf-spherical, pháp tuyến bản đồ là $\mathbf{x}_\theta \times \mathbf{x}_\varphi = \cos\varphi\,\mathbf{x}$, tức pháp tuyến hướng ra ngoài, và mặt cầu đơn vị có $e = -\cos^2\varphi$, $f = 0$, $g = -1$.
3. Mặt trụ $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ có $\mathbf{x}_u \times \mathbf{x}_v = (r\cos u, r\sin u, 0)$, nên $\mathbf{N} = (\cos u, \sin u, 0)$ hướng ra ngoài. Từ $\mathbf{x}_{uu} = (-r\cos u, -r\sin u, 0)$ và $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$ ta được $e = -r$ và $f = g = 0$. Vectơ đơn vị $\mathbf{x}_u/r$ có $II = -1/r$, và phương đường sinh $\mathbf{x}_v$ có $II = 0$.
4. Mặt yên ngựa $z = xy$ tại gốc tọa độ ở vị trí của @prop:gmap-height với $h = xy$. Ma trận Hesse của nó có các phần tử $0, 1, 1, 0$, nên $II_{\mathbf{0}}(a, b, 0) = 2ab$. Nó dương trên đường chéo $a = b$ và âm trên $a = -b$.
:::

::: check chk:gmap-shape-operator
1. Tìm $e$, $f$, $g$ tại gốc tọa độ cho đồ thị $z = 3x^2 - xy + y^2$.
2. Chứng minh rằng ma trận $B$ của mặt cầu bán kính $r$ trong bản đồ $r\,\mathbf{x}(\theta, \varphi)$ bằng $-1/r$ nhân với ma trận $M$ của dạng cơ bản thứ nhất của nó.
:::
