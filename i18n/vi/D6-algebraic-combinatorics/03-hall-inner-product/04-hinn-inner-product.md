---
title: "Tích trong Hall"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/04-hinn-inner-product.md
source_hash: "0a4d60b2"
translator: agent
reviewed_by: ""
---

Các $h_\lambda$, với $\lambda$ chạy qua mọi phân hoạch, tạo thành một $\mathbb{Z}$-cơ sở của $\Lambda$, theo @cor:symf-complete-generators. Các $m_\mu$ tạo thành một cơ sở khác, theo @prop:symf-ring-basis. Một ánh xạ song tuyến tính được xác định bởi các giá trị của nó trên một cặp cơ sở, và ta có thể chọn tùy ý các giá trị này.

::: definition def:hinn-hall-inner-product (Tích trong Hall) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
**Tích trong Hall** là ánh xạ $\mathbb{Z}$-song tuyến tính $\langle \cdot , \cdot \rangle \colon \Lambda \times \Lambda \to \mathbb{Z}$ với

$$ \langle h_\lambda, m_\mu \rangle = \begin{cases} 1 & \text{nếu } \lambda = \mu , \\ 0 & \text{nếu } \lambda \ne \mu , \end{cases} $$

với mọi phân hoạch $\lambda$ và $\mu$. Cùng quy tắc đó định nghĩa một ánh xạ $\mathbb{Q}$-song tuyến tính $\Lambda_{\mathbb{Q}} \times \Lambda_{\mathbb{Q}} \to \mathbb{Q}$, và ánh xạ này trùng với ánh xạ thứ nhất trên $\Lambda$.
:::

Ba sự kiện suy ra ngay. Thứ nhất, nếu $f \in \Lambda^a$ và $g \in \Lambda^b$ với $a \ne b$, thì $\langle f, g \rangle = 0$. Thứ hai, với $g = \sum_\mu c_\mu m_\mu$, ta được $\langle h_\lambda, g \rangle = c_\lambda$, tức là hệ số của $m_\lambda$ trong $g$. Đây là hệ số của $x^\lambda$ trong $g$. Thứ ba, $\langle f, g \rangle \in \mathbb{Z}$ với $f, g \in \Lambda$. Định nghĩa đối xử với hai đối số của nó theo hai cách khác nhau. Việc dạng này đối xứng là một định lý, và ta chứng minh nó trong @cor:hinn-isometry. Cho đến lúc đó, ta giữ nguyên thứ tự của các đối số.

A8 đã đặt một tích trong lên các hàm lớp của một nhóm hữu hạn (@def:chor-inner-product). Chương 8 chỉ ra rằng tích trong Hall chính là dạng đó trong một ngôn ngữ khác. Ở đây ta không dùng kết quả nào của A8.

Chẳng hạn, $\langle h_\lambda, h_\mu \rangle$ là hệ số của $m_\lambda$ trong $h_\mu$, tức là $N_{\mu\lambda}$ theo @prop:hinn-transition. Vậy các số đếm bảng là các tích trong.

::: example ex:hinn-gram-three (Một ma trận Gram) {lean="none: một ví dụ tính cụ thể"}
Với $h_3, h_{21}, h_{111}$, ma trận các giá trị $\langle h_\lambda, h_\mu \rangle$ là ma trận $N$ của @ex:hinn-matrices-three:

$$ \begin{pmatrix} 1 & 1 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 6 \end{pmatrix} , \qquad \det = 1 \cdot (12 - 9) - 1 \cdot (6 - 3) + 1 \cdot (3 - 2) = 1 . $$

Định thức của nó bằng $1$, nên ma trận có nghịch đảo với các phần tử nguyên. Phần bài tập chỉ ra rằng điều này đúng với mọi $n$.
:::

## Hai cơ sở đối ngẫu

