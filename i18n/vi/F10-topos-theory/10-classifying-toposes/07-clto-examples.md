---
title: "Ba họ topos phân loại"
source: content/F10-topos-theory/10-classifying-toposes/07-clto-examples.md
source_hash: "c9886278"
translator: agent
reviewed_by: ""
---

Site cú pháp lớn và khó hình dung. Với nhiều lý thuyết, một site nhỏ hơn cho cùng một topos, theo phần về tính duy nhất của @thm:clto-classifying-topos. Mục này xét các lý thuyết đại số, các vành địa phương và lý thuyết của một site.

## Lý thuyết đại số

Một lý thuyết là *lý thuyết đại số* nếu nó có một loại, không có ký hiệu quan hệ nào, và chỉ có các tiên đề $\top \vdash_{\vec{x}} s = t$. Các mô hình của nó trong $\mathsf{Set}$ tạo thành một phạm trù $\mathbb{T}\text{-}\mathsf{mod}$. Cho $F(n)$ là mô hình tự do trên $x_1, \dots, x_n$, tức là các hạng thức theo modulo các phương trình chứng minh được. Một mô hình là *có trình bày hữu hạn* nếu nó đẳng cấu với một mô hình $\langle \vec{x} \mid \vec{s} = \vec{t} \rangle = F(n)/{\sim}$, với hữu hạn phương trình $s_i = t_i$, trong đó $\sim$ là quan hệ tương đẳng mà chúng sinh ra. Ta lấy các phép trình bày này làm các vật của $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$. Trong phạm trù đó, $F(n)$ là tổng của $n$ bản sao của $F(1)$, và $\langle \vec{x} \mid \vec{s} = \vec{t} \rangle$ là bộ đối cân bằng của hai ánh xạ $F(k) \rightrightarrows F(n)$ gửi $y_i$ đến $s_i$ và đến $t_i$. Vậy $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$ có các đối giới hạn hữu hạn. Với các vành, phạm trù này là $\mathsf{CRing}_{\mathrm{fp}}$.

::: theorem thm:clto-algebraic (Topos phân loại của các lý thuyết đại số) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{T}$ là một lý thuyết đại số. Khi đó $\mathsf{Set}[\mathbb{T}] \simeq [\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}, \mathsf{Set}]$. Mô hình generic là hàm tử $U$ gửi một mô hình đến tập của nó, với các phép toán của các mô hình.
:::

