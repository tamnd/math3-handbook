---
title: Trường cố định
source: content/A5-galois-theory/06-galois-fundamental-theorem/02-ftgt-fixed.md
source_hash: "18d8e52c"
translator: agent
reviewed_by: ""
---

Nhóm Galois đi từ trường tới nhóm: một trường $E$ nằm giữa $K$ và $L$ cho nhóm $\operatorname{Gal}(L/E)$ gồm các tự đẳng cấu giữ cố định nó. Mục này dựng ánh xạ theo chiều ngược lại, từ một nhóm tự đẳng cấu tới trường gồm các phần tử mà nó giữ cố định, và đo kích thước của trường đó.

## Trường các phần tử cố định

::: definition def:ftgt-fixed-field (Trường cố định)
Cho $L$ là một trường và $H$ là một tập các tự đẳng cấu của $L$. **Trường cố định** của $H$ là
$$ L^H = \{ a \in L : h(a) = a \text{ với mọi } h \in H \} . $$
:::

::: lean def:ftgt-fixed-field
:::

$L^H$ là một trường con của $L$. Nó chứa 0 và 1, và nếu $h(a) = a$ và $h(b) = b$ thì $h(a - b) = a - b$, $h(ab) = ab$ và $h(a^{-1}) = a^{-1}$ với $a \neq 0$. Nếu $H \subseteq \operatorname{Gal}(L/K)$ thì $K \subseteq L^H$, nên $L^H$ là một trường trung gian của $L/K$. Trường cố định của một tập là trường cố định của nhóm con sinh bởi tập đó, nên ta có thể lấy $H$ là một nhóm con.

Giữ cố định các phần tử cũng là ý tưởng về các điểm bất động của một tác động nhóm (A3, @def:act-fixed-points). Nhóm $H$ tác động lên tập $L$, và $L^H$ là tập các điểm được mọi phần tử của $H$ giữ cố định. Điều mới là tập các điểm bất động là một trường.

Bây giờ ta có hai ánh xạ giữa các nhóm con $H$ của $G = \operatorname{Gal}(L/K)$ và các trường trung gian $E$ của $L/K$:
$$ H \longmapsto L^H, \qquad E \longmapsto \operatorname{Gal}(L/E) . $$
Cả hai đảo ngược quan hệ bao hàm: một nhóm lớn hơn giữ cố định ít phần tử hơn, và một trường lớn hơn được ít tự đẳng cấu giữ cố định hơn. Đi rồi quay lại cho
$$ H \subseteq \operatorname{Gal}(L/L^H), \qquad E \subseteq L^{\operatorname{Gal}(L/E)} , $$
vì mọi $h \in H$ giữ cố định $L^H$, và mọi phần tử của $E$ được $\operatorname{Gal}(L/E)$ giữ cố định. Định lý cơ bản nói rằng cả hai bao hàm là đẳng thức khi $L/K$ là Galois. Bao hàm thứ nhất là định lý Artin dưới đây. Bao hàm thứ hai cần mở rộng là chuẩn tắc và tách được, và @sec:ftgt-galois chứng minh nó.

## Hai ví dụ đầu tiên

::: example ex:ftgt-fixed-sqrt (Các trường cố định trong Q(√2, √3))
Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ với $\sigma \colon \sqrt 2 \mapsto -\sqrt 2$ và $\tau \colon \sqrt 3 \mapsto -\sqrt 3$, như trong @ex:ftgt-four-groups. Mọi phần tử của $L$ có dạng $a = c_0 + c_1\sqrt 2 + c_2\sqrt 3 + c_3\sqrt 6$ với $c_i \in \mathbb{Q}$, và
$$ \sigma(a) = c_0 - c_1\sqrt 2 + c_2\sqrt 3 - c_3\sqrt 6 . $$
Vậy $\sigma(a) = a$ đúng khi $c_1 = c_3 = 0$, và $L^{\langle\sigma\rangle} = \mathbb{Q}(\sqrt 3)$. Tương tự, $L^{\langle\tau\rangle} = \mathbb{Q}(\sqrt 2)$ và $L^{\langle\sigma\tau\rangle} = \mathbb{Q}(\sqrt 6)$. Toàn bộ nhóm chỉ giữ cố định $c_0$, nên $L^{V_4} = \mathbb{Q}$.
:::

Với một trường lớn hơn, các tọa độ khó viết hơn. Một phần tử được một nhóm con giữ cố định có thể được dựng mà không cần chúng, bằng cách cộng một quỹ đạo lại.

