---
title: "Bài tập"
source: content/N8-fourier-analysis/10-pontryagin-duality/exercises.md
source_hash: "86039f38"
translator: agent
reviewed_by: ""
---

::: exercise exr:pont-z6 {level=1}
Liệt kê các đặc trưng của $\mathbb{Z}/6\mathbb{Z}$ theo giá trị của chúng tại $1$. Những đặc trưng nào sinh ra nhóm đối ngẫu, và những đặc trưng nào bằng $1$ trên nhóm con $\{0, 3\}$?
:::

::: exercise exr:pont-torus {level=1}
Cho $A$ là một ma trận nguyên $m \times m$, và cho nó tác động lên $\mathbb{T}^m$ bởi $\theta \mapsto A\theta$. Cho $\chi_n(\theta) = e^{i n \cdot \theta}$ với $n \in \mathbb{Z}^m$. Chứng tỏ rằng $\chi_n(A\theta) = \chi_{A^{\mathsf T} n}(\theta)$.
:::

::: exercise exr:pont-circle-haar {level=1}
Cho $\mu$ là độ đo Haar có tổng khối lượng $1$ trên đường tròn $\{|z| = 1\}$. Tính $\int z^n \, d\mu(z)$ với $n \in \mathbb{Z}$. Ảnh của $\mu$ qua $z \mapsto z^2$ là gì?
:::

::: exercise exr:pont-dual-z {level=2}
Dùng $\hat{\mathbb{T}} \cong \mathbb{Z}$ và @prop:pont-subgroups để tìm mọi nhóm con đóng của $\mathbb{T}$.
:::

::: exercise exr:pont-dual-r {level=2}
Cho $G$ là nhóm $(0, \infty)$ với phép nhân và với độ đo Haar $\frac{dx}{x}$. Tìm $\hat G$ và độ đo đối ngẫu. Viết biến đổi của $f(x) = x e^{-x}$ bằng hàm Gamma.
:::

::: exercise exr:pont-total-mass {level=2}
1. Cho $G$ compact với $\mu(G) = M$. Tính biến đổi của hằng số $1$, và chứng tỏ rằng mỗi điểm của $\hat G$ có khối lượng đối ngẫu $\frac1M$.
2. Cho $G$ rời rạc và cho mỗi điểm có khối lượng $m$. Chứng tỏ rằng $\hat G$ có tổng khối lượng đối ngẫu $\frac1m$.
:::

::: exercise exr:pont-exp-positive {level=2}
Chứng minh không dùng công thức nghịch đảo rằng $e^{-|x|}$ là xác định dương trên $\mathbb{R}$. Dùng @eq:pont-square với $f(x) = e^{-x}$ khi $x > 0$ và $f(x) = 0$ khi $x \le 0$.
:::

::: exercise exr:pont-schur {level=2}
Cho $\varphi$ và $\psi$ xác định dương trên $G$. Chứng tỏ rằng $\varphi \psi$ và $e^{\varphi}$ là xác định dương. Không dùng định lý Bochner.
:::

::: exercise exr:pont-which {level=2}
Những hàm nào sau đây trên $\mathbb{R}$ là xác định dương? Tìm độ đo trong mỗi trường hợp như vậy.
$$ \cos^2 2\pi x , \qquad \frac{1}{1 + x^2} , \qquad e^{-x^4} , \qquad \cos 2\pi x - \tfrac12 . $$
:::

::: exercise exr:pont-dual-examples {level=3}
Bài này làm mạnh thêm phần 1 của @thm:pont-dual-examples.

1. Cho $\chi \colon \mathbb{R} \to \mathbb{C}$ đo được Lebesgue và thỏa mãn @eq:pont-wave. Chứng tỏ rằng $\chi$ liên tục.
2. Dựng một đồng cấu từ $\mathbb{R}$ vào đường tròn mà không liên tục.
:::

::: exercise exr:pont-compact-discrete {level=3}
Bài này bổ sung cho @thm:pont-compact-discrete.

1. Cho $G$ compact với một cơ sở đếm được. Chứng tỏ rằng $\hat G$ đếm được.
2. Cho $G$ rời rạc và đếm được. Chứng tỏ rằng $\hat G$ mêtric hóa được.
:::