Hai họ $(u_\lambda)$ và $(v_\lambda)$, đánh chỉ số bởi các phân hoạch của $n$, là hai cơ sở đối ngẫu của $\Lambda^n_{\mathbb{Q}}$ nếu cả hai đều là cơ sở và $\langle u_\lambda, v_\mu \rangle = 1$ khi $\lambda = \mu$ và bằng $0$ khi $\lambda \ne \mu$. Hai cơ sở $h_\lambda$ và $m_\lambda$ đối ngẫu theo định nghĩa. Định lý sau kiểm tra tính chất này bằng một chuỗi. Trước hết ta cần một bổ đề về các tích theo hai bộ biến.

::: lemma lem:hinn-independent (Các tích độc lập tuyến tính) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $f_1, \dots, f_r \in \Lambda_{\mathbb{Q}}$ độc lập tuyến tính trên $\mathbb{Q}$, và cho $g_1, \dots, g_s \in \Lambda_{\mathbb{Q}}$ độc lập tuyến tính. Khi đó $rs$ chuỗi $f_i(x) g_j(y)$ độc lập tuyến tính trong $\mathbb{Q}[\![x, y]\!]$.
:::

::: proof
Cho $\sum_{i,j} c_{ij} f_i(x) g_j(y) = 0$. Viết $[x^\alpha] f$ cho hệ số của $x^\alpha$ trong $f$. Cố định một số mũ $\beta$. Hệ số của $x^\alpha y^\beta$ cho $\sum_i d_i \, [x^\alpha] f_i = 0$ với mọi $\alpha$, trong đó $d_i = \sum_j c_{ij} \, [y^\beta] g_j$. Vậy $\sum_i d_i f_i = 0$, và $d_i = 0$ với mọi $i$. Điều này đúng với mọi $\beta$. Vậy với mỗi $i$, chuỗi $\sum_j c_{ij} g_j$ có mọi hệ số bằng $0$, và $c_{ij} = 0$ với mọi $j$.
:::

::: theorem thm:hinn-dual-bases (Hai cơ sở đối ngẫu và nhân Cauchy) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Với mỗi phân hoạch $\lambda$, cho $u_\lambda$ và $v_\lambda$ nằm trong $\Lambda^{\lvert \lambda \rvert}_{\mathbb{Q}}$.

