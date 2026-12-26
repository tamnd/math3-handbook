---
title: "ADMM"
source: content/C4-optimization/10-proximal-methods/06-prox-admm.md
source_hash: "a2b7aef9"
translator: agent
reviewed_by: ""
---

Phương pháp gradient gần kề cần một phần trơn và một phần có toán tử gần kề dễ tính. Nhiều bài toán có hai phần không trơn, hoặc có một phần chỉ dễ trong các biến khác. Cho
$$ \text{minimize} \quad f(x) + g(z) \quad \text{subject to} \quad Ax + Bz = c , $$ {#eq:prox-admm-problem}
với $x \in \mathbb{R}^n$, $z \in \mathbb{R}^m$, các ma trận $A$ và $B$ có $p$ hàng, $c \in \mathbb{R}^p$, và $f$ và $g$ chính thường, lồi và đóng. Lasso là một trường hợp: $f(x) = \frac12 \lVert Dx - b \rVert^2$ với ma trận dữ liệu nay được gọi là $D$, $g(z) = \lambda \lVert z \rVert_1$, và ràng buộc $x - z = 0$.

## Phương pháp

Chương 9 thêm một số hạng phạt vào hàm Lagrange của @eq:prox-admm-problem và được hàm Lagrange tăng cường, với $\rho > 0$,
$$ \mathcal{L}_\rho(x, z, y) = f(x) + g(z) + \langle y, Ax + Bz - c \rangle + \frac{\rho}{2} \lVert Ax + Bz - c \rVert^2 . $$ {#eq:prox-augmented}
Phương pháp nhân tử của Chương 9 cực tiểu hóa $\mathcal{L}_\rho$ theo $x$ và $z$ cùng lúc rồi dịch nhân tử $y$ đi $\rho$ lần phần dư. Phép cực tiểu hóa đồng thời khó ngang bài toán ban đầu. ADMM thay nó bằng một lượt quét qua hai khối.

::: definition def:prox-admm (ADMM)
**Phương pháp nhân tử hướng luân phiên** bắt đầu từ $z_0$ và $y_0$, và với $k = 0, 1, 2, \dots$ đặt
$$ \begin{aligned} x_{k+1} &= \operatorname*{argmin}_x \mathcal{L}_\rho(x, z_k, y_k) , \\ z_{k+1} &= \operatorname*{argmin}_z \mathcal{L}_\rho(x_{k+1}, z, y_k) , \\ y_{k+1} &= y_k + \rho (A x_{k+1} + B z_{k+1} - c) . \end{aligned} $$ {#eq:prox-admm}
:::

::: lean def:prox-admm
:::

ADMM có từ giữa những năm 1970 [@glowinski1975; @gabay1976]. Cập nhật của $y$ là cập nhật của phương pháp nhân tử. Số hạng tuyến tính và số hạng bậc hai của @eq:prox-augmented gộp lại thành một bình phương.

::: proposition prop:prox-scaled-admm (Dạng co giãn)
Đặt $u_k = y_k / \rho$. Khi đó @eq:prox-admm là
$$ \begin{aligned} x_{k+1} &= \operatorname*{argmin}_x \Big( f(x) + \frac{\rho}{2} \lVert Ax + Bz_k - c + u_k \rVert^2 \Big) , \\ z_{k+1} &= \operatorname*{argmin}_z \Big( g(z) + \frac{\rho}{2} \lVert Ax_{k+1} + Bz - c + u_k \rVert^2 \Big) , \\ u_{k+1} &= u_k + A x_{k+1} + B z_{k+1} - c . \end{aligned} $$ {#eq:prox-admm-scaled}
:::

::: proof
Với mọi vectơ $r$, $\langle y, r \rangle + \frac{\rho}{2} \lVert r \rVert^2 = \frac{\rho}{2} \lVert r + u \rVert^2 - \frac{\rho}{2} \lVert u \rVert^2$ với $u = y/\rho$. Lấy $r = Ax + Bz - c$. Số hạng cuối không phụ thuộc vào $x$ hay $z$, nên hai phép cực tiểu hóa không thay đổi. Chia cập nhật của $y$ cho $\rho$.
:::

::: lean prop:prox-scaled-admm
:::

Vectơ $u_k$ là tổng tích lũy của các phần dư: $u_k = u_0 + \sum_{j=1}^k r_j$ với $r_j = Ax_j + Bz_j - c$. Khi $A = I$, $B = -I$ và $c = 0$, hai phép cực tiểu hóa là các bước gần kề: $x_{k+1} = \operatorname{prox}_{f/\rho}(z_k - u_k)$ và $z_{k+1} = \operatorname{prox}_{g/\rho}(x_{k+1} + u_k)$. Vậy ADMM cần các toán tử gần kề của $f$ và $g$, và không cần gradient nào.

## Sự hội tụ

Phương pháp cần hai con số để dừng. Phần dư gốc $r_k = Ax_k + Bz_k - c$ đo ràng buộc. Phần dư đối ngẫu $s_k = \rho A^{\mathsf T} B (z_k - z_{k-1})$ đo điều kiện tối ưu theo $x$: do tính cực tiểu của $x_{k+1}$, vectơ $-A^{\mathsf T} y_{k+1} + s_{k+1}$ là một dưới gradient của $f$ tại $x_{k+1}$, và tại một nghiệm nó sẽ là $-A^{\mathsf T} y_{k+1}$. Điều kiện theo $z$ đúng sau mỗi bước: $-B^{\mathsf T} y_{k+1} \in \partial g(z_{k+1})$.

::: theorem thm:prox-admm-convergence (Sự hội tụ của ADMM) {lean="none: Mathlib không có kết quả hội tụ cho phương pháp ADMM"}
Cho $f$ và $g$ chính thường, lồi và đóng, cho các phép cực tiểu hóa trong @eq:prox-admm có nghiệm, và cho hàm Lagrange $\mathcal{L}_0$ của @eq:prox-admm-problem có một điểm yên ngựa $(x^*, z^*, y^*)$. Khi đó với mọi $\rho > 0$, khi $k \to \infty$:

1. các phần dư tiến tới $0$: $r_k \to 0$ và $s_k \to 0$;
2. các giá trị tiến tới giá trị tối ưu: $f(x_k) + g(z_k) \to p^* = f(x^*) + g(z^*)$;
3. các nhân tử $y_k$ tiến tới một nghiệm của bài toán đối ngẫu.
:::

Kế hoạch chứng minh có hai bước, và ta lấy các chi tiết từ S. Boyd và các đồng tác giả [@boyd2011, Appendix A].

1. Viết các điều kiện tối ưu của hai phép cực tiểu hóa ở bước $k$ và các điều kiện điểm yên ngựa, và kết hợp chúng nhờ tính đơn điệu của các dưới vi phân (@sec:prox-moreau). Điều này cho thấy năng lượng $V_k = \frac{1}{\rho} \lVert y_k - y^* \rVert^2 + \rho \lVert B(z_k - z^*) \rVert^2$ thỏa mãn $V_{k+1} \le V_k - \rho \lVert r_{k+1} \rVert^2 - \rho \lVert B(z_{k+1} - z_k) \rVert^2$.
2. Lấy tổng theo $k$. Các tổng của $\lVert r_k \rVert^2$ và $\lVert B(z_{k+1} - z_k) \rVert^2$ hữu hạn, nên các số hạng này tiến tới $0$, và $s_k$ cũng vậy. Hai cận của $f(x_k) + g(z_k) - p^*$ theo $r_k$, $s_k$ và $y_k$ cho kết luận về các giá trị. Dãy $y_k$ bị chặn vì $V_k$ bị chặn, và mỗi điểm giới hạn của nó là tối ưu đối ngẫu. Một lập luận nữa với cùng năng lượng đó cho thấy cả dãy hội tụ.

Năng lượng $V_k$ đóng vai trò của $E_k$ trong @prop:nest-lyapunov. Định lý đúng với mọi $\rho$, nhưng $\rho$ thay đổi tốc độ. Trong thực hành ADMM đạt độ chính xác vừa phải sau vài chục bước rồi chậm lại.

::: algorithm alg:prox-admm (ADMM ở dạng co giãn) {lean="none: thủ tục làm việc với các số dấu phẩy động và một dung sai, và Mathlib không có đặc tả cho kết quả của nó"}
Đầu vào: bài toán @eq:prox-admm-problem cùng các bộ giải cho hai phép cực tiểu hóa của @eq:prox-admm-scaled, một tham số $\rho > 0$, một dung sai $\varepsilon$, và một số bước $n$.
1. đặt $z = z_0$ và $u = 0$
2. với $k = 0, 1, \dots, n - 1$:
3. | đặt $x = \operatorname{argmin}_x \big( f(x) + \frac{\rho}{2} \lVert Ax + Bz - c + u \rVert^2 \big)$
4. | đặt $z^- = z$ và $z = \operatorname{argmin}_z \big( g(z) + \frac{\rho}{2} \lVert Ax + Bz - c + u \rVert^2 \big)$
5. | đặt $r = Ax + Bz - c$, $s = \rho A^{\mathsf T} B (z - z^-)$ và $u = u + r$
6. | nếu $\lVert r \rVert \le \varepsilon$ và $\lVert s \rVert \le \varepsilon$: trả về $x$, $z$ và $y = \rho u$
7. trả về $x$, $z$ và $y = \rho u$
:::

## Lasso và đồng thuận

*Lasso.* Với $f(x) = \frac12 \lVert Dx - b \rVert^2$, $g(z) = \lambda \lVert z \rVert_1$ và ràng buộc $x - z = 0$, các bước của @eq:prox-admm-scaled là
$$ x_{k+1} = (D^{\mathsf T} D + \rho I)^{-1} \big( D^{\mathsf T} b + \rho (z_k - u_k) \big) , \qquad z_{k+1} = S_{\lambda/\rho}(x_{k+1} + u_k) , \qquad u_{k+1} = u_k + x_{k+1} - z_{k+1} . $$
Bước đầu là @eq:prox-quadratic. Ma trận $D^{\mathsf T} D + \rho I$ xác định dương, và một phân tích Cholesky dùng được cho mọi bước. Hàm `ADMMLasso` có thân vòng lặp

```go file=examples/C4/proximal/proximal.go region=admm
r := make([]float64, nv)
for i := range r {
    r[i] = atb[i] + rho*(z[i]-u[i])
}
x = cholSolve(C, r) // minimize f(x) + (ρ/2)‖x − z + u‖²
zold := z
v := make([]float64, nv)
for i := range v {
    v[i] = x[i] + u[i]
}
z = SoftVec(v, p.Lam/rho) // minimize g(z) + (ρ/2)‖x − z + u‖²
for i := range u {
    u[i] += x[i] - z[i] // the scaled multiplier collects the residual
}
```

Trên lasso của @sec:prox-fista với $\rho = 1$, cả hai phần dư xuống dưới $10^{-6}$ sau $403$ bước, tại nghiệm mà FISTA tìm được (`TestLassoCounts`). Mỗi bước giải hệ với một thừa số Cholesky cỡ $200 \times 200$, khoảng $2 \cdot 200^2$ phép toán, so với $4 \cdot 50 \cdot 200$ cho một bước của FISTA. Ở đây FISTA là lựa chọn tốt hơn.

*Đồng thuận.* Cho $N$ tác tử, mỗi tác tử giữ một phần $f_i(x) = \frac12 \lVert A_i x - b_i \rVert^2$ của dữ liệu, và cực tiểu hóa $\sum_i f_i(x)$ mà không di chuyển dữ liệu. Cho mỗi tác tử một bản sao riêng $x_i$ và thêm các ràng buộc $x_i = z$. Ở dạng co giãn, mỗi tác tử cực tiểu hóa $f_i(x_i) + \frac{\rho}{2} \lVert x_i - z_k + u_{i,k} \rVert^2$ trên dữ liệu của riêng nó, trung tâm đặt $z_{k+1}$ bằng trung bình của các $x_{i,k+1} + u_{i,k}$, và mỗi tác tử cộng $x_{i,k+1} - z_{k+1}$ vào $u_{i,k}$. Các tác tử chỉ trao đổi các vectơ độ dài $n$. Phần dư gốc gom mọi $x_i - z$, và phần dư đối ngẫu là $\rho \sqrt{N} \lVert z_{k+1} - z_k \rVert$.

@fig:prox-admm cho thấy $\rho$ quan trọng đến mức nào. Giới hạn $z$ giải bài toán bình phương tối thiểu xếp chồng với cả $50$ hàng, tới độ chính xác của phép kiểm thử (`TestConsensus`). Các quy tắc tăng $\rho$ khi $r_k$ lớn hơn nhiều so với $s_k$ và giảm nó trong trường hợp ngược lại giữ hai phần dư cân bằng [@boyd2011, Section 3.4].

::: figure fig:prox-admm {fig=c4-prox-admm width=1}
ADMM trên một bài toán bình phương tối thiểu đồng thuận với $N = 10$ khối, mỗi khối gồm một ma trận $A_i$ cỡ $5 \times 3$ và một vectơ $b_i$, từ $z = u_i = 0$. (a) Phần dư gốc $r_k$ và phần dư đối ngẫu $s_k$ với $\rho = 1$, trên thang lôgarit. Cả hai xuống dưới $10^{-6}$ tại $k = 46$. (b) Phần dư lớn hơn trong hai phần dư với $\rho = 0.1$, $1$ và $10$. Chúng xuống dưới $10^{-6}$ tại $k = 413$, $46$ và $109$. Một $\rho$ nhỏ để các bản sao lệch nhau lâu, và một $\rho$ lớn ép chúng lại với nhau trước khi chúng khớp với dữ liệu.
:::

*Các tên khác.* ADMM là phép tách Douglas-Rachford của P.-L. Lions và B. Mercier [@lions1979] áp dụng cho bài toán đối ngẫu, như Gabay đã chỉ ra vài năm sau. Với $\rho = 0$ trong hai phép cực tiểu hóa và một bước riêng trong cập nhật của $y$, các cập nhật của @eq:prox-admm là phương pháp tăng đối ngẫu, một phương pháp gradient trên hàm đối ngẫu của Chương 4. Phương pháp tăng đối ngẫu cần các phép cực tiểu hóa có nghiệm duy nhất, và số hạng tăng cường bỏ được điều kiện này.

::: check chk:prox-admm
Chạy ba bước của @eq:prox-admm-scaled trên "cực tiểu hóa $\frac12 (x - 3)^2 + \lvert z \rvert$ với ràng buộc $x - z = 0$" với $\rho = 1$, từ $z_0 = u_0 = 0$. Các giới hạn của $x_k$, $z_k$ và $y_k = \rho u_k$ là gì? Kiểm tra rằng giới hạn của $y_k$ là một dưới gradient của $\lvert z \rvert$ tại giới hạn của $z_k$.
:::
