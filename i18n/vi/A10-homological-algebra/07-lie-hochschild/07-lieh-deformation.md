---
title: "Biến dạng"
source: content/A10-homological-algebra/07-lie-hochschild/07-lieh-deformation.md
source_hash: "fd72d04c"
translator: agent
reviewed_by: ""
---

## Mở rộng có bình phương bằng không

Cho $A$ là một đại số trên $k$ và $M$ là một $A$-song môđun. Một **mở rộng có bình phương bằng $0$** của $A$ bởi $M$ là một đại số $E$ với một đồng cấu toàn ánh $p\colon E \to A$, có hạt nhân là $M$ với $M \cdot M = 0$, sao cho $p(e)m = em$ và $mp(e) = me$ với $e \in E$ và $m \in M$. Phép tương đương là một đẳng cấu là đồng nhất trên $M$ và trên $A$. Mở rộng *chẻ ra* khi có một đồng cấu đại số $s\colon A \to E$ với $ps = 1$.

::: theorem thm:lieh-square-zero (Mở rộng có bình phương bằng $0$ và $HH^2$) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Chọn một lát cắt tuyến tính $s$ của $p$ và đặt $f(a, b) = s(a)s(b) - s(ab) \in M$. Ánh xạ $E \mapsto [f]$ là một song ánh từ các lớp tương đương của các mở rộng có bình phương bằng $0$ của $A$ bởi $M$ đến $HH^2(A, M)$. Một mở rộng chẻ ra đúng khi lớp của nó là $0$.
:::

