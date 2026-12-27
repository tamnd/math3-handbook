---
title: "Bài tập"
source: content/N15-several-complex-variables/11-bergman-kernel/exercises.md
source_hash: "f09bc747"
translator: agent
reviewed_by: ""
---

::: exercise exr:berg-radius {level=1}
Tìm nhân Bergman của đĩa $\{ z \in \mathbb{C} : \lvert z - a \rvert < R \}$.
:::

::: exercise exr:berg-center {level=1}
Cho $a_1, \ldots, a_n > 0$ và $\Omega = \{ z \in \mathbb{C}^n : \sum_j \lvert z_j \rvert^2 / a_j^2 < 1 \}$. Tìm $K_\Omega(0, 0)$, và so sánh số này với thể tích của $\Omega$.
:::

::: exercise exr:berg-product {level=2}
Cho $\Omega_1 \subseteq \mathbb{C}^n$ và $\Omega_2 \subseteq \mathbb{C}^m$ là các tập mở khác rỗng. Chỉ ra rằng $K_{\Omega_1 \times \Omega_2}$ là tích của $K_{\Omega_1}$ và $K_{\Omega_2}$.
:::

::: exercise exr:berg-entire {level=1}
1. Chỉ ra rằng $A^2(\mathbb{C}^n) = \{0\}$.
2. Tìm nhân $K_\varphi$ trên $\mathbb{C}^n$ đối với trọng $\varphi = \lvert z \rvert^2$.
:::

::: exercise exr:berg-punctured {level=2}
Chỉ ra rằng mỗi $f \in A^2(\Delta \setminus \{0\})$ thác triển được thành một hàm trong $A^2(\Delta)$. Nhân Bergman của $\Delta \setminus \{0\}$ là gì?
:::

::: exercise exr:berg-triangle {level=2}
Cho $T = \{ \lvert z \rvert < \lvert w \rvert < 1 \}$. Tìm tất cả các $(a, b) \in \mathbb{Z}^2$ với $z^a w^b \in A^2(T)$ và chuẩn của các hàm này. Tính lại nhân @eq:berg-triangle từ chuỗi của nhân đó.
:::

::: exercise exr:berg-increasing {level=2}
Cho $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ là các tập mở khác rỗng trong $\mathbb{C}^n$ có hợp là $\Omega$, và cho $w \in \Omega_1$. Chỉ ra rằng $K_{\Omega_\nu}(w, w) \to K_\Omega(w, w)$, và $K_{\Omega_\nu}(\cdot, w) \to K_\Omega(\cdot, w)$ đều địa phương trên $\Omega$.
:::

::: exercise exr:berg-bidisc {level=2}
Với $r, s \in [0, 1)$, tìm khoảng cách từ $(0, 0)$ đến $(r, s)$ trong mêtric Bergman của song đĩa.
:::

::: exercise exr:berg-isometry {level=2}
Cho $F \colon B_n \to B_n$ là một ánh xạ chỉnh hình với $F(0) = 0$. Giả sử $\lvert F'(0) v \rvert_0 = \lvert v \rvert_0$ với mọi $v$, trong mêtric Bergman của hình cầu. Chỉ ra rằng $F$ là một ánh xạ unita.
:::

::: exercise exr:berg-annulus-projection {level=2}
Tìm phép chiếu Bergman của $\bar z$ trên hình vành khăn $\{ r < \lvert z \rvert < 1 \}$, và nghiệm có chuẩn nhỏ nhất của $\bar\partial u = d\bar z$.
:::

::: exercise exr:berg-one-variable {level=2}
Cho $f$ là một hàm CR trên $\operatorname{Im} w = \lvert z \rvert^2$, trong các tọa độ $z$ và $u = \operatorname{Re} w$. Bạn nói được gì về $f$ nếu hàm này chỉ phụ thuộc vào $z$, và nếu hàm này chỉ phụ thuộc vào $u$?
:::

::: exercise exr:berg-flat-piece {level=2}
Cho $M = \{ \operatorname{Im} w = 0 \} \subset \mathbb{C}^2$, và cho $h \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^\infty$. Chỉ ra rằng $f(z, w) = h(\operatorname{Re} w)$ là một hàm CR trên $M$. Giả sử ở gần $0$, hàm $f$ thác triển được thành một hàm liên tục trên $\{ \operatorname{Im} w \ge 0 \}$ và chỉnh hình khi $\operatorname{Im} w > 0$. Chỉ ra rằng $h$ giải tích thực ở gần $0$.
:::

::: exercise exr:berg-moments {level=2}
Cho $S$ là mặt cầu đơn vị trong $\mathbb{C}^2$ với độ đo diện tích $\sigma$ của mặt cầu này, và cho $f$ là một hàm CR thuộc lớp $C^\infty$ trên $S$.

1. Chỉ ra rằng $\int_S f \, z^a w^b \, d\sigma = 0$ với mọi số nguyên $a, b \ge 0$ thỏa mãn $(a, b) \ne (0, 0)$.
2. Chỉ ra rằng điều kiện này không phải là điều kiện đủ: tìm một hàm thuộc lớp $C^\infty$ trên $S$ thỏa mãn điều kiện của phần 1 mà không phải là hàm CR.
:::

::: exercise exr:berg-compute {level=2 compute=true}
Cho $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$, và cho $p = (\frac{\sqrt3}{2}, \frac{1}{\sqrt2}) \in \partial E$.

1. Tìm pháp tuyến ngoài và trị riêng $\lambda$ của @thm:berg-boundary tại $p$, và tìm giới hạn.
2. Viết một chương trình tính nhân của một miền Reinhardt từ chuẩn của các đơn thức. Tính $d^3 K_E(p - d\nu, p - d\nu)$ với $d = 0.1$ và $d = 0.01$, và so sánh kết quả với @eq:berg-ellipsoid và với giới hạn.
:::

