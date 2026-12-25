---
title: "Phép hạ xuống Galois"
source: content/G13-schemes/11-flat-morphisms/09-flm-galois.md
source_hash: "b2b80115"
translator: agent
reviewed_by: ""
---

## Tác động nửa tuyến tính

Cho $L/K$ là một mở rộng Galois hữu hạn của các trường với [[galois-group|nhóm Galois]] $G$. Ánh xạ $K \to L$ là phẳng trung thành, nên @thm:flm-descent áp dụng được. Trong trường hợp này, một dữ liệu hạ xuống là một tác động của nhóm $G$.

Một *tác động nửa tuyến tính* của $G$ lên một $L$-không gian vectơ $V$ là một tác động của $G$ lên nhóm cộng của $V$ với
$$ s(cv) = s(c)s(v) \qquad (s \in G,\ c \in L,\ v \in V) . $$ {#eq:flm-semilinear}
Chẳng hạn, $G$ tác động lên $L \otimes_K W$ với một $K$-không gian vectơ $W$, bởi $s(c \otimes w) = s(c) \otimes w$. Tập $V^G$ các vectơ được cố định bởi mọi $s \in G$ là một $K$-không gian con của $V$.

Từ điển là như sau. Ánh xạ $L \otimes_K L \to \prod_{s \in G} L$, $a \otimes b \mapsto (s(a)b)_s$, là một đẳng cấu theo @thm:ftgt-dedekind. Vậy một ánh xạ $L \otimes_K L$-tuyến tính $\varphi : V \otimes_K L \to L \otimes_K V$ là một họ các ánh xạ cộng tính $\varphi_s : V \to V$ với $\varphi_s(cv) = s(c)\varphi_s(v)$, và điều kiện đối chu trình trở thành $\varphi_{st} = \varphi_s\varphi_t$. Đây là một tác động nửa tuyến tính. Ta đưa ra một chứng minh trực tiếp.

::: theorem thm:flm-galois (Phép hạ xuống Galois cho các không gian vectơ) {lean="none: Mathlib không có phép giáng Galois cho các không gian vectơ"}
Cho $V$ là một $L$-không gian vectơ với số chiều bất kỳ cùng với một tác động nửa tuyến tính của $G$. Khi đó
$$ \lambda : L \otimes_K V^G \to V, \qquad c \otimes v \mapsto cv $$ {#eq:flm-galois}
là một đẳng cấu của các $L$-không gian vectơ, và nó tương thích với các tác động của $G$. Nói riêng, $\dim_K V^G = \dim_L V$.
:::

::: proof
*Đơn ánh.* Ta chứng minh rằng các vectơ của $V^G$ độc lập trên $K$ thì độc lập trên $L$. Giả sử không phải vậy. Lấy một hệ thức $c_1v_1 + \dots + c_rv_r = 0$ với các $v_i \in V^G$ độc lập trên $K$, với các $c_i \in L$ không phải tất cả đều là $0$, và với $r$ nhỏ nhất có thể. Khi đó mọi $c_i \neq 0$, và ta có thể lấy $c_1 = 1$. Với $s \in G$, ta áp dụng $s$ rồi trừ đi. Điều này cho $\sum_{i \ge 2} (s(c_i) - c_i)v_i = 0$. Hệ thức này ngắn hơn, nên $s(c_i) = c_i$ với mọi $i$ và $s$. Do đó $c_i \in K$, trái với tính độc lập trên $K$.

*Toàn ánh.* Cho $G = \{s_1, \dots, s_n\}$, và cho $c_1, \dots, c_n$ là một cơ sở của $L$ trên $K$. Với $v \in V$, các vectơ
$$ w_i = \sum_{j = 1}^{n} s_j(c_iv) = \sum_{j = 1}^{n} s_j(c_i)s_j(v) $$
nằm trong $V^G$. Ma trận $(s_j(c_i))_{i,j}$ là khả nghịch. Thật vậy, một hệ thức $\sum_j a_js_j(c_i) = 0$ với mọi $i$ sẽ cho $\sum_j a_js_j = 0$ trên $L$, và theo [[independence-of-characters|tính độc lập của các đặc trưng]], mọi $a_j$ đều là $0$ (@thm:ftgt-dedekind). Vậy mỗi $s_j(v)$ là một tổ hợp tuyến tính của các $w_i$ với các hệ số trong $L$. Một trong các $s_j$ là phần tử đơn vị, nên $v$ nằm trong ảnh của $\lambda$.

Tính tương thích là @eq:flm-semilinear với $v \in V^G$.
:::

Vậy $W \mapsto L \otimes_K W$ và $V \mapsto V^G$ là nghịch đảo của nhau, sai khác một đẳng cấu. Đây là **phép hạ xuống Galois**.

::: example ex:flm-real-structure (Hai ánh xạ nửa tuyến tính trên mặt phẳng phức)
Cho $K = \mathbb{R}$, $L = \mathbb{C}$ và $V = \mathbb{C}^2$. Một tác động của $G$ được cho bởi một ánh xạ $\sigma$ với $\sigma(cv) = \bar{c}\sigma(v)$ và $\sigma^2 = \operatorname{id}$.

Với $\sigma(z, w) = (\bar{w}, \bar{z})$, các vectơ cố định là $(z, \bar{z})$ với $z \in \mathbb{C}$. Chúng tạo thành một mặt phẳng thực với cơ sở $(1, 1)$, $(i, -i)$, và đây cũng là một cơ sở phức của $\mathbb{C}^2$. Đây là một cấu trúc thực trên $\mathbb{C}^2$ khác với cấu trúc chuẩn $\mathbb{R}^2$.

Ánh xạ $j(z, w) = (-\bar{w}, \bar{z})$ cũng là nửa tuyến tính, nhưng $j^2 = -\operatorname{id}$. Vậy nó không phải là một tác động của $G$, và vectơ cố định duy nhất của nó là $0$. Nhưng trên các *đường thẳng* trong $\mathbb{C}^2$, bình phương của $j$ là ánh xạ đồng nhất. Điều này sẽ cho một đường cong không có điểm thực.
:::

## Các dạng của một lược đồ

Một **dạng của một lược đồ** $X$ trên $K$, đối với mở rộng $L/K$, là một lược đồ $Y$ trên $K$ sao cho $Y_L$ và $X_L$ đẳng cấu trên $L$. Hai lược đồ khác nhau trên $K$ có thể trở thành như nhau trên $L$, và nhóm $G$ thấy được sự khác nhau. Nó tác động lên $Y_L = Y \times_{\operatorname{Spec} K} \operatorname{Spec} L$ qua nhân tử thứ hai. Với $s \in G$, cho $\rho_s$ là tự đẳng cấu của $Y_L$ đến từ $s^{-1} : L \to L$. Khi đó $\rho_{st} = \rho_s\rho_t$.

::: proposition prop:flm-galois-morphisms (Các cấu xạ hạ xuống được) {lean="none: chứng minh cần phép giáng Galois cho các không gian vectơ, mà Mathlib không có"}
Cho $X$ và $Y$ là các lược đồ trên $K$. Phép đổi cơ sở $f \mapsto f_L$ là một song ánh từ tập các cấu xạ $X \to Y$ trên $K$ đến tập các cấu xạ $g : X_L \to Y_L$ trên $L$ với $g\rho_s = \rho_sg$ với mọi $s \in G$.
:::

::: proof
Cho $q : X_L \to X$ là phép chiếu. Theo @eq:fpr-base-change, một cấu xạ $g : X_L \to Y_L$ trên $L$ cũng là một cấu xạ $g' : X_L \to Y$ trên $K$. Điều kiện đặt lên $g$ có nghĩa là $g'\rho_s = g'$ với mọi $s$. Ta phải chứng minh rằng một $g'$ như vậy là $f \circ q$ với đúng một $f : X \to Y$.

Cho $\operatorname{Spec} R \subseteq X$ là mở và $R' = R \otimes_K L$. Khi đó $R = (R')^G$, vì ta có thể viết các phần tử của $R'$ theo một cơ sở của $R$ trên $K$. Cấu xạ $q$ là hữu hạn và toàn ánh, nên nó đóng (@prop:mph-finite-closed). Các thớ của nó là các quỹ đạo của $G$. Thật vậy, cho $\mathfrak{P}, \mathfrak{P}'$ là các iđêan nguyên tố của $R'$ trên cùng một iđêan nguyên tố của $R$. Với $a \in \mathfrak{P}'$, tích $\prod_s s(a)$ nằm trong $\mathfrak{P}' \cap R \subseteq \mathfrak{P}$, nên $a$ nằm trong một trong các iđêan nguyên tố $s(\mathfrak{P})$. Theo bổ đề tránh iđêan nguyên tố (@prop:kpit-avoidance), $\mathfrak{P}' \subseteq s(\mathfrak{P})$ với một $s$, và hai iđêan nguyên tố này bằng nhau theo @prop:intx-incomparability.

Vậy $g'$ là hằng trên các thớ của $q$. Có duy nhất một ánh xạ tập hợp $f$ với $g' = fq$, và nó liên tục vì $q$ là đóng và toàn ánh. Nếu $h$ là một hàm trên một tập mở $W \subseteq Y$ thì kéo lùi của nó lên $q^{-1}(f^{-1}(W))$ được cố định bởi $G$, nên nó là một hàm trên $f^{-1}(W)$. Các ánh xạ trên các thớ của bó là địa phương, vì hợp thành của chúng với các đồng cấu địa phương của $q$ là các ánh xạ của $g'$. Điều này làm cho $f$ trở thành một cấu xạ của các lược đồ, cấu xạ duy nhất với $g' = fq$.
:::

Nếu $g$ là một đẳng cấu thì $g^{-1}$ cũng giao hoán với các $\rho_s$, nên $f$ là một đẳng cấu. Do đó một dạng của $X$ được xác định, sai khác một đẳng cấu, bởi tác động của $G$ lên $X_L$ mà nó cho.

## Một đường conic không có điểm thực

::: example ex:flm-conic (Hai dạng của đường thẳng xạ ảnh)
Cho $Q \subseteq \mathbb{P}^2_{\mathbb{R}}$ là đường conic $x^2 + y^2 + z^2 = 0$. Nó không có điểm thực nào, nên nó không đẳng cấu với $\mathbb{P}^1_{\mathbb{R}}$. Trên $\mathbb{C}$ ta có cấu xạ
$$ \mathbb{P}^1_{\mathbb{C}} \to Q_{\mathbb{C}}, \qquad (u : v) \mapsto \bigl(u^2 - v^2 : 2uv : i(u^2 + v^2)\bigr) , $$ {#eq:flm-conic}
vì $(u^2 - v^2)^2 + (2uv)^2 = (u^2 + v^2)^2$. Ba dạng này là một cơ sở của các dạng bậc $2$. Vậy đây là một phép nhúng đóng vào mặt phẳng, như trong @ex:lbd-twisted-cubic, và ảnh của nó là đường cong nguyên $Q_{\mathbb{C}}$. Do đó lược đồ $Q$ là một dạng của lược đồ $\mathbb{P}^1_{\mathbb{R}}$.

Phép liên hợp phức trên $Q_{\mathbb{C}}$ là gì theo các tọa độ $u, v$? Nếu ta đặt $(-\bar{v}, \bar{u})$ thay cho $(u, v)$ trong @eq:flm-conic thì ta được
$$ (\bar{v}^2 - \bar{u}^2 : -2\bar{u}\bar{v} : i(\bar{u}^2 + \bar{v}^2)) = (\bar{u}^2 - \bar{v}^2 : 2\bar{u}\bar{v} : -i(\bar{u}^2 + \bar{v}^2)) , $$
điểm liên hợp. Vậy phép liên hợp là $(u : v) \mapsto (-\bar{v} : \bar{u})$. Đây là ánh xạ $j$ của @ex:flm-real-structure trên các đường thẳng. Theo tọa độ $c = u/v$, nó là $c \mapsto -1/\bar{c}$.
:::

Trên mặt cầu các số phức, $c \mapsto -1/\bar{c}$ là ánh xạ xuyên tâm đối (@fig:flm-conic). Nó không có điểm bất động nào, và điều này một lần nữa cho thấy rằng $Q$ không có điểm thực. Với $\mathbb{P}^1_{\mathbb{R}}$, phép liên hợp là $c \mapsto \bar{c}$, một phép phản xạ của mặt cầu với một đường tròn các điểm bất động. Trong cả hai trường hợp, một điểm đóng của đường cong là một quỹ đạo của phép liên hợp: một điểm bất động, hoặc một cặp điểm với trường thặng dư $\mathbb{C}$. Không có dạng thứ ba nào của lược đồ $\mathbb{P}^1_{\mathbb{R}}$ đối với mở rộng $\mathbb{C}$ (@exr:flm-real-forms).

::: figure fig:flm-conic {fig=g13-flm-conic width=0.9}
Phép liên hợp phức trên mặt cầu các điểm phức. Bên trái: với đường conic $x^2 + y^2 + z^2 = 0$, nó là ánh xạ xuyên tâm đối, và mỗi điểm đều bị di chuyển. Bên phải: với $\mathbb{P}^1_{\mathbb{R}}$, nó là một phép phản xạ, và các điểm của một đường tròn là bất động. Các chấm rỗng nằm ở mặt sau của mặt cầu.
:::

::: check chk:flm-galois
1. Chứng minh rằng $\sigma(z) = i\bar{z}$ là một tác động nửa tuyến tính của nhóm Galois lên $\mathbb{C}$. Tìm các vectơ cố định.
2. Cho $X$ là hai bản sao của $\operatorname{Spec} \mathbb{R}$. Tìm một dạng của lược đồ $X$ đối với mở rộng $\mathbb{C}$ không đẳng cấu với $X$. Tác động lên hai điểm là gì?
3. Đường conic $x^2 + y^2 = z^2$ trên $\mathbb{R}$ đẳng cấu với $Q$ hay với $\mathbb{P}^1_{\mathbb{R}}$?
4. Trong @eq:flm-galois, cho $G$ tác động lên $V = L^n$ bởi $s(c_1, \dots, c_n) = (c_1, \dots, c_n)$. Vì sao định lý không áp dụng được khi $L \neq K$?
:::
