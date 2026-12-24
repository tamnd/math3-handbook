---
title: "Tính toán tán xạ"
source: content/N12-spectral-theory/12-scattering/08-scat-computing.md
source_hash: "9c162013"
translator: agent
reviewed_by: ""
---

Với một thế triệt tiêu ở ngoài $[-L, L]$, ta có các hệ số bằng cách giải @eq:scat-ode trên $[-L, L]$ một lần. Trên một đoạn mà $V$ là hằng số, với $\kappa = \sqrt{k^2 - V}$ (là số phức nếu $V > k^2$), nghiệm được biết chính xác:
$$ \begin{pmatrix} u \\ u' \end{pmatrix}(x + h) = \begin{pmatrix} \cos \kappa h & \frac{\sin \kappa h}{\kappa} \\ -\kappa \sin \kappa h & \cos \kappa h \end{pmatrix} \begin{pmatrix} u \\ u' \end{pmatrix}(x) . $$
Ma trận truyền này có định thức $1$. Một tương tác điểm $\alpha\delta$ tại $x_0$ giữ nguyên $u$ và cộng $\alpha u(x_0)$ vào $u'$. Một thế trơn được thay bằng các giá trị của nó tại trung điểm của nhiều đoạn ngắn.

::: algorithm alg:scat-transfer (Các hệ số bằng ma trận truyền)
1. đầu vào: $k > 0$, các đoạn $[x_{j-1}, x_j)$ với các giá trị $V_j$, và các tương tác điểm; gọi $x_L$ và $x_R$ là hai điểm ngoài cùng
2. bắt đầu tại $x_R$ với $(u, u') = (e^{ikx_R}, ik e^{ikx_R})$, tức là nghiệm $f_+$
3. đi sang trái qua mỗi đoạn bằng nghịch đảo của ma trận truyền của nó, và qua mỗi tương tác điểm bằng $u' \mapsto u' - \alpha u$
4. tại $x_L$, viết $u = A e^{ikx} + B e^{-ikx}$, nên $A = e^{-ikx_L} \frac{iku + u'}{2ik}$ và $B = e^{ikx_L} \frac{iku - u'}{2ik}$
5. trả về $t = 1/A$ và $r = B/A$
:::

Theo @def:scat-coefficients, $f_+ = A e^{ikx} + B e^{-ikx}$ ở bên trái $x_L$, nơi $f_- = e^{-ikx}$, nên $a = A$ và $b = B$.

```go file=examples/N12/scattering/scattering.go region=transfer
for j := n - 1; j >= 0; j-- {
    x := nodes[j]
    if j < n-1 && nodes[j+1] > x {
        h := nodes[j+1] - x
        kap := cmplx.Sqrt(complex(k*k-value(x+h/2), 0))
        c := cmplx.Cos(kap * complex(h, 0))
        s := sinc(kap * complex(h, 0))
        hs := complex(h, 0) * s // sin(kap h)/kap
        u, du = c*u-hs*du, kap*kap*hs*u+c*du
    }
    if a, ok := alpha[x]; ok && (j == 0 || nodes[j-1] < x) {
        du -= complex(a, 0) * u
    }
}
xl := complex(nodes[0], 0)
A := cmplx.Exp(-ik*xl) * (ik*u + du) / (2 * ik)
B := cmplx.Exp(ik*xl) * (ik*u - du) / (2 * ik)
```

Các kiểm thử của `examples/N12/scattering` kiểm tra $|r|^2 + |t|^2 = 1$ tới $10^{-12}$ tại $300$ giá trị của $k$ cho các giếng, các rào thế và các tương tác điểm. Chúng còn kiểm tra công thức của @prop:scat-delta tới $10^{-12}$, giếng vuông của @ex:scat-square-well tới $10^{-10}$, và @eq:scat-two-barriers. Với $-2 \operatorname{sech}^2 x$ được cắt về $[-20, 20]$ và lấy mẫu trên $4000$ đoạn, $|r|^2$ luôn dưới $10^{-7}$ (khoảng $5 \cdot 10^{-8}$); sai số đến từ quy tắc trung điểm, cỡ $h^2$, và từ các phần đuôi ngoài $\pm 20$, cỡ $e^{-40}$. Cũng chính mã này đã vẽ @fig:scat-reflectionless.

Một cộng hưởng hiện ra như một đỉnh của $|t|^2$, và @eq:scat-breit-wigner nói rằng ở gần đó $1/|t|^2$ gần với một parabol theo $E$, có đỉnh tại $E_r$.

::: algorithm alg:scat-breit-wigner (Phép khớp Breit-Wigner)
1. đầu vào: các năng lượng $E_1 < \cdots < E_m$ và các giá trị $T_i = |t|^2$ quanh một đỉnh
2. lấy $T_j$ lớn nhất và các mẫu từ mẫu gần đỉnh nhất ở bên trái có giá trị không vượt quá $T_j/2$ đến mẫu gần đỉnh nhất ở bên phải có giá trị không vượt quá $T_j/2$
3. khớp $1/T_i \approx c_0 + c_1 s_i + c_2 s_i^2$ với $s_i = E_i - E_j$ bằng bình phương tối thiểu
4. trả về $E_r = E_j - \frac{c_1}{2c_2}$, giá trị tại đỉnh parabol $v = c_0 - \frac{c_1^2}{4c_2}$, độ cao $P = 1/v$ và độ rộng $\Gamma = 2\sqrt{v/c_2}$
:::

```go file=examples/N12/scattering/scattering.go region=fit
m := 0
for i := range T {
    if T[i] > T[m] {
        m = i
    }
}
lo, hi := m, m
for lo > 0 && T[lo] > T[m]/2 {
    lo--
}
for hi < len(T)-1 && T[hi] > T[m]/2 {
    hi++
}
if T[lo] > T[m]/2 || T[hi] > T[m]/2 || hi-lo < 2 {
    return 0, 0, 0, ErrInput
}
var g [3][4]float64
for i := lo; i <= hi; i++ {
    s := E[i] - E[m]
    phi := [3]float64{1, s, s * s}
    for a := 0; a < 3; a++ {
        for b := 0; b < 3; b++ {
            g[a][b] += phi[a] * phi[b]
        }
        g[a][3] += phi[a] / T[i]
    }
}
c, ok := solve3(g)
if !ok || !(c[2] > 0) {
    return 0, 0, 0, ErrInput
}
Er = E[m] - c[1]/(2*c[2])
low := c[0] - c[1]*c[1]/(4*c[2])
if !(low > 0) {
    return 0, 0, 0, ErrInput
}
```

Với đỉnh thứ nhất của @fig:scat-resonance, phép khớp cho $E_r = 8.199$, $\Gamma = 0.414$ và $P = 0.9995$, so với $E_r = 8.189$ và $\Gamma = 0.412$ từ cực điểm $k_1$ của @ex:scat-two-barriers. Phép khớp tốt như vậy vì cực điểm nằm sát trục; với các đỉnh rộng, parabol chỉ là một phỏng đoán đầu tiên.

::: example ex:scat-packet (So sánh bó sóng với các hệ số)
Bó sóng của @fig:scat-opening là $\psi_0(x) = c \, e^{-(x + 48)^2/256 + 0.4 i x}$, và các số sóng của nó có mật độ $\propto e^{-128 (k - 0.4)^2}$, với trung bình $0.4$ và độ lệch chuẩn $\frac{1}{16}$. Mỗi sóng phẳng $e^{ikx}$ được truyền qua với xác suất $|t(k)|^2$, nên khối lượng truyền qua phải là $\int |\hat\psi_0|^2 |t|^2 = 0.7376$, trong đó $|t|^2$ là hàm trong @fig:scat-reflectionless với $a = 1$; tại chính $k = 0.4$, $|t|^2 = 0.7500$. Phương pháp tách bước của @alg:ston-split-step với bước $0.01$ trên $4096$ điểm của $[-200, 200)$ cho $0.7365$ tại $t = 120$, khi phần chậm nhất của bó sóng chưa đi qua giếng. Với $8192$ điểm của $[-400, 400)$, nó cho $0.73758$ tại $t = 200$, và dự đoán tới năm chữ số cũng là $0.73758$.
:::

::: check chk:scat-computing
1. Kiểm tra rằng ma trận truyền của một đoạn có định thức $1$, kể cả khi $\kappa$ thuần ảo.
2. Vì sao @alg:scat-breit-wigner khớp $1/|t|^2$ mà không khớp $|t|^2$?
:::
