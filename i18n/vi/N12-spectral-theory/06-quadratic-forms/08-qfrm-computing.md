---
title: "Tính toán với các dạng"
source: content/N12-spectral-theory/06-quadratic-forms/08-qfrm-computing.md
source_hash: "8de1a829"
translator: agent
reviewed_by: ""
---

Theo phần 1 của @thm:qfrm-representation, số $9.6397238440$ là $\inf \{ q_U(u) : u \in Q_U, \ \lVert u \rVert = 1 \}$. Cận dưới đúng trên các hàm đơn giản nằm trong $Q_U$ là một cận trên của số này, và không cần mô tả $D(-\Delta_U)$.

## Phần tử tuyến tính

Cho $U$ là hình chữ L và $\ell = 1/m$. Các đường thẳng $x = j \ell$ và $y = k \ell$ cắt $U$ thành các hình vuông, và các đường chéo từ dưới bên trái lên trên bên phải cắt chúng thành các tam giác. Gọi $V_\ell$ là không gian các hàm liên tục trên $\mathbb{R}^2$, tuyến tính trên mỗi tam giác và bằng $0$ ngoài $U$. Cơ sở của nó gồm các hàm lều $\varphi_p$, bằng $1$ tại một điểm lưới bên trong $p$ và bằng $0$ tại các điểm lưới khác.

Mỗi $u \in V_\ell$ nằm trong $Q_U$. Trên một tam giác $T$, $u$ có gradient hằng $g_T$, và với $\psi \in C_c^\infty(\mathbb{R}^2)$ định lý phân kỳ cho
$$ \int u \, \partial_i \psi = \sum_T \Big( \int_{\partial T} u \psi \nu_i \, dS - \int_T g_{T,i} \psi \Big) . $$
Hai số hạng ứng với mỗi cạnh bên trong triệt tiêu nhau, và $u = 0$ trên $\partial U$. Vậy gradient yếu của $u$ là $g_T$ trên $T$, $u \in H^1(\mathbb{R}^2)$, và $u \in Q_U$ theo phần 2 của @lem:qfrm-lattice. Với $u = \sum_p x_p \varphi_p$,
$$ q_U(u) = x^T K x , \quad \lVert u \rVert^2 = x^T M x , \qquad K_{pq} = \int \nabla \varphi_p \cdot \nabla \varphi_q , \quad M_{pq} = \int \varphi_p \varphi_q . $$
Trên tam giác với các đỉnh $(0, 0)$, $(\ell, 0)$ và $(\ell, \ell)$, các hàm lều $1 - x/\ell$, $(x - y)/\ell$ và $y/\ell$ có các gradient $(-1, 0)/\ell$, $(1, -1)/\ell$ và $(0, 1)/\ell$, và diện tích là $\ell^2/2$. Cộng trên sáu tam giác tại một điểm lưới thì được khuôn năm điểm:
$$ (K x)_p = 4 x_p - x_E - x_W - x_N - x_S , \qquad (M x)_p = \frac{\ell^2}{2} x_p + \frac{\ell^2}{12} (x_E + x_W + x_N + x_S + x_{NE} + x_{SW}) , $$
với các điểm kề $E$, $W$, $N$, $S$ của $p$ và $NE$, $SW$ dọc theo các đường chéo, và $x = 0$ trên $\partial U$. Ma trận khối lượng suy ra từ $\int_T \varphi_p \varphi_q = \frac{|T|}{12} (1 + \delta_{pq})$.

## Các cận trên giảm dần

Trị riêng nhỏ nhất $\lambda_\ell$ của $K x = \lambda M x$ là giá trị nhỏ nhất của $x^T K x / x^T M x$, nên
$$ \lambda_\ell = \min_{u \in V_\ell, \, u \ne 0} \frac{q_U(u)}{\lVert u \rVert^2} \ge \lambda_1 , $$
vì $V_\ell \subset Q_U$. Giảm $\ell$ một nửa thì mỗi tam giác bị cắt thành bốn, nên $V_\ell \subset V_{\ell/2}$ và $\lambda_{\ell/2} \le \lambda_\ell$. Các cận này hội tụ tới $\lambda_1$. Thật vậy, với $\psi \in C_c^\infty(U)$, hàm $I_\ell \psi \in V_\ell$ có cùng giá trị với $\psi$ tại các điểm lưới thỏa mãn $\lVert \nabla (\psi - I_\ell \psi) \rVert_\infty \le C \ell \lVert D^2 \psi \rVert_\infty$, nên $\limsup \lambda_\ell \le q_U(\psi) / \lVert \psi \rVert^2$, và $C_c^\infty(U)$ là một lõi của dạng. Chương 9 làm điều tương tự cho trị riêng thứ $k$.

