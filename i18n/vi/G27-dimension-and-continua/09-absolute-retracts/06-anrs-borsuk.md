---
title: "Định lý mở rộng đồng luân Borsuk"
source: content/G27-dimension-and-continua/09-absolute-retracts/06-anrs-borsuk.md
source_hash: "4c634ab9"
translator: agent
reviewed_by: ""
---

Một cặp CW có tính chất mở rộng đồng luân với mọi không gian đích. Với không gian đích là một ANR, điều tương tự đúng cho mỗi tập đóng của một không gian khả mêtric.

::: theorem thm:anrs-homotopy-extension (Định lý mở rộng đồng luân Borsuk) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Cho $X$ khả mêtric, cho $A \subseteq X$ là một tập đóng và cho $Y$ là một ANR. Cho $f \colon X \to Y$ là một ánh xạ và cho $h \colon A \times I \to Y$ là một đồng luân sao cho $h(a, 0) = f(a)$ với mọi $a \in A$. Khi đó có một đồng luân $H \colon X \times I \to Y$ sao cho $H(x, 0) = f(x)$ với mọi $x \in X$ và $H = h$ trên $A \times I$.
:::

Kết quả này là **định lý mở rộng đồng luân Borsuk**. Kế hoạch của chứng minh gồm bốn bước. Tập $Z = X \times \{ 0 \} \cup A \times I$ đóng, và $f$ cùng $h$ tạo thành một ánh xạ trên tập này. Vì $Y$ là một ANR, ánh xạ này mở rộng lên một tập mở $U \supseteq Z$. Nhờ tính compact của $I$, có một tập mở $N \supseteq A$ với $N \times I \subseteq U$. Một hàm $u$ bằng $1$ trên $A$ và bằng $0$ ngoài $N$ làm thời gian chậm lại bên ngoài $A$.

::: proof
Không gian $X \times I$ khả mêtric, và $Z$ đóng trong nó vì $Z$ là hợp của hai tập đóng. Cho $g = f$ trên $X \times \{ 0 \}$ và $g = h$ trên $A \times I$. Hai ánh xạ này trùng nhau trên $A \times \{ 0 \}$, nên $g \colon Z \to Y$ liên tục (@thm:tmap-pasting). Theo @thm:anrs-ar-ae, ánh xạ $g$ mở rộng thành $G \colon U \to Y$ trên một tập mở $U$ của $X \times I$ với $Z \subseteq U$.

Với mỗi $a \in A$, tập $\{ a \} \times I$ nằm trong $U$, nên bổ đề ống (@thm:tcpt-tube) cho một tập mở $N_a \ni a$ với $N_a \times I \subseteq U$. Cho $N$ là hợp của các tập $N_a$. Khi đó $N$ mở, $A \subseteq N$ và $N \times I \subseteq U$ (@fig:anrs-borsuk).

Cố định một mêtric $d$ trên $X$ và đặt
$$ u(x) = \frac{d(x, X \setminus N)}{d(x, A) + d(x, X \setminus N)} \qquad (x \in X) . $$
Mẫu số dương, vì các tập đóng $A$ và $X \setminus N$ rời nhau. Nếu $A = \emptyset$ thì lấy $u = 0$, và nếu $N = X$ thì lấy $u = 1$. Khi đó $u \colon X \to I$ liên tục, $u = 1$ trên $A$ và $u = 0$ trên $X \setminus N$.

Đặt $H(x, s) = G(x, u(x) s)$. Điểm $(x, u(x) s)$ nằm trong $U$: với $x \in N$ là vì $N \times I \subseteq U$, và với $x \notin N$ là vì $(x, 0) \in Z$. Vậy $H$ là một ánh xạ liên tục $X \times I \to Y$. Ta có $H(x, 0) = G(x, 0) = f(x)$, và với $a \in A$ ta có $H(a, s) = G(a, s) = h(a, s)$.
:::

::: figure fig:anrs-borsuk {fig=g27-anrs-borsuk width=0.85}
Tích $X \times I$, với $X$ là một đoạn thẳng vẽ theo chiều ngang và $I$ vẽ theo chiều thẳng đứng. Tập đóng $Z = X \times \{ 0 \} \cup A \times I$ có màu đậm, tập mở $U$ mà ánh xạ mở rộng lên đó có màu xám nhạt, và ống $N \times I$ quanh $A \times I$ được tô bóng. Đường cong nét đứt là đồ thị của $u$. Phép mở rộng $H$ đi theo $G$ ở độ cao $u(x) s$, và độ cao này bằng $0$ bên ngoài $N$.
:::

