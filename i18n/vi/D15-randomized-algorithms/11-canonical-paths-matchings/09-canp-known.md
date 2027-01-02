---
title: "Những điều đã biết"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/09-canp-known.md
source_hash: "6fba89b3"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả mà không chứng minh. Mỗi câu về tình trạng nghiên cứu đều có ghi ngày.

**Xích trên các cặp ghép.** @thm:canp-monomer-dimer cho khoảng $n m^2$ bước với một hoạt độ cố định. Riêng các đường cho $1/\gamma \le 2 n m \bar\lambda^2$, cùng cấp với phân tích của Jerrum và Sinclair. Cách đếm thô, nhiều nhất $2^m$ cặp ghép, trong $\pi_{\min}$ làm mất một thừa số $m/n$. Một cặp ghép là một tập gồm nhiều nhất $n/2$ cạnh, nên $|\mathcal{M}(G)| \le (m+1)^{n/2}$, và với cách đếm này, cận trở thành khoảng $n^2 m$ bước. Chen, Feng, Ju, Miao, Yin và Zhang chứng minh rằng xích Jerrum-Sinclair trộn trong khoảng $\Delta^2 m$ bước với mọi hoạt độ hằng $\lambda > 0$, trong đó $\Delta$ là bậc lớn nhất [@chenetal2025]. Họ kết hợp các đường chính tắc với các phương pháp từ cục bộ đến toàn cục đến từ các phức giãn nở nhiều chiều. Với các đồ thị có bậc không bị chặn, điều này cải thiện cận khoảng $n^2 m$ bước từ phân tích của Jerrum và Sinclair và của Sinclair. Chúng tôi chỉ đọc phần tóm tắt của bài báo này. Tập P14 trình bày các công cụ loại này.

**Các cặp ghép hoàn hảo.** Phương pháp của chương này đếm các cặp ghép hoàn hảo khi $q$ là đa thức, và @sec:canp-fails chỉ ra rằng $q$ có thể là hàm mũ. Chương 12 loại bỏ trở ngại này cho các đồ thị hai phía bằng các trọng số trên các lỗ. Với các đồ thị tổng quát, năm 2003 Jerrum gọi câu hỏi này là còn mở [@jerrum2003, Section 5.4], và Chương 12 thuật lại các tuyên bố năm 2026 về câu hỏi đó.

**Các cơ sở của matroid.** Các cây khung của một đồ thị là các cơ sở của matroid đồ thị của nó, và @exr:canp-trees định lộ trình cho chúng bằng các đường chính tắc. Với các cơ sở của một matroid bất kỳ, Mihail và Vazirani đã đặt giả thuyết rằng đồ thị các cơ sở có độ giãn nở cạnh ít nhất là $1$. Anari, Liu, Oveis Gharan và Vinzant đã chứng minh giả thuyết này, và nhờ đó có được một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho các cơ sở của mọi matroid [@anarietal2019; @anarietal2024]. Chứng minh của họ dùng các đa thức lõm lôgarit, không dùng các đường chính tắc. @exr:canp-mihail-vazirani kiểm tra độ giãn nở trên các ví dụ nhỏ.

**Các cơ sở chung của hai matroid.** Các cặp ghép hoàn hảo của một đồ thị hai phía không có đỉnh cô lập là các cơ sở chung của hai matroid phân hoạch trên các cạnh của nó. Một matroid cho phép nhiều nhất một cạnh tại mỗi đỉnh của $U$, và matroid kia tại mỗi đỉnh của $W$. Vậy bài toán đếm các cơ sở chung của hai matroid chứa bài toán tính vĩnh thức của các ma trận $0/1$. Ba bản thảo năm 2026 tuyên bố có các sơ đồ cho bài toán đó. Chúng tôi chỉ đọc các tóm tắt và các trang đầu tiên của chúng.

1. Một bản thảo của OpenAI ngày 23 tháng 9 năm 2026 tuyên bố có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho các cơ sở chung của hai matroid bất kỳ có cùng hạng, được cho bởi các lời sấm về tính độc lập [@openai2026matroids]. Tính đến ngày 2026-12-31, bản thảo này chưa được phản biện.
2. Chen và Liu tuyên bố cùng kết quả đó, với một mở rộng cho các tích của hai độ đo trên $\{0, 1\}^n$ dưới một điều kiện về độ cong [@chenliu2026]. Bản tóm tắt của họ nói rằng các mô hình của OpenAI đã được dùng nhiều để phát triển các ý tưởng. Tính đến ngày 2026-12-31, bản thảo này chưa được phản biện.
3. Một bản thảo của OpenAI ngày 5 tháng 10 năm 2026 mở rộng tuyên bố cho các cơ sở nguyên chung của hai polymatroid với các dung lượng được viết ở hệ nhị phân [@openai2026polymatroid]. Tính đến ngày 2026-12-31, bản thảo này chưa được phản biện.

**Xích hoán đổi.** Một bản thảo của OpenAI ngày 25 tháng 9 năm 2026 tuyên bố rằng xích hoán đổi trên các đồ thị đơn với một dãy bậc cho trước trộn trong thời gian đa thức với mọi dãy bậc là dãy bậc của một đồ thị [@openai2026switch]. Cận được tuyên bố cho thời gian trộn tại khoảng cách $\frac14$ là $2 n^8$, với một dạng lười của xích trên $n$ đỉnh. Tính đến ngày 2026-12-31, bản thảo này chưa được phản biện, và chúng tôi chỉ đọc phần tóm tắt và trang đầu tiên của nó.

**Những gì chương này bỏ qua.** Chương này không quyết định xích Broder có chậm trên $H_k$ hay không; @sec:canp-fails chỉ cho thấy rằng ở đó phân phối dừng của xích không dùng được cho việc đếm. Các lập luận bằng đường sắc hơn cho xích Jerrum-Sinclair xét kỹ hơn tập giá trị của cách mã hóa, và Jerrum để lại một cải tiến như vậy làm bài tập [@jerrum2003, Exercise 5.17].
