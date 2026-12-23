---
title: "Định lý Sinai"
source: content/N16-ergodic-theory/09-ornstein-theorem/06-orn-sinai.md
source_hash: "e6e84ac2"
translator: agent
reviewed_by: ""
---

Một nhân tử có entropy không quá entropy của hệ. Định lý Sinai là một chiều ngược lại cho các phép dịch Bernoulli.

::: theorem thm:orn-sinai (Sinai)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ ergodic khả nghịch, trên một không gian chuẩn hay không. Cho $p$ là một phân phối trên một tập hữu hạn $B$.

1. Nếu một phân hoạch hữu hạn $\xi$ của $X$ có $h_\mu(T, \xi) \ge H(p)$, thì phép dịch của $p$ là một nhân tử của $X$.
2. Nếu $h_\mu(T) > H(p)$, thì có một phân hoạch như vậy.
:::

Chứng minh phần 1 của ta dựa vào @lem:orn-approximation, mà tập này phát biểu không chứng minh. Phần 2 là định nghĩa của $h_\mu(T)$ như một cận trên đúng lấy trên các phân hoạch hữu hạn (@def:kse-entropy). Nếu $h_\mu(T) = H(p)$, cận trên đúng này phải đạt được. Theo định lý Krieger, một hệ khả nghịch ergodic có entropy hữu hạn trên một không gian chuẩn không có nguyên tử có một phân hoạch sinh hai phía hữu hạn [@krieger1970]. Khi đó @thm:kse-kolmogorov-sinai cho phân hoạch cần tìm. Tập này chỉ có một phần của định lý Krieger, trong @exr:kse-krieger.

## Bổ đề mà ta lấy từ một nguồn

Ta không chứng minh mệnh đề sau đây.

::: lemma lem:orn-approximation (Xấp xỉ bằng các mã hữu hạn, phát biểu không chứng minh)
Cho $A$ và $B$ hữu hạn. Cho $q$ là một phân phối trên $B$ với $H(q) > 0$, và cho $\nu$ là một độ đo ergodic của phép dịch trên $A^{\mathbb{Z}}$ với $h_\nu(\sigma) = H(q)$. Cho $\lambda \in J_e(\nu, q^{\mathbb{Z}})$, cho $U$ là một lân cận của $\lambda$ trong $J(\nu, q^{\mathbb{Z}})$, và cho $\varepsilon > 0$. Khi đó có một $\lambda' \in U \cap J_e(\nu, q^{\mathbb{Z}})$, một số $n$ và một hàm $f : A^{2n+1} \to B$ với
$$ \lambda' \{ (x, y) : y_0 \ne f(x_{-n}, \dots, x_n) \} < \varepsilon . $$ {#eq:orn-approximation}
:::

Bổ đề nói rằng gần mỗi phép nối ergodic có một phép nối ergodic gần như nằm trên một đồ thị. Burton, Keane và Serafin chứng minh nó bên trong chứng minh Định lý 2 của họ [@burtonkeaneserafin2000, Sections 3 and 4]. Họ nói rằng phân hoạch theo $y_0$ khác rất ít một phân hoạch theo hữu hạn tọa độ của $x$, và một phân hoạch như vậy cho hàm $f$. Định lý 1 của họ đòi hỏi $h_\nu(\sigma)$ nhỏ hơn lôgarit của số các ký hiệu. Nếu $q$ là phân phối đều, như với đồng xu cân đối, ta thêm vào $B$ một ký hiệu mà $q$ không dùng. Giả thiết về các entropy là cần thiết. Nếu $H(q)$ lớn hơn $h_\nu(\sigma)$, không có phép nối nào nằm trên một đồ thị trên $x$. Nguồn này dùng ba công cụ mà tập này không có đầy đủ. Đó là các phân hoạch sinh hữu hạn, tính xác định hữu hạn của các độ đo Bernoulli, và các phép nối độc lập trên một nhân tử chung.

## Từ xấp xỉ tới một mã

::: proof
Ta chứng minh phần 1 của @thm:orn-sinai từ @lem:orn-approximation.

*Bước 1: một phép dịch.* Gọi $A$ là tập các ô của $\xi$. Ánh xạ $x \mapsto (\text{ô của } T^i x)_{i \in \mathbb{Z}}$ là một ánh xạ nhân tử từ $X$ tới $A^{\mathbb{Z}}$ với một độ đo ergodic $\nu$. Entropy của nó là $h = h_\mu(T, \xi) \ge H(p)$. Một nhân tử của một nhân tử là một nhân tử, nên chỉ cần tìm phép dịch của $p$ như một nhân tử của $(A^{\mathbb{Z}}, \nu, \sigma)$. Nếu $H(p) = 0$, thì $p$ tập trung tại một ký hiệu, và không có gì phải làm. Vậy cho $H(p) > 0$.