::: example ex:ftgt-period (Một tổng trên một quỹ đạo trong Q(ζ₇))
Cho $\zeta = e^{2\pi i/7}$ và $H = \langle\sigma_2\rangle$, trong đó $\sigma_2(\zeta) = \zeta^2$ như trong @ex:ftgt-zeta7. Các lũy thừa của 2 modulo 7 là $2, 4, 1$, nên $H = \{1, \sigma_2, \sigma_4\}$ có cấp 3. Nó di chuyển $\zeta \mapsto \zeta^2 \mapsto \zeta^4 \mapsto \zeta$ (@fig:ftgt-fixed-field). Tổng
$$ \eta = \zeta + \zeta^2 + \zeta^4 $$
được $\sigma_2$ giữ cố định, vì $\sigma_2$ hoán vị ba số hạng của nó. Vậy $\eta \in L^H$. Ba nghiệm còn lại cho $\eta' = \zeta^3 + \zeta^5 + \zeta^6$. Khi đó $\eta + \eta' = -1$, tổng của cả sáu căn không tầm thường. Nhân ra, $\eta\eta' = 3 + (\zeta + \dots + \zeta^6) = 2$, nên $\eta$ và $\eta'$ là các nghiệm của $x^2 + x + 2$, và
$$ \eta = \frac{-1 + \sqrt{-7}}{2} . $$
Vậy $\mathbb{Q}(\sqrt{-7}) \subseteq L^H$. Gauss gọi các tổng như $\eta$ là các chu kỳ.
:::

::: figure fig:ftgt-fixed-field {fig=a5-ftgt-fixed-field width=0.55}
Các căn bậc bảy của đơn vị trên đường tròn đơn vị. Tự đẳng cấu $\sigma_2 \colon \zeta \mapsto \zeta^2$ di chuyển $\zeta \to \zeta^2 \to \zeta^4 \to \zeta$ (các mũi tên). Tổng $\eta$ của quỹ đạo này được $\sigma_2$ giữ cố định. Nó là điểm $(-1 + i\sqrt 7)/2$, và tổng $\eta'$ của ba căn còn lại là liên hợp phức của nó.
:::

$L^H$ có lớn hơn $\mathbb{Q}(\sqrt{-7})$ không? Bậc của nó trên $\mathbb{Q}$ chưa được biết. Định lý Artin cho bậc đó: $[L : L^H] = \lvert H\rvert = 3$, nên $[L^H : \mathbb{Q}] = 2$, và $L^H = \mathbb{Q}(\sqrt{-7})$.

## Định lý Dedekind

Chứng minh định lý Artin dùng đại số tuyến tính trên $L$, và nó bắt đầu từ một khẳng định về các ánh xạ từ một nhóm vào một trường.

::: definition def:ftgt-character (Đặc trưng)
Cho $G$ là một nhóm và $L$ là một trường. Một **đặc trưng của một nhóm** $G$ vào $L$ là một đồng cấu nhóm $\chi \colon G \to L^\times$ vào nhóm nhân của $L$.
:::

::: lean def:ftgt-character
:::

Mọi đồng cấu trường $\sigma \colon L \to M$ thu hẹp thành một đặc trưng $L^\times \to M^\times$, vì $\sigma(ab) = \sigma(a)\sigma(b)$ và $\sigma(a) \neq 0$ với $a \neq 0$. Các đặc trưng có giá trị trong $L$ có thể được cộng với nhau và nhân với các phần tử của $L$, như các hàm $G \to L$. Một hệ thức giữa các đặc trưng là một phương trình $c_1\chi_1 + \dots + c_n\chi_n = 0$ với $c_i \in L$, nghĩa là $\sum c_i\chi_i(g) = 0$ với mọi $g \in G$. Định lý tiếp theo, **tính độc lập của các đặc trưng**, nói rằng không có hệ thức nào ngoài hệ thức tầm thường.

::: theorem thm:ftgt-dedekind (Định lý Dedekind về tính độc lập của các đặc trưng)
Cho $\chi_1, \dots, \chi_n$ là các đặc trưng phân biệt của một nhóm $G$ vào một trường $L$. Nếu $c_1, \dots, c_n \in L$ và
$$ c_1\chi_1(g) + \dots + c_n\chi_n(g) = 0 \quad \text{với mọi } g \in G , $$
thì $c_1 = \dots = c_n = 0$.
:::

::: proof
Giả sử không phải vậy, và chọn một hệ thức có ít hệ số khác không nhất. Bỏ các đặc trưng có hệ số bằng 0 và đánh số lại, sao cho $c_1, \dots, c_m$ đều khác không. Khi đó $m \geq 2$, vì $c_1\chi_1(g) = 0$ buộc $c_1 = 0$, do $\chi_1(g) \neq 0$.

