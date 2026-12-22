---
title: "Bài tập"
source: content/D12-algorithms/07-greedy/exercises.md
source_hash: "561063bd"
translator: agent
reviewed_by: ""
---

::: exercise exr:grd-intervals-hand {level=1}
Chạy @alg:grd-interval-scheduling trên các khoảng $[1, 4)$, $[3, 5)$, $[0, 6)$, $[5, 7)$, $[3, 9)$, $[5, 9)$, $[6, 10)$, $[8, 11)$, $[8, 12)$, $[2, 14)$, $[12, 16)$. Sau đó tìm độ sâu và chạy @alg:grd-interval-partitioning.
:::

::: exercise exr:grd-huffman-hand {level=1}
Dựng một mã Huffman cho các chữ cái $a, b, c, d, e, f$ với các tần số $45, 13, 12, 16, 9, 5$. Cho chi phí của nó và so sánh nó với một mã có độ dài cố định.
:::

::: exercise exr:grd-kraft-sum {level=1}
Tính tổng Kraft của mã $\{00, 01, 100, 101, 110\}$. Mã này có phải là một mã tiền tố không? Thêm một từ mã sao cho tổng trở thành 1, và vẽ cây.
:::

::: exercise exr:grd-earliest-start {level=2}
Cho ba khoảng mà với chúng quy tắc “chọn khoảng bắt đầu sớm nhất, và lặp lại” nhận ít khoảng hơn @alg:grd-interval-scheduling. Quy tắc này có thể tệ hơn một thừa số lớn hơn 2 không?
:::

::: exercise exr:grd-shortest {level=2}
Cho các khoảng mà với chúng quy tắc “chọn khoảng ngắn nhất, và lặp lại” không tối ưu. Chứng minh rằng quy tắc này luôn nhận ít nhất một nửa số khoảng của một tập tối ưu.
:::

::: exercise exr:grd-smith-exchange {level=2}
1. Chứng minh rằng quy tắc Smith (@prop:grd-smith) với mọi trọng số bằng 1 chạy công việc ngắn nhất trước, và thứ tự này cũng làm cực tiểu thời điểm kết thúc trung bình.
2. Cho các công việc mà với chúng EDF không làm cực tiểu $\sum_j C_j$, và các công việc mà với chúng công việc ngắn nhất trước không làm cực tiểu $L_{\max}$.
3. Cho các công việc mà với chúng EDF không làm cực tiểu số công việc trễ.
:::

::: exercise exr:grd-coins-us {level=2}
Chứng minh rằng quy tắc tham lam trả mọi số tiền bằng ít đồng xu nhất với các đồng xu $1, 5, 10, 25$. Gợi ý: một cách trả tối ưu dùng nhiều nhất bốn đồng xu 1, nhiều nhất một đồng xu 5 và nhiều nhất hai đồng xu 10. Hai đồng xu 10 loại trừ một đồng xu 5.
:::

::: exercise exr:grd-reverse-delete {level=2}
Thuật toán xóa ngược lấy các cạnh từ nặng nhất trở xuống và bỏ mỗi cạnh nằm trên một chu trình của đồ thị còn lại. Chứng minh bằng @prop:grd-cycle-property rằng nó cho cây khung nhỏ nhất khi các trọng số phân biệt.
:::

::: exercise exr:grd-ternary-huffman {level=3}
Một mã tam phân dùng các chữ số $0, 1, 2$. Chứng minh rằng một mã tiền tố tam phân tối ưu có một cây đầy đủ trong đó mỗi nút trong có ba con, sau khi thêm một chữ cái có tần số 0 nếu $n$ chẵn. Mở rộng @alg:grd-huffman để gộp ba cây một lần, và chứng minh nó tối ưu theo hướng của @thm:grd-huffman. Điều gì hỏng với $n = 4$ khi không có chữ cái thêm?
:::

::: exercise exr:grd-any-weights {level=3}
Cho các trọng số $w(e)$ là các số thực bất kỳ. Chứng minh rằng thuật toán tham lam loại mọi phần tử có trọng số âm trả về một tập độc lập có trọng số lớn nhất trong một matroid. Chứng minh rằng thuật toán tham lam không có thay đổi này trả về một cơ sở có trọng số lớn nhất, và dùng nó để tìm một cơ sở có trọng số nhỏ nhất.
:::

