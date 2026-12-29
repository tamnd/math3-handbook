---
title: "Cắt một mạng làm đôi"
source: content/D15-randomized-algorithms/01-min-cut-contraction/01-mcut-opening.md
source_hash: "b047f654"
translator: agent
reviewed_by: ""
---

Lấy đồ thị đầy đủ $K_4$ trên các đỉnh $a, b, c, d$. Nó có sáu cạnh. Chia các đỉnh thành hai phía khác rỗng. Các cạnh giữa hai phía tạo thành một [[graph-cut|lát cắt]], và kích thước của nó là số các cạnh này. Một đỉnh đơn lẻ có ba cạnh, nên lát cắt để một đỉnh một mình ở một phía có kích thước 3. Cách chia thành hai cặp có kích thước 4. Vậy các lát cắt nhỏ nhất của $K_4$ có 3 cạnh, và có bốn lát cắt như vậy.

Đây là một trò chơi tìm ra một lát cắt. Đánh số sáu cạnh từ 1 đến 6 và gieo một con xúc xắc. Gộp hai đầu của cạnh mà con xúc xắc chỉ ra thành một đỉnh mới. Chính cạnh đó biến mất, và các cạnh khác giữ các đầu của chúng, nên bây giờ hai đỉnh có thể được nối bằng hai cạnh. Đánh số năm cạnh còn lại từ 1 đến 5 và gieo lần nữa, và gieo thêm một lần nếu con xúc xắc ra 6. Lại gộp. Khi còn hai đỉnh, mỗi đỉnh đại diện cho một nhóm các đỉnh ban đầu. Các cạnh giữa chúng tạo thành lát cắt giữa hai nhóm. @fig:mcut-k4 cho thấy một ván chơi.

Hãy chơi trò này mười lần trước khi đọc tiếp, và đếm các ván kết thúc với một lát cắt có kích thước 3. Chương trình của chúng tôi chơi nó mười lần, với hạt giống 1 trong `examples/D15/mincut/mincut_test.go`, và tìm được một lát cắt như vậy tám lần. Đây là một mẫu. Số kỳ vọng là 8, vì mỗi ván thành công với xác suất $4/5$, như ta chỉ ra tiếp theo.

Xác suất chính xác dễ tìm. Do tính đối xứng, cạnh đầu tiên là cạnh nào cũng như nhau, nên hãy cho nó là $ab$. Khi đó còn năm cạnh: hai cạnh từ $ab$ tới $c$, hai cạnh từ $ab$ tới $d$, và cạnh $cd$. Nếu lần gieo thứ hai chọn một trong bốn cạnh tại $ab$, chẳng hạn một cạnh tới $c$, thì còn lại các đỉnh $abc$ và $d$, với ba cạnh của $d$ giữa chúng. Nếu nó chọn $cd$, thì còn lại các cặp $\{a, b\}$ và $\{c, d\}$, với bốn cạnh giữa chúng. Vậy ván chơi kết thúc với một lát cắt nhỏ nhất với xác suất $4/5$. Do tính đối xứng, mỗi lát cắt trong bốn lát cắt nhỏ nhất xuất hiện với xác suất $1/5$, và mỗi cách trong ba cách chia thành hai cặp xuất hiện với xác suất $1/15$.

Trò chơi này là thuật toán co cạnh của Karger. Nó không cần luồng và không cần tìm kiếm: chỉ cần các lựa chọn ngẫu nhiên và các lần gộp. Trên một đồ thị lớn, có vẻ như nó phải thất bại. Một lát cắt nhỏ nhất có ít cạnh, nhưng nó phải sống sót qua $n - 2$ lần gộp, và một lựa chọn xấu phá hỏng nó. Điều bất ngờ của Mục 1.4 là nó sống sót với xác suất ít nhất là $2/(n(n-1))$ trên mọi đồ thị có $n$ đỉnh. Với mỗi lát cắt trong bốn lát cắt nhỏ nhất của $K_4$, cận này là $1/6$, so với giá trị thật $1/5$. Mục 1.3 cho thấy cách biến một xác suất nhỏ như vậy thành gần như chắc chắn, và Mục 1.6 cho thấy cách lãng phí ít lựa chọn ngẫu nhiên hơn.

Hãy thử trò chơi cả trên chu trình $C_6$, sáu đỉnh quanh một vòng. Việc gộp hai đỉnh cạnh nhau cho một vòng có ít hơn một đỉnh, nên mỗi ván kết thúc với hai đỉnh được nối bằng hai cạnh, một lát cắt nhỏ nhất. Ở đây trò chơi không bao giờ thất bại, nhưng nó có thể kết thúc theo 15 cách khác nhau. Mục 1.5 chỉ ra rằng không đồ thị liên thông nào có 6 đỉnh lại có nhiều hơn 15 lát cắt nhỏ nhất.
