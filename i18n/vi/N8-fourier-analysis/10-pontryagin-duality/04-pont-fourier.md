---
title: "Biến đổi Fourier trên một nhóm"
source: content/N8-fourier-analysis/10-pontryagin-duality/04-pont-fourier.md
source_hash: "48b6d8e2"
translator: agent
reviewed_by: ""
---

::: definition def:pont-fourier (Biến đổi Fourier trên $G$)
Cho $G$ là một nhóm LCA với độ đo Haar $dx$, và cho $f \in L^1(G)$. Phép **biến đổi Fourier trên nhóm abel compact địa phương** gửi $f$ đến hàm
$$ \hat f(\chi) = \int_G f(x) \, \overline{\chi(x)} \, dx , \qquad \chi \in \hat G . $$ {#eq:pont-fourier}
:::

::: lean def:pont-fourier
:::

Với các tọa độ của @thm:pont-dual-examples đây là cột cuối của bảng trong Mục 10.1. Ta viết $\hat f(\xi)$ hoặc $\hat f(n)$ cho giá trị tại đặc trưng có tọa độ đó. Theo @prop:pont-gelfand, $\hat f(\chi) = \varphi_\chi(f)$. Vậy $f \mapsto \hat f$ là [[gelfand-transform|biến đổi Gelfand]] của $L^1(G)$ (@def:gelf-transform), và các tính chất đại số của nó đúng cho mọi nhóm:
$$ \widehat{f * g} = \hat f \, \hat g , \qquad \widehat{\tau_h f}(\chi) = \overline{\chi(h)} \, \hat f(\chi) , \qquad \widehat{\psi f}(\chi) = \hat f(\chi \overline{\psi}) , \qquad \widehat{f^*} = \overline{\hat f} , $$ {#eq:pont-rules}
trong đó $\psi \in \hat G$ và $f^*(x) = \overline{f(-x)}$. Công thức thứ nhất là @eq:pont-multiplicative, và các công thức khác suy ra từ định nghĩa và tính bất biến của độ đo.

::: proposition prop:pont-riemann-lebesgue (Bổ đề Riemann-Lebesgue trên $G$) {lean="none: thư viện này chỉ có cận trên theo chuẩn của `f`, chưa có việc biến đổi triệt tiêu ở vô cực"}
Cho $f \in L^1(G)$. Khi đó $\hat f$ liên tục trên $\hat G$ với $|\hat f| \le \lVert f \rVert_1$, và nó triệt tiêu tại vô cùng: với mỗi $\varepsilon > 0$ tập $\{ \chi : |\hat f(\chi)| \ge \varepsilon \}$ là compact.
:::

::: proof
Cận trên đúng vì $|\chi| = 1$, và tính liên tục là phần 2 của @prop:pont-gelfand. Cho $D = \hat G \cup \{0\}$ là tập compact theo tôpô yếu-sao trong chứng minh của phần 3. Trên đó $\varphi \mapsto \varphi(f)$ liên tục, với giá trị $0$ tại $\varphi = 0$. Vậy $\{\varphi \in D : |\varphi(f)| \ge \varepsilon\}$ đóng trong $D$, do đó compact, và nó nằm trong $\hat G$.
:::

Trên $\mathbb{R}^n$ và trên $\mathbb{T}$ đây là bổ đề của các Chương 5 và 1, được chứng minh ở đây mà không dùng hàm trơn. Trên $\mathbb{Z}$ nó chỉ nói rằng $\hat f$ liên tục, vì $\hat{\mathbb{Z}}$ là compact.

Các biến đổi $\hat f$ lập thành một đại số con của không gian $C_0(\hat G)$ các hàm liên tục triệt tiêu tại vô cùng. Theo @eq:pont-rules nó chứa $\overline{\hat f}$ cùng với $\hat f$. Nó tách các điểm của $\hat G$, và không $\chi$ nào là một không điểm chung. Vậy theo định lý của Stone và Weierstrass (@lem:gelf-complex-sw), áp dụng trên $D$ sau khi thêm các hằng số, các biến đổi trù mật trong $C_0(\hat G)$.

## Nhóm compact và nhóm rời rạc

::: theorem thm:pont-compact-discrete (Nhóm compact và nhóm rời rạc)
Cho $G$ là một nhóm LCA.

1. Nếu $G$ là compact, thì $\hat G$ rời rạc.
2. Nếu $G$ rời rạc, thì $\hat G$ là compact.
:::

::: proof
1. Lấy $K = G$ và $\varepsilon = 1$ trong @eq:pont-neighbourhood. Với $\chi \in W(G, 1)$ ảnh $\chi(G)$ là một nhóm con của đường tròn nằm trong nửa mặt phẳng $\operatorname{Re} z > \frac12$. Nếu nó chứa một $e^{i\alpha} \ne 1$ với $0 < |\alpha| < \frac{\pi}{3}$, thì một lũy thừa $e^{im\alpha}$ có $\frac{\pi}{3} \le |m\alpha| \le \frac{2\pi}{3}$, ở ngoài nửa mặt phẳng này. Vậy $W(G, 1) = \{1\}$. Do đó $1$ là một điểm mở của $\hat G$, và nhờ phép tịnh tiến mọi điểm đều mở.
2. Các tập con compact của một nhóm rời rạc là hữu hạn, nên $\hat G$ có tôpô hội tụ điểm. Nó là không gian con gồm các ánh xạ $\chi$ trong tích $\mathbb{T}^G$ với $\chi(x + y) = \chi(x) \chi(y)$ với mọi $x, y$. Các điều kiện này là đóng, và $\mathbb{T}^G$ là compact theo định lý Tychonoff (@thm:tych-tychonoff).
:::

::: lean thm:pont-compact-discrete
:::

Trên một nhóm compact các đặc trưng trực giao với nhau. Cho độ đo Haar có tổng khối lượng $1$. Nếu $\chi \ne 1$, chọn $h$ với $\chi(h) \ne 1$. Theo tính bất biến $\int \chi(x) \, dx = \chi(h) \int \chi(x) \, dx$, nên
$$ \int_G \chi(x) \, \overline{\psi(x)} \, dx = \begin{cases} 1 , & \chi = \psi , \\ 0 , & \chi \ne \psi . \end{cases} $$ {#eq:pont-orthogonal}
Điều này cho hệ trực chuẩn $e_n$ trên $\mathbb{T}$ và các hệ thức trực giao của @thm:fagr-orthogonality.

## Các tích

::: proposition prop:pont-dual-product (Đối ngẫu của một tích) {lean="none: Mathlib has no dual of a product of locally compact abelian groups"}
Cho $G$ và $H$ là các nhóm LCA. Với $\chi \in \hat G$ và $\psi \in \hat H$ cho $(\chi \otimes \psi)(x, y) = \chi(x) \psi(y)$. Khi đó $(\chi, \psi) \mapsto \chi \otimes \psi$ là một đẳng cấu nhóm tôpô $\hat G \times \hat H \cong \widehat{G \times H}$.
:::

::: proof
Ánh xạ này là một đồng cấu. Một đặc trưng $\omega$ của $G \times H$ thỏa mãn $\omega(x, y) = \omega(x, 0) \, \omega(0, y)$, nên nó đến từ $\chi = \omega(\cdot, 0)$ và $\psi = \omega(0, \cdot)$ và không từ cặp nào khác. Một tập con compact của $G \times H$ nằm trong một tích $K \times L$ của các tập compact, là các hình chiếu của nó, và ta có thể giả sử $0 \in K$ và $0 \in L$. Nếu $|\chi - 1| < \frac{\varepsilon}{2}$ trên $K$ và $|\psi - 1| < \frac{\varepsilon}{2}$ trên $L$, thì $|\chi \otimes \psi - 1| < \varepsilon$ trên $K \times L$. Ngược lại, nếu $|\chi \otimes \psi - 1| < \varepsilon$ trên $K \times L$, các điểm $(x, 0)$ và $(0, y)$ cho $|\chi - 1| < \varepsilon$ trên $K$ và $|\psi - 1| < \varepsilon$ trên $L$.
:::

Vậy đối ngẫu của $\mathbb{R}^n$ là $\mathbb{R}^n$ với các đặc trưng $e^{2\pi i x \cdot \xi}$. Đối ngẫu của hình xuyến $\mathbb{T}^m$ là $\mathbb{Z}^m$, với các đặc trưng $e^{i(n_1 \theta_1 + \dots + n_m \theta_m)}$. @fig:pont-torus cho thấy trường hợp $m = 2$.

::: figure fig:pont-torus {fig=n8-pont-torus width=0.95}
Bên trái: hình xuyến $\mathbb{T}^2$, vẽ thành hình vuông $[0, 2\pi)^2$ với các cạnh đối được dán lại, và các đường thẳng mà trên đó đặc trưng $e^{i(2\theta_1 + \theta_2)}$ có giá trị $1$. Bên phải: đối ngẫu $\mathbb{Z}^2$ của nó với điểm $(2, 1)$ của đặc trưng này. Các mũi tên có hướng $(2, 1)$, vuông góc với các đường thẳng.
:::

Một nhóm abel hữu hạn $G$ là một tích của các nhóm cyclic, nên $\hat G$ đẳng cấu với $G$ theo @prop:fagr-product.

::: algorithm alg:pont-characters (Các đặc trưng của một tích hữu hạn các nhóm cyclic)
1. đầu vào: các cấp $n_1, \dots, n_r$ và một phần tử $x = (x_1, \dots, x_r)$.
2. Đặt $M = n_1 \cdots n_r$. Với mỗi chỉ số $k = 0, \dots, M - 1$ viết $k$ trong hệ cơ số hỗn hợp thành $(k_1, \dots, k_r)$ với $0 \le k_i < n_i$.
3. Tính $t = \sum_i \frac{k_i x_i \bmod n_i}{n_i}$ và lưu $e^{2\pi i t}$.
4. đầu ra: các giá trị tại $x$ của $M$ đặc trưng.
:::

```go file=examples/N8/lca/lca.go region=characters
for k := range vals {
    t, q := 0.0, k
    for i, n := range orders {
        t += float64(q%n*x[i]%n) / float64(n)
        q /= n
    }
    sin, cos := math.Sincos(2 * math.Pi * t)
    vals[k] = complex(cos, sin)
}
```

Với $G = \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$ và $x = (1, 1)$ chương trình liệt kê $6$ căn bậc sáu của đơn vị, mỗi căn một lần. Vậy $x$ sinh ra $G$, và $G \cong \mathbb{Z}/6\mathbb{Z}$. Với $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$ và $x = (1, 1)$ nó chỉ tìm thấy $4$ căn bậc bốn của đơn vị, mỗi căn hai lần.

::: check chk:pont-fourier
1. Giá trị $\hat f(1)$ tại đặc trưng tầm thường là gì, với $f \in L^1(G)$?
2. Đối ngẫu của nhóm rời rạc $\mathbb{Q}$ có compact không?
3. Những đặc trưng nào của $\mathbb{T}^2$ là hằng trên đường chéo $\{(\theta, \theta)\}$?
:::
