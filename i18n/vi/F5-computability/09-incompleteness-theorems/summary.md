---
title: Tóm tắt
source: content/F5-computability/09-incompleteness-theorems/summary.md
source_hash: "578a22b4"
translator: agent
reviewed_by: ""
---

- Một công thức $\Sigma_1$ là một khối lượng từ $\exists$ đứng trước một công thức bị chặn. $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng, nhờ một nhân chứng và @prop:pa-delta-zero-absolute (@def:ginc-sigma-one, @thm:ginc-sigma-one-complete, @fig:ginc-sigma-one).
- Lần chạy của một chương trình thanh ghi là một dãy, được mã hóa bằng hàm $\beta$, nên đồ thị của một chương trình là $\Sigma_1$, và một chương trình viết ra công thức đó. Các tập c.e. chính là các tập $\Sigma_1$ (@alg:ginc-sigma-one, @prop:ginc-graph, @thm:ginc-ce-sigma-one, @fig:ginc-beta, @fig:ginc-formula).
- Với nhân chứng nhỏ nhất và phép so sánh $\preceq$, mọi hàm toàn phần tính được đều biểu diễn được trong $\mathsf{Q}$, điều này chứng minh kết quả mà F2 đã phát biểu (@lem:ginc-order, @thm:ginc-representability).
- Phép so sánh của Rosser tách hai tập c.e. rời nhau trong $\mathsf{Q}$. Cùng với các tập không tách được bằng tập quyết định được, nó cho thấy không lý thuyết phi mâu thuẫn $T \supseteq \mathsf{Q}$ nào quyết định được, nên một lý thuyết phi mâu thuẫn $T$ có tập tiên đề c.e. là không đầy đủ. $\operatorname{Th}(\mathfrak{N})$ không là c.e. (@prop:ginc-rosser, @thm:ginc-undecidable, @alg:ginc-rosser, @prop:ginc-th-n-not-ce, @fig:ginc-rosser).
- $\mathsf{Q}$ không quyết định được một cách cốt yếu, và các phép diễn giải mang tính không quyết định được tới $\mathbb{Z}$, các vành và, nhờ định lý của Robinson, tới $\mathbb{Q}$. Số học Presburger và trường số thực là quyết định được (@prop:ginc-q-essentially, @prop:ginc-interpretation, @prop:ginc-robinson-q, @fig:ginc-interpretations).
- Các điều kiện suy dẫn được cho định lý Löb: $T \vdash \Box \varphi \to \varphi$ kéo theo $T \vdash \varphi$. Định lý thứ hai là trường hợp $\varphi = \bot$. Điều kiện D1 được chứng minh ở đây, còn D2 và D3 được lấy từ tài liệu (@prop:ginc-derivability, @thm:ginc-lob, @fig:ginc-lob).
- Không mô hình không chuẩn nào của $\mathsf{PA}$ có phép cộng tính được: một phần tử mã hóa một tập tách $A$ khỏi $B$ (@thm:ginc-tennenbaum, @fig:ginc-tennenbaum).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma_1$, $\Pi_1$ | $\exists$ hoặc $\forall$ đứng trước một công thức bị chặn | @sec:ginc-sigma-one |
| $\mathrm{Graph}_P$ | công thức $\Sigma_1$ của đồ thị của $P$ | @sec:ginc-definable |
| $\kappa(x)$ | công thức $\Sigma_1$ định nghĩa $K$ | @sec:ginc-definable |
| $x \preceq y$ | công thức $\exists v \, (v + x = y)$ | @sec:ginc-representability |
| $\Box \varphi$ | $\mathrm{Prov}_T(\overline{\ulcorner \varphi \urcorner})$ | @sec:ginc-second |
| $p_x$ | số nguyên tố thứ $x$, với $p_0 = 2$ | @sec:ginc-tennenbaum |