Vì $\chi_1 \neq \chi_m$, có $h \in G$ với $\chi_1(h) \neq \chi_m(h)$. Áp dụng hệ thức cho $hg$, và dùng $\chi_i(hg) = \chi_i(h)\chi_i(g)$:
$$ \sum_{i=1}^m c_i\chi_i(h)\chi_i(g) = 0 \quad \text{với mọi } g . $$
Nhân hệ thức ban đầu với $\chi_m(h)$ và trừ đi:
$$ \sum_{i=1}^{m-1} c_i\bigl(\chi_i(h) - \chi_m(h)\bigr)\chi_i(g) = 0 \quad \text{với mọi } g . $$
Số hạng với $i = m$ đã biến mất, và hệ số của $\chi_1$ là $c_1(\chi_1(h) - \chi_m(h)) \neq 0$. Đây là một hệ thức không tầm thường với ít hơn $m$ hệ số khác không, mâu thuẫn.
:::

::: lean thm:ftgt-dedekind
:::

Với các tự đẳng cấu, định lý nói điều sau. Nếu $\sigma_1, \dots, \sigma_n$ là các tự đẳng cấu phân biệt của $L$ và $\sum c_i\sigma_i(a) = 0$ với mọi $a \in L$ thì mọi $c_i$ bằng 0. Áp dụng định lý với $G = L^\times$. Trường hợp $a = 0$ không thêm gì.

::: example ex:ftgt-dedekind-matrix (Bốn tự đẳng cấu trên một cơ sở)
Với $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, viết bốn tự đẳng cấu $1, \sigma, \tau, \sigma\tau$ đối với cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$. Ma trận các giá trị $\chi(w)$ có các hàng
$$ (1, \sqrt 2, \sqrt 3, \sqrt 6), \quad (1, -\sqrt 2, \sqrt 3, -\sqrt 6), \quad (1, \sqrt 2, -\sqrt 3, -\sqrt 6), \quad (1, -\sqrt 2, -\sqrt 3, \sqrt 6) . $$
Đưa các thừa số $\sqrt 2$, $\sqrt 3$ và $\sqrt 6$ ra khỏi ba cột cuối. Phần còn lại là một ma trận dấu có bốn hàng trực giao, mỗi hàng có độ dài 2, và định thức của nó là 16. Vậy định thức của ma trận các giá trị là $16\sqrt 2\sqrt 3\sqrt 6 = 96 \neq 0$. Một hệ thức $\sum c_i\sigma_i = 0$ với $c \neq 0$ sẽ làm các hàng phụ thuộc. Vậy ở đây định lý Dedekind là khẳng định rằng một ma trận khả nghịch.
:::

## Định lý Artin

::: theorem thm:ftgt-artin (Định lý Artin)
Cho $H$ là một nhóm hữu hạn các tự đẳng cấu của một trường $L$, và $F = L^H$. Khi đó

1. $[L : F] = \lvert H\rvert$;
2. $\operatorname{Gal}(L/F) = H$.
:::

::: proof
Cho $H = \{\sigma_1, \dots, \sigma_n\}$ với $\sigma_1 = 1$.

Trước hết, $[L : F] \geq n$. Giả sử $L$ có một cơ sở $w_1, \dots, w_m$ trên $F$ với $m < n$. $m$ phương trình tuyến tính
$$ \sum_{i=1}^n \sigma_i(w_j)\,x_i = 0, \qquad j = 1, \dots, m , $$
với $n$ ẩn $x_i$ có một nghiệm $x \in L^n$ với $x \neq 0$. Mỗi $a \in L$ có dạng $a = \sum_j b_jw_j$ với $b_j \in F$, và $\sigma_i(b_j) = b_j$. Vậy
$$ \sum_i x_i\sigma_i(a) = \sum_j b_j \sum_i x_i\sigma_i(w_j) = 0 $$
với mọi $a \in L$. Đây là một hệ thức không tầm thường giữa các $\sigma_i$, điều mà @thm:ftgt-dedekind loại trừ.

Tiếp theo, $[L : F] \leq n$. Cho $w_1, \dots, w_{n+1} \in L$; ta chỉ ra rằng chúng phụ thuộc tuyến tính trên $F$. $n$ phương trình
$$ \sum_{j=1}^{n+1} \sigma_i(w_j)\,x_j = 0, \qquad i = 1, \dots, n , $$
với $n + 1$ ẩn có một nghiệm $x \neq 0$ trong $L^{n+1}$ (@fig:ftgt-artin). Chọn một nghiệm có ít thành phần khác không nhất. Đánh số lại sao cho $x_1 \neq 0$, và chia cho $x_1$, sao cho $x_1 = 1$.

