---
title: "Cấp và ký hiệu"
source: content/A18-noncommutative-rings/01-weyl-algebra/03-weya-filtrations.md
source_hash: "08255afc"
translator: agent
reviewed_by: ""
---

Đại số Weyl có hai cách đo bậc, và mỗi cách cho một lọc. Với cả hai cách, hệ thức $[\partial_i, x_i] = 1$ chỉ làm thay đổi các số hạng có bậc thấp hơn, nên các phần cao nhất của các phần tử nhân với nhau như trong một vành đa thức $2n$ biến.

## Vành lọc

::: definition def:weya-filtered-ring (Vành lọc) {lean="none: Mathlib has graded rings but no filtered ring with its associated graded ring in this form"}
Một lọc của một vành $R$ là một dãy các nhóm con cộng tính $F_0 R \subseteq F_1 R \subseteq F_2 R \subseteq \cdots$ với $1 \in F_0 R$, với $F_i R \cdot F_j R \subseteq F_{i+j} R$ cho mọi $i, j$, và với $\bigcup_m F_m R = R$. Một vành cùng với một lọc được gọi là một **vành lọc**. Ta đặt $F_{-1} R = 0$. Khi $R$ là một $k$-đại số, ta đòi hỏi mỗi $F_m R$ là một không gian con.
:::

Vành phân bậc liên kết gom các tầng của một lọc lại. Với $m \geq 0$, đặt $\operatorname{gr}_m R = F_m R / F_{m-1} R$, và gọi $\operatorname{gr} R$ là tổng trực tiếp của các nhóm $\operatorname{gr}_m R$. Với $u \in F_i R$ và $v \in F_j R$, ta đặt

