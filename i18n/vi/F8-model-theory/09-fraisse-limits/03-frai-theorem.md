---
title: "Định lý Fraïssé"
source: content/F8-model-theory/09-fraisse-limits/03-frai-theorem.md
source_hash: "c7f7d8f3"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:frai-age xây dựng một cấu trúc có tuổi cho trước, nhưng cấu trúc ấy phụ thuộc vào các lựa chọn. Với các thứ tự tuyến tính hữu hạn, cách xây dựng ấy có thể cho $\mathbb{N}$, $\mathbb{Z}$ hoặc $\mathbb{Q}$. Trong ba tập này, $\mathbb{Q}$ là tốt nhất: mỗi mảnh hữu hạn mở rộng được bên trong $\mathbb{Q}$ theo mọi cách có thể. Chỉ cần lớp có thêm một tính chất nữa thì cấu trúc tốt nhất này tồn tại, và khi đó nó là duy nhất.

## Phép hợp nhất

::: definition def:frai-amalgamation (Tính chất hợp nhất và lớp Fraïssé)
Cho $\mathcal{K}$ là một lớp các $\mathcal{L}$-cấu trúc hữu hạn sinh, khác rỗng và đóng đối với phép đẳng cấu.

1. Lớp $\mathcal{K}$ có **tính chất hợp nhất** nếu với mọi $\mathfrak{A}, \mathfrak{B}_1, \mathfrak{B}_2 \in \mathcal{K}$ và mọi phép nhúng $f_1 \colon \mathfrak{A} \to \mathfrak{B}_1$ và $f_2 \colon \mathfrak{A} \to \mathfrak{B}_2$, có một cấu trúc $\mathfrak{C} \in \mathcal{K}$ và các phép nhúng $g_1 \colon \mathfrak{B}_1 \to \mathfrak{C}$ và $g_2 \colon \mathfrak{B}_2 \to \mathfrak{C}$ thỏa mãn $g_1 \circ f_1 = g_2 \circ f_2$.
2. Lớp $\mathcal{K}$ là một **lớp Fraïssé** nếu nó có đếm được lớp đẳng cấu và có tính chất di truyền, tính chất nhúng chung và tính chất hợp nhất.

:::

Cấu trúc $\mathfrak{C}$ là một *cấu trúc hợp nhất* của $\mathfrak{B}_1$ và $\mathfrak{B}_2$ trên $\mathfrak{A}$. Bằng cách đổi tên các phần tử, ta thường có thể giả sử rằng $\mathfrak{A}$ là một cấu trúc con của cả hai và $f_1$, $f_2$ là các phép bao hàm. Cấu trúc hợp nhất có thể đồng nhất các phần tử của $\mathfrak{B}_1$ với các phần tử của $\mathfrak{B}_2$ nằm ngoài $\mathfrak{A}$; định nghĩa cho phép điều này.

Tính chất nhúng chung trông giống như phép hợp nhất trên cấu trúc rỗng. Nếu $\mathcal{L}$ có một ký hiệu hằng và các cấu trúc con sinh bởi tập rỗng của mọi cấu trúc thuộc lớp đẳng cấu với nhau, thì phép hợp nhất trên cấu trúc con chung ấy cho ta tính chất nhúng chung. Khi không có ký hiệu hằng thì không có cấu trúc rỗng, và không suy ra được tính chất nhúng chung.

