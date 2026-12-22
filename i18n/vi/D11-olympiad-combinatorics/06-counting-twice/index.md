---
title: "Đếm bằng hai cách và ma trận liên thuộc"
source: content/D11-olympiad-combinatorics/06-counting-twice/index.md
source_hash: "5b1dd3ff"
translator: agent
reviewed_by: ""
---

Bảy điểm và bảy đường tạo thành hình vẽ nhỏ bên trái của @fig:dbc-opening. Mỗi đường chứa ba điểm, và mỗi điểm nằm trên ba đường. Hai điểm bất kỳ nằm trên đúng một đường, là cạnh, trung tuyến hoặc đường tròn nối chúng. Bảng bên phải viết cùng các sự kiện đó bằng các số 0 và 1, mỗi đường một hàng và mỗi điểm một cột. Các hàng của nó cộng lại được $7 \cdot 3 = 21$, và các cột cũng vậy. Cũng có $\binom{7}{2} = 21$ cặp điểm, và mỗi cặp nằm trên một đường. Số 21 thứ ba đó là một phép đếm của cùng bảng ấy, thực hiện theo một cách khác.

::: figure fig:dbc-opening {fig=d11-dbc-opening}
Trái: mặt phẳng Fano, với bảy điểm và bảy đường. Các đường là ba cạnh của tam giác, ba trung tuyến của nó, và đường tròn qua trung điểm các cạnh. Phải: ma trận liên thuộc của nó, mỗi đường một hàng và mỗi điểm một cột. Mỗi hàng và mỗi cột chứa ba số 1, và cả bảng chứa 21 số 1.
:::

Đếm bằng hai cách đã xuất hiện ở D1 Chương 1 như một cách chứng minh đẳng thức. Ở trình độ Olympic, nó chứng minh bất đẳng thức. Một vế của phép đếm là chính xác, và vế kia là một cận. Mỗi cặp giám khảo đồng ý nhiều nhất $k$ lần. Mỗi cặp điểm có nhiều nhất một láng giềng chung. Mỗi xích chứa nhiều nhất một tập của một họ. Khi ta đặt hai vế cạnh nhau, cận ở một vế trở thành một cận cho cả bài toán.

Mục 1 nhắc lại phương pháp và viết một hệ tập thành một bảng các số 0 và 1. Mục 2 đếm các cặp bên trong các tập, và dùng tính lồi của $\binom{x}{2}$ cho các giám khảo của IMO 1998. Mục 3 gán cho mỗi ô của bảng một trọng số, cho các điểm bất động của IMO 1987. Mục 4 đếm các đường đi độ dài 2 trong một đồ thị, và chặn số cạnh của một đồ thị không có chu trình độ dài 4. Mục 5 đếm các xích và các vòng tròn, cho các định lý của Sperner và của Erdős, Ko và Rado.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một hệ tập thành một ma trận liên thuộc, và đếm các số 1 của nó theo hàng, theo cột và theo cặp;
- suy ra các đẳng thức đếm $nr = mk$ và $\lambda \binom{n}{2} = m \binom{k}{2}$ của một hệ tập, và dùng chúng để chỉ ra rằng một hệ không thể tồn tại;
- dùng tính lồi của $\binom{x}{2}$ để biến một phép đếm cặp thành một cận, như trong IMO 1998, Bài 2;
- giải IMO 1987, Bài 1 bằng cách đếm các cặp gồm một hoán vị và một điểm bất động, và đọc phép đếm như một kỳ vọng;
- đếm các đường đi độ dài 2 của một đồ thị theo hai cách, và chứng minh cận Mantel và cận cho các đồ thị không có chu trình độ dài 4;
- chứng minh bất đẳng thức LYM bằng các xích, và định lý Erdős-Ko-Rado bằng vòng tròn Katona.

## Kiến thức cần có

Bạn cần [[double-counting|đếm bằng hai cách]] từ D1 Chương 1 và [[binomial-coefficient|hệ số nhị thức]] từ F1 Chương 7. Mục 3 dùng [[permutation|các hoán vị]], [[derangement|các hoán vị không điểm bất động]] và [[cycle-decomposition|phân tích chu trình]] từ D1 Chương 2, 5 và 8, cùng [[expectation-finite|kỳ vọng]] và [[indicator-variable|biến chỉ thị]] của D1 Chương 15. Mục 4 dùng [[vertex-degree|bậc]] của một đỉnh, bổ đề bắt tay và [[complete-bipartite-graph|đồ thị hai phía đầy đủ]] của D1 Chương 9. Mục 5 dùng [[power-set|tập lũy thừa]] của F1 Chương 4.
