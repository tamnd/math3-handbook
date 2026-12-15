---
title: Đồ thị
source: content/D1-discrete-mathematics/09-graphs/index.md
source_hash: "6e84c02e"
translator: agent
reviewed_by: ""
---

Ở thành phố Königsberg, một con sông chảy vòng quanh một hòn đảo rồi tách thành hai nhánh. Bảy cây cầu nối bốn vùng đất với nhau, như @fig:konigsberg. Người dân thành phố đặt ra một câu hỏi: liệu có thể đi dạo qua thành phố mà đi qua mỗi cây cầu đúng một lần không? Euler trả lời câu hỏi này năm 1736. Ông nhận ra rằng hình dạng của các vùng đất, độ dài của các cây cầu và thứ tự của các con phố đều không quan trọng. Chỉ có một điều quan trọng: cây cầu nào nối hai vùng đất nào. Vì thế ông thay mỗi vùng đất bằng một điểm và mỗi cây cầu bằng một đường nối hai điểm.

::: figure fig:konigsberg {fig=d1-konigsberg width=0.95}
Bảy cây cầu ở Königsberg. Bên trái: con sông, hòn đảo $A$, hai bờ $B$ và $C$, và vùng đất $D$ nằm giữa hai nhánh sông. Bên phải: mỗi vùng đất là một đỉnh và mỗi cây cầu là một cạnh. Đỉnh $A$ có 5 cạnh, còn $B$, $C$ và $D$ mỗi đỉnh có 3 cạnh.
:::

Hình bên phải là một đồ thị: một tập các điểm, gọi là các đỉnh, và một tập các đường, gọi là các cạnh, mỗi cạnh nối hai đỉnh. Nhìn vào hình này, Euler thấy ngay câu trả lời. Một cuộc dạo qua mỗi cây cầu đúng một lần đi vào một vùng đất bao nhiêu lần thì cũng đi ra khỏi nó bấy nhiêu lần, trừ ở điểm xuất phát và điểm kết thúc. Vậy mọi vùng đất, trừ nhiều nhất hai vùng, phải chạm vào một số chẵn cây cầu. Ở Königsberg cả bốn vùng đều chạm vào một số lẻ cây cầu, nên không có cuộc dạo nào như thế.

Chương này mở đầu phần về đồ thị của tập sách. Nó đưa ra các định nghĩa mà Chương 10 đến Chương 14 dùng đến: đồ thị đơn, bậc, các đồ thị đặc biệt có tên riêng, đồ thị con, đồ thị bù và đẳng cấu. Định lý đầu tiên là phép đếm bắt tay của Chương 1 phát biểu bằng ngôn ngữ đồ thị. Nó dẫn tới câu hỏi những danh sách số nào là bậc của một đồ thị, và tới một thuật toán trả lời câu hỏi đó. Chương kết thúc bằng hai cách lưu trữ một đồ thị trong máy tính, và bằng kiểu Go cho đồ thị mà các chương trình của Chương 9 đến Chương 14 dùng chung.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô hình hóa một bài toán bằng một đồ thị, và nói rõ các đỉnh và các cạnh biểu diễn cái gì;
- dùng các từ ngữ của đồ thị: đỉnh, cạnh, kề nhau, đỉnh kề, bậc, chính quy;
- chứng minh rằng tổng các bậc bằng hai lần số cạnh, và dùng điều đó để chỉ ra rằng không có đồ thị nào với các bậc cho trước;
- dùng thuật toán Havel-Hakimi để quyết định một danh sách số có phải là dãy bậc của một đồ thị hay không, và dựng một đồ thị như thế;
- gọi tên và vẽ các đồ thị đầy đủ, đồ thị đường đi, đồ thị chu trình, đồ thị hai phía đầy đủ, đồ thị siêu lập phương và đồ thị Petersen, và đếm số cạnh của chúng;
- phân biệt đồ thị con với đồ thị con cảm sinh, và tìm đồ thị bù của một đồ thị;
- chứng minh hai đồ thị đẳng cấu bằng một song ánh, và chứng minh chúng không đẳng cấu bằng một bất biến;
- lưu trữ một đồ thị dưới dạng danh sách kề hoặc dưới dạng một ma trận các số 0 và 1, và đọc một đồ thị từ một tệp văn bản bằng một chương trình.

## Kiến thức cần có

Bạn cần Chương 1: phép đếm bắt tay (@prop:handshake-count) và [[double-counting|đếm bằng hai cách]]. Từ Chương 2, bạn cần hệ số nhị thức $\binom{n}{2}$ xem như số tập con 2 phần tử của một tập $n$ phần tử. Từ F1, bạn cần các [[relation|quan hệ]] và [[symmetric-relation|quan hệ đối xứng]] (F1 Chương 6), các hàm [[bijective]] (F1 Chương 5), các [[equivalence-relation|quan hệ tương đương]] (F1 Chương 6) và [[pigeonhole-principle|nguyên lý chuồng bồ câu]] (F1 Chương 10). Mục cuối có một mục Liên kết tới A1 về tích các ma trận; bạn có thể bỏ qua nó.
