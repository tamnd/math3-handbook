---
title: "Các bài toán Turán cho đồ thị hai phía"
source: content/D7-extremal-combinatorics/03-bipartite-turan/index.md
source_hash: "632cb4f1"
translator: agent
reviewed_by: ""
---

Hãy viết các số 0 và số 1 vào một bảng vuông có 7 hàng và 7 cột. Bốn số 1 tạo thành một hình chữ nhật nếu chúng nằm trên hai hàng và hai cột. Bảng có thể có bao nhiêu số 1 nếu không có hình chữ nhật nào? @fig:zara-opening cho thấy một bảng có 21 số 1, và bên cạnh là hình vẽ sinh ra bảng đó.

::: figure fig:zara-opening {fig=d7-zara-opening width=1}
(a) Một bảng có 7 hàng và 7 cột. Các số 1 là 21 ô được tô, và không có hình chữ nhật nào. (b) Bảy điểm và bảy đường thẳng, trong đó một đường được vẽ thành đường tròn. Hàng $i$ của bảng ứng với điểm $i$, và các số 1 của hàng này cho biết các đường thẳng đi qua điểm đó. Đường thẳng ứng với cột $j$ của bảng là tập thứ $j$ trong các tập 123, 145, 167, 246, 257, 347, 356.
:::

Hai điểm nằm trên đúng một đường thẳng chung, nên hai hàng cùng có số 1 ở một cột chứ không phải ở hai cột. Bảng không thể có 22 số 1, và một phép đếm các cặp chỉ ra điều này trong ba dòng. Vậy một câu hỏi về các bảng có câu trả lời đến từ hình học.

Bảng này cũng là một đồ thị. Các hàng và các cột là các đỉnh, và mỗi số 1 là một cạnh nối hàng của nó với cột của nó. Khi đó một hình chữ nhật là một chu trình có độ dài 4. Vậy câu hỏi là tìm số cạnh lớn nhất của một đồ thị hai phía không chứa $C_4$, có 7 đỉnh ở mỗi phía. Những câu hỏi như vậy là chủ đề của chương này. Nếu $H$ là một đồ thị hai phía thì mật độ Turán của $H$ bằng 0, và định lý Erdős-Stone chỉ cho $\operatorname{ex}(n, H) = o(n^2)$. Cấp thật sự của $\operatorname{ex}(n, H)$ nằm xa dưới $n^2$, và chỉ được biết với một số ít đồ thị. Trong mỗi chứng minh, cận trên đến từ phép đếm, còn cận dưới đến từ đại số hoặc hình học.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa hàm Zarankiewicz $z(m, n; s, t)$, và tính các giá trị nhỏ bằng tay và bằng phép tìm kiếm;
- chứng minh cận Kővári-Sós-Turán cho ma trận, và suy ra cận cho đồ thị;
- chứng minh cận Reiman cho $z(n, n; 2, 2)$, và chỉ ra rằng dấu bằng có nghĩa là có một mặt phẳng xạ ảnh;
- dựng đồ thị chuẩn (norm graph) trên một trường có $p^2$ phần tử, và chứng minh rằng ba đỉnh của nó có không quá hai đỉnh kề chung;
- chứng minh rằng một đồ thị trên $n$ đỉnh không chứa $C_{2k}$ có ít hơn $8k \, n^{1 + 1/k}$ cạnh;
- dựng các đồ thị không chứa $C_4$, $C_6$ hoặc $C_{10}$, qua đó thấy rằng cấp này là đúng với $k = 2, 3, 5$;
- nói được điều gì đã biết về các số mũ của đồ thị hai phía và về số khoảng cách đơn vị trong mặt phẳng.

## Kiến thức cần có

Từ D3, Chương 8, bạn cần [[extremal-number|số cực trị]] $\operatorname{ex}(n, H)$ (@def:tur-extremal-number), cận cho $\operatorname{ex}(n, K_{s,t})$ (@thm:tur-kst) và [[polarity-graph|đồ thị cực]] (@thm:tur-polarity). Từ D1, bạn cần [[bipartite-graph|đồ thị hai phía]], [[graph-distance|khoảng cách]] trong đồ thị và [[breadth-first-search|tìm kiếm theo chiều rộng]]. Từ D3, Chương 11, bạn cần các bình phương modulo một số nguyên tố (@prop:srg-squares-mod-p), và một bài tập dùng định lý tình bạn (@thm:srg-friendship). Từ D4, Chương 2, bạn cần [[deletion-method|phương pháp xóa]] và, cho một bài tập, bổ đề giao cắt (@thm:altr-crossing-lemma). Từ D4, Chương 6, ta dùng một cận cho đồ thị hai phía (@thm:drch-turan-bipartite). Chương 2 của cuốn sách này giải thích vì sao đồ thị hai phía cần một lý thuyết riêng (@thm:esst-erdos-stone). Bạn không cần biết trước về trường hữu hạn: trường duy nhất mà ta dùng được dựng bằng tay.
