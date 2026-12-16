---
title: "Ghi chú"
source: content/D12-algorithms/09-network-flows/notes.md
source_hash: "52af1f6f"
translator: agent
reviewed_by: ""
---

## Lịch sử

T. E. Harris và F. S. Ross nghiên cứu khả năng thông qua của mạng đường sắt từ Liên Xô tới Đông Âu năm 1955, và họ hỏi cả luồng lớn nhất lẫn lát cắt rẻ nhất. A. Schrijver kể lại câu chuyện này, cùng với lịch sử lâu đời hơn của bài toán vận tải [@schrijver2002]. L. R. Ford và D. R. Fulkerson chứng minh định lý luồng cực đại lát cắt cực tiểu trong một báo cáo năm 1954, công bố năm 1956 [@ford1956]. P. Elias, A. Feinstein và C. E. Shannon chứng minh nó một cách độc lập năm 1956, cho các mạng kênh truyền thông [@elias1956]. Ford và Fulkerson viết cuốn sách đầu tiên về luồng năm 1962, với phương pháp gán nhãn, các ứng dụng của nó cho cặp ghép và đường đi, và một ví dụ với các khả năng thông qua vô tỉ mà trên đó phương pháp thất bại [@ford1962]. U. Zwick tìm ra các mạng nhỏ nhất như vậy [@zwick1995].

J. Edmonds và R. M. Karp chứng minh năm 1972 rằng các đường tăng ngắn nhất cho một cận là đa thức theo kích thước của mạng [@edmonds1972]. Y. Dinitz tìm ra phương pháp các mạng phân tầng và luồng chặn năm 1970, và sau này ông mô tả phiên bản gốc và phiên bản mà S. Even làm cho phương Tây biết tới [@dinitz2006]. A. V. Goldberg và R. E. Tarjan thay các đường tăng bằng các tiền luồng năm 1988 [@goldberg1988]. L. Chen, R. Kyng, Y. P. Liu, R. Peng, M. Probst Gutenberg và S. Sachdeva tìm ra một thuật toán chạy trong thời gian gần tuyến tính năm 2022 [@chen2022].

Các định lý mà luồng thống nhất lại thì cũ hơn. K. Menger chứng minh định lý của ông về các đường đi rời nhau năm 1927 [@menger1927], D. Kőnig chứng minh định lý về cặp ghép và phủ năm 1931 [@konig1931], và P. Hall chứng minh định lý hôn nhân năm 1935 [@hall1935]. J. E. Hopcroft và R. M. Karp tìm ra thuật toán nhanh cho cặp ghép hai phía năm 1973 [@hopcroft1973]. B. L. Schwartz quyết định việc loại một đội bằng một luồng năm 1966 [@schwartz1966], và J.-C. Picard quy các bài toán chọn về một lát cắt cực tiểu năm 1976 [@picard1976].

## Đi tiếp từ đây

Chương 11 so sánh các bài toán như luồng cực đại, vốn có thuật toán thời gian đa thức, với các bài toán NP-khó. C7 Tối ưu tổ hợp thêm chi phí cho các cung, xét các luồng có chi phí nhỏ nhất, và chỉ ra rằng định lý luồng cực đại lát cắt cực tiểu là một trường hợp của đối ngẫu của các quy hoạch tuyến tính. Ở đó định lý tính nguyên trở lại dưới dạng tính unimodular hoàn toàn của ma trận của một mạng. D3 nghiên cứu định lý Menger và tính liên thông của đồ thị.

## Sách khác

J. Kleinberg và É. Tardos [@kleinberg2006, Chapter 7] trình bày luồng, cặp ghép, lưu thông, chọn dự án và loại một đội, với cùng các chứng minh như chương này. T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 24] trình bày phương pháp Ford-Fulkerson, Edmonds-Karp và cặp ghép hai phía. Ford và Fulkerson [@ford1962] vẫn là một trình bày rõ ràng về lý thuyết. A. Schrijver [@schrijver2005] trình bày sâu về luồng, lát cắt, đường đi rời nhau và cặp ghép, cùng với lịch sử của chúng.
