---
title: "Các môđun phân bậc"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/03-sfin-graded.md
source_hash: "e0a4b3c8"
translator: agent
reviewed_by: ""
---

## Một môđun và bó của nó

Đặt $M = k[x, y]/(x^2, xy)$ trên một trường $k$. Các đơn thức $1, x, y, y^2, y^3, \dots$ lập thành một cơ sở. Vậy $\dim_k M_m$ là $1, 2, 1, 1, 1, \dots$ với $m = 0, 1, 2, 3, 4, \dots$.

Trên mảnh $x \neq 0$ của $\mathbb{P}^1_k$, bó $\widetilde{M}$ bằng $0$, vì $M$ bị $x^2$ triệt tiêu. Trên mảnh $y \neq 0$, hệ thức $xy = 0$ làm cho $x/y$ bằng không. Vậy $\widetilde{M}$ là bó chọc trời $k$ tại điểm $(0 : 1)$, và $h^0(\widetilde{M}(m)) = 1$ với mọi $m \in \mathbb{Z}$ (@fig:sfin-graded). Môđun này và các lát cắt của bó của nó trùng nhau ở mọi bậc $m \geq 2$. Với $m = 1$, phần tử $x$ bị mất, và với $m < 0$, các lát cắt không đến từ $M$.

::: figure fig:sfin-graded {fig=g14-sfin-graded width=0.95}
Chấm: số chiều của $M_m$ đối với $M = k[x, y]/(x^2, xy)$. Vòng tròn: $h^0(\widetilde{M}(m))$. Hai số này bằng nhau tại $m = 0$ và với mọi $m \geq 2$.
:::

## Sự so sánh

