---
title: Nghịch lý Russell
source: content/F1-proofs/04-sets/07-russell-paradox.md
source_hash: "4d1525ca"
translator: agent
reviewed_by: ""
---

Trong chương này, ta đã tạo ra các tập hợp ở dạng $\{x \in A \mid P(x)\}$, luôn bên trong một tập hợp $A$ đã có từ trước. Vì sao không bỏ $A$ đi và tạo ra $\{x \mid P(x)\}$, tập hợp mọi đối tượng có tính chất $P$? Gottlob Frege đã xây nền tảng toán học của ông trên quy tắc này. Năm 1901, Bertrand Russell phát hiện ra rằng quy tắc này dẫn tới một mâu thuẫn, và ông báo cho Frege trong một lá thư vào tháng 6 năm 1902.

## Lập luận

Phần lớn các tập hợp không là phần tử của chính chúng. Tập hợp $\{1, 2\}$ không là phần tử của $\{1, 2\}$, vì các phần tử của nó là các số. Nhưng nếu mọi bộ sưu tập đều là tập hợp, thì sẽ có một tập hợp của mọi tập hợp, và nó sẽ là một phần tử của chính nó. Vậy tính chất “$x \notin x$” là có nghĩa, và Russell đặt câu hỏi về bộ sưu tập các tập hợp có tính chất này:
$$ R = \{x \mid x \notin x\} . $$
$R$ có là phần tử của $R$ không? Nếu $R \in R$, thì $R$ có tính chất của các phần tử của $R$, nên $R \notin R$. Nếu $R \notin R$, thì $R$ có tính chất đó, nên $R \in R$. Mỗi câu trả lời đều dẫn tới phủ định của chính nó.

::: theorem thm:russell (Nghịch lý Russell)
Không tồn tại tập hợp $R$ nào sao cho, với mỗi tập hợp $x$, $x \in R$ khi và chỉ khi $x \notin x$.
:::

::: proof
Giả sử tồn tại một tập hợp $R$ như vậy. Tính chất trên đúng với mỗi tập hợp $x$, nên nó đúng với $x = R$: $R \in R$ khi và chỉ khi $R \notin R$. Một mệnh đề có dạng “$P$ khi và chỉ khi không $P$” là sai, dù $P$ đúng hay sai. Đây là một mâu thuẫn, nên không tồn tại tập hợp nào như vậy.
:::

::: lean thm:russell
:::

Định lý này là một chứng minh bằng phản chứng thuộc loại ở Chương 3, và không có mẹo nào trong đó. Nghịch lý chỉ nằm ở sự trông đợi rằng mọi tính chất đều cho một tập hợp. Định lý nói rằng tính chất “$x \notin x$” không cho một tập hợp.

Có một câu chuyện với cùng logic đó. Một ngôi làng có một người thợ cạo, người cạo râu cho đúng những người đàn ông trong làng không tự cạo râu cho mình. Người thợ cạo có tự cạo râu cho mình không? Nếu có, thì anh ta không được cạo, và nếu không, thì anh ta phải cạo. Lối thoát cũng giống như trên: không ngôi làng nào có một người thợ cạo như vậy.

## Đường chéo

@fig:russell-table trình bày lập luận dưới dạng một bảng. Lấy một số tập hợp $s_1, s_2, s_3, \dots$, và viết số 1 ở hàng $i$ và cột $j$ khi $s_i \in s_j$, và số 0 khi không phải vậy. Khi đó cột $j$ liệt kê các phần tử của $s_j$. Đường chéo, nơi hàng và cột có cùng số thứ tự, cho biết những tập hợp nào là phần tử của chính chúng. Bộ sưu tập $R$ sẽ có cột mà ta nhận được khi đảo mỗi ô của đường chéo. Cột này khác cột $j$ ở hàng $j$, với mỗi $j$. Vậy $R$ không là tập hợp nào trong bảng, và điều này đúng với mọi bảng các tập hợp.