$$
(u + F_{i-1} R)(v + F_{j-1} R) = uv + F_{i+j-1} R ,
$$ {#eq:weya-graded-product}

và ta mở rộng phép nhân này cho toàn bộ $\operatorname{gr} R$ bằng tính chất phân phối. Phép nhân được định nghĩa tốt: nếu ta thay $u$ bằng $u + s$ với $s \in F_{i-1} R$, thì tích thay đổi một lượng $sv \in F_{i+j-1} R$, và điều tương tự đúng với $v$. Tính kết hợp và đơn vị $1 + F_{-1} R$ đến từ tính kết hợp và đơn vị của $R$. Vậy $\operatorname{gr} R$ là một vành, đó là vành phân bậc liên kết của lọc.

Mỗi $P \in R$ khác không nằm trong một $F_m R$ nào đó. Bậc của nó là số $d$ nhỏ nhất với $P \in F_d R$. **Ký hiệu** (symbol) của nó là $\sigma(P) = P + F_{d-1} R$ trong $\operatorname{gr}_d R$. Ký hiệu không bao giờ bằng $0$, vì $P \notin F_{d-1} R$.

::: lemma lem:weya-symbol-product (Ký hiệu của tích và của hoán tử) {lean="none: Mathlib has no filtered ring with symbols"}
Cho $R$ là một vành lọc, và cho $P, Q \in R$ khác không có bậc $d$ và $e$.

1. Nếu $\sigma(P) \sigma(Q) \neq 0$ trong $\operatorname{gr} R$, thì $PQ \neq 0$, bậc của $PQ$ là $d + e$, và $\sigma(PQ) = \sigma(P) \sigma(Q)$.
2. Nếu $\operatorname{gr} R$ giao hoán, thì $[F_i R, F_j R] \subseteq F_{i+j-1} R$ với mọi $i, j$.
:::

::: proof
(1) Theo @eq:weya-graded-product, $\sigma(P) \sigma(Q) = PQ + F_{d+e-1} R$. Lớp này khác $0$, nên $PQ \notin F_{d+e-1} R$. Vì $PQ \in F_{d+e} R$, bậc của $PQ$ là $d + e$ và ký hiệu của nó là lớp đó. (2) Với $u \in F_i R$ và $v \in F_j R$, lớp của $uv - vu$ trong $\operatorname{gr}_{i+j} R$ là $\bar u \bar v - \bar v \bar u$, trong đó các dấu gạch ngang chỉ lớp của $u$ và $v$ trong $\operatorname{gr}_i R$ và $\operatorname{gr}_j R$. Lớp này bằng $0$ vì $\operatorname{gr} R$ giao hoán, nên $uv - vu \in F_{i+j-1} R$.
:::

## Hai lọc của đại số Weyl

Ta cần một sự kiện về tích của các đơn thức. Việc đưa các chữ của $\partial^b x^c$ về thứ tự chuẩn dùng các hệ thức @eq:weya-relations. Mỗi bước hoặc chuyển một $\partial_i$ nào đó qua một $x_j$ nào đó, hoặc xóa một cặp $\partial_i x_i$. Một lần xóa làm cả số chữ $x_i$ lẫn số chữ $\partial_i$ giảm đi một. Vậy

$$
x^a \partial^b \cdot x^c \partial^d = x^{a+c} \partial^{b+d} + \sum_{j \neq 0} \nu_j\, x^{a + c - j} \partial^{b + d - j}
$$ {#eq:weya-leading}

với các số nguyên $\nu_j$ nào đó, trong đó $j$ chạy qua các đa chỉ số khác không có $j \leq b$ và $j \leq c$ ở mỗi vị trí. @exr:weya-dpow-xpow cho các $\nu_j$ khi $n = 1$; ta chỉ cần sự tồn tại của chúng. Công thức đúng trong mọi đặc số.

::: definition def:weya-two-filtrations (Lọc theo cấp và lọc Bernstein) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường bất kỳ. Trên $A_n(k)$, lọc theo cấp có $F_m A_n$ là không gian sinh bởi các đơn thức $x^a \partial^b$ với $\lvert b \rvert \leq m$. **Lọc Bernstein** có $B_m$ là không gian sinh bởi các đơn thức $x^a \partial^b$ với $\lvert a \rvert + \lvert b \rvert \leq m$. Bậc của $P \neq 0$ theo lọc theo cấp là cấp của $P$.
:::

Cả hai đều là lọc. Các không gian lớn dần theo $m$, chúng chứa $1$, và hợp của chúng là $A_n(k)$ theo @prop:weya-basis. Trong @eq:weya-leading, mỗi số hạng sau số hạng đầu có ít chữ $\partial$ hơn, và $\lvert a + c - j \rvert + \lvert b + d - j \rvert = \lvert a \rvert + \lvert b \rvert + \lvert c \rvert + \lvert d \rvert - 2 \lvert j \rvert$. Vậy tích của một phần tử của $F_i A_n$ và một phần tử của $F_j A_n$ nằm trong $F_{i+j} A_n$, và điều tương tự đúng với các không gian $B_m$.

Cấp là cấp thông thường của một toán tử vi phân. Không gian $F_m A_n$ có số chiều vô hạn, vì nó chứa toàn bộ $k[x_1, \dots, x_n]$. Mỗi không gian $B_m$ có số chiều hữu hạn, và chính điều này làm cho lọc Bernstein có ích cho việc đếm, trong một chương sau về bất đẳng thức Bernstein.

::: proposition prop:weya-graded (Các vành phân bậc liên kết) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường bất kỳ. Với lọc theo cấp và với lọc Bernstein, vành phân bậc liên kết của $A_n(k)$ đẳng cấu với vành đa thức $k[x_1, \dots, x_n, \xi_1, \dots, \xi_n]$ gồm $2n$ biến. Phép đẳng cấu biến lớp của $x^a \partial^b$ thành $x^a \xi^b$. Ngoài ra $\dim_k B_m = \binom{m + 2n}{2n}$.
:::

::: proof
Ta xét lọc theo cấp; với lọc Bernstein, chứng minh giống hệt, với $\lvert a \rvert + \lvert b \rvert$ thay cho $\lvert b \rvert$. Theo @prop:weya-basis, $F_m A_n$ có cơ sở gồm mọi $x^a \partial^b$ với $\lvert b \rvert \leq m$. Vậy lớp của các $x^a \partial^b$ với $\lvert b \rvert = m$ lập thành một cơ sở của $\operatorname{gr}_m A_n$. Gọi $\varphi$ là ánh xạ tuyến tính từ $k[x, \xi]$ vào $\operatorname{gr} A_n$ biến $x^a \xi^b$ thành lớp của $x^a \partial^b$ trong $\operatorname{gr}_{\lvert b \rvert} A_n$. Nó biến một cơ sở thành một cơ sở, nên nó là song ánh.

Ánh xạ $\varphi$ có tính nhân trên các đơn thức. Theo @eq:weya-graded-product, tích của lớp của $x^a \partial^b$ và lớp của $x^c \partial^d$ là lớp của tích của chúng trong $\operatorname{gr}_{\lvert b \rvert + \lvert d \rvert} A_n$. Theo @eq:weya-leading, tích này bằng $x^{a+c} \partial^{b+d}$ cộng với các số hạng có cấp nhỏ hơn $\lvert b \rvert + \lvert d \rvert$. Vậy tích của các lớp là $\varphi(x^{a+c} \xi^{b+d})$. Theo tính tuyến tính, $\varphi$ là một đẳng cấu vành.

Về số chiều, $B_m$ có cơ sở gồm các đơn thức bậc không quá $m$ theo $2n$ chữ. Một đơn thức $z_1^{e_1} \cdots z_N^{e_N}$ bậc không quá $m$ theo $N$ chữ ứng với đơn thức $z_1^{e_1} \cdots z_N^{e_N} z_{N+1}^{m - \sum e_i}$ bậc đúng bằng $m$ theo $N + 1$ chữ. Các đơn thức sau được đếm bằng cách đặt $N$ vạch vào giữa $m + N$ vị trí, nên có $\binom{m + N}{N}$ đơn thức như vậy. Lấy $N = 2n$.
:::

Vậy chữ $\xi_i$ là ký hiệu của $\partial_i$. Hệ thức $\partial_i x_i - x_i \partial_i = 1$ trở thành $\xi_i x_i - x_i \xi_i = 0$, vì số $1$ có bậc thấp hơn.

::: example ex:weya-two-symbols (Một toán tử, hai ký hiệu)
Cho $P = x \partial^2 + x^3 \partial$ trong $A_1(k)$. Với lọc theo cấp, $x \partial^2$ có cấp $2$ và $x^3 \partial$ có cấp $1$. Vậy $P$ có cấp $2$ và $\sigma(P) = x \xi^2$. Với lọc Bernstein, hai số hạng có bậc $3$ và $4$. Vậy $P$ có bậc $4$ và $\sigma(P) = x^3 \xi$. Hai ký hiệu giữ lại những số hạng khác nhau của $P$. Trong cả hai lọc, $\partial x = x \partial + 1$ có ký hiệu $x \xi$, giống như $x \partial$.
:::

@fig:weya-filtrations so sánh hai lọc của $A_1(k)$ trên lưới các đơn thức.

::: figure fig:weya-filtrations {fig=a18-weya-filtrations width=0.85}
Hai lọc trên lưới các đơn thức $x^a \partial^b$ của $A_1(k)$. Bên trái, $F_2 A_1$ là dải $b \leq 2$, có vô hạn điểm. Bên phải, $B_3$ là tam giác $a + b \leq 3$, có $10$ điểm. Tầng trên cùng của mỗi lọc, tầng mang các ký hiệu, được vẽ đậm hơn.
:::

::: check chk:weya-filtrations
1. Cấp, bậc Bernstein và hai ký hiệu của $\partial^3 + x^2 \partial x$ trong $A_1(k)$ là gì?
2. Tính $\dim B_1$ và $\dim B_2$ cho $A_1(k)$.
3. Vì sao $[F_i A_n, F_j A_n] \subseteq F_{i+j-1} A_n$ đúng?
:::
