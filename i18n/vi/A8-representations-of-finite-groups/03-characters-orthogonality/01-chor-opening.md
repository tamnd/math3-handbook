---
title: "Vết còn nhớ"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/01-chor-opening.md
source_hash: "26bcd2c9"
translator: agent
reviewed_by: ""
---

Trong chương này $G$ là một nhóm hữu hạn, và mọi biểu diễn đều trên $\mathbb{C}$ và có bậc hữu hạn, trừ khi ta nói khác. Ta bắt đầu từ câu hỏi của @fig:chor-opening.

## Hai bộ ma trận

Đặt đỉnh $1$ của tam giác ở $(0, 1)$, như trong @sec:rgal-opening, và gọi $v_1$ và $v_2$ là các vectơ đi từ tâm tới các đỉnh $1$ và $2$. Gọi $A(g)$ là ma trận của phép đối xứng $g$ trong cơ sở chuẩn, và $B(g)$ là ma trận của nó trong cơ sở $v_1, v_2$. Nếu $P$ là ma trận có các cột $v_1$ và $v_2$, thì $B(g) = P^{-1}A(g)P$ với cả sáu phần tử. Vậy hai hàng của @fig:chor-opening là một biểu diễn, được viết trong hai cơ sở.

Các vết cho thấy điều này mà không cần $P$. Với các ma trận vuông, $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, nên
$$ \operatorname{tr}(P^{-1}A(g)P) = \operatorname{tr}(A(g)PP^{-1}) = \operatorname{tr} A(g). $$
Vậy các biểu diễn tương đương có cùng các vết. Chiều ngược lại là câu hỏi của chương này. Giả sử hai biểu diễn của $S_3$ bậc $2$ có cùng các vết. Có nhất thiết tồn tại một ma trận $P$ biến biểu diễn này thành biểu diễn kia không? Câu trả lời là có, và @cor:chor-determines chứng minh điều đó cho mọi nhóm hữu hạn.

## Đặc trưng

::: definition def:chor-character (Đặc trưng)
**Đặc trưng của biểu diễn** $\rho: G \to \mathrm{GL}(V)$ là hàm $\chi_\rho: G \to \mathbb{C}$ với $\chi_\rho(g) = \operatorname{tr}\rho(g)$. Ta cũng viết $\chi_V$. Bậc của $\chi_\rho$ là bậc của $\rho$. Đặc trưng của một biểu diễn bất khả quy là một **đặc trưng bất khả quy**, và $\operatorname{Irr}(G)$ là tập các đặc trưng bất khả quy của $G$.
:::

::: lean def:chor-character
:::

Nếu $f: V \to W$ là một tương đương từ $\rho$ tới $\sigma$, thì $\sigma(g) = f\rho(g)f^{-1}$, và phép tính ở trên cho $\chi_\sigma = \chi_\rho$. Nói chung một đặc trưng không phải là một đồng cấu, vì vết của một tích không phải là tích các vết.

Các ví dụ đầu tiên đến từ Chương 1.

- Biểu diễn tầm thường có đặc trưng $1$. Một đặc trưng tuyến tính (@def:rgal-linear-character) là đặc trưng của chính nó, vì vết của một ma trận cỡ $1 \times 1$ là hệ số duy nhất của nó. Vậy biểu diễn dấu của $S_n$ có đặc trưng $\operatorname{sgn}$.
- Cho $G$ tác động lên một tập hữu hạn $X$. Vết của một ma trận hoán vị đếm các điểm mà nó giữ nguyên (@sec:rgal-examples). Vậy biểu diễn hoán vị có đặc trưng $\pi(g) = |\{x \in X : gx = x\}|$, số điểm bất động của $g$.
- Biểu diễn chính quy là biểu diễn hoán vị của $G$ trên chính nó. Chỉ $g = 1$ giữ nguyên một điểm, nên đặc trưng của nó bằng $|G|$ tại $1$ và bằng $0$ tại mọi phần tử khác.
- Cho $V_0 \subset \mathbb{C}^n$ là biểu diễn chuẩn của $S_n$, gồm các vectơ có tổng tọa độ bằng $0$. Đường thẳng $L$ của $(1, \dots, 1)$ chỉ cắt $V_0$ tại $0$, nên $\mathbb{C}^n = V_0 \oplus L$. Trong một cơ sở đi theo tổng này, ma trận của mỗi $\sigma$ là ma trận chéo khối. Vậy đặc trưng của $V_0$ là $\pi - 1$, trong đó $\pi$ là đặc trưng hoán vị của $S_n$ trên $n$ điểm.

Theo A3, @thm:alt-conjugacy, hai hoán vị liên hợp với nhau đúng khi chúng có cùng kiểu chu trình. Nhóm $S_4$ có năm lớp, đó là các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 2\ 3\ 4)$, với các cỡ $1, 6, 3, 8, 6$ (A3, @prop:alt-class-size). Theo thứ tự này, đặc trưng hoán vị của $S_4$ trên bốn điểm là $4, 2, 0, 1, 0$ (@fig:chor-fixed-points), và đặc trưng chuẩn là $3, 1, -1, 0, -1$. Với $S_3$, trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$, đặc trưng chuẩn là $2, 0, -1$, chính là các vết của @fig:chor-opening.

::: figure fig:chor-fixed-points {fig=a8-chor-fixed-points width=0.8}
Đặc trưng hoán vị của $S_4$ trên $\{1, 2, 3, 4\}$. Mỗi thanh đứng trên một lớp, với cỡ của lớp ở bên dưới, và chiều cao của thanh là số điểm mà một phần tử của lớp giữ nguyên: $4, 2, 0, 1, 0$. Các chấm bên trong mỗi thanh đánh dấu các điểm bất động của phần tử được chọn.
:::