::: exercise exr:pont-plancherel {level=3}
Cho $G$ compact với $\mu(G) = 1$, và giả sử các đặc trưng tách các điểm của $G$. Chứng minh @thm:pont-plancherel và @thm:pont-inversion cho $G$, với độ đo đếm trên $\hat G$. Không dùng định lý Bochner.
:::

::: exercise exr:pont-duality {level=3}
Cho $G$ compact, và giả sử các đặc trưng tách các điểm của $G$. Chứng minh @thm:pont-duality cho $G$.
:::

::: exercise exr:pont-krein {level=3}
Cho $\varphi$ xác định dương trên một nhóm LCA. Chứng tỏ rằng
$$ |\varphi(x) - \varphi(y)|^2 \le 2 \varphi(0) \operatorname{Re} \big( \varphi(0) - \varphi(x - y) \big) . $$
Suy ra rằng $\varphi$ liên tục đều trên $G$ nếu nó liên tục tại $0$.
:::

::: exercise exr:pont-pontryagin {level=4 source=pontryagin1934}
Chứng minh đối ngẫu Pontryagin cho các nhóm compact và cho các nhóm rời rạc.

1. Cho $G$ rời rạc. Mở rộng mỗi đặc trưng của một nhóm con lên $G$, và suy ra rằng các đặc trưng tách các điểm. Chứng minh @thm:pont-duality cho $G$.
2. Cho $G$ compact và $f \in C(G)$ với $f = f^*$. Chứng tỏ rằng $T g = f * g$ là một toán tử tự liên hợp compact trên $L^2(G)$, và các không gian riêng của nó bất biến qua phép tịnh tiến. Tìm các đặc trưng trong đó, và suy ra rằng các đặc trưng tách các điểm. Dùng @exr:pont-duality.
:::

::: exercise exr:pont-weil {level=4 source=weil1940}
Cho $H$ là một nhóm con đóng của một nhóm LCA $G$.

1. Với $f \in C_c(G)$ cho $f^\flat(x + H) = \int_H f(x + h) \, dh$. Chứng tỏ rằng $f \mapsto f^\flat$ đưa $C_c(G)$ lên $C_c(G/H)$, và một độ đo Haar thích hợp trên $G/H$ cho $\int_G f = \int_{G/H} f^\flat$.
2. Giả thiết công thức nghịch đảo trên $G/H$. Phát biểu một công thức tổng Poisson với $\int_H f$ và $\int_{H^\perp} \hat f$, và chứng minh nó cho một lớp hàm thích hợp.
:::

::: exercise exr:pont-scaling-compute {level=2 compute=true}
Áp dụng @alg:pont-scaling cho $e^{-\pi x^2}$ và cho $e^{-|x|}$ với $N = 16, 64, 256, 1024$. So sánh các sai số lớn nhất tại các điểm $\xi_k$. Giải thích vì sao sai số thứ nhất đã xuống dưới mức làm tròn từ $N = 64$, còn sai số thứ hai cư xử như $\frac{0.297}{N}$ với $N$ lớn.
:::

::: exercise exr:pont-lean {level=2 lean=true}
Phát biểu trong Lean rằng ánh xạ $x \mapsto e_x$ từ một nhóm abel hữu hạn vào đối ngẫu của đối ngẫu của nó là một song ánh, và $e_x(\chi) = \chi(x)$. Chứng minh cả hai điều từ Mathlib.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao các hệ số của một hàm trên đường tròn được đánh chỉ số bằng các số nguyên, chứ không bằng các số thực.
- Thảo luận với nhóm của bạn: một nhóm hữu hạn đẳng cấu với đối ngẫu của nó nhờ một lựa chọn các phần tử sinh. Vì sao ánh xạ vào đối ngẫu lần hai không cần lựa chọn nào?
- Giảng lại ý chính bằng lời của bạn: độ đo trên một nhóm cố định thừa số trong công thức nghịch đảo như thế nào?
- Dự án: tính trị riêng nhỏ nhất của ma trận $(\varphi(x_j - x_k))$ cho hàm lều và hàm hộp tại các điểm ngẫu nhiên trên đường thẳng.
