---
title: "Không có điểm dừng"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/02-hos-nonstationary.md
source_hash: "5ed02cb5"
translator: agent
reviewed_by: ""
---

## Pha và biên độ

::: definition def:hos-oscillatory-integral (Tích phân dao động) {lean="none: new; Mathlib has the Fourier integral but no general phase"}
Cho $U \subseteq \mathbb{R}^n$ là một tập mở, cho $\varphi \colon U \to \mathbb{R}$ trơn, và cho $a \in C_c^\infty(U)$ nhận giá trị phức. Tích phân
$$ I(\lambda) = \int_U e^{i\lambda\varphi(x)} \, a(x) \, dx \qquad (\lambda > 0) $$ {#eq:hos-integral}
là một **tích phân dao động** với *pha* $\varphi$ và *biên độ* $a$. Một điểm $x$ có $\nabla\varphi(x) = 0$ là một *điểm tới hạn* hay điểm dừng của $\varphi$.
:::

Mục 10.8 xét các toán tử thuộc loại này. Ta luôn có $|I(\lambda)| \le \lVert a \rVert_1$. Câu hỏi là $I(\lambda)$ giảm nhanh đến mức nào khi $\lambda \to \infty$.

Pha $-2\pi x \cdot \omega$ với một vectơ đơn vị $\omega$ cho $I(\lambda) = \hat a(\lambda\omega)$, và đại lượng này giảm nhanh hơn mọi lũy thừa của $\frac1\lambda$. Định lý sau nói rằng điều đó đúng với mỗi pha không có điểm tới hạn.

::: theorem thm:hos-nonstationary (Pha không dừng) {lean="none: new; Mathlib has only the lemma of Riemann and Lebesgue for linear phases"}
Trong @def:hos-oscillatory-integral giả sử $\nabla\varphi \ne 0$ trên giá của $a$. Khi đó với mỗi $N \ge 0$ có một hằng số $C_N$ sao cho
$$ |I(\lambda)| \le C_N \, \lambda^{-N} \qquad (\lambda > 0) . $$
Cho $K \subset U$ compact và cho $B, c > 0$. Xét mọi $\varphi$ và $a$ thỏa mãn $\operatorname{supp} a \subseteq K$ và $|\nabla\varphi| \ge c$ trên $\operatorname{supp} a$, sao cho các đạo hàm của $\varphi$ đến cấp $N + 1$ và của $a$ đến cấp $N$ không quá $B$ trên $K$. Cùng một hằng số $C_N$ dùng được cho tất cả chúng.
:::

Như trong Mục 10.1, $e^{i\lambda\varphi}$ bằng $\frac1\lambda$ nhân với một đạo hàm của chính nó. Vậy mỗi lần lấy tích phân từng phần cho một thừa số $\frac1\lambda$. Đó là **phương pháp pha không dừng**.

::: proof
Trên tập mở mà $\nabla\varphi \ne 0$ đặt $v = \frac{\nabla\varphi}{|\nabla\varphi|^2}$. Trường vectơ này trơn, và $v \cdot \nabla\varphi = 1$. Vậy $v \cdot \nabla e^{i\lambda\varphi} = i\lambda \, e^{i\lambda\varphi}$. Trường $a v$ trơn với giá nằm trong $\operatorname{supp} a$, và ta thác triển nó bằng $0$. Khi lấy tích phân từng phần theo mỗi biến, không có số hạng biên, vì $av$ có giá compact. Ta được
$$ I(\lambda) = \frac{1}{i\lambda} \int a \, v \cdot \nabla e^{i\lambda\varphi} \, dx = \frac1\lambda \int e^{i\lambda\varphi} \, Da \, dx , \qquad Da = i \operatorname{div}(a v) . $$ {#eq:hos-parts}
Hàm $Da$ lại thuộc $C_c^\infty(U)$ với giá nằm trong $\operatorname{supp} a$. Vậy ta có thể lặp lại bước này. Sau $N$ bước $I(\lambda) = \lambda^{-N} \int e^{i\lambda\varphi} \, D^N a \, dx$, nên $|I(\lambda)| \le \lambda^{-N} \, \lVert D^N a \rVert_1$.

Để chứng minh khẳng định cuối, ta xét $D^N a$. Theo các quy tắc đạo hàm của tích và của thương, nó là một tổng các tích. Các thừa số là các đạo hàm của $a$ đến cấp $N$, các đạo hàm của $\varphi$ đến cấp $N + 1$, và các lũy thừa của $|\nabla\varphi|^{-2}$. Số các số hạng chỉ phụ thuộc vào $n$ và $N$. Trên $\operatorname{supp} a$ mỗi thừa số bị chặn theo $B$ và $c$, còn ở ngoài giá thì $D^N a = 0$. Vậy $\lVert D^N a \rVert_1$ không quá một hằng số chỉ phụ thuộc vào $n$, $N$, $|K|$, $B$ và $c$.
:::

## Biên độ phải trơn

Theo @eq:hos-linear biên độ $1_{[-1, 1]}$ chỉ cho $\frac1\lambda$, do các số hạng biên. Với $a \in L^1$ và một pha tuyến tính, tích phân dần tới $0$ (@thm:ftr-riemann-lebesgue), nhưng không có tốc độ nào.

## Chỉ các điểm tới hạn là đáng kể

Ta sẽ thường cắt một biên độ thành một phần ở gần các điểm tới hạn và một phần ở xa chúng. Cho $K$ compact và cho $V_1, \dots, V_m$ là các tập mở phủ $K$. Khi đó có các hàm
$$ \eta_j \in C_c^\infty(V_j) , \qquad 0 \le \eta_j \le 1 , \qquad \eta_1 + \dots + \eta_m = 1 \ \text{ trên } K . $$ {#eq:hos-partition}
Để thấy điều này, ta lấy một tập compact $K'$ chứa mọi điểm có khoảng cách không quá $\delta$ tới $K$ và vẫn được phủ. @prop:rmk-partition-unity cho các hàm liên tục $h_j$ có các tính chất này đối với $K'$. Khi đó $\eta_j = h_j * \rho_\varepsilon$ trơn, với một hàm làm trơn $\rho$ (@prop:lcvx-bump). Với $\varepsilon < \delta$ nhỏ, giá của nó nằm trong $V_j$, và tổng bằng $1$ trên $K$.

::: corollary cor:hos-localization (Địa phương hóa) {lean="none: new; Mathlib has no asymptotics of integrals with a general phase"}
Cho $a, b \in C_c^\infty(U)$ bằng nhau trong một lân cận của mỗi điểm tới hạn của $\varphi$. Khi đó với mỗi $N$ hai tích phân @eq:hos-integral có biên độ $a$ và $b$ khác nhau không quá $C_N \lambda^{-N}$.
:::

::: proof
Hàm $a - b$ bằng $0$ trong một lân cận của mỗi điểm tới hạn. Vậy giá của nó không chứa điểm tới hạn nào, và @thm:hos-nonstationary đúng với $a - b$.
:::

::: check chk:hos-nonstationary
1. Tính $Da$ với $n = 1$ và $\varphi(x) = x$, rồi kiểm tra @eq:hos-parts.
2. Pha $\varphi(x) = x^3 + x$ không có điểm tới hạn trên $\mathbb{R}$. Với những biên độ nào ta áp dụng được @thm:hos-nonstationary?
3. Chứng minh rằng $\int_{-1}^1 (1 - |x|) \, e^{i\lambda x} \, dx = 2\lambda^{-2} (1 - \cos\lambda)$. Ta phải trả giá thế nào cho điểm gãy của biên độ?
4. Cho $\varphi_s(x) = sx$ trên $\mathbb{R}$ với $0 < s \le 1$, và cố định một $a \in C_c^\infty(\mathbb{R})$ có $\int a \, dx \ne 0$. Vì sao không có hằng số $C_1$ nào dùng được cho mọi $s$?
:::
