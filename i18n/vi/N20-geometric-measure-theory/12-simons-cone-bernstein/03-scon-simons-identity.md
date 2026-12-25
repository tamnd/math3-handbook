---
title: "Đồng nhất thức Simons"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/03-scon-simons-identity.md
source_hash: "671fbff0"
translator: agent
reviewed_by: ""
---

Bất đẳng thức ổn định đúng với mọi hàm thử. Lựa chọn tốt nhất dùng chính độ cong của $M$, và để làm vậy ta cần một phương trình cho $\lvert A \rvert$. Simons tìm ra nó vào năm 1968 [@simons1968]. Trong mục này, $M$ là một siêu mặt *cực tiểu* của $\mathbb{R}^n$ với trường pháp tuyến đơn vị $\nu$.

## Đạo hàm theo các tọa độ của không gian

Một phép tính theo các tọa độ của $\mathbb{R}^n$ tránh được các mục tiêu động. Với một hàm $f$ trên $M$, đặt

$$ \delta_i f = e_i \cdot \nabla f , \qquad i = 1, \dots, n , $$

tức là thành phần thứ $i$ của gradient của nó dọc theo $M$. Một chỉ số lặp lại có nghĩa là lấy tổng từ $1$ đến $n$. Khi đó $\nu_i \delta_i f = 0$ và $\Delta f = \delta_i \delta_i f$. Đặt

$$ A_{ij} = \delta_i \nu_j . $$

Nếu $P$ là phép chiếu trực giao lên không gian tiếp xúc, thì $A_{ij} = D_{Pe_i} \nu \cdot e_j = A(Pe_i, Pe_j)$. Vậy ma trận $(A_{ij})$ đối xứng, nó là dạng cơ bản thứ hai theo các hướng tiếp xúc, và nó triệt tiêu pháp tuyến: $A_{ij} \nu_j = 0$. Ta cũng có $A_{ii} = H = 0$ và $A_{ij} A_{ij} = \lvert A \rvert^2$.

::: lemma lem:scon-commutator (Đổi chỗ hai đạo hàm) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Với $f \in C^2(M)$ và mọi $i$, $j$, ta có

