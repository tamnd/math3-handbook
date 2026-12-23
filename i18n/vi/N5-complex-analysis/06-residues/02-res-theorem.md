---
title: Định lý thặng dư
source: content/N5-complex-analysis/06-residues/02-res-theorem.md
source_hash: "0e54b035"
translator: agent
reviewed_by: ""
---

Dạng tổng quát của định lý Cauchy (@thm:cint-general) nói rằng tích phân của một hàm chỉnh hình dọc một chu trình bằng $0$ khi chu trình không quấn quanh điểm nào bên ngoài miền. Nếu hàm có các điểm bất thường cô lập trong miền, mỗi điểm bất thường thêm vào thặng dư của nó, được đếm với chỉ số của chu trình quanh nó.

## Định lý

::: theorem thm:res-residue-theorem (Định lý thặng dư) {lean="none: Mathlib has no residue theorem for cycles"}
Cho $U \subseteq \mathbb{C}$ mở, cho $S = \{a_1, \dots, a_k\}$ là một tập con hữu hạn của $U$, và cho $f$ chỉnh hình trên $U \setminus S$. Cho $\Gamma$ là một chu trình trong $U \setminus S$ với $n(\Gamma, w) = 0$ với mỗi $w \notin U$. Khi đó
$$ \oint_\Gamma f(z) \, dz = 2\pi i \sum_{j=1}^{k} n(\Gamma, a_j) \operatorname{Res}(f, a_j) . $$ {#eq:res-residue-theorem}
:::

::: proof
Đặt $P_j(z) = \sum_{n \ge 1} c^{(j)}_{-n} (z - a_j)^{-n}$ là phần chính của $f$ tại $a_j$ (@def:laur-principal-part). Đó là một chuỗi lũy thừa theo $\frac{1}{z - a_j}$, hội tụ với mọi $z \ne a_j$. Vậy $P_j$ chỉnh hình trên $\mathbb{C} \setminus \{a_j\}$, và chuỗi hội tụ đều trên mỗi tập $|z - a_j| \ge \delta$ với $\delta > 0$.

Đặt $g = f - P_1 - \dots - P_k$ trên $U \setminus S$. Gần $a_j$, hiệu $f - P_j$ là phần chuỗi lũy thừa của chuỗi Laurent của $f$, và các $P_i$ khác chỉnh hình tại $a_j$. Vậy $g$ bị chặn gần mỗi $a_j$, và theo định lý Riemann về điểm bất thường bỏ được (@thm:laur-riemann-removable) nó mở rộng thành một hàm chỉnh hình trên $U$. Theo @thm:cint-general, $\oint_\Gamma g \, dz = 0$.

Còn lại việc lấy tích phân mỗi $P_j$. Vết $\Gamma^*$ compact và không chứa $a_j$, nên nó nằm trong một tập $|z - a_j| \ge \delta$. Ta được phép lấy tích phân chuỗi từng số hạng (@prop:cint-uniform-limit). Với $n \ge 2$, hàm $(z - a_j)^{-n}$ có nguyên hàm $\frac{(z - a_j)^{1-n}}{1 - n}$ trên $\mathbb{C} \setminus \{a_j\}$, và tích phân của nó dọc mỗi đường cong đóng bằng $0$ (@thm:cint-primitive-integral). Với $n = 1$, tích phân bằng $2\pi i \, n(\Gamma, a_j)$ theo @def:cint-index. Vậy $\oint_\Gamma P_j \, dz = 2\pi i \, n(\Gamma, a_j) \, c^{(j)}_{-1}$, và tổng theo $j$ là @eq:res-residue-theorem.
:::

Ta gọi @thm:res-residue-theorem là **định lý thặng dư**. Trong phần lớn các ứng dụng, $\Gamma$ là một đường tròn, biên của một hình chữ nhật hoặc một đường cong đóng khác chạy một lần ngược chiều kim đồng hồ quanh một miền bị chặn $D$ với $\bar D \subseteq U$. Khi đó $n(\Gamma, a) = 1$ với $a \in D$ và bằng $0$ với $a \notin \bar D$, và @eq:res-residue-theorem trở thành
$$ \oint_\Gamma f(z) \, dz = 2\pi i \sum_{a_j \in D} \operatorname{Res}(f, a_j) . $$ {#eq:res-inside}

::: example ex:res-three-poles (Hai cực điểm bên trong và một bên ngoài)
Đặt $f(z) = \frac{1}{z(z - 1)(z - 3)}$ và $\Gamma = C(0, 2)$. Các cực điểm $0$ và $1$ nằm bên trong và $3$ nằm bên ngoài. Theo @eq:res-simple-pole, $\operatorname{Res}(f, 0) = \frac{1}{(-1)(-3)} = \frac13$ và $\operatorname{Res}(f, 1) = \frac{1}{1 \cdot (-2)} = -\frac12$. Vậy $\oint_{C(0, 2)} f \, dz = 2\pi i \big( \frac13 - \frac12 \big) = -\frac{\pi i}{3}$.
:::

Công thức tích phân của Chương 4 là một trường hợp đặc biệt. Nếu $f$ chỉnh hình trên $U$ và $w \in U \setminus \Gamma^*$, thì $\frac{f(z)}{z - w}$ có nhiều nhất một cực điểm đơn tại $w$ với thặng dư $f(w)$, và @eq:res-residue-theorem cho $n(\Gamma, w) f(w) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(z)}{z - w} \, dz$, chính là @thm:cif-general-formula. Chứng minh ở trên dùng Chương 3 chứ không dùng công thức này, nên hai kết quả không phụ thuộc vào nhau. @exr:res-prove-residue-theorem đưa ra một chứng minh thứ hai bằng các đường tròn nhỏ.

## Thặng dư trên mặt cầu

::: theorem thm:res-sphere-sum (Tổng của mọi thặng dư) {lean="none: rests on thm:res-residue-theorem"}
Cho $f$ chỉnh hình trên $\mathbb{C}$ trừ tại các điểm $a_1, \dots, a_k$. Khi đó
$$ \sum_{j=1}^{k} \operatorname{Res}(f, a_j) + \operatorname{Res}(f, \infty) = 0 . $$ {#eq:res-sphere-sum}
:::

::: proof
Lấy $\rho > \max_j |a_j|$. Đường tròn $C(0, \rho)$ có chỉ số $1$ quanh mỗi $a_j$, và $U = \mathbb{C}$ không có điểm nào bên ngoài. Theo @thm:res-residue-theorem, $\oint_{C(0, \rho)} f \, dz = 2\pi i \sum_j \operatorname{Res}(f, a_j)$. Theo @eq:res-residue-infinity, cùng tích phân đó bằng $-2\pi i \operatorname{Res}(f, \infty)$.
:::

Trên mặt phẳng mở rộng của Chương 1, điểm $\infty$ là thêm một điểm nữa, và định lý nói rằng mọi thặng dư cộng lại bằng $0$. Một hàm hữu tỉ $P/Q$ với $\deg Q \ge \deg P + 2$ có thặng dư $0$ tại $\infty$, nên các thặng dư tại các cực điểm hữu hạn của nó cộng lại bằng $0$. Với $\frac{1}{1 + z^4}$ điều này là $-\frac14 (a_0 + a_1 + a_2 + a_3) = 0$, vì bốn nghiệm của $z^4 + 1$ cộng lại bằng $0$.

Định lý cũng thay nhiều thặng dư bằng một. Xét
$$ \oint_{C(0, 2)} \frac{dz}{(z^5 - 1)(z - 3)} . $$
Năm căn của đơn vị nằm bên trong đường tròn và $3$ nằm bên ngoài. Bậc của mẫu số là $6$, nên thặng dư tại $\infty$ bằng $0$. Theo @eq:res-sphere-sum, năm thặng dư bên trong cộng lại bằng $-\operatorname{Res}(f, 3) = -\frac{1}{3^5 - 1} = -\frac{1}{242}$, và tích phân bằng $-\frac{2\pi i}{242} = -\frac{\pi i}{121}$.

Thặng dư cũng cho ra phân thức đơn giản. Cho $R = \frac{P}{Q}$ với $\deg P < \deg Q$, và giả sử các không điểm $a_1, \dots, a_n$ của $Q$ là đơn. Gần $a_j$, hàm $R(z) - \frac{\operatorname{Res}(R, a_j)}{z - a_j}$ bị chặn, theo @prop:res-simple-pole. Vậy hàm hữu tỉ
$$ D(z) = R(z) - \sum_{j=1}^{n} \frac{\operatorname{Res}(R, a_j)}{z - a_j} $$
không có cực điểm, và nó là một đa thức. Nó dần tới $0$ khi $z \to \infty$, nên $D = 0$. Điều này chứng minh công thức
$$ \frac{P(z)}{Q(z)} = \sum_{j=1}^{n} \frac{P(a_j)}{Q'(a_j)} \cdot \frac{1}{z - a_j} , $$ {#eq:res-partial-fractions}
là dạng phức của phân thức đơn giản trong N1 (@thm:partial-fractions). Mỗi hệ số đến từ một lần tính giá trị, không cần giải hệ tuyến tính nào.

::: example ex:res-partial-fractions (Hai phép phân tích)
Với $\frac{1}{z^2 - 1}$, các giá trị $\frac{1}{2a}$ tại $a = \pm 1$ cho
$$ \frac{1}{z^2 - 1} = \frac12 \cdot \frac{1}{z - 1} - \frac12 \cdot \frac{1}{z + 1} . $$
Với $\frac{1}{1 + z^4}$, các thặng dư của @ex:res-quartic cho $\frac{1}{1 + z^4} = -\frac14 \sum_{k=0}^{3} \frac{a_k}{z - a_k}$, với $a_k = e^{i\pi(2k+1)/4}$. Nếu ta cộng các số hạng của $a_k$ và $\bar a_k$, ta được phép phân tích thực thành hai nhân tử bậc hai của N1.
:::

::: check chk:res-theorem
1. Tính $\oint_{C(0, 2)} \frac{dz}{z^2 + 1}$.
2. Tính $\oint_{C(0, 1)} \frac{dz}{\sin z}$.
3. Tìm $\operatorname{Res}(\frac{z^2}{z^3 + 1}, \infty)$, và từ đó tìm tổng các thặng dư của $\frac{z^2}{z^3 + 1}$ tại ba cực điểm của nó.
:::
