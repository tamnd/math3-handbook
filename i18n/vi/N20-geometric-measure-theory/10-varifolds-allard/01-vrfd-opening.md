---
title: "Một mặt không có định hướng"
source: content/N20-geometric-measure-theory/10-varifolds-allard/01-vrfd-opening.md
source_hash: "65481c9e"
translator: agent
reviewed_by: ""
---

Ba thị trấn nằm ở các đỉnh của một tam giác. Các con đường từ ba thị trấn gặp nhau tại một điểm $p$ ở bên trong. Điểm $p$ phải nằm ở đâu để tổng độ dài các con đường là nhỏ nhất? Cho $a_1, a_2, a_3$ là các thị trấn và cho $u_i = \frac{a_i - p}{|a_i - p|}$ là vectơ đơn vị từ $p$ tới $a_i$. Nếu $p$ chuyển động với vận tốc $v$ thì độ dài $|a_i - p|$ thay đổi với tốc độ $-u_i \cdot v$. Vậy tổng độ dài thay đổi với tốc độ
$$ - (u_1 + u_2 + u_3) \cdot v . $$ {#eq:vrfd-three-rate}
Tại điểm tốt nhất, đại lượng này bằng $0$ với mọi $v$. Ba vectơ đơn vị có tổng $0$ khi và chỉ khi các góc giữa chúng là $120°$ (@exr:vrfd-lean). Đây là hình (a) trong @fig:vrfd-opening.

::: example ex:vrfd-junctions (Ba đoạn thẳng và bốn đoạn thẳng)
*Ba đoạn thẳng.* Hàm $p \mapsto \sum_i |a_i - p|$ là lồi, vì mỗi số hạng đều lồi. Vậy một điểm mà tại đó đạo hàm bằng $0$ là một cực tiểu. Sự cân bằng của ba vectơ đơn vị tìm ra hình sao ngắn nhất.

*Bốn đoạn thẳng.* Hai đường chéo của hình vuông đơn vị cắt nhau theo góc vuông. Bốn vectơ đơn vị tại tâm có tổng $0$, nên tâm cũng cân bằng, và nó cho hình sao ngắn nhất với bốn đầu mút. Độ dài là $2\sqrt2 = 2.8284$. Nhưng hình sao không phải là cách duy nhất để nối bốn điểm. Mạng (c) trong @fig:vrfd-opening có hai điểm nối ba, mỗi điểm với các góc $120°$, và đoạn thẳng ở giữa song song với hai cạnh của hình vuông. Một đoạn thẳng nghiêng có bề rộng theo phương ngang $\frac{1}{2\sqrt3}$ và độ dài $\frac{1}{\sqrt3}$. Vậy độ dài của mạng là
$$ 4 \cdot \frac{1}{\sqrt3} + \Big( 1 - 2 \cdot \frac{1}{2 \sqrt3} \Big) = 1 + \sqrt3 = 2.7321 . $$ {#eq:vrfd-square-network}
Nó ngắn hơn hai đường chéo.
:::

Vậy sự cân bằng là một điều kiện bậc nhất. Nó nói rằng một chuyển động trơn nhỏ của cả không gian không làm thay đổi độ dài ở bậc nhất. Một chuyển động không thể tách một điểm có bốn đoạn thẳng thành hai điểm có ba đoạn thẳng.

Trong không gian, cứ ba tấm của một màng xà phòng gặp nhau dọc theo một cạnh, với các góc $120°$. Năm 1873, Plateau mô tả điều này từ các thí nghiệm [@plateau1873]. Một thế kỷ sau, Taylor chứng minh nó cho một lớp các tập có diện tích nhỏ nhất [@taylor1976]. Ta muốn một lý thuyết nhận các mặt này làm đối tượng.

## Độ đo nào mô tả được nó?

Các tập có chu vi hữu hạn thì không. Giả sử một tập $E$ trong một hình tròn có biên là ba đoạn thẳng của (a). Hãy đi một vòng quanh điểm nối ba trên một đường tròn nhỏ. Đường tròn cắt biên ba lần, và ở mỗi lần cắt nó đi từ $E$ sang phần bù hoặc ngược lại. Sau ba lần đổi, ta ở phía bên kia của biên so với lúc đầu, mặc dù ta ở cùng một điểm. Vậy không có tập nào như thế.

Các dòng nhìn thấy định hướng. Cho mỗi đoạn thẳng một hướng và số bội $1$. Trong biên của tổng, điểm nối ba có hệ số $\pm 1 \pm 1 \pm 1$. Đây là một số lẻ, nên nó khác $0$. Hình này có biên tại một điểm mà màng không kết thúc ở đó.

Độ đo $\mathcal{H}^1$ trên ba đoạn thẳng không cần định hướng. Nhưng nếu chỉ giữ lại độ đo này, ta mất đi một điều khi lấy giới hạn, như mục sau cho thấy với một đường răng cưa. Cách khắc phục là giữ tiếp tuyến tại mỗi điểm như một phần của dữ liệu. Điều này cho một độ đo trên các cặp: một điểm và một đường thẳng qua $0$ không có hướng.

::: check chk:vrfd-opening
1. Năm vectơ đơn vị trong mặt phẳng chỉ tới các đỉnh của một ngũ giác đều. Hình sao gồm năm đoạn thẳng có cân bằng không? Bạn có đoán được nó có phải là mạng ngắn nhất không?
2. Ba đoạn thẳng gặp nhau tại $p$ với các góc $90°$, $135°$ và $135°$. Một chuyển động nhỏ của $p$ theo hướng nào làm tổng độ dài nhỏ đi?
3. Vì sao lập luận với đường tròn nhỏ không loại trừ hai đường chéo của một hình vuông?
:::
