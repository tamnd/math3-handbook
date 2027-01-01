---
title: "Có một cơ sở trực chuẩn không?"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/05-hinn-orthonormal.md
source_hash: "fc60a95a"
translator: agent
reviewed_by: ""
---

Theo @cor:hinn-isometry, tích trong Hall đối xứng và xác định dương, và trên $\Lambda$ nó nhận giá trị trong $\mathbb{Z}$. Vậy ta có thể hỏi về một $\mathbb{Z}$-cơ sở $u_1, \dots, u_r$ của $\Lambda^n$ với $\langle u_i, u_j \rangle = 1$ khi $i = j$ và bằng $0$ khi $i \ne j$. Ta gọi nó là một $\mathbb{Z}$-cơ sở trực chuẩn. Ở bậc $1$, ta có $h_1 = e_1 = m_1 = p_1$, và phần tử này có chuẩn $1$. Với $n \ge 2$, không cơ sở nào trong bốn cơ sở của ta là trực chuẩn. Các $h_\lambda$ và các $m_\lambda$ đối ngẫu với nhau, còn các $p_\lambda$ trực giao với nhau với các chuẩn $z_\lambda$, nhưng chúng không phải là một $\mathbb{Z}$-cơ sở.

Bậc $2$ cho thấy điều có thể xảy ra. Ở đây $h_2 = \frac{1}{2}(p_{11} + p_2)$ và $e_2 = \frac{1}{2}(p_{11} - p_2)$, với $z_{11} = z_2 = 2$. Vậy

$$ \langle h_2, h_2 \rangle = \tfrac{1}{4} (2 + 2) = 1 , \qquad \langle e_2, e_2 \rangle = 1 , \qquad \langle h_2, e_2 \rangle = \tfrac{1}{4} (2 - 2) = 0 . $$

Vì $m_{11} = e_2$ và $m_2 = h_2 - e_2$, cặp $h_2, e_2$ là một $\mathbb{Z}$-cơ sở của $\Lambda^2$, và nó trực chuẩn. Cặp $h_2, -e_2$ cũng vậy. @fig:hinn-lattice vẽ $\Lambda^2$ theo tọa độ trong cơ sở này.

::: figure fig:hinn-lattice {fig=d6-hinn-lattice width=0.5}
Dàn $\Lambda^2$ trong cơ sở trực chuẩn $h_2, e_2$. Đường tròn nét đứt có bán kính $1$. Chỉ có bốn vectơ của dàn nằm trên nó: $\pm h_2$ và $\pm e_2$. Các vectơ $m_2 = p_2$ và $p_{11}$ có chuẩn $2$.
:::

Hình gợi ý rằng các cơ sở trực chuẩn của $\Lambda^2$ chỉ khác nhau về thứ tự và dấu. Mệnh đề sau chứng minh điều này cho mọi dàn thuộc loại này.

::: proposition prop:hinn-orthonormal-unique (Nhiều nhất một cơ sở trực chuẩn) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $n \ge 0$, và cho $u_1, \dots, u_r$ và $v_1, \dots, v_r$ là hai $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^n$. Khi đó có một hoán vị $\sigma$ của $\{1, \dots, r\}$ và các dấu $\varepsilon_i \in \{1, -1\}$ với $v_i = \varepsilon_i u_{\sigma(i)}$ với mọi $i$.
:::

::: proof
Vì các $u_j$ tạo thành một $\mathbb{Z}$-cơ sở, $v_i = \sum_j c_{ij} u_j$ với các số nguyên $c_{ij}$. Đặt $C = (c_{ij})$. Theo tính song tuyến tính và tính trực chuẩn của các $u_j$, ta được $\langle v_i, v_k \rangle = \sum_j c_{ij} c_{kj}$, tức là phần tử $(i, k)$ của $C C^{\mathsf{T}}$. Các $v_i$ trực chuẩn, nên $C C^{\mathsf{T}} = I$.

Với $k = i$, điều này nói rằng $\sum_j c_{ij}^2 = 1$. Một tổng các bình phương của các số nguyên bằng $1$ chỉ khi có một bình phương bằng $1$ và các bình phương còn lại bằng $0$. Vậy hàng $i$ của $C$ có một phần tử $\pm 1$, ở cột $\sigma(i)$, và các phần tử còn lại bằng 0. Khi đó $v_i = \varepsilon_i u_{\sigma(i)}$ với $\varepsilon_i = c_{i \sigma(i)}$. Nếu $\sigma(i) = \sigma(k)$ với một cặp $i \ne k$ nào đó, thì phần tử $(i, k)$ của $C C^{\mathsf{T}}$ là $\varepsilon_i \varepsilon_k \ne 0$, điều này sai. Vậy $\sigma$ là đơn ánh, nên nó là một hoán vị.
:::

