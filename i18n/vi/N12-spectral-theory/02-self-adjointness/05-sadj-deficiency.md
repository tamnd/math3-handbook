---
title: "Chỉ số khuyết"
source: content/N12-spectral-theory/02-self-adjointness/05-sadj-deficiency.md
source_hash: "9eef0628"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn cơ bản nói rằng một toán tử đối xứng đóng là tự liên hợp khi hai hạt nhân của $A^* \mp i$ là $0$. Khi chúng không là $0$, kích thước của chúng đo xem $A$ cách tính tự liên hợp bao xa.

::: definition def:sadj-deficiency-indices (Chỉ số khuyết)
Cho $A$ đối xứng. Các **không gian con khuyết** của $A$ là
$$ K_+ = \ker(A^* - i) = \operatorname{ran}(A + i)^\perp , \qquad K_- = \ker(A^* + i) = \operatorname{ran}(A - i)^\perp , $$ {#eq:sadj-deficiency}
và các **chỉ số khuyết** của $A$ là cặp $(n_+, n_-)$ các số chiều của chúng, $n_\pm = \dim K_\pm \in \{0, 1, 2, \dots, \infty\}$.
:::

Hai cách mô tả $K_\pm$ trùng nhau theo @prop:sadj-sum-product và @prop:sadj-kernel-range. Vì $(\bar A)^* = A^*$, các toán tử $A$ và $\bar A$ có cùng các chỉ số. Theo @thm:sadj-basic-criterion và @cor:sadj-essential-criterion, $A$ là tự liên hợp cốt yếu khi và chỉ khi $n_+ = n_- = 0$.

::: example ex:sadj-momentum-indices (Động lượng trên ba khoảng)
Cho $I$ là $(0, 1)$, $(0, \infty)$ hoặc $\mathbb{R}$, và cho $A_c = -i \frac{d}{dx}$ trên $C_c^\infty(I)$. Lập luận của @ex:sadj-momentum-adjoint, áp dụng trên mỗi khoảng bị chặn nằm trong $I$, cho thấy $A_c^* = -i \frac{d}{dx}$ trên các $v \in L^2(I)$ liên tục tuyệt đối trên mỗi khoảng đóng bị chặn trong $I$ và có $v' \in L^2(I)$. Phương trình $A_c^* u = i u$ là $u' = -u$, với các nghiệm $c e^{-x}$, và $A_c^* u = -i u$ có các nghiệm $c e^{x}$.

1. Trên $(0, 1)$, cả hai đều bình phương khả tích, và các chỉ số là $(1, 1)$.
2. Trên $(0, \infty)$, chỉ $e^{-x}$ bình phương khả tích (@fig:sadj-deficiency), và các chỉ số là $(1, 0)$.
3. Trên $\mathbb{R}$ thì không hàm nào như vậy, và các chỉ số là $(0, 0)$. Vậy $-i \frac{d}{dx}$ trên $C_c^\infty(\mathbb{R})$ là tự liên hợp cốt yếu, và bao đóng của nó là toán tử $P$ của @sec:sadj-examples.

Trên $(-\infty, 0)$, các chỉ số là $(0, 1)$ (@exr:sadj-half-line-indices).
:::

::: figure fig:sadj-deficiency {fig=n12-sadj-deficiency width=0.85}
Các nghiệm $e^{-x}$ và $e^{x}$ của $-i u' = \pm i u$ trên $[0, \infty)$. Diện tích tô đậm dưới $e^{-2x}$ là $\int_0^\infty e^{-2x} \, dx = \frac{1}{2}$, nên $e^{-x}$ nằm trong $L^2(0, \infty)$; $e^{x}$ thì không. Động lượng trên nửa đường thẳng có các chỉ số khuyết $(1, 0)$.
:::

## Công thức von Neumann

Với $A$ đối xứng đóng, miền xác định của $A^*$ là $D(A)$ cộng với hai không gian con khuyết. Trang bị cho $D(A^*)$ tích trong đồ thị $\langle x, y \rangle_* = \langle x, y \rangle + \langle A^* x, A^* y \rangle$. Vì $A^*$ đóng, $D(A^*)$ là một không gian Hilbert với tích trong này. Trên $D(A)$, nó là tích trong đồ thị của $A$, nên $D(A)$ là một không gian con đóng, và $K_\pm$ là các không gian con đóng, trên đó $\langle u, w \rangle_* = 2 \langle u, w \rangle$.

::: theorem thm:sadj-von-neumann-formula (Công thức von Neumann)
Cho $A$ đóng và đối xứng. Khi đó $D(A)$, $K_+$ và $K_-$ trực giao với nhau theo $\langle \cdot, \cdot \rangle_*$, và
$$ D(A^*) = D(A) \oplus K_+ \oplus K_- , \qquad A^*(x + u_+ + u_-) = A x + i u_+ - i u_- . $$ {#eq:sadj-von-neumann-formula}
Nói riêng, $\dim D(A^*) / D(A) = n_+ + n_-$.
:::

::: proof
Cho $x \in D(A)$ và $u \in K_+$. Vì $\langle A x, u \rangle = \langle x, A^* u \rangle = i \langle x, u \rangle$, $\langle x, u \rangle_* = \langle x, u \rangle + \langle A x, i u \rangle = \langle x, u \rangle + i \cdot i \langle x, u \rangle = 0$. Theo cùng cách, $D(A) \perp K_-$. Với $u \in K_+$ và $w \in K_-$, $\langle u, w \rangle_* = \langle u, w \rangle + \langle i u, -i w \rangle = \langle u, w \rangle - \langle u, w \rangle = 0$.

Ba không gian con này đóng và trực giao, nên tổng của chúng đóng. Còn phải chỉ ra rằng một $y \in D(A^*)$ trực giao với cả ba là $0$. Tính trực giao với $D(A)$ nói rằng $\langle A^* y, A x \rangle = - \langle y, x \rangle$ với mọi $x \in D(A)$. Theo @eq:sadj-adjoint, $A^* y \in D(A^*)$ và $A^* A^* y = -y$. Do đó $(A^* - i)(A^* + i) y = A^* A^* y + y = 0$, nên $(A^* + i) y \in K_+$. Với $u \in K_+$, tính trực giao cho $0 = \langle u, y \rangle + \langle i u, A^* y \rangle = \langle u, y \rangle - i \langle u, A^* y \rangle = -i \langle u, (A^* + i) y \rangle$. Vậy $(A^* + i) y$ nằm trong $K_+$ và trực giao với $K_+$, và $(A^* + i) y = 0$. Do đó $y \in K_-$, và $y \perp K_-$ cho $y = 0$. Công thức cho $A^*$ suy ra từ $A^* u_\pm = \pm i u_\pm$.
:::

Với động lượng trên $(0, 1)$, công thức nói rằng $H^1(0, 1) = H^1_0(0, 1) \oplus \mathbb{C} e^{-x} \oplus \mathbb{C} e^{x}$. Hai chiều thêm vào là hai giá trị biên $u(0)$ và $u(1)$: ma trận các giá trị của $e^{-x}$ và $e^{x}$ tại $0$ và $1$ có định thức $e - e^{-1} \ne 0$.

## Phép biến đổi Cayley

[[cayley-transform|Phép biến đổi Cayley]] $t \mapsto \frac{t - i}{t + i}$ của N5 đưa nửa mặt phẳng trên lên đĩa đơn vị và đường thẳng thực lên đường tròn đơn vị bỏ đi điểm $1$ (@fig:sadj-cayley). Nghịch đảo của nó là $w \mapsto i \frac{1 + w}{1 - w}$. Von Neumann áp dụng nó cho các toán tử, và nhờ đó biến việc nghiên cứu các toán tử đối xứng thành việc nghiên cứu các phép đẳng cự.

::: definition def:sadj-cayley (Phép biến đổi Cayley)
Cho $A$ đối xứng. **Phép biến đổi Cayley của toán tử đối xứng** $A$ là toán tử
$$ V = (A - i)(A + i)^{-1} , \qquad D(V) = \operatorname{ran}(A + i) . $$
:::

Ở đây $(A + i)^{-1}$ tồn tại vì $A + i$ là đơn ánh theo @eq:sadj-norm-identity.

::: proposition prop:sadj-cayley (Phép biến đổi Cayley là một phép đẳng cự)
Cho $A$ đối xứng với phép biến đổi Cayley $V$.

1. $V$ là một phép đẳng cự từ $\operatorname{ran}(A + i)$ lên $\operatorname{ran}(A - i)$.
2. $1 - V$ là đơn ánh, ảnh của nó là $D(A)$, và $A = i (1 + V)(1 - V)^{-1}$.
3. Nếu $A$ đóng, thì $A$ là tự liên hợp khi và chỉ khi $V$ là unita trên $\mathcal{H}$.
:::

::: proof
Cho $y = (A + i) x$ với $x \in D(A)$. Khi đó $V y = (A - i) x$, và $\lVert V y \rVert = \lVert y \rVert$ theo @eq:sadj-norm-identity. Khi $x$ chạy trên $D(A)$, $V y$ chạy trên $\operatorname{ran}(A - i)$. Đây là phần 1.

Trừ và cộng, $(1 - V) y = 2 i x$ và $(1 + V) y = 2 A x$. Nếu $(1 - V) y = 0$, thì $x = 0$ và $y = 0$, nên $1 - V$ là đơn ánh với ảnh $D(A)$. Từ $y = 2 i (1 - V)^{-1} x$ ta được $A x = \frac{1}{2} (1 + V) y = i (1 + V)(1 - V)^{-1} x$. Đây là phần 2.

Một phép đẳng cự là unita trên $\mathcal{H}$ khi miền xác định và ảnh của nó là $\mathcal{H}$. Theo phần 1, điều này có nghĩa là $\operatorname{ran}(A + i) = \operatorname{ran}(A - i) = \mathcal{H}$, chính là điều kiện của @thm:sadj-basic-criterion.
:::

Vậy các không gian con khuyết là phần bù trực giao của miền xác định và của ảnh của $V$: $K_+ = D(V)^\perp$ và $K_- = (\operatorname{ran} V)^\perp$. Phép đẳng cự $V$ còn thiếu các số chiều $n_+$ và $n_-$ để là unita.

::: example ex:sadj-cayley-momentum (Phép biến đổi Cayley của động lượng)
Với $A_\theta$ có $\theta = 0$, vectơ riêng $e^{2\pi i k x}$ thỏa $V e^{2\pi i k x} = \frac{2\pi k - i}{2\pi k + i} e^{2\pi i k x}$. Toán tử unita $V$ có trị riêng $-1$ với $k = 0$, và các trị riêng của nó tụ về $1$ khi $|k| \to \infty$ (@fig:sadj-cayley). Bản thân điểm $1$ không là một trị riêng, đúng như phần 2 của @prop:sadj-cayley đòi hỏi. Với toán tử cực tiểu $\bar A_c$, $V$ là một phép đẳng cự từ $\{e^{-x}\}^\perp$ lên $\{e^{x}\}^\perp$, hai không gian con có đối chiều $1$.
:::

::: figure fig:sadj-cayley {fig=n12-sadj-cayley width=0.85}
Ánh xạ Cayley $t \mapsto \frac{t - i}{t + i}$ từ đường thẳng thực tới đường tròn đơn vị. Các trị riêng $2\pi k$ của động lượng tuần hoàn, $k = -3, \dots, 3$, đi tới các điểm $\frac{2\pi k - i}{2\pi k + i}$ của đường tròn; $0$ đi tới $-1$, và các $|t|$ lớn đi tới gần $1$.
:::

::: check chk:sadj-deficiency
1. Các chỉ số khuyết của một toán tử tự liên hợp là gì, và của $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$ là gì?
2. Tìm $u_+$, $u_-$ và $x \in H^1_0(0, 1)$ với $1 = x + u_+ + u_-$ trong công thức von Neumann cho $\bar A_c$ trên $(0, 1)$.
:::
