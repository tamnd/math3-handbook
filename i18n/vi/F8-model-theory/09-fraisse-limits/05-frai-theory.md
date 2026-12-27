---
title: "Lý thuyết của một giới hạn"
source: content/F8-model-theory/09-fraisse-limits/05-frai-theory.md
source_hash: "69941d6c"
translator: agent
reviewed_by: ""
---

Giới hạn của một lớp được xác định bởi các mảnh hữu hạn của nó và bởi một tính chất về mở rộng. Trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, cả hai điều này viết được thành các câu bậc nhất. Kết quả là một lý thuyết đầy đủ có một mô hình đếm được duy nhất và có tính chất khử lượng từ.

## Các tiên đề

Trong mục này, $\mathcal{L}$ là một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ: nó có hữu hạn ký hiệu vị từ, không có ký hiệu hằng và không có ký hiệu hàm. Khi đó mỗi cấu trúc hữu hạn sinh là hữu hạn, và với mỗi $n$ có hữu hạn $\mathcal{L}$-cấu trúc có miền $\{1, \dots, n\}$. Vậy mỗi lớp các $\mathcal{L}$-cấu trúc hữu hạn có đếm được lớp đẳng cấu.

Với một cấu trúc hữu hạn $\mathfrak{D}$ có miền $\{1, \dots, n\}$, cho $\delta_{\mathfrak{D}}(x_1, \dots, x_n)$ là hội của các công thức sau. Trước hết là các công thức nguyên tử $R(x_{i_1}, \dots, x_{i_r})$ mà bộ $(i_1, \dots, i_r)$ thỏa mãn trong $\mathfrak{D}$; tiếp theo là phủ định của các công thức nguyên tử còn lại, và các công thức $x_i \neq x_j$ với $i < j$. Đây là một hội hữu hạn. Một bộ $c_1, \dots, c_n$ trong một cấu trúc $\mathfrak{N}$ thỏa mãn $\delta_{\mathfrak{D}}$ khi và chỉ khi $i \mapsto c_i$ là một phép nhúng của $\mathfrak{D}$ vào $\mathfrak{N}$.

Cho $\mathcal{K}$ là một lớp Fraïssé các $\mathcal{L}$-cấu trúc hữu hạn, và cho $\mathcal{K}_n$ là tập các cấu trúc thuộc $\mathcal{K}$ có miền $\{1, \dots, n\}$. Cho $T_{\mathcal{K}}$ gồm các câu sau.

1. Với mỗi $n \geq 1$, câu $\forall x_1 \cdots \forall x_n \, \big( \bigwedge_{i < j} x_i \neq x_j \to \bigvee_{\mathfrak{D} \in \mathcal{K}_n} \delta^{-}_{\mathfrak{D}} \big)$, trong đó $\delta^{-}_{\mathfrak{D}}$ là $\delta_{\mathfrak{D}}$ bỏ đi các công thức $x_i \neq x_j$. Câu này nói rằng mỗi cấu trúc con có $n$ phần tử thuộc $\mathcal{K}$. Nếu $\mathcal{K}_n$ rỗng, thì tuyển này là $\bot$, và câu này nói rằng có ít hơn $n$ phần tử.
2. Với mỗi $\mathfrak{A} \in \mathcal{K}_n$ và mỗi $\mathfrak{B} \in \mathcal{K}_{n+1}$ sao cho $n \geq 1$ và $\mathfrak{A} \subseteq \mathfrak{B}$, *tiên đề mở rộng* $\forall x_1 \cdots \forall x_n \, \big( \delta_{\mathfrak{A}}(x) \to \exists y \, \delta_{\mathfrak{B}}(x, y) \big)$.

Đối với các đồ thị hữu hạn, các tiên đề loại thứ nhất nói rằng $E$ đối xứng và không đỉnh nào có quan hệ $E$ với chính nó. Các tiên đề mở rộng nói rằng với mỗi bộ gồm $n$ đỉnh khác nhau và mỗi cách chọn các điểm kề trong số đó, có một đỉnh mới có đúng các điểm kề ấy trong số $n$ đỉnh này. Đây chính là tính chất (*) của Mục 9.1.

## Định lý

::: theorem thm:frai-theory (Lý thuyết của một giới hạn)
Cho $\mathcal{L}$ là một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, cho $\mathcal{K}$ là một lớp Fraïssé các $\mathcal{L}$-cấu trúc hữu hạn, và cho $\mathfrak{M}$ là giới hạn của nó.

