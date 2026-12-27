---
title: "Các dạng kiểu (p, q)"
source: content/N15-several-complex-variables/01-holomorphic-functions/07-hsev-forms.md
source_hash: "116cdafd"
translator: agent
reviewed_by: ""
---

Các phương trình $\bar\partial_j f = 0$ thuộc về cùng một hệ. Các dạng vi phân gộp chúng thành một phương trình. Ta cho phép các dạng có hệ số phức: $\omega = \omega_1 + i \omega_2$ với các dạng thực $\omega_1, \omega_2$ như trong N2. Tích ngoài, $d$ và kéo lùi được mở rộng sao cho chúng tuyến tính trên $\mathbb{C}$, và các quy tắc @prop:df-wedge-rules, @prop:df-d-product, @thm:d-squared-zero và @thm:pullback-commutes-d vẫn đúng.

## Các kiểu

Đặt $dz_j = dx_j + i \, dy_j$ và $d\bar z_j = dx_j - i \, dy_j$. Với $J = \{ j_1 < \cdots < j_p \}$ và $K = \{ k_1 < \cdots < k_q \}$ trong $\{1, \ldots, n\}$, đặt $dz_J = dz_{j_1} \wedge \cdots \wedge dz_{j_p}$ và $d\bar z_K = d\bar z_{k_1} \wedge \cdots \wedge d\bar z_{k_q}$. Vì $dx_j = \frac12 (dz_j + d\bar z_j)$ và $dy_j = \frac{1}{2i} (dz_j - d\bar z_j)$, các tích có $p + q = k$ sinh ra mọi $k$-dạng. Có $\sum_p \binom np \binom n{k-p} = \binom{2n}{k}$ tích như vậy. Số này là số chiều của không gian các $k$-dạng tại một điểm, nên các tích đó là một cơ sở. Mỗi $k$-dạng trên một tập mở $\Omega \subseteq \mathbb{C}^n$ có một biểu diễn duy nhất
$$ \omega = \sum_{p + q = k} \; \sum_{\lvert J \rvert = p, \lvert K \rvert = q} f_{JK} \, dz_J \wedge d\bar z_K . $$ {#eq:hsev-form}

::: definition def:hsev-type (Các dạng kiểu (p, q) và hai toán tử) {lean="none: thư viện không có định nghĩa này"}
Một **dạng kiểu $(p, q)$** trên $\Omega$ là một dạng @eq:hsev-form chỉ có các số hạng ứng với đúng cặp $(p, q)$ này. Với một dạng thuộc lớp $C^1$, đặt
$$ \partial \omega = \sum_{J, K} \sum_{j=1}^n \partial_j f_{JK} \, dz_j \wedge dz_J \wedge d\bar z_K , \qquad \bar\partial \omega = \sum_{J, K} \sum_{j=1}^n \bar\partial_j f_{JK} \, d\bar z_j \wedge dz_J \wedge d\bar z_K . $$ {#eq:hsev-two-operators}
:::

Vậy $\partial$ tăng $p$ thêm một và $\bar\partial$ tăng $q$ thêm một. Trên các hàm, ta có $\partial f + \bar\partial f = df$ theo @eq:hsev-df. @fig:hsev-types cho thấy mọi kiểu với $n = 2$.

::: figure fig:hsev-types {fig=n15-hsev-types width=0.6}
Các kiểu trên $\mathbb{C}^2$. Mũi tên hướng lên là $\bar\partial$ và mũi tên sang phải là $\partial$. Số ở $(p, q)$ là số các dạng cơ sở. Hai bước theo cùng một hướng cho kết quả 0, và hai đường đi quanh một hình vuông khác nhau ở dấu.
:::

::: proposition prop:hsev-dbar (Các quy tắc cho hai toán tử) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở.

1. Với các dạng thuộc lớp $C^1$ trên $\Omega$, ta có $d = \partial + \bar\partial$. Nếu $\omega$ có bậc $k$, thì $\bar\partial (\omega \wedge \eta) = \bar\partial \omega \wedge \eta + (-1)^k \omega \wedge \bar\partial \eta$, và điều tương tự đúng cho $\partial$.
2. Với các dạng thuộc lớp $C^2$, ta có $\partial \partial = 0$, $\bar\partial \bar\partial = 0$ và $\partial \bar\partial = - \bar\partial \partial$.
3. Cho $D \subseteq \mathbb{C}^m$ là một tập mở, $F \colon D \to \Omega$ là một ánh xạ chỉnh hình, và $\omega$ là một dạng kiểu $(p, q)$ thuộc lớp $C^1$ trên $\Omega$. Khi đó $F^* \omega$ có kiểu $(p, q)$, và $\bar\partial (F^* \omega) = F^* (\bar\partial \omega)$ và $\partial (F^* \omega) = F^* (\partial \omega)$.
4. Một hàm $f$ thuộc lớp $C^1$ trên $\Omega$ là chỉnh hình khi và chỉ khi $\bar\partial f = 0$.
:::

::: proof
Chứng minh này so sánh các kiểu. Một dạng bằng 0 khi và chỉ khi phần thuộc mỗi kiểu của nó bằng 0.

*Phần 1.* Các dạng $dz_J \wedge d\bar z_K$ có hệ số hằng, nên $d(f \, dz_J \wedge d\bar z_K) = df \wedge dz_J \wedge d\bar z_K$. Thay $df = \partial f + \bar\partial f$ vào. Để có quy tắc tích, cho $\omega$ có kiểu $(p, q)$ và $\eta$ có kiểu $(p', q')$. Trong $d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^k \omega \wedge d\eta$, ta lấy các phần có kiểu $(p + p', q + q' + 1)$ và $(p + p' + 1, q + q')$. Trường hợp tổng quát suy ra bằng phép cộng.

*Phần 2.* Với $\omega$ có kiểu $(p, q)$, ta có $0 = d d \omega = \partial\partial \omega + (\partial\bar\partial + \bar\partial\partial) \omega + \bar\partial\bar\partial \omega$. Ba số hạng có các kiểu $(p+2, q)$, $(p+1, q+1)$ và $(p, q+2)$. Vậy mỗi số hạng bằng 0.

*Phần 3.* Ta có $F^* dz_j = dF_j = \sum_i \partial_i F_j \, dz_i$, vì $\bar\partial F_j = 0$. Dạng này có kiểu $(1, 0)$, và liên hợp phức $F^* d\bar z_j$ của nó có kiểu $(0, 1)$. Vậy $F^* \omega$ có kiểu $(p, q)$. Ta cũng có $d F^* \omega = F^* d\omega = F^* \partial\omega + F^* \bar\partial\omega$. Lấy các phần có kiểu $(p + 1, q)$ và $(p, q + 1)$.

*Phần 4.* Các hệ số của $\bar\partial f$ là các $\bar\partial_j f$. Dùng @thm:hsev-equivalent.
:::

Phần 3 nói rằng các kiểu và $\bar\partial$ không phụ thuộc vào các tọa độ chỉnh hình. Nhưng $F(z) = \bar z$ không chỉnh hình trên $\mathbb{C}$: ta có $F^* dz = d\bar z$, và kiểu thay đổi từ $(1, 0)$ thành $(0, 1)$. Với hàm $f(z) = z$, ta có $\bar\partial f = 0$, nhưng $\bar\partial (F^* f) = d\bar z$.

## Một hàm chưa biết và n phương trình

Cho $f = \sum_j f_j \, d\bar z_j$ là một dạng kiểu $(0, 1)$ trên $\Omega$. **Phương trình $\bar\partial$**, tức là $\bar\partial u = f$, yêu cầu tìm một hàm $u$ sao cho
$$ \bar\partial_j u = f_j \qquad \text{với } j = 1, \ldots, n . $$ {#eq:hsev-dbar-equation}
Có $n$ phương trình cho một hàm. Nếu $f$ thuộc lớp $C^1$ và $u$ là một nghiệm thuộc lớp $C^2$, thì $\bar\partial f = \bar\partial\bar\partial u = 0$. Viết theo tọa độ, ta có
$$ \bar\partial_k f_j = \bar\partial_j f_k \qquad \text{với } j < k . $$ {#eq:hsev-compatible}
Một dạng có $\bar\partial f = 0$ được gọi là *$\bar\partial$-đóng*. Với $n = 1$, không có điều kiện nào.

::: example ex:hsev-dbar (Hai dạng trên không gian hai biến)
Cho $f = \bar z \, d\bar z + \bar w \, d\bar w$. Dạng này $\bar\partial$-đóng, và $u = \frac12 (\bar z^2 + \bar w^2)$ là một nghiệm.

Cho $f = \bar z \, d\bar w$. Khi đó $\bar\partial f = d\bar z \wedge d\bar w \ne 0$. Ta chỉ ra rằng phương trình không có nghiệm trên bất kỳ tập mở khác rỗng $\Omega$ nào, kể cả nghiệm chỉ thuộc lớp $C^1$. Lấy một điểm $(a, b) \in \Omega$ và $\rho > 0$ sao cho $(z, w) \in \Omega$ với $\lvert z - a \rvert \le \rho$ và $\lvert w - b \rvert < \rho$. Giả sử $\bar\partial_1 u = 0$ và $\bar\partial_2 u = \bar z$. Khi đó $u$ chỉnh hình theo $z$, và
$$ I(w) = \int_{\lvert z - a \rvert = \rho} u(z, w) \, dz = 0 \qquad \text{với } \lvert w - b \rvert < \rho $$
theo @thm:cint-cauchy-disc. Vì $u$ thuộc lớp $C^1$, ta được phép lấy đạo hàm dưới dấu tích phân, theo @thm:mct-parameter-derivative. Ta được
$$ 0 = \bar\partial I(w) = \int_{\lvert z - a \rvert = \rho} \bar z \, dz = 2\pi i \rho^2 . $$
Đẳng thức này sai, nên không có nghiệm nào.
:::

Nếu $u$ là một nghiệm, thì các nghiệm khác là $u + h$ với $h \in \mathcal{O}(\Omega)$, theo phần 4 của @prop:hsev-dbar. Vậy ta có thể xây dựng một hàm chỉnh hình theo hai bước: lấy một hàm trơn có các giá trị mong muốn, rồi trừ đi một nghiệm để sửa $\bar\partial$. Với những $\Omega$ nào thì mỗi dạng đóng đều có nghiệm? Đó là câu hỏi chính của các Chương 2, 5 và 6.

::: check chk:hsev-forms
1. Tìm $\partial$ và $\bar\partial$ của $\lvert z \rvert^2 w$ trên $\mathbb{C}^2$, trong đó $\lvert z \rvert^2 = z \bar z$.
2. Trên $\mathbb{C}^3$ có bao nhiêu dạng cơ sở kiểu $(1, 1)$, và có bao nhiêu 2-dạng cơ sở?
3. Với $f = w \, d\bar z$ trên $\mathbb{C}^2$, phương trình $\bar\partial u = f$ có nghiệm không? Hãy đưa ra một nghiệm, hoặc chỉ ra rằng không có nghiệm nào.
:::
