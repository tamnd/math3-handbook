---
title: "Một cây có đủ mọi màu"
source: content/C7-combinatorial-optimization/08-matroids/01-mati-opening.md
source_hash: "342b237d"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại @fig:mati-opening. Ta gọi các làng là 1 đến 6 và gọi các công ty là các *màu*. Các con đường là các cạnh của một đồ thị:

| Cạnh | a | b | c | d | e | f | g | h | i |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hai đầu | 12 | 14 | 15 | 23 | 25 | 35 | 36 | 45 | 56 |
| Màu | 1 | 2 | 3 | 4 | 2 | 1 | 4 | 5 | 4 |

Ta tìm một cây khung trong đó không màu nào xuất hiện hai lần. Cây ấy có năm cạnh, nên nó dùng mỗi màu trong năm màu đúng một lần.

## Cách chọn tham lam thất bại

Duyệt các cạnh từ a đến i, và lấy một cạnh nếu cả hai quy tắc vẫn đúng. Các cạnh a, b, c, d có các màu 1, 2, 3, 4 và không chứa chu trình. Ta lấy cả bốn cạnh. Bây giờ e có màu 2, và màu này đã dùng. Cạnh f có màu 1, còn g và i có màu 4. Cạnh h có màu mới 5, nhưng nó khép chu trình 1, 4, 5. Vậy ta bị kẹt với bốn cạnh, và làng 6 không có con đường nào.

::: example ex:mati-two-rules (Mỗi quy tắc nói gì)
Với từng quy tắc riêng, tập $\{a, b, c, d\}$ có thể lớn thêm. Nếu chỉ muốn tránh chu trình, ta có thể thêm $g$ hoặc $i$. Nếu chỉ muốn các màu khác nhau, ta có thể thêm $h$. Nhưng không cạnh nào tốt cho cả hai quy tắc. Hãy so sánh với trường hợp có một quy tắc: nếu một rừng chưa phải là cây khung của một đồ thị liên thông, thì luôn có một cạnh thêm được vào nó. Đó là tiên đề trao đổi của matroid (@def:grd-matroid), và ta mất tiên đề này khi kết hợp hai matroid.
:::

## Một chuỗi các phép trao đổi

Không cần làm lại từ đầu. Ta thêm $g$, vì làng 6 cần một con đường. Bây giờ màu 4 xuất hiện hai lần, nên ta bỏ $d$. Làng 3 lúc này chỉ còn nối với làng 6, và ta có thể nối nó trở lại bằng $f$. Màu 1 xuất hiện hai lần, nên $a$ ra. Làng 2 đã mất con đường cuối cùng, và $e$ đưa nó trở lại. Màu 2 xuất hiện hai lần, nên $b$ ra. Cuối cùng, $h$ nối làng 4, và màu 5 của nó là mới. Chuỗi này là
$$ g, \ d, \ f, \ a, \ e, \ b, \ h . $$ {#eq:mati-chain}
Các chữ ở vị trí lẻ đi vào, và các chữ còn lại đi ra. Tập mới là $\{c, e, f, g, h\}$, ở bên phải của @fig:mati-opening. Nó là một cây khung với các màu 3, 2, 1, 4, 5.

Hãy đọc lại chuỗi này, từng bước một. Khi ta đổi $d$ lấy $g$, đổi $a$ lấy $f$ và đổi $b$ lấy $e$, các màu giữ nguyên. Khi ta đổi $d$ lấy $f$, đổi $a$ lấy $e$ và đổi $b$ lấy $h$, ta sửa lại mạng đường. Vậy các phép trao đổi cho hai quy tắc luân phiên nhau. Cạnh đầu tiên $g$ được thêm tự do đối với quy tắc thứ nhất, và cạnh cuối cùng $h$ được thêm tự do đối với quy tắc thứ hai. Mục 8.6 biến điều này thành một thuật toán.

Có bao nhiêu nghiệm? Chương trình đã thử mọi tập gồm năm cạnh. Chỉ $\{c, e, f, g, h\}$ và $\{c, e, f, h, i\}$ là các cây khung có đủ mọi màu. Một thứ tự may mắn của các cạnh tìm được một trong hai cây ấy, nhưng ta không thể biết trước thứ tự này.

## Khi không có cây nào

Công ty có màu 1 bán con đường $f$ của mình cho công ty có màu 4. Còn nghiệm nào không? Chương trình chỉ tìm được bốn cạnh, và đây là một lý do không cần đến chương trình. Bỏ mọi con đường có màu 4. Bây giờ đó là $d, f, g, i$. Các con đường $a, b, c, e, h$ còn lại, và chúng chỉ nối các làng 1, 2, 4, 5. Hai làng 3 và 6 đứng riêng lẻ. Vậy có ba phần, và ta cần ít nhất hai con đường màu 4 để nối ba phần này. Nhưng chỉ được phép dùng một.

Theo một chiều, lập luận này luôn đúng. Nếu sau khi bỏ mọi cạnh của $k$ màu mà còn lại nhiều hơn $k + 1$ phần, thì không có cây khung nào có các màu khác nhau. Đó có phải là lý do duy nhất không? Trong Mục 8.5 ta chứng minh rằng đúng như vậy: nếu không có cây như thế, thì có một tập màu chứng minh điều đó. Chứng minh ấy không nói về màu và cây. Nó đúng cho hai matroid bất kỳ.

::: check chk:mati-opening
1. Bắt đầu chuỗi bằng $i$ thay cho $g$. Những cạnh nào đi vào và những cạnh nào đi ra, và bạn được cây nào?
2. Lấy các cạnh theo thứ tự ngược lại, từ i về a. Cách chọn tham lam có tìm được một cây có đủ mọi màu không?
3. Bây giờ $f$ có màu 4, và công ty 4 được xây hai con đường. Tìm một cây khung giữ đúng các quy tắc.
4. Một đồ thị liên thông có sáu đỉnh, và các cạnh của nó chỉ có bốn màu. Vì sao nó không có cây khung nào với các màu khác nhau? Số $k$ nào cho thấy điều đó?
:::
