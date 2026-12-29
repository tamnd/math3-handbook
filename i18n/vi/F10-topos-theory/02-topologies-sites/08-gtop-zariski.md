---
title: "Một site các vành"
source: content/F10-topos-theory/02-topologies-sites/08-gtop-zariski.md
source_hash: "38a25185"
translator: agent
reviewed_by: ""
---

Mục 2.1 đã dán một phân số có mẫu là lũy thừa của $2$ và một phân số có mẫu là lũy thừa của $3$ thành một số nguyên. Mục này biến ví dụ ấy thành một site. Trong mục này, một vành là một vành giao hoán có phần tử đơn vị $1$ (@def:rng-ring), và ta cho phép $1 = 0$.

## Phạm trù và kích thước của nó

Phạm trù $\mathsf{CRing}$ của mọi vành giao hoán không nhỏ, nên ta lấy một phần nhỏ của nó. Cho $\mathsf{CRing}_{\mathrm{fp}}$ là phạm trù có các vật là các vành $\mathbb{Z}[x_1, \dots, x_n] / I$, trong đó $n \in \mathbb{N}$ và $I$ được sinh bởi hữu hạn đa thức (@def:rng-generated-ideal). Các mũi tên của nó là mọi đồng cấu vành. Mỗi vật được cho bởi $n$ và một danh sách hữu hạn các đa thức, nên các vật tạo thành một tập hợp, và phạm trù này nhỏ. Các vật của nó là các vành *có trình bày hữu hạn*. Như Mục 2.1 đã giải thích, site sẽ là phạm trù đối: một mũi tên $A \to R$ của site là một đồng cấu vành $R \to A$.

## Làm khả nghịch một phần tử

Với một vành $R$ và $f \in R$, đặt $R[1/f] = R[x] / (x f - 1)$, với ánh xạ $\iota \colon R \to R[1/f]$, và cho $\bar x$ là lớp của $x$. Khi đó $\bar x \, \iota(f) = 1$.

::: lemma lem:gtop-localization (Làm khả nghịch một phần tử) {lean="none: Mathlib có các sự kiện này cho Localization.Away, và chương này không có liên kết với Lean"}
Cho $R$ là một vành và $f \in R$.

1. Với mỗi đồng cấu vành $\varphi \colon R \to S$ sao cho $\varphi(f)$ là phần tử khả nghịch, có đúng một đồng cấu vành $\psi \colon R[1/f] \to S$ với $\psi \iota = \varphi$.
2. Mỗi phần tử của $R[1/f]$ có dạng $\iota(r) \bar x^m$ với $r \in R$ và $m \ge 0$.
3. $\iota(r) = 0$ khi và chỉ khi $f^k r = 0$ với một $k \ge 0$ nào đó.
:::

::: proof
1. Theo @prop:pring-universal, có một đồng cấu vành $\Phi \colon R[x] \to S$ mở rộng $\varphi$ và đưa $x$ tới $\varphi(f)^{-1}$. Nó đưa $x f - 1$ tới $0$, nên nó đưa iđêan $(x f - 1)$ tới $0$. Theo @prop:rquo-universal, nó cho $\psi$. Mỗi $\psi$ với $\psi \iota = \varphi$ đưa $\bar x$ tới nghịch đảo của $\varphi(f)$, và $R[1/f]$ gồm các lớp của các đa thức. Vậy $\psi$ là duy nhất.
2. Lớp của $\sum_{k \le m} r_k x^k$ là $\iota\bigl(\sum_k r_k f^{m - k}\bigr) \bar x^m$, vì $\bar x^k = \iota(f)^{m-k} \bar x^m$.
3. Nếu $f^k r = 0$, thì $\iota(r) = \iota(r) (\bar x \, \iota(f))^k = \bar x^k \iota(f^k r) = 0$. Ngược lại, cho $r = (x f - 1) \sum_{k = 0}^{m} a_k x^k$ trong $R[x]$. So sánh các hệ số, ta được $r = -a_0$, rồi $a_k = f a_{k-1}$ với $1 \le k \le m$, và $f a_m = 0$. Vậy $a_k = f^k a_0$, và $f^{m+1} r = 0$.
:::

