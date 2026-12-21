---
title: "Liên kết: điểm tuần hoàn và hàm zeta"
source: content/G5-algebraic-topology/12-lefschetz/07-lef-link-n10.md
source_hash: "5589a30b"
translator: agent
reviewed_by: ""
---

N10 nghiên cứu ánh xạ con mèo như một hệ động lực, và đếm các điểm tuần hoàn của nó bằng một định thức. Mục này đọc số đếm đó như một số Lefschetz, và biến các số đếm thành một hàm zeta. Các phần sau của G5 không phụ thuộc vào nó.

## Các điểm tuần hoàn của ánh xạ con mèo {#sec:lef-link-periodic link=N10}

N10 gọi $f_A$ là một tự đẳng cấu hyperbolic của xuyến khi $\det A = \pm 1$ và không trị riêng nào của $A$ có môđun $1$, và ánh xạ con mèo là trường hợp của @eq:sst-cat-matrix (@def:sst-cat-map). Một điểm là tuần hoàn với chu kỳ chia hết $n$ khi nó bất động dưới $f_A^n = f_{A^n}$. Theo @thm:lef-torus, số các điểm này là $|L(f_A^n)|$, với
$$ L(f_A^n) = \det(I - A^n) = 1 - \operatorname{tr} A^n + \det A^n = 2 - (\lambda^n + \lambda^{-n}) , $$
trong đó $\lambda = \frac{3 + \sqrt{5}}{2}$ và $\lambda^{-1}$ là các trị riêng của $A$. Vì $\lambda^n + \lambda^{-n} > 2$ với $n \ge 1$, số các điểm bất động dưới $f_A^n$ là
$$ N_n = \lambda^n + \lambda^{-n} - 2 , $$
chính là @eq:sst-cat-count của @prop:sst-cat-periodic. N10 chứng minh điều này bằng phép đếm điểm lưới của @lem:sst-lattice-count, tức là phần 2 của @thm:lef-torus cho các ma trận $2 \times 2$. Ở đây số Lefschetz còn cho một dấu: $L(f_A^n) = -N_n$, nên mỗi điểm tuần hoàn có chỉ số $-1$.

Các số $\lambda^n + \lambda^{-n}$ là các số nguyên, chính là các vết của $A^n$. Với tỉ số vàng $\phi = \frac{1 + \sqrt{5}}{2}$, ta có $\lambda = \phi^2$. Vậy $\operatorname{tr} A^n = \phi^{2n} + \phi^{-2n}$ là số Lucas $\ell_{2n}$, trong đó $\ell_0 = 2$, $\ell_1 = 1$ và $\ell_{m+1} = \ell_m + \ell_{m-1}$. Các giá trị $\ell_2, \ell_4, \ldots, \ell_{10}$ là $3, 7, 18, 47, 123$, và $N_n = \ell_{2n} - 2$ cho $1, 5, 16, 45, 121$. Các số đếm tăng như $\lambda^n$, nên $\frac{1}{n} \log N_n \to \log \lambda = 2 \log \phi$ (@fig:lef-counts).

::: figure fig:lef-counts {fig=g5-lef-counts width=0.8}
Các số đếm $N_n = |\det(I - A^n)|$ của ánh xạ con mèo với $n = 1, \ldots, 20$, trên thang logarit. Các chấm nằm gần đường thẳng của $\lambda^n$, có hệ số góc $\log \lambda$ với $\lambda = \phi^2$, và $N_{20} = \ell_{40} - 2 = 228826125$.
:::

## Hàm zeta {#sec:lef-link-zeta link=N10}

Artin và Mazur gom các số đếm của một ánh xạ vào một hàm [@artin1965], đó là hàm zeta $\zeta_f(t) = \exp \big( \sum_{n \ge 1} N_n t^n / n \big)$ của @def:symb-zeta. Với ánh xạ con mèo, $\sum_n \lambda^n t^n / n = - \log(1 - \lambda t)$, nên
$$ \zeta_{f_A}(t) = \frac{(1 - t)^2}{(1 - \lambda t)(1 - \lambda^{-1} t)} = \frac{(1 - t)^2}{1 - 3 t + t^2} . $$
Đó là một hàm hữu tỉ, giống như hàm zeta của một phép dịch kiểu hữu hạn trong @thm:symb-zeta.

Các số Lefschetz giải thích tính hữu tỉ này. Với mọi ánh xạ $f$ của một phức CW hữu hạn, đặt $\zeta^L_f(t) = \exp \big( \sum_n L(f^n) t^n / n \big)$. Gọi $f_{*k}$ là ánh xạ trên $H_k(X; \mathbb{Q})$. Khi đó $L(f^n) = \sum_k (-1)^k \operatorname{tr} f_{*k}^n$, và $\sum_n \operatorname{tr}(B^n) t^n / n = - \log \det(I - t B)$ với một ma trận vuông $B$. Vậy
$$ \zeta^L_f(t) = \prod_k \det(I - t f_{*k})^{(-1)^{k+1}} , $$
và hàm này luôn hữu tỉ. Với ánh xạ con mèo $L(f^n) = - N_n$, và $\zeta^L_{f_A} = 1 / \zeta_{f_A}$, tức là $\det(I - t A) / (1 - t)^2$. Smale đặt câu hỏi liệu hàm zeta của mỗi vi phôi thỏa mãn Tiên đề A của ông có hữu tỉ không [@smale1967], và Manning chứng minh rằng nó hữu tỉ [@manning1971]. Ở đó các điểm tuần hoàn có thể mang cả hai dấu, và chứng minh cần nhiều hơn các số Lefschetz.
