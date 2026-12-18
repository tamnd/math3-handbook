---
title: Độ đo tích
source: content/N6-measure/07-fubini-tonelli/02-fub-product-measure.md
source_hash: "eb1c6748"
translator: agent
reviewed_by: ""
---

Diện tích của tập $E$ trong @fig:fub-opening là tích phân của độ dài các lát cắt thẳng đứng của nó. Với một tập $E \in \mathcal{A} \otimes \mathcal{B}$ tổng quát, ta muốn định nghĩa
$$ (\mu \otimes \nu)(E) = \int_X \nu(E_x) \, d\mu(x) . $$
Có hai câu hỏi cần trả lời trước. Hàm $x \mapsto \nu(E_x)$ có đo được không, để tích phân tồn tại? Các lát cắt nằm ngang có cho cùng một số không? Với một hình chữ nhật cả hai câu trả lời đều dễ: $\nu((A \times B)_x) = \nu(B) \mathbf{1}_A(x)$ và $\mu((A \times B)^y) = \mu(A) \mathbf{1}_B(y)$, và cả hai tích phân đều bằng $\mu(A) \nu(B)$. Định lý π-λ mang điều này từ các hình chữ nhật tới toàn bộ $\mathcal{A} \otimes \mathcal{B}$, miễn là các độ đo σ-hữu hạn.

::: theorem thm:fub-product-measure (Độ đo tích)
Cho $\mu$ và $\nu$ σ-hữu hạn, và cho $E \in \mathcal{A} \otimes \mathcal{B}$. Khi đó $x \mapsto \nu(E_x)$ là $\mathcal{A}$-đo được, $y \mapsto \mu(E^y)$ là $\mathcal{B}$-đo được, và
$$ \int_X \nu(E_x) \, d\mu(x) = \int_Y \mu(E^y) \, d\nu(y) . $$ {#eq:fub-cavalieri}
Giá trị chung $(\mu \otimes \nu)(E)$ là một độ đo trên $\mathcal{A} \otimes \mathcal{B}$. Nó là độ đo duy nhất với $(\mu \otimes \nu)(A \times B) = \mu(A) \nu(B)$ cho mọi hình chữ nhật đo được.
:::

::: proof
Bước 1: độ đo hữu hạn. Gọi $\mathcal{D}$ là họ các tập $E \in \mathcal{A} \otimes \mathcal{B}$ mà với chúng cả hai hàm đều đo được và @eq:fub-cavalieri đúng. Nó chứa các hình chữ nhật, và các hình chữ nhật tạo thành một π-hệ. Nó là một hệ Dynkin (@def:salg-dynkin):

- $X \times Y$ là một hình chữ nhật;
- nếu $E \in \mathcal{D}$, thì $\nu\big(((X \times Y) \setminus E)_x\big) = \nu(Y) - \nu(E_x)$, một hiệu của các hàm đo được có giá trị hữu hạn. Cả hai tích phân cho phần bù đều bằng $\mu(X) \nu(Y)$ trừ đi các tích phân cho $E$, nên chúng bằng nhau;
- nếu $E_1, E_2, \dots$ rời nhau và nằm trong $\mathcal{D}$, với hợp $E$, thì các lát cắt $(E_n)_x$ rời nhau, và $\nu(E_x) = \sum_n \nu((E_n)_x)$ đo được. Lấy tích phân từng số hạng (@prop:mct-series). Điều tương tự đúng cho các lát cắt nằm ngang.

Theo định lý π-λ (@thm:salg-pi-lambda), $\mathcal{D} = \mathcal{A} \otimes \mathcal{B}$.

Bước 2: độ đo σ-hữu hạn. Lấy $X_n \uparrow X$ và $Y_n \uparrow Y$ có độ đo hữu hạn, và đặt $\mu_n(A) = \mu(A \cap X_n)$ và $\nu_n(B) = \nu(B \cap Y_n)$. Bước 1 đúng cho $\mu_n$ và $\nu_n$. Khi $n \to \infty$, $\nu_n(E_x)$ tăng tới $\nu(E_x)$ (@thm:salg-continuity), nên $x \mapsto \nu(E_x)$ đo được (@thm:mfn-limits). Ngoài ra $\int g \, d\mu_n = \int g \mathbf{1}_{X_n} \, d\mu$ với $g \ge 0$, và @thm:mct-monotone, dùng cho cả hai vế, cho @eq:fub-cavalieri.

Bước 3: một độ đo. Tính cộng tính đếm được là phép tính ở ý thứ ba của Bước 1, bây giờ với $\mu$ và $\nu$ σ-hữu hạn. Tính duy nhất suy ra từ @prop:salg-sigma-finite-uniqueness, với π-hệ các hình chữ nhật và các hình chữ nhật $X_n \times Y_n$.
:::

::: definition def:fub-product-measure (Độ đo tích)
Với $\mu$ và $\nu$ σ-hữu hạn, độ đo $\mu \otimes \nu$ của @thm:fub-product-measure là **độ đo tích** của $\mu$ và $\nu$.
:::

## Ví dụ

::: example ex:fub-product-examples
1. Với các độ đo đếm trên $\mathbb{N}$, tích là độ đo đếm trên $\mathbb{N} \times \mathbb{N}$, vì cả hai cho giá trị $1$ tại mỗi điểm $\{(m, n)\} = \{m\} \times \{n\}$.
2. Trên $\mathbb{R}^2$ với các tập Borel, $m \otimes m = m_2$. Cả hai độ đo cho mỗi hộp $(a, b] \times (c, d]$ diện tích của nó. Các hộp này tạo thành một π-hệ sinh ra $\mathcal{B}(\mathbb{R}^2)$, vì mỗi hộp mở là một hợp đếm được của chúng (@prop:fub-borel-plane), nên @prop:salg-sigma-finite-uniqueness áp dụng được với các hình vuông $(-n, n]^2$. Vậy diện tích của hình lưỡi liềm trong @fig:fub-opening là $\int m(E_x) \, dx$.
3. Cho $\mu$ là một xác suất trên $\mathbb{R}$ và $\nu = \delta_0$. Với mỗi tập Borel $E$, $(\mu \otimes \delta_0)(E) = \int \delta_0(E_x) \, d\mu(x) = \mu(\{x : (x, 0) \in E\})$. Vậy tích mang $\mu$ lên trục $x$.
:::

Với các tập Lebesgue, $m \otimes m$ không đầy đủ. Cho $V$ là một tập Vitali (@def:riem-vitali-set). Tập $E = \{0\} \times V$ nằm trong $\{0\} \times \mathbb{R}$, tập này có độ đo $m \otimes m$ bằng $0$. Nhưng $E_0 = V$ không đo được, nên theo @prop:fub-sections $E$ không nằm trong $\mathcal{L} \otimes \mathcal{L}$. Bổ sung của nó là độ đo Lebesgue $m_2$ trên các tập Lebesgue của $\mathbb{R}^2$ (@exr:fub-lebesgue-completion).

::: check chk:fub-product-measure
1. Tìm $(\mu \otimes \nu)(\{(1, 2), (2, 1), (2, 2)\})$ với $\mu = \nu = \frac12(\delta_1 + \delta_2)$.
2. Trong Bước 1 của chứng minh, ta dùng việc $\nu$ hữu hạn ở đâu?
3. Dùng @eq:fub-cavalieri để tìm $m_2$ của tam giác $\{0 \le y \le x \le 1\}$ theo hai cách.
:::
