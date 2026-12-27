---
title: "Định lý"
source: content/F8-model-theory/11-morley-theorem/08-mcat-theorem.md
source_hash: "f115af73"
translator: agent
reviewed_by: ""
---

Mọi phần đã sẵn sàng. Mục này ghép chúng lại với nhau. Trước hết, ta chỉ ra rằng trong một lý thuyết ω-ổn định không có cặp Vaught nào, số chiều của một tập định nghĩa được quyết định toàn bộ mô hình.

## Số chiều của một mô hình

Trong tiểu mục này, cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được và không có cặp Vaught nào. Theo @prop:mcat-minimal-formula, có một mô hình nguyên tố $\mathfrak{M}_0$ và một công thức cực tiểu mạnh $\varphi(x, a)$ với $a$ trong $M_0$. Ta cố định cả hai.

*Các bản sao của $a$.* Cho $\mathfrak{M}$ là một mô hình của $T$. Có một phép nhúng sơ cấp của $\mathfrak{M}_0$ vào $\mathfrak{M}$. Ảnh $a'$ của $a$ có cùng kiểu trên $\emptyset$ với $a$. Ta gọi mỗi bộ $a'$ trong $M$ có kiểu này là một *bản sao* của $a$, và viết $D(\mathfrak{M}, a')$ cho tập $\varphi(\mathfrak{M}, a')$. Theo phần 3 của @prop:morr-sm-tests, “$\varphi(x, a)$ là cực tiểu mạnh” được diễn đạt bằng một tập các công thức về $a$, mỗi công thức ứng với một $\psi$. Vậy $\varphi(x, a')$ cũng là cực tiểu mạnh. Theo @cor:morr-acl-pregeometry và @thm:morr-bases, tập $D(\mathfrak{M}, a')$ có một cơ sở trên $a'$, và mọi cơ sở có cùng số phần tử. Ta viết $\dim(\mathfrak{M}, a')$ cho số này.

::: lemma lem:mcat-dimension-decides (Số chiều quyết định mô hình)
Cho $T$, $\mathfrak{M}_0$ và $\varphi(x, a)$ như trên. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T$ với các bản sao $a'$ trong $M$ và $a''$ trong $N$ của $a$.

