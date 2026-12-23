---
title: "Tập nhỏ và ánh xạ Cᵏ"
source: content/G9-differential-topology/01-sard-theorem/02-msrd-small-sets.md
source_hash: "4bd02a60"
translator: agent
reviewed_by: ""
---

Ta viết $|x|$ cho chuẩn Euclid của $x \in \mathbb{R}^m$. Lớp của một ánh xạ giữa các đa tạp trơn là lớp của nó trong các bản đồ.

## Những gì ta lấy từ G4

Một tập con của một đa tạp trơn có [[measure-zero-manifold|độ đo không]] nếu ảnh của nó trong mỗi bản đồ trơn có độ đo không (@def:pou-measure-zero). Chỉ cần kiểm tra trong một tập bản đồ. Hai sự kiện từ G4 chỉ cần một đạo hàm.

1. Cho $f \colon U \to \mathbb{R}^n$ thuộc lớp $C^1$ trên một tập mở $U \subseteq \mathbb{R}^n$. Nếu $A \subseteq U$ có độ đo không thì $f(A)$ cũng có độ đo không (@prop:pou-measure-zero-invariant).
2. Cho $f \colon M \to N$ thuộc lớp $C^1$ và $\dim M < \dim N$. Khi đó $f(M)$ có độ đo không trong $N$.

G4 phát biểu sự kiện thứ hai cho các ánh xạ trơn (@prop:pou-mini-sard). Trong các bản đồ, nó suy ra từ sự kiện thứ nhất cho mỗi ánh xạ thuộc lớp $C^1$. Cho $U \subseteq \mathbb{R}^m$ với $m < n$. Ánh xạ $G(x, y) = f(x)$ trên $U \times \mathbb{R}^{n-m}$ thuộc lớp $C^1$, và $f(U)$ là ảnh của tập $U \times \{0\}$, một tập có độ đo không trong $\mathbb{R}^n$.

## Các lát cắt

::: lemma lem:msrd-slices (Lát cắt theo nhiều biến) {lean="none: một dạng trực tiếp của measure_prod_null trong Mathlib"}
Cho $r, q \geq 1$, và cho $S \subseteq \mathbb{R}^r \times \mathbb{R}^q$ là hợp đếm được của các tập compact. Giả sử với mỗi $u \in \mathbb{R}^r$ lát cắt $S_u = \{ v : (u, v) \in S \}$ có độ đo không trong $\mathbb{R}^q$. Khi đó $S$ có độ đo không trong $\mathbb{R}^{r+q}$.
:::

::: proof
Các lát cắt của một tập con của $S$ là tập con của các lát cắt của $S$. Vì vậy ta có thể giả sử $S$ compact. Với $r = 1$, khẳng định là @lem:pou-fubini. Cho $r \geq 2$, và giả sử khẳng định đúng với $r - 1$. Với $t \in \mathbb{R}$, gọi $S_t \subseteq \mathbb{R}^{r-1} \times \mathbb{R}^q$ là lát cắt của $S$ tại tọa độ thứ nhất bằng $t$. Lát cắt này compact, và mỗi lát cắt của $S_t$ là một lát cắt của $S$. Vậy $S_t$ có độ đo không theo giả thiết quy nạp. Theo @lem:pou-fubini, tập $S$ có độ đo không.
:::

Một tập mở của $\mathbb{R}^m$ là hợp đếm được của các quả cầu đóng. Do đó một tập con đóng của một tập mở là hợp đếm được của các tập compact, và ảnh của nó qua một ánh xạ liên tục cũng vậy.

## Phép đếm các khối lập phương

