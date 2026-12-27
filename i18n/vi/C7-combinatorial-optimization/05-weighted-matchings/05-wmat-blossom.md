---
title: "Thuật toán Edmonds với các chi phí"
source: content/C7-combinatorial-optimization/05-weighted-matchings/05-wmat-blossom.md
source_hash: "a71f343b"
translator: agent
reviewed_by: ""
---

Phương pháp Hungary giữ các giá, chỉ xét các cặp chặt, và thay đổi các giá khi bị tắc. Thuật toán bông hoa tìm đường tăng trong một đồ thị bất kỳ và co các chu trình lẻ. Edmonds đã kết hợp hai cách này [@edmonds1965a]. Ta tìm cùng một lúc một cặp ghép hoàn hảo gồm các cạnh chặt, các hình tròn và các hào.

## Thuật toán biết những gì

Một *nút* là một đỉnh hoặc một bông hoa. Một *bông hoa* $B$ là một chu trình lẻ gồm ít nhất ba nút đôi một không có đỉnh chung, với một cạnh chặt của $G$ giữa mỗi hai nút kề nhau trên chu trình. Các nút trên chu trình cũng có thể là bông hoa. Ta viết $V(B)$ cho tập mọi đỉnh trong $B$. Đó là tổng của một số lẻ các số lẻ, nên $\lvert V(B) \rvert$ lẻ. Bông hoa có biến đối ngẫu $y_B = y_{V(B)}$, là bề rộng của hào của nó.

Lúc nào mỗi đỉnh cũng nằm trong đúng một nút *ngoài cùng*, tức là một nút không thuộc bông hoa nào lớn hơn. Thuật toán làm việc với đồ thị nhỏ có các đỉnh là các nút ngoài cùng. Nó giữ một cặp ghép $M$ trong đồ thị nhỏ này. Ba bất biến sau lúc nào cũng đúng:

- (I1) $y$ thỏa các ràng buộc của @eq:wmat-dual, và chỉ có $y_S > 0$ với các tập $S = V(B)$ của các bông hoa hiện có;
- (I2) các cạnh trên chu trình của mỗi bông hoa đều chặt;
- (I3) các cạnh của $M$ đều chặt.

Với các cạnh nằm trong một bông hoa, ta chưa quyết định cạnh nào thuộc cặp ghép. Việc này được quyết định khi bông hoa được mở ra. Giả sử cạnh của cặp ghép ở $B$ kết thúc tại nút $B_1$ trên chu trình. Các nút còn lại trên chu trình có số lượng chẵn và đứng thành một hàng. Vậy ta ghép nút thứ hai với nút thứ ba, nút thứ tư với nút thứ năm, và cứ thế, bằng các cạnh của chu trình. Rồi ta làm như vậy trong mỗi bông hoa được mở tiếp theo. Một cạnh từ bên ngoài có thể kết thúc tại bất kỳ đỉnh nào của $B$, và luôn có cách ghép hết các đỉnh còn lại.

Lúc bắt đầu chưa có bông hoa nào, $M$ rỗng, và mọi $y_v$ bằng một nửa chi phí nhỏ nhất. Vậy (I1) đúng, và ít nhất một cạnh là chặt.

## Thay đổi nghiệm đối ngẫu

Một pha phát triển các cây từ mọi nút ngoài cùng còn tự do. Mọi cạnh của các cây đều chặt. Như trong Mục 5.3, các nút của các cây là nút ngoài hoặc nút trong, các gốc là nút ngoài, và mỗi nút trong có đúng một con, là bạn cặp của nó. Ta gọi một nút là *vắng* nếu nó không nằm trong cây nào.

Khi không có cạnh chặt nào giúp được, ta lấy một số $\varepsilon \ge 0$ và thay đổi các biến của các nút ngoài cùng: $+\varepsilon$ cho mỗi nút ngoài, và $-\varepsilon$ cho mỗi nút trong. Với một đỉnh đơn lẻ $v$, đó là biến $y_v$, và với một bông hoa $B$, đó là $y_B$. Mọi biến ở bên trong các bông hoa giữ nguyên. Xem @fig:wmat-dual-change.

::: figure fig:wmat-dual-change {fig=c7-wmat-dual-change width=0.95}
Hai cây với dấu của các thay đổi. Các nút ngoài được tô, các nút trong để trắng, các cạnh đậm thuộc cặp ghép, và nút lớn là một bông hoa trong. Các cạnh nét đứt có thể giới hạn $\varepsilon$: cạnh 1 tới một nút nằm ngoài các cây, cạnh 2 giữa hai nút ngoài. Giới hạn thứ ba là bề rộng của hào của bông hoa trong.
:::

Độ hở của một cạnh thay đổi thế nào? Nếu hai đầu của nó nằm trong cùng một nút ngoài cùng thì không có gì thay đổi. Ngược lại, nó trả cho các biến của cả hai nút ngoài cùng. Bảng sau cho sự thay đổi của độ hở.