1. Một cấu trúc $\mathfrak{N}$ là một mô hình của $T_{\mathcal{K}}$ khi và chỉ khi $\operatorname{Age}(\mathfrak{N}) = \mathcal{K}$ và $\mathfrak{N}$ có tính chất mở rộng đối với $\mathcal{K}$.
2. Mỗi mô hình đếm được của $T_{\mathcal{K}}$ đẳng cấu với $\mathfrak{M}$.
3. Lý thuyết $T_{\mathcal{K}}$ đầy đủ, và nó là lý thuyết của $\mathfrak{M}$.
4. Lý thuyết $T_{\mathcal{K}}$ khử được lượng từ.

:::

::: proof
*Phần 1.* Các tiên đề loại thứ nhất đúng trong $\mathfrak{N}$ khi và chỉ khi $\operatorname{Age}(\mathfrak{N}) \subseteq \mathcal{K}$. Giả sử các tiên đề ấy đúng. Cho $\mathfrak{A} \subseteq \mathfrak{B}$ thuộc $\mathcal{K}$, trong đó $B$ có thêm một phần tử, và cho $f \colon \mathfrak{A} \to \mathfrak{N}$ là một phép nhúng. Tiên đề mở rộng cho cặp này, sau khi đổi tên các phần tử của hai cấu trúc thành $\{1, \dots, n\}$ và $\{1, \dots, n+1\}$, cho một phần tử $y$ sao cho $f$, cùng với phần tử mới chuyển thành $y$, là một phép nhúng. Vậy các tiên đề mở rộng nói lên tính chất mở rộng cho một phần tử mới. Lặp lại điều này cho từng phần tử của $B \setminus A$, dùng tính chất di truyền cho các cấu trúc ở giữa, ta được toàn bộ tính chất mở rộng.

Còn phải chỉ ra rằng tính chất mở rộng kéo theo $\mathcal{K} \subseteq \operatorname{Age}(\mathfrak{N})$. Cho $\mathfrak{B} \in \mathcal{K}$, và lấy một phần tử $c \in N$ bất kỳ. Cấu trúc con $\{c\}$ thuộc $\mathcal{K}$. Nhờ tính chất nhúng chung và một phép đổi tên, ta được một cấu trúc $\mathfrak{D} \in \mathcal{K}$ với $\{c\} \subseteq \mathfrak{D}$ và một phép nhúng của $\mathfrak{B}$ vào $\mathfrak{D}$. Tính chất mở rộng cho $\{c\} \subseteq \mathfrak{D}$ nhúng $\mathfrak{D}$ vào $\mathfrak{N}$, và do đó nhúng cả $\mathfrak{B}$. Ngược lại, giới hạn $\mathfrak{M}$ có tuổi $\mathcal{K}$ và có tính chất mở rộng, nên $\mathfrak{M} \models T_{\mathcal{K}}$.

*Phần 2.* Một mô hình đếm được có tuổi $\mathcal{K}$ và có tính chất mở rộng, theo phần 1, nên nó đẳng cấu với $\mathfrak{M}$, theo phần 3 của @lem:frai-extension-homogeneous và @thm:frai-fraisse.

*Phần 3.* Cho $\varphi$ là một câu. Nếu cả $\varphi$ lẫn $\neg \varphi$ đều không suy ra từ $T_{\mathcal{K}}$, thì có các mô hình $\mathfrak{N}_1 \models \varphi$ và $\mathfrak{N}_2 \models \neg \varphi$. Ngôn ngữ này đếm được, nên theo @thm:lsk-downward cả hai có các cấu trúc con sơ cấp đếm được, và các cấu trúc con ấy là mô hình của $T_{\mathcal{K}}$. Theo phần 2, cả hai cấu trúc con ấy đẳng cấu với $\mathfrak{M}$, nên chúng không thể khác nhau về $\varphi$. Vì $\mathfrak{M} \models T_{\mathcal{K}}$, lý thuyết đầy đủ $T_{\mathcal{K}}$ là lý thuyết của $\mathfrak{M}$. Lập luận này cũng dùng được khi $\mathfrak{M}$ hữu hạn.