::: example ex:frai-ap-not-jep (Có tính chất hợp nhất mà không có tính chất nhúng chung)
Cho $\mathcal{L}$ có một vị từ một ngôi $P$, và cho $\mathcal{K}$ là lớp các cấu trúc hữu hạn trong đó tất cả các phần tử thuộc $P$ hoặc không phần tử nào thuộc $P$. Cho $\mathfrak{A} \subseteq \mathfrak{B}_1$ và $\mathfrak{A} \subseteq \mathfrak{B}_2$. Miền của $\mathfrak{A}$ khác rỗng, nên một phần tử của $A$ quyết định xem tất cả các phần tử của $\mathfrak{B}_1$ và của $\mathfrak{B}_2$ có thuộc $P$ hay không, và câu trả lời là như nhau đối với cả hai. Hợp rời của $B_1$ và $B_2$ trên $A$, với $P$ đúng ở mọi phần tử hoặc không đúng ở phần tử nào, là một cấu trúc hợp nhất. Nhưng một điểm thuộc $P$ và một điểm không thuộc $P$ không cùng nằm trong một cấu trúc nào của lớp. Lý thuyết của Chương 4 trong @ex:qelm-empty cũng có hai loại mô hình như vậy.
:::

## Các cấu trúc siêu thuần nhất

Một cấu trúc $\mathfrak{M}$ là một **cấu trúc siêu thuần nhất** (ultrahomogeneous) nếu mỗi đẳng cấu giữa hai cấu trúc con hữu hạn sinh của $\mathfrak{M}$ mở rộng được thành một tự đẳng cấu của $\mathfrak{M}$. Chương 7 gọi một cấu trúc là thuần nhất nếu các ánh xạ sơ cấp bộ phận mở rộng được; các ánh xạ ấy bảo toàn mọi công thức, còn các ánh xạ của ta chỉ bảo toàn các công thức không có lượng từ. Thứ tự $(\mathbb{Z}, <)$ cho thấy sự khác nhau. Ánh xạ $0 \mapsto 0$, $2 \mapsto 1$ là một đẳng cấu giữa hai cấu trúc con hữu hạn, và không tự đẳng cấu nào mở rộng nó, vì không có gì nằm giữa $0$ và $1$. Vậy $(\mathbb{Z}, <)$ không siêu thuần nhất, trong khi một ánh xạ sơ cấp bộ phận của $\mathbb{Z}$ bảo toàn khoảng cách và là hạn chế của một phép tịnh tiến.

Cho $\mathfrak{M}$ là một cấu trúc và $\mathcal{K}$ là một lớp như trên. Ta nói rằng $\mathfrak{M}$ có *tính chất mở rộng* đối với $\mathcal{K}$ nếu điều sau đúng. Với mọi $\mathfrak{A} \subseteq \mathfrak{B}$ thuộc $\mathcal{K}$ và mọi phép nhúng $f \colon \mathfrak{A} \to \mathfrak{M}$, có một phép nhúng $g \colon \mathfrak{B} \to \mathfrak{M}$ mở rộng $f$.

::: lemma lem:frai-extension-homogeneous (Siêu thuần nhất nghĩa là có tính chất mở rộng)
Cho $\mathfrak{M}$ là một cấu trúc đếm được.

1. Cấu trúc $\mathfrak{M}$ siêu thuần nhất khi và chỉ khi nó có tính chất mở rộng đối với $\operatorname{Age}(\mathfrak{M})$.
2. Cho $\mathfrak{N}$ là một cấu trúc đếm được với $\operatorname{Age}(\mathfrak{N}) \subseteq \operatorname{Age}(\mathfrak{M})$, và giả sử $\mathfrak{M}$ có tính chất mở rộng đối với $\operatorname{Age}(\mathfrak{M})$. Khi đó $\mathfrak{N}$ có một phép nhúng vào $\mathfrak{M}$.
3. Nếu $\mathfrak{M}$ và $\mathfrak{N}$ đếm được, siêu thuần nhất và có cùng một tuổi, thì chúng đẳng cấu với nhau.

:::

