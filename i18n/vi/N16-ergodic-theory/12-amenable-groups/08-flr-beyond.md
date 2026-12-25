---
title: "Vượt ra ngoài một ánh xạ"
source: content/N16-ergodic-theory/12-amenable-groups/08-flr-beyond.md
source_hash: "0f7316a4"
translator: agent
reviewed_by: ""
---

Bây giờ ta thấy một tác động của $\mathbb{Z}^2$ là trộn, mặc dù ba tập ở cách xa nhau vẫn có thể phụ thuộc nhau. Năm 1949 Rokhlin hỏi liệu điều này có thể xảy ra với một ánh xạ không, và câu hỏi vẫn còn mở vào năm 2006 [@delarue2006b].

## Tác động của Ledrappier

Tô mỗi điểm của $\mathbb{Z}^2$ bằng $0$ hoặc $1$ sao cho mỗi tam giác nhỏ có tổng chẵn: $X$ là tập các $x \in \{0, 1\}^{\mathbb{Z}^2}$ mà $x_{i,j} + x_{i+1,j} + x_{i,j+1}$ chẵn với mọi $i, j$ (@fig:flr-ledrappier). Hai bit của một tam giác cho bit thứ ba. Hàng $j + 1$ được suy ra từ hàng $j$, nên các bit $x_{i,0}$ với $i \in \mathbb{Z}$ xác định mọi hàng ở phía trên. Nếu ta biết hàng $j + 1$, thì một bit $x_{0,j}$ cho cả hàng $j$, về bên phải và về bên trái. Vậy các bit $x_{0,j}$ với $j < 0$ xác định các hàng ở phía dưới. Các bit $x_{i,0}$ và $x_{0,j}$ này là các bit *tự do*: mỗi cách chọn chúng cho đúng một điểm của $X$. Gọi $\mu$ là xác suất trên $X$ mà với nó các bit tự do là độc lập và cân đối. Các phép dịch $(T_ux)_v = x_{u+v}$ đưa $X$ lên chính nó.

Bây giờ ta dịch các tổng của các bit sang ngôn ngữ đại số. Gọi $\mathbb{F}_2$ là trường gồm các phần tử $0$ và $1$, và gọi $\mathbb{F}_2(a)$ là trường các hàm hữu tỉ của một biến $a$. Ta gán cho vị trí $u = (i, j)$ giá trị $p_u = a^i(1 + a)^j$. Với một tập hữu hạn $S \subset \mathbb{Z}^2$ gọi $p_S \in \mathbb{F}_2(a)$ là tổng của các $p_u$ với $u \in S$, và gọi $\varphi_S(x)$ là tổng của các $x_u$ với $u \in S$ theo modulo $2$. Với tam giác nhỏ tại gốc tọa độ, tổng là $1 + a + (1 + a) = 0$.

::: lemma lem:flr-ledrappier-sums (Tổng của các bit)
Nếu $p_S = 0$, thì $\varphi_S = 0$ trên $X$. Nếu $p_S \ne 0$, thì $\varphi_S$ nhận mỗi giá trị $0$ và $1$ với xác suất $\frac12$.
:::

::: proof
Mỗi bit $x_u$ là một tổng modulo $2$ của hữu hạn bit tự do. Ta tìm được tổng này bằng cách dùng nhiều lần quy tắc $x_{i,j} + x_{i+1,j} + x_{i,j+1} = 0$. Các giá trị thỏa mãn cùng quy tắc ấy, $p_{i,j} + p_{i+1,j} + p_{i,j+1} = 0$. Vậy có một tập hữu hạn $W$ các vị trí tự do với $\varphi_S = \varphi_W$ trên $X$ và $p_S = p_W$.

Giá trị của các vị trí tự do là $a^i$ với $i \in \mathbb{Z}$ và $(1 + a)^j$ với $j < 0$. Không có tổng nào của một hay nhiều (hữu hạn) giá trị khác nhau trong số này bằng $0$. Nếu có một lũy thừa $(1 + a)^j$ với $j < 0$ xuất hiện, thì tổng có một cực điểm tại $a = 1$. Nếu không, thì nó là một tổng của các lũy thừa khác nhau của $a$. Vậy $p_W = 0$ khi và chỉ khi $W$ rỗng. Trong trường hợp này $\varphi_W = 0$. Nếu $W$ khác rỗng, thì $\varphi_W$ là một tổng modulo $2$ của các bit cân đối độc lập, nên nó là một bit cân đối.
:::