Cho $\tau \in H$. Áp dụng $\tau$ cho phương trình của hàng $i$ ta được $\sum_j \tau\sigma_i(w_j)\tau(x_j) = 0$. Khi $i$ chạy qua $1, \dots, n$, các tích $\tau\sigma_i$ chạy qua toàn bộ $H$, mỗi phần tử một lần. Vậy $\tau(x) = (\tau(x_1), \dots, \tau(x_{n+1}))$ cũng là một nghiệm, và $x - \tau(x)$ cũng vậy. Thành phần đầu tiên của nó là $1 - \tau(1) = 0$, và nó bằng 0 ở mọi chỗ $x$ bằng 0. Vậy nó có ít thành phần khác không hơn $x$, và theo cách chọn $x$, nó bằng 0. Vậy $\tau(x_j) = x_j$ với mọi $j$ và mọi $\tau \in H$, tức là $x_j \in F$.

Bây giờ xét hàng với $\sigma_1 = 1$: $\sum_j w_jx_j = 0$, với $x_j \in F$ và $x_1 = 1$. Vậy $w_1, \dots, w_{n+1}$ phụ thuộc trên $F$. Do đó $[L : F] \le n$, và phần 1 được chứng minh.

Với phần 2, mọi phần tử của $H$ giữ cố định $F$, nên $H \subseteq \operatorname{Gal}(L/F)$. Theo @prop:sepn-aut-equality, $\lvert\operatorname{Gal}(L/F)\rvert \le [L : F] = n = \lvert H\rvert$. Vậy hai nhóm bằng nhau.
:::

::: lean thm:ftgt-artin
:::

::: figure fig:ftgt-artin {fig=a5-ftgt-artin width=0.8}
Hệ tuyến tính trong nửa sau của chứng minh, với $n = 3$. Hàng $i$ chứa các giá trị $\sigma_i(w_1), \dots, \sigma_i(w_4)$. Ba phương trình với bốn ẩn luôn có một nghiệm $x \neq 0$, và nghiệm ngắn nhất như vậy hóa ra có các thành phần nằm trong trường cố định.
:::

Định lý không cần trường cơ sở: mọi nhóm hữu hạn các tự đẳng cấu của mọi trường đều được. Trường cơ sở đi ra từ nhóm dưới dạng $L^H$. Đây là chiều ngược của Chương 2, nơi ta bắt đầu từ $K$ và $f$ rồi tìm ra nhóm.

::: example ex:ftgt-fixed-kappa (Trường cố định của một phép chuyển vị)
Trong $L = \mathbb{Q}(\theta, \omega)$ với $\theta = \sqrt[3]{2}$, phép liên hợp phức $\kappa$ giữ cố định $\theta$, nên $\mathbb{Q}(\theta) \subseteq L^{\langle\kappa\rangle}$. Theo @thm:ftgt-artin, $[L : L^{\langle\kappa\rangle}] = 2$, nên $[L^{\langle\kappa\rangle} : \mathbb{Q}] = 3 = [\mathbb{Q}(\theta) : \mathbb{Q}]$. Do đó $L^{\langle\kappa\rangle} = \mathbb{Q}(\theta)$. Cùng phép đếm đó hoàn tất @ex:ftgt-period: $L^{\langle\sigma_2\rangle} = \mathbb{Q}(\sqrt{-7})$.
:::

Khuôn mẫu của ví dụ là khuôn mẫu nên dùng. Tìm một số phần tử được $H$ giữ cố định, tính bậc của trường sinh bởi chúng, và so sánh với $[L : K]/\lvert H\rvert$. Nếu các bậc bằng nhau thì trường cố định đã được tìm ra.

::: check chk:ftgt-fixed
1. Tìm trường cố định của $\sigma\tau$ trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$ trực tiếp từ các tọa độ, như trong @ex:ftgt-fixed-sqrt.
2. Cho $H = \{1, \sigma_6\}$ trong $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ với $\zeta = e^{2\pi i/7}$. $\zeta + \sigma_6(\zeta)$ là số thực nào? $[L^H : \mathbb{Q}]$ bằng bao nhiêu?
3. Cho $\chi_1, \chi_2 \colon \mathbb{Z} \to \mathbb{C}^\times$ là $\chi_1(k) = 2^k$ và $\chi_2(k) = 3^k$. Chỉ ra trực tiếp rằng $c_12^k + c_23^k = 0$ với mọi $k$ buộc $c_1 = c_2 = 0$.
:::