*Bước 2: các entropy bằng nhau.* Có một phân phối $r$ trên một tập hữu hạn $R$ với $H(r) = h - H(p)$. Thật vậy, trên một tập có $m$ phần tử, các phân phối $(1 - s)\delta + s \cdot \text{đều}$ với $0 \le s \le 1$ có các entropy đi liên tục từ $0$ tới $\log m$. Nếu $h = H(p)$, tập $R$ có một phần tử. Đặt $q = p \times r$. Entropy của nó là $h$. Nếu ta quên phần thứ hai của mỗi ký hiệu, ta được một ánh xạ nhân tử từ phép dịch của $q$ tới phép dịch của $p$. Vậy chỉ cần tìm phép dịch của $q$ như một nhân tử của $\nu$. Từ đây $B$ là bảng chữ cái của $q$.

*Bước 3: không gian thích hợp.* Đặt $J = J(\nu, q^{\mathbb{Z}})$ và $J_e = J_e(\nu, q^{\mathbb{Z}})$. Theo phần 3 của @prop:orn-ergodic-joinings tập $J_e$ chứa $\nu \times q^{\mathbb{Z}}$. Theo phần 2 có các tập mở $U_1, U_2, \dots$ của $J$ với $J_e = \bigcap_j U_j$. Gọi $K$ là bao đóng của $J_e$ trong $J$. Nó là một không gian mêtric compact khác rỗng, nên nó đầy đủ.

*Bước 4: các tập mở và trù mật.* Với $m \ge 1$ gọi $V_m$ là tập các $\lambda \in J$ mà có $n$ và $f$ với $\lambda \{ y_0 \ne f(x_{-n}, \dots, x_n) \} < \frac1m$. Với $n$ và $f$ cố định, tập trong dấu ngoặc nhọn vừa mở vừa đóng, nên độ đo của nó liên tục theo $\lambda$. Do đó $V_m$ là một hợp các tập mở. Theo @lem:orn-approximation tập $V_m \cap J_e$ trù mật trong $J_e$, nên $V_m \cap K$ trù mật trong $K$. Các tập $U_j \cap K$ cũng trù mật trong $K$, vì chúng chứa $J_e$.

*Bước 5: một điểm chung.* Theo @cor:baire-category có một $\lambda \in K$ nằm trong mọi $U_j$ và mọi $V_m$. Vậy $\lambda$ là một phép nối ergodic, và với mỗi $k$ có $n_k$ và $f_k$ với $\lambda \{ y_0 \ne f_k(x_{-n_k}, \dots, x_{n_k}) \} < 2^{-k}$.

*Bước 6: một đồ thị.* Tổng của các số này hữu hạn. Theo bổ đề Borel-Cantelli, với $\lambda$-hầu mọi $(x, y)$ ký hiệu $f_k(x_{-n_k}, \dots, x_{n_k})$ bằng $y_0$ với mọi $k$ đủ lớn. Cho $f(x)$ là giới hạn của các ký hiệu này nếu giới hạn tồn tại, và là một ký hiệu cố định trong trường hợp ngược lại. Đây là một hàm đo được trên $A^{\mathbb{Z}}$ với $y_0 = f(x)$ hầu chắc chắn. Vì $\lambda$ bất biến, ta có $y_i = f(\sigma^i x)$ hầu chắc chắn với mỗi $i$, và do đó với mọi $i$ cùng một lúc. Đặt $\varphi(x)_i = f(\sigma^i x)$. Khi đó $\varphi \sigma = \sigma \varphi$, và $y = \varphi(x)$ hầu chắc chắn. Vậy $\varphi_*\nu = q^{\mathbb{Z}}$, và $\varphi$ là một ánh xạ nhân tử.
:::

Mã $\varphi$ là một giới hạn của các mã khối trượt, cũng như mã Meshalkin. Nhưng chứng minh không cho quy tắc nào để tính nó.

::: example ex:orn-cat (Một đồng xu bên trong ánh xạ con mèo)
Ánh xạ $T(x, y) = (2x + y, x + y)$ của xuyến khả nghịch và ergodic, và entropy của nó là $\log \frac{3 + \sqrt5}{2}$ theo @ex:kse-cat. Số này là $1.388$ bit. Vậy phép dịch của $(\frac12, \frac12)$ là một nhân tử: có một tập $E$ của xuyến có độ đo $\frac12$ sao cho các biến cố $T^{-n}E$, $n \in \mathbb{Z}$, độc lập.
:::

::: check chk:orn-sinai
1. Với những phân phối $(r, 1 - r)$ nào thì phép dịch là một nhân tử của phép dịch của $(\frac12, \frac12)$ theo @thm:orn-sinai?
2. Bước 4 dùng tính hữu hạn của các bảng chữ cái ở chỗ nào?
3. Một phép quay của đường tròn có entropy $0$. Những phép dịch Bernoulli nào là nhân tử của nó?
:::
