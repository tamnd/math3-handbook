---
title: "Lời giải"
source: content/A10-homological-algebra/04-derived-functors/solutions.md
source_hash: "892c2753"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:drvf-opening
1. Các phần tử với $sa = -a$ là các $(u, -u)$. Với $a' = (x, y)$, $sa' - a' = (y - x, x - y)$, và điều này cho mọi phần tử đó. Vậy $T^1(A) = 0$.
2. Cho $sa = -a$, và cho $a'$ là phần tử với $2a' = -a$. Khi đó $2(sa' - a') = a + a = 2a$, nên $sa' - a' = a$.
:::

::: answer chk:drvf-derived
1. $R^1F(M) \cong M/2M = 0$. Ngoài ra, $M$ là nội xạ.
2. Cho $0 \to P_1 \to P_0 \to M \to 0$ là khớp với các nhóm tự do. Theo bổ đề con rắn cho phép nhân với $2$, hạt nhân của $P_1/2P_1 \to P_0/2P_0$ là $\{m \in M : 2m = 0\}$. Vậy đây là $L_1G(M)$, và $L_iG = 0$ với $i \geq 2$.
3. $F$ gửi nó đến một dãy khớp ngắn.
:::

::: answer chk:drvf-universal
1. Chỉ có $\delta$-hàm tử với $T^i = 0$ với mọi $i > 0$, theo @cor:drvf-universal, vì các hàm tử dẫn xuất của một hàm tử khớp là $0$.
2. Phức là $\mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \cdots$. Vậy các nhóm là $\mathbb{Z}$ ở bậc $0$, $0$ ở các bậc lẻ, và $\mathbb{Z}/2$ ở các bậc chẵn từ $2$ trở đi.
3. Chỉ hợp thành $S^i(B) \to S^i(C) \to S^{i+1}(A)$ phải là $0$. Tính khớp được dùng cho $T$.
:::

::: answer chk:drvf-acyclic
1. Các nhóm với $M = 2M$, chẳng hạn $\mathbb{Z}[1/2]$, vốn không chia được cho $3$.
2. Cả hai số hạng bên phải là acyclic, vì phép nhân với $2$ là toàn ánh. $F$ cho $0 \to \mathbb{Z}/2$. Vậy $R^1F(\mathbb{Z}) = \mathbb{Z}/2$, và các nhóm khác là $0$.
3. Chứng minh bắt đầu ở một vị trí mà tại đó $Z^i(C) = 0$. Với $\cdots \to \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \to \cdots$ trên $\mathbb{Z}/4$ và $F = \operatorname{Hom}(\mathbb{Z}/2, -)$, các số hạng là nội xạ, và $F(C)$ có các số hạng $\mathbb{Z}/2$ và mọi ánh xạ là $0$.
:::

::: answer chk:drvf-lim
1. Mọi ánh xạ là đẳng cấu, nên $\lim = \mathbb{Q}$ và $R^1\lim = 0$.
2. Không. $x_n = 8x_{n+3} = 0$ với mọi $n$.
3. $x_n = -1$ với mọi $n$.
:::

::: answer chk:drvf-sheaf
1. Mọi lát cắt toàn cục của $\mathcal{G}/\mathcal{F}$ là ảnh của một lát cắt toàn cục của $\mathcal{G}$.
2. Nó là $0$. Trên $U$, lôgarit chính là một lôgarit liên tục của $z$, và $\delta$ giao hoán với phép thu hẹp.
3. Một lát cắt là $0$ gần $x$ chỉ khi mầm của nó tại $x$ là $0$. Lát cắt hằng $1$ của $\underline{\mathbb{Z}}$ khác $0$ gần mọi điểm.
:::

::: answer chk:drvf-flasque
1. Không. Lát cắt trên $(0, 1) \cup (2, 3)$ là $0$ trên khoảng thứ nhất và $1$ trên khoảng thứ hai không mở rộng được.
2. Các nhóm của $U \cap V = \varnothing$ là $0$. Vậy $H^i(X, \mathcal{F}) \cong H^i(U, \mathcal{F}) \oplus H^i(V, \mathcal{F})$ với mọi $i$.
3. Các thớ của $i_\ast\mathcal{G}$ tại các điểm biên của $Z$ không nhất thiết là $0$, và $i_\ast$ không nhất thiết là khớp.
:::

::: answer chk:drvf-circle
1. Trong số Lebesgue. Nó cho một cách cắt thành hữu hạn mảnh, nên phép quy nạp kết thúc.
2. Giao là hợp của hai cung mở rời nhau, và một cung mở đồng phôi với một khoảng mở. Vậy $H^0(U \cap V, A) = A \oplus A$, và dãy giống như với các cung đóng. $H^1(S^1, A) \cong A$.
3. Hai trong các đoạn lập thành một khoảng. Đoạn thứ ba gặp nó tại một điểm. Theo @prop:drvf-mayer-vietoris-closed và lập luận cho $L_{k+1}$, $H^0(X, A) = A$ và mọi nhóm khác là $0$.
:::

