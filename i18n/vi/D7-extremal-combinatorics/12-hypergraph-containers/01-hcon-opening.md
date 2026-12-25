---
title: "Có bao nhiêu đồ thị không chứa tam giác?"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/01-hcon-opening.md
source_hash: "360964b5"
translator: agent
reviewed_by: ""
---

## Những số đầu tiên

Cho $n \ge 1$. Có $2^{\binom n2}$ đồ thị trên tập đỉnh $[n]$. Với $n \le 7$, một chương trình có thể xét tất cả các đồ thị này (@sec:hcon-computing). Chương trình tìm được các số sau.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mọi đồ thị | 1 | 2 | 8 | 64 | 1024 | $32\,768$ | $2\,097\,152$ |
| không chứa tam giác | 1 | 2 | 7 | 41 | 388 | 5789 | $133\,501$ |
| đồ thị hai phía | 1 | 2 | 7 | 41 | 376 | 5177 | $103\,237$ |

Một đồ thị hai phía không chứa tam giác, nên hàng cuối không vượt quá hàng ngay trên nó. Với $n = 5$, hiệu là 12. Đó là 12 chu trình độ dài 5 trên $[5]$. Với $n = 7$, khoảng 77 phần trăm số đồ thị không chứa tam giác là đồ thị hai phía.

