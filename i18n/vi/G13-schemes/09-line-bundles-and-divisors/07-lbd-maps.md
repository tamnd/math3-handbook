---
title: "Các ánh xạ đến không gian xạ ảnh"
source: content/G13-schemes/09-line-bundles-and-divisors/07-lbd-maps.md
source_hash: "2e788b5f"
translator: agent
reviewed_by: ""
---

## Các tọa độ có giá trị trong một phân thớ đường

Cho $A$ là một vành và $X$ là một lược đồ trên $A$. Một vectơ các hàm $(a_0, \dots, a_n)$ không có không điểm chung cho một cấu xạ đến $\mathbb{P}^n_A$ (@lem:schm-vector-map). Các tọa độ thuần nhất của một cấu xạ không nhất thiết là các hàm. Chúng là các lát cắt của một phân thớ đường, và thương của hai tọa độ như vậy là một hàm.

Cho $\mathcal{L}$ là một bó khả nghịch trên $X$ với các lát cắt $s_0, \dots, s_n$ sinh ra nó. Như trong Chương 8, $X_{s_i}$ là tập mở gồm các điểm mà tại đó $s_i$ sinh ra thớ. Vậy các tập $X_{s_i}$ phủ $X$. Hai họ $(\mathcal{L}, s_0, \dots, s_n)$ và $(\mathcal{L}', s_0', \dots, s_n')$ là *đẳng cấu* nếu có một đẳng cấu $\mathcal{L} \to \mathcal{L}'$ với $s_i \mapsto s_i'$ với mọi $i$. Trên $X_{s_i}$, ta viết $s_j/s_i$ cho hàm $a$ thỏa mãn $s_j = as_i$.

::: theorem thm:lbd-maps (Các cấu xạ đến không gian xạ ảnh) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $X$ là một lược đồ trên một vành $A$ và $n \geq 0$. Quy tắc
$$ \varphi \mapsto (\varphi^\ast\mathcal{O}(1), \varphi^\ast x_0, \dots, \varphi^\ast x_n) $$ {#eq:lbd-maps}
là một song ánh từ các $A$-cấu xạ $\varphi : X \to \mathbb{P}^n_A$ đến các lớp đẳng cấu của các họ $(\mathcal{L}, s_0, \dots, s_n)$ gồm một bó khả nghịch trên $X$ và $n + 1$ lát cắt sinh ra nó. Với $s_i = \varphi^\ast x_i$, ta có $\varphi^{-1}(U_i) = X_{s_i}$, và ở đó $\varphi$ được cho bởi $x_j/x_i \mapsto s_j/s_i$.
:::

::: proof
*Từ một cấu xạ đến một họ.* Lát cắt $x_i$ của $\mathcal{O}(1)$ là một cơ sở trên $U_i$. Vậy các $x_i$ sinh ra $\mathcal{O}(1)$, và các kéo lùi của chúng sinh ra $\varphi^\ast\mathcal{O}(1)$. Trên $\varphi^{-1}(U_i)$, lát cắt $s_i$ là một cơ sở. Cho $x \in X$ là một điểm với $\varphi(x) \in U_j$ và $\varphi(x) \notin U_i$. Hàm $x_i/x_j$ không khả nghịch tại $\varphi(x)$, nên $s_i/s_j$ không khả nghịch tại $x$. Do đó $x \notin X_{s_i}$, và $\varphi^{-1}(U_i) = X_{s_i}$. Từ $x_j = (x_j/x_i)x_i$ ta được $\varphi^\sharp(x_j/x_i) = s_j/s_i$.

*Họ xác định cấu xạ.* Theo công thức cuối, họ này xác định các tập mở $X_{s_i}$ và các cấu xạ $X_{s_i} \to U_i = \operatorname{Spec} A[x_0/x_i, \dots, x_n/x_i]$. Một họ đẳng cấu với nó có cùng các tập và cùng các thương ấy.

*Mỗi họ đều xuất hiện.* Cho trước $(\mathcal{L}, s_0, \dots, s_n)$. Theo @thm:aff-adjunction, có một cấu xạ $\varphi_i : X_{s_i} \to U_i$ trên $A$ với $x_j/x_i \mapsto s_j/s_i$. Trên $X_{s_i} \cap X_{s_j}$, hàm $s_j/s_i$ khả nghịch, nên $\varphi_i$ và $\varphi_j$ ánh xạ tập này vào $U_i \cap U_j$. Chúng trùng nhau ở đó, vì $s_l/s_i = (s_l/s_j)(s_j/s_i)$ với mọi $l$. Theo @prop:lrs-glue-morphisms, chúng dán lại thành $\varphi : X \to \mathbb{P}^n_A$. Các cơ sở $\varphi^\ast x_i$ và $s_i$ trên $X_{s_i}$ cho các đẳng cấu $\varphi^\ast\mathcal{O}(1) \to \mathcal{L}$ trên $X_{s_i}$ với $\varphi^\ast x_i \mapsto s_i$. Chúng gửi $\varphi^\ast x_j = (s_j/s_i)\varphi^\ast x_i$ đến $s_j$. Vậy chúng trùng nhau trên các phần giao, và chúng là một đẳng cấu giữa hai họ.
:::

Ta viết $\varphi = (s_0 : \dots : s_n)$. Với $\mathcal{L} = \mathcal{O}_X$, đây là cấu xạ $[a]$ của Chương 3.

::: example ex:lbd-not-vector (Sửa chữa cho Chương 3)
Trên một vành địa phương, mỗi cấu xạ đến $\mathbb{P}^n$ được cho bởi một vectơ (@thm:schm-local-points), vì ở đó mỗi phân thớ đường đều tự do. Trên $B = \mathbb{Z}[\sqrt{-5}]$, điều này không đúng. Các lát cắt $2$ và $w = 1 + \sqrt{-5}$ của $\widetilde{P}$ sinh ra nó và cho một cấu xạ $\operatorname{Spec} B \to \mathbb{P}^1_{\mathbb{Z}}$. Trên $D(2)$ và $D(3)$, đó là cấu xạ của @exr:schm-class-group. Nếu nó là $[a]$ với một vectơ $a$ thì $\widetilde{P} \cong \mathcal{O}$ theo định lý, và điều này sai. Vậy các điểm của $\mathbb{P}^n$ với giá trị trong $B$ là các vectơ unimodular sai khác một phần tử khả nghịch, và thêm vào đó là các họ với $\mathcal{L} = \widetilde{P}$.
:::

::: example ex:lbd-twisted-cubic (Đường bậc ba xoắn)
Các lát cắt $x_0^3, x_0^2x_1, x_0x_1^2, x_1^3$ của $\mathcal{O}(3)$ trên $\mathbb{P}^1_A$ sinh ra nó, vì $x_0^3$ là một cơ sở trên $U_0$ và $x_1^3$ là một cơ sở trên $U_1$. Chúng cho một cấu xạ $\varphi : \mathbb{P}^1_A \to \mathbb{P}^3_A$ với $\varphi^\ast\mathcal{O}(1) = \mathcal{O}(3)$. Trên $U_0$ với $t = x_1/x_0$, đó là $t \mapsto (t, t^2, t^3)$, và đồng cấu $A[y_1, y_2, y_3] \to A[t]$ là toàn ánh. Điều tương tự đúng trên $U_1$. Nghịch ảnh của tập $y_1 \neq 0$ trong $\mathbb{P}^3_A$ là $U_0 \cap U_1$. Đồng cấu đến $A[t, t^{-1}]$ là toàn ánh, vì $y_0/y_1 \mapsto t^{-1}$ và $y_2/y_1 \mapsto t$. Với $y_2 \neq 0$, dùng $y_1/y_2$ và $y_3/y_2$ theo cùng cách. Vậy $\varphi$ là một phép nhúng đóng, tức là đường bậc ba xoắn trên cơ sở $A$.

Cùng phương pháp ấy với bậc $2$ cho một đường conic (@fig:lbd-sections).

Nếu ta bỏ $x_0x_1^2$ thì ba lát cắt còn lại vẫn sinh ra $\mathcal{O}(3)$. Cấu xạ đến $\mathbb{P}^2_A$ là $t \mapsto (t, t^3)$ gần $x_1 = 0$, và là $s \mapsto (s^3, s^2)$ gần $x_0 = 0$ với $s = x_0/x_1$. Ảnh của nó có một điểm lùi. Nếu thay vào đó ta bỏ $x_0^3$ thì ba lát cắt triệt tiêu tại $x_1 = 0$, và ta không được cấu xạ nào từ họ này.
:::

::: figure fig:lbd-sections {fig=g13-lbd-sections width=0.95}
Ba lát cắt $s_0, s_1, s_2$ của $\mathcal{O}(2)$ trên đường thẳng và cấu xạ $(s_0 : s_1 : s_2)$ đến mặt phẳng. Bên trái là các không điểm của các lát cắt, mỗi lát cắt có hai. Bên phải là ảnh, một đường conic. Nó cắt đường thẳng $y_i = 0$ tại hai ảnh của các không điểm của $s_i$. Không có điểm nào của đường thẳng là không điểm của cả ba lát cắt, cũng như không có điểm nào của mặt phẳng nằm trên cả ba đường thẳng.
:::

## Các tự đẳng cấu

::: corollary cor:lbd-automorphisms (Các tự đẳng cấu của không gian xạ ảnh) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường và $n \geq 1$. Mỗi tự đẳng cấu của $\mathbb{P}^n_k$ trên $k$ là $(x_0 : \dots : x_n) \mapsto (\sum_j g_{0j}x_j : \dots : \sum_j g_{nj}x_j)$ với một ma trận khả nghịch $g$ trên $k$, và $g$ là duy nhất sai khác một nhân tử trong $k^\times$. Vậy nhóm các tự đẳng cấu là $\operatorname{GL}_{n + 1}(k)/k^\times = \mathrm{PGL}_{n + 1}(k)$.
:::

::: proof
Cho $\varphi$ là một tự đẳng cấu. Khi đó $\varphi^\ast$ là một tự đẳng cấu của $\operatorname{Pic}(\mathbb{P}^n_k) = \mathbb{Z}$. Vậy $\varphi^\ast\mathcal{O}(1)$ là $\mathcal{O}(1)$ hoặc $\mathcal{O}(-1)$. Phép kéo lùi theo một đẳng cấu bảo toàn số chiều của không gian các lát cắt toàn cục. Số chiều này là $n + 1 > 0$ với $\mathcal{O}(1)$ và là $0$ với $\mathcal{O}(-1)$ (@thm:qcoh-sections). Do đó $\varphi^\ast\mathcal{O}(1) \cong \mathcal{O}(1)$. Cố định một đẳng cấu. Ảnh của các $\varphi^\ast x_i$ là các dạng tuyến tính $\sum_j g_{ij}x_j$, và chúng là một cơ sở của không gian các dạng tuyến tính. Vậy $g$ khả nghịch. Một đẳng cấu khác sai khác một tự đẳng cấu của $\mathcal{O}(1)$. Đó là một phần tử khả nghịch toàn cục, tức là một phần tử của $k^\times$. Theo định lý, $\varphi$ được cho bởi $g$, và nó xác định $g$ sai khác một nhân tử.

Ngược lại, với một $g$ khả nghịch, các dạng $\sum_j g_{ij}x_j$ sinh ra $\mathcal{O}(1)$, vì các $x_j$ là các tổ hợp tuyến tính của chúng. Cấu xạ của $g^{-1}$ là nghịch đảo của cấu xạ của $g$. Hợp thành của các cấu xạ của $g$ và $h$ là cấu xạ của tích ma trận.
:::

## Các hệ tuyến tính

::: definition def:lbd-linear-system (Hệ tuyến tính) {lean="none: định nghĩa dùng các bó khả nghịch, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ trên một trường $k$. Một **hệ tuyến tính trên một lược đồ** $X$ là một cặp $(\mathcal{L}, V)$ gồm một bó khả nghịch và một $k$-không gian con $V \subseteq \Gamma(X, \mathcal{L})$ có số chiều hữu hạn. Một điểm $x$ là một *điểm cơ sở* nếu không có $s \in V$ nào sinh ra $\mathcal{L}_x$.
:::

Nếu $V \ne 0$ không có điểm cơ sở thì một cơ sở $s_0, \dots, s_n$ của $V$ cho một cấu xạ $X \to \mathbb{P}^n_k$. Một cơ sở khác làm cấu xạ này thay đổi một tự đẳng cấu của $\mathbb{P}^n_k$. Nếu có các điểm cơ sở thì ta được một cấu xạ trên phần bù của tập đóng các điểm cơ sở.

Cho $X$ là một lược đồ nguyên, riêng, liên thông hình học và rút gọn hình học trên $k$. Khi đó $\Gamma(X, \mathcal{O}_X) = k$ (@prop:vlc-constants). Cho $D$ là một ước Cartier trên $X$. Với $g \in \Gamma(X, \mathcal{O}_X(D))$, $g \neq 0$, ước $D + \operatorname{div} g$ là hữu hiệu, và nó là lược đồ không điểm của $g$ xem như một lát cắt. Hai lát cắt cho cùng một ước khi và chỉ khi chúng sai khác nhau một hằng số. Vậy các ước hữu hiệu tương đương tuyến tính với $D$ ứng với các đường thẳng trong không gian vectơ $\Gamma(X, \mathcal{O}_X(D))$. Với $dH$ trên $\mathbb{P}^n_k$, đó là các siêu mặt bậc $d$, trong đó các nhân tử của dạng được đếm kể cả bội.

::: example ex:lbd-projection (Phép chiếu từ một điểm)
Trên $\mathbb{P}^2_k$, lấy $\mathcal{L} = \mathcal{O}(1)$ và không gian $V$ với cơ sở $x_1, x_2$. Điểm cơ sở duy nhất là $(1 : 0 : 0)$. Bên ngoài điểm này ta được cấu xạ $(x_1 : x_2)$ đến $\mathbb{P}^1_k$, tức là phép chiếu từ điểm cơ sở. Các thớ của nó là các đường thẳng qua điểm này, bỏ đi chính điểm ấy. Nó không mở rộng được lên mặt phẳng: các đường thẳng qua $(1 : 0 : 0)$ có các ảnh khác nhau. Trong @sec:lbd-blow-up, ta thay điểm này bằng một đường thẳng, và khi đó nó mở rộng được.
:::

::: check chk:lbd-maps
1. Các lát cắt $x_0^2, x_0x_1, x_1^2$ của $\mathcal{O}(2)$ cho cấu xạ $\mathbb{P}^1_k \to \mathbb{P}^2_k$ nào? Tìm kéo lùi của đường thẳng $y_0 = y_2$ như một ước.
2. Tìm một họ $(\mathcal{L}, s_0, \dots, s_n)$ cho cấu xạ đồng nhất của $\mathbb{P}^n_A$, và một họ cho một cấu xạ hằng với giá trị $(1 : 0 : \dots : 0)$.
3. Hai lát cắt $f, g$ của $\mathcal{O}$ trên $\operatorname{Spec}\mathbb{Z}$ cho một cấu xạ đến $\mathbb{P}^1_{\mathbb{Z}}$. Điều kiện đối với các số nguyên $f$ và $g$ là gì? Khi nào $(f, g)$ và $(f', g')$ cho cùng một cấu xạ?
4. Tìm các điểm cơ sở của hệ tuyến tính gồm các đường conic qua $(1 : 0 : 0)$, $(0 : 1 : 0)$ và $(0 : 0 : 1)$, và một cơ sở của hệ này.
:::
