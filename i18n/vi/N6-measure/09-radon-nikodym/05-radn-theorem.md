---
title: Định lý Radon-Nikodym
source: content/N6-measure/09-radon-nikodym/05-radn-theorem.md
source_hash: "6c41403b"
translator: agent
reviewed_by: ""
---

Làm sao tìm một mật độ $g$ của $\nu$ đối với $\mu$, khi nó tồn tại? Trên một khoảng nhỏ $I$ quanh $x$, $\nu(I) = \int_I g \, d\mu \approx g(x) \mu(I)$. Nên các tỉ số $\nu(I) / \mu(I)$ trên các khoảng ngày càng nhỏ phải dần tới $g(x)$. @fig:radn-ratios cho thấy điều này trên các khoảng nhị phân $I = (k 2^{-n}, (k + 1) 2^{-n}]$.

::: figure fig:radn-ratios {fig=n6-radn-ratios width=0.95}
Độ đo $\nu = g \cdot m$ trên $[0, 1]$, với $g(x) = 1 + 0.8 \sin 2\pi x$. Các hàm bậc thang là các tỉ số $\nu(I) / m(I)$ trên các khoảng nhị phân có độ dài $2^{-n}$, với $n = 2$, $4$ và $6$. Khi $n$ tăng chúng tiến gần tới $g$, được vẽ bằng một đường cong mảnh.
:::

::: algorithm alg:radn-dyadic (Tỉ số nhị phân của hai độ đo)
1. cho các hàm phân phối $F$ của $\nu$ và $M$ của $\mu$ trên $[0, 1]$, một điểm $x \in (0, 1]$ và một mức $n$
2. đặt $k = \lceil 2^n x \rceil - 1$, $s = k 2^{-n}$ và $t = (k + 1) 2^{-n}$
3. trả về $(F(t) - F(s)) / (M(t) - M(s))$, tỉ số $\nu(I) / \mu(I)$ trên $I = (s, t]$
:::

```go file=examples/N6/radon/radon.go region=dyadic
// x lies in (k w, (k+1) w], with w = 2^-n
w := math.Ldexp(1, -n)
k := math.Ceil(x/w) - 1
s, t := k*w, (k+1)*w
return (F(t) - F(s)) / (M(t) - M(s))
```

Với $\mu = m$ và một mật độ liên tục, các tỉ số dần tới $g(x)$ tại mọi điểm, theo định lý giá trị trung bình cho tích phân. Với $\mu = m$ và một mật độ khả tích, chúng dần tới $g(x)$ tại hầu khắp mọi điểm. Đó là định lý vi phân của Lebesgue, mà Chương 10 chứng minh. Ở đây ta chứng minh rằng mật độ tồn tại, theo một con đường khác.