::: proof
*Kế hoạch.* Như trong Mục 10.1, ta chỉ ra rằng $\mathsf{PSh}(\mathcal{D})$ phân loại $\mathbb{T}$, với $\mathcal{D} = (\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}})^{\mathrm{op}}$. Phạm trù $\mathcal{D}$ có các giới hạn hữu hạn. Theo @thm:gmor-diaconescu và @thm:gmor-lex-extension, chỉ cần chứng minh $\mathsf{Lex}(\mathcal{D}, \mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$, tự nhiên theo $\mathcal{E}$.

*Từ hàm tử khớp trái đến mô hình.* Cho $A \colon \mathcal{D} \to \mathcal{E}$ bảo toàn các giới hạn hữu hạn, và đặt $R = A(F(1))$. Khi đó $A(F(n)) \cong R^n$. Một hạng thức $t$ theo $x_1, \dots, x_n$ là một phần tử của $F(n)$, tức là một ánh xạ $F(1) \to F(n)$, hay một mũi tên $F(n) \to F(1)$ của $\mathcal{D}$. Vậy $A$ cho một mũi tên $A(t) \colon R^n \to R$, và các ký hiệu cho một $\Sigma$-cấu trúc $M_A$ trên $R$. Phép thế các hạng thức là phép hợp thành trong $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$, nên $[\![ t ]\!]_{M_A} = A(t)$ bằng quy nạp theo $t$. Một tiên đề $s = t$ làm cho $s$ và $t$ là cùng một phần tử của $F(n)$, nên $A(s) = A(t)$, và $M_A$ là một mô hình. Với mỗi phép trình bày $P = \langle \vec{x} \mid \vec{s} = \vec{t} \rangle$, mũi tên $P \to F(n)$ của $\mathcal{D}$ là bộ cân bằng của hai mũi tên đến $F(k)$, và $A$ bảo toàn nó. Vậy $A(P) \cong [\![ \vec{x} . \bigwedge_i s_i = t_i ]\!]_{M_A}$.

*Từ mô hình đến hàm tử khớp trái.* Cho $M$ là một mô hình trong $\mathcal{E}$. Gửi $P$ đến $\{\vec{x} . \bigwedge_i s_i = t_i\}$ trong $\mathcal{C}_{\mathbb{T}}$. Một ánh xạ mô hình $Q = \langle \vec{y} \mid \dots \rangle \to P$ gửi mỗi $y_j$ đến lớp của một hạng thức $u_j(\vec{x})$. Nó cho mũi tên $\bigwedge_i s_i = t_i \wedge \vec{y} = \vec{u}$ của $\mathcal{C}_{\mathbb{T}}$. Các tính chất của mũi tên này đúng vì các phương trình của $Q$, với $\vec{u}$ thay cho $\vec{y}$, suy ra từ các phương trình của $P$ theo các quy tắc đẳng thức. Đây là một hàm tử $\iota \colon \mathcal{D} \to \mathcal{C}_{\mathbb{T}}$. Nó bảo toàn các tích và các bộ cân bằng, theo phần 1 của @prop:clto-syntactic-structure. Cho $A_M = F_M \iota$, với $F_M$ lấy từ @thm:clto-models-functors. Khi đó $A_M(F(1)) = M$ và $A_M(t) = [\![ t ]\!]_M$.

*Tương đương.* Mỗi vật của $\mathcal{D}$ là một bộ cân bằng của hai mũi tên giữa các lũy thừa của $F(1)$, và các mũi tên này là các bộ hạng thức. Vậy một hàm tử khớp trái được xác định sai khác đẳng cấu bởi $M_A$, và $A_{M_A} \cong A$. Một phép biến đổi $\alpha \colon A \Rightarrow B$ được xác định bởi $\alpha_{F(1)}$, nhờ các phép chiếu và vì các bộ cân bằng là đơn cấu. Tính tự nhiên tại các mũi tên $A(t)$ nói rằng $\alpha_{F(1)}$ là một đồng cấu. Ngược lại, một đồng cấu $h$ cho $\alpha_{F(n)} = h^n$, và $h^n$ ánh xạ mỗi bộ cân bằng vào bộ cân bằng tương ứng. Mô hình generic tương ứng với hàm tử Yoneda tại $F(1)$, tức là $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}(F(1), -) \cong U$.
:::

## Vành địa phương

Theo @thm:clto-algebraic, lý thuyết các vành giao hoán có topos phân loại $[\mathsf{CRing}_{\mathrm{fp}}, \mathsf{Set}] = \mathsf{PSh}(\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}})$. Mô hình generic của nó là vành $U$, với $U(B) = B$. Lý thuyết các vành địa phương thêm hai tiên đề mạch lạc $0 = 1 \vdash_{()} \bot$ và $\top \vdash_{x} \exists y \, (x y = 1) \vee \exists y \, ((1 - x) y = 1)$.

::: theorem thm:clto-local-rings (Topos Zariski) {lean="none: chương này không có liên kết với Lean"}
Topos $\mathsf{Sh}(\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}, J_{\mathrm{Zar}})$ các bó trên site Zariski (@def:gtop-zariski) phân loại các vành địa phương. Mô hình generic của nó là $U$.
:::

Topos này là **topos Zariski**. Ở đây một đồng cấu giữa các vành địa phương là một đồng cấu vành. Nó không nhất thiết phản ánh các phần tử khả nghịch, vì bộ ký hiệu không có ký hiệu nào cho “khả nghịch”.

::: proof
*Kế hoạch.* Theo chứng minh của @thm:clto-algebraic, một vành $R$ trong $\mathcal{E}$ là một hàm tử khớp trái $A \colon \mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}} \to \mathcal{E}$. Theo @thm:gmor-continuous, chỉ cần chỉ ra rằng $R$ là vành địa phương khi và chỉ khi $A$ liên tục. Các phủ Zariski tạo thành một cơ sở (@prop:gtop-zariski-basis), nên chỉ cần tính liên tục đối với chúng.

