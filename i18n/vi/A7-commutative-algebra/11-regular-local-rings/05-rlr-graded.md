---
title: "Vành phân bậc"
label: sec:rlr-graded
source: content/A7-commutative-algebra/11-regular-local-rings/05-rlr-graded.md
source_hash: "64d365bc"
translator: agent
reviewed_by: ""
---

Chương 9 đã gắn với một vành địa phương vành phân bậc $\operatorname{gr}_{\mathfrak{m}}(A) = \bigoplus_{i \ge 0} \mathfrak{m}^i/\mathfrak{m}^{i+1}$. Với một siêu mặt có dạng bậc thấp nhất $f_s$, đó là $k[x_1, \dots, x_n]/(f_s)$ (@lem:hsam-lowest-form), vành của nón tiếp xúc. Không gian đối tiếp xúc là phần bậc $1$ của nó. Với một vành địa phương chính quy, phần này quyết định mọi phần khác.

## Vành đa thức xuất hiện

::: theorem thm:rlr-graded (Vành phân bậc của một vành địa phương chính quy)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether có chiều $d$. Khi đó $A$ chính quy khi và chỉ khi $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[X_1, \dots, X_d]$ như các $k$-đại số phân bậc, trong đó mỗi $X_i$ có bậc $1$.

Nếu $A$ chính quy và $x_1, \dots, x_d$ sinh ra $\mathfrak{m}$, thì phép gửi $X_i$ đến lớp của $x_i$ trong $\mathfrak{m}/\mathfrak{m}^2$ cho một đẳng cấu như vậy.
:::

::: proof
Nếu $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[X_1, \dots, X_d]$, hãy so sánh các phần bậc $1$. Chúng cho $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2 = d$, nên $A$ chính quy.

Ngược lại, cho $\mathfrak{m} = (x_1, \dots, x_d)$ và $S = k[X_1, \dots, X_d]$. Các lớp của các $x_i$ sinh ra $\operatorname{gr}_{\mathfrak{m}}(A)$ như một $k$-đại số (@lem:hsam-associated-graded). Vậy ánh xạ $\varphi : S \to \operatorname{gr}_{\mathfrak{m}}(A)$ của định lý là toàn ánh và bảo toàn bậc. Ta chứng minh rằng một hệ thức sẽ làm $A$ quá nhỏ so với chiều của nó.

Với $d = 0$, cả hai vành đều là $k$. Cho $d \ge 1$, và giả sử $\varphi$ không đơn ánh. Hạt nhân của nó là một iđêan phân bậc, nên chứa một dạng khác không $g$. Dạng này có bậc $s$ ít nhất là $1$, vì $\varphi$ là ánh xạ đồng nhất trên các hằng số $k$. Hạt nhân chứa $gS$, và phép nhân với $g$ là đơn ánh trên $S$. Các dạng bậc $i$ trong $S$ tạo thành không gian có số chiều $\binom{i+d-1}{d-1}$. Vậy với $i \ge s$
$$ \dim_k \mathfrak{m}^i/\mathfrak{m}^{i+1} \le \binom{i+d-1}{d-1} - \binom{i-s+d-1}{d-1} , $$
và với $i < s$ số hạng thứ nhất là một cận. Lấy tổng theo $i < n$, như trong @prop:hsam-hypersurface-lengths. Với $n \ge s$
$$ \ell(A/\mathfrak{m}^n) \le \binom{n+d-1}{d} - \binom{n-s+d-1}{d} . $$ {#eq:rlr-too-small}
Cả hai hệ số nhị thức đều là đa thức theo $n$ với số hạng bậc cao nhất $n^d/d!$, nên vế phải là một đa thức bậc không quá $d - 1$. Do đó bậc $d(A)$ của đa thức Hilbert-Samuel của $A$ (Chương 9) không quá $d - 1$, trái với $d(A) = \dim A = d$ (@thm:hsam-dimension). Vậy $\varphi$ là một đẳng cấu.
:::

::: lean thm:rlr-graded
:::

Chứng minh này không dùng @thm:rlr-domain. Thật ra nó dẫn tới một chứng minh thứ hai của định lý ấy, vì trong một vành đa thức các dạng đầu nhân với nhau (@exr:rlr-domain).

::: corollary cor:rlr-lengths (Độ dài trong một vành địa phương chính quy)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương chính quy có chiều $d$. Khi đó $\ell(A/\mathfrak{m}^n) = \binom{n+d-1}{d}$ với mọi $n \ge 1$, và $A$ có bội $1$.
:::

::: proof
Tầng $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ có số chiều $\binom{i+d-1}{d-1}$ của không gian các dạng bậc $i$. Lấy tổng theo $i < n$ ta được độ dài, với số hạng bậc cao nhất $n^d/d!$. Với $d = 0$ độ dài là $1$.
:::

::: lean cor:rlr-lengths
:::

Vậy các độ dài nhìn một vành địa phương chính quy có chiều $d$ như không gian afin $d$ chiều, dù vành ấy là vành nào. Với $\mathbb{Z}[x]_{(p, x)}$ và $\mathbb{F}_p[x, y]_{(x, y)}$, chúng trùng nhau. Điều ngược lại của khẳng định thứ hai không đúng. Vành địa phương của $k[x, y]/(x^2, xy)$ có bội $1$ và không chính quy.

## Nón tiếp xúc tại một điểm chính quy

Theo @thm:rlr-graded, nón tiếp xúc tại một điểm chính quy là một không gian tuyến tính $d$ chiều. Với một siêu mặt $f = 0$ đi qua gốc tọa độ, điều này nói rằng dạng bậc thấp nhất của $f$ là tuyến tính, và nón tiếp xúc là siêu phẳng nơi dạng này triệt tiêu. @fig:rlr-graded cho thấy hai điểm của đường cong nút.

::: figure fig:rlr-graded {fig=a7-rlr-graded width=0.92}
Hai điểm của đường cong nút $y^2 = x^2 + x^3$ cùng các nón tiếp xúc của chúng. Bên trái là điểm trơn $(-1, 0)$: dạng bậc thấp nhất là $-u$ với $u = x + 1$, và nón là một đường thẳng. Bên phải là gốc tọa độ: dạng bậc thấp nhất là $y^2 - x^2$, và nón là hai đường thẳng.
:::

Tại $(-1, 0)$, đặt $u = x + 1$. Khi đó $y^2 - x^2(1 + x) = y^2 - (u - 1)^2u$ có dạng bậc thấp nhất $-u$, và vành phân bậc là $k[u, y]/(u) \cong k[y]$. Tại gốc tọa độ, vành phân bậc là $k[x, y]/(y^2 - x^2)$, không phải là một vành đa thức.

::: check chk:rlr-graded
1. Số chiều của $\mathfrak{m}^2/\mathfrak{m}^3$ trong một vành địa phương chính quy có chiều $3$ là bao nhiêu?
2. Với những $c \in k$ nào thì vành phân bậc của $y^2 = cx + x^3$ tại gốc tọa độ là một vành đa thức?
3. Một vành địa phương có chiều $1$ có $\dim_k \mathfrak{m}^i/\mathfrak{m}^{i+1} = 2$ với mọi $i \ge 1$. Vành này có chính quy không?
:::
