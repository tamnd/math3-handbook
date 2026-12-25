---
title: "Định lý Plancherel trên không gian Schwartz"
source: content/N8-fourier-analysis/06-plancherel/02-plch-schwartz.md
source_hash: "aaffee01"
translator: agent
reviewed_by: ""
---

Trên không gian Schwartz mọi thứ đều hội tụ, và phép biến đổi là một song ánh từ $\mathcal{S}(\mathbb{R}^n)$ lên chính nó theo phép nghịch đảo Fourier (@thm:ftr-inversion). Ở đó, đẳng thức của Mục 6.1 suy ra từ công thức nhân $\int \hat \varphi \, \psi = \int \varphi \, \hat \psi$ của @thm:ftr-multiplication, đúng với mọi $\varphi$ và $\psi$ khả tích.

::: theorem thm:plch-schwartz (Định lý Plancherel trên $\mathcal{S}(\mathbb{R}^n)$)
Cho $f, g \in \mathcal{S}(\mathbb{R}^n)$. Khi đó
$$ \int_{\mathbb{R}^n} \overline{\hat f(\xi)} \, \hat g(\xi) \, d\xi = \int_{\mathbb{R}^n} \overline{f(x)} \, g(x) \, dx , $$ {#eq:plch-schwartz}
tức là $\langle \hat f, \hat g \rangle = \langle f, g \rangle$. Nói riêng $\lVert \hat f \rVert_2 = \lVert f \rVert_2$.
:::

::: proof
Cho $\psi = \overline{\hat f}$. Nó nằm trong $\mathcal{S}(\mathbb{R}^n)$, vì $\hat f$ nằm trong đó theo @thm:ftr-schwartz-invariant. Lấy liên hợp bên trong tích phân,
$$ \hat \psi(x) = \int \overline{\hat f(\xi)} \, e^{-2\pi i x \cdot \xi} \, d\xi = \overline{\int \hat f(\xi) \, e^{2\pi i x \cdot \xi} \, d\xi} = \overline{f(x)} , $$
theo phép nghịch đảo Fourier trên $\mathcal{S}(\mathbb{R}^n)$. Cả $g$ và $\psi$ đều khả tích, nên công thức nhân cho $\int \hat g \, \psi = \int g \, \hat \psi$. Đây là @eq:plch-schwartz. Với $g = f$ nó trở thành $\lVert \hat f \rVert_2^2 = \lVert f \rVert_2^2$.
:::

::: lean thm:plch-schwartz
:::

Phép biến đổi ngược cũng giữ nguyên chuẩn, vì $\check g(x) = \hat g(-x)$ và phép phản xạ $x \mapsto -x$ giữ nguyên tích phân. Chứng minh đã dùng phép nghịch đảo, và chứng minh của @thm:ftr-inversion dựa trên hàm Gauss.

## Hai ví dụ

Cho $a > 0$ và $f(x) = e^{-\pi a |x|^2}$ trên $\mathbb{R}^n$. Theo @thm:ftr-gaussian, $\hat f(\xi) = a^{-n/2} e^{-\pi |\xi|^2 / a}$. Với $\int_{\mathbb{R}^n} e^{-\pi b |x|^2} \, dx = b^{-n/2}$ cho $b > 0$,
$$ \lVert f \rVert_2^2 = (2a)^{-n/2} , \qquad \lVert \hat f \rVert_2^2 = a^{-n} \Big( \frac{2}{a} \Big)^{-n/2} = (2a)^{-n/2} . $$
Một $a$ lớn làm $f$ hẹp còn $\hat f$ rộng và thấp, và hai tác động cân bằng nhau. Tổng quát, với $\delta > 0$, $f(\delta x)$ có biến đổi $\delta^{-n} \hat f(\xi / \delta)$, và phép co giãn $f \mapsto \delta^{n/2} f(\delta x)$ giữ nguyên chuẩn của $f$ và chuẩn của $\hat f$.

Trên đường thẳng, cho $f(x) = x e^{-\pi x^2}$. Theo quy tắc cho các mômen trong @prop:ftr-derivative, $\hat f$ là $\frac{i}{2\pi}$ lần đạo hàm của $e^{-\pi \xi^2}$, nên $\hat f(\xi) = -i \xi e^{-\pi \xi^2} = -i f(\xi)$. Hai chuẩn bằng nhau, đúng như phải thế, và $f$ là một vectơ riêng của phép biến đổi với trị riêng $-i$. Mục 6.4 tìm mọi vectơ riêng như vậy.

Hằng số trong định lý phụ thuộc vào quy ước. Nếu $F(\xi) = \int f(x) e^{-i x \xi} \, dx$ trên đường thẳng, thì $F(\xi) = \hat f(\frac{\xi}{2\pi})$, và phép đổi biến $\xi = 2\pi \eta$ cho
$$ \int_{-\infty}^{\infty} |F(\xi)|^2 \, d\xi = 2\pi \int_{-\infty}^{\infty} |f(x)|^2 \, dx . $$ {#eq:plch-other-convention}

## Không gian con trù mật

Theo @prop:ftr-schwartz-dense, $C_c^\infty(\mathbb{R}^n)$ trù mật trong $L^2(\mathbb{R}^n)$, và nó nằm trong $\mathcal{S}(\mathbb{R}^n)$. Vậy không gian Schwartz là một không gian con trù mật của $L^2(\mathbb{R}^n)$. Trên đó, $f \mapsto \hat f$ là một song ánh tuyến tính lên cùng không gian con ấy, và theo @thm:plch-schwartz nó giữ nguyên tích trong. Một ánh xạ có các tính chất này trên một không gian con trù mật của một không gian Hilbert thì mở rộng được lên cả không gian, và Mục 6.3 thực hiện điều này.

Định lý cũng đúng trên $L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$, theo Mục 6.3, và @exr:plch-gauss-proof chứng minh trực tiếp điều này bằng các hàm Gauss.

::: check chk:plch-schwartz
1. Kiểm tra @eq:plch-schwartz với $f = g = e^{-\pi x^2}$ trên đường thẳng.
2. Chứng tỏ rằng $\lVert \check g \rVert_2 = \lVert g \rVert_2$ với $g \in \mathcal{S}(\mathbb{R}^n)$.
3. Với $f(x) = x e^{-\pi x^2}$, tính $\lVert f \rVert_2^2$ từ $\int x^2 e^{-b x^2} \, dx = \frac{\sqrt{\pi}}{2 b^{3/2}}$.
:::