## Lời giải

::: solution exr:drvf-exact
$F(\mathbb{Q}) = \mathbb{Q}$ và $F(\mathbb{Q}/\mathbb{Z}) = 0$. Vậy $R^0F(\mathbb{Z}) = \mathbb{Q} = F(\mathbb{Z})$, và mọi $R^iF(\mathbb{Z})$ khác là $0$. Hàm tử này là khớp, vì $\mathbb{Q}$ là phẳng, và với một hàm tử khớp, $F(I)$ là một giải thức của $F(A)$.
:::

::: solution exr:drvf-injective
1. Phức có $I$ ở bậc $0$ là một giải thức nội xạ của $I$. Vậy $R^0F(I) = F(I)$ và $R^iF(I) = 0$ với $i > 0$.
2. $R^iF$ là cộng tính, nên $R^iF(A)$ là một hạng tử trực tiếp của $R^iF(A \oplus A') = 0$.
:::

::: solution exr:drvf-constant-tower
Với các ánh xạ $1$, giới hạn là $M$, và $R^1\lim = 0$, vì các ánh xạ là toàn ánh. Với các ánh xạ $0$, $\Delta$ là đồng nhất của $\prod M_n$. Vậy cả hai nhóm là $0$.
:::

::: solution exr:drvf-flasque-sections
1. Hợp thành $\mathcal{F}(X) \to \mathcal{F}(V) \to \mathcal{F}(U)$ là toàn ánh, nên ánh xạ thứ hai cũng vậy.
2. Theo điều kiện bó, có một lát cắt trên $U \cup V$ mở rộng cả hai. Nó mở rộng lên $X$, vì $\mathcal{F}$ là nhão.
:::

::: solution exr:drvf-hom
$F(M) = \{m \in M : nm = 0\} \oplus M$. Hạng tử thứ hai là một hàm tử khớp theo $M$, và các hàm tử dẫn xuất là cộng tính theo $F$. Với hạng tử thứ nhất, ta lập luận như trong @ex:drvf-two-torsion với $n$ thay cho $2$. Vậy $R^1F(M) \cong M/nM$, và $R^iF(M) = 0$ với $i \geq 2$.
:::

::: solution exr:drvf-shifting
Cho $C^0 = A$, cho $C^j$ là ảnh của $Q^{j-1} \to Q^j$ với $0 < j < n$, và cho $C^n = C$. Khi đó $0 \to C^j \to Q^j \to C^{j+1} \to 0$ là khớp với $0 \leq j < n$. Trong @eq:drvf-long, các số hạng $R^iF(Q^j)$ với $i \geq 1$ là $0$. Vậy $R^iF(C^{j+1}) \cong R^{i+1}F(C^j)$ với $i \geq 1$. Sau $n$ bước, $R^iF(C) \cong R^{i+n}F(A)$. Sau $n - 1$ bước, $R^nF(A) \cong R^1F(C^{n-1})$, và đây là đối hạt nhân của $F(Q^{n-1}) \to F(C)$.
:::

::: solution exr:drvf-mittag-leffler
Cho $M'_n$ là ảnh của $M_k \to M_n$ với mọi $k$ lớn. Lấy $k$ đủ lớn cho cả $n$ và $n + 1$. Khi đó $M_k \to M'_{n+1} \to M'_n$ là toàn ánh, nên các ánh xạ của tháp $M'$ là toàn ánh và $R^1\lim M'_n = 0$ theo @thm:drvf-lim.

Cho $N_n = M_n/M'_n$. Với mỗi $n$, ánh xạ $N_k \to N_n$ là $0$ với mọi $k$ lớn. Với $y$ cho trước, cho $x_n$ là tổng của các ảnh của $y_n, y_{n+1}, y_{n+2}, \dots$ trong $N_n$. Tổng này là hữu hạn, và $x_n - f_n(x_{n+1}) = y_n$. Vậy $R^1\lim N_n = 0$. Mà $R^1\lim M'_n \to R^1\lim M_n \to R^1\lim N_n$ là khớp theo @eq:drvf-lim-sequence, nên $R^1\lim M_n = 0$.
:::

::: solution exr:drvf-skyscraper
Ánh xạ thu hẹp từ $X$ đến $U$ là đồng nhất của $E$ nếu $x \in U$, và là ánh xạ $E \to 0$ nếu không. Cả hai là toàn ánh. Vậy $H^0(X, x_\ast E) = E$ và $H^i(X, x_\ast E) = 0$ với $i > 0$. Ta đã không dùng giả thiết $x$ là đóng.
:::

::: solution exr:drvf-irreducible
Một tập mở khác rỗng $U$ là liên thông, vì nó không là hợp của hai tập mở khác rỗng rời nhau. Vậy một hàm hằng địa phương trên $U$ là hằng, $\underline{A}(U) = A$, và ánh xạ thu hẹp từ $X$ đến $U$ là đồng nhất. Với $U = \varnothing$, đích là $0$. Vậy $H^0(X, A) = A$ và $H^i(X, A) = 0$ với $i > 0$.
:::

::: solution exr:drvf-discrete
Theo @prop:shv-discrete, $\mathcal{F}(X) = \prod_x \mathcal{F}_x$. Đây là một hàm tử khớp theo $\mathcal{F}$. Vậy $H^0(X, \mathcal{F}) = \prod_x \mathcal{F}_x$, và các nhóm khác là $0$.
:::

::: solution exr:drvf-figure-eight
Cho $Z_1$ và $Z_2$ là hai đường tròn. Chúng là các tập đóng và gặp nhau tại một điểm $p$. Ánh xạ $H^0(Z_1, \mathbb{Z}) \oplus H^0(Z_2, \mathbb{Z}) \to H^0(\{p\}, \mathbb{Z})$ là $(x, y) \mapsto x - y$. Nó là toàn ánh, với hạt nhân $\mathbb{Z}$. Vậy theo @eq:drvf-mayer-vietoris-closed và @prop:drvf-circle, $H^0(X, \mathbb{Z}) = \mathbb{Z}$, $H^1(X, \mathbb{Z}) \cong \mathbb{Z}^2$ và $H^i(X, \mathbb{Z}) = 0$ với $i \geq 2$. Với $n$ đường tròn, thêm từng đường tròn một. Cùng lập luận đó cho $H^1 \cong \mathbb{Z}^n$.
:::

::: solution exr:drvf-finite-dimensional
1. Các ảnh trong $M_n$ lập thành một dây chuyền giảm các không gian con của một không gian hữu hạn chiều, nên dây chuyền là hằng từ một vị trí nào đó trở đi. Dùng @prop:drvf-mittag-leffler.
2. Theo phần 1, $R^1\lim H^{i-1}(C_n) = 0$. Dùng @eq:drvf-milnor.
3. Cho $V$ có cơ sở $e_0, e_1, \dots$, và cho $M_n$ là không gian sinh bởi các $e_j$ với $j \geq n$, với các phép nhúng. Dãy $0 \to M_n \to V \to V/M_n \to 0$ cho thấy rằng $R^1\lim M_n$ là đối hạt nhân của $V \to \lim V/M_n$. Giới hạn gồm mọi tổng vô hạn $\sum c_je_j$, và $V$ gồm các tổng hữu hạn.
:::

::: solution exr:drvf-extension-by-zero
1. Ánh xạ thứ hai là toàn ánh trên các thớ: tại $x \in Z$, nó là đồng nhất của $\mathcal{F}_x$, và tại $x \in U$, đích của nó là $0$. Vậy thớ của hạt nhân là $\mathcal{F}_x$ với $x \in U$ và $0$ với $x \in Z$.
2. Với @prop:drvf-closed, nó là $\cdots \to H^n(X, j_!(\mathcal{F}|_U)) \to H^n(X, \mathcal{F}) \to H^n(Z, \mathcal{F}) \to H^{n+1}(X, j_!(\mathcal{F}|_U)) \to \cdots$.
3. Ở đây $Z = \{0, 1\}$, và dãy chứa $\mathbb{Z} \to \mathbb{Z}^2 \to H^1(X, j_!(\mathcal{F}|_U)) \to H^1([0, 1], \mathbb{Z}) = 0$, trong đó ánh xạ thứ nhất là $x \mapsto (x, x)$. Vậy nhóm là $\mathbb{Z}$. Nhưng $H^1(U, \mathbb{Z}) = 0$ theo @thm:drvf-interval. Hàm tử $j_!$ không giữ đối đồng điều.
:::

::: solution exr:drvf-products
Cho $A_j \to I_j$ là các giải thức nội xạ. Một tích các vật nội xạ là nội xạ, và các tích là khớp, nên $\prod A_j \to \prod I_j$ là một giải thức nội xạ. Vậy $R^iF(\prod A_j) = H^i(\prod F(I_j)) = \prod H^i(F(I_j))$, vì các tích là khớp trong $\mathcal{B}$. Nếu các tích không khớp trong $\mathcal{A}$, thì $\prod I_j$ không nhất thiết là một giải thức.
:::

::: solution exr:drvf-countable
1. Có một $n$ mà với nó các ảnh $A_k$ của $M_{n+k}$ trong $G = M_n$ không trở thành hằng. Tháp $k \mapsto M_{n+k}$ có cùng $\lim$ và $R^1\lim$ như $M$, vì ta có thể chọn hữu hạn $x_j$ còn thiếu sau đó. Nó đi toàn ánh lên tháp $A$. Vì $R^2\lim = 0$, $R^1\lim$ giữ các toàn ánh.
2. Tháp hằng $G$ có $R^1\lim = 0$. Vậy @eq:drvf-lim-sequence cho $0 \to A_k \to G \to G/A_k \to 0$ cho đối hạt nhân. Các ánh xạ $G/A_{k+1} \to G/A_k$ là toàn ánh, và vô hạn ánh xạ trong số đó có hạt nhân khác $0$. Vậy ở vô hạn bước có ít nhất hai lựa chọn cho thành phần tiếp theo của một phần tử của giới hạn, và $\lim G/A_k$ không đếm được. Ảnh của $G$ là đếm được. Vậy đối hạt nhân không đếm được. Nếu điều kiện đúng, dùng @prop:drvf-mittag-leffler.
3. Cho $(g_n)$ tác động lên $(x_n)$ bằng $g_n x_n f_n(g_{n+1})^{-1}$. Các quỹ đạo lập thành một tập hợp có một điểm gốc. Phần 1 cần tính chất rằng tập hợp này giữ các toàn ánh, và ta kiểm tra điều đó trực tiếp. Trong phần 2, các nhóm con $A_k$ không nhất thiết là chuẩn tắc, nên ta làm việc với các tập $G/A_k$ gồm các lớp kề và tác động của $G$ lên giới hạn của chúng. Lập luận đếm còn lại.
:::

::: solution exr:drvf-directed
1. Nếu $m$ là phần tử lớn nhất, thì $\lim M = M_m$, và biểu thức này là khớp theo $M$.
2. Phép thu hẹp là khớp, vì tính khớp được kiểm tra ở từng vị trí, và nó giữ giới hạn. Với một tháp $N$, cho $(LN)_i = N_{n(i)}$, trong đó $n(i)$ là $n$ nhỏ nhất với $i \leq i_n$. Với $i \leq i'$, ta có $n(i) \leq n(i')$, và điều này cho các ánh xạ. Một cấu xạ $LN \to M$ chính là một cấu xạ từ $N$ đến thu hẹp của $M$: gửi $N_{n(i)}$ đến $M_{i_{n(i)}}$ rồi đến $M_i$. Vậy $L$ là liên hợp trái của phép thu hẹp, và nó là khớp. Theo @prop:resl-adjoint, phép thu hẹp giữ các hệ nội xạ. Theo @prop:drvf-exact-composite, $R^i\lim$ trên $I$ là $R^i\lim$ của tháp thu hẹp, và nhóm này là $0$ với $i \geq 2$ theo @thm:drvf-lim.
3. Cho $\aleph_n$ là lực lượng nhỏ nhất của một tập con sao cho mỗi phần tử của $I$ ở dưới một phần tử của nó. Theorem A của bài báo nói rằng $n + 1$ là bậc cuối cùng mà tại đó $R^i\lim$ khác $0$ với một hệ môđun nào đó, trên mọi vành khác không. Phần 2 là trường hợp $n = 0$. Nếu lực lượng này là continuum, thì câu trả lời phụ thuộc vào vị trí của continuum trong các bản số, và các tiên đề thông thường không quyết định điều này. Báo cáo của bạn phải nói bài báo tìm một hệ đạt đến bậc $n + 1$ như thế nào.
:::

