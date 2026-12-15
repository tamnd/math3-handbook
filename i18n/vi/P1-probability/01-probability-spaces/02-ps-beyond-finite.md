---
title: Vì sao hữu hạn là chưa đủ
source: content/P1-probability/01-probability-spaces/02-ps-beyond-finite.md
source_hash: "d67716ac"
translator: agent
reviewed_by: ""
---

Ba phép thử sau cho thấy mô hình hữu hạn dừng lại ở đâu. Mỗi phép thử đều dễ mô tả, và mỗi phép thử đòi hỏi một quy tắc mới.

## Tung đến khi ra mặt ngửa đầu tiên

Tung một đồng xu cân đối cho đến khi ra mặt ngửa đầu tiên. Kết cục là số thứ tự $n$ của lần tung ra mặt ngửa đầu tiên, nên $\Omega = \{1, 2, 3, \ldots\}$. Mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$ khi $n - 1$ lần tung đầu ra mặt sấp và lần tung thứ $n$ ra mặt ngửa. Trong mô hình hữu hạn của $n$ lần tung, kết cục này là từ $T \cdots T H$ với $n - 1$ chữ $T$, và nó có xác suất $2^{-n}$. Vậy ta muốn
$$ \mathbb{P}(\{n\}) = 2^{-n} \quad \text{với } n = 1, 2, 3, \ldots $$
Theo chuỗi hình học của môn giải tích, tổng các số này bằng 1: $\frac12 + \frac14 + \frac18 + \cdots = 1$.

Bây giờ hãy hỏi: khả năng mặt ngửa đầu tiên xuất hiện ở một lần tung chẵn là bao nhiêu? Biến cố này là $E = \{2, 4, 6, \ldots\}$, hợp vô hạn của các biến cố rời nhau $\{2\}, \{4\}, \{6\}, \ldots$. Câu trả lời tự nhiên là tổng
$$ \mathbb{P}(E) = \frac14 + \frac{1}{16} + \frac{1}{64} + \cdots = \frac{1/4}{1 - 1/4} = \frac13 . $$
Quy tắc “xác suất của một hợp rời nhau bằng tổng các xác suất” cho hai tập suy ra, bằng quy nạp, quy tắc đó cho hữu hạn tập. Nó không nói gì về vô hạn tập. Vì vậy mô hình cần quy tắc cho một họ đếm được các biến cố rời nhau như một tiên đề. Đó là tiên đề cộng tính đếm được ở @sec:ps-axioms.

## Vô hạn lần tung

Tung một đồng xu cân đối vô hạn lần. Một kết cục là một dãy vô hạn các chữ cái, chẳng hạn $HTTHHTH\ldots$, nên $\Omega = \{H, T\}^{\mathbb{N}}$. @fig:ps-coin-tree vẽ $\Omega$ thành một cây nhị phân vô hạn: mỗi lần tung tách mỗi nhánh làm hai, và một kết cục là một đường đi xuống mãi mãi.

::: figure fig:ps-coin-tree {fig=p1-coin-tree-infinite width=0.85}
Bốn lần tung đầu của một dãy vô hạn lần tung đồng xu, dưới dạng một cây nhị phân. Mỗi tầng là một lần tung, và mỗi nhánh tách thành $H$ và $T$. Đường đi $TTHT$ được tô màu nhấn. Mỗi đường đi trong 16 đường đi độ dài 4 có xác suất $\frac{1}{16}$, và một đường đi vô hạn nằm trong các đường đi ở mọi độ dài.
:::

Tập $\Omega$ này không đếm được. Ta chứng minh bằng lập luận đường chéo, chính lập luận cho thấy $\mathbb{R}$ không đếm được (@thm:reals-uncountable). Giả sử $\omega^{(1)}, \omega^{(2)}, \ldots$ là một danh sách các dãy. Xây dựng dãy $\eta$ có chữ cái thứ $k$ là chữ cái khác với chữ cái thứ $k$ của $\omega^{(k)}$. Khi đó $\eta$ khác mỗi $\omega^{(k)}$ ở vị trí $k$, nên $\eta$ không có trong danh sách.

Khả năng của một kết cục cho trước $\omega$ là bao nhiêu? Kết cục $\omega$ nằm trong biến cố “$n$ lần tung đầu trùng với $\omega$”, biến cố này có xác suất $2^{-n}$. Vậy $\mathbb{P}(\{\omega\}) \le 2^{-n}$ với mọi $n$, và do đó $\mathbb{P}(\{\omega\}) = 0$. Mọi kết cục đều có xác suất 0, thế nhưng vẫn có một kết cục nào đó xảy ra. Vì vậy xác suất của một biến cố không thể là tổng các xác suất của các kết cục của nó. Công thức của mô hình hữu hạn, cộng các trọng số lại, ở đây thất bại hoàn toàn.