::: algorithm alg:qfrm-fem-eigen (Trị riêng đầu tiên bằng phần tử hữu hạn)
1. đầu vào: bước lưới $\ell = 1/m$, một ngưỡng sai số $\tau$
2. đánh dấu các điểm lưới bên trong $U$; các vectơ được cho trên các điểm này, và bằng $0$ tại các điểm khác
3. cho $x = (1, \dots, 1)$ và $\lambda = \infty$
4. lặp lại: nhân $x$ với một số sao cho $x^T M x = 1$, và đặt $\rho = x^T K x$
5. nếu $|\lambda - \rho| < \tau \rho$, trả về $\rho$ và $x$; nếu không, đặt $\lambda = \rho$
6. giải $K y = M x$ bằng phương pháp gradient liên hợp, bắt đầu từ $x / \lambda$, và đặt $x = y$
:::

Đây là phép lặp nghịch đảo với $K^{-1} M$, ma trận có trị riêng lớn nhất là $1 / \lambda_\ell$, và phương pháp gradient liên hợp chỉ cần các tích với khuôn. Vì $K^{-1}$ và $M$ có các phần tử $\ge 0$, định lý Perron-Frobenius cho một vectơ riêng đầu tiên $e \ge 0$ với $e \ne 0$. Khi đó $e^T M x > 0$ với $x = (1, \dots, 1)$, nên $e$ không trực giao theo $M$ với vectơ ban đầu. Mỗi bước nhân sai số của vectơ riêng với hệ số $\lambda_\ell / \lambda_{2,\ell}$, vào khoảng $9.64 / 15.20$ với hình chữ L.

```go file=examples/N12/forms/forms.go region=inverse
for it := 0; it < 500; it++ {
    g.Mass(x, mx)
    s := math.Sqrt(dot(x, mx))
    for i := range x {
        x[i] /= s
        mx[i] /= s
    }
    g.Stiff(x, kx)
    rq := dot(x, kx) // x^T M x = 1
    if math.Abs(lambda-rq) < tol*rq {
        return rq, x
    }
    lambda = rq
    // solve K y = M x, starting from x / lambda
    y := make([]float64, n)
    for i := range y {
        y[i] = x[i] / lambda
    }
    g.CG(mx, y, 1e-10)
    x = y
}
```

## Góc lõm làm chậm sự hội tụ

Bảng sau cho các kết quả của `examples/N12/forms` với hình chữ L và hình vuông đơn vị, trong đó hình vuông có trị riêng đầu tiên $2\pi^2 \approx 19.73921$ (@ex:qfrm-box). Tốc độ là $\log_2 \big( (\lambda_{4\ell} - \lambda_{2\ell}) / (\lambda_{2\ell} - \lambda_\ell) \big)$, và công thức này không cần giá trị đúng.

| $\ell$ | hình chữ L: $\lambda_\ell$ | sai số | tốc độ | hình vuông: $\lambda_\ell$ | sai số | tốc độ |
| --- | --- | --- | --- | --- | --- | --- |
| $1/8$ | $9.91655$ | $0.27683$ | | $20.50555$ | $0.76634$ | |
| $1/16$ | $9.72837$ | $0.08865$ | | $19.92979$ | $0.19058$ | |
| $1/32$ | $9.66982$ | $0.03009$ | $1.68$ | $19.78679$ | $0.04758$ | $2.01$ |
| $1/64$ | $9.65042$ | $0.01069$ | $1.59$ | $19.75110$ | $0.01189$ | $2.00$ |
| $1/128$ | $9.64366$ | $0.00393$ | $1.52$ | $19.74218$ | $0.00297$ | $2.00$ |

Trên hình vuông, sai số giảm như $\ell^2$. Trên hình chữ L, tốc độ giảm dần về tốc độ $\frac43$ của góc lõm (@fig:qfrm-fem). Sai số của trị riêng xấp xỉ bằng bình phương của khoảng cách theo năng lượng từ hàm riêng tới $V_\ell$. Gần góc lõm, một hàm tuyến tính trên một tam giác cỡ $\ell$ cách $r^{2/3} \sin \frac{2\theta}3$ một khoảng $\ell^{2/3}$ theo năng lượng.

::: figure fig:qfrm-fem {fig=n12-qfrm-fem width=0.95}
(a) Lưới có bước $\ell = \frac14$ trên hình chữ L, với $33$ điểm lưới bên trong $U$. (b) Sai số $\lambda_\ell - \lambda_1$ theo $\ell$ trên các trục lôgarit, với hình chữ L và hình vuông đơn vị, cùng các hệ số góc $\frac43$ và $2$.
:::

::: check chk:qfrm-computing
1. Vì sao mọi số $\lambda_\ell$ trong bảng đều lớn hơn các giá trị đúng, và vì sao chúng giảm dần từ trên xuống trong mỗi cột?
2. Tính ma trận độ cứng của một tam giác của lưới, và kiểm tra rằng các hàm lều tại hai đầu của một đường chéo không tương tác với nhau.
:::