::: proof
*Từ siêu thuần nhất suy ra tính chất mở rộng.* Cho $\mathfrak{A} \subseteq \mathfrak{B}$ thuộc tuổi của $\mathfrak{M}$ và cho $f \colon \mathfrak{A} \to \mathfrak{M}$ là một phép nhúng. Vì $\mathfrak{B}$ thuộc tuổi ấy, có một phép nhúng $h \colon \mathfrak{B} \to \mathfrak{M}$. Các ảnh $h(A)$ và $f(A)$ là các cấu trúc con hữu hạn sinh của $\mathfrak{M}$, và $f \circ h^{-1}$ là một đẳng cấu từ $h(A)$ lên $f(A)$. Gọi $\sigma$ là một tự đẳng cấu của $\mathfrak{M}$ mở rộng đẳng cấu ấy. Khi đó $g = \sigma \circ h$ là một phép nhúng của $\mathfrak{B}$, và với $a \in A$ ta được $g(a) = \sigma(h(a)) = f(a)$.

*Một bước.* Giả sử $\mathfrak{M}$ có tính chất mở rộng đối với $\mathcal{K} = \operatorname{Age}(\mathfrak{M})$. Cho $\mathfrak{N}$ là một cấu trúc với $\operatorname{Age}(\mathfrak{N}) \subseteq \mathcal{K}$, cho $p$ là một phép nhúng của một cấu trúc con hữu hạn sinh $\mathfrak{A}$ của $\mathfrak{N}$ vào $\mathfrak{M}$, và cho $n \in N$. Khi đó $\mathfrak{A}' = \langle A \cup \{n\} \rangle$ là hữu hạn sinh, nên $\mathfrak{A} \subseteq \mathfrak{A}'$ là hai cấu trúc thuộc $\mathcal{K}$. Tính chất mở rộng cho một phép nhúng của $\mathfrak{A}'$ vào $\mathfrak{M}$ mở rộng $p$.

*Phần 2.* Liệt kê $N = \{n_0, n_1, \dots\}$. Cấu trúc con $\langle n_0 \rangle$ thuộc $\mathcal{K}$, nên nó có một phép nhúng $p_0$ vào $\mathfrak{M}$. Khi đã có $p_k$ với miền xác định hữu hạn sinh, bước ở trên với $n = n_{k+1}$ cho $p_{k+1}$. Hợp của các ánh xạ $p_k$ xác định trên toàn bộ $N$. Mỗi bộ trong $N$ nằm trong miền xác định của một $p_k$ nào đó, nên hợp ấy bảo toàn các hàm, các hằng và các quan hệ, và nó là đơn ánh.

*Từ tính chất mở rộng suy ra siêu thuần nhất, và phần 3.* Cho $\mathfrak{M}$ và $\mathfrak{N}$ là hai cấu trúc đếm được có cùng tuổi $\mathcal{K}$, cả hai có tính chất mở rộng đối với $\mathcal{K}$. Cho $p_0$ là một đẳng cấu giữa một cấu trúc con hữu hạn sinh của $\mathfrak{N}$ và một cấu trúc con hữu hạn sinh của $\mathfrak{M}$. Liệt kê cả hai miền. Ở các bước chẵn, ta đưa phần tử đầu tiên của $N$ chưa thuộc miền xác định vào miền xác định, nhờ bước ở trên. Ở các bước lẻ, ta làm như vậy đối với $p_k^{-1}$ và phần tử đầu tiên của $M$ chưa thuộc tập giá trị, với vai trò của $\mathfrak{M}$ và $\mathfrak{N}$ được đổi cho nhau. Hợp của các ánh xạ này là một đẳng cấu từ $\mathfrak{N}$ lên $\mathfrak{M}$ mở rộng $p_0$. Với $\mathfrak{N} = \mathfrak{M}$, điều này chứng minh rằng $\mathfrak{M}$ siêu thuần nhất. Về phần 3, theo nửa đầu của chứng minh, cả hai cấu trúc đều có tính chất mở rộng, và ta bắt đầu với hạn chế trên $\langle n_0 \rangle$ của phép nhúng ở phần 2, tức là $p_0$.
:::

## Định lý

::: theorem thm:frai-fraisse (Fraïssé)
Cho $\mathcal{K}$ là một lớp Fraïssé các $\mathcal{L}$-cấu trúc hữu hạn sinh. Khi đó có một cấu trúc đếm được siêu thuần nhất $\mathfrak{M}$ với $\operatorname{Age}(\mathfrak{M}) = \mathcal{K}$, và cấu trúc ấy là duy nhất, sai khác một đẳng cấu. Ngược lại, tuổi của mỗi cấu trúc đếm được siêu thuần nhất là một lớp Fraïssé.
:::