Một đồng cấu vành $u \colon R \to A$ là một *địa phương hóa tại* $f$ nếu $u(f)$ là phần tử khả nghịch và $u$ có tính chất của phần 1. Khi đó ánh xạ $R[1/f] \to A$ của phần 1 là một đẳng cấu, nên phần 2 và phần 3 đúng cho $u$, với $u(f)^{-1}$ thay cho $\bar x$. Với mỗi $f$, một vật của $\mathsf{CRing}_{\mathrm{fp}}$ có một địa phương hóa tại $f$ nằm ngay trong $\mathsf{CRing}_{\mathrm{fp}}$. Nếu $R = \mathbb{Z}[x_1, \dots, x_n] / (g_1, \dots, g_k)$ và $\tilde f$ là một đa thức có lớp là $f$, hãy lấy
$$ \mathbb{Z}[x_1, \dots, x_{n+1}] / (g_1, \dots, g_k, x_{n+1} \tilde f - 1) . $$
Theo @prop:pring-universal và @prop:rquo-universal, các ánh xạ từ vành này vào $S$ là các ánh xạ $\varphi \colon R \to S$ cùng với một nghịch đảo của $\varphi(f)$.

Sự kiện cuối cùng mà ta cần là về iđêan. Nếu $(f_1, \dots, f_n) = R$ và $M_1, \dots, M_n \ge 0$, thì $(f_1^{M_1}, \dots, f_n^{M_n}) = R$. Với $n = 0$, vành là vành không, và không có gì phải chứng minh. Trong trường hợp còn lại, cho $1 = \sum_i r_i f_i$ và $N = \sum_i M_i$. Khai triển $1 = (\sum_i r_i f_i)^N$. Trong mỗi số hạng, các số mũ $e_i$ của các $f_i$ có tổng bằng $N$, nên có một $e_i \ge M_i$.

## Site Zariski

::: definition def:gtop-zariski (Site Zariski) {lean="none: Mathlib có tôpô Zariski trên các lược đồ afin qua AlgebraicGeometry.Scheme.zariskiTopology, trong một bối cảnh khác, và chương này không có liên kết với Lean"}
Một *phủ Zariski* của một vành $R$ là một họ hữu hạn các đồng cấu vành $u_i \colon R \to A_i$, với $i = 1, \dots, n$ và $n \ge 0$. Mỗi $u_i$ phải là một địa phương hóa tại một $f_i \in R$ nào đó, và $(f_1, \dots, f_n) = R$. **Site Zariski** là $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ với tôpô mà các phủ Zariski sinh ra.
:::

Với $n = 0$, iđêan sinh bởi không phần tử nào là $\{0\}$. Vậy họ rỗng phủ $R$ khi và chỉ khi $0 = 1$ trong $R$, tức là khi và chỉ khi $R$ là vành không. Mục 10.7 cần trường hợp này.

::: proposition prop:gtop-zariski-basis (Các phủ Zariski tạo thành một cơ sở) {lean="none: chứng minh dùng dạng cơ sở của chương này, dạng không đòi hỏi tích thớ, và chương này không có liên kết với Lean"}
Các phủ Zariski thỏa mãn ba tiên đề của @def:gtop-pretopology trong $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$.
:::

::: proof
*Đẳng cấu.* Một đẳng cấu $u \colon R \to A$ là một địa phương hóa tại $1$, và $(1) = R$.

*Tính ổn định.* Cho $(u_i)$ là một phủ với các phần tử $f_i$, và cho $\varphi \colon R \to S$ là một đồng cấu vành. Cho $v_i \colon S \to B_i$ là một địa phương hóa tại $\varphi(f_i)$ trong $\mathsf{CRing}_{\mathrm{fp}}$. Từ $1 = \sum_i r_i f_i$ ta được $1 = \sum_i \varphi(r_i) \varphi(f_i)$, nên $(v_i)$ là một phủ của $S$. Vì $v_i \varphi(f_i)$ là phần tử khả nghịch, tính chất của $u_i$ cho một đồng cấu vành $w_i \colon A_i \to B_i$ với $w_i u_i = v_i \varphi$. Trong site, điều này nói rằng mỗi hợp thành của $\varphi$ với $v_i$ phân tích được qua $u_i$.

