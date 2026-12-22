---
title: Một ứng dụng, định lý Ax-Grothendieck
source: content/F2-logic/09-definability-theories/07-dfn-ax-grothendieck.md
source_hash: "6301c7ca"
translator: agent
reviewed_by: ""
---

Mục này dùng tính đầy đủ của $\mathrm{ACF}_p$ và tính compact để chứng minh một định lý về các đa thức trên $\mathbb{C}$. Một *ánh xạ đa thức* $f \colon \mathbb{C}^n \to \mathbb{C}^n$ là một ánh xạ $f = (f_1, \dots, f_n)$, trong đó mỗi $f_i$ là một đa thức $n$ biến với hệ số phức. Ánh xạ $x \mapsto x^2$ của $\mathbb{C}$ là toàn ánh nhưng không là đơn ánh. Định lý nói rằng chiều ngược lại luôn đúng.

::: proposition prop:dfn-ax-grothendieck (Ax-Grothendieck)
Mỗi ánh xạ đa thức đơn ánh $f \colon \mathbb{C}^n \to \mathbb{C}^n$ là toàn ánh.
:::

::: lean prop:dfn-ax-grothendieck
:::

Chứng minh đi qua các trường hữu hạn, như @fig:dfn-ax-grothendieck cho thấy. Với một tập hữu hạn, khẳng định chính là nguyên lý chuồng bồ câu. Bao đóng đại số của $\mathbb{F}_p$ là một hợp của các trường hữu hạn, nên khẳng định đúng ở đó. Tính đầy đủ mang nó tới mọi mô hình của $\mathrm{ACF}_p$, và tính compact mang nó từ các $p$ lớn tới đặc số $0$.

::: figure fig:dfn-ax-grothendieck {fig=f2-dfn-ax-grothendieck width=0.95}
Kế hoạch chứng minh @prop:dfn-ax-grothendieck. Mỗi mũi tên ghi tên công cụ mang câu $\sigma_{n,d}$ đi một bước sang phải.
:::

## Câu

Các hệ số của $f$ không phải là ký hiệu của $\mathcal{L}_{\mathrm{ring}}$, nên ta lượng từ hóa trên chúng. Cố định $n$ và $d$. Có hữu hạn đơn thức $m_1, \dots, m_N$ theo các biến $x_1, \dots, x_n$ có bậc nhiều nhất $d$. Với các biến $c_{i,j}$ với $i \leq n$ và $j \leq N$, gọi $f_i(\bar{x})$ là hạng thức $c_{i,1} m_1 + \dots + c_{i,N} m_N$. Gọi $\sigma_{n,d}$ là câu
$$
\forall \bar{c} \, \Big( \forall \bar{x} \, \forall \bar{y} \, \big( \textstyle\bigwedge_{i} f_i(\bar{x}) = f_i(\bar{y}) \to \bigwedge_{i} x_i = y_i \big) \to \forall \bar{z} \, \exists \bar{x} \, \textstyle\bigwedge_{i} f_i(\bar{x}) = z_i \Big) ,
$$
trong đó $\bar{c}$ liệt kê mọi $c_{i,j}$ và mỗi hội chạy qua $i = 1, \dots, n$. Một trường $K$ thỏa $\sigma_{n,d}$ đúng khi mỗi ánh xạ đa thức đơn ánh $K^n \to K^n$ có bậc nhiều nhất $d$ là toàn ánh. Vậy @prop:dfn-ax-grothendieck nói rằng $\mathbb{C} \models \sigma_{n,d}$ với mọi $n$ và $d$.

## Các trường hữu hạn và hợp của chúng

::: lemma lem:dfn-ax-finite
Cho $L$ là một trường hữu hạn. Mỗi ánh xạ đa thức đơn ánh $L^n \to L^n$ là toàn ánh. Vậy $L \models \sigma_{n,d}$ với mọi $n$ và $d$.
:::

::: proof
Tập $L^n$ hữu hạn, và một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh.
:::

Cho $p$ là một số nguyên tố và cho $K_p$ là một bao đóng đại số của $\mathbb{F}_p$. Ta lấy một sự kiện từ đại số: mỗi tập con hữu hạn của $K_p$ nằm trong một trường con hữu hạn của $K_p$. Mỗi phần tử của $K_p$ là nghiệm của một đa thức với hệ số trong $\mathbb{F}_p$, và hữu hạn nghiệm như vậy sinh ra một trường có chiều hữu hạn trên $\mathbb{F}_p$, trường này là một trường hữu hạn.

::: lemma lem:dfn-ax-closure
Với mỗi số nguyên tố $p$, $K_p \models \sigma_{n,d}$ với mọi $n$ và $d$. Vậy $\mathrm{ACF}_p \models \sigma_{n,d}$.
:::

