---
title: "Các tập ngoại lệ có độ đo không"
source: content/N20-geometric-measure-theory/02-lipschitz-functions/08-lipf-null-sets.md
source_hash: "fc4aca3c"
translator: agent
reviewed_by: ""
---

Định lý Rademacher cho một tập có độ đo không và không nói gì về nó. Có phải mọi tập có độ đo không đều nằm trong một tập như vậy không? Trên đường thẳng thì đúng. Với số chiều cao hơn, điều đó phụ thuộc vào số tọa độ của ánh xạ.

## Đường thẳng

Không thể có một điểm góc tại mỗi điểm của một tập có độ đo không: một hàm trên đường thẳng có không quá một số đếm được các điểm góc. Mẹo là cho các độ dốc dao động giữa $1$ và $-1$ ở các tỉ lệ ngày càng nhỏ quanh mỗi điểm. @fig:lipf-null cho thấy ba tỉ lệ đầu tiên với tập Cantor.

::: proposition prop:lipf-null-line (Mọi tập có độ đo không của đường thẳng)
Cho $\mathcal{N} \subset \mathbb{R}$ là một tập bất kỳ có độ đo $0$. Có một hàm $f \colon \mathbb{R} \to \mathbb{R}$ có hằng số $1$ và không khả vi tại bất kỳ điểm nào của $\mathcal{N}$.
:::