::: exercise exr:grd-uniform-transversal {level=3}
1. Chứng minh rằng $U_{k,n}$ là một matroid và cho hàm hạng của nó.
2. Cho $A_1, \dots, A_k$ là các tập con của $E$. Một tập $I \subseteq E$ là một hệ đại diện riêng phần nếu các phần tử của nó có thể được ghép với các tập $A_j$ khác nhau, mỗi phần tử nằm trong tập của nó. Chứng minh rằng các hệ đại diện riêng phần lập thành một matroid. Gợi ý: lấy hiệu đối xứng của hai cặp ghép.
:::

::: exercise exr:grd-unit-jobs {level=3}
Các công việc đơn vị $1, \dots, n$ mỗi công việc mất thời gian 1, và công việc $j$ có hạn chót $d_j$ và tiền phạt $w_j \ge 0$, phải trả khi nó kết thúc sau $d_j$. Gọi một tập công việc là độc lập nếu tất cả chúng có thể kết thúc đúng hạn. Chứng minh rằng một tập $A$ là độc lập đúng khi $|\{j \in A : d_j \le t\}| \le t$ với mỗi $t$, rằng các tập này lập thành một matroid, và rằng tham lam theo tiền phạt giảm dần làm cực tiểu tổng tiền phạt.
:::

::: exercise exr:grd-boruvka-tight {level=3}
Với $n = 2^k$, cho một đồ thị với các trọng số phân biệt mà trên đó @alg:grd-boruvka cần đúng $k$ pha. Sau đó chứng minh rằng một pha trên một đồ thị phẳng có thể được theo sau bởi một phép gộp các cạnh song song giữ lại $O(n)$ cạnh, sao cho toàn bộ thuật toán mất $O(n)$ bước trên các đồ thị phẳng.
:::

::: exercise exr:grd-huffman-paper {level=4 source=huffman1952}
Huffman [@huffman1952] viết các thông điệp theo thứ tự xác suất và phát biểu các điều kiện của một mã tối ưu như một danh sách quy tắc. Đọc chúng và ghép mỗi quy tắc với một bước của @lem:grd-siblings hoặc @thm:grd-huffman. Sau đó theo cách ông xử lý các mã với $D$ chữ số, và kiểm tra nó trên trường hợp của @exr:grd-ternary-huffman.
:::

::: exercise exr:grd-edmonds-paper {level=4 source=edmonds1971}
Edmonds [@edmonds1971] mô tả bao lồi của các tập độc lập của một matroid bằng các bất đẳng thức $x \ge 0$ và $\sum_{e \in A} x_e \le r(A)$ với mọi $A$. Đọc cách thuật toán tham lam chứng minh điều này. Kiểm tra nó cho $U_{1,2}$ bằng cách vẽ đa giác trong mặt phẳng.
:::

::: exercise exr:grd-rado-paper {level=4 source=rado1957}
Rado [@rado1957] chứng minh rằng việc chọn theo trọng số giảm dần đúng với mọi hệ thỏa các tiên đề độc lập của ông. Đọc các tiên đề của ông và tìm phát biểu tương ứng với nửa đầu của @thm:grd-rado-edmonds. Sau đó chứng minh rằng tính chất 3 của @def:grd-matroid suy ra từ trường hợp riêng $|J| = |I| + 1$ của nó.
:::

::: exercise exr:grd-gale-paper {level=4 source=gale1968}
Gale [@gale1968] chứng minh rằng cơ sở tham lam của một matroid tối ưu theo một nghĩa mạnh. Phần tử tốt thứ $r$ của nó tốt ít nhất bằng phần tử tốt thứ $r$ của mọi tập độc lập. So sánh điều này với nửa đầu của chứng minh @thm:grd-rado-edmonds. Dùng nó để chứng minh rằng cơ sở tham lam tối ưu với mọi trọng số giữ nguyên thứ tự của các phần tử.
:::

::: exercise exr:grd-mst-history {level=4 source=graham1985}
Graham và Hell [@graham1985] lần theo cây khung nhỏ nhất về Borůvka [@boruvka1926] và Jarník. Đọc bài tường thuật của họ. Viết phương pháp của Borůvka theo ký hiệu của @alg:grd-boruvka, và liệt kê các thuật toán trong bài báo của họ chạy trong $O(m \log \log n)$ bước.
:::

::: exercise exr:grd-english-compute {level=2 compute=true}
Lấy một văn bản tiếng Anh dài, chẳng hạn một cuốn tiểu thuyết từ một kho lưu trữ công cộng. Đếm 26 chữ cái và dấu cách, bỏ qua chữ hoa chữ thường và các ký hiệu khác. Dựng một mã Huffman bằng `Huffman`, và so sánh độ dài trung bình của nó tính bằng bit trên chữ cái với 5 bit của một mã cố định và với entropy $H$.
:::