| hai đầu của cạnh | ngoài | trong | vắng |
| --- | --- | --- | --- |
| ngoài | $-2\varepsilon$ | 0 | $-\varepsilon$ |
| trong | 0 | $+2\varepsilon$ | $+\varepsilon$ |
| vắng | $-\varepsilon$ | $+\varepsilon$ | 0 |

Các cạnh của các cây nối nút ngoài với nút trong, nên chúng vẫn chặt. Các cạnh của $M$ nằm ngoài các cây không thay đổi. Vậy (I2) và (I3) vẫn đúng. Để có (I1), ta cần ba giới hạn:

1. $\varepsilon \le$ độ hở của mỗi cạnh giữa một nút ngoài và một nút vắng;
2. $\varepsilon \le$ một nửa độ hở của mỗi cạnh giữa hai nút ngoài khác nhau;
3. $\varepsilon \le y_B$ với mỗi bông hoa trong $B$, vì bề rộng của một con hào không âm.

Các đỉnh đơn lẻ không cho giới hạn nào, vì $y_v$ là tự do. Ta lấy $\varepsilon$ lớn nhất được phép. Nó có thể bằng 0. Khi đó một trong các giới hạn đạt tới, và ta làm được một điều mới.

## Bốn sự kiện

*Phát triển.* Một cạnh giữa một nút ngoài và một nút vắng $X$ là chặt. Khi đó $X$ trở thành nút trong, và bạn cặp của nó trở thành nút ngoài. Bạn cặp này tồn tại, vì các nút tự do đều là gốc.

*Co lại.* Một cạnh giữa hai nút ngoài của cùng một cây là chặt. Cùng với hai đường đi về phía gốc, nó khép lại một chu trình lẻ. Chu trình này trở thành một nút ngoài cùng mới, là một bông hoa có $y_B = 0$. Nó là nút ngoài, và nó thế chỗ của nút mà tại đó hai đường đi gặp nhau.

*Tăng.* Một cạnh giữa hai nút ngoài của hai cây khác nhau là chặt. Khi đó hai đường đi tới hai gốc và cạnh này tạo thành một đường tăng trong đồ thị nhỏ. Ta đổi các cạnh dọc theo nó, và pha kết thúc. Các bông hoa ở lại cùng với hào của chúng, còn mọi nhãn đều bị xóa.

*Mở ra.* Một bông hoa trong $B$ có $y_B = 0$. Hào của nó không còn nước, và ta mở nó ra. @fig:wmat-expand cho thấy cách làm. Cạnh tới nút cha kết thúc tại một nút $p$ trên chu trình, và cạnh của cặp ghép kết thúc tại một nút $q$. Các nút còn lại trên chu trình được ghép như đã mô tả ở trên. Một trong hai đường đi từ $p$ tới $q$ dọc theo chu trình có số cạnh chẵn. Đường này ở lại trong cây, và các nút của nó lần lượt là nút trong, nút ngoài, nút trong, và cứ thế tới $q$, là một nút trong. Các nút trên đường kia rời khỏi cây. Chúng là các nút vắng, và chúng được ghép thành từng cặp.

::: figure fig:wmat-expand {fig=c7-wmat-expand width=0.95}
Một bông hoa trong có năm nút, trước và sau khi được mở ra. Cạnh tới nút cha đi vào tại $p$, và cạnh của cặp ghép đi ra tại $q$. Các nút ngoài được tô, các nút trong để trắng, và hai nút xám có đường viền nét đứt rời khỏi cây thành một cặp đã ghép.
:::

Phương pháp Hungary không có bông hoa, nên không có sự kiện nào như thế.

::: algorithm alg:wmat-weighted-blossom (Cặp ghép hoàn hảo rẻ nhất) {lean="none: được các phép thử Go kiểm tra"}
1. đặt $y_v = \frac12 \min_e c_e$ cho mỗi đỉnh, hoặc 0 nếu không có cạnh nào; bắt đầu không có bông hoa nào và với $M = \emptyset$
2. khi còn một nút ngoài cùng tự do: bắt đầu một pha; mỗi nút ngoài cùng tự do là gốc của một cây và là nút ngoài, mọi nút khác là nút vắng
3. $\quad$ tìm $\varepsilon$ lớn nhất theo ba giới hạn; nếu không có giới hạn nào, trả về tập $A$ gồm mọi nút trong: không có cặp ghép hoàn hảo nào
4. $\quad$ cộng $\varepsilon$ ở mỗi nút ngoài, và trừ $\varepsilon$ ở mỗi nút trong
5. $\quad$ nếu một cạnh đạt giới hạn 1: phát triển, và quay về bước 3
6. $\quad$ nếu một cạnh nằm trong một cây đạt giới hạn 2: co lại, và quay về bước 3
7. $\quad$ nếu một bông hoa trong đạt giới hạn 3: mở nó ra, và quay về bước 3
8. $\quad$ ngược lại, một cạnh giữa hai cây đạt giới hạn 2: tăng, và quay về bước 2
9. mở mọi bông hoa, bông hoa bên ngoài trước, và ghép các nút trên mỗi chu trình; trả về cặp ghép và $y$
:::

