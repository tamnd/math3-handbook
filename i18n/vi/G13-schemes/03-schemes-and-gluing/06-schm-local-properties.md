---
title: "Các tính chất trên các mảnh afin"
source: content/G13-schemes/03-schemes-and-gluing/06-schm-local-properties.md
source_hash: "c7b3c5c3"
translator: agent
reviewed_by: ""
---

## Bổ đề liên lạc

Ta muốn nói rằng một lược đồ là Noether hoặc rút gọn nếu các vành của nó như vậy. Một lược đồ có nhiều tập mở afin. Nếu ta biết một tính chất cho các vành của một phủ thì nó có đúng cho các vành của mọi tập mở afin không? Theo **bổ đề liên lạc afin**, hai điều kiện về tính chất đó là đủ, một điều kiện để đi xuống các tập nhỏ hơn và một điều kiện để quay trở lên.

::: lemma lem:schm-communication (Liên lạc afin)
Cho $P$ là một tính chất của vành chỉ phụ thuộc vào lớp đẳng cấu, với hai điều kiện.

1. *Xuống.* Nếu $A$ có $P$ thì $A_f$ có $P$ với mọi $f \in A$.
2. *Lên.* Nếu $f_1, \dots, f_n \in A$ sinh ra iđêan $A$ và mọi $A_{f_i}$ đều có $P$ thì $A$ có $P$. Trường hợp $n = 0$ nói rằng tính chất $P$ đúng với vành không.

Cho $X$ là một lược đồ với một phủ mở afin $X = \bigcup_i U_i$ sao cho mọi vành $\mathcal{O}_X(U_i)$ đều có $P$. Khi đó $\mathcal{O}_X(V)$ có $P$ với mọi tập mở afin $V \subseteq X$.
:::

::: proof
Cho $V$ là một tập mở afin với vành $A$. Với mỗi $x \in V$, chọn $i$ với $x \in U_i$. Theo phần 3 của @prop:schm-basis có một tập mở $W$ với $x \in W \subseteq U_i \cap V$ là tập mở cơ bản trong $U_i$ và trong $V$. Vậy $W = V_f$ với một $f \in A$ nào đó, và $\mathcal{O}_X(W) = A_f$. Cũng vành đó là địa phương hóa của $\mathcal{O}_X(U_i)$ tại một phần tử. Theo điều kiện 1 nó có $P$.

Các tập $V_f$ này phủ $V$, và $V$ là tựa compact (@prop:prsp-quasi-compact). Vậy $V = V_{f_1} \cup \dots \cup V_{f_n}$ với hữu hạn tập trong số đó. Không iđêan nguyên tố nào của $A$ chứa mọi $f_i$, nên chúng sinh ra iđêan $A$. Theo điều kiện 2, vành $A$ có $P$.
:::

::: lean lem:schm-communication
:::

Chứng minh này trước hết làm cho các mảnh nhỏ đi, rồi ghép hữu hạn mảnh trong số đó lại với nhau (@fig:schm-communication).

::: figure fig:schm-communication {fig=g13-schm-communication width=0.95}
Hai bước. Trái: tính chất đi xuống từ các tập $U_i$ đến các tập nhỏ, vốn là tập mở cơ bản trong một $U_i$ nào đó và trong $V$. Phải: hữu hạn tập nhỏ phủ $V$, và tính chất đi lên $V$.
:::

