---
title: Định lý đơn đạo
source: content/N5-complex-analysis/12-gamma-zeta/02-gz-monodromy.md
source_hash: "0923f3c8"
translator: agent
reviewed_by: ""
---

@ex:gz-log-chain cho thấy một thác triển dọc một đường đóng có thể kết thúc với các giá trị mới. Mục này chứng tỏ rằng các giá trị chỉ thay đổi khi đường không thể biến dạng, bên trong miền thác triển, mà không di chuyển các đầu mút của nó.

## Đường đi với các đầu mút cố định

Hai đường $\gamma_0, \gamma_1 \colon [0, 1] \to U$ từ $a$ tới $b$ là *đồng luân với các đầu mút cố định* trong $U$ nếu có một ánh xạ liên tục $H \colon [0, 1] \times [0, 1] \to U$ với $H(s, 0) = \gamma_0(s)$, $H(s, 1) = \gamma_1(s)$, $H(0, t) = a$ và $H(1, t) = b$. Khi đó mỗi $\gamma_t = H(\cdot, t)$ là một đường từ $a$ tới $b$ trong $U$. Các đường cong đóng của @def:cint-homotopy di chuyển điểm đầu của chúng, còn các đường này thì không. Trong một miền đơn liên (@def:cint-simply-connected), hai đường bất kỳ có cùng các đầu mút là đồng luân với các đầu mút cố định. Đường $\gamma_0$ nối tiếp bởi $\gamma_1$ đi ngược là một đường cong đóng, và một phép đồng luân không của nó có thể đổi thành một ánh xạ $H$ như vậy.

::: theorem thm:gz-monodromy (Định lý đơn đạo) {lean="none: rests on thm:gz-uniqueness"}
Cho $U$ là một miền, và cho $(f, D)$ là một phần tử hàm có tâm $a$ trong $U$. Giả sử $(f, D)$ có thể thác triển dọc mọi đường trong $U$ xuất phát từ $a$.

1. Cho $\gamma_0$ và $\gamma_1$ là các đường trong $U$ từ $a$ tới $b$ đồng luân với các đầu mút cố định trong $U$. Khi đó các thác triển của $(f, D)$ dọc $\gamma_0$ và dọc $\gamma_1$ kết thúc với các phần tử trùng nhau gần $b$.
2. Nếu $U$ đơn liên, có một hàm chỉnh hình $F$ trên $U$ với $F = f$ gần $a$.
:::

::: proof
Phần 1. Theo @thm:gz-uniqueness, thác triển dọc mỗi $\gamma_t$ kết thúc với một phần tử $(g_t, E_t)$ duy nhất gần $b$. Cố định $t$ và một dãy cho $\gamma_t$. Cho $\varepsilon > 0$ nhỏ hơn khoảng cách từ mỗi đoạn $\gamma_t([s_j, s_{j+1}])$ tới phần bù của đĩa $D_j$ của nó. Nếu một đường $\sigma$ từ $a$ tới $b$ có $|\sigma(s) - \gamma_t(s)| < \varepsilon$ với mọi $s$, thì cùng các đĩa đó, với cùng các điểm $s_j$, tạo thành một dãy cho $\sigma$. Vậy thác triển dọc $\sigma$ kết thúc với $g_t$ gần $b$. Ánh xạ $H$ liên tục đều trên hình vuông, nên $\gamma_u$ cách $\gamma_t$ không quá $\varepsilon$ với mọi $u$ gần $t$. Do đó tập các $t$ với $g_t = g_0$ gần $b$ vừa mở vừa đóng trong $[0, 1]$. Nó chứa $0$, nên nó là $[0, 1]$. @exr:gz-monodromy-proof yêu cầu các chi tiết.

Phần 2. Với $b \in U$ chọn một đường $\gamma$ từ $a$ tới $b$, và cho $F(b)$ là giá trị tại $b$ của phần tử cuối của thác triển dọc $\gamma$. Theo phần 1 và nhận xét ở trên, $F(b)$ không phụ thuộc vào đường. Gần $b$, các đường đi tới $b$ trước rồi đi tiếp dọc một đoạn thẳng ngắn cho thấy $F$ trùng với phần tử cuối trên một đĩa quanh $b$. Vậy $F$ chỉnh hình.
:::

Phần 2 là **định lý đơn đạo** ở dạng được dùng nhiều nhất. Nó cho cùng kết luận như @cor:cint-log-simply-connected theo một con đường khác. Trên một miền đơn liên $U$ không chứa $0$, mọi phần tử của $\log z$ thác triển được dọc mọi đường, vì mỗi đĩa trong $U$ mang một nhánh. Vậy $\log z$ có một nhánh đơn trị trên $U$.

