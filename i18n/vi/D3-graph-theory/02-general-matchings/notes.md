---
title: Ghi chú
source: content/D3-graph-theory/02-general-matchings/notes.md
source_hash: "e1f5d4a1"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Petersen chứng minh năm 1891 rằng một đồ thị bậc ba không có cầu thì có cặp ghép hoàn hảo. W. T. Tutte tìm ra điều kiện cho mọi đồ thị năm 1947, với một chứng minh bằng Pfaffian [@tutte1947]. C. Berge chứng minh định lý về đường tăng năm 1957 [@berge1957] và công thức cho $\nu(G)$ năm 1958 [@berge1958]. T. Gallai chứng minh các đẳng thức của @sec:gmat-gallai-identities năm 1959 [@gallai1959]. Trong các năm 1963 và 1964 ông chứng minh bổ đề của mình và định lý cấu trúc [@gallai1964]. J. Edmonds tìm ra cùng cấu trúc đó từ phía bên kia năm 1965, cùng với thuật toán của ông [@edmonds1965]. Bài báo đó cũng đề xuất rằng một thuật toán tốt là thuật toán có thời gian bị chặn bởi một đa thức theo cỡ của đầu vào.

I. Anderson đưa ra chứng minh định lý Tutte bằng định lý Hall năm 1971 [@anderson1971]. L. Lovász chứng minh định lý tai cho đồ thị tới hạn nhân tử năm 1972 [@lovasz1972], và chứng minh định lý Tutte ở @sec:gmat-tutte cũng là của ông. S. Micali và V. V. Vazirani tìm ra một thuật toán có thời gian tỉ lệ với $\sqrt{n}\, m$ năm 1980 [@micali1980]. L. Lovász và M. D. Plummer tập hợp lý thuyết này trong cuốn sách năm 1986 của họ [@lovasz1986].

## Đi tiếp từ đây

Chương 3 dùng định lý Tutte cho các $f$-nhân tử và các đồ thị chính quy. Chương 10 quay lại ma trận Tutte của @exr:gmat-tutte-matrix. D12 Thuật toán, Chương 9 tìm các cặp ghép trong đồ thị hai phía nhờ các luồng trong mạng. C7 Tối ưu tổ hợp trình bày cặp ghép có trọng số và đa diện cặp ghép, nơi các bông hoa xuất hiện dưới dạng các bất đẳng thức.

## Sách khác

[@diestel2017, Chapter 2] chứng minh định lý Tutte, định lý Gallai-Edmonds và định lý tai ở dạng ngắn gọn. [@west2001, Chapter 3] đi chậm hơn, với thuật toán bông hoa được trình bày chi tiết và nhiều bài tập. [@lovasz1986] là cuốn sách chuẩn về cặp ghép. [@schrijver2005, Chapters 24 and 25] trình bày các thuật toán và cách nhìn đa diện.