Các số này tăng nhanh thế nào? Mỗi đồ thị con của đồ thị Turán $T_2(n)$ là đồ thị hai phía. Đồ thị $T_2(n)$ có $\lfloor n^2/4 \rfloor$ cạnh, nên có ít nhất
$$ 2^{\lfloor n^2/4 \rfloor} $$ {#eq:hcon-lower}
đồ thị trên $[n]$ không chứa tam giác. Theo định lý Mantel (@thm:tur-mantel), mọi đồ thị không chứa tam giác có không quá $\lfloor n^2/4 \rfloor$ cạnh. Nhưng từ đó ta chỉ được một cận trên yếu cho số các đồ thị như vậy. Một tập gồm $\binom n2$ cặp có nhiều hơn hẳn $2^{n^2/4}$ tập con có $\lfloor n^2/4 \rfloor$ phần tử: số tập con này là $2^{\binom n2}$, sai khác một thừa số là một lũy thừa của $n$.

@fig:hcon-counts cho thấy lôgarit cơ số 2 của các số đếm được, chia cho $\binom n2$. Cận @eq:hcon-lower nói rằng không giá trị nào nhỏ hơn $\frac12$. Các giá trị này có tiến đến $\frac12$ không?

::: figure fig:hcon-counts {fig=d7-hcon-counts width=0.8}
Với $n = 2, \dots, 7$, các giá trị $\log_2 F / \binom n2$, trong đó $F$ là số đồ thị trên $[n]$ không chứa tam giác (các điểm tô đặc) hoặc số đồ thị hai phía trên $[n]$ (các điểm rỗng). Hai giá trị bằng nhau với $n \le 4$. Đường nét đứt có độ cao $\frac12$, là giới hạn của cả hai dãy khi $n \to \infty$ (@thm:hcon-count).
:::

## Một danh sách ngắn

Giả sử ta có một danh sách gồm $M$ đồ thị trên $[n]$ sao cho mỗi đồ thị không chứa tam giác là đồ thị con của một đồ thị trong danh sách. Giả sử thêm rằng mỗi đồ thị trong danh sách có không quá $\big( \frac14 + \varepsilon \big) n^2$ cạnh. Một đồ thị có $m$ cạnh có $2^m$ đồ thị con với cùng tập đỉnh. Vậy số đồ thị không chứa tam giác không vượt quá
$$ M \cdot 2^{(1/4 + \varepsilon) n^2} . $$ {#eq:hcon-short-list}
Nếu $M = 2^{o(n^2)}$, thì cận này gần với cận dưới @eq:hcon-lower. Vì vậy ta tìm một danh sách ngắn.

::: example ex:hcon-five (Năm đỉnh)
Một đồ thị không chứa tam giác là *tối đại* nếu mỗi cạnh thêm vào đều tạo ra một tam giác. Mỗi đồ thị không chứa tam giác nằm trong một đồ thị tối đại, nên các đồ thị tối đại tạo thành một danh sách. Trên năm đỉnh, có ba đồ thị tối đại, sai khác đẳng cấu: hình sao $K_{1,4}$, đồ thị $K_{2,3}$ và chu trình $C_5$. Khi các đỉnh có tên, có 5 hình sao, 10 đồ thị $K_{2,3}$ và 12 chu trình. Vậy 27 đồ thị chứa tất cả 388 đồ thị.
:::

Nếu mọi đồ thị trong danh sách đều phải không chứa tam giác, thì các đồ thị tối đại là danh sách ngắn nhất, vì mỗi đồ thị tối đại phải có mặt trong danh sách. Nhưng danh sách này quá dài.

::: proposition prop:hcon-many-maximal (Nhiều đồ thị tối đại)
Cho $n$ là một bội của 4. Khi đó mỗi danh sách gồm các đồ thị không chứa tam giác trên $[n]$, mà các đồ thị này cùng nhau chứa mọi đồ thị không chứa tam giác trên $[n]$, có ít nhất $2^{n^2/8}$ thành viên.
:::

::: proof
Chia $[n]$ thành $n/4$ cặp $\{x_i, x_i'\}$ và $n/2$ đỉnh $y_j$. Nối $x_i$ với $x_i'$ cho mỗi $i$. Với mỗi $i$ và mỗi $j$, nối $y_j$ với đúng một trong hai đỉnh $x_i$ và $x_i'$. Có $\frac n4 \cdot \frac n2$ lựa chọn như vậy, nên ta được $2^{n^2/8}$ đồ thị. Không đồ thị nào trong số này chứa tam giác. Thật vậy, một tam giác có không quá một đỉnh trong các đỉnh $y_j$, vì các đỉnh này không được nối với nhau. Do đó tam giác chứa hai đỉnh kề nhau trong số các đỉnh còn lại, và đó là $x_i$ và $x_i'$ với một $i$ nào đó. Nhưng không có $y_j$ nào được nối với cả hai đỉnh này.

Cho $G_1 \ne G_2$ là hai trong số các đồ thị này. Với một $i$ và một $j$ nào đó, đỉnh $y_j$ được nối với $x_i$ trong một đồ thị và với $x_i'$ trong đồ thị kia. Một đồ thị chứa cả $G_1$ và $G_2$ thì chứa tam giác $x_i x_i' y_j$. Vậy mỗi thành viên của danh sách chứa không quá một trong $2^{n^2/8}$ đồ thị nói trên.
:::

Vậy các đồ thị trong một danh sách ngắn phải có tam giác. Chúng được phép có một ít tam giác. Theo @lem:tstb-far với $D = 0$, một đồ thị có nhiều hơn $\big( \frac14 + \varepsilon \big) n^2$ cạnh có ít nhất $\frac{\varepsilon}{6} n^3$ tam giác. Vậy một đồ thị có ít hơn $\frac{\varepsilon}{6} n^3$ tam giác có không quá $\big( \frac14 + \varepsilon \big) n^2$ cạnh, và @eq:hcon-short-list áp dụng được cho đồ thị đó.

Bây giờ ta có thể nói rõ điều ta muốn. Với mỗi $\varepsilon > 0$, ta tìm một danh sách gồm $2^{o(n^2)}$ đồ thị trên $[n]$, mỗi đồ thị có ít hơn $\varepsilon n^3$ tam giác. Các đồ thị này cùng nhau phải chứa mọi đồ thị không chứa tam giác trên $[n]$. @cor:hcon-number cho một danh sách như vậy với không quá $n^{C n^{3/2}}$ đồ thị, trong đó $C$ chỉ phụ thuộc vào $\varepsilon$.

## Ý tưởng

Tại sao ít đồ thị như vậy lại có thể đủ? Một đồ thị $I$ trên $[n]$ không chứa tam giác là một tập các cặp. Ta đặt các câu hỏi có dạng “cặp $xy$ có phải là một cạnh của $I$ không?” Ta chọn mỗi câu hỏi sau khi biết các câu trả lời trước đó, và ta ưu tiên các cặp nằm trong nhiều tam giác.

Mỗi câu trả lời “có” đều có ích. Nếu $xy$ và $xz$ là các cạnh, thì $yz$ không phải là cạnh. Vậy sau một số câu trả lời “có”, nhiều cặp khác bị loại, và ta không cần hỏi về các cặp này. Mỗi câu trả lời “không” có ích theo một cách khác: câu trả lời này bỏ đi một cặp nằm trong nhiều tam giác. Chỉ cần một số ít câu trả lời “có” là đủ để loại một tỉ lệ cố định của tất cả các cặp. Ta chỉ ghi lại các cạnh ứng với những câu trả lời này. Chúng tạo thành một tập nhỏ $S \subseteq I$, gọi là *dấu vân tay*. Các cặp không bị loại tạo thành *container*.

Điểm mấu chốt là $S$ quyết định tất cả. Nếu biết $S$, ta có thể lặp lại mọi câu hỏi, vì câu trả lời là “có” đúng khi cặp được hỏi thuộc $S$. Vậy số container không vượt quá số tập nhỏ $S$. Đây là toàn bộ lý do khiến danh sách ngắn.

Phương pháp này không cần gì đến hình học của các tam giác. Nó chỉ cần một tập các điểm, ở đây là các cặp, và một hệ các tập con bị cấm, ở đây là các tam giác. @sec:hcon-graphs xét các tập con bị cấm có hai điểm, tức là các cạnh của một đồ thị. @sec:hcon-lemma và @sec:hcon-proof xét trường hợp tổng quát. @sec:hcon-main chứng minh định lý cột mốc, và các ứng dụng của nó nằm từ @sec:hcon-counting đến @sec:hcon-applications.

::: check chk:hcon-opening
1. Có 41 đồ thị trên $[4]$ không chứa tam giác. Trên $[4]$ có bao nhiêu đồ thị tối đại như vậy, và đó là những đồ thị nào?
2. Tại sao một danh sách các đồ thị có không quá $\big( \frac14 + \varepsilon \big) n^2$ cạnh không có ích nếu danh sách đó có $2^{n^2/4}$ thành viên?
3. Trong chứng minh của @prop:hcon-many-maximal, có phải mỗi đồ thị trong $2^{n^2/8}$ đồ thị đều là tối đại không?
:::
