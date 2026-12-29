---
title: "Những gì đã biết"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/09-uafe-known.md
source_hash: "db306d6a"
translator: agent
reviewed_by: ""
---

Mục này nêu các nguồn của chương và phát biểu một số kết quả về tiên đề mà cuốn sách không chứng minh. Không chứng minh nào của cuốn sách dùng các kết quả được phát biểu này.

## Chứng minh tính ngoại diên của hàm

Tiên đề đơn trị là của Voevodsky, và mô hình trong các tập đơn hình là động lực của nó [@hottbook2013, Chapter 2, Notes]. Trước đó, Hofmann và Streicher đã đề xuất một tiên đề tương tự cho mô hình grupoit dưới tên “tính ngoại diên của vũ trụ” (universe extensionality) [@hofmann1998]. Các tương đương trong tiên đề đó là các nghịch đảo kèm hai đồng luân. Với các kiểu mà các đường của chúng không có cấu trúc bậc cao hơn, điều này không tạo ra khác biệt nào, còn với các kiểu khác, tiên đề ở dạng này sai [@hottbook2013, Chapter 2, Notes]. @rem:uafe-qinv cho thấy vì sao việc chọn khái niệm nào là quan trọng.

Voevodsky cũng chứng minh rằng tính đơn trị kéo theo tính ngoại diên của hàm. Chứng minh trong cuốn sách năm 2013 là một dạng rút gọn chứng minh của ông [@hottbook2013, Chapter 4, Notes]. @sec:uafe-funext theo kế hoạch của cuốn sách đó: hợp thành với một tương đương áp dụng sau, rồi tính ngoại diên yếu của hàm, rồi dạng đầy đủ [@hottbook2013, Section 4.9]. Bước cuối của ta đi qua định lý cơ bản của @sec:eqvt-families thay cho lập luận trực tiếp của cuốn sách đó. Định nghĩa của một tương đương qua các thớ co rút được cũng là của Voevodsky. Joyal đề xuất định nghĩa qua các ánh xạ khả nghịch hai phía [@hottbook2013, Chapter 4, Notes]. @thm:uafe-families-maps là dạng mà bộ phân loại vật (object classifier) của lý thuyết phạm trù bậc cao có trong lý thuyết kiểu [@hottbook2013, Section 4.8].

Voevodsky đã mô tả một thư viện toán học trong trợ lý chứng minh Coq, dựa trên cách đọc đơn trị của lý thuyết kiểu trong Coq [@voevodsky2015]. Trong thư viện này, tính đơn trị là một tiên đề, như trong cuốn sách này.

## Các mô hình

Các mô hình trong lý thuyết tập hợp diễn giải các quy tắc của Chương 1 cùng với tiên đề, một phần hay toàn bộ. Ta phát biểu các kết quả này mà không chứng minh.

- **Tập đơn hình.** Kapulkin và Lumsdaine đã viết ra mô hình của Voevodsky trong các phức Kan, với một vũ trụ đơn trị. Họ dự đoán rằng phương pháp này cũng cho một tháp vũ trụ [@kapulkin2021]. Đây là cách phát biểu của @sec:mltt-axioms.
- **Topos bậc cao.** Một bản thảo của Shulman được đăng vào tháng 4 năm 2019 và chưa được bình duyệt. Bản thảo chỉ ra rằng mỗi $(\infty,1)$-topos Grothendieck được biểu diễn bởi một phạm trù mô hình với các vũ trụ ngặt và đơn trị, và phạm trù này diễn giải lý thuyết kiểu [@shulman2019]. Nếu kết quả này đúng, thì lý thuyết của chương này có một diễn giải trong mỗi topos như thế.
- **Lý thuyết kiểu lập phương.** Cohen, Coquand, Huber và Mörtberg đưa ra một lý thuyết kiểu trong đó một đường là một ánh xạ từ một đoạn trừu tượng. Trong lý thuyết đó, tính ngoại diên của hàm và tính đơn trị là các định lý, không phải các tiên đề [@cohen2018]. Vậy ở đó hạng thức $\mathrm{ua}(e)$ được dựng từ các quy tắc, và nó không phải là một hằng. @sec:mltt-axioms mô tả ý nghĩa của điều này đối với việc tính toán.

## Một tiên đề yếu hơn

@sec:uafe-funext đã dùng tiên đề đầy đủ, rằng $\mathrm{idtoeqv}$ là một tương đương. Có thể hỏi liệu một phát biểu yếu hơn về vũ trụ có đủ không. Cavallo và Höfer nghiên cứu “tính đơn trị phạm trù” (categorical univalence), tức là đòi hỏi rằng vũ trụ, xem như một phạm trù hoang dã (wild category) gồm các kiểu và các ánh xạ, là đơn trị [@cavallohofer2026]. Họ chỉ ra rằng dạng này không kéo theo tính ngoại diên của hàm. Phản mô hình của họ là một mô hình đa thức theo nghĩa của von Glehn, trong đó tính ngoại diên của hàm luôn sai. Bài báo của họ xuất hiện vào tháng 11 năm 2026. Ta phát biểu kết quả này mà không chứng minh.

## Phần tiếp theo

@prop:uafe-universe-not-set cho thấy $\mathcal{U}_0$ có hai đường song song không bằng nhau. Trái lại, trong $\mathbf{2}$, hai đường song song bất kỳ đều bằng nhau. Các ánh xạ $0_{\mathbf{2}} \mapsto \mathrm{inl}(\star)$, $1_{\mathbf{2}} \mapsto \mathrm{inr}(\star)$ và ánh xạ ngược lại là nghịch đảo của nhau tại mỗi điểm, nhờ quy nạp trên $\mathbf{2}$ và nhờ quy nạp trên $+$ cùng với quy nạp trên $\mathbf{1}$. Vậy $\mathbf{2} \simeq \mathbf{1} + \mathbf{1}$ theo phần 2 của @lem:eqvt-biinv-inverse. Khi đó @thm:eqvt-ap-equivalence và @thm:pths-coproduct cho một tương đương từ mỗi kiểu đường của $\mathbf{2}$ tới một kiểu đường của $\mathbf{1}$ hoặc tới $\mathbf{0}$. Trong mỗi kiểu này, hai phần tử bất kỳ đều bằng nhau. Chương 5 nghiên cứu các kiểu mà trong đó hai đường bất kỳ có chung các đầu mút đều bằng nhau, và tháp các cấp ở phía trên chúng. Ở đó tính ngoại diên của hàm là công cụ: nó cho thấy mỗi cấp trong số này đóng dưới các tích, như @thm:uafe-weak-funext đã làm với các kiểu co rút được.

::: check chk:uafe-known

1. “Tính ngoại diên của vũ trụ” đã dùng khái niệm tương đương nào, và vì sao nó sai với toàn bộ vũ trụ?
2. Mô hình nào trong ba mô hình của mục này được mô tả trong một bản thảo, và bản thảo đó có từ khi nào?
3. Vì sao một phản mô hình của tính ngoại diên của hàm, với một vũ trụ đơn trị theo nghĩa phạm trù, không mâu thuẫn với @thm:uafe-funext?
:::
