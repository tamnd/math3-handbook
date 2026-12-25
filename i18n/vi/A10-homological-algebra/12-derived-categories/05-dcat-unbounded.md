---
title: "Các phức không bị chặn"
source: content/A10-homological-algebra/12-derived-categories/05-dcat-unbounded.md
source_hash: "cb6186d7"
translator: agent
reviewed_by: ""
---

## Định nghĩa đúng

Với các phức không bị chặn, các số hạng xạ ảnh là chưa đủ. Điều ta cần là giả thiết của @prop:dcat-hom, nên ta lấy nó làm định nghĩa [@spaltenstein1988].

::: definition def:dcat-k-injective (K-nội xạ và K-xạ ảnh)
Một phức $I$ là một **phức K-nội xạ** nếu $\operatorname{Hom}^\bullet(N, I)$ là acyclic với mọi phức acyclic $N$. Một phức $P$ là một **phức K-xạ ảnh** nếu $\operatorname{Hom}^\bullet(P, N)$ là acyclic với mọi phức acyclic $N$.
:::

::: lean def:dcat-k-injective
:::

Theo @thm:chcx-hom-cohomology điều này nói rằng mọi cấu xạ $N \to I$, hoặc $P \to N$, đều đồng luân với $0$. Ta có hai họ ví dụ. Các phức vật nội xạ bị chặn dưới là K-nội xạ (@lem:resl-acyclic-maps), và các phức vật xạ ảnh bị chặn trên là K-xạ ảnh (@cor:resl-complex-projective).

::: example ex:dcat-not-k-projective (Các số hạng tự do mà không K-xạ ảnh)
Cho $C$ là phức trên $\mathbb{Z}/4$ với $C^i = \mathbb{Z}/4$ và $d^i = 2$ với mọi $i \in \mathbb{Z}$. Các số hạng của nó là tự do. Theo @prop:chcx-not-contractible nó là acyclic, và $1_C$ không đồng luân với $0$. Vậy $C$ không K-xạ ảnh và cũng không K-nội xạ. Trong $\mathsf{D}(\mathbb{Z}/4)$ nó là một vật không, nhưng $C \otimes \mathbb{Z}/2$ có đối đồng điều ở mọi bậc. Vậy không được tính một hàm tử dẫn xuất bằng $C$.
:::

