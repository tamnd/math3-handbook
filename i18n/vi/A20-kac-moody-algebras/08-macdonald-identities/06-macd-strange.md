---
title: "Công thức lạ"
source: content/A20-kac-moody-algebras/08-macdonald-identities/06-macd-strange.md
source_hash: "11caf631"
translator: agent
reviewed_by: ""
---

Số mũ $n(\beta)$ của đồng nhất thức Macdonald chứa số $|\dot\rho|^2/(2h^\vee)$. Số này luôn bằng $\dim \dot{\mathfrak{g}}/24$. Vậy một phép dời các số mũ một lượng $\dim \dot{\mathfrak{g}}/24$ biến chúng thành các bình phương độ dài.

## Phát biểu

::: theorem thm:macd-strange (Công thức lạ) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ là một đại số Lie đơn, với dạng chuẩn hóa và số Coxeter đối ngẫu $h^\vee$. Khi đó
$$ |\dot\rho|^2 = \frac{h^\vee \dim \dot{\mathfrak{g}}}{12} . $$ {#eq:macd-strange}
:::

Đây là **công thức lạ** (strange formula). Macdonald dẫn công thức này dưới tên gọi đó từ cuốn sách của Freudenthal và de Vries [@macdonald1972, p. 95]. Ông và Demazure viết nó cho dạng Killing, và khi đó nó trở thành $|\dot\rho|^2 = \dim \dot{\mathfrak{g}}/24$ [@demazure1977, p. 192]. Chứng minh của @lem:macd-trace dưới đây chỉ ra rằng hai cách viết này của công thức tương đương với nhau.

Với $\mathfrak{sl}_2$, ta có $\dot\rho = \alpha/2$, nên $|\dot\rho|^2 = \frac12$, và $h^\vee \dim \dot{\mathfrak{g}}/12 = 2 \cdot 3/12 = \frac12$. Với $\mathfrak{sl}_3$, ta có $\dot\rho = \theta$, nên $|\dot\rho|^2 = 2$, và $3 \cdot 8/12 = 2$. Bảng cho cả hai vế với mọi kiểu. Cột $h^\vee$ là bảng của @sec:gcmx-marks, và $\dim \dot{\mathfrak{g}} = \ell + |\dot\Delta|$.

| Kiểu | $h^\vee$ | $\dim \dot{\mathfrak{g}}$ | $\lvert\dot\rho\rvert^2$ |
| --- | --- | --- | --- |
| $A_\ell$ | $\ell + 1$ | $\ell(\ell + 2)$ | $\ell(\ell + 1)(\ell + 2)/12$ |
| $B_\ell$ | $2\ell - 1$ | $\ell(2\ell + 1)$ | $\ell(2\ell + 1)(2\ell - 1)/12$ |
| $C_\ell$ | $\ell + 1$ | $\ell(2\ell + 1)$ | $\ell(2\ell + 1)(\ell + 1)/12$ |
| $D_\ell$ | $2\ell - 2$ | $\ell(2\ell - 1)$ | $\ell(2\ell - 1)(\ell - 1)/6$ |
| $E_6$ | $12$ | $78$ | $78$ |
| $E_7$ | $18$ | $133$ | $399/2$ |
| $E_8$ | $30$ | $248$ | $620$ |
| $F_4$ | $9$ | $52$ | $39$ |
| $G_2$ | $4$ | $14$ | $14/3$ |

Cột cuối là tích của hai cột đứng trước nó, chia cho $12$. Hàm `Strange` thì tính $|\dot\rho|^2$ theo cách khác, từ các tọa độ của $\dot\rho$ và ma trận Gram của các nghiệm đơn. Phép kiểm thử `TestStrange` so sánh hai số dưới dạng phân số chính xác với mọi kiểu có hạng không quá $8$, và so sánh chúng với bảng.

```go file=examples/A20/macdonald/macdonald.go region=strange
// Strange returns |ρ̇|^2 and h^∨ dim / 12, the two sides of the strange formula.
func (f *Finite) Strange() (lhs, rhs *big.Rat) {
    return f.Form(f.Rho, f.Rho), big.NewRat(f.HDual*int64(f.Dim), 12)
}

```

## Một vết

Chứng minh cần thêm một sự kiện về các nghiệm. Sự kiện đó nói rằng tổng các bình phương của các dạng tuyến tính $(\alpha \mid \cdot)$ là một bội của chính dạng song tuyến tính.

::: lemma lem:macd-trace (Các bình phương của các nghiệm) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ đơn, với dạng chuẩn hóa. Với mọi $\lambda \in \dot{\mathfrak{h}}^*$,
$$ \sum_{\alpha \in \dot\Delta_+} (\alpha \mid \lambda)^2 = h^\vee\, |\lambda|^2 . $$ {#eq:macd-trace}
:::

::: proof
Cho $\kappa$ là dạng Killing của $\dot{\mathfrak{g}}$. Theo @sec:afla-loop, dạng chuẩn hóa là $(x \mid y) = c\,\kappa(x, y)$ với một hằng số $c$, và $\nu^{-1}(\mu) = t_\mu/c$. Viết $(\lambda, \mu)_\kappa = \kappa(t_\lambda, t_\mu)$ cho dạng trên $\dot{\mathfrak{h}}^*$ đến từ $\kappa$. Khi đó
$$ (\lambda \mid \mu) = c\,\kappa(t_\lambda/c, t_\mu/c) = \frac{(\lambda, \mu)_\kappa}{c} . $$
*Vết của phần tử Casimir.* Cho $x_1, \dots, x_n$ là một cơ sở của $\dot{\mathfrak{g}}$, và $x'_1, \dots, x'_n$ là cơ sở đối ngẫu của nó đối với $\kappa$. Phần tử Casimir $C = \sum_i x_i x'_i$ (@def:ssla-casimir) tác động trên môđun phụ hợp bởi $\sum_i \operatorname{ad} x_i \operatorname{ad} x'_i$. Vết của nó là $\sum_i \kappa(x_i, x'_i) = n = \dim \dot{\mathfrak{g}}$.

*Giá trị của phần tử Casimir.* Môđun phụ hợp là bất khả quy, vì $\dot{\mathfrak{g}}$ đơn. Nghiệm cao nhất $\theta$ (@prop:dynk-highest) có $[x, e_\theta] = 0$ với mọi $x$ trong một không gian nghiệm dương, vì $\theta + \alpha$ không là nghiệm. Vậy môđun phụ hợp là một môđun trọng cao nhất với trọng cao nhất $\theta$. Theo @prop:wchf-casimir-value, $C$ tác động trên nó như số $(\theta, \theta + 2\dot\rho)_\kappa$. Vết bằng số này nhân với $n$, nên $(\theta, \theta + 2\dot\rho)_\kappa = 1$.

*Hằng số.* Theo @eq:afla-finite-form, $(\theta \mid \theta) = 2$ và $\theta^\vee = \nu^{-1}(\theta)$. Vậy $(\dot\rho \mid \theta) = \langle \dot\rho, \theta^\vee \rangle = h^\vee - 1$, theo @prop:afla-weights và nhận xét sau nó. Do đó
$$ \frac1c = \frac{(\theta, \theta + 2\dot\rho)_\kappa}{c} = (\theta \mid \theta + 2\dot\rho) = 2 + 2(h^\vee - 1) = 2h^\vee . $$
*Tổng.* Cho $h = \nu^{-1}(\lambda)$; khi đó $(\alpha \mid \lambda) = \alpha(h)$. Ánh xạ $\operatorname{ad} h$ bằng $0$ trên $\dot{\mathfrak{h}}$ và là phép nhân với $\alpha(h)$ trên đường thẳng $\dot{\mathfrak{g}}_\alpha$ (@thm:rtsp-dim-one). Vậy
$$ \sum_{\alpha \in \dot\Delta} \alpha(h)^2 = \operatorname{tr}\big((\operatorname{ad} h)^2\big) = \kappa(h, h) = \frac{(h \mid h)}{c} = 2h^\vee |\lambda|^2 . $$
Các nghiệm đi theo từng cặp $\pm\alpha$ có cùng bình phương $(\alpha \mid \lambda)^2$. Một nửa của tổng là @eq:macd-trace.
:::

Chứng minh cũng cho $(\lambda, \mu)_\kappa = (\lambda \mid \mu)/(2h^\vee)$. Vậy với dạng Killing, @eq:macd-strange trở thành $|\dot\rho|^2_\kappa = \dim \dot{\mathfrak{g}}/24$. Với $\mathfrak{sl}_3$ và $\lambda = \dot\rho$, ba nghiệm dương cho $1 + 1 + 4 = 6 = 3 \cdot 2$. Hàm `TraceForm` kiểm tra @eq:macd-trace trên một cơ sở với mọi kiểu có hạng không quá $8$.

## Chứng minh bằng toán tử Laplace

Cho $E$ là bao tuyến tính thực của $\dot\Delta$ trong $\dot{\mathfrak{h}}^*$. Dạng Killing xác định dương trên $E$ (@sec:rtsp-euclidean). Trên $E$, dạng chuẩn hóa bằng $2h^\vee$ nhân với dạng Killing, theo chứng minh của @lem:macd-trace, nên nó cũng xác định dương. Cố định một cơ sở trực chuẩn $\varepsilon_1, \dots, \varepsilon_\ell$ của $E$. Cho $y_1, \dots, y_\ell$ là các biến, và xem $\lambda = \sum_i y_i\varepsilon_i$ như một điểm của $E$ với các tọa độ biến thiên. Với $\mu = \sum_i \mu_i \varepsilon_i \in E$, đặt
$$ L_\mu = (\mu \mid \lambda) = \sum_i \mu_i y_i , \qquad \Delta = \sum_i \frac{\partial^2}{\partial y_i^2} . $$
Khi đó $\partial L_\mu/\partial y_i = \mu_i$, và do đó
$$ \Delta\, \frac{L_\mu^{k+2}}{(k + 2)!} = |\mu|^2\, \frac{L_\mu^k}{k!} \qquad (k \ge 0) . $$ {#eq:macd-laplace}
Cho $N = |\dot\Delta_+|$, và cho
$$ P = \prod_{\alpha \in \dot\Delta_+} L_\alpha , $$
một đa thức thuần nhất bậc $N$. Nó khác $0$, vì mỗi $L_\alpha$ khác $0$. Với một đa thức thuần nhất $f$ bậc $k$, ta có công thức Euler $\sum_i y_i\, \partial f/\partial y_i = kf$.

::: proof
Kế hoạch của chứng minh gồm bốn dòng.

1. Một ánh xạ mũ biến đồng nhất thức mẫu thức của $\dot{\mathfrak{g}}$ thành một đồng nhất thức giữa các chuỗi lũy thừa theo $y_1, \dots, y_\ell$.
2. Các phần bậc $N$ và bậc $N + 2$ của vế tích là $P$ và $\frac{h^\vee}{24}|\lambda|^2 P$, theo @lem:macd-trace.
3. Ở vế tổng, $\Delta$ hạ bậc đi $2$ và nhân với $|\dot\rho|^2$. Vậy $P$ điều hòa.
4. Ta tính $\Delta(|\lambda|^2 P) = 2(\ell + 2N)P$ và so sánh các phần bậc $N$.

*Bước 1.* Cho $\mathbb{R}[\![y]\!]$ là vành các chuỗi lũy thừa hình thức theo $y_1, \dots, y_\ell$. Với một chuỗi $s$ không có số hạng hằng, đặt $\exp s = \sum_{k \ge 0} s^k/k!$; khi đó $\exp(s + t) = \exp s \exp t$. Các trọng của @eq:wchf-identity nằm trong $\frac12\dot\Lambda \subset E$. Vậy có một đồng cấu vành $\Psi : \mathbb{Z}[\tfrac12\dot\Lambda] \to \mathbb{R}[\![y]\!]$ với $\Psi(e^\mu) = \exp L_\mu$. Áp dụng nó cho @eq:wchf-identity:
$$ \sum_{\dot w \in \dot W} \varepsilon(\dot w) \exp L_{\dot w\dot\rho} = \prod_{\alpha \in \dot\Delta_+} 2\sinh \frac{L_\alpha}{2} , $$
trong đó $2\sinh(s/2) = \exp(s/2) - \exp(-s/2)$.

*Bước 2.* Ta có $2\sinh(s/2) = s + s^3/24 + \cdots$, chỉ gồm các lũy thừa lẻ của $s$. Vậy mỗi nhân tử là $L_\alpha(1 + L_\alpha^2/24 + g_\alpha)$, trong đó $g_\alpha$ chỉ có các số hạng bậc ít nhất $4$. Tích là
$$ P \Big( 1 + \frac{1}{24} \sum_{\alpha \in \dot\Delta_+} L_\alpha^2 + g \Big) = P \Big( 1 + \frac{h^\vee}{24}|\lambda|^2 + g \Big) , $$
với $g$ có bậc ít nhất $4$ và $|\lambda|^2 = \sum_i y_i^2$. Dạng thứ hai đúng theo @lem:macd-trace, vì hai vế là các đa thức trùng nhau tại mọi điểm thực. Cho $F_k$ là phần bậc $k$ của vế trái:
$$ F_k = \sum_{\dot w \in \dot W} \varepsilon(\dot w) \frac{L_{\dot w\dot\rho}^k}{k!} . $$
Khi đó $F_k = 0$ với $k < N$, $F_N = P$, $F_{N+1} = 0$ và $F_{N+2} = \frac{h^\vee}{24}|\lambda|^2 P$.

*Bước 3.* Nhóm $\dot W$ giữ nguyên dạng, nên $|\dot w\dot\rho|^2 = |\dot\rho|^2$. Khi đó @eq:macd-laplace, áp dụng cho từng số hạng, cho
$$ \Delta F_{k+2} = |\dot\rho|^2 F_k \qquad (k \ge 0) . $$
Với $N \ge 2$, điều này cho $\Delta P = \Delta F_N = |\dot\rho|^2 F_{N-2} = 0$. Với $N = 1$, $P$ tuyến tính và cũng có $\Delta P = 0$. Vậy $P$ điều hòa.

*Bước 4.* Với các đa thức $f$ và $u$, ta có $\Delta(fu) = f\Delta u + 2\sum_i (\partial f/\partial y_i)(\partial u/\partial y_i) + u\Delta f$. Lấy $f = |\lambda|^2$ và $u = P$. Khi đó $\Delta f = 2\ell$, $\partial f/\partial y_i = 2y_i$ và $\Delta P = 0$, nên theo công thức Euler
$$ \Delta(|\lambda|^2 P) = 4\sum_i y_i \frac{\partial P}{\partial y_i} + 2\ell P = 2(\ell + 2N) P . $$
Bước 3 với $k = N$ cho $\Delta F_{N+2} = |\dot\rho|^2 P$. Theo Bước 2, vế trái là $\frac{h^\vee}{24} \cdot 2(\ell + 2N)P$. Vì $P \ne 0$ và $\mathbb{R}[y]$ là một miền nguyên,
$$ |\dot\rho|^2 = \frac{h^\vee(\ell + 2N)}{12} . $$
Các không gian nghiệm là các đường thẳng (@thm:rtsp-dim-one), nên $\dim \dot{\mathfrak{g}} = \ell + 2N$. Đây là @eq:macd-strange.
:::

Chứng minh không dùng @thm:macd-eta hay một đại số afin nào. Nó chỉ dùng đồng nhất thức mẫu thức của $\dot{\mathfrak{g}}$ và một vết. @fig:macd-strange vẽ ba chuỗi của Bước 2 với $\mathfrak{sl}_3$, dọc theo đường thẳng $\lambda = s\dot\rho$. Ở đó $L_{\alpha_1} = L_{\alpha_2} = s$, $L_\theta = 2s$ và $|\lambda|^2 = 2s^2$, nên $P = 2s^3$ và $\frac{h^\vee}{24}|\lambda|^2 = s^2/4$.

::: figure fig:macd-strange {fig=a20-macd-strange width=0.8}
Ba số hạng của Bước 2 với $\mathfrak{sl}_3$ trên đường thẳng $\lambda = s\dot\rho$, mỗi số hạng được chia cho $P = 2s^3$. Đường cong liền là vế tích chia cho $P$, đường cong nét đứt là $1 + s^2/4$, và đường chấm chấm là $1$. Tại $s = 0$, hai đường cong đầu trùng nhau đến các số hạng bậc $2$.
:::

## Hàm eta

Trong đồng nhất thức Macdonald, @eq:macd-exponent nói rằng
$$ n(\beta) = \frac{|\dot\rho + h^\vee\beta|^2 - |\dot\rho|^2}{2h^\vee} . $$
Theo @eq:macd-strange, số bị trừ là $\dim \dot{\mathfrak{g}}/24$. Đặt
$$ \eta(q) = q^{1/24}\varphi(q) = q^{1/24} \prod_{n \ge 1} (1 - q^n) , $$
một chuỗi theo các lũy thừa của $q^{1/24}$. Với $q = e^{2\pi i\tau}$, đây là hàm eta Dedekind; Demazure dùng cùng chuỗi hình thức này [@demazure1977, p. 191].

::: corollary cor:macd-eta-function (Các lũy thừa của hàm eta) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $\dot{\mathfrak{g}}$ đơn, với dạng chuẩn hóa. Khi đó
$$ \eta(q)^{\dim \dot{\mathfrak{g}}} = \sum_{\beta \in M} d(h^\vee\beta)\, q^{|\dot\rho + h^\vee\beta|^2/(2h^\vee)} . $$ {#eq:macd-eta-function}
:::

::: proof
Nhân @eq:macd-eta với $q^{\dim \dot{\mathfrak{g}}/24}$. Ở vế trái, ta được $\eta(q)^{\dim \dot{\mathfrak{g}}}$. Ở vế phải, $\dim \dot{\mathfrak{g}}/24 = |\dot\rho|^2/(2h^\vee)$ theo @thm:macd-strange, nên số mũ $n(\beta) + |\dot\rho|^2/(2h^\vee)$ là $|\dot\rho + h^\vee\beta|^2/(2h^\vee)$.
:::

Với $\mathfrak{sl}_2$, $\beta = k\alpha$ cho $|\dot\rho + 2\beta|^2/4 = (4k + 1)^2/8$, và $d(2k\alpha) = 4k + 1$. Vậy
$$ \eta(q)^3 = \sum_{k \in \mathbb{Z}} (4k + 1)\, q^{(4k + 1)^2/8} = q^{1/8} - 3q^{9/8} + 5q^{25/8} - 7q^{49/8} + \cdots . $$
Demazure đưa ra dạng này của đồng nhất thức của Jacobi cho $\varphi^3$ [@demazure1977, p. 192]. Với $\mathfrak{sl}_3$, số mũ là $(x^2 + xy + y^2)/9$, theo ký hiệu của @sec:macd-eta.

Bây giờ tổng trong @eq:macd-eta-function có một dạng gọn. Đặt $\mu = \dot\rho + h^\vee\beta$. Số $d(h^\vee\beta)$ bằng $P(\mu)/P(\dot\rho)$, trong đó $P(\mu) = \prod_{\alpha > 0} (\alpha \mid \mu)$ là đa thức điều hòa của chứng minh. Vậy
$$ \eta(q)^{\dim \dot{\mathfrak{g}}} = \frac{1}{P(\dot\rho)} \sum_{\mu \in \dot\rho + h^\vee M} P(\mu)\, q^{|\mu|^2/(2h^\vee)} . $$
Tổng chạy trên một dàn bị dời. Mỗi điểm được tính với giá trị của một đa thức điều hòa, và với $q$ mũ một bội của bình phương độ dài của điểm đó. Không có nhân tử $q^{1/24}$, các số mũ sẽ không phải là các bình phương độ dài. Macdonald nhận xét rằng nhân tử $q^{\dim \dot{\mathfrak{g}}/24}$ ở vế trái được công thức lạ giải thích ở vế phải [@macdonald1972, p. 95].

::: check chk:macd-strange

1. Với $B_2$, lấy các nghiệm dài có bình phương độ dài $2$; khi đó các nghiệm dương là $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1$ và $\varepsilon_2$. Tìm $\dot\rho$, kiểm tra @eq:macd-strange, và kiểm tra @eq:macd-trace với $\lambda = a\varepsilon_1 + b\varepsilon_2$.
2. Chỉ ra rằng $F_k = 0$ khi $N + k$ lẻ, chỉ dùng vế tổng. (Thay $\dot w$ bởi $\dot w\dot w_0$.)
:::