::: proposition prop:flr-ledrappier (Ledrappier)
Các phép dịch $T_u$ trên $X$ là một tác động của $\mathbb{Z}^2$ bảo toàn $\mu$, và tác động này là trộn. Với $A = \{ x \in X : x_{0,0} = 0 \}$ và mọi $n \ge 0$ ta có
$$ \mu \big( A \cap T_{(2^n, 0)}^{-1}A \cap T_{(0, 2^n)}^{-1}A \big) = \frac14 , \qquad \text{nhưng} \qquad \mu(A)^3 = \frac18 . $$ {#eq:flr-quarter}
Vậy tác động này không *trộn bậc $3$*: muốn thế thì độ đo của $A \cap T_u^{-1}B \cap T_v^{-1}C$ phải dần tới $\mu(A)\mu(B)\mu(C)$ với mọi tập, khi $u$, $v$ và $u - v$ rời khỏi mỗi tập hữu hạn.
:::

::: proof
*Các bit ở nhiều vị trí.* Cho $u_1, \dots, u_m$ là các vị trí mà mỗi tập con khác rỗng $S$ của chúng có $p_S \ne 0$. Ta khẳng định rằng các bit $x_{u_1}, \dots, x_{u_m}$ là độc lập và cân đối. Cho $e \in \{0, 1\}^m$. Hàm chỉ thị của $x_{u_k} = e_k$ là $\frac12(1 + (-1)^{x_{u_k} + e_k})$. Ta nhân $m$ hàm này với nhau và lấy tích phân. Theo bổ đề, mọi số hạng ứng với một tập con khác rỗng cho $0$, và còn lại $2^{-m}$. Đó là điều khẳng định.

*Các phép dịch bảo toàn $\mu$.* Cho $w_1, \dots, w_m$ là các vị trí tự do và $u = (i, j)$. Với một tập khác rỗng $S$ gồm một số trong các vị trí này, tập $S + u$ có giá trị $a^i(1 + a)^jp_S \ne 0$. Các bit của $T_ux$ tại các vị trí tự do là các bit của $x$ tại $w_k + u$. Vậy chúng lại là độc lập và cân đối. Các bit tự do xác định điểm, nên phân phối của $T_ux$ là $\mu$.

*Tính trộn.* Đặt $\chi_S = (-1)^{\varphi_S}$. Theo bổ đề, $\int \chi_S \, d\mu$ là $1$ khi $p_S = 0$ và là $0$ khi $p_S \ne 0$. Lấy các tập hữu hạn $S$ và $S'$ và $u = (i, j)$. Hàm $\chi_S \cdot \chi_{S'} \circ T_u$ là $(-1)^{\varphi_S + \varphi_{S' + u}}$, nên tích phân của nó là $1$ nếu $p_S = a^i(1 + a)^j p_{S'}$, và là $0$ nếu không. Nếu $p_S$ hoặc $p_{S'}$ bằng $0$, thì tích phân này là $\int \chi_S \, d\mu \int \chi_{S'} \, d\mu$ với mọi $u$. Nếu cả hai khác $0$, thì phương trình này có không quá một nghiệm $(i, j)$, vì $a^i(1 + a)^j = 1$ chỉ khi $i = j = 0$. Vậy với mọi $u$, ngoại trừ không quá một, tích phân này là $0 = \int \chi_S \, d\mu \int \chi_{S'} \, d\mu$. Hàm chỉ thị của các tập chỉ phụ thuộc vào hữu hạn bit là tổ hợp tuyến tính của các hàm $\chi_S$. Với @lem:wmx-pi-dense ta được @eq:flr-mixing cho mọi tập, như trong chứng minh của @prop:flr-bernoulli.

*Ba tập.* Trong $\mathbb{F}_2(a)$ ta có $(1 + a)^2 = 1 + a^2$, nên $(1 + a)^{2^n} = 1 + a^{2^n}$. Do đó các vị trí $(0, 0)$, $(2^n, 0)$ và $(0, 2^n)$ có các giá trị $1$, $a^{2^n}$ và $1 + a^{2^n}$ với tổng $0$. Theo bổ đề ta có
$$ x_{0,0} + x_{2^n,0} + x_{0,2^n} \text{ chẵn với mọi } x \in X . $$ {#eq:flr-big-triangle}
Vậy tập trong @eq:flr-quarter được cho bởi $x_{0,0} = 0$ và $x_{2^n,0} = 0$. Hai bit này độc lập và cân đối, vì $1$, $a^{2^n}$ và $1 + a^{2^n}$ đều khác $0$. Độ đo là $\frac14$.
:::

::: figure fig:flr-ledrappier {fig=n16-flr-ledrappier width=0.7}
Một hình vuông cạnh $64$ trong một điểm của hệ Ledrappier. Các bit $1$ có màu đậm. Tại các đỉnh của tam giác cạnh $16$ tổng là chẵn. Điều này cũng đúng với mỗi tam giác dạng này có cạnh $2^n$, tại mỗi vị trí.
:::

Ledrappier tìm ra tác động này năm 1978 [@ledrappier1978]. Một hình vuông $n \times n$ của $x$ được xác định bởi $2n - 1$ trong số $n^2$ bit của nó (@exr:flr-ledrappier-patterns). Vậy lượng thông tin của nó tính trên mỗi điểm gần như bằng không.

## Bốn định lý không có chứng minh

Không chứng minh nào trong tập này dùng các kết quả này. Kết quả thứ nhất được suy ra từ sự quay lại của các ánh xạ giao hoán (@exr:fmr-commuting).

::: theorem thm:flr-szemeredi-zd (Furstenberg và Katznelson, phát biểu không chứng minh)
Cho $E \subseteq \mathbb{Z}^d$, và giả sử với một $\delta > 0$ nào đó có các hình lập phương $c + [0, N)^d$ với $N$ lớn tùy ý chứa ít nhất $\delta N^d$ điểm của $E$. Khi đó với mỗi tập hữu hạn $V \subset \mathbb{Z}^d$ có $c \in \mathbb{Z}^d$ và $n \ge 1$ sao cho $c + nv \in E$ với mọi $v \in V$ [@furstenbergkatznelson1978].
:::

Với một phân hoạch hữu hạn $\xi$ của $X$ và một tập hữu hạn $F \subseteq \Gamma$, gọi $\xi^F$ là phân hoạch mịn chung của các phân hoạch $T_g^{-1}\xi$ với $g \in F$. Khi $\Gamma = \mathbb{Z}$ và $F = [0, n)$, đó là $\xi_0^{n-1}$ trong Chương 8.

::: theorem thm:flr-entropy (Ornstein và Weiss, phát biểu không chứng minh)
Cho $\Gamma$ là một nhóm amenable đếm được vô hạn.

1. Với mỗi tác động bảo toàn một độ đo xác suất, và mỗi phân hoạch hữu hạn $\xi$, giới hạn $h(\xi) = \lim_n \frac{1}{\lvert F_n \rvert} H(\xi^{F_n})$ tồn tại cho mỗi dãy Følner. Nó không phụ thuộc vào dãy này [@ornsteinweiss1987].
2. Lấy hai phân phối hữu hạn $p$ và $q$ có cùng entropy $H(p) = H(q)$. Các phép dịch trên các cách tô màu độc lập của $\Gamma$ với các phân phối $p$ và $q$ là đẳng cấu với nhau [@ornsteinweiss1987].
:::

Với một nhóm $\Gamma$ như vậy, một nhân tử không thể có entropy lớn hơn entropy của hệ, giống như với một ánh xạ (@prop:kse-invariant). Với nhóm tự do, phép dịch với hai màu có xác suất bằng nhau nhận phép dịch với bốn màu có xác suất bằng nhau làm một nhân tử [@ornsteinweiss1987].

Bowen tìm ra một entropy cho một lớp nhóm rộng hơn. Một nhóm đếm được $\Gamma$ là *sofic* nếu điều sau đúng với mỗi tập hữu hạn $K \subseteq \Gamma$ và mỗi $\varepsilon > 0$. Có một tập hữu hạn khác rỗng $D$ và các hoán vị $\sigma_g$ của $D$ với $g \in \Gamma$ mà với chúng có ít nhất $(1 - \varepsilon)\lvert D \rvert$ điểm $v \in D$ thỏa mãn cả hai điều kiện sau. Thứ nhất, $\sigma_g\sigma_hv = \sigma_{gh}v$ với mọi $g, h \in K$. Thứ hai, $\sigma_gv \ne \sigma_hv$ với mọi $g \ne h$ trong $K$. Các nhóm amenable và các nhóm tự do là sofic.

::: theorem thm:flr-sofic (Bowen, phát biểu không chứng minh)
Cho $\Gamma$ là một nhóm sofic đếm được, và cho $p$ và $q$ là hai phân phối hữu hạn. Nếu các phép dịch trên các cách tô màu độc lập của $\Gamma$ với các phân phối $p$ và $q$ là đẳng cấu với nhau, thì $H(p) = H(q)$ [@bowenl2010, Theorem 1.1].
:::

Vậy với nhóm tự do, phép dịch với hai màu có xác suất bằng nhau và phép dịch với bốn màu có xác suất bằng nhau không đẳng cấu với nhau.

Định lý cuối cùng chỉ còn quan tâm tới các quỹ đạo.

::: theorem thm:flr-orbits (Dye, Ornstein và Weiss, phát biểu không chứng minh)
Cho $\Gamma$ và $\Lambda$ là các nhóm amenable đếm được vô hạn. Cho mỗi nhóm tác động một cách ergodic lên một không gian chuẩn không có nguyên tử và bảo toàn độ đo xác suất của không gian đó. Giả sử thêm rằng hầu mọi điểm không bị cố định bởi bất kỳ $T_g$ nào với $g \ne 1$. Khi đó có một phép đẳng cấu giữa hai không gian độ đo, sai khác các tập có độ đo không. Phép đẳng cấu này đưa hầu mọi quỹ đạo của $\Gamma$ lên một quỹ đạo của $\Lambda$ [@dye1959; @ornsteinweiss1980].
:::

Vậy các quỹ đạo của một phép quay vô tỉ và của một phép dịch Bernoulli trông giống nhau.

::: check chk:flr-beyond
1. Tính hàng $j = 1$ và hàng $j = 2$ của một điểm của $X$ từ hàng $j = 0$. Ba bit nào cho thấy trường hợp $n = 1$ của @eq:flr-big-triangle?
2. Độ đo của tập trong @eq:flr-quarter có còn là $\frac14$ không nếu ta thay $2^n$ bởi $3$?
:::