Hãy so sánh với @thm:cw-hep. Ở đó cặp $(X, A)$ là một cặp CW và $Y$ là một không gian bất kỳ. Ở đây $A$ là một tập đóng bất kỳ của một không gian khả mêtric, chẳng hạn $\{ 0 \} \cup \{ 1/n : n \ge 1 \} \subseteq I$, và tập này không phải là phức con của một cấu trúc CW nào trên $I$. Cái giá phải trả là $Y$ phải là một ANR.

Chính phép co rút $r \colon W \to Y$ như trong @sec:anrs-examples cũng chỉ ra rằng các ánh xạ gần nhau vào một ANR thì đồng luân. Với một phủ mở $\mathcal{V}$ của $Y$, hai ánh xạ $f, g \colon T \to Y$ là $\mathcal{V}$-gần khi với mỗi $t \in T$ có một phần tử nào đó của $\mathcal{V}$ chứa cả $f(t)$ và $g(t)$.

::: proposition prop:anrs-close-maps (Các ánh xạ gần nhau thì đồng luân) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
Cho $Y$ là một ANR.

1. Có một phủ mở $\mathcal{V}$ của $Y$ sao cho với mỗi không gian $T$, hai ánh xạ $\mathcal{V}$-gần bất kỳ $f, g \colon T \to Y$ đều đồng luân.
2. Nếu $Y$ compact với một mêtric $d$ thì có một $\varepsilon > 0$ sao cho hai ánh xạ bất kỳ $f, g \colon T \to Y$ sao cho $d(f(t), g(t)) < \varepsilon$ với mọi $t \in T$ đều đồng luân.
:::

::: proof
Với $Y = \emptyset$, lấy $\mathcal{V} = \emptyset$ và $\varepsilon = 1$. Trái lại, như trong chứng minh của @prop:anrs-locally-contractible, lấy $Y \subseteq W \subseteq C$ với một phép co rút $r \colon W \to Y$, trong đó $j$ là phép đẳng cự của @thm:anrs-ar-ae cho mêtric $d$. Với mỗi $y \in Y$, chọn $\varepsilon_y > 0$ với $B_C(y, \varepsilon_y) \subseteq W$, và cho $V_y = Y \cap B_C(y, \varepsilon_y)$.

*Phần 1.* Cho $\mathcal{V} = (V_y)_{y \in Y}$. Nếu $f(t)$ và $g(t)$ nằm trong $V_y$ thì đoạn thẳng nối chúng nằm trong quả cầu lồi $B_C(y, \varepsilon_y) \subseteq W$. Vậy $H(t, s) = r((1 - s) f(t) + s g(t))$ được xác định, và nó liên tục vì là hợp của các ánh xạ. Nó là một đồng luân từ $r \circ f = f$ tới $r \circ g = g$.

*Phần 2.* Vì $Y$ compact, phủ $\mathcal{V}$ có một số Lebesgue $\varepsilon > 0$ (@thm:cpt-lebesgue-number). Nếu $d(f(t), g(t)) < \varepsilon$ thì tập $\{ f(t), g(t) \}$ có đường kính nhỏ hơn $\varepsilon$, nên nó nằm trong một phần tử của $\mathcal{V}$. Bây giờ hãy áp dụng phần 1.
:::

::: check chk:anrs-borsuk
1. Cho $Y$ là một ANR, $A \subseteq X$ là một tập đóng và $f, f' \colon A \to Y$ là hai ánh xạ đồng luân. Chỉ ra rằng nếu $f$ mở rộng được lên $X$ thì $f'$ cũng mở rộng được lên $X$.
2. Trong chứng minh, vì sao $u$ phải bằng $0$ bên ngoài $N$?
3. Phần 2 của @prop:anrs-close-maps cho số $\varepsilon$ nào với $Y = S^1 \subseteq \mathbb{R}^2$ và khoảng cách của $\mathbb{R}^2$, nếu bạn dùng đoạn thẳng và $x \mapsto x / |x|$ thay cho $r$?
:::
