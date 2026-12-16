---
title: "Union-find và cận Ackermann ngược"
source: content/D12-algorithms/05-union-find/index.md
source_hash: "60ef35dd"
translator: agent
reviewed_by: ""
---

Bắt đầu với $n = 10^6$ phần tử, mỗi phần tử ở trong một tập riêng của nó, và hợp các tập của các cặp phần tử ngẫu nhiên, $2n$ lần. Giữ mỗi tập dưới dạng một cây, và trả lời câu hỏi “tập nào chứa $x$?” bằng một lần leo từ $x$ lên gốc. @fig:dsu-opening cho thấy số nút trung bình trên một lần leo như vậy. Với phép hợp theo hạng, các lần leo vẫn ngắn, và giá trị trung bình tăng tới khoảng 3. Phép nén đường đi treo mỗi nút của một lần leo ngay dưới gốc, và khi đó giá trị trung bình ở gần 2. Không có quy tắc nào, các cây trở nên cao, và lần leo trung bình đã có khoảng 1,150 nút với $n = 10^4$.

::: figure fig:dsu-opening {fig=d12-dsu-opening width=0.9}
Số nút trung bình trên một đường đi tìm trong $2 \cdot 10^6$ phép hợp các cặp ngẫu nhiên trên $n = 10^6$ phần tử, chia thành 40 khối gồm $5 \cdot 10^4$ phép hợp. Ba đường cong là hợp theo hạng không có nén đường đi, nén đường đi không có hợp theo hạng, và cả hai cùng nhau.
:::

Chương này giải thích đường cong thấp nhất. Nó chứng minh rằng với cả hai quy tắc, $m$ thao tác trên $n$ phần tử tốn $O(m \, \alpha(n))$ bước. Ở đây $\alpha$ là hàm ngược của hàm Ackermann, và $\alpha(n) \le 4$ với mỗi $n$ có thể xuất hiện trong thực tế. Chứng minh được dựng lên theo từng bước. Hợp theo hạng không có nén cho $O(\log n)$ với mỗi thao tác. Nén đường đi thêm cận $O(\log^{*} n)$, qua các khối hạng. Sau đó hàm Ackermann cho thế năng chứng minh $O(\alpha(n))$. Các cận dưới chỉ ra rằng không cấu trúc nào thuộc loại này làm tốt hơn.

Cấu trúc này là một công cụ cho nhiều thuật toán về sau. Thuật toán Kruskal dùng nó để dựng cây khung nhỏ nhất, và các Chương 6, 7 và 9 nhập gói Go `unionfind` của chương này.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu bài toán các tập rời nhau và giải nó bằng danh sách, và bằng rừng dùng hợp theo hạng và nén đường đi;
- chứng minh các tính chất của hạng, và cận $O(\log n)$ cho mỗi thao tác với hợp theo hạng;
- tính $\log^{*}$, hàm Ackermann và hàm ngược của nó với các đối số nhỏ, và chứng minh cận $O(m \log^{*} n)$ bằng các khối hạng;
- chứng minh cận $O(m \, \alpha(n))$ bằng thế năng của các mức và các lần lặp;
- phát biểu các cận dưới, và dùng cấu trúc này cho thuật toán Kruskal, cho tổ tiên chung thấp nhất và cho sự thấm.

## Kiến thức cần có

Từ Chương 11 của D1, bạn cần [[rooted-tree|cây có gốc]], [[forest|rừng]], [[minimum-spanning-tree|cây khung nhỏ nhất]], thuật toán Kruskal (@alg:kruskal) và cấu trúc union-find với hợp theo kích thước (@alg:union-find, @prop:tree-union-size). Từ Chương 10 của D1, bạn cần [[connected-component|thành phần liên thông]] và [[depth-first-search|tìm kiếm theo chiều sâu]]. Từ Chương 1, bạn cần [[amortized-cost|chi phí khấu hao]] và [[potential-method|phương pháp thế năng]] (@def:amz-potential, @thm:amz-potential-method). Từ F1, bạn cần [[partition|phân hoạch]] và [[equivalence-relation|quan hệ tương đương]]. Từ chương trình phổ thông, bạn cần lôgarit và các hàm lặp.