$$ \delta_i \delta_j f - \delta_j \delta_i f = (\nu_i A_{jl} - \nu_j A_{il}) \, \delta_l f . $$ {#eq:scon-commutator}

Hơn nữa $\Delta \nu_j = - \lvert A \rvert^2 \nu_j$, và

$$ \delta_l A_{ij} - \delta_i A_{lj} = \nu_l (A^2)_{ij} - \nu_i (A^2)_{lj} . $$ {#eq:scon-codazzi}
:::

::: proof
Thác triển $f$ và $\nu$ ra một lân cận của một mảnh của $M$ sao cho chúng là hằng trên các đường pháp tuyến. Khi đó $\delta_j f = \partial_j f$ trên $M$, và $\nu_l \partial_l f = 0$ trong toàn bộ lân cận. Ta lấy đạo hàm của phương trình cuối và được $\nu_l \partial_j \partial_l f = - \partial_j \nu_l \, \partial_l f = - A_{jl} \delta_l f$ trên $M$. Hàm $\partial_j f$ không nhất thiết là hằng trên các đường pháp tuyến, nên

$$ \delta_i \delta_j f = \partial_i \partial_j f - \nu_i \nu_l \partial_l \partial_j f = \partial_i \partial_j f + \nu_i A_{jl} \delta_l f . $$

Hạng tử thứ nhất đối xứng theo $i$ và $j$, và điều này cho @eq:scon-commutator.

Với $f = \nu_i$ và $\delta_i \nu_j = \delta_j \nu_i$, ta được

$$ \Delta \nu_j = \delta_i \delta_i \nu_j = \delta_i \delta_j \nu_i = \delta_j \delta_i \nu_i + \nu_i A_{jl} A_{li} - \nu_j A_{il} A_{li} . $$

Ở đây $\delta_i \nu_i = H = 0$ và $\nu_i A_{li} = 0$, nên vế phải là $- \lvert A \rvert^2 \nu_j$. Với khẳng định cuối, lấy $f = \nu_j$ trong @eq:scon-commutator, với các chỉ số $l$ và $i$.
:::

Tại một điểm, chọn các trục sao cho $\nu = e_n$. Với các chỉ số tiếp tuyến $a, b, c < n$, vế phải của @eq:scon-codazzi bằng $0$. Vậy $\delta_c A_{ab}$ không đổi nếu ta hoán vị $a$, $b$ và $c$. Đây là phương trình Codazzi. Ta định nghĩa

$$ \lvert \nabla A \rvert^2 = \sum_{a, b, c < n} (\delta_c A_{ab})^2 \qquad \text{trong các trục như vậy.} $$

Đó là bình phương độ dài của đạo hàm của $A$ dọc theo $M$.

Phương trình $\Delta \nu_j = - \lvert A \rvert^2 \nu_j$ có một ý nghĩa riêng. Với một vectơ cố định $e$, hàm $w = \nu \cdot e$ là tốc độ theo pháp tuyến của phép tịnh tiến theo hướng $e$, và

$$ \Delta w + \lvert A \rvert^2 w = 0 . $$ {#eq:scon-translation}

Mục 12.7 dùng phương trình này.

## Đồng nhất thức

::: theorem thm:scon-simons-identity (Simons) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Trên một siêu mặt cực tiểu của $\mathbb{R}^n$, ta có

$$ \frac12 \Delta \lvert A \rvert^2 = \lvert \nabla A \rvert^2 - \lvert A \rvert^4 . $$ {#eq:scon-simons}
:::

Chứng minh tính $A_{ij} \Delta A_{ij}$ và chuyển chỗ các đạo hàm bằng @lem:scon-commutator. Ta viết $\operatorname{tr} A^4 = (A^2)_{ij} (A^2)_{ij}$.

::: proof
*Bước 1.* Ta chứng minh $A_{ij} \, \Delta A_{ij} = - \lvert A \rvert^4 - 2 \operatorname{tr} A^4$. Theo @eq:scon-codazzi, ta có

$$ A_{ij} \Delta A_{ij} = A_{ij} \, \delta_l \delta_l A_{ij} = A_{ij} \, \delta_l \bigl( \delta_i A_{lj} + \nu_l (A^2)_{ij} - \nu_i (A^2)_{lj} \bigr) . $$ {#eq:scon-three-terms}

Hạng tử thứ hai bằng $0$, vì $\delta_l \nu_l = H = 0$ và $\nu_l \delta_l = 0$. Trong hạng tử thứ ba, $A_{ij} \nu_i = 0$, nên chỉ còn lại đạo hàm của $\nu_i$. Nó cho $-A_{ij} A_{li} (A^2)_{lj} = - \operatorname{tr} A^4$. Với hạng tử thứ nhất, @eq:scon-commutator với $f = A_{lj}$ cho

$$ A_{ij} \, \delta_l \delta_i A_{lj} = A_{ij} \, \delta_i \delta_l A_{lj} + A_{ij} (\nu_l A_{im} - \nu_i A_{lm}) \, \delta_m A_{lj} . $$

Ở đây $\delta_l A_{lj} = \delta_l \delta_l \nu_j = - \lvert A \rvert^2 \nu_j$, nên phần thứ nhất là $- A_{ij} \lvert A \rvert^2 A_{ij} = - \lvert A \rvert^4$, vì $A_{ij} \nu_j = 0$. Trong phần thứ hai, hạng tử chứa $\nu_i$ bằng $0$. Đạo hàm của $\nu_l A_{lj} = 0$ cho $\nu_l \, \delta_m A_{lj} = - A_{ml} A_{lj}$. Vậy phần thứ hai là $- A_{ij} A_{im} A_{ml} A_{lj} = - \operatorname{tr} A^4$.

*Bước 2.* Ta chứng minh $(\delta_l A_{ij}) (\delta_l A_{ij}) = \lvert \nabla A \rvert^2 + 2 \operatorname{tr} A^4$. Tại một điểm, lấy các trục với $\nu = e_n$. Khi đó $\delta_n = 0$. Đạo hàm của $A_{ij} \nu_j = 0$ cho $\delta_c A_{an} = - A_{cj} A_{aj} = - (A^2)_{ac}$ với $a, c < n$. Đạo hàm của $A_{ij} \nu_i \nu_j = 0$ cho $\delta_c A_{nn} = 0$. Vậy các phần tử có đúng một chỉ số $n$ đóng góp $2 \sum_{a, c} (A^2)_{ac}^2 = 2 \operatorname{tr} A^4$.

*Bước 3.* Bây giờ $\frac12 \Delta \lvert A \rvert^2 = (\delta_l A_{ij}) (\delta_l A_{ij}) + A_{ij} \Delta A_{ij}$, và hai hạng tử chứa $\operatorname{tr} A^4$ triệt tiêu nhau.
:::

Đây là **đồng nhất thức Simons**. Với một mặt trong $\mathbb{R}^3$, ta có thể thử nó trên mặt dây xích (@exr:scon-catenoid-identity).

Nếu không có hạng tử $\lvert A \rvert^4$, hàm $\lvert A \rvert^2$ sẽ là điều hòa dưới. Hạng tử này chống lại điều đó, và độ lớn của $\lvert \nabla A \rvert$ là yếu tố quyết định. Trên một nón, ta biết một phần của $\nabla A$.

::: lemma lem:scon-cone-gradient (Gradient trên một nón) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Cho $M \subset \mathbb{R}^n \setminus \{0\}$ là một siêu mặt cực tiểu thỏa mãn $\lambda M = M$ với mọi $\lambda > 0$, và đặt $r = \lvert x \rvert$. Khi đó trên $M$, ta có

$$ \lvert A \rvert^2 \, \lvert \nabla A \rvert^2 \ge \frac14 \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2 + \frac{2}{r^2} \lvert A \rvert^4 . $$ {#eq:scon-cone-gradient}

Ở nơi $A \ne 0$, điều này nói rằng $\lvert \nabla A \rvert^2 \ge \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 + \frac{2}{r^2} \lvert A \rvert^2$.
:::

::: proof
Trường pháp tuyến là hằng trên mỗi tia. Vậy $A(\lambda x) = \lambda^{-1} A(x)$, và đạo hàm của $A$ theo hướng bán kính là $- \frac1r A$. Tại một điểm $x \in M$, chọn các trục sao cho $\nu = e_n$ và $e_1 = x / r$. Đây là một hướng tiếp xúc, và $A_{1b} = 0$ với mọi $b$, vì $\nu$ không đổi dọc theo tia.

Ta xếp các phần tử $\delta_c A_{ab}$ với $a, b, c < n$ theo số chỉ số bằng $1$. Theo phương trình Codazzi, một phần tử có một chỉ số $1$ bằng một đạo hàm theo bán kính $\delta_1 A_{bc} = - \frac1r A_{bc}$. Nếu hai chỉ số bằng $1$, nó bằng $0$. Có ba vị trí cho một chỉ số $1$, nên

$$ \lvert \nabla A \rvert^2 = T + \frac{3}{r^2} \lvert A \rvert^2 , \qquad T = \sum_{a, b, c = 2}^{n-1} (\delta_c A_{ab})^2 . $$

Bây giờ $\frac12 \delta_c \lvert A \rvert^2 = \sum_{a,b} A_{ab} \, \delta_c A_{ab}$, trong đó chỉ $a, b \ge 2$ đóng góp. Với $c = 1$, tổng này là $- \frac1r \lvert A \rvert^2$. Với $c \ge 2$, bất đẳng thức Cauchy-Schwarz chặn tổng của các bình phương theo $c$ bởi $\lvert A \rvert^2 \, T$. Vậy

$$ \frac14 \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2 \le \frac{1}{r^2} \lvert A \rvert^4 + \lvert A \rvert^2 \, T = \lvert A \rvert^2 \Bigl( \lvert \nabla A \rvert^2 - \frac{2}{r^2} \lvert A \rvert^2 \Bigr) . $$

Ở nơi $A \ne 0$, ta có $\nabla \lvert A \rvert^2 = 2 \lvert A \rvert \, \nabla \lvert A \rvert$, và ta chia cho $\lvert A \rvert^2$.
:::

Số $2$ ở vế phải là $3 - 1$. Hướng bán kính xuất hiện ba lần trong $\nabla A$ và một lần trong $\nabla \lvert A \rvert$. Phần lợi ích đến từ tính đối xứng trong phương trình Codazzi.

::: example ex:scon-identity-cone (Đồng nhất thức cho nón trên $S^k \times S^k$)
Ở đây $\lvert A \rvert^2 = \frac{c}{r^2}$ với $c = 2k$, và $M$ có số chiều $m = 2k + 1$. Toán tử Laplace của một nón tác động lên một hàm của $r$ như là $f'' + \frac{m-1}{r} f'$. Vậy $\frac12 \Delta \lvert A \rvert^2 = \frac{c}{2} \, (6 - 2(m-1)) \, r^{-4} = c \, (4 - m) \, r^{-4}$. Đồng nhất thức cho $\lvert \nabla A \rvert^2 = \bigl( c (4 - m) + c^2 \bigr) r^{-4} = 3 c \, r^{-4}$, vì $4 - m + c = 3$. Trong bổ đề, đây là trường hợp $T = 0$, với dấu bằng.
:::

::: check chk:scon-simons-identity
1. Chứng minh rằng @eq:scon-translation đúng trên mặt cầu đơn vị, mặc dù $H \ne 0$ ở đó. Với một $H$ tổng quát, chứng minh đó cho ra hạng tử nào?
2. Vì sao $\delta_1 A_{1b} = 0$ trên một nón?
3. Một siêu mặt cực tiểu có $\lvert A \rvert$ hằng. @eq:scon-simons cho gì đối với $\lvert \nabla A \rvert^2$?
:::