::: lemma lem:schm-examples (Ba tính chất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các điều kiện của @lem:schm-communication đúng với các tính chất sau của một vành $A$:

1. vành $A$ là Noether;
2. vành $A$ là rút gọn;
3. vành $A$ là một đại số hữu hạn sinh trên một vành cố định $B$, đối với các vành có một đồng cấu từ $B$ và các đẳng cấu $B$-tuyến tính.
:::

::: proof
*Xuống.* Một địa phương hóa của một vành Noether là Noether (@prop:lclz-noetherian). Nếu $(a/f^m)^r = 0$ trong $A_f$ với $r \ge 1$ thì $f^sa^r = 0$ trong $A$ với một $s \ge 1$ nào đó, nên $(f^sa)^r = 0$. Nếu $A$ là rút gọn thì $f^sa = 0$ và $a/f^m = 0$. Nếu $A$ được sinh bởi $a_1, \dots, a_r$ trên $B$ thì $A_f$ được sinh bởi các phần tử này và $1/f$.

*Lên.* Cho $f_1, \dots, f_n$ sinh ra iđêan $A$. Ta dùng điều sau: một $A$-môđun $M$ là $0$ nếu mọi $M_{f_i}$ đều là $0$. Mỗi iđêan nguyên tố nằm trong một $D(f_i)$ nào đó, nên mọi địa phương hóa của $M$ tại các iđêan nguyên tố đều là $0$, và phần 1 của @prop:lclz-exact-local cho $M = 0$. Với một phần tử $a$, ta áp dụng điều này cho môđun $Aa$: nếu $a = 0$ trong mọi $A_{f_i}$ thì $a = 0$.

1. Cho $I \subseteq A$ là một iđêan. Mỗi $I_{f_i}$ được sinh bởi hữu hạn phần tử, và ta có thể lấy chúng trong $I$. Gọi $J \subseteq I$ là iđêan do tất cả các phần tử này sinh ra, với mọi $i$. Khi đó $J_{f_i} = I_{f_i}$ với mọi $i$, nên $(I/J)_{f_i} = 0$ với mọi $i$, và $I = J$.
2. Nếu $a^r = 0$ trong $A$ thì $a = 0$ trong mỗi $A_{f_i}$. Vậy $a = 0$.
3. Cho $A_{f_i}$ được sinh trên $B$ bởi hữu hạn phân thức có tử số $a_{ij} \in A$ và mẫu số là các lũy thừa của $f_i$. Viết $1 = \sum_i c_if_i$. Gọi $A' \subseteq A$ là $B$-đại số con được sinh bởi mọi $a_{ij}$, mọi $f_i$ và mọi $c_i$. Khi đó $A'_{f_i} = A_{f_i}$. Các $f_i$ sinh ra iđêan $A'$ của $A'$, và $A'$-môđun $A/A'$ là $0$ trong mỗi địa phương hóa. Vậy $A = A'$.
:::

## Lược đồ rút gọn và lược đồ Noether

::: definition def:schm-reduced (Lược đồ rút gọn và lược đồ Noether)
Cho $X$ là một lược đồ.

- Ta gọi $X$ là một **lược đồ rút gọn** nếu $\mathcal{O}_X(U)$ là một vành rút gọn với mọi tập mở afin $U$.
- Ta gọi $X$ là *Noether địa phương* nếu $\mathcal{O}_X(U)$ là một vành Noether với mọi tập mở afin $U$. Nó là một **lược đồ Noether** nếu nó còn là tựa compact.
:::

::: lean def:schm-reduced
:::

Theo hai bổ đề, chỉ cần kiểm tra các vành của một phủ mở afin. Nếu $X$ là rút gọn thì $\mathcal{O}_X(U)$ là rút gọn với mọi tập mở $U$, vì một hàm bằng $0$ trên mỗi mảnh afin thì bằng $0$. Với các vành Noether, một khẳng định như vậy là sai: có những lược đồ Noether $X$ mà vành $\Gamma(X, \mathcal{O}_X)$ không phải là Noether. Lấy $\operatorname{Spec} k[x, y, \varepsilon]/(\varepsilon^2, y\varepsilon)$ bỏ đi điểm $(x, y, \varepsilon)$, tức là $D(x) \cup D(y)$. Trên $D(y)$ ta có $\varepsilon = 0$. Vậy vành các hàm toàn cục là $k[x, y] \oplus \varepsilon k[x, 1/x]$. Iđêan $\varepsilon k[x, 1/x]$ của nó không hữu hạn sinh, vì $y$ và $\varepsilon$ tác động lên iđêan này như $0$, và $k[x, 1/x]$ không phải là một $k[x]$-môđun hữu hạn sinh.

Một lược đồ Noether là một hợp hữu hạn của các phổ của các vành Noether, nên không gian của nó là một [[noetherian-space|không gian Noether]] (@prop:prsp-noetherian-space). Nói riêng, mọi tập mở của nó đều tựa compact, và nó có hữu hạn thành phần bất khả quy (@thm:prsp-components).

::: example ex:schm-nonreduced (Tính chất của một số lược đồ)
1. Không gian xạ ảnh $\mathbb{P}^n_A$ là Noether nếu $A$ là Noether, và là rút gọn nếu $A$ là rút gọn. Các vành của $n + 1$ mảnh của nó là các vành đa thức trên $A$.
2. Lược đồ $\operatorname{Spec} k[x, y]/(y^2)$ là Noether và không rút gọn. Không gian của nó là đường thẳng, và nó có hàm $y$ với giá trị $0$ tại mọi điểm.
3. Hợp rời của vô hạn bản sao của $\operatorname{Spec} k$ là Noether địa phương và không phải là Noether.
:::

## Lược đồ nguyên

::: definition def:schm-integral (Lược đồ nguyên)
Một lược đồ $X$ là một **lược đồ nguyên** nếu nó khác rỗng và $\mathcal{O}_X(U)$ là một miền nguyên với mọi tập mở khác rỗng $U \subseteq X$.
:::

::: lean def:schm-integral
:::

Điều kiện này không thuộc loại trong @lem:schm-communication. Lược đồ $\operatorname{Spec}(k \times k)$ là hợp của hai bản sao của $\operatorname{Spec} k$, và $k \times k$ không phải là một miền nguyên. Kết quả tiếp theo cho thấy điều còn thiếu (@fig:schm-integral).

::: proposition prop:schm-integral (Nguyên nghĩa là rút gọn và bất khả quy)
Một lược đồ $X$ là nguyên khi và chỉ khi nó là rút gọn và không gian của nó là bất khả quy. Nói riêng, $\operatorname{Spec} A$ là nguyên khi và chỉ khi $A$ là một miền nguyên.
:::

::: proof
Cho $X$ là nguyên. Một miền nguyên là một vành rút gọn, nên $X$ là rút gọn. Nếu $X$ không bất khả quy thì có hai tập mở khác rỗng và rời nhau $U$ và $V$, vì $X \ne \varnothing$. Theo các điều kiện bó, $\mathcal{O}_X(U \cup V) = \mathcal{O}_X(U) \times \mathcal{O}_X(V)$. Đây là một tích của hai vành khác không, nên nó không phải là một miền nguyên, mâu thuẫn.

Ngược lại, cho $X$ là rút gọn và bất khả quy, và cho $U \ne \varnothing$ là mở. Khi đó $U$ có một điểm, và $\mathcal{O}_X(U) \ne 0$. Cho $f, g \in \mathcal{O}_X(U)$ với $fg = 0$. Khi đó $U_f \cap U_g = U_{fg} = \varnothing$ (@prop:lrs-invertible). Các tập mở $U_f$ và $U_g$ của không gian bất khả quy $X$ rời nhau, nên một trong hai tập là rỗng, chẳng hạn $U_f$. Trên mỗi tập mở afin $W \subseteq U$, hàm $f$ nằm trong mọi iđêan nguyên tố của $\mathcal{O}_X(W)$. Vậy nó lũy linh ở đó (@thm:prsp-nilradical), và vì $X$ là rút gọn nên nó là $0$. Do đó $f = 0$.

Không gian $\operatorname{Spec} A$ là bất khả quy khi và chỉ khi $A$ có đúng một iđêan nguyên tố tối tiểu (@cor:prsp-minimal-components). Nếu $A$ cũng là rút gọn thì giao của mọi iđêan nguyên tố là $0$. Vậy iđêan nguyên tố tối tiểu này là $0$, và $A$ là một miền nguyên. Ngược lại, một miền nguyên là rút gọn với iđêan nguyên tố tối tiểu duy nhất là $0$.
:::

::: lean prop:schm-integral
:::

::: figure fig:schm-integral {fig=g13-schm-integral width=0.95}
Bốn lược đồ trên một trường $k$. Parabol là nguyên. Hai trục $xy = 0$ là rút gọn và khả quy. Đường thẳng với $y^2 = 0$ là bất khả quy và có một hàm lũy linh. Lược đồ $xy^2 = 0$ không rút gọn và cũng không bất khả quy: nó có hai thành phần, và một trong hai thành phần là dày.
:::

## Trường hàm

Một lược đồ nguyên $X$ có một điểm tổng quát $\eta$ với bao đóng là $X$ (@prop:schm-generic), và $\eta$ nằm trong mỗi tập mở khác rỗng.

::: proposition prop:schm-function-field (Trường hàm) {lean="none: thư viện này chưa phát biểu rằng thớ là một trường và là trường các thương của mỗi tập mở affine"}
Cho $X$ là một lược đồ nguyên với điểm tổng quát $\eta$. Thớ $K(X) = \mathcal{O}_{X,\eta}$ là một trường. Với mỗi tập mở afin khác rỗng $U$, nó là trường các thương của $\mathcal{O}_X(U)$. Với mỗi tập mở khác rỗng $U$, đồng cấu $\mathcal{O}_X(U) \to K(X)$ là đơn ánh. Với các tập mở khác rỗng $V \subseteq U$, phép thu hẹp $\mathcal{O}_X(U) \to \mathcal{O}_X(V)$ là đơn ánh.
:::

::: proof
Nếu $U$ là afin với miền nguyên $A = \mathcal{O}_X(U)$ thì $\eta$ là điểm tổng quát $(0)$ của $U$, và thớ là $A_{(0)}$, trường các thương. Vậy $A \to K(X)$ là đơn ánh. Cho $U$ là mở và cho $f \in \mathcal{O}_X(U)$ được gửi đến $0$ trong $K(X)$. Khi đó $f$ là $0$ trên mỗi tập mở afin khác rỗng trong $U$, nên $f = 0$. Đồng cấu đến $K(X)$ phân tích qua $\mathcal{O}_X(V)$, nên phép thu hẹp là đơn ánh.
:::

Trường $K(X)$ là **trường hàm của một lược đồ nguyên**. Mệnh đề nói rằng mọi hàm trên mọi tập mở của $X$ đều nằm trong một trường, và phép thu hẹp không thay đổi gì ngoài tên của miền xác định. Với lược đồ của một đa tạp bất khả quy trên $k$, nó là trường hàm của G7, vì cả hai đều là trường các thương của vành của một mảnh afin.

::: example ex:schm-function-field (Mặt phẳng số học)
Lược đồ $\operatorname{Spec}\mathbb{Z}[t]$ là nguyên, và trường hàm của nó là trường các thương $\mathbb{Q}(t)$. Lược đồ con mở $U_0$ của $\mathbb{P}^1_{\mathbb{Z}}$ là lược đồ này, nên ta cũng có $K(\mathbb{P}^1_{\mathbb{Z}}) = \mathbb{Q}(t)$. Trường hàm của $\operatorname{Spec}\mathbb{Z}$ là $\mathbb{Q}$. Một số hữu tỉ là một hàm trên một phần mở của $\operatorname{Spec}\mathbb{Z}$: số $3/5$ là một hàm trên $D(5)$.
:::

::: check chk:schm-local-properties
1. Những điều kiện nào của @lem:schm-communication không đúng với tính chất “$A$ là một miền nguyên”?
2. Tính chất “$A$ có nhiều nhất $10$ iđêan nguyên tố” có thỏa mãn cả hai điều kiện không?
3. Đường thẳng có hai gốc có phải là lược đồ nguyên không? Trường hàm của nó là gì?
4. Với $\operatorname{Spec}\mathbb{Z}/12$ và $\operatorname{Spec}\mathbb{Z}/8$, hãy quyết định xem chúng có là rút gọn, bất khả quy hay nguyên không.
:::
