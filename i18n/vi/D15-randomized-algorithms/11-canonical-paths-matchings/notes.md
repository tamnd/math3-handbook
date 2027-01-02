---
title: "Ghi chú"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/notes.md
source_hash: "beefb1d7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1986, Broder đề xuất lấy mẫu các cặp ghép hoàn hảo bằng một xích Markov trên các cặp ghép hoàn hảo và gần hoàn hảo [@broder1986; @jerrum2003, Remarks 5.1]. Chứng minh trộn nhanh của ông cho các đồ thị dày dùng một phép ghép cặp. Mihail tìm thấy một lỗi cơ bản trong chứng minh đó, và Broder rút lại chứng minh [@jerrumsinclair1989, Section 1]. Sau đó Jerrum và Sinclair chứng minh rằng xích của Broder trộn nhanh khi tỉ số $q$ là đa thức, qua độ dẫn. Điều này cho sơ đồ đầu tiên cho vĩnh thức của các ma trận $0/1$ dày [@jerrumsinclair1989, Theorem 3.2]. Trong cùng bài báo đó, họ đưa ra xích trên tất cả các cặp ghép cho mô hình monome-đime, và cách mã hóa một cặp các cặp ghép bằng một cặp ghép.

Diaconis và Stroock nhận xét rằng các đường chặn các trị riêng một cách trực tiếp, không cần độ dẫn, và Sinclair thay đổi cận của họ sao cho nó tính đến độ dài của các đường [@sinclair1992]. Sinclair nhận xét rằng con đường qua độ dẫn có thể yếu vì bình phương trong cận kiểu Cheeger. Jerrum gọi @thm:canp-canonical-paths theo tên cả hai người [@jerrum2003, Theorem 5.2]. Chúng tôi không có được bài báo của Diaconis và Stroock [@diaconisstroock1991], và chúng tôi trích dẫn nó qua Sinclair.

## Các phiên bản chúng tôi đã đọc

- Với [@jerrum2003], chúng tôi đọc tệp PDF của cuốn sách năm 2003. Chúng tôi trích dẫn Remarks 5.1 cho lịch sử, Theorem 5.2 cho cận bằng các đường chính tắc, và Proposition 5.16 cho cận của xích trên tất cả các cặp ghép. Chúng tôi trích dẫn Exercise 5.17 cho một phép đếm chặt hơn, Figure 5.4 cho đồ thị $H_k$, và Section 5.4 cho câu hỏi mở của năm 2003.
- Với [@jerrumsinclair1989], chúng tôi đọc phiên bản tạp chí trên SIAM Journal on Computing. Chúng tôi trích dẫn Section 1 cho lỗi trong chứng minh của Broder và Section 3 cho xích của Broder. Chúng tôi trích dẫn Theorem 3.2 cho các đồ thị dày, Theorem 3.6 cho cận qua $q$, Theorem 4.2 cho xích monome-đime, và Theorem 5.1 cho tính lõm lôgarit.
- Jerrum và Sinclair dùng một xích với các xác suất của bể nhiệt, và Theorem 4.2 của họ chặn độ dẫn của xích đó. Xích của chúng tôi thuộc kiểu Metropolis, và @thm:canp-monomer-dimer chặn khe phổ của nó một cách trực tiếp với hằng số $2 m \bar\lambda^2$. Proposition 5.16 của Jerrum có độ dài nằm bên trong độ tắc nghẽn.
- Với [@sinclair1992], chúng tôi đọc phiên bản của tác giả của bài báo, phiên bản này cho các số trang của tạp chí. Chúng tôi trích dẫn Theorem 3 và Corollary 4 cho con đường qua độ dẫn, Theorem 5 và Corollary 6 cho các cận trực tiếp, và Section 4 cho các luồng.
- Với [@chenetal2025] và [@anarietal2019; @anarietal2024], chúng tôi chỉ đọc các tóm tắt trên arXiv.
- Chúng tôi không có được [@broder1986] và [@diaconisstroock1991]. Chúng tôi trích dẫn chúng theo những gì [@jerrum2003], [@jerrumsinclair1989] và [@sinclair1992] nói về chúng.
- Với [@openai2026matroids], [@openai2026polymatroid] và [@openai2026switch], chúng tôi đọc các tóm tắt và các trang đầu của các tệp PDF trong kho lưu trữ của OpenAI. Với [@chenliu2026], chúng tôi đọc tóm tắt của phiên bản thứ hai trên arXiv.