::: lemma lem:msrd-cubes (Phép đếm các khối lập phương) {lean="none: Mathlib có một cận cho độ đo Hausdorff của ảnh qua một ánh xạ Hölder, nhưng không có phát biểu nào ở dạng này"}
Cho $m, n, k \geq 1$ là các số nguyên với $kn \geq m$. Cho $A \subseteq \mathbb{R}^m$ là một tập bị chặn và $f \colon A \to \mathbb{R}^n$ là một ánh xạ. Giả sử với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ |f(x) - f(y)| \leq \varepsilon |x - y|^k \qquad \text{với mọi } x, y \in A \text{ mà } |x - y| < \delta . $$ {#eq:msrd-cubes}
Khi đó $f(A)$ có độ đo không trong $\mathbb{R}^n$.
:::

::: proof
Cho $A$ nằm trong một khối lập phương đóng $Q$ cạnh $L$. Cho $\varepsilon > 0$, và lấy $\delta$ từ giả thiết. Cắt $Q$ thành $s^m$ khối lập phương đóng cạnh $L/s$, trong đó $s$ lớn đến mức đường kính $\sqrt{m} \, L/s$ của chúng nhỏ hơn $\delta$. Gọi $q$ là một trong các khối nhỏ. Theo @eq:msrd-cubes, tập $f(A \cap q)$ có đường kính không vượt quá $d = \varepsilon (\sqrt{m} \, L)^k s^{-k}$. Vì vậy nó nằm trong một khối lập phương đóng cạnh $2d$ với thể tích $(2d)^n$. Vậy $f(A)$ được phủ bởi các khối lập phương có tổng thể tích không vượt quá
$$ s^m \cdot (2\varepsilon)^n (\sqrt{m} \, L)^{kn} s^{-kn} \leq (2\varepsilon)^n (\sqrt{m} \, L)^{kn} , $$
vì $m - kn \leq 0$. Ở đây $\varepsilon$ tùy ý. Vậy $f(A)$ có độ đo không.
:::

@fig:msrd-cubes cho thấy phép đếm trong mặt phẳng. Giả thiết chỉ cần đúng trên từng mảnh: chỉ cần $A$ là hợp đếm được của các tập bị chặn, và mỗi tập trong số đó có các số $\delta$ riêng của mình.

::: figure fig:msrd-cubes {fig=g9-msrd-cubes width=0.95}
Một tập $A$ trong một lưới các hình vuông cạnh $1/s$, và các ảnh trên đường thẳng của những hình vuông được đánh dấu. Mỗi ảnh có độ dài không vượt quá một hằng số nhân với $\varepsilon/s^2$. Ngay cả khi cả $s^2$ hình vuông đều được đánh dấu, tổng cũng không vượt quá hằng số này nhân với $\varepsilon$.
:::

::: pitfall pit:msrd-one-epsilon (Một hằng số không đủ)
Ánh xạ đồng nhất của $[0, 1]^m$ thỏa mãn $|f(x) - f(y)| \leq 1 \cdot |x - y|$. Ở đây $k = 1$ và $n = m$, nên $kn = m$. Nhưng ảnh có thể tích $1$. Thể tích trở thành $0$ chỉ vì ta được phép dùng mọi $\varepsilon$.
:::

Nếu $kn > m$ thì một hằng số là đủ, vì nhân tử $s^{m-kn}$ tiến tới $0$. Chứng minh trong G4 đã dùng phần dư ra này.

::: check chk:msrd-small-sets
1. Đặt $A = \{ 1/j : j \geq 1 \} \subseteq \mathbb{R}$ và $f(1/j) = 1/j^2$. Giả thiết của @lem:msrd-cubes có đúng với $k = 1$ hay không?
2. Vì sao tập $S$ trong @lem:msrd-slices không thể là một tập tùy ý? Chứng minh dùng các tập compact ở chỗ nào?
3. Sai khác một nhân tử hằng số, một đoạn thẳng độ dài $1$ có thể gặp bao nhiêu hình vuông cạnh $1/s$ của lưới? Khi đó cận nào của $|f(x) - f(y)|$ là đủ cho một ánh xạ từ đoạn thẳng này vào đường thẳng?
:::
