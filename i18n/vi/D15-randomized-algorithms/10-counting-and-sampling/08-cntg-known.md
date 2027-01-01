---
title: "Những điều đã biết"
source: content/D15-randomized-algorithms/10-counting-and-sampling/08-cntg-known.md
source_hash: "35a5b00e"
translator: agent
reviewed_by: ""
---

Sự tương đương của chương này chuyển câu hỏi về việc đếm thành câu hỏi về việc lấy mẫu. Nó không nói bài toán nào có một bộ lấy mẫu nhanh. Mục này đặt các phương pháp của chương bên cạnh một số sự kiện khác. Đó là các bài toán mà việc đếm chính xác là dễ, các bài toán mà ngay cả việc đếm gần đúng cũng khó, thể tích của một vật thể lồi, và hai tuyên bố gần đây. Các phát biểu ở đây không có chứng minh trong sách này. Mỗi phát biểu nêu tên nguồn của nó.

## Đếm chính xác có thể dễ

Với một số bài toán, một phép đếm chính xác tốn thời gian đa thức, hoàn toàn không cần tính ngẫu nhiên. Trường hợp nổi tiếng nhất là các cặp ghép hoàn hảo của một đồ thị phẳng. Kasteleyn đã tìm ra rằng với một cách định hướng các cạnh thỏa mãn một điều kiện chẵn lẻ trên các chu trình, số cặp ghép hoàn hảo là căn bậc hai của một định thức [@kasteleyn1961; @jerrum2003, Theorem 1.11]. Một cách định hướng trong đó mỗi mặt khác mặt ngoài có một số lẻ cạnh được định hướng theo chiều kim đồng hồ thỏa mãn điều kiện này [@jerrum2003, Lemma 1.13]. Mọi đồ thị phẳng liên thông đã được vẽ trên mặt phẳng đều có một cách định hướng như vậy, và có thể dựng nó lần lượt từng mặt một [@jerrum2003, Theorem 1.14]. Với đồ thị lưới của một bàn cờ $m \times n$, điều này cho công thức tích của D3 (@thm:gmx-kasteleyn). Bàn cờ $4 \times 4$ có $36$ cặp ghép hoàn hảo, và đồ thị lưới của nó có $10012$ cặp ghép với mọi kích thước. Số thứ hai không có công thức thuộc loại này, và chương trình của @exr:cntg-grid ước lượng nó bằng một tích của các tỉ số.

## Đếm gần đúng có thể khó

Một sơ đồ xấp xỉ cũng trả lời câu hỏi quyết định, vì với $\varepsilon < 1$, một ước lượng nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $f(x)$ bằng $0$ khi và chỉ khi $f(x) = 0$. Vậy giả sử câu hỏi "có phải $f(x) > 0$ không?" là NP-đầy đủ. Khi đó một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho $f$ đặt NP vào BPP, là lớp các bài toán mà một thuật toán ngẫu nhiên hóa quyết định được trong thời gian đa thức với một sai số nhỏ ở cả hai phía. Khi đó một sự kiện đã biết của lý thuyết độ phức tạp cho RP $=$ NP [@jerrum2003, Fact 7.3]. Jerrum đưa ra lập luận này cho các chu trình Hamilton của một đồ thị, và ông phát biểu nó cho mọi bài toán như vậy trong Sự kiện 7.5 của sách. Ông cũng lưu ý rằng với các chu trình Hamilton, chiều ngược lại đúng, với một lập luận sâu hơn: nếu RP $=$ NP thì số chu trình Hamilton có một sơ đồ xấp xỉ [@jerrum2003, Remark 7.4]. Với các công thức ở dạng chuẩn hội, cùng lập luận đó áp dụng được, và @exr:cntg-cnf làm chi tiết bước đầu tiên của nó. Đây là lý do sơ đồ của Karp và Luby cần dạng chuẩn tuyển.

Câu hỏi quyết định không phải là trở ngại duy nhất. Mọi đồ thị đều có một tập độc lập, là tập rỗng, nên việc quyết định là tầm thường. Tuy vậy, số tập độc lập của một đồ thị không có sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ nào trừ khi RP $=$ NP [@jerrum2003, Proposition 7.7]. Với các đồ thị có bậc lớn nhất $4$, Luby và Vigoda đã đưa ra một sơ đồ [@jerrum2003, Theorem 7.9]. Với bậc lớn nhất $1188$, không có sơ đồ nào trừ khi RP $=$ NP [@jerrum2003, Proposition 7.11]. Vậy bậc của đồ thị có thể chuyển một bài toán từ dễ sang khó.

Từ phía bên kia, Stockmeyer đã nghiên cứu việc đếm gần đúng khó đến đâu với các bài toán trong #P, và phân loại nó theo các tầng của hệ phân cấp đa thức [@stockmeyer1983]. Các kết quả thuộc loại này dùng một lời sấm cho một bài toán khó, nên chúng không cho các thuật toán thực tế.