*Tính bắc cầu.* Cho $(u_i)$ là một phủ với các phần tử $f_i$, và với mỗi $i$ cho $(v_{ij})_j$ là một phủ của $A_i$ bởi các địa phương hóa tại $a_{ij}$. Theo phần 2 của @lem:gtop-localization, $a_{ij} = u_i(b_{ij}) u_i(f_i)^{-m}$, và ta có thể lấy một $m$ chung cho mọi $j$. Một tích là phần tử khả nghịch khi và chỉ khi mỗi thừa số là phần tử khả nghịch. Vậy $\psi \colon R \to S$ phân tích được qua $v_{ij} u_i$ khi và chỉ khi $\psi(f_i b_{ij})$ là phần tử khả nghịch, và khi đó phân tích được theo đúng một cách. Do đó $v_{ij} u_i$ là một địa phương hóa tại $f_i b_{ij}$.

Còn phải chỉ ra rằng các $f_i b_{ij}$ sinh ra $R$. Viết $1 = \sum_j c_{ij} a_{ij}$ trong $A_i$, với $c_{ij} = u_i(e_{ij}) u_i(f_i)^{-m}$. Khi đó $u_i\bigl(f_i^{2m} - \sum_j e_{ij} b_{ij}\bigr) = 0$. Theo phần 3 của @lem:gtop-localization, có $k \ge 1$ với $f_i^{2m + k} = \sum_j f_i^{k-1} e_{ij} (f_i b_{ij})$. Vậy một lũy thừa $f_i^{M_i}$ nằm trong iđêan $I$ sinh bởi các $f_i b_{ij}$. Theo sự kiện về iđêan, $I = R$.
:::

## Vành là một bó

Một tiền bó trên site là một hàm tử $\mathsf{CRing}_{\mathrm{fp}} \to \mathsf{Set}$. Tiền bó biểu diễn được của $B$ đưa $R$ tới tập các đồng cấu vành $B \to R$.

Với một phủ $(u_i)$ với các phần tử $f_i$, cho $u_{ij} \colon R \to A_{ij}$ là một địa phương hóa tại $f_i f_j$. Các phần tử $u_{ij}(f_i)$ và $u_{ij}(f_j)$ là các phần tử khả nghịch, nên $u_{ij} = g_{ij} u_i = h_{ij} u_j$ với các đồng cấu vành $g_{ij} \colon A_i \to A_{ij}$ và $h_{ij} \colon A_j \to A_{ij}$. Trong @fig:gtop-ring, các ánh xạ này là các ánh xạ từ $\mathbb{Z}[1/2]$ và $\mathbb{Z}[1/3]$ vào $\mathbb{Z}[1/6]$.

::: lemma lem:gtop-zariski-glue (Các phần tử dán được) {lean="none: phát biểu dùng các phủ của các vành có trình bày hữu hạn của chương này, và chương này không có liên kết với Lean"}
Cho $(u_i)$ là một phủ Zariski của $R$, và cho các $a_i \in A_i$ với $g_{ij}(a_i) = h_{ij}(a_j)$ với mọi $i$ và $j$. Khi đó có đúng một $r \in R$ với $u_i(r) = a_i$ cho mỗi $i$.
:::

::: proof
*Tính duy nhất.* Cho $u_i(r) = 0$ với mỗi $i$. Theo phần 3 của @lem:gtop-localization, có một $k$ chung với $f_i^k r = 0$ cho mỗi $i$. Theo sự kiện về iđêan, $1 = \sum_i s_i f_i^k$, nên $r = \sum_i s_i f_i^k r = 0$.

