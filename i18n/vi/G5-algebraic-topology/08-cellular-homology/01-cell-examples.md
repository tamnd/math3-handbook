---
title: "Các ô cho ra xích"
source: content/G5-algebraic-topology/08-cellular-homology/01-cell-examples.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Các xích kỳ dị của Chương 6 được định nghĩa cho mọi không gian, và đó là sức mạnh của chúng. Đó cũng là lý do chúng vô dụng cho việc tính toán. Nhóm $C_2(S^2)$ là tự do trên mọi ánh xạ liên tục $\Delta^2 \to S^2$, một tập có nhiều phần tử hơn $\mathbb{R}$. Tính bất biến đồng luân, định lý cắt bỏ và các dãy khớp dài của Chương 7 tính được $H_n(S^n)$ mà không bao giờ phải viết ra một chu trình kỳ dị. Nhưng chúng chưa cho một danh sách hữu hạn các số mà từ đó ta đọc ra được đồng điều của một không gian cho trước.

Đồng điều đơn hình thì cho một danh sách như vậy. Khối hai mươi mặt trong @fig:cell-opening là một phức đơn hình có không gian đồng phôi với $S^2$, qua phép chiếu xuyên tâm từ tâm của nó. Các nhóm xích của nó là $\mathbb{Z}^{12}$, $\mathbb{Z}^{30}$ và $\mathbb{Z}^{20}$, và các ma trận biên của nó có cỡ $12 \times 30$ và $30 \times 20$. Theo @thm:shom-snf-homology và @thm:shom-simplicial-singular, các dạng chuẩn Smith của hai ma trận này cho $H_0 \cong \mathbb{Z}$, $H_1 = 0$ và $H_2 \cong \mathbb{Z}$. Chương trình của Chương 6 làm việc này trong chốc lát, nhưng bằng tay thì đó là một phép tính dài.

Hình thứ hai trong @fig:cell-opening có một ô $0$ chiều $v$ và một ô $2$ chiều. Giả sử các xích của một phức CW là tự do trên các ô của nó, với một biên mà ta tính được. Ở đây các nhóm sẽ là $\mathbb{Z}$ ở bậc $0$ và $2$ và là $0$ ở bậc $1$. Mọi ánh xạ biên sẽ đi ra từ hoặc đi vào nhóm $0$, nên nó bằng $0$, và đồng điều sẽ là $\mathbb{Z}$, $0$, $\mathbb{Z}$ mà không cần làm gì cả. Chương này chứng tỏ rằng điều đó là đúng. Nhóm xích tế bào ở bậc $k$ là tự do trên các ô $k$ chiều, và đồng điều của phức xích tế bào là đồng điều kỳ dị của không gian.

Biên của một ô cần được xử lý cẩn thận. Lấy mặt phẳng xạ ảnh, với một ô trong mỗi số chiều $0$, $1$ và $2$ (@prop:cw-projective). Khung $1$ chiều của nó là một đường tròn $a$ đi qua điểm $v$, và biên của ô $2$ chiều chạy hai vòng quanh $a$ theo cùng một hướng, như từ $a a$ cho biết. Biên tế bào của ô $2$ chiều là $2 a$, và biên của $a$ là $v - v = 0$. Vậy phức là
$$ 0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0 , $$
và đồng điều của nó là $\mathbb{Z}$ ở bậc $0$, $\mathbb{Z}/2$ ở bậc $1$ và $0$ ở bậc $2$. Đây là các nhóm của @prop:shom-rp2, ở đó được tìm ra từ hai tam giác.

Mặt xuyến có một đỉnh $v$, hai cạnh $a$ và $b$ và một ô $2$ chiều, được dán dọc theo từ $a b a^{-1} b^{-1}$. Biên của ô $2$ chiều chạy qua $a$ một lần theo chiều thuận và một lần theo chiều ngược, nên hệ số của $a$ là $1 - 1 = 0$, và điều tương tự đúng với $b$. Mọi biên đều bằng $0$, và đồng điều là $\mathbb{Z}$, $\mathbb{Z}^2$, $\mathbb{Z}$, như với mặt xuyến có $7$ đỉnh của Chương 6 với $7$, $21$ và $14$ đơn hình của nó. Chai Klein có từ $a b a b^{-1}$. Chữ cái $a$ xuất hiện hai lần theo chiều thuận còn $b$ mỗi chiều một lần, nên biên của ô $2$ chiều là $2 a$, và $H_1 \cong \mathbb{Z} \oplus \mathbb{Z}/2$.

Trong các ví dụ này, hệ số của một cạnh trong biên của một ô $2$ chiều đếm số lần vòng dán chạy qua cạnh đó, có tính dấu theo hướng. Với một ô có số chiều cao hơn, được dán dọc theo một ánh xạ $S^{k-1} \to X^{k-1}$, phép đếm tương tự chính là bậc của một ánh xạ giữa các mặt cầu. Bậc là chủ đề của @sec:cell-degree, và công thức biên tế bào @thm:cell-boundary-formula làm cho phép đếm này chính xác.

Phép đếm đan dấu các ô là nửa còn lại của câu chuyện. Với khối hai mươi mặt, nó là $12 - 30 + 20 = 2$, và với mặt cầu có hai ô, nó là $1 - 0 + 1 = 2$. Với mặt phẳng xạ ảnh, nó là $1 - 1 + 1 = 1$, và với mặt xuyến và chai Klein, nó là $1 - 2 + 1 = 0$. Trong mỗi trường hợp, nó là tổng đan dấu các hạng của các nhóm đồng điều. @thm:cell-euler-invariance chứng minh điều này cho mọi phức CW hữu hạn. Khi đó phép đếm chỉ phụ thuộc vào không gian, và thậm chí chỉ phụ thuộc vào kiểu đồng luân của nó.

Các ô không duy nhất, và phức tế bào không phải là một bất biến. Mặt cầu $S^2$ có cấu trúc ô với hai ô, có khối hai mươi mặt, và có cấu trúc của @fig:cw-sphere-cells với hai ô trong mỗi số chiều. Các phức tế bào của chúng khác nhau, và chỉ có đồng điều của chúng là như nhau.

::: check chk:cell-examples
1. Hãy đếm các đỉnh, cạnh và mặt của hình lập phương, và kiểm tra rằng tổng đan dấu bằng $2$.
2. Mặt $N_3$ có một đỉnh, ba cạnh $a_1$, $a_2$, $a_3$ và một ô $2$ chiều với từ $a_1 a_1 a_2 a_2 a_3 a_3$. Hãy tìm biên tế bào của ô $2$ chiều và nhóm $H_1(N_3)$.
3. Tổng nêm $S^1 \vee S^1 \vee S^2$ có một ô $0$ chiều, hai ô $1$ chiều và một ô $2$ chiều, được dán vào điểm. Hãy chứng tỏ rằng phức tế bào của nó giống như của mặt xuyến. Hai không gian này có tương đương đồng luân không?
:::
