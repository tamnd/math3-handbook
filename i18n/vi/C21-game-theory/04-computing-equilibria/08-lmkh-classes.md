---
title: "Các trường hợp dễ và khó"
source: content/C21-game-theory/04-computing-equilibria/08-lmkh-classes.md
source_hash: "19c5f952"
translator: agent
reviewed_by: ""
---

Tính PPAD-đầy đủ là một phát biểu về mọi trò chơi hai ma trận. Một số lớp trò chơi dễ hơn, và một số câu hỏi về các cân bằng khó hơn. Trong mục này, các phần tử của các trò chơi là các số hữu tỉ, và ta đo thời gian theo số bit của đầu vào.

Các trò chơi tổng bằng không là dễ. Với một trò chơi $(A, -A)$, các cân bằng là các cặp chiến lược tối ưu của Chương 2, và @alg:lpsx-game tìm một cặp như vậy bằng một quy hoạch tuyến tính. Phương pháp ellipsoid của Khachiyan giải các quy hoạch tuyến tính có dữ liệu hữu tỉ trong thời gian đa thức theo số bit (@sec:lpsx-applications). Vậy một thuật toán tìm được một cân bằng chính xác của một trò chơi tổng bằng không trong thời gian đa thức. Các cân bằng tương quan, chủ đề của Chương 8, cũng là các nghiệm của một quy hoạch tuyến tính, và chúng dễ vì cùng lý do đó.

Các cân bằng thuần của các trò chơi tắc nghẽn (@def:sgam-congestion-game) luôn tồn tại, theo thế năng của @prop:sgam-potential-pure. Phép đi trong đó mỗi lần có một người chơi cải thiện sẽ tìm được một cân bằng như vậy, nhưng nó có thể dài. Fabrikant, Papadimitriou và Talwar chứng tỏ rằng một thuật toán tìm được một cân bằng thuần trong thời gian đa thức khi trò chơi là một trò chơi tắc nghẽn mạng đối xứng, và rằng phép tìm kiếm là PLS-đầy đủ trong trường hợp tổng quát [@fabrikantpapadimitrioutalwar2004]. Lớp PLS chứa các bài toán tìm kiếm các tối ưu địa phương: một nghiệm là một điểm của một tập hữu hạn mà không điểm lân cận nào cải thiện được, với các chi phí và các điểm lân cận cho bởi các thuật toán đa thức.

Các câu hỏi về mọi cân bằng là khó. Gilboa và Zemel chứng tỏ rằng việc tìm một cân bằng của một trò chơi hai ma trận có tổng lợi ích lớn nhất là NP-khó [@gilboazemel1989], như von Stengel thuật lại [@vonstengel2002, Section 5]. Điều tương tự đúng với các câu hỏi khác mà thực chất là một phép xem xét mọi cân bằng, chẳng hạn một cân bằng có giá lớn nhất. Một bài toán như vậy luôn có một nghiệm, nhưng chưa biết phép kiểm tra nhanh nào cho biết một cân bằng đã cho có phải là một nghiệm không, nên lý thuyết về TFNP không áp dụng được, và tính NP-khó là thước đo đúng.

Các trò chơi ba người chơi khó hơn theo một cách khác. Có những trò chơi nhỏ ba người chơi với các lợi ích hữu tỉ mà trong đó mọi cân bằng Nash đều vô tỉ [@liptonmarkakismehta2003, Section 1], nên một cân bằng chính xác không thể viết ra bằng các bit. Etessami và Yannakakis định nghĩa một lớp FIXP gồm các bài toán điểm bất động cho những trường hợp như vậy [@etessamiyannakakis2010]. Họ chứng tỏ rằng bài toán tìm một cân bằng Nash của một trò chơi có ba người chơi trở lên là FIXP-đầy đủ, và rằng phần tuyến tính từng khúc của FIXP là PPAD. Một trò chơi hai ma trận luôn có một cân bằng hữu tỉ, vì thuật toán Lemke-Howson với quy tắc theo thứ tự từ điển của @sec:lmkh-algorithm tìm ra một cân bằng như vậy bằng các phép xoay hữu tỉ; một trò chơi ba người chơi thì không nhất thiết có.

@fig:lmkh-classes cho thấy các lớp bài toán tìm kiếm toàn phần của chương này.

::: figure fig:lmkh-classes {fig=c21-lmkh-classes width=0.6}
Các bao hàm đã biết giữa các lớp bài toán tìm kiếm toàn phần: FP, các bài toán giải được trong thời gian đa thức, nằm trong PPAD và trong PLS, và cả hai lớp này nằm trong TFNP. Các trò chơi hai ma trận là đầy đủ cho PPAD, và các trò chơi tắc nghẽn là đầy đủ cho PLS. Chưa biết bao hàm nào là thực sự.
:::

::: check chk:lmkh-classes
1. Vì sao phương pháp cho các trò chơi tổng bằng không không dùng được cho một trò chơi hai ma trận tổng quát?
2. Bài toán tìm một cân bằng có tổng lợi ích lớn nhất có phải là một bài toán tìm kiếm toàn phần không?
:::
