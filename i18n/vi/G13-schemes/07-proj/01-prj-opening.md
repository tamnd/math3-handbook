---
title: "Khử các mẫu số"
source: content/G13-schemes/07-proj/01-prj-opening.md
source_hash: "0bc7a452"
translator: agent
reviewed_by: ""
---

## Một vectơ cho mọi số nguyên tố

Cho $P = (2/3 : 5/7)$ trong $\mathbb{P}^1(\mathbb{Q})$. Ta nhân với $21$ và được $P = (14 : 15)$. Các số nguyên $14$ và $15$ nguyên tố cùng nhau. Vậy với mỗi số nguyên tố $p$, vectơ $(14, 15)$ khác không modulo $p$, và nó cho một điểm của đường thẳng xạ ảnh trên $\mathbb{F}_p$:

| $p$ | $2$ | $3$ | $5$ | $7$ | $11$ |
|---|---|---|---|---|---|
| $(14 : 15)$ | $(0 : 1)$ | $(1 : 0)$ | $(1 : 0)$ | $(0 : 1)$ | $(3 : 4)$ |

Số $15/14$ không có giá trị modulo $2$ và modulo $7$. Điểm $P$ thì có, đó là điểm $(0 : 1)$ ở vô cực. Mọi vectơ khác không trong $\mathbb{Q}^{n + 1}$ là một bội của một vectơ nguyên có ước chung lớn nhất bằng $1$, và vectơ này là duy nhất sai khác một dấu. Ta gọi nó là *vectơ nguyên thủy* của điểm. Trong @ex:schm-integer-points ta đã thấy điều này có nghĩa gì với các lược đồ:
$$ \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Z}) = \mathbb{P}^n_{\mathbb{Z}}(\mathbb{Q}) , \qquad \mathbb{A}^n_{\mathbb{Z}}(\mathbb{Z}) = \mathbb{Z}^n \ne \mathbb{Q}^n = \mathbb{A}^n_{\mathbb{Z}}(\mathbb{Q}) \quad (n \ge 1) . $$ {#eq:prj-integral-points}

Số $24$ các điểm trong @fig:prj-opening là $4(\varphi(1) + \varphi(2) + \varphi(3) + \varphi(4))$ với hàm Euler $\varphi$. Lý do là với $b \ge 2$ có $\varphi(b)$ vectơ nguyên thủy $(a, b)$ thỏa mãn $0 < a < b$, và các phép đối xứng của hình vuông cho phần còn lại.

## Quy tắc cho các phân thức

Hãy xét từng số nguyên tố $p$ một. Các thành phần của vectơ $(2/3, 5/7)$ có giá trị $3$-adic là $-1$ và $0$. Ta chia cho thành phần có giá trị nhỏ nhất và được $(1, 15/14)$, một vectơ trên vành địa phương $\mathbb{Z}_{(3)}$ có một thành phần khả nghịch. Đây là phép nâng trong tiêu chuẩn định giá đối với vành định giá $\mathbb{Z}_{(3)}$ (@ex:vlc-projective-space). Tại $2$ thì ta chia cho $5/7$. Việc khử các mẫu số làm điều này tại mọi số nguyên tố cùng một lúc. Nó làm được vì $\mathbb{Z}$ là một miền iđêan chính. Trên một miền Dedekind, các điểm trên vành và các điểm trên trường các thương của nó vẫn như nhau (@prop:vlc-dedekind), nhưng có thể không có một vectơ chung.

Một phương trình thuần nhất vẫn có những nghiệm ấy sau khi ta nhân một vectơ với một số. Vậy lập luận trên đúng cho mỗi tập con của $\mathbb{P}^n$ được cho bởi các phương trình thuần nhất có hệ số trong $\mathbb{Z}$. Đường tròn $u^2 + v^2 = 1$ có điểm hữu tỉ $(3/5, 4/5)$, và điểm này không nguyên. Phương trình thuần nhất $x^2 + y^2 = z^2$ biến nó thành điểm nguyên $(3 : 4 : 5)$. Modulo $5$ điểm này là $(3 : 4 : 0)$, và nó nằm ở vô cực.

Các hàm trên một lược đồ như vậy là gì? Trên mảnh $U_i$ của $\mathbb{P}^n_A$, chúng là các đa thức theo các thương $x_j/x_i$ (@eq:schm-pieces). Mỗi hàm trong số đó là một phân thức $F/x_i^m$, trong đó $F$ là một dạng bậc $m$. Giá trị của một phân thức như vậy không thay đổi khi ta nhân vectơ với một phần tử khả nghịch. Đây là quy tắc cho cả chương: *về mặt địa phương, một hàm là một phân thức của hai phần tử thuần nhất cùng bậc.* Quy tắc này chỉ dùng bậc. Nó có nghĩa với mọi vành có phân bậc, với các thương của $A[x_0, \dots, x_n]$, với các biến có bậc khác nhau, và với các vành không được sinh bởi hữu hạn phần tử.

::: check chk:prj-opening
1. Tìm các vectơ nguyên thủy của $(1/2 : 1/3 : 1/4)$ và của $(-3/5 : 9/10)$.
2. Trên những số nguyên tố nào thì $(14 : 15)$ và $(1 : 0)$ có cùng phép rút gọn?
3. Trong số $x_0^2/x_1^2$, $x_0^2/x_1$ và $(x_0^2 + x_1^2)/(x_0x_1)$, những phân thức nào là hàm trên một tập mở của $\mathbb{P}^1$, và trên tập mở nào?
4. Có bao nhiêu điểm của $\mathbb{P}^1(\mathbb{Q})$ có một vectơ nguyên thủy với các thành phần có giá trị tuyệt đối không quá $5$?
:::
