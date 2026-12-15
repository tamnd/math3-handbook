---
title: Đồ thị như một mô hình
source: content/D1-discrete-mathematics/09-graphs/01-graphs-as-models.md
source_hash: "21e81da4"
translator: agent
reviewed_by: ""
---

Một đồ thị chỉ giữ lại một loại thông tin: những cặp đối tượng nào được nối với nhau. Nhiều bài toán phụ thuộc vào thông tin này và không cần gì hơn. Mục này giới thiệu một vài bài toán như thế, cùng bước đầu tiên trong lời giải của mỗi bài: quyết định các đỉnh và các cạnh là gì.

## Đối tượng và mối nối

Dưới đây là năm bài toán, mỗi bài kèm theo đồ thị của nó.

1. Bản đồ đường sá. Các đỉnh là các thị trấn, và hai thị trấn được nối bởi một cạnh khi có một con đường đi từ thị trấn này sang thị trấn kia mà không qua thị trấn nào khác. Một câu hỏi: đường ngắn nhất từ một thị trấn tới một thị trấn khác là đường nào, nếu tính bằng số con đường? Chương 10 trả lời câu hỏi này bằng tìm kiếm theo chiều rộng.
2. Một phân tử. Các đỉnh là các nguyên tử, và các cạnh là các liên kết hóa học. Phân tử butan, $\mathrm{C_4H_{10}}$, có 14 đỉnh và 13 cạnh. Một câu hỏi: có bao nhiêu phân tử có cùng công thức nhưng khác hình dạng? Cayley đặt câu hỏi này năm 1874 và đếm các cây để trả lời nó; Chương 11 làm lại một phần việc đó.
3. Một mạng lưới bạn bè. Các đỉnh là những người, và hai người được nối với nhau khi họ là bạn của nhau. Một câu hỏi: trong một nhóm 6 người, có nhất thiết phải có 3 người đôi một là bạn hoặc 3 người đôi một không quen nhau không? @exr:graph-triangle-six trả lời là có, và Chương 14 đi xa hơn nữa.
4. Các kỳ thi. Các đỉnh là các môn thi của một trường, và hai môn thi được nối với nhau khi có học sinh nào đó thi cả hai môn. Hai môn thi được nối với nhau không thể diễn ra cùng lúc. Một câu hỏi: cần ít nhất bao nhiêu ca thi? Đây là bài toán tô màu của Chương 13.
5. Công việc và người làm. Các đỉnh là những người làm và các công việc, và mỗi người được nối với từng công việc mà người đó làm được. Một câu hỏi: có thể giao cho mỗi người một công việc khác nhau không? Đây là bài toán ghép cặp của Chương 12.

Trong mỗi trường hợp, ta giữ lại các đối tượng và các mối nối, và quên đi mọi thứ khác: độ dài của các con đường, góc giữa các liên kết, mức độ thân thiết của một tình bạn. Đây chính là bước mà Euler đã làm với các cây cầu trong @fig:konigsberg. Một đồ thị là một mô hình, và một mô hình tốt giữ lại đúng những thông tin mà câu hỏi cần. Nếu câu hỏi là con đường ngắn nhất tính bằng kilômét, thì độ dài của mỗi con đường trở nên quan trọng, và ta gán cho mỗi cạnh một con số. Chương 11 dùng những đồ thị có trọng số như thế để tìm các mạng lưới rẻ.

## Hai cây cầu nối cùng hai bờ

Đồ thị của Königsberg có một đặc điểm mà các đồ thị trong tập sách này thường không có: hai cạnh nối $A$ với $B$, và hai cạnh nối $A$ với $C$. Một **đa đồ thị** cho phép có nhiều hơn một cạnh giữa cùng hai đỉnh, và cũng có thể cho phép có [khuyên]{.idx}, tức là một cạnh đi từ một đỉnh tới chính nó. Với bài toán các cây cầu, cây cầu thứ hai giữa $A$ và $B$ là quan trọng, vì cuộc dạo cũng phải đi qua nó.

Phần lớn các câu hỏi trong tập sách này không cần đến cạnh bội. Hai người hoặc là bạn, hoặc không, và hai môn thi hoặc có chung một học sinh, hoặc không. Vì thế, từ mục sau trở đi, một đồ thị không có khuyên và có nhiều nhất một cạnh giữa hai đỉnh. Chương 10 quay lại với đa đồ thị một lần, để chứng minh định lý Euler về các hành trình đi qua mỗi cạnh đúng một lần.

## Lời giải cho Königsberg

Lập luận ở phần mở đầu đúng với mọi đa đồ thị. Giả sử một hành trình bắt đầu ở đỉnh $s$, kết thúc ở đỉnh $t \ne s$, và đi qua mỗi cạnh đúng một lần. Xét một đỉnh $v$ khác $s$ và khác $t$. Mỗi lần hành trình đi tới $v$ theo một cạnh, nó rời $v$ theo một cạnh khác. Do đó các cạnh tại $v$ đi theo từng cặp, và số cạnh đó là số chẵn. Tại $s$, cạnh đầu tiên không có cạnh nào đi cặp với nó, và tại $t$, cạnh cuối cùng cũng vậy, nên hai đỉnh này có một số lẻ cạnh. Nếu hành trình kết thúc ở chính nơi nó bắt đầu, thì mọi đỉnh đều có một số chẵn cạnh.

Vậy nếu có một hành trình đi qua mỗi cây cầu ở Königsberg đúng một lần, thì có nhiều nhất hai vùng đất có một số lẻ cây cầu. Cả bốn vùng đều có một số lẻ cây cầu, nên hành trình đó không tồn tại. Euler chứng minh điều này trong bài báo của ông [@euler1741]. Ông cũng phát biểu chiều ngược lại: nếu một đa đồ thị liên thông có nhiều nhất hai đỉnh có một số lẻ cạnh, thì hành trình đó tồn tại. Euler không chứng minh chiều ngược lại. Hierholzer chứng minh nó, và chứng minh của ông được in năm 1873, sau khi ông mất. Chương 10 trình bày chứng minh của ông dưới dạng một thuật toán.

::: pitfall pit:graph-drawing-is-not-graph (Hình vẽ không phải là đồ thị)
Một hình vẽ biểu diễn một đồ thị, nhưng đồ thị chỉ là các đỉnh và danh sách các cạnh. Các chấm nằm ở đâu, các đường dài bao nhiêu, hai đường có cắt nhau hay không đều không quan trọng. Trong @fig:konigsberg, hòn đảo nằm ở bên trái của đồ thị, nhưng đặt ở chỗ nào cũng được. Hai đường cắt nhau trên hình vẽ không gặp nhau tại một đỉnh.
:::

::: check chk:graph-models
1. Trong đồ thị của một bản đồ đường sá, số cạnh tại một thị trấn cho bạn biết điều gì?
2. Năm vùng đất được nối với nhau bằng các cây cầu, với 3, 4, 2, 5 và 2 cây cầu tại năm vùng đó. Có cuộc dạo nào đi qua mỗi cây cầu đúng một lần không?
3. Vì sao đồ thị các môn thi của một trường có nhiều nhất một cạnh giữa hai môn thi, ngay cả khi nhiều học sinh thi cả hai môn?
:::