## Phi tiêu trên một hình vuông

Ném một mũi phi tiêu vào hình vuông đơn vị $\Omega = [0, 1] \times [0, 1]$ sao cho không có miền nào được ưu tiên. Một mô hình công bằng nói rằng khả năng của một miền $D$ là diện tích của nó. Trong @fig:ps-dart, miền này là một hình tròn bán kính $0.3$, có diện tích $\pi \cdot 0.09 \approx 0.28$. Trong 400 mũi phi tiêu mô phỏng trên hình, có 105 mũi rơi vào hình tròn, một tỉ lệ khoảng $0.26$.

::: figure fig:ps-dart {fig=p1-dart-board width=0.9}
Một điểm đều trong hình vuông đơn vị. (a) 400 mũi phi tiêu ngẫu nhiên; xác suất của hình tròn $D$ là diện tích của nó, khoảng $0.28$, và khoảng tỉ lệ đó các mũi phi tiêu rơi vào $D$. (b) Một điểm đơn lẻ $\omega$ nằm trong một hình vuông nhỏ cạnh $\varepsilon$, nên xác suất của nó không vượt quá $\varepsilon^2$ với mọi $\varepsilon > 0$, và do đó bằng 0.
:::

Một lần nữa, mỗi điểm đơn lẻ có xác suất 0: một điểm $\omega$ nằm trong một hình vuông nhỏ cạnh $\varepsilon$, có diện tích $\varepsilon^2$, và $\varepsilon$ có thể nhỏ tùy ý. Nhưng diện tích của một hình tròn thì dương. Xác suất gắn với các miền, không gắn với các điểm.

## Các ví dụ dạy ta điều gì

Ba ví dụ cho ta ba bài học.

1. Ta cần tính cộng tính cho một họ đếm được các biến cố rời nhau, không chỉ cho hai biến cố.
2. Trên một $\Omega$ không đếm được, xác suất của một biến cố không phải là một tổng trên các kết cục của nó. Nó phải là một hàm trên các tập, được cho trực tiếp.
3. Một hàm như “diện tích” dùng tốt cho hình tròn, hình chữ nhật và các tập mà ta xây dựng từ chúng. @sec:ps-vitali cho thấy một hàm như thế không thể dùng được cho mọi tập con, ngay cả với độ dài trên $[0, 1)$.

Vậy mô hình gán xác suất cho một họ các tập con của $\Omega$, và họ này phải đóng với các phép toán mà ta dùng: phép lấy phần bù và hợp đếm được. Mục sau làm cho điều này chính xác.

::: example ex:ps-never-head (Khả năng không bao giờ ra mặt ngửa)
Trong dãy vô hạn lần tung, gọi $N$ là biến cố “không lần tung nào ra mặt ngửa”. Nó nằm trong biến cố “$n$ lần tung đầu đều ra mặt sấp”, biến cố này có xác suất $2^{-n}$. Vậy $\mathbb{P}(N) \le 2^{-n}$ với mọi $n$, và $\mathbb{P}(N) = 0$. Biến cố $N$ không rỗng: dãy $TTT\ldots$ nằm trong nó. Vậy về nguyên tắc, một biến cố có xác suất 0 vẫn có thể xảy ra.
:::

::: pitfall pit:ps-zero-impossible (Xác suất 0 không có nghĩa là không thể)
Trong một mô hình hữu hạn với các trọng số dương, $\mathbb{P}(A) = 0$ nghĩa là $A = \varnothing$. Trong mô hình phi tiêu, mỗi điểm có xác suất 0, nhưng phi tiêu vẫn trúng một điểm nào đó. Vì vậy, khi $\Omega$ vô hạn, “xác suất 0” và “không thể” là hai điều khác nhau. Tương tự, xác suất 1 không có nghĩa là “chắc chắn”: ta nói “hầu chắc chắn”.
:::

::: check chk:ps-beyond-finite
1. Với các trọng số $2^{-n}$, xác suất để mặt ngửa đầu tiên xuất hiện sau lần tung thứ 3 là bao nhiêu?
2. Vì sao trong mô hình phi tiêu ta không thể định nghĩa $\mathbb{P}(A)$ là $\sum_{\omega \in A} \mathbb{P}(\{\omega\})$?
3. Trong mô hình phi tiêu, xác suất để phi tiêu rơi trên đường chéo $\{(x, x) : 0 \le x \le 1\}$ là bao nhiêu? Hãy giải thích bằng các hình chữ nhật nhỏ.
:::