## Bốn bản thảo

Tính đến ngày 2026-12-31, bốn bản thảo của @sec:canp-known chưa được phản biện, và chúng tôi không kiểm tra các chứng minh của chúng.

Bản thảo của OpenAI về các cơ sở chung giả thiết rằng cả hai matroid được cho bởi các lời sấm trả lời một tập có độc lập hay không. Theorem 1.1 của nó chặn số lần gọi lời sấm và số phép toán bit khác trên mọi lần chạy [@openai2026matroids]. Cận này là một đa thức theo kích thước $n$ của tập nền, độ dài của đầu vào, $1/\varepsilon$ và $\ln(1/\delta)$. Bản thảo của Chen và Liu xuất hiện ngày 5 tháng 10 năm 2026, với phiên bản thứ hai ngày 3 tháng 11 năm 2026 [@chenliu2026]. Bản thảo về các polymatroid xét các vectơ nguyên thay cho các tập, và các dung lượng của nó có thể là hàm mũ theo độ dài của đầu vào [@openai2026polymatroid].

Bản thảo về xích hoán đổi cũng khẳng định một bộ lấy mẫu chính xác cho các đồ thị với một dãy bậc cho trước [@openai2026switch]. Các trạng thái của xích này là các đồ thị với các bậc cho trước, và một nước đi hoán đổi các đầu mút của hai cạnh.

## Đi tiếp từ đây

Chương 12 thay đổi trọng số của các cặp ghép gần hoàn hảo theo các lỗ của chúng, sao cho trở ngại của @sec:canp-fails biến mất, và nó xấp xỉ vĩnh thức của mọi ma trận có các phần tử không âm. P4 Chương 4 đã đưa ra khe phổ, thời gian hồi phục và độ dẫn mà chương này dùng. Chương 10 quy việc đếm về việc lấy mẫu, và @sec:canp-count áp dụng bộ ước lượng tích của chương đó. D1 Chương 12 chứng minh định lý Hall, định lý mà @sec:canp-dense dùng. D14 Chương 7 chứng minh rằng vĩnh thức chính xác của các ma trận $0/1$ là #P-đầy đủ. Tập P14 xét các công cụ phổ cho các cận nhanh hơn của @sec:canp-known.

## Sách khác

Chương 5 của các bài giảng của Jerrum [@jerrum2003] xét xích trên tất cả các cặp ghép bằng các đường chính tắc, và đó là nguồn chính của @sec:canp-monomer-dimer và @sec:canp-count. Bài báo của Jerrum và Sinclair [@jerrumsinclair1989] là nguồn của @sec:canp-broder và @sec:canp-dense. Bài báo của Sinclair [@sinclair1992] cho các cận bằng các đường và các luồng với nhiều ví dụ.

Mathlib có `SimpleGraph.Subgraph.IsMatching` và `SimpleGraph.Subgraph.IsPerfectMatching` cho các cặp ghép, `Matrix.permanent` cho vĩnh thức, và `Finset.all_card_le_biUnion_card_iff_exists_injective` cho định lý Hall. @exr:canp-lean-matching dùng `SimpleGraph.sum_degrees_eq_twice_card_edges`. Chúng tôi đã kiểm tra các tên này ở phiên bản được ghim [@mathlib2026]. Chúng tôi không tìm thấy dạng Dirichlet của một xích Markov, các đường chính tắc hay khe phổ của một xích trong đó.