1. Hai họ $(u_\lambda)_{\lambda \vdash n}$ và $(v_\lambda)_{\lambda \vdash n}$ là hai cơ sở đối ngẫu của $\Lambda^n_{\mathbb{Q}}$ với mọi $n \ge 0$ khi và chỉ khi, trong $\mathbb{Q}[\![x, y]\!]$,
$$ \sum_{\lambda} u_\lambda(x) \, v_\lambda(y) = \prod_{i, j \ge 1} \frac{1}{1 - x_i y_j} . $$ {#eq:hinn-dual-kernel}
2. Nếu chúng là hai cơ sở đối ngẫu và mọi $u_\lambda$ và $v_\lambda$ nằm trong $\Lambda$, thì với mỗi $n$, cả hai họ đều là $\mathbb{Z}$-cơ sở của $\Lambda^n$.
:::

Tổng ở vế trái của @eq:hinn-dual-kernel có nghĩa vì cùng lý do như trong @thm:hinn-cauchy-kernel: phần có song bậc $(n, n)$ của nó là tổng hữu hạn lấy theo $\lambda \vdash n$.

::: proof
Kế hoạch của chứng minh có bốn bước:

1. viết cả hai họ theo các cơ sở $h_\rho$ và $m_\sigma$, với hai ma trận vuông $A$ và $B$;
2. biểu diễn các tích trong qua $A B^{\mathsf{T}}$;
3. biểu diễn phần có song bậc $(n, n)$ của chuỗi qua $A^{\mathsf{T}} B$, nhờ @lem:hinn-independent;
4. so sánh, và dùng sự kiện rằng một nghịch đảo một phía của một ma trận vuông là nghịch đảo hai phía.

Cố định $n$ và đánh chỉ số các hàng và các cột của mọi ma trận bởi các phân hoạch của $n$. Viết $u_\lambda = \sum_\rho a_{\lambda\rho} h_\rho$ và $v_\mu = \sum_\sigma b_{\mu\sigma} m_\sigma$. Điều này làm được vì các $h_\rho$ và các $m_\sigma$ với $\rho, \sigma \vdash n$ là các cơ sở của $\Lambda^n_{\mathbb{Q}}$. Đặt $A = (a_{\lambda\rho})$ và $B = (b_{\mu\sigma})$.

Theo tính song tuyến tính và định nghĩa, $\langle u_\lambda, v_\mu \rangle = \sum_\rho a_{\lambda\rho} b_{\mu\rho}$. Đây là phần tử $(\lambda, \mu)$ của $A B^{\mathsf{T}}$. Nếu $A B^{\mathsf{T}} = I$, thì $A$ và $B$ khả nghịch, nên cả hai họ đều là cơ sở. Do đó hai họ là hai cơ sở đối ngẫu khi và chỉ khi $A B^{\mathsf{T}} = I$.

Phần có song bậc $(n, n)$ của vế trái của @eq:hinn-dual-kernel là

$$ \sum_{\lambda \vdash n} u_\lambda(x) \, v_\lambda(y) = \sum_{\rho, \sigma \vdash n} \Bigl( \sum_{\lambda} a_{\lambda\rho} b_{\lambda\sigma} \Bigr) h_\rho(x) \, m_\sigma(y) = \sum_{\rho, \sigma \vdash n} (A^{\mathsf{T}} B)_{\rho\sigma} \, h_\rho(x) \, m_\sigma(y) . $$

Theo @thm:hinn-cauchy-kernel, phần có song bậc $(n, n)$ của vế phải là $\sum_{\rho} h_\rho(x) m_\rho(y)$. Các phần có song bậc $(a, b)$ với $a \ne b$ bằng $0$ ở cả hai vế. Theo @lem:hinn-independent, các chuỗi $h_\rho(x) m_\sigma(y)$ độc lập tuyến tính. Vậy @eq:hinn-dual-kernel đúng ở song bậc $(n, n)$ khi và chỉ khi $A^{\mathsf{T}} B = I$.

Với các ma trận vuông, $A^{\mathsf{T}} B = I$ nghĩa là $B$ là nghịch đảo của $A^{\mathsf{T}}$. Khi đó cũng có $B A^{\mathsf{T}} = I$, và chuyển vị của đẳng thức này là $A B^{\mathsf{T}} = I$. Chiều ngược lại là cùng lập luận đó, đọc theo chiều ngược lại. Vậy hai điều kiện tương đương với nhau với mỗi $n$, và phần 1 được chứng minh.

Với phần 2, các $h_\rho$ và các $m_\sigma$ là các $\mathbb{Z}$-cơ sở của $\Lambda^n$. Nếu $u_\lambda, v_\mu \in \Lambda$, thì $A$ và $B$ có các phần tử nguyên. Từ $A B^{\mathsf{T}} = I$, ta được $\det A \cdot \det B = 1$ với hai số nguyên, nên $\det A = \pm 1$. Khi đó $A^{-1}$ có các phần tử nguyên, theo công thức với ma trận phụ hợp. Vậy các $h_\rho$ là các tổ hợp nguyên của các $u_\lambda$, và các $u_\lambda$ tạo thành một $\mathbb{Z}$-cơ sở. Điều tương tự đúng với $B$ và các $v_\mu$.
:::

## Các tổng lũy thừa trực giao với nhau

::: corollary cor:hinn-isometry (Tổng lũy thừa, tính đối xứng và omega) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Trên $\Lambda_{\mathbb{Q}}$, tích trong Hall có các tính chất sau.

1. $\langle p_\lambda, p_\mu \rangle = z_\lambda$ nếu $\lambda = \mu$, và $\langle p_\lambda, p_\mu \rangle = 0$ nếu $\lambda \ne \mu$.
2. Nó đối xứng: $\langle f, g \rangle = \langle g, f \rangle$ với mọi $f, g \in \Lambda_{\mathbb{Q}}$.
3. Nó xác định dương: $\langle f, f \rangle > 0$ với mọi $f \ne 0$ trong $\Lambda_{\mathbb{Q}}$.
4. Phép đối hợp $\omega$ là một phép đẳng cự: $\langle \omega f, \omega g \rangle = \langle f, g \rangle$.
:::

::: proof
Theo @eq:hinn-kernel-p, hai họ $u_\lambda = p_\lambda$ và $v_\lambda = p_\lambda / z_\lambda$ thỏa mãn @eq:hinn-dual-kernel, và $p_\lambda \in \Lambda^{\lvert \lambda \rvert}$. Theo @thm:hinn-dual-bases, chúng là hai cơ sở đối ngẫu. Vậy $\langle p_\lambda, p_\mu \rangle = z_\mu \langle p_\lambda, p_\mu / z_\mu \rangle$ bằng $z_\lambda$ khi $\lambda = \mu$ và bằng $0$ trong các trường hợp khác. Đây là phần 1.

Các giá trị trong phần 1 không đổi khi ta đổi chỗ $\lambda$ và $\mu$. Cả hai vế của phần 2 đều song tuyến tính theo $(f, g)$, và chúng trùng nhau trên cơ sở $p_\lambda$ của $\Lambda_{\mathbb{Q}}$. Vậy chúng trùng nhau ở mọi nơi. Với phần 3, viết $f = \sum_\lambda c_\lambda p_\lambda$, một tổng hữu hạn với các $c_\lambda$ không đồng thời bằng $0$. Khi đó $\langle f, f \rangle = \sum_\lambda z_\lambda c_\lambda^2 > 0$, vì mỗi $z_\lambda > 0$.

Với phần 4, mở rộng $\omega$ lên $\Lambda_{\mathbb{Q}}$ theo tính tuyến tính. Theo @eq:symf-power-expansions, $\omega(p_\lambda) = \varepsilon_\lambda p_\lambda$ với $\varepsilon_\lambda = \pm 1$. Vậy $\langle \omega p_\lambda, \omega p_\mu \rangle = \varepsilon_\lambda \varepsilon_\mu \langle p_\lambda, p_\mu \rangle$. Giá trị này bằng $\varepsilon_\lambda^2 z_\lambda = z_\lambda$ khi $\lambda = \mu$, và bằng $0$ trong các trường hợp khác. Cả hai vế của phần 4 đều song tuyến tính, nên chúng trùng nhau ở mọi nơi.
:::

Trong cơ sở tổng lũy thừa, dạng này dễ tính. Nếu $f = \sum_\lambda a_\lambda p_\lambda$ và $g = \sum_\lambda b_\lambda p_\lambda$, thì $\langle f, g \rangle = \sum_\lambda z_\lambda a_\lambda b_\lambda$. Gói `symfun` lưu một hàm đối xứng bằng các hệ số của nó theo các $p_\lambda$, và tính dạng này theo cách đó:

```go file=examples/D6/symfun/inner.go region=inner
s := new(big.Rat)
for k, a := range f.t {
    b, ok := g.t[k]
    if !ok {
        continue
    }
    c := new(big.Rat).Mul(a.coeff, b.coeff)
    c.Mul(c, new(big.Rat).SetInt(Z(a.part)))
    s.Add(s, c)
}
```

::: check chk:hinn-inner-product
1. Tính $\langle h_2, h_2 \rangle$, $\langle h_2, e_2 \rangle$ và $\langle e_2, e_2 \rangle$ bằng các tổng lũy thừa.
2. Chỉ ra rằng $\langle p_n, h_n \rangle = 1$ và $\langle p_n, e_n \rangle = (-1)^{n-1}$ với $n \ge 1$.
3. Cho $u_\lambda = h_\lambda$. Họ $v_\lambda$ nào làm cho @eq:hinn-dual-kernel đúng? Vì sao họ đó là duy nhất?
:::
