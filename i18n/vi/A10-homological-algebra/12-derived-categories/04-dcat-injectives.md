---
title: "Các phức nội xạ và xạ ảnh"
source: content/A10-homological-algebra/12-derived-categories/04-dcat-injectives.md
source_hash: "d0cdf681"
translator: agent
reviewed_by: ""
---

## Một phạm trù không có mái

Khi có đủ vật nội xạ, một phần của phạm trù dẫn xuất hoàn toàn không cần phân thức.

::: theorem thm:dcat-injectives (Các phức vật nội xạ)
Cho $\mathcal{A}$ có đủ vật nội xạ, và cho $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ là phạm trù con đầy của $\mathsf{K}(\mathcal{A})$ gồm các phức vật nội xạ bị chặn dưới.

1. Với mọi phức $X$ và mọi $I$ trong $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$, ánh xạ $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, I) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, I)$ là song ánh.
2. Hàm tử $\mathsf{K}^+(\operatorname{Inj}\mathcal{A}) \to \mathsf{D}^+(\mathcal{A})$ là một tương đương của các phạm trù tam giác.
:::

::: proof
Phần 1 là @prop:dcat-hom cùng với @lem:resl-acyclic-maps. Vậy hàm tử trong phần 2 là đầy và trung thành. Một vật của $\mathsf{D}^+(\mathcal{A})$ đẳng cấu với một phức $X$ bị chặn dưới, theo @eq:dcat-truncation. Theo @thm:resl-complex-injective có một tựa đẳng cấu từ $X$ đến một phức vật nội xạ bị chặn dưới. Vậy mọi vật đều đẳng cấu với một vật trong ảnh. Nón của một cấu xạ trong $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ có các số hạng nội xạ và bị chặn dưới, nên $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ là một phạm trù con tam giác, và hàm tử là hạn chế của $Q$.
:::

::: lean thm:dcat-injectives
:::

@fig:dcat-injectives cho thấy nội dung của định lý.

::: figure fig:dcat-injectives {fig=a10-dcat-injectives width=0.95}
Phạm trù đồng luân ở trên phạm trù dẫn xuất. Mỗi cột là một lớp các phức được nối với nhau bằng các tựa đẳng cấu, và $Q$ biến nó thành một vật. Dải các phức vật nội xạ gặp mỗi cột tại một điểm, sai khác một tương đương đồng luân.
:::

Đặc biệt $\operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, Y)$ là một tập hợp với mọi $Y$ trong $\mathsf{D}^+(\mathcal{A})$. Một hàm tử ngược gửi $X$ đến một giải thức nội xạ $I_X$, và gửi một cấu xạ đến cấu xạ nâng của nó, là duy nhất sai khác một đồng luân. Vậy định lý so sánh của Chương 3 nói rằng "lấy một giải thức" là một hàm tử. Nếu tiếp theo ta lấy một hàm tử khớp trái $F$ rồi lấy đối đồng điều, ta được $R^iF$ của Chương 4. Chương 13 nghiên cứu phức $F(I_X)$ trước khi lấy đối đồng điều.

::: example ex:dcat-rationals (Các cấu xạ từ các số hữu tỉ)
Cho $I$ là giải thức nội xạ $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ của $\mathbb{Z}$, ở các bậc $0$ và $1$. Theo định lý, $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Q}, \mathbb{Z}[1])$ là nhóm các lớp đồng luân của các cấu xạ $\mathbb{Q} \to I[1]$. Đây là mọi đồng cấu $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, modulo các đồng cấu nâng được thành $\mathbb{Q} \to \mathbb{Q}$. Nhóm này khác $0$ (@prop:exto-ext-q-z). Mỗi phần tử khác không là một cấu xạ phức vào $I[1]$, nhưng không có cấu xạ phức khác không nào $\mathbb{Q} \to \mathbb{Z}[1]$.
:::

Khẳng định đối ngẫu đúng với mọi mũi tên đảo chiều. Nếu $\mathcal{A}$ có đủ vật xạ ảnh, các phức vật xạ ảnh bị chặn trên lập thành một phạm trù tam giác tương đương với $\mathsf{D}^-(\mathcal{A})$ (@exr:dcat-projectives).