::: theorem thm:radn-radon-nikodym (Định lý Radon-Nikodym)
Cho $\mu$ và $\nu$ là các độ đo σ-hữu hạn trên $(X, \mathcal{A})$ với $\nu \ll \mu$. Khi đó có một hàm đo được $g : X \to [0, \infty)$ với
$$ \nu(A) = \int_A g \, d\mu \qquad (A \in \mathcal{A}) , $$ {#eq:radn-rn}
và hai hàm như vậy bằng nhau $\mu$-hầu khắp nơi. Nếu $\nu$ là một độ đo có dấu với $\nu \ll \mu$, thì @eq:radn-rn đúng với một hàm $g$ khả tích đối với $\mu$ và duy nhất $\mu$-hầu khắp nơi.
:::

::: proof
Trước hết cho $\mu$ và $\nu$ hữu hạn, và đặt $\rho = \mu + \nu$. Với $f \in L^2(\rho)$, bất đẳng thức Hölder (@thm:lsp-holder) cho
$$ \Big| \int f \, d\nu \Big| \le \int |f| \, d\rho \le \rho(X)^{1/2} \Big( \int f^2 \, d\rho \Big)^{1/2} . $$
Một tập không đối với $\rho$ là tập không đối với $\nu$, nên $\Lambda f = \int f \, d\nu$ là một phiếm hàm tuyến tính bị chặn trên $L^2(\rho)$. Theo @prop:lsp-l2-functional có một $h \in L^2(\rho)$ với $\int f \, d\nu = \int f h \, d\rho$ với mọi $f \in L^2(\rho)$. Với $f = \mathbf{1}_A$ điều này nói rằng $0 \le \nu(A) = \int_A h \, d\rho \le \rho(A)$. Với $A = \{h < 0\}$ và $A = \{h > 1\}$ ta thấy các tập này là tập không đối với $\rho$, nên có thể lấy $0 \le h \le 1$. Vì $\rho = \mu + \nu$,
$$ \int f (1 - h) \, d\nu = \int f h \, d\mu . $$ {#eq:radn-von-neumann}
Đẳng thức này đúng với các hàm đo được bị chặn $f \ge 0$. Theo @thm:mct-monotone, áp dụng cho $\min(f, j)$, nó đúng với mọi hàm đo được $f \ge 0$.

Đặt $Z = \{h = 1\}$. Với $f = \mathbf{1}_Z$, @eq:radn-von-neumann cho $0 = \int_Z h \, d\mu = \mu(Z)$, nên cũng có $\nu(Z) = 0$. Bây giờ lấy $f = \mathbf{1}_{A \setminus Z} / (1 - h)$. Vế trái của @eq:radn-von-neumann là $\nu(A \setminus Z) = \nu(A)$, và vế phải là $\int_A g \, d\mu$ với $g = h / (1 - h)$ ngoài $Z$ và $g = 0$ trên $Z$.

Trong trường hợp σ-hữu hạn, tách $X$ thành các tập rời nhau $X_k$ có độ đo $\mu$ hữu hạn và độ đo $\nu$ hữu hạn. Trường hợp hữu hạn cho $g_k$ trên mỗi $X_k$. Khi đó $g = \sum_k g_k \mathbf{1}_{X_k}$ thỏa mãn @eq:radn-rn, theo tính cộng tính đếm được ở cả hai vế. Tính duy nhất và trường hợp $\nu$ có dấu là @exr:radn-rn-proof.
:::

Chứng minh này là của von Neumann. @fig:radn-von-neumann đi theo nó với $\mu = m$ và $\nu = 2x \, dx$ trên $[0, 1]$. Ở đây $\rho$ có mật độ $1 + 2x$, hàm biểu diễn $\Lambda$ là $h = \frac{2x}{1 + 2x}$, và $g = \frac{h}{1 - h} = 2x$.

::: figure fig:radn-von-neumann {fig=n6-radn-von-neumann width=0.95}
Chứng minh của von Neumann với $\mu = m$ và $\nu = 2x \, dx$ trên $[0, 1]$. Trái: mật độ $1$ của $\mu$, mật độ $2x$ của $\nu$ và mật độ $1 + 2x$ của $\rho = \mu + \nu$. Phải: hàm $h = \frac{2x}{1 + 2x}$ với $\int f \, d\nu = \int f h \, d\rho$, luôn nằm giữa $0$ và $1$, và mật độ $g = \frac{h}{1 - h} = 2x$.
:::

::: definition def:radn-derivative (Đạo hàm Radon-Nikodym)
Hàm $g$ của @thm:radn-radon-nikodym là **đạo hàm Radon-Nikodym** của $\nu$ đối với $\mu$, ký hiệu $\frac{d\nu}{d\mu}$. Nó được xác định sai khác một đẳng thức $\mu$-hầu khắp nơi.
:::

::: pitfall pit:radn-counting (Độ đo $\mu$ phải σ-hữu hạn)
Cho $\kappa$ là độ đo đếm trên các tập Borel của $[0, 1]$. Chỉ có $\emptyset$ là tập không đối với $\kappa$, nên $m \ll \kappa$. Nếu $m = g \cdot \kappa$, thì $0 = m(\{x\}) = g(x)$ với mọi $x$, nên $m = 0$, điều này sai. Độ đo đếm trên $[0, 1]$ không σ-hữu hạn.
:::

Các đạo hàm tuân theo các quy tắc mà ký hiệu gợi ra.

::: proposition prop:radn-chain-rule (Quy tắc dây chuyền)
Cho $\lambda$, $\nu$ và $\mu$ là các độ đo σ-hữu hạn với $\lambda \ll \nu \ll \mu$.

1. Với mọi hàm đo được $f \ge 0$, $\int f \, d\nu = \int f \frac{d\nu}{d\mu} \, d\mu$.
2. $\lambda \ll \mu$ và $\frac{d\lambda}{d\mu} = \frac{d\lambda}{d\nu} \frac{d\nu}{d\mu}$ $\mu$-hầu khắp nơi.
:::

::: proof
Phần 1 là @eq:mct-density với $\nu = \frac{d\nu}{d\mu} \cdot \mu$. Với phần 2, một tập không đối với $\mu$ là tập không đối với $\nu$ và do đó là tập không đối với $\lambda$. Theo phần 1 với $f = \mathbf{1}_A \frac{d\lambda}{d\nu}$, $\lambda(A) = \int_A \frac{d\lambda}{d\nu} \, d\nu = \int_A \frac{d\lambda}{d\nu} \frac{d\nu}{d\mu} \, d\mu$. Tính duy nhất trong @thm:radn-radon-nikodym kết thúc chứng minh.
:::

::: check chk:radn-theorem
1. Tìm $\frac{d\nu}{dm}$ với $\nu(A) = \int_A e^{-x} \, dx$ trên $[0, \infty)$, và tìm $\frac{dm}{d\nu}$.
2. Trong chứng minh của von Neumann, vì sao phiếm hàm $\Lambda$ được định nghĩa tốt trên $L^2(\rho)$, khi các phần tử của nó là các lớp hàm?
3. Cho $\mu$ và $\nu$ hữu hạn với $\nu \le \mu$. Chứng minh rằng $0 \le \frac{d\nu}{d\mu} \le 1$ hầu khắp nơi.
:::