## Thể tích của một vật thể lồi

Cho $K \subseteq \mathbb{R}^n$ là một vật thể lồi, được cho bởi một phép kiểm tra nói một điểm có nằm trong $K$ hay không. Ở đây, phương pháp Monte Carlo đơn giản thất bại vì lý do của @pit:cntg-additive. Với hình cầu đơn vị nằm trong hình lập phương $[-1, 1]^n$, tỉ lệ của hình lập phương mà hình cầu chiếm là $\pi^{n/2}/(2^n \, \Gamma(n/2 + 1))$ [@jerrum2003, Chapter 6]. Với $n = 20$, tỉ lệ này vào khoảng $2.46 \cdot 10^{-8}$, nên trung bình cần khoảng $4 \cdot 10^7$ điểm đều của hình lập phương để có một điểm của hình cầu.

Dyer, Frieze và Kannan đã đưa ra sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ đầu tiên cho thể tích [@dyerfriezekannan1991; @jerrum2003, Chapter 6]. Nó dùng hai ý tưởng của chương này. Một bước đi ngẫu nhiên trên các hình lập phương nhỏ bên trong $K$ trộn trong thời gian đa thức theo $n$, và do đó cho các điểm gần đều của $K$. Và thể tích là một tích của các tỉ số. Hãy lấy các hình cầu $B_0 \subseteq B_1 \subseteq \dots \subseteq B_k$ có cùng một tâm với $B_0 \subseteq K \subseteq B_k$ và $\mathrm{vol}\, B_{i+1} \le 2 \, \mathrm{vol}\, B_i$. Khi đó mỗi tỉ số $\mathrm{vol}(B_i \cap K)/\mathrm{vol}(B_{i+1} \cap K)$ được ước lượng bằng tỉ lệ các điểm gần đều của $B_{i+1} \cap K$ nằm trong $B_i$ [@jerrum2003, Section 6.7]. Jerrum dùng bước đi hình cầu của Lovász và Simonovits thay cho bước đi trên các hình lập phương. @exr:cntg-volume làm trường hợp $n = 2$.

## Hai tuyên bố năm 2026

Hai bản thảo của OpenAI, cả hai đều đề ngày 24 tháng 9 năm 2026, nói về các bảng có tổng biên cho trước: các ma trận gồm các số nguyên không âm có tổng các hàng và tổng các cột cho trước. Các số được viết ở hệ nhị phân, nên một bảng có thể có các phần tử lớn theo hàm mũ của độ dài của đầu vào. Bản thảo thứ nhất tuyên bố một bộ lấy mẫu đều chính xác cho các bảng này với mọi tổng biên. Nó dừng với xác suất $1$, và thời gian chạy kỳ vọng của nó là đa thức theo số hàng $m$, số cột $n$ và $\log_2(N + 1)$, trong đó $N$ là tổng của tất cả các phần tử [@openai2026contsample, Theorem 1.1]. Bản thảo thứ hai tuyên bố một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho số bảng như vậy khi mỗi phần tử có cận trên riêng của nó [@openai2026contfpras, Theorem 1.1]. Thời gian của nó là đa thức theo độ dài của đầu vào, $1/\varepsilon$ và $\ln(1/\delta)$. Tính đến ngày 2026-12-31, chưa bản thảo nào được phản biện, và chúng tôi đã không kiểm tra các chứng minh. Phần ghi chú của chương này nói thêm về chúng.

## Tiếp theo là gì

Sự tương đương để lại một câu hỏi cho mỗi bài toán: có một bộ lấy mẫu nhanh không? Với các cặp ghép, Chương 11 cho câu trả lời. Chương đó định nghĩa một xích Markov trên các cặp ghép của một đồ thị bất kỳ và chặn thời gian trộn của nó bằng các đường chính tắc. Phương pháp này gửi một đơn vị luồng giữa mỗi cặp trạng thái dọc theo các đường đi đã chọn và đếm tải trên mỗi bước chuyển. Cùng với @thm:cntg-jvv-counting và dãy các cạnh của @prop:cntg-matching-ratios, điều này cho một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho số cặp ghép. Sau đó Chương 12 chuyển sang vĩnh thức của một ma trận có các phần tử không âm, tức là các cặp ghép hoàn hảo của một đồ thị hai phía, khi xích cần các trọng số.

::: check chk:cntg-known

1. Vì sao một sơ đồ xấp xỉ cho số chu trình Hamilton quyết định được một đồ thị có chu trình Hamilton hay không?
2. Diện tích của hình cầu đơn vị trong mặt phẳng là $\pi$, và hình vuông $[-1, 1]^2$ có diện tích $4$. Tỉ lệ nào của các điểm đều của hình vuông nằm trong hình cầu? Hãy so sánh nó với tỉ lệ với $n = 20$.
:::