*Phần 4.* Ta kiểm tra điều kiện 2 của @thm:qelm-test. Cho $\mathfrak{N}_1$ và $\mathfrak{N}_2$ là hai mô hình của $T_{\mathcal{K}}$ với một cấu trúc con chung $\mathfrak{A}$; vì $\mathcal{L}$ không có ký hiệu hằng, $A$ có thể rỗng. Cho $\varphi(x, a)$ là một hội các literal có một nghiệm $b$ trong $\mathfrak{N}_1$, và cho $A_0$ là tập hữu hạn các thành phần của $a$. Nếu $b \in A_0$, thì $\varphi(b, a)$ không có lượng từ và đúng trong $\mathfrak{A}$, nên nó đúng trong $\mathfrak{N}_2$. Nếu $A_0$ rỗng, thì cấu trúc $\{b\}$ thuộc $\mathcal{K}$, nên nó nhúng được vào $\mathfrak{N}_2$, và ảnh của $b$ là một nghiệm ở đó. Trong trường hợp còn lại, $A_0 \subseteq A_0 \cup \{b\}$ là hai cấu trúc con của $\mathfrak{N}_1$, nên chúng thuộc $\mathcal{K}$. Tính chất mở rộng của $\mathfrak{N}_2$ mở rộng phép bao hàm của $A_0$ thành một phép nhúng chuyển $b$ thành một phần tử $b'$ nào đó. Khi đó $b'$ và $b$ thỏa mãn cùng các literal trên $a$, nên $\mathfrak{N}_2 \models \varphi(b', a)$.
:::

Nếu $\mathfrak{M}$ vô hạn, phần 2 nói rằng $T_{\mathcal{K}}$ là $\aleph_0$-phạm trù (@def:dfn-categorical). Theo định lý Ryll-Nardzewski (@thm:omty-ryll-nardzewski), một lý thuyết như vậy có hữu hạn $n$-kiểu với mỗi $n$. Ở đây ta có thể đếm chúng.

::: example ex:frai-types (Các kiểu của đồ thị ngẫu nhiên)
Cho $\mathcal{K}$ là lớp các đồ thị hữu hạn, khi đó $T_{\mathcal{K}}$ là lý thuyết của $\mathfrak{R}$. Do tính chất khử lượng từ, một $n$-kiểu đầy đủ được xác định bởi các công thức không có lượng từ của nó. Các công thức này nói những biến nào trong số $x_1, \dots, x_n$ bằng nhau, tức là cho một phân hoạch của $\{1, \dots, n\}$ thành $p$ khối, và nói những khối nào được nối với nhau, tức là cho một đồ thị trên $p$ khối ấy. Mỗi cách chọn như vậy được thực hiện trong $\mathfrak{R}$, vì mỗi đồ thị hữu hạn nhúng được vào đó. Vì có $S(n, p)$ phân hoạch thành $p$ khối, số các $n$-kiểu là
$$ \sum_{p=1}^{n} S(n, p) \, 2^{\binom{p}{2}} . $$
Với $n = 1, 2, 3, 4, 5$, tổng này cho $1$, $3$, $15$, $127$ và $1895$. Với $n = 3$: có một phân hoạch với một khối, ba phân hoạch với hai khối và mỗi phân hoạch ấy có $2$ đồ thị, và một phân hoạch với ba khối và $8$ đồ thị, nên $1 + 6 + 8 = 15$.
:::

## Cần một ngôn ngữ hữu hạn

::: example ex:frai-infinite-language (Vô hạn vị từ một ngôi)
Cho $\mathcal{L}$ có các vị từ một ngôi $P_0, P_1, P_2, \dots$, và cho $\mathcal{K}$ là lớp các cấu trúc hữu hạn trong đó mỗi phần tử thuộc đúng một $P_i$. Các cấu trúc thuộc lớp này là các tập hữu hạn mà mỗi phần tử mang một nhãn trong $\mathbb{N}$. Có đếm được lớp đẳng cấu, tính chất di truyền đúng, hợp rời cho ta tính chất nhúng chung, và hợp rời trên một phần chung cho ta tính chất hợp nhất. Trong giới hạn $\mathfrak{M}$, mỗi phần tử có một nhãn, và theo tính chất mở rộng, mỗi nhãn xuất hiện vô hạn lần.

Tập $\{\neg P_i(x) : i \in \mathbb{N}\}$ là khả thỏa hữu hạn trong $\mathfrak{M}$: hữu hạn công thức của tập này đúng với một phần tử có nhãn đủ lớn. Theo tính compact và @thm:lsk-downward, có một cấu trúc đếm được $\mathfrak{N} \equiv \mathfrak{M}$ có một phần tử không mang nhãn nào. Khi đó $\mathfrak{N}$ không đẳng cấu với $\mathfrak{M}$. Vậy lý thuyết của giới hạn này có một mô hình đếm được không đẳng cấu với giới hạn, và phần 2 của @thm:frai-theory không đúng đối với lý thuyết ấy.
:::

::: check chk:frai-theory

1. Viết các tiên đề mở rộng với $n = 1$ cho các thứ tự tuyến tính hữu hạn.
2. Lý thuyết của $(\mathbb{Q}, <)$ có bao nhiêu $2$-kiểu?
3. Chứng minh phần 4 dùng giả thiết $\mathcal{L}$ không có ký hiệu hàm ở chỗ nào?

:::
