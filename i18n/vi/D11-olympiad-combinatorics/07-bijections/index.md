---
title: "Song ánh và đẳng thức tổ hợp"
source: content/D11-olympiad-combinatorics/07-bijections/index.md
source_hash: "289e1188"
translator: agent
reviewed_by: ""
---

Cắt một lục giác thành bốn tam giác bằng ba đường chéo không cắt nhau, như ở bên trái của @fig:bij-opening. Đặt một chấm vào mỗi tam giác và nối các chấm của hai tam giác có chung một cạnh. Tam giác nằm trên cạnh đáy là gốc, và mỗi tam giác có nhiều nhất hai láng giềng phía trên nó, một qua cạnh trái và một qua cạnh phải. Vậy các chấm tạo thành một cây nhị phân, được vẽ lại ở giữa. Bên phải là đường Dyck của cùng cây đó, từ D1 Chương 7. Mỗi đối tượng trong ba đối tượng cho lại hai đối tượng kia, nên ba họ có cùng kích thước.

::: figure fig:bij-opening {fig=d11-bij-opening}
Một đối tượng dưới ba dạng. Trái: một phép tam giác phân của lục giác với các đỉnh từ 0 đến 5, và cây đối ngẫu của các tam giác, với gốc ở tam giác nằm trên cạnh đáy. Giữa: cùng cây nhị phân đó với bốn nút. Phải: đường Dyck $UUDUDDUD$ của nó, lập theo quy tắc $w(T) = U \, w(L) \, D \, w(R)$.
:::

Một song ánh chứng minh rằng hai tập có cùng kích thước, và nó thường giải thích vì sao. Trong một bài toán Olympic, song ánh hiếm khi được cho sẵn. Bạn phải tìm ra nó, và việc tìm kiếm có vài nước đi chuẩn. Cắt một đối tượng tại một chỗ tự nhiên, chẳng hạn lần trở về đầu tiên của một đường đi. Xoay nó và chọn phép xoay tốt duy nhất. Ghép các đối tượng trái dấu thành cặp, để các cặp triệt tiêu nhau. Hoặc gửi nhiều đối tượng về một, và đếm xem có bao nhiêu đối tượng đi về mỗi cái.

Mục 1 nhắc lại chứng minh song ánh và giải bài toán các ngọn đèn của IMO 2008 bằng một ánh xạ $2^{k-n}$ đối 1. Mục 2 nối trực tiếp các họ Catalan và chứng minh bổ đề vòng, bổ đề đếm các phép xoay tốt của một dãy. Mục 3 biến các tổng đan dấu thành các phép đếm bằng phép đối hợp, và đưa ra hai chứng minh về các hoán vị không điểm bất động. Mục 4 chứng minh định lý Glaisher về phân hoạch và chứng minh của Franklin cho định lý số ngũ giác của Euler. Mục 5 dùng các ánh xạ không phải một đối một: một đơn ánh cho các hoán vị của IMO 1989, và một phép dịch cho các tập con của IMO 1995.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh hai tập có cùng kích thước bằng một song ánh, và tìm ánh xạ ngược để kiểm tra nó;
- đếm bằng một ánh xạ $k$ đối 1, như trong bài toán các ngọn đèn của IMO 2008, Bài 5;
- chuyển qua lại giữa đường Dyck, cây nhị phân, cách đặt dấu ngoặc và phép tam giác phân, và đếm các phép xoay tốt của một dãy bằng bổ đề vòng;
- tính một tổng đan dấu bằng một phép đối hợp ghép các đối tượng trái dấu thành cặp, và đếm các hoán vị không điểm bất động theo cách này;
- chứng minh các đẳng thức phân hoạch bằng ánh xạ của Glaisher và bằng nước đi của Franklin trên biểu đồ Ferrers;
- chứng minh một bất đẳng thức bằng một đơn ánh, và chia một tập thành các quỹ đạo của một phép dịch, như trong IMO 1989, Bài 6 và IMO 1995, Bài 6.

## Kiến thức cần có

Bạn cần [[bijective-proof|chứng minh song ánh]] và [[double-counting|đếm bằng hai cách]] của D1 Chương 1, và các [[binomial-coefficient|hệ số nhị thức]] của F1 Chương 7. Mục 2 dùng [[catalan-number|các số Catalan]], các [[lattice-path|đường đi trên lưới]] và [[ballot-problem|bài toán lá phiếu]] của D1 Chương 3 và 7, cùng bổ đề vòng cho tổng 1 từ Chương 5. Mục 3 dùng [[permutation|các hoán vị]], [[derangement|các hoán vị không điểm bất động]] và [[inclusion-exclusion|bao hàm và loại trừ]] từ D1 Chương 2 và 5. Mục 4 dùng [[integer-partition|các phân hoạch số nguyên]] và [[conjugate-partition|phân hoạch liên hợp]] từ D1 Chương 7 và 8.
