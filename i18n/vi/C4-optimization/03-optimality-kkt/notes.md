---
title: "Ghi chú"
source: content/C4-optimization/03-optimality-kkt/notes.md
source_hash: "d103ee6e"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Lagrange đưa ra các nhân tử cho những ràng buộc là phương trình trong cơ học của ông [@lagrange1788]. W. Karush chứng minh các điều kiện cho ràng buộc bất đẳng thức trong một luận văn thạc sĩ năm 1939 chưa bao giờ được công bố [@karush1939]. F. John đưa ra các điều kiện với một nhân tử cho hàm mục tiêu và không cần điều kiện chính quy [@john1948]. H. Kuhn và A. Tucker tìm lại các điều kiện, với một điều kiện chính quy của ràng buộc và dạng điểm yên ngựa, và bài báo của họ làm cho các điều kiện này được biết đến rộng rãi [@kuhn1951]. M. Slater đưa ra điều kiện về một điểm chấp nhận được chặt trong một báo cáo của Ủy ban Cowles [@slater1950]. O. Mangasarian và S. Fromovitz đưa ra điều kiện chính quy yếu hơn của họ [@mangasarian1967]. H. Markowitz đặt ra bài toán danh mục đầu tư năm 1952 [@markowitz1952]. Sau đó Kuhn kể lại lịch sử của định lý và ghi công cho Karush [@kuhn1976], và từ đó các điều kiện mang ba cái tên.

## Đi tiếp từ đây

Chương 4 đọc @thm:kkt-convex-slater như tính đối ngẫu mạnh, với các nhân tử là ẩn của bài toán đối ngẫu. Chương 5 chứng tỏ rằng với một quy hoạch tuyến tính, điều kiện bù gắn một đỉnh với một nghiệm đối ngẫu. Chương 6 chạy dạng điểm bất động @eq:kkt-fixed-point như phương pháp gradient chiếu. Chương 9 giải các điều kiện KKT với điều kiện bù được nới thành $\lambda_i g_i(x) = -t$, và cho $t$ dần tới $0$. Chương 12 dùng các điều kiện bậc hai cho những bài toán không lồi.

## Sách khác

J. Nocedal và S. Wright [@nocedal2006, Chapter 12] chứng minh định lý KKT và các điều kiện bậc hai bằng nón tiếp tuyến và nón tuyến tính hóa. S. Boyd và L. Vandenberghe [@boyd2004, Chapters 4 and 5] trình bày các bài toán lồi, điều kiện Slater và nhiều ứng dụng, trong đó có rót nước.
