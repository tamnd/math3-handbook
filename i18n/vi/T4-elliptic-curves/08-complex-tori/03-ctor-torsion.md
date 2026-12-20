---
title: "Điểm xoắn trên số phức"
source: content/T4-elliptic-curves/08-complex-tori/03-ctor-torsion.md
source_hash: "e67d8769"
translator: agent
reviewed_by: ""
---

Trên xuyến, một điểm có cấp chia hết $n$ là một $z$ với $nz \in \Lambda$. Điều này cho ta $E[n]$ trên $\mathbb{C}$, các nghiệm của các đa thức chia, và một tác động Galois.

## Nhóm E[n]

::: theorem thm:ctor-torsion (Điểm xoắn trên số phức)
Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với dàn $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$, và cho $n \geq 1$. Khi đó $\psi$ ánh xạ $\tfrac1n\Lambda/\Lambda$ lên $E[n]$, và
$$ E[n] \cong \mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z} , $$
với cơ sở $P_1 = \psi(\omega_1/n)$, $P_2 = \psi(\omega_2/n)$.
:::

::: proof
Vì $\psi$ là một đẳng cấu nhóm, $\psi(z) \in E[n]$ đúng khi $z \in \tfrac1n\Lambda$. Điểm $(a\omega_1 + b\omega_2)/n$ nằm trong $\Lambda$ đúng khi $n \mid a$ và $n \mid b$. Vậy $(a, b) \mapsto aP_1 + bP_2$ là một đẳng cấu từ $(\mathbb{Z}/n\mathbb{Z})^2$ lên $E[n]$.
:::

Theo @thm:ctor-j-agree, điều này đúng với mọi đường cong trên $\mathbb{C}$ (@fig:ctor-torsion).

::: figure fig:ctor-torsion {fig=t4-ctor-torsion width=0.9}
Chín điểm $(a\omega_1 + b\omega_2)/3$, $0 \leq a, b \leq 2$, trong hình chữ nhật chu kỳ của $y^2 + y = x^3 - x$. Ba điểm tô đặc $0$, $\omega_1/3$ và $2\omega_1/3$ cho các điểm thực của $E[3]$: $O$ và hai điểm trên nhánh. Sáu điểm rỗng cho các điểm có tọa độ phức.
:::

## Các điểm cấp hai

::: proposition prop:ctor-half-periods (Các điểm cấp hai là các nửa chu kỳ)
Cho $E$ là một đường cong eliptic trên $\mathbb{C}$ với dàn $\mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$. Đặt
$$ e_1 = \wp\big(\tfrac{\omega_1}{2}\big) , \qquad e_2 = \wp\big(\tfrac{\omega_1 + \omega_2}{2}\big) , \qquad e_3 = \wp\big(\tfrac{\omega_2}{2}\big) . $$
Các điểm cấp 2 là ảnh qua $\psi$ của ba nửa chu kỳ. Các $e_i$ là các nghiệm phân biệt của $4X^3 - g_2X - g_3$, và các điểm ấy có $x = e_i - b_2/12$ và $2y + a_1x + a_3 = 0$.
:::

::: proof
Theo @thm:ctor-torsion, $E[2]$ là ảnh qua $\psi$ của $\tfrac12\Lambda/\Lambda$. Tại các nửa chu kỳ, $\wp' = 0$, và các giá trị của $\wp$ là các nghiệm theo @eq:ell-roots. Trong @eq:ctor-to-lattice, $X = \wp(z)$ và $Y = \wp'(z) = 0$.
:::

Đây là các tên gọi của N5. Với một dàn chữ nhật, $e_1 > e_2 > e_3$, ngược với thứ tự trong Chương 2. Với $y^2 + y = x^3 - x$, @eq:ctor-37a cho $X = x$ và đa thức bậc ba $4X^3 - 4X + 1$, với
$$ e_1 \approx 0.837565 , \qquad e_2 \approx 0.269594 , \qquad e_3 \approx -1.107160 . $$
Các điểm cấp 2 là $(e_i, -\tfrac12)$ (@fig:ctor-half-periods). Đa thức bậc ba nhận các giá trị $1, 1, -\tfrac12, \tfrac52, \tfrac1{16}, \tfrac{31}{16}$ tại $\pm 1, \pm\tfrac12, \pm\tfrac14$, nên nó không có nghiệm hữu tỉ, và $E(\mathbb{Q})[2] = \{O\}$.