Đây là **thuật toán bông hoa có trọng số**. Nếu hai giới hạn cùng đạt tới một lúc, hãy lấy một giới hạn bất kỳ. Nếu giới hạn kia vẫn còn thì nó đến ở vòng sau với $\varepsilon = 0$. Không bao giờ ta cần một cạnh chặt giữa một nút ngoài và một nút trong.

## Một lần chạy bằng tay

::: example ex:wmat-net (Một bông hoa đến rồi đi)
Lấy một tam giác $a, b, c$ và thêm một cạnh từ mỗi góc: $ad$, $be$, $cf$. Các chi phí là
$$ c_{ab} = 3, \quad c_{ac} = 2, \quad c_{bc} = 1, \quad c_{ad} = 7, \quad c_{be} = 4, \quad c_{cf} = 6 . $$
Hãy vẽ đồ thị, và dùng bút chì đi theo bảng. Lúc bắt đầu, mỗi $y_v$ bằng $1/2$. Mỗi hàng cho các biến sau khi thay đổi.

| pha | $\varepsilon$ | sự kiện | $y_a$ | $y_b$ | $y_c$ | $y_B$ | $y_d$ | $y_e$ | $y_f$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | tăng bằng $bc$ | 1/2 | 1/2 | 1/2 | | 1/2 | 1/2 | 1/2 |
| 2 | 1 | phát triển qua $ac$ | 3/2 | 1/2 | 1/2 | | 3/2 | 3/2 | 3/2 |
| 2 | 1/2 | co lại bằng $ab$ | 2 | 1 | 0 | 0 | 2 | 2 | 2 |
| 2 | 1/2 | tăng bằng $be$ | 2 | 1 | 0 | 1/2 | 5/2 | 5/2 | 5/2 |
| 3 | 2 | phát triển qua $ad$ | 2 | 1 | 0 | 1/2 | 9/2 | 5/2 | 9/2 |
| 3 | 1/2 | mở $B$ ra | 2 | 1 | 0 | 0 | 5 | 3 | 5 |
| 3 | 1/2 | tăng bằng $cf$ | 3/2 | 1/2 | 1/2 | | 11/2 | 7/2 | 11/2 |

Trong pha 2, các đỉnh $a, d, e, f$ còn tự do. Sau vòng đầu, $c$ là đỉnh trong và $b$ là đỉnh ngoài. Cạnh $ab$ khép lại tam giác, và $B = \{a, b, c\}$ là một nút ngoài. Rồi $be$ trở nên chặt giữa $B$ và gốc $e$. Bây giờ $B$ được ghép bằng $be$, nên bên trong nó $a$ và $c$ là bạn cặp của nhau.

Trong pha 3, chỉ còn $d$ và $f$ tự do. Cạnh $ad$ làm cho $B$ thành nút trong và $e$ thành nút ngoài. Hào của $B$ rộng $1/2$, và lần thay đổi tiếp theo dùng hết nó. Cạnh tới nút cha kết thúc tại $p = a$, và cạnh của cặp ghép kết thúc tại $q = b$. Đường có số cạnh chẵn là $a, c, b$. Vậy $a$ là đỉnh trong, $c$ là đỉnh ngoài, và $b$ là đỉnh trong. Bây giờ $c$ là đỉnh ngoài, nên $cf$ có thể trở nên chặt. Đường đi $f, c, a, d$ cho cặp ghép $ad$, $be$, $cf$ với chi phí 17. Tổng các biến ở hàng cuối cũng là 17.
:::

Đồ thị này chỉ có một cặp ghép hoàn hảo, vì mỗi đỉnh $d$, $e$ và $f$ chỉ có một đỉnh kề. Nhưng thuật toán phải mở bông hoa ra, vì nút trong $B$ che mất đỉnh $c$ mà thuật toán cần cho $cf$.

::: pitfall pit:wmat-inner-vertices (Những biến nào thay đổi)
Cho $B$ là một bông hoa trong. Khi đó $y_B$ giảm đi $\varepsilon$, còn các biến $y_v$ của các đỉnh trong $B$ *không* thay đổi. Nếu bạn cũng thay đổi chúng thì các cạnh trên chu trình của $B$ không còn chặt, và về sau bạn không thể mở $B$ ra.
:::

::: check chk:wmat-blossom
1. Trong ví dụ, những cạnh nào chặt lúc kết thúc? Nghiệm đối ngẫu này có phải là nghiệm tối ưu duy nhất không?
2. Vì sao giới hạn 2 có thừa số một phần hai, còn giới hạn 1 thì không?
3. Một bông hoa năm nút được mở ra, và $p = q$. Những nút nào ở lại trong cây?
4. Có thể mở ngay một bông hoa ngoài có $y_B = 0$ không? Trong ví dụ, điều gì sẽ sai?
:::