Trong chứng minh, $C$ là một ma trận nguyên có các hàng trực giao với chuẩn $1$, nên nó là một ma trận hoán vị có dấu. Chứng minh chỉ dùng hai điều: dạng này song tuyến tính với giá trị trong $\mathbb{Z}$, và cả hai cơ sở đều là $\mathbb{Z}$-cơ sở trực chuẩn. Vậy kết quả đúng với mọi dàn có một dạng như vậy.

Mệnh đề này chứng minh tính duy nhất, không chứng minh sự tồn tại. Có một $\mathbb{Z}$-cơ sở trực chuẩn của $\Lambda^n$ với mọi $n$ không? Các vectơ có chuẩn $1$ sẽ là các $\pm u_i$. Ở bậc $n$, ta biết hai vectơ như vậy: $\langle h_n, h_n \rangle = N_{(n),(n)} = 1$, và $\langle e_n, e_n \rangle = \langle \omega h_n, \omega h_n \rangle = 1$. Chương 4 tìm ra toàn bộ cơ sở với mỗi $n$, đó là các hàm Schur.

## Các hàm bị quên

Họ thứ năm của chương đến từ $\omega$. Theo @thm:symf-omega, ánh xạ $\omega$ là một tự đẳng cấu vành của $\Lambda$ gửi $h_k$ đến $e_k$, nên nó gửi $h_\lambda$ đến $e_\lambda$. Nó gửi phần tử đối ngẫu $m_\lambda$ của $h_\lambda$ đến một hàm mới.

::: definition def:hinn-forgotten (Hàm đối xứng bị quên) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với một phân hoạch $\lambda$, **hàm đối xứng bị quên** là $f_\lambda = \omega(m_\lambda)$.
:::

Chẳng hạn, $m_2 = p_2$ và $\omega(p_2) = -p_2$, nên $f_2 = -m_2$. Ngoài ra $m_{11} = e_2$, nên $f_{11} = h_2 = m_2 + m_{11}$. Các sách khác có thể đặt một dấu trước $\omega(m_\lambda)$. Trước khi dùng một công thức từ một cuốn sách khác, hãy kiểm tra xem nó theo quy ước nào.

::: proposition prop:hinn-forgotten (Cơ sở đối ngẫu của các e) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mỗi $n$, các $f_\lambda$ với $\lambda \vdash n$ tạo thành một $\mathbb{Z}$-cơ sở của $\Lambda^n$, và $\langle e_\lambda, f_\mu \rangle = 1$ khi $\lambda = \mu$ và bằng $0$ khi $\lambda \ne \mu$. Vậy

$$ \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} = \sum_\lambda e_\lambda(x) \, f_\lambda(y) . $$
:::

::: proof
Ánh xạ $\omega$ gửi $\Lambda^n$ lên chính nó, và $\omega^2 = 1$, nên nó là một song ánh của $\Lambda^n$. Nó gửi $\mathbb{Z}$-cơ sở $m_\lambda$ đến các $f_\lambda$, nên các $f_\lambda$ tạo thành một $\mathbb{Z}$-cơ sở. Theo phần 4 của @cor:hinn-isometry, $\langle e_\lambda, f_\mu \rangle = \langle \omega h_\lambda, \omega m_\mu \rangle = \langle h_\lambda, m_\mu \rangle$, và giá trị này bằng $1$ khi $\lambda = \mu$ và bằng $0$ trong các trường hợp khác. Vậy $(e_\lambda)$ và $(f_\lambda)$ là hai cơ sở đối ngẫu, và @thm:hinn-dual-bases cho đẳng thức trên.
:::

@fig:hinn-bases gom ba cặp cơ sở đối ngẫu. Phép đối hợp $\omega$ đổi chỗ hàng trên với hàng dưới, và nó giữ nguyên hàng giữa, sai khác các dấu $\varepsilon_\lambda$.

::: figure fig:hinn-bases {fig=d6-hinn-bases width=0.7}
Ba cặp cơ sở đối ngẫu của $\Lambda_{\mathbb{Q}}$: $h_\lambda$ và $m_\lambda$, $p_\lambda$ và $p_\lambda / z_\lambda$, $e_\lambda$ và $f_\lambda$. Phép đối hợp $\omega$ gửi $h_\lambda$ đến $e_\lambda$ và $m_\lambda$ đến $f_\lambda$. Mọi cơ sở trừ $p_\lambda$ và $p_\lambda / z_\lambda$ đều là $\mathbb{Z}$-cơ sở của $\Lambda$.
:::

::: check chk:hinn-orthonormal
1. Tìm mọi $\mathbb{Z}$-cơ sở trực chuẩn có thứ tự của $\Lambda^2$. Có bao nhiêu cơ sở như vậy?
2. Chỉ ra rằng $\langle h_n, e_n \rangle = 0$ với $n \ge 2$. Gợi ý: $\langle h_n, g \rangle$ là hệ số của $m_{(n)}$ trong $g$.
3. Viết $f_{21}$ theo cơ sở $m_\mu$ của $\Lambda^3$.
:::