::: exercise exr:berg-annulus-zeros {level=3}
Cho $0 < r \le \frac{1}{10}$ và $A = \{ r < \lvert z \rvert < 1 \}$. Gọi $g(t)$ là vế phải của @eq:berg-annulus.

1. Chỉ ra rằng $g(-r) > 0$. Bạn hãy dùng bất đẳng thức $r \log \frac1r < \frac14 (1 - r^2)$.
2. Chỉ ra rằng giới hạn của $g(-x)$ khi $x \to 1$ là số âm.
3. Suy ra rằng $K_A(z, -z) = 0$ với một $z \in A$ nào đó. Chỉ ra rằng $A$ không song chỉnh hình với bất kỳ miền nào có nhân khác 0 tại mọi điểm.
:::

::: exercise exr:berg-proper {level=3}
Cho $F \colon \Omega \to \Omega'$ là một ánh xạ chỉnh hình giữa các tập mở khác rỗng của $\mathbb{C}^n$. Giả sử mỗi điểm của $\Omega'$ có không quá $m$ nghịch ảnh $z$ với $\det F'(z) \ne 0$.

1. Chỉ ra rằng $\lvert \det F'(z) \rvert^2 \, K_{\Omega'}(F(z), F(z)) \le m \, K_\Omega(z, z)$ với mọi $z \in \Omega$.
2. Cho $F(z, w) = (z, w^2)$ từ ellipsoid $E = \{ \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ đến $B_2$. Chỉ ra rằng phần lẻ theo $w$ của $K_E$ là
$$ \frac12 \bigl( K_E((z, w), (z', w')) - K_E((z, w), (z', -w')) \bigr) = 2 w \overline{w'} \, K_{B_2}\bigl( F(z, w), F(z', w') \bigr) , $$
và kiểm tra điều này bằng @eq:berg-ellipsoid.
:::

::: exercise exr:berg-wong {level=4 source=sukhov2019}
*Định lý Wong và Rosay.* Cho $\Omega \subset \mathbb{C}^n$ là một miền giả lồi mạnh liên thông. Giả sử tồn tại $a \in \Omega$ và các tự đẳng cấu $F_\nu$ của $\Omega$ sao cho $F_\nu(a)$ dần tới một điểm $p \in \partial\Omega$. Chỉ ra rằng $\Omega$ song chỉnh hình với $B_n$, theo các bước sau.

1. Cho $\Psi \colon B_n \to B_n$ là một ánh xạ chỉnh hình với $\Psi(0) = 0$. Chỉ ra rằng $\lvert \det \Psi'(0) \rvert \le 1$, và đẳng thức chỉ xảy ra khi $\Psi$ là ánh xạ unita.
2. Cho $D$ là một miền, và cho $G \colon D \to \mathbb{C}^n$ là một ánh xạ chỉnh hình với $G(D) \subseteq \overline\Omega$. Chỉ ra rằng $G(D) \subseteq \Omega$ hoặc $G$ là ánh xạ hằng. Suy ra rằng $F_\nu \to p$ đều địa phương.
3. Trong chứng minh của @thm:berg-boundary, các số $\varepsilon$, $M$, $C$ và kích thước của $U$ và $V$ có thể được chọn chung cho mọi điểm biên $q$ ở gần $p$. Hãy giải thích điều này. Với $q$ là điểm biên gần $F_\nu(a)$ nhất, dùng miền mẫu trong và miền mẫu ngoài để xây dựng $g_\nu \colon B_n \to \Omega$ với $g_\nu(0) = a$, và các ánh xạ $H_\nu$ từ các tập con lớn của $\Omega$ vào $B_n$ với $H_\nu(a) = 0$. Chọn các ánh xạ này sao cho $\lvert \det (H_\nu \circ g_\nu)'(0) \rvert \to 1$ nếu $\varepsilon \to 0$ đủ chậm.
4. Chuyển qua các giới hạn $g$ và $H$, và chỉ ra rằng $H$ song chỉnh hình từ $\Omega$ lên $B_n$.
:::

::: exercise exr:berg-lean {level=2 lean=true}
Cho $H$ là một không gian Hilbert phức với một cơ sở trực chuẩn hữu hạn $(b_i)$, và cho $\mathrm{ev}$ là một ánh xạ tuyến tính từ $H$ đến không gian các hàm $X \to \mathbb{C}$. Đặt $k_w = \sum_i \overline{\mathrm{ev}(b_i)(w)} \, b_i$. Chứng minh trong Lean:

1. $\langle k_w, f \rangle = \mathrm{ev}(f)(w)$ với mọi $f \in H$;
2. $\mathrm{ev}(k_w)(z) = \sum_i \mathrm{ev}(b_i)(z) \, \overline{\mathrm{ev}(b_i)(w)}$;
3. vectơ duy nhất có tính chất trong phần 1 là $k_w$.
:::

## Cùng trao đổi

- Nhân Bergman được định nghĩa bằng các tích phân trên toàn bộ miền. Vì sao độ tăng của nhân tại một điểm biên chỉ phụ thuộc vào biên ở gần điểm này? Công cụ nào làm được điều đó?
- Một người bạn nói: “Một hàm CR sống trên một tập có số chiều thực lẻ. Vậy hàm này không liên quan gì đến các hàm chỉnh hình.” Những định lý nào của chương này trả lời câu nói đó, và chúng cần những giả thiết gì?
- Phương trình Lewy có các hệ số là đa thức mà vẫn không có nghiệm đối với một số vế phải trơn. Bạn sẽ nói gì với một nhà vật lý tin rằng mỗi phương trình tuyến tính đều có nghiệm địa phương?