*Sự tồn tại.* Viết $a_i = u_i(b_i) u_i(f_i)^{-m}$ với một $m$ chung. Giả thiết cho $u_{ij}(b_i f_j^m - b_j f_i^m) = 0$, nên $(f_i f_j)^k (b_i f_j^m - b_j f_i^m) = 0$ với một $k$ chung. Đặt $b'_i = f_i^k b_i$ và $m' = m + k$. Khi đó $b'_i f_j^{m'} = b'_j f_i^{m'}$ và $a_i = u_i(b'_i) u_i(f_i)^{-m'}$. Chọn các $c_j$ với $\sum_j c_j f_j^{m'} = 1$, và đặt $r = \sum_j c_j b'_j$. Khi đó
$$ f_i^{m'} r = \sum_j c_j b'_j f_i^{m'} = \sum_j c_j f_j^{m'} b'_i = b'_i , $$
nên $u_i(r) = a_i$.
:::

Với $\mathbb{Z}$ và $f_1 = 2$, $f_2 = 3$, lấy $a_1 = 6/2$ và $a_2 = 9/3$. Ở đây $b_1 = 6$, $b_2 = 9$, $m = 1$ và $k = 0$, vì $6 \cdot 3 = 9 \cdot 2$. Với $1 = (-1) \cdot 2 + 1 \cdot 3$, chứng minh cho $r = -6 + 9 = 3$.

::: figure fig:gtop-ring {fig=f10-gtop-ring width=0.6}
Phủ của $\mathbb{Z}$ bởi $\mathbb{Z}[1/2]$ và $\mathbb{Z}[1/3]$, với các ánh xạ vào $\mathbb{Z}[1/6]$. Các phân số $6/2$ và $9/3$ có cùng một ảnh trong $\mathbb{Z}[1/6]$, và chúng dán thành số nguyên $3$. Chương trình kiểm tra phép dán cho mọi phân số $a/2^k$ và $b/3^m$ với $|a|, |b| \le 200$ và $k, m \le 3$.
:::

::: theorem thm:gtop-zariski-subcanonical (Site Zariski là dưới chính tắc) {lean="none: phát biểu dùng site các vành có trình bày hữu hạn của chương này, và chương này không có liên kết với Lean"}
Mỗi tiền bó biểu diễn được trên site Zariski là một bó.
:::

::: proof
Theo @prop:gtop-sheaf-basis, ta chỉ cần kiểm tra các phủ Zariski. Cho $(u_i \colon R \to A_i)$ là một phủ, và cho $x_i \colon B \to A_i$ là một họ tương thích cho tiền bó của $B$. Vì $g_{ij} u_i = h_{ij} u_j$, tính tương thích cho $g_{ij} x_i = h_{ij} x_j$. Với $b \in B$, @lem:gtop-zariski-glue cho đúng một $\psi(b) \in R$ với $u_i \psi(b) = x_i(b)$ cho mỗi $i$. Cả $\psi(b + b')$ và $\psi(b) + \psi(b')$ đều có các ảnh $x_i(b + b')$, nên chúng bằng nhau, và điều tương tự đúng cho các tích và cho $1$. Vậy $\psi \colon B \to R$ là một đồng cấu vành với $u_i \psi = x_i$, tức là một phần tử dán. Mỗi phần tử dán $\chi$ thỏa mãn $u_i \chi(b) = x_i(b)$, nên theo tính duy nhất trong @lem:gtop-zariski-glue, $\chi = \psi$.
:::

Với $B = \mathbb{Z}[x]$, theo @prop:pring-universal, một đồng cấu vành $B \to R$ là một phần tử của $R$. Vậy định lý nói rằng hàm tử đưa $R$ tới tập nền của nó là một bó. Trong @exr:gtop-units, các phần tử khả nghịch tạo thành một bó theo cùng cách ấy.

::: check chk:gtop-zariski
1. Vì sao họ $\mathbb{Z} \to \mathbb{Z}[1/2]$ có một thành viên không phải là một phủ Zariski của $\mathbb{Z}$?
2. Hãy dán $5/2 \in \mathbb{Z}[1/2]$ và $a_2 \in \mathbb{Z}[1/3]$, nếu bạn có thể. Những $a_2$ nào tương thích với nó?
3. Chỉ ra rằng mỗi vành $R$ được phủ bởi $R[1/f]$ và $R[1/(1 - f)]$ với mỗi $f \in R$.
:::