Cấu trúc $\mathfrak{M}$ là **giới hạn Fraïssé** của $\mathcal{K}$, nói ngắn gọn là giới hạn của $\mathcal{K}$.

::: proof
*Sự tồn tại.* Chọn $\mathfrak{B}_0, \mathfrak{B}_1, \dots$ trong $\mathcal{K}$ sao cho mỗi cấu trúc thuộc $\mathcal{K}$ đẳng cấu với một trong các cấu trúc ấy. Ta xây dựng một xích $\mathfrak{D}_0 \subseteq \mathfrak{D}_1 \subseteq \cdots$ trong $\mathcal{K}$, bắt đầu với $\mathfrak{D}_0 = \mathfrak{B}_0$. Khi đã xây dựng $\mathfrak{D}_n$, ta liệt kê các *nhiệm vụ* của nó. Một nhiệm vụ là một bộ ba $(\mathfrak{A}, j, e)$, trong đó $\mathfrak{A}$ là một cấu trúc con của $\mathfrak{D}_n$ sinh bởi một tập hữu hạn, $j \in \mathbb{N}$, và $e \colon \mathfrak{A} \to \mathfrak{B}_j$ là một phép nhúng. Có đếm được tập hữu hạn trong $D_n$, và một phép nhúng của $\mathfrak{A}$ được xác định bởi ảnh của hữu hạn phần tử sinh trong tập đếm được $B_j$. Vậy các nhiệm vụ của $\mathfrak{D}_n$ tạo thành một danh sách đếm được $t_{n,0}, t_{n,1}, \dots$, có lặp lại nếu danh sách này hữu hạn.

Ánh xạ $\pi(n, k) = (n + k)(n + k + 1)/2 + k$ là một song ánh từ $\mathbb{N} \times \mathbb{N}$ lên $\mathbb{N}$, và $\pi(n, k) \geq n$. Giả sử đã xây dựng $\mathfrak{D}_s$, và cho $s = \pi(n, k)$. Khi đó $n \leq s$, và nhiệm vụ $t_{n,k} = (\mathfrak{A}, j, e)$ thỏa mãn $\mathfrak{A} \subseteq \mathfrak{D}_n \subseteq \mathfrak{D}_s$. Áp dụng tính chất hợp nhất cho phép bao hàm của $\mathfrak{A}$ trong $\mathfrak{D}_s$ và phép nhúng $e$, ta được một cấu trúc $\mathfrak{C} \in \mathcal{K}$. Ta đổi tên các phần tử của $\mathfrak{C}$ sao cho $\mathfrak{D}_s \subseteq \mathfrak{C}$, và khi đó có một phép nhúng $h \colon \mathfrak{B}_j \to \mathfrak{C}$ sao cho $h(e(a)) = a$ với mọi $a \in A$. Áp dụng tính chất nhúng chung cho $\mathfrak{C}$ và $\mathfrak{B}_{s+1}$ rồi đổi tên, ta được một cấu trúc $\mathfrak{D}_{s+1} \supseteq \mathfrak{C}$ thuộc $\mathcal{K}$ mà $\mathfrak{B}_{s+1}$ nhúng được vào. @fig:frai-steps cho thấy các bước đầu tiên đối với các đồ thị hữu hạn.

::: figure fig:frai-steps {fig=f8-frai-steps width=0.95}
Các bước đầu tiên của cách xây dựng đối với lớp các đồ thị hữu hạn. Mỗi bước hoàn thành một nhiệm vụ: một đỉnh mới nhận các điểm kề mà nhiệm vụ yêu cầu, và các đỉnh cũ giữ nguyên các cạnh của chúng. Hình vẽ bỏ qua các bước dùng tính chất nhúng chung và mọi bước về sau.
:::