::: proof
Cho $f \colon K_p^n \to K_p^n$ là một ánh xạ đa thức đơn ánh và cho $\bar{b} \in K_p^n$. Cho $L$ là một trường con hữu hạn của $K_p$ chứa các hệ số của $f$ và các tọa độ của $\bar{b}$. Tổng và tích của các phần tử của $L$ nằm trong $L$, nên $f$ ánh xạ $L^n$ vào $L^n$, và thu hẹp này là đơn ánh. Theo @lem:dfn-ax-finite, nó là toàn ánh, nên $\bar{b} = f(\bar{a})$ với một $\bar{a} \in L^n$ nào đó. Điều này chứng minh $K_p \models \sigma_{n,d}$.

Trường $K_p$ là một mô hình của $\mathrm{ACF}_p$, và $\mathrm{ACF}_p$ đầy đủ theo @prop:dfn-acf-complete. Vậy $\neg \sigma_{n,d} \notin \mathrm{ACF}_p$, và do đó $\sigma_{n,d} \in \mathrm{ACF}_p$.
:::

## Từ đặc số p tới đặc số 0

::: lemma lem:dfn-lefschetz (Nguyên lý Lefschetz)
Với mỗi câu $\sigma$ của $\mathcal{L}_{\mathrm{ring}}$, các phát biểu sau tương đương.

1. $\mathbb{C} \models \sigma$.
2. $\mathrm{ACF}_0 \models \sigma$.
3. Có một số $N$ sao cho $\mathrm{ACF}_p \models \sigma$ với mỗi số nguyên tố $p > N$.
4. $\mathrm{ACF}_p \models \sigma$ với vô hạn số nguyên tố $p$.
:::

::: proof
(1) và (2) tương đương theo @prop:dfn-complete-iff-equivalent, vì $\mathrm{ACF}_0$ đầy đủ và $\mathbb{C}$ là một mô hình của nó.

Từ (2) tới (3). Tập $F \cup \{\alpha_n : n \geq 1\} \cup \{\neg \chi_n : n \geq 1\}$ có hệ quả $\sigma$. Theo @cor:lsk-compactness-consequence, một tập con hữu hạn cũng có hệ quả đó, và tập con đó nằm trong $F \cup \{\alpha_n : n \geq 1\} \cup \{\neg \chi_n : n \leq N\}$ với một $N$ nào đó. Một mô hình của $\mathrm{ACF}_p$ với $p > N$ thỏa các câu này, nên nó thỏa $\sigma$. Đây là lập luận của @prop:lsk-char-p.

Từ (3) tới (4) không có gì phải chứng minh.

Từ (4) tới (2). Nếu $\mathrm{ACF}_0 \not\models \sigma$, thì $\mathrm{ACF}_0 \models \neg \sigma$ theo tính đầy đủ. Theo bước từ (2) tới (3) áp dụng cho $\neg \sigma$, có $N$ với $\mathrm{ACF}_p \models \neg \sigma$ khi $p > N$. Mỗi $\mathrm{ACF}_p$ có một mô hình, nên $\mathrm{ACF}_p \not\models \sigma$ khi $p > N$. Điều này mâu thuẫn với (4).
:::

::: lean lem:dfn-lefschetz
:::

::: proof (Chứng minh của @prop:dfn-ax-grothendieck)
Cho $f$ là đơn ánh có bậc nhiều nhất $d$. Theo @lem:dfn-ax-closure, $\mathrm{ACF}_p \models \sigma_{n,d}$ với mỗi số nguyên tố $p$. Theo @lem:dfn-lefschetz, $\mathbb{C} \models \sigma_{n,d}$. Gán cho các biến $\bar{c}$ các hệ số của $f$: giả thiết của phép kéo theo được thỏa, nên $f$ là toàn ánh.
:::

Chứng minh cho thấy mỗi điểm có một nghịch ảnh, nhưng không cho phương pháp nào để tìm nghịch ảnh đó. Định lý đúng trong mỗi trường đóng đại số đặc số $0$ bằng cùng chứng minh, vì @lem:dfn-lefschetz vẫn đúng khi thay $\mathbb{C}$ bằng một mô hình bất kỳ của $\mathrm{ACF}_0$. Nó không đúng cho các trường không đóng đại số (@chk:dfn-ax-grothendieck).

::: check chk:dfn-ax-grothendieck
1. Chứng minh rằng $x \mapsto x^3$ là một ánh xạ đơn ánh từ $\mathbb{Q}$ vào $\mathbb{Q}$ nhưng không là toàn ánh. Bước nào của chứng minh không đúng với $\mathbb{Q}$?
2. Viết ra $\sigma_{1,2}$.
3. Tính compact được dùng ở bước nào của chứng minh?
:::
