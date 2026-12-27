---
title: "Đa diện cặp ghép"
source: content/C7-combinatorial-optimization/06-matching-polytope/index.md
source_hash: "65888d01"
translator: agent
reviewed_by: ""
---

Sáu người chơi lập thành ba cặp cho một buổi tối chơi quần vợt. Các người chơi $a, b, c$ sống ở một thị trấn, còn $d, e, f$ sống ở một thị trấn khác. Một cặp gồm hai người cùng thị trấn trả 1 euro tiền xe. Giữa hai thị trấn, chỉ có thể có các cặp $ad$, $be$ và $cf$, và mỗi cặp này trả 10 euro. Ba cặp trả tổng cộng bao nhiêu? Một chương trình máy tính có một ẩn cho mỗi cặp trả lời là 3 euro. Nó cho mỗi cặp trong sáu cặp cùng thị trấn giá trị $\frac12$, như trong @fig:mpol-opening. Khi đó mỗi người chơi có hai bạn cặp, mỗi bạn một nửa. Nhưng ba cặp có thật thì tốn ít nhất 12 euro.

::: figure fig:mpol-opening {fig=c7-mpol-opening width=0.8}
Hai tam giác, được nối với nhau bằng ba cạnh. Mỗi cạnh nét liền có giá trị 1/2 và chi phí 1. Mỗi cạnh nét chấm có giá trị 0 và chi phí 10. Các giá trị tại mỗi đỉnh có tổng 1. Đường nét đứt là lát cắt giữa hai tam giác, và các giá trị trên đó có tổng 0.
:::

Chương trình không biết rằng ba người chơi của một thị trấn không thể chia hết thành cặp với nhau. Một bất đẳng thức nữa cho nó biết điều đó: các giá trị trên ba cạnh giữa hai thị trấn có tổng ít nhất bằng 1. Với bất đẳng thức này, câu trả lời là 12.

Một đồ thị có $n$ đỉnh có $2^{n-1}$ tập đỉnh với số phần tử lẻ, và mỗi tập cho một bất đẳng thức như thế. Năm 1965, Jack Edmonds chứng minh rằng không thiếu loại bất đẳng thức nào khác. Nếu các giá trị không âm và thỏa các phương trình của các đỉnh cùng các bất đẳng thức của các tập lẻ, thì chúng là một tổ hợp lồi của các cặp ghép hoàn hảo. Vậy bài toán tìm cặp ghép hoàn hảo rẻ nhất *là* một bài toán quy hoạch tuyến tính. Chương này chứng minh định lý ấy theo hai cách.

Mục 6.1 nghiên cứu hai tam giác. Trong Mục 6.2, đồ thị có hai phía, và ta không cần đến các tập lẻ. Mục 6.3 trình bày định lý Edmonds, và Mục 6.4 mô tả các cặp ghép có thể để lại những đỉnh tự do. Mục 6.5 cho thấy rằng hầu như không bỏ được bất đẳng thức nào. Mục 6.6 chuyển sang các $T$-nối. Một chương trình làm việc với nhiều bất đẳng thức như thế bằng cách nào? Mục 6.7 tìm một bất đẳng thức bị vi phạm bằng $n - 1$ lần tính luồng. Mục 6.8 hỏi liệu một đa diện lồi có nhiều bất đẳng thức có phải là bóng của một đa diện lồi có ít bất đẳng thức hay không. Mục 6.9 chạy các chương trình và dùng số ngẫu nhiên để chọn một cặp ghép trong nhiều cặp ghép.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một lát cắt lẻ tách một điểm cho trước khỏi mọi cặp ghép hoàn hảo;
- viết một ma trận ngẫu nhiên kép thành một tổ hợp lồi của các ma trận hoán vị;
- chứng minh định lý Edmonds bằng cách co hai phía của một lát cắt lẻ chặt;
- mô tả các cặp ghép và các $T$-nối của một đồ thị bằng các bất đẳng thức tuyến tính;
- tìm một lát cắt lẻ nhỏ nhất từ một cây Gomory-Hu;
- biến một tổng của các ma trận không âm hạng 1 thành một đa diện lồi có ít mặt tối đa;
- tính một cặp ghép hoàn hảo rẻ nhất bằng một bài toán quy hoạch tuyến tính và các lát cắt bị vi phạm.

## Kiến thức cần có

Từ Chương 2, bạn cần đa diện lồi của một bài toán (@def:pldy-polytope-of-problem), tính đối ngẫu (@prop:pldy-duality), các mặt và các mặt tối đa (@def:pldy-facet) và vòng lặp với các bất đẳng thức bị vi phạm (@alg:pldy-cutting-loop). Từ Chương 4, bạn cần cây Gomory-Hu (@thm:fcut-gomory-hu). Từ Chương 5, bạn cần định lý về các cặp ghép hoàn hảo rẻ nhất (@thm:wmat-edmonds-weighted) và các T-nối (@def:wmat-t-join). Từ D1, bạn cần [[matching|cặp ghép]] (@def:matching) và [[vertex-cover|phủ đỉnh]] (@def:vertex-cover), và từ D3 là công thức Tutte-Berge (@thm:gmat-tutte-berge). Từ C4, bạn cần các [[extreme-point|điểm cực biên]] của một tập đa diện, mà ta gọi là các góc (@prop:cvxs-extreme-active).