::: proof
Với một ánh xạ song tuyến tính $f\colon A \times A \to M$, lấy trên $M \oplus A$ tích
$$ (m, a)(n, b) = (mb + an + f(a, b), \, ab) . $$ {#eq:lieh-product}
Trong $\big((m, a)(n, b)\big)(l, c) - (m, a)\big((n, b)(l, c)\big)$, các số hạng chứa $m, n, l$ triệt tiêu, và phần còn lại trong $M$ là
$$ f(a, b)c + f(ab, c) - a f(b, c) - f(a, bc) = -(bf)(a, b, c) . $$ {#eq:lieh-associator}
Vậy tích có tính kết hợp đúng khi $bf = 0$. Trong trường hợp này, $bf = 0$ tại $(1, 1, a)$ và $(a, 1, 1)$ cho $f(1, a) = f(1, 1)a$ và $f(a, 1) = af(1, 1)$, nên $(-f(1, 1), 1)$ là một phần tử đơn vị. Vậy ta có một mở rộng có bình phương bằng $0$, ký hiệu $E_f$.

Phần còn lại như trong @thm:lieh-extensions. Một lát cắt $s$ cho một đẳng cấu của $E$ với $E_f$. Một lát cắt khác $s + h$ cho
$$ f'(a, b) = f(a, b) + a h(b) - h(ab) + h(a) b , $$
vì $h(a)h(b) = 0$. Đây là $f + bh$. Hai mở rộng với $f' = f + bh$ là tương đương. Mở rộng chẻ ra đúng khi $f = 0$ với một lát cắt nào đó, vì khi đó $s(1)$ là phần tử đơn vị $(0, 1)$ của $E_0$.
:::

## Các tích phụ thuộc vào một tham số

::: definition def:lieh-deformation (Biến dạng) {lean="none: Mathlib không có các biến dạng cấp một của một đại số"}
Một **biến dạng cấp một** của $A$ là một tích kết hợp trên $A[t]/(t^2) = A \oplus At$ song tuyến tính trên $k[t]/(t^2)$ và là tích của $A$ modulo $t$. Hai biến dạng là *tương đương* khi một song ánh $k[t]/(t^2)$-tuyến tính $A[t]/(t^2) \to A[t]/(t^2)$ là đồng nhất modulo $t$ đưa tích này đến tích kia. Tương tự, một *biến dạng hình thức* là một tích trên các chuỗi lũy thừa $A[[t]]$ trên $k[[t]]$.
:::

Một tích song tuyến tính trên $k[t]/(t^2)$ được xác định bởi các giá trị của nó trên $A$. Chúng là $a \ast b = ab + t\,m_1(a, b)$, như trong @eq:lieh-opening.

::: theorem thm:lieh-deformation (Biến dạng cấp một và $HH^2$) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Ánh xạ đưa $\ast$ đến lớp của $m_1$ là một song ánh từ các lớp tương đương của các biến dạng cấp một của $A$ đến $HH^2(A)$.
:::

::: proof
Theo @eq:lieh-opening-cocycle, tích có tính kết hợp đúng khi $bm_1 = 0$. Một phép tương đương có dạng $\varphi(a) = a + t\varphi_1(a)$ với một ánh xạ tuyến tính $\varphi_1\colon A \to A$. Cho $\varphi$ đưa tích với $m_1'$ đến tích với $m_1$. Hệ số của $t$ trong $\varphi(a \ast' b) = \varphi(a) \ast \varphi(b)$ cho
$$ m_1'(a, b) + \varphi_1(ab) = m_1(a, b) + a\varphi_1(b) + \varphi_1(a)b , $$ {#eq:lieh-equivalence}
tức là $m_1' = m_1 + b\varphi_1$ với vi phân $b$.
:::

::: example ex:lieh-opening-answer (Câu hỏi mở đầu)
Với $A = k[x]/(x^2)$, cho $\ast$ là tích với $x \ast x = t$. Phần mở đầu đã chỉ ra rằng $m_1$ của nó không là một đối bờ. Vậy lớp của nó trong $HH^2(A)$ khác $0$. @fig:lieh-table cho thấy các bảng của các đại số. Với $A = M_2(k)$, ta có $HH^2(A) = 0$ theo @thm:lieh-separable và @ex:lieh-separable. Vậy mọi biến dạng cấp một của $M_2(k)$ tương đương với biến dạng có $m_1 = 0$.
:::

::: figure fig:lieh-table {fig=a10-lieh-table width=0.95}
Các bảng nhân của $k[x]/(x^2)$, của biến dạng của nó với $x^2 = t$, và của $k \times k$ trong cơ sở $1$ và $x = (1, -1)$, với $2 \neq 0$ trong $k$.
:::

## Cản trở

Giả sử một tích $\ast$ trên $A[t]/(t^{n+1})$ có tính kết hợp, với các ánh xạ $m_1, \dots, m_n$. Đọc cùng công thức đó modulo $t^{n+2}$. Khi đó *hiệu kết hợp* $(a \ast b) \ast c - a \ast (b \ast c)$ là $t^{n+1}o(a, b, c)$ với
$$ o(a, b, c) = \sum_{i=1}^{n} \big( m_i(m_{n+1-i}(a, b), c) - m_i(a, m_{n+1-i}(b, c)) \big) . $$ {#eq:lieh-obstruction}

::: theorem thm:lieh-obstruction (Lớp cản trở) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Ánh xạ $o$ là một đối chu trình trong $C^3(A, A)$. Một ánh xạ song tuyến tính $m_{n+1}$ làm cho $\ast + t^{n+1}m_{n+1}$ có tính kết hợp modulo $t^{n+2}$ đúng khi $bm_{n+1} = o$. Vậy biến dạng mở rộng lên $A[t]/(t^{n+2})$ đúng khi **lớp cản trở** $[o] \in HH^3(A)$ là $0$.
:::

::: proof
Viết $\operatorname{as}(a, b, c) = (a \ast b) \ast c - a \ast (b \ast c)$. Với mọi tích song tuyến tính,
$$ \begin{aligned} & a \ast \operatorname{as}(b, c, d) - \operatorname{as}(a \ast b, c, d) + \operatorname{as}(a, b \ast c, d) \\ & \quad - \operatorname{as}(a, b, c \ast d) + \operatorname{as}(a, b, c) \ast d = 0 , \end{aligned} $$ {#eq:lieh-pentagon}
vì mỗi tích trong năm tích của $a, b, c, d$ xuất hiện hai lần, với dấu ngược nhau (@fig:lieh-associativity). Ở đây $\operatorname{as} = t^{n+1}o$ và $t^{n+2} = 0$. Vậy trong @eq:lieh-pentagon chỉ tích của $A$ có vai trò, và vế trái là $t^{n+1}(bo)(a, b, c, d)$. Do đó $bo = 0$. Theo @eq:lieh-associator với $f = m_{n+1}$, số hạng mới thay đổi hiệu kết hợp một lượng $-t^{n+1}bm_{n+1}$.
:::

::: figure fig:lieh-associativity {fig=a10-lieh-associativity width=0.85}
Năm tích của bốn phần tử. Mỗi cạnh của ngũ giác là một lần dùng luật kết hợp, và nhãn của nó là hiệu kết hợp đo độ lệch. Tổng quanh ngũ giác, có dấu, là @eq:lieh-pentagon.
:::

::: corollary cor:lieh-rigid (Các đại số cứng) {lean="none: phát biểu dùng đối đồng điều Hochschild, mà Mathlib không có"}
Nếu $HH^2(A) = 0$, thì mọi biến dạng hình thức của $A$ tương đương với tích của $A[[t]]$ có mọi $m_i = 0$. Nếu $HH^3(A) = 0$, thì mọi biến dạng cấp một mở rộng thành một biến dạng hình thức.
:::

::: proof
Khẳng định thứ hai suy ra từ @thm:lieh-obstruction, lần lượt theo từng lũy thừa của $t$. Với khẳng định thứ nhất, cho $m_1 = \dots = m_{n-1} = 0$. Hệ số của $t^n$ trong luật kết hợp cho $bm_n = 0$, nên $m_n = b\psi$ với một ánh xạ tuyến tính $\psi$. Như trong @eq:lieh-equivalence, song ánh $a \mapsto a + t^n\psi(a)$ đưa tích đến một tích với $m_1 = \dots = m_n = 0$. Trong hợp thành của các song ánh này với $n = 1, 2, \dots$, chỉ hữu hạn song ánh có vai trò với mỗi hệ số, nên hợp thành tồn tại.
:::

Vậy $M_2(k)$ không chuyển động, và không đại số tách được nào chuyển động.

## Định lý chính của Wedderburn

Cho $A$ có số chiều hữu hạn trên $k$, với căn Jacobson $J = \operatorname{rad} A$. Khi đó $J$ là lũy linh (@thm:jrad-artinian-nilpotent), và $A/J$ là nửa đơn.

::: theorem thm:lieh-wedderburn (Định lý chính của Wedderburn) {lean="none: chứng minh cần định lý chính của Wedderburn, mà Mathlib không có"}
Cho $A$ là một đại số có số chiều hữu hạn với $A/J$ tách được. Khi đó $A$ có một đại số con $S$ với $A = S \oplus J$ như các không gian vectơ. Vậy $S \cong A/J$.
:::

::: proof
Đặt $S_0 = A/J$. Ta tìm các đồng cấu đại số $\sigma_n\colon S_0 \to A/J^n$ là đồng nhất modulo $J$. Lấy $\sigma_1 = 1$. Cho trước $\sigma_n$ với $n \geq 1$, đặt
$$ E = \{(e, x) \in A/J^{n+1} \times S_0 : e \text{ và } \sigma_n(x) \text{ trùng nhau trong } A/J^n\} . $$
Phép chiếu $E \to S_0$ là toàn ánh. Hạt nhân của nó là $M = J^n/J^{n+1}$, và $M \cdot M = 0$ vì $2n \geq n + 1$. Vậy $E$ là một mở rộng có bình phương bằng $0$ của $S_0$. Vì $S_0$ là tách được, $HH^2(S_0, M) = 0$, và $E$ chẻ ra theo @thm:lieh-square-zero. Phép chẻ $S_0 \to E$ rồi đến $E \to A/J^{n+1}$ cho $\sigma_{n+1}$ (@fig:lieh-wedderburn).

Với $J^n = 0$, ta có $\sigma_n\colon S_0 \to A$ với $\pi\sigma_n = 1$, trong đó $\pi\colon A \to A/J$. Lấy $S = \sigma_n(S_0)$.
:::

::: figure fig:lieh-wedderburn {fig=a10-lieh-wedderburn width=0.9}
Phép nâng $A/J$ qua các lũy thừa của căn. Mỗi bước sang phải có hạt nhân $J^n/J^{n+1}$ với bình phương $0$. Cản trở đối với mũi tên nét đứt tiếp theo là một lớp trong $HH^2(A/J, J^n/J^{n+1})$, và nhóm này là $0$.
:::

::: example ex:lieh-wedderburn (Một lựa chọn, và một trường hợp sai)
1. Trong đại số các ma trận $2 \times 2$ tam giác trên, $J = kE_{12}$. Với mỗi $c \in k$, các phần tử $1$ và $E_{11} + cE_{12}$ sinh ra một đại số con $S_c \cong k \times k$ với $A = S_c \oplus J$. Vậy $S$ không duy nhất.
2. Cho $k$ có đặc số $p$, cho $t \in k$ không có căn bậc $p$ trong $k$, và lấy $A = k[x]/((x^p - t)^2)$. Ở đây $J = (x^p - t)$, và $A/J$ là trường $K$ của @ex:lieh-separable. Một đại số con $S \cong K$ với $A = S \oplus J$ có một phần tử $y = x + (x^p - t)g$ với $y^p = t$. Nhưng $y^p = x^p + (x^p - t)^pg^p = x^p$, vì $p \geq 2$. Vì $x^p \neq t$ trong $A$, không có $S$ như vậy.
:::

::: check chk:lieh-deformation
1. Chỉ ra rằng $A \oplus M$ với $f = 0$ là một đại số có phần tử đơn vị.
2. Cho $m_1$ là một đối chu trình với $m_1(m_1(a, b), c) = m_1(a, m_1(b, c))$ với mọi $a, b, c$. Nó cho biến dạng nào của $A$?
3. Tìm mọi biến dạng cấp một của $k$, sai khác một phép tương đương.
:::