::: proof
*Một xích các tập mở.* Có các tập mở $G_1 \supseteq G_2 \supseteq \dots$ chứa $\mathcal{N}$, có $|G_1| \le 2$ và có tính chất sau với mỗi $k$. Nếu $I$ là một thành phần liên thông của $G_k$, tức một khoảng mở, thì
$$ |G_{k+1} \cap I| \le \tfrac14 |I| . $$ {#eq:lipf-null-chain}
Ta tìm được $G_1$ vì $\mathcal{N}$ có độ đo ngoài $0$. Cho trước $G_k$, với mỗi thành phần liên thông $I$ của nó (có một số đếm được), hãy chọn một tập mở $G_I$ thỏa mãn $\mathcal{N} \cap I \subseteq G_I \subseteq I$ và $|G_I| \le \frac14 |I|$. Cho $G_{k+1}$ là hợp của các tập $G_I$. Khi đó $|G_k| \le 2 \cdot 4^{1-k}$, nên $\bigcap_k G_k$ là một tập có độ đo không.

*Hàm số.* Đặt $h = (-1)^k$ trên $G_k \setminus G_{k+1}$ với mỗi $k \ge 1$, và $h = 0$ tại mọi điểm khác. Khi đó $h$ là một hàm Borel với $|h| \le 1$. Hàm $f(x) = \int_0^x h(s) \, ds$ có hằng số $1$.

*Các độ dốc.* Cho $x \in \mathcal{N}$. Với mỗi $k$, cho $I_k = (a_k, b_k)$ là thành phần liên thông của $G_k$ chứa $x$. Ta có $h = (-1)^k$ trên $I_k \setminus G_{k+1}$, và $|h - (-1)^k| \le 2$ trên $I_k \cap G_{k+1}$. Vậy @eq:lipf-null-chain cho
$$ \Big| \frac{f(b_k) - f(a_k)}{b_k - a_k} - (-1)^k \Big| \le \frac{2 \, |I_k \cap G_{k+1}|}{|I_k|} \le \frac12 . $$ {#eq:lipf-null-slopes}
Độ dốc của $f$ trên $I_k$ không nhỏ hơn $\frac12$ với $k$ chẵn và không lớn hơn $-\frac12$ với $k$ lẻ. Các độ dài thỏa mãn $|I_k| \le |G_k| \le 2 \cdot 4^{1-k}$, nên chúng tiến tới $0$.

*Không có đạo hàm.* Giả sử $f$ khả vi tại $x$. Vì $a_k < x < b_k$, độ dốc trên $I_k$ là một trung bình của hai thương tại $x$:
$$ \frac{f(b_k) - f(a_k)}{b_k - a_k} = \frac{b_k - x}{b_k - a_k} \cdot \frac{f(b_k) - f(x)}{b_k - x} + \frac{x - a_k}{b_k - a_k} \cdot \frac{f(x) - f(a_k)}{x - a_k} . $$
Cả hai thương tiến tới $f'(x)$ khi $k \to \infty$, nên các độ dốc trên $I_k$ tiến tới $f'(x)$. Nhưng chúng không hội tụ, theo @eq:lipf-null-slopes.
:::

::: figure fig:lipf-null {fig=n20-lipf-null width=0.95}
Cách dựng với tập Cantor. (a) Các tập mở $G_1 \supset G_2 \supset G_3$ quanh nó. Tập $G_1$ là một khoảng, $G_2$ có $16$ khoảng và $G_3$ có $256$ khoảng; trong mỗi khoảng của $G_k$, tập tiếp theo chiếm ít hơn một phần tư độ dài. (b) Hàm $f$ từ ba tập đầu tiên. Nó giảm với độ dốc $-1$ trên $G_1 \setminus G_2$ và tăng với độ dốc $1$ trên $G_2 \setminus G_3$. Khung cho thấy một bước được phóng to.
:::

Đối với các độ đo, điều này có một hệ quả. Cho $\mu$ là một độ đo Borel trên đường thẳng, hữu hạn trên các tập compact. Giả sử mọi hàm Lipschitz $f \colon \mathbb{R} \to \mathbb{R}$ khả vi tại $\mu$-hầu hết mọi điểm. Khi đó $\mu(\mathcal{N}) = 0$ với mọi tập Borel có độ đo không $\mathcal{N}$, vì nếu không thì hàm của mệnh đề là một phản ví dụ. Vậy $\mu$ có một mật độ đối với độ đo Lebesgue.

## Số chiều cao hơn

Phần còn lại của mục này phát biểu các kết quả không kèm chứng minh, và không chứng minh nào về sau dùng chúng.

Với số chiều $n \ge 2$, nửa thứ nhất của bức tranh thay đổi. Có một tập có độ đo $0$ trong $\mathbb{R}^n$ chứa một điểm khả vi của mọi hàm Lipschitz $f \colon \mathbb{R}^n \to \mathbb{R}$. Đây là một kết quả của Preiss [@preiss1990]. Nếu một tập có độ đo không là giao đếm được của các tập mở và chứa mỗi đường thẳng qua hai điểm khác nhau có tọa độ hữu tỉ, thì nó có tính chất này [@preisspeight2015]. Vậy mệnh đề sai với các hàm thực hai biến.

Preiss và Speight chứng minh điều sau đây cho mỗi $n > 1$. Có một tập có độ đo không trong $\mathbb{R}^n$ chứa một điểm khả vi của mọi ánh xạ Lipschitz $f \colon \mathbb{R}^n \to \mathbb{R}^{n-1}$ [@preisspeight2015]. Vậy $n - 1$ tọa độ là quá ít. Với $n$ tọa độ trở lên, họ dẫn các kết quả đã được thông báo đi theo hướng ngược lại. Theo các kết quả đó, khi ấy mọi tập có độ đo không của $\mathbb{R}^n$ đều nằm trong tập xấu của một ánh xạ Lipschitz nào đó.

Khẳng định về các độ đo vẫn đúng với mọi số chiều. De Philippis và Rindler chứng minh điều sau đây [@dephilippisrindler2016, Theorem 1.14]. Cho $\mu$ là một độ đo Radon dương trên $\mathbb{R}^n$ sao cho mọi hàm Lipschitz $f \colon \mathbb{R}^n \to \mathbb{R}$ khả vi tại $\mu$-hầu hết mọi điểm. Khi đó $\mu$ liên tục tuyệt đối đối với độ đo Lebesgue.

Chẳng hạn, cho $\mu$ là độ dài trên trục $\{x_2 = 0\}$ trong $\mathbb{R}^2$. Hàm $|x_2|$ có hằng số $1$, và nó không khả vi tại bất kỳ điểm nào của trục đó. Ở Chương 4 ta dùng một đạo hàm chỉ xét dọc theo tiếp tuyến của một tập.

::: check chk:lipf-null-sets
1. Vì sao chứng minh dùng $\frac14$ trong @eq:lipf-null-chain? Có phải $\frac12$ là đủ không?
2. Trong cách dựng này, $f$ là gì nếu $\mathcal{N}$ rỗng và $G_1$ rỗng?
3. Cho $\mathcal{N} = \mathbb{Q} \cap [0, 1]$. Hãy so sánh với hàm của @ex:lipf-sum: tại một điểm của $\mathcal{N}$, các tỉ sai phân làm gì trong mỗi trường hợp?
:::
