---
title: "Cách dùng cuốn sách này"
source: content/G25-incidence-geometry-and-buildings/00-front/01-g25-how-to-use.md
source_hash: "51cb6716"
translator: agent
reviewed_by: ""
---

Hãy lấy một hình vẽ gồm vài điểm và vài đường, rồi quên đi độ dài, góc và tờ giấy. Cái còn lại là một danh sách: điểm này nằm trên đường này, còn điểm kia thì không. Cuốn sách này hỏi một danh sách như vậy còn giữ được bao nhiêu hình học. Có ba câu trả lời. Thứ nhất, một vài quy tắc về điểm và đường có thể trả lại cả một hệ thống số: từ hình Desargues, bạn có thể cộng và nhân các điểm của một đường thẳng. Thứ hai, một số mặt phẳng tuân theo cùng những quy tắc đầu tiên mà không đến từ hệ thống số nào, và bạn sẽ viết ra một mặt phẳng như vậy với 91 điểm. Thứ ba, các quy tắc cho mặt phẳng, cho mặt bậc hai và cho cây là những trường hợp của cùng một quy tắc, và một đối tượng có quy tắc này được gọi là một building. Cột mốc của cuốn sách là định lý Feit-Higman: một $n$-giác suy rộng hữu hạn dày có $n = 2, 3, 4, 6$ hoặc $8$. @fig:g25-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần, và cách chúng phụ thuộc vào nhau.