## Lôgarit và căn bậc hai dọc các đường

Cho $\gamma$ là một đường trong $\mathbb{C} \setminus \{0\}$ từ $a$ tới $b$, và cho $L$ là một giá trị của $\log a$. Mỗi phần tử của thác triển của $\log$ dọc $\gamma$ thỏa $e^{g} = z$, nên $g' = \frac{1}{z}$. Do đó giá trị cuối là
$$ \log b = L + \int_\gamma \frac{dz}{z} . $$ {#eq:gz-log-path}
Với một đường đóng, tích phân bằng $2\pi i \, n(\gamma, 0)$, theo chỉ số của @def:cint-index. @fig:gz-log-paths cho thấy hai đường từ $1$ tới $-1$. Hai giá trị cuối sai khác $2\pi i$, vì đường thứ nhất nối tiếp bởi đường thứ hai đi ngược đi một vòng quanh $0$.

::: figure fig:gz-log-paths {fig=n5-gz-log-paths width=0.38}
Hai đường từ $1$ tới $-1$ trong $\mathbb{C} \setminus \{0\}$: nửa trên của đường tròn đơn vị và nửa dưới (nét đứt). Thác triển của lôgarit chính dọc đường phía trên kết thúc với giá trị $i\pi$, và dọc đường phía dưới với $-i\pi$. Hai đường không đồng luân với các đầu mút cố định trong $\mathbb{C} \setminus \{0\}$.
:::

Hai đường đồng luân trong $\mathbb{C}$, nhưng phần tử của $\log$ không thể thác triển dọc các đường đi qua $0$. Vậy giả thiết của @thm:gz-monodromy không thỏa trong $\mathbb{C}$, và định lý chỉ áp dụng trong $\mathbb{C} \setminus \{0\}$, vốn không đơn liên.

Với một lũy thừa $z^\alpha = e^{\alpha \log z}$ (@def:cps-power), thác triển quanh một đường đóng nhân giá trị ban đầu với $e^{2\pi i \alpha \, n(\gamma, 0)}$. Với $\alpha = \frac12$, một vòng đổi dấu của $\sqrt z$, và hai vòng đưa nó trở lại. Với $\alpha = \frac13$ cần ba vòng. Với $\alpha$ vô tỉ các giá trị không bao giờ trở lại.

::: example ex:gz-sqrt-two-points (Một căn với hai điểm rẽ nhánh)
Cho $f(z) = \sqrt{1 - z^2}$ với $f(0) = 1$. Một vòng chỉ quanh $1$, không quanh $-1$, đổi dấu của $\sqrt{1 - z}$ nhưng không đổi dấu của $\sqrt{1 + z}$, nên nó đổi dấu của $f$. Một đường tròn lớn đi quanh cả $1$ và $-1$, và hai dấu triệt tiêu nhau. Vậy thác triển của $f$ dọc $C(0, 2)$ trở về $f$. Do đó $f$ có một nhánh đơn trị trên $\mathbb{C} \setminus [-1, 1]$, mặc dù miền này không đơn liên.
:::

## Mặt Riemann như một hình ảnh

Gom tất cả các phần tử nhận được từ $(f, D)$ bằng thác triển dọc các đường. Hai phần tử có cùng tâm có thể khác nhau, như với $\log$. Đặt mỗi phần tử phía trên đĩa của nó, và dán hai phần tử ở nơi chúng là thác triển trực tiếp của nhau. Kết quả là một mặt nằm trên mặt phẳng. Phía trên mỗi điểm có số tầng bằng số giá trị phân biệt của các thác triển. Với $\sqrt z$ có hai tầng trên $\mathbb{C} \setminus \{0\}$, cắt chéo qua nhau dọc một đường cắt. Với $\log z$ có vô hạn tầng, tạo thành một cầu thang xoắn ốc trên $\mathbb{C} \setminus \{0\}$. Trên mặt này hàm đã thác triển là đơn trị. Các mặt loại này là các mặt Riemann, được trình bày trong tập sách về hình học. Chương này chỉ dùng chúng như một hình ảnh.

::: check chk:gz-monodromy
1. Thác triển $\log z$ từ $\log 1 = 0$ dọc đường tròn $C(0, 1)$ đi hai lần ngược chiều kim đồng hồ. Nó đạt giá trị nào tại $1$?
2. Thác triển $\sqrt z$ từ $\sqrt 4 = 2$ dọc đường tròn $C(0, 4)$, một lần ngược chiều kim đồng hồ. Nó đạt giá trị nào?
3. Có thể thác triển $\sqrt{z(z - 1)}$ dọc một đường tròn chứa $0$ và $1$ và quay về với các giá trị ban đầu không?
:::
