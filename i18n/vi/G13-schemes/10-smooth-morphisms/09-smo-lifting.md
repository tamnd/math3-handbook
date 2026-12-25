---
title: "Phép nâng"
source: content/G13-schemes/10-smooth-morphisms/09-smo-lifting.md
source_hash: "9f13519d"
translator: agent
reviewed_by: ""
---

## Số các phép nâng

Phương trình $x^2 = 2$ có nghiệm $3$ modulo $7$, nghiệm $10$ modulo $49$, và nghiệm $108$ modulo $343$. Mỗi nghiệm nâng nghiệm trước nó. Với đường tròn $x^2 + y^2 = 1$ trong @sec:fpr-opening, ta đã thấy rằng mỗi nghiệm modulo một số nguyên tố lẻ $p$ đến từ $p$ nghiệm modulo $p^2$. Bây giờ ta thấy số $p$ này từ đâu mà có.

Cho $A \to B$ và $A \to R$ là các đồng cấu vành, cho $I \subseteq R$ là một iđêan với $I^2 = 0$, và cho $\varphi : B \to R/I$ là một đồng cấu của các $A$-đại số. Một *phép nâng* của $\varphi$ là một đồng cấu của các $A$-đại số $\psi : B \to R$ cho $\varphi$ modulo $I$. Iđêan $I$ là một môđun trên $R/I$, và trên $B$ thông qua $\varphi$.

::: lemma lem:smo-lifts (Hai phép nâng khác nhau một phép suy dẫn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $\psi$ là một phép nâng của $\varphi$ thì $\psi' \mapsto \psi' - \psi$ là một song ánh từ tập tất cả các phép nâng của $\varphi$ đến $\operatorname{Der}_A(B, I) = \operatorname{Hom}_B(\Omega_{B/A}, I)$.
:::

::: proof
Cho $\psi'$ là một ánh xạ $B \to R$ với $D = \psi' - \psi$ có giá trị trong $I$. Khi đó
$$ \psi'(b)\psi'(b') - \psi(b)\psi(b') = \psi(b)D(b') + \psi(b')D(b) + D(b)D(b') = b\,D(b') + b'D(b) , $$
vì $I^2 = 0$. Vậy $\psi'$ có tính nhân khi và chỉ khi $D$ thỏa mãn quy tắc tích. Theo cùng cách, $\psi'$ là cộng tính khi và chỉ khi $D$ là cộng tính, và nó là một ánh xạ của các $A$-đại số khi và chỉ khi thêm vào đó $D = 0$ trên $A$.
:::

Với đường tròn trên $A = \mathbb{Z}$, lấy $R = \mathbb{Z}/p^2$ và $I = (p) \cong \mathbb{F}_p$. Với $p$ lẻ, môđun $\Omega_{B/A} \otimes \mathbb{F}_p$ tại một điểm có số chiều $1$. Vậy có $p$ phép nâng nếu có một phép nâng, và một phép nâng như vậy tồn tại theo định lý dưới đây. Với $p = 2$, số chiều là $2$, vì cả hai đạo hàm $2x$ và $2y$ là $0$. Vậy một điểm có $4$ phép nâng hoặc không có phép nâng nào. Ở đây mỗi điểm trong hai điểm modulo $2$ có $4$ phép nâng, và điều này cho $8$ nghiệm modulo $4$.

## Tiêu chuẩn nâng

Trong ngôn ngữ của các lược đồ, $T = \operatorname{Spec} R$ là một phép làm dày cấp một của $T_0 = \operatorname{Spec} R/I$. Một *hình vuông thử* của một cấu xạ $f : X \to S$ gồm một cặp $T_0 \subseteq T$ như vậy và các cấu xạ $u : T_0 \to X$ và $T \to S$ trùng nhau trên $T_0$. Một *phép nâng* là một $S$-cấu xạ $T \to X$ có thu hẹp lên $T_0$ là $u$ (@fig:smo-lifting). Định lý dưới đây là **tiêu chuẩn nâng vô cùng bé**.

::: figure fig:smo-lifting {fig=g13-smo-lifting width=0.75}
Một hình vuông thử. Điểm $T_0$ đi đến $X$, và phép làm dày $T$ của nó đi đến $S$. Một phép nâng là mũi tên chéo: nó cho vectơ nhỏ trên $T$ biết phải đi đến đâu trong $X$.
:::

::: theorem thm:smo-lifting (Tiêu chuẩn nâng vô cùng bé) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to S$ trình bày hữu hạn địa phương.

1. Cấu xạ $f$ là trơn khi và chỉ khi, với mỗi hình vuông thử, mọi điểm của $T$ có một lân cận mở $T'$ trong $T$ sao cho $u|_{T_0 \cap T'}$ có một phép nâng $T' \to X$.
2. Cấu xạ $f$ là không phân nhánh khi và chỉ khi mỗi hình vuông thử có nhiều nhất một phép nâng.
3. Cấu xạ $f$ là étale khi và chỉ khi mỗi hình vuông thử có đúng một phép nâng.
:::