::: figure fig:g25-chapter-graph {fig=g25-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 1 đến 5 và 7 đến 9 được tô màu là các chương chứa các mục của một khóa học một học kỳ. Một mũi tên từ chương này tới chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên tới nó, nên Chương 9 dùng các Chương 1 đến 3 và 5 đến 8. Hình chỉ vẽ một mũi tên khi không có đường đi nào khác theo các mũi tên nối hai chương đó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

G2 Hình học cổ điển nghiên cứu mặt phẳng xạ ảnh trên một trường, trong đó mỗi điểm có tọa độ và mỗi đường thẳng có phương trình. Cuốn sách này đi theo hướng ngược lại. Nó có ba tiên đề về điểm và đường, và nó hỏi tọa độ từ đâu mà có. Chương 2 tìm ra câu trả lời: tọa độ đến từ hình Desargues, và các số có thể không giao hoán. Từ chiều ba trở lên, Chương 3 chỉ ra rằng hình Desargues luôn khép kín, nên mỗi không gian xạ ảnh có chiều ít nhất ba đều có tọa độ. Mặt phẳng thì khác. Có những mặt phẳng cấp 9 không có tọa độ trong một trường, và không tồn tại mặt phẳng nào cấp 6 hoặc cấp 10.

Nửa sau thay câu “hai điểm bất kỳ được nối với nhau” bằng những quy tắc yếu hơn. Một quy tắc dẫn tới các không gian cực, tức hình học của các dạng và các mặt bậc hai. Một quy tắc khác dẫn tới các đa giác suy rộng. Phần cuối tìm ra điểm chung của mọi hình học này: các phòng, các căn hộ, và một nhóm sinh bởi các phép phản xạ. Theo cách đó, các nhóm đơn $\operatorname{PSL}_n(F)$ và cây của $\operatorname{SL}_2$ trên một trường có định giá trở thành các phần của một lý thuyết.

Khi học xong cuốn sách, bạn có thể:

- xác định xem một bảng gồm các điểm và các đường có là một mặt phẳng xạ ảnh hay không, và dựng những mặt phẳng không có tọa độ;
- cộng và nhân các điểm của một đường thẳng bằng cách vẽ, và chứng minh rằng hình Desargues cho một vành chia;
- chứng minh rằng mỗi không gian xạ ảnh có chiều ba trở lên đều có tọa độ;
- tìm mọi ánh xạ bảo toàn các đường thẳng, và mọi phép đối cực, từ các dạng và các ánh xạ nửa tuyến tính;
- loại trừ một số cấp của mặt phẳng bằng định lý Bruck-Ryser, và giải thích cuộc tìm kiếm bằng máy tính cho cấp 10 đã làm những gì;
- viết ra một mặt phẳng cấp 9 không phải là mặt phẳng Desargues, và tìm hình không khép kín trong nó;
- làm việc trong một không gian cực từ một tiên đề, và đếm các điểm của một mặt bậc hai trên một trường hữu hạn;
- nhận ra một đa giác suy rộng qua đồ thị liên thuộc của nó, và dựng các tứ giác suy rộng và lục giác suy rộng;
- chứng minh định lý Feit-Higman;
- tính toán với các từ rút gọn trong một nhóm Coxeter, và xác định xem một nhóm với ba phần tử sinh có hữu hạn hay không;
- đi lại giữa các building và các nhóm có cặp BN, và chứng minh rằng $\operatorname{PSL}_n(F)$ là nhóm đơn;
- vẽ cây của $\operatorname{SL}_2$ trên một trường có định giá rời rạc, và đọc từ cây đó rằng $\operatorname{SL}_2(\mathbb{Z}[1/p])$ là một tích tự do hỗn hợp.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên cao học đã học xong G2 Hình học cổ điển và A7 Đại số giao hoán, và cho người lớn tự học ngoài trường đại học, một mình hoặc theo nhóm. Bạn không cần biết tổ hợp hay lý thuyết đồ thị. Mỗi từ về đồ thị được định nghĩa ở nơi văn bản dùng nó lần đầu.

Từ G2, bạn cần các tiên đề của mặt phẳng xạ ảnh, các số đếm điểm và đường thẳng, tính đối ngẫu cùng các định lý Desargues và Pappus (Chương 8). Bạn cũng cần các phép biến đổi xạ ảnh, tỉ số kép và các cônic (Chương 9). Từ A1 và A2, bạn cần định thức, giá trị riêng, các dạng song tuyến tính và dạng toàn phương, và bình phương ngoài. Từ A3, bạn cần tác động nhóm, và từ Chương 9 trở đi cả nhóm tự do và biểu diễn nhóm bằng phần tử sinh và hệ thức. Từ A5, bạn cần các trường hữu hạn. Từ A6, bạn cần các môđun trên một vành chia (Chương 2 đến 4), các đại số quaternion (Chương 2 và 6), và các môđun nửa đơn (Chương 9). Từ A7, bạn cần các phần tử nguyên (Chương 9) và các vành định giá rời rạc (Chương 12).

Hãy làm bài kiểm tra @sec:g25-are-you-ready trước. Bài này mất khoảng một giờ. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mà chương trả lời. Câu hỏi nói về một thứ mà bạn vẽ được hoặc đếm được: một bộ bài, một tổng làm bằng thước kẻ, hoặc mười lăm nữ sinh đi dạo theo hàng.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi ý tưởng mới bắt đầu bằng ví dụ nhỏ nhất trong kho ví dụ dưới đây. Sau đó mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, gồm vài bước được đánh số, và chứng minh đi theo kế hoạch đó. Một hộp có tên “Lỗi hay gặp” nêu một lỗi dễ mắc.
5. Thuật toán. Mỗi chương có các chương trình viết bằng ngôn ngữ Go, trong thư mục `examples/G25` của mã nguồn cuốn sách. Mỗi con số mà một ví dụ khẳng định đến từ một chương trình hoặc từ một phép đếm trong văn bản. Gói `planes` của Chương 1 kiểm tra các tiên đề của mặt phẳng, đo khoảng cách trong một đồ thị liên thuộc, và dựng các giai đoạn của một mặt phẳng tự do.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và Mathlib là thư viện của nó. Một hộp có tên “Trong Lean” cho tên Lean của một phát biểu, hoặc nói rằng Mathlib chưa có phát biểu đó. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng cùng các nguồn, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt, với các ký hiệu của chương.
10. Các bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài toán khó hơn, mỗi bài lấy từ một nguồn mà lời giải nêu tên. Mỗi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

## Những từ có nghĩa cố định

Một số định lý quá dài cho cuốn sách này, hoặc cần công cụ từ những cuốn sách mà nó không giả định bạn đã đọc. Một định lý như vậy được đánh dấu **chỉ phát biểu**, kèm nguồn của nó, và văn bản nói ngay tại chỗ đó rằng nó không được chứng minh ở đây. Không định lý nào có chứng minh đầy đủ lại dựa vào một định lý chỉ phát biểu.

Từ **còn mở**, khi nói về một bài toán, luôn đi kèm một ngày tháng, như trong “còn mở vào ngày 2026-12-30”. Các bài toán của lĩnh vực này vẫn đang được giải, và ngày tháng cho bạn biết lần cuối văn bản được đối chiếu với các tài liệu là khi nào.

Từ “mặt phẳng” đứng một mình có nghĩa là mặt phẳng xạ ảnh. Cấp của một mặt phẳng hữu hạn là $n$, và chữ $q$ luôn chỉ một lũy thừa của số nguyên tố. Một mặt phẳng là mặt phẳng Desargues nếu hình Desargues khép kín trong nó với mỗi cặp tam giác ở vị trí tổng quát. Chương 2 chứng minh rằng đó chính là các mặt phẳng có tọa độ trong một vành chia.

Một đa giác suy rộng có thể dày, mỏng hoặc yếu, và định lý Feit-Higman có những câu trả lời khác nhau cho loại dày và loại yếu. Văn bản nói “yếu” mỗi lần nó cho phép có những điểm chỉ nằm trên hai đường hoặc những đường chỉ có hai điểm.

## Cách đọc

Hãy đọc mỗi chứng minh với một cây bút chì trong tay. Trước khi đọc một chứng minh, hãy dành vài phút tự tìm ý tưởng. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy vẽ các điểm và các đường, và hãy đếm trước khi đọc một định lý. Một kho ví dụ cố định trở lại trong mọi chương.

- Mặt phẳng Fano $\mathbf{P}^2(\mathbb{F}_2)$, với bảy điểm và bảy đường thẳng.
- Các mặt phẳng $\mathbf{P}^2(\mathbb{F}_3)$ và $\mathbf{P}^2(\mathbb{F}_4)$, với 13 và 21 điểm.
- Mặt phẳng Moulton, một mặt phẳng thực với những đường gãy, trong đó hình Desargues có thể không khép kín.
- Gần trường có chín phần tử, và các mặt phẳng cấp 9 đến từ nó.
- Các quaternion $\mathbb{H}$, một vành chia không giao hoán.
- Không gian $\mathbf{P}^3(\mathbb{F}_2)$, với 15 điểm và 35 đường thẳng.
- Lưới: các điểm của một bảng vuông, với các hàng và các cột là các đường. Đó là một tứ giác suy rộng yếu.
- Mười lăm cặp lấy từ sáu người. Chúng tạo thành một tứ giác suy rộng với ba điểm trên mỗi đường.
- Nhóm đối xứng $S_3$, và nhóm $S_n$ với các phép đổi chỗ hai phần tử kề nhau làm phần tử sinh.
- Cây mà mỗi đỉnh có ba đỉnh kề. Đó là cây của $\operatorname{SL}_2$ ứng với số nguyên tố 2.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các ví dụ này. Rồi hãy hỏi chứng minh tổng quát phải làm gì mà ví dụ không cho thấy. Văn bản cũng làm như vậy.

## Ký hiệu

$\Pi$ là một mặt phẳng xạ ảnh, và $\Pi_0$ là một mặt phẳng con. Các điểm là $P, Q, R$ hoặc $A, B, C, O$, và các đường thẳng là $L, M, N$. Chữ $l$ chỉ một trục hoặc đường thẳng ở vô cực. $D$ là một vành chia, $F$ là một trường, $\mathbb{F}_q$ là trường có $q$ phần tử, và $K$ là một trường có định giá rời rạc ở Chương 12.

Các không gian vectơ trên một vành chia là không gian vectơ phải, như trong G2: vô hướng đứng bên phải, và ma trận tác động từ bên trái. $\mathbf{P}(V)$ là không gian xạ ảnh của một không gian vectơ $V$, và $\mathbf{P}^n(D)$ là $\mathbf{P}(D^{n+1})$. Một điểm của $\mathbf{P}^2(F)$ được viết là $[x : y : z]$.

Một hình học hữu hạn có $v$ điểm và $b$ đường, với $k$ điểm trên mỗi đường và $r$ đường qua mỗi điểm. Với các điểm của một không gian cực, $x \sim y$ có nghĩa là $x$ và $y$ bằng nhau hoặc nằm trên một đường chung, và $x^\perp$ là tập các điểm $y$ với $x \sim y$. Một đa giác suy rộng cấp $(s, t)$ có $s + 1$ điểm trên mỗi đường và $t + 1$ đường qua mỗi điểm.

$(W, S)$ là một hệ Coxeter với các số $m(s, t)$ và độ dài $\ell$. $\Delta$ là một building với khoảng cách $\delta$ của nó nhận giá trị trong $W$. Một nhóm có cặp BN là $G$ với các nhóm con $B$ và $N$.

Mỗi tiên đề có một tên bằng chữ: P1 đến P3 cho mặt phẳng, V1 đến V3 cho không gian, WD1 đến WD3 cho building, và BN1 cùng BN2 cho nhóm. Một chỉ dẫn như “G2, Mục 8.3” trỏ tới một mục của một cuốn sách khác.

## Bốn phần

Phần I, các Chương 1 đến 4, nói về mặt phẳng và không gian. Chương 1 làm việc với các tiên đề của mặt phẳng và không dùng gì khác. Nó chặn số đường thẳng, dựng các mặt phẳng trong đó định lý Desargues sai, và nghiên cứu các ánh xạ có một trục và một tâm. Chương 2 tìm một vành chia trong mỗi mặt phẳng Desargues. Chương 3 chứng minh định lý Veblen-Young: mỗi không gian xạ ảnh có chiều ít nhất ba đến từ một không gian vectơ. Chương 4 chứng minh định lý cơ bản, định lý tìm ra mọi ánh xạ bảo toàn các đường thẳng.

Phần II, các Chương 5 và 6, nói về các mặt phẳng hữu hạn và các mặt phẳng lạ. Chương 5 chứng minh định lý Bruck-Ryser và định lý Segre về oval, và nó kể mặt phẳng cấp 10 đã bị loại trừ thế nào. Chương 6 gán tọa độ cho mọi mặt phẳng, và nó dựng những mặt phẳng không phải là mặt phẳng Desargues.

Phần III, các Chương 7 đến 9, nói về không gian cực và đa giác. Chương 7 phát triển các không gian cực từ một tiên đề và đếm các điểm của các mặt bậc hai. Chương 8 định nghĩa đa giác suy rộng và dựng các tứ giác suy rộng và lục giác suy rộng, trong đó lục giác dùng các số octonion tách. Chương 9 chứng minh định lý Feit-Higman, cột mốc của cuốn sách.

Phần IV, các Chương 10 đến 12, nói về nhóm Coxeter và building. Chương 10 giải bài toán từ trong các nhóm Coxeter. Chương 11 định nghĩa building, chứng minh phân tích Bruhat cho các nhóm có cặp BN, và từ đó thu được các nhóm đơn. Chương 12 nghiên cứu trọn vẹn một building: cây của $\operatorname{SL}_2$ trên một trường có định giá rời rạc.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:g25-chapter-graph kiểm tra điều này.

- Lộ trình tới cột mốc: Mục 1.2, 8.2, 8.3 và 9.2 đến 9.5.
- Một khóa học một học kỳ. Từ Phần I: Mục 1.2, 1.3, 1.7, 2.2 đến 2.4, 2.6, 3.2 đến 3.4 và 4.2. Từ các Phần II và III: Mục 5.2 đến 5.4, 7.2 đến 7.5, 8.2, 8.3 và 9.2 đến 9.5.
- Tọa độ: Mục 1.2, 1.4, 1.7, 2.2 đến 2.7, 3.2 đến 3.6 và 4.2 đến 4.8.
- Mặt phẳng hữu hạn: Mục 1.2, 1.3, 1.6 đến 1.8, 2.2 đến 2.4, 2.6, 2.7, 5.2 đến 5.9 và 6.2 đến 6.6.
- Mặt bậc hai và đa giác: Mục 1.2, 3.2, 3.3, 5.4, 6.7, 7.2 đến 7.8 và 8.2 đến 8.9.
- Nhóm Coxeter và cặp BN: Mục 1.2, 8.2, 8.3, 9.2 đến 9.5, 10.2 đến 10.9, 11.2, 11.3 và 11.5 đến 11.9.
- Cây: Mục 12.2 đến 12.4 và 12.6 đến 12.8, không cần chương nào trước đó.
