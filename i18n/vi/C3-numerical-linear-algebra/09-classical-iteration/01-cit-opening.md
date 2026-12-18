---
title: Lại là bài toán mẫu
source: content/C3-numerical-linear-algebra/09-classical-iteration/01-cit-opening.md
source_hash: "8107ca51"
translator: agent
reviewed_by: ""
---

Trong suốt chương, $A = D - L - U$ là một ma trận vuông với phần đường chéo $D$ khả nghịch, phần tam giác dưới ngặt $-L$ và phần tam giác trên ngặt $-U$. Ba phương pháp cổ điển của C1 là các phép tách $A = M - N$ (@def:itm-splitting) với các ma trận lặp
$$ G_J = D^{-1}(L + U) , \qquad G_{GS} = (D - L)^{-1} U , \qquad G_\omega = (D - \omega L)^{-1} \bigl( (1 - \omega) D + \omega U \bigr) $$ {#eq:cit-three}
của Jacobi, Gauss-Seidel và SOR (@def:itm-sor). Mỗi phương pháp hội tụ với mọi điểm xuất phát đúng khi bán kính phổ của ma trận của nó nhỏ hơn 1 (@thm:itm-splitting-converges).

## Bài toán mẫu

Ma trận thử của ta là ma trận 5 điểm $A$ của lưới $m \times m$, với các điểm được đánh số theo từng hàng. Nó có 4 trên đường chéo và $-1$ cho mỗi cặp điểm kề nhau, nên nó bằng $h^{2}$ nhân với toán tử Laplace rời rạc $A_2$ của @def:itm-discrete-laplacian, với $h = 1/(m + 1)$. Phép đổi tỉ lệ không thay đổi phép lặp nào. Theo @prop:itm-laplacian-eigen, các trị riêng của $A$ là $4 - 2\cos k\pi h - 2\cos l\pi h$ với $1 \le k, l \le m$. Ở đây $D = 4I$, nên $G_J = I - A/4$ có các trị riêng
$$ \mu_{kl} = \tfrac{1}{2} (\cos k\pi h + \cos l\pi h) , \qquad \rho(G_J) = \cos \pi h . $$ {#eq:cit-jacobi-eig}
@fig:cit-jacobi-spectrum cho thấy chúng với $m = 7$.

::: figure fig:cit-jacobi-spectrum {fig=c3-cit-jacobi-spectrum width=0.85}
49 trị riêng $\mu_{kl}$ của $G_J$ cho lưới $7 \times 7$, $h = 1/8$. Một cột chấm là một trị riêng có bội lớn hơn, và 0 có bội 7. Tập này đối xứng qua 0, và $\rho(G_J) = \cos(\pi/8) = 0.924$.
:::

Phổ đối xứng: $\mu_{m + 1 - k, m + 1 - l} = -\mu_{kl}$. @sec:cit-young chỉ ra rằng tính đối xứng này đúng cho cả một lớp ma trận, và rằng nó xác định các trị riêng của SOR.

## Bốn tốc độ

C1 đã tìm tốc độ của Jacobi và Gauss-Seidel trên bài toán mẫu (@prop:itm-model-rates) và tham số SOR tốt nhất (@prop:itm-optimal-omega). @sec:cit-chebyshev thêm tăng tốc Chebyshev. Với $d = 6$ chữ số, @eq:itm-steps dự đoán $6 \ln 10 / (-\ln \rho)$ bước, mà ta làm tròn lên. Với $m = 31$:

| Phương pháp | $\rho$ | với $h = 1/32$ | dự đoán | đo được |
| --- | --- | --- | --- | --- |
| Jacobi | $\cos \pi h$ | 0.99518 | 2,863 | 2,825 |
| Gauss-Seidel | $\cos^{2} \pi h$ | 0.99039 | 1,432 | 1,414 |
| SOR, $\omega_{\mathrm{opt}} = 1.8215$ | $\omega_{\mathrm{opt}} - 1$ | 0.8215 | 71 | 94 |
| Chebyshev | $\sqrt{\omega_{\mathrm{opt}} - 1}$ | 0.9063 | 141 | 147 |

Các dự đoán sát với thực tế, trừ SOR. Tại $\omega_{\mathrm{opt}}$, hai trị riêng của $G_\omega$ gặp nhau và $G_\omega$ có một khối Jordan, nên sai số hành xử như $k \rho^{k}$ chứ không như $\rho^{k}$. Các khoảng cách $1 - \rho$ có bậc $h^{2}$ với Jacobi và Gauss-Seidel, và bậc $h$ với hai phương pháp còn lại. Khi chia đôi $h$, hai phương pháp đầu cần số bước gấp 4 lần và hai phương pháp sau cần số bước gấp đôi.

Kế hoạch của chương đi theo các con số này. @sec:cit-m-matrices và @sec:cit-regular chứng minh rằng Jacobi và Gauss-Seidel hội tụ với một lớp lớn các ma trận, và rằng Gauss-Seidel nhanh hơn. @sec:cit-young chứng minh hệ thức giữa SOR và Jacobi. @sec:cit-chebyshev giải thích tốc độ Chebyshev, và @sec:cit-ssor xét các biến thể đối xứng và các biến thể khối.

::: check chk:cit-opening
1. Trị riêng lớn nhất và nhỏ nhất của $G_J$ với lưới $3 \times 3$ là gì?
2. Lưới $63 \times 63$ cần khoảng bao nhiêu bước Jacobi để có sáu chữ số?
3. Vì sao Gauss-Seidel cần khoảng một nửa số bước của Jacobi?
:::
