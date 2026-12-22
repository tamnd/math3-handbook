---
title: "Định lý Plancherel và công thức nghịch đảo"
source: content/N8-fourier-analysis/10-pontryagin-duality/06-pont-plancherel.md
source_hash: "47e0450f"
translator: agent
reviewed_by: ""
---

Theo @prop:pont-gelfand nhóm $\hat G$ có một độ đo Haar, sai khác một thừa số. Công thức nghịch đảo cố định thừa số này.

::: theorem thm:pont-inversion (Nghịch đảo trên $G$) {lean="none: Mathlib has no Fourier inversion on a locally compact abelian group"}
Cho $G$ là một nhóm LCA với độ đo Haar $dx$. Có đúng một độ đo Haar $d\chi$ trên $\hat G$ sao cho mọi $f \in L^1(G)$ với $\hat f \in L^1(\hat G)$ thỏa mãn
$$ f(x) = \int_{\hat G} \hat f(\chi) \, \chi(x) \, d\chi $$ {#eq:pont-inversion}
với hầu hết mọi $x \in G$, và với mọi $x$ nếu $f$ liên tục.
:::

Độ đo $d\chi$ là độ đo đối ngẫu của $dx$. Nếu ta thay $dx$ bằng $c \, dx$, thì $\hat f$ được nhân với $c$, nên $d\chi$ được thay bằng $c^{-1} d\chi$.

::: theorem thm:pont-plancherel (Định lý Plancherel trên $G$) {lean="none: Mathlib has no Plancherel theorem on a locally compact abelian group"}
Cho $G$ là một nhóm LCA, và cho $\hat G$ mang độ đo đối ngẫu. Nếu $f \in L^1(G) \cap L^2(G)$, thì $\hat f \in L^2(\hat G)$ và
$$ \int_G |f(x)|^2 \, dx = \int_{\hat G} |\hat f(\chi)|^2 \, d\chi . $$ {#eq:pont-plancherel}
Ánh xạ $f \mapsto \hat f$ mở rộng theo đúng một cách thành một toán tử unita từ $L^2(G)$ lên $L^2(\hat G)$.
:::

Chúng tôi chứng minh cả hai định lý cho bốn nhóm của Mục 10.1. Với $G$ tổng quát chúng tôi chỉ phát biểu chúng, với nguồn [@weil1940].

::: proof (Bốn nhóm)
Trước hết ta chứng minh sự tồn tại và định lý Plancherel.

- $G = \mathbb{R}^n$ với $dx$. Độ đo đối ngẫu là $d\xi$, theo @thm:ftr-inversion và @thm:plch-plancherel.
- $G = \mathbb{T}$ với $\frac{d\theta}{2\pi}$. Độ đo đối ngẫu là độ đo đếm trên $\mathbb{Z}$. Nếu $\sum |\hat f(n)| < \infty$, thì $f(\theta) = \sum_n \hat f(n) e^{in\theta}$ theo @thm:fser-absolute-convergence. Định lý Plancherel là đẳng thức Parseval cùng với định lý của Riesz và Fischer (@thm:ltwo-riesz-fischer).
- $G = \mathbb{Z}$ với độ đo đếm. Độ đo đối ngẫu là $\frac{d\theta}{2\pi}$. Với $f \in \ell^1(\mathbb{Z})$ chuỗi $\hat f(\theta) = \sum_n f(n) e^{-in\theta}$ hội tụ đều, và lấy tích phân từng số hạng cho $f(m) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat f(\theta) e^{im\theta} \, d\theta$. Hàm $\hat f(-\theta)$ có các hệ số $f(n)$, nên $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ theo đẳng thức Parseval. Toán tử $f \mapsto \hat f$ trên $\ell^2(\mathbb{Z})$ là nghịch đảo của toán tử unita trong @thm:ltwo-riesz-fischer, rồi theo sau là $\theta \mapsto -\theta$. Vậy nó là unita và toàn ánh.
- $G = \mathbb{Z}/N\mathbb{Z}$ với độ đo đếm. Độ đo đối ngẫu có khối lượng $\frac1N$ tại mỗi điểm. Thật vậy, $\sum_{k=0}^{N-1} e^{2\pi i (j - l) k/N}$ là $N$ khi $j = l$ và $0$ trong trường hợp khác, nên $\frac1N \sum_k \hat f(k) e^{2\pi i jk/N} = f(j)$. Cùng hệ thức đó cho $\frac1N \sum_k |\hat f(k)|^2 = \sum_j |f(j)|^2$.

Độ đo đối ngẫu là duy nhất. Mọi độ đo Haar khác trên $\hat G$ là $c \, d\chi$, và @eq:pont-inversion cho nó cùng một $f \ne 0$ có $\hat f$ khả tích cho $c = 1$. Mở rộng là duy nhất vì $L^1(G) \cap L^2(G)$ trù mật trong $L^2(G)$.
:::

Trong trường hợp tổng quát ta xuất phát từ định lý Bochner trên $G$. Với $f \in C_c(G)$ nó cho một độ đo hữu hạn $\nu_f$ trên $\hat G$ ứng với hàm xác định dương $f * f^*$, mà biến đổi là $|\hat f|^2$. Người ta chứng minh rằng $d\nu_f = |\hat f|^2 \, d\chi$ với một độ đo Haar $d\chi$ chung cho mọi $f$. Khi đó @eq:pont-measure tại $x = 0$ là @eq:pont-plancherel.

## Các thừa số trong bốn trường hợp

@fig:pont-scalings cho thấy các cặp độ đo. Với $\mathbb{R}$ mà các đặc trưng được viết là $e^{ix\xi}$, độ đo đối ngẫu là $\frac{d\xi}{2\pi}$, vì khi đó $\xi$ bằng $2\pi$ lần tọa độ của ta. Nếu $\mathbb{Z}/N\mathbb{Z}$ có tổng khối lượng $1$, thì $\hat f$ là trung bình @eq:fagr-transform, và độ đo đối ngẫu là độ đo đếm. Vậy công thức nghịch đảo @eq:fagr-inversion không có thừa số.

::: figure fig:pont-scalings {fig=n8-pont-scalings width=0.95}
Các độ đo Haar và các đối ngẫu của chúng. Mỗi thanh cho khối lượng của một điểm của một nhóm rời rạc, hoặc mật độ đối với $dx$, $d\theta$ hoặc $d\xi$. Bên trái: các độ đo của các nhóm, độ đo cuối cùng có tổng khối lượng $1$. Bên phải: các độ đo đối ngẫu theo cùng thứ tự.
:::

Ta cũng có thể chọn thừa số nằm giữa hai cách này. Cho mỗi điểm của $\mathbb{Z}/N\mathbb{Z}$ có khối lượng $h = N^{-1/2}$. Độ đo đối ngẫu có khối lượng $\frac{1}{Nh} = h$, nên cả hai nhóm mang cùng một độ đo. Với điểm $j$ đặt tại $x_j = jh$ và đặc trưng $\chi_k$ tại $\xi_k = kh$, trong đó $-\frac N2 \le j, k < \frac N2$, ta có $e^{2\pi i jk/N} = e^{2\pi i x_j \xi_k}$. Vậy
$$ \hat f(k) = h \sum_j f(x_j) \, e^{-2\pi i x_j \xi_k} $$ {#eq:pont-scaled}
là một tổng Riemann với bước $h$ của biến đổi trên $\mathbb{R}$, trên một khoảng có độ dài $\sqrt N$.

::: algorithm alg:pont-scaling (Biến đổi trên $\mathbb{Z}/N\mathbb{Z}$ co giãn về $\mathbb{R}$)
1. đầu vào: một hàm $f$ trên $\mathbb{R}$ và một số chẵn $N$. Đặt $h = N^{-1/2}$.
2. Với $-\frac N2 \le j < \frac N2$ lưu mẫu $f(jh)$ tại chỉ số $j \bmod N$.
3. Với $-\frac N2 \le k < \frac N2$ tính $h$ lần biến đổi của các mẫu tại $k$.
4. đầu ra: các giá trị xấp xỉ của $\hat f(kh)$.
:::

```go file=examples/N8/lca/lca.go region=scaling
h := 1 / math.Sqrt(float64(n))
y := make([]complex128, n)
for j := -n / 2; j < n/2; j++ {
    y[(j+n)%n] = f(float64(j) * h)
}
for k := -n / 2; k < n/2; k++ {
    out[k+n/2] = complex(h, 0) * at(y, (k+n)%n)
}
```

Với hàm Gauss $e^{-\pi x^2}$ và $N = 16$ sai số lớn nhất tại các điểm $\xi_k$ là $2.7 \cdot 10^{-6}$, và với $N = 64$ nó nhỏ hơn $10^{-14}$.

::: check chk:pont-plancherel
1. Độ đo Haar của $\mathbb{T}$ được đổi thành $d\theta$, với tổng khối lượng $2\pi$. Độ đo đối ngẫu trên $\mathbb{Z}$ là gì?
2. Viết @eq:pont-plancherel cho $G = \mathbb{Z}$ và $f(n) = 2^{-|n|}$, và tìm giá trị của cả hai vế.
3. Khối lượng $h$ nào của các điểm của $\mathbb{Z}/100\mathbb{Z}$ làm cho độ đo đối ngẫu bằng chính độ đo đó?
:::
