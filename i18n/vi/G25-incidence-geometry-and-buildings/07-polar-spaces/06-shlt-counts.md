---
title: "Đếm"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/06-shlt-counts.md
source_hash: "24790d68"
translator: agent
reviewed_by: ""
---

Bây giờ ta quay lại các dạng. Trên một trường hữu hạn, ta đếm các điểm kỳ dị và các không gian con hoàn toàn kỳ dị tối đại. Phương pháp là quy nạp. Ta tách ra một mặt phẳng sinh bởi hai vectơ kỳ dị, và phần còn lại của không gian mang một dạng cùng loại với hạng nhỏ hơn một đơn vị. Trong mục này, $V$, $F$ và dạng là như trong một trong các trường hợp (a), (b), (c) của @sec:shlt-forms. Nhưng ta cho phép mọi giá trị của $r$, kể cả $r = 0$ và $r = 1$.

## Tách ra một mặt phẳng

::: lemma lem:shlt-split (Tách ra một mặt phẳng hyperbolic) {lean="none: this library has not stated it yet"}
Giả sử $x \ne 0$ là một vectơ kỳ dị. Khi đó có một vectơ kỳ dị $y$ với $B(x, y) = 1$. Với mỗi $y$ như vậy, đặt $P = \langle x, y \rangle$ và $W = P^\perp$. Khi đó:

1. $V = P \oplus W$, và $x^\perp = \langle x \rangle \oplus W$;
2. thu hẹp của dạng lên $W$ cùng loại với dạng trên $V$, và thu hẹp đó thỏa cùng điều kiện (a), (b) hoặc (c);
3. số chiều lớn nhất của một không gian con hoàn toàn kỳ dị của $W$ là $r - 1$.
:::

::: proof
Vectơ $y$ đến từ chứng minh P3 trong @thm:shlt-forms, là chứng minh không dùng $r \ge 2$. Đặt $\varepsilon = B(y, x)$. Khi đó $\varepsilon = -1$ trong trường hợp (a) và $\varepsilon = 1$ trong các trường hợp (b) và (c). Ngoài ra $B(x, x) = B(y, y) = 0$.

1. Với $v \in V$, đặt $\beta = B(x, v)$ và $\alpha = B(y, v) / \varepsilon$. Khi đó $w = v - \alpha x - \beta y$ có $B(x, w) = \beta - \beta = 0$ và $B(y, w) = B(y, v) - \alpha \varepsilon = 0$. Vậy $w \in W$ và $V = P + W$. Nếu $\alpha x + \beta y \in W$, thì $B(x, \alpha x + \beta y) = \beta = 0$ và $B(y, \alpha x) = \alpha \varepsilon = 0$. Vậy $P \cap W = 0$. Một vectơ $\alpha x + \beta y + w$ nằm trong $x^\perp$ khi và chỉ khi $\beta = 0$.
2. Nếu $w \in W$ có $B(w, W) = 0$, thì cũng có $B(w, P) = 0$, nên $B(w, V) = 0$. Trong các trường hợp (a) và (b), điều này cho $w = 0$. Trong trường hợp (c), một vectơ $w \ne 0$ với $B(w, V) = 0$ có $Q(w) \ne 0$. Vậy điều kiện đúng trên $W$.
3. Giả sử $U'$ là một không gian con hoàn toàn kỳ dị của $W$. Khi đó $\langle x \rangle \oplus U'$ là hoàn toàn kỳ dị, vì $x \perp W$ và, trong trường hợp (c), $Q(\alpha x + u) = \alpha^2 Q(x) + \alpha B(x, u) + Q(u) = Q(u)$. Ngược lại, giả sử $U$ là hoàn toàn kỳ dị có số chiều $r$. Các vectơ $u \in U$ với $B(x, u) = 0$ tạo thành một không gian con có số chiều ít nhất $r - 1$, và cùng với $x$, các vectơ này sinh ra một không gian con hoàn toàn kỳ dị $U_1$. Nếu $x \in U$, thì $U_1 = U$. Nếu $x \notin U$, thì $\dim U_1 \ge (r - 1) + 1$. Trong cả hai trường hợp, $\dim U_1 = r$, vì $r$ là số chiều lớn nhất. Gọi $\pi : x^\perp \to W$ là phép chiếu dọc theo $\langle x \rangle$. Với $u = \alpha x + w$ trong $x^\perp$, ta có $Q(u) = Q(w)$ trong trường hợp (c) và $B(u, u') = B(w, w')$ với $u' = \alpha' x + w'$. Vậy $\pi(U_1)$ là hoàn toàn kỳ dị. Số chiều của $\pi(U_1)$ là $r - 1$, vì $x \in U_1$ sinh ra hạt nhân của $\pi$ trên $U_1$.
:::

