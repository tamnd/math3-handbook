---
title: "Tóm tắt"
source: content/D12-algorithms/12-cook-levin/summary.md
source_hash: "04094b91"
translator: agent
reviewed_by: ""
---

- CNF-SAT hỏi một công thức ở dạng chuẩn hội có một phép gán thỏa mãn không. Nó thuộc NP, và quay lui với lan truyền đơn vị quyết định nó, trong thời gian mũ ở trường hợp xấu nhất (@def:ckl-cnf-sat, @prop:ckl-sat-in-np, @alg:ckl-dpll).
- Bảng cấu hình của một lần chạy liệt kê các cấu hình của nó theo từng hàng. Các cửa sổ gồm ba ô cùng ô bên dưới chúng xác định mỗi hàng từ hàng phía trên (@def:ckl-tableau, @def:ckl-window, @lem:ckl-windows).
- Định lý Cook-Levin: CNF-SAT là NP-đầy đủ. Công thức của chứng minh có một biến cho mỗi ô và ký hiệu của bảng cấu hình, và $O(T^2)$ mệnh đề tuyển cho các ô, bắt đầu, các bước chuyển và sự chấp nhận (@thm:ckl-cook-levin).
- Các mệnh đề tuyển dài tách thành các chuỗi với các biến mới, nên 3-SAT là NP-đầy đủ. 2-SAT chạy trong thời gian tuyến tính (@def:ckl-three-sat, @thm:ckl-three-sat, @prop:ckl-two-sat).
- Một khối ghép là một mảnh của một thể hiện cho một biến hoặc một mệnh đề tuyển. Một tam giác cho mỗi mệnh đề tuyển và các cạnh giữa các literal đối nhau quy dẫn 3-SAT về tập độc lập, và do đó về clique và phủ đỉnh (@prop:ckl-independent-set, @cor:ckl-clique-cover).
- Bảng màu, các cặp literal và các khối ghép “hoặc” quy dẫn 3-SAT về 3-COLOURING. Hai màu thì dễ, và ba màu trở lên là NP-đầy đủ (@lem:ckl-or-gadget, @thm:ckl-colouring).
- Các hàng cho các biến và các đường vòng cho các mệnh đề tuyển quy dẫn 3-SAT về chu trình Hamilton có hướng. Tách mỗi nút thành ba bỏ được hướng, và suy ra kết quả cho bài toán người du lịch (@lem:ckl-detour, @thm:ckl-hamiltonian, @prop:ckl-undirected, @cor:ckl-tsp).
- Các chữ số trong cơ số 10 quy dẫn 3-SAT về tổng tập con, rồi về cái túi và phân hoạch. Các số là mũ, nên điều này không mâu thuẫn với bảng giả đa thức (@thm:ckl-subset-sum, @cor:ckl-knapsack-partition).
- 21 bài toán của Karp và danh mục của Garey và Johnson là các nguồn thường dùng của phép quy dẫn. Một bài toán NP-khó đòi hỏi các thuật toán chính xác mũ, các trường hợp riêng, xấp xỉ hoặc heuristic, và 3-SAT ngẫu nhiên khó nhất gần tỉ số 4.27.
- Trong Lean, một công thức CNF là một danh sách các mệnh đề tuyển, tính thỏa được của các công thức nhỏ được kiểm tra bằng `decide`, và Mathlib phát biểu các tập độc lập và các phép tô màu của đồ thị.
