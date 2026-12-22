---
title: Hàm sinh
source: content/D1-discrete-mathematics/07-generating-functions/index.md
source_hash: "f57f251e"
translator: agent
reviewed_by: ""
---

Một cây nhị phân hoặc là rỗng, hoặc có một gốc với một cây nhị phân trái và một cây nhị phân phải ở bên dưới. Có bao nhiêu cây nhị phân có $n$ nút? Có một cây không có nút nào và một cây có một nút. Có hai cây có hai nút, năm cây có ba nút, như trong hình, và 14 cây có bốn nút. Các số đếm tuân theo một quy tắc: một cây có $n + 1$ nút gồm một gốc, một cây trái có $k$ nút và một cây phải có $n - k$ nút. Chương 6 đã gặp quy tắc này và không giải được nó, vì nó không tuyến tính.

::: figure fig:gf-binary-trees {fig=d1-binary-trees width=0.85}
Năm cây nhị phân có ba nút. Mỗi nút nằm ở độ cao ứng với độ sâu của nó, và một con trái nằm bên trái nút cha của nó. Từ trái sang, các cây đi sang phải rồi sang phải, sang phải rồi sang trái, cả hai phía, sang trái rồi sang phải, và sang trái rồi sang trái.
:::

Chương này đặt mọi số hạng của một dãy vào một đối tượng, một chuỗi lũy thừa $a_0 + a_1 x + a_2 x^2 + \dots$, và tính toán với đối tượng đó. Tích của hai chuỗi gom lại đúng các tổng mà quy tắc cho cây cần đến. Vậy quy tắc trở thành một phương trình bậc 2 cho một chuỗi, và phương trình cho công thức $\frac{1}{n+1}\binom{2n}{n}$. Cùng công cụ đó giải lại các hệ thức truy hồi tuyến tính của Chương 6, đếm số cách đổi tiền, và chứng minh một định lý của Euler về tổng các số nguyên. Một biến thể với $n!$ ở mẫu số đếm các cấu trúc trên các tập có nhãn, chẳng hạn các hoán vị không điểm bất động. Ta xem các chuỗi là các đối tượng hình thức: $x$ là một ký hiệu, không phải một số, và không có câu hỏi nào về sự hội tụ xuất hiện. Mục cuối, một mục Liên kết tới N1, cho biết khi nào một chuỗi cũng là một hàm.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán với chuỗi lũy thừa hình thức: cộng chúng, nhân chúng như các tích chập, nghịch đảo chúng và lấy đạo hàm chúng;
- tìm hàm sinh của một dãy từ một hệ thức truy hồi hoặc từ một quy tắc đếm, và đọc ra các hệ số bằng chuỗi hình học và phân thức đơn giản;
- đếm cây nhị phân, đường Dyck, phép tam giác phân và cách đặt dấu ngoặc bằng các số Catalan, và chứng minh công thức cho chúng theo hai cách;
- đếm phân hoạch số nguyên bằng tích Euler, và chứng minh rằng số phân hoạch thành các phần lẻ và số phân hoạch thành các phần phân biệt bằng nhau, bằng đại số và bằng một song ánh;
- dùng hàm sinh mũ cho các cấu trúc có nhãn, và tìm lại số hoán vị không điểm bất động và số toàn ánh;
- tính các số phân hoạch $p(n)$ với $n$ tới 1000 bằng một chương trình ngắn.

## Kiến thức cần có

Bạn cần các [[sequence|dãy]] và các [[fibonacci-number|số Fibonacci]] của F1. Từ các chương trước, bạn cần các [[binomial-coefficient|hệ số nhị thức]] với định lý nhị thức (@prop:bin-expansion) và sao và vạch (@thm:stars-and-bars) của Chương 2 và Chương 3. Mục 4 dùng các [[lattice-path|đường đi trên lưới]] của Chương 3, và Mục 6 dùng các [[derangement|hoán vị không điểm bất động]] và các [[surjection-count|số toàn ánh]] của Chương 5. Mục 3 lặp lại phương pháp của Chương 6 với các [[linear-recurrence|hệ thức truy hồi tuyến tính]] và các [[recurrence-characteristic-polynomial|đa thức đặc trưng]] của chúng. Từ đại số phổ thông, bạn cần phép chia đa thức và phân thức đơn giản. Phần Liên kết ở Mục 7 dùng chuỗi lũy thừa của N1 Chương 15; bạn có thể bỏ qua nó.
