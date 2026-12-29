---
title: "Những gì đã biết"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/09-hits-known.md
source_hash: "468de01b"
translator: agent
reviewed_by: ""
---

Chương này thêm các kiểu quy nạp bậc cao vào các quy tắc của Chương 1 dưới dạng các lược đồ. Mỗi lược đồ có một quy tắc trên các điểm, đúng theo phán đoán, và một quy tắc trên các đường, chỉ đúng nhờ một đường có tên. Mục này nêu những gì các hệ khác và các mô hình cho ta. Ta trích dẫn các kết quả này. Không chứng minh nào của chương dùng chúng.

**Các quy tắc lập phương.** Trong lý thuyết kiểu lập phương, một đường là một ánh xạ đi ra từ một đoạn trừu tượng, còn tính đơn trị và tính ngoại diên của hàm là các định lý [@cohen2018]. Coquand, Huber và Mörtberg đã mở rộng lý thuyết đó với các mặt cầu, xuyến, các phép treo, các phép chặt cụt và các đối tích thớ [@coquandhubermortberg2018]. Trong hệ của họ, mỗi hàm tạo đều có một quy tắc tính là một phán đoán, kể cả các hàm tạo đường. Vì vậy đường $\beta'_{S^1}(a, p)$ của @lem:hits-circle-rec trở thành một phán đoán ở đó, và nhiều đường của chương này trở thành $\mathrm{refl}$. Họ cũng chứng minh rằng các vũ trụ đóng dưới các kiểu này. Cubical Agda là một trợ lý chứng minh thực hiện các quy tắc ấy [@vezzosimortbergabel2021].

**Các mô hình.** Coquand, Huber và Mörtberg đưa ra một mô hình kiến thiết của hệ của họ trong một topos tiền bó gồm các tập lập phương, với các vũ trụ đơn trị đóng dưới các kiểu này [@coquandhubermortberg2018]. Lumsdaine và Shulman đã dựng các mô hình của một lớp rộng các kiểu quy nạp bậc cao, trong đó có các mặt cầu, các đối tích thớ và các phép chặt cụt. Các mô hình này nằm trong các phạm trù mô hình thích hợp, trong đó có các tập đơn hình [@lumsdaineshulman2020]. Như @sec:mltt-axioms nói, lý thuyết kiểu của họ không có vũ trụ. Trong một mô hình như thế gồm các không gian, đối tích thớ của chương này được đọc là đối tích thớ đồng luân, và đường tròn được đọc là đường tròn của tô pô.

**Tô pô.** @prop:htpy-suspension-sphere của cuốn G5 chứng minh rằng phép treo của không gian $S^n$ đồng phôi với $S^{n+1}$. Trong chương này, $S^{n+1} \simeq \Sigma S^n$ đúng theo định nghĩa với $n \ge 1$, và đúng theo @thm:hits-circle-suspension với $n = 0$. Hai kết quả có cùng hình dạng, nhưng không chứng minh nào chuyển được sang kết quả kia. Một phép đồng phôi là một phát biểu về các điểm và các tập mở. Một tương đương giữa các kiểu là một phát biểu về các ánh xạ và các đường, và nó đúng trong mọi mô hình của các quy tắc.

**Tính toán với các mặt cầu.** Brunerie đã dùng các kiểu của chương này, trong đó có phép nối, để tính trong lý thuyết kiểu nhóm mà tô pô viết là $\pi_4(S^3)$. Ông tìm được $\mathbb{Z}/2\mathbb{Z}$ [@brunerie2016]. Luận án của ông chứng minh tương đương $S^1 * S^1 \simeq S^3$ của @cor:hits-join-circles và dùng nó cho không gian toàn phần của phân thớ Hopf.

**Phần tiếp theo.** Chương này chưa thể nói rằng một kiểu là liên thông, và chưa có các nhóm đồng luân. Cả hai đều cần các phép chặt cụt, và Chương 7 thêm chúng vào. Phép chặt cụt đơn giản nhất có một hàm tạo đường giữa hai điểm bất kỳ của nó. Chương 8 chứng minh $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ bằng phương pháp mã hóa và giải mã. Phủ phổ dụng dùng ở đó là một họ trên $S^1$ thuộc loại của @sec:hits-flattening, với thớ $\mathbb{Z}$ và với hàm liền sau dọc theo $\mathrm{loop}$.

::: check chk:hits-known

1. Quy tắc nào của @def:hits-circle đổi từ một đường thành một phán đoán trong lý thuyết kiểu lập phương?
2. Vì sao @prop:htpy-suspension-sphere không chứng minh @thm:hits-circle-suspension?
:::
