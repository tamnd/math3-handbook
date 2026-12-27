---
title: "Định lý của Schur và Horn"
source: content/G16-symplectic-geometry/07-convexity-toric/05-delz-schur-horn.md
source_hash: "f14727b8"
translator: agent
reviewed_by: ""
---

Ta trở lại với các ma trận. Cho $\lambda = (\lambda_1, \dots, \lambda_n) \in \mathbb{R}^n$, và cho $\mathcal{O}_\lambda$ là tập các ma trận Hermite có các trị riêng $\lambda_1, \dots, \lambda_n$, tính cả bội. Với một hoán vị $\sigma$, cho $\lambda_\sigma = (\lambda_{\sigma(1)}, \dots, \lambda_{\sigma(n)})$.

::: theorem thm:delz-schur-horn (Schur và Horn) {lean="none: planned for a later Lean file of this chapter"}
Một vectơ $x \in \mathbb{R}^n$ là đường chéo của một ma trận trong $\mathcal{O}_\lambda$ khi và chỉ khi $x$ nằm trong bao lồi của các vectơ $\lambda_\sigma$. Tập các ma trận trong $\mathcal{O}_\lambda$ có đường chéo $x$ là liên thông.
:::

Đây là **định lý Schur-Horn**. Schur đã chứng minh năm 1923 rằng đường chéo nằm trong bao lồi [@schur1923], và Horn đã chứng minh chiều ngược lại năm 1954 [@horn1954].

::: proof
Theo @prop:momt-unitary-orbits, $\mathcal{O}_\lambda$ là một quỹ đạo đối phụ hợp compact của $U(n)$, và nó symplectic (@thm:momt-kks). Nó liên thông, vì $U(n)$ liên thông. Theo @prop:momt-diagonal, xuyến $T^n$ các ma trận unita chéo tác động lên nó với ánh xạ mômen $\mu(A) = \pi(a_{11}, \dots, a_{nn})$. Các điểm bất động là các ma trận chéo trong $\mathcal{O}_\lambda$. Các đường chéo của chúng là các vectơ $\lambda_\sigma$. Theo @thm:delz-convexity, ảnh của $\mu$ là bao lồi của các điểm $\pi\lambda_\sigma$, và các thớ là liên thông. Chia cho $\pi$.
:::

Nếu mọi trị riêng bằng nhau, thì $\mathcal{O}_\lambda$ là một điểm, và định lý đúng. Tác động của $T^n$ không bao giờ trung thành, vì các ma trận vô hướng tác động như ánh xạ đồng nhất. Định lý lồi cho phép điều này.

## Hình dạng của đa diện

::: example ex:delz-permutations (Các cạnh tại một đỉnh)
Cho $n = 3$ và $\lambda_1 > \lambda_2 > \lambda_3$, và cho $A = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$. Phần tử $a_{jk}$ đi tới $e^{-2\pi i(t_j - t_k)}a_{jk}$. Vậy các trọng tại điểm bất động $A$ là $\pm(e_j - e_k)$ với ba cặp $j < k$. Trong một khối $2 \times 2$ có các trị riêng $\lambda_j > \lambda_k$, phần tử chéo thứ nhất chỉ có thể giảm xuống dưới $\lambda_j$. Điều này cố định các dấu. Nón địa phương gồm các tổng của
$$ e_2 - e_1 , \qquad e_3 - e_1 , \qquad e_3 - e_2 $$
với các hệ số $\ge 0$. Vectơ ở giữa là tổng của hai vectơ kia. Vậy có hai cạnh đi ra từ đỉnh $\lambda$. Chúng dẫn đến các hoán vị đổi chỗ $\lambda_1$ với $\lambda_2$, hoặc $\lambda_2$ với $\lambda_3$. Đa diện là một lục giác trong mặt phẳng $x_1 + x_2 + x_3 = \lambda_1 + \lambda_2 + \lambda_3$.

Nếu $\lambda_1 = \lambda_2 > \lambda_3$, thì có ba hoán vị. Đa diện là một tam giác, và $\mathcal{O}_\lambda$ là $\mathbb{C}P^2$ theo @ex:momt-orbit-list.
:::