## Các môđun hữu hạn sinh

Nhiều phức gồm các môđun lớn có đối đồng điều nhỏ. Một giải thức nội xạ của $\mathbb{Z}$ là một ví dụ. Nên làm việc với mọi môđun hay với các môđun hữu hạn sinh? Trên một vành Noether, cả hai lựa chọn cho cùng một câu trả lời.

::: proposition prop:dcat-finitely-generated (Các giải thức nhỏ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $R$ là vành Noether trái.

1. Cho $X$ là một phức $R$-môđun với $H^i(X) = 0$ với $i > m$, và cho mọi $H^i(X)$ là hữu hạn sinh. Có một phức $P$ gồm các môđun tự do hữu hạn sinh với $P^i = 0$ với $i > m$, và một tựa đẳng cấu $P \to X$.
2. Cho $\mathsf{mod}_R$ là phạm trù các $R$-môđun hữu hạn sinh. Hàm tử $\mathsf{D}^b(\mathsf{mod}_R) \to \mathsf{D}^b(R)$ là đầy và trung thành. Ảnh của nó gồm, sai khác đẳng cấu, các phức có đối đồng điều hữu hạn sinh.
:::

::: proof
*Phần 1.* Thay $X$ bằng $\tau^{\le m}X$. Ta dựng $P$ từ trên xuống. Giả sử $P_n$ là một phức gồm các môđun tự do hữu hạn sinh ở các bậc $n, \dots, m$, và $f\colon P_n \to X$ là một đẳng cấu trên $H^i$ với $i > n$ và là toàn ánh trên $H^n$. Ta bắt đầu với $P_{m+1} = 0$. Nón $C$ của $f$ có $H^i(C) = 0$ với $i \geq n$. Môđun $H^{n-1}(C)$ của nó là một mở rộng của một môđun con của $H^n(P_n)$ bởi một môđun thương của $H^{n-1}(X)$, nên nó hữu hạn sinh. Chọn một môđun tự do hữu hạn sinh $F$ và một ánh xạ $F \to Z^{n-1}(C) \subseteq P_n^n \oplus X^{n-1}$ có ảnh sinh ra $H^{n-1}(C)$. Viết nó là $v \mapsto (p(v), x(v))$. Việc đây là các đối chu trình nói rằng $dp = 0$ và $fp + dx = 0$. Đặt $F$ vào bậc $n - 1$ của phức mới $P_{n-1}$, với $d = -p$ và $f = x$ trên $F$. Khi đó $f$ là một cấu xạ. Trong nón của nó, các phần tử của $F$ có các đối bờ $(p(v), x(v))$. Vậy nón không có đối đồng điều ở các bậc $i \geq n - 1$, và điều kiện đúng với $n - 1$. Hợp của các $P_n$ là $P$.

*Phần 2.* Cho $X$ và $Y$ là các phức bị chặn gồm các môđun hữu hạn sinh, và cho $P \to X$ như trong phần 1. Trong cả hai phạm trù, nhóm các cấu xạ $X \to Y$ là $\operatorname{Hom}_{\mathsf{K}}(P, Y)$, theo @prop:dcat-hom và @cor:resl-complex-projective. Bây giờ cho $X$ là một phức trong $\mathsf{D}^b(R)$ có đối đồng điều hữu hạn sinh, và cho $P \to X$ như trong phần 1. Nếu $H^i(X) = 0$ với $i < n$, thì $X \leftarrow P \to \tau^{\ge n}P$ là các tựa đẳng cấu, và $\tau^{\ge n}P$ là một phức bị chặn gồm các môđun hữu hạn sinh.
:::

::: check chk:dcat-injectives
1. Cho $I$ và $J$ là các giải thức nội xạ của cùng một vật. Khẳng định nào của @thm:dcat-injectives cho một tương đương đồng luân giữa chúng?
2. Chứng minh của @thm:dcat-injectives dùng một phức $I$ bị chặn dưới. Dùng ở đâu?
3. $\mathbb{Q}/\mathbb{Z}$ có nằm trong ảnh của $\mathsf{D}^b(\mathsf{mod}_{\mathbb{Z}}) \to \mathsf{D}^b(\mathbb{Z})$ không?
:::