::: solution exr:drvf-compute-finite
Một bó chỉ phụ thuộc vào thứ tự bộ phận của các tập mở. Nếu hai điểm có cùng các lân cận mở, thì việc bỏ đi một trong hai điểm không thay đổi thứ tự này. Vậy ta có thể giả sử các điểm khác nhau có các tập $U_x$ khác nhau. Có $1$, $2$, $5$ và $16$ thứ tự bộ phận với $1$, $2$, $3$ và $4$ điểm, sai khác đẳng cấu. Bài kiểm thử `TestSmallSpaces` liệt kê chúng. Chỉ một thứ tự có một nhóm bậc dương khác $0$: đường tròn của @ex:drvf-finite-circle, với $H^1 = \mathbb{F}_2$. Trong mọi trường hợp, $\dim H^0$ là số thành phần liên thông.
:::

::: solution exr:drvf-lean-zero
Mathlib có đẳng cấu này.

```lean
import Mathlib

open CategoryTheory

example {C D : Type*} [Category C] [Category D] [Abelian C] [Abelian D]
    [EnoughInjectives C] (F : C ⥤ D) [F.Additive]
    [Limits.PreservesFiniteLimits F] :
    Nonempty (F.rightDerived 0 ≅ F) :=
  ⟨F.rightDerivedZeroIsoSelf⟩
```
:::