Trong các tọa độ $(a_{11}, a_{22})$, ta thấy hình chiếu của lục giác này. Với $\lambda = (3, 1, 0)$ nó có diện tích $\frac{13}{2}$, và thí nghiệm của @sec:delz-opening đã được giải thích. Ma trận @eq:delz-matrix có điểm $(2, 1)$ nằm bên trong lục giác của phổ của chính nó.

::: example ex:delz-converse (Một ma trận có đường chéo cho trước)
Ta tìm một ma trận Hermite có các trị riêng $3, 1, 0$ và mọi phần tử chéo bằng $\frac43$. Vectơ $(\frac43, \frac43, \frac43)$ là trung bình của sáu hoán vị, nên định lý cho một ma trận như vậy. Đây là một ma trận. Cho $\zeta = e^{2\pi i/3}$ và $U = \frac{1}{\sqrt3}(\zeta^{jk})$ với $0 \le j, k \le 2$. Mọi phần tử của $U$ có giá trị tuyệt đối $1/\sqrt3$, nên theo @eq:delz-diagonal-entry, mỗi phần tử chéo của $U\operatorname{diag}(3, 1, 0)U^*$ là $\frac43$.
:::

## Chứng minh nửa của Schur bằng ma trận

Nửa thứ nhất của định lý có một chứng minh trực tiếp. Nếu $A = U\operatorname{diag}(\lambda)U^*$, thì
$$ a_{ii} = \sum_{j = 1}^n p_{ij}\lambda_j , \qquad p_{ij} = \lvert u_{ij}\rvert^2 . $$ {#eq:delz-doubly-stochastic}
Các số $p_{ij}$ là $\ge 0$. Mọi hàng và mọi cột của $(p_{ij})$ có tổng $1$, vì $U$ là unita. Một ma trận như vậy được gọi là *ngẫu nhiên kép*. @exr:delz-schur suy ra từ đó rằng đường chéo nằm trong bao lồi. Nửa thứ hai cần nhiều hơn, vì không phải mỗi ma trận ngẫu nhiên kép đều có dạng $(\lvert u_{ij}\rvert^2)$. Một ví dụ là ma trận có các hàng $(\frac12, \frac12, 0)$, $(0, \frac12, \frac12)$, $(\frac12, 0, \frac12)$. Tích của hai hàng đầu của $U$ sẽ có giá trị tuyệt đối $\frac12$, nhưng các hàng này trực giao.

## Nhìn sang các nhóm khác

Định lý là trường hợp $U(n)$ của một phát biểu về các nhóm compact. Cho $G$ là một nhóm Lie compact liên thông với một xuyến cực đại $T$, và cho $\mathcal{O}$ là một quỹ đạo đối phụ hợp. Bằng phép hạn chế về $\mathfrak{t}$, ta được một ánh xạ $\mathcal{O} \to \mathfrak{t}^*$, là ánh xạ mômen của $T$. Theo @thm:delz-convexity, ảnh của nó là bao lồi của các giá trị tại các điểm bất động của $T$ trong $\mathcal{O}$. Các điểm bất động lập thành một quỹ đạo của nhóm Weyl hữu hạn, một sự kiện mà ta không chứng minh ở đây. Kostant đã công bố định lý này năm 1973, cùng với một phiên bản cho các nhóm không compact [@kostant1973]. Công trình của ông có trước định lý lồi cho các đa tạp tổng quát.

Tập $\mathcal{O}_\lambda$ cũng chứa các ma trận đối xứng thực. Các đường chéo của chúng lấp đầy cùng đa diện đó (@exr:delz-real-schur-horn), dù dạng symplectic là $0$ trên chúng.

::: check chk:delz-schur-horn
1. $(2, 2, 0)$ có phải là đường chéo của một ma trận Hermite có các trị riêng $3$, $1$, $0$ không?
2. Mô tả các đường chéo có thể có với $n = 2$ và $\lambda = (1, 0)$. Tập các ma trận có đường chéo $(\frac12, \frac12)$ là gì?
3. Vì sao chứng minh không cần các trị riêng khác nhau?
:::
