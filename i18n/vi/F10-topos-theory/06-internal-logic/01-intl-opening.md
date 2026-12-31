---
title: "Bằng không, hoặc có nghịch đảo"
source: content/F10-topos-theory/06-internal-logic/01-intl-opening.md
source_hash: "19f405d4"
translator: agent
reviewed_by: ""
---

Mỗi số thực hoặc bằng không, hoặc có nghịch đảo. Chương này hỏi cùng câu đó nói gì về một số biến thiên. Cho $C_{\mathbb{R}}$ là bó các hàm liên tục trên đường thẳng, với $C_{\mathbb{R}}(U) = C(U, \mathbb{R})$ cho mỗi tập mở $U \subseteq \mathbb{R}$. Các phép toán $f + g$ và $f g$ được lấy theo từng điểm, và phép hạn chế bảo toàn chúng. Vậy mỗi $C_{\mathbb{R}}(U)$ là một vành, và $C_{\mathbb{R}}$ là một vành trong $\mathsf{Sh}(\mathbb{R})$.

Ta đọc một công thức về $C_{\mathbb{R}}$ tại một giai đoạn $U$, với một phần tử $f \in C_{\mathbb{R}}(U)$ thay cho biến. Mục 6.3 chứng minh các quy tắc mà ta dùng ở đây. Trước mắt, hãy xem chúng như một phỏng đoán do tôpô phủ mở của @ex:gtop-open-cover gợi ý.

1. “$x = 0$” đúng tại $U$ cho $f$ khi $f = 0$ trên $U$.
2. “$x$ khả nghịch”, tức là “có $y$ với $x y = 1$”, đúng tại $U$ cho $f$ khi $f$ không có không điểm nào trong $U$. Khi đó $1 / f$ liên tục trên $U$.
3. “$\phi$ hoặc $\psi$” đúng tại $U$ khi $U$ là hợp của các tập mở mà trên mỗi tập đó $\phi$ đúng hoặc $\psi$ đúng.
4. “không $\phi$” đúng tại $U$ khi tại mỗi tập con mở khác rỗng của $U$, $\phi$ không đúng.
5. “$\phi$ kéo theo $\psi$” đúng tại $U$ khi $\psi$ đúng tại mỗi tập mở $V \subseteq U$ mà tại đó $\phi$ đúng. “Với mọi $x$” đúng tại $U$ khi công thức đúng tại mỗi tập mở $V \subseteq U$ cho mỗi $f \in C_{\mathbb{R}}(V)$.

## Ba câu cùng nghĩa đối với các số

Viết $\mathrm{inv}(x)$ cho “$x$ khả nghịch”. Với một số thực, ba câu sau nói cùng một điều:
$$ x = 0 \vee \mathrm{inv}(x) , \qquad \neg (x = 0) \Rightarrow \mathrm{inv}(x) , \qquad \neg \mathrm{inv}(x) \Rightarrow x = 0 . $$
Với các hàm trong $C_{\mathbb{R}}$, chúng khác nhau.

*Câu thứ nhất.* Cho $f \in C_{\mathbb{R}}(U)$. Theo quy tắc 3, công thức $x = 0 \vee \mathrm{inv}(x)$ đúng tại $U$ cho $f$ khi mỗi điểm $t \in U$ có một lân cận mở mà trên đó $f$ bằng không hoặc không có không điểm. Các điểm có một lân cận như vậy tạo thành tập mở
$$ \operatorname{int} Z(f) \cup \{ t \in U : f(t) \neq 0 \} , $$
trong đó $Z(f)$ là tập các không điểm của $f$. Với $f(t) = t$ trên một khoảng mở $U$ chứa $0$, điểm $0$ không nằm trong phần nào. Mỗi tập mở chứa $0$ có một điểm mà tại đó $f$ khác không, và $f$ bằng không tại $0$. Vậy công thức không đúng tại $U$, với mỗi $U$ chứa $0$, như @fig:intl-opening cho thấy. Do đó, tại mỗi $U$ khác rỗng, “với mọi $x$, $x = 0$ hoặc $\mathrm{inv}(x)$” không đúng. Thật vậy, với $t_0 \in U$, hàm $t - t_0$ là một phần tử của $C_{\mathbb{R}}(U)$ mà tại đó công thức không đúng.

*Câu thứ ba.* Theo quy tắc 4, $\neg \mathrm{inv}(x)$ đúng tại $V$ cho $f$ khi $f$ có một không điểm trong mỗi tập mở khác rỗng $W \subseteq V$. Tập $\{ f \neq 0 \}$ là mở, nên nó phải rỗng, và $f = 0$ trên $V$. Vậy, theo quy tắc 5, $\neg \mathrm{inv}(x) \Rightarrow x = 0$ đúng tại mỗi $U$ cho mỗi $f$.

*Câu thứ hai.* $\neg (x = 0)$ đúng tại $V$ cho $f$ khi không có tập con mở khác rỗng nào của $V$ mà trên đó $f$ bằng không. Hàm $f(t) = t$ trên $\mathbb{R}$ có tính chất này và có một không điểm. Vậy $\neg(x = 0) \Rightarrow \mathrm{inv}(x)$ không đúng tại $\mathbb{R}$, và không đúng tại mỗi tập mở chứa $0$.

## Luật bài trung đi vào ở đâu

Các chứng minh rằng ba câu cùng nghĩa đối với các số đều dùng luật bài trung. Chẳng hạn, từ $\neg \mathrm{inv}(x) \Rightarrow x = 0$ và $\mathrm{inv}(x) \vee \neg \mathrm{inv}(x)$ ta được $x = 0 \vee \mathrm{inv}(x)$. Với $f(t) = t$, phép tuyển $\mathrm{inv}(x) \vee \neg \mathrm{inv}(x)$ không đúng tại mỗi $U$ chứa $0$, theo cùng lập luận như cho câu thứ nhất. Vậy $C_{\mathbb{R}}$ thỏa mãn câu thứ ba và không thỏa mãn hai câu kia. Mục 6.5 chứng minh rằng mỗi bước của một chứng minh trực giác vẫn giữ tính hằng đúng. Vậy câu thứ ba là dạng đúng của tiên đề trường cho các số biến thiên, và Mục 6.8 sẽ trở lại với nó.

::: pitfall
Hàm $f(t) = t$ bằng không tại $0$ và khả nghịch tại mỗi điểm khác. Người ta dễ muốn nói rằng “$x = 0$ hoặc $\mathrm{inv}(x)$” đúng tại mỗi điểm, nên nó đúng trên $\mathbb{R}$. Nhưng chân lý ở đây là chân lý trên các tập mở. Một điểm không phải là một tập mở, nên không có giai đoạn nào tại $0$ mà tại đó “$x = 0$” đúng.
:::

::: check chk:intl-opening
1. Tìm tập mở lớn nhất mà trên đó $x = 0 \vee \mathrm{inv}(x)$ đúng cho $f(t) = \max(t, 0)$.
2. Chỉ ra rằng $\neg \neg (x = 0)$ đúng tại $U$ cho $f$ khi và chỉ khi $f = 0$ trên $U$.
3. Với những $f \in C_{\mathbb{R}}(\mathbb{R})$ nào thì $\neg(x = 0)$ đúng tại $\mathbb{R}$?
:::