## Trị riêng

Một đặc trưng giữ lại nhiều hơn hẳn so với những gì vết của một ma trận gợi ý, vì mỗi $\rho(g)$ có cấp hữu hạn.

::: proposition prop:chor-basic (Các tính chất cơ bản của đặc trưng)
Cho $\chi$ là đặc trưng của một biểu diễn $\rho: G \to \mathrm{GL}(V)$ bậc $n$, và cho $g, h \in G$.

1. $\chi(1) = n$, và $\chi(hgh^{-1}) = \chi(g)$.
2. Nếu $g$ có cấp $m$, thì $\rho(g)$ chéo hóa được, và các trị riêng $\lambda_1, \dots, \lambda_n$ của nó thỏa mãn $\lambda_i^m = 1$. Vậy $\chi(g) = \lambda_1 + \dots + \lambda_n$ là một tổng các căn bậc $m$ của đơn vị.
3. $\chi(g^{-1}) = \overline{\chi(g)}$.
4. $|\chi(g)| \le \chi(1)$, với dấu bằng xảy ra đúng khi $\rho(g)$ là một ma trận vô hướng $cI$.
:::

::: proof
1. $\rho(1) = I$ có vết $n$. Các ma trận $\rho(hgh^{-1}) = \rho(h)\rho(g)\rho(h)^{-1}$ và $\rho(g)$ đồng dạng, nên chúng có cùng vết.
2. $\rho(g)^m = \rho(g^m) = I$, nên đa thức tối tiểu của $\rho(g)$ chia hết $x^m - 1$. Đa thức này có $m$ nghiệm phân biệt $e^{2\pi ik/m}$, nên $\rho(g)$ chéo hóa được theo A2, @thm:minp-diagonalizable, và mỗi trị riêng là một nghiệm của $x^m - 1$. Vết là tổng các trị riêng.
3. Trong một cơ sở gồm các vectơ riêng, $\rho(g^{-1}) = \rho(g)^{-1}$ là ma trận chéo với các hệ số $\lambda_i^{-1}$. Vì $|\lambda_i| = 1$, ta có $\lambda_i^{-1} = \overline{\lambda_i}$, và tổng là $\overline{\chi(g)}$.
4. Bất đẳng thức tam giác cho $|\chi(g)| \le \sum |\lambda_i| = n$. Ngoài ra $|\chi(g)|^2 = \sum_{i,j} \lambda_i\overline{\lambda_j}$, và mỗi số hạng trong $n^2$ số hạng có phần thực không quá $1$, với dấu bằng chỉ khi $\lambda_i = \lambda_j$. Vậy $|\chi(g)| = n$ đúng khi mọi $\lambda_i$ bằng cùng một $\lambda$. Khi đó ánh xạ chéo hóa được $\rho(g)$ có một trị riêng duy nhất $\lambda$, nên nó bằng $\lambda I$. Ngược lại, $\rho(g) = cI$ với $c^m = 1$ cho $|\chi(g)| = n|c| = n$.
:::

::: lean prop:chor-basic
:::

Vậy một đặc trưng là một hàm trên các lớp liên hợp, và các giá trị của nó là tổng các căn của đơn vị. @fig:chor-eigenvalues minh họa phần 2 cho biểu diễn chuẩn của $S_4$. Một chu trình độ dài $\ell$ tác động lên $\ell$ tọa độ của nó với các trị riêng $1, \zeta, \dots, \zeta^{\ell - 1}$, trong đó $\zeta = e^{2\pi i/\ell}$. Vậy trên $\mathbb{C}^4$, một hoán vị có các căn của đơn vị của mọi chu trình của nó, và trên $V_0$ nó có cùng danh sách ấy sau khi bỏ đi một trị riêng $1$. Với $(1\ 2\ 3\ 4)$, danh sách còn lại là $i, -1, -i$, với tổng $-1$.

::: figure fig:chor-eigenvalues {fig=a8-chor-eigenvalues width=0.95}
Các trị riêng của biểu diễn chuẩn của $S_4$, mỗi lớp một đường tròn đơn vị. Các chấm là ba trị riêng của một phần tử của lớp, với một vòng thêm cho mỗi lần một trị riêng lặp lại. Dưới mỗi đường tròn là tổng của chúng, tức là giá trị của đặc trưng $3, 1, -1, 0, -1$.
:::

Phần 4 tìm ra các phần tử tác động bằng vô hướng. Trong biểu diễn của $Q_8$ bậc $2$ (@sec:rgal-examples), $\rho(-1) = -I$, và đặc trưng bằng $2$ tại $1$, bằng $-2$ tại $-1$ và bằng $0$ tại sáu phần tử còn lại. Ở đây $|\chi(-1)| = \chi(1)$. Phần 3 cũng cho thấy $\chi(g)$ là số thực khi $g$ liên hợp với $g^{-1}$, như trong mọi nhóm đối xứng.

::: check chk:chor-opening
1. Tìm đặc trưng của biểu diễn của $D_4$ trên mặt phẳng của hình vuông.
2. Một biểu diễn bậc $3$ có $\chi(g) = -3$. Khi đó $\rho(g)$ là gì?
3. Một đặc trưng của $S_3$ có thể nhận giá trị $\tfrac{1}{2}$ không?
:::