Cho $B = \langle \vec{x} \mid \vec{p} = 0 \rangle$ và $f \in B$, viết dưới dạng một hạng thức $f(\vec{x})$. Khi đó $B[1/f] = \langle \vec{x}, y \mid \vec{p} = 0, \, y f = 1 \rangle$. Vậy $A(B[1/f])$ là $[\![ \vec{x}, y . \vec{p} = 0 \wedge y f = 1 ]\!]_R$. Phần tử nghịch đảo là duy nhất, nên phép chiếu của vật này xuống $A(B) = [\![ \vec{x} . \vec{p} = 0 ]\!]_R$ là đơn cấu, với ảnh $[\![ \vec{p} = 0 \wedge \exists y \, (y f = 1) ]\!]_R$. Một phủ Zariski $(f_1, \dots, f_n)$ của $B$ được gửi đến một họ toàn cấu đồng thời khi và chỉ khi
$$ [\![ \vec{p} = 0 ]\!]_R = \textstyle\bigvee_{i = 1}^{n} [\![ \vec{p} = 0 \wedge \exists y \, (y f_i = 1) ]\!]_R . $$

*Từ liên tục suy ra địa phương.* Họ rỗng phủ $\mathbb{Z}/(1) = \langle \; \mid 1 = 0 \rangle$, nên $[\![ 0 = 1 ]\!]_R = 0$, đó là tiên đề thứ nhất. Họ $(x, 1 - x)$ phủ $\mathbb{Z}[x]$, vì $x + (1 - x) = 1$. Điều này cho tiên đề thứ hai.

*Từ địa phương suy ra liên tục.* Trước hết, các vành địa phương thỏa mãn $\exists z \, (z (a_1 + \dots + a_n) = 1) \vdash_{\vec{a}} \bigvee_{i} \exists y \, (y a_i = 1)$ với mỗi $n \ge 0$. Với $n = 0$, tổng bằng $0$, và $z \cdot 0 = 1$ cho $0 = 1$, rồi cho $\bot$. Với $n = 1$, hai công thức là một. Với $n \ge 2$, $z a_1 + z (a_2 + \dots + a_n) = 1$. Tiên đề thứ hai với $x = z a_1$ làm cho $z a_1$ hoặc $1 - z a_1$ khả nghịch. Trong trường hợp thứ nhất $a_1$ khả nghịch, và trong trường hợp thứ hai $a_2 + \dots + a_n$ khả nghịch, và ta áp dụng quy nạp. Bây giờ cho $\sum_i g_i f_i = 1$ trong $B$. Các tiên đề vành chứng minh được $\vec{p} = 0 \vdash \sum_i g_i f_i = 1$. Vậy trên $[\![ \vec{p} = 0 ]\!]_R$ có một $g_i f_i$ khả nghịch, và khi đó $f_i$ khả nghịch. Đó là phương trình đã nêu ở trên, theo @thm:clto-soundness.
:::

::: example ex:clto-continuous-functions (Các phần tử khả nghịch của một vành hàm)
Cho $X$ là một không gian và $\mathcal{C}_X$ là bó các hàm thực liên tục, một vành trong $\mathsf{Sh}(X)$. Theo @cor:intl-site-forcing, một lát cắt $f$ trên $V$ thuộc $[\![ x . \exists y \, (x y = 1) ]\!]$ khi $V$ có một phủ mà trên mỗi phần của nó $f$ có nghịch đảo. Các nghịch đảo là duy nhất và dán được với nhau, nên điều này có nghĩa là $f$ không có không điểm nào trên $V$. Các tập mà trên đó $f \ne 0$ và $1 - f \ne 0$ là mở và phủ $V$, vì $f$ và $1 - f$ không có không điểm chung. Và $0 = 1$ chỉ đúng trên $\varnothing$. Vậy $\mathcal{C}_X$ là một vành địa phương, được phân loại bởi một cấu xạ hình học từ $\mathsf{Sh}(X)$ vào topos Zariski. @fig:clto-local-ring vẽ phủ này.
:::

