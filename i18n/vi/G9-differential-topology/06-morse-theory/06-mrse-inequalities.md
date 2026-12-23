---
title: "Phép đếm"
source: content/G9-differential-topology/06-morse-theory/06-mrse-inequalities.md
source_hash: "734a033e"
translator: agent
reviewed_by: ""
---

Mỗi điểm tới hạn là một ô, và đại số tuyến tính so sánh các ô của một phức với đồng điều của nó. Kết quả là một dãy bất đẳng thức giữa số $c_\lambda$ các điểm tới hạn và các số Betti.

## Các bất đẳng thức

Cố định một trường $F$. Trong mục này, $b_k = \dim_F H_k(M; F)$ là số Betti thứ $k$ của $M$ trên $F$, với đồng điều của @sec:coh-coefficients. Với $F = \mathbb{Q}$, đây là [[betti-number|số Betti]] thông thường.

::: theorem thm:mrse-inequalities (Bất đẳng thức Morse) {lean="none: Mathlib không có hàm Morse"}
Cho $M$ và $f$ như trong @thm:mrse-cw, chẳng hạn một hàm Morse trên một đa tạp đóng $M$, và gọi $c_k$ là số điểm tới hạn chỉ số $k$ của nó. Khi đó với mỗi trường $F$ và mỗi $k \geq 0$
$$ c_k \geq b_k , $$ {#eq:mrse-weak}
$$ c_k - c_{k-1} + c_{k-2} - \dots \pm c_0 \ \geq \ b_k - b_{k-1} + b_{k-2} - \dots \pm b_0 , $$ {#eq:mrse-strong}
$$ \chi(M) = \sum_\lambda (-1)^\lambda c_\lambda . $$ {#eq:mrse-euler}
Hơn nữa có các số nguyên $r_k \geq 0$ với
$$ \sum_k c_k t^k - \sum_k b_k t^k = (1 + t) \sum_k r_k t^k . $$ {#eq:mrse-polynomial}
:::

Đây là các **bất đẳng thức Morse**, gồm các bất đẳng thức *yếu* @eq:mrse-weak và các bất đẳng thức *mạnh* @eq:mrse-strong.

::: proof
Cho $K$ là phức CW hữu hạn của @thm:mrse-cw, và gọi $C_k$ là nhóm xích tế bào của nó với hệ số trong $F$. Vậy $\dim C_k = c_k$, và theo @thm:cell-cellular-singular và @thm:coh-uct-homology, phức $C$ có đồng điều $H_k(K; F) \cong H_k(M; F)$. Gọi $r_k$ là hạng của $\partial_{k+1} \colon C_{k+1} \to C_k$, với $r_{-1} = 0$. Hạt nhân của $\partial_k$ có số chiều $c_k - r_{k-1}$, nên
$$ b_k = c_k - r_{k-1} - r_k . $$
Từ đó ta được @eq:mrse-weak. Nhân với $t^k$ rồi cộng tất cả các đẳng thức này, ta được @eq:mrse-polynomial. Trong tổng đan dấu của các $c_i - b_i = r_i + r_{i-1}$ lấy theo $i \leq k$, mọi số hạng bù trừ lẫn nhau, trừ $r_k$, nên hiệu của hai vế của @eq:mrse-strong là $r_k \geq 0$. Với $t = -1$, @eq:mrse-polynomial nói rằng $\sum (-1)^k c_k = \sum (-1)^k b_k$. Vế trái là đặc trưng Euler của $K$ tính từ các ô của nó, và theo @thm:cell-euler-invariance nó bằng $\chi(M)$.
:::

Với một đa tạp đóng, @eq:mrse-euler cũng suy ra từ Chương 4. Cho $\xi$ là một trường kiểu gradient. Trường này có một không điểm tại mỗi điểm tới hạn, và ở gần đó nó là $(-\mathbf{x}, \mathbf{y})$ với định thức $(-1)^\lambda$. Theo @lem:oint-index-diffeo, định thức này là chỉ số của không điểm, và @thm:oint-poincare-hopf cho biết tổng các chỉ số này là $\chi(M)$.

Các bất đẳng thức mạnh nói nhiều hơn các bất đẳng thức yếu cùng với công thức của $\chi$. Một hàm Morse trên $S^3$ có thể có các số $2, 0, 0, 2$ không? Các bất đẳng thức yếu đúng, và tổng đan dấu là $\chi(S^3) = 0$. Nhưng với $k = 1$, bất đẳng thức mạnh đòi hỏi $0 - 2 \geq 0 - 1$, và điều này sai. Có thể thấy rõ lý do: hai điểm cực tiểu trên một đa tạp liên thông cần có một điểm chỉ số $1$ nối hai thung lũng của chúng.

::: example ex:mrse-dent (Một mặt cầu có một chỗ lõm)
Một hàm Morse trên $S^2$ với một điểm cực tiểu, hai điểm cực đại và một điểm yên ngựa có các số $1, 1, 2$. Hiệu với các số Betti là $(1 + t + 2t^2) - (1 + t^2) = (1 + t)\, t$. Vậy $r_1 = 1$: biên của một điểm cực đại gặp ô của điểm yên ngựa, và cặp hai ô này là không cần thiết. Chương 7 cho thấy cách loại bỏ một cặp như thế.
:::

Ta có thể dùng các bất đẳng thức theo cả hai chiều. Một hàm có ít điểm tới hạn cho một cận trên của đồng điều. Khi đã biết đồng điều, ta có một cận dưới cho số điểm tới hạn của mọi hàm Morse: với mỗi trường, có ít nhất $\sum_k b_k$ điểm. Trên mặt xuyến có ít nhất bốn điểm.

## Các hàm hoàn hảo

::: definition def:mrse-perfect (Hàm Morse hoàn hảo) {lean="none: Mathlib không có hàm Morse"}
Một hàm Morse như trong @thm:mrse-cw là một **hàm Morse hoàn hảo** trên trường $F$ nếu $c_k = \dim_F H_k(M; F)$ với mọi $k$.
:::

Theo chứng minh ở trên, điều này có nghĩa là mọi ánh xạ biên trên $F$ đều bằng $0$. Có một trường hợp không cần tính toán gì.

::: corollary cor:mrse-lacunary (Nguyên lý lỗ hổng) {lean="none: Mathlib không có hàm Morse"}
Cho $M$ và $f$ như trong @thm:mrse-cw, và giả sử không có hai điểm tới hạn nào có các chỉ số hơn kém nhau đúng $1$. Khi đó $H_k(M; \mathbb{Z})$ là nhóm tự do hạng $c_k$ với mỗi $k$, và $f$ là hàm hoàn hảo trên mỗi trường.
:::

::: proof
Trong phức xích tế bào của $K$, trên $\mathbb{Z}$ hoặc trên $F$, mỗi ánh xạ $\partial_k$ có miền nguồn bằng $0$ hoặc miền đích bằng $0$. Vậy mọi ánh xạ này đều bằng $0$, và đồng điều là chính phức đó.
:::

Chẳng hạn, có thể mọi chỉ số đều chẵn, như với các không gian xạ ảnh của mục sau. Mặt xuyến có các hàm hoàn hảo trên mỗi trường, với các số $1, 2, 1$, nhưng ở đó hệ quả không cho biết gì.

Không phải đa tạp đóng nào cũng có một hàm hoàn hảo. Giả sử một đa tạp $3$ chiều có đồng điều hữu tỉ của $S^3$ và có một hàm hoàn hảo trên $\mathbb{Q}$. Khi đó hàm này có hai điểm tới hạn, và theo @thm:mrse-reeb đa tạp đồng phôi với $S^3$. Đa tạp $\mathbb{R}P^3$ có đồng điều hữu tỉ này, vì $H_k(\mathbb{R}P^3)$ với $0 \leq k \leq 3$ lần lượt là $\mathbb{Z}$, $\mathbb{Z}/2$, $0$, $\mathbb{Z}$. Nhưng nhóm cơ bản của nó không tầm thường.

## Đếm các đường dòng

Các số $r_k$ phụ thuộc vào các ánh xạ biên, và @thm:mrse-cw không cho biết các ánh xạ này. Có thể tìm chúng từ dòng. Ta phát biểu kết quả mà không chứng minh.

Cho $M$ là một đa tạp đóng, và kéo dài các đĩa đi xuống và các đĩa đi lên dọc theo dòng xa nhất có thể. Ta gọi một trường kiểu gradient là một *trường Morse-Smale* nếu mỗi đĩa đi xuống được kéo dài hoành với mỗi đĩa đi lên được kéo dài. Một thay đổi nhỏ của một trường kiểu gradient bất kỳ cho một trường như thế. Nếu chỉ số của $p$ lớn hơn chỉ số của $q$ đúng $1$ thì chỉ có hữu hạn đường dòng từ $q$ đến $p$. Gọi $n(p, q) \in \mathbb{Z}/2$ là số các đường dòng này theo modulo $2$. Gọi $C_k$ là không gian vectơ trên $\mathbb{Z}/2$ có cơ sở là tập các điểm tới hạn chỉ số $k$. Khi đó
$$ \partial p = \sum_{q} n(p, q) \, q , \qquad p \text{ có chỉ số } k, \ q \text{ có chỉ số } k - 1 , $$ {#eq:mrse-flow-complex}
xác định một phức xích, và đồng điều của nó là $H_k(M; \mathbb{Z}/2)$ [@nicolaescu2011]. Khi các đĩa đi xuống có định hướng, mỗi đường dòng có một dấu, và phép đếm có dấu cho $H_k(M; \mathbb{Z})$.

Mục 7.5 chứng minh một dạng của kết quả này. Ở đó các đĩa được làm dày, và số đường dòng trở thành số giao của hai mặt cầu trong một mức.

::: check chk:mrse-inequalities
1. Một hàm Morse trên một đa tạp đóng $4$ chiều có các số $1, 0, 3, 0, 1$. Hãy tìm $H_k(M; \mathbb{Z})$ với mọi $k$ và $\chi(M)$.
2. Một hàm Morse trên mặt xuyến có thể có đúng ba điểm tới hạn không? Có thể có đúng năm điểm không?
3. Một đa tạp đóng liên thông $n$ chiều với $n \geq 2$ có một hàm Morse với hai điểm cực tiểu. Số điểm tới hạn chỉ số $1$ nhỏ nhất có thể là bao nhiêu?
4. Một hàm Morse trên một đa tạp đóng không có điểm tới hạn nào chỉ số $k$. Điều này cho biết gì về $H_k(M; F)$?
:::