::: proof
Chứng minh có bốn bước. Đại số tuyến tính trên $R$ cho các phép nâng với một đại số trơn chuẩn. Sau đó ta dán. Theo chiều ngược lại, ta dùng các hình vuông thử đặc biệt: vành $B \oplus \Omega_{B/A}$ cho tính duy nhất, và $P/J^2$ cho sự tồn tại.

*Bước 1. Các đại số trơn chuẩn.* Cho $B$ như trong @eq:smo-standard, và cho trước $\varphi : B \to R/I$. Chọn $c \in R^n$ nâng $(\varphi(x_1), \dots, \varphi(x_n))$. Khi đó $f_i(c) \in I$ với mọi $i$. Ta tìm $h \in I^n$ với $f_i(c + h) = 0$. Vì $I^2 = 0$ nên công thức Taylor cho
$$ f_i(c + h) = f_i(c) + \sum_{j = 1}^{n} \frac{\partial f_i}{\partial x_j}(c)\,h_j . $$ {#eq:smo-newton}
Đặt $h_{r + 1} = \dots = h_n = 0$. Ta được $r$ phương trình tuyến tính cho $h_1, \dots, h_r$. Định thức của chúng khả nghịch modulo $I$, nên nó khả nghịch trong $R$, vì $I$ là lũy linh. Do đó có một nghiệm trong $R^r$, và nó nằm trong $I^r$, vì các $f_i(c)$ cũng nằm trong iđêan này. Vậy $\varphi$ có một phép nâng. Nếu $r = n$ thì $\Omega_{B/A} = 0$, và phép nâng là duy nhất theo @lem:smo-lifts.

*Bước 2. Từ trơn, không phân nhánh và étale đến các phép nâng.* Cho trước một hình vuông thử, và cho $t \in T$. Các không gian của $T$ và $T_0$ là như nhau. Chọn các tập mở afin $U = \operatorname{Spec} B \ni u(t)$ và $V = \operatorname{Spec} A$ với $f(U) \subseteq V$, và $T' = D(g) \ni t$ trong $T$ được ánh xạ vào $U$ và vào $V$. Một cấu xạ $T' \to X$ nâng $u$ có ảnh nằm trong $U$. Vậy các phép nâng trên $T'$ là các phép nâng của $B \to R_g/IR_g$ theo nghĩa của @lem:smo-lifts.

Nếu $f$ trơn, ta có thể lấy $B$ là trơn chuẩn, và theo Bước 1 có một phép nâng trên $T'$. Nếu $f$ không phân nhánh thì $\Omega_{B/A} = 0$, và có nhiều nhất một phép nâng trên mỗi $T'$ như vậy. Khi đó hai phép nâng trên $T$ trùng nhau trên một phủ của $T$, nên chúng bằng nhau. Nếu $f$ là étale thì ta có đúng một phép nâng trên mỗi $T'$ như vậy. Theo tính duy nhất, các phép nâng này trùng nhau trên các phần giao, và chúng dán lại thành một phép nâng trên $T$ (@prop:lrs-glue-morphisms).

*Bước 3. Tính duy nhất cho tính không phân nhánh.* Cho $U = \operatorname{Spec} B \subseteq X$ và $V = \operatorname{Spec} A \subseteq S$ với $f(U) \subseteq V$. Cho $R = B \oplus \Omega_{B/A}$ và $I = \Omega_{B/A}$, với phép bao hàm $u : \operatorname{Spec} B = U \to X$. Các ánh xạ $b \mapsto (b, 0)$ và $b \mapsto (b, db)$ cho hai phép nâng. Nếu chỉ có một phép nâng thì $d = 0$, và $\Omega_{B/A} = 0$.

*Bước 4. Sự tồn tại cho tính trơn.* Cho $x \in X$, và lấy $U = \operatorname{Spec} B \ni x$ và $V = \operatorname{Spec} A$ với $f(U) \subseteq V$. Viết $B = P/J$ với $P = A[x_1, \dots, x_n]$, trong đó $J$ hữu hạn sinh (@prop:mph-presentation). Lấy $R = P/J^2$, $I = J/J^2$ và $u : \operatorname{Spec} B \to X$ là phép bao hàm. Theo giả thiết, có $g \in P$ với $g(x) \neq 0$ và một phép nâng trên $D(g) \subseteq \operatorname{Spec} P/J^2$. Đó là một đồng cấu của các $A$-đại số $B \to (P/J^2)_g$. Ảnh của $g \in B$ khác $g$ một phần tử có bình phương bằng không, nên nó khả nghịch. Do đó ta được
$$ s : B_g \to P_g/J_g^2 $$
mà hợp thành với $P_g/J_g^2 \to B_g$ là ánh xạ đồng nhất. Theo @thm:smo-sequences và @prop:smo-base-change, ánh xạ
$$ \beta : J_g/J_g^2 \to B_g \otimes_P \Omega_{P/A} = \bigoplus_{i = 1}^{n} B_g\,dx_i $$
có một ánh xạ tuyến tính $\rho$ với $\rho\beta = 1$. Điều này vẫn đúng sau khi lấy tích tensor với $\kappa(x)$. Vậy $J/J^2 \otimes \kappa(x) \to \kappa(x)^n$ là đơn ánh. Ở đây ta cần tính chẻ ra: nếu không có nó, một đơn ánh có thể mất tính chất này khi lấy tích tensor.

Chọn $f_1, \dots, f_r \in J$ có các lớp là một cơ sở của $J/J^2 \otimes \kappa(x) = J \otimes_P \kappa(x)$. Theo @prop:qcoh-nakayama, chúng sinh ra $J$ sau khi ta làm cho một $h \in P$ nào đó với $h(x) \neq 0$ khả nghịch. Vậy $B_h = P_h/(f_1, \dots, f_r)$. Các vectơ $(\partial f_i/\partial x_j)_j$ trong $\kappa(x)^n$ độc lập tuyến tính, nên một định thức con cỡ $r \times r$ nào đó khác $0$ tại $x$. Theo @lem:smo-minor, $f$ trơn tại $x$.

*Kết luận.* Các Bước 1, 2 và 4 chứng minh phần 1, và các Bước 2 và 3 chứng minh phần 2. Nếu mỗi hình vuông thử có đúng một phép nâng thì $f$ trơn theo Bước 4 và không phân nhánh theo Bước 3. Vậy số chiều tương đối của nó là $0$, và $f$ là étale.
:::

Với một cấu xạ trơn, thậm chí có một phép nâng toàn cục $T \to X$, vì $T$ là afin. Chứng minh cần đối đồng điều của các bó tựa mạch lạc, và ta không dùng điều này [@grothendieck1967].

Tiêu chuẩn này chỉ nói về các cấu xạ chứ không nói về các phương trình. Vậy nó có ích cho các lập luận hình thức, như trong @exr:smo-etale-maps.

## Bổ đề Hensel

::: corollary cor:smo-hensel (Bổ đề Hensel cho các lược đồ trơn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $R$ là một vành địa phương đầy đủ với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $\kappa$ (@def:acmp-complete-local). Cho $X \to \operatorname{Spec} R$ là trơn. Khi đó mỗi $R$-cấu xạ $x_0 : \operatorname{Spec}\kappa \to X$ mở rộng được thành một $R$-cấu xạ $\operatorname{Spec} R \to X$. Nếu $X$ là étale trên $R$ thì mở rộng này là duy nhất.
:::

::: proof
Chọn $U = \operatorname{Spec} B$ chứa ảnh của $x_0$ và trơn chuẩn trên một tập mở afin $V$ của $\operatorname{Spec} R$. Vì $V$ chứa điểm đóng nên $V = \operatorname{Spec} R$. Một cấu xạ từ $\operatorname{Spec} R$ gửi điểm đóng vào $U$ có ảnh nằm trong $U$. Vậy ta tìm các đồng cấu $B \to R$. Hạt nhân $I$ của $R/\mathfrak{m}^{i + 1} \to R/\mathfrak{m}^i$ thỏa mãn $I^2 = 0$ với $i \ge 1$. Theo Bước 1 ở trên, ta có thể nâng $B \to R/\mathfrak{m}$ lên $B \to R/\mathfrak{m}^2$, rồi lên $B \to R/\mathfrak{m}^3$, và cứ thế tiếp tục. Vì $R$ là giới hạn của các $R/\mathfrak{m}^i$ nên các phép nâng cho $B \to R$. Trong trường hợp étale, mỗi phép nâng là duy nhất.
:::

Với $B = R[x]/(f)$, đây là A7, @prop:acmp-hensel: điều kiện $f'(a) \notin \mathfrak{m}$ nói rằng $B$ là étale trên $R$ tại điểm $x = a$ của thớ đóng.

::: example ex:smo-root-two (Một căn bậc hai của $2$)
Cho $R = \mathbb{Z}_7$ và $f = x^2 - 2$. Tại $x = 3$ trong $\mathbb{F}_7$, đạo hàm là $6 \neq 0$. Vậy $\operatorname{Spec} R[x]/(f)$ là étale trên $R$ ở đó, và $3$ có đúng một phép nâng modulo mỗi $7^n$. Theo @eq:smo-newton, nghiệm tiếp theo là $c + h$ với $2ch = -(c^2 - 2)$. Từ $c = 3$, ta được $6h \equiv -7$ modulo $49$, nên $h = 7$ và nghiệm là $10$. Theo cùng cách, ta được $108$ modulo $343$ và $2166$ modulo $2401$. Thật vậy, $2166^2 - 2 = 1954 \cdot 2401$.
:::

::: check chk:smo-lifting
1. Phương trình $x^2 + y^2 = 1$ có bao nhiêu nghiệm modulo $27$? Dùng $4$ nghiệm modulo $3$.
2. Phương trình $x^2 = 5$ có một nghiệm modulo $2$ và modulo $4$. Nó có nghiệm modulo $8$ không? Vì sao @cor:smo-hensel không áp dụng được?
3. Cho $X \to S$ là một phép nhúng mở. Kiểm tra phần 3 của định lý.
4. Tìm hình vuông thử cho thấy $\operatorname{Spec} k[x, y]/(xy)$ không trơn trên $k$ tại gốc tọa độ. Thử với $R = k[t]/(t^3)$.
:::
