---
title: "Tính unimodular hoàn toàn và các bài toán quy hoạch nguyên"
source: content/C7-combinatorial-optimization/07-total-unimodularity/index.md
source_hash: "17eb1eb2"
translator: agent
reviewed_by: ""
---

Một cửa hàng photocopy mở cửa tám giờ mỗi ngày. Bà chủ biết mình cần bao nhiêu người trong từng giờ: 2, 2, 3, 5, 4, 3, 3, 2. Bà có thể thuê người cho sáu loại ca làm việc. Mỗi ca là một khối giờ liền nhau, không có giờ nghỉ, và mỗi ca có tiền công riêng. Bà nên thuê bao nhiêu người cho mỗi ca để tổng tiền công nhỏ nhất có thể? @fig:tuni-opening cho thấy các ca và một kế hoạch rẻ nhất. Kế hoạch này tốn 57.

::: figure fig:tuni-opening {fig=c7-tuni-opening width=0.95}
Sáu ca làm việc, được vẽ bằng các thanh trên tám giờ của một ngày. Hai cột bên phải ghi tiền công của một người và số người trong một kế hoạch rẻ nhất. Hai hàng cuối so sánh số người cần với số người có mặt.
:::

Không ai thuê được nửa người, nên câu trả lời phải gồm các số nguyên. Một bài toán quy hoạch tuyến tính không biết quy tắc này. Nó có thể trả lời bằng những số như một nửa và một phần ba, và trong chương trước nó đã làm như vậy với sáu người chơi quần vợt. Nhưng với cửa hàng này thì khác. Dù bà chủ cần những số người nguyên nào, bài toán quy hoạch tuyến tính vẫn có một kế hoạch tối ưu gồm các số nguyên. Không ai yêu cầu nó cho số nguyên, vậy mà các số nguyên vẫn xuất hiện.

Lý do nằm trong bảng gồm các số không và số một, cho biết ca nào có giờ nào. Mỗi phần vuông của bảng này có định thức 0, 1 hoặc $-1$. Một bảng như thế được gọi là *unimodular hoàn toàn*. Trong chương này, ta học cách nhận ra những bảng ấy, và thấy rằng các luồng, các đồ thị hai phía và các thứ tự đều có chúng.

Phần lớn các bài toán không dễ chịu như vậy. Ta làm được gì khi bài toán quy hoạch tuyến tính trả lời bằng phân số? Khi đó phải ép cho ra số nguyên. Một cách là làm tròn các bất đẳng thức thay vì làm tròn nghiệm. Một cách khác là tự tay tìm những bất đẳng thức tốt hơn, và cách thứ ba đặt một cái giá cho điều kiện làm cho bài toán khó. Cuối chương, một chương trình kết hợp hai cách đầu với một cây tìm kiếm.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một ma trận nhỏ có unimodular hoàn toàn hay không, bằng định thức hoặc bằng hai màu;
- giải thích vì sao một bài toán có ma trận như thế thì có nghiệm nguyên, và dùng điều đó để chứng minh ba định lý min-max;
- viết ma trận của một cây có hướng và các đường đi của nó;
- cộng và làm tròn các bất đẳng thức để cắt bỏ một góc có phân số;
- tìm các phủ cực tiểu của một bài toán cái túi và nâng các bất đẳng thức của chúng;
- tính một cận bằng các giá và so sánh nó với bài toán nới lỏng tuyến tính;
- theo dõi một lần chạy của phương pháp nhánh và cắt, và nói được vì sao câu trả lời của nó là đúng.

## Kiến thức cần có

Từ Chương 1, bạn cần [[relaxation-of-a-problem|bài toán nới lỏng]] của một bài toán (@def:gopt-relaxation). Từ Chương 2, bạn cần tính đối ngẫu cho mọi dạng của một bài toán quy hoạch (@prop:pldy-duality), các mặt của một tập đa diện (@thm:pldy-faces), các mặt tối đa (@def:pldy-facet) và các tập đa diện nguyên (@def:pldy-integral-polyhedron). Chương 6 có đa diện cặp ghép (@thm:mpol-matching-polytope). Từ D3, bạn cần các định thức của ma trận liên thuộc của một đồ thị (@prop:gmx-incidence-minors), và từ A1 là quy tắc Cramer (@cor:cramer). Từ D12, bạn cần luồng và lát cắt (@def:flw-network, @def:flw-cut), [[knapsack-problem|bài toán cái túi]] và các bài toán [[np-complete|NP-đầy đủ]]. Từ C4, bạn cần phương pháp đơn hình (@thm:lpsx-bland) và phương pháp [[branch-and-bound|nhánh và cận]] (@alg:ncvx-branch-bound). Như trong Chương 6, “góc” có nghĩa là [[extreme-point|điểm cực biên]].
