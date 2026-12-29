---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/07-truncations-and-images/notes.md
source_hash: "06ad2b98"
translator: agent
reviewed_by: ""
---

## Lịch sử

Constable đưa ra phép chặt cụt mệnh đề năm 1983, trong lý thuyết kiểu ngoại diên của NuPRL, như một ứng dụng của các kiểu tập con và các kiểu thương. NuPRL gọi nó là “squashing” [@hottbook2013, Chapter 3, Notes]. Năm 2004, Awodey và Bauer đưa ra các quy tắc đặc trưng trực tiếp cho nó, vẫn trong lý thuyết kiểu ngoại diên, và gọi kết quả là các kiểu ngoặc vuông [@awodeybauer2004]. Họ cũng xem nó là một toán tử tình thái [@hottbook2013, Chapter 7, Notes].

Trong lý thuyết kiểu đồng luân, Voevodsky là người đầu tiên dựng phép chặt cụt, bằng một phép lượng hóa phi vị từ trên mọi mệnh đề của một vũ trụ. Về sau Lumsdaine dựng nó như một kiểu quy nạp bậc cao [@hottbook2013, Chapter 3, Notes]. Ý tưởng chung về các kiểu quy nạp bậc cao đến từ các cuộc thảo luận giữa Bauer, Lumsdaine, Shulman và Warren tại hội nghị Oberwolfach năm 2011. Lumsdaine và Shulman tìm ra phép dựng với các trục và các nan hoa [@hottbook2013, Chapter 6, Notes]. Voevodsky đề xuất phép dựng thương tập hợp bằng các lớp tương đương cho lý thuyết kiểu, một phép dựng cần tính đơn trị cho các mệnh đề. Cuốn sách năm 2013 cũng dựng thương tập hợp như một kiểu quy nạp bậc cao [@hottbook2013, Chapter 6, Notes]. @sec:trnc-quotients dựng nó từ một bộ đối cân bằng và một phép chặt cụt.

Các $n$-kiểu đồng luân và các không gian $n$-liên thông là những khái niệm cũ của lý thuyết đồng luân cổ điển. Voevodsky nhận ra rằng các $n$-kiểu có thể được định nghĩa bằng đệ quy, bắt đầu từ tính co rút được. Phân tích thành một ánh xạ $n$-liên thông và một ánh xạ $n$-chặt cụt được Rezk, Lurie và những người khác nhấn mạnh trong lý thuyết topos bậc cao [@hottbook2013, Chapter 7, Notes]. Cũng phần ghi chú đó nói rằng cách đánh số các ánh xạ liên thông lệch một đơn vị so với cách đánh số cổ điển, như bảng trong @sec:trnc-connected cho thấy.

Kraus, Escardó, Coquand và Altenkirch nghiên cứu khi nào có một ánh xạ đi ra từ $\lVert A \rVert$, và chứng minh bổ đề điểm bất động của họ [@krausescardocoquandaltenkirch2017]. Chứng minh thứ hai của bổ đề đó trong bài báo của họ là của Sattler, và @exr:trnc-weakly-constant đi theo chứng minh này. Rijke dựng ảnh của một ánh xạ như một đối giới hạn của các phép nối, và từ đó dựng các phép chặt cụt [@rijke2017]. Rijke, Shulman và Spitters đặt các phép chặt cụt vào lý thuyết tổng quát về các toán tử tình thái [@rijkeshulmanspitters2020].

## Đi tiếp từ đây

Chương 8 định nghĩa các nhóm đồng luân $\pi_k(A, a) := \lVert \Omega^k(A, a) \rVert_0$. Chương đó dùng @cor:trnc-loops và @cor:trnc-homotopy-groups, và chứng minh rằng một kiểu $n$-liên thông có $\pi_k$ tầm thường với $k \le n$. Chương đó cũng cần cụm từ “theo nghĩa tồn tại thuần túy” của @sec:trnc-propositional trong một bài tập về các họ trên đường tròn. Chương 9 dựng phủ phổ dụng là họ $a \mapsto \lVert a_0 = a \rVert_0$, dùng các thương tập hợp cho các phủ, và chứng minh rằng một ánh xạ $n$-liên thông cho các đẳng cấu trên $\pi_k$ với $k \le n$. Chương 10 chứng minh định lý Freudenthal. Chương đó dùng @thm:trnc-connected-induction, phần 2 của @lem:trnc-precompose và @cor:trnc-spheres, và chỉ ra rằng cận của @cor:trnc-spheres là chính xác với mọi $n$.

Chương này có các mô hình cổ điển trong các cuốn khác. @def:zfc-choice của F3 phát biểu tiên đề chọn cho các tập hợp trong lý thuyết tập hợp, và @def:trnc-ac là dạng của nó trong cuốn sách này. @def:sfq-quotient-type của F4 đưa ra các kiểu thương của Lean, và @thm:sfq-lift cho tính chất phổ dụng của chúng, tương ứng với phần 2 của @prop:trnc-quotient-induction. @thm:lkern-diaconescu của F7 chứng minh định lý Diaconescu trong lý thuyết kiểu của Lean, và @exr:trnc-diaconescu chứng minh định lý này với nền tảng đơn trị. F1, trong chương về quan hệ, tương đương và thứ tự, trình bày các quan hệ tương đương và phân hoạch thành các lớp, mà @sec:trnc-quotients dựng cho các kiểu.

## Sách khác

[@hottbook2013, Chapters 3 and 7] có phép chặt cụt mệnh đề, logic, các phép $n$-chặt cụt, các ánh xạ liên thông và phân tích qua ảnh, với cùng lối viết không hình thức như chương này. Mục 6.10 của cuốn đó dựng các thương tập hợp, và Mục 7.6 chứng minh định lý về phân tích. [@rijke2025] trình bày phép chặt cụt mệnh đề, ảnh và các thương tập hợp với nhiều bài tập, và dùng phép dựng bằng phép nối của [@rijke2017]. [@rijkeshulmanspitters2020] trình bày lý thuyết tổng quát về các toán tử tình thái, với các phép chặt cụt và các ánh xạ $n$-liên thông là ví dụ đầu tiên. [@krausescardocoquandaltenkirch2017] nghiên cứu các ánh xạ hằng yếu và các cách đi ra khỏi một phép chặt cụt.
