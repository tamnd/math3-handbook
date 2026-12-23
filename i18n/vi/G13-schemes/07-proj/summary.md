---
title: "Tóm tắt"
source: content/G13-schemes/07-proj/summary.md
source_hash: "5e35fb14"
translator: agent
reviewed_by: ""
---

- Các điểm của $\operatorname{Proj} S_\bullet$ là các iđêan nguyên tố thuần nhất không chứa $S_+$. Với $f$ thuần nhất bậc dương, $D_+(f)$ là afin với vành $S_{(f)}$ gồm các phân thức bậc $0$ (@thm:prj-proj).
- Proj luôn tách trên $S_0$, nhưng không phải lúc nào cũng tựa compact (@prop:prj-separated). Với một vành đa thức có các biến bậc $1$, nó là $\mathbb{P}^n_A$ (@prop:prj-projective-space).
- Các bội của một bậc $d$ cho cùng một Proj (@prop:prj-veronese). Lược đồ $\mathbb{P}(1, 1, 2)$ là một mặt nón trong $\mathbb{P}^3$ (@prop:prj-weighted).
- Nếu $S_\bullet$ được sinh bởi hữu hạn phần tử bậc $1$ thì các lược đồ con đóng tương ứng với các iđêan thuần nhất bão hòa (@thm:prj-saturation).
- Các đồng cấu của vành phân bậc cho các cấu xạ trên các tập mở (@prop:prj-maps), và Proj giao hoán với phép đổi cơ sở (@prop:prj-base-change).
- Cấu xạ $\mathbb{P}^n_S \to S$ là riêng (@thm:prj-space-proper). Ảnh của $V_+(I)$ là tập không điểm của $I^{\mathrm{sat}} \cap A$, và của một số định thức con (@thm:prj-elimination).
- Một cấu xạ xạ ảnh là một phép nhúng đóng vào $\mathbb{P}^n_S$, tiếp theo là phép chiếu (@def:prj-projective). Các cấu xạ xạ ảnh là riêng (@thm:prj-projective-proper). Các phép đổi cơ sở và các hợp thành của chúng là xạ ảnh, nhờ phép nhúng Segre (@prop:prj-segre).
- Phép nổ theo $I$ là $\operatorname{Proj} A[It]$, với các mảnh $\operatorname{Spec} A[I/f]$, mà trên đó $I$ được sinh bởi $f$ (@prop:prj-blow-up-pieces). Tại một điểm của một đa tạp, nó là phép nổ của G7 (@prop:prj-blow-up-g7).
- Tựa xạ ảnh và riêng gộp lại có nghĩa là xạ ảnh (@prop:prj-quasi-proper). Với mỗi lược đồ tách kiểu hữu hạn trên một cơ sở Noether, có một lược đồ tựa xạ ảnh nằm trên nó và đẳng cấu với nó trên một tập mở trù mật (@thm:prj-chow). Các lược đồ riêng không nhất thiết là xạ ảnh (@ex:prj-hironaka).
- Phép khử tính các phép bão hòa, và chúng quyết định xem hai iđêan có xác định cùng một lược đồ con không (@alg:prj-saturate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S_\bullet$ | một vành phân bậc với các phần $S_n$, $n \ge 0$ | @sec:prj-proj |
| $S_+$ | iđêan không liên quan, tổng của các $S_n$ với $n \ge 1$ | @sec:prj-proj |
| $\operatorname{Proj} S_\bullet$ | lược đồ của các iđêan nguyên tố thuần nhất không chứa $S_+$ | @sec:prj-proj |
| $D_+(f)$, $V_+(I)$ | các điểm $\mathfrak{p}$ với $f \notin \mathfrak{p}$, với $I \subseteq \mathfrak{p}$ | @sec:prj-proj |
| $S_{(f)}$ | phần bậc $0$ của $S_f$ | @sec:prj-proj |
| $\mathbb{P}_A(a_0, \dots, a_n)$ | không gian xạ ảnh có trọng số | @sec:prj-examples |
| $S_\bullet^{(d)}$ | vành phân bậc có $S_{nd}$ ở bậc $n$ | @sec:prj-examples |
| $I^{\mathrm{sat}}$ | phép bão hòa của $I$ | @sec:prj-examples |
| $\operatorname{Bl}_Z X$ | phép nổ của $X$ theo $Z$ | @sec:prj-blow-up |
| $A[I/f]$ | vành con của $A_f$ sinh bởi $A$ và các $a/f$ với $a \in I$ | @sec:prj-blow-up |
| $(I : x_i^\infty)$ | các $F$ với $x_i^NF \in I$ với một $N$ nào đó | @sec:prj-computing |
