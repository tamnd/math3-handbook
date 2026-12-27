---
title: "Quy hoạch nửa xác định và thuật toán Goemans-Williamson"
source: content/C7-combinatorial-optimization/11-semidefinite/index.md
source_hash: "999c2648"
translator: agent
reviewed_by: ""
---

Năm người ngồi quanh một cái bàn, và mỗi người không ưa cả hai người ngồi cạnh. Chủ nhà xếp họ vào hai phòng và muốn tách càng nhiều cặp không ưa nhau càng tốt trong năm cặp đó. Có thể tách bốn cặp: đi một vòng và lần lượt đưa mọi người vào các phòng A, B, A, B, A. Chỉ có người cuối và người đầu ở cùng nhau. Không thể tách năm cặp, vì năm chỗ trên một vòng tròn không thể xen kẽ nhau.

Với một đồ thị lớn, không ai biết một phương pháp nhanh tìm được lát cắt lớn nhất. @fig:sdpr-opening cho thấy ý tưởng của chương này. Hãy cho mỗi người một mũi tên thay vì một phòng, và để những người không ưa nhau chỉ về các hướng khác nhau càng nhiều càng tốt.

::: figure fig:sdpr-opening {fig=c7-sdpr-opening width=0.98}
(a) Năm người trên một vòng tròn và một cách chia tốt nhất vào hai phòng, các hình tròn và các hình vuông. Bốn đoạn nét liền là các cặp bị tách, và đoạn nét đứt là cặp ở cùng nhau. (b) Cũng những người đó dưới dạng các vectơ đơn vị trong mặt phẳng. Hai người ngồi cạnh nhau có góc 144 độ. Đường mảnh qua tâm chia năm người thành hai nhóm và tách bốn trong năm cặp.
:::

Các mũi tên thì dễ hơn các phòng. Cách đặt tốt nhất là nghiệm của một bài toán quy hoạch nửa xác định, và những bài toán như vậy được giải nhanh. Giá trị của nó là một cận trên cho mọi cách chia. Sau đó ta phải trở về từ các mũi tên đến các phòng. Để làm việc này, ta vẽ một đường thẳng ngẫu nhiên qua tâm. Trong nhiều chiều hơn, đường thẳng này là một mặt phẳng.

Năm 1994, Goemans và Williamson tìm ra rằng việc này tốn ít đến mức nào. Tính trung bình, mặt phẳng ngẫu nhiên cho ít nhất 0.878 lần cận trên, với mỗi đồ thị và với mọi trọng số không âm. Trước họ, người ta không biết phương pháp nào có hằng số tốt hơn $\frac12$, mà một đồng xu cũng đạt được hằng số này.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết lát cắt lớn nhất của một đồ thị thành một bài toán quy hoạch trên các vectơ, và đọc bài toán đối ngẫu của nó;
- tính xác suất để một mặt phẳng ngẫu nhiên tách hai vectơ;
- chứng minh tỉ số của Goemans và Williamson và tính hằng số của nó;
- sửa câu trả lời không chính xác của một chương trình giải, và tìm các nghiệm có ít chiều;
- dùng phép làm tròn cho các dạng toàn phương, cho các mệnh đề tuyển và cho các cách tô màu;
- chạy một chương trình giải nhỏ mà bạn có thể kiểm tra cận của nó bằng phân số chính xác.

## Kiến thức cần có

Từ Chương 1, bạn cần tỉ số của một thuật toán (@def:gopt-ratio) và các bài toán nới lỏng (@def:gopt-relaxation), và từ Chương 10 là bài toán về các mệnh đề tuyển được thỏa mãn (@def:lpro-max-sat). Từ C4, bạn cần các [[semidefinite-program|bài toán quy hoạch nửa xác định]] và tính đối ngẫu của chúng (@def:ipm-sdp, @thm:ipm-sdp-duality). Từ A1, bạn cần các ma trận [[positive-semidefinite|nửa xác định dương]] (@def:positive-semidefinite), định lý phổ (@thm:spectral-real) và [[graph-laplacian|ma trận Laplace]] của một đồ thị (@def:graph-laplacian). Từ D1, bạn cần các [[coloring|cách tô màu]] (@def:coloring). Từ P1, bạn cần [[expected-value|giá trị kỳ vọng]] (@thm:linearity-expectation) và [[standard-normal-distribution|phân phối chuẩn tắc]] (@def:normal-law).
