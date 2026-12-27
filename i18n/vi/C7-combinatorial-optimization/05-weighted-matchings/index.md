---
title: "Cặp ghép và thuật toán Edmonds"
source: content/C7-combinatorial-optimization/05-weighted-matchings/index.md
source_hash: "077cef5f"
translator: agent
reviewed_by: ""
---

Tám người bạn sống ở tám thị trấn trên bản đồ của chúng ta. Mỗi người được ghép với một bạn cặp, và hai người trong một cặp muốn gặp nhau. Tổng quãng đường mà tất cả các cặp phải lái xe cần ngắn nhất có thể. @fig:wmat-opening cho thấy bốn cặp với tổng cộng 18 km. Có cách chọn nào tốt hơn không? Một danh sách mọi cách ghép cặp sẽ trả lời câu hỏi này, và nó có 105 hàng. Các hình màu xám trong hình vẽ cũng trả lời được, và bạn có thể kiểm tra chúng trong một phút.

::: figure fig:wmat-opening {fig=c7-wmat-opening width=0.8}
Bản đồ với bốn cặp được vẽ đậm, và một hình tròn quanh mỗi thị trấn. Khoảng cách trên bản đồ được đo dọc theo hai trục, nên một hình tròn là một hình vuông đứng trên một góc. Các hình tròn quanh A và F có bán kính 3, sáu hình tròn còn lại có bán kính 2. Không có hai hình tròn nào chồng lên nhau, và tổng các bán kính là 18.
:::

Một con đường nối hai thị trấn phải đi ra khỏi cả hai hình tròn, nên nó dài ít nhất bằng tổng hai bán kính. Bốn con đường của một cách ghép cặp đi ra khỏi cả tám hình tròn. Vậy không có cách ghép cặp nào có tổng quãng đường ngắn hơn 18 km.

Một chứng minh như thế là một nghiệm của một bài toán quy hoạch tuyến tính đối ngẫu. Trong chương này, ta tìm cách ghép cặp ngắn nhất và các hình tròn cùng một lúc. Ta sẽ thấy rằng đôi khi các hình tròn là không đủ. Khi đó một tập có số lẻ thị trấn được bao quanh bằng một con hào (moat). Năm 1965, Jack Edmonds phát hiện rằng các hình tròn và các hào cùng nhau luôn cho một chứng minh, và một thuật toán nhanh tìm được chúng.

Mục 5.1 xét tám thị trấn. Mục 5.2 xét các đồ thị có hai phía, trong đó mỗi người nhận một việc, và các giá thay cho các hình tròn. Mục 5.3 xem lại thuật toán bông hoa tìm cặp ghép lớn nhất và đếm số bước của nó. Mục 5.4 tìm ra các hào. Mục 5.5 và 5.6 trình bày thuật toán Edmonds và chứng minh rằng nó đúng. Mục 5.7 dùng nó để giải hai bài toán liên quan. Trong Mục 5.8, một người đưa thư đi qua mọi con phố của một thị trấn và muốn số phố phải đi hai lần là ít nhất. Mục 5.9 chạy các chương trình.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh bằng các hình tròn, các giá hoặc các hào rằng một cặp ghép hoàn hảo là rẻ nhất;
- giải một bài toán phân công bằng tay theo phương pháp Hungary, và nói được vì sao phương pháp này dừng;
- đếm số bước của thuật toán bông hoa tìm cặp ghép lớn nhất;
- chạy thuật toán Edmonds trên một đồ thị nhỏ: phát triển các cây, thay đổi nghiệm đối ngẫu, co lại và mở ra các bông hoa;
- chứng minh rằng thuật toán tìm được một cặp ghép hoàn hảo rẻ nhất hoặc chỉ ra rằng không có cặp ghép hoàn hảo nào;
- đưa các câu hỏi về cặp ghép nặng nhất, phủ cạnh, T-nối (T-join) và hành trình của người đưa thư về các câu hỏi về cặp ghép hoàn hảo.

## Kiến thức cần có

Từ D1, bạn cần [[matching|cặp ghép]] (@def:matching), [[perfect-matching|cặp ghép hoàn hảo]] (@def:perfect-matching) và các hành trình khép kín đi qua mọi cạnh (@thm:euler-trail). Từ D3, bạn cần thuật toán bông hoa (@alg:gmat-blossom) với các cây xen kẽ của nó. Từ D12, bạn cần đường đi ngắn nhất giữa mọi cặp đỉnh (@thm:gra-floyd-warshall). Từ Chương 1, bạn cần các phép quy dẫn (@prop:gopt-matching-transform), và từ Chương 2, bài toán đối ngẫu của một bài toán quy hoạch tuyến tính (@prop:pldy-duality).