Không gian con $P$ là một mặt phẳng hyperbolic: trong cơ sở $x, y$, dạng là $x_1 y_1$ trong trường hợp (c). Ta áp dụng bổ đề $r$ lần. Điều này cho
$$ V = P_1 \oplus P_2 \oplus \dots \oplus P_r \oplus W_0, $$
trong đó các hạng tử trực giao với nhau, mỗi $P_i$ là một mặt phẳng hyperbolic, và $W_0$ mang một dạng cùng loại không có vectơ kỳ dị nào khác $0$. Vậy $m = 2r + \dim W_0$. Các đường thẳng đi qua điểm $\langle x \rangle$ tương ứng với các điểm kỳ dị $\langle w \rangle$ của $W$, theo $\langle w \rangle \mapsto \langle x, w \rangle$. Vậy $W$ là một mô hình của phần dư của $\langle x \rangle$ trong @prop:shlt-residue, và phép quy nạp dưới đây là một phép quy nạp theo các phần dư.

## Phần không đẳng hướng trên một trường hữu hạn

Trên $\mathbb{F}_q$, không gian $W_0$ nhỏ. Với các dạng thay phiên, $W_0 = 0$, vì mỗi vectơ đều kỳ dị. Với các dạng toàn phương, ta cần một bổ đề. Bổ đề này dùng hai sự kiện về $\mathbb{F}_q$. Với $a \in \mathbb{F}_q$, ta có $a^{q - 1} = 1$ nếu $a \ne 0$, vì nhóm $\mathbb{F}_q^\times$ có cấp $q - 1$. Và với $0 \le k < q - 1$, ta có
$$ \sum_{t \in \mathbb{F}_q} t^k = 0, $$ {#eq:shlt-power-sum}
với $0^0 = 1$. Với $k = 0$, tổng là $q = 0$. Với $0 < k < q - 1$, số hạng ứng với $t = 0$ là $0$, nên tổng là tổng $S$ lấy trên $\mathbb{F}_q^\times$. Giả sử $g$ sinh ra nhóm cyclic $\mathbb{F}_q^\times$ (@prop:ffld-generators). Khi đó $g^k \ne 1$. Phép nhân với $g$ hoán vị $\mathbb{F}_q^\times$, nên $S$ thỏa $g^k S = S$, và $S = 0$.

::: lemma lem:shlt-three-variables (Ba biến có một không điểm) {lean="none: this library has not stated it yet"}
Mỗi dạng toàn phương trên $\mathbb{F}_q^3$ có một không điểm $x \ne 0$.
:::

::: proof
Gọi $N$ là số các $x \in \mathbb{F}_q^3$ với $Q(x) = 0$, và gọi $p$ là đặc số. Theo sự kiện thứ nhất, $1 - Q(x)^{q - 1}$ bằng $1$ nếu $Q(x) = 0$ và bằng $0$ trong trường hợp ngược lại. Vậy trong $\mathbb{F}_q$,
$$ N \cdot 1 = \sum_{x} \big( 1 - Q(x)^{q - 1} \big) = q^3 - \sum_x Q(x)^{q - 1}. $$
Số hạng thứ nhất bằng $0$ trong $\mathbb{F}_q$. Đa thức $Q^{q - 1}$ có bậc nhiều nhất là $2(q - 1)$. Đa thức này là một tổng các đơn thức $c \, x_1^{k_1} x_2^{k_2} x_3^{k_3}$ với $k_1 + k_2 + k_3 \le 2 (q - 1) < 3 (q - 1)$, nên có một $k_i < q - 1$. Tổng của một đơn thức như vậy trên mọi $x$ là $c \prod_{i} \sum_{t} t^{k_i}$, và tổng này bằng $0$ theo @eq:shlt-power-sum. Vậy $N \cdot 1 = 0$ trong $\mathbb{F}_q$, và $p$ chia hết $N$. Vì $Q(0) = 0$, ta có $N \ge 1$, nên $N \ge p \ge 2$.
:::

Vậy với một dạng toàn phương, $\dim W_0 \le 2$. Với một dạng Hermite, $\sigma$ có cấp $2$ trong nhóm các tự đẳng cấu của $\mathbb{F}_q$. Nếu $q = p^k$, nhóm này là nhóm cyclic cấp $k$, sinh bởi $t \mapsto t^p$ (@thm:ffld-galois-cyclic). Một nhóm cyclic có nhiều nhất một phần tử cấp $2$, và chỉ có một phần tử như vậy khi $k$ chẵn. Vậy $q = s^2$ với $s = p^{k/2}$, và $\sigma(t) = t^s$. Các phần tử được $\sigma$ cố định tạo thành trường con $\mathbb{F}_s$, và $B(w, w) \in \mathbb{F}_s$ với mỗi $w$. Chuẩn $N(t) = \sigma(t) t = t^{s + 1}$ biến $\mathbb{F}_q^\times$ lên $\mathbb{F}_s^\times$. Thật vậy, $N(t)^{s - 1} = t^{q - 1} = 1$, nên $N(t) \in \mathbb{F}_s$. Nếu $g$ sinh ra $\mathbb{F}_q^\times$, thì $N(g) = g^{s + 1}$ có cấp $s - 1$, nên $N(g)$ sinh ra $\mathbb{F}_s^\times$.

Trong trường hợp Hermite, giả sử $w_1, w_2 \in W_0$ độc lập. Khi đó $a = B(w_1, w_1) \ne 0$. Ta thay $w_2$ bằng $w_2 - (B(w_1, w_2)/a) w_1$, sao cho $B(w_1, w_2) = 0$. Đặt $b = B(w_2, w_2) \ne 0$. Khi đó
$$ B(t w_1 + w_2, t w_1 + w_2) = N(t) a + b . $$
Ở đây $a, b \in \mathbb{F}_s^\times$, nên $-b/a \in \mathbb{F}_s^\times$, và có một $t$ với $N(t) = -b / a$. Điều này cho một vectơ kỳ dị $t w_1 + w_2 \ne 0$. Vậy $\dim W_0 \le 1$ với một dạng Hermite.

## Các số

Đặt $n = r$ và $d = m - 2n$, nên $d = \dim W_0$. Đặt $c = 1$ với các dạng thay phiên, $c = 0$ với các dạng toàn phương và $c = \frac{1}{2}$ với các dạng Hermite, và đặt $e = d + c$. Vậy ta có sáu họ, như trong @fig:shlt-counts. Với một dạng Hermite, $q = s^2$, và $q^{1/2} = s$.

- Dạng thay phiên trên $\mathbb{F}_q^{2n}$: $e = 1$.
- Dạng toàn phương trên $\mathbb{F}_q^{m}$: $e = 0, 1, 2$ với $m = 2n, 2n + 1, 2n + 2$. Các dạng này được gọi là hyperbolic, parabolic và elliptic.
- Dạng Hermite trên $\mathbb{F}_q^{m}$: $e = \frac{1}{2}, \frac{3}{2}$ với $m = 2n, 2n + 1$.

::: figure fig:shlt-counts {fig=g25-shlt-counts width=0.95}
Sáu họ không gian cực hữu hạn có hạng $n$. Với mỗi họ, bảng cho số chiều $m$ của $V$, dạng trên $W_0$ và số $e$. Bảng cũng cho số điểm và số không gian con kỳ dị tối đại ("tối đại") trong hạng $2$ và trong hạng $3$. Các số này ứng với $q = 4$ trong các họ Hermite và với $q = 2$ trong các họ khác. "Chẵn" và "lẻ" chỉ $m$, và $s = q^{1/2}$.
:::

Cả sáu họ đều xuất hiện, với mỗi $n \ge 1$. Chương trình dùng các dạng sau. Các dạng toàn phương là $x_1 y_1 + \dots + x_n y_n$ cộng với $0$, cộng với $x_0^2$, hoặc cộng với $x_0^2 + a x_0 y_0 + b y_0^2$ với $t^2 + a t + b$ bất khả quy. Dạng thay phiên là $\sum_i (x_i y_i' - x_i' y_i)$. Trong các trường hợp này, các tọa độ cho phép tách thành $n$ mặt phẳng hyperbolic và một không gian $W_0$ không có vectơ kỳ dị, nên theo phần 3 của @lem:shlt-split, hạng là $n$. Các dạng Hermite là $\sum_i \sigma(x_i) y_i$ trên $\mathbb{F}_q^{2n}$ và trên $\mathbb{F}_q^{2n + 1}$. Ở đây $m = 2r + d$ với $d \le 1$ cho $r = n$.

::: theorem thm:shlt-counts (Điểm và không gian con tối đại) {lean="none: this library has not stated it yet"}
Giả sử dạng là như trong (a), (b) hoặc (c) trên $\mathbb{F}_q$, với $r = n \ge 0$ và với $e$ như trên. Khi đó số điểm kỳ dị là
$$ \frac{(q^n - 1)(q^{n + e - 1} + 1)}{q - 1}, $$
và số không gian con hoàn toàn kỳ dị có số chiều $n$ là
$$ \prod_{i = 0}^{n - 1} (q^{i + e} + 1). $$
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, không có điểm kỳ dị nào, và không gian con không là không gian con hoàn toàn kỳ dị duy nhất có số chiều $0$. Cả hai công thức đều cho điều này. Giả sử $n \ge 1$. Khi đó $V$ có một vectơ kỳ dị $x \ne 0$. Ta lấy $y$, $P$ và $W$ như trong @lem:shlt-split. Dạng trên $W$ có hạng $n - 1$ và cùng $d$ và $c$, nên cùng $e$. Theo giả thiết quy nạp, $W$ có $P_{n - 1} = (q^{n - 1} - 1)(q^{n + e - 2} + 1)/(q - 1)$ điểm kỳ dị và $M_{n - 1}$ không gian con hoàn toàn kỳ dị tối đại, với các công thức của định lý.

Ta đếm các điểm kỳ dị của $V$ theo ba loại. Loại thứ nhất là chính $\langle x \rangle$. Loại thứ hai là các điểm kỳ dị $\ne \langle x \rangle$ trong $x^\perp = \langle x \rangle \oplus W$. Một vectơ $\alpha x + w$ là kỳ dị khi và chỉ khi $w$ là kỳ dị. Vậy các điểm này là các điểm $\langle \alpha x + w \rangle$ với $\langle w \rangle$ là một điểm kỳ dị của $W$ và $\alpha \in \mathbb{F}_q$. Có $q P_{n - 1}$ điểm như vậy.

Loại thứ ba là các điểm kỳ dị nằm ngoài $x^\perp$. Mỗi điểm như vậy có đúng một vectơ $v$ với $B(x, v) = 1$, và vectơ này là $v = \alpha x + y + w$ với $w \in W$. Với mỗi $w$, ta đếm các $\alpha$ sao cho $v$ là kỳ dị.

- Trong trường hợp (a), mỗi $\alpha$ đều thỏa, nên có $q$ giá trị như vậy.
- Trong trường hợp (c), $Q(v) = \alpha + Q(w)$, nên chỉ $\alpha = -Q(w)$ thỏa.
- Trong trường hợp (b), $B(v, v) = \alpha + \sigma(\alpha) + B(w, w)$. Theo chứng minh của @thm:shlt-forms, vết $\alpha \mapsto \alpha + \sigma(\alpha)$ là một ánh xạ tuyến tính từ $\mathbb{F}_q$ lên $\mathbb{F}_s$, với một hạt nhân có $q / s = s$ phần tử. Vậy $s$ giá trị của $\alpha$ thỏa.

Trong mọi trường hợp, đây là $q^c$ giá trị, và có $q^{m - 2}$ vectơ $w$. Vì $m - 2 = 2n - 2 + d$, số điểm kỳ dị là
$$ P_n = 1 + q P_{n - 1} + q^{2n - 2 + e}. $$ {#eq:shlt-point-recursion}
Ta thay công thức của $P_{n - 1}$ vào vế phải và nhân với $q - 1$:
$$ (q - 1) + (q^n - q)(q^{n + e - 2} + 1) + (q - 1) q^{2n - 2 + e} = q^{2n + e - 1} + q^n - q^{n + e - 1} - 1. $$
Đây là $(q^n - 1)(q^{n + e - 1} + 1)$, như đã khẳng định.

Với các không gian con tối đại, gọi $\pi$ là phép chiếu của $x^\perp = \langle x \rangle \oplus W$ lên $W$ dọc theo $\langle x \rangle$. Trước hết ta chứng minh rằng $U \mapsto \pi(U)$ là một song ánh từ tập các không gian con hoàn toàn kỳ dị $U$ có số chiều $n$ với $x \in U$ lên tập các không gian con hoàn toàn kỳ dị có số chiều $n - 1$ của $W$. Một $U$ như vậy nằm trong $x^\perp$, và $\pi(U)$ là hoàn toàn kỳ dị có số chiều $n - 1$, như trong chứng minh của @lem:shlt-split. Với $u = \alpha x + w \in U$, ta có $w = u - \alpha x \in U$, nên $U = \langle x \rangle \oplus \pi(U)$. Ngược lại, với mỗi $U'$ hoàn toàn kỳ dị có số chiều $n - 1$ trong $W$, không gian con $\langle x \rangle \oplus U'$ là hoàn toàn kỳ dị có số chiều $n$, với $\pi(\langle x \rangle \oplus U') = U'$. Vậy với mỗi điểm kỳ dị, có $M_{n - 1}$ không gian con $U$ như vậy.

Bây giờ ta đếm các cặp gồm một điểm kỳ dị và một không gian con hoàn toàn kỳ dị có số chiều $n$ chứa điểm đó. Mỗi không gian con như vậy có $(q^n - 1)/(q - 1)$ điểm. Vậy $M_n (q^n - 1)/(q - 1) = P_n M_{n - 1}$, và
$$ M_n = (q^{n + e - 1} + 1) \, M_{n - 1}. $$
Với $M_0 = 1$, điều này cho tích.
:::

Trong hạng $1$, có $q^e + 1$ điểm kỳ dị. Vậy số $e$ đo kích thước của không gian cực có hạng $1$ ở đáy của phép quy nạp.

## Ví dụ

Chương trình dựng các điểm kỳ dị và các không gian con hoàn toàn kỳ dị của cả sáu họ với $n = 2, 3$ và $q = 2, 3, 4$, với $q = 4$ chỉ cho các họ Hermite. Chương trình tìm được các số của định lý trong mỗi trường hợp. Sau đây là một số trong các số đó.

::: example ex:shlt-count-examples (Một số số đếm)
- Lưới trên $\mathbb{F}_3$: $n = 2$, $e = 0$. Công thức cho $(9 - 1)(3 + 1)/2 = 16$ điểm và $(1 + 1)(3 + 1) = 8$ đường thẳng.
- Dạng thay phiên trên $\mathbb{F}_2^4$: $e = 1$, với $(4 - 1)(4 + 1) = 15$ điểm và $(2 + 1)(4 + 1) = 15$ đường thẳng, như trong @ex:shlt-doily.
- Mặt Hermite trên $\mathbb{F}_4$ của @ex:shlt-hermitian-surface: $n = 2$, $e = \frac{1}{2}$, với $(16 - 1)(8 + 1)/3 = 45$ điểm và $(2 + 1)(8 + 1) = 27$ đường thẳng.
- Mặt bậc hai elliptic trên $\mathbb{F}_2^6$: $n = 2$, $e = 2$, với $(4 - 1)(8 + 1) = 27$ điểm và $(4 + 1)(8 + 1) = 45$ đường thẳng.
- Mặt bậc hai hyperbolic trên $\mathbb{F}_2^6$: $n = 3$, $e = 0$, với $(8 - 1)(4 + 1) = 35$ điểm và $(1 + 1)(2 + 1)(4 + 1) = 30$ mặt phẳng.
:::

Một số trong các số này lặp lại ở những chỗ khác. Mặt Hermite có $45$ điểm và $27$ đường thẳng, và mặt bậc hai elliptic có $27$ điểm và $45$ đường thẳng. Thật ra hai không gian này đối ngẫu với nhau: có một song ánh từ tập các điểm của không gian này lên tập các đường thẳng của không gian kia bảo toàn quan hệ liên thuộc. Cameron đưa ra một phác thảo của chứng minh, bằng một biến thể của tương ứng Klein của @sec:shlt-klein [@cameronpps, Theorem 8.4]. Mặt bậc hai hyperbolic trên $\mathbb{F}_2^6$ có $35$ điểm và $30$ mặt phẳng. Không gian $\mathbf{P}^3(\mathbb{F}_2)$ có $35$ đường thẳng, $15$ điểm và $15$ mặt phẳng (@ex:vebl-fifteen). Đây không phải là ngẫu nhiên, và @sec:shlt-klein giải thích điều này.

::: check chk:shlt-counts
1. Không gian cực của dạng thay phiên trên $\mathbb{F}_3^4$ có bao nhiêu điểm và bao nhiêu đường thẳng? Có bao nhiêu đường thẳng đi qua một điểm?
2. Vì sao trường hợp Hermite cần một trường có số phần tử là một số chính phương?
3. Tính $M_n$ cho mặt bậc hai hyperbolic trên $\mathbb{F}_q^{2n}$. Kiểm tra kết quả cho lưới.
:::