::: figure fig:russell-table {fig=f1-russell-table width=0.6}
Một bảng quan hệ thuộc: ô ở hàng $s_i$ và cột $s_j$ bằng 1 khi $s_i \in s_j$. Đường chéo (được đánh dấu) ghi lại những tập hợp nào là phần tử của chính chúng. Cột $R$ là đường chéo với 0 và 1 đổi chỗ cho nhau, nên nó khác mỗi cột $s_j$ ở hàng $s_j$.
:::

Cùng ý tưởng đường chéo đó xuất hiện lại ở Chương 10. Ở đó, định lý Cantor chỉ ra rằng không tồn tại hàm nào từ một tập hợp $A$ lên $\mathcal{P}(A)$, và chứng minh đảo một đường chéo theo cùng cách.

## Toán học tránh nghịch lý như thế nào

Có hai câu trả lời cho nghịch lý Russell đang được dùng, và cả hai đều có mặt trong cuốn sách này.

Câu trả lời thứ nhất là của Ernst Zermelo, năm 1908. Các tiên đề của ông cho phép $\{x \in A \mid P(x)\}$ với một tập hợp $A$ mà ta đã có, nhưng không cho phép $\{x \mid P(x)\}$. Quy tắc này là tiên đề tách: một tính chất có thể chọn ra các phần tử từ một tập hợp, nhưng không thể gom các đối tượng từ hư không. Các tiên đề khác sau đó cho biết những tập hợp nào tồn tại: tập rỗng, $\mathbb{N}$, hợp và tập lũy thừa của một tập hợp, và cứ thế. Với tiên đề tách, lập luận của Russell chứng minh một điều hữu ích: với mỗi tập hợp $A$, tập hợp $\{x \in A \mid x \notin x\}$ không là phần tử của $A$. Vậy không có tập hợp nào chứa mọi tập hợp (@exr:sets-no-universal-set).

Câu trả lời thứ hai là lý thuyết kiểu, do chính Russell đề xuất năm 1908. Mỗi đối tượng có một kiểu, chẳng hạn “số tự nhiên”, “số thực” hoặc “tập hợp các số tự nhiên”, và một tập hợp có kiểu “tập hợp các phần tử kiểu $T$” chỉ chứa các đối tượng có kiểu $T$. Khi đó $x \in x$ không phải là một mệnh đề sai mà là một mệnh đề không viết ra được, vì kiểu của $x$ không thể vừa là $T$ vừa là “tập hợp các phần tử kiểu $T$”. Lean, trợ lý chứng minh của cuốn sách này, làm việc trong một lý thuyết kiểu. Ở đó, một tập hợp các số tự nhiên có kiểu `Set ℕ`, và nó cũng chính là một tính chất của các số tự nhiên.

Trong thực hành, cả hai câu trả lời đều phù hợp với thói quen của chương này. Mỗi tập hợp mà ta dựng đều nằm bên trong một tập hợp đã có từ trước: một tập hợp số nằm trong $\mathbb{R}$, một tập hợp các cặp nằm trong $A \times B$, một tập hợp các tập con nằm trong $\mathcal{P}(A)$. Khi đó không nghịch lý nào có thể nảy sinh. Tập sách về logic và nền tảng của toán học quay lại với các tiên đề của Zermelo và lý thuyết kiểu một cách chi tiết.

::: check chk:sets-russell
1. Trong bảng của @fig:russell-table, $s_2 \in s_2$ có đúng không? $s_2$ có là phần tử của bộ sưu tập $R$ không?
2. Cho $A = \{\varnothing, \{\varnothing\}\}$. Tìm $\{x \in A \mid x \notin x\}$ và kiểm tra rằng nó không là phần tử của $A$.
3. Giả sử người thợ cạo trong câu chuyện là một phụ nữ, và quy tắc chỉ nói về những người đàn ông trong làng. Vì sao bây giờ không còn mâu thuẫn?
:::
