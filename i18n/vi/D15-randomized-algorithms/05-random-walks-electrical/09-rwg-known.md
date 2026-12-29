---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/05-random-walks-electrical/09-rwg-known.md
source_hash: "ad8b91d4"
translator: agent
reviewed_by: ""
---

**Bước ngẫu nhiên và giá trị riêng.** Các giá trị riêng của ma trận Laplace $L$ cho một cái nhìn tinh hơn về bước ngẫu nhiên. Gọi $0 = \mu_1 \le \mu_2 \le \dots \le \mu_n$ là các giá trị riêng của nó, và gọi $h(G)$ là độ giãn nở cạnh, tỷ số nhỏ nhất $e(S, V \setminus S)/|S|$ trên các tập $S$ với $1 \le |S| \le n/2$. D3, Chương 10 phát biểu bất đẳng thức Cheeger cho đồ thị (@thm:gmx-cheeger): $\mu_2 \le 2h(G)$, và $h(G) \le \sqrt{2k\mu_2}$ khi $G$ là đồ thị $k$-chính quy. Chương đó chứng minh nửa thứ nhất. Trên một đồ thị $k$-chính quy, ma trận của bước ngẫu nhiên là $P = I - L/k$, nên $\mu_2$ lớn nghĩa là đồ thị không có lát cắt hẹp nào, và bước đi lười $(I + P)/2$ nhanh chóng quên điểm bắt đầu của nó.

**Tính liên thông trong bộ nhớ nhỏ.** Hai đỉnh $s$ và $t$ của một đồ thị vô hướng có nằm trong cùng một thành phần liên thông không? Hãy đi từ $s$ trong $4m(n - 1)$ bước, và trả lời “có” nếu bước ngẫu nhiên gặp $t$. Theo @prop:rwg-cover-upper và bất đẳng thức Markov, bước ngẫu nhiên phủ thành phần liên thông của $s$ với xác suất ít nhất $\frac{1}{2}$. Vậy câu trả lời “có” luôn đúng, còn một câu “không” sai có xác suất nhiều nhất $\frac{1}{2}$. Thuật toán chỉ lưu đỉnh hiện tại và một bộ đếm, tức là $O(\ln n)$ bit. Đây là kết quả của Aleliunas, Karp, Lipton, Lovász và Rackoff [@aleliunas1979], và họ cũng chứng minh cận $2m(n - 1)$ cho thời gian phủ [@levin2017]. D16 trình bày việc bỏ các đồng xu khỏi thuật toán này và khỏi tính toán trong bộ nhớ nhỏ nói chung. Một bản thảo của OpenAI ngày 23 tháng 9 năm 2026 tuyên bố rằng đồng xu không giúp gì trong bộ nhớ lôgarit, ngay cả với sai số hai phía, $\mathrm{L} = \mathrm{RL} = \mathrm{BPL}$; vào ngày 2026-12-29, bản thảo này chưa được phản biện [@openai2026am].

**Thời gian phủ.** @thm:rwg-matthews kẹp thời gian phủ trong một thừa số cấp $\ln n$. Trên cây nhị phân có độ sâu $k$ và $n$ đỉnh, thời gian phủ là $(2 + o(1))(\ln 2)nk^2$; cận trên có trong [@levin2017], và Aldous chứng tỏ rằng cận này là chặt. Trên hình xuyến $\mathbb{Z}_n^2$ có $n^2$ đỉnh, thời gian phủ tiệm cận với $\frac{4}{\pi}n^2(\ln n)^2$, theo Dembo, Peres, Rosen và Zeitouni [@levin2017]. Feige chứng minh rằng mọi đồ thị liên thông trên $n$ đỉnh có thời gian phủ ít nhất $(1 + o(1))n\ln n$ [@feige1995]. Ông cũng chứng minh cận trên $(\frac{4}{27} + o(1))n^3$, và các đồ thị kẹo mút của @sec:rwg-commute cho thấy rằng không thể hạ hằng số này [@levin2017].

**Cây khung.** Cây mà thuật toán Wilson rút ra là khởi đầu của một lý thuyết lớn về các cây khung và rừng khung phân phối đều trên các đồ thị vô hạn, trong cuốn sách của Lyons và Peres [@lyonsperes2016].

**Phần tiếp theo.** Các bước ngẫu nhiên của chương này đọc một đồ thị mà thuật toán lưu được. Chương 6 chuyển sang các dữ liệu chỉ đi qua một lần, quá nhiều để lưu, và sang các bản phác thảo chỉ giữ vài số ngẫu nhiên.
