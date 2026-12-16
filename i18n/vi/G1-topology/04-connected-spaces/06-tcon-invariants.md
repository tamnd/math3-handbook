---
title: Tính liên thông như một bất biến
source: content/G1-topology/04-connected-spaces/06-tcon-invariants.md
source_hash: "21f12aa6"
translator: agent
reviewed_by: ""
---

Một phép đồng phôi giữ nguyên mỗi tính chất định nghĩa bằng tập mở. Vậy tính liên thông, tính liên thông đường, số thành phần liên thông và tính liên thông địa phương là các tính chất tôpô. Chúng phân biệt các không gian, và thường thì chúng làm điều đó sau khi bỏ đi một điểm.

N3 định nghĩa một điểm cắt của một không gian mêtric liên thông $X$ là một điểm $p$ sao cho $X \setminus \{ p \}$ không liên thông (@def:mcon-cut-point). Định nghĩa này và @prop:mcon-cut-points đúng trong mọi không gian tôpô với cùng chứng minh, vì chứng minh đó chỉ dùng phép đồng phôi và ảnh của các tập liên thông. Một phép đồng phôi $h \colon X \to Y$ thu hẹp thành một phép đồng phôi từ $X \setminus \{ p \}$ lên $Y \setminus \{ h(p) \}$, và hai không gian này có cùng số thành phần liên thông.

Bằng cách này, N3 chứng tỏ rằng $\mathbb{R}$ và $\mathbb{R}^2$ không đồng phôi (@ex:mcon-line-plane). Cùng ý tưởng đó, dùng gần một điểm, cho nhiều hơn.

::: proposition prop:tcon-r-r2 (Tập mở của đường thẳng và của mặt phẳng)
Cho $n \ge 2$. Không có tập con mở khác rỗng nào của $\mathbb{R}$ đồng phôi với một tập con mở của $\mathbb{R}^n$.
:::

::: proof
Cho $U \subseteq \mathbb{R}$ mở và khác rỗng, và cho $h \colon U \to V$ là một phép đồng phôi lên một tập mở $V$ của $\mathbb{R}^n$. Lấy $p \in U$. Tập $V$ chứa một hình cầu mở $B$ quanh $h(p)$. Tập $W = h^{-1}(B)$ mở trong $U$, nên mở trong $\mathbb{R}$, và nó liên thông, vì là ảnh của $B$ qua ánh xạ liên tục $h^{-1}$. Vậy $W$ là một khoảng mở quanh $p$, và $W \setminus \{ p \}$ không liên thông. Ánh xạ $h$ thu hẹp thành một phép đồng phôi từ $W \setminus \{ p \}$ lên $B \setminus \{ h(p) \}$. Tập này liên thông đường theo lập luận của @ex:mcon-line-plane, nên nó liên thông, điều này sai.
:::

Vậy số chiều của một không gian gần một điểm có thể nhận ra bằng tính liên thông, ít nhất là sự khác nhau giữa $1$ và $n \ge 2$. Giữa $2$ và $3$, công cụ này không dùng được: bỏ đi một điểm hay hữu hạn điểm thì $\mathbb{R}^2$ và $\mathbb{R}^3$ vẫn liên thông. Nhóm cơ bản của G5 phân biệt chúng: trong mặt phẳng, một vòng quanh điểm bị bỏ đi không co được về một điểm, còn trong không gian thì co được.

Với các không gian tạo từ các cung, ta có thể đếm. Với mỗi $k$, đếm các điểm $p$ sao cho $X \setminus \{ p \}$ có đúng $k$ thành phần liên thông. Một phép đồng phôi giữ nguyên mỗi số này. @fig:tcon-cut-points đánh dấu các điểm của bốn không gian như thế. Đoạn thẳng có hai điểm với $k = 1$ và mọi điểm khác có $k = 2$. Chữ Y có một điểm với $k = 3$. Hình số tám có một điểm với $k = 2$, còn đường theta không có điểm cắt nào. Vậy không có hai không gian nào trong bốn không gian này đồng phôi với nhau.

::: figure fig:tcon-cut-points {fig=g1-tcon-cut-points width=1}
Bốn không gian tạo từ các cung, với số thành phần liên thông còn lại khi bỏ đi một điểm được đánh dấu: (a) một đoạn thẳng, (b) chữ Y, (c) hình số tám, (d) đường theta. Tại một điểm không được đánh dấu trên một cung của (b), (c) và (d), số đó là $2$, $1$ và $1$.
:::

Đường theta và đường tròn đều không có điểm cắt. Bỏ đi hai điểm: có một cặp điểm mà khi bỏ đi thì đường theta vẫn liên thông, còn mỗi cặp điểm đều tách đường tròn (@exr:tcon-interval-square).

::: check chk:tcon-invariants
1. Chứng tỏ rằng $[0, 1)$ và $(0, 1)$ không đồng phôi.
2. Chứng tỏ rằng các chữ L và O không đồng phôi.
3. Chứng tỏ rằng $\mathbb{R}$ và $[0, 1]$ không đồng phôi.
:::
