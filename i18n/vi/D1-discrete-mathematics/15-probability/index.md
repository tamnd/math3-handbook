---
title: Xác suất rời rạc
source: content/D1-discrete-mathematics/15-probability/index.md
source_hash: "a3f3fdac"
translator: agent
reviewed_by: ""
---

Năm 1654, một người chơi cờ bạc hỏi B. Pascal cách chia tiền cược của một ván xúc xắc phải dừng lại trước khi kết thúc. Pascal và P. Fermat giải bài toán này trong vài bức thư, và họ làm điều đó bằng cách đếm các cách mà ván chơi có thể tiếp diễn. Xác suất trên một tập hữu hạn các kết cục là phép đếm có trọng số. Chương này xây dựng nó từ góc nhìn đó, với mọi xác suất là một tổng hữu hạn. @fig:sample-space-dice cho thấy 36 cách mà một con xúc xắc đỏ và một con xúc xắc xanh có thể rơi, loại danh sách mà Pascal và Fermat đã đếm.

::: figure fig:sample-space-dice {fig=d1-sample-space-dice width=0.9}
36 kết cục của một lần gieo một con xúc xắc đỏ và một con xúc xắc xanh. Mỗi kết cục có xác suất $1/36$. Sáu ô tô đậm trên đường chéo tạo thành biến cố “tổng bằng 7”, với xác suất $6/36 = 1/6$. Các ô trong khung tạo thành biến cố “xúc xắc đỏ ra 6”.
:::

Ba mục đầu thiết lập ngôn ngữ. Một không gian xác suất hữu hạn là một tập hữu hạn với các trọng số có tổng bằng 1, và một biến cố là một tập con. Một mẩu thông tin thay đổi các trọng số bằng cách lấy điều kiện, và công thức Bayes đảo chiều một xác suất có điều kiện. Các biến cố độc lập nhân xác suất của chúng với nhau, và các phép thử độc lập tạo thành một không gian tích. Hai mục tiếp theo bàn về biến ngẫu nhiên, những con số mà một phép thử tạo ra. Kỳ vọng của chúng là tuyến tính, và sự kiện đơn giản này cùng với các biến chỉ thị tính được những giá trị trung bình mà khó tìm từ các phân phối. Phương sai đo độ trải rộng, và bất đẳng thức Chebyshev chặn khả năng xảy ra một độ lệch lớn.

Hai mục cuối áp dụng các công cụ này. Bài toán ngày sinh cho thấy các lần trùng nhau xuất hiện sau khoảng $\sqrt{N}$ lần rút ngẫu nhiên từ $N$ giá trị, và người sưu tầm phiếu cần khoảng $n \ln n$ lần rút để thấy đủ $n$ giá trị. Chương kết thúc với phương pháp xác suất, phương pháp chứng minh một đối tượng tồn tại bằng cách chọn nó một cách ngẫu nhiên. Nó cho một lát cắt lớn trong mọi đồ thị, và các đồ thị không có clique lớn và không có tập độc lập lớn, như Chương 14 đã báo trước.

## Mục tiêu

Học xong chương này, bạn có thể:

- thiết lập một không gian xác suất hữu hạn cho một phép thử, và tính xác suất bằng cách đếm trong một không gian đều;
- tính xác suất có điều kiện, và dùng công thức xác suất toàn phần và công thức Bayes, với một cây xác suất hoặc một bảng số đếm;
- quyết định xem các biến cố có độc lập không, và dùng không gian tích cho các phép thử độc lập;
- tính kỳ vọng bằng tính tuyến tính và các biến chỉ thị, và tính phương sai của tổng các biến ngẫu nhiên độc lập;
- chặn các xác suất bằng các bất đẳng thức Markov và Chebyshev, và đánh giá sai số của một mô phỏng;
- giải bài toán ngày sinh và bài toán người sưu tầm phiếu;
- chứng minh một đối tượng tồn tại bằng phương pháp xác suất.

## Kiến thức cần có

Bạn cần phép đếm của các Chương 1 đến 3: [[product-rule|quy tắc nhân]] (@thm:product-rule), tập con và từ (@thm:count-subsets, @thm:count-functions), [[permutation|hoán vị]] và [[falling-factorial|giai thừa giảm]] (@thm:count-injections), [[multinomial-coefficient|hệ số đa thức]] (@thm:multinomial-count) và định lý nhị thức (@prop:bin-expansion). Mục 1 dùng nguyên lý bao hàm và loại trừ của Chương 5 (@thm:inclusion-exclusion). Mục 7 dùng [[simple-graph|đồ thị]] của Chương 9 (@def:simple-graph) và các số Ramsey của Chương 14 (@def:ramsey-number). Từ F1, bạn cần [[function|hàm]], [[indicator-function|hàm chỉ thị]] và tổng với ký hiệu $\sum$. Mục 6 dùng bất đẳng thức $1 - x \le e^{-x}$ với $x$ thực và hàm lôgarit, cả hai đều từ giải tích.
