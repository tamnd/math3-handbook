---
title: "Một phức, nhiều giải thức"
source: content/A10-homological-algebra/12-derived-categories/01-dcat-opening.md
source_hash: "7fc65647"
translator: agent
reviewed_by: ""
---

## Bốn phức cho một nhóm

Cho $P$ là phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $-1$ và $0$. Cho $P'$ là $P \oplus (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$ ở cùng các bậc, và cho $I$ là $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ ở các bậc $0$ và $1$. Các phép chiếu $P' \to P \to \mathbb{Z}/2$ và phép nhúng $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ cho các tựa đẳng cấu
$$ P' \to P \to \mathbb{Z}/2 \to I . $$ {#eq:dcat-four}

::: example ex:dcat-four (Không có cấu xạ ngược lại)
Trong $\mathsf{K}(\mathsf{Ab})$, mũi tên thứ nhất của @eq:dcat-four có một nghịch đảo, vì hạt nhân của nó co rút được. Hai mũi tên kia không có nghịch đảo. Mọi đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}$ đều bằng $0$, nên $\operatorname{Hom}(\mathbb{Z}/2, P) = 0$. Mọi đồng cấu $\mathbb{Q}/\mathbb{Z} \to \mathbb{Z}/2$ đều bằng $0$, vì $\mathbb{Q}/\mathbb{Z}$ là nhóm chia được. Cũng vì lý do này, $\operatorname{Hom}(I, P) = 0$. Vậy các phức $P$, $\mathbb{Z}/2$ và $I$ đôi một không đẳng cấu trong $\mathsf{K}(\mathsf{Ab})$.
:::

Dù vậy, không câu hỏi nào của đại số đồng điều nên phụ thuộc vào việc chọn phức nào trong số chúng. Các hàm tử dẫn xuất của Chương 4 dùng $I$, tính cân bằng của $\operatorname{Ext}$ trong Chương 5 so sánh $P$ với $I$, và các câu trả lời khớp nhau. Ta muốn có một phạm trù mà trong đó @eq:dcat-four gồm các đẳng cấu, và ngoài ra không có gì thay đổi.

## Những gì phải trở thành bằng nhau

Cho $F\colon \mathsf{Ch}(\mathcal{A}) \to \mathcal{D}$ là một hàm tử bất kỳ gửi các tựa đẳng cấu đến các đẳng cấu. Nó không phân biệt được các cấu xạ đồng luân.

::: proposition prop:dcat-homotopy (Đồng luân là bắt buộc) {lean="none: thư viện này chỉ có kết quả cho hàm tử đến phạm trù dẫn xuất, chưa có cho mọi hàm tử gửi tựa đẳng cấu đến đẳng cấu"}
Nếu $F$ gửi mọi tựa đẳng cấu đến một đẳng cấu, thì $F(f) = F(g)$ với mọi cặp cấu xạ đồng luân $f, g\colon A \to B$.
:::

::: proof
Cho $C$ là phức với $C^i = A^i \oplus A^{i+1} \oplus A^i$ và
$$ d(a, a', b) = (da + a',\ -da',\ db - a') . $$ {#eq:dcat-cylinder}
Khi đó $d^2 = 0$, vì $d(da + a') - da' = 0$ và $d(db - a') + da' = 0$. Ánh xạ $p(a, a', b) = a + b$ là một cấu xạ $C \to A$. Các phép nhúng $i_0(a) = (a, 0, 0)$ và $i_1(b) = (0, 0, b)$ là các cấu xạ với $pi_0 = pi_1 = 1$. Với $s(a, a', b) = (0, b, 0)$ ta được $1 - i_0p = -(ds + sd)$. Vậy $p$ là một tương đương đồng luân, và do đó là một tựa đẳng cấu. Vậy $F(i_0) = F(p)^{-1} = F(i_1)$.

Cho $f - g = ds + sd$. Khi đó $h(a, a', b) = fa + sa' + gb$ là một cấu xạ $C \to B$, vì $dfa + dsa' + dgb$ và $f(da + a') - sda' + g(db - a')$ khác nhau một lượng $dsa' + sda' - (f - g)a' = 0$. Bây giờ $hi_0 = f$ và $hi_1 = g$, nên $F(f) = F(h)F(i_0) = F(h)F(i_1) = F(g)$.
:::

Vậy một hàm tử như thế phân tích qua $\mathsf{K}(\mathcal{A})$, và ta có thể bắt đầu với phạm trù đồng luân. Điều này giúp ích rất nhiều. Trong $\mathsf{K}(\mathcal{A})$ các tựa đẳng cấu có một phép tính phân thức, còn trong $\mathsf{Ch}(\mathcal{A})$ thì nói chung không.

## Đối đồng điều là chưa đủ

Ta cũng có thể thử thay một phức bằng các vật đối đồng điều của nó. Cách này làm mất quá nhiều. Các phức $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ và $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ ở các bậc $0$ và $1$ có cùng đối đồng điều, cụ thể là hai lần $\mathbb{Z}/2$. Trên vành $\mathbb{Z}$ chúng sẽ đẳng cấu trong phạm trù dẫn xuất, còn trên vành $\mathbb{Z}/4$ thì không (@ex:dcat-z4-complex). Vậy phạm trù dẫn xuất nhớ các vật đối đồng điều được dán với nhau như thế nào, và cách dán phụ thuộc vào vành.

::: check chk:dcat-opening
1. Cho một nghịch đảo đồng luân của $P' \to P$.
2. Có những cấu xạ $\mathbb{Z}/2 \to I$ nào trong $\mathsf{K}(\mathsf{Ab})$?
3. Cho $X$ là một phức acyclic và cho $F$ như trong @prop:dcat-homotopy, thêm điều kiện cộng tính. $F(X)$ là gì?
:::
