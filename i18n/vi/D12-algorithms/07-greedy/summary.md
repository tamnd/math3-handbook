---
title: "Tóm tắt"
source: content/D12-algorithms/07-greedy/summary.md
source_hash: "3c55b25c"
translator: agent
reviewed_by: ""
---

- Một thuật toán tham lam đưa ra từng lựa chọn một theo một quy tắc cục bộ và không bao giờ hoàn tác nó. Chứng minh của nó cho thấy lựa chọn đầu tiên an toàn và phần còn lại là một bài toán nhỏ hơn cùng loại.
- Thời điểm kết thúc sớm nhất tìm một tập lớn nhất các khoảng rời nhau trong $O(n \log n)$ bước (@alg:grd-interval-scheduling). Chứng minh cho thấy tập tham lam luôn dẫn trước: khoảng thứ $r$ của nó kết thúc sớm nhất (@thm:grd-interval-scheduling).
- Các khoảng được sắp xếp theo thời điểm bắt đầu và một đống các phòng cần đúng số phòng bằng độ sâu (@alg:grd-interval-partitioning, @prop:grd-interval-partitioning).
- Một lập luận trao đổi biến một nghiệm tối ưu thành nghiệm tham lam bằng các phép đổi chỗ không làm nó tệ hơn. Hạn chót sớm nhất trước làm cực tiểu độ trễ lớn nhất (@def:grd-lateness, @alg:grd-edf, @thm:grd-lateness), và quy tắc Smith theo $p_j / w_j$ làm cực tiểu $\sum_j w_j C_j$ (@prop:grd-smith).
- Một mã tiền tố là một cây nhị phân, và các độ dài của nó thỏa bất đẳng thức Kraft $\sum_i 2^{-\ell_i} \le 1$, điều kiện này cũng đủ (@def:grd-prefix-code, @prop:grd-kraft). Thuật toán Huffman gộp hai cây nhẹ nhất bằng một đống trong $O(n \log n)$ bước (@alg:grd-huffman). Hai chữ cái hiếm nhất là anh em trong một cây tối ưu nào đó (@lem:grd-siblings), nên mã là tối ưu (@thm:grd-huffman), và $H \le L < H + 1$.
- Một cây khung nhỏ nhất có tính chất lát cắt và tính chất chu trình (@prop:grd-cycle-property), và nó duy nhất khi các trọng số phân biệt (@prop:grd-mst-unique). Thuật toán Borůvka thêm cùng lúc cạnh đi ra nhẹ nhất của mọi thành phần, và nó cần nhiều nhất $\log_2 n$ pha và $O(m \log n)$ bước (@alg:grd-boruvka, @thm:grd-boruvka).
- Một matroid là một hệ độc lập với tiên đề trao đổi (@def:grd-matroid). Các rừng lập thành matroid đồ thị (@def:grd-graphic-matroid, @prop:grd-graphic-is-matroid), và mọi cơ sở có cùng kích thước, là hạng (@def:grd-matroid-base). Tham lam tìm một tập độc lập có trọng số lớn nhất với mọi trọng số đúng khi hệ là một matroid (@alg:grd-matroid-greedy, @thm:grd-rado-edmonds).
- Tham lam thất bại với các đồng xu $1, 3, 4$, với bài toán cái túi 0-1 và với phủ tập, nơi nó nằm trong thừa số $H_n$. Nó tối ưu với bài toán cái túi phân số (@prop:grd-fractional-knapsack).
- Trong Lean, `Matroid`, `Matroid.Indep` và `Matroid.IsBase` cho các tiên đề, và `IndepMatroid.ofFinset` dựng matroid đều từ các tập độc lập của nó.