::: figure fig:ctor-half-periods {fig=t4-ctor-half-periods width=0.95}
Trái: hình chữ nhật chu kỳ của $y^2 + y = x^3 - x$ với các nửa chu kỳ $\omega_1/2$, $(\omega_1 + \omega_2)/2$ và $\omega_2/2$, ghi các giá trị $e_1$, $e_2$, $e_3$ của $\wp$ tại đó. Phải: đồ thị của $4X^3 - 4X + 1$ với các nghiệm $e_3 < e_2 < e_1$, tô cùng màu tương ứng.
:::

## Các đa thức chia trên xuyến

Cho $E$ là $y^2 = x^3 + ax + b$ trên $\mathbb{C}$, sao cho $X = x$, $Y = 2y$, $g_2 = -4a$ và $g_3 = -4b$. Hàm $\wp - \wp(w)$ có cấp 2, nên theo @thm:ell-zeros-poles các không điểm duy nhất của nó là $\pm w$. Do đó $\wp(z) = \wp(w)$ đúng khi $z \equiv \pm w$.

::: proposition prop:ctor-division-product (Các đa thức chia dưới dạng tích)
Cho $E$ là $y^2 = x^3 + ax + b$ trên $\mathbb{C}$, và $n \geq 2$. Cho $S_n$ là một hệ đại diện, sai khác dấu, của các lớp của $\tfrac1n\Lambda/\Lambda$ nằm ngoài $\tfrac12\Lambda/\Lambda$. Với $n$ lẻ, $\#S_n = (n^2 - 1)/2$ và $\psi_n = n\prod_{z \in S_n}(x - \wp(z))$. Với $n$ chẵn, $\#S_n = (n^2 - 4)/2$ và $\psi_n = y\,g_n$ với $g_n = n\prod_{z \in S_n}(x - \wp(z))$. Các nhân tử đôi một phân biệt.
:::

::: proof
Một lớp với $z \equiv -z$ nằm trong $\tfrac12\Lambda$. Với $n$ lẻ, chỉ có $0$ là một lớp như vậy, và với $n$ chẵn có bốn lớp. Vậy các lớp còn lại tạo thành $(n^2 - 1)/2$ hoặc $(n^2 - 4)/2$ cặp $\{z, -z\}$, và các $\wp(z)$ với $z \in S_n$ đôi một phân biệt. Với $z \in S_n$, điểm $P = \psi(z) \neq O$ có $\psi_n(P) = 0$ theo phần 2 của @prop:tors-division-recursion, mà Chương 3 chỉ chứng minh cho $n \leq 3$ và trích dẫn cho $n$ lớn hơn. Với $n$ chẵn, $y(P) = \tfrac12\wp'(z) \neq 0$ theo @prop:ell-distinct-roots, nên $g_n(\wp(z)) = 0$. Theo phần 1 của @prop:tors-division-recursion, $\psi_n$ hoặc $g_n$ có bậc $\#S_n$ và hệ số cao nhất $n$, điều này buộc nó phải bằng tích trên.
:::

Lấy $y^2 = x^3 - x$, với $\psi_3 = 3x^4 - 6x^2 - 1$ từ Chương 3. Dàn của nó là $\varpi(\mathbb{Z} + \mathbb{Z}i)$ với $\varpi = \pi/M(\sqrt2, 1) \approx 2.622058$ (@sec:ell-integrals). Lấy $S_3 = \{\varpi/3, i\varpi/3, \varpi(1 + i)/3, \varpi(1 - i)/3\}$. Theo @eq:ell-scaling, $\wp(iz) = -\wp(z)$, và
$$ \wp(\varpi/3) = \sqrt{1 + 2/\sqrt3} \approx 1.467890 , \qquad \wp(\varpi(1 \pm i)/3) = \mp i\sqrt{2/\sqrt3 - 1} \approx \mp 0.393320\,i , $$
vì $x^2 = 1 \pm 2/\sqrt3$ là nghiệm của $3x^4 - 6x^2 - 1 = 0$. Nghiệm thực $-\wp(\varpi/3)$ có $x^3 - x < 0$, nên chỉ $\wp(\varpi/3)$ cho hai điểm thực cấp 3 của Chương 3.

## Tác động Galois

Với $E$ trên $K \subseteq \mathbb{C}$, cho $K(E[n])$ là trường sinh trên $K$ bởi tọa độ của các điểm thuộc $E[n]$.