1. Không có cấu trúc con sơ cấp thực sự nào của $\mathfrak{M}$ chứa $D(\mathfrak{M}, a')$ và $a'$.
2. Nếu $\dim(\mathfrak{M}, a') = \dim(\mathfrak{N}, a'')$, thì có một đẳng cấu từ $\mathfrak{M}$ tới $\mathfrak{N}$ đưa $a'$ tới $a''$.
3. Nếu $\mathfrak{M}$ không đếm được, thì $\dim(\mathfrak{M}, a') = \lvert M \rvert$.
:::

::: proof
1. Cho $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ chứa cả hai, và giả sử $M_1 \neq M$. Khi đó $\varphi(\mathfrak{M}_1, a') = D(\mathfrak{M}, a') \cap M_1 = D(\mathfrak{M}, a')$, và tập này vô hạn. Vậy $\mathfrak{M}_1 \preccurlyeq \mathfrak{M}$ là một cặp Vaught, trái với giả thiết.
2. Chứng minh có ba bước.

   *Từ các cơ sở tới các tập cực tiểu mạnh.* Ánh xạ $a' \mapsto a''$ là sơ cấp bộ phận, vì cả hai bộ có kiểu của $a$. Các số chiều bằng nhau. Vậy phần 1 của @thm:morr-dimension-model cho ta một ánh xạ sơ cấp bộ phận $F$ đưa $a'$ tới $a''$ mà hạn chế của nó trên $D(\mathfrak{M}, a')$ là một song ánh từ $D(\mathfrak{M}, a')$ tới $D(\mathfrak{N}, a'')$. Gọi $A$ là tập gồm các phần tử của $D(\mathfrak{M}, a')$ và các thành phần của $a'$, và hạn chế $F$ trên $A$.

   *Từ tập cực tiểu mạnh tới mô hình.* Theo phần 1 của @thm:mcat-prime-over, có một cấu trúc con sơ cấp của $\mathfrak{M}$ chứa $A$ và được dựng trên $A$. Theo phần 1 ở trên, cấu trúc con ấy chính là $\mathfrak{M}$. Vậy $\mathfrak{M}$ là một mô hình nguyên tố trên $A$ (phần 2 của @thm:mcat-prime-over). Do đó $F \colon A \to N$ mở rộng được thành một phép nhúng sơ cấp $G \colon \mathfrak{M} \to \mathfrak{N}$.

   *Ánh xạ $G$ là toàn ánh.* Ảnh $G(M)$ là miền của một cấu trúc con sơ cấp của $\mathfrak{N}$. Nó chứa $F(A)$, tức là chứa $D(\mathfrak{N}, a'')$ và $a''$. Theo phần 1, áp dụng cho $\mathfrak{N}$, nó là toàn bộ $N$.
3. Trước hết, giả sử $D(\mathfrak{M}, a')$ có ít hơn $\lvert M \rvert$ phần tử. Theo @thm:mstr-downward, có một cấu trúc con sơ cấp của $\mathfrak{M}$ chứa $D(\mathfrak{M}, a')$ và $a'$ và có nhiều nhất $\lvert D(\mathfrak{M}, a') \rvert + \aleph_0 < \lvert M \rvert$ phần tử. Điều này mâu thuẫn với phần 1. Vậy $\lvert D(\mathfrak{M}, a') \rvert = \lvert M \rvert$. Cho $B$ là một cơ sở của $D(\mathfrak{M}, a')$ trên $a'$. Khi đó $D(\mathfrak{M}, a')$ là tập con của bao đóng đại số của $B$ và $a'$, và bao đóng này có nhiều nhất $\lvert B \rvert + \aleph_0$ phần tử theo phần 5 của @prop:mstr-closure-rules. Vì $\lvert M \rvert > \aleph_0$, ta có $\lvert B \rvert = \lvert M \rvert$.
:::

@fig:mcat-isomorphism cho thấy phần 2. Mỗi hàng mở rộng ánh xạ của hàng dưới nó. Phép mở rộng thứ nhất dùng bao đóng đại số trong tập cực tiểu mạnh, và phép mở rộng thứ hai dùng mô hình nguyên tố trên một tập.

::: figure fig:mcat-isomorphism {fig=f8-mcat-isomorphism width=0.9}
Đẳng cấu giữa hai mô hình có số chiều bằng nhau. Song ánh $g$ giữa hai cơ sở mở rộng được thành ánh xạ $F$ giữa hai tập cực tiểu mạnh, và $F$ mở rộng được thành ánh xạ $G$ giữa hai mô hình. Các tham số $a'$ và $a''$, vốn thuộc về cả ba hàng, không được vẽ.
:::

## Định lý Morley

::: theorem thm:mcat-baldwin-lachlan (Baldwin và Lachlan)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được. Các khẳng định sau tương đương.

1. Lý thuyết $T$ là $\kappa$-phạm trù với một bản số không đếm được $\kappa$ nào đó.
2. Lý thuyết $T$ là ω-ổn định và không có cặp Vaught nào.
3. Lý thuyết $T$ là $\lambda$-phạm trù với mỗi bản số không đếm được $\lambda$.
:::

::: proof
*Từ 1 suy ra 2.* Theo @thm:mcat-omega-stable, lý thuyết là ω-ổn định. Theo @cor:mcat-no-pair, nó không có cặp Vaught nào.

*Từ 2 suy ra 3.* Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T$ có cùng cỡ không đếm được $\lambda$. Chọn các bản sao $a'$ trong $M$ và $a''$ trong $N$ của $a$. Theo phần 3 của @lem:mcat-dimension-decides, cả hai số chiều bằng $\lambda$. Theo phần 2, hai mô hình đẳng cấu với nhau. Có một mô hình cỡ $\lambda$ theo @cor:mstr-each-size.

*Từ 3 suy ra 1.* Lấy $\kappa = \aleph_1$.
:::

Sự tương đương của 1 và 3 là **định lý phạm trù của Morley** (Morley's categoricity theorem).

::: theorem thm:mcat-morley (Định lý phạm trù của Morley)
Cho $T$ là một lý thuyết đầy đủ trong một ngôn ngữ đếm được và có mô hình vô hạn. Nếu $T$ là $\kappa$-phạm trù với một bản số không đếm được $\kappa$, thì $T$ là $\lambda$-phạm trù với mọi bản số không đếm được $\lambda$.
:::

::: proof
Đây là phần “từ 1 suy ra 3” của @thm:mcat-baldwin-lachlan.
:::

*Các giả thiết được dùng ở đâu.* Ngôn ngữ là đếm được, và ta đã dùng điều này cho số các kiểu trong @thm:mcat-few-types và trong mỗi phép đếm với $\aleph_0$. Trong Mục 11.9, ta phát biểu một dạng cho các ngôn ngữ lớn hơn. Cụm từ “không đếm được” cần thiết ở cả hai phía. Lý thuyết các thứ tự trù mật không có điểm đầu mút là $\aleph_0$-phạm trù và có nhiều mô hình cỡ $\aleph_1$. Lý thuyết các trường đóng đại số có đặc số $0$ phạm trù ở mọi cỡ không đếm được, nhưng không phạm trù ở $\aleph_0$. Bước đi từ $\kappa$ tới $\lambda$ đã qua phần 2 của định lý, trong đó không có bản số nào.

::: example ex:mcat-table-again (Trở lại với bảng)
Bây giờ mỗi hàng của @fig:mcat-opening đều có một lý do.

1. Với các tập vô hạn, với các không gian vectơ trên $\mathbb{Q}$ và với $\operatorname{ACF}_0$, công thức $x = x$ là cực tiểu mạnh trên $\emptyset$, và $D(\mathfrak{M}) = M$. Số chiều lần lượt là cỡ của tập, số chiều của không gian và bậc siêu việt.
2. Lý thuyết của hai lớp vô hạn là ω-ổn định và có một cặp Vaught (@ex:mcat-pair-classes). Vậy nó không phạm trù ở cỡ không đếm được nào, như các ô $2, 3, 4$ và $\aleph_0$ cho thấy.
3. Lý thuyết các thứ tự trù mật không có điểm đầu mút không ω-ổn định (@ex:mcat-not-stable). Vậy nó không phạm trù ở cỡ không đếm được nào.

Trong @ex:mcat-group-four, tập $D$ là nhóm con $\{x : 2x = 0\}$, một không gian vectơ trên $\mathbb{F}_2$, và số chiều của nó là cỡ của một cơ sở của toàn bộ nhóm. Một mô hình có cùng cỡ với cơ sở của nó, nên ở đây lý thuyết cũng phạm trù ở $\aleph_0$.
:::

Định lý cũng cho ta một tiêu chuẩn theo hướng ngược lại. Để chỉ ra rằng một lý thuyết đầy đủ trong một ngôn ngữ đếm được không phạm trù ở các cỡ không đếm được, chỉ cần tìm một cặp Vaught, hoặc chỉ ra rằng số các kiểu trên một tập đếm được nào đó là không đếm được. Ta không phải đếm mô hình không đếm được nào.

::: check chk:mcat-theorem

1. Chứng minh của @lem:mcat-dimension-decides dùng ở chỗ nào việc không có cặp Vaught? Tìm tất cả các chỗ.
2. Trong chứng minh của “từ 2 suy ra 3”, vì sao chỉ có một phép nhúng sơ cấp của $\mathfrak{M}$ vào $\mathfrak{N}$ và một phép nhúng sơ cấp của $\mathfrak{N}$ vào $\mathfrak{M}$ là chưa đủ?
3. Cho $T$ là một lý thuyết phạm trù ở các cỡ không đếm được và cho $\mathfrak{M} \prec \mathfrak{N}$ là hai mô hình cỡ $\aleph_1$ với $M \neq N$. Chúng có đẳng cấu với nhau không? Tập $D(\mathfrak{M}, a')$ có thể bằng $D(\mathfrak{N}, a')$ không?
:::
