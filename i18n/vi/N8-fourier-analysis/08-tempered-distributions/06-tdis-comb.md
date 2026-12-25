---
title: "Phân bố tuần hoàn và lược Dirac"
source: content/N8-fourier-analysis/08-tempered-distributions/06-tdis-comb.md
source_hash: "121743fd"
translator: agent
reviewed_by: ""
---

Đặt một khối lượng đơn vị tại mỗi số nguyên. Kết quả là một độ đo trên $\mathbb{R}$ có khối lượng toàn phần vô hạn, và biến đổi của nó là chính độ đo đó. Đây là công thức tổng Poisson của Chương 7, đọc như một phát biểu duy nhất trên $\mathcal{S}'(\mathbb{R})$.

## Lược

::: definition def:tdis-comb (Lược Dirac)
Cho $L$ là một dàn trong $\mathbb{R}^n$. Ta gọi **lược Dirac** của $L$ là phân bố ôn hòa
$$ \delta_L = \sum_{v \in L} \delta_v , \qquad \delta_L(\varphi) = \sum_{v \in L} \varphi(v) . $$ {#eq:tdis-comb}
Với $L = \mathbb{Z}$ nó là lược của các số nguyên.
:::

::: lean def:tdis-comb
:::

Lược là ôn hòa. Theo @eq:tdis-weight, $|\varphi(v)| \le C_n (1 + |v|^2)^{-n} q_{2n}(\varphi)$. Tổng của $(1 + |v|^2)^{-n}$ trên $L$ hữu hạn, vì $L = B\mathbb{Z}^n$ với $B$ khả nghịch, và $|Bk| \ge c|k|$ với một $c > 0$ nào đó. Các tổng riêng trên các $v$ với $|v| \le R$ dần tới $\delta_L$ trong $\mathcal{S}'(\mathbb{R}^n)$.

::: theorem thm:tdis-comb (Biến đổi của lược) {lean="none: thư viện này chỉ có lược của các số nguyên, chưa có lược của một dàn trong `ℝⁿ`"}
Cho $L$ là một dàn trong $\mathbb{R}^n$ với dàn đối ngẫu $L^*$ (@def:psum-lattice-dual). Khi đó
$$ \hat \delta_L = \frac{1}{\operatorname{vol}(L)} \, \delta_{L^*} . $$ {#eq:tdis-comb-transform}
Nói riêng, lược của $\mathbb{Z}$ là biến đổi của chính nó, và trong $\mathcal{S}'(\mathbb{R})$
$$ \sum_{k \in \mathbb{Z}} e^{2\pi i k x} = \sum_{k \in \mathbb{Z}} \delta_k . $$ {#eq:tdis-comb-series}
:::

::: proof
Cho $\varphi \in \mathcal{S}(\mathbb{R}^n)$. Áp dụng @thm:psum-lattice tại $x = 0$ cho $f = \hat \varphi$, một hàm nằm trong $\mathcal{S}(\mathbb{R}^n)$ và có $\hat f(w) = \varphi(-w)$. Điều này cho
$$ \hat \delta_L(\varphi) = \sum_{v \in L} \hat \varphi(v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \varphi(-w) = \frac{1}{\operatorname{vol}(L)} \, \delta_{L^*}(\varphi) , $$
vì $-L^* = L^*$. Dàn $\mathbb{Z}$ có thể tích $1$ và là đối ngẫu của chính nó. Theo phần 1 của @prop:tdis-delta-transform, biến đổi của $\sum_{|k| \le N} \delta_k$ là $\sum_{|k| \le N} e^{2\pi i k \xi}$. Theo phần 2 của @thm:tdis-isomorphism, các biến đổi này dần tới $\hat \delta_{\mathbb{Z}} = \delta_{\mathbb{Z}}$.
:::

@fig:tdis-comb vẽ một trường hợp với $\operatorname{vol}(L) = 2$.

::: figure fig:tdis-comb {fig=n8-tdis-comb width=0.95}
Trái: lược của dàn $2\mathbb{Z}$, với một khối lượng đơn vị tại mỗi số nguyên chẵn. Phải: biến đổi của nó, tức lược của $\frac12 \mathbb{Z}$ với khối lượng $\frac12$ tại mỗi điểm.
:::

N7 phát biểu chuỗi @eq:tdis-comb-series mà không chứng minh, cho chu kỳ $2\pi$. Phép đổi biến $x \mapsto \frac{x}{2\pi}$, phần 4 của @prop:tdis-operations, biến $\delta_k$ thành $2\pi \delta_{2\pi k}$. Vậy @eq:tdis-comb-series trở thành
$$ \frac{1}{2\pi} \sum_{k \in \mathbb{Z}} e^{ikx} = \sum_{k \in \mathbb{Z}} \delta_{2\pi k} , $$ {#eq:tdis-comb-angle}
và đây là phát biểu đó (@eq:lcvx-comb), với sự hội tụ ngay cả trong $\mathcal{S}'(\mathbb{R})$. Chuỗi không hội tụ tại điểm $x$ nào, vì các số hạng của nó có giá trị tuyệt đối $1$. @fig:tdis-delta vẽ hai tổng riêng.

::: figure fig:tdis-delta {fig=n8-tdis-delta width=0.95}
Các tổng riêng $\sum_{|k| \le N} e^{2\pi i k x}$ của lược với $N = 2$ (nét đứt) và $N = 8$ (nét liền) trên $[-1.5, 1.5]$. Các đỉnh tại các số nguyên có độ cao $2N + 1 = 5$ và $17$. Giữa các đỉnh, các tổng dao động và không dần tới $0$, nhưng tích phân của chúng với một hàm thử thì có.
:::

Với $L = a\mathbb{Z}$, @eq:tdis-comb-transform nói rằng $\sum_k \hat \varphi(ak) = \frac1a \sum_k \varphi(\frac ka)$.

::: algorithm alg:tdis-comb (Hai vế của công thức lược)
1. đầu vào: $\varphi$ và $\hat \varphi$, một khoảng cách $a > 0$ và một số $n$
2. đặt $\ell = 0$ và $r = 0$
3. với $k = -n, \dots, n$, cộng $\hat \varphi(ak)$ vào $\ell$ và $\frac1a \varphi(\frac ka)$ vào $r$
4. trả về $\ell$ và $r$
:::

```go file=examples/N8/tempered/tempered.go region=comb
for k := -n; k <= n; k++ {
    left += phihat(a * float64(k))
    right += phi(float64(k)/a) / a
}
return left, right
```

Với $\varphi(x) = e^{-\pi x^2}$ và $a = 1$, cả hai vế là $\vartheta(1) = 1.0864348$, giá trị của hàm theta trong Mục 7.4. Với $a = \frac12$, cả hai là $2.0000139$.

## Phân bố tuần hoàn

::: definition def:tdis-periodic (Phân bố tuần hoàn) {lean="none: Mathlib has no translations of tempered distributions"}
Một **phân bố tuần hoàn** trên $\mathbb{R}$ là một phân bố $T \in \mathcal{D}'(\mathbb{R})$ với $T(\varphi(\cdot + 1)) = T(\varphi)$ cho mọi $\varphi \in C_c^\infty(\mathbb{R})$.
:::

Mọi hàm có chu kỳ $1$ và khả tích trên $[0, 1]$ là một ví dụ, và $\delta_{\mathbb{Z}}$ cũng vậy. Các hệ số Fourier của một hàm là các tích phân trên $[0, 1]$. Hàm chỉ tiêu của $[0, 1]$ không phải là một hàm thử, nên ta cắt một cách trơn. Lấy $\psi \in C_c^\infty(\mathbb{R})$ với $\psi \ge 0$, và $\psi > 0$ trên $[0, 1]$. Khi đó $\Psi(x) = \sum_k \psi(x + k)$ trơn, dương và có chu kỳ $1$. Vậy
$$ \eta = \psi / \Psi \in C_c^\infty(\mathbb{R}) , \qquad \sum_{k \in \mathbb{Z}} \eta(x + k) = 1 \quad \text{với mọi } x . $$ {#eq:tdis-eta}
Ta định nghĩa các hệ số của $T$ bởi
$$ c_n(T) = T\big( \eta(x) \, e^{-2\pi i n x} \big) , \qquad n \in \mathbb{Z} . $$ {#eq:tdis-coefficients}
Với một hàm $F$, đây là $\int_{\mathbb{R}} F \eta e^{-2\pi i n x} \, dx = \int_0^1 F(x) \, e^{-2\pi i n x} \sum_k \eta(x + k) \, dx$, tức hệ số thông thường.

::: proposition prop:tdis-periodic (Chuỗi Fourier của phân bố tuần hoàn) {lean="none: Mathlib has no periodic distributions and no Fourier series of distributions"}
1. Cho $T$ là một phân bố tuần hoàn. Khi đó $T$ ôn hòa, các số $c_n(T)$ không phụ thuộc vào cách chọn $\eta$, và có $C$ và $m$ với $|c_n(T)| \le C (1 + |n|)^m$ với mọi $n$. Trong $\mathcal{S}'(\mathbb{R})$,
$$ T = \sum_{n \in \mathbb{Z}} c_n(T) \, e^{2\pi i n x} , \qquad \hat T = \sum_{n \in \mathbb{Z}} c_n(T) \, \delta_n . $$ {#eq:tdis-periodic-series}
2. Cho $(c_n)$ là các số với $|c_n| \le C (1 + |n|)^m$ với $C$ và $m$ nào đó. Khi đó $\sum_n c_n e^{2\pi i n x}$ hội tụ trong $\mathcal{S}'(\mathbb{R})$ tới một phân bố tuần hoàn có các hệ số $c_n$.
:::

::: proof
Phần 1. Với $\varphi \in \mathcal{S}(\mathbb{R})$ đặt $P\varphi(x) = \sum_k \varphi(x + k)$. Theo @eq:tdis-weight, chuỗi này và mọi đạo hàm của nó hội tụ đều trên các tập bị chặn, và $\sup |(P\varphi)^{(j)}| \le C_j \, q_{M}(\varphi)$ với $M = \max(2, j)$. Với $\varphi \in C_c^\infty(\mathbb{R})$, @eq:tdis-eta và tính tuần hoàn cho
$$ T(\varphi) = \sum_k T\big( \eta(\cdot + k) \, \varphi \big) = \sum_k T\big( \eta \, \varphi(\cdot - k) \big) = T(\eta \, P\varphi) , $$ {#eq:tdis-unfold}
trong đó chỉ có hữu hạn số hạng khác $0$. Gọi $K$ là giá của $\eta$. Vì $T$ là một phân bố, $|T(\eta P \varphi)| \le C p_m(\eta P \varphi) \le C' q_{m + 2}(\varphi)$ với $C$ và $m$ cho riêng một tập $K$. Vậy $\varphi \mapsto T(\eta P\varphi)$ là một phân bố ôn hòa trùng với $T$ trên $C_c^\infty(\mathbb{R})$. Ta viết $T$ cho nó.

Nếu $\eta_1$ có cùng các tính chất như $\eta$, lấy $\varphi = \eta_1 e^{-2\pi i n x}$ trong @eq:tdis-unfold. Khi đó $P\varphi = e^{-2\pi i n x}$, nên $T(\eta_1 e^{-2\pi i n x}) = T(\eta e^{-2\pi i n x})$. Các đạo hàm đến cấp $m$ của $\eta e^{-2\pi i n x}$ không vượt quá $C''(1 + |n|)^m$, và điều này chặn $c_n(T)$. Theo công thức tổng Poisson (@thm:psum-poisson), $P\varphi(x) = \sum_n \hat \varphi(n) e^{2\pi i n x}$. Vì $\hat \varphi \in \mathcal{S}(\mathbb{R})$, chuỗi này hội tụ đều cùng với mọi đạo hàm của nó. Vậy
$$ T(\varphi) = T(\eta P\varphi) = \sum_n \hat \varphi(n) \, c_{-n}(T) = \sum_n c_n(T) \, \hat \varphi(-n) = \sum_n c_n(T) \int e^{2\pi i n x} \varphi(x) \, dx . $$
Đây là chuỗi thứ nhất trong @eq:tdis-periodic-series. Chuỗi thứ hai là biến đổi của nó, theo @thm:tdis-isomorphism và @prop:tdis-delta-transform.

Phần 2. Do sự giảm của $\varphi$, $U(\varphi) = \sum_n c_n \varphi(n)$ là một phân bố ôn hòa, giới hạn của các tổng riêng của nó. Theo @thm:tdis-isomorphism, các tổng riêng của $\sum_n c_n e^{2\pi i n x}$ hội tụ tới $T = \check U$, và mỗi tổng tuần hoàn. Vậy $T$ tuần hoàn. Ghép cặp với $\eta e^{-2\pi i n x}$ cho $c_n(T) = \sum_k c_k \int_0^1 e^{2\pi i (k - n) x} \, dx = c_n$.
:::

Trong các Chương 2 và 3 các hệ số phải nhỏ. Ở đây mọi dãy có độ tăng đa thức đều có tổng, và phép lấy đạo hàm từng số hạng luôn được phép, với $c_n(T') = 2\pi i n \, c_n(T)$.

::: example ex:tdis-sawtooth (Đạo hàm của một sóng răng cưa)
Cho $F$ có chu kỳ $1$ với $F(x) = \frac12 - x$ khi $0 < x < 1$. Nó nhảy một lượng $1$ tại mỗi số nguyên, nên $F' = \delta_{\mathbb{Z}} - 1$. Theo @eq:tdis-comb-series, các hệ số của $F'$ là $c_n = 1$ với $n \ne 0$ và $c_0 = 0$. Vậy $c_n(F) = \frac{1}{2\pi i n}$ với $n \ne 0$. Tích phân của $F$ trên $[0, 1]$ là $0$, nên $c_0(F) = 0$, và ta có chuỗi Fourier của $F$ mà không cần tích phân từng phần.
:::

::: check chk:tdis-comb
1. Biến đổi của lược của $\mathbb{Z}$, tịnh tiến đi $\frac12$, là gì?
2. Tính $c_n(T)$ với $T = \delta_{\mathbb{Z}}'$.
3. $\sum_{n \ge 0} 2^n \, e^{2\pi i n x}$ có phải là chuỗi Fourier của một phân bố tuần hoàn không?
:::