::: proposition prop:ctor-galois-torsion (Tác động Galois trên các điểm xoắn)
Cho $E$ là một đường cong eliptic trên một trường $K \subseteq \mathbb{C}$, và $n \geq 2$. Khi đó $K(E[n])/K$ là hữu hạn và Galois. Mỗi $\sigma$ trong nhóm Galois của nó tác động trên $E[n]$ bởi $\sigma(x, y) = (\sigma(x), \sigma(y))$ như một tự đẳng cấu nhóm. Với một cơ sở $P_1, P_2$, ma trận
$$ \rho_n(\sigma) = \begin{pmatrix} a & b \\ c & d \end{pmatrix} , \qquad \sigma(P_1) = aP_1 + cP_2 , \quad \sigma(P_2) = bP_1 + dP_2 , $$
định nghĩa một đồng cấu đơn ánh $\rho_n \colon \operatorname{Gal}(K(E[n])/K) \to \mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$.
:::

::: proof
Phép đổi sang một dạng ngắn $y^2 = f(x)$ là tuyến tính trên $K$, nên ta có thể dùng dạng ấy. Đặt $F = \psi_n$ với $n$ lẻ và $F = fg_n$ với $n$ chẵn. Theo @prop:ctor-division-product, các nghiệm của nó là các tọa độ $x$ của $E[n] \setminus \{O\}$. Với $n \geq 4$, điều này dựa vào phần được trích dẫn của @prop:tors-division-recursion. Đặt $G(T) = F(T)\prod_{F(x_0) = 0}(T^2 - f(x_0))$. Tích này đối xứng theo các nghiệm của $F$, nên $G \in K[T]$ theo @cor:splf-symmetric-roots. Các nghiệm của nó là các tọa độ của $E[n]$, nên $K(E[n])$ là một trường phân rã trên $K$, và nó là Galois theo @thm:ftgt-galois-equiv, vì $K$ có đặc số 0.

Mỗi $\sigma$ cố định $a$ và $b$, và các công thức của @prop:glaw-formulas có hệ số trong $K$. Vậy $\sigma(P + Q) = \sigma(P) + \sigma(Q)$, và $\sigma$ ánh xạ $E[n]$ vào chính nó với nghịch đảo $\sigma^{-1}$. Khi đó $\rho_n(\sigma\tau) = \rho_n(\sigma)\rho_n(\tau)$. Nếu $\rho_n(\sigma) = 1$ thì $\sigma$ cố định các phần tử sinh của $K(E[n])$, nên $\sigma = 1$.
:::

Vậy $[K(E[n]) : K]$ chia hết $\#\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$, số này bằng $(p^2 - 1)(p^2 - p)$ khi $n = p$ là số nguyên tố. Với $n = 2$, số này là $6$, và $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z}) \cong S_3$ hoán vị ba điểm cấp 2. Ba đường cong trên $\mathbb{Q}$ cho thấy các khả năng.

- Với $y^2 = x^3 - x$, các nghiệm $0, \pm1$ là hữu tỉ, và $\rho_2$ tầm thường.
- Với $y^2 = x^3 - 2$, $\mathbb{Q}(E[2]) = \mathbb{Q}(\sqrt[3]2, e^{2\pi i/3})$ có bậc 6 (@prop:ftgt-s3), nên $\rho_2$ là toàn ánh.
- Với $y^2 + y = x^3 - x$, $\mathbb{Q}(E[2])$ là trường phân rã của $4x^3 - 4x + 1$, một đa thức bất khả quy. Biệt thức của $x^3 - x + \tfrac14$ là $-4(-1)^3 - 27 \cdot \tfrac1{16} = \tfrac{37}{16}$, không phải là một số chính phương. Theo @thm:cgal-cubic, nhóm là $S_3$, và $\rho_2$ là toàn ánh.

::: check chk:ctor-torsion
1. Một đường cong eliptic trên $\mathbb{C}$ có bao nhiêu điểm có cấp đúng bằng 5?
2. Một đường cong trên $\mathbb{Q}$ có một điểm hữu tỉ cấp 2. Vì sao ảnh của $\rho_2$ không thể là toàn bộ $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$?
3. Với $y^2 + y = x^3 - x$, trường $\mathbb{Q}(E[2])$ nằm trong $\mathbb{R}$. Hạn chế lên trường ấy, $\rho_2$ của phép liên hợp phức là gì?
:::