::: lemma lem:dcat-k-closure (Tính đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các phức K-xạ ảnh gồm các $R$-môđun đóng đối với phép dịch chuyển, tổng trực tiếp và hạng tử trực tiếp. Nếu hai vật của một tam giác phân biệt trong $\mathsf{K}(R)$ là K-xạ ảnh, thì vật thứ ba cũng vậy. Một tựa đẳng cấu giữa các phức K-xạ ảnh là một tương đương đồng luân. Điều tương tự đúng với các phức K-nội xạ, với tích thay cho tổng trực tiếp.
:::

::: proof
Cho $N$ là acyclic. Hàm tử $\operatorname{Hom}_{\mathsf{K}(R)}(-, N)$ gửi tổng trực tiếp đến tích, và gửi các tam giác phân biệt đến các dãy khớp dài. Điều này cho hai câu đầu. Với câu thứ ba, cho $s\colon P \to P'$ là một tựa đẳng cấu của các phức K-xạ ảnh. Theo @prop:dcat-hom, $Q$ là song ánh trên các cấu xạ giữa $P$ và $P'$ theo cả hai chiều. Vậy nghịch đảo của $Q(s)$ đến từ một nghịch đảo đồng luân của $s$. Chứng minh cho các phức K-nội xạ là đối ngẫu.
:::

## Mọi phức môđun đều có giải thức

::: theorem thm:dcat-unbounded (Giải thức không bị chặn) {lean="none: chứng minh cần các giải thức K-nội xạ của các phức không bị chặn, mà Mathlib không có"}
Cho $X$ là một phức $R$-môđun bất kỳ.

1. Có một tựa đẳng cấu $P \to X$ từ một phức K-xạ ảnh có các số hạng xạ ảnh.
2. Có một tựa đẳng cấu $X \to I$ đến một phức K-nội xạ có các số hạng nội xạ.
:::

Ý tưởng cho phần 1 nằm trong @fig:dcat-telescope. Phức $X$ là hợp của các phức cắt cụt $\tau^{\le n}X$. Chúng bị chặn trên và có các giải thức $P_n$. Các hình vuông giữa chúng chỉ giao hoán sai khác một đồng luân, nên không thể lấy hợp của các $P_n$. Nhưng ta có thể lập ống lồng (tiếng Anh: telescope) của Chương 11.

::: figure fig:dcat-telescope {fig=a10-dcat-telescope width=0.95}
Các phức cắt cụt của một phức và các giải thức của chúng. Bên dưới, mỗi thanh phủ các bậc mà ở đó $\tau^{\le n}X$ có thể có số hạng, và các thanh dài dần đến $X$. Bên trên là các giải thức $P_n$ và các cấu xạ $j_n$. Ống lồng của hàng trên là $P$.
:::

::: proof
*Phần 1.* Với $n \geq 0$ cho $X_n = \tau^{\le n}X$ với các phép nhúng $i_n\colon X_n \to X_{n+1}$. Theo @cor:resl-complex-projective có các tựa đẳng cấu $\varepsilon_n\colon P_n \to X_n$ từ các phức môđun xạ ảnh bị chặn trên, và có các $j_n\colon P_n \to P_{n+1}$ sao cho $\varepsilon_{n+1}j_n$ và $i_n\varepsilon_n$ đồng luân. Cho $1 - j$ là tự đồng cấu của $\bigoplus P_n$ gửi $x \in P_n$ đến $x - j_n(x)$, và định nghĩa $1 - i$ trên $\bigoplus X_n$ theo cùng cách. Cho $P$ là nón của $1 - j$. Nó có các số hạng xạ ảnh, và nó là K-xạ ảnh theo @lem:dcat-k-closure.

Hình vuông với các cạnh $1 - j$, $1 - i$ và hai lần $\bigoplus \varepsilon_n$ giao hoán trong $\mathsf{K}(R)$. Vậy có một cấu xạ từ $P$ đến nón của $1 - i$ bổ sung thành một cấu xạ của các tam giác. Theo bổ đề năm cho đối đồng điều, nó là một tựa đẳng cấu. Dãy
$$ 0 \to \bigoplus\nolimits_n X_n \xrightarrow{1 - i} \bigoplus\nolimits_n X_n \to X \to 0 $$ {#eq:dcat-telescope}
là khớp, vì mỗi phần tử của $X$ nằm trong một $X_n$ nào đó. Vậy nón của $1 - i$ tựa đẳng cấu với $X$ theo @prop:lexh-ses-cone. Hợp thành $P \to X$ là một tựa đẳng cấu.

*Phần 2.* Cho $X_n = \tau^{\ge -n}X$ với các ánh xạ thương $q_n\colon X_{n+1} \to X_n$. Ở từng bậc $q_n$ là toàn ánh, và là ánh xạ đồng nhất với $n$ đủ lớn. Vậy giới hạn của tháp là $X$, và theo @thm:drvf-lim dãy
$$ 0 \to X \to \prod\nolimits_n X_n \xrightarrow{1 - q} \prod\nolimits_n X_n \to 0 $$ {#eq:dcat-cotelescope}
là khớp. Cho $X_n \to I_n$ là các tựa đẳng cấu đến các phức môđun nội xạ bị chặn dưới. Theo @prop:resl-qis-hom có các cấu xạ $p_n\colon I_{n+1} \to I_n$ trên $q_n$, sai khác một đồng luân. Cho $I$ là nón của $1 - p$ trên $\prod I_n$, dịch chuyển $-1$ bước. Nó có các số hạng nội xạ, và nó là K-nội xạ theo @lem:dcat-k-closure.

Tích của các môđun là khớp, nên $\prod X_n \to \prod I_n$ là một tựa đẳng cấu. Như trong phần 1, nó cho một tựa đẳng cấu từ $\operatorname{cone}(1 - q)[-1]$ đến $I$. Cấu xạ $x \mapsto ((x_n)_n, 0)$ từ $X$ đến $\operatorname{cone}(1 - q)[-1]$ cũng là một tựa đẳng cấu. Đây là đối ngẫu của @prop:lexh-ses-cone cho @eq:dcat-cotelescope. Hợp thành $X \to I$ là cấu xạ ta muốn có.
:::

Vậy mọi nhóm cấu xạ trong $\mathsf{D}(R)$ đều tính được mà không cần mái. Với mọi phức $X$ và $Y$ gồm các $R$-môđun, với $P \to X$ và $Y \to I$ như trong định lý,
$$ \operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n]) \cong H^n\operatorname{Hom}^\bullet(P, Y) \cong H^n\operatorname{Hom}^\bullet(X, I) . $$ {#eq:dcat-hom-unbounded}
Đặc biệt nó là một tập hợp. Các phức K-xạ ảnh lập thành một phạm trù con tam giác đầy của $\mathsf{K}(R)$ tương đương với $\mathsf{D}(R)$, và các phức K-nội xạ cũng vậy.

Phần 2 dùng việc tích của các môđun là khớp. Với các bó điều này sai, nên chứng minh này không dùng được ở đó. Khẳng định vẫn đúng, với những chứng minh khác.

::: theorem thm:dcat-spaltenstein (Bó và phạm trù Grothendieck) {lean="none: chứng minh cần các giải thức K-nội xạ của các phức không bị chặn, mà Mathlib không có"}
1. Cho $\mathcal{O}$ là một bó vành trên một không gian. Mọi phức gồm các bó $\mathcal{O}$-môđun có một tựa đẳng cấu đến một phức K-nội xạ.
2. Điều tương tự đúng với mọi phức trong một phạm trù Grothendieck.
:::

Phần 1 là một định lý của Spaltenstein [@spaltenstein1988], và phần 2 được chứng minh trong [@alonsojeremiassouto2000]. Chúng tôi không chứng minh chúng. Với chúng, $\operatorname{Hom}(X, Y)$ là một tập hợp trong $\mathsf{D}(\mathcal{A})$ với mỗi phạm trù Grothendieck $\mathcal{A}$.

::: check chk:dcat-unbounded
1. Có phải mọi phức không gian vectơ trên một trường đều K-xạ ảnh không?
2. Trong chứng minh của phần 1, vì sao ánh xạ $1 - i$ của @eq:dcat-telescope là đơn ánh?
3. Cho $P$ là K-xạ ảnh và acyclic. Chỉ ra rằng $P$ co rút được.
:::