Cho $A$ là một vành Noether, $S = A[x_0, \dots, x_n]$ và $P = \mathbb{P}^n_A$. Cho $M$ là một $S$-môđun phân bậc. Theo @prop:qcoh-twist, ta có $\widetilde{M}(m) \cong \widetilde{M(m)}$. Trên mỗi $U_i$, một phần tử $u \in M_m$ cho ta phần tử $u/1$ của $M(m)_{(x_i)}$. Các lát cắt này trùng nhau trên các phần giao. Vậy ta có một ánh xạ
$$ M_m \to H^0(P, \widetilde{M}(m)) . $$ {#eq:sfin-graded-map}
Với mọi $m$ cùng một lúc, đây là một ánh xạ các $S$-môđun phân bậc $M \to \Gamma_\ast(\widetilde{M})$, trong đó $\Gamma_\ast$ như trong @eq:qcoh-gamma-star. Với $e \in \mathbb{Z}$, ta viết $M_{\geq e} = \bigoplus_{m \geq e} M_m$ và $\Gamma_{\geq e}(\mathcal{F}) = \bigoplus_{m \geq e} H^0(P, \mathcal{F}(m))$.

::: theorem thm:sfin-gamma-star (Các môđun phân bậc và các bó mạch lạc) {lean="none: phát biểu dùng bó của một môđun phân bậc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $n \geq 0$, $S = A[x_0, \dots, x_n]$ và $P = \mathbb{P}^n_A$.

1. Với một $S$-môđun phân bậc hữu hạn sinh $M$, ánh xạ @eq:sfin-graded-map là một đẳng cấu với mọi $m$ đủ lớn.
2. Với một bó mạch lạc $\mathcal{F}$ trên $P$ và $e \in \mathbb{Z}$, $S$-môđun phân bậc $\Gamma_{\geq e}(\mathcal{F})$ là hữu hạn sinh, và bó của nó là $\mathcal{F}$.
3. Với hai $S$-môđun phân bậc hữu hạn sinh $M$ và $N$, ta có $\widetilde{M} \cong \widetilde{N}$ khi và chỉ khi $M_{\geq e} \cong N_{\geq e}$ như các $S$-môđun phân bậc với một $e$ nào đó.
:::

::: proof

1. Môđun $M$ là hữu hạn sinh và $S$ là Noether. Vậy có một dãy khớp
$$ \bigoplus_j S(-b_j) \to \bigoplus_i S(-a_i) \to M \to 0 $$
các môđun phân bậc với các tổng hữu hạn. Trên mỗi $U_i$, bó của một môđun phân bậc là một phần của một địa phương hóa, nên dãy các bó cũng khớp. Ta xoắn dãy này với $m$. Với $m$ đủ lớn, dãy các lát cắt toàn cục vẫn khớp theo @eq:sfin-exact-sections, áp dụng cho dãy gồm ba bó này và tiếp theo là $0$. Vậy ta có hai hàng khớp, với các ánh xạ @eq:sfin-graded-map giữa chúng:
$$ \begin{aligned} \bigoplus_j S_{m - b_j} &\to \bigoplus_i S_{m - a_i} \to M_m \to 0 , \\ \bigoplus_j H^0(P, \mathcal{O}(m - b_j)) &\to \bigoplus_i H^0(P, \mathcal{O}(m - a_i)) \to H^0(P, \widetilde{M}(m)) \to 0 . \end{aligned} $$
Với $n \geq 1$, hai ánh xạ thẳng đứng đầu tiên là các đẳng cấu, theo @thm:qcoh-sections. Với $n = 0$, không gian $P$ là $\operatorname{Spec} A$, cả $S_d$ và $H^0(P, \mathcal{O}(d))$ đều là $x_0^dA$ nếu $d \geq 0$, và chỉ cần lấy $m$ không nhỏ hơn mọi $a_i$ và mọi $b_j$. Theo @thm:chcx-five, ánh xạ thẳng đứng thứ ba là một đẳng cấu.

2. Theo phần 3 của @thm:qcoh-serre, $\mathcal{F} \cong \widetilde{M}$ với một môđun phân bậc hữu hạn sinh $M$. Lấy $m_1 \geq e$ sao cho phần 1 đúng với $m \geq m_1$. Khi đó $\Gamma_{\geq m_1}(\mathcal{F}) \cong M_{\geq m_1}$, một môđun con của một môđun hữu hạn trên một vành Noether. Môđun con này có hữu hạn phần tử sinh. Với $e \leq m < m_1$, các $A$-môđun $H^0(P, \mathcal{F}(m))$ là hữu hạn, theo @thm:sfin-serre. Các phần tử sinh của chúng và các phần tử sinh của $\Gamma_{\geq m_1}(\mathcal{F})$ sinh ra $\Gamma_{\geq e}(\mathcal{F})$. Bó của môđun này là bó của $\Gamma_\ast(\mathcal{F})$ theo phần 1 của @exr:qcoh-large-degrees, và đó là $\mathcal{F}$ theo @thm:qcoh-gamma-star.

3. Nếu $M_{\geq e} \cong N_{\geq e}$ thì hai bó đẳng cấu với nhau, theo @exr:qcoh-large-degrees. Ngược lại, giả sử $\widetilde{M} \cong \widetilde{N}$. Với $e$ đủ lớn, phần 1 cho ta các đẳng cấu $S$-môđun phân bậc $M_{\geq e} \cong \Gamma_{\geq e}(\widetilde{M}) \cong \Gamma_{\geq e}(\widetilde{N}) \cong N_{\geq e}$.
:::

Vậy một bó mạch lạc trên $P$ là một môđun phân bậc hữu hạn, sai khác hữu hạn bậc. Nói riêng, $\widetilde{M} = 0$ khi và chỉ khi $M_m = 0$ với mọi $m$ đủ lớn. Trên một trường $A = k$, mỗi $M_m$ có số chiều hữu hạn, và một môđun phân bậc hữu hạn sinh $M$ không có phần tử khác không nào ở các bậc nằm rất xa phía dưới $0$. Vậy trên $k$, các môđun có bó bằng $0$ là các môđun có độ dài hữu hạn, chẳng hạn $k[x, y]/(x^2, xy, y^5)$.

Môđun $\Gamma_\ast(\mathcal{F})$ trên mọi bậc không nhất thiết hữu hạn sinh. Đối với bó chọc trời ở trên, môđun này khác không ở mỗi bậc $m < 0$. Một $S$-môđun phân bậc hữu hạn sinh thì bằng $0$ ở mọi bậc nhỏ hơn bậc nhỏ nhất của các phần tử sinh.

## Các lược đồ con chuẩn tắc xạ ảnh

Bây giờ cho $k$ là một trường và $X$ là một lược đồ con đóng khác rỗng của $\mathbb{P}^n_k$ với $n \geq 1$. Gọi $I \subseteq S = k[x_0, \dots, x_n]$ là iđêan bão hòa của $X$ (@thm:prj-saturation). Với một dạng $F \in S_m$, các điều sau là như nhau: $F$ thuộc $I$; với mỗi $i$, một $x_i^NF$ nào đó thuộc $I$; thu hẹp của $F$ lên $\mathcal{O}_X(m)$ bằng $0$ trên mỗi mảnh của $X$. Vậy vành tọa độ thuần nhất $T = S/I$ là một vành con của $\bigoplus_{m \geq 0}H^0(X, \mathcal{O}_X(m))$. Vành $T$ là vành của nón trên $X$, và nó phụ thuộc vào phép nhúng.

::: definition def:sfin-projectively-normal (Chuẩn tắc xạ ảnh) {lean="none: định nghĩa dùng iđêan bão hòa của một lược đồ con đóng của không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Một lược đồ con đóng khác rỗng $X$ của $\mathbb{P}^n_k$ có iđêan bão hòa $I$ được gọi là **chuẩn tắc xạ ảnh** nếu $S/I$ là một miền nguyên đóng nguyên.
:::

Đối với đường cong bậc bốn $C$ của Mục 4.1, vành $T$ là $k[s^4, s^3t, st^3, t^4]$. Phần tử $s^2t^2 = (s^3t)^2/s^4$ thuộc trường các thương của $T$, và bình phương của nó là $s^4 \cdot t^4 \in T$. Nhưng $s^2t^2 \notin T$. Vậy $C$ không chuẩn tắc xạ ảnh, mặc dù $C \cong \mathbb{P}^1_k$ là chuẩn tắc. Phần tử còn thiếu chính là phần tử sinh của $H^1(\mathcal{I}(1))$. Đây không phải là sự tình cờ.

::: proposition prop:sfin-projectively-normal (Chuẩn tắc xạ ảnh nghĩa là không có khoảng hở) {lean="none: phát biểu dùng đối đồng điều của một bó iđêan trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $X \subseteq \mathbb{P}^n_k$, $n \geq 1$, là một lược đồ con đóng nguyên và chuẩn tắc có số chiều ít nhất là $1$. Các điều kiện sau là tương đương.

1. Lược đồ $X$ là chuẩn tắc xạ ảnh.
2. Ánh xạ $S_m \to H^0(X, \mathcal{O}_X(m))$ là toàn ánh với mọi $m \geq 0$.
3. Ta có $H^1(\mathbb{P}^n_k, \mathcal{I}_X(m)) = 0$ với mọi $m \in \mathbb{Z}$.
:::

::: proof
Gọi $K$ là trường hàm của $X$, và bây giờ gọi $U_i$ là mảnh $x_i \neq 0$ của $X$. Ta bỏ đi các tọa độ triệt tiêu trên $X$, nên mỗi $U_i$ là khác rỗng và afin. Vành $B_i = \mathcal{O}_X(U_i)$ của nó là một miền nguyên Noether có trường các thương là $K$. Vành này đóng nguyên, theo @prop:mph-normal-affine. Vì $X$ là nguyên, một lát cắt của $\mathcal{O}_X(m)$ bằng $0$ trên một $U_i$ thì bằng $0$.

*Các bậc âm.* Cho $m > 0$ và $0 \neq s \in H^0(X, \mathcal{O}_X(-m))$. Vành $H^0(X, \mathcal{O}_X)$ là một miền nguyên có số chiều hữu hạn trên $k$, theo @thm:sfin-serre, nên nó là một trường. Trường này chứa $x_i^ms \neq 0$. Vậy $x_i^m$ không có không điểm trên $X$, và $X = U_i$ là afin với vành là một trường. Khi đó $\dim X = 0$, trái với giả thiết. Do đó $H^0(X, \mathcal{O}_X(m)) = 0$ với mọi $m < 0$.

*Vành $R = \bigoplus_{m \geq 0} H^0(X, \mathcal{O}_X(m))$ là đóng nguyên.* Cố định một tọa độ $x_0$ trong các tọa độ còn lại, và gửi $s \in H^0(X, \mathcal{O}_X(m))$ đến $(s/x_0^m)t^m \in K[t, t^{-1}]$. Đây là một đồng cấu vành đơn ánh. Một lát cắt trên $U_i$ là $bx_i^m$ với $b \in B_i$. Đặt $t_i = (x_i/x_0)t$. Khi đó ảnh của $R$ là giao của các vành $B_i[t_i, t_i^{-1}]$, vì các bậc $m < 0$ không cho ta gì. Mọi vành này đều có trường các thương là $K(t)$. Vậy chỉ cần chứng minh rằng $B[t, t^{-1}]$ là đóng nguyên với mỗi $B = B_i$.

Cho $f \in K(t)$ là nguyên trên $B[t, t^{-1}]$. Vành $K[t, t^{-1}]$ là một địa phương hóa của $K[t]$, nên nó đóng nguyên (@prop:intx-ufd-normal, @prop:intx-normal-local), và nó chứa $f$. Vành $B[t, t^{-1}, f]$ là một môđun hữu hạn trên $B[t, t^{-1}]$. Vậy có một phần tử $c \neq 0$ trong $B$ sao cho $cf^r \in B[t, t^{-1}]$ với mọi $r \geq 0$. Gọi $a \in K$ là hệ số đầu của $f$. Khi đó $ca^r \in B$ với mọi $r$, nên $B[a] \subseteq c^{-1}B$. Vì $B$ là Noether, $B[a]$ là một $B$-môđun hữu hạn. Vậy $a$ là nguyên trên $B$ và thuộc $B$. Ta trừ đi số hạng đầu và lặp lại. Mọi hệ số của $f$ đều thuộc $B$.

*Vành $R$ là bao đóng nguyên của $T$ trong trường các thương của $T$.* Theo @thm:sfin-gamma-star, $R$ là một $S$-môđun hữu hạn, nên nó nguyên trên $T$. Cho $u \in R_m$. Cũng định lý đó, áp dụng cho môđun $T$, chỉ ra rằng $T_{m'} = R_{m'}$ với $m'$ đủ lớn. Vậy $x_0^Nu \in T$ với một $N$ đủ lớn, và $u$ là một phân thức của các phần tử của $T$.

Do đó $T$ là đóng nguyên khi và chỉ khi $T = R$. Đây là sự tương đương của 1 và 2. Với $n \geq 2$, nhóm $H^1(\mathbb{P}^n_k, \mathcal{O}(m))$ bằng $0$ với mọi $m$. Như trong @eq:sfin-gap, khi đó nhóm $H^1(\mathcal{I}_X(m))$ là đối hạt nhân của $S_m \to H^0(X, \mathcal{O}_X(m))$. Với $m < 0$, nhóm này bằng $0$ theo bước đầu tiên, nên 2 và 3 tương đương. Với $n = 1$, chỉ có thể $X$ là $\mathbb{P}^1_k$. Khi đó $\mathcal{I}_X = 0$ và $T = S$, và cả ba phát biểu đều đúng.
:::

Ba miền giá trị của $m$ dùng ba lý do khác nhau: trường hợp $m < 0$ dùng số chiều, trường hợp $m = 0$ nói rằng $H^0(X, \mathcal{O}_X) = k$, và trường hợp $m > 0$ là câu hỏi về các thu hẹp của các dạng. Sau đây là những gì xảy ra ở các trường hợp biên.

- Cho $X$ là một điểm hữu tỉ của $\mathbb{P}^n_k$ với $n \geq 2$. Khi đó $T \cong k[x_0]$ là đóng nguyên. Nhưng $h^1(\mathcal{I}_X(m)) = 1$ với mọi $m < 0$. Vậy giả thiết về số chiều là cần thiết.
- Đường cong $\mathbb{P}^1_{\mathbb{C}}$ trên $k = \mathbb{R}$ là nguyên và chuẩn tắc, có số chiều $1$, và $H^0(\mathcal{O}) = \mathbb{C}$. Ánh xạ $S_0 = \mathbb{R} \to \mathbb{C}$ không là toàn ánh. Vậy không có phép nhúng nào trên $\mathbb{R}$ là chuẩn tắc xạ ảnh.
- Một giao đầy đủ nguyên và chuẩn tắc có số chiều ít nhất là $1$ thì chuẩn tắc xạ ảnh, theo phát biểu 2 và phần 1 của @thm:cpsp-intersection.

Nếu $H^0(X, \mathcal{O}_X) = k$ thì ta có thể làm mất các khoảng hở bằng một phép nhúng mới. Với $d \geq 1$, các đơn thức bậc $d$ theo $x_0, \dots, x_n$ xác định một phép nhúng đóng $v_d$ của $\mathbb{P}^n_k$ vào một không gian xạ ảnh $\mathbb{P}^N_k$ (@prop:prj-veronese và phần 2 của @prop:prj-maps). Hơn nữa, $v_d^\ast\mathcal{O}(1) \cong \mathcal{O}(d)$ theo @exr:lbd-segre.

::: corollary cor:sfin-veronese (Các phép nhúng Veronese bậc cao) {lean="none: phát biểu dùng các lược đồ con chuẩn tắc xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $X \subseteq \mathbb{P}^n_k$, $n \geq 1$, là một lược đồ con đóng nguyên và chuẩn tắc có số chiều ít nhất là $1$ và có $H^0(X, \mathcal{O}_X) = k$. Khi đó $v_d(X)$ là chuẩn tắc xạ ảnh với mọi $d$ đủ lớn.
:::

::: proof
Theo @thm:sfin-gamma-star, tồn tại một $d_0 \geq 1$ sao cho $S_m \to H^0(X, \mathcal{O}_X(m))$ là toàn ánh với mọi $m \geq d_0$. Cho $d \geq d_0$, và gọi $S'$ là vành đa thức của $\mathbb{P}^N_k$. Bó $\mathcal{O}(m)$ của $\mathbb{P}^N_k$ có thu hẹp là $\mathcal{O}_X(dm)$ trên $X \cong v_d(X)$. Một đơn thức bậc $dm$ là một tích của $m$ đơn thức bậc $d$. Vậy $S'_m \to S_{dm}$ là toàn ánh, và $S'_m \to H^0(X, \mathcal{O}_X(dm))$ là toàn ánh với $m \geq 1$. Với $m = 0$, ánh xạ này là toàn ánh theo giả thiết. Bây giờ hãy dùng @prop:sfin-projectively-normal.
:::

Đối với đường cong bậc bốn $C$, mọi khoảng hở đều ở bậc $1$. Vậy $d = 2$ là đủ: $v_2(C)$ là một đường cong chuẩn tắc xạ ảnh bậc $8$ trong $\mathbb{P}^9_k$.

::: check chk:sfin-graded

1. Đặt $M = k[x, y]/(x^2, xy, y^5)$. Tìm $\dim_k M_m$ với mọi $m$ và bó $\widetilde{M}$.
2. Cho $X$ là hợp rời của hai điểm hữu tỉ của $\mathbb{P}^2_k$. Với những $m$ nào thì $S_m \to H^0(X, \mathcal{O}_X(m))$ là toàn ánh? Lược đồ $X$ có chuẩn tắc xạ ảnh không?
3. Vì sao đường bậc ba xoắn là chuẩn tắc xạ ảnh?
:::
