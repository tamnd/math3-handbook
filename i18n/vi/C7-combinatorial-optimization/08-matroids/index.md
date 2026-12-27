---
title: "Tối ưu hóa trên matroid và giao của hai matroid"
source: content/C7-combinatorial-optimization/08-matroids/index.md
source_hash: "14b7e19f"
translator: agent
reviewed_by: ""
---

Sáu ngôi làng muốn có một mạng đường xe đạp. Có thể làm chín con đường, và năm công ty nhận xây chúng. Mỗi con đường thuộc về một công ty. Hội đồng của các làng có hai quy tắc. Các con đường phải nối tất cả các làng, và số con đường phải nhỏ nhất có thể. Và mỗi công ty được xây nhiều nhất một con đường, để không ai nói được rằng một công ty nhận quá nhiều việc. Hai quy tắc này có thể cùng được giữ không? @fig:mati-opening cho thấy các con đường. Số ghi trên một con đường là công ty của nó.

::: figure fig:mati-opening {fig=c7-mati-opening width=0.95}
Sáu ngôi làng, chín con đường có thể làm từ a đến i, và công ty của mỗi con đường. Bên trái, các con đường đậm a, b, c, d được chọn lần lượt, và không thêm được con đường thứ năm nào. Bên phải, các con đường đậm c, e, f, g, h nối tất cả các làng, và mỗi công ty trong năm công ty xây một con đường.
:::

Một tập gồm các con đường không tạo thành chu trình và một tập gồm các con đường của những công ty khác nhau đều là các tập “tốt” thuộc một loại quen thuộc. Mỗi loại tạo thành một *matroid*, và với một matroid thì thuật toán tham lam luôn thành công. Với cả hai quy tắc cùng một lúc, nó có thể bị kẹt, như hình bên trái cho thấy. Đây là chỗ cần một ý tưởng mới: không phải một lựa chọn đầu tiên tốt hơn, mà là một chuỗi các phép trao đổi để sửa lại lựa chọn. Ở đây, chuỗi này trả lại ba con đường và thêm bốn con đường.

Cùng phương pháp ấy giải được những bài toán thoạt nhìn thì khác. Nó tìm các cặp ghép trong một đồ thị hai phía. Nó xếp các cây khung vào một đồ thị, và nó phủ một đồ thị bằng các rừng. Và mỗi lần dừng, nó đưa ra một chứng chỉ nhỏ, chứng minh rằng không có nghiệm nào lớn hơn.

Một matroid thì dễ, và chương này xử lý được hai matroid. Với ba matroid, bài toán là NP-khó. Vậy ta làm việc ngay ở ranh giới.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính hạng, mạch, matroid đối ngẫu và minor của các matroid nhỏ;
- đọc ra một chứng minh cho tính tối ưu từ thuật toán tham lam;
- dùng một tập $S$ để chứng minh rằng hai matroid không có tập độc lập chung nào lớn hơn;
- vẽ đồ thị trao đổi và cải thiện một nghiệm dọc theo một đường đi ngắn nhất;
- xác định một đồ thị có bao nhiêu cây khung đôi một không có cạnh chung, và cần bao nhiêu rừng để phủ nó;
- tách các trọng số thành hai phần để chứng minh rằng một cơ sở chung là nặng nhất;
- nhận ra các bài toán về hai matroid, và nói được vì sao ba matroid là quá nhiều.

## Kiến thức cần có

Từ D12, bạn cần định nghĩa của một [[matroid]] (@def:grd-matroid), các cơ sở của nó (@def:grd-matroid-base), [[graphic-matroid|matroid đồ thị]] (@prop:grd-graphic-is-matroid) và thuật toán tham lam (@alg:grd-matroid-greedy). Từ Chương 2, bạn cần tính đối ngẫu (@prop:pldy-duality) và các hệ nguyên đối ngẫu hoàn toàn (@def:pldy-tdi). Chương 3 có đa diện cây khung (@thm:spst-tree-polytope), và Chương 7 có các [[totally-unimodular-matrix|ma trận unimodular hoàn toàn]] (@def:tuni-tu). Từ D1, bạn cần số cạnh của các rừng (@prop:tree-forest-edges) cùng các định lý Kőnig và Hall (@thm:konig, @thm:hall). Từ D3, bạn cần đồ thị đối ngẫu của một đồ thị phẳng đã vẽ (@def:kur-dual). Mục 8.9 dùng các bài toán [[np-complete|NP-đầy đủ]].
