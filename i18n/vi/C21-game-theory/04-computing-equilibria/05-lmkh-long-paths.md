---
title: "Các đường đi dài"
source: content/C21-game-theory/04-computing-equilibria/05-lmkh-long-paths.md
source_hash: "64f79297"
translator: agent
reviewed_by: ""
---

@thm:lmkh-lemke-howson chỉ chặn độ dài của một đường đi bằng số cặp đỉnh, và số này có thể tăng theo hàm mũ của $m + n$. Trong các ví dụ của @sec:lmkh-algorithm, mọi đường đi đều ngắn. Savani và von Stengel đã chứng tỏ rằng điều này không phải là quy luật: có những trò chơi mà trong đó mọi đường đi đều dài, với mọi cách chọn nhãn bị bỏ [@savanivonstengel2006].

::: theorem thm:lmkh-savani-von-stengel (Savani và von Stengel, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Với mỗi số chẵn $d \ge 2$, có một trò chơi hai ma trận $d \times d$ không suy biến có đúng một cân bằng Nash, và dữ liệu của nó có cỡ đa thức theo $d$. Cân bằng đó có các giá đầy đủ, và với mọi nhãn $k \in [2d]$, đường đi Lemke-Howson từ $(0, 0)$ có ít nhất $c \varphi^{3d/4}$ bước, trong đó $\varphi = (1 + \sqrt 5)/2$ và $c > 0$ không phụ thuộc vào $d$ hay $k$.
:::

Định lý là Hệ quả 9 của bài báo, và Hệ quả 4 ở đó cho cân bằng duy nhất. Với $d$ lẻ, bài báo thêm cho mỗi người chơi một chiến lược bị trội ngặt vào trò chơi cỡ $d - 1$. Cách dựng lấy $P$ và $Q$ là các đa diện lồi xyclic đối ngẫu, có số chiều $d$ và có $2d$ mặt tối đa. Một đỉnh của một đa diện lồi như vậy được mã hóa bằng một xâu $2d$ bit, với một bit $1$ cho mỗi mặt tối đa chứa đỉnh đó. Điều kiện chẵn của Gale cho biết những xâu nào có $d$ bit $1$ là các đỉnh: mỗi khối tối đại có dạng $0 1 \cdots 1 0$ có độ dài chẵn. Các mặt tối đa của $P$ mang các nhãn $1, \dots, 2d$ theo thứ tự, và các mặt tối đa của $Q$ mang chúng với phần lớn các cặp kề nhau đổi chỗ cho nhau. Mỗi bước của đường đi lật hai bit, và bài báo theo dõi các xâu bit dọc theo các đường đi.

Các độ dài là các số Fibonacci. Cho $f_0 = 1$, $f_1 = 2$ và $f_{t + 1} = f_t + f_{t - 1}$, và cho $N(d, k)$ là độ dài của đường đi với nhãn bị bỏ $k$. Bài báo chứng minh rằng
$$ N(d, 1) = f_{3d/2} - 1 , $$
và đây là đường đi dài nhất. Với $d = 2, 4, 6$, công thức cho $4$, $20$ và $88$ bước. Các đường đi với nhãn bị bỏ $3d/2$ gần như là ngắn nhất, và độ dài của chúng là $4, 10, 16, 42, 68, 178$ với $d = 2, 4, \dots, 12$, tức là hai lần các số Fibonacci, cứ ba số thì bỏ đi một số [@savanivonstengel2006, Section 3]. Chúng tăng như căn bậc hai của các độ dài dài nhất. Với $d$ chia hết cho $4$, nhãn $d/2$ cho một đường đi ngắn hơn hai bước, như bài báo ghi chú ở đó. @fig:lmkh-long-path cho thấy cả hai độ dài.

::: figure fig:lmkh-long-path {fig=c21-lmkh-long-path width=0.7}
Độ dài của các đường đi Lemke-Howson trong các trò chơi của Savani và von Stengel, theo cỡ $d$, trên thang lôgarit. Các điểm ở trên là các đường đi dài nhất, $N(d, 1) = f_{3d/2} - 1$; các điểm ở dưới là các đường đi với nhãn bị bỏ $3d/2$. Cả hai tăng theo hàm mũ. Các số lấy từ Mục 3 của bài báo.
:::

Cân bằng duy nhất có các giá đầy đủ, nên phép liệt kê giá tìm ra nó nhanh nếu nó thử các giá lớn trước. Bài báo cũng đóng lối thoát này. Ở Mục 4, bài báo dựng các trò chơi cỡ $d \times 2d$ trong đó mọi đường đi Lemke-Howson vẫn dài theo hàm mũ. Trong các trò chơi này, phép liệt kê giá, với các cột theo một thứ tự ngẫu nhiên, trung bình kiểm tra một số giá tăng theo hàm mũ. Chưa biết phương pháp nào tìm được một cân bằng của mọi trò chơi hai ma trận trong thời gian đa thức. @sec:lmkh-ppad cho một lý do để nghĩ rằng không có phương pháp như vậy.

::: check chk:lmkh-long-paths
1. Tính $N(8, 1)$ theo công thức trong phần chính văn.
2. Trò chơi của @thm:lmkh-savani-von-stengel có một cân bằng. Vì sao @prop:lmkh-odd không mâu thuẫn với điều này?
3. Vì sao cân bằng duy nhất của định lý không làm cho trò chơi khó đối với phép liệt kê giá?
:::
