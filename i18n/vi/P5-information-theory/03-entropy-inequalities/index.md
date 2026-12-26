---
title: "Các bất đẳng thức thông tin: Han, Shearer và entropy trong tổ hợp"
source: content/P5-information-theory/03-entropy-inequalities/index.md
source_hash: "be9cb005"
translator: agent
reviewed_by: ""
---

Một đồ thị có $m$ cạnh có thể có bao nhiêu tam giác? Một đồ thị có $N$ đỉnh và có các bậc bằng nhau có thể có bao nhiêu tập độc lập? Có bao nhiêu cách để $n$ người ngồi vào $n$ ghế, nếu mỗi người chỉ chấp nhận một số ghế trong đó? Một tập độc lập là một tập đỉnh mà giữa chúng không có cạnh nào. @fig:shea-cube cho thấy một trong 35 tập độc lập của khối lập phương.

::: figure fig:shea-cube {fig=p5-shea-cube width=0.6}
Đồ thị lập phương với một trong 35 tập độc lập của nó, gồm các đỉnh tô đặc. Hai phía của đồ thị được vẽ bằng các hình tròn và các hình vuông. Mỗi cạnh nối một hình tròn với một hình vuông.
:::

Đây là những câu hỏi về phép đếm, và trong đó không có gì ngẫu nhiên. Chương này trả lời chúng bằng entropy.

Phương pháp luôn như nhau. Chọn ngẫu nhiên một trong các đối tượng, với xác suất như nhau cho mỗi đối tượng. Entropy của lựa chọn là lôgarit của con số mà ta cần tìm. Sau đó tách đối tượng thành các phần, và so sánh entropy của toàn thể với entropy của các phần. Để so sánh như vậy, ta cần các bất đẳng thức giữa các số $H(X_S)$, trong đó $X_S$ là phần ứng với tập chỉ số $S$.

Mọi bất đẳng thức này đều xuất phát từ một tính chất: một biến mới thêm vào một danh sách không nhiều entropy hơn so với khi thêm vào một phần của danh sách đó. Bất đẳng thức Han và bất đẳng thức Shearer được suy ra chỉ sau vài dòng. Với nhiều bài toán đếm, chúng cho đáp số chính xác, hoặc một đáp số có số mũ đúng. @sec:shea-beyond cho thấy rằng tính chất này không giải thích được mọi bất đẳng thức cho entropy.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh tính dưới môđun, bất đẳng thức Han và bất đẳng thức Shearer từ quy tắc dây chuyền;
- chặn cỡ của một tập bằng cỡ của các hình chiếu của tập đó, và chọn các tập chỉ số cùng các trọng số của chúng;
- chặn số bản sao của một đồ thị nhỏ trong một đồ thị có $m$ cạnh;
- theo dõi các chứng minh bằng entropy cho các cận của số tập độc lập và số cặp ghép hoàn hảo, và nói được vì sao các chứng minh này làm lộ dần đối tượng theo một thứ tự được chọn trước hoặc một thứ tự ngẫu nhiên;
- so sánh entropy của một tổng hoặc một hiệu với entropy của các số hạng;
- kiểm tra xem một hàm trên các tập con của bốn biến có thỏa mãn các bất đẳng thức Shannon không, và giải thích vì sao điều đó chưa đủ để hàm này là một entropy.

## Kiến thức cần có

Chương 1: @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning, @cor:entr-subadditivity, @prop:entr-functions. @sec:shea-beyond dùng thông tin $I(X; Y \mid Z)$ của @def:mutu-information và @def:mutu-conditional trong Chương 2.

D1: @def:simple-graph, @def:degree, @def:graph-complete-path-cycle, @def:bipartite-graph, @def:perfect-matching, @def:col-clique-independent, và @thm:derangement-count cùng với @prop:ie-derangement-limit cho một bài tập. N1: @thm:intermediate-value, và @prop:jensen-finite cho một bài tập. N3: @thm:cpt-heine-borel và @thm:mcont-extreme-value. A2: nhóm Abel, nhóm con và lớp kề.

Như trước đây, mọi bảng chữ cái đều hữu hạn, $\log$ là lôgarit cơ số $2$, và $\ln$ là lôgarit tự nhiên. Với một xác suất $p$, entropy của một bit là $h(p)$. Mỗi đồ thị đều là đơn đồ thị hữu hạn. Tập đỉnh của đồ thị là $V(G)$ và tập cạnh là $E(G)$, còn $uv$ là cạnh nối $u$ và $v$.

Các chương trình của chương nằm trong `examples/P5/shearer/`.