Gọi $\mathfrak{M}$ là hợp của xích này. Cấu trúc $\mathfrak{M}$ đếm được. Như trong chứng minh của @thm:frai-age, tính chất di truyền cho $\operatorname{Age}(\mathfrak{M}) \subseteq \mathcal{K}$, và các bước dùng tính chất nhúng chung cho $\mathcal{K} \subseteq \operatorname{Age}(\mathfrak{M})$.

Ta chứng minh tính chất mở rộng. Cho $\mathfrak{A} \subseteq \mathfrak{B}$ thuộc $\mathcal{K}$ và cho $f \colon \mathfrak{A} \to \mathfrak{M}$ là một phép nhúng. Chọn một tập hữu hạn $X$ sinh ra $\mathfrak{A}$. Tập hữu hạn $f(X)$ nằm trong một $D_n$ nào đó, nên $f(A) = \langle f(X) \rangle$ là một cấu trúc con của $\mathfrak{D}_n$ sinh bởi một tập hữu hạn. Chọn $j$ và một đẳng cấu $\varphi \colon \mathfrak{B} \to \mathfrak{B}_j$. Khi đó $e = \varphi \circ f^{-1}$ là một phép nhúng của $f(A)$ vào $\mathfrak{B}_j$, và $(f(A), j, e)$ là một nhiệm vụ $t_{n,k}$ của $\mathfrak{D}_n$. Ở bước $s = \pi(n, k)$, ta đã có $h \colon \mathfrak{B}_j \to \mathfrak{D}_{s+1}$ sao cho $h(e(c)) = c$ với mọi $c \in f(A)$. Đặt $g = h \circ \varphi$. Với $a \in A$ ta được $g(a) = h(e(f(a))) = f(a)$. Theo @lem:frai-extension-homogeneous, $\mathfrak{M}$ siêu thuần nhất.

*Tính duy nhất.* Đây là phần 3 của @lem:frai-extension-homogeneous.

*Phần ngược lại.* Cho $\mathfrak{M}$ là một cấu trúc đếm được siêu thuần nhất với tuổi $\mathcal{K}$. Theo @thm:frai-age, ta đã biết rằng $\mathcal{K}$ có đếm được lớp đẳng cấu và có hai tính chất đầu tiên. Về tính chất hợp nhất, cho $f_i \colon \mathfrak{A} \to \mathfrak{B}_i$ là các phép nhúng trong $\mathcal{K}$. Sau một phép đổi tên, $\mathfrak{A} \subseteq \mathfrak{B}_2$ và $f_2$ là phép bao hàm. Cho $h_1 \colon \mathfrak{B}_1 \to \mathfrak{M}$ là một phép nhúng. Theo bổ đề trên, có một phép nhúng $g \colon \mathfrak{B}_2 \to \mathfrak{M}$ mở rộng $h_1 \circ f_1$. Cấu trúc $\mathfrak{C} = \langle h_1(B_1) \cup g(B_2) \rangle$ là hữu hạn sinh, nên nó thuộc $\mathcal{K}$, và $h_1$, $g$ lần lượt nhúng $\mathfrak{B}_1$, $\mathfrak{B}_2$ vào nó, và $h_1 \circ f_1 = g \circ f_2$.
:::

Giới hạn có thể hữu hạn. Trong ngôn ngữ rỗng, các tập có nhiều nhất ba phần tử tạo thành một lớp Fraïssé: một cấu trúc hợp nhất có thể đồng nhất các điểm mới của hai bên. Giới hạn của lớp này là một tập có ba phần tử.

::: check chk:frai-theorem

1. Thứ tự $(\mathbb{N}, <)$ có siêu thuần nhất không?
2. Vì sao $\pi(n, k) \geq n$?
3. Vì sao chứng minh phần 3 của @lem:frai-extension-homogeneous bắt đầu với một phần tử $n_0$ chứ không phải với ánh xạ rỗng?

:::