::: figure fig:clto-local-ring {fig=f10-clto-local-ring width=0.85}
Đồ thị của một hàm $f$ trên $[0, 1]$ và của $1 - f$. Bên dưới là tập mở mà trên đó $f \ne 0$ và tập mở mà trên đó $1 - f \ne 0$. Hai tập này phủ đoạn thẳng, nên trên mỗi mảnh, $f$ hoặc $1 - f$ có nghịch đảo. Chương trình tìm các không điểm của $f$ và của $1 - f$ trên một lưới mịn và kiểm tra rằng không có điểm nào là không điểm của cả hai.
:::

## Mỗi topos phân loại một lý thuyết

::: theorem thm:clto-every-topos (Mỗi topos Grothendieck phân loại một lý thuyết) {lean="none: chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site nhỏ. Có một lý thuyết hình học $\mathbb{T}_{\mathcal{C}, J}$ với $\mathsf{Set}[\mathbb{T}_{\mathcal{C}, J}] \simeq \mathsf{Sh}(\mathcal{C}, J)$. Vậy mỗi topos Grothendieck là một topos phân loại.
:::

::: proof
Lý thuyết có một loại cho mỗi vật $c$, và một ký hiệu hàm $u \colon d \to c$ cho mỗi mũi tên $u \colon d \to c$. Các tiên đề của nó như sau.

1. $\top \vdash_{x : c} 1_c(x) = x$, và $\top \vdash_{x : e} (u v)(x) = u(v(x))$ với $u$ và $v$ hợp thành được.
2. (F1) $\top \vdash_{()} \bigvee_{c} \exists x \colon c \, \top$.
3. (F2) $\top \vdash_{x : c, \, x' : c'} \bigvee \exists z \colon e \, (u(z) = x \wedge u'(z) = x')$, lấy trên mọi cặp $u \colon e \to c$, $u' \colon e \to c'$.
4. (F3) $f(x) = g(x) \vdash_{x : c} \bigvee \exists z \colon e \, (h(z) = x)$, với $f, g \colon c \to c'$, lấy trên mọi $h \colon e \to c$ với $f h = g h$.
5. (Tính liên tục) $\top \vdash_{x : c} \bigvee_{g \in S} \exists y \, (g(y) = x)$, với mỗi $S \in J(c)$.

Các phép hợp được lấy trên các tập, vì $\mathcal{C}$ nhỏ. Một cấu trúc thỏa mãn các tiên đề của nhóm 1 là một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$, và một đồng cấu là một phép biến đổi tự nhiên. Trong một topos, một họ các ánh xạ vào $X$ là toàn cấu đồng thời khi và chỉ khi hợp các ảnh của chúng là $X$. Vậy các tiên đề (F1) đến (F3) nói rằng các họ của @def:gmor-filtering là toàn cấu đồng thời, và nhóm cuối nói rằng $A$ liên tục. Theo @thm:gmor-filtering, các mô hình là các hàm tử phẳng liên tục. Theo @thm:gmor-continuous, $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J))$, tự nhiên theo $\mathcal{E}$. Cho $N$ là mô hình tương ứng với mũi tên đồng nhất của $\mathsf{Sh}(\mathcal{C}, J)$. Theo tính tự nhiên, mô hình của $f$ là $f^\ast N$. Vậy phần về tính duy nhất của @thm:clto-classifying-topos cho khẳng định.
:::

Một topos có thể phân loại nhiều lý thuyết. Lý thuyết $\mathbb{T}_{\mathcal{C}, J}$ phụ thuộc vào site, và Mục 10.9 trở lại vấn đề này.

::: check chk:clto-examples
1. Cấu xạ hình học $\mathsf{Set} \to [\mathsf{CRing}_{\mathrm{fp}}, \mathsf{Set}]$ có ảnh ngược $\operatorname{ev}_{\mathbb{Z}[x]}$ phân loại vành nào?
2. Với site có một vật và chỉ có mũi tên đồng nhất, và tôpô chỉ có sàng cực đại, các mô hình của $\mathbb{T}_{\mathcal{C}, J}$ trong $\mathsf{Set}$ là gì?
:::
