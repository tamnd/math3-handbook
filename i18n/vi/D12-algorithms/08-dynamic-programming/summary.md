---
title: "Tóm tắt"
source: content/D12-algorithms/08-dynamic-programming/summary.md
source_hash: "c0f0185c"
translator: agent
reviewed_by: ""
---

- Quy hoạch động giải mỗi bài toán con một lần và lưu kết quả của nó, từ trên xuống bằng ghi nhớ kết quả hoặc từ dưới lên bằng một bảng. Các bài toán con và các quan hệ phụ thuộc của chúng tạo thành một đồ thị không chu trình, và chi phí là tổng trên các bài toán con của công việc của mỗi bài (@def:dyp-subproblem-graph, @prop:dyp-memo-cost).
- Các khoảng có trọng số, sắp theo thời điểm kết thúc, cho hệ thức truy hồi $\mathrm{OPT}(j) = \max(\mathrm{OPT}(j-1), v_j + \mathrm{OPT}(p(j)))$, giải được trong $O(n \log n)$ bước (@prop:dyp-weighted-intervals, @alg:dyp-weighted-intervals).
- Dãy con tăng dài nhất mất $O(n^2)$ bước với bảng thông thường của nó, và $O(n \log n)$ bước với bảng các điểm cuối nhỏ nhất, tức các lá trên cùng của sắp xếp patience (@alg:dyp-lis, @prop:dyp-lis-patience).
- Dãy con chung dài nhất và khoảng cách chỉnh sửa điền một bảng trên các cặp tiền tố trong $O(mn)$ bước (@def:dyp-lcs, @thm:dyp-lcs, @alg:dyp-lcs, @def:dyp-edit-distance, @thm:dyp-edit-distance, @alg:dyp-edit-distance). Phương pháp của Hirschberg giữ nguyên thời gian và dùng bộ nhớ tuyến tính.
- Bảng của bài toán cái túi mất $O(nW)$ bước, và bài toán tổng tập con là một bảng các giá trị chân lý. Các cận này là giả đa thức, không phải đa thức theo số bit của đầu vào (@def:dyp-knapsack, @thm:dyp-knapsack, @alg:dyp-knapsack, @def:dyp-pseudo-polynomial).
- Dãy ma trận và cây tìm kiếm nhị phân tối ưu dùng các khoảng làm bài toán con, với $O(n^3)$ bước; số thứ tự nhân là một số Catalan (@prop:dyp-matrix-chain, @alg:dyp-matrix-chain, @thm:dyp-optimal-bst, @alg:dyp-optimal-bst). Các gốc đơn điệu của Knuth cho $O(n^2)$.
- Trong một cây, hai giá trị cho mỗi đỉnh cho một tập độc lập lớn nhất trong $O(n)$ bước (@prop:dyp-tree-independent). Bảng người du lịch trên các tập con và các thành phố cuối mất $O(2^n n^2)$ bước, so với $(n-1)!$ lộ trình (@thm:dyp-held-karp, @alg:dyp-held-karp).
- Bellman-Ford và Floyd-Warshall là các quy hoạch động có tham số phụ cắt các chu trình của đồ thị bài toán con. Đường đi con của đường đi ngắn nhất là ngắn nhất (@prop:dyp-optimality), nhưng nguyên lý thất bại với đường đi đơn dài nhất.
- Trong Lean, `Nat.fib`, `Nat.choose` và `catalan` đi kèm các hệ thức truy hồi của chúng, và một hàm truyền các cặp tính các số Fibonacci trong thời gian tuyến tính, với một chứng minh rằng nó bằng `Nat.fib`.
