---
title: Phạm trù đóng
source: content/F6-category-theory/10-monoidal-closed/06-mcc-closed.md
source_hash: "65b5a690"
translator: agent
reviewed_by: ""
---

Trong $\mathsf{Set}$, một ánh xạ $X \times A \to B$ cũng chính là một ánh xạ $X \to B^A$ (@prop:adj-exponential). Mục này đòi hỏi cùng tính chất đó trong một phạm trù monoidal: hàm tử $- \otimes A$ phải có một liên hợp phải.

## Hom trong

::: definition def:mcc-closed (Phạm trù monoidal đóng)
Một phạm trù monoidal $\mathcal{C}$ là một **phạm trù monoidal đóng** khi với mỗi vật $A$, hàm tử $- \otimes A \colon \mathcal{C} \to \mathcal{C}$ có một liên hợp phải $[A, -]$. Như vậy có các song ánh
$$ \mathcal{C}(X \otimes A, Y) \cong \mathcal{C}(X, [A, Y]) , $$ {#eq:mcc-closed}
tự nhiên theo $X$ và $Y$. Vật $[A, Y]$ là **hom trong** của $A$ và $Y$. Đối đơn vị của phép liên hợp là phép lấy giá trị $\operatorname{ev} \colon [A, Y] \otimes A \to Y$.
:::

::: lean def:mcc-closed
:::

Theo @thm:adj-unique, liên hợp phải là duy nhất sai khác một đẳng cấu duy nhất, nên tính đóng là một tính chất của phạm trù monoidal. Với một cấu xạ $u \colon A' \to A$, chuyển vị của $\operatorname{ev} \circ (1_{[A, Y]} \otimes u) \colon [A, Y] \otimes A' \to Y$ là một cấu xạ $[A, Y] \to [A', Y]$. Vậy hom trong là một hàm tử $\mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathcal{C}$, giống như hàm tử Hom. Mathlib thì đòi một liên hợp phải của $A \otimes -$. Trong một phạm trù monoidal đối xứng, phép bện chuyển dạng này thành dạng kia.

::: theorem thm:mcc-vect-closed (Không gian vectơ là đóng)
Cho $K$ là một trường. Phạm trù monoidal $(\mathsf{Vect}_K, \otimes, K)$ là đóng, với $[V, W] = \operatorname{Hom}(V, W)$, không gian các ánh xạ tuyến tính, và với $\operatorname{ev}(f \otimes v) = f(v)$.
:::

::: proof
Theo tính chất phổ dụng của tích tensor (@thm:tp-universal), các ánh xạ tuyến tính $U \otimes V \to W$ tương ứng với các ánh xạ song tuyến tính $\beta \colon U \times V \to W$, qua $h \mapsto (u, v) \mapsto h(u \otimes v)$. Một ánh xạ $\beta$ là song tuyến tính đúng khi mỗi $\beta(u, -)$ là tuyến tính và $u \mapsto \beta(u, -)$ là một ánh xạ tuyến tính $U \to \operatorname{Hom}(V, W)$. Song ánh hợp thành là
$$ \varphi(h)(u)(v) = h(u \otimes v) . $$
Với các ánh xạ tuyến tính $a \colon U' \to U$ và $k \colon W \to W'$, cả $\varphi(k \circ h \circ (a \otimes 1_V))(u')(v)$ và $(k \circ \varphi(h)(a(u')))(v)$ đều bằng $k(h(a(u') \otimes v))$. Đây là @eq:adj-natural, nên $\varphi$ là một phép liên hợp. Đối đơn vị của nó là $\varphi^{-1}(1_{\operatorname{Hom}(V, W)})$, ánh xạ $f \otimes v \mapsto f(v)$.
:::

::: lean thm:mcc-vect-closed
:::

Cùng chứng minh đó áp dụng được cho các nhóm abel với $\operatorname{Hom}(A, B)$ và cho các môđun trên một vành giao hoán. @fig:mcc-evaluation biểu diễn phép lấy giá trị cho $\mathbb{Q}^2$ dưới dạng một ma trận.

::: figure fig:mcc-evaluation {fig=f6-mcc-evaluation width=0.95}
Cấu xạ lấy giá trị của một vật lũy thừa trong $\mathsf{Set}$ và của hom trong trong $\mathsf{Vect}_{\mathbb{Q}}$. (a) Ánh xạ $\operatorname{ev} \colon Z^Y \times Y \to Z$ với $Y = \{0, 1\}$ và $Z = \{0, 1\}$. Mỗi hàng là một ánh xạ $g \colon Y \to Z$, viết thành cặp $(g(0), g(1))$, và phần tử ở cột $y$ là $\operatorname{ev}(g, y) = g(y)$. (b) Ánh xạ tuyến tính $\operatorname{ev} \colon \operatorname{Hom}(\mathbb{Q}^2, \mathbb{Q}^2) \otimes \mathbb{Q}^2 \to \mathbb{Q}^2$ dưới dạng một ma trận $2 \times 8$. Vectơ cơ sở $E_{ij} \otimes e_k$ đi đến $e_i$ khi $j = k$ và đến $0$ trong trường hợp còn lại, trong đó $E_{ij}$ là ma trận đơn vị cơ sở. Chương trình kiểm tra rằng $\operatorname{ev}(A \otimes v) = A v$ với mọi ma trận nguyên $A$ và mọi vectơ $v$ có các phần tử từ $-2$ đến $2$. Nó kiểm tra trong $\mathsf{Set}$ rằng $f = \operatorname{ev} \circ (\hat{f} \times 1_Y)$ với mọi $16$ ánh xạ $f \colon Y \times Y \to Z$.
:::

Không phải phạm trù monoidal nào cũng đóng. Trong $(\mathsf{Set}, +, \varnothing)$, hàm tử $- + A$ sẽ là một liên hợp trái, và một liên hợp trái bảo toàn đối giới hạn (@thm:adj-preserves-limits), chẳng hạn vật đầu. Nhưng $\varnothing + A \cong A$ không phải vật đầu khi $A$ khác rỗng.

Một tập sắp thứ tự bộ phận có phần tử lớn nhất $1$ và các cận dưới lớn nhất $a \wedge b$ là một phạm trù monoidal, vì trong một tập sắp thứ tự bộ phận mọi biểu đồ đều giao hoán. Nó đóng khi với mọi $a$ và $b$ có một phần tử $a \Rightarrow b$ với
$$ c \wedge a \le b \iff c \le (a \Rightarrow b) . $$
Nếu tập sắp thứ tự bộ phận đó còn có các cận trên nhỏ nhất hữu hạn, thì nó là một đại số Heyting. Trong một đại số Boole, $a \Rightarrow b = \neg a \vee b$. Các tập mở của một không gian lập thành một đại số Heyting, trong đó $U \Rightarrow V$ là phần trong của $(X \setminus U) \cup V$.

## Phạm trù đóng Descartes

Trong $\mathsf{Set}$ và trong một đại số Heyting, tích tensor là tích. Trường hợp này có tên riêng.

::: definition def:mcc-cartesian-closed (Phạm trù đóng Descartes)
Một phạm trù $\mathcal{C}$ có các tích hữu hạn là một **phạm trù đóng Descartes** khi với mỗi vật $A$, hàm tử $- \times A$ có một liên hợp phải. Giá trị $B^A$ của nó tại một vật $B$ là **vật lũy thừa**, và đối đơn vị là $\operatorname{ev} \colon B^A \times A \to B$. Viết tường minh, với mỗi cấu xạ $f \colon X \times A \to B$ có đúng một cấu xạ $\hat{f} \colon X \to B^A$ với
$$ \operatorname{ev} \circ (\hat{f} \times 1_A) = f . $$ {#eq:mcc-transpose}
:::

::: lean def:mcc-cartesian-closed
:::

Dạng tường minh là đối ngẫu của dạng mũi tên phổ dụng của phép liên hợp (@thm:adj-universal-arrows). Vậy một phạm trù đóng Descartes là một phạm trù monoidal đóng có tích tensor là tích.

::: theorem thm:mcc-set-ccc (Tập hợp là đóng Descartes)
Phạm trù $\mathsf{Set}$ là đóng Descartes, với $B^A$ là tập mọi ánh xạ $A \to B$ và $\operatorname{ev}(g, a) = g(a)$.
:::

::: proof
Phần 1 của @prop:adj-exponential cho phép liên hợp $- \times A \dashv (-)^A$ qua $f \mapsto \hat{f}$, trong đó $\hat{f}(x)(a) = f(x, a)$. Theo @eq:adj-transpose, đối đơn vị của nó là chuyển vị của $1_{B^A}$, tức ánh xạ $(g, a) \mapsto g(a)$.
:::

::: lean thm:mcc-set-ccc
:::

@exr:mcc-prove-set-ccc kiểm tra @eq:mcc-transpose theo từng phần tử. Máy tính lưu một ánh xạ giữa các tập hữu hạn dưới dạng bảng các giá trị của nó, và thuật toán chuyển qua lại giữa hai bảng.

::: algorithm alg:mcc-curry (Currying và uncurrying)
1. cho $f$ là bảng của một ánh xạ $X \times Y \to Z$, với $f(x, y)$ ở vị trí $x |Y| + y$
2. với mỗi $x$ trong $X$
3. | đặt $\hat{f}(x)$ là mã $\sum_y f(x, y) |Z|^y$ của ánh xạ $y \mapsto f(x, y)$
4. trả về $\hat{f}$; với phép ngược, liệt kê $\operatorname{ev}(g(x), y)$ với mọi $x$ và $y$
:::

::: lean alg:mcc-curry
:::

```go file=examples/F6/monoidal/monoidal.go region=curry
g := make([]int, nx)
for x := 0; x < nx; x++ {
    g[x] = Code(f[x*ny:(x+1)*ny], nz) // the map y ↦ f(x, y), as an element of Z^Y
}
```

Mã là số $g(0) + g(1) |Z| + g(2) |Z|^2 + \dots$, nên $Z^Y$ là tập $\{0, \dots, |Z|^{|Y|} - 1\}$. Các phép thử kiểm tra rằng `Curry` là nghịch đảo của `Uncurry` trên $81$ ánh xạ của @fig:mcc-curry.

Phạm trù $\mathsf{Cat}$ của các phạm trù nhỏ là đóng Descartes. Lũy thừa $\mathcal{B}^{\mathcal{A}}$ là phạm trù hàm tử $[\mathcal{A}, \mathcal{B}]$ (@def:fnt-functor-category), với $\operatorname{ev}(F, a) = F(a)$ (@exr:mcc-cat-ccc).

## Tiền bó

Các tiền bó trên một phạm trù nhỏ $\mathcal{C}$ (@def:yon-presheaf) là trường hợp thứ ba. Tích của chúng được tính tại từng vật (@thm:lim-pointwise). Giả sử tồn tại một lũy thừa $G^F$. Theo bổ đề Yoneda (@thm:yon-lemma) và phép liên hợp,
$$ G^F(c) \cong \operatorname{Nat}(y(c), G^F) \cong \operatorname{Nat}(y(c) \times F, G) . $$
Vậy chỉ có một ứng viên.

::: theorem thm:mcc-presheaf-ccc (Tiền bó là đóng Descartes)
Cho $\mathcal{C}$ là một phạm trù nhỏ. Phạm trù các tiền bó trên $\mathcal{C}$ là đóng Descartes, với $G^F(c) = \operatorname{Nat}(y(c) \times F, G)$ và $\operatorname{ev}_c(\theta, s) = \theta_c(1_c, s)$. Một cấu xạ $u \colon c' \to c$ tác động trên $G^F$ bởi $\theta \mapsto \theta \circ (y(u) \times 1_F)$.
:::

::: proof
Với $x \in X(c)$, gọi $\tilde{x} \colon y(c) \to X$ là phép biến đổi tự nhiên với $\tilde{x}_c(1_c) = x$ (@thm:yon-lemma). Với $h \colon X \times F \to G$, đặt $\hat{h}_c(x) = h \circ (\tilde{x} \times 1_F)$. Với $g \colon X \to G^F$, đặt $\check{g}_c(x, s) = g_c(x)_c(1_c, s)$. Hai ánh xạ này là nghịch đảo của nhau, theo bổ đề Yoneda, và $\check{g} = \operatorname{ev} \circ (g \times 1_F)$. @exr:mcc-prove-presheaf kiểm tra các chi tiết.
:::

::: lean thm:mcc-presheaf-ccc
:::

Với $\mathcal{C}$ có một vật và một cấu xạ, ta lại được $\mathsf{Set}$. Với một nhóm $H$ xem như một phạm trù, một tiền bó là một tác động phải $x \mapsto x h$ của $H$ lên một tập. Quy tắc $h \cdot x = x h^{-1}$ biến nó thành một tác động trái, nên các tiền bó là các $H$-tập. Lũy thừa của hai $H$-tập là tập mọi ánh xạ giữa chúng, và $h$ tác động trên một ánh xạ $f$ bởi $x \mapsto h f(h^{-1} x)$.

## Không gian tôpô

Phạm trù $\mathsf{Top}$ không đóng Descartes. Chứng minh dùng ánh xạ thương $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Z}$ co các số nguyên lại thành một điểm $\ast$. Nó là bộ đối cân bằng của phép nhúng $\mathbb{Z} \to \mathbb{R}$ và ánh xạ hằng $0$ (@ex:lim-coequalizers).

::: proposition prop:mcc-top-not-ccc (Không gian tôpô không đóng Descartes) {lean="none: chứng minh rằng tích của ánh xạ thương với ánh xạ đồng nhất của tập số hữu tỉ không phải là ánh xạ thương phải dựng một tập mở tường minh là hợp của các thớ, một việc dài"}
Hàm tử $- \times \mathbb{Q} \colon \mathsf{Top} \to \mathsf{Top}$ không có liên hợp phải, vì $q \times 1_{\mathbb{Q}}$ không phải là một ánh xạ thương.
:::

::: proof
Một liên hợp trái bảo toàn bộ đối cân bằng (@thm:adj-preserves-limits). Vậy nếu $- \times \mathbb{Q}$ có một liên hợp phải, thì $q \times 1$ là một bộ đối cân bằng trong $\mathsf{Top}$, và do đó là một ánh xạ thương theo @ex:lim-coequalizers. Ta chỉ cần tìm một tập mở $U \subseteq \mathbb{R} \times \mathbb{Q}$ là hợp của các thớ của $q \times 1$ và có ảnh không mở. Đặt $c_n = \sqrt{2} / (2 n)$ với $n \ge 1$, một số vô tỷ, và đặt
$$ U_n = \{ (x, y) : |x - n| < 1/4 \text{ và } |x - n| < |y - c_n| \} , \qquad U = ((-\infty, 1/2) \times \mathbb{Q}) \cup \bigcup_{n \ge 1} U_n . $$
Mỗi $(n, y)$ với $y$ hữu tỷ thuộc $U_n$, vì $y \ne c_n$. Vậy $U$ chứa $\mathbb{Z} \times \mathbb{Q}$, và $U$ là một hợp của các thớ. Nó mở, vì nó được xác định bởi các bất đẳng thức ngặt.

Ảnh chứa $(\ast, 0)$. Nếu ảnh mở, nó sẽ chứa một tập $V \times ((-\delta, \delta) \cap \mathbb{Q})$ với $V$ mở và $\ast \in V$. Khi đó $q^{-1}(V)$ mở và chứa mỗi số nguyên $n$, nên nó chứa một khoảng $(n - \varepsilon_n, n + \varepsilon_n)$. Chọn $n$ với $c_n < \delta / 2$, và chọn một số hữu tỷ $y$ với $|y - c_n|$ nhỏ hơn $\varepsilon_n$, $1/4$ và $\delta / 2$. Đặt $x = n + |y - c_n|$.

Khi đó $x \in q^{-1}(V)$ và $|y| < \delta$, nên $(q(x), y)$ thuộc ảnh. Nhưng $x$ không phải là số nguyên, nên chính $(x, y)$ phải thuộc $U$. Nó không thuộc $U_n$, vì $|x - n| = |y - c_n|$. Nó không thuộc $U_m$ với $m \ne n$, cũng không thuộc $(-\infty, 1/2) \times \mathbb{Q}$, vì $x \in (n, n + 1/4)$. Mâu thuẫn này cho thấy ảnh không mở.
:::

@fig:mcc-not-ccc vẽ $U$ gần bốn số nguyên.

::: figure fig:mcc-not-ccc {fig=f6-mcc-not-ccc width=0.95}
Tích của một ánh xạ thương với $\mathbb{Q}$ không nhất thiết là một ánh xạ thương, vẽ phác. (a) Ánh xạ thương $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Z}$ co các số nguyên lại thành một điểm $\ast$. Không gian $\mathbb{R}/\mathbb{Z}$ là một bó đường tròn, mỗi đường tròn ứng với một đoạn $[n, n + 1]$. (b) Một tập mở $U$ của $\mathbb{R} \times \mathbb{Q}$ chứa $\mathbb{Z} \times \mathbb{Q}$, vẽ với $n = 1, 2, 3, 4$. Gần $\{n\} \times \mathbb{Q}$, tập $U$ là miền $|x - n| < |y - c_n|$ với $c_n = \sqrt{2}/(2n)$, bị thắt lại tại độ cao vô tỷ $c_n$. Tập $U$ là một hợp của các thớ của $q \times 1$, nhưng ảnh của nó không mở gần $(\ast, 0)$: mỗi dải $|y| < \delta$ chứa các điểm $(x, y)$ với $|y - c_n| \le |x - n| < 1/4$, và các điểm này nằm ngoài $U$. Chương trình kiểm tra bằng số học hữu tỷ chính xác rằng $U$ chứa $\{n\} \times \mathbb{Q}$ tại các độ cao mẫu, và tìm được các điểm như vậy nằm ngoài $U$ với $\delta = 1/2^k$, $k$ lên đến $6$.
:::

Một số không gian vẫn có lũy thừa, nhờ luật mũ của G1.

::: proposition prop:mcc-exponential-law (Không gian compact địa phương có lũy thừa)
Cho $A$ là một không gian Hausdorff compact địa phương. Khi đó $- \times A \colon \mathsf{Top} \to \mathsf{Top}$ có liên hợp phải $C(A, -)$, với tôpô compact-mở, và đối đơn vị của nó là ánh xạ lấy giá trị.
:::

::: proof
Đây là phần 2 của @prop:adj-exponential, vốn dựa trên G1, @thm:fsp-exponential-law. Đối đơn vị gửi $(g, a)$ đến $g(a)$, và nó liên tục theo G1, @thm:fsp-evaluation.
:::

::: lean prop:mcc-exponential-law
:::

Để có một phạm trù đóng Descartes các không gian, các nhà tôpô thay $\mathsf{Top}$ bằng các không gian sinh compact của @exr:lim-compactly-generated, với một tích được điều chỉnh.

## Tích phân phối đối với tổng

::: proposition prop:mcc-distributive (Tính phân phối)
Cho $\mathcal{C}$ là một phạm trù đóng Descartes có các đối tích hữu hạn. Khi đó cấu xạ $(A \times C) + (B \times C) \to (A + B) \times C$ cho bởi $i_1 \times 1_C$ và $i_2 \times 1_C$ là một đẳng cấu, và $0 \times C$ là một vật đầu.
:::

::: proof
Hàm tử $- \times C$ là một liên hợp trái, nên nó bảo toàn đối tích và vật đầu (@thm:adj-preserves-limits). Vậy $(A + B) \times C$ cùng $i_1 \times 1_C$ và $i_2 \times 1_C$ là một đối tích của $A \times C$ và $B \times C$. Cấu xạ trong phát biểu so sánh hai đối tích, nên nó là một đẳng cấu.
:::

::: lean prop:mcc-distributive
:::

Trong một phạm trù có vật không $0$, vật cuối là $0$, nên $C \cong 0 \times C$, và $0 \times C$ sẽ là vật đầu. Vậy $\mathsf{Vect}_K$, $\mathsf{Ab}$ và $\mathsf{Grp}$ không đóng Descartes. Các không gian vectơ đóng đối với $\otimes$, nhưng không đóng đối với tích $\oplus$.

::: check chk:mcc-closed
1. Cho $h \colon K^2 \otimes K^2 \to K$ là ánh xạ tuyến tính với $h(u \otimes v) = u_1 v_1 + u_2 v_2$. Tìm chuyển vị $\varphi(h) \colon K^2 \to \operatorname{Hom}(K^2, K)$ của nó.
2. Cho $f \colon \{0, 1, 2\} \times \{0, 1\} \to \{0, 1, 2\}$ là $f(x, a) = x + a \bmod 3$. Viết $\hat{f}(x)$ thành một cặp với mỗi $x$.
3. Trong đại số Heyting các tập mở của $\mathbb{R}$, tìm $U \Rightarrow \varnothing$ với $U = (0, \infty)$, và kiểm tra rằng $U \cup (U \Rightarrow \varnothing) \ne \mathbb{R}$.
:::
